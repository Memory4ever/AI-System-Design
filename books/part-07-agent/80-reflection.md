# 第80章 Reflection

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-REFLECTION`
**Legacy Chapter:** Ch76
**Status:** 本版定稿

**Roadmap Intent:** 模型如何基于反馈修正自己的中间结果。

## 本章要回答的问题

Reflection 为什么有时能改进结果，有时只会把错误解释得更流畅？它与 verifier、retry、RLHF 和训练更新有何区别？何时应该停止迭代并升级给人？

[上一章](./79-planning.md)让模型提出一条预期路径；本章从实际检查暴露的差额出发，回答“哪一部分值得改、依据是什么、何时不再改”。工单 T-42 的草稿若仍然使用旧条款，反馈要指出哪项断言与哪一段原文不符，才能限制重做范围；[下一章](./81-workflow.md)再把这些选择落为可恢复的工作流。

本章的核心判断是：**通常所说的 Reflection 是不改模型权重的 inference-time feedback loop：观察结果、定位缺陷、提出有界修订，再验证修订。它的收益取决于反馈能否指出真实且可修的差额，而不是反思文字有多长。** 后文还会讨论改变参数或程序的分支；那已跨过状态所有权边界，必须另有训练、版本与回滚合同。

## 基本循环

```text
candidate y_0
→ feedback f_0 = evaluate(y_0, evidence)
→ revised y_1 = refine(y_0, f_0)
→ ...
→ accept | stop | escalate
```

Self-Refine 让同一模型产生 feedback 和 revision；Reflexion 将环境反馈总结为语言并写入 episodic memory。
二者是**不修改权重的 verbal test-time adaptation**，不等同于第 31～34 章的参数训练或 policy optimization。

## 反思对象要分开

以“生成并发送一份报告”为例：引用与原文不符可以改回答；检索不到原文可能要改检索步骤；发送超时却不知道是否送达，则应先核对外部状态。三者都表现为“任务没好”，却不能用同一次自由重写解决。

系统可以修正：

- output：格式、事实、表达；
- tool arguments：参数或目标；
- plan：依赖、顺序、替代路径；
- context：缺 evidence、冲突、压缩损失；
- memory：错误写入、过期事实；
- policy configuration：只能由授权 owner 修改。

模型不能通过 reflection 宣称安全 policy 是阻碍并自行删除。Policy violation 的正确动作通常是 reject/escalate。

## Reflection 与 Retry 的区别

Retry 重试同一 operation，适合按工具合同可重试的暂时性失败；Reflection 修改 candidate 或 plan，适合有证据可定位的缺陷。副作用结果未知时，不能只凭错误看似暂时就重试。

端到端恢复常把两者混在一起：检测失败、路由重试、提供 critique、重新 grounding 与 candidate selection 是不同 treatment。只有 paired ablation 能把额外收益归因于 rich reflection；若简单 retry 已解释大部分 recovery，就不应把结果记给长 critique。机制分解提高实验成本，却能避免把第二次采样机会误写成自我纠错能力。

第二轮读到草稿时，还应拆开三个可能作用：重新解题的额外采样、空白但符合输出格式的 review scaffold、以及草稿内容本身。对照需匹配模型、题目、调用预算与提示结构，再分别给出无草稿重答、空 scaffold 和真实草稿条件；否则弱模型草稿的“帮助”可能只是重新解题，代码任务的收益也可能来自补齐语法骨架。真实内容甚至可能锚定错误实现，空骨架反而更好；但弱草稿对某些更弱 reviewer 仍有用，不能把单个代码基准外推为“总该丢弃草稿”。这条归因把额外调用与评估成本换成可选择的 retry/review 路径，具体策略仍需按任务、模型能力和外部 verifier 校准。

<!-- source-family:SF-2026-ARXIV-2604-01029 -->

<!-- source-family:SF-2026-ARXIV-2609-12746 -->

若失败来自 authorization deny，重复或改写调用不应绕过 policy。若远端 action outcome ambiguous，应先 reconcile state，而不是让模型“换一种方式再做一次”。

## Reflection 应输出可执行诊断

多约束任务还存在一种有用的不对称：一次发现同时满足所有条件的 candidate 可能很难，
但检查 candidate 是否分别满足每个条件往往更容易。Reflection 因而不应只输出整体
“通过/失败”，而应把 verification 结果转成下一轮的控制信号：

```text
provisional candidate
→ constraint-wise audit
→ verified | unresolved | conflicting | invalidated
→ preserve valid progress
→ target the remaining uncertainty
```

这并不保证 verifier 正确；它只是避免每轮从零搜索，或在已有证据尚未满足所有约束时
过早接受答案。

有用 feedback 应定位：

```text
failed criterion
evidence
suspected cause
affected plan/output state
proposed bounded change
confidence
```

例如，诊断应是“引用段落只支持相关性，当前结论写成了因果；保留数据与来源，将该断言收窄，随后重验引用和其他已满足要求”，而不是让模型自由发明更强解释。`confidence` 只表示诊断者的判断；允许改哪些字段、用什么规则接受结果，仍由外部任务合同决定。

对 T-42，一次可检验的诊断是：“这版处置草稿采用了旧条款的 10 秒；已核的现行原文是服务 A 的 30 秒。只修改关联断言和出处，保留其它满足要求的内容。”复核要看原文版本、适用范围和改动边界，不接受修订者自己宣称“纠正完毕”。如果现行原文其实没核到，下一步是补证或停下；如果问题是写入后没有回执，下一步是查真实结果，重写草稿不会增加这方面的证据。

“答案不够好，请改进”会导致无方向重写。结构化 diagnostics 让 workflow 决定局部重试、replan 或回滚。

## Stopping Policy

无限循环会消耗 token、tool calls 和 wall time，并可能来回振荡。停止条件可包含：

```text
verifier passes
max_iterations
no material delta
same failure repeats
budget/deadline reached
risk threshold exceeded
human decision required
```

Runtime 必须持久化 attempt、feedback 和 decision。只把全部历史重新塞入 Context 会越来越长，还可能强化错误。

## Feedback 来源决定价值

Feedback 可以来自：

| 来源 | 示例 | 独立性 |
| --- | --- | --- |
| Deterministic verifier | compiler、tests、schema、constraint solver | 对形式化检查通常较高，仍受规则/测试覆盖限制 |
| Environment | API result、game state、user correction | 中高 |
| Separate evaluator | judge model、specialized classifier | 取决于模型/数据 |
| Same model self-critique | “检查自己的答案” | 低 |

### 先分清检查独立性与可见信息

把同一错误说得更有条理，并不会增加证据。外部检查的优势是给出生成过程之外的可失败条件；但“确定性”只表示同输入同结果，不代表测试完备。代码通过一组测试后，保留的是该版本对这组测试的有效结果；若修订了代码或依赖，还必须对新版本重跑。

仍看发送报告。生成者和另一个评审都读到昨天的收件人表，能分别检查地址有没有抄错，却都看不到今天已撤销的授权。两票一致没有排除同一份过期输入；继续改措辞也不会更新名单。下一次调用应向有权的目录查当前版本，查不到就停在未发送状态。反过来，若地址与授权都已确认，只是附件不合格式，本地校验器就能给出修复依据，无需再问一次目录。

诊断失败还应先区分“不能修正这类错误”与“在当前continuation接口下没有触发修正”。把相同错误内容分别放进user message与未结束的assistant prefix，可以测试来源角色和续写格式的敏感性，但它改变了template与位置，不能当作纯心理归属的无混杂干预。[受限自纠错对照](https://arxiv.org/html/2507.02778v1#S6)中，部分模型能修外部呈现的错误，却延续自己的错误；追加纠错marker又能改善部分结果，说明一次self-critique失败不直接证明能力不存在。这里的“外部错误”仍由同一模型读取，不是新增独立verifier，受控注错亦不代表自然错误人口；训练数据缺纠错轨迹的解释还未获因果证明。应保错误span、role/template、是否已提交答案、追加预算与独立终答判据，计全部续写/判分费；marker或域外回归不稳时，保原候选、可信tests和有限人工升级，不把更多反思词或盲点相对下降授为最终正确性。<!-- source-family:SF-2025-ARXIV-2507-02778 -->

外部检查也须声明依赖：若复核仍调用正在退化的执行工具，工具给出的结果不自动成为独立证据，漏检能力与复核费用应一起估计。一个[受限分配模型](https://arxiv.org/html/2611.03192v1)固定输入污染率，并在生成错误不随工具健康状态变化、只有runner检查的catch能力退化、复核动作不改变后续错误和观测时，将选择化为当前预期错误损失与费用的比较；较高退化belief不保证应逐级增强检查，最优尾部甚至可是不检查。该模型的checker只拦继承错误，不能消除本步新生成错误；这不是开放工具任务的免检许可。健康观测、catch率与费用校准、全部复核均计费；检查会改变后续状态、相关失败或校准不稳时，应重建动态控制，保固定检查、独立执行证据及高风险人工门，不迁移其阈值结论。<!-- source-family:SF-2026-ARXIV-2611-03192 -->

评审与修订共用context时，即使声明忽略某条疑问，writer也已经看过它；另一条受限接口先让reviewer提出原子问题，再由filter按当前任务与读者需求选择需要回应的目标，fresh writer只读原材料与获准目标，不继承被拒疑问及reviewer推演。Filter决定的是哪些问题值得写，不决定哪些事实为真；原材料支持的scope、tradeoff和failure mode仍保留，不能把少回应疑问变成删证据或扩大原命题。<!-- source-family:SF-2026-ARXIV-2610-36717 -->

[受限review/filter/writer研究](https://arxiv.org/html/2610.36717v1#S4)仅25份英文business drafts、单LLM assessor与多种prompt/隔离同时变化，不能识别纯隔离因果或未见领域泛化；filter主观reader probability不是校准风险，零被judge发现也非实际零错误。正文与表中unsupported统计未闭，不抄成精确降幅或无幻觉保证，有限file访问也不证明安全隔离。审查、筛选、context传递、重写和独立事实验收全部付费；过滤或证据不足时保原稿、明确获准修订范围与可信人工/可执行检查，不让反馈筛选降低原验收标准。

### 误放行、误拒绝与允许修改的范围

反馈既决定是否修，也影响怎样修。漏掉错误会提早接受；把正确结果判错则可能制造新的错误。先保留原候选与已经满足的义务，才有条件比较修订是否净改善。

反思次数还须与验证错误类型分开：把错误答案误放行，会使修复循环过早停止；把正确答案误拒绝，则可能丢掉已正确的候选并继续付费。两者不能用一个总验证准确率抵消，更频繁地反思也不保证二者同时下降。[简化Transformer的受限对照](https://arxiv.org/html/2510.12157v1)显示，强化学习可以增加反思并改善部分域内结果，却只改变两类错误的取舍，未获得同样的域外改善；其简化状态和无限预算条件不授真实LLM的收敛或正确性保证。应分别保存原候选是否正确、接受/拒绝、修改后结果与全部尝试预算；缺独立真值时这些仍是待核信号，而非自产标签。验证、重生与训练均付费，误放行、误改或净收益不稳时保留原候选、有限重试与外部验收，不由反思频次或自评通过批准提交。

<!-- source-family:SF-2025-ARXIV-2510-12157 -->

反馈还可以带不同的写入权限，而不把每个critic都当成能重写全部策略的同一优化器。一条[受限安全对齐分支](https://arxiv.org/html/2509.01909v1)把安全策略与满意度策略分开：安全反馈可调整两类，满意度反馈只提出后者的修改，再由同一生成器重生回答。这是策略文本的非对称编辑接口，不是已验证的可微梯度；保住一段安全文字也不能保证耦合生成器的新回答满足原约束，后续参数学习更不能继承这一冻结。满意度或评审者想象的再次使用意愿不是真实留存，少量中文单轮与同源judge的改善也不认证危害下降；部分一般能力仍会退步。策略制备、全部重生与judge、偏好训练和独立安全回归均付费；反馈权限冲突、语义误判或旧义务退化时，保留原策略与回答、限制修改范围或升级独立验证，不让更高综合分替真实policy与结果验收。

<!-- source-family:SF-2025-ARXIV-2509-01909 -->

外部反馈也不是同样强的修复信号：`NameError`一类traceback能定位缺失对象，单纯`AssertionError`往往只暴露答案不符，未说明哪条算法假设错了。一个受限小模型代码对照中，简单generate–execute–refine已能获得主要收益，更复杂的受约束pipeline没有稳定超过它；因此应先检验反馈是否可行动，再把收益归给拓扑。明确的执行测试已通过的candidate应保留，不再为凑轮数继续改写，因为修复器也可能破坏原来正确的代码；这只保护当前测试义务，不认证未见输入正确或安全。搜索、refiner与反复评价都增加成本，单次随机fitness还会偏选幸运候选，须另作未参与选择的重复验证。[作者的1–3B/Python/HumanEval与MBPP实验](https://arxiv.org/html/2604.21950v1)仅支持这些局部边界，早停退化分析还是single-run，不推导所有模型、任意DAG或同预算净收益；缺可靠oracle时仍保留原候选、有限retry或人工核验。<!-- source-family:SF-2026-ARXIV-2604-21950 -->

诊断器还可以先决定某个候选是否退出修复人口，再决定其余候选该怎样改。先学习一个“当前抽取正确”的二元门，通过者保留并移出后续轮次；未通过者分别交给遗漏与冗余诊断，再把反馈用于改写下一轮prompt，而不是直接用评价gold改答案。[SCIR的受限分支](https://arxiv.org/html/2512.12337v1#S3)由gold与teacher抽取差制备checker训练标签，运行时的三个learned消费者不再拥有gold权限；所谓correct早退是模型判定，不是完整性证明。误放行会冻结错误，误拒则继续付费或改坏原候选，missing信号也不能证明未报部分已经齐全。应共同保存原输入/抽取、checker与训练标签来源、二元判定、两路诊断和每次prompt/输出，把已提交人口、继续修复人口与全部任务分母分开。未训练checker的局部反退及训练数据/能力共同变化限制拓扑归因；原轮数/空负集合的印式未齐也不能补成唯一执行recipe。造数、checker训练、每个检测/重写/抽取和独立全任务回归均计费；门的误放行或诊断支持不足时，保原候选、可信schema/人工逐项检查与有限重试，不由较少后续调用批准无误差传播、任意extractor或安全提交。<!-- source-family:SF-2025-ARXIV-2512-12337 -->

反馈看似可行动，也还要证明本次收益来自它的错误内容，而不只是额外重试的形式。一个[受限placebo对照](https://arxiv.org/html/2607.12962v1#S2)在同一任务与生成预算下保留prompt scaffold，分别移去任务相关error内容或错配donor事实；将反馈编入adapter时，则在同量训练样本与更新配方下打乱task–error对应，另与无adapter基线比较。两通道保持的对象不同，不能把跨stack结果混成唯一学习因果；相同候选数也没有免除token与训练费。其困难小模型人口中，真实内容未胜同形式placebo，只支持该内容credit尚未识别，不证明所有反馈无用或两方法等效。Public-test screen与最终hidden确认还须分账：同一候选同时过两tier才是后者，预先gate失败而不花hidden预算，不是已测出hidden零收益。全部内容制备、重试/adapter训练、placebo与独立功能回归均计费；样本、scaffold或误差映射不可信时，保原候选、有限独立重采和可信tests，不由retry成功、训练过或null标签批准真实修复与安全。<!-- source-family:SF-2026-ARXIV-2607-12962 -->

有可核反馈时，反思能否省搜索，还取决于它怎样改变下一次候选分布，而不是有无一句“再想想”。一条[受限in-context search分析](https://arxiv.org/html/2607.06720v1#S3)要求反馈定位足够早的错误、分支数有界、正确路径在每个局部选择仍有支持，并按指定logit规则压低已排除的前缀、不重新启动同一失败分支；在这些条件下，历史才能成为搜索剪枝状态，得到相应的轮数节省。自由文字reflection并不自动执行该更新，也不因此等于Bayesian posterior，有限context丢掉排除记录还会破坏条件。晚定位、误正反馈或修复引入新错都可使收益失效；从已成功轨迹抽prefix的局部实验也不认证全部语义或单调进步。反馈制备、历史驻留、重采样与全部prefill/串行等待仍付费，少轮数不是完整低延迟；定位、局部支持或可复查更新不成立时，保独立重采、有限重试、可信可执行反馈与原候选，不由理论轮数界批准自然反思或所有RLVR必收敛。<!-- source-family:SF-2026-ARXIV-2607-06720 -->

保存最好候选也不保证批评没有代价：它只保护已经发现的结果，不能追回被方向性建议占用的探索轮次。可先固定可选配置空间、预算与结果接口，比较有反馈的选择策略和无反馈的独立探索；即使每个新候选都真实评分、较差者不替换当前最优，后续采样仍可能持续绕开有价值区域。[一项受限搜索审计](https://arxiv.org/html/2611.19037v1#S3.SS2)中，批评与提案共用一次模型调用，因而审计的是含解析和回退的整体选择策略，不是文字批评的独立作用。发现最近一次选择较差后再切回无反馈，只能限制继续偏转，不能恢复同预算从头探索的分布；较高有害反馈检测AUC也不保证整条搜索不劣。应分别核已见最优、全部尝试与剩余探索机会，改变候选池、预算或模型后重新比较完整策略。全部候选训练/评价、批评、门控制数与独立最终回归均计费；方向、反馈支持或净预算不合时，保原候选和固定预算的无反馈探索，不由单调incumbent、一次gate改善或平均不劣批准每个任务安全和搜索净收益。<!-- source-family:SF-2026-ARXIV-2611-19037 -->

图式流程的末端错误还可能由一片相互放大的区域造成，只修当前报错节点未必切断传播。一条受限诊断分支结合节点局部error、子图spectral proxy与边界耦合，提出优先检查的connected region，再把这份范围交给定位或修复者；[有限图误差对照](https://arxiv.org/html/2607.01767v1#S5)增加的是修复预算的区域选择，不是识别了真实cause或获得可直接执行的全局稳定保证。估计operator和谱半径不能自动替任意非normal图的误差范数，候选grow/prune的未闭口径也不照补recipe。原修复对照主要将合成图中选区error理想清零，真实LLM改写、环境rollback与最终结果仍须另验；某些精确定位还弱于局部baseline。误差测量、子图搜索、定位调用、实际修复和独立全图回归均付费；proxy、图依赖或修复净值不可靠时，保可信traceback、原正确candidate、较窄有界重试与人工核验，不由高放大分或理想清零收益批准真实故障已修与安全提交。
<!-- source-family:SF-2026-ARXIV-2607-01767 -->

修复信号还必须注明它要交给哪一个executor，而不能只按提出者或judge更强来排序。在同一可恢复failure state与冻结candidate集合下，应分别重跑该executor的原action与候选repair，用后者减去前者的结果定义净repair value；否则原动作本来就可能成功，或repair只适合另一种执行分布。[受限错配对照](https://arxiv.org/html/2610.38610v1#S2)中，强模型/greedy重放选出的候选未必胜该executor自己的rollouts，等预算亦可反退；这不证明强judge普遍无用，matched selection也只是有限程序而非真oracle。应绑定executor/checkpoint、候选producer/可见信息、restore状态与独立后续rollout，crossfit选择/评价，不将更多错executor样本等同少量目标executor样本。三种文字环境可精确restore不授物理回滚，unscreened仍限任务/位置，privileged候选不保线上可得，90%轨迹区间不涵全部生成变异。全部候选制备、训练、恢复/重放及独立评价计费；状态或净值资格不足时，保原action、可信局部反馈与有限retry/人工核验，不由judge分数批准动作提交。<!-- source-family:SF-2026-ARXIV-2610-38610 -->

### 从可执行检查到视觉和文字比较

编译失败有明确位置，视觉质量与叙述忠实度却常需代理评判。此时应区分“反馈分数提高”“修订确实被执行”和“任务真实改善”，不能让前一项自动证明后一项。

反馈也可以先限定训练轨迹的接受规则，再决定部署是否继续调用critic：渲染代码取得多时刻截图，由视觉critic给反馈与reward，只在分数超过当前best时接受修订，失败重采达到上限就停；policy token参与RL，critic反馈另作可选蒸馏。[ReLook的受限分支](https://arxiv.org/html/2510.11498v1#S2)将生成、视觉反馈与轨迹选择连起来，但单调的是该critic被接受的轨迹，不是真实质量，也不是全部尝试的无回退保证。部署撤去critic/截图后仍有多轮self-edit，不能继续继承训练的外部比较门；可渲染更不等交互语义、权限或所有reward hacking已解决。原稿人评新做与继承已有证据的来源表述冲突，应保留而不拼成独立真值。全部拒绝/重采、渲染、critic/蒸馏训练、checkpoint选择和最终功能回归都计费；代理漂移、真实结果或净预算不合时，保留原候选、可信测试/视觉核验和较少反思，不由proxy单调或少一次大模型调用批准通用可靠性与免费提升。

<!-- source-family:SF-2025-ARXIV-2510-11498 -->

分析代码的修订还可以在末端回选版本，而不让最后一次修复天然成为交付：先为同一问题提出多路代码，选初稿后分别读取代码诊断与渲染图反馈，有界修订；每版执行所得文字/视觉产物再被解释成insight，并将保存的各版代码与对应解释一起交给final judge。[一条受限数据分析分支](https://arxiv.org/html/2511.14299v1#S3.SS5)由此区分“继续修哪个版本”与“最终采哪份结果”，选中的q-insight还会进入后继提问的history。旧版本只是可回看的候选，不是已核真值或可自动恢复的外部状态；judge仍会选错，运行成功、图可读与原需求、数值计算和事实解释必须分别验收。

采用时应共同保存原q与改写q*、数据/goal revision、每版code、所依据的执行产物、解释和judge输入，避免同一版本号却读另一问题或数据；原Eq13仍写q，不能补成作者已实现了唯一q-q*映射。主表是G-Eval代理且没有单独隔离全版本回选对末版的收益，不由多模块消融或99.50%运行成功批准分析正确、最优回选和净节费。相同底座/温度/QA轮数也不等全部检索、候选和复核预算；所有问题改写/roles、外部检索、三代码路线/弃选、每版执行/图与代码审阅、解释/驻留、末judge与摘要及独立原需求/计算/事实回归均付费。版本身份、反馈资格或净质量费用失配时，保原数据与原需求、已核版本/朴素单路、确定性测试和人工分析，必要时Unknown/停止，不让更流畅的insight或judge回选取得事实和任务完成权。<!-- source-family:SF-2025-ARXIV-2511-14299 -->

视觉反馈循环还应区分下一步改的是条件还是产物：面对同一当前图，可以补充或重写prompt、保prompt只修图像细节，也可以重新生成多份候选再选择。控制器须共同读取原请求、原图与当前prompt/图及已有行动，不能把自己改过的描述静默当成用户新目标；一次step也不代表一次生成，best-of-N会在一个行动里展开多份图像和评价。

[ImAgent的受限分支](https://arxiv.org/html/2511.11483v1#S3)让同一unified模型承担这些角色，但角色切换不是独立视觉证据，STOP只结束循环，不证明请求、非目标保真或事实已验收。同上限的random-action对照没有配平实际图像/调用费用，部分任务还会反退；未披action细节和停止规则时不补完整recipe。应保存原条件、每次条件/图像写集、全部候选与停止原因，独立核目标遵循与保留内容；全部controller/自评、生成/编辑、筛选和回归均付费。诊断或净预算不可靠时，保原候选、显式固定编辑/有限采样与人工或可信视觉核验，不由training-free、更高自评分或统一模型批准单调改进、安全停止和免费扩算。<!-- source-family:SF-2025-ARXIV-2511-11483 -->

外环修订也可只改变交给固定Editor的指令，而让每轮Editor都从原图重生成；Thinker读取上一结果用于判断下一次怎样重写，不表示上一图就是下一轮编辑底图。[EditThinker](https://arxiv.org/html/2512.05965v1#S3)再以筛过的teacher轨迹SFT/GRPO训练外环，同模型critic/refiner不成为独立视觉真值。过滤为后步不差并截最高的轨迹，不能当自然运行每轮单调；多个editor/切片仍反退，expert oracle亦不是数学上界。原式混用当前图预测分与新图评价时点处不采精确critic配方。应保存原请求/原图、每轮结果/改写、editor与反馈版本及停止身份，计全部teacher、Thinker、图生成与judge费；支持、保真或净收益失配时保原图单次编辑、有限候选/可信视觉核验，不由更长CoT或高筛后分批准唯一reasoning因果、安全停止和无损质量。
<!-- source-family:SF-2025-ARXIV-2512-05965 -->

反思还可以先比较多份完整回答，再合成一个新候选，而不只从原池选最高分：将已评分的top-k回答作为共同文字输入，由一个角色指出相对优缺点，另一个角色读取原问题、候选和比较结果生成新答，再用反馈提出更多修订并放回候选缓存。[一条受限文本分支](https://arxiv.org/html/2511.06682v1#S3)把比较、合成和候选更新分开，但这些角色不是数值attention的query/key/value算子，文字批评也不继承参数梯度或softmax凸组合的保证。保留旧候选只在同一固定评分器下使缓存最高分不降，不证明新答更真、更安全或真实效用单调；选择和末测共用RM还会产生适应同一代理的循环。缓存应绑定问题、候选谱系、各角色可见内容、模型/prompt与评分器版本，回答更新与prompt更新的对象及时钟不能混写。全部初始/新候选、比较/合成、critic与RM重评、历史驻留及独立事实/人偏好回归都付费；单query估算FLOPs不能与一次参数训练相除后声称生命周期免费。代理、支持或净收益不足时，保原候选、固定预算单答/普通refine和独立verifier，不由更高缓存分或attention名称批准通用自改进。<!-- source-family:SF-2025-ARXIV-2511-06682 -->

比较多条搜索候选时，还可先固定同一份可检验要求，再分别记录每条候选在哪些要求上得到支持、遇到矛盾或尚未找到证据，最后用显式规则聚合，而不是为每条答案重新发明总分。[FineVerify的有限对照](https://arxiv.org/html/2606.00660v1#S2)中，把未找到证据算成已支持会损害选择；但共同清单仍可能漏要求，所有检查高分也不是独立真值。相同候选数没有对齐逐check检索与judge费用，部分模型的平均收益近持平，cache和早停也须绑定候选/清单/来源版本。分解、全部验证与失败重查都计费；要求不完备、证据冲突或净收益不足时，保留原候选、固定预算搜索与外部verifier，不由最高聚合分批准最终事实。<!-- source-family:SF-2026-ARXIV-2606-00660 -->

比较自主反思与guided修复时，还须固定反馈究竟增加了什么信息，而不只固定模型和轮数。若先由题目与参考答案生成清单、筛掉参考答案不能通过的项，再把上一轮未过项改写给修订者，反馈可能已经提供中间结论或解题方法；[RefineBench的受限对照](https://arxiv.org/html/2511.22173v1)因而区分错误发现与反馈应用，不能把guided的高通过率归成无答案的自主发现能力。共同清单及referencepass过滤也不证明要求完备，少量item级人工一致不能认证全部多轮整答真值；所有item为Yes的Pass、item平均Acc与真实任务正确须分开。应保清单来源、过滤、每轮可见反馈/ratio、TERMINATE与原回答，再用未泄露要求和独立验收比较；给完整criteria同样改变权限。清单制备、全部target/judge/反馈与失败轮均计费，单次evaluator报价不等完整修复费。反馈支持、覆盖或净收益不足时，保原候选、可信局部测试与有限selfcheck/人工核验，不由更多No项、五轮收敛或judge接受批准事实和安全。

<!-- source-family:SF-2025-ARXIV-2511-22173 -->

### 用原始依据重查，而不是只评价表达

候选比较解决“选哪份”，证据重查解决“这份说法是否有支持”。两者可以组合，但不能把排名最高的答案当成事实判据。

针对有文档依据的回答，可以把“读原答案后评论”改成盲再回答：一个提问器先将候选回答分成原子问题及其原断言，再让 checker 只消费问题和原始文档，不看候选回答与预期断言，最后由比较器核对两份答案。这样限制了直接确认原答案的可见性，却没有制造模型、数据或问题选择的独立性；提问本身可能漏掉、改写或暗示关键事实，文档也可能错误。必须保存原回答、完整 claim–question 对应、再回答与未被检验的部分，不由多数投票或全体一致认证事实真值。<!-- source-family:SF-2026-ARXIV-2603-24579 -->

检查人口还会被优化目标反过来改变。[受限共享 policy 实验](https://arxiv.org/html/2603.24579v1)在全部被提问 claims 一致才不给惩罚时，实际观察到提问数下降；增加最低问题数只能约束数量，不能证明完整覆盖原检验义务。这条反馈可在推理时消费，也可另进入第31～34章的参数优化，但二者的状态与预算不能混同。提问、多个 checker rollout、匹配、训练与独立评价都付费；缺原始依据、问题覆盖不可靠或同源反馈冲突时，应保留原结果、回读原文并升级确定性 verifier 或人工，而不是以较少被审事实换一个更高的一致分数。

反思也可以只在自评低于阈值时触发，而不是每次都重写：先把原则放入生成条件，再让同一模型逐项打分，任一项未达门限才合并批评并修订。它仍增加逐项 self-evaluation 调用和 token，相对不反思的 base 并不免费；这节省部分无条件修订，却把漏检变成新的停止失效路径；评分者与被评分 policy 相关，微调后仅在回答中提及原则就可能骗过自评门，让本应修订的回答直接停止。原回答、自评分、是否触发及修订后的独立判据应分开保存；一次 revision 还可能引入新违反。[受限 constitution 实验](https://arxiv.org/html/2601.18730v1)的较少 token 同时伴随比对照更高的 violation，不能签发同安全效果下的降本或部署安全证书。无可靠独立反馈时，保留完整规则检查、无自评门的受限修订或升级人工，而不让高 self-score 认证合规。<!-- source-family:SF-2026-ARXIV-2601-18730 -->

触发反思的分数也可直接来自当前action分布，而不另问一次自评分：对候选集`C`的均匀分布计算`KL(policy||Uniform(C)) = log|C| − H(policy)`，再以随该分数下降的概率触发有限反思（作者用exp(−κConf)）。[受限StepGuard分支](https://arxiv.org/html/2606.17871v1#S3)在固定候选数下只是entropy排序，候选数变化还会混入动作集合大小，不是已校准的逐步正确率。集中地选错也可不触发，触发后的反思还可改坏动作，应分别保存候选身份、分数、是否反思与真实执行/终答结果，另以相同预算校准漏检和净收益。训练navigation的expert/目标图进展与QA的F1/格式属于不同监督权限，交替训练不让部署获得oracle。全部训练、sensor/反思、导航与最终验证均付费；相对random/always-reflect更快不授比无反思或全管线普遍净速，局部always-on质量更高的反侧须保。集合、触发映射/敏感系数或真实效用失配时，保固定有限反思、可信环境反馈与原policy，不由低熵、KL或“calibration”命名批准内在自知和正确行动。<!-- source-family:SF-2026-ARXIV-2606-17871 -->

选择何时追加检查之前，还须先比较把预算直接放进首次解答的分支，并分开正常完成、因长度停止和需要另一步提取终答的人口。较大的configured cap不必消耗更多实际token：它也可能避免截断后的finalizer，所以不能只把短初答后的节省归给选择门。[受限继续/验证对照](https://arxiv.org/html/2606.19808v1#S6)中，更充足initial预算可在相近质量下优于选择性恢复的实际token前沿，其他任务上的always-verify又会反退；同一solver自产检查不是独立oracle，较高gate AUROC也不等更大干预净值。应把原答案、停止原因、追加continue/verify、finalizer与最终翻好/翻坏同时保存，先冻结initial/动作预算与接受规则，再验门的边际收益。Reported solver tokens若排除了local gate，仍须补gate驻留、批处理与等待、全部采样/训练/评分费用，不能由少solver调用签净时延或价格。首次预算、状态或门收益失配时，保更充分的初答、原已完成候选、便宜固定检查与有限追加，不让选择性反思把可避免的截断成本隐藏在baseline中。<!-- source-family:SF-2026-ARXIV-2606-19808 -->

约束的暴露时点也可以成为反思接口，而不只在完整答案后追加同一份批评：固定模型参数，在即将结束thinking时延后最终提交，先按行为要求展开，再加入外部给定的安全spec继续审视，最后共同复查两类要求后生成回答。[一条受限三阶段分支](https://arxiv.org/html/2509.14760v1#S3)改变的是模型在各阶段可见的局部spec与continuation，不授权它撤除高优先级策略、自己发明规则或代替独立guard。应保留阶段顺序、spec版本、结束marker、上下文和全部生成预算；marker不出现、预算耗尽或自审失败时不能假装已通过，具体退出仍须由外部控制明确。局部同模型对照支持这种输入控制，但共同复查未使每个行为指标最优，安全加权SAR也不等零风险或任务正确；同源judge与NA适用性会改变评分分母。阶段prefill、全部思考/回答、自评与独立回归均付费，较少completiontokens不等完整延迟或净费用下降。约束冲突、反馈或质量不稳时，保留起始显式全部spec、有限重试与外部verifier，不让一次更高自审分取得事实或最终合规验收权。

<!-- source-family:SF-2025-ARXIV-2509-14760 -->

### 隔离评审上下文，也保留最终验收

隔离上下文可以减少对原答案的锚定，却不会消除同模型或同数据的盲点。还要明确评审何时触发、能改什么，以及改后由谁验收。

即使已有 render observation，revision 信号仍可能被生成 trajectory 内的自我解释束缚。一个分支让 critic 在独立 context 中读取结果与约束、提出修改，再检查重生成是否遵循反馈，只有通过一致性与质量筛选的轨迹才用于蒸馏。[DeepPresenter 的受限对照](https://arxiv.org/html/2602.22839v1)在同一任务集合各采300条训练轨迹，不是冻结完全相同的300条轨迹；teacher 与 critic 同为 Gemini3Pro，独立的是 context 而非模型或训练来源。缺陷统计另在相同300条轨迹上比较，发现更多缺陷不等 true defect recall；GLM 过滤、GPT5内容/style judge 与多样性指标也不授 truth。<!-- source-family:SF-2026-ARXIV-2602-22839 -->

因此 critic 只拥有 revision proposal，最终 rule/render 或 human verifier 保留独立验收职责。1,024采样筛到802条 SFT、128 held-out 的作者协议不代表部署故障率；作者仅披露 approximately80 GPU hours on8 A800 GPUs，不能换算成80墙钟小时或640 GPU hours，也未给全成本/净 SLO。错误反馈可能改坏结果，同源盲点仍存在；缺可靠约束或 revision 遵循验证时，保留原 render、普通 retry 与独立复核，不把蒸馏成功率当永久自我改进保证。

若自然生成轨迹中缺陷稀少、位置又不确定，还可从结构化结果主动制造并记录局部corruption，用它训练critic定位差额，再把恢复结构作为planner的反馈；这与让同一个模型给自己的任意结果打分不同。[受限结构去噪分支](https://arxiv.org/html/2607.00407v1#S3)把元素层操作接到实际renderer与后续修订，但真实验证仍混合程序输出、teacher/critic和视觉judge，已知corruption不等完整偏好真值，也不代表所有缺陷都由该生成器覆盖。把随机reward替成给定同一条件的真实conditional mean，才可用条件方差分解讨论降噪；有限训练critic不自动等于这个mean，严格改进还需要非零score方向，先验有界的gradient gap也不证明实际趋零。应保存corruption身份、critic读取条件、执行结果、修订及独立接受规则，计入造数、teacher、critic/planner训练、render与全部重试费用。只有少量deck及固定executor的结果时，保留原render、普通重试与可信规则/人工验收，不由结构标签或双Agent配置批准无偏审美、任意执行器迁移和最终正确性。<!-- source-family:SF-2026-ARXIV-2607-00407 -->

评审接口还应声明在何时被调用、能看哪些执行证据，以及修订后是否再次验收。一次stop hook可能只阻止这次停止，下一次stop直接放行；fresh只读critic能查看workspace，也可能在提出反对后只让actor再交付一次而不复审。[受限四层对照](https://arxiv.org/html/2610.34577v1)因此不是终态正确性保证。给critic完整trajectory比仅给目标与changes付出更多调用费，也没有在每个条件下更好，历史细节不能替当前结果验证。应把触发、读取、反对、修订与最终accept分别记账，并保原正确候选；有限任务筛选、同一critic服务多个actor及少量重复不授普遍收益。全部评审与改写计费，证据或预算不足时保留便宜的固定检查与独立终局verifier，不把已过一次hook当最终质量证书。<!-- source-family:SF-2026-ARXIV-2610-34577 -->

遵循反馈也未必意味着修到了被检测的缺陷：同一个rank错误，可能来自feature句序，也可能来自已经排好序的句子里错误的“最重要”形容词；若critic只允许重排而禁止改词，生成器可以严格遵循操作限制却永远无法消除原问题。[受限叙述修复反例](https://arxiv.org/html/2603.20003v1)实际出现这种检测语义与编辑范围失配，也出现文本抽取器把有歧义但可忠实的词判错。由此推导的接口是把原证据span、错误解释、允许修改的维度与独立重验对象一同交给revision，不让短标签自动授权唯一修法；该接口是设计要求，不是原框架已提供的保证。额外extractor、critic、反复评价和人工锚点增加费用，部分对照还改变停止规则；缺可行动反馈、原文语义不确定或旧义务回归时，应保原版本、局部开放其他修法或升级人工，而非只增加相同受限重试。<!-- source-family:SF-2026-ARXIV-2603-20003 -->

性能修复的反馈还可来自同一程序在成熟后端的eager与compiled执行差异：先识别哪些计算被消除、融合或重排，再确认目标后端仍有对应低效，提出本地算子、布局或局部编译改写；最后重新profile目标端剩余瓶颈。它转移的是优化意图，不是把源kernel或速度比例原样搬过去。[TrainBridge的单节点受限比较](https://arxiv.org/html/2610.29171v1)支持源编译证据与目标profiling互补，但质量门仍需原训练step/验证目标，低trainingtime排除了离线调优费用。迁移、编译取证、全部搜索/profile/失败验证都付费；源栈不成熟、语义或目标质量回归时，保留原port、目标侧profile和独立正确性检查，不由一个融合案例批准跨硬件或多节点通用加速。<!-- source-family:SF-2026-ARXIV-2610-29171 -->

已有 observation 也未必自动成为经验：Agent 可能保留历史，却没有把结果绑定到产生它的 preceding action。一个 in-task 校准分支只给现有观察标注 action–outcome 归属，不加入新环境信息；另一个分支把候选 lesson 与未加 lesson 的后续 action 比较，再筛选是否值得持续保留。前者是表示干预，后者是限定 continuation 下的效果 proposal，二者都不把重复减少当任务成功，也不由打乱 history 后的小幅下降推定内部因果机制。

Persistent lesson 可能写入未经支持的归因、减少重复却使整段 rollout 退步，故应保存 lesson 来源、适用 episode 与直接反侧，允许撤销或回退原 history。[Action Calibration 的受限实验](https://arxiv.org/html/2610.02769v1)用跨 actor 的 next-action judge 选择 lesson，非真实 task-success 标签；额外 reference segment 未在当前恢复状态中执行，不能冒充真实 continuation history，联合调用又改变轨迹 teacher 来源。额外 review 调用、persistent context 和错误更新都应计价，端到端 SLO 未披露；缺可靠 outcome 或效果验证时，保留原观察、局部诊断与真实执行验收，不把 learned calibrator 当成功 authority。<!-- source-family:SF-2026-ARXIV-2610-02769 -->

对已经交付的报告，revision 还多一项不能由“满足新反馈”替代的义务：原来覆盖的内容与引用是否仍然成立。可以把当前目标的 incorporation 与原已满足项的 break 分开测量，逐轮保留上一版的检查项与引用对应关系；format 修改也应接受同样的保留检查。这里 checklist/judge coverage 只是限定评价协议下的覆盖判断，不拥有事实 truth。新目标已经满足，不认证旧目标、citation faithfulness 或 claim groundedness 自动保持。<!-- source-family:SF-2026-ARXIV-2601-13217 -->

[多轮报告修订的受限反侧](https://arxiv.org/html/2601.13217v1)在五种 Deep Research Agents、模拟专家反馈与选定题目中发现：当前反馈的满足可以与旧内容、以前修复目标及引用质量退化同时发生。先把反馈转成编辑计划，或另设 ReAct reviser，仍留下超过10%的平均 break 和引用退化；它们还改变模型、搜索及调用预算，不能据此归因于单一 scaffold。由此推导的设计要求是让 revision proposal 与版本保留验收分权，把必要旧义务的丢失标成未决并保留原版本；它不是作者框架已提供的零破坏保证。额外检查与检索增加费用，缺可靠旧项评价或事实证据时，应采用局部编辑、独立复核或回退旧稿，而非依靠更多轮自检认证报告正确。

Deterministic verifier 的高独立性只覆盖它实际收到的对象。把自然语言推理逐步翻译成逻辑断言时，solver 可以检查给定前提是否蕴含结论，却不能顺带证明翻译忠实、补入的常识为真，或这些前提确实来自原任务而非待证明答案。应保留原文、所选历史前提、额外假设与形式化版本，把 translation/fidelity 审核和 solver result 分账；auto-formalizer 或同模型 judge 仍是可错的提案者，机械有效不等整条自然语言推理可信。

确定性反馈也可以从有限测试推进到有界程序证明：已有 fuzz entrypoint 先规定调用接口，编译后的二进制由形式化 ISA／系统调用语义定义行为，模型提出证明，独立 checker 检查命题。[Anthropic 的受限验证工程](https://www.anthropic.com/research/formal-verification)把 sanitizer 检查拆成三项义务：插桩二进制不崩溃、插桩与未插桩程序的可观察 trace 和最终状态等价、未插桩程序本身不崩溃。仅 trace 等价不能补出最后一项，静默死循环与崩溃可能留下相同有限 trace；模型修复程序后还要对新对象重新证明，并单独保留原功能义务，不能把“修到可证明”当作原业务行为未变。

这一证明仍受精确程序、specification、语义模型与 checker 的可信边界约束。该工程限定静态单线程、musl、RISC-V/Linux 语义、固定内存预算与小于64 MiB的输入，不直接授予其他架构、部署环境、所有调用入口或所有内存错误同等保证；生成证明和长时间CPU检查也不等低成本反馈。条件无法忠实形式化、checker不可用或旧功能义务不明时，有限测试、sanitizer、人工审查仍需共存，而不是由一张proof替代整条验收链。<!-- source-family:SF-2026-ANTHROPIC-FORMAL-VERIFICATION -->

也可以在生成开始前固定必须证明的行为，而把实现和辅助证书留给模型探索：确定性前端由已声明语义与输入域产生目标，模型选择物理表示、代码与中间不变量，再由独立checker把reader合同、循环合同和语义桥接回同一目标。[受限数据库生成分支](https://arxiv.org/html/2611.02779v1)还要求storage builder建立表示关系、同一物理状态不能代表两份不同逻辑数据，避免自由表示悄悄丢数据；最终隔离环境固定spec与entry、禁跳过证明，并把通过的源码直接验证编译，防止证明未用函数或执行另一产物。未验证的性能探索仍只是候选，最快也不能跳过最终检查。其保证始终相对受信语义、翻译、输入域和工具链；有限SQL片段、容量结果与资源假设不能抹去，数据布局/证明可变也不使自然语言需求自动完整。规范审核、搜索、storage制备、证明与编译全计费；域、TCB或预算不合时，保留参考实现、较简单布局、独立差分测试与人工核验，不由verify通过或无运行时proof代码批准任意程序/生产安全。<!-- source-family:SF-2026-ARXIV-2611-02779 -->

证明反馈还可以先作用于一对受约束的抽象查询，再复用为许多具体测试，而不每次让模型直接宣布两个复杂程序等价：模型提出带虚拟表/列placeholder的SQL骨架及条件，solver只在该抽象语义域证明等价，随后按相同placeholder作一致替换。[Argus的受限分支](https://arxiv.org/html/2510.06663v1#S4)要求实例化额外保持确定性、null/empty等义务，只有type/schema相同并不充分；运行若干替换样本也不变成全语义证明。真实DBMS上的结果差异还依赖数据、SQL语义与prover版本，prover自身的bug可以制造假阳性，不能由“已证明”签零误报。应分别保存骨架/证明条件、替换映射、实际执行对象和反例；修改骨架、实例化规则或verifier后，重验相关义务，不把原证书继承给新对象。生成、所有拒绝/过滤、证明、snippet制备、真实运行与独立复核都计费，有限bug数和代码覆盖不证通用收益，prover拒绝也不证不等价。证明域或实例支持不清时，保人工oracle、成熟grammar测试与隔离反例调查，不让LLM或有缺陷的solver自行提交真实bug结论。<!-- source-family:SF-2025-ARXIV-2510-06663 -->

评价器也可以只学习论据的局部强度，而让最终判词由显式规则计算：模型提出支持/反对论据，为各论据给base score，再由固定argumentation semantics汇总为claim strength及三值结论。离线训练可把claim标签的误差经可微汇总器传回score模型，也可用最终语义分数训练论据生成器；运行时必须绑定论据图、scorer、semantics及threshold，才能重算判词，而不另写一份与判词脱节的解释。[ITA的受限一层图对照](https://arxiv.org/html/2605.20098v1)支持这个训练到读出的接口，但程序上的faithfulness不认证论据真实、图完整或概率校准，claim-only模型尚无外部检索依据。更新generator还会改变scorer的输入分布，分开优化的收益不能直接相加，局部排名更一致也不保证最终判定更准。论据/合成标签、参数训练、全部打分与独立事实验收均付费；来源、图或校准不足时，保留Unknown、可信外部证据及原直接判定/人工复核，不把确定汇总当作事实proof。<!-- source-family:SF-2026-ARXIV-2605-20098 -->

除了把步骤翻译给 solver，还可以在有原始文档的任务上学习逐步反馈接口：读取 question、passages 和当前推理 prefix，提出原子错误类型、定位诊断与可行动 guidance，再由 generator 有界重生该步骤。训练时的类型标注与运行时的 learned feedback 是不同 authority；标签来自知识图谱或 teacher，不表示运行时仍有形式化 oracle，也不授整段推理严格 grounded。每次修订应保留旧 prefix、所依据的 span、诊断及重生结果，把是否遵循反馈和答案验收分开。<!-- source-family:SF-2026-ARXIV-2604-01993 -->

[SAFE 的受限文档问答对照](https://arxiv.org/html/2604.01993v1)使用给定 gold passages、同源 teacher 标注/答案 judge；人工仅检查被标错误，不能推出全错误 recall。更多 retry 可退步，generator 也可忽略正确诊断，故不以 feedback 类型或较少模型调用认证成功。训练数据生产、独立反馈模型、重复生成和验收都计费；prefill token 的可缓存比例不等总成本或墙钟节省。文档支持不足、诊断冲突或重试耗尽时，应保留未决步骤、回读原文或升级确定性 verifier/人工，不让 learned feedback 取得最终 truth 与提交权。

诊断文本更像标准解释，不代表它更能让修正器解决问题。可以固定原错例、修正器与重试预算，只换所交付的诊断；有配对结果时，分别记录错变对、对变错和无变化，区别于评审偏好。[HSG 的局部对照](https://arxiv.org/html/2508.03396v1)提供同错例与修正器下的聚合结果，未实施这里要求的全部逐例和预算对照；自采错例也不代表自然流量。诊断、重试和独立终验都有成本，缺少对照时保留原验证器，不由较优解释授予结果提交权。<!-- source-family:SF-2025-ARXIV-2508-03396 -->

视觉推理的局部修复还须先决定原图中的哪一项感知断言值得重看，而不把每个推理步都无差别重写。可以由图像描述与当前trace提出第一处不忠实的感知步骤，让原VLM重新描述对应图像，再以保留前缀和重描述结果续写后缀，重复有限次。[受限视觉忠实性分支](https://arxiv.org/html/2512.12218v1#S4)把何时触发、改写感知和后续推理分开；detector给的“第一处”不证明此前每步真实，也不证明错误的因果起点，描述模型、judge与generator仍会共错。重生后缀可以修传播，也可能丢掉后来正确的推理；同一detector停止告警不拥有最终答案或完整视觉保真权。应保存原图、描述/标注来源、每次错误位置、保留前缀与全部新后缀，分别验感知变化、终答和原正确内容。较低不忠实步骤比例可与较低accuracy并存，不能只按一个视觉proxy选sensor；每错误的retry cap也不限制整题全部重试。描述/检测器制备和训练、全部重描述/后缀重生、judge与独立原图/答案回归均付费；图像支持、触发或净收益失配时，保原trace、可信局部观察/较少修订与人工核验，不由更少幻觉标签、training-free或流畅新理由批准视觉因果、无害修复和净低时延。<!-- source-family:SF-2025-ARXIV-2512-12218 -->

当模型生成并修复自己的测试时，还必须保留**原检验义务**：目标路径、输入条件、独立预期与 helper 版本属于测试提案的身份，compiler 或 sanitizer 通过只说明当前程序/测试可编译或未触发相应运行错误。若 repair 把输入退化到 early return，或修改 assertion 来适配该输入，通过率可能提高而原算法不再被检验；[受限 C 单元测试实验](https://arxiv.org/html/2602.16671v1)实际观察到这条反侧。因此改变 oracle 或目标输入不能默默继承原测试的通过标签，应另核目标路径覆盖与语义断言；这是独立检查的工程要求，不是原框架已实现的正确性保证。逐路径生成、helper 校验、sandbox 与多轮 repair 增加成本，也不能消除不可达路径和不完整 oracle；无法独立确认检验目标时，保留未决结果并回到固定人工测试或人工复核。<!-- source-family:SF-2026-ARXIV-2602-16671 -->

测试生成的反馈循环还可先把“要检验什么”和“怎样在项目中实现”分开：设计者只读focal method及启发规则，输出带场景、输入和预期的JSON分组；项目感知消费者再读取AST/调用链、字段/依赖与既有framework，把各组变成测试方法、合并到setup，并依据编译、运行或失败assertion反馈有界修复。[一条受限两阶段分支](https://arxiv.org/html/2511.14224v1#S2)让设计artifact和最终code可分别追溯，但原case并未因此得到独立正确性验收。静态public调用链不证明private目标真实可达，注释/相似method也不认证输入与预期；setup追加或同名保较长body只是集成启发式，不是语义保持与幂等证明。

因此应把case意图、项目revision/索引/框架、原始与修后assertions及实际执行反馈分开保存，修复可编译/可运行不能静默把当前实现输出升为oracle。原报告主文与表的执行率/覆盖数值不齐，有限消融差额亦有表文冲突，不沿全部指标更好；Java复杂方法的小人口、不同生成/修复预算与未计齐离线解析/失败费用，不支持全语言可靠测试或通用净加速。全部项目解析/上下文与静态切片、设计/转换/修复调用、AST合并、编译执行失败和独立需求/断言回归都计费。场景、预期或集成依据不足时，保可信规范/固定测试、较简单生成与人工断言审查；通过率和coverage只描述受测行为，不能由两阶段JSON或更多修复批准需求正确、bug检出和代码安全。<!-- source-family:SF-2025-ARXIV-2511-14224 -->

测试搜索还须把持久edgecase库与最终交付文件分开：保存输入、覆盖/变异反馈和历史reward供下一轮提案，并不等于另一次LLM据此生成的testfile仍保持同样覆盖与断言。[Stateful Tests的受限分支](https://arxiv.org/html/2510.07147v1#S3)中，最终branch coverage可弱于普通few-shot，故须对真正交付的文件重新执行与核原检验义务；累计reward越门或低奖励plateau只决定停止，不证明当前文件达标。杀灭所造mutants不等发现真实bug，Docker/MCP也不授host隔离安全。约六成无额外LLM只限edgecase冷启动，不能抹掉末次生成；按参数/token估的TFLOPs亦不替启动、依赖和真实执行时延。应保archive版本、选择/停止统计、生成转换及最终文件身份，全部搜索、code执行、末次LLM与独立oracle回归都付费；支持人口、依赖或转换失配时，保可信固定测试、原edgecases与未决标签，允许人工或停止，不由状态持久、低估算算力与较高搜索分批准完整覆盖、正确性和执行安全。<!-- source-family:SF-2025-ARXIV-2510-07147 -->

搜索的停止策略还可能改变“verified”的含义。低分步骤可以触发定点重生、回退或保留已核前缀；若有限重试耗尽后为了进展选最高分候选强制前进，或返回未完成路径，应明确交付 unresolved 结果，不能继承逐步通过的标签。[LogicTrack 的受限实验](https://arxiv.org/html/2609.21492v1)同时出现最终正确率与核验率不同方向的变化；形式化、judge 和搜索调用增加成本，离线蒸馏 backtracking 轨迹也不把 solver 证明迁移到无 solver 模型。高风险路径不能强制前进时应停止或升级，普通可容错任务仍可使用有明确未决标记的尽力搜索。<!-- source-family:SF-2026-ARXIV-2609-21492 -->

局部重试还要把“耗尽前能否找到通过者”和“通过者有多可靠”分开：当同一状态下 proposal 分布与 check 固定、拒绝后不改变采样法时，增加次数可以减少全拒停止，却不会自动降低 first-accepted candidate 中的错误比例。[有限重试分析](https://arxiv.org/html/2610.27662v1)依赖条件独立、正确 prefix 上的 check 界及全拒即停止；feedback 改写采样分布、强制前进或后续 repair 属于另一流程。长链复用仍需独立校准 accepted-state precision，并核验传给下游的整个 state，而非只核一个答案后默认整段 trace 可信。核验越严格也可能越难被接受，故 generation、checking 与 state 处理应在相同全任务成功率下计完整成本；仅第二子题的任一正确 coverage 不能签联合完成或净省算力。precision 或预算不足时，保留已核 prefix、标未决并停止或升级，而非增加同样重试给已接受状态补信任。<!-- source-family:SF-2026-ARXIV-2610-27662 -->

但反馈带来一次成功，也不代表原诊断已经正确。需要归因时，Reflection 只提出修复假设；保留原执行 prefix、检验修复是否遵循该假设及限定 outcome flip 的证据强度，由 [Trace 的受控重放](../part-06-ai-infrastructure/69-trace.md#从-linear-trace-到-root-cause-graph)接手。这样把“修好任务”和“解释原失败”分开，避免成功重试反过来授权错误归因。

诊断一条推理理由的作用时，还要区分“原句被替换”与“相同含义已不再参与后续文字”：固定上游prefix，从该位置重采样，用声明的语义sensor筛出不同表述，再追踪后文是否补回目标内容，必要时重复局部重采样并记录次数。[Thought Branches的受限离线分支](https://arxiv.org/html/2510.27484v1#S2)把补回的resilience与成功排除后的outcome分布差分开；有限上限耗尽是删去未完成的censor，不能计作内容已消失。句切分、embedding/相似阈值、候选筛选与每次续写预算定义这份观察，未出现同义句不等内部representation已被删除；同prefix模型采样有支持，按目标含义筛选后却不再是自然无条件轨迹，成功删去人口的KL也不是无混杂的do效应。应分别保存原/替代句、每轮续写、补回位置、停止与censor、原始及筛后任务人口，并独立检查最终结果；低局部效应不排除更早或分布式因素，提示信息移植的累计曲线也不自动识别完整中介。有限情景中重采样较强，不代表手写干预在数学等域都较弱，更不能推真实模型动机不存在或已安全。全部base/逐句多次生成、反复删除、语义与outcome judge和独立回归都付费，更适离线诊断而非免费在线防护；语义sensor、支持或净效用不足时，保原trace、较窄受控重放/人工假设和独立verifier，不由一次outcome flip、较高KL或更自然的替代句批准唯一因果归因与自动修复。
<!-- source-family:SF-2025-ARXIV-2510-27484 -->

还可以把修复提案细分到发生的时点：同一种行为放在 feedback 或 refinement 阶段，不必产生相同作用。先从轨迹提出候选行为，再分别强调单项与联合项，保留不加提示的对照，才能检查两条建议是互补还是相互干扰。由 judge 标签和结构学习得到的行为 graph 只负责提出这个实验设计；随机划分观测样本后未拒绝均值/方差不变，不等于已获得真实环境干预、排除潜在混杂或识别因果父节点。<!-- source-family:SF-2026-ARXIV-2602-06373 -->

这种分解增加轨迹采样、行为标注与提示对照成本，而且提示可能同时改变多个行为，必须另验是否真遵循了目标指令。[受限时点对照](https://arxiv.org/html/2602.06373v1)在四个模型上的单项与联合效果不同，联合强调两种行为的平均结果反而不及无提示；总体显著性检验也不能证明所有成对差异或唯一作用机制。对当前模型/任务没有可重复收益、行为遵循无法确认时，保留单项受控修复、普通 retry 或独立 verifier，不把观测 hierarchy 提升为普遍自我改进规则。

独立反馈的价值还取决于提出什么问题。若模型只测试当前假设已经预测为真的例子，环境不断返回“成立”仍不足以排除其他规则；多生成正确答案，也不代表更善于发现自己的假设错误。一个条件分支把反思对象移到下一次查询：显式保留当前假设及其补集，或改变例子的一个关键属性，优先选择可能否定当前解释的测试，再用真实环境反馈更新假设。模型拥有查询提议，环境拥有观察结果；“看起来相反”的测试不一定真的能区分假设，反例数量也不是最终成功率。

这条路径增加交互、推理和测试预算；没有可验证反馈、查询会产生不可恢复副作用，或反例主要偏离任务时，应使用静态测试、受限 sandbox 或人工确认。离线训练可以模仿 teacher 的测试查询，甚至保留最终未解出的 episode，而不只蒸馏成功答案；这会继承查询与 judge 偏差，不能自动形成通用证伪能力。`arXiv:2604.02485v1` 的规则发现与有限迁移对照中，任务成功、与当前假设不兼容/兼容的查询比 `I:C` 和 thinking mode 的变化并不总一致；`I:C` 不表示已经成功证伪的比例，部分小模型迁移也未显著。不能把这一查询策略写成正确性保证。<!-- source-family:SF-2026-ARXIV-2604-02485 -->

目标规则本来已知且可编成DFA时，反例可以由candidate与target的对称差产生，而不是让模型猜哪条测试最能区分假设。把相同automaton转移上的字符合成class，再将有限接受路径组织为symbolic counterexample clusters，可一次表达一组需共同满足的positive/negative约束；cluster的全称语义不同于多给几条随机样本，也不等已枚举无限语言差集。

[有限regex归纳对照](https://arxiv.org/html/2606.11521v1)仍把compile、已见例满足与外部language equivalence分开，repair的代理最高分或重试耗尽不授等价。cluster/path展开、字符串长度及retry预算有限，简单Single分支还可更token高效，反思/regularization也非全部必要；不把局部算法记号补成普遍可执行或完备recipe。候选生成、DFA/反例构造、全部修复和独立判等都付费；目标语法、oracle或预算不支持时保原witness、可信固定测试和Unknown，不让reflection自行认证正确性或真实程序安全。

<!-- source-family:SF-2026-ARXIV-2606-11521 -->

错误簇还可用于提出要加入prompt的规则，但“最大的失败簇”只决定先看哪类错误，不决定规则已经正确或适合全任务。可以将当前失败的derivation、AST运算、符号与scale特征聚类，由人从代表例制规则，再比较加规则前后在所选簇及完整任务人口的结果；局部改善而全局退步时，不把它提交为通用提示。[受限Error-Driven分支](https://arxiv.org/html/2512.13323v1#S4)正把错误归组、人工FormulateRule与规则选择分开，自动聚类不等自动识别root cause，输出程序能执行也不认证题意/数学规则。反复用同一题集选簇、制规则和检验得到的是适应后人口，McNemar显著不能代独立未见泛化；EM与value-match方向不同还可能只是scale/格式变化。应共同保存题集/gold资格、失败与簇定义、人工规则、每次prompt谱系、全局接受/拒绝及未采用版本。原文部分round谱系/统计口径未齐时保争议，不自补唯一算法或照搬规则为一般财务真理。所有gold/特征制备、聚类调参、人工、代码执行与全人口/持出回归均付费；全局净值、规则依据或谱系不稳时，保原prompt、已验局部规则与独立测试，不由一个簇显著改善批准持续自改进和安全。<!-- source-family:SF-2025-ARXIV-2512-13323 -->

被反思得到的文字策略还应与消费它的reader分开验收：reader可能在有用处采纳、在故事证据冲突时覆盖同一条错误规则，因此端到端得分提高并不认证该规则可独立导出。[受限策略审计](https://arxiv.org/html/2611.01113v1#S4.SS3)将文字的适用条件与预测分别译为程序，在声明的access语义中寻找反例，再把反例渲染回原reader，另验规则是否真正改变答案；删除或互换条件的对照，则检查条件是否只被当一般提示。有限世界与两份模型翻译仍会共错，未找到反例不是自然语言意图或全域正确证明；准确率门与有限反事实pair也不覆盖未测试的条件。应分别保存策略文本、scope/翻译版本、反例及有无规则的行为，计全部演化、编译和回归费；移交其他reader或人前重新核义务，无法确认时保专家规则、已验行为范围与Unknown，不由当前reader高分授规则真值。
<!-- source-family:SF-2026-ARXIV-2611-01113 -->

现有测试无法区分几份候选程序时，下一次查询还可以直接针对这个等价群：先按实际执行结果向量聚类，再选一群候选及少量 representatives，生成可能使其输出分歧的新输入；将新测试重新运行于全部候选后再聚类，保留候选池到最终选择。[受限主动分裂接口](https://arxiv.org/html/2605.15669v1)把“怎样区分程序”与“谁是正确程序”分开：LLM 产生的 expected label 只参与排序，是有实测错误的代理，同族最终 judge 也不是独立 oracle。没有再分裂或达到测试上限只是停止，不证明程序等价、正确或安全；隐藏 evaluation layouts/标签仍不能作为 agent 的选择输入。有限对照中更多静态 tests 可以退步，三种 cluster score 的局部结果在一个标准差内，不授某个公式唯一因果。生成/修复测试、所有候选重执行、聚类与 judge 和独立隐藏验收均计费；输入义务、预期标签或区分能力不可信时，保留原候选、可信固定测试和人工/独立 oracle，不为较高选择分更改原检验目标或批准真实制造与执行。<!-- source-family:SF-2026-ARXIV-2605-15669 -->

候选程序的主动查询还可拆成两种权限：先按当前输入的真实输出向量分簇，让judge成对选择哪份输出更符合任务，只保获选簇；再在簇内提出区分输入，以实际执行确认两个程序输出不同后继续分裂。后一步只取得差异witness，不拥有哪份输出正确的标签；如果前一步已经丢掉正确程序，更多簇内测试也不能恢复它。有限输入上的同输出，与全输入等价、任务正确和真实执行安全，是不同义务。

[ExPairT的受限代码选择](https://arxiv.org/html/2511.10855v1#Sx5)采用这种先淘汰再区分的循环，未找到有效witness或只剩一个程序便返回，不是独立等价认证。全正确oracle下的终止/正确性与弱judge的概率条件应分开：独立API调用不消除共同错误，局部pair准确率不批准多轮可靠淘汰；候选池至少含正确程序的评价人口也不能改称原生成器全任务pass@1。应保存候选支持/丢弃历史、输入有效性、pair判定、实际witness及停止理由，另用可信隐藏测试或人工oracle验收。全部候选/输入生成、两类查询和重执行均付费，调用均值不等最坏或净成本；标签、witness或支持失配时，保原候选/可信固定测试与Unknown，不让tournament高分或无新分歧自行认证软件正确。<!-- source-family:SF-2025-ARXIV-2511-10855 -->

当代码与自生成unit tests都要演化时，先保存完整code×test执行矩阵；任一池改变后重跑受影响配对，重新判定哪些测试既有支持又能区分候选，再用于修复，而不让旧pass counts继续担任新池的分数。低支持测试可能揭示共同bug，也可能与少量错误代码耦合，因此替换是搜索策略而非判错。最终高分候选还可在无需预期标签的随机有效输入上比较输出；ERR只作缺证，按固定顺序构造pairwise-compatible群，不能把非传递兼容关系说成唯一的程序等价类。

[CoSPlay的有限代码对照](https://arxiv.org/html/2605.23491v1#S2)支持这条双池控制分支，但Round-0独立采样下的pass-count方向不自动延续到互相修复后的相关池；最大consensus的理论还需错误signature分散等假设，共同常量bug可破坏它。GT-free只限选择不读GT，评价仍需隐藏真值；token/call预算也不包含完整执行墙钟。想法生成、全部重执行、测试修复、聚类与独立最终验收均付费；测试语义、独立性或支持失配时，保留可信固定测试、原候选和独立oracle，不由全矩阵通过或最大群批准正确性与真实执行。<!-- source-family:SF-2026-ARXIV-2605-23491 -->

评价器自身也获准演化时，旧utility不再是永久事实。[一个受限分支](https://arxiv.org/pdf/2606.26294v1)把judge/protocol在epoch内冻结，只在边界用固定groundtruth anchors校准候选judge并决定是否替换slot；更换后只失效依赖旧judge的记录，保无关slot与anchor，缓存artifact须按新judge重评，不能把新旧分数归一后混成同一排行榜。这里stateowner保存artifact、evaluator身份和utility依赖，selection只消费仍有效的证据；anchored evaluator结果与epoch-local writer/prover分数须分开比较。Beta posterior/有限anchor校准不证明真实accuracy单调或无限自改可靠，同base共同演化的panel也不授独立scientific merit。全部扩展/anchor/失效重评/持出验收与artifact驻留计费，checkpoint记录界不等token/执行常数；anchor或协议漂移时冻结judge/隔离候选、回固定外部oracle，不由archive高分批准跨epoch进步。
<!-- source-family:SF-2026-ARXIV-2606-26294 -->

代码能运行后，还可以把“本轮继续修复的候选”与“获准成为后续对手和起始种子的程序”分开：局部池保留当前轮的代码、真实对局记录和所用评价，critic只提出诊断与改法；通过对跨轮精英池的晋升评价后才移入后者，并重置本轮局部池。[受限程序演化分支](https://arxiv.org/html/2509.06053v1)采用这种两个生命周期，但文字反思不是policy gradient或真实根因，debug通过也不授策略质量或执行安全。对手集合和抽样权随演化改变，同池ELO或本轮得分不是固定难度下的绝对进步；原文净胜负均分与“六成胜率”口径未闭，不据此补统一晋升配方或单调增强保证。应绑定候选、对手快照、采样和原始胜负记录，另以固定保留切片及未见对手复验；压缩经验也须保来源与反例，指令所称无损不等语义已保。生成/调试、全部对局与重排名、诊断/压缩及独立回归都计费，不逐步调用LLM不等搜索免费。分数定义、对手支持或旧义务不可靠时，保留最近已验程序、未压缩经验与固定独立重赛，允许停止或人工，不无限改到一次幸运过门。

<!-- source-family:SF-2025-ARXIV-2509-06053 -->

跨轮累积的对象也可以是“怎样改程序”的policy，而非只保留最终程序：外层根据训练run证据修订prompt、playbook、代码库与决策cadence；内层把这些只读资产复制到当前workspace，在固定训练任务与更新预算下修改updater和诊断。[RSI-Opt的一般ML分支](https://arxiv.org/html/2610.32026v1)固定底层LLM、meta规则与evaluator，所有有效受评child都可入archive，低分也保留；校验可解析不证明优化质量，短trial遇异常回滚也不认证数值稳定。复用的代码、从完整run事后重放首次修改、只问一次的新决策和持续适配是四种干预，不能混为一个固定recipe。首改已捕获多数seen收益不证明后续无用；未见任务上的后续收益也出现在原baseline，且可读资产迁移仍有任务/model反退，没有同预算独立proposal对照便不能把增益唯一归递归继承。相同任务换seed不是未见任务，搜索分数的z归一也不等显著性；已知暴露lineage被排除后，archive摘要仍可能跨支传播，不能由直接访问审计认证严格无污染。Generated updater在训练进程执行，外层shell隔离不穷尽其访问。全部外层搜索/重评、CPUproxy、库与诊断、实际optimizer工作、LLM暂停训练和新旧任务回归均计费，少tokens或相同decision上限不授摊销净省。资产、任务支持或独立验证不足时，保原固定prompt、已验optimizer与受控短试验，冻结/回滚未经认证的变更，不让archive高分自动取得训练安全和普遍自改进资格。
<!-- source-family:SF-2026-ARXIV-2610-32026 -->

程序搜索也可只开放成熟solver内的少数operator，而不让LLM重写整个算法：由模型生成移除客户和排序的规则，交给固定LNS完成插回与约束消费，再按训练实例上的实际搜索结果选择、重组和微变程序。[VRPAgent的受限分支](https://arxiv.org/html/2510.07073v1#S4)把离线算法发现与在线单CPU search分开，部署可以不再调用LLM，却没有免除此前的搜索费。有限签名不使任意生成代码都终止、保可行或安全；训练fitness、代码长度惩罚与专家可读性也不代独立feasibility和未见分布的objective验收。应绑定LNS/约束、operator、生成器和精英池、训练/选后validation与在线时间预算，gap对某基线更低不是对最优解的证书。只在500客户上发现后迁移大实例的结果不覆盖任意路由，较小实例仍有更强对照；LLM construction只用不到一秒的基线也不是同搜索预算。全部生成/失败编译运行、fitness实例、十次发现/择优、在线迭代和独立真实约束回归均付费。接口、程序或预算不稳时，保手工operator、最近已验版本和独立solver检查，不由更短代码、局部SOTA或CPU部署批准普遍可行与生命周期净省。<!-- source-family:SF-2025-ARXIV-2510-07073 -->

修改程序的proposal还可以先学习一个期望行为步长，而不只按最后fitness选择operator：在固定输入点上运行表达式，把输出向量近邻形成parent–child监督，再以变量维数和目标距离为条件生成候选。[受限多维扩展](https://arxiv.org/html/2511.09416v1)控制的是该取样支持上的经验距离，不是函数全域等价、真实任务改进或安全证书；同一组点看不见的奇点、分布外行为与protected运算语义仍须独立检查。维数条件也不等硬变量约束，syntax的arity检查不能替变量支持验收。小步可减少破坏，也会在rugged目标停滞；archive扩大和训练预算同时变化时，不能把改善全归条件本身。应绑定输入点/分布、运算语义、档案、距离尺度、维数与下游目标，分别验可解析、行为距离和独立fitness。全部离线搜索/化简/近邻、模型训练、每代生成和真实目标评价均计费；支持、步长或净质量失配时，保手工mutation、原solver和持出测试，不由近邻或固定代数下的排名批准函数等价、未见维数保证或全生命周期更省。
<!-- source-family:SF-2025-ARXIV-2511-09416 -->

### 把反馈前移到行动提交之前

事后修复可能已来不及撤销副作用。可以先检查候选动作再执行，但这一前置判断只增加一道提案门，不授予模型执行权限，也不替代执行后的观察。

还有一条发生在**执行前**的反思分支：先判断候选推理—行动对是推进任务、合理探索还是会污染后续状态；只对后者重写成对的理由和动作，再交由真实工具执行。它避免为高熵 tool response 虚构完整环境预测，也比单纯给一句 critique 更直接地改变下一步提案；但专用 judge 只能决定是否建议修订，不能拥有工具权限或最终结果真值。提交的仍是带版本的 action proposal，执行后的 observation 才能确认状态。AEWM 的作者实验覆盖 Search、Terminal、SWE 的受控轨迹及若干 Agent backbone，不能证明此三分类在新环境准确，且增加额外模型调用与错误改写风险；判断器不稳时回退原提案加独立 verifier 或直接停止。<!-- source-family:SF-2026-ARXIV-2609-28416 -->

执行前反馈还可以先学习“本步骤应该满足什么”，而不只训练一个整体好坏判断器：从同一轨迹分叉采样多份候选action，由多judge排序；外置rubric generator产生带权原子条件，再以这些条件诱导的排序与参考排序的一致性训练。部署先注入当前步骤的rubric，再由verifier检查候选action，只在未达门限时带着逐条件反馈重试一次。Rubric、action proposal、条件检查和真实observation由不同接口承载；排序对齐只改善所用评判信号，不赋予judge事实真值、工具权限或安全授权。

[Co-ReAct的有限搜索对照](https://arxiv.org/html/2605.23590v1#S4)中，未经训练的rubric反而退步，说明“多一张检查表”不自动有效；学习到的排序偏差也会被继承。离线分叉/多judge/GRPO和在线rubric、verify与retry都计费，更多tool calls及未匹配的总预算限制净收益归因，prompt-only商业模型分支也不是相同RL训练的迁移证明。质量、反馈独立性或预算不足时，保留原ReAct、有限普通retry或可靠外部verifier；重试上限只限制开销，不能认证检索完整或最终回答正确。<!-- source-family:SF-2026-ARXIV-2605-23590 -->

## 局部修复：从证据差额定位到可恢复步骤

前面回答了反馈是否可信；现在才进入“缺陷确认后，如何缩小重做范围”。局部修复应保留仍有效的结果，只重开被新证据影响的状态；依赖不明时，较大范围重跑仍是合理备选。

### Verification-centric Reflection：先定位 Evidence Gap，再决定重跑什么

Deep Research 的失败可能来自问题构造、证据检索、trajectory synthesis、candidate answer 或 final selection。
只让模型“再想一次”会把这些 failure planes 混在同一段文字里。更可靠的反思对象是 versioned evidence graph：
verifier 输出哪个 claim 缺 source、哪条 path 矛盾、哪个 tool result 不足，再由 workflow 选择局部 repair、
discard-all restart 或停止。

这种结构增加 verifier/tool critical path，也会继承 same-model judge bias；高置信、短链路任务仍可直接 retry。
Marco DeepResearch 的数据构造与 inference loop 提供一个受限实例，但其 call budget、judge 与 mixed baselines
不能外推为通用 deep-research policy。

局部修正还可让两种文字反馈互相提供上下文，而不只在失败后重写一次计划：保留TODO与进展状态，结合前后observation和局部优化进展判断子目标是否完成；将较长程reflection交给下一次textual-gradient生成，把近期gradient历史反供reflection，再由语言模型semantic merge提出后续修订。[一条受限双反馈分支](https://arxiv.org/html/2511.14584v1#S4)中，textual gradient是面向文字/动作选择的批评与修订建议，不是对环境求得的真实数值导数；TODO勾选、轻模型进展判定和两路意见一致也不取得任务完成或因果解释权。应共同保存原任务/观察、TODO状态、两反馈的输入历史和merge输出，两路反馈提出的修订仍须经真实执行结果检查。

这条条件组合不等于已核唯一的调用时钟：首版每step merge、图中三步与每五步/失败反思等描述未齐，不自行选择一条补成精确recipe；后版改为进展阈值/cooldown路由、分时fast/slow及确定优先级，是不同consumer，不能倒填旧接口或用后版实验补证。九环境/少量trial、23/23 alignment与未见loop只是有限观察，不隔离协同因果或证明通用收敛；主两trial与资源段四trial、检索每episode与限制段每step亦不拼成统一净费用。全部战略/验证模型、反思与gradient/merge、候选检索/压缩和永久归档、失败尝试及独立任务回归均付费，衰减与少量活跃条目不证明长期有界memory，压缩也不保全因果链。进展、两路冲突或预算不合时，保原TODO与原始执行证据、单路反馈/普通有限retry，由Workflow限制次数、停止或交人工，不让流畅merge、已压缩经验与自判完成取得提交权限。<!-- source-family:SF-2025-ARXIV-2511-14584 -->

压缩表示还可以直接约束诊断的取证接口，而不只给模型一段摘要：把训练簇的离散 code 映成简短症状和证据 signature，保留指标区间、日志模板与交互模式的指针，再围绕候选节点限定工具可查询的子图。[受限诊断分支](https://arxiv.org/html/2605.15611v1)让模态 agent 只返回带实体和时间的结构证据，judge 分开检查先后、路径及模板一致，输出支持、冲突或缺失；压缩 token 因而改变执行域，而不取得事实或因果 authority。Top-k 与有限 hop 同时可能遮住真正起因，域内未找到证据不能排除域外替代，模型高权重路径与同源faithfulness也不独立确认真因。词表/图版本、查询范围、未检验替代与原始证据应一同保存，低置信时扩大范围或转人工，而不由缺失自动签发排除。编码器、codebook、工具取证、judge、记忆和适配全计费；受限benchmark不证明生产漂移稳定或净时延收益，伪标签不能自行授权修复，稳定简单问题继续直接取证与固定诊断。<!-- source-family:SF-2026-ARXIV-2605-15611 -->

候选reward的评估还应分开主动取证、私有probe与最终迁移，而不只让反思器看同一组固定诊断。[GARDEN的受限证据导航](https://arxiv.org/html/2610.37926v1#S3)让engineer读取code/训练/行为证据、兄弟candidate提交前互盲；固定selection在development选source后freeze/hash，再让同reward在held scenario从零训练policy，测的是reward program迁移而非旧policy迁移。六candidate/各最多两完整probe及同MAPPO steps控制有用，但证据访问、历史和LLM推理量同时改变，155对18calls、15M对3.5M不授等总预算或shell access唯一因果；每条件一次search，十matched policy seeds只估下游训练变异。一个held场景曾pilot可见、常权与历史decay schedule不同，relative return和absolute winrate不能拼倍数，多项诊断同改亦不识别单组件。仅保一般Agent取证/选择接口，不把领域收益当foundation训练或通用reward alignment证书；全部LLM/弃选/probe/held训练费入账，来源、冻结选择或迁移证据不足时保固定诊断、可信目标与独立held验收，不由可执行reward批准目标正确或开放场景重用。<!-- source-family:SF-2026-ARXIV-2610-37926 -->

### 从“结果失败”到“最早可修复偏离”

最终 outcome 只能说明整条 trajectory 没有满足目标，不能直接说明应该从哪里修。长链路中，后续
步骤可能只是沿着早期错误继续执行；若 Reflection 只重写最后答案，它会保留真正的因果偏离，
若整条轨迹从头再跑，又会丢掉已经验证的工作并重复支付 tool 与 token 成本。

更可操作的 failure audit 应把三个问题分开：

```text
localize earliest evidence-backed critical step
→ attribute a bounded root cause
→ emit a repair directive and affected-state boundary
→ resume, replay or replan under an explicit gate
```

`critical step` 不是“第一个不完美动作”，而是最早有证据支持、并对最终失败具有直接因果意义的
偏离；证据存在容忍区间时，应保留一个 step span，而不是制造虚假的单点精度。Root cause 也不应
只写成模型能力标签，而要落到可改变的 failure class，例如 retrieval coverage、evidence misuse、
constraint violation、premature conclusion 或 environment/tool error。Repair directive 必须引用相关
evidence 和仍然有效的 state，不能只是重新措辞原问题。

局部 repair 还要分开“保留哪段前缀”和“用什么对话边界重启”。在可自动检查 outcome 的推理任务里，可先由轻量 gate 提议失败，再学习段落边界的 cut，保留前缀、丢弃后缀，以新的 user turn 注入固定重定向指令后继续生成；同一句指令若仍放在未结束的 assistant reasoning 中，可能只是被吸收为原轨迹的一部分。[UPTURN 的有限对照](https://arxiv.org/html/2610.13672v1#S5)分别控制 cut 与 inline/new-turn，支持把角色模板视为 conditioning 变量，但合成 user role 不代表真实用户授权，gate 也不取得正确性 authority。同最大生成次数不等同总 token、最终候选数或 compute；encoder、位置/gate训练、保留前缀的重新处理和修正都需计费。证据局限于所测可验证任务、模型与共享词表，gate误判或模板不兼容时，保留原答案、无修改 continuation、完整 retry 与外部 verifier，不以一次重定向签发通用自纠保证。<!-- source-family:SF-2026-ARXIV-2610-13672 -->

多视角 auditor 可以分别从最终约束向后追溯、沿 timeline 向前检查，再由显式 evidence 进行
adjudication；多数票只有在错误近似独立时才增加可信度。离线 frozen trace 还存在硬边界：它不能
恢复未记录的 environment state，单一 primary-cause schema 也会压扁多个共同致因。因此高风险
failure 仍需人工复核，在线 resume 前还要重新验证外部状态和副作用。

SearchAuditor 是这一路线的实验性案例。它的公开结果来自已知失败、可在冻结轨迹中定位的
deep-search runs；端到端 audit 即使在作者最佳配置下也远未成为可靠 oracle。本章吸收
`localize → attribute → repair` 的控制分解，不把论文准确率、错误分布或恢复率外推到其他 Agent、
工具环境和生产流量。

对长时程研究，diagnostics 还应形成 task-scoped improvement state：保留已验证 evidence
及 provenance、未满足约束、冲突、已淘汰 candidate 与下一步 objective，删除重复
observation 和已失效 plan。它比普通摘要更接近状态压缩，因为压缩目标不是“更短”，
而是保留下一次决策所需的事实边界。

AREX 为这种双层 research / audit loop 和 improvement state 提供了一个实验性实现。
论文结果来自作者在 deep-research、reasoning 与 tool-use benchmarks 上的实验，尚无
独立复现；本章只吸收机制边界，不把其模型规模、训练 recipe 或 benchmark gain 外推为
通用 Reflection 收益。

在线纠偏还可以把观察与主执行解耦：observer按固定step间隔消费已记录trajectory，在后台判断已知misbehavior并产生有限DO/DONT；主agent不等它，下一次action之后发现结果ready，才把提醒注入后续上下文。[Wink的原版本接口](https://arxiv.org/html/2602.17037v1)用system-reminder承载提示，改变的是nonblocking诊断的交付时点，不是让observer取得tool、policy或任务成功authority。snapshot与delivery之间主轨迹仍可能推进，因此提醒应绑定所读step与当前state，过期或冲突时重验/丢弃；这是工程防误用边界，不声称原实现已有staleness保证。Meta的15天局部A/B与shadow比较提供在线净效应线索，但triggered轨迹中由LLM judge判“同类行为不再出现且有进展”的recovery，不等全部session的最终正确率；一次trajectory可含多次invocation，不能把其独立比例检验升级为cluster因果保证。时间改善未达所报显著性，taxonomy、同时实验及未披露observer总成本也限制外推。异步延迟或judge资格不稳时，同步loop guard、强verifier与普通retry仍合理；提醒数量减少或主轨迹token下降，不能代替最终任务验收。<!-- source-family:SF-2026-ARXIV-2602-17037 -->

固定主模型参数和 system prompt 时，另一条恢复分支把诊断放在每轮首个 control action 之前：外部模型读取当前对话、用户输入、工具集合和有限 error→plan 映射；返回 No 就沿原控制流程，返回 Yes 才追加一次 `think[恢复计划]`，随后仍由原 policy 采样动作。这与异步提醒不同，会先支付诊断调用并阻塞该轮首次行动；[ReIn 的接口和直接对照](https://arxiv.org/html/2602.17022v1)还显示，建议与已定义的 recovery tool 耦合，无对应工具的道歉策略并不能取得相同恢复效果。因此这是上下文干预位置与工具能力的联合选择，不是外部模型写入内部推理权限、绕过指令层级或更安全的保证。受测 Claude/τ-bench 人口中，ambiguous 成功要求新 internal report 加原目标，而 unsupported 的 human handoff 已在原 prompt 中，baseline 差额不能单归因于思考内容；动态案例也仅覆盖 airline/Sonnet 的有限预算。诊断、用户模拟和恢复行动的总成本、误报与当前状态都要另验；工具不匹配或判断不稳时回到普通澄清、授权升级或同步 verifier，不由 recovery plan 自签任务完成。<!-- source-family:SF-2026-ARXIV-2602-17022 -->

## 继续反思是否值得：信息增益与干预净值

基础停止上限能防止无限循环，却不能决定预算该花在哪里。更细的策略需要同时估计：是否还缺信息、是否能修、是否会误改，以及再调用的代价。

### Reflection 的停止条件需要 Typed Epistemic State

递归反思如果只问“答案是否更好”，很容易在同一证据上改写措辞而不增加信息。每轮应输出 typed epistemic state：哪些 claim 已有证据、哪些存在冲突、哪一步缺 observation，以及新的 proposal 相对前一轮缩小了多少 order gap。这个 gap 只能作为 local diagnostic；truth 仍由 evidence gate 决定。

停止策略同时受证据增益、预算与最大迭代数约束。gap 不再下降、验证器反复冲突或预算耗尽时，系统应返回当前已证实部分并暴露未知，必要时转人工，而不是无限递归。固定轮数在低风险、成本敏感任务中仍是有效上限；typed state 的价值是让停止原因可解释，而不是保证找到真相。

<!-- source-family:SF-RECURSIVE-STATE-TERMINATION -->

当迭代只是把上一轮输出交回固定模型、prompt 与 decoding，且每次独立调用不携带历史或外部反馈时，可以把当前文本视为状态、整个改写接口视为同一个转移 kernel；这比有工具、记忆和环境变化的 Reflection 更窄。固定 greedy 可能很快进入同一字符串或短周期，runtime 因而可以同时记录表面 recurrence 与独立 evidence delta：前者帮助发现重复调用，不能证明当前答案正确，后者也不能由“文字终于稳定”替代。Prompt、decoder 或 schedule 改变后应重新识别这条状态转移，不能静默沿用固定 kernel 的解释。<!-- source-family:SF-2026-ARXIV-2603-11228 -->

要看“重复”究竟能证明什么，设一次确定性改写把“沿用旧条款”改为“按原条款处理”，再改一次又回到原句。若完整输入状态和改写规则都没变，第三次只能重复第一次；即使相邻两轮从不相同，保存此前状态也能发现这个二周期。若中间补回一条新版本记录，表面句子虽相同，下一轮可见的证据却不同，就不能据此剪掉这次复核。

受限改写对照中，sampling 延迟 exact recurrence、产生更多不同表面句子，却没有因此证明语义忠实或事实增长；段落整体重复也比单句少。这是固定 checkpoint 下的 inference-time reuse，不是重新训练生成数据的 model collapse。[作者的450首句、每条50轮实验](https://arxiv.org/html/2603.11228v1)只支持这条有限接口边界；更多采样增加调用预算并可能累计偏移，不能作为无限反思或安全早停保证。需要真实改进时仍应回到独立 verifier、外部 observation 和原有预算上限；缺乏新证据时可以保留原文、停止或升级人工，而不是只为摆脱字符串重复提高 temperature。

历史结果还可提供一种较窄的行为 sensor：按同一目标模型过去 recheck 的 confirmatory/non-change 标签检索经验，用当前前缀窗口的 BM25 邻居比例与阈值决定是否抑制本次核验，并用显式 cooldown 限制反复触发。离线标签可以观察后续轨迹，部署 query 却只能使用当时已见前缀；预测“不改结果”不等于当前步骤正确，closure 信号也不能冒充事实已验证或校准置信度。Classifier、label pool、目标模型/mode、窗口、阈值与冷却规则应共同版本化，检索和额外控制调用须计成本。[受限数学对照](https://arxiv.org/html/2602.03485v1)中，统一抑制核验导致质量下降，选择性抑制仍有阈值取舍与激活循环；减少主轨迹 tokens 不是端到端降本或安全早停保证。经验失配、高风险或出现新证据时，应恢复核验、独立 verifier 与原有预算停止条件。<!-- source-family:SF-2026-ARXIV-2602-03485 -->

停止决策还须把“修正错误”与“误改正确答案”分开。设初答正确的比例为 `A`、纠错使错误变正确的条件概率
为 `ECR`、使正确变错误的条件概率为 `EIR`，一次修订在二态近似下的净正确率变化是
`(1-A)·ECR − A·EIR`。当 `A` 已高时，即使模型能修复部分错误，误改成本也可能使默认再答不合算；
因此继续、验证、保留初答或交人工应依据这两个转移及额外调用预算，而不是只看“有错误被修好”。
<!-- source-family:SF-2026-ARXIV-2604-22273 -->

取一个便于计算的单轮例子：1,000份初答中900份正确、100份错误。若修复20%的错误，却误改5%的正确答案，就修好20份、改坏45份，最终只剩875份正确。这里的比例是说明公式的假设值，不是论文测量；它说明“会纠错”与“值得默认改写”不是同一命题。

Verify-first 可以先用独立证据缩小需修订的分母，但 verifier 的判断不能由同一个模型的自信陈述充当真值。
这项证据只在 GSM8K 的 500 题与七个受测模型上比较受限的 self-correction 策略；额外验证与模型调用
有成本，方法间调用预算也未严格等同。二态转移是单轮诊断，不直接给多轮稳定策略或开放工具任务的
停止保证；缺可靠 verifier、高误改率或预算紧张时，应保留初答、转入有界人工复核或使用旧固定停止条件。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05980:start -->
### Trajectory Drift Sensor 不能取得成功 Authority

只在 episode 结束后根据 outcome 反思，能保持运行时简单，却无法区分正常长思考与已经进入 overthinking/overacting 的轨迹。若模型可观测，一条受限路径在 trajectory step 上标注 calibrated、overthinking 与 overacting，学习 residual drift axes，并在越界时施加有界 activation steering。Sensor 只建议继续、收缩或停止，外部 verifier、budget 和 effect policy 仍拥有正确性与提交权。

提前干预缩短无效轨迹，也会引入 judge 标签偏差、方向相关而非因果、跨模型失效和白盒依赖。现有证据只覆盖所测 coding agents，不能证明线性可分方向是普遍机制或 steering 天然安全。没有白盒访问、axis calibration 漂移或副作用风险较高时，应回退 observation-based loop guard、hard stop/budget 与外部 verifier。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05980:end -->

监控对象还应把“尝试过”“宣称成功”和“环境确已变化”分开。保持目标与问题不变，分别编辑action log、success claim与当前observation的[受限反事实对照](https://arxiv.org/html/2610.25947v1#S3)显示，记录可比effect证据更强地推动stop、advance或buy；这不是自然部署中的故障频率，advance也未必是episode终结。一条白盒分支从同次forward的中间state读出effect信号，只在terminal提议与信号冲突时否决，仍由原policy选非terminal动作；无额外forward不等无训练、读取、回归或后续执行成本。Offline配对记录上校准良好，换live thought记录却可过度否决而大幅降成功，需target-agent/domain状态重新校准；ALF显式失败下randomveto已解释多数恢复，Web否决后又可能漫游，检测正确不保证后续修复。真实手机观察的离线诊断与文字simulator在线结果不得混称实机。表示不可访问、记录人口漂移或恢复动作不可靠时，保留确定性effect检查、原观察/尝试记录与独立终验，不让probe可读性或更保守的停止替代真实完成证据。<!-- source-family:SF-2026-ARXIV-2610-25947 -->

每一步都调用强 critic 可以更早纠偏，却把成本和 critic 盲点放大到整条 trajectory。一个分层 monitor 可先用
便宜、已校准的 uncertainty proxy 检测 search/reasoning drift，只在残差越界时触发 slow critic 与经验检索：

```text
cheap trajectory sensor
→ calibrated normal relation / threshold
→ selective slow diagnosis
→ bounded repair or memory proposal
```

Token entropy、embedding cluster entropy 等只是 proxy，不是 factual confidence；threshold 会随模型、retriever
和 domain 漂移。未校准或高风险任务仍应直接使用 deterministic verifier/strong review，slow critic 的输出也
必须经过第 77 章的 Memory write gate。分层监控优化的是 critique allocation，不是让 self-reflection 成为 oracle。

固定critic也可以借过去动作的后果更新评分上下文，而不更新权重：当前动作执行前，只读任务、状态、历史和候选动作；等整条轨迹结束后，再把动作、实际observation、原评分与hindsight正/负pseudo-label加入经验库。按task/state/action检索相似的成功和失败，使前置评分能看见此前同类动作是否推进任务；本步尚未发生的observation不能进入自己的前置分数。<!-- source-family:SF-2026-ARXIV-2607-12397 -->

[受限critic对照](https://arxiv.org/html/2607.12397v1#S4)支持这种后果经验对校准的补充，但同模型多次投票仍非gold，reference匹配、reward标签与宽松judge各是不同目标。固定动作的post-hoc比较也不能混同会自行改动作的baseline；重放排序及oracle修正不证明真实闭环介入有净收益。critic、hindsight多采样、检索与持续库维护都付费，原方法未闭合超长流的eviction；经验来源失配时缩回原critic、外部verifier或人工复核，写入长期Memory仍走Ch77门禁，confidence不获得effect授权。

cheap sensor也可来自模型内部的计算分配，而不只来自输出熵。MoE routing的selected-expert mass可在完整轨迹内按step聚合，用相对低分位置提出suffix重试，或由强teacher生成前缀回归标签供dense模型使用。但完整轨迹replay与轨迹内归一得到的是post-hoc相对信号，不能直接充当逐token在线阈值或校准正确率；蒸馏也只转移teacher的proxy关系，不产生独立真值。应把路由采集、teacher生成、PRM训练/评分与重生token计入总费，并保留held-out校准、随机同预算修复和失败后退出。有限MoE/任务对照支持这一候选producer，不证明免verifier、任意任务迁移或端到端净收益。 [受限原文](https://arxiv.org/html/2610.29498v1)。<!-- source-family:SF-2026-ARXIV-2610-29498 -->

廉价monitor也可直接提议abort，而不再购买慢critic。用完整run的终局标签监督此前局部action–observation窗口，能训练小模型单pass读failure score，但这个标签只是该人口最终失败的预测，不定位当前首错。[受限停止分支](https://arxiv.org/html/2610.25525v1#S2)在成功校准run上取全部计划checkpoint的最大score后定阈值，因为任一越界就会杀掉整run；逐window误报率不能替trajectoryfalsekill，也无分布漂移保证。相近AUC可在另一benchmark丢更多原成功，成本/retainedsolve须把所有已用执行、全部visitedchecks与被误杀成功的分母一起算，不能只报省掉多少失败。离线abort-replay、有限repository和不同executor记录不认证live恢复或通用阈值，训练/校准/基础设施又在perrun成本之外。monitor训练、ensemble每成员和持续重校均付费；误杀风险、人口或净费用不合时，保留完成运行、固定硬预算/较窄检查与独立终验，不以低monitor价格或costperretainedsolve最小批准任意停止。<!-- source-family:SF-2026-ARXIV-2610-25525 -->

一种更主动的分支不只是调用 critic：当局部 token entropy 与窗口波动同时升高时，用同一模型在当前前缀后追加负向反思提示，得到另一组 logits，再作有系数的对比引导；另定期用不同提示对当前状态抽取答案，仅在提示内主答案稳定且提示间一致时提议早停。前者改变下一步生成分布，后者决定是否继续付出生成成本，不能把二者混成“反思发现了真相”。负提示诱导的分布未必代表错误，跨提示一致也可能共同出错，仍需独立任务评价。<!-- source-family:SF-2026-ARXIV-2604-02967 -->

这类干预需访问 logits、维护附加分支并支付周期性 probe 成本；减少主轨迹 token 不等于等比例降低 latency。受限数学/问答与 A100 实验支持其净成本比较，不证明开放工具任务或生产并发收益。错误传播的分支过程模型依赖指定生成与风险假设，比较两个错误概率上界不能证明首个答案总更正确。新证据能纠正旧假设、任务需要探索或 probe 不可靠时，应继续受预算约束的检索与验证，而不是普遍删掉后续推理；无需修正的低风险任务仍可直接回答。

连续trial答案相同也可只触发较窄的解码干预，而不立即返回该答案：保留原reasoning prefix，在其后抑制少量经验选出的转移词完成token，继续允许后续推导与修正。[受限logit-masking分支](https://arxiv.org/html/2610.25908v1#S4)按tokenizer匹配surface及其完成位置；软惩罚还随触发后的累计出现次数增加，不是所有‘反思’均被识别或一开始就硬禁。agreement不是正确性，词面相关也不证明这些步骤都冗余；更大禁词表与部分任务反退表明保留生成仍不保证无损。应同时验真实final质量、正确→错误转移的分母与净成本，不能由token惩罚复合分数掩盖质量下降。segmenter、全部trial分支、logits控制、前缀与最终continuation都付费，少token不等端到端更快；转移词仍承载必要核验/外部反馈或质量不稳时，恢复原logits、自然结束与独立verifier，不把相同中间答案升级为安全删思考的权限。<!-- source-family:SF-2026-ARXIV-2610-25908 -->

停止信号还可按推理阶段分工，而不是一直重复购买答案probe。[受限两阶段分支](https://arxiv.org/html/2610.25970v1#S3)先在稀疏候选信号处，从冻结prefix开独立短trial；其token概率够集中时，只接受该prefix，再取消主流、补nativeclose并重新生成最终答案，trial文本不进入主历史。completed reasoning段的embedding若累积方向反转，controller永久退休trial，改用净位移相对路径长度很小的条件提议停止；几何重复不等没有新信息，集中概率也不等答案正确，nativeclose进入top候选更不是已自然结束。该分支需要segmenter、embedding服务、额外请求、cache复用与重新continuation；retainedtokens不含discardedtrial，实测activeE2E包含这些调用仍不等总部署费用。部分任务去掉某组件反而更准，阈值/任务模板与encoder都需重校准；新证据仍在推进、短trace不足估计或proxy失效时，保留自然结束、固定预算与独立任务verifier，不由较少token或较低位移签发无损停止。<!-- source-family:SF-2026-ARXIV-2610-25970 -->

局部 proxy 还有一个结构盲点：当前 action 看起来低风险，不表示它没有继承数步之前的错误 tool result、timeout
或错误假设。把历史只压成 sequence score，又会混淆真正的 continuation、平行尝试与已收到 environment feedback
的分支。监控粒度可以进一步从当前 token/step 演进为 dependency-aware trajectory state：

```text
reasoning / tool / observation nodes
→ temporal, continuation, parallel, feedback and goal-alignment edges
→ local uncertainty + relation-aware propagation
→ trajectory risk estimate
→ selective verifier, replan, abstain or human escalation
```

这种图是从 trace 派生的 telemetry，不是环境真实 causal graph。Rule cues、tool signatures 或 embedding similarity
可能漏掉隐式依赖，也可能把语言相似误判成控制依赖；传播还会放大早期误差并让 graph 随 trajectory 增长。Graph
builder、relation weights、model/harness/tool revisions、threshold 与 calibration slice 因此必须共同版本化。Score 只能
拥有“是否升级检查”的建议权，不能授权工具、副作用或写入长期 Memory。

RUPA 的作者实验在 tau2、Terminal-Bench-2、GAIA 与六个公开模型上支持 relational feature 对 local/linear
uncertainty proxy 的受限补充，并展示了较早失败检测与多样本选择；硬件、额外 latency/cost、并发和 production SLO
未披露，best-F1 threshold 也不是可直接部署的 operating point。短任务、强 executable verifier 或高风险 action
仍应直接验证；只有 dependency signal 经 held-out slice 校准、且 selective review 节省大于 graph cost 时，这条分支
才成立。下一阶段压力是用可执行 intervention 与环境证据校准 edges，而不是继续增加图的复杂度。

压缩后的 improvement state 仍属于当前 run 的 working state，不应仅因它概括了经验就
自动升级为第 77 章的长期 Memory。跨任务写入仍需要 source、scope、confidence、expiry
和 supersession policy。

### 先显式采样 Belief，再决定 Answer、Clarify 或 Abstain

直接从单次 hidden state 判断是否回答，问题清晰且模型校准时成本最低；歧义对话中，单一路径会隐藏竞争解释。Reflection owner 可以先采样 K 个 belief hypothesis，再依据分歧选择回答、澄清或 abstain。收益是把 epistemic branch 变成可检查状态，代价是 K 倍采样和 aggregation bias；样本高度相关、模拟用户或 judge 偏置时，分歧并不代表真实不确定性，应回退规则澄清或人工处理。exact-v1 只支持 BAG 的所测数据、模型和模拟评估，不证明 belief samples 是真实 posterior。<!-- source-family:SF-2026-ARXIV-2605-25831 -->

## 从修改当前答案到修改参数与程序

到这里，诊断主要改变本次执行的文本和计划。若把经验写入参数、harness或技能库，影响会扩展到后续任务；当前题目成功已不足以证明更新安全，需要保留版本、更新范围与旧任务回归。

更新也可以停留在模块提示词，不改模型参数。[GEPA v1](https://arxiv.org/html/2507.19457v1#S2)从执行反馈提出新提示，但下一轮不只保留全体验证均分第一：按选择集的每个实例取并列最高者，合并后删去受支配者，再按剩余候选仍在哪些实例并列最高的次数加权抽取下一轮父项；最终仍以选择集均分选成品，另做独立验收。这样允许某类问题上的有效改动在下一轮继续受检，不等完整的 Pareto 最优证明，也不让同一份验证集兼任独立交付验收。候选运行、反思调用、验证集反复使用都付费；跨任务回归、总预算或反馈可信度不够时，保原提示、少量可信变体和独立验收。
<!-- source-family:SF-2025-ARXIV-2507-19457 -->

更激进的分支会在 episode 内把 retrospective feedback 编译成 LoRA/weight update；它仍发生在 test time，
但 ownership 已跨入参数状态，不能继续只称为 Reflection：

```text
trajectory + outcome
→ retrospective diagnosis
→ bounded adaptation dataset / objective
→ ephemeral parameter update
→ validation on next attempt
→ commit, reset or rollback
```

这可能把经验从 Context 内化到 policy，却新增 optimizer state、base/adapter identity、catastrophic drift、
contamination 和 rollback。Verbal reflection 在任务短、风险高或不能验证更新时继续成立；参数 adaptation 只有
在 scope、budget、held-out verifier、reset 和 provenance 明确时才可使用。Reflective Test-Time Planning 的
论文提供了这一边界案例，不证明 episode-level LoRA update 普遍优于语言反馈。

### 从固定 Reflection Prompt 到 Learned Adaptation Policy

当同一 task 可以从 reset state 重复运行，并能比较 episode outcome 时，可以离线学习一个 meta-policy，把前序
episode evidence 编译成下一 episode 的 actor prompt/state update。Workflow owner 必须持有 environment reset、
episode budget、mutable prompt fields、policy revision 与 rollback；模型文本不能自行宣称 reset 或越过 immutable
safety policy。

Learned reflection 可能减少手工规则，却新增 meta-overfitting、cross-episode leakage、prompt drift 与额外调用成本。
固定规则在 episode 少、reset 不可靠或 safety surface 不可修改时仍成立。Meta-TTL 的作者结果是 Experimental
case，不证明任意 OOD domain 都能通过 test-time reflection 自我改进。

学反思器时，可以把反思的信用交给后续一次实际任务，而不是奖励它读起来像正确归因：在可恢复到同一初态的试验中，将前序 episode 的失败与诊断送入下一次，把后续的任务回报按声明的跨 episode 折扣反馈给反思动作。[LaMer 的受限训练](https://arxiv.org/html/2512.16848v1#S3)使 later credit 成为训练信号，部署仍只通过上下文传递反思，不更新权重。需冻结初态、尝试预算和成功停止、哪些轨迹与失败被反思读取、及本次变更的 prompt；reset 的授权与真实性仍由 workflow 验证，真实环境有遗留副作用时不能用模型写“已重置”消去。计划样本数近似相同并未配平总 token、时长或提前停止，较多次总体成功也不认证单次更好；原实验多种任务单次反退，反思与轨迹一起提供也不处处最佳。全部探索、失败回放、反思生成和独立评价均付费。初态、净费用或反馈效用失配时保固定反思、可回读原轨迹与一次性 baseline，不由后轮分数批准反思忠实、无风险在线更新或现场自治。<!-- source-family:SF-2025-ARXIV-2512-16848 -->

若改的是Agent程序，搜索还要区分当前版本得分与它产生更好后代的潜力：维护版本谱系，以clade内后代成功/失败估计继续扩展的价值，再把预算分给值得探索的祖先，而不只复制当前最高分者。[Huxley-Godel Machine的受限分支](https://arxiv.org/html/2510.21614v1#S3)中的经验clade均值不是已知真实改进概率；选择偏差、共享后代与任务重叠会影响它，理论的terminal utility、可重复试验、免费证明和固定修改费也不是开放工程环境默认条件。代码诊断、全部失败版本、后代试验/验证及模型API均计费，allocated CPU时数不能代完整费用。谱系估计、独立任务或执行安全未验时，保原版本、固定预算局部修复和可信测试/人工审批，不由后代高分批准自改安全、形式最优或普遍持续改进。

<!-- source-family:SF-2025-ARXIV-2510-21614 -->

Reflection 的候选来源也应分开：当前执行后的 episodic feedback、外部 bank 中有来源的旧经验，以及**持久权重学到的跨样本诊断 generator**。[ParamMem 的有限分支](https://arxiv.org/html/2602.23320v1#S3)用 LoRA 从问题产生可能错误/子任务，与当前反馈拼接，另一配置再检索成功 trace；它扩展诊断假设，不直接接触当前环境，也不把更高 embedding 多样性当已找到真实错误原因。训练/温度/额外 token 的不匹配限制收益归因，部分任务仍弱于 DoT-bank，HotpotQA 还付出更多 prompt tokens；自生成训练版不等整个流程无监督、无测试或无准备费用。训练、筛选、采样和 verifier 全计费，当前证据须独立验证，错误模式固化、domain shift 或预算不值时回退原始执行反馈、确定性检查与普通 retry，不把参数化 proposal 自动晋升为长期 Memory 事实。<!-- source-family:SF-2026-ARXIV-2602-23320 -->

检索经验也可以先进入诊断generator，而不只与自产reflection并列交给solver。[受限条件生成分支](https://arxiv.org/html/2610.25790v1#S4)从自身失败后修复及预算耗尽的经验中各取case，训练轻量模块据当前task与这对case提出失败假设，首阶段只把假设结论给固定solver；逐轮更换casepair提供不同view，未解经验仍非不可解证明。训练自产标签与相似case不获得真实根因权，lexical/embedding多样性更高也不保证覆盖有效错误，部分QA或更强solver仍不优于原参数记忆。离线bank、筛选/训练、embedding、全部hypothesis与solver重试均计费；测试中新成功再入bank还使顺序成为评价状态。来源不合、假设固化或净收益不足时，保留原执行反馈、并列检索/参数诊断与有限retry，不让生成器对经验的流畅解释自动晋升为当前事实。<!-- source-family:SF-2026-ARXIV-2610-25790 -->

诊断generator还可以先学习“何时不要改”，再学习“错在哪里、怎样改”：把CORRECT/INCORRECT/UNSURE的误报代价显式分开，随后仅在verdict匹配可信reference时，开放location、reason与fix的训练奖励。这是critic的训练producer，不是把部署时的判分权交给它；若reference来自可见答案的teacher共识、reason/fix按词面相似评分，标签一致和解释流畅都不证明真实错误定位。[CRITIC-R1的有限RAG对照](https://arxiv.org/html/2605.29886v1#S3)中，保守化同时降低error recall，部分precision与最终F1仍反退，不能从少误报推出所有坏答案都可修或比直接训练generator普遍更优。运行时保留原回答、原证据与独立改后验收，prompt要求“只把critique当hint”不替强制验证；teacher制备、critic训练、全部检索/重解与judge均付费。reference、触发或结果不可靠时保留可信执行反馈、原回答和有限retry/人工复核，不由四字段齐全或更细reward签发自纠正确性。<!-- source-family:SF-2026-ARXIV-2605-29886 -->

修正已有推理还可先学习一个path-value评估器，再用它选择保留哪些原步骤、从哪里续写，而不只让critic输出自然语言诊断。一条[受限纠错分支](https://arxiv.org/html/2511.14684v1)在离线BFS树的叶端用终答reference给正负value，再按到已赋值祖先的差额向新路径均分，先处理较长正确叶、再处理错误叶，以累计path-label训练reward模型。测试时按纸面接口消费已训练评估器而非直接调用gold，先将student原步骤的保序子集组成搜索初态、剪去value下降分支，再以UCT选择并让generator续写，未改善便拒绝、达到阈值或尝试上限停止。这个完整链将训练标签、保留/续写和搜索反馈分开；终答正确不证明均分到的每步正确，label顺序也不是唯一因果credit，PF保留目标并未独立进入reward监督。

采用时仍须同时验最终答案和原正确步的保留，不能以value上升或较高保留率自签修复成功。只给首错位置的基准将此前prefix作correct population，不覆盖首错之后仍可能正确的步骤；LLM judge又与数据teacher/generator同family，不是独立符号真值。有限任务里答案改善可伴保留率下降，部分对照更强；全部保序subset的初始化有指数压力，固定rollout上限不使整链线性或免费。原训练loss/head、split/人口和完整配置未披不能补成已核实现，当前后版与代码预告也不倒填2025实跑或无泄漏。BFS/终答标签、reward训练与每次评分、subset构造/剪枝、全部生成/反馈/拒绝尝试、标注judge和独立质量回归都付费。标签、保留/正确性分离或净预算失配时，保直接selfcheck/refine、可信人工/符号验证与较小受控搜索，不让高Q、搜索名义或流畅解释批准全局最优、真实教学效果和过程安全。<!-- source-family:SF-2025-ARXIV-2511-14684 -->

持久参数也可学习“怎样改执行 harness”，而不是直接更新完成任务的 executor：共享 evolver 按 role 分别提议 edit 或给 reflection，建议被实际应用后，用匹配任务与执行条件下的 score 差监督，keep 保持原候选。失败后续 edit 还可截在最后成功应用的位置，恢复该 harness 再重生成 suffix；从文本抽取或恢复的修改仍经过应用、启动和真实任务检查，不能因格式已修复就认证有效。[Evo2 的有限 coding/memory 对照](https://arxiv.org/html/2610.13025v1)支持训练 evolver 与保留 harness 经验的分工，不证明 executor 权重自改或全局持续提升。训练、搜索、恢复及回归都有费，反馈不可靠、分支污染或预算不值时，原固定 evolver、verbal reflection 与有限 retry 仍合理。<!-- source-family:SF-2026-ARXIV-2610-13025 -->

会更新 harness 与能从更新中获益还须分开评价：固定 executor、交叉更换更新者，检查建议实际应用后的任务结果；再固定更新者，分别观察 skill 是否真正进入 Context、加载后是否持续遵守，以及最终任务是否完成。[受限 harness-evolution 对照](https://arxiv.org/html/2605.30621v1)提供这种分责，却不能把已加载轨迹中的遵守率当加载带来的因果收益；judge 派生的 procedural rubric 也不是独立正确性真值。原文最终 harness 重测公式与在线先计分再更新的实验叙述不一致，因此不采用统一增益数值或模型能力排名。证据收集、全部任务执行、编辑、加载和遵守判分都要计费；更新有效而消费者未加载或逐轮遗忘时，先修激活与执行验收，保留固定 harness、真实反馈和有限 retry，不因反思文字更好就承诺持续进步。<!-- source-family:SF-2026-ARXIV-2605-30621 -->

更新者还应接受跨时间的回归，而不只在当前小组validation上过门：固定executor、让同一harness持续处理未标明边界的任务流时，可分别测尚未学习组相对seed的干扰，以及已学习组在后续更新后的遗忘。[受限漂移对照](https://arxiv.org/html/2610.25858v1#S4)中，共享策略/workspace会把当前规则施加给其他任务，active-only接纳并不保全部旧义务；按query相似度只取一条经验虽局部化更新，同API但缺参数须澄清/参数齐全须执行的近似query仍会互撞。字符保留比例和accuracy同变不是独立因果证明，阈值也只在当前表示能区分workflow时有意义；这不证明所有检索或全局编辑必然失败。训练、演化、选择与全组heldout回归均计费，平均增益不能抵消某组回退。任务身份/义务无法可靠分开时，保留原harness、scope明确的局部版本与原始执行证据，扩回归人口后再接纳，不从当前成功或近邻相关批准全局持续提升。<!-- source-family:SF-2026-ARXIV-2610-25858 -->

外部 error bank 也应把“适用”与“违反”分开。将历史失败提出的 indicator 写成 name、error definition 与 trigger condition，先按当前 scenario/action 与 trigger 的相似度检索，再让 rectifier 在 role/input/output 上依据 definition 判断是否需要修改；持续未通过才拒绝转发。这使旧经验消费有一个显式资格接口，而不是把相似案例直接当当前失败真因。[AgentDropoutV2 的受限对照](https://arxiv.org/html/2602.23258v1)中retrieved五项55.25高于random五项50.21，但检索命中、binary flag与teacher诊断都不认证 truth。<!-- source-family:SF-2026-ARXIV-2602-23258 -->

MATH/AQuA已知答案用于离线失败挖掘，code 的 generic indicators 是另一迁移设置；Qwen3-4B/8B非thinking、GPT4.1mini selector与Q4o teacher的权限不混合。更多indicator或第四次reflection反而退步，额外调用未被统一预算控制；剩余消息过少时全局reset也不是可靠 consensus 或安全终止证明。挖掘、检索、rectification与重试全计费，硬件、精度、端到端SLO未披露；bank缺适用项、OOD或反馈失准时，应使用原始执行证据、确定性检查或普通有限retry，不能通过丢消息假装所有错误已被隔离。

## 写入 Memory 的风险

Reflexion 风格系统会保存 linguistic feedback。只有当 feedback 与 task result 绑定、可追溯且适用范围明确时，才应进入 Memory。

一次任务的 workaround 不一定是全局 procedure；错误 critic 可能成为 durable poisoning。Memory write policy 应记录 source、confidence、scope、expiry 和 supersession。

已有 skill 出现在成功轨迹里，还不足以决定应奖励或修改它。一个[受限 skill-evolution 分支](https://arxiv.org/html/2610.27227v1#S3)在同一题、同一旧 library 下采多条 team 行为，让 critic 比较 agent–skill 的差别，再把 credit 绑定到存在且属于该 agent 的失败/成功 steps；tool failure 或责任不明只允许 no edit，缺成功对照的修正仍标假设。跨题汇总时每题只计一份支持，再单独验证各 agent 候选库；这比按 presence 分终局 reward 更可查，却仍是观察性归因，逐个过门后一起组装也不保证联合无损。有限植入有害 skill 的符号恢复不能代替开放因果验证，主对照还多付 rollout/critic 预算且有任务反退；actor、引用检查、编辑、validation 与整队回归全计费。对照或组合质量不足时保留旧 skill、no edit/人工审校与完整 team Gate，不由合法 step 引用或更高 judge utility 签发真实责任及 promotion。<!-- source-family:SF-2026-ARXIV-2610-27227 -->

持久反思提高跨任务复用，却会引入自证偏差、skill dependency、权限扩散和错误经验固化。held-out 失败、因果贡献不稳定或新任务回退时，应拒绝 promotion、恢复旧 skill 或交还人工；短任务的一次反思仍只是一条候选诊断。

## Critic Accuracy 不等于 Intervention Value

资源受限时可以把 reflection 拆成 detector、comparator 与 actor：小模型先判断是否值得复核，再比较有限候选，最终 actor 仍负责生成或修订。Tiny advisor 只拥有排序/触发权，不拥有结论；要把少犯的错误折算成避免的损失，再与额外调用成本比较。任务简单、分布漂移或 advisor 校准不足时，直接生成与规则 verifier 仍更可靠。<!-- semantic-body-binding:SF-2026-ARXIV-2608-21027 -->

离线 critic 能准确预测轨迹将失败，仍不能推出“现在打断并提醒它”会提高成功率。介入价值应显式分解为 `recovered failures - disrupted successes - intervention cost`。三项须用相同效用单位；不能定价时，分列挽回数、打断数和额外费用，在同一预算下比较。相同的预测器可以在高失败任务中恢复部分轨迹，却在本来会成功的任务中打断有效状态。因而 deployment gate 应先在小型、代表性 pilot 上运行 paired intervene/no-intervene，直接估计净效应，不用 AUROC 替代该因果对照。

把上面的单轮误改账移到整条任务轨迹上。记不介入时失败的比例为 `p`，这些失败中被救回的比例为 `r`，原本成功却被打断的比例为 `d`。每个成败等权、暂不计调用费时，净增是 `pr−(1−p)d`；若 `r+d>0`，只有 `p>d/(r+d)` 才为正。[介入悖论研究的配对定义](https://arxiv.org/html/2602.03338v1#A4)要求分母分别是原失败组和原成功组。若只在报警时介入，就应在同一报警人群重估这三个量，不能只换成更高的失败比例、沿用全体的挽回率与打断率。介入方式也会改变两率，因此“找对了该看的任务”仍没回答“该怎样帮它”。

这个 gate 会增加 pilot 成本，也受任务 mixture、critic/model identity 与打断方式偏移影响。样本少或任务高风险时，不确定性应导致关闭自动介入、升级强 verifier/人工审批，而不是默认批量打断。作者披露的特定 agent/benchmark 结果不构成其他 workflow 的通用改进幅度。<!-- source-family:SF-2026-ARXIV-2602-03338 -->

比较器的预算分配也会改变 reflection 的收益：先用较便宜的 pointwise 分数建立排序，再把有限 pairwise 复核投给分数接近、尚未比较的候选，可减少把所有候选逐对比较的成本。覆盖阶段让低度数候选先获得比较机会，后续阶段再按 score gap 等不确定性代理安排近邻比较。这里的 gap 不是校准后的正确概率；初始覆盖也不能仅凭每个候选有一条边就声称整个比较图连通，最终选择仍依赖 evaluator 与候选池本身。

比较安排的验收应固定候选池、judge、任务和预算，区分 call 数、token 成本与 wall time。同模型生成并判断会共享盲点，pairwise feedback 不能凭空创造候选池中不存在的正确答案；预算小、分布漂移或判分退化时，保留简单 pointwise、随机比较及独立执行 verifier。[V1 v1 §4、§4.3](https://arxiv.org/html/2603.04304v1)中的固定比较调用预算消融支持选择策略的局部增量，不提供通用成本保证，也不把联合训练后的自判分数当外部正确性。<!-- source-family:SF-2026-ARXIV-2603-04304 -->

当监督者本身也要学习时，可先从同一冻结 execution state 采样多条建议，分别续跑有、无介入分支，用结果差训练较便宜的 priority gate，再让慢路径学习具体 note/retry。[一项受限训练](https://arxiv.org/html/2610.22316v1)揭示两个不能混用的标签：priority 若用绝对 outcome 差，有害介入同样可能被排高；慢路径若只相对含 baseline 的候选均值归一，正 advantage 也不认证优于无介入。Gate 因而只有有限触发权，verifier、预算和 workflow owner 仍控制接受；soft threshold 调整平均频率，不是逐任务硬 quota。共同 prefill、全部续跑训练、慢路径和回退都计费，质量提高还可能伴随更多 Agent turns。未校准或预算不足时，保留 no-intervention、规则 guard 和独立最终验收，而不是把“可学习”当作净收益证明。<!-- source-family:SF-2026-ARXIV-2610-22316 -->

例如固定同一停点，不介入得 8 分，两条建议续跑后分别得 7 分和 0 分。按绝对变化量排，损失最大的第二条反而最显眼；按三者均值 5 分作基线，第一条高于均值 2 分，却仍比原路少 1 分。前者适合找值得检查的敏感停点，后者可比较组内相对表现，真正决定是否出手时还得与保留原路直接比较。

## Evaluation

应比较：

- first-attempt success；
- final success after reflection；
- iterations/cost/latency；
- verifier false accept/reject；
- regression introduced by revision；
- repeated failure classes；
- escalation quality；
- memory transfer to new tasks。

只报告 final success 会隐藏十倍调用成本和失败样本选择偏差。

### 经验写得更好，是否真的被执行

评估持久反思不能只比技能文件的文字质量，还要追踪它如何进入下一次执行。否则一次看似合理的整理，也可能把关键步骤藏得太深或增加无效读取。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-11543:start -->
Skill 的目录组织本身会改变资源读取与有效采用轨迹；Progressive Disclosure 必须以知识等价变体、trajectory evidence 与 verifier outcome 联合评测。具体而言，短入口指向按需资源，将“先读到什么”变成运行时选择：少读可能减轻入口负担，也可能漏掉验收义务；多文件又可能带来无效导航。

[SkillJuror 的受限比较](https://arxiv.org/html/2606.11543v1#S3)先构造知识与任务义务相同的平铺/分层变体，再匹配运行条件，联查资源访问、是否实际采用及最终验证。资源读得更多不等于任务更好；知识等价校验和采用判定也有误差。该设计支持把组织方式作为待测变量，不支持“所有技能都应拆文件”；短而稳定的流程仍可平铺，复杂流程只有在关键资源能被找到、采用且结果过门时才值得分层。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-11543:end -->

## 本章在知识树中的位置

Planning 产生预期路径，Reflection 用实际反馈提出并复核局部修订。即使 T-42 的新草稿已经通过内容复核，它仍只是一个已核候选。[下一章 Workflow](./81-workflow.md)接手持久进度：发生暂停、审批等待、提交超时或进程故障时，要知道该从哪份证据恢复，不能从新草稿倒推出旧操作是否已经执行。

## 从机制演进到系统设计

Reflection 从生成一段自评文字演进到可治理的 skill/strategy revision 后，candidate lesson、decision history、held-out evaluation、rejected alternative、promotion 与 rollback 必须分离。随机 masking 或新任务 slice可以估计某条 skill 的增量价值，但 verifier 与 policy 不能在同一证据上共同漂移。

## 自检问题

1. Reflection 为什么不等于参数训练？
2. 同一模型 self-critique 有什么相关性风险？
3. 哪类 feedback 最容易转成可验证修正？
4. Reflection 与 retry 的适用失败类型有何不同？
5. 为什么 policy deny 不应触发“换种方式”绕过？
6. Reflection 写入 Memory 需要哪些限制？
7. Task-scoped improvement state 与普通摘要、长期 Memory 有什么不同？
8. 初答正确率很高时，为什么较低的误改率也可能抵消纠错收益？
9. 为什么 critic 的失败预测准确率不能代替 intervene/no-intervene 的净效应比较？


## 小结

Reflection 的价值来自 evidence-backed feedback、constraint-wise audit 和有界修正，
而不是让模型无限解释自己。Task-scoped improvement state 保存下一轮所需的有效进展，
但不自动成为长期 Memory。下一章用 Workflow 为这些循环提供持久状态和确定控制。

## Review notes

- `SF-2025-ARXIV-2507-02778` — Daily2025-07-05；[exact-v1](https://arxiv.org/html/2507.02778v1) §3.4–5/§6.1–6.2/§8必要，2+1+2=5，角色/continuation-v独立反馈的具体反证域深入。保受控错误与自然人口、template/位置混杂、T0/1024cap/judge与手核100、Wait相对盲点非pp/训练数据解释未因果及全费；不采后版新增实验/心理机制或最终正确保证，未复现。同sole完整稿PRE通过；实际写后核验见本日独核，不由本注预授POST或DAY。

- `SF-2026-ARXIV-2607-12397` — Daily2026-07-16补Jul15；[exact-v1](https://arxiv.org/html/2607.12397v1) §3/4.1–4.6/Limit/B/D必要，2+1+2=5标准；仅动作前固定critic与完整轨迹后正负pseudo经验的时序/检索差额。保同源投票非gold、post-hoc同动作子集与自产动作baseline不同、strict/reward/judge标签、oracle replay非live策略、未evict长期流及全调用/存储费用；不授effect批准或SLO，不核代码或复现。root R7必要/R8真实owner/PRE通过，actualPOST依本日独核后到记录。

- SF-2025-ARXIV-2511-22173 — Daily2025-12-02补Dec1；sole R31 exact-v1 §3–5/T1–4/B/E.1/E.4–5/G.1–3/H首例必要，2+2+2=6；只reference-derived checklist/No-feedback权限-v-self及whole-answer量尺反侧gap深入。保1K/9898items、100题有限人审、guided额外知识、criteria-only同改权限、self局部正反与全target/judge/构建费，不授无答案自修普遍失败/排名或真值；未核全原数据/实现复现。PRE/SAVE/POST依本日实际。

- `SF-2026-ARXIV-2607-01767` — Daily2026-07-04补Jul03；2+2+2=6，消费root首次必要层，仅localerror/谱proxy/耦合→connectedregion定位预算；synthetic清零非真实repair/nonnormal/停止式不闭与全费的具体owner差额深入。不授全局稳定或真实repair/rollback安全，未核代码/复现。root实际owner/完整PRE通过并授本精确窄位，已真实保存，自读/sole actualPOST以后到本日记录，不预I。

- `SF-2026-ARXIV-2606-26294` — Daily2026-06-27补Jun26；sole readerB B27精确v1 PDF必要§3–5/C/D/G与定点F资格，原6；标准后只epoch-local utility生命周期/采用边界深入，不重Methods。保slot依赖失效/anchor分权、posterior非真实accuracy单调、writer跨epoch不可比、同basepanel/Pass@7反退及全费，不授科学merit/无限自改或免费重评；未核代码/复现。B66/68实际owner/完整稿一次通过后保存，实际POST按本日后到，不预DAY。

- `SF-2025-ARXIV-2511-14299` — Cicero，Daily2025-11-20补Nov19BJT；DataSage旧完整AB/窄P与§3.5决定域、R6联合日界有效复用，writer§301正式必要前2+1+2=5→§302只v1 S3.1/2/4依赖/既成L133–164和209–231消费→§303另调用S4.1/2/3/B1.4与T1/A0T3/A2T5，sole R495有限必要由writer完整消费。三代码路线→code/plot review/最多5fix→每版sandbox解释→保存(code,insight)全版本回选→q-I入后继history完整consumer gap深入，非末版默认/独立数值oracle；原q*-vEq13q身份未补，sandbox成功/plot可读不授分析真值或真实effect隔离。InsightBench100表/三难度/GPT4o-2024-08-06 temp0/Nq3/NR3/Nfix5/Niter6，代码示例/工具/K权限与总调用预算不同；G-Eval .3530-v.3284绝对.0246/相对7.49%，summary .4059-v.3565绝对.0494/相对13.86%非accuracy pp。GT→最似prediction不证全部生成精确率/覆盖，改G-Eval/弃ROUGE不继承原harness；B1.4无单独全版本-v末版，execution99.50-v95.17/w-oMR98.17与平均fix1.36-v1.63非分析正确/全费。Fig3/5只已读作者文字，未像素不冒逐点。currentv2Nov24仅元字段不回填；HWprecision/完整system/outputcap/B并发/seedCI/全部token-wall-$ ND。全检索/角色问题/候选/执行复核解释/驻留末judge摘要与独立计算事实回归费保，未全RAG/案例/prompt/代码或运行。完整PRE/SAVE/fullselfread/sole实际POST仅后到真实层，不预签。

- `SF-2025-ARXIV-2511-14224` — Cicero，Daily2025-11-20补Nov19BJT；KTester R50有效AB/Design前两段与R52联合日界复用，sole R425正式必要前2+2+2=6，R426仅S2.1/S2.2.1/3/4/5、分调用S3.1–3/S5由writer完整消费，仅focal-only设计JSON→project-aware test实现/集成→反馈修复完整消费者gap深入。Spoon AST/callgraph/CFG/private经public短链非真实可达/语义oracle，field Jaccard空集/N与索引更新未补，setup追加/同名长body非无损；rule+LLM最多5修复保原检验义务。HITS10Java项目110复杂focal/三LLM同GPT4omini temp1-vUTGen其他配置/不限test-count或生成时/3次均值非全预算公平。主文90.05/62.78/54.71-vT2 77.07/61.10/52.59、T4BC52.49及Finding2差额22.15/14.29-v实际24.08/12.61冲突保；UTGen EPR90.05强full77.07、DeepSeek CPR93.92弱100，未授所有指标优。152.68s-v625.69s与7.33-v15.78调用非全离线失败E2E，HWprecision/snapshot/seq-B并发/seedCI/全wall-peak ND；14开发者研究只S5人口不采全可读性。全部解析设计转换修复/AST/失败执行与独立需求断言回归费保，未全图prompt/后版/源码或实跑。完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-14584` — Cicero，Daily2025-11-20补Nov19BJT；ReflexGrad本日有效AB/v1 S4.1–5/6.1/6.3/T2复用，sole R368追加前2+1+2=5、R369仅S4.6/4.7/S5.3/S6.2/S7.3/A1.2–3、R370 current-v4仅S3.2–5由writer完整消费，仅TODO进展/前后观察与reflection↔textual-gradient/semantic-merge consumer gap深入。保v1每step/五step/图三步未齐，v4连续m低分+cooldown5双禁、fast tmod3/最近3、slow1–3子目标及slow>gradient>base不倒填旧稿，不采后版134task/84.3%效果。九env/主2trial67→78%、23/23/0loop不证因果或收敛；资源9×4trial/约15000API/8h/$125-v每trial$3.5与检索episode-vstep不拼统一费用。GPT5战略/GPT4omini验证压缩与原A10040GB角色分开，不等本任务设置；precision/实际response tokens/B并发/seedCI/完整失败-loop判据ND。全部反馈/merge/检索压缩/永久archive/失败回归付费，decay非有界、压缩非因果保全。未核全v1/v4评测、prompt/源码或复现；完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-14684` — Cicero，Daily2025-11-20补Nov19BJT；[SMRC exact-v1](https://arxiv.org/html/2511.14684v1) sole R259事前2+1+2=5、R260首次IV–VI/Alg1/TI–IV、R261仅current-v2对应4.2.1/4.2.2/Limitations/J/M及原绑定repo极短Code说明由writer完整消费。仅叶value/顺序回传→path reward→student保序subset剪枝/续写→答案与correct-step双评价consumer gap深入，非只dual-metric常识。保均分非真实stepcredit/PF未独立监督、paper输入R非test gold但实际隔离未核、MSEB158/两benchmark仅prefix gold/teacher-generator-judge相关、ACC-CSRR反退/指数初始化与全费。Qwen72B BFS/generator与14B reward，v1HWprecision/训练人口优化/重复CI/完整墙时ND；current相对2–3倍runtime不倒填原计时，Code预告非实现已核。未看全图/prompt/完整后版实验/源码或复现，完整PRE/SAVE/fullselfread/solePOST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-10855` — Daily2025-11-18补Nov17；ExPairT exact-v1 ProblemDefinition/PairwiseQueries/全部Alg1与guarantees proofsketch、Evaluation全设置/T1–3/消融/queries，2+1+2=5，只输出pair淘汰-v-可执行区分witness的候选支持接口gap深入。保错丢不可恢复/无witness非等价、弱oracle独立和首位随机前提/全对全错剔除人口、条件pass1与全部生成查询执行费；不采普遍概率保证/软件安全/完整未知实现或净省，未核完整extended proof/prompts/代码或复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-11483` — Daily2025-11-18补Nov17；ImAgent exact-v1 §3/4.1/4.2/4.4全部式/算法/设置/主表与消融、同v1 PDF12页附录定位，2+1+2=5，仅视觉反馈的prompt-v-image写集/行动内候选预算gap深入。保同源STOP/selector非oracle、附录/N/细节未闭、Tmax非全预算、局部反退/相对与绝对/表文差异及全费；不采完整recipe/普遍净省或正确停止，未核像素/代码/复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2510-27484` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27484v1) §2.1/3.1完整重采样/importance/resilience/筛选实际读，R107其余深入必要/AppB/C/D1直接反侧复用，2+2+3=7，原句替换-v-后续补回/条件人口诊断差额深入。保censor/语义sensor/筛选非自然onpolicy或纯do、KL非唯一因果、数学手写反侧/选后hint人口与全部离线费用，不授内部动机/完全中介或部署安全。不复写敏感模板/攻击例，未核代码/像素/执行复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2610-37926` — Daily2026-10-31/Oct30，1+2+2=5；root R59实际读exact-v1采用核心/评价/关键反侧与当窗公开/notice，作者复用有效必要，当前完整actualowner/双侧已亲读，只所报缺口深入。正文保人口/未证项、全部成本与旧分支，不授通用安全/质量/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38610` — Daily2026-10-31/Oct30，2+2+2=6；root R37实际读exact-v1采用核心/关键评价与直接反侧、uniquev1/currentnotice/Fri30核，作者复用必要，actualowner具体gap深入。采用域/反侧/全费近正文，未核可选源码/复现，不授完整安全/质量定理或生产SLO。root精确双锚窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-36717` — Daily2026-10-29，2+1+2=5接口知识缺口深入；复用R68首次必要，作者核§4及反馈来源/共同盲点/误拒误收actualowner/肩部。主CL Oct28new629+唯一v1/Comments主题词无notice；review-target/filter/freshwriter上下文隔离，保25draft单judge/提示混因/统计未闭，topic permission非truth且不删原有tradeoff/全费。root授共同盲点后两段+本注，SAVE/selfread待actualPOST；未核实现/复现，不改变本项目合同或必要证据。 后到行政同步：root R74 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2606-19808` — Jun20补Jun19；消费sole§36唯一exact-v1§3–7/Limitations/D/U/X/Y4必要，2+2+2=6，作者actualCh80 Feedback/StepGuard完整前肩/constraint后肩与同步异步、Ch79/81交接已读，仅initial-frontier/停止人口/finalizer与gate全费差额深入。保长initial/CSQA/cheapgate反侧、pairedrollout而非独立题、configuredcap非realized、solver-token排gate/无SLO。不授自知/普遍verify收益，未核artifact/复现；完整PRE已过，SAVE后selfread/actualPOST只本日真实层，不以本注预签。

- `SF-2026-ARXIV-2610-32026` — finish3，Daily2026-10-27补Oct26；N28 exact-v1 §3/4/一般ML评价T2–8/§6/A必要，原2+2+2=6。仅跨run只读policy资产-v当前run copy/改updater与四干预/lineage边界；PDE不采用，保反退/非独立inheritance归因、knownexposure-v-archive未闭、进程访问与全费。单GPU型号precision/E2E/outer总费未披，未核像素/代码/复现，不授严格heldout/污染不存在/多GPU稳定与安全，PRE/SAVE/POST只后到。

- `SF-2025-ARXIV-2510-07073` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07073v1)，2+1+2=5，作者A80/A96唯一必要S3–7/Alg1–2/T1/20–40iteration配置、Jason R118/R119复用，raw尾A1.2后partial非决定域。仅remove/order operator→成熟LNS消费/offline发现与onlineCPU；保N500三problem NDS更好、SISRs非optimum/预算不同、三专家非全面novel因果。AMD7763单core/60–240s在线与Gemini约$20或gptoss双A10040GB<$2发现分账；十run选best/全候选执行/质量回归费，precision/SLO ND。不采代码安全/全域feasibility或净省，未核源码/solver/像素/复现；actual落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-06663` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06663v1)，2+2+2=6，Jason R94唯一必要S3–8/Def4.1–2/Alg1–2/T1–3及prover反侧、R100 owner复用。仅CAQ证明域→同placeholder受约束替换→actualruntime；保type非充分/determinism/null/empty、SQLSolver/QED十bug、40含26fixed/10confirmed/2duplicate/2pending、Argus50两bug<baseline三/Postgres低及reject10的80%非全池FNR。64core/128GB/Ubuntu24.04/o4mini、局部$3/$12/$1非生命周期费用；全部生成/拒绝/证明/实例/运行计费。不采全SQL无条件sound/零FP、完整证明recipe或生产SLO，未核C全证明/实现/复现；实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-07147` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07147v1)，2+1+2=5，作者A23 §3/Alg1/5.2T3/D决定与A28 §4/5.1/A1必要、Jason R31/R38采用复用。仅edgecase archive→最终LLM testfile与累计stop消费者分责；保最终branch反退/sumR与plateau非质量门、HumanEval164/mini48六repo从Lite11筛依赖、62%仅冷启动、TFLOPs估算/单位未闭与全部执行依赖费。不采全recipe、真bug/覆盖或host安全，未核代码/复现；实际落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-34577` — Daily2026-10-28；exact-v1 §3–5/T2–3/A1–2/E3–4必要，2+2+2=6。只采hook触发/critic读取/修订与终局accept分责；保singlepass下一stop、objection后下一delivery无再审，TB31由89pilot筛难度/SWE初30再调、7actors同critic/3trials、trajectory多29–43%critic费非完整wallclock。不授终态正确或独立context通用增益，未运行；必要/actual owner/PRE已通过，SAVE/POST以本日原记录为准。

- `SF-2026-ARXIV-2606-11521` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11521v1)，2+2+2=6。唯一reader§77–80首次必要直接采用，无第二Methods；本项actualowner与唯一两段经jun12_review_finish §89 PRE通过并窄授。保有限监督/oracle资格、反退与完整费用，不授普遍真值、可靠性或安全；未核代码/复现。作者真实SAVE，唯一非writer jun12_review_finish §92已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2025-ARXIV-2509-14760` — Aristotle，Daily2025-09-20补Sep19；[Align3 exact-v1](https://arxiv.org/html/2509.14760v1) §3/4.2–4.3/5–7/T1–2、E1/T4、B4/C2–3/D/E3/H19–21有限必要，2+1+2=5，仅spec暴露时序与thinking结束边界continuation差额深入。作者199→Einstein197最小N、206→200联合日、208新增标准必要实际采用；保6.29/5.60算术、单步行为反侧、SAR非零风险/正确性与NA分母、作者人审人口及全部prompt/搜索/judge费，不采硬安全/无损或SLO。未核其它攻击案例/全图像素、代码或复现；本原三项经Einstein207整体纯PRE，作者214实际采用18730完整inline定位纠正，root本轮fresh独立窄授后原技术稿真实保存；作者216真实保存并完整自读新增/直接两侧/本人注与限定检查，Einstein210本项唯一actualPOST通过，I31生效且指定窄位释放；本尾仅行政同步既成事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-00660`：exact-v1 §2–4必要；2+1+2=5，固定共同check/缺证非支持，保近持平、同N非同费用及分解盲区，未复现。 Source/逐字PRE经独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R16）。

- `SF-2026-ARXIV-2610-29171` — Daily2026-10-23，Oct22公开；MODEL_SOURCE M8必要精确v1原域/反侧及actual owner和原单段PRE由独立reader具名通过，2+2+2=6。root只按此位实际保存，保原论点、全部费用与适用边界；未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29498` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S2必要精确v1原域/反侧及actual owner和原单段PRE由独立reader具名通过，2+1+2=5。root只按此位实际保存，保原论点、全部费用与适用边界；未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-25790` — Daily2026-10-21窗Oct20；exact-v1 §3–5.2，2+1+2=5。只采retrieval条件诊断generator/不同view，保首阶段hypothesis结论与次阶段testbank rawtrace区别、自产非真/多样性代理、顺序与全费，未核代码/复现。reader R161必要Source/actualowner/完整PRE一改通过已落实首阶段，root既授ParamMem完整段后/CRITIC-R1前原单段/本人注；作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R166唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-25947` — Daily2026-10-21窗Oct20；exact-v1 §3–9，2+2+2=6。只采record/effect分离及同pass terminalveto，保offline/live反退、randomveto/恢复不足、simulator与全费；未核代码/复现。reader R137必要Source/actualowner/完整PRE原样通过，root已授DriftSensor完整endmarker后/最终outcome前单段及本人注；作者真实保存，唯一reader R140 actualPOST通过并生效释放；只行政同步，不第三核、不授DAY。

- `SF-2026-ARXIV-2610-25858` — Daily2026-10-21窗Oct20；[Drift exact-v1](https://arxiv.org/html/2610.25858v1#S4) §2–4.4/Eq7–11，2+1+2=5。只采BIRD/BFCL/compound全组稳定性，保active gate非全部回归、query/workflow碰撞、字符观察非单因果/八rollout非训练seed、全费及旧harness退路，不采ScienceWorld。oct21_resume_reader R98必要Source/日证/actualowner/完整PRE原样通过，root授本单段/本人注窄位；作者保存/完整两侧读回，oct21_resume_reader R100 actual POST已通过并生效释放，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-25970` — Daily2026-10-21窗Oct20；[GLOBE exact-v1](https://arxiv.org/html/2610.25970v1#S3) §3–4.4/A1–6/C3–4/D2/D9，2+1+2=5。仅阶段性trial退休/geometry止重复，保acceptedprefix非trialanswer、tail/格式/nativeclose候选、局部反退及全费，不授正确性或无损停止，未核代码/复现。oct21_resume_reader R97必要Source/日证/actualowner/完整PRE原样通过，root授本单段/本人注窄位；作者保存并完整两侧读回，oct21_resume_reader R100 actual POST已通过并生效释放，不授DAY。

- `SF-2026-ARXIV-2610-27227` — Daily2026-10-22，[GRSE exact-v1](https://arxiv.org/html/2610.27227v1)必要 group credit/reference→edit 与联合组装/预算反侧，2+1+2=5。只采用可追溯 skill 修订资格，不授观察性 critic 为因果；保单 run 植入、更多采样/未计全 critic 费用、任务反退与 joint gate 要求。作者 E36/reader R119 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27662` — Daily2026-10-22，[Intermediate-result Reuse exact-v1](https://arxiv.org/html/2610.27662v1)必要理论、停止协议与实验反侧，2+1+2=5，具体 owner 差额深入。只采用固定 proposal/check 的 exhaustion 与 accepted-state precision 分责；保条件独立、全拒停止、实用 fallback 与定理不同、第二子题 coverage 非联合完成及全费。作者 I2/reader R86 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2605-30621` — Daily2026-06-02补Jun01；[exact-v1](https://arxiv.org/html/2605.30621v1)，6分，必要域见作者SUP及独立原件。root R10日证/准入、R19必要Source/实际owner/完整PRE通过并授本单段+本人注；root R20实际完整新增/直接完整两侧/本人note及两层限定diff-check POST通过，第6/7真实整合生效、两位释放；仅行政同步，不第三Source/PRE/POST，未核代码/复现。保最终HT公式/在线计分冲突、条件加载/遵守分母与派生judge，不采统一Delta或模型能力排名。

- `SF-2026-ARXIV-2605-29886` — Daily2026-05-30补May29，2+2+2=6；exact-v1 §3–5/A1–3/B1–7必要域见A30，仅cost-sensitive verdict→gate字段diagnosis的critic训练producer，非部署判分/自纠真值。保teacher/词面proxy、recall下降/部分F1反退、inferencehint非强制验证及全费；未核实现/复现。reader R54 Source/当前owner/原PRE通过，root授本单段+本人note，作者实际保存，reader R56 一次完整新增/直接两侧/本人note真实POST通过，窄位释放；仅行政同步既成事实，不重复Source/POST。

- `SF-2026-ARXIV-2605-23491` — Daily2026-05-26补May25；[exact-v1](https://arxiv.org/html/2605.23491v1)，2+2+3=7，CoSPlay具体接口差额深入，采用域与直接反侧见A16/A17逐字PRE。条件、全费与原路径退路近文保留；未核artifact/复现。reader必要Source/实际owner/PRE通过，root授本窄位与本人注；作者已保存，指定reader已实际重读保存正文、完整直接两侧及本人注，唯一非writer POST通过，窄位生效释放。

- `SF-2026-ARXIV-2605-15611`：[exact-v1](https://arxiv.org/html/2605.15611v1)，Daily2026-05-19补May18；III-A–E/IV-A–G/TI–II必要层由独立reader实际预读，作者消费并定点核III-C/D接口，Source/date通过，2+2+2=6。保signature与query范围/裁决分责、topK/Hhop漏因、missing非反证、同源faithfulness/伪标，TableII正文绝对值冲突不采，不授生产/OOD/净时延；未核实现/复现。

- `SF-2026-ARXIV-2610-22316` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，exact-v1 §3–4及必要A/B；保absolute priority可高排有害介入、pooled baseline不授逐项正收益、完整费用与turns反侧。独立Source见REVIEW R4.6；无运行/复现，实际非作者写后复核已通过（本日REVIEW及root接纳）。

- `SF-2026-ARXIV-2604-21950` — Daily2026-04-28补Apr27；2+1+2=5，exact-v1§3～5必要Source与局部反侧深入。无固定seed/sigma非正式检验/早停single-run/coder未入search/NEAT无MBPP/solved-count非pp边界保留；root非作者必要Source/日级日期合证及逐字PRE通过，明确executiontest并非独立holdout；作者已按单段窄lease保存正文，root非writer实际正文、完整两侧与本人注POST通过，窄lease释放；作者仅同步此注并实际读回。未核代码或复现。

- `SF-2026-ARXIV-2604-01993` — Daily2026-04-04补Apr3；[SAFE exact-v1](https://arxiv.org/html/2604.01993v1)必要§3–5/7、A5/A8，2+2+2=6。只采用learned atomic type/diagnosis/guidance与有界逐步重生差额；不授runtime KG oracle/strict grounded、flagged precision等recall、调用数或prefill cache等全费。supp_apr04_reader actual必要Source/Ch80逐字PRE通过，root授仅两body/本人注窄锁，作者实写并顺读；supp_apr04_reader已实际完整新增/局部前后邻接及本人注，nonwriter POST通过，作者状态同步实读，窄锁释放；未核代码/复现/生产SLO。

- `SF-2026-ARXIV-2610-13025` — [Evo2 exact-v1](https://arxiv.org/html/2610.13025v1) §3.1–3.3.3/Eq2–3/恢复、§4.1–4.2/4.5–4.6/T5；Daily2026-10-13，2+2+2=6，持久编辑/诊断evolver与固定executor分工缺口深入。matched execution delta、keep0/trace机制曾运行、last-applied prefix恢复再应用/启动/真实test、trainedweights控制及全部预付成本保留；不采executor自改/全局递归进步。root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核artifact/复现。

- `SF-2026-ARXIV-2602-17037` — Daily `2026-02-21`；[Wink exact-v1](https://arxiv.org/html/2602.17037v1) §3.1–3.3/§4.1–4.4/T3–6/§5；2+2+2=6，nonblocking snapshot/delivery两个时点的实际差额深入。只采用异步observer提醒接口，state/staleness为工程边界；Meta-only、triggered recovery与invocation分母、p.073及同时实验/observer成本限制近正文，不授全部任务或控制因果。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-06373` — Daily 2026-02-10；[ReBeCA exact-v1](https://arxiv.org/html/2602.06373v1) §3–4.2、§5.1–5.2/Table2、Limitations/AppA。2+2+2=6，stage-specific提案/单项与联合反退差额深入；CESR20sample最大cluster、GPT5/人工标签、randomfold ICP未授因果识别，CochranQ omnibus非每pair cause。四Qwen3/bnb4bit、50AIME局部prompting，硬件/temp/outcap未披露，未复现。root必要原源与owner写前通过，实际POST待核。

- `SF-2026-ARXIV-2603-04304`：[exact-v1](https://arxiv.org/html/2603.04304v1) §4–5、§4.3 固定比较预算消融；Daily 2026-03-06。只采用候选选择的比较预算分配，不采 gap 概率解释、图连通保证或自判 RL 的普遍质量提升。作者源/owner/邻接与实际写后检查完成；root 必要源、实际正文及邻接独立写后复核通过，未复现实验。

- `SF-2026-ARXIV-2604-22273`：[exact-v1](https://arxiv.org/html/2604.22273v1) §III–IV；Daily 2026-04-27。只吸收 ECR/EIR 与初始正确率共同决定单次修订净值、verify-first 需独立证据与额外成本的受限 stopping 分支；GSM8K/七模型、调用数不严格匹配及二态非多轮保证保留。作者已完成必要源与 Ch80/Ch84 owner 对读，root 独立 source→owner 及实际正文/邻接写后复核通过；未复现实验。

- Marco DeepResearch（verification-centric repair；Status: Experimental）: https://arxiv.org/abs/2603.28376
- Meta-TTL（learned test-time adaptation policy；Status: Experimental）: https://arxiv.org/abs/2604.00830

本章明确区分 inference-time verbal feedback 与 Part IV 的 RLHF/PPO/GRPO/DPO。论文中的任务级收益不被写成通用保证，成本与 verifier 误差一并保留。

Primary-source 入口：

- Reflexion: https://arxiv.org/abs/2303.11366
- Self-Refine: https://arxiv.org/abs/2303.17651
- ReAct: https://arxiv.org/abs/2210.03629
- AREX, 2026, `Status: Experimental`: https://arxiv.org/abs/2607.21461
- SearchAuditor, 2026, `Status: Experimental`: https://arxiv.org/abs/2608.05212
- RUPA, 2026, `Status: Experimental`: https://arxiv.org/abs/2608.16002
- Deep Search with Hierarchical Meta-Cognitive Monitoring（Status: Experimental）:
  https://arxiv.org/abs/2601.23188
- Reflective Test-Time Planning（reflection-guided parameter adaptation；Status: Experimental）:
  https://arxiv.org/abs/2602.21198

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-08671:start -->
- `SF-2026-ARXIV-2606-08671` — Daily `2026-06-08`；primary `arXiv:2606.08671v1`；Books review `books-review:SF-2026-ARXIV-2606-08671`。

  **已吸收的语义增量：** SkillHone 为 skill revision 保留 decision history、evaluation 与 rejected alternatives，使后续 agent 能解释、回退和继续演化持久技能。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08671:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11543:start -->
- `SF-2026-ARXIV-2606-11543` — Daily `2026-06-11`；primary `arXiv:2606.11543v1`；Books review `books-review:SF-2026-ARXIV-2606-11543`。

  **已吸收的语义增量：** Skill 的目录组织本身会改变资源读取与有效采用轨迹；Progressive Disclosure 必须以知识等价变体、trajectory evidence 与 verifier outcome 联合评测。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11543:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14629:start -->
- `SF-2026-ARXIV-2606-14629` — Daily `2026-06-13`；primary `arXiv:2606.14629v1`；Books review `books-review:SF-2026-ARXIV-2606-14629`。

  **已吸收的语义增量：** Self-improving VLM 的 verifier 更新必须与 policy update 分离，并用 held-out new-task slice 与 rollback gate 防止 verifier在旧任务提升时对新任务回退。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14629:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15390:start -->
- `SF-2026-ARXIV-2606-15390` — Daily `2026-06-14`；primary `arXiv:2606.15390v1`；Books review `books-review:SF-2026-ARXIV-2606-15390`。

  **已吸收的语义增量：** Skill library 应用随机 masking 估计 per-skill causal effect，并对每任务只暴露有正贡献的最小集合。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15390:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16496:start -->
- `SF-2026-ARXIV-2606-16496` — Daily `2026-06-16`；primary `arXiv:2606.16496v1`；Books review `books-review:SF-2026-ARXIV-2606-16496`。

  **已吸收的语义增量：** experience reflection 只有在 candidate lesson、held-out validation 与 promotion 分离时才是可控演进；生成的反思不能直接覆盖运行策略
<!-- daily-books-trace:SF-2026-ARXIV-2606-16496:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16523:start -->
- `SF-2026-ARXIV-2606-16523` — Daily `2026-06-16`；primary `arXiv:2606.16523v1`；Books review `books-review:SF-2026-ARXIV-2606-16523`。

  **已吸收的语义增量：** Agent skill registry 需要 lineage、executable evaluation、dependency/permission metadata 与更新治理，不能把可检索文本集合称为 living skill infrastructure
<!-- daily-books-trace:SF-2026-ARXIV-2606-16523:end -->

- `SF-2026-ARXIV-2602-03485` — Daily `2026-02-05`；[Self-Verification exact-v1](https://arxiv.org/html/2602.03485v1) §3.1–3.3、§4.1–4.2、§5.1–5.4反侧。6分具体gap深入仅采用historical non-change标签→BM25/threshold→selective suppression的控制sensor，离线看后续与部署前缀信息分开；不是correctness/confidence oracle或训练两个policy。Classifier测试标签准确≠答案正确，pool 7:3 prior与τ需校准，full-suppress反退/阈值取舍/loop与3-step cooldown、额外calls均保留，不授万能安全早停。未运行代码或复现；root已实际核§3.1–3.3/§4.1–4.2及§5.1–5.4反侧、具体owner和201行正文/183–220邻接与末注，POST通过；日级Gate待验。

- `SF-2026-ARXIV-2602-17022` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17022v1) §3.1/Algorithm1、§4.1–4.2/4.5–4.6 与A直接限制。2+2+2=6，turn-start hook/assigned recovery tool耦合差额深入；不授safer/bypass hierarchy，新增report与原handoff评价人口、有限动态案例和额外调用费用近正文。root必要source/actual owner PRE通过；作者实际正文/完整邻接已顺读，root非作者实际正文178–192/末注434 POST通过，锁释放。未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-16671` — Daily `2026-02-20`；[SPARC exact-v1](https://arxiv.org/html/2602.16671v1) §3、§4.3.2 与评价/费用反侧。2+1+2=5，具体检验义务差额深入；原路径/input/oracle/helper identity 与 compiler/ASan pass 分权，独立目标核验为工程推导，未称原实现严格 gate。对照调用预算、drop/filter 人口、mutation/人评权限与退化 assertion 反侧保留。root 必要源/实际 owner PRE 通过；root非作者实际正文/完整邻接/自身末注 POST通过，窄锁释放；未运行 artifact 或复现。

- `SF-2026-ARXIV-2602-23320` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23320v1) §3–4/B.2/B.4必要方法/反侧，2+2+2=6；trained diagnostic来源与episodic/bank分责，部分baseline反退/更高费用、监督权限与固化回退近文。fresh非旧作者独核prepared原证与actual owner，root授该窄ownership；作者实际正文/完整邻接顺读，root非作者实际正文、完整邻接及自身末注POST通过，窄锁释放。未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2602-22839` — Daily `2026-02-28`；exact-v1必要blocks28–54/63–82，2+1+2=5；独立context revision与蒸馏前遵循验证具体差额深入。final_audit非原packet作者必要原源/actual owner PRE通过，当前作者复用未变证据并实际读目标近邻，root授窄锁；正文/完整邻接及自身末注已实际顺读，root非写入者实际独读正文/完整邻接/自身末注POST通过，窄锁释放，未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-23258` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23258v1)，2+1+2=5；当前作者非原packet作者必要原源/actual owner具体差额深入，root once准入通过并授窄锁。作者实际正文/完整邻接/自身末注已順读；final_audit非原作者必要原源/actual owner独核通过，root非写入者实际正文/完整邻接/自身末注POST通过，窄锁释放；未核实现/复现，非日级。

- `SF-2026-ARXIV-2601-13217` — Daily `2026-01-22`补查；[exact-v1](https://arxiv.org/html/2601.13217v1) §4.2/5.2/6.1，2+2+2=6，具体owner差额深入。新反馈 incorporation 与旧 coverage/citation 保留分责；judge非truth，模拟反馈、预算变化、reviser仍break与引用退化近正文。root实际必要原源/owner PRE通过并授两段窄锁；作者实际正文/完整邻接顺读，root非写入者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2601-18730` — Daily `2026-01-28`补查；[exact-v1](https://arxiv.org/html/2601.18730v1)必要机制、评价与直接反侧见本日 `supplement-reviews-20261008.md` 与 `supplement-pre-resume-20261008.md`。2+2+2=6，具体owner差额受影响深入；仅采用正文最小接口与相邻失败边界，不授全性能/安全/公平保证。作者与 resume_20260128_audit 必要Source及字面PRE通过，root重授本章一段/自身末注窄锁；作者已顺读完整局部邻接与自身note，resume_20260128_audit实际POST通过，窄锁释放，非DAY。未核artifact或复现。

- `SF-2026-ARXIV-2603-11228` — Daily `2026-03-14`增量；[exact-v1](https://arxiv.org/html/2603.11228v1) §3–6。2+1+2=5，固定改写kernel/recurrence与evidence delta具体差额深入；450首句/50轮、surface非semantic fidelity、无参数更新与prompt schedule边界近正文，不将标准Markov数学作为新理论。root实际必要原源/Ch80完整owner及逐字PRE通过授两段窄锁；mar14_supplement实际写后顺读正文/完整邻接与本人note，root真实新增225/227、完整Stopping205–301及本人末注回源非writer POST通过，窄锁释放。未核artifact/复现，不授日级DAY。

- `SF-2026-ARXIV-2603-20003` — Daily `2026-03-24`补查；[exact-v1](https://arxiv.org/html/2603.20003v1)必要§2/3.1.2 C1.2及原81–95、设置59–68，2+1+2=5。仅rank检测语义与句序only修复范围的不可行动反馈反证，evidence span/可编辑维度绑定是设计推导非原实现保证；保extractor歧义、worst-of-four baseline、falsepositive主动排除/局部两例、earlystop不同与全调用/标注费用，不采90%或唯一因果/普遍faithful。未核代码或复现。

- `SF-2026-ARXIV-2603-24579` — Daily `2026-03-27`补充03-26自然日；[MARCH exact-v1](https://arxiv.org/html/2603.24579v1)§2.1–2.3/Eq2–8、§3/Tables2–6、B.3–B.5。仅采用blind re-answer与claimcoverage/strictreward收缩；保sharedpolicy、bestcheckpoint选取/eval8sample预算、B.4问题数下降；不采绝对事实/偏置消除、rewardscalar因果或生产保证，未核artifact/复现。

- `SF-2026-ARXIV-2610-13672` — Daily2026-10-13，窗10-12；[exact-v1](https://arxiv.org/html/2610.13672v1)必要位置、采用边界与actual-owner差额见[本日模型证据](../../papers/2026/10/_sources/daily-20261013/model-evidence.md)。today_models准备必要Source/逐字PRE，root独立定点Source/PRE通过后授本局部与本人末注窄锁；today_models已最小写入，root已实际顺读新增正文、完整局部邻接、diff及本人末注，nonwriter POST通过，窄锁释放，不授DAY。保正文限定与原路径，未核代码、复现或生产SLO。

- `SF-2025-ARXIV-2509-01909` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.01909v1)§3.2–3.3/4.2/4.4–4.5、5/6.1/6.3/7.2及旧beta必要域，2+1+2=5。仅策略写集不对称，不采可微/永久安全/真实retention或全能力不退，保judge同源/中文单轮/主观人口/完整训练与重生费及原策略退路；未核全附录/实现或复现。Ohm§26真实必要Source/正式评分/唯一owner与逐字PRE通过，root仅协调完整External tests段后/可行动反馈首段前本单段/独立marker/本人注；已实际保存并经Ohm§32一次真实完整新增/直接两侧/本人注POST通过，本指定窄位即时生效释放；不预整日DAY。

- `SF-2026-ARXIV-2605-15669` — Daily2026-05-19补May18；exact-v1§3/4.2/Al1/5.1–5.5/T2–3/A1–2/B1/B5–6必要、R71独核，2+2+2=6。保执行cluster与noisy-label score、5retry失败skip/有限测试非等价、selection-only baseline和独立隐藏权限/全费；不授manufacturing安全或唯一score因果，未核实现/像素/复现。

- `SF-2026-ARXIV-2605-20098` — Daily2026-05-21补May20；[exact-v1](https://arxiv.org/html/2605.20098v1)§3–9/D/G/I/J必要，2+2+2=6。仅学习score经可微semantics到确定verdict的接口，保claim-only无外证、三值threshold未校准、generator/scorer非加和与完整费用；G.1.4估计claimbase和主§4固定0.5口径冲突不补统一recipe，proceduralfaithfulness非事实proof。root R26必要Source/日期/具体owner及A21逐字PRE通过并授本单段/本人注，作者已真实保存并自读，root R27实际完整新增/两侧/本人注非writerPOST通过并释放；仅同步既成事实，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-23590` — Daily2026-05-26补May25；[Co-ReAct exact-v1](https://arxiv.org/html/2605.23590v1) §3–4/Eq1–5/T1–3/Limitations，2+2+2=6，外置step-rubric具体差额深入。排序训练与verify/single-retry不授事实/权限；保untrained反退、更多toolcalls、非等预算和prompt-only非同RL迁移。指定reader必要Source/actualowner/逐字PRE通过，root授本两段及本人注；指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-06053` — Darwin，Daily2025-09-10补Sep9；exact-v1 §2.1–2.5/Eq1–2与必要文本prompt、§3.1–3.4/Eq3/T1及§4，2+1+2=5。Bacon264首必要、作者211一次必要采用；仅本轮候选经验与跨轮对手/seed两个生命周期及变化评价人口，保净分/胜率门不闭、rawELOsoftmax、局部对照/压缩与全费；不采完整晋升recipe、PG/稳定改进/净效率或代码安全，未核图像像素/实现/运行或复现。
- `SF-2026-ARXIV-2610-25525` — Daily2026-10-21补Oct20；oct21_resume_reader R173必要Source/actual owner/完整PRE原样通过，root具名授本精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R177唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25908` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R12必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已真实保存并完整自读新增/完整直接两侧及本人注，core B-R26唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。
- `SF-2026-ANTHROPIC-FORMAL-VERIFICATION` — Daily2026-10-23，Oct22官方正文及[附录](https://www-cdn.anthropic.com/files/4zrzovbb/website/6867eadf760258fa8b42a504600cd3c036d16358.pdf)pp1–2、4–5必要域；2+2+2=6，具体有界程序证明缺口深入。三项义务、输入上界与固定内存分开，保patch后对象改变、原功能与模型/TCB边界；未采用共享比例或跨模型速度数字，未核artifact或复现。独立reader必要Source/实际owner及修正输入单位后的精确PRE通过；root已保存两段，reader实际完整新增、直接两侧与本人末注POST通过，窄位释放，不授DAY。

- `SF-2025-ARXIV-2510-12157` — Herschel，Daily2025-10-16补Oct15；[exact-v1](https://arxiv.org/html/2510.12157v1) §4/Theorem1、§5.1–5.2，由Cicero R5首必要交付，2+2+2=6。仅两类verification错误/反思频次与预算分责；保正文符号倒置、简化/无限预算和ID/OOD界，不采一般LLM保证。未核代码/复现；整体PRE、真实SAVE/自读与sole actualPOST以本日canonical实际后到层为准。

- `SF-2025-ARXIV-2510-11498`：Popper，Daily2025-10-15补Oct14，exact-v1 §2/§3.1–3.6/T1–2及旧AppA/B必要反侧，2+2+2=6。仅critic条件的轨迹接受/蒸馏与撤critic部署资格分责；保human来源冲突、valid-render非语义/安全、额外重采与全费用，不采真实单调/完全防hacking或全配置净加速。未核代码/运行复现；PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-17871` — Daily2026-06-18补Jun17；精确17871v1，消费sole§103必要3–5/限制/A/B1–3。DDPO按navigation/QA子集交替非部署oracle双agent；固定Ct KL恒等/可变Ct cardinality、均值相关非step校准，split/SR-OSR印数不补recipe。WebVLN视觉与WebWalker文本不同人口；10×3090训练/bf16/三seed与单3090 reflection8.2/8.5/13.2s非完整服务，WUPS反侧/全费保留。原5不变，未核代码/复现；sole§105完整PRE通过，实际SAVE/自读/POST仅按canonical真实层。 依sole最小修正，触发为exp(−κConf)随机概率门，非确定阈值。

- `SF-2025-ARXIV-2510-21614`：Daily2025-10-28补Oct27；exact-v1必要层、2+2+2=6，R20通过。仅当前fitness/后代潜力与谱系预算分责，保理论oracle条件、测试重叠和API全费；未核执行/实现/复现，PRE/SAVE/完整自读/solePOST据本日实际层。

- `SF-2026-ARXIV-2611-03192` — VerificationAllocation，Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.03192v1)的核心误差/Bellman定义、equal-generation命题及必要证明、E1–E6与E7直接相关反侧由`nov04_admission_calibration`实际审阅，2+1+2=5。仅采工具退化下的条件化复核分配，保继承/新生成错误分责、action不改变未来的myopic前提、尾部可免检与静态检查仍合理的边界；不采general-g真实Bayes最优、普遍四档law或真实LLM免检许可。参数校准与全部执行费用保留，未核代码/复现；root R163完整PRE后，本人仅在External tests完整段后/共context评审前按已批稿实际SAVE，实际POST待root，不预授整合或全日完成。

- `SF-2026-ARXIV-2611-02779` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02779v1)，2+2+2=6。root R195首次必要/日期/actualowner及完整稿复用，仅采固定语义target与自由物理Rep的三层证明/实际verifycompile，Capacity/TCB与完整制备费；作者不冒称重复Methods或核代码/复现，不授生产SLO。按已授一正文段+本人注真实SAVE并完整自读新增/两肩，实际POST以后到root真实记录为准，不预全日完成。

- `SF-2026-ARXIV-2611-01113` — Daily2026-11-04（Nov03BJT）；[CogRSI exact-v1](https://arxiv.org/html/2611.01113v1)，原2+2+2=6。`nov04_source_slice`首次必要实际读`slice38-2611.01113-v1.raw` §3三类evidence、§4完整reader/注册/审计、§5设置与Table1范围、§5.2–5.5/limits、D注册噪声/选择质量与controlled-reader/semantic-audit/transfer/activation必要、G.7费用；未全prompts/proofs/procedure附榜或代码复现。仅reader可覆盖错误文字策略、当前行为效用与导出规则语义分责；保单room/access/testimony与两翻译共错/漏intent、有限无反例非全域valid，573文本中86.7%只330decided而非全部、output-cap重编译deviation与模糊/空适用人口。BigToM-U只条件/配对新，scenario另一版本已在旧split；gate与pairs-as-data匹配、Main反退、少数admission仍有害、condition删除/互换及rendered反例只局部行为诊断不读内部规则。Qwen35B-A3B/FP8/thinking-off、三至六seed、同tokens SC9/最强baseline及Holm反侧保，7.3calls/1.51倍SC6 tokens与一H200 Stage1 4.3h不冒全演化/双翻译/审计总费；全部候选、重编译、pair/反例及回归均费。root实际owner完整两肩/完整稿PRE并授regex marker后、active分裂前单段及本人注；本人实际SAVE并完整新增/直接两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-09416` — Daily2025-11-14补Nov13，仅本窗扩展；exact-v1§3–6/T1–4，R34旧core去重与R64首次必要消费，2+1+2=5，仅有限行为支持/距离条件proposal-v-独立fitness差额深入。保d2–5/500Gaussian点/k3/20Mpair、4×训练数据/3.8M与arity非变量hardmask、30run/24题及局部反退/小步停滞，全离线archive与在线评价费；HW/precision/batch/全wall未披，未核图像素/代码/复现，不采函数等价/未知d保证或总体低费。PRE/窄位/SAVE/fullselfread/sole实际POST只后到层。

- `SF-2025-ARXIV-2511-06682` — Daily2025-11-12补Nov11；TSAN exact-v1 Method/Eq4–14/Alg1/全部主实验/T1–4/B1–2/C T A2必要由writer、sole R249独核，2+1+2=5，仅比较→合成→反馈/候选cache接口gap深入。认可原文本梯度比喻非数值，保Eq11-v-Alg9更新对象未闭、同RM选择/评价、TPO test-time身份、质量反退与11.78-v-9.3PFLOPs及全调用费，不采普遍净速/真实效用单调。图像素/完整case/代码/生成未核；PRE/授权SAVE/fullselfread/sole实际POST仅后到canonical真实层。

- `SF-2026-ARXIV-2607-00407` — Daily2026-07-03补Jul02；exact-v1 §2/3/5与A2/A3必要条件/短推导，2+1+2=5，sole R18 Source。仅受控结构corruption→critic→执行修订的监督差额深入；保teacher/judge非程序oracle、conditional-mean/非零score与gradient-gap前提、有限200deck/执行器及全费。未核全部附件/代码/复现，same sole完整PRE已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R24已通过、指定窄位已释放，不预日级。
- `SF-2026-ARXIV-2607-06720` — Daily2026-07-10补Jul09；原2+1+3=6，消费sole R86 exact-v1§3–6核心/正反条件与有限实验，仅早错定位/局部support/指定logit排除且不重启的搜索状态差额深入。保有界分支/错误反馈/有限history、局部prefixproxy与prefill全费，不采自然reflection自动Bayes、全RLVR动力学或全部附录proof。R89实际owner/完整PRE授唯一位，真实SAVE/selfread后actualPOST依canonical后到；未核代码/复现，不预DAY。

- `SF-2026-ARXIV-2607-12962` — Daily2026-07-16补Jul15；exact-v1仅ELF/ELW §2.1/2.2.2/Table6、§3.1/Table7–8与相关结论，2+2+2=6；只channel-matched错误内容placebo及screen-v-hidden adopted gap深入，不审全program。保40unit/R4、公tiernull非等效或全repair无效、Ollama/4bitTransformers与全费；未核audit实现/代码或复现。R70标准必要及R71实际owner/逐文PRE通过，作者按授权窄位SAVE并自读，actualPOST待同root。

- `SF-2025-ARXIV-2512-05965` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR58 exact-v1§3–5/T1–6标准必要充分层；仅Thinker外环/Editor每轮原图重生成与训练轨迹消费gap深入。保Eq3时点不拼recipe、筛后非自然单调/分项反退与全费，无expert数学上界/唯一CoT因果；未全图像附件/实现复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-12337` — Daily2025-12-17补Dec16，事前2+1+2=5；soleR79 exact-v1 Method/Alg1/MBSC/Experiments T1–5标准层复用，仅learned early-submit-v双诊断改prompt人口差额深入。保11中英IE/五extractor/四4090、未训checker反退、round/CheckNeg空集口径与全部造数/训练/调用费；不采任意LLM即插即用、完整性或无传播保证，未核实现/复现。PRE/SAVE/fullselfread/actualPOST按本日后到实际层。

- `SF-2025-ARXIV-2512-13323` — Daily2025-12-17补Dec16，事前2+1+2=5；soleR71方法定义/R82 exact-v1§2/4–7/T5–9必要标准复用，仅失败簇→人工规则→局部-v全人口接受差额深入。保TATQA选后215表497题/Qwen3-4B q4_K_M、同集适应/EM漏分母、V4/V5谱系与p值/N冲突、V6/V7全局反退及全部费；不采自动rootcause/未见泛化、唯一recipe或一般数学财务规则，未核代码/复现。PRE/SAVE/fullselfread/actualPOST按后到实际层。

- `SF-2025-ARXIV-2512-12218` — Daily2025-12-17补Dec16，事前2+1+2=5；soleR55 exact-v1§3–7/Limit/B/D1–2/E必要标准复用，writer实际§4，仅图像描述firstperceptionerror→重描述与suffix重生gap深入。保300MMEvalPro/两人/Claude4派生gold/1200检测500tune、Qwen72B detector UPR8.4→2.1但acc35→32/selfcheck反退、每错误3retry非整题上限及全部费；不采无害/真因果/全模型净速，未核像素/代码复现，PRE/SAVE/selfread/actualPOST依实际。

- `SF-2026-ARXIV-2611-19037`，Daily2026-11-18窗Nov17；exact-v1§3/4.1–3/5.5/6.2–6.6/7标准必要，2+2+2=6，仅best-so-far已见结果-v有限探索机会差额深入。保shared cachedfrontier/8seed固定split、critic-proposer同call/随机arm非语义placebo、q(m−1)>β仅条件必要、budget与frontier同变、detector特征权限/未来roundgate与平均noninferiority非逐tasksafe、全部费用；不授开放搜索同风险或无损恢复，未核代码/复现。主锚S3.SS2已actualHTML ID确认；PRE/SAVE/POST依实际。
- `SF-2025-ARXIV-2512-16848` — Daily2025-12-20补Dec19；2+2+2=6，R90 exact-v1§3–6/C/D2；只 reset trial 的 later reward→反思训练，部署无梯度/状态权限。保 Qwen3-4B/N3×G8 对 G24 非等 wall，约2×训练、MineSweeper/Webshop单次反退、Webshop 原轨迹略胜双载荷，费用与硬件/精度未披；不采真实交易或自治。
