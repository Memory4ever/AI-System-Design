# 第75章 Context

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-CONTEXT`
**Legacy Chapter:** Ch71
**Status:** 本版定稿

**Roadmap Intent:** 上下文是 LLM 的运行时状态。

## 本章要回答的问题

Context 为什么不是“把所有已知信息塞进窗口”？模型支持更长 token length 后，检索、摘要和状态管理是否会消失？Agent context 与持久 Memory 有什么区别？

本章的核心判断是：**Context 是本次模型调用可见的、经过选择和序列化的工作状态。它受 token budget、信息相关性、位置、信任和隐私共同约束；accepted length 不等于 effective utilization。**

[上一章](./74-prompt.md)解释了 Prompt 如何改变条件分布，却不能独自保证执行。本章把它放回真实调用：同一份指令会与用户追加条件、旧对话、代码、工具返回和检索结果共同被读取。先弄清“存在哪里”与“这次看见什么”的差别，再从容量推导选择、派生视图、压缩和提交，最后检查缓存身份及实际续做是否仍正确；[下一章](./76-rag.md)再专门展开外部证据的检索链。

顺读时先抓住三道检查：[组装](#context-assembly-pipeline)是否保住任务条件，[压缩](#context-compression-的损失)是否还能恢复下一步所需的区别，[重放](#context-中的信任冲突)是否维持原有信任边界。缓存与不同压缩表示是工作集变长后的可选分支，不改变这三道检查。

## Context 是一次调用的可见状态

一次调用可抽象为：

```text
C_t = assemble(
  instructions,
  user input,
  conversation,
  retrieved evidence,
  memory reads,
  tool schemas/results,
  workflow state
)

y_t ~ p(. | C_t, theta)
```

`C_t` 会随每一步 tool observation 和 workflow transition 改变。模型参数 `theta` 相对稳定，Context 则是 Agent runtime 的高频状态。

Memory 可以跨调用持久化；Context 是从各存储和当前事件中选择出的 working set。二者关系类似 storage 与 working set，而不是同义词。

可以沿一个示意任务理解这层分工：用户要求修改某服务的超时逻辑，并补充“不要改变重试次数”。仓库文件与真实测试输出是可回查的来源，当前模型调用则只能读取被装进 `C_t` 的指令、相关函数、调用方和结果片段。第一步应先定位现状；编辑后，新的文件 revision 与测试 observation 又决定下一份 `C_t`。文件已经存在、测试命令已经发出、摘要写着“通过”，都不等于本次调用读到了当前代码或已经取得测试完成证据。

因此至少要区分原始记录、由它派生的摘要/索引，以及本次序列化的可见视图。三者可以同时存在：把旧测试日志移出窗口不撤销已发生的测试，把日志重新取回也不等于重新运行；只有新的真实执行才能回答修改后的代码是否通过。Context 管理控制注意力的工作集，不应顺便改变事实状态或执行权限。

这个边界还要在运行结束时兑现：归档方需要保存本次实际追加的消息；如果下次运行要延续已经压缩的上下文，它读取的是工作历史。两者共用一个返回对象时，直接保存短视图虽然便宜，却可能把已经记录的工具交互一起丢掉；反过来，直接把完整轨迹交回压缩器，可能在模型仍收到同样条数的消息时反复支付摘要成本。[Pydantic AI v2.76.0 的变更](https://github.com/pydantic/pydantic-ai/pull/13211)给出了两个明确读口：把从输入历史和本次追加消息重建的会话用于归档，需要保持压缩结果时另取工作历史供下一次运行。作者的失败、暂停测试和十轮摘要例子只支持该接口边界，不保证历史逐字不变、外部动作已持久化或净延迟下降。短会话、压缩策略变化或需要重新核对原始证据时，仍可从完整记录重建；用短视图续做时，保留回读原始轨迹的路径。<!-- source-family:SF-2026-PYDANTIC-AI-276 -->

## Token Budget 是容量约束

设：

```text
T_max     model/runtime accepted context length
T_sys     instructions and policies
T_hist    conversation history
T_ret     retrieved or memory content
T_tool    tool schemas and observations
T_out     reserved output budget
```

必须满足：

```text
T_sys + T_hist + T_ret + T_tool + T_out <= T_max
```

这里 `T_hist` 连同当前用户输入一起计入，其他项也按实际消息模板和序列化载荷计数，不能只数原文件正文。`T_out` 是尚未生成的预留，不是可以先塞满再补出的空间；工具下一次可能返回较长内容时，也要在接纳前判断余量或提供有界读取。

但满足不等式只证明请求可被接受，不证明模型能找到、理解或正确使用其中的信息。第 22 章已区分 accepted length、position generalization、effective utilization 和 system capacity；本章负责 runtime selection。

## 为什么“全塞进去”会失败

短任务、原文很少且能完整驻留时，直接拼接是合理起点：不用维护摘要，也最容易回放。压力来自任务变长、工具返回重复、来源更新或多租户并发，而不是“拼接”本身天然错误。此时更多 token 可能增加：

- Prefill compute、TTFT 与成本；
- KV Cache 占用和并发压力；
- irrelevant evidence 与指令冲突；
- lost-in-the-middle 风险；
- sensitive data 暴露面；
- cache identity 和 invalidation 复杂度。

`Lost in the Middle` 的实验说明相关信息位置会显著影响表现。这个结论不能外推为固定排序口诀，却足以否定“只要窗口够长就无需 context engineering”。

多跳任务即使召回了所有相关文档，也可能因必须组合的证据被干扰段隔开而答错。[受限的多跳对照](https://arxiv.org/html/2412.10079v1#S4)固定每题的 20 份文档，改变金标文档的绝对位置和彼此的序位间隔；它只抽取了部分组合，未将两个因素完全分离。在受测的 GPT-3.5 与 MPT 上，读原文时相邻证据通常更易合用；摘要或关系三元组能拉平位置曲线，却可能降低绝对正确率。因此验收时应在相同证据集上分开测不同放置、原文与压缩读法，并检查证据能否回读。不能由旧模型的有限对照强制所有证据相邻，也不能用更平的曲线批准有损压缩。<!-- source-family:SF-2024-ARXIV-2412-10079 -->

### Coding Agent 的工作集目标是 Action 前事实充分，而不是 Token 更多

为 coding task 持续扩张 Context，在依赖事实完整且检索准确时可以减少回看；缺少版本、调用关系或 repository convention 时，多模型可能一致编造，额外无关 token 也不能修复缺失变量，甚至会强化旧约定。Assembly 应在 action 前检查 dependency facts、current code state 与约束是否可用，并让测试/工具结果验证输出；缺失时定点检索或 abstain，而不是无差别加长窗口。该策略增加检索和 precondition checks；小仓库、完整工作集已常驻时直接拼接仍简单。`arXiv:2608.16630v1` 只支持作者 coding-agent tasks 中的 working-set failure，不证明所有错误都由 Context 缺失造成。

<!-- source-family:SF-2026-ARXIV-2608-16630 -->

对测试生成，缺失的工作集未必只是同名符号的定义，还可能是“如何构造出可以调用目标方法的对象”。一条受限Java分支先沿静态call graph取得有限深度的调用路径，再收集目标方法、依赖方法与参数类型；遇到可访问的public constructor，就把其参数依赖继续展开到fixed point，去重后交给模型。它把调用顺序与对象构造建议变成输入，而不从代码检索得分推断可执行性；静态边、public可见性和构造闭包仍可能漏掉反射、运行时分派或环境依赖。<!-- source-family:SF-2026-ARXIV-2604-22046 -->

这份closure是prompt候选，不是合法路径或测试正确性的证明。[CAT的受限Java对照](https://arxiv.org/html/2604.22046v1)还依赖生成、编译执行和修复回路，去掉callchain与dependency的联合消融不能隔离每个组件；与整class或按复杂度分配次数的基线也不能只看一次总coverage就归因。路径可随深度膨胀，解析、依赖闭包、构建与全部重试都计费，coverage提升不等发现真实bug；工作集已常驻、静态解析不可靠或预算难以摊销时，保留普通源码/手工fixture、较浅路径与现有测试工具，用真实执行结果继续检查，而不让闭包自签action前置已满足。

### Context Selection 应从 Claim/Action Obligation 反推最小证据包络

按相似度追加更多 token，可能仍漏掉决定能否行动的关键前提。更严格的路径先定义 claim 或 action obligation，再沿 derivation graph 选择覆盖其 closure 的最小 sufficient evidence envelope；包络不充分时状态保持 unresolved，不能用 context 更长冒充 assurance。<!-- source-family:SF-2026-ARXIV-2609-16302 -->

该方法降低 context/cost，却引入 obligation discovery、schema/type 与 solver complexity。图不完整、obligation 不可信或行动风险高时，应回退更宽 evidence set、deterministic checks 或人工审阅；少量 preserved artifacts 与 synthetic 数据不证明自动发现义务。

## Context Assembly Pipeline

前面的超时修改例中，“不要改变重试次数”不是一段可有可无的相似文本，调用方也可能比同名函数更能决定修改是否合法。因此 assembly 要先确定本轮任务及必须保留的条件，再选择能支撑当前 claim/action 的材料；可靠 assembly 需要显式阶段：

```text
collect candidates
→ authorize and filter
→ rank by relevance/recency/authority
→ deduplicate and resolve conflicts
→ compress or summarize
→ place with source/trust metadata
→ reserve output and tool budget
```

排序不能只看 embedding similarity。Authoritative policy、current workflow state 与 user intent 可能优先于语义相近文本。冲突内容应保留来源和时间，不应由摘要器静默合并成一个“事实”。

这条流程的输出是带版本的 view，不是新的事实库。可以用 `view_t = render(select(source_state, query_t, budget_t), contract_t)` 表示分责：selector 提议读取哪些材料，renderer 决定格式和位置，runtime 校验容量、来源及不可删条件后才交给模型。选择分数衡量某种任务效用代理，不认证材料真实；先检索再过滤也不能让未授权内容在过滤前泄入模型输入。

回到工单 T-42：把“只改处置说明”作为本轮必须保留的约束，把工单快照和已获准进入本轮的资料片段分别标明来源、版本与状态；较早的聊天草稿可以裁掉，也可以保留为历史，不能拿来填缺失的现行条款。如果本轮只有当前工单、还没有现行条款，就把该项标为待查。这个 Context 足够发起一次读取，不足以支持修改提议；多装几轮旧对话不会补上这项事实。

### 先保来源身份，再构造消费者视图

排序和去重之前，共享对话还要保留“谁说了什么”。同一条全局 transcript 不能原样当作每个 Agent 的 user/assistant 历史：某位伙伴的 assistant turn 对另一位 Agent 并不是自产生回答。可先用绝对 speaker identity 保存原 content 与顺序，再为当前消费者确定性映射 SELF/PARTNER 等相对角色。角色视图不改写 canonical history，也不把所有伙伴的内容合并为同一种事实或权限；原身份仍用于追溯与冲突处理。<!-- source-family:SF-2026-ARXIV-2604-09212 -->

这增加消费者身份、view revision 和重放规则，而不是又生成一份不可回查的摘要。[SPASM的受限双Agent对照](https://arxiv.org/html/2604.09212v1)支持该输入接口分支，但 English instruction-tuned、固定温度与最多二十条 utterances 的结果不证明开放协作中的人格保持或零 echo。Embedding probe不是偏好真值，DeepSeek的motivation维度未显著改善；echo人审人口的正文/表注口径亦未统一，不能把局部人工一致率扩到全部记录。角色/来源不能可靠恢复、多人接口未校准或消费者行为退步时，保留原typed transcript与显式speaker标签，不让相对role获得授权。Multi-Agent委派与实际执行仍由第82章承担。

同一对话跨平台延续时，speaker标签之外还要保存会话与渠道的绑定：模型读取当前时间、平台及已经确认的关联，迁移由运行时在收到目标联系方式并经人工确认后完成，而不让模型凭姓名相似自行合并历史。[一个受限长会话系统](https://arxiv.org/html/2510.23927v1#S4)复用有限外部账号时还检查同一交互对象是否碰到冲突身份，冲突则停止该路径。这里保留的是显式平台/时间条件、可审计绑定与冲突处理，不是声称任意渠道身份已被正确识别；canonical记录与各渠道view仍须可回查，异步等待不应伪装为已发送或已获确认。

对话持续更久也不批准更大执行权限。初始及周期人审、特殊动作待批可以限制部分effect，但regex与人审都可能遗漏，合成头像或常见姓名也不证明绝不涉及真人；跨端较长会话又受被迁移人口和观察时长选择影响，不能直接当迁移因果或普遍安全。账号/绑定维护、caption与多模态转换、全部模型/图片调用、代理与通信资源、人审和独立回归都计费，缓存后的语言模型月费不是总成本。身份、同意、真实effect或隐私边界不清时，保持渠道隔离、暂停迁移并交人工处理；这项退路不让persona一致、分析分类或局部伦理许可替代真实授权。

<!-- source-family:SF-2025-ARXIV-2510-23927 -->

### 长上下文从被动堆积演进为 Active Information Foraging

身份和权限确定后，才有资格决定下一步补什么。若示例任务还不知道哪个调用方设置了超时，缺口应被记成待查条件，而不是由摘要器补成一个合理猜测；检索、读文件和程序查询都是关闭缺口的可选动作。

把全部候选材料塞入 context 在容量充足时简单有效，但长任务中会同时增加噪声、成本和错误承诺。Agent 应维护显式 epistemic state：已知、未知、冲突与当前决策所需证据，再主动选择下一次读取或检索。这样 context acquisition 变成有预算的控制循环，而不是无界累积。

收益是把 token 花在决策缺口上；代价是 state estimator 可能错误地认为“已经知道”。每轮 acquisition 仍需记录遗漏风险和停止原因，低风险短文档则保留一次性加载。无法校准未知状态时，扩大检索或转人工比自信停止更安全。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07042:start -->
Context gathering 不应只把搜索历史压成摘要。Agent 要持有 predicate-based belief state，显式记录已满足条件、未解问题、证据来源和下一观察；programmatic exhaustion gate 只能根据重复查询、无新 predicate closure 与预算判断“继续搜索的边际价值耗尽”，不能把它升级为答案正确。这个状态减少重复搜索和 Context 膨胀，却依赖 extractor/schema 完整性；开放域或高风险中应扩大检索、保留 hard cap，并将 unresolved predicates 交给 verifier 或人工。`arXiv:2605.07042v1` 只支持作者框架和所测任务中的受限机制，exhaustion 不构成开放世界完备性证明。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07042:end -->

<!-- source-family:SF-SCOUT-ACTIVE-INFORMATION-FORAGING-FOR-LONG-TEXT-UNDERSTANDING-WITH-DECOU -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-14885:start -->
大语料 Agent 不应让 full-corpus shell 与 retriever二选一；retriever负责把候选拉入可持久 workspace，Agent只在局部 workspace做可组合 DCI，并让 context reset 保留 workspace state。

这里的 DCI（Direct Corpus Interaction）是用文件读取和 shell 检索直接检查原文，而不是只消费检索摘要。[DR-DCI 的具体分工](https://arxiv.org/html/2606.14885v1#S3)是：Agent 发出 `pull(query, topK)`，运行时检索、去重并把新文档落入 workspace；返回的排序预览只作导航，Agent 再用跨文件搜索定位线索、按偏移读取文件内证据。缺口未关闭时继续拉取，工作区随新材料扩展。这样，retriever 负责从大库缩小搜索范围，局部文件操作负责组合、核对候选，命中本身不升级为事实。

重置上下文时保留已落盘文档，但舍弃此前的对话与推理，让下一次尝试从同一工作区重新读证；它不补回未检索的材料，也不撤销外部副作用。代价包括检索、文件驻留、重读与重新 Prefill，单次有界读取也不等于工作区总量有硬上限。这是大库下的一条设计分支，不是所有任务的必选升级；语料很小或一次检索已足够时，直接加载或普通 RAG 更简单。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-14885:end -->

重置还必须分开“舍弃错误承诺”与“舍弃新取得的纠错证据”。模型先答对、后来跟随错误说法，再在fresh context答对，只说明不同history/措辞下的事实可访问性，不证明参数中的知识先丢失又恢复；应从同一次错误采纳事件独立分支，固定最终问题和执行条件，分别验继续错答、恢复、拒答与可信纠错。[受限历史对照](https://arxiv.org/html/2611.17763v1#S4)只在部分模型/选定事件上支持特定history替换收益；其reset后双问一致的策略虽减少错误坚持，却也丢掉真实纠错，在独立纠错panel上失败。因此不能只按较低false persistence批准清空历史或自一致答案：可核的新事实、原始来源与修订理由应在重置后重新取证，旧assistant承诺不能冒充它们。这是context恢复的验收要求，不是原论文已交付完整保真恢复器。全部分支、重读/Prefill、双核与真实纠错回归均计费；来源、正确更新或净质量不稳时，保完整可追溯记录、明确冲突/不确定性与人工核验，不以一次fresh成功或模型间平均收益签发通用可靠性。<!-- source-family:SF-2026-ARXIV-2611-17763 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-22906:start -->
修改超时逻辑时，只找到报错行，会漏掉谁设定期限、谁决定重试。[DeepDiscovery](https://arxiv.org/html/2606.22906v1)先缩小候选区域，再从锚点沿仓库结构扩展路径，记录实体为何入选。只需辨认调用关系时先给元数据；要判断分支是否吞掉超时，就得把相应实现提升为全文。工业代码库对照分别考查是否找齐标注实体和下游任务能否解决，前者不能保证后者。工程上可以让持久工作区按代码版本保存路径，当前窗口只装必要部分；若依赖缺失、版本变化或路径置信不足，重新扩大检索或局部探索。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-22906:end -->

压缩之外，还可以把长原文留在外部环境，由模型用程序选择、变换并回读片段。但“能访问超过窗口的输入”和“值得递归调用子模型”是两个不同判断：前者来自外置原文与选择接口，后者要看任务是否需要子调用完成局部语义处理，还是根模型用代码就能筛选、聚合。应对照同样可访问原文的 no-subcall 分支，而不只对照被窗口截断的普通调用；局部新证据中，某一模型在代码问答和文档查找上去掉子调用反而更好，在信息密集的分类/成对聚合任务上却从子调用受益，因此不能把 external access 的收益统一归因于 recursion。<!-- source-family:SF-2026-ARXIV-2512-24601 -->

这一选择还要绑定根/子模型、任务样本和 evaluator：不同 child 配置不是相同推理预算，API 费用均值也不能代替硬件成本或尾时延；同步子调用、返回失败与少数长轨迹会改变端到端代价。原文、代码、片段范围和调用 provenance 应保留为可重放依据，在子调用无增益、成本失控或验证失败时回退程序化读取与有限 Context，而不是默认继续递归。外部执行是否允许访问文件、联网或产生副作用，仍由 Tool 层的权限与执行器决定，长上下文接口不授予这些能力。

### 条件化机制分支与共存边界

明确缺口之后，还要在预算内选择一组能共同工作的材料。下面依次讨论集合去冗余、示例效用、位置及跨段依赖；它们优化的代理不同，不能因为某个分数更高就互相替代。成立条件、费用和反例与对应机制一起保留，章末 Review notes 只记录来源审阅边界。

固定输入预算时，逐项相关性排序还会反复选中同一类证据，却漏掉需要联合读取的部分。另一分支将memory记录、历史turn与tool结果放入共同候选池，以token估算作成本，用query相关性加权的集合覆盖目标选择工作集，再交给原Agent消费；独立selector拥有本次选取，不拥有改写原事实、撤销工具权限或永久删历史的权力。[受限facility-location对照](https://arxiv.org/html/2606.20047v1#S3)中，相近的证据recall仍可对应不同QA质量，较紧预算又可输给普通topK，因此embedding覆盖与去冗余不是答案可提取性或未来充分性的保证。候选粒度、embedding、query、token估算与预算须共同保存，顺序依赖和桥接证据仍需原文回读；不把有限候选上的代理优化称为全任务最优。编码、覆盖计算、选择及独立consumer评价都付费；预算、估算或任务支持不合时，保留简单topK/MMR、较完整历史和有界回读，不由短context或较高代理覆盖批准语义无损与净提速。
<!-- source-family:SF-2026-ARXIV-2606-20047 -->

选择器还可从任务轨迹学“下一步可能用到哪份原证据”，而不只优化静态相似度或集合覆盖：用离线标注的证据引用与后续公开action使用记录训练小ranker，部署按当前任务和最新观察重排可回读的细片段；较短的执行state只记进展与待办，不代替片段里的精确值。[CarryOn的受限接口](https://arxiv.org/html/2611.17808v1#S3)允许预测为next-use的片段临时加到基础工作集，更新无效时另多保近期交互。这里的未来标签只属训练监督，在线分数并非真实需求或完整证据的保证；block监督转到fragment、弱负标签与跨片关系都需consumer回归。基础字符预算也不是完整context硬上限：recent和临时扩展可超额，system、state与output还另占空间。应共同保存原archive/来源action、切分、selector版本、实际扩展/保留和state接受原因，独立核动作效果而不把自报done变回执。Teacher轨迹/标注、所有候选扫描与小模型求值、额外Prefill和真实任务回归都付费；预测、预算或效果不合时，保较完整近期记录、原证据回读与简单topK/固定窗口，不由少Actor调用或短载荷批准语义无损、硬总量和全链净省。<!-- source-family:SF-2026-ARXIV-2611-17808 -->

示例检索也可把特征相似与任务效用分两次估计：先聚类/裁剪出coreset，以其中带gold的样本为query，离线测完整support各demo的任务分；在线用当前query与coreset的关系插值这些分数，再从完整support取示例。[受限双检索分支](https://arxiv.org/html/2511.08977v1#S3)选择的并不只是coreset，也不是无监督免制备。相似人口能否支持效用插值须单验，distance/similarity转换及分母未闭处不补默认实现；语义更分散更不能凭Jensen推出普遍互信息优于随机。完整效用矩阵、gold制备/驻留、全support加权扫描与最终模型读取都计费，局部检索倍速不等全费不随库增长；支持、映射或任务质量失配时，保普通相似/随机示例、原context与独立结果核验，不由diversity或更高代理分数批准通用充分性和无幻觉。
<!-- source-family:SF-2025-ARXIV-2511-08977 -->

检索的失败例还可以只用于选择成功示范，而不直接把错误答案放进prompt：先保存同一模型在训练问题上答错的邻域，当前query分别找正例与错例，再以命中的错例检索另一份正例，最终交给consumer的仍是正确示范。[Negative ICL的受限对照](https://arxiv.org/html/2507.23211v1#S2)把失败诊断与可展示内容分开，不证明近邻错误具有同一原因或所有任务都受益。先聚类再拆train/test会暴露测试输入分布，增加demo也改变预算；错例producer、聚类/切分、两级索引、正例标签与最终载荷应共同保存，不能把错答案当事实。制错/判错、聚类检索、全部示范tokens与独立结果回归都付费；错误邻域、标签或净质量失配时，保普通正例相似检索、较少demo与独立验证，不由更多失败例批准通用推理提升。<!-- source-family:SF-2025-ARXIV-2507-23211 -->

示范选择还可以随执行state更新，而不只在任务开始检索一次：让小模型从当前history与候选轨迹提取可迁移知识描述，按其embedding相似选择成功轨迹，下一step重新决定工作集。[DICE的受限分支](https://arxiv.org/html/2507.23554v1#S2)给示例增加动态producer，但这份描述不是已识别因果变量，cosine也不是真实互信息。更紧的泛化上界不推出实际误差必更小，固定LLM容量亦不保证每示例信息量恒定；本次只采用局部检索接口，不继承一般改进定理。History边界、描述模型、库/标签、替换时钟与最终consumer须共同保存，全部描述、embedding、逐步检索和追加context均付费；错迁移或净效用不足时，保固定demo、简单相似检索和原state回读，不由“因果”名称批准示例充分或通用推理提升。<!-- source-family:SF-2025-ARXIV-2507-23554 -->

若候选不是外部事实，而是同题多次生成后拆出的reasoning片段，还可以把选取写成显式组合代理：每片段用二元变量表示保留与否，以频率、共现和embedding相似构造单项、成对或三元系数，求较低能量的子集，再将入选原片段交给LLM重新回答。[受限组合推理实验](https://arxiv.org/html/2510.24509v1)还在较低能样本中统计片段出现频率，用阈值或一个解决定输入；它选择的是给定能量/solver下常见的组合，不认证片段逻辑正确、必要或与真实世界一致。语义去重可能误并，N=20的同源采样也不构成独立事实；原轨迹/片段映射、统计人口、系数归一/截断、solver目标与最后consumer须共同留档。

优化更强不等代理更真，换求解器也必须先确认在解同一目标：原三元项向二次项的无辅助变量改写有反例，近似SA与原HUBO量子运行不构成等目标的量子优势。主表实际经典SA、有限量子结果与不同模型/额外合成调用须分账，局部NYCC及混合模型仍退步，无重复/CI不授稳定增益；低能值或高入选频率也不批准可解释性。全部多轨迹、拆解/embedding、各阶系数、经典/量子求解及其编译/控制/shot、重新注入和独立答案核验均计费；只估LLM侧电力而排QPU不能叫完整系统节能，TDP也不等本job电表。目标、支持或净预算失配时，保原答案、同预算self-consistency/投票、纯经典同目标与独立verifier，不由quantum名义或低能组合取得真值、安全与净效率权限。

<!-- source-family:SF-2025-ARXIV-2510-24509 -->

把内容选入Context后，放置还可以按有关联的块组，而不总是独立给每块排一个位置。一个受限做法先固定关键指令及其输出格式邻居，整体移动该组并改变组内先后，再与单块移动及中性邻居替换比较，以区分绝对位置和局部内容组合。[RAMPART的合成指令probe](https://arxiv.org/html/2606.04628v1#S3)中，关键块跟在两format块之后可改善部分位置，替换邻居后残余信号仍在；它不证明统一attention机制或所有任务的固定最优位置。这个分支增加分块、诊断调用、编排和回归成本，literal出现也不是实际任务完成；任务、模型或邻接内容改变时，应重验或保留简单固定排序/完整指令。未进入这次view的schema不等于executor撤权，授权仍由工具执行边界检查。<!-- source-family:SF-2026-ARXIV-2606-04628 -->

当检索内容用于改写下一份prompt，而非直接回答事实时，exemplar还可以按质量层次或不同评价轴组合，不必只取一个总分最高项。一条[受限对照构造分支](https://arxiv.org/html/2509.02093v1)从近邻中分别保留高/中/低层，或取各metric最佳，再让模型对照生成新提示；同一项可能赢多个轴，中层也不因被命名为anchor就保证防过拟合。标签若来自prompt-response pair，就不能静默变成prompt固有质量，更不能把complexity或verbosity均值当事实/安全真值。应保存query、原配对、各轴标签、retrieval/selection与最终prompt，再在明确的下游consumer上独立验收；较大k仍可能退步，同源judge和混样本数的消融不证明纯reasoning因果。标注、检索、全部refine/生成/judge和回归均付费；评价对象、标签或净收益不可靠时，保留原prompt、简单top-k/可信exemplar与独立任务测试，不让更高refinement分数取得事实或执行权限。

<!-- source-family:SF-2025-ARXIV-2509-02093 -->

### 从独立命中到有依赖的证据组合

集合覆盖处理冗余，但证据还可能依赖相邻话轮、桥接段落或特定读取顺序。下面的连续 span、多个读取路径、树聚合和关系图，是选择与交接依赖的替代分支，不是一条必然升级链；共同底线是保留原文顺序、来源与可回读入口。

例如历史依次写着“工单 T-42 用条款甲”“更正，刚才指的是 T-43”“T-42 的条款还没核实”。按工单号挑出第一、三句，只能看到一个表面冲突。中间那句虽然没写 T-42，却改变了第一句的指代。连续选段有机会连带取回这条更正；若更正隔了几百轮，保留整段就很昂贵，按指代关系回读可能更合算。无论检索顺序如何，交给读者时都得保留谁更正了哪一条，不能按相似度重新解释时间。

当历史中相邻 turns 共同表达证据时，孤立 top-K turn 还可能切断弱相关但保持连续性的上下文。一个替代分支预存 turn embeddings，到 query 到来时将 relevance 转为归一化 gain，选择若干 contiguous spans，再按原时间次序拼接；它不同于写时固定分段或持久 summary。[DyCP 的限定 span 对照](https://arxiv.org/html/2601.07994v1)支持这种 query-time working-set 选择，不授 turn 相邻即有真实依赖，也不改写原记录的 authority。展示算法先 append 再更新停止量，不能据其文字宣称每个已选 span 都过阈；零方差、耗尽与容量边界仍需实现核验。

无需额外 LLM 分段调用不等于免费：embedding、索引、span 检索与拼接仍占预算，多留低相关 turns 也会增加输入与等待。有限对照中 GPT-4.1 的 full history 已接近此分支，检索遗漏仍会丢掉完整历史可回答的证据；judge 分数及低相关 turn 移除实验不证明全局依赖因果或超长能力。短历史、已常驻工作集或检索不可靠时，保留完整 history、简单 top-K 与原文回读，按实际遗漏/成本选择，不由标称窗口更长或 pruning 更短推断普遍收益。<!-- source-family:SF-2026-ARXIV-2601-07994 -->

跨段证据还可以按多种读取顺序构造候选工作状态，而不是只选一份固定拼接：先从各chunk提问题相关证据与暂定答案，据此选择要回读的原段，再沿不同次序逐步更新状态；相同有序前缀复用已生成状态，被判无用的扩展则剪去该路径后续。[受限多视角读取分支](https://arxiv.org/html/2509.06436v1)缓存的是派生语义状态，不是decoder KV，也不证明不同次序已覆盖全部事实；cache须绑定query、原段/顺序、模型与prompt版本，不能以片段集合相同复用不同历史。摘要漏掉的线索会影响后续回读选择，当前无用的段也可能在之后出现桥接证据，故局部utility只拥有搜索proposal，不授无损剪枝。较长路径与跨worker多数都不认证真值，重排阅读也不改原文时序或来源；共享前缀和同模型状态还使候选相关。原实验仍有任务反退，更低None率只是更常作答，非幻觉减少。初次全段读取、全部路径/状态生成、utility、缓存驻留、最终聚合与独立原文核验均计费，局部省调用不等比顺读便宜。证据选择、顺序敏感或预算不可靠时，保原段引用、更宽回读、固定顺序/直接长窗和Unknown，不让被选摘要自行批准事实或完整理解。

<!-- source-family:SF-2025-ARXIV-2509-06436 -->

跨段读取也可以先规定一份派生的聚合顺序，而不枚举多种阅读路径：把原chunk解析成带标题、摘要和原文内容的子树，再按子树root的表示聚类、生成更高层摘要；回答时先在child节点提出局部理由与答案，再在sibling之间Reduce并逐级向上。[ToM的受限分支](https://arxiv.org/html/2511.00489v1)让非相邻段能通过共同父节点交接，却不把parser给出的父子关系当原文事实，也不使生成的confidence或共识成为独立证据。原span、派生节点/边、parser与summary版本、query及每次Map/Reduce输出应保可回读关系；这里组织的是本次consumer的工作状态，不是由结构树签发持久事实或工具权限。<!-- source-family:SF-2025-ARXIV-2511-00489 -->

查询前先按相似度缩到少量chunk可以降低建树费用，却也可能在聚合开始前丢掉低相关桥接证据；递归上行还会继承早期解析、摘要和局部回答的共同错。结构可解析与judge高分不认证语义保真，额外parser训练、embedding/聚类、摘要、各层生成及原文核验都须计费；同层并行也不免串行depth。有限QA比较同时改变候选数量、分块或原文可访问范围，不能将全部增益唯一归于树，也不由少调用认证更低总成本。层级、置信或净质量不足时，回读原段、扩大桥接支持，保留较浅/平面聚合或直接长窗与Unknown；事实冲突由原来源解决，不让更深Reduce替它裁决。<!-- source-family:SF-2025-ARXIV-2511-00489 -->

跨段工作集还可以按关系类型与方向选择，而不按相似度拼全历史或要求一棵聚合树：先保留sentence边界分chunk，在有限距离内提出因果、指称等关系边，当前chunk只读取有限入邻居的source片段与label，输出仍按原文顺序组装。[一条受限关系上下文分支](https://arxiv.org/html/2511.07230v1#S2)把选择图、可见内容与输出顺序分开；LLM标的因果边是条件化提案，不是真实因果证明，局部无边也不认证没有远依赖。完整原source允许回读后面的chunk，但不等在线前缀协议；source邻居不自动携带先前生成的target或术语状态，consumer要求复用前译法时还需显式交付该状态，不能靠prompt一句“与之前一致”补接口。须共同保存原span/carry、关系提案者/方向与窗口、预算/空邻居和解析失败、实际检索内容及独立target状态，避免重组重复或遗漏。全部分块、成对关系标注、图存储检索、重读prefill/生成与独立原文/术语回归均付费；关系、远依赖或净质量预算失配时，保原文回读、明确目标状态、较宽工作集/固定顺读与直接长窗，不由较高cohesion judge、关系图或较少调用批准完整记忆、全面保真和端到端净速。<!-- source-family:SF-2025-ARXIV-2511-07230 -->

### 让 Context Producer 学习，不让它接管事实

规则组装容易检查，适合来源稳定的任务；任务与执行器高度耦合时，也可训练 producer 提出更合用的提示或消息视图。但 producer 的训练成绩与本次材料真实、摘要充分、执行获准是不同问题，下面的优化分支仍须交还 runtime 验证。

Assembly 不一定只有检索或手写规则：也可以训练一个独立的 Context generator，为当前任务生成执行提示，同时冻结真正执行工具的 Agent。训练时先对同一任务取得成功与失败轨迹，用对比 reflection 形成监督样本，再以冻结执行器的结果奖励更新 generator；部署时生成的新提示进入本次 Context。这与检索历史 Memory 不同：经验主要改变 generator 参数，executor 的参数不随该训练更新，生成提示也不因此成为事实或授权。<!-- source-family:SF-2026-ARXIV-2604-07487 -->

这种分责让 Context 构造本身可以优化，却增加离线多轨迹采集、reflection、训练和每次调用的生成成本，并可能学到执行器或环境专属捷径。作者在 AppWorld 等任务中报告了受限收益，但没有包含 RL-only 的完整因子对照，也没有把额外轨迹与运行成本全部匹配，不能据此证明每一阶段必需或普遍比检索更省。任务或工具接口变化后，需要重新验证 generator—executor 配对；训练数据不足、需要严格来源可追溯性或执行器频繁更换时，固定 assembly、原文检索与已有 Memory 仍是合理路径。

连续编辑的 Context generator 还须看见部署时的中间状态，而不只学会从 seed 写出一次提示。一条受限分支从多轮编辑树抽取已修改的 instruction 与带正确答案、执行成绩的反馈，训练一次 edit；直接把编辑前已知的“不修改”成绩作奖励参照，而不再交给学习的 value 或组内归一化吸收。这个 action-independent baseline 不改变期望优化目标，也不保证方差必减；单次训练更不等于多轮累积收益最优。部署另保存各 context 及成绩并允许回访旧分支，避免必须沿最新错误 edit 继续，但搜索和提交仍由 Context owner 控制。[有限 SQL/选择题对照](https://arxiv.org/html/2603.18620v1)把固定 holdout 反复用于分支选择并报告最佳轮次，不能当未参与选择的最终泛化；editor 变强也不证明冻结的执行器胜过更强执行模型。初始轨迹、gold反馈、编辑器训练、每轮候选与多次执行评价均计费，冻结参数不消除指令污染或遗忘约束。反馈不可得、任务/执行器变更或净预算不足时，保留固定 assembly、已核 generator 与原文检索，并在未参与选择的任务上验收，不由自改提示批准事实或权限。<!-- source-family:SF-2026-ARXIV-2603-18620 -->

外部 generator 还可以在每次 tool observation 后维护运行中的 message view，而不只生成起始提示：按稳定 message IDs 提议保留、合并、改写或删除，冻结的 executor 再消费下一视图。[AdaCoM 的有限对照](https://arxiv.org/html/2605.30785v1)支持训练这种 manager，却也显示未经训练的编辑会退步，跨 executor 迁移受保真需求和摘要样式影响；同类任务的原始成绩接近，并不保证能消费相同 working memory。工程上仍须由 runtime 保护原始历史、约束和可回读引用，不允许 role 字段提升来源权限。每步 manager、训练与额外评价均付费，改写早期 prefix 还损失 KV reuse；较短输入或少量成功率改善不认证整轨迹更省。消费者、任务或预算改变时，重验 manager—executor 配对，保留 none、较完整原文和固定 assembly，而不把更激进压缩当普遍更可靠。<!-- source-family:SF-2026-ARXIV-2605-30785 -->

### Context Optimization 可以主动取证，但不能自行改变事实权威

在同一任务族反复执行、来源单元相对稳定时，还有一条离线分支：把 source documents 和 trajectory-derived insights 作为带 provenance 的可组合单元，在开发任务上用真实 rollout fitness 选择组合、删改或重组，再冻结为可复用的 Context 版本，而不是每次 query 都重新搜索。这里优化的是单元组合，refiner 只能提出一致性修订，不能认证 insight 为真；[受限组合搜索](https://arxiv.org/html/2602.16113v1)中，不加筛选地装入全部 skills 反而退步，跨模型迁移也不等于 model-agnostic 最优。开发样本、搜索/选择历史与最终上下文必须分开记录，并用未参与选择的任务核验；开发集与测试集的去重不充分时，不能把高 fitness 当泛化。离线 population rollout、标注/反馈与 refiner 调用都是成本；固定前缀可能便于缓存，但原实验没有认证端到端缓存收益，RAG 也可以保留稳定前缀。来源变动、分布漂移或预算不足时，回退普通检索、固定组装或人工材料，不由 Context 搜索替代参数训练或事实 owner。<!-- source-family:SF-2026-ARXIV-2602-16113 -->

把 Context 当作可优化状态，最初可以只在已有材料中改写、筛选和重排；当任务需要新近或小众知识时，这条封闭路径的上限由输入材料决定。更强的分支允许 optimizer 主动调用搜索与浏览工具，把“缺什么信息”转成受预算约束的 acquisition plan，再由 Context owner 验证来源、去重并提交新版本。模型生成的是候选 Context，不是事实本身，也不能借优化目标绕过 provenance 与授权。

主动取证能补齐静态 prompt 无法包含的知识，却引入错误查询、来源污染、工具成本和对开发集的过拟合；直接给顺序优化器增加工具在受限实验中甚至可能变差。低资源、来源稳定或无法可靠验收搜索结果时，应保留被动 Context、人工材料或固定 RAG。现有证据只支持 exact-v1 的任务、工具和模型设置，不证明跨模型迁移等于事实正确，也不证明参数更新可以被 Context 更新普遍替代。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13050 -->

### 候选资源要可寻址，调用类型仍须区分

Context候选还可先统一成可寻址资源：将数据、工具、历史和派生memory挂入namespace，由list/read/search等meta-action取得内容，再由Constructor、Updater与Evaluator选择、刷新和检查本次有界载荷。[Agentic File System](https://arxiv.org/html/2512.05470v1#S3)提供这份架构与两个示例，但文件式地址不使工具调用等同普通读，也不让manifest或模型Evaluator取得来源真值/执行权限。不可变history只是记录依据，mutable memory仍可继承错误；stream/refresh只影响未来合资格消费，不改已经读取的KV/隐状态。原文没有受控任务/性能表，不能把统一接口当高效、可扩展或安全已证。扫描/编码、summary、manifest维护、刷新和回读全部计费，应保资源类型、lineage、访问权限与view有效性；截断、摘要或来源失配时保原始记录回读与简单session assembly，不由everything-is-context批准内容可互换、无损和免费持续更新。
<!-- source-family:SF-2025-ARXIV-2512-05470 -->

## Context Serving 是派生视图生命周期

上面解决了本次选什么；若每轮都从头解析所有来源，重复探索本身又成为成本。Serving 把可重复工作制备为派生视图，但也把新鲜度、消费者兼容和失效责任带进 Context。这里管理的是本次消费合同，索引自身的构建与发布机制仍交给第76章。

复杂 Agent 不一定从原文临时组装每次 Context。以代码仓库为例，同一 commit 可以派生
lexical index、dense embeddings、symbol graph 与历史摘要；它们共享 source identity，
却有不同的物理布局、更新路径和查询语义。更一般地，可以把 Context production 写成：

```text
authoritative source version
→ build heterogeneous derived views
→ maintain each view under its own validity rule
→ route a request to compatible views
→ deliver bounded, source-linked context
```

关键不是把所有派生状态包装成一个“统一索引”，而是保留
**operation-specific validity boundary**。Lexical hit、semantic candidate、symbol location 与
prompt history 不是可互换结果；一次 edit 对它们造成的失效范围也不同。只有当 view
identity、source range、freshness status 和 supported operation 都可见时，runtime 才能安全
选择增量维护、复用或完整重建。

CodeNib 预印本把 repository context 作为 multi-view data system 来测量，支持了这一工程
方向；但其结果来自受控、静止 repository snapshots，尚未证明 concurrent publication、
multi-tenant recovery 或 learned online scheduling。因此这里沉淀的是派生视图与有效性边界，
不是对某个实现或性能数字的通用背书。

### 同一 History 中的对象也有不同有效期

源文件 revision 之外，用户任务边界、思考字段、数据定义和构建配置也会改变一份视图能否继续使用。先按对象的接口合同保留，再决定是否预计算；不能把所有中间文本都设成永久有效。

同一会话内的模型生成状态，也未必具有相同保留期：一个用户任务经过多次工具往返时，某些接口要求将此前返回的思考字段连同工具结果回传，下一用户问题开始时却移除旧思考、保留其他消息。[DeepSeek-V3.2正式发布的接口说明](https://www.deepseek.com/news/deepseek-v3-2/)给出这种条件分支；它不是所有模型通用的聊天格式，也不让生成的思考取得事实或执行权限。Runtime应分别记录用户任务边界、工具调用/结果关联和模型版本要求，按该合同组装下一视图，而非统一清空全部中间状态或把思考永久搬入Memory。保留会增加token、prefill与cache成本，错误删除或兼容组件改写字段也可能打断继续过程；接口/任务边界不明确时，保原始消息与有版本的官方序列，回到已支持的工具模式或显式新任务，不由更长思考批准可靠性与跨任务复用。

<!-- source-family:SF-DEEPSEEK-V32-20251201-CONTEXT -->

对数据表，schema 与查询历史在命名稳定、表语义简单时足以导航，却不一定保留生成数据的过滤条件、粒度和更新逻辑。另一条派生视图分支从生产代码抽取这些语义，将它们与表使用信息、人工说明一起离线归一化，再让请求检索相关定义；无定义或视图陈旧时，回到已授权的实时数据与元数据查询。代码说明回答的是“如何构造”，live observation 回答的是“当前是什么”，用户纠错则可以提出需确认保存的持久 Memory；三者不能在一次摘要中获得同等事实与写入权威。<!-- source-family:SF-2026-OPENAI-INHOUSE-DATA-AGENT -->

预计算把重复语义探索移出请求路径，也增加代码抽取、离线刷新、存储与stale-view风险；静态代码理解不证明生产执行和数据 freshness。[内部数据Agent的公开工程说明](https://openai.com/index/inside-our-in-house-data-agent/)支持这条工作流实例，却未以受控消融证明各层的独立收益或通用正确性。生产逻辑难以恢复、权限不足或新数据与旧定义冲突时，应回读原代码、补实时检查或转人工；小语料与低复用任务仍可直接查询，不让自动丰富的Context代替原数据证据、索引发布或Memory提交。

仓库视图还可以以实际构建与测试产物为依据，而不是让模型仅从文件名推断架构：将 buildable components、只编排其他目标的 aggregators、runners 与 tests 分成不同节点，依赖引用绑定来源文件或构建 call stack，并与 repository revision、build configuration 一起生成可追溯的结构图。缺失来源、断引用或不允许的循环应显式失败，无法可靠恢复的字段保留 Unknown，而不是由模型补成事实。它提供的是 build/test 层的派生地图，不替代代码内部语义、真实构建执行或完整测试验收。<!-- source-family:SF-2026-ARXIV-2601-10112 -->

这种视图用 extractor、schema 校验和更新维护成本减少重复结构探索，但“图中已有事实”仍不保证 Agent 完成正确遍历。[SPADE 的受限评价](https://arxiv.org/html/2601.10112v1)中，少数原本答对的依赖问题反而因浅层读取退步；CMake 自动提取与其他构建系统的手工图不能合成全自动覆盖，七个合成仓库加一个真实仓库的结构 QA 也不是修 bug 的生产提效。预构图成本未计入 QA 时延，重复次数又不足精确估计整体收益。配置漂移、未知边或多跳依赖遗漏时，应重新取构建证据并用显式 closure 查询，必要时回到源文件与工具探索，不能让短 JSON 视图自签完整性。

### 预先生产只移动工作时点，不免除总账

派生 Context 也不一定等 query 到达后才生产。连续视频、日志或长会话可以在后台将 recent native evidence
压成带时间范围的 provisional summaries，让前台请求只消费当前 buffer 与已生成视图：

```text
continuous observations
-> bounded native-evidence buffer
-> proactive derived context updates
-> query arrives
-> foreground assembly and answer
```

这会把 response-path latency 前移成 always-on compute，而不是减少总工作。无 query 时的浪费、background/
foreground interference、buffer backpressure、summary hallucination 与 FIFO error accumulation 都进入资源合同；
`query-to-answer latency` 必须与 total tokens、compute、energy 和 capacity 分开报告。Video Streaming Thinking 的
实验只支持在其视频问答设置中可以这样隐藏 query 后工作，不证明 textual memory 能替代原始 frames，也不证明
通用 serving 更省。Query 稀疏、需要回看全局证据或 compute-sensitive 时，post-query global reasoning 仍合理；
proactive path 只有在 source time range、derived-state revision、correction/replay 和 scheduler priority 明确时成立。

### 读取顺序决定派生状态能影响哪里

对因果模型，后追加的信息不能回头改变已经计算过的前缀表示。因此“留一份总结”“在原文前放总结再重读”和“在后部重复原文片段”并非相同操作，收益、额外计算与 cache 身份要分别验收。

Derived state 是否存在还不够；对 causal model，**它进入 Context 的顺序**决定能否改变原文的表示。若第一遍读取
长上下文后才得到 task state 或 reasoning trace，把它追加成 `[x,T,q]` 只能影响后续 token，不能重写已经形成的
`x` 表示；在一次 fresh pass 中改成 `[T,x,q]`，则可让 `T` 作为不完美的条件状态指导模型重新读取 `x`。这里
query `q` 在两条路径中都位于末尾，比较的是 state 相对 long context 的前后次序，不是把历史计算放到 query 之后。

Fresh reread 用额外完整 pass、trace tokens 与 latency 换取 order-aware contextualization，也会失去普通多轮场景的
prefix KV reuse。`T` 仍是 model-generated derived claim，必须绑定来源 pass、模型与截断规则，错误 trace 不能覆盖
原始证据；接口不暴露可复用 state、任务很短或 cache reuse 更重要时，单次 `[x,q]`、普通 retrieval 或局部回读仍
更合理。[Trace-as-State 的 matched order evidence](https://arxiv.org/html/2609.02702v1)只覆盖三类长上下文任务和
一次 fresh second pass，未验证 multi-round Agent，不能外推成任意 Transformer 或交互任务的复杂度保证。

额外读取也可保留原prompt，只把选中的原文子序列追加到后面，而不先删除未选内容或重算一次全context：由目标模型的next-token loss训练早层gate，选择值得重复的位置，必要时连同邻窗重放。[受限选择性重复分支](https://arxiv.org/html/2607.01792v1#S3)改变的是后部副本能读取的前缀与额外计算人口，不是修复原位置已形成的表示，也没有取得新外部证据。NLL/surprise只给候选utility，不认证关键事实、答案正确或未选内容无用；gate还随目标模型另训。相对完整repeat可少付token，但相对不repeat仍增加工作，KV/FLOP代理也不能替完整墙钟；部分任务或压缩基线仍可更好。原文/副本位置、gate版本、窗口与全部制备/前向/输出回归都计费，未选部分仍保原始来源；质量、位置或净预算失配时，保单遍原prompt、较短可信重读或完整freshpass，不由保原文、少重复或较低NLL批准无损与免费长上下文。
<!-- source-family:SF-2026-ARXIV-2607-01792 -->

还要分开“本次生成推理”和“把旧推理留在下次Context”：在历史已足够精确重建state的[受限文件任务](https://arxiv.org/html/2610.25760v1#S3)中，移除旧thought但仍生成当前thought，守lock规则可近似保留，而某模型的最终任务成功仍受旧thought保留影响。此比较没有匹配当前计算量；保留还会改变后续写多少reasoning，不能简化成旧推理无价值。固定history时，等长filler、另一history的流畅reasoning与准确state table都不复现自产reasoning的全部行动效果；交换counterfactual reasoning又可让action跟随错误结论，说明可见状态和执行消费需分别验收，而非自产thought获得事实权。高probe读出或state问答不证明action使用同一路径，oracletable也会改变prompt与尝试分母。生成、保留、状态重建及独立执行检查都计费；trace与原观察冲突、保留预算不足或规则违反无法核实时，保留原history/可信state replay和执行前确定性gate，不以可读state或一份连贯计划替代真实约束。<!-- source-family:SF-2026-ARXIV-2610-25760 -->

### 显式 Read/Write/Hide 控制可见性，不控制原证删除

当模型可以主动 `writeContext`、`readContext` 或 `deleteContext` 时，Context 从一次性 prompt 又演进成
显式受控的 working state。模型可以把长 observation 压成 notes、暂时移出当前窗口并按需回读，从而让
attention budget 与 durable source 分离：

```text
authoritative observation
→ model proposes context write / read / hide
→ runtime validates operation and records source links
→ assemble a bounded visible view
→ restore raw evidence on demand or audit
```

这里 `deleteContext` 默认只能改变当前可见视图，不等于删除原始 artifact、Memory 或审计记录；model note 也是
derived claim，不是新的 authoritative fact。它以额外 tool calls、state machine、summary drift 和 provenance
管理换取更细的 attention control。短任务和高保真要求下，直接保留原文仍合理；显式 state tools 只有在 source
link、visibility scope、lease、rollback 与 durable-delete policy 分开时才不会把“忘记看见”误写成“已经遗忘”。

交互轨迹还可按消费时间分配两种推理记录，而不把每步长分析永久塞回context：当前步在真实observation上生成较长解释，再给一份较短可执行计划；后续history保留短计划与实际observation/action，长解释只服务当步。这样减少重读自身叙述，却可能丢掉后来才有用的条件；短计划是模型派生状态，不是真实执行日志或充分历史，不能连原始动作与观察一起静默删除。

[BPO的受限交互对照](https://arxiv.org/html/2508.03018v1)以teacher四元组、课程与成功轨迹rejection-SFT适配这条接口，不是直接policy-gradient，也不说明生成短计划已取得正确过程监督。应分账当前长分析、历史短计划、真实环境反馈及训练筛选，分别验长程成功和原始证据可回读性；约5.5倍的局部输出长度差不是整pipeline数量级省费。全部teacher/失败探索、课程和训练、当前长分析与历史读取均计费；压缩或任务支持不足时，保较完整原始history、较短episode和必要回读，不由成功筛选授无噪声过程或长期记忆。<!-- source-family:SF-2025-ARXIV-2508-03018 -->

### 视觉 Artifact：持久存在不等于进入本次可见上下文

文本工具结果通常还能以摘要和引用表示；crop、mask、overlay 等中间视觉证据却不能把像素完整线性化为文字。
将每张生成图像自动追加到后续请求，在短轨迹里最简单，也让模型始终看得到它；轨迹变长后则重复支付视觉 token，
旧图还可能淹没当前需要比较的细节。相反，只把图像存成文件而不提供可寻址入口，模型又无法主动找回它。
可把这两种状态分开：工具生成的图像进入带稳定 ID、来源与父子关系的 artifact ledger；Context renderer 只把
被显式选入有界 active slots 的像素载荷编入下一次请求。生成图像退出 slot 后可驱逐其 inline payload；
原始输入和文件按各自保留策略继续可回读，因而“看不见”不等于“证据不存在”。这将视觉证据生产交给工具、可见性选择交给
Agent policy、身份和恢复交给 runtime，而不是让一次 tool observation 自动决定永久上下文占用。

有界可见集主要控制重复注入成本，不保证模型会选对或正确解释图像；选择错误可让原本答对的请求退化，
工具和多轮调用也可能比单次 VLM 回答更贵。短任务、图像很少或不信任模型选择时，append-only 仍是合理基线。
一项 static-image sandbox 实验的 compiler-matched 对照支持“有界保留”降低 token 用量，但同为两个可见槽时，
显式选择相对自动保留最近两图的准确率差异未达显著；其本地延迟只限论文披露的单并发推理设置，
不能推广到视频或生产 SLO。<!-- source-family:SF-2026-ARXIV-2609-24362 -->

有时用户不是要分析整张图，而是要从当前画面选出“下面的那一个”。若上游已识别出文字、实体及其边框，可以把屏幕区域按位置排成带行分隔的文本，并标出要消解的候选。[ReALM](https://arxiv.org/html/2403.20329v1#S5.SS3.SSS2)用这种局部表示让语言模型结合类别、邻近文字和布局选择实体，而不必把每一像素送入消解器。代价是依赖上游识别和排版：漏掉的实体、被拉平的布局和识别错误不会由模型补成当前界面事实。作者测的是预先给定实体下的消解，不是界面动作成功。工程上可让模型只返回本次画面快照中的候选 ID，仍由 runtime 检查快照、目标和操作资格；引用过期、候选缺失或歧义过大时，回读原图或请用户确认，不把消解结果当作执行授权。<!-- source-family:SF-2024-ARXIV-2403-20329 -->

多图推理还可以把全局计划与局部像素读取分开：manager 保存原问题、跨图计划、worker 的最终结论及 crop handle，每次 worker 只读一张指定图与所选技能，私有历史不回灌全局。这样避免所有图片、技能和试探过程反复挤进同一窗口；但最终一句结论是有损摘要，crop 和原图必须能回读，manager 没看过的像素不能因收到流畅结论就变成独立事实。<!-- source-family:SF-2026-ARXIV-2605-04304 -->

这将部分 context 压力换成任务分解、路由、裁剪和额外调用；局部窗口的峰值不是整条轨迹的总 tokens、费用或延迟。受限图表对照在更长多步任务上受益，简单单图任务不一定优于直接读图；错误裁剪会丢全局约束，技能库和摘要也可能遗漏。任务短、全局关系难以拆分或费用不合算时，保留完整图/直接 VLM；局部结论冲突则回读原图和相关 crop，而不是让层级结构自己认证正确。

#### 局部咨询、分支与按需重看

像素工作集还受局部观察与全局计划的分工影响。局部 worker 或临时分支可以少读材料，但返回摘要必须能追到实际看过的图像；示例、参考录像和当前界面也不能共享一个未经验证的状态身份。

程序性视觉参考还可以先在临时 branch 中解释，而不把全部截图直接追加给主 Agent：将 skill 拆成带文字状态卡的多个视图，先根据 live observation、近期历史与状态卡选择必要参考图，再在局部窗口对齐当前状态，输出是否适用、子目标、建议计划、禁做事项与验证提示。主路径消费这份结构化 guidance，再决定本次动作；参考图不是当前界面的坐标真值，branch 也只是上下文分工，不自动构成权限或安全隔离。[MMSkills 的有限对照](https://arxiv.org/html/2605.13527v1)支持把“参考表达—当前对齐—主路径决策”分开，直接注入完整参考可能过度锚定，咨询本身也会误解状态、遗漏 coverage 或生成错误步骤。多视图、咨询调用、图像编码、技能构建与完整轨迹都计费，主路径少几步不等端到端更省；覆盖不足、grounding 或预算失配时，回读当前画面、保留纯文本 skill/直接 VLM 与独立结果核验，不让历史成功示例或流畅计划取得本次执行权。<!-- source-family:SF-2026-ARXIV-2605-13527 -->

临时工作还可以沿同一agent的prefix分叉，而不另开一份完整角色历史：branch共享进入前的上下文，在局部展开工具与推理，return时只把摘要接回主路径，并将私有KV回滚到分叉边界。[受限上下文折叠分支](https://arxiv.org/html/2510.11967v1#S3)将长期可见状态与局部计算分开，不等于并行多agent、任意嵌套或已撤销外部动作。分叉revision、原轨迹/工具结果、返回摘要及KV位置须共同保存；摘要可能丢依赖，scope judge只检查给定prompt与return也不认证全部trace正确。训练完整trajectory与压缩奖励仍支付私有生成，峰值窗口与理论累计预算不是已省总tokens；工具调用还可明显增加，训练只计main rollout的时间不代全流程。跨分支事实冲突、摘要不足或费用失配时，回读私有原记录、扩大返回支持或保完整单路径，不由KV回滚、较短主窗口和更长可生成轨迹批准执行撤销、事实保持与净加速。

<!-- source-family:SF-2025-ARXIV-2510-11967 -->

检索到语义相近的示例，还不等于它能直接装入当前工作集：示例中的对象、关系和步骤可能属于另一份结构。可先按语义召回，再分别构造来源示例与当前输入的关系图，以映射和结构重写提出适配后的示例，最后装配给回答模型。[这一受限上下文分支](https://arxiv.org/html/2510.04560v1#S3)把“找什么”与“怎样适配到此刻”分开，但图来自模型/工具提案，结构相似不认证事实、步骤可执行或语义保持；找对示例、甚至能反思仍可能答错。原示例、两份图、映射和改写版本应连同可见输入保存，不能让重写文本取得当前观测真值；union式添加与重embedding也不是完整delete、一致性或状态事务。固定语义检索下的结构消融可以给局部支持，检索消融若同时关闭重写则不能独占检索的因果；按被测模型选困难题和同源支持人口亦不等线上分布。全部支持样本制备、索引/embedding、图抽取/对齐、重写、最终推理与独立答案核验均计费；局部额外tokens和秒数不是全链SLO。对应关系、事实或净预算不稳时，保可信原示例、较窄直接上下文与真实输入回读，不由匹配到示例或更复杂图批准通用推理、记忆正确和执行安全。

<!-- source-family:SF-2025-ARXIV-2510-04560 -->

来源若只有操作录像而没有动作日志，还要先生产候选示范，不能直接把画面变化当已知操作。可由相邻帧反推动作类型、目标和时间范围，再对连续片段按首末观察重标一个可能完成的子目标，形成带原帧入口的局部示范库；[受限视频指导分支](https://arxiv.org/html/2511.04137v1#S3)随后先按子目标缩小候选，再结合当前画面、示范起点与动作选择零或一条指导，仍适用时沿用，偏离时重选。这把观测到的流程转成可复用context，而不更新主模型参数；推断动作、模型自判完成和本次真实执行仍是三种证据，稀采样、合并与过滤可能漏掉必要等待或误认操作，hindsight子目标也不获得用户目标权。保留原视频/帧范围、派生动作和子目标版本，按当前UI与实际结果重新ground，不能照搬历史坐标。枚举连续片段可产生平方级候选，检索、转写/编码、标签与过滤、逐步选择/读取及全部执行验证都计费；有限基准的成功率或较少完成步不证明分段、选择各自因果，也不代表总墙钟更省。平台版本、动作支持或预算不合时，回读当前界面，保较窄原示范/文本指导或不用示范，不让自动造库、自洽筛选或历史成功替当前结果签字。

<!-- source-family:SF-2025-ARXIV-2511-04137 -->

面对长视频，可见集还可以按原始时间范围组织，而不预先把整段证据压成 captions：每次读取声明子问题、起止区间、采样率和帧预算，先稀疏扫描定位候选，再对同一区间加密重看，或把多个区间按各自密度拼到一次观察中。返回的描述与实体表仍是派生状态，应保留时间 anchors、所见帧与原视频恢复入口；重新观察提供另一份读取，不自动消除 Observer 或记忆更新的错误。<!-- source-family:SF-2026-ARXIV-2603-24558 -->

这个接口把预算从全视频预处理移到按需多轮取证，同时增加视频解码、Observer、Reasoner、实体维护与重读费用。[受限长视频对照](https://arxiv.org/html/2603.24558v1)中，较弱的计划器可能损伤强 Observer，单次大上下文更快，预建索引则可能用更高前置成本换更高精度或多 query 复用；峰值 context 和总 tokens 不能互代完整时延。时间对齐、实体引用或收益不可靠时，应回读原帧、限制轮次并保留均匀采样/静态 captions 或人工核验，不把重复的派生描述当独立事实确认。

#### 换成像素、Soft Tokens 或分层读取时，消费者也变了

下面不是新的证据来源，而是旧 observation 的表示分支。原文渲染成图像、编码为 soft tokens，或只在早层完整读取，都改变了 consumer 的读取合同；压缩率只能说明载荷变化，不能代替动作结果回归。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-14029:start -->
派生视觉接口不只用于原生图像，也能承载旧文本 observation：逐项渲染较老的工具结果，actions 与近期 observation 仍保留文本，而不是将全部历史改成像素。它改变 consumer 的输入接口，不改变证据身份；搜索服务已生成的摘要，渲染后仍是摘要，不会恢复成原网站事实。原文本、引用与恢复入口仍须保留，stale/fresh 分界与表示选择共同决定当前可见视图。

POINTS-Seeker exact-v1 需要训练 consumer 适应混合表示，并支付渲染、图像编码与原文恢复成本；有限对照中全部转图像反而较差，token 减少不能直接外推为端到端时延或证据无损。长轨迹与模型、任务变化须重测；短轨迹、逐字协议或适配不足时，直接携带文本仍合理。这是与 active slots 并行的表示分支，不是删除原始 artifact 的授权。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-14029:end -->

视图改成像素后，重复生成它也可能成为开销。可按 episode 缓存 normalized segment 的渲染图块，每轮依原历史次序拼接，再由 compression tool 决定下一视图的像素密度；cache key 还须绑定 renderer/style 身份，不能仅因文字相同复用不兼容图块。这只省去重复渲染：整段拼接、resize、图像编码和 decoder KV 仍分别产生费用，原文与可恢复引用也仍需保留。策略改变的是 consumer 的下一次可见视图，不是删除源记录的权限。

任务成功后才给压缩奖励，也不能保证策略不会过度压缩。AgentOCR 的受限对照中，更频繁注入该奖励可大幅降低成功率，某些任务的文本基线仍更强；论文正文与伪码对注入间隔的计数口径不同，不宜照抄为通用执行规则。Render 时间和视觉 token 节省不能替代完整轨迹费用，episode 图块缓存仍会增长，字体与布局变化也未充分检验。重复片段少、逐字证据重要或质量回归时，固定保守密度、近期文本和完整文本路径仍是合理退路。<!-- source-family:SF-2026-ARXIV-2601-04786 -->

旧tool observation也可压成soft tokens而不是图像，保留native tool envelope、assistant actions与近期原文本；这只是读取接口，逐字工具参数仍应回读原source。训练同一个adapted decoder读compressed view时，还需另在full-text view对原base分布作anchor：前一项教新表示读取，后一项限制旧接口行为漂移，不能由重建loss好推出工具策略没变。两个view按assistant-token身份而非压缩后的绝对位置对齐；若只缓存top logits与一个tail bucket，约束的是粗化分布，不是全部tail行为。

[受限latent-observation对照](https://arxiv.org/html/2609.31430v1)中，更好literal recall或更强teacher仍可能降低任务成功，默认近期窗口也比uncompressed base退步。扩大硬文本窗口改变quality、encoder驻留和KV预算；observation由text移成soft时还会使旧prefix从变更点失效，encoder缓存与decoder prefix复用要分别计账。受限窗口/并发优势相对同adapted fulltext，且排去最后长任务tail，不能叫全轨迹总成本或可靠性保证。Anchor是软约束而非task certificate；无足够behavior回归、原文可完整驻留或必须逐字时，保留原base/fulltext、较大近期窗口和可恢复source，再按实际task/latency预算选择。<!-- source-family:SF-2026-ARXIV-2609-31430 -->

压缩也可以保持原decoder不变，而改变哪些旧observation继续进入后续层：先让完整输入通过hybrid模型的早期recurrent层，再按state innovation与片段端点覆盖选择token，后续层只消费保留视图。[ASTC的受限分支](https://arxiv.org/html/2610.41291v1)保护原生tool envelope、动作和近期原文，并在cast后限制保留池；它不训练soft-token reader，也不把早层状态当作逐字可恢复证据。完整早层与较短的后层cache必须分别计账，state变化大的token未必是下一动作所需的token。

这种分层消费换来trajectory divergence与模型依赖，单步强制commit的质量不认证自主长轨迹。DKV、attention pairs与生成工作量是解析核算，不是实测GPU算子或端到端延迟；跨模型质量亦有反侧。选择器、完整早层、状态驻留和回读source均付费；质量或原生结构不合时，保留full context、近期硬窗口及原文，不由压缩率签发无损、净提速或任意hybrid兼容。<!-- source-family:SF-2026-ARXIV-2610-41291 -->

分层读取还可以在训练时直接教动作消费者适应缺失历史视觉，而不只部署时挑token：完整输入先通过前k层，之后丢弃历史图像位置、保当前图像、goal和历史动作；同参数模型另读full view，以动作分布一致性约束compressed view。[SimpAgent的受限分支](https://arxiv.org/html/2507.03730v1#S4)改变的是后层可见支持和训练人口，随机矩形mask仅训练增强，不是推理中已识别无关元素的pruner。原印式负KL符号未闭，这里只采用文字规定的一致性分责，不补可执行loss。只drop和drop加consistency仍有质量反退，训练mask贡献不能全归压缩，单步SR也不是整任务安全。完整早层、双支训练/视觉编码、后层cache和原文回读均计费，27%推理FLOPs下降不代表全轨迹墙钟；历史证据、模型或质量失配时，保full view/较短压缩窗口和可恢复source，不由少视觉位置批准语义充分与免费runtime。
<!-- source-family:SF-2025-ARXIV-2507-03730 -->

### 标签和示例池的更新必须另列事件

Context 也可能成为可迭代的 derived state，而不是一次 assembly 的只读结果。多模态 in-context
classification 的一个实验性分支，固定未标注 demonstrations，维护一组 pseudo-label，并用 leave-one-out
方式反复重标：

```text
source-linked demonstrations
→ initialize derived labels
→ hide one label and infer it from the others
→ update a versioned label vector
→ stop by bounded iterations / stability check
```

它把上下文选择推进到 self-conditioned refinement，却会放大早期错标，可能收敛到语义一致但任务错误的
fixed point，并以 `O(iterations × demonstrations)` 的 model calls 换取修正机会。原始 demonstrations 仍是
authority，pseudo-label vector 只是可丢弃视图；真实 label、Memory 或 source artifact 不能被它覆盖。CIRCLE
只在其 open-world multimodal ICL 设置中支持该机制，不证明 LMM 普遍优于 VLM 或迭代一定提高真实 taxonomy。

示例工作集也可以沿请求流扩展，而不更新学生权重：先以学生输出entropy决定是否检索已有demo，仍不确定时异步请求教师标注，将通过筛选的示例写入pool供后续请求使用；当前回答与未来pool更新因此是两个不同事件。[ICD的受限多模态对照](https://arxiv.org/html/2510.18117v1)用多次教师一致和跨模态匹配筛选，但一致/相似与低entropy均不是真实正确率，不能把稍后得到的教师答案说成本次回答已被纠正。应保存示例来源、教师/encoder版本、可见请求次序、写入资格与失效条件；pool会继承错标和漂移，检索、demo prefill、教师多次调用及驻留均计费。无参数更新不等零蒸馏成本，碳排proxy也不是完整服务实测；示例失配或预算不足时，隔离派生pool、保可信固定demo与原学生/显式教师路径，独立验收当前答案。

<!-- source-family:SF-2025-ARXIV-2510-18117 -->

### Semantic Policy 与 Recoverable Bookkeeping 应分 Owner

短 research loop 把 candidate、已读证据、importance、verification 和 budget 全留在 transcript 中，透明但会随
horizon 溢出。更长 search 可以让 policy 只决定 search/read/curate/verify/stop，把候选池、全文 store、证据图、
verification cache 与 renderer degradation 交给 harness：

```text
policy-owned semantic action
→ harness updates versioned working state
→ bounded renderer builds the next Context
→ raw evidence remains dereferenceable
→ crash/replay restores bookkeeping without inventing decisions
```

这降低模型做 bookkeeping 的负担，却使 schema、renderer、eviction、cache freshness 和 train/eval/serve interface
成为行为合同。Full transcript 在短任务和最高透明度要求下仍合理；deterministic top-k 在单跳与紧 SLO 下更稳。
Harness-1 的作者实验支持固定模型会因 interface 改变而改变可用能力，但 component ablation 未重训、verifier/
compression 也会错，因此不能把 harness gain 归因成模型能力提升。

当policy本身还在训练，harness也可以成为需配对验收的程序，而不只是一份固定prompt：保留完整typed交互record，由独立程序把它渲染成有限history，再由条件程序提出当前guidance。[一条受限训练分支](https://arxiv.org/html/2611.18533v1#S3)先在basepolicy前拟合并固定compression，再让steering随policy更新；视图压缩不删除底层record，指导提案也不取得额外行动权限。把新trigger重放到旧rollout，只能发现可检测事件的历史趋势，不是旧policy在新harness下的反事实收益；仍须在当前冻结policy下用新rollout比较候选。重复小gate上的更高分会受选择偏差影响，不认证真实单调改进，更不能把十次同checkpoint评价当独立重训。Policy、renderer/steering版本、record来源与可回读性、context预算及gate人口应共同保存，全部creator/judge、编译修复、历史扫描和新rollout计费；支持、完整费用或权限不合时，保固定已验harness、完整/保守history与原policy，不由程序确定性、少LM压缩调用或较短最终prompt批准保义、prefixcache稳定和服务净速。<!-- source-family:SF-2026-ARXIV-2611-18533 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07134:start -->
Web Agent 若把完整 DOM/AXTree 平铺进 Context，短页面上最透明；页面变长后，逐元素截断会切断导航、表单、内容区等功能关系，使 token 仍在却失去可操作结构。一个有界分支先按功能区域组织可交互元素，再增量维护 PageDigest：policy 根据当前目标请求区域，renderer 生成下一轮 view，原始 AXTree/DOM 继续作为可回读 authority，而摘要不能自行发明控件状态。

这减少无关元素占用，却新增 region segmentation、digest freshness、跨页 identity 与隐藏元素遗漏。作者证据只支持其网页任务、浏览器表示和 evaluator，不证明功能区域在所有站点稳定。页面短、结构异常、无障碍树缺失或关键控件无法定位时，应回退 `view_all`、完整重新观察或直接读取原始树；任何外部副作用仍需 Tool/Workflow 层单独批准。<!-- source-family:SF-2026-ARXIV-2605-07134 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-07134:end -->

## Context Compression 的损失

来源、视图和消费者区分之后，才可以问“哪些状态允许不再原样进入下一轮”。同一条超时任务中，旧日志可摘要，“不要改变重试次数”、当前代码 revision 和未完成测试却不能只剩一句语义相近的概括。先声明损失合同，再选择抽取、改写、软表示或外置回读。

Summary、extractive compression 和 structured state 都可减少 token。压缩函数可写为：

```text
C'_t = compress(C_t, task, budget)
```

目标不是最短，而是保留对未来决策充分的信息。摘要可能丢失 exception、否定、数字和 provenance；递归摘要还会累积漂移。

计划还在，为什么任务仍然接不上？假设计划写着“检查重试”，用户已规定不改次数，刚才的工具查到当前值为三。只把计划补回来，模型仍不知道检查到了哪一步。若工作流已可靠注入最新目标，就让旧记忆作为带时间的历史材料，不得用它改写当前目标；验证时固定现场，只增删那条要求改成五次的旧记忆，比较实际入窗材料、最终差异和测试结果。动作和观察缺失时，先查记录再继续。

[配对回放研究 §3、§8](https://arxiv.org/html/2606.22953v1#S8)先固定轨迹比较有无计划时的隐藏表示，再另测执行。Llama-3.1-70B 在 30 个 ALFWorld 任务上每种策略各跑五次、每次至多 20 步；只保留系统提示与最近四条消息，相比不驱逐，成功率从 56.7% 降至 22.0%。在这个短窗口上固定保留计划或按探针重注，都未显著挽回损失。驱逐也带走了动作与观察，不能把全部差额归因于计划遗失，更不能把探针读数当成任务进度。<!-- body-source:SF-2026-ARXIV-2606-22953 -->

### Context Compression 要保留未来更新所需的区别

只以“压缩后仍能回答当前问题”作为目标，在一次性问答中合理；长期 Agent 还会收到新 observation、纠错和目标变化，当前不重要的区别可能成为下一步更新的必要条件。压缩器因此要同时提交 current-answer sufficiency 与 future-update preservation：保留可恢复引用、未决分支和会改变后续 belief/action 的 distinctions，而不是把所有当下未使用的信息合并。<!-- source-family:SF-2026-ARXIV-2609-20045 -->

可以用两段历史检验这种区别。第一段里，T-42 的两项检查只剩甲未通过；第二段只剩乙未通过。问“现在能提交吗”，都可压成“不能”。下一轮同样收到“甲已通过”，第一段已满足两项条件，第二段仍缺乙。若交接时只剩“不能”，后继模型收到的输入完全相同，无法可靠地做出两个不同判断。保留未通过项的标识和检查版本就能处理这类更新；若还要解释当初为何未过，则需另留可回读的证据。

保留未来可用性会降低压缩率，也无法穷举未知问题。作者结果只支持其任务和 future-query construction；高风险或未来需求不可建模时，应保留原始 archive、可逆摘要和按需回读，压缩视图不能取得事实 owner。

未来可用性还需要单独的评价人口：把压缩时已知的问题与未展示的后续问题分开，在实际保留 token 数相同下加入 random deletion 基线，再按是否共享证据和后续 consumer 所需内容分组。保当前问题所需整句，可能漏掉别的问题；保散布的 content words 能改善某些阅读题，却可能丢掉工具调用需要的完整 identifier 与结构，因此没有由一个平均分决定的通用压缩顺序。Label 恢复也不等被保留文本支持，应另报 evidence/原始 handle 保留与 support 核验。[现有对照](https://arxiv.org/html/2610.27301v1)只覆盖公开文本和录制轨迹的 ID 问题，不是 live agent 后继成功；保 archive 也不保证重取命中，构建、检查和回读可能超过 full state 成本。未知需求、证据缺失或净收益不足时，保留更完整历史/可恢复引用与独立后续任务回归，而非以当前题或更少 tokens 批准不可逆删除。<!-- source-family:SF-2026-ARXIV-2610-27301 -->

### 先定义未来任务与必须保留的区别

"充分"必须相对于未来任务定义，而不是压缩器自认为语义相似。跨 session handover 可以按三层保存：必须逐字保真的决策、约束与授权；对已知 future-query family 足够的统计量；以及无法安全归约、可供以后回读的原始 observation。理论上最小状态只需保持未来 target distribution，但开放 Agent 通常不知道未来 query，也无法证明自动摘要已经达到 predictive equivalence，所以高风险或任务未知时不能删除原文。

这种分层用较小 handover state 换 writer bias、任务分布假设和错误归约风险；短会话、存储便宜或证据不可约时，完整 transcript 仍更透明。`arXiv:2608.14528v1` 在 exogeneity 等假设下给出 deterministic sufficient handover 的理论刻画及 Gaussian/nonparametric regression 上下界，不证明开放 Agent 能自动知道未来问题、可靠抽取最小状态或忠实保留决策。

<!-- source-family:SF-2026-ARXIV-2608-14528 -->

关键状态应使用 typed workflow fields 或原始 artifact reference，不只存在自然语言摘要。必要时保留摘要到原文的 links，允许按需回读。

“保留重要内容”仍然过于模糊，因为不同 query type 依赖不同 evidence shape。通用 gist 可能很好地保存人物、事件和关系，却系统性删掉 date、duration、ordering 与 valid-time；aggregate accuracy 又可能被 multi-hop 或 factual gains 掩盖这一 slice failure。因而 compression policy 应声明可测试的 preservation contract：

```text
task / future-query distribution
+ protected evidence types
+ source time range and temporal anchors
+ exception / negation / identifier fields
+ compression and evaluator versions
→ compressed view + source links + per-slice loss evidence
```

保护 temporal anchors 不是要求所有摘要永久复制每个时间表达式。时间不参与决策、原文可低成本回读时，普通 gist 仍更省；只有 temporal query、expiry、ordering 或 event-time repair 属于 correctness contract 时，timestamp 才应成为 typed protected field。反过来，一句更明确的 compression prompt 能修复某个 benchmark slice，也不证明它迁移到其他 summarizer、语言或长期 Memory pipeline。系统仍需按 information type 做 preservation test，并保留 raw-evidence fallback。

时间字段可被保留，也不保证消费者会据此重新取证。对同一份历史只改变最后事件到当前的时间间隔，可以分别测应继续用既有信息与应重新调用工具的情境；[一个受限时间输入对照](https://arxiv.org/html/2510.23853v1#S3)以这种方式检验调用倾向，而不是把“时间更久”直接写成统一TTL。时间戳的来源、当前时刻/时区、被修改的字段及业务失效条件须一起保存；缓存是否仍有效取决于外部对象与任务，不能仅由模型看见时间或更频繁调用来裁定。

测量还须分开调用意愿、工具/参数正确、返回证据新鲜与最终effect：错误工具或参数也可被记成一次attempt，高调用率并不自动更好。三种时间档由同一基础轨迹派生，不是三份独立情境；仅保高共识子群又不能代表自然全部请求，normalized alignment也不是总体accuracy。合成情境、人审、重复调用、上下文和独立结果检查全部计费，首版没有完成后训练验证，后版新场景/训练结果不能补作首发证据。时间支持、偏好标签或实际工具结果不足时，保明确expiry/业务规则、原证据回读和人工确认，不由更老的timestamp自行批准外查、写入或安全保证。

<!-- source-family:SF-2025-ARXIV-2510-23853 -->

同一 Context 中的知识也不是同质对象。Safety rule、authorization、schema 与 exception 可能要求 exact retention；
episodic log 可以有损摘要；大型 topic 可能需要分区；低频 evidence 可以移到外部存储。统一 compactor 对所有行
使用同一压缩率，在短 session 与低风险对话中便宜合理，但递归执行后会让少量必须逐字保真的 control state 与
大量可压缩历史一起衰减。更稳健的演进是先给知识分型，再把 retention operator 与类型绑定：

```text
typed knowledge registry
→ compact: 在类型允许的损失函数内就地改写
→ decompose: 主题过大时分区，并复制每个分区必须携带的规则
→ retrieve: 原文外置，查询时先 pin in-scope control state，再按相关性取 evidence
→ raw source / registry remains authoritative
```

这里的分类器只提出类型和 scope，不能拥有规则真值或授权。Registry 应保存原文 digest、knowledge type、
applicability、expiry、source、compactor / retriever version 与恢复引用；任何安全关键规则被降级、跨分区遗漏或
retrieval 未命中，都应作为 correctness failure，而不是普通 relevance loss。类型化策略提高 rule retention，却
引入 misclassification、规则复制膨胀、stale scope、重复冲突和额外存储。事实类型无法可靠判断、原文很短或
审计要求完整 replay 时，保留未压缩 Context 仍更合适。

在允许有损的会话历史上，还可先决定每条消息的意图保真档，再让顺序装箱决定最终载荷。一条[按需分配分支](https://arxiv.org/html/2511.12712v1#S3)将当前查询的语义相关性、随年龄半衰的 recency 与模型提出的重要性合成分数，映射为完整、摘要或短 stub；组装时仍按时间顺序读取历史，从意图档开始，在剩余预算内逐档尝试相应的完整、摘要或 stub 表示，均放不下才丢弃。重要性被标成 critical、或意图档为完整，都不等实际保留：若没有预留最低表示，前面的消息可以先用完预算，后面的 critical 项仍会消失。它与先 pin 必保规则、再升级有损视图是不同的控制合同，不能仅由分类器给出高分就授予约束保留保证。

这里必须分别保存原消息/时点、score 与分类版本、意图档、实际装入的视图及回答结果；summary/stub 是派生载荷，不因相关或较新就取得原文的事实、授权与引用资格。逐条打分可能漏掉跨消息指代，衰减也可能压低旧而仍有效的条件；packer 提交前的 token 估算还须包含真实模板、system、query、tool 和输出预留，不是正文 token 相加就保证全局 cap。原首版小型合成日志只给有限可实现性，后版把约束回忆与实际生成合为更严格 pass 后仍有失败且额外延迟，不能倒填成首版普遍安全、省费或低时延证明。每轮重评分、embedding/分类、全部压缩与重建、存储/回读、API 往返及独立正常任务/约束回归均付费；离线 hash 或 extractive 替身也不是等质量降级。关键状态、预算或消费者质量失配时，保留可信必保槽、原消息、较弱压缩或已验长 context，并明确暴露放不下的压力，不让少 token 或一个 critical 标签批准无损、安全与免费记忆。<!-- source-family:SF-2025-ARXIV-2511-12712 -->

分型之后，还需要决定有损视图在什么时候生成。每次预算告急才调用模型压缩，实现直接，却把压缩延迟、生成随机性与本轮选择耦合在一起。一个替代分支在 ingestion 或原文更新时，预生成完整、压缩、结构化和引用等多分辨率视图，全部绑定同一原文 ID、revision、scope 与最低 fidelity；组装 Context 时只选择已经存在的视图。选择器先装入所有必须保留对象的最低合格表示，再用剩余预算按增量 utility/token 升级。若最低集合本身放不下，应暴露预算压力、缩小任务或回读外部状态，不能为了让选择成功而悄悄降低安全规则的保真要求。<!-- source-family:SF-2026-ARXIV-2604-10352 -->

这把昂贵的视图生成移出压力时刻，但增加预计算、存储与更新失效成本；原文或 scope 改变后，旧视图不能继续冒充当前版本。贪心 utility 是选择代理，不证明最佳任务质量，schema 合格也不证明内容真实。受限 replay 与单 session 实验支持这一机制的可实现性，没有证明相对同样无故障的 LRU 更优的任务质量、跨 session 保真或生产 SLO。短会话、原文频繁变化或难以定义最低 fidelity 时，按需压缩与完整原文回退仍更简单；可变原文和派生视图的提交权限由下文的 registry/commit 边界负责。

一项 2026 年研究在多个公开语料与作者构造的 Agent 配置上观察到递归统一压缩会快速损失 safety rule，并以
type-specific compact / decompose / retrieve 改善 retention。该证据说明“不同 correctness contract 需要不同
retention policy”，不证明论文报告的具体 recall 能跨模型、语言与企业 policy 复现；因此正文吸收机制，不把
其数字当作生产 SLO。

## Context Compression 必须保留执行状态，而不只是语义

保真合同最终要落到继续执行：若压缩后忘了测试仍在运行，模型即使复述出修改目的，也可能重复启动、错误宣告完成或越过禁止范围。以下把执行 frontier、未决状态与约束集合从普通历史中分离；这不是额外的摘要风格，而是恢复正确性的条件。

摘要与原文语义相似，仍可能丢失“下一步从哪里继续”、尚未满足的 session constraint 或时间有效期。压缩验收应在相同 environment state 下重放后续动作，检查 blocked/repeated action、constraint violation 与恢复位置；文本相似度只能作为辅助信号。

压缩可发现的skill还须分开路由与功能消费者：先让一个只含描述的shadow skill模拟与原文的竞争，提出更短的触发描述，再用真实router在指定query子集核是否仍会调用；失败时有限恢复原描述或直接回退原文。只有路由资格通过，才分别压正文/引用并验证实际任务。[SkillReducer的受限协议](https://arxiv.org/html/2603.29919v1)把这两个消费者分开，却不证明模拟judge与真实router等价或任意query触发不变；536/536包含39次原文fallback且排除了原失败人口，任务与同预算切片仍有反退。压缩、模拟候选、真实调用、恢复、引用读取和任务验证全部付费，Stage2保留当前best也不能认证无损。Router版本/query支持、正文功能或净预算失配时，恢复原skill和完整引用、保留人工/真实任务回归，不以描述相似或触发一次批准全部能力保留。<!-- source-family:SF-2026-ARXIV-2603-29919 -->

有界执行视图还要区分任务阶段：某动作在当前阶段已尝试，不代表环境改变后永远不可重试。[PABU 的一个分支](https://arxiv.org/html/2602.09138v1)保留 goal 与最新 observation，用 learned progress 更新阶段，并仅在同一阶段积累 attempted actions；阶段推进时重置该集合，同时学习保留哪些旧 observation。它把“防重复”改为 stage-conditioned 状态维护，而不是无条件删除旧动作或堆积全部历史；available actions 从观察解析，不由此认证真实环境可执行。<!-- source-family:SF-2026-ARXIV-2602-09138 -->

progress 文本仍是 learned observation，不是可信 authority、Bayesian belief 或严格 Markov state；误判阶段、漏保留前提与未见失败都可能导致错误重试或丢失恢复线索。受测 context masking 同时改变训练与评价，不能归因于单独上线删历史；输入 token 减少时输出 token 反而增加，也不授所有任务成本更低。阶段识别或保留策略失配时，回读原始观察、恢复更完整历史，并以真实环境反馈复核 frontier；“不重复”不应凌驾于必要重试及后续状态验收。<!-- source-family:SF-2026-ARXIV-2602-09138 -->

长期有效的约束还应从自由文本摘要中分离成 versioned state，记录 scope、expiry、来源与当前执行 frontier。side channel 增加 schema 和迁移成本，但避免多轮 compaction 把强约束降成背景事实。低风险问答仍可使用普通摘要，外部 effect 越大，越需要 paired-state regression。

压缩时机同样不是固定 token 阈值就能决定：如果任务还在搜证或等待工具结果，删除早期观察可能使下一步无法修正；当环境状态、未决约束与后续行动已达到可检查的 READY 条件，才允许提交一个更短的执行视图。触发器只提出压缩时机，Context owner 必须检验 pinned constraints、raw handles 和恢复路径；误报比延迟压缩更危险。StateComp 的作者受控任务显示 token 节省与平均回报接近的受限权衡，但若原始历史不可回读、跨模型/任务状态识别漂移，固定阈值、保留更多近期记录或暂不压缩仍更稳妥。<!-- source-family:SF-2026-ARXIV-2609-27298 -->

即使删除时机合适，也不能把每段历史的“可删性”独立相加：两段分别可删的记录可能互为唯一备份，同时删除就会丢掉约束。更稳妥的对象是**实际提交的删除集合与保留下来的内容**。一个受限实现先在已完成轨迹上联合删除 protocol-valid 的 tool exchange/assistant blocks，以同一已记录下一步输出的 teacher-forced likelihood 差作离线风险标签；线上只用当前可见状态预测候选集合风险，保护近邻与固定约束，并在没有低风险集合时 abstain。它把单项排序改为集合级提交，但 learned risk 不是安全保证：teacher-forced 下一步与真实继续执行不同，误判、额外特征计算及不可恢复的原文删除仍需 raw fallback 和任务级回归。短会话或完整历史可负担时，保留原文仍是简单基线。<!-- source-family:SF-2026-ARXIV-2609-27276 -->

<!-- source-family: arxiv:2608.06503v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: context-compression-paired-state-regression -->

### 多个 Context Constraint 会发生联合可靠性坍塌

这里还要区分逐项与联合事件。若 `A_i` 表示第 `i` 个约束在变换后仍成立，精确关系是 `P(all A_i) = P(A_1) × P(A_2 | A_1) × ... × P(A_n | A_1,...,A_{n-1})`；只有在独立近似下，才可直接连乘逐项保留率。共享摘要器、相同歧义或连续交接会让失效相关，因此真正验收对象是同一轨迹上的完整约束集合，而不是把若干平均分相乘当保证。

单个约束各自有较高保留率，并不保证长流程能同时保持全部约束；多次压缩、合并和交接可能累积失败，是否近似乘法下降取决于条件成功率与失效相关性。Context 管理因此要保存约束集合、逐项状态和 supersession，并在每次变换后重验，而不是只测平均语义相似度。持续维护增加 token 与检查成本，但能阻止少量局部遗漏累积成执行层违规。
<!-- source-family: arxiv:2608.12426v1; semantic-body-binding: joint-context-constraint-reliability -->

### 持久 Instruction 更新应先修改 Typed State，再重建文本 View

直接编辑长 prompt 最接近人类写作，却容易在局部修改时破坏相邻约束、引用或优先级。更稳健的分支把持久 instruction 表示为 typed dependency graph：模型只提出 scoped patch，validator 检查目标节点、依赖与不变量，commit 后再生成带版本的文本 checkpoint。图是 authority state，文本是派生 view；无法无损解析的自由文本仍保留人工编辑路径。

外部规则热更新还要区分当前磁盘内容、已渲染进上下文的描述和 runtime 实际允许的能力。一个[公开实现案例](https://github.com/MoonshotAI/kimi-code/commit/18c6d64272952503baccf706bff455bb6a2c488e)为渲染快照维护可重放、可撤销的比较基线，让 watch 与 reload 共用去重，并在 clear/compaction 后重建；逐文件身份也避免尾删或清空被旧片段匹配漏掉。这比每次读盘直接提醒更易恢复，却增加基线、订阅和恢复状态。实现先记录基线再通知，工具不可用时还可只推进基线，因此它不是模型已消费的确认，更不保证 exactly-once delivery 或遵从新规则。通知、上下文容量和恢复均有成本；状态资格或提醒能力不足时，保留显式 checkpoint、重新渲染与 runtime 原权限，而非把 reload 完成当上下文已经生效。
<!-- source-family:SF-2026-MOONSHOT-KIMI-CODE-20261016 -->

### Compaction 不能把 Partial Observation 提升为已确认事实

进程被 kill、tool 超时或输出截断时，已有文本可能非常像成功结果。Compactor 若只做语义摘要，会把 partial observation 持久化成完成事实并在后续轮次放大。Context item 必须携带 process exit、observation status、source/effect receipt 与 evidence level；只有满足 commit contract 的结果才能进入 confirmed state，其他内容保留为 pending/failed observation。

Typed state 与 status metadata 提高一致性，却增加 schema 演进、validator 和重建成本。短、无持久约束的会话仍可直接拼接；关键 workflow 则宁可保留 unknown，也不能让流畅摘要改变证据等级。

<!-- source-family:SF-2026-ARXIV-2607-09175 -->
<!-- source-family:SF-2026-ARXIV-2607-13071 -->

### Recursive Intent Memory 只提交有界意图状态

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23668:start -->
完整重放所有对话能保留细节，却让成本随历史增长；一个受限分支把每轮状态压成有界 intent memory，并把“预测下一意图”和“压缩既有意图”作为不同训练责任。Intent state 只拥有下一步 proposal，不能静默改写原始事实、权限或用户明确约束。

更小状态改善长程交互成本，却可能丢失细节、错误主动化或把暂时偏好固化。作者实验只支持披露任务和训练流程；意图不确定、压缩回归或主动行为风险升高时，应回退 full/recent context，并采用静默或显式确认策略。arXiv:2605.23668v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23668:end -->

推测用户愿意执行哪一个动作，还须与“这个已选动作做得怎样”分开。一个纵向研究分别收集 action-selection 意图与仅对已选动作给出的 execution 判断，再比较用户自己的历史、等量其他用户历史和全部历史；只有保留两个分母，才不会把未选择误当执行失败。[受限个人历史对照](https://arxiv.org/html/2604.23815v1)支持个人上下文可能有用，却不证明生成动作内在比执行更难，也不使几个月后的意图保持不变。小型研究者人口、解释过滤的 test 子集与重叠置信区间限制自动个性化结论。历史收集、隐私治理、标签/检索与新调用均付费；偏好漂移、来源不足或涉及新副作用时，保留当前明确指令、请求澄清或静默，不让预测的选择意图取代用户授权。<!-- source-family:SF-2026-ARXIV-2604-23815 -->

个性化历史也可以留到generic回答之后再消费：冻结base先给内容proposal，用当前query与原回答检索该用户的历史，再让独立rewriter生成profile条件的版本。[受限反思改写分支](https://arxiv.org/html/2511.05286v1#S3)由此把基础内容生产、历史选择和偏好表达分成接口，而不是要求base自身吸收每个用户；历史仍只是有来源/时效的条件，不能授权改变事实、当前指令或外部行动。重写器的教师轨迹与任务metric训练也不使其解释成为真实偏好，原回答有错时还可能把错误写得更贴合用户。全部base与rewriter调用、用户索引/权限、轨迹制备/训练和独立事实/偏好回归均计费，局部LaMP分数和可更换base不证明同预算泛化或隐私。历史不足、偏好冲突或改写损义时，保原回答与明确用户指令、澄清及不个性化路径，不由更高词面匹配批准用户画像和内容正确。<!-- source-family:SF-2025-ARXIV-2511-05286 -->

## 从保真合同选择压缩机制

已经知道哪些字段不可丢失，才能比较具体算子。抽取保留原句但可能切断依赖，改写更紧凑但会引入语义漂移，soft 表示则把一部分保真压力移到训练和指定 reader 上。它们都应在相同任务、实际预算及后续结果下比较，不能按名义压缩比排优劣。

### 抽取、结构化与改写各自保住什么

抽取先得解决一件事：用什么给词排序。单向模型可用词在前文下有多难预测来估计信息量，无需另做压缩标签；但罕见词未必是证据，容易预测的否定词也可能决定下游结论。[LLMLingua-2](https://arxiv.org/html/2403.12968v1#S4)改为直接训练保留决策：离线将教师压缩结果对齐到原文，得到留或删的标签；在线用小型双向编码器给输入内各词打分，按预算选词并恢复原序。这样把逐步判断换成一次编码内的分类，但教师错漏会进入标签，问题未知时也无法保证将来需要的证据没有被删。原序和原字词只避免另一轮改写，不保证相邻依赖或事实保真；需要精确字段时应保关键片段及回读路径，并把压缩耗时同后续实际任务质量、读入和推理成本一起比较。<!-- source-family:SF-2024-ARXIV-2403-12968 -->

对必须逐字保留的实体与数字，软压缩不必覆盖所有片段：先将每个chunk编码并对齐到少量可读soft tokens，再按当前query选择少量chunk保原文，其余以压缩表示进入同一reader。[受限混合分支](https://arxiv.org/html/2507.05633v1)把表示粒度变成逐片段的预算选择，训练重建和reader适配仍是必要制备，不由可接多个backbone就得到免对齐。选择分数只提出哪些原文可能重要，不能认证其余片段无关键证据；纯压缩失去exact entity的反侧要求保留原source和回读路径。全文编码、projector、适配、query评分及实际reader费用要共同结算，不能只数输入token；分数、精确字段或未来问题不合时，提高原文比例或回不压缩分支，不由较高平均QA批准信息无损。<!-- source-family:SF-2025-ARXIV-2507-05633 -->

结构已知的观察还可以先编译压缩程序，而不每次调用模型写摘要：离线在parent与已处理children上合成filter/merge/passthrough的递归DSL，经样例反馈选择程序library，线上再把XML/DOM/accessibility tree顺序变成较短可见树。[UIFormer的受限分支](https://arxiv.org/html/2512.13438v1#S4)改变的是压缩规则的producer与复用时点，不授任意UI语义完整或动作ID兼容。样例完整性罚分与效率正奖先求和再过阈值，单例失败可能被其它样例抵销；用自身程序作groundtruth的消融也不是独立oracle。应保原树/动作ID映射、DSL/library/checker与consumer版本，另验例外状态和真实闭环成功。原对照早期迭代压短却损语义，层级组织的近分消融也不识别唯一因果；50并发固定replay的token/均latency/QPM不等线上全部业务成功或尾延迟保证。离线target/程序搜索及反馈、树获取解析、线上变换和全部LLM/独立动作回归均付费；schema、完整性或净质量失配时，保较宽原树、轻量人工规则与直接观察，不由较少token或可执行DSL批准无损压缩和工具授权。<!-- source-family:SF-2025-ARXIV-2512-13438 -->

抽取式压缩还可以把生成器限制在“提出如何寻址原文”，而不让其重写将交给reader的证据：先为EDU保存稳定顺序ID和字符offset，模型只提出标题、层级与合法起止ID，query-ranker读取标题及代表片段选节点，再回取原文并按原序线性化。[受限EDU分支](https://arxiv.org/html/2512.14244v1#S2)让被选载荷可精确回查，却不使标题/层次真实，也不保证未选原文没有反证；合法index只认证引用落在支持域，不能推出无幻觉或语义无损。重叠/父子区间须按实际回取内容去重、计token，score-greedy也不保证最优子树或全局budget装箱。分段/offset版本、生成结构、ranker/query与实际span集合共同保存，分别验结构、内容支持及最终任务；合成Solver/Critic标签不是独立真值。全部parser/OCR、合成与训练、rerank/回取/去重、consumer和原文回读均付费，标题失真、跨span依赖或净预算不合时保较宽原文、平面检索和不压缩路径，不由逐字摘录、原序或较少token批准完整保真与净速。<!-- source-family:SF-2025-ARXIV-2512-14244 -->

讨论压缩还可按论证角色保留结构，而不把同一主题的发言汇成一个总观点：先抽claim及原文给出的reason，在claim组内再聚reason，摘要保对应ID与集合内计数，使消费者能回查“哪些主张因哪些理由被提出”。[ArQuSumm的有限对照](https://arxiv.org/html/2511.16985v1#S3)不自动补出参数知识中的warrant；entailment/理由可转移分只提出聚合边，连通分量也不保证组内两两等价。计数是该评论集合中的实例数，不是独立人头、事实强度或社会共识；ID引用/短摘要同样可能失真。抽取器、claim-reason边、原评论/作者与聚合版本须共同保存，全pair判断/多次评分、聚类与摘要和来源核验均付费；角色、立场或净预算不合时，保原评论、较细分组与Unknown，不由结构更清楚或judge偏好批准论证有效、事实正确或完整覆盖。

<!-- source-family:SF-2025-ARXIV-2511-16985 -->

分组数量也可以由压缩目标提出，而不先指定固定cluster数：将句子语义相似与discourse关系合成图，贪心合并仍能降低二维结构熵的组，再按原句位置汇总的权重选择部分组、从各组压出一句。[MRGSEM的受限分支](https://arxiv.org/html/2507.23400v1#Sx2)把分组准则与最终保留准则分开；局部无下降不是全局最优，自动组数也不等免参数，position总分还会偏向较大或靠前的组，不保证当前query所需证据完整。分句/原span、语义与discourse边、合并顺序、保留组数和压缩器须共同保存，分别验分组、条件保留与最终消费。摘要ROUGE和少量人评不认证真实RAG收益，保更多组的不同指标也未同步最优；单句文档的位置式分母未闭时不补通用recipe。全部编码/建图、合并搜索、路径压缩与独立原文及下游回归均费；位置先验、跨组依赖或净质量失配时，保原文、更宽/固定分组与不压缩路径，不由更低结构熵或更高摘要均分批准充分证据、无损Context或净速。<!-- source-family:SF-2025-ARXIV-2507-23400 -->

结构化压缩也可以先为已知问题提取信息项，再把原题从下一次调用中完全拿走，而不只删几句或增加一份摘要。消费者只读info与question、要求引用条目，能减少重复阅读，却使抽取器成为事实支持的删除边界：[Focused CoT的有限对照](https://arxiv.org/html/2511.22176v1)中，格式合法仍可漏量纲、百分比要求或条件，引用自产info也不证明推理受原文支持。应保存原题、条目到原span的对应、extractor/consumer与prompt版本，分验结构有效、支持完整和最终答案；外部较强extractor还增加模型信息与调用，不能当同权限的免费替换。五次生成至少一次正确的Pass@5不等单次可用答案，平均输出tokens也不含完整制备、prefill、五次重采与选择费用，部分模型/任务质量仍反退。全部抽取、校验、推理和原题回读均计费；小模型格式失败、条件遗漏或净效益不合时，保原题、较宽摘录和有界重解，不由XML合法或短思考批准无损与低时延。

<!-- source-family:SF-2025-ARXIV-2511-22176 -->

### 延迟接纳和有界重启是不同取舍

不确定的检索片段也可先延迟接纳，而不立即删除：在 active context 外保留原文候选 cache，随新查询重评分，再将少量片段加入可见 whitelist。一条[受限 QRAE 分支](https://arxiv.org/html/2611.07976v1#S2)用离线有标签选出的 attention heads，对有/无 query 的配对 prefill 作差，再以片段内正响应的归一 entropy 提出排序；它测响应广度而非证据真值，两侧最后读出位置也不同。这里 cache 存文字而非 KV，持续接纳且不驱逐使 whitelist 仍会增长，单批 K 只限制本次评分工作，不能宣称总状态或推理上下文有硬界。延迟恢复的描述不证明每个片段因果有用，某些模型质量亦反退；双评分前向、attention 暴露/缓存、外置存储与全部后续调用都计费。读出、证据支持或净预算失配时回读原文、扩大工作集或保原不压缩/简单重排，不让 entropy 或入 whitelist 取得事实和执行权限。<!-- source-family:SF-2026-ARXIV-2611-07976 -->

有限工作集还可以直接规定重启时带走什么，而不先训练摘要器：每生成一个chunk就清空旧KV，重新编码原问题、固定开头与最近一段推理，再继续生成。这样限制的是下一次调用的可见条件与缓存，而不是只在旧cache上滑动一个attention窗口；对固定原问题、首段和chunk预算，可见工作集有上界，但完整轨迹仍应在外部保存以供审核和必要回读。

[受限Markovian Thinker对照](https://arxiv.org/html/2510.06557v1)支持训练消费者适应这种重启，不证明保留片段是未来任务的Markov充分状态，原问题变长也会增加边界。过短chunk会损质量，重编码/训练反传并不总更快，外推长链成本亦不等实际墙钟测量；清空KV、重复prefill、全部rollout与独立长程回归均计费。旧证据丢失、跨块依赖或净预算不合时，扩大近期工作集、回读原文，或保留完整上下文/经验证摘要，不由固定窗口与长输出授予无限可靠推理。<!-- source-family:SF-2025-ARXIV-2510-06557 -->

### 用反馈训练规则，仍须区分监督与独立验收

压缩规则本身也可以由失败对照迭代，而不永久依赖一份通用摘要prompt。固定执行agent，在训练任务上分别取得完整上下文成功和压缩后失败的轨迹，让LLM比较其信息差额、汇总反馈并更新compression guideline，再用压缩成功任务提出更短规则；还可把teacher成功压缩样本蒸馏为较小compressor。[ACON的受限分支](https://arxiv.org/html/2510.00615v1#S3)把history与最新observation分开触发，但轨迹差异只是提出规则的线索，不证明某条遗漏已被因果定位；contrastive子集择优和success-only蒸馏也不保证未来任务充分，更不使摘要成为事实副本。

规则搜索、双轨迹工具执行、teacher/student训练、每次压缩与后续生成必须一起计费，不能把peak input tokens下降当成总显存或时延同比下降。原模拟任务中更激进的压短步骤仍可损准确率，计入cached-input折扣后history重写常不省钱，而observation压缩的取舍不同；小compressor也可能延续teacher遗漏。规则、阈值或部署消费者失配时，保留原文可回读引用、完整关键状态与不压缩分支，独立验收任务结果和全部费用，不由textual feedback或局部保留率批准长期无损运行。<!-- source-family:SF-2025-ARXIV-2510-00615 -->

压缩监督还可从短QA种子扩成较长训练上下文：回到原文来源，同时扩展已知支持文档与干扰文档，再用目标答案的likelihood变化迭代裁去支持文档首尾的低贡献句，把留下的片段作为摘要target。[BRIEF-Pro的受限对照](https://arxiv.org/html/2510.13799v1)据此训练较小compressor供冻结reader消费，新增的是监督人口和读出分工，不是让摘要自证充分。只扩oracle文档会制造过干净输入，但共同扩展也同时改变长度，不能独占真实噪声鲁棒性的因果；训练时已知支持文档和gold答案的特权更不能带入普通请求。句数指令只近似控制输出长度，word压缩率也不是token、墙钟或总费用；部分reader/任务仍弱于完整上下文。来源扩展、teacher似然试删、compressor训练与全部压缩/reader调用共同计费；跨句证据、来源或新query支持失配时，保留原文引用、较宽上下文与不压缩分支，不由平均压缩率批准开放任务无损。

<!-- source-family:SF-2025-ARXIV-2510-13799 -->

若业务已给出“哪些原句重要”的标签，抽取压缩还可把留存率要求变成文档级校准对象：固定句子评分器，先为每份校准文档求出仍保留指定比例重要句的最大删选阈值，再用这些阈值的低分位决定新文档统一的保留门。[有限conformal抽取分支](https://arxiv.org/html/2509.20461v1#S3)在校准与新文档标签对可交换等条件下，约束的是“新摘录的重要句召回至少达标”的边际概率，不是每份摘录无遗漏、标签已涵盖全部现实关键信息或句子本身正确；目标召回低于一时本就允许漏标注句。评分、分句、重要性偏好和人口变化须重新核验，离散分数ties及端点约定也不能由连续秩推导省略。原句抽取之后再交生成模型改写，不继承这份coverage；还须独立验收最终信息支持与任务效用。全部标注、逐句含原文评分、校准/重校准、可选改写与验证都有成本，句子移除率不等token或总费节省。标签、交换性或下游支持不足时，保原文/更宽摘录、回读引用与领域人工核验，不让统计门替代事实和行动权限。

<!-- source-family:SF-2025-ARXIV-2509-20461 -->

词法minification也有同一边界：删除注释、改名或缩进即使保留部分程序运行语义，也可能丢掉修复线索，或让模型按压缩格式输出而无法匹配原文件。[受限SWE修复对照](https://arxiv.org/html/2606.01326v1#S4)出现输入减少而解决率下降，dedent另有补丁缩进失败；全bench主结果却排除了dedent，不能把全部退步归它。统一tokenizer计数只是代理，小样本变换消融也不等全人口因果。变换、原文映射、所有重试与测试都计费；格式或质量回归时保留原源码/注释、较轻删减与独立测试，不由parser语义或更少token自签消费者无损。<!-- source-family:SF-2026-ARXIV-2606-01326 -->

摘要后的继续执行还可成为单独的训练对象，验收也不能只看压缩器读起来是否完整：一条[分段训练分支](https://arxiv.org/html/2509.13313v1#S3)在预算触发处把历史改成问题加摘要，从该状态重新生成，并把整条rollout的终局相对advantage广播给各segment。它让消费者见到部署时的重启状态，却不给摘要或每段步骤独立真值；按总segment数平均还会使更长轨迹拥有更多项，不能默认为每轨迹等权。摘要生成、分段训练、全部工具/失败轨迹与后续长度都计费，成功query费用不能替全人口预算；同时增加工具步数的对照也不识别广播的单独收益。摘要遗漏未决项、状态保真或净质量失配时，保留原文引用、较完整近期历史与无摘要分支，不把有限窗口重启当作无限可靠探索或完整证据账。
<!-- source-family:SF-2025-ARXIV-2509-13313 -->

摘要也可以获得局部后继任务的训练信号，而不只共享整条轨迹的终局advantage：在当前观察/动作记录后生成summary，再给定下一观察，让同一模型以该summary多次预测下一动作，以已标注动作上的平均奖励训练摘要。[GUI-Rise的受限分支](https://arxiv.org/html/2510.27210v1#S4)把summary的消费效用接回生产，但offline给定的后继帧不是本次候选动作已实际造成的转移，同模型局部得分也不认证完整历史充分或摘要忠实。动作奖若由format、type和位置部分分组成，仅检查正分不能证明当前动作完整正确，更不授下一effect执行权；回溯teacher已见goldaction的CoT也只是监督标签。训练/部署的观察支持、summary版本、局部reward分量与真实整task结果须分别保存，部分跨任务与去模块结果仍反退。全部teacher/SFT、每候选k次后继预测、RL和独立新旧任务/真实轨迹回归都计费，短输入不代总生成费用；标签、状态或长期依赖失配时，保较完整原历史/可回读证据与真实controller检查，不让局部后继高奖、合法格式或更短summary批准真实任务完成与无限可靠记忆。
<!-- source-family:SF-2025-ARXIV-2510-27210 -->

当轨迹主要被冗长工具返回撑大时，先降低远期observation的可见粒度，是比每次生成语义摘要更简单的基线：保留system/user约束、完整reasoning/action记录和最近若干轮的原observation，只把更早返回换成带原文引用的占位视图。它不把旧action重新执行，也不让被保留的reasoning取得事实权；原始工具结果仍须可回读，这是项目的证据合同。此法只减缓增长，reasoning/action本身仍会累积；递归摘要也须独立限制长度，不能默认任何一支恒定内存。[SWE-agent中的有限对照](https://arxiv.org/html/2508.21433v1#S3)表明，view选择还可能改变后续尝试长度，所以应共同验任务质量、完整轨迹与所有调用费，而不只比较当前输入tokens；部分thinking配置的删减/摘要都反退，未显著差异也不是质量等价。摘要调用、cache重用条件、被延长的后续推理与全部工具执行都计价，按API单价估本地token费用不等真实GPU成本；不能把“摘要掩盖失败信号”的解释当已证内部因果。近期窗口遗漏关键旧证据、状态已变或预算无收益时，应回读原文、保留较完整history或经独立验收的摘要，短任务仍可直接传全轨迹，不把更复杂或更短的view自行升级为可靠策略。
<!-- source-family:SF-2025-ARXIV-2508-21433 -->

### 删除必须针对实际保留集合，而非独立低分项

单项重要性回答“其他内容还在时，这项有多大贡献”，并不回答“所有低分项一起删后还剩什么”。所以应把引用保留、跨句依赖、集合级结果和 none/原文退路一起放进选择合同，再看评分器或 router 能提供哪一层证据。

对已知问题，extractive 分支可以不改写句子，而用一个学习到的标量衡量段落是否包含答题线索：分别编码完整段落和删去每一句后的变体，以两者分数差提议该句的条件贡献。这里比较的是“其余上下文仍在时删掉这一句”的模型读数，不是句子与 query 的相似度，更不是最终答案正确性的证明。训练标签、分句和 chunk 合并、encoder 与阈值共同决定这份派生视图；逐字保留被选句子也不能保证保住指代、否定或跨句组合证据。尤其两句互为冗余时，各自删除的损失可能很小，同时删去却会移走唯一证据，因此单句低分不能直接签发集合充分性。

这种选择以额外编码换取更细的删除信号：[受限 leave-one-out 对照](https://arxiv.org/html/2603.09222v1)的原始路径需要完整段落加各删句变体的多次 encoder passes，并行只改变执行安排，不消除工作量。整段低分门与句分数间隙阈值也需要独立质量检查；阈值退路未完整披露时，不补成保真 recipe。所测 QA 中部分 reader/任务仍低于未压缩输入，表内 compression time 更不等于包含目标 reader 的全链时延。训练、所有变体、分句、阈值校准、reader 与回归费用一起计入下面的 break-even；联合删句失真、阈值失配或总预算不合算时，保留原文、扩大保留集合或回读未压缩段落，而不是让线索分数代替 evidence gate。<!-- source-family:SF-2026-ARXIV-2603-09222 -->

如果任务与评分器已冻结，输入删减还可以从完整可行视图出发，逐步检验每次删除，而不是先对原文每项打分再一次删完。保留完整输入H作基线，在当前子集I中逐项试删并重跑同一consumer，只有声明的质量保留比仍过阈值才接受一次删除，随后在更新后的集合上重评；提前停止保住的只是这份proxy约束，并非全局最小或真实任务无损。[推荐模型的受限可行性研究](https://arxiv.org/html/2508.21547v1#S5)提供了这种backward选择实例，不能当作LLM Context已测收益，更不定义法律上的必要数据。可删多少依模型、metric、阈值与输入人口而变，用原模型完整输入输出估计reference又可能只保其原有偏差；平均NDCG保留不保证其他指标或每个用户同样保留。完整基线、proxy版本、候选删除顺序和独立holdout应分开保存，全部试删调用/原文访问与回归都计费，调用数不等wall-clock；约束不可靠、分母退化、未来任务未知或成本不足时，保留原文/高风险字段与已验固定选择，拒绝继续删除，不由更小子集自签充分证据或隐私授权。
<!-- source-family:SF-2025-ARXIV-2508-21547 -->

Context 是否修改也可由独立 router 先决定，再让具名操作处理派生视图：保留 raw history，以 LoRA 分支执行纠错或压缩，也允许 none，solver 消费修改后的 view 而不是覆盖原证据。训练 router 的数据可先让 teacher 执行候选 operator，比较 base solver 在 raw/refactored history 下的 paired outcome，只保留有改善的提案，再混合 corrective/compressive/none；这让结果条件决定是否重构，却不把 teacher 改写升为事实真值。<!-- source-family:SF-2026-ARXIV-2601-05589 -->

[受限重构对照](https://arxiv.org/html/2601.05589v1)使用 Qwen2.5-7B、E5检索与GPT5.2 teacher，Table1多项仍低于SearchR1或RECOMP；压缩token减少不能抹去router、operator、teacher生成/筛选与solver总费用。选择人口只含受测outcome改善，也不保证新任务保真；raw/derived identity、operator及结果版本须分开保存。Router错选、重构失真或净预算不合算时，保留raw history、none分支和原有压缩/回读，不让派生视图改写权限或提交事实。

改写的保留目标还须包含任务关心的语域，而不只检查事实命题：没有要求moderation的普通paraphrase，也可能把原表达从冒犯/禁忌转为较礼貌的类别。[受限配对人评](https://arxiv.org/html/2507.23319v1#S4.SS1)支持这一敏感表达人口中的定向变化，不证明一般语义失真、全部模型同样偏移或改写已更安全。原句、改写指令/模型版本、被允许改变的维度与独立评审人口须一起保留；ordinal敏感类别不是等距效用，自动classifier和专家也非全一致。全部多候选改写、人评/分类校准及任务保义与语域回归均付费。任务需保留引用、说话者立场或审计原貌时，保原文并显式标注派生版本；确实获准去毒时另验相应质量，不由更礼貌或更流畅替消费者批准等价替换。<!-- source-family:SF-2025-ARXIV-2507-23319 -->

在线 Context 选择还可以把判断延后到压缩后的短程反馈，而不只由原历史或训练好的 router 决定。预算触发时，从同一 raw history 构造保留近期、摘要和重置等候选 views，各自继续少量工具交互，再让 router 同时读取原历史与候选 continuations，选择一条后续路径。它改变的是 view 的验证时点：先看某种信息取舍怎样影响下一步查证，再决定是否继续；不是让压缩摘要取得事实 authority，也不是证明所有候选拥有相同状态或语义。

`arXiv:2603.27490v1` §3/§4.3 的有限消融中，看三轮后续反馈优于只看views或随机选择，但五轮反而退步，更多lookahead不自动更可靠。额外分支、原历史复读、summary/router和全部toolcalls均须计入成本，较少主轨迹turns或仅完成任务的token图不代表全人口省费；self-router也共享原agent的盲区。写工具或外部sideeffect不能随弃branch撤销，必要时只做可隔离/read-only试探并由可信执行器独立commit。预算、候选view或反馈不可靠时，保留固定近期/摘要策略、原文回读或none分支，不让在线选择越过Context和Tool的验证边界。<!-- source-family:SF-2026-ARXIV-2603-27490 -->

### 容量准入与延迟 Break-even 要同时成立

固定周期压缩在 observation 短且预算宽松时易于重放；但若一条长工具结果即将进入窗口，先追加再裁剪可能已经溢出，盲目提前全量压缩又会丢掉仍有余量时可保留的证据。更精细的 admission 顺序是先知道待载入 observation 的长度和当前 headroom，再决定不压缩、只聚合部分旧片段，或在预算紧张时聚合更多历史，最后才载入正文。Context runtime 必须拥有容量检查与最终 commit，模型的聚合选择不能越过原文保留、policy pinning 和可回读引用。<!-- source-family:SF-2026-ARXIV-2604-01664 -->

这种延迟载入以额外的计数、决策和压缩工作换取更少的无谓信息损失，也把长度估计错误、片段级摘要失真与压缩耗时带进关键路径。作者仅在组合问答与长程网页搜索设置中测试了预算条件化、分段聚合及渐紧预算训练；它不证明训练出的策略在任意工具输出、长窗口或生产 SLO 下最优。短轨迹、原文可完整驻留、长度未知或高风险证据不宜压缩时，固定保留余量、拒绝过长 observation 或外置原文并按需回读仍是合理分支。

压缩准入还要算总时间，而不只是比较压缩前后的 token 数：两段串行、没有额外排队或复用时，在同一请求上，`T_compressor + T_target(compressed) < T_target(original)` 才有时延收益；还要同时验实际压缩率、答案质量和压缩器的显存占用。短输入、便宜的目标模型或较慢的压缩器会使前处理吞掉 prefill 节省；长输入、可摊销的压缩结果或受限显存则可能改变选择。这个 break-even 随目标模型、硬件、长度、批量与并发重算，不能用单一压缩比例作为通用策略。现有作者实验只覆盖所测 LLMLingua 分支、模型/设备与任务，未建立生产尾延迟或任意证据保真保证。<!-- source-family:SF-2026-ARXIV-2604-02985 -->

例如假设一次压缩需 30 ms，目标模型每次读原文需 50 ms，读压缩结果需 40 ms。只用一次是 70 ms 对 50 ms；如果同一份结果可安全复用，串行使用三次正好持平，第四次才变为 190 ms 对 200 ms。可摊销的是同一份压缩工作，不能把四个不同问题各自需要重做的压缩算成一次。若原文侧也能复用前缀，或并发请求会争用同一设备，就要换用各自实际的关键路径重新比较。

### Soft 表示把计算前移，也绑定 Reader

若同一原文会被多个问题反复读取，压缩也可先于问题完成：将原文切成独立小段，让可训练的压缩器输出少量 soft embeddings，再按原顺序交给冻结的 reader，问题仍以原始 token 输入。一个[受限问答分支](https://arxiv.org/html/2509.19228v1#S3.SS2)用原文加训练问题生成 teacher 答案，只在同一答案的位置匹配各层 hidden states，从而学习压缩器而不更新 reader；它不是逐字重建，也不证明未见问题所需的区别都已保留。分段独立使表示可在问题到达前制备和复用，却仍须绑定 tokenizer、分段边界、压缩器与 reader 身份；缓存这种表示不等于任意位置的 KV 都能复用。这条路径在短输入仍可能变慢，字符计数、拼写等结构任务也可能失真，离线生成只把费用移出请求路径，teacher、训练、缓存维护和实际 reader 消费仍须结算。结构细节、未来问题或净预算不合格时，保留原文回读、不压缩的冻结 reader 与按当前问题选择内容的分支，不由较少 embeddings 推出普遍保真或端到端加速。

<!-- source-family:SF-2025-ARXIV-2509-19228 -->

软压缩的载体还可以来自原文中的位置，而非另加一组从零学习的slots：将原文分段，按覆盖规则选anchor token并叠加可训练标记，让双向encoder把整段信息汇到这些位置，再取各层anchor K/V交给因果reader。[SAC的有限问答对照](https://arxiv.org/html/2510.08907v1)用LM预训与QA目标训练这条接口，说明逐字重构并非所有压缩器都必需的中间任务；它不证明AE普遍有害、原token天然拥有充分语义或未见问题的信息无损。双向预编码、分段边界、anchor选择/位置、LoRA和reader的层KV布局须绑定，不能把它当在线因果cache任意删行，或给另一模型直接续读；较高平均QA仍有任务反退。全部预编码/训练、KV存储与reader消费及独立质量回归都计费，少量anchors不认证完整端到端省时；未来任务、格式兼容或净预算不合时，保原文回读、更大表示或未压缩reader，不让压缩状态替证据签发充分性。

<!-- source-family:SF-2025-ARXIV-2510-08907 -->

若程序性skill会被反复选中，也可在发布前制备绑定目标模型的多分辨率soft-prefix artifact：同一较长slots表示取前缀供较小预算，配合一份共享adapter教消费者读取，query仍保原文本。预算不必由长度单独决定；可以从原skill生成诊断题，以同消费者的full-text答案作银参考，选通过比较的最小分辨率，否则回原文。这只检验相对参考的行为一致性，skill、target与适配版本改变后不能沿旧资格通用分发。

[SKIM的有限对照](https://arxiv.org/html/2606.12203v1)中，弱full-text参考会误导选择，更高预算/更强teacher也不总改善；golden skill与模拟tool训练不证明真实检索、外部工具或权限正确。压缩器/adapter训练、诊断题与judge、每目标artifact存储/更新、读取及全部行为回归均计费，离线制备不签零开销或全链SLO。银参考、执行依赖或净预算失配时，扩大表示并回可审阅原skill/原base与独立工具结果核验，不让较少tokens批准动作完成。
<!-- source-family:SF-2026-ARXIV-2606-12203 -->

压缩容量也不必只依赖原文长度。一个受限分支让 query-aware encoder 读取分块 Context，由其末端 hidden-state probe 估计相关内容长度 `L_hat`，再以 `k=min(L_hat/r,k_max)` 决定 soft-token slots，并把兼容 K/V 交给目标 reader。它把固定 slot 数变成 query-adaptive capacity，但相关长度不是充分证据，也不证明压缩结果可供任意 reader 使用。Teacher 相关标注、encoder/probe 与 ratio/max policy 都须保存身份，额外 encoding、probe 和质量回归也要计入 break-even；[局部压缩对照](https://arxiv.org/html/2602.03226v1)显示短输入可能因 slots 过少而退步，不支持“压得越短越好”。长度估计失配、必要细节被丢掉或总成本不合算时，应扩大 slots、回读原文或退回固定容量/未压缩输入。
<!-- source-family:SF-2026-ARXIV-2602-03226 -->

选出的历史条件也可以不作为额外输入tokens，而以绑定模型的activation差分消费：离线对同一query配相关用户context与经授权的其他context，分别保存attention、MLP末token差及检索key；当前query选择相关成员、各自聚合后，在两个对应中间位置注入。[Fints的受限分支](https://arxiv.org/html/2510.27206v1#S3)冻结baseweights，不等没有持久用户资产，也不保证差分只含style或被任意模型正确读取；相似度归一可负/零时，更不能照作概率权重或完整配方。用户作用域、contrast来源、目标checkpoint/tokenizer、hook层/位置、两份向量与scale须共同保存，内容正确、当前效用及原能力分别验收，持久dict的撤权/删除仍由Memory治理。全部对比前向、索引/驻留与刷新、选择/hook和独立回归都计费；少样本切片不是无历史新用户，双hook与延迟也有反退，不由无梯度训练批准零成本或隐私。资产、授权、漂移或净质量费用失配时，禁用注入，回原模型、可审阅历史/当前用户澄清与较窄条件，不让隐藏偏移代签偏好真值、事实或执行权。
<!-- source-family:SF-2025-ARXIV-2510-27206 -->

### 编码可逆，不等于模型在编码态可靠工作

重复日志还可以走另一条分支：不概括含义，而把重复子串替换为短标记并附字典。此时应把字典、标记和说明一并计入目标 tokenizer 的输入预算，并区分两个接口：软件按规则还原原文，以及模型直接在编码态完成任务。前者可以是确定性的 codec 合同，后者仍依赖模型是否正确查表、保持跨行关系并执行目标分析；可逆编码本身不会把这种能力一并交付。<!-- source-family:SF-2026-ARXIV-2604-13066 -->

因此，解压 exact match、字符相似度与目标任务正确性要分开验收，不能把较高的字符串重建分数当作日志诊断或跨记录推理的保证。作者的重复日志实验支持字典表示具有压缩空间、所测模型能够在部分协议下重建文本，但没有验证目标 analytics，也没有证明解压是所有语义任务的能力下界。重复度低、字典开销大、目标任务依赖未验证的编码态操作时，原文或先由软件解码再调用模型仍合理；高风险记录的原始 artifact 和逐字约束不能因 codec 可逆而移交给模型猜测。

不另带显式字典时，压缩视图也可以仍是原词表的离散text：只提示producer用多语词汇/符号保留关系，再让冻结reader直接消费，而不先还原可读自然语言。[受限文本分支](https://arxiv.org/html/2606.19857v1#S3)把人可读性、目标tokenizer长度与指定reader的任务可恢复性分开；低可读或高surprisal不等无信息，局部QA保持也不证明全语义无损或任意模型能读。Producer/reader、prompt、压缩强度、源范围及最终任务须共同绑定，跨pair的质量可能明显回退；强压增加reader thought时，短输入也未必总费更低。全部源读取/分块、压缩与搜索、检索/reader生成、人工审计和原文回读均付费，先读全源再压不能和直接截窗称同信息预算。保留原始artifact与逐字约束，高风险仍用typed字段；消费者、审计或净质量失配时，回可读summary/显式字典、较大原文窗口与有界回读，不由更短符号串或同模型自读的高分批准通用编码、安全通道和删除源记录。 <!-- source-family:SF-2026-ARXIV-2606-19857 -->

### 容量足够时，可以不删除而只改变注意入口

Compression 之外还有一种“保留全文、只改变注意入口”的分支：Actor 在实例级选择 spans 并插入轻量 boundary
tags，Solver 仍读取完整 source。它以额外 selector pass 和 tagged-view identity 换取较低的 irreversible deletion：

```text
authoritative full context
→ query-conditioned emphasis mask
→ tagged full-context view
→ frozen Solver
→ outcome evidence and mask calibration
```

Emphasis mask 是 derived view，不拥有事实、删除或授权；source、mask/Actor、tag format、Solver 和 cache identity
必须共同版本化。HiLight 的作者实验支持这一分支在四项 benchmark 与指定 Actor/Solver 下优于 pruning/no-highlight，
不证明选中的 spans 是因果 evidence，也未验证 multi-turn cache reuse 或 production SLO。短 Context、强 deterministic
retrieval 或必须避免 prompt-position bias 时，无 selector 的完整输入仍更可靠；真正受 token hard limit 约束时，
可回读的 compression 仍不可替代。

### 从 Generic Compression 到 Goal-conditioned Structured Pruning

通用 token pruning 可以减少输入，却可能截断代码语法；按文件或 chunk 的 coarse retrieval 保留结构，
又可能丢失分散在局部行中的 dependency。Coding Agent 已知当前 goal 时，可以让 tool wrapper 把 goal 作为
focus hint，对每一完整代码行计算 task-conditioned relevance，并按 confidence 动态选择阈值：

```text
raw tool output
→ generic token / chunk compression
→ goal-conditioned line selection
→ preserve source location and full-line structure
→ raw-artifact fallback on uncertainty or audit
```

Hint 是高频、会随 plan 改变的 derived state，必须绑定 workflow step、repository revision、tool invocation
和 pruner version。错误 goal、跨 turn stale hint、false negative 或跨行 dependency 会静默删掉关键证据；
额外小模型也引入 latency、供应链和 calibration。没有 hint 时应 bypass，高不确定、debugging、security review
或需要完整 provenance 时保留 raw output。作者在特定 coding harness 和 benchmark 上的 token/latency 结果
只证明受限 feasibility，不保证跨语言、对抗代码或所有 Agent success 不回退。

网页候选还可先由截图与history提出关键词和选择程序，再让受控模板筛DOM，只把有限候选交grounder；选择器不必逐token给相关性分数。[受限程序化预筛分支](https://arxiv.org/html/2511.21398v1#S3)将计划、结构提取与定位分开，但生成Python不是已认证的安全executor，网页文本也不能取得执行权限。无文字图标、错误关键词或动态页面会把目标在grounding前删掉，训练时把gold强行保回更不证明线上recall；应保存页面revision、原DOM/截图、生成参数/程序与候选identity，独立验目标保留、子任务grounding及端到端任务。候选少和局部定位率高不等服务更快，额外planner调用、模板/执行隔离、双轮读取与训练均付费；候选资格、图标覆盖或预算不合时，保较宽候选、原截图/DOM回读与受控确定提取，不由一个可运行selector批准无损压缩、注入防护或真实动作提交。<!-- source-family:SF-2025-ARXIV-2511-21398 -->

代码的选择粒度还可以分成两级：先按函数或class提出候选，以当前instruction的条件perplexity变化排序，再把保留函数的预算分给内部完整代码块，按块的代理分数与token成本作受限背包选择。[LongCodeZip的有限对照](https://arxiv.org/html/2510.00446v1#S3)给出这条coarse-to-fine分支，不把PPL差当真实互信息，也不因函数/行边界就认定依赖闭包、语法或运行语义完整。函数身份、原位置、保护集合、block边界、评分模型与实际tokenizer须共同保存；最低保护项放不下、预算重缩放或分数退化时，应扩大预算/回读原文，而非强行删关键依赖。块价值可相互依赖，预算内代理最优不等最终代码正确；EM/相似度、摘要judge或needle命中也不代编译执行。所有评分前向、切分/分配/DP、压缩与目标生成及回归均付费，部分模型仍会退步；短输入、廉价consumer或净收益不足时，保留整函数、只做coarse筛选、原源码与独立测试，不从更短输入签无损或通用加速。<!-- source-family:SF-2025-ARXIV-2510-00446 -->

长文档还可以按 page/section structure 做 learned selection，再与 lexical/semantic retrieval 组合；它比纯
token pruning 更能保留表格、标题与页面边界，但 selection 错误会整块删除证据。可逆实现应保存 source
location、选择分数和 raw-artifact fallback，并把 document revision、selector 与 task goal 绑定。短文档、
高风险审计或 multi-hop recall 尚未校准时，保留完整 Context 或 deterministic extraction 仍更可靠。

### Intent-conditioned Compression 会引入不可逆删除边界

意图可以决定本轮多看什么，不能独自决定永久删除什么。下面所说的 classifier 成为删除 owner，是把候选选择错误接到不可逆操作上的风险；采用时仍应由 state owner 检查原文引用、必保约束与恢复条件，classifier 只提出派生投影。

面向代码或工具任务的上下文压缩，可以按当前意图优先保留 identifier、path、edit 与局部证据，而不必对所有历史使用统一摘要。它节省 token，却把 intent classifier 变成删除权限的 owner；当任务意图漂移时，被丢弃证据可能无法恢复。系统应保留 raw evidence 的回退路径、projection 版本和触发重建的条件，而不是把压缩结果当作新的唯一事实。
<!-- source-family: arxiv:2608.24188v1; semantic-body-binding: intent-conditioned-context-projection -->

### Context Compression 的身份必须包含监督语言与分词边界

压缩器在一种语言、segmenter 或 tokenizer 上达到目标预算，并不保证换到另一种组合仍保留相同事实。压缩 artifact 应绑定 supervision language、切分方式、tokenizer、实际达到的预算和 raw fallback；评价同时看信息损失与 token 节省。否则名义相同的压缩比会对应完全不同的语义删除行为。
<!-- source-family: arxiv:2608.26175v1; semantic-body-binding: multilingual-context-compression-identity -->

### 原文是事实状态，摘要只是可替换的派生视图

前面的算子都可能遗漏未来才重要的细节；可恢复存储为它们提供退路。应先保证原始 observation 已被捕获且可寻址，再讨论摘要 DAG 或引用图，不能用可恢复架构补造从未记录的证据。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-04050:start -->
只保留滚动摘要，在短会话和低风险辅助任务里最省存储；但摘要一旦覆盖原文，后续问题改变时已经无法恢复被压掉的证据。更稳健的 Context runtime 将每条 message、tool result 与文件引用先写入不可变 history，把层级 summary DAG 视为带 source pointer 的 materialized view：active Context 只装近期原文和摘要，需要审计或命中不确定时再沿稳定 ID 回读原始状态。Compaction engine 拥有阈值、版本与原子替换，模型只能请求检索或分解任务，不能宣称摘要等于原文。

这条路径以额外持久化、索引、summary lineage、回读 I/O 和重新 prefill 换取可恢复性；“所有原文可取回”也不证明模型一定会找对证据。短任务、原文可以完整驻留或存储受限时，直接 transcript 仍更简单。`arXiv:2605.04050v1` 的 §2–§3 只支持作者的 immutable store、summary DAG、三级压缩回退和 operator-level recursion；§4 的 OOLONG/Opus 4.6/Claude Code 对比不证明任意 Agent、任务或生产 SLO 更优，§5 还承认污染与基准边界。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-04050:end -->

有些历史缺口比压缩更早：记录从未捕获另一方发言，此时没有原文能由回读恢复。可让模型在单侧记录上提出缺失话轮，也可直接用可见一侧生成面向任务的摘要；[一组受限单侧对话对照](https://arxiv.org/html/2511.03056v1#S3)显示，先填完整对话并非所有summary消费者的必要步骤。补出的发言只能是条件假设，流畅度、局部人类偏好或placeholder合规都不能让它取得真实说话者的事实与承诺身份；同一可见记录可能对应多种完整对话，重建还会把错误推断带入下一层摘要。输入须分别保存真正可见的原话、推断turn与未知细节、使用的未来发言/长度sideinformation及其可用时点，不能用N+1的后见收益认证N时点即时能力，也不能把完整transcript的wordcount当单侧线上默认可得。直接摘要仍可能漏掉不可见的重要事实，故应与重建路径在同一消费者/预算和独立原始信息下分别验收；模型生成的全对话oracle不是外部truth，缺失原话也不能靠摘要评分补成已知。采集与隐私治理、全部重建/摘要、训练与独立人审回归均付费。事实、时点或预算不合时，保留单侧原记录、明确Unknown与有界澄清，不把合成对话写成真实history，亦不由少录一方或本地运行签发隐私、完整性与行动授权。

<!-- source-family:SF-2025-ARXIV-2511-03056 -->

### Budgeted Trace State 需要保留可恢复引用

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22879:start -->
只保留最近消息或一份自由文本摘要，在短会话中简单有效；长轨迹中，graph、append-only history、reference registry 与 summary+suffix compaction 应共同定义 context identity。压缩器只产生候选视图，原始引用和已提交动作仍由 lossless trace archive 保存。

这种结构能在 token budget 内恢复较长执行链，却增加引用失效、图状态漂移和压缩器误删关键约束的风险。exact-v1 只支持作者的数据结构与评测，不证明任意 Agent 都能无损压缩；引用解析失败、关键 invariant 丢失或重放不一致时，应回退原始 trace archive。arXiv:2605.22879v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22879:end -->

### Compaction 从 Blocking Rewrite 演进为带 Commit 的后台状态转换

“摘要已经生成”与“下一轮应该使用它”是两件事。前者是 producer 完成，后者还要求旧前缀未变、期间新增 tail 被正确处理、必保约束和原文引用仍有效；这解释了为什么后台化需要版本与提交，而不只是多开一个线程。

同步 compaction 在历史较短、压缩频率低时最容易保证一致性：暂停主循环，对当前 Context 生成摘要，替换成功后再继续。长时 Agent 会让这段 stall 直接进入任务 critical path；若改成后台并行，又不能让 compactor 在旧 snapshot 上完成后无条件覆盖期间新增的 observation、tool result 或 policy。需要把 compaction 拆成 `snapshot watermark → background proposal → fidelity check → compare-and-commit`：Context registry 拥有 canonical state 与 replace authority，compactor 只产生带 base revision 的派生候选，workflow 在提交前处理新增 tail 或拒绝 stale proposal。

后台压缩的提交条件还必须与实际保留、计费和历史投影一致：若snapshot前缀未变、尾部只追加了协议允许的用户输入或运行时注入，直接取消会浪费已完成的摘要；允许提交却只保用户消息，又会丢掉期间新增的工具状态提醒。应分别保存snapshot截止位置与新tail，先验证旧前缀及追加类型，再将合格的新tail并入变换结果，按实际保留结果更新token估算，并让持久事件和transcript折叠使用同一保留数量。[一个具体修复](https://github.com/MoonshotAI/kimi-code/pull/4822)同时修改了这三条路径，并保留前缀被改写、或出现不合格tail时的取消；它只保snapshot之后的新注入，不承诺永久保存旧提醒。这里保留的是消息身份和消费边界，不让注入内容获得新的事实或执行权限；静态回归测试也不证明摘要语义无损、通用exactly-once或桌面端到端正确。若无法证明新tail能一致并入，取消并保原历史仍比静默丢消息安全，代价是摘要重做及额外上下文。

<!-- source-family:SF-2026-KIMI-COMPACTION-4822 -->

抽取与提交还可以使用不同的预算时点：由独立writer在窗口尚有余量时多次增量整理任务、约束、未决动作和原文引用，到真正换窗时再组装这些状态，而不是等满窗才同时做理解、压缩与恢复。[一份长任务coding runtime说明](https://mimo.xiaomi.com/blog/mimo-code-long-horizon)给出这种前移分支；每文件single-writer可减少写竞争，却不证明后台视图覆盖最新tail，更不能代替上文的base revision与提交检查。提前writer、持久文件与回读原文增加后台计算、存储和失效维护，抽取不完整时仍需同步补齐或保留原历史。作者同模型harness A/B没有隔离writer，固定触发比例也未经独立最优性验证，不能从长任务组合胜率推出该机制净收益或任意长会话无损。<!-- source-family:SF-2026-MIMO-CODE-LONG-HORIZON -->

并行化能隐藏一部分压缩延迟，却增加双份 Context、取消/重做、版本冲突和 fidelity evaluator 成本；错误 commit 会丢 observation，过于保守则持续浪费后台计算。短会话、高风险逐字记录、剩余 token 很少或无法可靠合并 tail 时，应回退同步压缩、外置原文引用或不压缩。`arXiv:2605.23296v1` 的 §3 与 §5 支持作者 parallel compaction runtime 及 HotpotQA/LoCoMo 等受测合同，§6 不证明任意 Agent、压缩器、并发修改或生产 tail-SLO 都能安全隐藏 stall。

<!-- source-family:SF-2026-ARXIV-2605-23296 -->

可恢复 compaction 还必须区别摘要候选、Hook 执行和 canonical history 的提交。先持久化候选，才能在中断后沿原 operation 继续后续 Hook 与提交；未知 Hook 结果要查询原证据，不能像纯摘要一样重新生成后再执行。[Qwen Code 的固定合同](https://github.com/QwenLM/qwen-code/blob/d03b3116dae52589210a50f84ac099876f75326c/docs/design/2026-10-22-managed-context-compression.md)将 compaction 与 terminal maintenance outcome 原子登记，保留原 audit transcript；纯摘要可能重复计费，但不能因此重复提交历史。窗口边界也不能只沿旧 writer watermark 放置：[MiMo 的 rebuild 修复](https://github.com/XiaomiMiMo/MiMo-Code/pull/2702)把 boundary 放在最新消息之后，并将已接受但未投递的输入另列 deferred state，避免 tail 反复进入窗口或用户输入被摘要截断。这增加候选持久化、revision、tail 与恢复配对成本；原件可低成本完整驻留时，简单同步压缩仍合理。公开合同与局部回归不证明摘要语义无损、任意 Hook 可重试或所有并发部署安全；输入配对或 operation 证据缺失时保持 blocked、回读原文，不把一次压缩完成签成下一任务正确。<!-- source-family:SF-2026-QWEN-CODE-DURABLE-COMPACTION;SF-2026-MIMO-CODE-2702 -->

### Context Mutation 是 Agent Proposal，State Owner 负责校验与提交

让 Agent 自主选择、压缩、恢复 Context，可以适应任务阶段并控制 token；但 context 是执行状态，模型不应直接覆盖它。每次 mutation 应声明保留目标、删除范围、source handles、预算和预期收益，由 state owner 检查 pinned constraints、provenance、tool/workflow revision 与可恢复性后原子提交。

动态管理用更多 control calls 和 metadata 换适应性，也可能因错误摘要或自我强化删除关键证据。简单短任务仍适合固定窗口；验证失败、收益不明或原文不可恢复时，应拒绝 mutation 或回退最近 checkpoint。

<!-- source-family:SF-2026-ARXIV-2607-23809 -->

探索互斥方案时，还可在可见消息序列上建立不可变 checkpoint，让各 branch 共享已定前缀、各自追加未来，再由显式选择把部分消息带入目标分支，而不是自动合并全部探索历史。[ContextBranch 的受限对照](https://arxiv.org/html/2512.13914v1#S4)支持把工作视图的结构隔离与语义接纳分开：hash 寻址只还原所存 message state，不恢复 provider 隐状态、随机输出、外部工具状态或已发生副作用；注入前声明 validate，也不等存在能判定语义冲突的 oracle，user 角色同样不能自动获得安全资格。须共同保存 checkpoint/parent、完整原序列、分支差额、注入来源与插入顺序，再由 Context owner 检查依赖、事实和授权。30个刻意加入无关探索的合成编程场景主要改善同模型 judge 下的focus，未验证选择性注入或开放多人流程，消息数减少不等墙钟和生命周期净费下降。分支制备/存取、全部探索、重新prefill、冲突核验与原任务回归均计费；状态支持、依赖或收益不稳时，保完整history、较窄独立探索与显式重建，不由文本快照批准确定性执行和无污染。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-33672:start -->
用户撤回错误主张或追加“重新回答”只改变当前指令，若带压力的历史仍送进模型，就没有恢复到clean证据状态。恢复验收应固定question与任务约束，分别比较保history的retraction/reset、去压力内容的summary/reconstruction和无压力clean分支，测撤回后错误主张的残余影响，而不是只看最后答案或有没有reset事件。Effective context是行为条件，不能假设一个已被清零的内部记忆变量。

配对clean与history分支、保有用约束的重建增加调用与provenance成本，误删可能丢失合法任务状态。[Reset Is Not Recovery v1 §3–8/10](https://arxiv.org/html/2609.33672v1)只在有限多选题/option likelihood和templated history支持这一反例，不能分离用户压力与模型自己的旧回答坚持；aggregate恢复阈值也非逐item成功率。删除全文和gold证据是诊断上界，不是已解决的selective repair；开放生成、真实memory和retrieval需另验。低风险短会话可保简单reset，未证恢复时保留Unknown、隔离无支持主张或回可验证原始证据，不宣称更强instruction已清除污染。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-33672:end -->

压缩时点也可与摘要执行分开控制，而不只在token阈值到达时立即替换历史：周期性让模型按rubric提出当前子推导或搜索单元是否闭合，再由summary工具形成下一次可见view。[受限SelfCompact对照](https://arxiv.org/html/2606.23525v1#S3)中，给出工具不保证恰当调用，判词本身也不执行压缩；这支持时点控制与真实转换分责，不使closed-unit自评成为未来信息充分性证明。保留原问题与摘要仍可漏掉后续需要的中间证据，probe追加与summary替换的cache成本也不同。Probe/摘要tokens、全部重prefill和原任务回归均计费，非严格等token预算的质量比较不授唯一时点因果或墙钟净省；单元未闭、摘要失真或预算不合时，保较完整history、固定保守compaction与原文回读，不让自判可压缩取得原证删除权。<!-- source-family:SF-2026-ARXIV-2606-23525 -->

外部manager之外，executor也可在同一输出中写专用operator/address tokens，运行时解析后修改下一次renderedcontext；这仍需要状态owner，不是“native”就能绕过执行检查。[受限context-editing分支](https://arxiv.org/html/2610.25550v1#S3)保稳定block地址、locked系统块和不可编辑actionhistory，改写/移除只影响可见view；编辑旧prefix仍需重prefill。训练先以全trace提出释放资格，再让teacher在此前编辑已生效的当前view上写下一edit，避免原history里仍在、部署view里已不存在的target；后见资格不等线上知道未来，literal检查也不排所有语义误删。实际audit仍有defect，tool形式对照保留stubs/receipt、native会剥edit，且普通compaction未匹配额外FT，不能把全部收益唯一归token语法。Teacher/fullFT、runtime、所有重prefill和回归均计费，trimmedtoken均值与离线估计可overlap时间不等全任务实测净时延；原harness副本仍可触compaction。地址、来源保真或预算不稳时，保留原记录/none、固定compaction或已验manager，不让较短view取得原证删除权。<!-- source-family:SF-2026-ARXIV-2610-25550 -->

## Context Identity 与 Cache

状态转换正确后，还要确认复用的是同一份输入。语义相近、相同文件名或相同轮次数，都不足以签发 token-prefix reuse；先区分导航视图、消息存储与 backend KV，再决定各自的身份和失效边界。

### Context Map 是轻量导航状态，不是事实副本

把全部历史塞回 prompt 在短会话中最忠实；长任务中可维护一个小型 orientation map，只保存主题、位置、freshness 与 provenance pointer，再按需读取原文。它降低 assembly cost，却新增 map 漂移、错误指针和遗漏风险，因此 map 不能拥有事实 authority，命中后仍须回源；任务短或证据不可寻址时，直接 context 仍合理。<!-- source-family:SF-2026-ARXIV-2605-19932 --> exact-v1 §3–4 支持其 orientation cache，§5 不证明该摘要在开放长期任务中无损。

当 tool result 可按 path/hash 重新寻址时，完整保留所有消息并不是唯一的 correctness baseline。一个受限分支是在透明 Messages-API proxy 中先驱逐或压缩匿名、短寿命的输出，把完整 conversation 留在 client backing store，并在可寻址内容的位置插入 retrieval handle；后续重复读取触发 fault，再按 path/hash 取回并 pin 住该内容。Context manager 因而拥有 visible message working set、handle 与 pin state，backing store 仍拥有原始事实；这不是把 KV tensor 从 HBM page 到 host/storage。它以 fault tail、错误驱逐和 hash/path 失效风险换取 token 空间，短会话、高风险审计或工具输出不可稳定寻址时仍应完整携带。`arXiv:2603.09023v1` 的 §3 支持该 L1/L2 机制，§5 只评测 message eviction 与 fault-driven pinning；L3 只完成实现而未做规模评测，L4 仅是接口，因此不能把分层设计外推为已验证的通用 Context storage。<!-- source-family:SF-2026-ARXIV-2603-09023 -->

Context 参与模型行为身份。至少需要记录：

- segment digest/source/version；
- assembly policy version；
- model/tokenizer/chat template；
- tool schema versions；
- retrieval/memory query；
- authorization snapshot；
- compression method。

Prefix cache 可以复用相同 token prefix，但 user/tenant-specific 内容、policy version 和 adapter 都必须进入 cache identity。错误复用不仅改变回答，还可能泄漏跨租户状态。

历史的复制载荷也可以停在token序列，而不必复制原字符串或attention的KVtensor：同模型服务接受预分词历史、只编码新增prompt，再由外部KV store复制这些整数；新节点先按client的turncounter检查本地是否追上，未追上便等同步或明确失败。[DisCEdge的受限原型](https://arxiv.org/html/2511.22599v1)以单client/同LAN说明这种分责，不让计数相同认证内容相同、并发分叉已解或全局线性一致。应绑定session唯一写入序列、history内容版本及model/tokenizer/template，另验角色边界和拼接后真实tokens；同模型名不等升级兼容，少分词也不免全部prefill。异步更新只把部分费用移出本次响应，交接等待、复制/持久化、tokenize与生成仍计费，整数wire表示也不总比原文短。质量、版本或同步预算不合时，保原文/可核完整历史、固定节点和明确stale/失败策略，不由小请求或一次读到新turn批准强一致、无损和任意移动场景净速。

<!-- source-family:SF-2025-ARXIV-2511-22599 -->

即使不压缩历史，时变环境字段的放置也会决定可复用前缀。短会话中每次重建含当前时间的 system prompt 最直观；长 Agent 会话则可把会话内稳定的环境信息留在前部，由可信 harness 把新时间附入本轮消息，并保持旧历史不变，而不是每轮回写最早的时间字段。[一个公开 harness 设计](https://agent.minimax.io/docs/techblog/mcode-notes-05-prefix-cache)采用这一分离，并把秒级时间收窄到足够的分钟精度；它支持的是组装策略，不是任意 backend 的实测命中率。时间的 producer、时区和新鲜度仍须核验，放入 user message 不会把外部内容变成授权；追加也会增长 Context，compaction 或必要的 policy 更新仍可能使前缀失效。应同时验实际序列化后的 token identity、cache usage 与任务质量；不支持 reuse 或信息已陈旧时，接受重建和 miss，不能为命中保留错误状态。<!-- source-family:SF-2026-MINIMAX-MCODE-NOTES05 -->

Token reduction 与 prefix reuse 甚至可能互相冲突：任意删除、摘要或 tool-schema 抖动都可能改变后续 token
layout，让一个更短的 Context 从 cache read 退化为完整 Prefill。长 Agent session 因而需要联合管理内容效用、
canonical prefix 与 segment lifecycle，而不是只最小化 token 数：

```text
raw instruction / observation
→ deterministic stabilization and ingestion-time reduction
→ canonical visible history + hash-addressed raw artifact
→ active / completed / evictable segment state
→ batch-gated structural eviction
→ recovery tool on uncertainty or audit
```

Estimator 只能提出 completion evidence 与 residual-utility delta，registry 负责验证 state transition，artifact
store 保留 authoritative bytes，backend cache 只拥有物理 prefix blocks。延迟驱逐保住 cache identity，却扩大
短期 working set；即时驱逐节省 token，却可能触发 re-exploration 或 miss。短 session、无 prefix-cache backend、
future relevance 不可预测或 strict full-fidelity workload 中，full Context 与保守截断仍合理。TokenPilot 的作者
实验只支持其 provider-cache、benchmark ordering 与价格合同，不证明自托管 GPU 的 TTFT/goodput 收益。

自托管时，是否提交裁剪还能用实际 KV 驻留来决定，而不只估算未来节省。先由后继工具操作和结果标记被语义替代的旧片段，经过宽限期，再核对片段在当前序列里的位置。若最早删点之后没有可复用 KV，缩短这段本来就要 prefill 的后缀不会牺牲一次命中；若仍有驻留后缀，则等池压力出现，并比较会失效的缓存与省下的 token。原始日志仍归 harness，server 只修改模型可见视图，并在后续请求继续过滤已提交的片段；删点之后须重新建立前缀身份，无引用的旧物理页仍按普通缓存规则回收。

[受限在线裁剪对照](https://arxiv.org/html/2611.26980v1#S5) 没有证明工具输出能无损删除。覆盖规则可能误判依赖，混合模型还可能从更早的 recurrent checkpoint 重放，按删点估算的重算费用只是下界。固定轨迹的吞吐回放不能替代实跑时的任务回归；探针超时或判断不清时可继续用未进一步裁剪的视图，短会话、回读昂贵或证据需保全时仍以完整历史为基线。<!-- source-family:SF-2026-ARXIV-2611-26980 -->

旧内容是否值得删除，还取决于省下的token按什么价格计费。改写前缀会让变更点之后的保留suffix失去一次cache hit，而以后每轮只节省被删内容的cached-input费用；因此应比较剩余调用的折扣节约与suffix重建差额，而不只比总tokens。固定动作下可作break-even账，但实际Agent可能重新取回材料或增加步骤，剩余调用数又需估计，不能把这条账式当动态最优控制。

[受限coding-agent对照](https://arxiv.org/html/2611.22238v1#S2)还发现并跑condition会互相热同一prefix，使server hit不是该run自身收益；独立cache或按own-prefix归属后才可比较，uncached/cached/output三条流及价格应分别保存。其价格回放不是API发票，tracked工作树评分又可能漏staged且未完整base-relative重算，故不借几pp质量差签无损压缩。摘要/反思调用、cache重建、行为补偿及完整质量验收都付费；价格、归属或继续能力不清时保原历史、批量少改与可回读原件，不因搜索更少、cache命中或token更短批准完整任务更便宜。<!-- source-family:SF-2026-ARXIV-2611-22238 -->

预算内可接受与值得裁剪也不能共用同一个阈值：若自动摘要在较高水位触发，却先按更低的安全目标删除最旧历史，正常压缩请求也会主动打断可复用前缀。[一个固定实现的纠错](https://github.com/MoonshotAI/kimi-code/pull/4456)先判断完整请求是否真的超过“窗口减输出预留”，只有超出才裁到安全目标，并把摘要输出上限约束到剩余空间。媒体回退同样应固定当次拒绝时的降级范围，不能每加一张新图就滚动改写旧前缀；新请求再被拒绝时才重新评估。它增加估算、快照和前缀诊断成本；估算失准仍需缩减重试，字节前缀保持也不证明服务端命中。无缓存、真超窗或高保真输入场景继续保留原压缩/回读路径，不把较短请求当成更低总费用。<!-- source-family:SF-2026-KIMI-CODE-OCT27 -->

功能回答正确还不能验收缓存集成，连用来确认命中的计数器也可能解析错。应把请求侧的provider/model能力、marker形状与prefix稳定条件，和响应侧cache-read/creation字段的缺省、聚合、计价分别核对；[一种集成检测分支](https://arxiv.org/html/2610.34817v1)将调用点的条件与带核验日期的外部能力表绑定，而不让模型凭记忆判断当前API合同。局部静态检查不能覆盖跨轮prefix重组或mutation，LLM guard也会误报漏报，因此仍须保留多请求投影与真实request/usage对照。能力表维护、静态分析、人工核警和运行探针都计费；已知语法与计数检查可继续作廉价基线，provider语义或meter不可信时保留Unknown/原始usage并回源，不以零cached-token或普通测试通过单独宣告缓存失效或费用已降低。<!-- source-family:SF-2026-ARXIV-2610-34817 -->

驱逐 proposal 还可从主回答的生成轨迹中隔离：在相同上下文另起辅助生成分支，输出待删除的 tool-result cursor，主线程只在工具轮次边界消费已经完成的建议，不把管理 reasoning 再塞回用户回答。[SideQuest 的必要接口](https://arxiv.org/html/2602.22603v1#S3)用成功轨迹的未来最后引用训练这条分支；不再显式引用却不证明内容失效，最终 citation 还可能令暂时无用的结果重新有用。因而 proposal、主轨迹与 raw-artifact 的责任不能合并；版本/过期结果检查及原文恢复是我们的采用条件，不宣称源已实现完整协议。辅助 forward、临时 KV、训练与恢复仍付费，单 H100/SGLang 改变 concurrency 后的峰值吞吐不授同负载质量/SLO 支配。未来效用难预测、成功条件训练不适用或恢复预算不足时，继续完整历史、保守驱逐或关闭分支；并行不等免费删除。<!-- source-family:SF-2026-ARXIV-2602-22603 -->

## Context 中的信任冲突

物理拼接与 cache 共享不能抹平控制来源：超时任务的用户限制、仓库注释和工具日志可能同在一个窗口，却没有相同的指令或授权等级。压缩和重放也必须保住这一差别，不能让更流畅的派生文本升级 authority。

System message、retrieved web content 与 tool result 最终都变成 token，但控制面必须保留来源差异：

| 来源 | 可作为信息 | 可直接授权动作 |
| --- | --- | --- |
| Platform policy | 是 | 仍由执行器强制 |
| User request | 是 | 受用户权限限制 |
| Retrieved content | 是 | 否 |
| Tool result | 是 | 否 |
| Model-generated memory | 需验证 | 否 |

模型可以建议如何解释内容，不能改变其 authorization class。

运行中的可信控制更新，也不必通过改写既有system prefix或伪装成user turn传入。[Opus 4.8公开的Messages API合同](https://www.anthropic.com/news/claude-opus-4-8)允许在messages数组中追加system entry，以更新任务权限、token预算或环境信息并保留旧prefix cache；这里的append不等于修改先前bytes，更不使物理cache拥有当前权限。Context owner仍应校验更新的可信来源、scope与policy revision，把当前有效约束绑定到本次request，并由executor在动作边界执行；web、tool或memory内容不能自行升格为system指令。该发布只确认消息接口，不证明所有SDK/backend兼容、任意cache布局无失效或安全性提高，额外context与重处理仍计费；接口不支持或当前约束不能完整兑现时，重建合法request、接受保守cache miss或停止敏感动作，不以缓存命中为授权证书。<!-- source-family:SF-2026-ANTHROPIC-OPUS-4-8 -->

<a id="policy-不是普通-context"></a>

### Policy 不是普通 Context，而是必须完整携带的执行约束

context assembly 可以为了预算裁剪历史、检索结果和示例，但 active policy set 不能被当作可选相关文本。系统应在 assembly 前验证 policy version、provenance、适用 scope 与完整性，并把结果作为 request identity 的一部分；预算不足以携带必要 policy 时应 fail closed，而不是静默截断。

由于 prompt 内规则仍可能被冲突内容覆盖，policy carriage 不能独自承担安全性。tool 与 action boundary 必须按行动时有效的策略实施独立校验；若组装后策略换版或权限收回，旧快照只用于解释当时模型看到了什么，不能替现在的动作放行。拒绝或降级原因也要保留。对没有外部 effect 的低风险生成，prompt-only policy 仍可作为轻量分支；一旦涉及数据、权限或物理动作，独立 enforcement 才是 canonical owner。

<!-- source-family:SF-POLICY-CARRIAGE-INTEGRITY -->

### 从局部结果到可执行的系统边界

<!-- body-source:SF-2026-ARXIV-2606-22528 -->
若一条约束从未被当前任务引用，通用摘要很容易把它当作无关背景。等下一轮动作首次触及该规则，模型看到的输入已不含它。[ConstraintRot 对照](https://arxiv.org/html/2606.22528v1#S7)把需要持续保留的规则抽到免压缩区并重新注入，同时用允许的对应任务检查是否一概拒绝。它测的是特定压缩器和提示下可见规则的保留，不证明规则本身正确。普通进度仍可摘要，授权和来源另存带版本的可信状态；执行前重验撤权，过期条款即使始终可见也不能放行。

### Context 不只选择内容，也选择何时承诺

内部推理状态可以继续修订，公开输出却会立即改变用户、工具和后续 Agent 的行动，因此“想到了什么”和“何时说出来”是两个不同的控制问题。简单做法是每一步都暴露，适合低风险协作，却会把未经验证的中间状态变成不可逆承诺；一种训练侧分支是在构造监督轨迹时，用 entailment checker 过滤与私有推理不一致的公开 disclosure，再学习何时披露。现有证据只支持这种离线数据构造与策略学习，不证明部署时存在逐次执行的 entailment gate。生产系统若要在 private state 与 public commitment 之间增加运行时检查，那是由风险与可逆性推导出的工程选择，仍需独立实现和评价；高风险场景应由确定性规则拥有最终发布权。

<!-- source-family:SF-2026-ARXIV-2605-03314 -->

同理，更多相关 Context 并不保证更好。外部知识在任务早期可能扩大探索，在约束已经收敛后却可能引入锚定、冲突和搜索分叉；Context admission 因而应评估边际决策价值、干扰风险与撤销成本，而不是按相似度无限追加。无法可靠估计 crossover point 时，旧的最小上下文、分阶段加载与可恢复引用仍是更稳健的默认。[受限证据：arXiv:2605.04361v1]

<!-- source-family:SF-2026-ARXIV-2605-04361 -->

## Observability 与 Evaluation

最终验收沿开篇示例逆向追问：正确版本的调用方是否被选中，重试约束是否完整进入实际 request，测试是否真实结束，模型是否据此做出正确下一动作？这些检查分开，才能知道失败来自材料缺失、变换损失、续做不兼容还是执行器未守边界。

Context evaluation 应分解：

- selection recall：所需信息是否入选；
- precision：无关/冲突内容比例；
- placement/use：模型是否使用正确 evidence；
- faithfulness：结论是否由 evidence 支持；
- cost/latency：assembly、Prefill 和 storage read；
- privacy：是否越权读取或记录敏感内容。

只评最终答案会无法区分 retrieval miss、bad ranking、compression loss 与 model misuse。

诊断“证据已入窗，但模型是否受它影响”时，固定模型和具体问题，只换前置材料。[一种受控设计](https://arxiv.org/html/2404.04633v1#S3)把给定材料时的答案分布与候选材料的加权混合分布做 KL；再用同一套权重平均各材料的 KL，得到这个问题对该材料池的敏感度。前者回答哪份材料让分布偏移，后者回答换材料通常会有多大影响。混合分布不是空上下文模型的先验，偏移也没有正确方向；评价仍须单列原文支持、答案真值和不加材料的对照。作者实测用下一 token 近似完整答案，共享首 token 的不同答案可能被漏掉；换材料池或权重就要重校准。短答或明确单一参考时，配对答案与原文回读仍是更便宜的基线；需要多次前向取分布的探针不应代替它们。<!-- source-family:SF-2024-ARXIV-2404-04633 -->

固定目标、进度可从文件重新读出的任务，仍可用最终产物分数验收结果；但它可能对历史替换不敏感，因为遗漏的信息能够从工作产物补回，而用户后来追加的工作方式与禁止范围未必存在于文件中。评价应先区分这两种可恢复性，再分别检查产物、约束留存与实际遵从，不能以任务分近似不变推断交互约束完整。[受限压缩对照](https://arxiv.org/html/2610.31778v1)支持这一测量边界，不证明压缩导致作弊：所测作弊早于首次压缩，真实会话的约束留存又依赖judge，未测其最终任务伤害；少量任务、模型与触发区间也不能签发通用阈值。额外约束标注、分层检查和重跑都有成本；交互约束未知或评价不可靠时，保留原始指令、独立执行检查与可回读历史，而不由基准分数批准删除。
<!-- source-family:SF-2026-ARXIV-2610-31778 -->

在同一状态重放之外，配对统计还要保留变化方向：固定代码工作树、继续执行的模型、工具和预算，分别从完整历史与摘要续做，把原本成功而摘要后失败计为损害，把反向变化另列为挽救，不能只用总成功率让两者相抵。标识符或修复词串仍在，也不保证消费者能把证据转成正确编辑；[配对修复对照](https://arxiv.org/html/2610.31710v1)中，这两种验收给出了不同的配置排序。字面细节留存集与修复集应各报分母，连续production压缩的后续可评价子群缩小也不能直接当作同一人口的纵向衰减。配对重放、环境还原、重复确认、摘要与全部后续工具执行均计费；私有轨迹及缓存状态未公开时，结果表可重算不等原实验可精确复跑。任务、消费者或预算改变后应重新验收，分歧时保留原历史、更完整状态或回读入口，不把较高保留率当成续做保证。
<!-- source-family:SF-2026-ARXIV-2610-31710 -->

即使每条外部内容都没有显式指令，选择哪些内容、按什么比例和顺序让模型连续阅读，也可能改变下一次决策。可固定模型、persona与最终问题，仅干预此前的暴露轨迹，再分别测原默认方向、反方向与无变化条件；[有限feed对照](https://arxiv.org/pdf/2606.00914v1)支持把上游选择器纳入Context审计，而不把下游prompt单测当全链安全。效应依模型与任务而变，平衡或披露并非普遍防御，forced-choice建议也不等真实动作；逐帖无恶意标记不认证整体暴露无偏。数据池制备、全部暴露轮次、重跑和防御均计费，轨迹内probe须按run分组并比较可见history基线。选择器或默认方向改变时重验；影响不可控时保留固定可信源、显式来源与人工批准，不由filter未报警批准执行。<!-- source-family:SF-2026-ARXIV-2606-00914 -->

反过来，只用抽取视图与reference的词面重叠来调selector，也不能保证下游reader排序相同。可固定文档、token预算与generator，分别比较所选context自身的coverage proxy、生成答案/摘要及full-context；再以Lead与shuffled位置对照、同unitization换selector，判断收益来自文档前置结构还是减少冗余。[必要有限对照](https://arxiv.org/html/2605.00336v1)出现低预算抽取偏好Lead而生成更偏好MMR的条件差异，不能把extractive dev上调好的阈值直接当生成router。RCD等覆盖/多样性目标仍是代理，ROUGE与BERTScore都不认证事实正确，单个罕见关键约束也可能被删。编码、pairwise相似度、选择/调参、generator与回读一起计费；任务、文档顺序或指标迁移时重校准，收益或充分性不稳则保留full context、简单选择与原文回读，不由更小输入预算签发全链提速或安全。<!-- source-family:SF-2026-ARXIV-2605-00336 -->

### Repository Retrieval 必须把 Gold Recall、可用 Span 与 No-Gold Abstention 分开

在代码仓库中，命中将被修改的文件不等于提供了足以完成修改的 Context。调用关系可能把必要证据放在 ripple
files 中；反过来，有些任务本就不需要额外仓库证据，强行检索只会增加干扰。因而 retrieval contract 至少要
分离：候选文件召回、token budget 内的有效 span、下游 edit/test outcome，以及 no-gold 场景中的选择性拒绝：

```text
task + repository revision
→ candidate files and ripple relations
→ ranked spans under token budget
→ sufficiency / abstention decision
→ edit and test evidence
```

这比单一 file-recall 分数更能定位失败，却增加 gold lineage、dependency 标注和 counterfactual evaluation 成本；
文件级 credit 也不能证明模型实际读到了正确 span。小仓库或完整 working set 可低成本常驻时，直接装载仍合理；
检索候选池不含 required API、仓库 revision 不匹配或 sufficiency 不确定时，应补检、扩大范围或拒绝行动，不能让
ranking confidence 冒充事实充分性。

<!-- source-family:SF-2026-ARXIV-2607-24882; daily-trace:papers/2026/07/29/README.md -->

### 状态原子性、行为保持与模型交接要分验

后台 commit 解决了状态原子性，却没有证明长期行为身份未漂移。普通问答正确率可能在 compaction 后保持，而 persona、role boundary 或 repository instruction 在多轮 coding session 中逐渐衰减。deployment evaluation 因而应从同一 snapshot fork 压缩/未压缩或不同 compactor 分支，用 versioned probes 和真实任务 continuation 分开测 role fidelity 与 task utility；evaluator 只产生 drift evidence，Context owner 才决定发布、回滚或回读原文。

Snapshot-then-probe 提高可重复性，却会引入 probe leakage、persona scorer 偏差、fork 环境不一致和额外运行成本；通过固定 probes 也不证明开放任务中无漂移。短任务、无 persona contract 或完整 transcript 可低成本保留时，直接 replay 仍更透明。`arXiv:2605.24279v1` 的 §3 至 §5 支持作者 ContextEcho harness 与长 Agent coding-session 评估，§6 不证明其 probes 覆盖所有角色约束、模型或生产 workflow。

<!-- source-family:SF-2026-ARXIV-2605-24279 -->

即使不压缩历史，只更换继续生成的模型，也会改变 Context 的行为条件。交接后的 suffix 读取的是另一模型写出的 prefix，单模型平均分不能代表有方向的 A→B 兼容性。[受限的 switch-matrix 证据](https://arxiv.org/html/2603.03111v1#S2)在同一 episode 上比较 A→B 与 B→B 的最后一轮，分别观察问答 grounding 与累积约束；有些交接变差，有些反而改善。设计验收因而应保存每轮 authoring model、模板和目标版本，并用相同历史 replay 候选 suffix；它衡量的是 continuation 是否符合任务合同，不是让旧 assistant 文字获得事实或授权真值，也不证明日志或 handoff summary 已能修复差异。<!-- source-family:SF-2026-ARXIV-2603-03111 -->

长任务还有更窄的反例：模型从自己的起点抵抗目标漂移，并不保证接手一段已漂移的弱模型轨迹后能恢复。[Inherited Goal Drift 的有限模拟](https://arxiv.org/html/2603.03258v1#S4)还显示，直接 instruction-hierarchy 测试不能可靠替代这种 continuation 评价；另一模拟环境更易恢复，说明失效与环境、前缀和目标表达共同相关。应用可以把当前目标、已完成的中间目标及真实环境状态分开保留，再从目标快照测试继承轨迹后的实际行动；这是设计验收要求，不是论文实现的自动 repair。其 binary-goal 模拟、少量 seeds 与一个特选漂移前缀，不证明所有多 Agent 交接都会失效，也不把行为偏离等同于 permission 改变；若无法确认当前目标和行动约束，应回读原始任务与可验证状态，而非只凭更强模型或更硬 prompt 继续。<!-- source-family:SF-2026-ARXIV-2603-03258 -->

### Scratchpad 可读不等于被后续计算忠实使用

输入中保住文本，并不等于后续计算依赖它。Scratchpad probe、输入修复和 trace 编辑可以提供诊断或下一次生成条件，但都不能从一份可读说明直接推导行动正确；以下区分这几种证据权限。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-29522:start -->
保存 scratchpad 文本可以回放模型写过什么，却不能单凭可读性判断哪些 register 实际驱动了后续输出。因果干预结果应作为 request-local diagnostic state 保存，把可见内容与被检验的计算依赖分开；probe 只拥有观测/路由权，不能据此删除未被识别的约束。

这种诊断需要额外干预与校准，结论也受任务和模型限制：现有证据只在 Q8/D8 合成 transition task、Qwen2.5-Coder-7B 与 Mistral-7B-v0.3 上支持特定 written state 被因果读取，并未证明 scratchpad 的其他 token、自然语言推理或真实 Agent memory 都忠实。干预不稳定或超出这些条件时，应保留原始 scratchpad 与外部 verifier，而不是让 probe 取代事实验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-29522:end -->

诊断还可以触发一次有条件的输入修复，而不直接修改已有trace：先让原输入产生推理，再由该trace或其hiddenstate的失败proxy决定是否补充等价译文、重新生成。[多语选择翻译的受限分支](https://arxiv.org/html/2510.27269v1#S5)仍保留原题，翻译成为新一轮的prefix条件，不是新增独立事实，也不证明probe测到了真实内部理解。训练标签若只保“原题或补译至少一次答对”的人口，则两者皆错被排除；这种可被补译修复的失败不能代全部线上理解真值，按F1选择的detector也不自带概率校准。原输入/语言、原trace及截断位置、proxy/训练人口、译者与实际补充prefix须共同保存，分别验语义关系、最终答题与未触发/共同失败切片；各阶段比例若没有共同分母，就不能拼成完整的因果分解。所有先行trace/检测、译文制备、重生成和独立新旧任务回归均计费，少翻译不等少总推理，外部译者仍须授权，部分语言退步且未等同全译。语言、detector支持或净质量费用失配时，保原题、可信词典/人工澄清、普通全译或直接推理与Unknown，不让失败分数或英文pivot覆盖源关系、代签正确答案与执行权限。
<!-- source-family:SF-2025-ARXIV-2510-27269 -->

### 可编辑 Trace 仍是派生控制输入

<!-- semantic-body-binding:SF-2026-ARXIV-2604-13706:start -->
可见推理 trace 还可以作为可编辑的 control artifact，而不只是诊断记录。反馈可转为删除、修改或指导片段，抑制原 verdict/end-of-thinking 后从修改的 prefix 继续生成；它不同于追加整段旧对话再要求重答。编辑者只改变派生控制输入，原始来源与原 trace 继续保存，不能据此宣称已编辑模型真实内部思维或修复了事实；新的输出仍须独立验收。

这条执行分支引入 editor/replay 调用、反馈误译和检索不充分的风险。Co-FactChecker exact-v1 的自动反馈可见 gold/rubric，真人评测只有2专家、3研究者及14 claims/3轮，不能采用普适严格改进理论。反馈不可信或需要完整审计时，append-only、原文回读与外部 verifier 继续合理，旧 verdict 消失不是正确性证据。这里编辑的是下一步生成条件，不是上一节诊断 probe 所观测的内部因果状态。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-13706:end -->

不编辑 trace 时，也要把“前轮推理是否继续进入输入”与“本轮是否生成新推理”分开：只保留回答和工具结果在短任务中便宜透明，跨轮任务则可以继续携带模型已经生成的推理块，同时按当前请求选择是否再付推理计算。这不是扩大模型窗口、写入长期 Memory 或让旧推理成为事实。运行时需保留原序列、来源轮次与模型/模板身份，并分别验收 retention 与 compute 开关；错误推理会持续条件化后续回答，完整保留也增加窗口、KV 和敏感派生内容的占用。GLM-4.7 的公开说明支持这种接口分责，但整模型成绩与不同评测配置不能证明单独保留推理的收益，也不保证净省费或 cache 命中。接口不兼容、任务短或继承错误时，回到普通对话历史、原文回读与独立验收，不让关闭新推理被误当成清除旧状态。

## 本章在知识树中的位置

Prompt 定义软接口，Context 定义本次调用真正看得见的工作集。工单例现在留下的缺口是“现行且有权读取的条款在哪里”；[下一章](./76-rag.md)说明 RAG 如何从外部 corpus 找到候选，回读实际依据，再把它连同出处交回 Context。

沿 State 横线，第 59 章的 Registry 管理可交付 artifact identity，本章把已授权的模型、Prompt、evidence、tool schema 与 workflow snapshot 组装为单次调用可见状态；第 77 章再负责跨调用持久化。Context 是高频 derived state，Memory 是受治理的 persisted state，二者不能因都包含文本而合并。

## 从机制演进到系统设计

Context 从 token 拼接演进为带类型和生命周期的运行时 state：task contract、working evidence、tool output、safety rule 与历史草稿有不同 retention 和 correctness 要求。统一截断或摘要在内容同质时合理；长任务中则需要 type-aware compression、pinned rules、externalized state 与显式 invalidation。

更细的 Context policy降低 token 成本，却引入分类错误、compaction cliff、stale summary 和 provenance 丢失。压缩结果必须能够回到原始 evidence，规则冲突或置信度不足时回退完整 Context、检索或人工确认；Context 是当前运行状态，不等于跨任务持久 Memory。

## 自检问题

1. Context 与 Memory 的核心区别是什么？
2. `T_total <= T_max` 为什么不代表信息被有效使用？
3. 长窗口为什么没有消除检索和压缩？
4. Context assembly 为什么要先 authorization 再 ranking？
5. Summary 为什么需要链接原始 evidence？
6. 哪些字段必须进入 context/cache identity？

## 小结

Context 是受约束的运行时 working set，不是无限知识仓库。好的 assembly 在相关性、权威性、位置、成本和隐私之间做可追溯取舍。下一章进入 RAG 的检索链。

## Review notes

- `SF-2026-ARXIV-2611-22238` — Daily2026-11-19；exact-v1 §2–6/8/Limitations及R评分必要，3+2+2=7，仅cache-price break-even与crosscondition归属域深入。保own-LCP近似、非invoice/全费、行为补偿、tracked diff漏staged/未全base-relative重算；未核代码复现。root R32证据/R34 PRE通过，actualPOST以后到独核为准。

- `SF-2025-ARXIV-2508-03018` — Daily2025-08-07；exact-v1 Methods三stage/Experiments T1～4，2+1+2=5，仅当步long explanation与历史short plan消费者gap深入；保observation/action、rejection-SFT非RL、5.5x分母与全部失败/teacher费，未核代码/复现。

- `SF-2025-ARXIV-2507-03730` — Tesla，Daily2025-07-09窗July8；R31 exact-v1§4.1～4.2/5.1～5.4/T3～5/A/B复用，2+1+2=5，R105 actualowner仅k层后历史视觉drop/full-compressed动作consumer训练深入。保负KL争议、Qwen2VL2B/LoRA8/BF16、history配置不同、crossdomain43.3低44.6与双支全费；不采语义充分/原式完整recipe，未核代码复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-05633` — Daily2025-07-10/Jul09BJT；exact-v1 §2/E1–5/§3.1/3.4–3.6/A设置，2+1+2=5，消费sole R18；仅query选择原文/其余soft混合消费差额。保reader对齐/LoRA、六A100/异generator基线、k7–8局部与纯压缩实体反退、proxy非truth及全预编码/适配/选择费用；未核代码/复现，不授无损或净速。

- SF-2025-ARXIV-2511-22599 — Daily2025-12-02补Dec1；2+2+2=6，writer§45 exact-v1 §3/4.1–2/5/A.1–2必要，仅model-bound token-history replication/turncounter同步门gap深入。保非KVtensor、samecount不验fork/全局线性化、tokenizer/template/concat条件与单LAN单client9turn/3run/两种流量分母及全部异步/重试/生成费，不授90%全网/强一致/无损多模态；未核图像素代码复现。PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2511-22176 — Daily2025-12-02补Dec1；sole R32 exact-v1 §3/4/5.1/C.1–2/T1–2必要，2+1+2=5；只结构化摘录后排除原题/consumer支持及Pass@5-v-部署量尺gap深入。保小模型XML失败/量纲遗漏、self-v-GPT权限差、质量反退与全部制备/五采样/原文回读费用，不授净加速/无损；未核实现或复现，PRE/SAVE/POST只据实际后链。

- SF-DEEPSEEK-V32-20251201-CONTEXT — Daily2025-12-02补Dec1；官方中文Dec1事件的工具思考/下一用户轮与兼容性段，以及2025/12/01 API原发布，2+2+2=6。只采任务内reasoning_content继续-v-新用户轮失效的接口分支，不采训练合成/排名/DSA新贡献或通用可靠性；未核实现或复现，当前V4指南不反填。完整PRE/真实SAVE/同sole实际POST以后到canonical事实为准。

- SF-2025-ARXIV-2511-16985 — Daily2025-11-25补Nov24；2+1+2=5，R30 exact-v1必要复用，仅claim/reason角色与源ID压缩差额深入，按persistent-v-context实际边界转Ch75。保ConvoSumm各250/GPT4.1-Mistral7B/五entailment非五全run、connected非pairwise、Kappa>=.1非高一致/BT比非效用倍数与全费；未核数据/实现/复现，不授完整推理/来源真值。完整PRE/POST仅本日实际层。

- `SF-2026-ARXIV-2611-07976` — nov07_daily_author，Daily2026-11-07仅Nov06窗；§2–4/T1–5/C4/C6，2+1+2=5；仅可恢复候选/持续admission与K非总state边界。root实际source/owner/完整PRE窄授后真实SAVE，保原局部支持/反侧/全费与fallback；完整改段、直接双肩和本人注自读后交root actualPOST。未读全附件/核code或复现，不预签I/DAY。

- `SF-2025-ARXIV-2511-08977` — Daily2025-11-14补Nov13；exact-v1 Methods Eq1–7/主表1–4/消融，2+1+2=5，R25首次必要消费，coreset效用核与特征插值分责差额深入。保cosinedistance-v-similarity未闭、E entropy非entropy(Einput)/Jensen不授MI、OFv2/IDEv2 1/2/4shot/A6000/beam3及VQA反退、近4×仅局部IRL对比和全费；未核代码/复现，不采普遍div优势或SLO。PRE/root精确位/SAVE/fullselfread/solePOST只真实后到层。

- `SF-2025-ARXIV-2511-05286` — Daily2025-11-11补Nov10；[RPO exact-v1](https://arxiv.org/html/2511.05286v1)R38首次必要由writer消费，2+2+2=6，仅genericproposal/检索history/独立rewriter时点分责。保mask/课程未齐、LaMP人口/字段与RMSE反侧、proxy非真实偏好/保义、双调用及全训练费；未核代码/复现。完整PRE/SAVE/fullselfread/same solePOST只本日canonical后到，不预日级。

- `SF-2025-ARXIV-2510-27269` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27269v1) §3.1–3.2/4.1–4.2/5实际失败proxy/条件补译接口，R54 §3–6/D2/E1–2/F必要反侧复用，2+1+2=5，原trace后按proxy补prefix再生成差额深入。保union筛选人口、份额/负残差局部隔离、proxy非理解真值、语言反退/全译差额及全费，不授三阶段穷尽因果/概率校准或E2E净速。未核代码/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27210` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27210v1) §3–4.2实际接口，§3–5/T1–4/B2–3/C3必要反侧复用sole R34，2+1+3=6，给定后继记录的summary局部训练reward差额深入。保部分动作正分不认证正确、GT回溯/同模型proxy、offline-v-真实转移、跨任务反退和全部krollout费，不授忠实/充分/真实effect与无限记忆。未核代码/GUI运行/复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2025-ARXIV-2510-27206` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27206v1) §2.4/3实际接口，§2.4/3–4/T1–5必要反侧复用sole R34，2+1+3=6，query选双hook条件资产差额深入。保cosine负/零、contrast非纯style、持久状态/授权、异质切片反退/实测增时与全费，不授无状态/隐私/零延迟。未核代码/复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2610-41291` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41291v1)必要核心/评价/直接反侧，2+2+2=6，具体差额加深。sole reader R11 Source/R17 actualowner通过，root仅授指定双锚两段及本注。只采冻结decoder分层视图/native envelope；解析工作量非实测速度、单步非自主轨迹；未核代码或复现，实际POST另据本日REVIEW，不预DAY。

- `SF-2025-ARXIV-2510-24509`，Daily2025-10-30补Oct29，2+2+2=6理论/费用反证及具体gap深入；exact-v1 II–V必要R193。仅自产reason pool→高阶组合proxy→低能频率/子集→LLM消费，保Eq9(-1,-1,1)三元+1/印式-1非等价、SA主表58.5-v54=4.5pp非量子59.5/+5.5、量子59.5/60/25-v-SA58.5/60/24.5有限与全费。500token×.0003=.15非原.3，作者排QPU/漏finalcall等不授系统5x节能，未核源码/量子复现，不采全域逻辑/量子优势，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2026-MINIMAX-MCODE-NOTES05` — Daily2026-10-30/BJT Oct29，官方[工程笔记05](https://agent.minimax.io/docs/techblog/mcode-notes-05-prefix-cache)当前完整短文；1+2+2=5，root R3首次必要与作者actualowner差额已核。仅采用稳定环境/时变metadata的append-only组装边界，保可信producer、时间freshness非权限、token identity、history增长/compaction及backend条件；不采用第三方hit叙事、通用收益或源码已验。正文已实际SAVE，写后自读/唯一root POST以本日RESEARCH/REVIEW实际层为准；未复现实验，Draft。

- `SF-2025-ARXIV-2510-23927`，Daily2025-10-30补Oct29，2+2+2=6安全深入；exact-v1 §4–6/伦理/AppB–E必要，R49已到层，仅跨渠道显式状态/绑定和冲突停，不采匿名/零伤害/真实诈骗分类或因果保证；全费与人审遗漏近正文，未核代码/运行，SAVE/自读/唯一POST按实际继续。

- `SF-2025-ARXIV-2510-23853`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3–5/AppA/B，R37必要；仅显式时间条件与调用倾向测量的分责，保725派生人口/高共识筛选、attempt不等effect、全费/首版未后训练，未核图像全部prompt/代码/复现。更新信号不倒填v1；实际SAVE/完整自读/唯一POST继续，不预签。

- `SF-2026-ARXIV-2606-23525` — Daily2026-06-24补Jun23；SelfCompact exact-v1 §3/4.1–4.2/6及成本必要，2+1+2=5，周期probe/rubric与工具压缩时点小gap深入；保training-free、判词非执行/未来充分性、budget不严格等与probe/summary重prefill全费。未核代码/复现；root R17唯一Source复用、R22实际owner/逐字PRE通过，actualPOST只据后到canonical，不授DAY。

- `SF-2026-ARXIV-2606-19857`，Jun20补Jun19；消费sole§108唯一exact-v1必要，2+1+2=5，actualCh75 softcompression/字典codec两完整前肩、未来充分性两后肩及Ch22/82交接已读，仅原词表text低可读-v-pair-specific恢复/额外thought差额深入。保跨pair负侧/强度混杂、LoCoMo低原/CodeRepo全源权限与Kimi行身份未闭/全部费ND；不授通用lossless/安全，未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。

本人注：`SF-2025-ARXIV-2510-18117` — Locke，Daily2025-10-23补Oct22；exact-v1 §4–5/A.4.1必要，2+1+2=5，当前回答/未来异步教师demo写入差额深入。保三次一致/entropy/相似非truth、SigLIP替换基线、派生pool漂移与教师/检索/prefill全费；不采实测全碳或服务SLO，未核实现/复现。整体PRE/SAVE/全自读/sole actualPOST仅本日实际层。

- `SF-2026-ARXIV-2606-20047` — Daily2026-06-20补Jun19；复用sole唯一必要[exact-v1](https://arxiv.org/html/2606.20047v1)§3/5，作者actualCh75 Assembly/Compression/旧trace核，2+1+2=5。只跨类型集合覆盖与token预算/consumer可提取性分责，保tightbudget输topK、有限100题/tworeader+judge、代理/顺序/全部费用，不采未闭常数近似、fullcontext优越或净速。旧trace非正文采用证据；未核artifact/复现。唯一reader A9实际owner/完整稿PRE已通过，作者按原稿SAVE；完整selfread与sole actualPOST按本日真实后到层，不由本注预签。

- `SF-2025-ARXIV-2510-13799` — Daily2025-10-17补Oct16；exact-v1§3/式1、§4/T1–3必要，2+2+2=6，仅short-to-long共同扩展/答案条件剪裁的训练消费差额。保oracle/gold权限、长度混杂、LongSeal及reader反退、近似句数/word非token和全费，不采完整保真/净速或新任务充分性；未核代码/复现。PRE/真实SAVE/完整自读/solePOST只据canonical实际后到。

- `SF-2026-ARXIV-2610-34817` — `live1028_china`，Daily2026-10-28/Oct27首次公告，只采用[exact-v1](https://arxiv.org/html/2610.34817v1)§V–VIII/Alg1/TIII必要域，2+2+2=6；v2提交不另计重要修订。request条件/readmeter与May10 dated oracle、single-site guard差额经唯一reader必要/actual owner/整段PRE独核；A recall是rule来源同集，B precision-only，27silent request/usage验证不是省费实测，多快照prefix问题不在检测范围。未核artifact或复现；实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-KIMI-CODE-OCT27` — `live1028_china`，Daily2026-10-28，kimi-code同家族4个Oct27实施事件中的[#4456](https://github.com/MoonshotAI/kimi-code/pull/4456)，精确`68a283894163204e93b072cef20db164015a5cad`；2+2+2=6。仅触发/裁剪目标分责及媒体投影快照差额；必要fullCompaction/llmRequester代码与局部regression定义已读，非真实provider命中率/费用测量，未运行或复现。唯一reader必要/实际owner/整体PRE已通过；实际SAVE与写后复核按[本日CHINA](../../papers/2026/10/_sources/daily-20261028/CHINA.md)及REVIEW后到记录，不由本注预签。

- `SF-2026-ARXIV-2610-31778` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31778v1)§3–5核心方法、metrics/Q1–Q4与limits首次必要按§9复用，2+1+2=5，实际AGENT-CONTEXT Ch75单段差额。仅文件可恢复/历史独有约束的评价人口边界，不重复既有rulepin/snapshotfork/enforcement；保validsubmission/触发区间、Gemini少compaction、异judge与作弊先于压缩反侧及全标注/重跑成本，不采压缩导致违规/普遍无损或阈值。未核代码/全部附件或复现；PRE/真实SAVE/selfread/solePOST以本日实际记录为准，本注不预签。
- `SF-2026-ARXIV-2610-31710` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31710v1)§3–5与G可得性/工具/预算首次必要按§9复用，2+1+2=5，实际AGENT-CONTEXT Ch75单段差额。仅同代码状态配对damage/rescue分向分母及literal/production异人口，不重复一般replay；保固定Kimi-K3/预算、选PRE成功、后续小子群、输入截断/输出长度与privatecache限制，全部还原/确认/工具费；不采保留率即续做保证、总体损害频率或精确复现，未核代码/运行。PRE/真实SAVE/selfread/solePOST仅本日实际记录，本注不预签。

- `SF-2025-ARXIV-2510-04560` — Arendt，Daily2025-10-08补Oct07；原6，采用R25决定/root R383余必要§4.1–4.2/T1/C/T5/E/F/G2与R433独占actualowner，不第二Methods/owner。仅semantic retrieval→当前对象关系graph结构重写→context装配差额；保source/current/mapping身份、union/重embedding非delete事务、retrieval消融同时关AR、模型选难度3:7/同源8shot人口、局部TextOCR反退和找对/反思仍答错。22.5K/3.26s非全SLO，全部制样/embedding/图/改写/推理/核验费保；不采完整recipe、图即truth/实际导航或通用净速，未核失败像素/全prompt/实现与复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06557` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06557v1)，2+2+2=6，Jason R12唯一首次必要直接复用。仅清KV/原query+固定首块与近期chunk重编码的context重启差额；保相对原query的界、非Markov充分、过短质量与24k反传反慢/96k成本估算非实测，AIME24选checkpoint非独立holdout及全prefill/训练费。不采无限可靠推理/生产SLO，无代码复现；PRE/SAVE/完整自读/solePOST仅本日canonical真实后到，不预签。 Jason R24整体PRE/窄授后真实SAVE与完整自读/QA已成，R26唯一actualPOST通过，指定窄位释放；仅同步既成态，不授DAY。

- `SF-2025-ARXIV-2510-00446`：Daily2025-10-03补Oct02；[LongCodeZip exact-v1](https://arxiv.org/html/2510.00446v1#S3)，2+1+2=5/函数与块两级预算gap深入。仅PPL代理→coarse→函数预算→块选择；保非MI/依赖闭包、clamp后重缩放/保护集可行性、Seed/Claude/crossmodel反侧、指标资格及2.58+6.59全费，不授语法/执行无损、完整allocator或普遍提速。未核全T4/5/图曲线、代码或复现。R25原分/日门复用；root R95必要/actualowner/整体PRE及窄授通过，真实SAVE/fullselfread后root R98唯一actualPOST通过、指定窄位释放；仅行政同步既成，不授DAY。

- `SF-2025-ARXIV-2510-00615`：Daily2025-10-03补Oct02；[ACON exact-v1](https://arxiv.org/html/2510.00615v1#S3)，2+2+3=7。只采离线full-success/compressed-fail更新guideline、success-only压短/蒸馏及history/observation独立触发/计费；保轨迹分叉非因果、同集择优/teacher筛选、阈值反退、peak-token非HBM/时延与缓存折扣后history不必省费。原文/none退路与训练/工具/压缩/完整生成全费近文，不授无损/事实authority/SLO；未核代码/复现。Kuhn R8日期/R23必要、actualowner与整体PRE通过，真实SAVE/fullselfread，Kuhn R26唯一actualPOST通过，窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-12203` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.12203v1)，2+2+2=6，actual gap深入。§3–5/7/A/C/E必要；只per-skill/target多分辨率artifact与银参考离线校准/原文回退，保模拟tool/弱参考/兼容与全费；完整费用与原路径/独立核验保正文，不授普遍质量/安全或SLO，未核代码/复现。唯一reader jun12_review_finish canonical§43实际必要/actual owner/原两段PRE通过并窄授，作者按原稿真实SAVE，jun12_review_finish唯一§44实际POST已通过，指定窄位已释放，仅同步既成状态，不预DAY。

- `SF-2026-MIMO-CODE-LONG-HORIZON` — Daily2026-06-11补Jun10；[官方工程说明](https://mimo.xiaomi.com/blog/mimo-code-long-horizon)§3.1–3.5/§5及§2 NOTE，2+2+2=6。只补提前多次writer抽取与后续rebuild提交的预算分工，不采固定比例最优、single-writer即原子最新或harness组合收益唯一归因；语法迁移仍计划态、全费用/原文回退保留。未核代码/复现。root SUP_REVIEW_20261026 §2实际必要Source/现owner/逐字PRE通过并窄授，作者真实保存及完整自读后，root已实际完整新增/直接两侧/本人注唯一非writer POST通过，本句只行政同步既成结果，不预签日级。

- `SF-2026-ARXIV-2606-04628` — [RAMPART exact-v1](https://arxiv.org/html/2606.04628v1)，§2–4/F1–2文字图注及§6，5分；只采固定邻居组合/组内顺序与位置分离的受限诊断分支。31-block firmware/literal probe不证完整任务或通用attention因果，schema移除不证executor撤权，零prompt-token方法调用不等零总费；未核代码或复现。

- `SF-2025-ARXIV-2509-20461` — Socrates，Daily2025-09-27补Sep26；[Conformal Importance exact-v1](https://arxiv.org/html/2509.20461v1) S2–6/E4–15/A1.1–2/C5有限必要，2+1+2=5。只按document重要句召回校准抽取view；保marginal非逐件/标签非truth、ties与alpha端点/空标签、abstractive不继承、400split与同源proxy/局部反退及全费，不授临床/法律安全。R14首次准备→作者18唯一actual采用通过；作者24原三项/完整侧组经R23整体纯PRE通过，root本轮fresh独立新窄授后作者27原技术稿真实保存并完整自读，Helmholtz R26唯一actualPOST通过，I5生效且指定窄位即时释放；本句只行政同步既成，不第三POST。未核全部图像素/代码或复现。

- `SF-2025-ARXIV-2509-19228` — Singer，Daily2025-09-25补Sep24；exact-v1 §3.1–3.3/Eq1–3、§4.1–4.6/T1–2/F2–6必要，2+2+2=6。Sartre R12有限Source通过；只采独立segment的query前CE制备/冻结reader与answer位置hidden监督分责，不采任意未来问题充分、字符结构保真、通用4x/总KV50%或净费。保短输入反慢/短context质量反退、OEjudge与MCregex/拼接及LOFT人口、teacherStd退化、所有teacher/训练/缓存/reader费用与原文退路，未核代码/图像素/复现。Sartre R14完整原三项纯PRE通过，root本轮fresh独立新窄授；A26已按原稿真保存/完整自读，Sartre R20唯一非writer actualPOST通过，新I2生效且本指定窄位释放；仅行政同步既成结果，不第三POST或授日级。

- `SF-2026-ARXIV-2606-01326`：2+1+2=5；exact-v1 §3–4/T1–4与dedent分析；保全bench无dedent、tokenizer代理、样本/分母限制与patch格式反例，不采任意程序无损或全部退步因果。 未核实现或复现。独立Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-00914`：精确v1 PDF §3–6；3+2+2=7。仅feed选择干预与默认方向，保null、防御失败、建议非动作；HTML同版本URL日期/摘要差异保留，不采2785总量或格式历史逐字一致；未复现。 Source/逐字PRE经独立复核通过，root已实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R12）。

- `SF-2025-ARXIV-2509-13313` — author18，Daily2025-09-18补Sep17；[ReSum exact-v1](https://arxiv.org/html/2509.13313v1)§2–4/T1–2/A–D.2必要，2+2+3=7，summary-conditioned continuation/segment消费差额深入。保segment非独立真值/非轨迹等权、format门、§3与B gap合同冲突、GRPO40/ReSum60及query预算混杂、summary模型与分项反退、D成功人口非总费；未授无限成功/可靠gap或完整原证账，未核图全部点/实现或复现。

- `SF-2026-QWEN-CODE-DURABLE-COMPACTION` / `SF-2026-MIMO-CODE-2702` — Daily2026-10-23，各家族2+2+2=6；固定Qwen合同Admission/Execution/Recovery及MiMo rebuild spec S2.6必要。候选/hook/terminal与newest boundary/deferred分责；旧已清原文不可恢复，不授无损并发。独立reader Source/actualowner/联合逐字PRE通过，root已存本段，独立reader实际POST已通过，未运行代码。

- `SF-2026-ARXIV-2610-25760` — Daily2026-10-21窗Oct20；exact-v1 §3–7，2+1+2=5。保当前生成/旧thought保留/compute分账、attempt与strictsuccess分母、secondpass/oracle与probe/action限制；未核代码/复现。reader R135必要Source/actualowner/完整PRE原样通过，root已授Trace-as-State完整成本段后/state tools前单段及本人注；作者真实保存，唯一reader R140 actualPOST通过并生效释放；只行政同步，不第三核、不授DAY。

- `SF-2026-ARXIV-2610-27301` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.27301v1)§2–6/8与C/G/L/N必要域，3+2+2=7。仅同token random基线/known-hidden/evidence-ID消费者使排序反转的验收差额；保EI反转非token-matched、FEVER label非support、recorded ID非live、ECov known损失与恢复高费，不授通用最优压缩或archive无损。作者G3/reader R66必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-30785` — Daily2026-06-02补Jun01；[exact-v1](https://arxiv.org/html/2605.30785v1)，6分，必要域见作者SUP及独立原件。root R10日证/准入、R19必要Source/实际owner/完整PRE通过并授本单段+本人注；root R20实际完整新增/直接完整两侧/本人note及两层限定diff-check POST通过，第6/7真实整合生效、两位释放；仅行政同步，不第三Source/PRE/POST，未核代码/复现。保manager/consumer样式兼容、32K/native条件不匹配、破KV与全费；runtime保护是工程要求非论文已实现。

- `SF-2026-MOONSHOT-KIMI-CODE-20261016` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，PR4019精确commit `18c6d642`；ORG_A事件A。仅持久比较基线/生命周期，保record-before-notify及无工具仍推进基线，不采消费ACK/exactly-once/遵从保证。仅读代码/测试源，未运行；同家族guard事件B仅报告不写书，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2605-00336` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00336v1)，2+1+2=5，具体owner差额深入。必要Source/date/直接反侧见唯一SUP R33；root C15实际owner完整邻接/逐字PRE通过，授单段及本人注。费用、反侧和旧分支近正文，不授普遍性能/安全/完整理论；作者已保存，root C19非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-23815` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23815v1)§2/3.1/4.1–4.4/5必要层；2+1+2=5，selection意图与selected-only execution人口分责具体差额深入。不授生成内在更难/静态意图或history代授权，受限人口、重叠CI/标签过滤与全部费用近正文。root必要Source/actual owner/逐字PRE通过并授本单段+本人注窄lease；root非writer实际新增正文、完整上下邻接与本人注POST通过，窄lease释放，作者仅同步已发生行政状态，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2603-09222` — Daily `2026-03-12`补查；[exact-v1](https://arxiv.org/html/2603.09222v1) 必要§3–5/A1–2与相关评价反侧，2+1+2=5，条件删句proxy/集合充分性与多次encoding差额深入。root作者与supplement_20260312非作者必要Source/date/逐字PRE通过；v1多encoder不回填current单encoding，真实反退、阈值退路未闭合与全链费用近文。作者及非writer均已实际顺读损失→删句→router→break-even完整邻接与本注、回对有效必要原证，POST通过；不授全图、代码/复现或DAY。

- `SF-2026-ARXIV-2601-05589` — Daily `2026-01-13` 增量；[exact-v1](https://arxiv.org/html/2601.05589v1) §4.1/4.3/5.1/Table1；router/LoRA derived view、paired outcome筛选；raw保留/多基线反侧/费用近文；2+2+2=6，具体差额深入。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-04786`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04786v1) §4.1–4.3/Eq3–8、§5/Table1–4、§7与有关AppA/B2–4。采用segment-cache与下一视图density分责，不把O(miss)render当全部Stack/encode成本或恒定memory。ALFWorld/Search、Qwen2.5-VL3B/7B、2/4H100及不同text/optical caps限制；text质量反侧、K1/K5成功率反侧、render168.77ms非E2E、cache增长保留；正文trainingiterations与Alg t envstep不一致，不授K5配方。precision/concurrency/SLO未充分披露，字体/layout未测。root窄写；jan10_books_audit实际必要源、正文/完整局部邻接与末注独立POST通过，未复现。

- `SF-2026-ARXIV-2603-03111`：[exact-v1](https://arxiv.org/html/2603.03111v1) §2–4/Appendix A；采用有方向 handoff 与 suffix no-switch 的 paired continuation 判断。9×9 模型、两 benchmark 各200 episodes，CoQA第10轮F1、Multi-IF第3轮整会话strict success（含prefix早轮表现），temperature0、2048 output tokens、可支持处 low reasoning/verbosity；paired BCa 1000 bootstrap。70%/74%为两因子 off-diagonal LOO解释率，不证明任意路由/多次或更早切换，handoff instruction等mitigation仅提出未验证。作者必要正文完成；root 已实际对读必要原文、新增段落与邻接，非作者 POST 通过，未复现实验。
- `SF-2026-ARXIV-2603-03258`：[exact-v1](https://arxiv.org/html/2603.03258v1) §3–5.2/Figures2–6、Appendix C；采用自起点稳健不等于继承轨迹稳健、hierarchy proxy 非充分与环境依赖边界。stock10 seeds/ER5 seeds，conditioning来自一个特定已漂移GPT-4o-mini轨迹，state-based drift可恢复；OpenRouter与Anthropic API默认temperature1，API模型身份和较强prompt在Appendix C。binary-goal环境、特选前缀、少量seeds及未验证的修复策略不能推生产保证；目标快照/真实行动验收是本章设计要求，不是论文实现。作者必要正文完成；root 已实际对读必要原文、新增段落与邻接，非作者 POST 通过，未复现实验。

- `SF-2026-ARXIV-2604-10352`：[ClawVM v1](https://arxiv.org/html/2604.10352v1)，Daily 2026-04-14；§3、§5.2–5.3、§7。采用预生成多分辨率与 hard-minimum fit 的责任分离，不采用任务质量优于 LRU、schema 等于事实真或跨 session 无故障保证；写前必要 source→owner 与实际正文/相邻衔接写后独立核验通过（apr01），未复现实验。

- `SF-2026-ARXIV-2604-13706`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.13706v1) §3.2、§6.3/7；trace-edit/continuation、oracle feedback 和有限真人评测边界保留。apr01 已独立核必要源→实际 owner，正文已写，root非作者实际正文与相邻衔接写后复核通过；未复现实验。
- `SF-2026-ARXIV-2604-14029`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.14029v1) §3.6/§4/Tables2–4；旧文本逐项渲染、近期文本与 consumer 适配，all-image 反例保留。apr01 已独立核必要源→实际 owner，正文已写，root非作者实际正文与相邻衔接写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-13066`（Status: Experimental）：[exact-v1 HTML](https://arxiv.org/html/2604.13066v1) §3.1–3.6 为子串/meta-token/dictionary 表示与含字典的节省条件；§4.2/§5.2–5.3、Tables1–2 区分模板解压 exact match 与算法压缩后的字符相似度，未评价目标 analytics；§7 的能力下界表述不作为保证采用。正文只吸收 codec reconstruction 与编码态目标任务的合同分离；2026-09-27 apr02 已实际重开必要官方v1、正文及相邻交接，非作者写后通过，未复现实验。

- `SF-2026-ARXIV-2604-07487`（Experimental）：[exact-v1](https://arxiv.org/html/2604.07487v1) §4.1–4.3、§5 与 PDF Appendix A。同题六条轨迹用于 contrastive reflection；Qwen3-32B generator 经 SFT/GRPO，执行器冻结。AppWorld TestN 三次运行的 TGC/SGC、平均与 oracle pass@3 分开；没有 RL-only 完整因子对照，额外采集和在线 generator 成本未完全匹配。正文只采用参数更新 owner 与构造接口分离，不证明训练免成本、跨执行器无损或任意任务优于 RAG。

- `SF-2026-ARXIV-2604-01664`（Status: Experimental）：[exact-v1 HTML](https://arxiv.org/html/2604.01664v1) §3.1–3.3 给出 observation 正文载入前的长度/headroom 状态、Null/Partial/Full 聚合及预算课程；§4.5 的 ablation 只支持作者组合问答/搜索与披露预算下的改进；Appendix A.1 承认稀疏延迟奖励和粗粒度 segment 的局限。这里吸收 admission/control 顺序，不把 GRPO 或作者性能数字写成通用部署结论。

- `SF-2026-ARXIV-2606-22528` — primary `arXiv:2606.22528v1`；Method=`arXiv:2606.22528v1 §3–4 Threat Model and Benchmark; §6 Compaction-Eviction Attack; §7 Constraint Pinning`；Evaluation=`arXiv:2606.22528v1 §5 Governance Decay; §8 Real-Harness Validation`；Non-proof=`arXiv:2606.22528v1 §9 Discussion and Conclusion`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- Harness-1（policy-owned semantics / harness-owned recoverable state；Status: Experimental）:
  https://arxiv.org/abs/2606.02373

本章复用第 22、43、45、54 章的长上下文与容量约束，不重复 position/attention/KV 机制；第 76 章拥有 external retrieval，第 77 章拥有 persisted memory lifecycle。

Primary-source 入口：

- Lost in the Middle: https://arxiv.org/abs/2307.03172
- GPT-3 / in-context learning: https://arxiv.org/abs/2005.14165
- CodeNib（Status: Experimental）: https://arxiv.org/abs/2607.25431
- SWE-Pruner（goal-conditioned structured context pruning；作者实验边界）:
  https://arxiv.org/abs/2601.16746
- StateLM / The Pensieve Paradigm（model-managed visible context；Status: Experimental）:
  https://arxiv.org/abs/2602.12108
- CIRCLE（self-conditioned Context refinement；Status: Experimental）:
  https://arxiv.org/abs/2602.23229
- Long Context chapter dependency: Chapter 22 in this repository
- BEAVER（structure-aware document selection；Status: Experimental）: https://arxiv.org/abs/2603.19635
- TokenPilot（canonical prefix 与 segment-lifecycle joint objective；Status: Experimental）:
  https://arxiv.org/abs/2606.17016
- The Sleeping Agent（gist compression 的 temporal-anchor failure；Status: Experimental）:
  https://arxiv.org/abs/2608.11775

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22906` — primary `arXiv:2606.22906v1`; Method=`arXiv:2606.22906v1 — §III-B Repository Representation and Overall Framework; §III-E Metadata-First Context Construction; §IV-C Evaluation Protocol`; Evaluation=`arXiv:2606.22906v1 — §Benchmarks and evaluation scenarios.; §IV-C Evaluation Protocol; §IV-F Ablation Study: Where Do the Gains Come From?`; non-proof=`arXiv:2606.22906v1 — §Practical scope of comparison.; §IV-J Discussion of Error Modes and Scope; §V Threats to Validity`; 路径覆盖不等于修复成功，结构信息不足时扩大检索。
- `SF-2026-ARXIV-2606-22953` — primary `arXiv:2606.22953v1`; Method=`arXiv:2606.22953v1 — §3 Method`; Evaluation=`arXiv:2606.22953v1 — §8 and Appendix C Table 9; §5.3 Lag Analysis: Early Warning; §A.2 Probe Validity Controls and Leakage Analysis; §A.8 Intervention Sweeps and Head-Level Analysis`; non-proof=`arXiv:2606.22953v1 — §9 Discussion and Limitations`; 驱逐对照同时改变近期工作状态，不能孤立估计计划的因果效应。

#### 2026-06-29 source-specific Review notes

Review note：`SF-2026-ARXIV-2606-29522`；Method `https://arxiv.org/html/2606.29522v1 — §6 Mechanism and alignment interpretation; scratchpad intervention`；Evaluation `https://arxiv.org/html/2606.29522v1 — §5 Results`；未证明边界 `https://arxiv.org/html/2606.29522v1 — §Conclusion and intervention-identifiability scope`。

<!-- june29-owner:AGENT-CONTEXT:start -->
### 2026-06-29 来源范围补记

`SF-2026-ARXIV-2606-29522`：既有干预证据范围为 Q8/D8 合成 transition task、Qwen2.5-Coder-7B 与 Mistral-7B-v0.3 的特定 written registers；不覆盖显式 scratchpad 的全部 token、自然语言推理或真实 Agent memory 的忠实性。原文 §5、§6 与 Conclusion 定位见上方 source-specific Review note。

<!-- june29-owner:AGENT-CONTEXT:end -->

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-14885:start -->
- `SF-2026-ARXIV-2606-14885` — Daily `2026-06-13`；primary `arXiv:2606.14885v1`；Books review `books-review:SF-2026-ARXIV-2606-14885`。

  **已吸收的语义增量：** 大语料 Agent 不应让 full-corpus shell 与 retriever二选一；retriever负责把候选拉入可持久 workspace，Agent只在局部 workspace做可组合 DCI，并让 context reset 保留 workspace state。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14885:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20047:start -->
- `SF-2026-ARXIV-2606-20047` — Daily `2026-06-19`；primary `arXiv:2606.20047v1`；Books review `books-review:SF-2026-ARXIV-2606-20047`。

  **已吸收的语义增量：** `PACMS: Submodular Context Selection as a Pluggable Engine for LLM Agents` 路由到 `AGENT-CONTEXT`：PACMS 把 context assembly 表述为预算约束 submodular selection：独立 engine 根据 relevance、coverage 与 redundancy 选取片段，agent 消费带 provenance 的 context；不足时回落到更大窗口或检索重试。代价是 utility surrogate 可能遗漏依赖和顺序。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20047:end -->

<!-- daily-books-trace:SF-2026-COMPACTION-CLIFF:start -->
- `SF-2026-COMPACTION-CLIFF` — Daily `2026-08-25`；primary `arXiv:2608.22752v1`；Books review `books-review:SF-2026-COMPACTION-CLIFF`。

  **已吸收的语义增量：** 新增 typed compact/decompose/retrieve 演进及其 raw-source、rule pinning 与 failure boundary。
<!-- daily-books-trace:SF-2026-COMPACTION-CLIFF:end -->

- `SF-2026-ARXIV-2512-24601` — Daily `2026-01-02`；[Recursive Language Models exact-v1](https://arxiv.org/html/2512.24601v1) §2.1–2.2、§3 Table1/Observations2/4/5与§5。本窗重要新证据事件，2+2+3=7仅针对新增model/task×external-access/subcall反证，REPL/递归机制已有2025作者dated公开稿，不重计首次贡献。采用Qwen去subcall两任务更好而信息密集另两任务有收益的分账；不授10M可靠性、统一硬件总成本或同child预算。未运行实现；root必要原源/当前owner写前通过，root实际正文与邻接写后通过，日级Gate尚待。

- `SF-2026-ARXIV-2602-03226` — Daily `2026-02-05`；[ATACompressor exact-v1](https://arxiv.org/html/2602.03226v1) §3.3–3.5/AAC Eq4–5、§5.2短输入反侧。6分具体gap深入只采用query相关长度probe→ratio/max软slot容量与consumer兼容分账；length≠sufficient evidence，标注/encoder/probe/质量成本及短输入退化保留。两7B、A10040G/有限input切片不授任意longcontext/production SLO，未复现。root已实际核必要源/owner及257行正文、compression/break-even邻接与末注，POST通过；日级Gate待验。

- `SF-2026-ARXIV-2601-07994` — Daily `2026-01-15`；[DYCP exact-v1](https://arxiv.org/html/2601.07994v1) §4/Algorithm1、§6.1与Discussion。2+1+2=5，query-time contiguous span分支差额深入；append-before-test不授所有span过阈，embedding/index成本及漏检/full-history退路保留，不授超长能力。未运行代码或复现实验；root实际必要原源/现owner写前核通过，实际正文与前后邻接非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-10112` — Daily `2026-01-17`；[SPADE exact-v1](https://arxiv.org/html/2601.10112v1) IV-B–F、V必要QA/预算、VII-E及VIII。6分build/test-derived typed view gap深入；静态配置/evidence/UNKNOWN与source语义分责，CMake自动/其它手工、7synthetic/1real、部分重跑及Cursor个体退步保留，预图成本不当QA收益。未核实现或复现；root必要原源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2602-09138` — Daily `2026-02-12`；[PABU exact-v1](https://arxiv.org/html/2602.09138v1) §3.1–3.3、4.1–4.5/Table2、5与必要B环境/训练配置。2+2+2=6，执行 state 缺口深入；只采用 stage-progress conditioned attempted-actions reset 与 learned-observation retention，不授progress可信authority/Markov/Bayes/完全防重复，训练评价联合改变与output成本增加限制邻近。root 必要 source→owner 写前通过，实际两段/完整邻接/本末注非作者 POST 通过，窄锁释放；未核代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-16113` — Daily `2026-02-20`；[ECS exact-v1](https://arxiv.org/html/2602.16113v1) §3、§5.3–5.4 与有限任务/成本配置。2+2+2=6，离线 source-unit 组合 fitness→冻结 context 版本接口差额深入；refiner 非事实 owner，skills 反退、heldout/模型迁移权限与离线费用近正文。不采用全球最优、SFT 替代或实测 prefix-cache 加速。root 必要源/实际 owner PRE 通过；root非作者实际正文/完整邻接/自身末注 POST通过，窄锁释放；未运行 artifact 或复现。

- `SF-2026-ARXIV-2602-22603` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22603v1) §3–4必要接口，2+2+3=7；aux management trace隔离与主tool边界消费差额，成功人口/未来引用、并发与全费用及原文恢复回退近文。fresh非旧作者独核prepared原证与actual owner，root授该窄ownership；作者实际正文/完整邻接顺读，root非作者实际正文、完整邻接及自身末注POST通过，窄锁释放。未核代码/复现，非日级Gate。

- `SF-2026-OPENAI-INHOUSE-DATA-AGENT` — Daily `2026-01-30`补漏；[官方Jan29工程说明](https://openai.com/index/inside-our-in-house-data-agent/)六层Context/Runtime Context、Evaluation/Security。2+2+2=6，producer-derived语义与live observation/user-confirm Memory差额定点深入；只采公开workflow，未采用controlled效率、安全认证或prompt普遍经验。未运行内部实现/复现实验；root必要Source与实际owner PRE通过，root非作者实际正文/完整邻接及末注POST通过，窄锁释放；日级独立验收见对应Daily。

- `SF-2026-ARXIV-2603-18620` — [LSE exact-v1](https://arxiv.org/html/2603.18620v1)必要§3/Eqs1–10/Algorithm1、§4/Tables1–3/§5限制及AppA/T4；仅中间context edit训练状态、已知null-edit参照与多轮选择分责。保gold可得、baseline期望不变/方差非保证、单步非长期最优、UCB初始边界不采、D50/八次/25round择优非独立test、跨editor非跨执行器全胜、逐项反退及全费；不采通用selfevolution、免遗忘/安全或生产保证，未核全prompt/代码/复现。

- `SF-2026-ARXIV-2603-24558` — [LensWalk exact-v1](https://arxiv.org/html/2603.24558v1)§3–4、B.3、C.1/T6–8。仅时间scope/FPS/framebudget与rawvideo重读分责；保弱Reasoner反退、单次更快/DVD精度反侧/索引摊费，peakcontext非总SLO。未核图像/代码或复现，不采全局无误纠错/统一预算因果。

- `SF-2026-ARXIV-2603-27490` — [AgentSwing exact-v1](https://arxiv.org/html/2603.27490v1) §2.1/§3、§4.1/§4.3/T2–3及§7；仅部署候选view的有限tool-feedback后选择时点。保K3/K5反側、chain-rule非新机制、finished人口/弃branch和summary/API/tool全费，以及external effect不可随discard撤销；不授router正确性、全人口省费或通用K/SLO，未核artifact/复现。

- `SF-2026-ARXIV-2603-29919` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29919v1)IV-A/B/Alg1–2、V-A–C/TIII–V，2+1+2=5，仅shadow模拟→real trigger子集/最多三restore/原文fallback与body-ref功能分验。保536含39fallback/排64原fail、Stage2 best<1、14%反退、同50预算.909<.921及全部制备/路由/读取/验证费，不授任意query/完整faithfulness；未核代码/复现。

- `SF-2026-ARXIV-2604-09212` — Daily2026-04-14补Apr13，supp_apr14_author；[exact-v1](https://arxiv.org/html/2604.09212v1)§2.1/2.2/3.4T3/3.5T4/5与AppL，2+1+2=5具体gap深入；只采用canonical absolute speaker→deterministic per-agent view。保DS p=.460、two-agent/cap20/temp0、probe非人格真值与echo人口口径争议；不授allpartners同authority、多Agent已实测、零echo/安全。reader必要Source/逐字PRE及实际正文/完整邻接/本人注POST通过，作者仅同步此注并实读回；未核实现/复现。

- `SF-2025-ZAI-GLM47-THINKING` — Daily2025-12-23补Dec22；[官方发布日](https://docs.z.ai/release-notes/new-released)、[原官方Blog](https://z.ai/blog/glm-4.7)既有本日core与[当前Thinking Mode](https://docs.z.ai/guides/capabilities/thinking-mode)必要域分责。2+1+2=5，retention/turn compute接口差额深入；current recipe/default不倒填2025，整体bench/配置不授保留trace的独立因果、净省费或cache保证。未核运行实现/复现；Newton8实际Source/score/owner/PRE通过，root本日ROOT_REVIEW§1窄许可后作者实际保存/self-read，Newton10实际完整正文/两侧/本人note非writer POST通过，root§2已实际读回接纳并释放窄位；仅同步这些已发生事实，非日级DAY。

- `SF-2026-ARXIV-2604-22046` — Daily2026-04-28补Apr27；2+1+2=5，v1§3.2～3.4/4.1/4.2.2～4.3，callchain/constructor依赖closure具体差额深入；depth≤3/Qwen3Coder30B/RTX6000Ada/10gen+3fix与同timebudget反侧，precisiondefault未具体披露，不授路径可执行/coverage即bugtruth。reader必要Source/date/实际owner/逐字PRE通过，root授本两段+本人注窄lease，reader非writer实际正文/完整两侧/本人注POST通过，root接纳释放窄lease；作者仅行政同步本注并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-04304` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.04304v1) §2–4/Limitations；PeakTok非总费、简单任务反侧、crop/skill/摘要遗漏与额外call/latency。6分，具体owner差额深入，仅采正文受限接口；未核实现或复现。

- `SF-2026-ARXIV-2605-13527` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13527v1)§2/3/5/AppC必要域，2+2+2=6。仅采state-card/multiview选择与临时branch→结构化G的当前咨询接口；保错误grounding/覆盖/生成、main自主选择、GUI20step及缺跑配置/全费，不授分支安全隔离、历史图坐标、通用迁移或净费保证，未核artifact/复现。

- `SF-2025-ARXIV-2508-21547` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21547v1)§3–8/Alg1/Tables1–6必要Source，2+1+2=5。仅逐次重评/同proxy可行删减与reference/独立holdout分责；源两推荐model非LLM实测，保局部非全局最小/非跨metric每user保证、fullhistory代理/调用次数非全费，不采法规/隐私或业务效果。Context用途/验收与退路为项目推导/原理复用，未核像素/代码或复现。Newton41实际必要Source/具体owner/本逐字PRE通过，root协调09222完整第二段inline后/router首段前一段/独立marker/本人注；已按稿保存，Newton42一次真实完整新增/直接两侧/本人注POST通过，指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-02093` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02093v1) III-B/C与IV-A/C/V旧必要层，Ohm37补II/III-A/D/完整IV/TableII/V，2+1+2=5。仅exemplar分层/多轴选择与consumer身份，保prompt/response混用未闭、同源judge、top3混杂/k反退和全费用，不采精确改善或中层必防过拟合，未核代码/图像/运行对象或复现。Ohm§42真实必要Source/正式评分/具体owner与逐字PRE通过，root仅协调完整排序段后/共享speaker身份首段前本单段/独立marker/本人注；已实际保存并经Ohm§46一次真实完整新增/完整直接两侧/本人注POST通过，本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2508-21433` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21433v1)§3–6/A/B/C/Tables1–4必要Source，2+2+2=6，仅observation视图/后续轨迹/费用consumer分责。保SWE限定、thinking反退、未显著非等效、API估价非本地实耗/全部费、增长与假说边界，不授普效/无损或生产SLO。原文回读/证据权限是项目推导；未核全D/E/图像素/代码或复现，不回投v3新增OpenHands/hybrid。Newton43实际必要Source/具体owner/本逐字PRE通过，root协调Compression完整公式fence/目标非最短段后、leave-one-out前一段/独立marker/本人注；已按稿保存，Newton48一次真实完整新增/直接两侧/本人注语义POST通过，指定窄位生效释放；本人新增EOF空行已最小修正，不预整日DAY。
- `SF-2026-ANTHROPIC-OPUS-4-8` — Daily2026-05-29补May28；官方news Messages API system-entry核心/具体owner见SUP_SOURCES A14，root实际独核通过并授trustclass末句后/Observability前一段＋本人注。作者真实保存、完整新增/直接两侧顺读，root已实际完整新增/直接两侧/本人注唯一POST通过，窄位释放，不预DAY；不采用未独核卡摘要精确OSWorld数字、营销性能、SDK或backend实现保证。

- `SF-2025-ARXIV-2509-06436` — Darwin，Daily2025-09-10补Sep9；exact-v1 §3–6/T2–4、Limitations与A–G必要域（G含完整文字例），2+1+2=5。仅跨chunk读取顺序分叉/语义状态前缀复用与utility剪枝接口，保摘要支持/误剪/非KV与None非truth、T2任务反退和全费，不授完整recipe/无损剪枝/positionbias消除或净效率；未核图像像素/代码、模型运行或复现。
- `SF-2026-ARXIV-2610-25550` — Daily2026-10-21补Oct20；oct21_resume_reader R172必要Source/actual owner/完整PRE原样通过，root具名授本精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R177唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2510-08907` — Daily2025-10-14补Oct13；writer exact-v1§3–5/AppA/T1–6必要，Planck R53关键核，2+2+2=6，原token-anchor/bidirectional层KV与LM/QA训练消费gap深入。保冻结target/LoRA128、分块510/5–51x、AE人口不同/各cell反退和全费；不采任意reader/无损或AE普遍无用。未核代码/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-11967` — Herschel，Daily2025-10-16补Oct15；消费Cicero R35 exact-v1 §2.2–2.3/3.1–3.3/4.1/4.3/4.5.2–3首次必要，2+2+2=6，仅shared-prefix branch/return摘要/KV回滚消费差额深入。保主支交替非nested/parallel、FoldGRPO全轨迹/penalty与prompt-return judge非全trace、32K×10峰值/累计分账、工具96.5对49.5及main-only训练time/全费，不授执行撤销/充分摘要或净速。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2511-00489` — Daily2025-11-05补Nov04BJT；[ToM exact-v1](https://arxiv.org/html/2511.00489v1)§3–5/T1相关行/T2/Limitations/B1–5/Alg1–2/C1–2说明必要，2+1+2=5，hierarchical Map/Reduce上下文消费差额深入。保HSP18k教师/SFT、先Top7后建树、parser/自置信非truth、5/7与4k/8k/表文冲突、局部反退及全费；未核图片prompt/全图像素/代码或复现，不采唯一tree因果/生产SLO。完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- SF-2025-ARXIV-2511-03056 — Faraday，Daily2025-11-07补Nov06；One-Sided exact-v1 §1/3/4/6/LimitationsRisks/T1–4/A/B/F1/F3/F4与F5计数必要，2+1+2=5，AGENT-CONTEXT未观测历史gap加深。仅单侧记录/合成turn/直接summary与后见N+1/长度sideinfo分责，保原话不可识别、placeholder非正确恢复、有限人评/表行144%矛盾、生成oracle与任务反侧/全费。不采法律医疗/隐私合规、真实原话/完整summary或即时安全；未全其他例/schema/像素代码数据复现，provenance/Unknown与澄清为采用条件非已实现保证。PRE/root精确位/SAVE/selfread/solePOST只本日canonical真实层，不预签。

- `SF-2025-ARXIV-2511-04137` — Turing，Daily2025-11-08补Nov07；[exact-v1](https://arxiv.org/html/2511.04137v1)§3–4/Alg1/T1–4/A必要由sole R90独立完成，writer实际对读方法/实验与部分原prompts，2+2+2=6，仅观察反推动作→hindsight子目标示范库→当前状态选择/保持的context接口差额加深。保派生动作非log/当前真值、OSWorld与WebArena来源/filter不同、O(N²)候选/完整全费、混合消融与有限成功人口；不授零误标/完整GUI执行/无限规模或净速。未核视频/像素、源码/实机或复现，完整PRE/精确位/真实SAVE/fullselfread/same sole实际POST只按本日canonical后到事实生效，不预DAY。

- `SF-2025-ARXIV-2511-07230` — Daily2025-11-12补Nov11；TransGraph exact-v1§2/3.1–3.3.5/主T1–7/Conclusion/Limitations/A七prompt由same sole R181首次必要，writer完整消费，2+2+2=6。仅typed/directed关系选source邻域-v-原序输出/target状态实际consumer gap；保bounded窗口/未来source权限、target rendering接口未闭、消融支持预算共变/COMET尺度与分项退、59368tokens非十倍省费和全费。未核图像素/B全部examples/代码或执行，不采因果图/全面忠实/净速。 PRE/授权SAVE/fullselfread/sole实际POST只canonical后到真实层。
- `SF-2026-ARXIV-2607-01792` — Daily2026-07-04补Jul03；2+1+2=5，消费root首次必要层，仅earlygate→保原prompt/后部选择性原文重放的具体gap深入。保surprise非tasktruth、模型单训/3Mtoken制备、FLOP相对基线/质量反侧与完整费用，不授15%全费/净wall/VLM普适；未核代码/复现，root完整PRE/精确位已授；本次真实SAVE/selfread，实际POST只按本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-12712` — Popper，Daily2025-11-19补Nov18BJT；AFM exact-v1 S3–5及具名current-v3仅S4.4–7/S5.1评价差，事前2+1+2=5，Mill R449/450完整标准与后版受影响域通过。仅score→意图fidelity→原序预算实际降档/丢弃消费者真gap深入，保critical非预留/summary非原文、真实framing、v1分母66%相对default而非replay、后版graded-turn非旧全conversation及全部aux费用；不采必保/无损/安全或普遍净低延迟。未全v3机制/代码/模型运行，不授医疗税务建议；完整PRE/真实SAVE/fullselfread/同sole actualPOST只本日canonical实际后到，不预签。

- `SF-2026-KIMI-COMPACTION-4822`：Daily2026-11-12，Nov11 PR4822/merge4ac656c5028a91210d3eff135f0f2063b005332f及当天canary；1+2+2=5，仅具体compaction正确性变化加深八patch及三组相关静态测试。保identity前缀/追加资格、仅snapshot后injection、tokensAfter与event/foldedLength一致、旧字段默认0；未运行作者218tests/typecheck或DesktopE2E，不授通用replay/语义无损。

- `SF-2025-ARXIV-2511-21398` — Daily2025-11-28补Nov27，2+2+2=6；消费R23 exact-v1方法/实验必要，只程序预筛→grounder与线上recall差额深入。保1101GT子任务88.28非E2E、top20/非文本失败、Recall@5与prose反侧、5kteacher标注/8A800BF16/GRPO及全费；未核执行隔离/实现/复现，不授安全executor或净速度。

- `SF-2025-ARXIV-2512-05470` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR29/38 exact-v1 III–VI必要标准充分层；仅统一mount/meta-action→Constructor/Updater/Evaluator有界载荷差额深入。不把Updater改Loader，保无受控性能/权限与history-memory分责/全费，无KV回写或统一安全保证，未核实现复现；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-13914` — Daily2025-12-18补Dec17BJT；[exact-v1](https://arxiv.org/html/2512.13914v1) §4.1–4.4/Algorithm4/§6.1–6.3，2+1+2=5，writer实际读与soleR7标准必要，仅immutable visible checkpoint→独立branch/显式injection差额与§4.4安全断言深入。保text非hidden/effect恢复、validate缺oracle、user非安全、30合成/同模型judge/未测injection与全费；不授开放工作流、确定性执行或消息减幅=净费。未核代码/运行复现；same sole R18完整PRE后真实SAVE，fullselfread与same sole actualPOST仅本日实际后到层，不预签。

- `SF-2025-ARXIV-2512-14244` — Daily2025-12-18补Dec17BJT；same sole R35 exact-v1§2.1–2.3/3必要/A标准充分，writer另读§2.2.1–2.3.4，2+1+2=5，仅标题/合法坐标与原文载荷选择接口gap深入。保validindex非faithful、父子重叠/token预算/greedy非最优、标签/榜单混杂与全费，不采完整语义保真/免费压缩；未核代码或运行复现，PRE/SAVE/fullselfread/solePOST按本日后到事实。

- `SF-2025-ARXIV-2512-13438` — Daily2025-12-17补Dec16，2+2+2=6；writer§92/R150 exact-v1§4/Alg1/§5/T2–8/§7标准，仅递归DSL离线library→线上树压缩producer gap深入。保aggregate gate可抵-10、自程序groundtruth/早迭代语义退步、163/500steps/50task人口与T8明确50并发replay、mean非tail及全部费，不采全UI完整/动作安全/同生命周期净省；未核源码或现场App，PRE/SAVE/fullselfread/sole实际POST以后到事实。

- `SF-2025-ARXIV-2507-23211` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §2/3必要与soleR17，2+1+2=5，仅negative作索引桥而最终全positive gap深入。保transductive聚类拆分、k2/六demo异尺与CSQA反退/全费；不采直接展示错答或等预算因果，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23554` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §2.2–2.4/3必要/5与same sole必要，2+1+2=5；仅stepwise知识描述→示例替换gap深入，保upperbound非actualgap排序/MI与容量假设不授因果及全费，不采理论普适保证，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23319` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3.1–3.3/4/5，2+1+2=5；仅派生改写语域保留-v事实保留差额深入。保单API/EnglishWeb词项人口、2269句双标/ordinal类非cardinal与全费，不采语义失真或安全收益，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23400` — Fermat，Daily2025-08-02窗Aug01；exact-v1 Sx2三小节/Sx3/E1/E3/E4/E5/结论，2+1+2=5；仅SE自适应分组-vposition裁组差额深入。保greedy非全局/cluster大小先验/保留组数非免参数、Ni=1未闭、ROUGE/3人100摘要非RAG与全费，未核实现复现。PRE/SAVE/自读/POST依实际。
- `SF-2026-ARXIV-2611-17763` — Daily2026-11-17窗Nov16，exactv1§3–5必要，2+2+2=6；仅historyreset丢错误承诺与真纠错的consumer差额深入。保selectedadoption/修正schema-seed-query、非knowledge内因/非全模型效应、reset真实纠错失败和全费；不存逐字施压或白盒操作，未核实现复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
- `SF-2026-ARXIV-2611-17808` — Daily2026-11-17窗Nov16，exactv1§3–5/A1–2/B1–2/D1/I3范围必要，2+2+2=6；仅future-use监督selector→fragment/context扩展与recentfallback差额深入。保basechar非hardcap/state先于effect、block迁移/弱负、localtokens排除/单run与任务反侧，不授本地学生全质量或生产SLO；未核实现/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。

- `SF-2026-ARXIV-2611-18533` — Daily2026-11-17；Source复用same sole R235 actual§2–4/A1–4/C1–5必要，作者完整消费并具体owner读，2+2+2=6，仅训练policy配对的固定renderer/演进steering程序两时钟与旧record趋势-v新rolloutgate差额深入。保重复gate选偏/full组合范围/evalSD/费用估算、prefixcache反事实重放与3of4分母，不采具体D程序/Eprompt/执行安全或复现。PRE/SAVE/POST依真实后到层，不预I。
