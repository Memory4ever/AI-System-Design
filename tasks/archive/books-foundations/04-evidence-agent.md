# 从平台证据到 Agent 行动：Ch65–84 基础复核

这是对当前工作树的补全建议，不是逐行审稿或运行验收。按 [ROADMAP](../../../ROADMAP.md) 定位 owner，逐章读中心推理、相关算例及交接，在全章（含 Review notes）查候选概念的中英文、公式和来源，再与邻章对照。行号供定位，编辑后按小节名回查。「新增导读」只说建议在该处引入，不断言全书从未提及；论文按下文所指段落或原始页面核对，不表示通读、复现或验证当代实现。数字是教学假设，除明示来源外并非论文结果。

建议先走两条短线，均沿现有例子修改：

- 平台：先读 Ch66 的 A/B 离线逐请求差异，再换到 R2 灰度例，沿 Ch67 的全路径超时、Ch68–69 的证据边界、Ch70 的资源分摊，最后回 Ch73 决定是否继续。先补 Ch66、67、70 的手算，勿把三者的分母混用。
- Agent：给 T-42 工单找依据（Ch74–77），执行后却没有确切回执（Ch78–81），再问换执行者或连接协议能否消除不确定性（Ch82–84）。先补 Ch76、79，再读 Ch82 的分派分支；Ch72 是全过程的权限前提。

## 平台：份额、观测与发布

### Ch65 [AI 集群公平共享与 GPU 调度：以 KAI Scheduler 为例](../../../books/part-06-ai-infrastructure/65-kai-scheduler.md)

**保留**。L32「Queue Hierarchy 与 Fair Share」已把父级 8 卡、子队列从 4+4 到 6+2 再归还 2 卡算清，L65 还用两个 12 GiB 工作集说明逻辑份额不保证可共置。通用多资源公平归 [Ch63](../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) L138–142，回收粒度看 [Ch64](../../../books/part-06-ai-infrastructure/64-volcano.md) L89。无需把层级预算改写为 DRF 算法。验收：若最小可暂停单位是 4 卡，目标差额 2 卡是否就能立刻交付？

已引于 Ch63 L490：[Dominant Resource Fairness: Fair Allocation of Multiple Resource Types](https://www.usenix.org/legacy/events/nsdi11/tech/full_papers/Ghodsi.pdf)（Ghodsi 等，2011），原文示例按主导份额比较用户；这是通用对照，不证明某个 KAI 版本实现同一策略。

### Ch66 [Evaluation System](../../../books/part-06-ai-infrastructure/66-evaluation-system.md)

**补推导**。L3734「平均值、切片与不确定性」已经反对把两组配对结果当独立样本，L3759 还区分不劣与未检出显著差异。接续原题：令每题差值 D = B 成功指示 − A 成功指示，12 个 +1、9 个 −1、79 个 0；均值 0.03，二阶矩 0.21。若仅为示范暂把 100 对当独立同分布抽样，样本均值标准误估计为 `√[(0.21 − 0.03²)/99] ≈ 0.046`。这不是固定套件的发布结论。验收：若 100 题其实来自 10 份文档，应按什么单位保留配对、重采样？答题净增能否抵消一条已核实的权限违规？

新增导读：[Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages](https://www.cambridge.org/core/journals/psychometrika/article/abs/note-on-the-sampling-error-of-the-difference-between-correlated-proportions-or-percentages/698C2461BE63F5848763502D54E534FD)（McNemar，1947，核期刊卷期及摘要）。只引入相关比例差问题；上式直接来自样本方差，非原文检验式，亦不替代切片门禁。

### Ch67 [Monitoring](../../../books/part-06-ai-infrastructure/67-monitoring.md)

**补推导**。L160「平均值为什么危险」讲的是把多台实例的请求合成一个人口；L240「SLO 与 Error Budget」已有 99/100 与 99/99。两者之间应补另一种聚合：**一个请求要等齐多个分支**。同起点、忽略固定开销、每支独立且同一截止前完成概率 0.99，100 支至少一支超时的概率为 `1 − 0.99¹⁰⁰ ≈ 63.4%`。若所有分支恰被同一事件同步拖慢，边际概率不变，整体超时率却为 1%。验收：改成等到任意一支完成，原公式哪一步失效？实际依赖边交 Ch69 查。

新增导读：[The Tail at Scale](https://research.google/pubs/the-tail-at-scale/)（Dean、Barroso，2013，Google 论文页摘要）解释规模增大时局部慢响应为何影响整体；独立与完全相关是这里构造的两端，不是线上分布假设。

### Ch68 [Logging](../../../books/part-06-ai-infrastructure/68-logging.md)

**补出处**。L78「可靠传输与背压」已有 collector 接收、持久收据、ACK 丢失重发、按事件去重和无法据空查询判定未发生。保留逐跳重试以降低局部失败代价，在 L96 旁标出端到端原则；Ch78 再处理业务动作，不在此引入事务教程。验收：若末端收据确认日志已存，业务更新却未提交，哪一层仍不能宣布成功？

新增导读：[End-to-End Arguments in System Design](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf)（Saltzer、Reed、Clark，1984 期刊版，作者版 PDF 第 5、7 页的确认例）。复用「由有能力核对结果的一端作最终确认」的设计原则，不把 OTLP 写成该论文直接实现。

### Ch69 [Trace](../../../books/part-06-ai-infrastructure/69-trace.md)

**补出处**。L18「从总延迟到 Critical Path」已有 65 ms 与 95 ms 对照；L87–112「Context Propagation 与异步边界」及「Sampling 的偏差」已论证共享 batch、跨节点时钟与采样。只在 L109 点明标量逻辑时钟满足「有先后依赖则时钟递增，反向不成立」，不得按数值差推断物理耗时。验收：两段并发工作分别打上 5、8，丢了一条消息记录后，能否凭此补出因果边？

新增导读：[Time, Clocks, and the Ordering of Events in a Distributed System](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)（Lamport，1978，Clock Condition）给偏序约束；[Dapper, a Large-Scale Distributed Systems Tracing Infrastructure](https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/)（Sigelman 等，2010，Google 技术报告摘要）给共享库插桩与采样取舍。前者约束解释，后者说明采集；不是一条产品继承链。

### Ch70 [Cost](../../../books/part-06-ai-infrastructure/70-cost.md)

**补推导**。L354「共享 Batch：边际贡献与分摊政策要分开」已有 Shapley-style 参照和在线估计器，尚可让读者算出两种不同的边际。固定环境与基线，空批、仅 A、仅 B、共同执行分别耗 0、6、4、8 个能量单位。A 先加入贡献 6，后加入贡献 4，顺序等权平均得 5；B 同理得 3。只算共同执行时逐个移除的差值则为 4、2，合计不等于 8。验收：若空批有常驻开销，如何先定增量基线？为何 5:3 不自动成为租户报价或各自等待时间？

新增导读：[A Value for N-Person Games](https://www.rand.org/content/dam/rand/pubs/papers/2021/P295.pdf)（Shapley，RAND P-295，1952，§3，式 5–6）。原理是对不同加入次序的边际取平均；把参与者换成请求、价值换成实测增量成本，是本章应用，不是论文的 GPU 结论。

### Ch71 [Multi Tenant](../../../books/part-06-ai-infrastructure/71-multi-tenant.md)

**跨章串读**。L51「四个隔离平面」与 L77「GPU 与 Queue Fairness」已分上限、最低承诺和竞争份额，L121 再分替换价值与接纳责任。建议从 L79 的「长期分配」回链 Ch65 L48，明确竞争目标可逐轮计算，历史占用窗口是另一个选项；再读 Ch70 L327 的实际计费。验收：两个团队都拿到 8 卡，但一方产生多数一次性缓存写入，能否据份额相同推出隔离充分、账单相同？

### Ch72 [Security](../../../books/part-06-ai-infrastructure/72-security.md)

**补出处**。L20「从资产与信任边界开始」有主体、租户、任务授权的交集；L3735「Canonical Action 与 Effect-time Authorization」和 L3931「Agent 授权必须沿 Delegation Chain 单调收窄」覆盖执行前复核、读取与转送分责。只在交集式后加一对问题：给了多少权？哪些访问一定会检查？验收：批准后、执行前撤销许可，旧工单与旧审批是否足够继续？Ch78、83 使用判定结果，不重定义权限。

新增导读：[The Protection of Information in Computer Systems](https://web.mit.edu/Saltzer/www/publications/protection/Basic.html)（Saltzer、Schroeder，1975，§I 设计原则 c、f）。完全中介与最小权限分别约束检查覆盖和授权范围；上述交集与动作门是工程应用，不是原文给出的 Agent 实现。

### Ch73 [Production Best Practice](../../../books/part-06-ai-infrastructure/73-production-best-practice.md)

**保留**。L88「Progressive Delivery」已把 shadow 副作用、灰度路径分母、实际执行 revision 和切回后的在途影响分开；L207「SLO 驱动运行」接到变更冻结与演练。保留这一组串读终点，无需重讲 Ch66 的统计方法或 Ch67 的预算公式。验收：将变更从适配层换成模型采样器，复用同一次模型输出做回放为什么失去验证力？回退至 R1 的成功又该算给谁？

## Agent：从证据消费到外部效果

### Ch74 [Prompt](../../../books/part-07-agent/74-prompt.md)

**补演进**。L20「Prompt 改变的是条件，不是参数」已讲零样本、少样本与参数不更新；L77「Instruction、Example 与 Schema」已有选样和排列的分别对照，L504–505 也有 GPT-3、CoT 来源。可在 L100 前补一组消融：无示例、原标签示例、保留相同输入与格式但随机替换标签。这样把「看例子有帮助」推进到「究竟从哪部分获益」。验收：若随机标签仍有效，能否证明模型本次学到了新的标签映射？换成不透明的临时类别名还要测什么？

新增导读：[Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?](https://aclanthology.org/2022.emnlp-main.759.pdf)（Min 等，2022，§4）。这是对少样本效果的机制辨析，结果限所测分类和选择任务，不能推出工单示例可以随便标。

### Ch75 [Context](../../../books/part-07-agent/75-context.md)

**保留**。L48「Token Budget 是容量约束」已经把输出预留纳入约束；L102「Context Assembly Pipeline」将权限、排序、渲染分开，L170 有集合覆盖对照。已有从逐项相似到联合选证的成本与反例，不补通用背包算法史。验收：预算减半后，只能选两段，最高分两段都复述同一条款；若低分第三段才含例外条件，应给 Ch76 的召回与本章的材料选择分别记什么错误？

### Ch76 [RAG](../../../books/part-07-agent/76-rag.md)

**补演进**。L39 已提原始 RAG，L599「检索表示决定可表达的匹配」已有双塔点积、对比损失与误负例；L972 有词法、稠密和混合路径，L1755「文档也可以成为独立生成分支」甚至已有生成前缀驱动的后验混合。缺的是让读者算清**候选怎样排、文档怎样进入概率**的两处连接。

1. 在 L526「Retrieval 的基本度量」先给词法对照。固定词及语料统计，BM25 的词频项可看作 `tf/(tf + K)`，其中 `K = k₁(1 − b + b·文长/平均文长)`，省略不影响此比较的公因子。先固定文长看重复词收益递减，再固定词频改文长；稀有工单号与同义改写各试一次。词法与双塔是可并存的候选路径，不是后者淘汰前者。
2. 在 L39 之后给两篇等权文档、两个目标 token。设给定各自文档及已知目标前缀，两步条件概率分别为 (0.9, 0.1)、(0.1, 0.9)。固定候选集，RAG-Sequence 先逐文档连乘再加权，得 0.09；RAG-Token 在每步按检索权重混合再连乘，得 0.25。逐步混合不表示重新检索，更不能把 L1755 的动态后验直接称为后一公式。拼接则是一次联合条件输入。验收：若只生成一个 token，在相同文档权重和生成器下两种原式为何相同？若必须同时核对正文与例外条款，哪项证据仍不能由概率替代？

新增导读：[The Probabilistic Relevance Framework: BM25 and Beyond](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf)（Robertson、Zaragoza，2009，§3.4，作者综述，非首发年份）支撑饱和与长度修正。已引于 L3244–3245：[Dense Passage Retrieval for Open-Domain Question Answering](https://aclanthology.org/2020.emnlp-main.550.pdf)（Karpukhin 等，2020，§3.2）支撑批内负例；[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/pdf/2005.11401)（Lewis 等，2020，§2.1–2.2）给两种边缘化并明确使用 DPR。这里有具体组件依赖，不给所有现代检索管线认定同一谱系。

### Ch77 [Memory](../../../books/part-07-agent/77-memory.md)

**保留**。L22「Context 与 Memory 的状态边界」用同一观察、不同历史需要不同动作解释为何保留状态；L905「Consolidation 与 Forgetting」已按物化视图讲失效重算，L1940 用版本 7 的并发冲突解释 CAS。无需再添数据库术语史。验收：原材料被更正，而旧摘要的写入恰好通过版本检查，哪一层应判摘要过时？Ch75 的本次可见视图能否让过时摘要重新取得事实资格？

### Ch78 [Tool Calling](../../../books/part-07-agent/78-tool-calling.md)

**补出处**。L20「从生成文本到环境转移」已有提案、准入、观察三层，L853「Retry、Idempotency 与 Exactly-once 幻觉」已解释超时、在途请求及保留期。只在 L870 并排标出传输调用标识、逻辑操作标识和外部结果收据。验收：换一次连接，旧操作已发出却无回执，新调用号足以证明允许再发吗？恢复流程转 Ch81。

新增导读：[Implementing Remote Procedure Calls](https://www.cs.cmu.edu/~dga/15-712/F07/papers/birrell842.pdf)（Birrell、Nelson，1984，pp. 49–50）。原实现明确区分正常返回、异常时执行结果未知和重复调用包识别；复用的是失败语义，不能由此推出任意工具的业务效果恰好一次。

### Ch79 [Planning](../../../books/part-07-agent/79-planning.md)

**补推导**。L39「从目标到状态图」已有 POMDP 教材、belief 定义、先转移后修正的文字和邮件例；L227、376 也已有 PDDL 并发语义与求解器边界。只补一轮手算：假定已送达概率 0.4，等待后原未送达者有一半送达、送达不可逆，预测得到 0.7。若状态查询对已送达报阳概率 0.9、对未送达误报概率 0.1，阳性后的后验为 `0.7×0.9/(0.7×0.9+0.3×0.1) ≈ 0.955`。验收：若两种状态下报阳概率相同且非零，查询还有多少信息？即使后验很高，为何也不能取代外部回执？

新增导读：[Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf)（Kaelbling、Littman、Cassandra，1998，§3.2–3.3）。概率更新以已知模型为前提；Ch77 的历史摘要并不因此成为充分统计量，Ch25 的预测也不成为真实执行记录。

### Ch80 [Reflection](../../../books/part-07-agent/80-reflection.md)

**保留**。L46「Reflection 与 Retry 的区别」已有无草稿、空脚手架与真实草稿的预算匹配对照，L566「Critic Accuracy 不等于 Intervention Value」进一步算挽回失败、打断成功与额外成本。无需借别的领域类比重立纠错原理。验收：模型升级使原始成功率大幅提高，复核器识别能力不变，净收益能否转负？用 Ch66 的配对口径验证。

### Ch81 [Workflow](../../../books/part-07-agent/81-workflow.md)

**保留**。L106「Durable Execution 与 Replay」区分重建控制状态和重采样；L120「Retry、Idempotency 与 Compensation」已有 T-42 未知结果、迟到回执和补偿步骤，L157 还指出撤回公告不能让读者没看过。直接以这里作为多步补偿的 owner。验收：流程已确认发布成功，通知也已发出，此后撤回成功，哪些外部影响仍然存在？若补偿失败又应保留哪份状态？

已引于 L1727：[Sagas](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf)（Garcia-Molina、Salem，1987，pp. 249–250）说明长事务分解、语义补偿与中间结果可见性。本章借用其原则，未取得任意外部 API 的数据库事务保证。

### Ch82 [Multi-Agent](../../../books/part-07-agent/82-multi-agent.md)

**补演进**。L85「典型拓扑」和 L114「Coordination Tax」已分集中、同伴、共享状态及其成本；L1026「Identity 与 Delegation」已要求租约、调度器与独立核验。可在 supervisor 例后增加一个选人分支：能力和负载稳定时直接指派；只有各执行者更清楚本地条件时，才比较公告任务、按资格应答、选择承接者的往返代价。验收：若应答还在途中，任务期限已到，能否据迟到应答取得执行权？选择结果为什么还要经过租约和授权？

新增导读：[The Contract Net Protocol: High-Level Communication and Control in a Distributed Problem Solver](https://www.reidgsmith.com/The_Contract_Net_Protocol_Dec-1980.pdf)（Smith，1980，Fig. 1 及任务公告、投标与授予消息）。它给出一种分布式任务分配机制，既非现代多 Agent 的唯一前身，也不证明协商总优于直接派单。

### Ch83 [MCP](../../../books/part-07-agent/83-mcp.md)

**跨章串读**。L20「为什么需要协议层」已有 3×4 与 3+4 的接口账；L286「MCP 与 Workflow/Multi-Agent 的边界」和 L334 的五类契约已区分协议终态、真实任务和业务效果。让读者带着 Ch78 的 RPC 例读 L300，再把待对账结果送到 Ch81。不要从 RPC 的绑定与传输语义推导 MCP 或 A2A 的历史继承。验收：远端只确认协议对象取消，外部操作仍可能完成，谁查效果、谁决定是否补偿？

### Ch84 [Agent Platform](../../../books/part-07-agent/84-agent-platform.md)

**跨章串读**。L138「三个平面」已用 T-42 分清谁决定、谁执行、谁取证；L252「长任务恢复依赖 Event Log，而不是 Transcript」有先记日志再更新状态、快照偏移和 L317 的职责划分。保留这一收束，只把 Ch72 当前权限、Ch78 权威操作结果、Ch81 恢复状态与 Ch83 协议状态带进同一次演练。验收：快照落后一条日志，旧授权已过期，远端只确认收件；哪些内部状态能重建，哪些效果必须核实，哪些动作不得继续？能逐项指出证据来源即可，无需再开一节分布式系统史。
