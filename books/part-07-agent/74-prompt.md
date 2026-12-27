# 第74章 Prompt

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-PROMPT`
**Legacy Chapter:** Ch70
**Status:** 本版定稿

**Roadmap Intent:** Prompt 是 LLM 时代的新接口，也是软程序。

## 本章要回答的问题

Prompt 为什么能在不更新参数的情况下改变模型行为？把它称为“软程序”成立到什么程度？为什么更长、更强硬的 system prompt 不能代替权限、安全和业务校验？

本章的核心判断是：**Prompt 是送入模型条件分布的版本化运行时输入。它可以描述任务、提供示例、约束输出并暴露工具，但执行语义由概率模型、上下文和外部控制面共同决定，因此不是具有确定语义的传统程序。**

[第 73 章](../part-06-ai-infrastructure/73-production-best-practice.md)建立了发布、证据与恢复的外部控制面。这里换一个检验对象：在一个贯穿本 Part 的设计例中，用户要求“依据最新且获准读取的内部资料，只更新工单 T-42 的处置说明”。一句话指明了任务，却没有提供现行资料、当前工单版本或实际写权限。先看 Prompt 怎样表达这些要求，再看后面的章节怎样分别取得证据、核验授权和确认提交。例子只用于推演设计，不连接或修改真实工单。

主线是[条件分布](#prompt-改变的是条件不是参数)、[指令与输出契约](#instructionexample-与-schema)、[澄清](#先补齐需求再调整表达)和[信任边界](#prompt-injection-为什么不能仅靠-prompt-修复)。拿到可审阅的提议之后，再读表示替代和版本优化，比较它们能改善哪种行为、引入哪些新成本。

## Prompt 改变的是条件，不是参数

Decoder-only 模型在每一步计算：

```text
p(token_t | token_<t, theta)
```

`theta` 是训练后的参数，Prompt 成为 `token_<t` 的一部分。更换 Prompt 会改变条件分布，却没有发生 gradient update。GPT-3 展示的 zero/one/few-shot in-context learning 属于这一层，不应被描述成模型在运行时“学会并永久保存”了新知识。

Prompt 的效果依赖模型、tokenizer、chat template、上下文位置和 decoding settings。脱离这些条件讨论“万能提示词”没有稳定意义。

若输入为`x`、回答为`y`，整段生成概率可写作`p(y|x,θ)=∏ₜp(yₜ|x,y<ₜ,θ)`。更换x会改变本次前向的表示、注意力读取和每步候选概率，而不是改变θ。前文的“参数没更新”因此不等于“内部状态没变”；它指这次条件化不自动成为下一次空白调用仍保有的长期知识。

## 从字符串到结构化接口

真实 Agent prompt 通常由多种来源组装：

```text
system policy and role
+ developer/application instructions
+ user request
+ conversation state
+ retrieved data
+ tool schemas and results
+ output schema
```

这些片段的作用和权威不同。用户消息给出任务意图，但不能单凭其中的声明确认身份或资源权限；网页、文档和工具返回的载荷可能提供事实线索，其内嵌文字却不因此成为可执行指令。把它们串进同一个文本，不会自动保留这些区别。

应用应保留 segment source、trust label 和 version，使用 message roles、typed fields、quoting/delimiters 与 constrained output 来减少歧义。结构能降低风险，不能证明模型永不越界。

输入还可以显式声明本次要解释哪个片段，而不让所有邻接文字默认取得同等执行地位。[LLMON的受限分支](https://arxiv.org/html/2610.38120v1#S3)将六个reserved delimiter重新映射到结构角色，以identifier引用input中的执行对象，未引用的distractor仍作data；这不是扩词表，也不是用input pointer决定instruction/system的权威。指针只组织模型的输入绑定，不能授予对应内容原本没有的权限，模型外仍要核source、scope与effect。实际配方同时包含全参SFT、五阶段GRPO与末DPO，不能把结果唯一归于notation；Granite单family的3B/8B实验有capability/math反退，direct、多turn与Agent攻击仍有残余。结构构造、训练、加长context与行为/安全回归均付费，context增量不等实测latency；绑定或质量失配时保原roles/typed fields、显式数据引用与外部执行器，不把learned delimiter当硬parser或权限保证。<!-- source-family:SF-2026-ARXIV-2610-38120 -->

角色字段、文字标签与最终位置还应分开测试，不能把其中一个的胜率当作抽象优先级的实现。[一个受控冲突研究](https://arxiv.org/html/2610.33201v1)固定指令文字，分别移动消息边界、任务行和system/developer或user载体；同一句operator文字换到真实高层role后，工具任务中的遵从反而可能下降，但chat template同时改变它与工具定义的相对位置，因此这不是纯role因果或后置策略更安全的证明。两条指令的胜负也不能唯一预测三条以上的冲突。应版本化实际序列化结果，并分别保留decided、拒绝/无行动和截断等人口；短英文合成指令、有限label与不同serving/sampling配置不授部署层级保证。对照与重复运行计费，变体收益不稳时保留已验布局和明确澄清，真正的优先级与副作用仍由模型外执行器强制，而不是继续叠加文字tiers。<!-- source-family:SF-2026-ARXIV-2610-33201 -->

## Prompt 作为软程序

Prompt 与程序有相似之处：

- 描述目标和约束；
- 提供 examples 作为 demonstrations；
- 定义输入输出 contract；
- 选择可用 tools；
- 改变控制流倾向。

差异更关键：

| 传统程序 | Prompt |
| --- | --- |
| 语义由语言/实现定义 | 语义由模型分布经验性实现 |
| 相同输入通常确定 | sampling、runtime 与模型版本会改变结果 |
| type error 可明确拒绝 | 自然语言约束可能被部分遵循 |
| 权限由执行环境强制 | 文本只能表达意图，不能授予安全权限 |

因此 Prompt 适合表达 task policy，不适合成为唯一 enforcement point。

## Instruction、Example 与 Schema

三类内容作用不同：

**Instruction** 说明要做什么、何时停止和不可做什么。

**Examples** 通过上下文展示输入到输出的模式。示例质量、顺序和覆盖范围都会影响结果，也可能把偶然格式变成模型模仿对象。

**Schema** 缩小可接受输出空间。JSON Schema、grammar 或 enum constrained decoding 能保证部分句法，却不能保证字段事实正确、参数被授权或业务操作安全。

在工单例中，instruction 指定界限：只提议修改处置说明，缺少依据就指出缺项；example 可以展示“不能确定哪个版本有效”时该如何停下；schema 可以区分“拟议修改”和“需要补证”两类输出，并要求改动提议附来源引用。即使输出四平八稳地填了工单号、说明和文档版本，仍可能引用了过期条款。此时要回查来源，不是再加一条例子；即使条款正确，Schema 也不能替调用者获取写权限。

一个稳健接口将三者分离，并在模型外验证：

```text
model output
→ parse
→ schema validation
→ semantic/business validation
→ authorization
→ execution or rejection
```

如果加了示例以后，更多工单被正确分到“需要补证”，模型用到的是判据，还是终于看懂了输入格式？先只测分类，拿 T-42 这样缺少现行资料的请求和资料齐全的请求做留出题。固定模型、指令、输出约束和解码设置，逐题比较三种输入：不给示例、给正确配对的示例、保留同样的示例文本与排版但从两个合法标签中独立随机抽取每条的标签。再单独改一次格式：保留正确配对、文字和顺序，只把示例里的分栏改成行内分隔。把输出能否解析和分类是否正确分开计，错判为可以提议修改的缺证工单也要单列。

若随机标签组仍优于无示例组，能断言模型学会了新映射吗？工单用语、排版和允许使用的标签集合都没变，但随机抽取可能改变各标签出现的次数，甚至让某个标签在示例里一次也不出现。仅凭这组比较，既不能确认模型学会了映射，也不能把改善全归给格式。[Min 等在分类和选择题上的对照（§4）](https://aclanthology.org/2022.emnlp-main.759.pdf)中，打乱输入与标签的对应后，许多设置仍保留了收益；这不意味着真实工单可以随意标注。

要单测[当前请求里的映射](../part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口)，把两类改叫临时代号 `K7`、`M2`，指令只说明判断标准，不透露代号含义。先让所有示例一致地用 `K7` 表示缺证、`M2` 表示齐备，再把两者整体对调。T-42 的材料没变，正确输出却应从 `K7` 变为 `M2`。两次都答对才显示它在这道题上跟随了当次约定；只会填合法代号，连这一点都不能确认。

即使示例集合不变，排列也应作为独立的开发变量：先固定同一批示例，比较若干排列；再在固定参考排列下更换集合，避免把选样与排序的波动混成一个收益。[一项受控 ICL 对照](https://arxiv.org/html/2511.09700v1#S3)显示两者可有相近量级，并可在开发集上搜索排列后到独立测试集验收；这不表示二者统计独立，也不把有限候选中的最好结果变成全排列最优。好的排列仍依赖任务人口，原跨数学数据集转移回落至随机平均，不能把某次开发集赢家固化为通用 prompt 模板。候选调用、开发标签与最终较长输入均付费；任务、示例或模型版本变化后应重新回归，收益不稳时保留简单固定或随机顺序，而不是以搜索过的最好分数代替独立验收。 还要在每个固定排列内重复采样：如果同一顺序下的波动就能解释两次差异，暂不能归因于次序。若变的只是字段能否解析，把格式通过率与判据是否正确分开统计。

<!-- source-family:SF-2025-ARXIV-2511-09700 -->

示例数量也应作为待验预算，而不是越多越好的容量旋钮：在同一模型、标签协议与选择方法下，分别比较少量和更多示例的任务结果，并把宏平均与按类频率加权的指标分开。[受限需求分类对照](https://arxiv.org/html/2509.13196v1#S4)中，部分模型随示例增加而退步，另一些模型或指标仍改善，因此不能把某个最优数量、8B门槛或TF-IDF选择推广成通用规则。示例检索、数量搜索和更长输入都付费；转折点、标签或模型版本改变时，重新做独立回归，保留短固定示例与原选择器，不用更多上下文代替目标任务验收。
<!-- source-family:SF-2025-ARXIV-2509-13196 -->

示范预算还可先按候选类别分配，而不从全label空间均匀取例：用一个已校准的小分类器给当前输入形成候选集合，再只给集合内每类少量示例；集合只有一类时可跳过LLM。[CICLe的受限新对照](https://arxiv.org/html/2512.05732v1#S3)把集合生产、示例选择和最终分类分开，集合的边际覆盖不等最终答案正确率、每类保证或单元素人口的条件可靠性。候选漏类后LLM无法靠缩短prompt补回支持，示例次序与选择也可能贡献收益；DBpedia反退及部分更少shots却更长prompt，说明类数不是完整token或费用代理。应绑定base/校准拆分、label映射、集合规则、例库/顺序及最终parser，另验漏类、singleton和各数据量人口；base训练、校准、检索及全部LLM输入输出都计费。覆盖或最终质量失配时，保全类/固定少量示例、原检索器与独立标签验收，不由95%集合覆盖或少调用签发最终95%正确和净服务节省。
<!-- source-family:SF-2025-ARXIV-2512-05732 -->

固定示例数与候选label集合后，检索坐标本身还可消费已标support：先计算每类示例embedding的均值，再把各候选向它自己的类中心插值；未知query没有gold label，只向各类中心的等权均值插值，再在新坐标中取近邻。[TopK-SD的受限分支](https://arxiv.org/html/2512.12175v1#Sx4.SSx4)改变的是哪些原示例进入prompt，不是生成新示范文本、观察到query答案或更新LLM参数。类中心相近与所选label更一致，都不保证当前答案正确；类不平衡、空类、混合系数与encoder变化会改变选择人口，应将support/标签、中心、两侧变换、索引及最终示例次序共同冻结。其label-propagation解释依赖受限平滑与latent-concept假设，不认证任意预训Transformer都精确执行该算法；逐数据选择最佳系数又不等独立测试泛化。有限分类对照有任务反退，额外rerank收益也小；全部编码/中心与索引构建、选参、检索及长prompt生成均计费。标签支持、坐标或真实质量失配时，保原相似检索、少量可信固定示例与独立答案验收，不由合成embedding、更集中label或冻结参数批准真标签、普遍迁移和净降本。<!-- source-family:SF-2025-ARXIV-2512-12175 -->

固定示例数之后，还要决定几条示例是否提供互补信息，而不只分别像当前query。一条[受限主题覆盖分支](https://arxiv.org/html/2509.12451v1#S3)先为训练候选标主题并学习覆盖预测器，再用有标签候选上的zero-shot正确率形成模型知识proxy，逐次选择能补当前主题缺口的示例；这让标签制备、候选池和模型版本成为选择器身份。预测topic不是完整语义集合，正确率加权也不是内部知识真值，累计mean-embedding的增量不保证非负，知识为零时的归一化更不能默补成可靠规则。应以独立任务结果验收选择而非只看coverage分数，并计GPT标注、全池zero-shot、预测器训练、超参搜索与最终输入费用；有限分类对照中的检索阶段提速不代表全链更便宜。主题代理、模型版本或任务回归失配时，保留相似检索、随机/固定示例和较短prompt，不以覆盖更广替代真实答案验收。
<!-- source-family:SF-2025-ARXIV-2509-12451 -->

示例本题答对，还不等它适合教下一题。可以先让同一批候选轨迹分别作为其他题的示例，以后续解题效用选择可复用轨迹，而不只按原题reward排序。[CodeAdapt的受限分支](https://arxiv.org/html/2510.20909v1#S3)因此把单题正确、跨题teaching utility和最终任务质量分开；相同base但不同版本的生成器与learner不构成完全同模型对照，数学切片也存在原reward排序更好。效用依赖下游任务人口、示例顺序与consumer版本，不能固化为轨迹本身的永久质量。全候选/失败重试、跨题验证、工具和最终prompt都计费；少输出token不等整条选择更便宜。跨题收益或全费不稳时，保留原题reward、固定少量示例、相似检索与独立答案verifier，不由正确轨迹批准通用教学价值。

<!-- source-family:SF-2025-ARXIV-2510-20909 -->

新任务没有足量已标示例时，示例选择还可以先生产一个受限目标bank，而不直接把源任务的label空间当作目标答案：分别在源/目标样本图上聚合邻域，按原表示及结构代理选源示例，由LLM为少量目标seed给伪标签，再让图上的小模型推断剩余目标标签，最后从目标bank选例供冻结LLM读取。[受限跨任务分支](https://arxiv.org/html/2510.24528v1)将跨task提名、目标伪标传播和最终ICL分成三份消费者；多选题另以query–choice节点表示候选，区别同题与跨题边，避免只把选项编号当跨题语义。图相近、随机GNN视角及传播一致都不是答案真值，seed错误与错误邻接可能共同放大；源/目标池、类名/选项映射、encoder/图快照和派生标签lineage须一起保存。

同题choice节点的互斥约束也不自动成立：原MEC负inner乘积的最小化方向与降低相似的文字相反，未澄清前不补成可执行全配方，更不能把argmax读出等同已学到真实互斥。少量LLM伪seed与相同数量gold seed是不同支持，预先选定最佳源任务也不是对任意新任务自动选源；部分完整流程不及仅GraphSim或其他基线，调用数下降仍可伴更高费用。全部source/target编码、近邻图/随机聚合、seed调用、小模型训练/传播、最终检索/ICL和独立目标标签核验均计费，读到整目标无标签池亦须明示transductive权限。源任务、图或标签支持失配时，保少量可信target示例、直接有限伪标/人工核验与原跨task检索，不由伪标规模、相似图或少调用批准全域迁移、真标签与净效率。

<!-- source-family:SF-2025-ARXIV-2510-24528 -->

示例还可能只监督单个skill，而目标要求未知的skill组合；此时多给单skill示例不保证能辨识组合接口，甚至会把学习规则推向错误组合。可将单步identity显式交给learner，分别检验单skill准确率与未见组合的结果。[受限skill-composition分析](https://arxiv.org/html/2510.22993v1)在有限假设类、特定分布可辨识与存在学习规则的条件下给出这种区别，不证明真实Transformer会执行该规则，也不把某个logarithmic示例关系搬成通用ICL定律。小模型对照仍受任务与训练人口限制，step提示还改变输入信息和长度；示例制备、结构标注、组合验证与完整推理均付费。组合identity不可得、语义或净收益不稳时，保留少量完整任务示例、原选择器与独立终局核验，不从单skill学会或更多examples批准任意组合能力。
<!-- source-family:SF-2025-ARXIV-2510-22993 -->

句法可解析之后，语义任务还可以先拆成邻接的分类问题，再由模型外代码选择哪些结果交给消费者。直接要求“发现问题但不要报告某类问题”在类别接近时容易混淆；可把每类的短定义写成输出字段里的yes/no问句，紧邻其后要求原文片段与解释，再按预先确定的类别字段过滤，而不让模型一边判断一边自行决定省略标准。[受限代码—文档对照](https://arxiv.org/html/2511.00215v1#S3)用这条接口区分承诺未实现、直接矛盾和正常的抽象省略；详细实现未在高层文档逐项出现，并不自动构成错误。这里的schema不只限定句法，也组织局部判断的上下文，但不证明模型真的执行了可见推理或已理解完整程序。

外部过滤只能保证按字段执行既定选择，不能纠正模型把同一问题放错类别、重复报告或缺少callee上下文的判断；字段问句本身含糊时，正常省略仍可能混进保留桶。应分别保存原输出、类别定义、解析失败与被删项，在独立标注中同时检查误报和漏报，不能从报警更少推断更准确，解析失败也不应自动取得“无问题”的资格。类别制备、全部生成/失败重试、外部筛选、人工或可执行语义核验及更换消费者后的回归均付费；类别无法清楚区分、支持不完整或净收益不合时，保留原片段、显式Unknown与人工/专用检查，不让低flag率、JSON合法或流畅解释取得事实和执行授权。
<!-- source-family:SF-2025-ARXIV-2511-00215 -->

目标种类还可以分到多个独立调用，而不只在同一输出内分字段：给定相同classes/properties，可一次要求五类axiom，也可按type分别生成再聚合。[受限ontology抽取比较](https://arxiv.org/html/2512.05594v1#S4)改变每次输出支持和调用预算；拆分的局部recall收益伴precision下降，更多shot亦非单调，不能把“分得更细”当普遍改进。严格gold集合未含完整逻辑closure，未匹配不总等逻辑无效；九个公开ontology、十二模型与三次重复仅支持该人口，闭源参数估计不能充作规模因果。应保输入schema、type拆分、示例、聚合/去重与gold口径，计全部调用、示例和独立逻辑核验；支持、precision或净费用不合时保单次生成、较窄type与可信规则/人工校验，不由分型输出或更高recall批准完整知识和逻辑真值。
<!-- source-family:SF-2025-ARXIV-2512-05594 -->

## 先补齐需求，再调整表达

指令、示例和schema明确以后，仍可能缺少决定答案所需的信息。澄清要补规格，个性化只应改变获准的呈现；下面将这两类条件分开，避免把动作自信或某个persona标签当成已理解用户真实目标。

Prompt控制的对象也可以是如何向用户补齐信息，而不只怎样组织最终回答：当完整需求由用户持有、Agent只收到模糊版本时，可以让它在短文本澄清和结构化表单之间选择，并用已完成交互的轨迹修订这份选择指令。[受限沟通对照](https://arxiv.org/html/2606.14314v1#S3)中，开放两条channel并不总优于单路，针对任务完成度选出的prompt不保证披露成本代理与persona合规同时改善。应把policy文本、工具catalog、表单渲染、用户可释放信息及模拟回应规则一起版本化，分别验任务结果、信息获取和成功条件下的偏好分母；模拟用户的敏感性标签不是实际隐私代价或墙钟。搜索中保存的验证集best数值单调，也不认证重跑质量或独立test单调。全部patch、失败rollout、重复选择、UI/VLM与执行费用都计入，规则、真实用户或净收益不可靠时保留单一澄清路径、原prompt和独立用户/任务验收，不让较高模拟完成分扩大信息索取或执行授权。
<!-- source-family:SF-2026-ARXIV-2606-14314 -->

决定是否澄清，还应把“请求缺少哪项决定性信息”与“给定当前解释后，对拟议动作有多自信”分开。一个动作在模型选定的解释下很确定，仍可能没有获得用户真实目标；反过来，动作自信低也未必能靠用户补充属性解决。[受限问询对照](https://arxiv.org/html/2606.19559v1#S3)先输出请求欠规格信号，再生成动作与动作confidence，把前者交给澄清路由，后者留作行为诊断；同一API call生成多个字段不等一次物理forward，自报数值也不是已校准的用户意图概率。应保存原请求、已知/缺失约束、实际提问与返回信息、动作及独立任务结果，分别验澄清触发与任务完成。人工删除信息后询问即揭完整原目标的协议，不能替代自然用户反馈；较高clarification F1仍可伴更低任务成功，阈值、额外解释和历史长度也改变质量及费用。解释、上下文、询问与执行回归均计费；信号或净收益失配时保明确缺字段规则、原已验澄清channel与人工确认，不让动作自信、更多字段或一个聚合分自动批准理解正确和执行授权。<!-- source-family:SF-2026-ARXIV-2606-19559 -->

问什么还取决于得到的答复是否能改善下游任务。[STaR-GATE](https://arxiv.org/html/2403.19154v1#S3)在离线模拟中把隐藏偏好给扮演用户的一侧和生成参考答案的 Oracle，不给提问模型；冻结的初始模型给每条对话后的参考答案打条件似然分，筛出的问答轨迹与模型生成的最终回复一起用于微调。这个训练信号奖励的是对指定答案有用的对话，不等同于问句能消除最多不确定性，更不赋予系统代用户确认规格的权力。它要付模拟、参考答案和筛轨迹的成本；作者更换用户模拟器后优势减弱，不能推出现实用户更满意、更快或愿意多披露信息。没有可信参考时，依任务规格问明确缺项并让用户确认，仍是可验证的基线。<!-- source-family:SF-2024-ARXIV-2403-19154 -->

若任务已列出需要补齐的属性，则可显式记录这次回答改变了哪份规格belief，而不只奖励问了更多问题：先为有限属性声明prior，在条件独立近似下分解不确定性；parser把已回答属性收紧为hard约束，以新解属性原entropy之和给问句候选分配credit。[Nous的通用问询分支](https://arxiv.org/html/2510.27410v1#S3)把提问、解析与规格消费分开，熵下降只是这份模型内状态的进展，不证明真实用户意图、解析正确或已足以行动。期望信息增益与期望posteriorKL的关系也不使每个答案点态同值；语料prior、属性依赖/未知项、parser、回答来源和更新前后状态须共同保存，冲突或用户改意不能由delta覆盖掉。问句policy可另经离线候选训练，但这不是Prompt在部署时更新参数，固定reference比率/clip也不自动构成onpolicy或硬trustregion证书。分别验信息获取、总轮数、最终规格和独立真实任务，较高IG仍可更多轮、部分输出更差，模拟Oracle与重新训练的迁移不代自然用户/零样本保证。全部属性/标注、候选生成与训练、每轮解析/提问、下游消费和独立回归都付费；belief支持、解析或净收益不合时，保明确缺字段规则、较窄逐项问询与用户确认，不由低entropy或更完整slot表批准理解正确、信息索取权限与真实执行。
<!-- source-family:SF-2025-ARXIV-2510-27410 -->

### 偏好与自报状态不等于事实条件

角色提示的行为影响还可通过显式mediator检验，而不只比较回答风格：让模型按persona回答inventory，再用人工声明的正负映射产生heuristic weights，交外部engine枚举合法动作并随机选择。[PERIL的有限对照](https://arxiv.org/html/2512.06867v1#S3)中，LLM仅开局生成这些固定weights，不逐turn推理或适应，因此成绩变化属于提示、映射和规则consumer的共同结果，不证明模型具有该人格或更强内在策略。Inventory可使feature-performance更相关，却可能比直接产weight的跨run排序更不稳；均值配平也不控制两路映射的幅度/分布，未闭的ratio-cap公式不作量尺。全部persona标注/选择、问卷人工/模型、规则与比赛/次序及独立行为回归都付费，固定两人地图不授真人或任意多人任务。角色、映射或实际行为不合时，保原人工heuristics、无persona基线与可核执行规则，不由可读人格标签、facevalidity或一项相关性批准真实心理、因果策略和运行权限。<!-- source-family:SF-2025-ARXIV-2512-06867 -->

身份信息还需按任务语义分责，而不是一律删除或一律个性化。年龄、性别等显式线索有时是问题不可缺的条件，有时只是改变生成倾向的无关输入；一个受限分支先定位这些片段，再以“移除后是否丢失解题信息”的反事实问题提出 relevance 判断，仅对被判为无关的片段做 neutralization，生成语义核心答案。若需要面向不同读者调整表达，再在核心之后做 style-only 改写并核查内容保持，核查失败回退核心。这个顺序把任务必要信息与呈现偏好分开，却不赋予判断器删除事实的权限：相关性与内容保持都只是可能出错的模型 proposal，不确定时保留原条件或先澄清。<!-- source-family:SF-2026-ARXIV-2601-09141 -->

定位、反事实判定、改写和核查增加模型调用与维护成本；隐式身份线索也可能来自语境而非可识别词片段。有限英文任务与三个模型的实验中，作者既观察到关键身份误删、无关身份误留，也有任务准确率退步；500 条单任务人工核查的高一致率不构成公平或安全保证。身份仍可由 probe 读出，更不能据此认定生成偏差只来自某个阶段或唯一方向。上线需分开验收任务信息留存、答案质量与表达变化，失败时保留未经改写的请求和普通生成路径，而不把 neutral core 当作普遍无偏答案。

表达偏好还可以从一段角色描述变成独立、可复用的结构化输入：让一个teacher按约定维度为persona提出数值profile，再把原persona或其聚合profile交给冻结的生成模型。这分开了偏好表示的生产者与文本消费者，不更新消费者参数，也不使0–100的标签成为真实心理特征或可校准概率。[PILOT的受限对照](https://arxiv.org/html/2509.15447v1)中，同一数值接口能改变风格聚类，但profile通常由一组persona平均而来，组内个体差异可能被抹平；结构化提示还额外要求分析/解释，因此不能把全部变化归因于schema本身。内容与persona分组纯度应分开测，较短回复或更高词汇比率不证明更丰富的n-gram，人评未显著也不表示质量等价。Teacher、维度定义、聚合成员与规则、生成器和实际提示应共同版本化，制备/聚合、额外分析、全部生成与独立内容/个体偏好回归都付费；偏好失真、事实变化或预算不值时，保留原persona、简单style-only提示或无个性化路径，不让画像替任务信息或权限签字。

<!-- source-family:SF-2025-ARXIV-2509-15447 -->

提示中还可显式列出命题、当前强度与愿意改动的档位，让模型在讨论后重新报告这些值，而不把它们当用户规格或已观测的内部概率。[Belief boxes的受限分支](https://arxiv.org/html/2512.06573v1#S3)控制的是输入声明和自报接口；拟合数值更新式不是executor强制的状态转移，也不证明强度五档等距、输出有界或内在信念已被识别。应把原命题/模板、完整历史和speaker次序、报告值、实际答案语义与外部gold分开保存：数字更易改变可同时朝正确与错误方向，更多peer又增加消息和重复论点，不能只归人数因果。有限模型中方向与单调性并不一致，从相关round输出训练小predictor亦不认证新题/新对话泛化。所有历史重注入、多peer/round、自评与标签/预测器训练及独立语义/准确率回归都付费。强度语义、历史支持或真实判断不合时，保固定可信提示、原命题与独立事实核验，必要时不改判断，不由open-minded名称或自报delta批准真信念恢复、普遍更准确和真人说服能力。
<!-- source-family:SF-2025-ARXIV-2512-06573 -->

### 组合后的行为要重新验收

把彼此独立的任务合进同一 prompt，也不是只节省重复说明的无害 batching：模型可能在 context 远未填满时缩短每项推理，而单独可答对的长推理任务可能更易退化。这里应同时测单题与组合后的逐题质量、实际推理/答案 tokens、截断和解析，不能用容量够或孤立准确率预测组合可靠性。[有限同类任务对照](https://arxiv.org/html/2610.27190v1#S3)支持按 model-specific fragility 选择小或大 composition，而非固定打包数；但 tag 归因与强制截断仍有测量差异，预算缩短的成因未明，也未实测混域依赖任务或长程 Agent。目标任务反复预采样才得到的 fragility 不是线上免费信息，held-out 预测器的节约也更小且局部退步；probe、表示/拟合与全部生成均计费，少 output tokens 不等低总时延。估计不稳、任务互依或质量回归时，保留逐题调用、较小语义批和独立验收，不把它与 GPU 请求 batch 合并，亦不由平均预算门签发逐题正确。<!-- source-family:SF-2026-ARXIV-2610-27190 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-26356:start -->
把工单分类和回复润色放在一次调用里，可以省去第二次传递材料，还能共享上下文。但现在只改“回复要热情”这一条，也得重新检查“是否需要补证”。丢掉的是只验改动模块就能独立上线的把握。

命名为不同文件或用标题分段，生成时仍可能同时读到多个模块；没有程序语言那样自动成立的词法作用域。[Instruction Bleed的受限协议](https://arxiv.org/html/2606.26356v1#S3)固定关注任务，只改非关注模块的内容、体积或格式，再比较配对行为和最终决策。在作者的岗位评估任务里，只有内容扰动检出配对效应，分数移动却没有一次翻转最终建议。只测最终类别会漏掉这种变化；这支持检查局部编辑的跨模块影响，不证明每次加长都会退化，也不由分数移动推出真实决策已改变。

若误分工单代价高，可由第一轮只读分类材料并提交类别，第二轮只接收获准字段来润色，不得回写第一轮判定。这样切断了润色提示对分类输入的影响，却多一次调用，还可能丢掉未传递的语境。这是工程选择，不是该实验验证的隔离保证。低风险固定短prompt仍可保留，关键规则则由外部检查执行，不能把delimiter当安全边界。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-26356:end -->

符号载荷也可以只作为模型的推理输入，而没有独立执行的solver：先把原fact写成含subject、object与起止时间的关系，按问题和区间挑候选，再让LLM在分段prompt内推断、自检和提出abductive修订。[NeSTR的受限时序QA分支](https://arxiv.org/html/2512.07218v1)测试这条表示/提示链，不因输出predicate或verification标签就获得形式证明。Interval overlap不表达全部先后/覆盖语义，修订缺事件或日期误读只是假设，不能自动加入事实支持。TimeQA/TempReason少数模型对照中symbolic-only或无某组件也会更好，多轮抽取/自检/反思/重答均费；时间语义、原fact或净质量不足时，保原文时间、Unknown和可信逻辑/人工核验，不用更规整的过程文本批准temporal soundness或真实行动。
<!-- source-family:SF-2025-ARXIV-2512-07218 -->

## Chain of Thought 的边界

Chain-of-Thought demonstrations 在特定模型和任务上可改善多步推理，这是经验结论，不是模型一定暴露真实内部因果过程的证明。

生产系统更应关心可验证 intermediate state：计划节点、tool arguments、retrieved evidence、test result。隐藏或压缩自由文本 reasoning，可以降低泄露、成本和脆弱依赖；不能把一段流畅解释当作正确性证据。

压缩也可以只改变中间计算的表达，而保留面向人的答案：先按问题选择数学符号、命题表达或伪代码，用较短表示完成推理，再另一次调用展开解释。[双密度提示的受限比较](https://arxiv.org/html/2512.15358v1#S4)支持这条接口分支，不证明它保留固定比例的真实计算信息，更不把符号更密当答案更正确。分类错误、压缩丢条件和展开时新增事实都会传播到结果；应同时核最终任务、完整输入输出token及分类/展开的全部调用时延。原表中更短token的方案并非在所有基线前都更快，适配/选参和可读性回归也付费。没有稳定符号结构、错误难验证或总费用不合时，保留普通CoT、较少压缩与独立结果检查，不从简短轨迹签发忠实性或通用加速。
<!-- source-family:SF-2025-ARXIV-2512-15358 -->

## Prompt Injection 为什么不能仅靠 Prompt 修复

Indirect prompt injection 把恶意指令放入网页、邮件或检索文档。模型收到的 token 同时包含应用指令与攻击内容，而模型并没有传统安全内核来强制 trust hierarchy。

有效防线在模型外：

- 最小化可见 data 和 tools；
- 将 untrusted content 标记并隔离；
- tool call 做 typed validation 与 authorization；
- 高风险 action 要 confirmation；
- 限制 egress、scope、step 与 budget；
- 记录 policy decision 和 side effect。

“忽略所有恶意指令”可以是提示，但不是 security boundary。

## 条件的其他表示：输入重读、激活与参数侧近似

明确权限边界后，再问条件是否必须每次都以原文出现。重复输入改变本次可见关系；向量或参数侧patch则改变条件被消费的位置，并引入坐标、拟合与迁移责任。它们是有条件的替代分支，不是文本越少就必然等价或更便宜。

内部干预还可以被近似成输入条件：先在给定prompt上施加内部steering，取得选定层与chat-template位置的目标activation，再在离散输入空间搜索一段前缀或后缀，使未加hook的模型近似这些状态；部署时消费的是文本条件，而非持续注入向量。[ActGCG的受限对照](https://arxiv.org/html/2611.17481v1)支持这条输入侧近似分支，却不建立输入文本与内部方向的双向语义等价。目标state、原prompt、checkpoint、层/位置、强度和搜索预算须共同保存，分别验状态误差、未见输入行为与旧能力；拟合得近仍可行为失败，语言控制的局部成功不能继承为拒答/安全或跨模型迁移保证。对比样本、目标前向、候选搜索与可能的文本重写都有成本，免在线hook不等准备免费或生成更快；迁移、真实行为或摊销不足时，保原显式prompt、较窄已验干预与独立输出检查，不让activation相似批准语义、知识迁移或执行权限。<!-- source-family:SF-2026-ARXIV-2611-17481 -->

同一份输入也可以在一次调用内重读，而不增加示例或要求生成更长推理：把完整query再接一份，使第二份中的位置能够读取第一份里原本位于其后的内容。[受限prompt-repetition对照](https://arxiv.org/html/2512.14982v1#S1)比较了问题/选项顺序和等长无信息padding，支持一种因果可见性条件下的输入组织分支，不证明模型内部真的重建了双向表示。重复改变的是条件序列，不能让不可信内容获得更高权限，也不由答案格式不变批准所有任务可直接替换。非reasoning任务收益较明显，已有reasoning时多为中性且有反退；更多重复会占context、prefill、KV与输入账单，长请求的实测时延也可增加。模型/API版本、完整重复范围、顺序、解码与原任务人口须共同保存，全部输入处理和独立质量/时延回归均计费；长context、质量或净费用不合时，保单份query、显式重排与较短可信上下文，不把生成token不增或并行prefill签成免费、普遍提分与SLO保证。
<!-- source-family:SF-2025-ARXIV-2512-14982 -->

### 从显式文本到可复用干预

训练得到的软提示可以保存为工件，但用途相同不意味着可替换。冻结模型并给定操作顺序时，即使每段向量单独执行都成功，换入独立训练的同操作版本，组合仍可能失效。[受限的软提示对照](https://arxiv.org/html/2611.34398v1#S5.SS3)在固定操作与模型后仍观察到置换失配；它没有识别统一干扰电路，也不覆盖所有文本或工具技能。因此发布时须绑定模型、工件版本、顺序和布局，分别验收单用、支持的组合和修补后既有行为的保持。接口不明时，可把两次调用用显式中间结果连接起来，代价是额外执行与验证。<!-- source-family:SF-2026-ARXIV-2611-34398 -->

若同一指令会被反复使用，也可以在发布前拟合一份参数侧近似，而不永远随请求重复传它：在代表性示例上分别取得有/无该context的attention激活差，用向量均值或线性最小二乘拟合可复用patch。[这一受限拟合分支](https://arxiv.org/pdf/2510.08734v1)必须区分两层：理想block里逐token重新构造的patch可匹配给定计算，跨token固定patch却只最小化所选组件/样本上的误差，不保证任意新context、整段输出或指令语义等价；激活span不足时，矩阵解也不唯一。原逐点乘法patch与后文加法写法尚有身份差额，不能按符号相似补成完整模型编辑recipe。指令、base/layer、paired激活、拟合/归一规则和超参应随artifact冻结，分别验原任务、未见输入和旧能力；有限算术/翻译结果仍有不稳定及低于原prompt的反侧。所有双路激活、拟合/择step、patch保存与独立生成回归均计费；分布、语义或摊销不足时，保原版本化prompt、显式context和成熟受控适配，不由无反传或可存权重宣称免费、永久知识或执行授权。

<!-- source-family:SF-2025-ARXIV-2510-08734 -->

为什么逐点能匹配，固定下来却会失效？只看一个标量分量，假设两个等权样本在加入指令后，所需的加性修正分别是 `+2` 和 `−2`。逐样本保留这两个差值当然可以还原各自结果；若只能保存一个常数，最小化 `(a−2)²+(a+2)²` 得到的却是 `a=0`。平均差为零并不表示指令不起作用，恰恰可能是它随输入改变作用方向。若希望线性映射分开这两例，提供给映射的特征就得能区分它们。这个算例只解释加性拟合的限制，不把它当作乘法干预的实现。

也可用训练过的hypernetwork将skill文档一次编译为各decoder block后的低秩非线性更新，部署只加载这些因子，不再传原文。[一条受限编译分支](https://arxiv.org/html/2611.04497v1#S3)改变的是输入条件如何由独立artifact影响生成，base冻结并不表示行为不变，也不由制品名字证明其中保存了那份skill的内容。应同时比较正确与错误文档、逐skill选择与共享制品，以及移除训练方向后用匹配随机方向替代，而不只比较有无adapter。

在所测单一检索任务家族里，错文档和平均bundle仍有相近点估计，随机替代则较弱；这些结果兼容学到通用检索—回答行为先验，不授所有技能均不载内容、任意任务无需路由或统计等价。文本语义、制品行为与下游正确性应独立验收，所给不显著差异也不能代替预定容忍度的等价检验。文档编码、hypernetwork训练/编译、逐token更新、schedule搜索与真实任务回归都付费；内容差异、阶段身份或质量支持不足时，保留原skill文本、已验逐任务路由与明确版本，不用较小artifact或较短回答签发知识已迁移和净加速。<!-- source-family:SF-2026-ARXIV-2611-04497 -->

可复用的ICL hidden向量还可按候选label的unembedding几何分成共享label方向、gold-label contrast与residual，再搜索各分量权重及总干预范数。[这一有限控制分支](https://arxiv.org/html/2610.41743v1#S3)给出可调坐标，不是参数delta，更不由TR/TL的名字证明识别了完整task-recognition与task-learning电路；readout metric也没有计算随后所有层的真实Jacobian。

同层、同residual与同搜索预算的随机方向也能改善，因而应把“存在可搜索控制方向”与“该方向有唯一功能解释”分别验收。独立集合的正结果只覆盖两Llama的有限配置，近正交不证功能独立，分量/任务仍有反退。候选labels、层、metric/正则化、search/dev集合与冻结配置须成套保存；全部向量抽取、BO候选前向与独立回归均计费。迁移、语义或净费用不合时，保留原prompt/explicit context或已验patch，不由低维可控性批准普遍能力提升与永久知识。
<!-- source-family:SF-2026-ARXIV-2610-41743 -->

控制方向的监督还可由同一题在base与SFT之间的正反翻转分别构造：一组保SFT答对而base答错，另一组反之，以真实label区分各组activation，再拟合probe、搜索层与强度后干预生成。[REFLEX的受限分支](https://arxiv.org/html/2511.20233v1#S3)改变了候选方向的producer，却没有由“纠正”与“遗失”的组名识别唯一推理style或事实knowledge轴；两版本的输入/长度/输出位置和训练变化也会进入probe。必须保存gold/翻转人口、base/SFT/模板、取值位置与probe、搜索集合及干预符号，当前后稿的KV方向写法不能倒填为首稿唯一recipe；以gold概率选优更不是全生命周期label-free。更高verdict分、方向负相关或删除负cosine片段不认证事实与风格真解耦，解释后处理还须另验保义与误导。跨域可大幅退步，较强源方向也不普遍迁移；全部SFT、双模型/激活、probe与扫层强度、重写和独立答案/解释回归均付费。监督、方向或净质量不合时，保原prompt/模型、可信外证与较窄经核patch，不由可读解释、更少筛后pair或高judge分批准事实真值、永久知识和无风险自修。<!-- source-family:SF-2025-ARXIV-2511-20233 -->

示例条件还可以先在多个client各自变成中间向量，再由另一份小系数决定目标模型怎样消费，而不把所有原example串回prompt。先对同一checkpoint各层attention/MLP的指定预测位置取本地均值，再以client为单位平均得到共享载荷；一条[受限联邦ICL分支](https://arxiv.org/html/2511.06757v1)随后用标签NLL逐轮训练并聚合每层系数，同时缩放注入向量与当前原生模块更新。这里冻结的是大基座，不是完全免梯度或原行为不变，部署无反传也不能抹去此前校准；等client均值又不同于按各地样本数求总体均值，新增或缺席成员会改变统计对象。必须共同保存模板/标签与取值位置、base坐标/层序、本地计数与参与轮次、共享向量及系数/缓存版本，不能把任务相似或同维度当通用可交换接口。少传原数据只描述载荷变化，activation和标签派生系数仍可能含敏感统计，不能据此授DP、信息不可恢复或已实现安全聚合。全部本地前向/向量驻留、系数反传与多轮通信、任务检索/缓存及独立新旧任务和泄漏审计均付费；少可训scalar和局部通信字节不等整链免费或客户端已能低算力运行。坐标、参与人口、授权或净质量费用失配时，保少量可信显式context、独立已验适配和受控本地处理，不由隐式表示、联邦名称或更短prompt批准隐私、全部能力保持和净加速。<!-- source-family:SF-2025-ARXIV-2511-06757 -->

可复用的hidden向量也不必只注入最后query：先从有标签support中选相似/相异与长/短示例，再让每条主示例在自己的子示例context中提取各层separator状态，回到完整prompt时逐demo、逐层调节原anchor。[一条受限对照](https://arxiv.org/html/2511.06826v1#Sx3)将这条路径与普通示例选择、query端加向量分开，但投影到原hidden方向只保共线：更新是原向量乘一个由夹角、范数和层系数决定的标量，标量为零或负时会消失或反向；即便为正，也不认证后续非线性与读出保持语义。须绑定support标签与排除规则、主/子示例身份和次序、encoder/layer/token、范数统计及完整注入位置，独立验目标任务与原能力，不能由示意图断言所有浅层信号必衰减或全层注入必被消费。相似与长度极值未必选出八个不同且互补的样本，多层patch也不能让不良示例变真。全部support编码、子context前向/状态驻留、每层注入、检索/超参和最终长prompt/独立回归均付费；无梯度不等低总费，有限单模型分类结果不批准跨规模或真实领域保证。标签、几何、目标或净预算失配时，保少量可信显式示例、原检索/无patch模型和独立输出核验，不由径向投影、更多anchor或较高F1批准语义无损、通用泛化与净加速。<!-- source-family:SF-2025-ARXIV-2511-06826 -->

## Prompt 生命周期

Prompt 应像配置和代码一样管理：

```text
prompt_id + version
model/tokenizer/chat_template
tool schema versions
evaluation dataset
online cohort
owner and rollout status
```

修改一个词也可能改变行为，因此需要 offline regression、canary、rollback 与 observability。Prompt evaluation 必须覆盖 task success、format、safety、tool choice、latency 和 token cost，而非只比较少量漂亮回答。

自动把 policy specification 编成 Prompt 与测试时，测试 oracle 也进入待验 artifact：可见失败能驱动改写，却可能让生成器只满足当前断言；hidden cases 与行为 mutation 应在候选冻结后另行检查。Mutation 必须确实改变目标行为，未激活或被排除的项不能混入 mutation score，编译失败的 run 也不能从成功率与预算中消失。[有限编译实验](https://arxiv.org/html/2603.08806v1#S5)中的测试通过与高分只覆盖所选 specification、mock tool 和成功编译人口，不授部署安全。发现 hidden failure 后可把它提升为 regression，但下一轮须更新独立 held-out，保存 spec/test/prompt/model/tool revision 与失败账。生成、验证、mutation 和重复调用均付费；测试相互冲突、oracle 不可信或预算耗尽时保留人工审阅、原 Prompt 与 canary/rollback，不由测试生成器同时宣布规则正确和外部 effect 可提交。<!-- source-family:SF-2026-ARXIV-2603-08806 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-13449:start -->
Repository instruction 文件进一步把 Prompt 变成工程控制面：它可能按目录层级被发现、继承、覆盖或根本没有进入某次 Agent 调用。因而不能用“仓库里存在规则”和最终 PR 是否成功之间的相关性直接证明规则有效。诊断至少要依次区分规则是否存在、runtime 是否读取、是否进入有效 Context、模型是否遵守，以及遵守后是否改变 terminal outcome；任一前置环节失败，都不应归因成模型拒绝服从。

这套可观测链会增加 instrumentation、matched run 与隐私成本，也不能证明自然语言规则具有确定语义。短任务或单一 Prompt 仍可直接做端到端回归；只有多层 instruction、目录继承或跨 Agent harness 出现时，才值得保留逐层 receipt，并把它与 model、harness、repository revision 和 evaluation contract 一起版本化。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-13449:end -->

两套指南都进入了有效Context，也不表示它们的兼容规则会被联合执行。同任务skill中的单边worked example可能让模型整体选一种格式，连另一份不冲突的要求也丢掉；[SkillClash的有限对照](https://arxiv.org/html/2610.25064v1#S3)因而分别检查各源规则、必须择一的冲突与可共同达到的输出，而不只看任务完成。合并时应保每条原要求的去向，并验证示例确实满足联合规则；多写优先级、拼成一份文件或steer换赢家都不自动恢复联合遵从。手造可执行check的有限人口不认证真实skill语义，错冲突标签和错example反会扩大损伤。Merge、检查与逐源回归增加维护成本；共同解不明或原语义无法核验时，保留明确分阶段的独立指南与人工裁定，不因规则已加载或新稿更短就删除兼容义务。<!-- source-family:SF-2026-ARXIV-2610-25064 -->

规则已进入有效Context后，还应检验一次生成、按任务族复用的skill是否真的提供新增信息，而不把文档格式本身当收益。在同一任务上固定正文生成来源、机械删去例子/参考，并加入等token但任务无关的结构化指南，可以分开内容增量与单纯增加前缀。[一组受限flat-skill对照](https://arxiv.org/html/2607.07504v1#S3)未检出稳定平均收益，额外用户级优先句也只修回部分失败并引入新错；不显著不等统计等价或所有skills无效。它只测四份single-shot任务族指南、单轮确定性验收，未测专家正控、工具反馈、多轮或按需加载；generic heuristic与题目冲突的例子只是诊断，不识别完整内部原因。制备、额外输入/输出与独立任务回归均付费，input增至约4.5倍不是总费用/延迟倍率。指南来源、权限、任务/消费者或净收益不稳时，保原短提示、经验证的窄规则与执行反馈，不从schema合格、长文档或零均值批准默认全量注入。<!-- source-family:SF-2026-ARXIV-2607-07504 -->

更换response model时，还可先在校准任务上分别搜索source/target提示，再将成对差异总结成可复用的文字mapping，让adapter改写未见任务的旧prompt。[PromptBridge的受限分支](https://arxiv.org/html/2512.01420v1#S4)改变的是提示迁移路径，不是参数训练或数学等价变换；有限搜索的最优不是真实全局最优，未见任务也不等未见modelpair免校准。行为style/syntax代理不认证功能/安全，target execution反馈或测试题参与校准须另列权限，不能随training-free抹掉。双模型、校准/搜索人口、mapping/adapter及下游全部重试与独立held-out回归均计费；任务、调用配置或净收益失配时，保原人工prompt、target直接优化和固定独立测试，不由平均迁移分或无权重更新批准零数据迁移、全任务优胜和真实工具安全。<!-- source-family:SF-2025-ARXIV-2512-01420 -->

## 自动 Prompt 优化还要区分设计信号与采样噪声

优化先固定四份对象：可编辑的prompt、反馈所对应的任务人口、候选生成预算，以及不参与选优的验收。模型生成一个更顺畅的改写只是proposal；反复在同一dev集上挑最好候选，改进的是这份选择成绩，不能免除新任务与旧义务回归。

Prompt搜索也可先在连续代理空间提出候选，再交语言模型变回可读文字：把辅助模型的若干token embedding投到较低维空间，用Gaussian process和采集函数选点，再让辅助模型生成离散改写，交base model及外部tests求反馈。[BODE-GEN的受限分支](https://arxiv.org/html/2512.15076v1)优化的是这条复合调用，不是连续坐标直接具有确定prompt语义，低维投影也不保全所有有效指令；原回投与印式未闭，不补成已认证可执行recipe。按每道任务反复用同一测试找prompt，得到的是测试可见的搜索成绩，不是持出任务的一次生成泛化。应保存投影/辅助与base版本、全部候选、tests可见性、搜索和生成预算；多seed搜索不免初始化、辅助改写、多次base调用、GP及真实执行费用。预算或语义映射不稳、测试覆盖不足时，保人工短prompt、离散有限候选和未参与选择的独立测试，不由较高搜索后通过率批准通用提示、唯一机制因果或单次能力提升。<!-- source-family:SF-2025-ARXIV-2512-15076 -->

### 连续 Prompt 优化必须保留离散任务 Gate

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23180:start -->
固定离散 prompt 在任务稳定、人工维护成本可接受时最可解释；test-time 分支可以在 embedding space 中优化 prompt state，并用 demonstration likelihood 作为便宜的搜索 proxy。该 proxy 只负责提出候选，版本化 seed、步数和预算后，仍须由真实任务指标决定是否提交。

连续优化减少手工搜索，却可能利用 proxy 漏洞、产生不可解释的漂移，并让同一文本在模型升级后对应不同状态。现有结果只证明作者任务中的相关性和消融，不保证 likelihood 增益等于下游收益；两者不一致、预算失控或版本迁移失败时，应回退固定离散 prompt。arXiv:2605.23180v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23180:end -->

### 文字反馈与候选选择是不同收益来源

把文字反馈命名为gradient之前，应先拆开生成器、反馈内容与候选选择的收益，而不把总分上升当chain rule证据。可以比较三段反馈与直接一次改写、隐藏或扰动标签、只保prompt的改写，以及固定候选数下的验证选优；[受限TextualGradients对照](https://arxiv.org/html/2512.13598v1#S3)中，多步法虽比初稿改善，却未普遍胜单步，部分任务仍受有效反馈帮助。低power的非显著差不等错标签无害/统计等价，随机改标签还可能碰真值；少量长迭代未继续拟合，也不证明一切文字反馈都不可能表示导数或任何GD必过拟合。优化器可能通过压制少数unknown类别提高平均分，须独立验少数类/新任务，不能把挑出的高分prompt解释成通用可靠规则。应保存反馈/改写模型、标签可见路径、所有弃选候选与validation人口，分别核内容、搜索与选择；金标先给critic不等generator直接看金标。全部生成/critic/meta修改、验证/预试验和独立回归均付费，按API价估算的token账不是某机制净省。因果、功效或真实质量不闭时，保人工短prompt、单步候选与独立验证，不由文字链、较高best分或一个p值批准解析梯度和自动发布。<!-- source-family:SF-2025-ARXIV-2512-13598 -->

反复测试候选 system prompt 时，reward 的波动同时来自 Prompt 对成功概率的真实改变和冻结 response model 的随机生成。若任务只返回二元正确性，同一 Prompt 的多次 response 可估计后一个噪声项；候选间总 variance 减去这项估计，才近似反映可优化的 Prompt 差异。将许多异质任务直接平均，可能互相抵消不同任务对 Prompt 的偏好，增加数据却削弱优化信号；这不是“少数据总更好”，也不等于 reward variance 越大越可学习。

令 `P` 为候选 Prompt，`Z` 为单次结果。固定任务时有 `Var(Z) = Varₚ(E[Z | P]) + Eₚ[Var(Z | P)]`。第一项描述候选间平均效果差异，第二项描述同一候选的采样噪声。这里的“总方差”要看清计算单位：若实际比较的是每个候选独立重复 `m` 次后的均分，第一项不变，第二项要除以 `m`。用单次噪声去扣均分的方差，会减掉过多信号。有限重复只能估计这两项，不能把偶然的负差解释成负方差。

再看任务混合。假设两个候选在任务甲上的成功率为 90% 和 50%，在任务乙上刚好互换。任一任务都能区分候选，但两题等权时两者同为 70%，再多次采样也无法选出在这个平均目标上更优的一方。若任务人口也变化，额外的任务差异不能直接塞进“Prompt 信号”，应维持配对条件并报告估计不确定性。

一条受限分支先用足够重复采样估计这两类 variance，再选真实候选差异较大的小任务子集优化 prompt generator，并在未参与选择的任务上验收。额外采样、穷举子集和选择偏差都要计入预算；单题可过拟合，低噪声而容易的样本也会使 signal/noise 比值不稳定。[作者数学实验](https://arxiv.org/html/2604.08801v1)中小子集优于全量训练，但更同质的 instruction-following 任务仍以全量更好，跨模型迁移也只在受测 Qwen 家族内成立。任务偏好一致、数据少或二元反馈假设不成立时，人工 Prompt、全量 regression 与固定候选比较继续合理；选择器拥有的是实验预算，不是外部真值和安全权限。<!-- source-family:SF-2026-ARXIV-2604-08801 -->

若失败还可能来自任务/环境或evaluator噪声，选择训练反思人口就不能只依二元success history。可让独立Curator读本task不同prompt下的真实trace，把prompt-sensitive变化与重复缺失能力、相同终态判分不一致分开，再暂时跳过、每epoch复议，uncertain先执行；对仍要反思的失败，只提供同task、有另一份独立clean success支持的历史参考，无可靠证据便abstain。这份anchor只帮助定位差额，不是把先前成功当当前事实，也不让过滤器永久宣布题目不可能。<!-- source-family:SF-2026-ARXIV-2610-37651 -->

[GEPA-Curator的受限对照](https://arxiv.org/html/2610.37651v1#S4.SS3)在单GitLab validation比较task-only、success-only与组合，支持局部互补；数值基线却是特定永久移除规则，不能由此否定所有numeric curriculum。被诊断75题的事后人工归因不估全人口误删率，MetaHarness仅一次search、QA Hotpot也退。Efficient版同时改三处，成本按API价估且排test/hosting，约1.31倍不是免费提升，跨optimizer硬件也不同。全部trace/成功核查、Curator/Reflector、环境和独立test均计费；分类、目标或净收益失准时保原sampling/人工prompt和独立回归，不由更高平均分授flaky oracle或新任务泛化。

冻结模型并改为greedy，也没有消除Prompt选择的不确定性：评价题子集一换，候选的总体排序仍很相近，第一名却可能改变。[一项受限排名实验](https://arxiv.org/html/2606.24381v1#S3)因此把全排序相关、top-k重合与最终argmax分开；这里seed只改变题子集，不是生成或训练重复，五个子集的十个两两比较也不是十份独立证据。若部署要选唯一Prompt，应在未参与选择的问题人口上另验赢家与净收益，而不能由高Spearman或一次best分批准发布。跨子集均值减不确定性罚项可作为保守选择启发式，但原LCB未给置信覆盖，所测任务也有反退；留一子集不等新题不重叠，更不等新部署域。所有候选评测、子集选择及独立回归均计费；赢家或预算不稳时，保留原人工Prompt、固定候选和更充分的独立测试，不由一个低方差分数取得真值或安全权限。

<!-- source-family:SF-2026-ARXIV-2606-24381 -->

数值输出的错误还可能来自整批分布收缩，而不只某条指令写错；可以先让模型同时比较多例预测与label，按系统性误差提出少量prompt修订，以独立dev选定版本，再把同一输入的多个数值rollout交给另训的小aggregator。一条[受限回归分支](https://arxiv.org/html/2508.21762v1#S3)将排序后的预测及简单统计量作为聚合输入，同时约束点误差与分布一致性；这改变两个不同对象，不能把head校准收益全归prompt或真实reasoning，也不由多次采样签发正确性概率。Label若只是人类感知偏好，输出也不取得事实真值；较低平方误差可能伴方差收缩，较高一致系数同样不保证逐题准确。Prompt搜索、dev选择、聚合器与其训练/目标应分别版本化，并在独立人口核最终误差、分布和失败切片；全部反思/训练/多rollout都计费，三次可并行也非一次调用。分布、label或净费用失配时，保留人工固定prompt、单次预测/简单平均及真实任务校验，不因更连续的数字批准作为可信reward、业务决策或普遍更优模型。
<!-- source-family:SF-2025-ARXIV-2508-21762 -->

固定一条改写规则在请求同质、预算紧或缺少可信反馈时最简单；不同问题的指代、句式与约束却可能需要不同处理，统一展开或简化还可能丢失关键语义。可把保持原意的几种改写作为有限arm，用本次query的语言特征选择arm，再根据可核验答案反馈更新选择器；更新的是外部选择policy，不是模型参数，更不是发现了幻觉的唯一内部机制。Original query、feature/rubric、arm prompt、selector state与reward身份都应随版本保存。<!-- source-family:SF-2026-ARXIV-2602-20332 -->

[有限QA实验](https://arxiv.org/html/2602.20332v1#S4)的收益来自“原题能答对、语义扰动后部分答错”的筛选人口，reference answer参与judge与词面reward；不能外推到无标签自然请求，也不能把canonical原题不改写更优解释成已证明训练污染。特征标注、改写、回答、judge和探索均有成本，proxy偏置或语义保持失败时回退原请求与固定基线；反馈不可独立核验时只冻结离线选出的policy，不能靠自己的答案继续认证自己的改写。

局部改写还可同时选择“改哪一段”与“用什么操作”，而不把整份prompt每次重新生成。先固定分区边界和允许的编辑operator，以联合候选在任务反馈上积累经验，保留未被选中的有效片段；[受限分区编辑分支](https://arxiv.org/html/2510.12246v1)由此缩小单次变更面，却不证明分区之间独立，未编辑的文字也可能因上下文变化而改变作用。分区revision、operator/改写器、选择历史、实际diff和评价人口应共同保存，分别核局部修改、原规则保持和完整任务。原更新式/概率与算法交接未闭时，不补成可靠bandit或RL配方，更不以有限接口保留推导全局下降。全部候选、失败试验、长prompt前向、反馈与独立回归均付费；交互效应、语义保持或净质量失配时，保人工小改、原已验prompt与全量回归，不由少改文字或更高内部score批准规则正确和自动发布。
<!-- source-family:SF-2025-ARXIV-2510-12246 -->

跨语言改写还应把中间处理语言与原题数量规则分开，而不只要求模型“用英语想”：保留源题，在较熟悉语言的中间说明中列出实体、数量、单位与关系，再显式核源语言中折扣、计量和指代的含义，最后回到请求语言回答。[受限结构提示分支](https://arxiv.org/html/2510.02648v1)提供这种消费顺序，但抽取与补充仍由模型自身生成，不是外部知识或真实内部推理；英文pivot也不保证适合每份checkpoint。应绑定原题、源/中间/输出语言、各派生产物与完整prompt，分别验关系保真和最终答案，不把结构清楚、解释一致或跨语言均分当语义等价。译题可能遗漏native用法，局部语言与模型也会反退；全部中间token、调用/翻译、模板选择与独立语义回归都付费，较短decode或无需训练不签零开销。语言知识、关系抽取或净收益不可靠时，保留原语言题与直接/普通CoT路径，必要时由可信词典、真实标注或人工澄清补证，不让自产结构覆盖原文。<!-- source-family:SF-2025-ARXIV-2510-02648 -->

当关键判断依赖尚未记录的专家知识时，检索已有文档并不能补齐这份输入；可先让模型提出因素与层次，再由专家确认每个因素的有序取值、方向及组合判断，把得到的规则作为后续Prompt的条件。一条[受限知识制备分支](https://arxiv.org/pdf/2509.10818v1)在专家确认单调性后，将已接受组合的结论向更高组合传播、已拒绝组合向更低组合传播，避免重复询问已被这些前提蕴含的答案；这不允许模型擅自用多数阈值替代专家，也不允许概括题丢掉原叶题。因素树只是待学习的specification，亲答、按已确认前提推得及仍未知的规则应分别保留；专家模型反映其决策偏好，不自动取得外部事实或执行权限。原案例未验证普遍询问量界、幻觉减少或完整任务收益，因素生成、问答/重问、人审、规则制备和独立任务回归均付费。单调性不成立、因素遗漏或专家回答冲突时，回到原叶题逐项澄清、固定人工规则与独立结果检查，不让省下的询问或更完整的树自行批准最终判断。

<!-- source-family:SF-2025-ARXIV-2509-10818 -->

规则集也可从带标签的局部对照学习，而不是仅汇总人工追加的约束。先按input语义分cluster，再用output分布相对全局的差异调整局部样本，避免每个cluster只有一种结果；A/B对照提出IF/THEN规则，按相近THEN合并IF并保留例外，后续错误样本与规则关联的anchor共同约束最小改写。这里cluster定义候选的训练支持，规则ID只是模型报告的参与线索，不是因果归因；anchor通过也不认证所有旧语义保持，最终部署仍需独立regression。<!-- source-family:SF-2026-ARXIV-2604-09418 -->

[AIR的五任务对照](https://arxiv.org/html/2604.09418v1)支持有限显式规则适配，但不授通用赢家：source-specific QA中42.08不优于原prompt、低于KNN81.67，结构化提取亦有反退。聚类、全部base/reflection调用、合并/修订、dev选择与独立test共同计费，各角色token账不能代替总美元或latency；持续增量更新尚未实验。噪标、冲突合并、anchor覆盖或质量回归时，保留人工短prompt、原规则/例子检索或参数适配，不让可读规则和自报ID自行批准删除guard、安全或上线。

持久instruction还可由逐turn反馈与旧prompt/反馈replay共同改写，而不把每次建议直接变成当前答案：独立feedbacker读取交互与可用目标信息，rewriter提出少量新prompt，再用validation选择下一版本。[Prompt reinforcing的受限分支](https://arxiv.org/html/2510.05921v1#S3)保存的是文本经验与版本选择，TD-style文字并不提供已校准的数值value、真实TD-error或收敛保证；自报满意/预期成功与API字符串也不代真实目标完成和外部effect。Replay可保旧义务，也可延续错误归因/陈旧接口，须绑定原用户目标的可见权限、反馈/rewriter模型、历史instruction和选择人口，另验新旧任务。全部先前交互/模拟用户、反馈/改写、replay驻留、候选validation搜索与独立回归均费，只部署最终prompt不等全生命周期免费。来源、选后偏差或真实质量不稳时，冻结已验instruction、保原prompt/history和有限人工/规则核验，不由更好文字或局部均分批准自主持续改指令。

<!-- source-family:SF-2025-ARXIV-2510-05921 -->

多模块工作流只有最终标签时，还可以把反馈先写成各节点的目标输出，再改各自prompt，而不把同一失败文字广播给所有模块。一条[有限单隐藏层分支](https://arxiv.org/html/2606.14155v1#S4)缓存实际输入输出，从下游目标反推“上游应提供什么”，以原输出与这份target的差异约束局部claims编辑。逆向target是优化器提案，不是已识别的真实责任或可实现中间答案；多个后继可能要求互不兼容的target，原单聚合器结构避开的冲突不能当作任意DAG已解。缩小可编辑条数也不保证语义更新趋零、全局下降或最优，仍须重新执行完整workflow，在独立人口验最终任务和各节点接口。全部前向、逆向target生成、prompt改写、选择及部署多模块调用均付费；调用少或输出短不能跨输入/输出token账认证净省费。目标不可信、局部修订互相破坏或预算不合时，保留固定prompt、已验局部/全局reflection与人工责任划分，不把target propagation命名为真实梯度或自动发布证书。
<!-- source-family:SF-2026-ARXIV-2606-14155 -->

生成语料时，prompt搜索还可以消费“哪些候选没有增加当前覆盖”，而不只选成品池中的子集：用固定anchor的核矩阵det-ratio决定接纳，另以DPP更新anchor和下一explorer，再从rejected文本提出critique并改写下一生成条件。[Voyager的受限分支](https://arxiv.org/html/2512.12072v1#S4)将生成分布的主动改变与事后subset selection分开，但anchor/kernel所定义的向量体积不是完整语义、事实或任务支持。均匀谱附近的Taylor近似不能外推成任意池的effective-rank下界，DPP采样也不保证全局最大体积；核、阈值、anchor、prompt版本与接受/拒绝历史须共同保存。作者自动jury的质量与同系生成/解答仍可能共偏，movie质量有退步且调用更多；推理造数后的SFT结果不唯一归因diversity。全部生成/拒绝、embedding/矩阵、critique/refine、judge和后训/独立质量回归均付费，固定单call复杂度不等wall；代理、奇异边界或净质量失配时，保普通独立采样、静态prompt与成品池多样选择，不由较高det、更多新颖或文字gradient批准真实覆盖和普遍净省。<!-- source-family:SF-2025-ARXIV-2512-12072 -->

搜索产物也可以是一份供实例选择的目录，而不总交付同一条全局 prompt：先以离线实例反馈制备若干 anchors，再用 instance–context 的相对评分训练选择器，按其潜在方向挑已有 seed、由模型反思改写并重新实测，逐步扩展离散 context catalog；线上只让冻结 router 对目录评分、取一条给 solver。[受限目录共演化](https://arxiv.org/html/2605.15721v1)分开了候选制备、反馈与当前选择，不是连续 embedding 直接解码文本，也不取得线上最优 context 的真值。稀疏观测中如何确定所有候选失败、未观测值与新增反馈身份仍须闭合；理论的条件概率界/全局方法上限不足以批准最优目录或单调收益。相同目录的选择器对照支持局部作用，但更多 anchors 可退步，更密采样的 test 收益可饱和，dev 与 test 的偏好也不同。全部 LLM 改写/GT评价、router 训练与网格、线上 encoder 和全目录打分均计费，不用较少 online tokens 抹掉制备预算。目录、实例分布或支持质量失配时，保留原 query、短人工 prompt 或已验固定/检索选择，重新按独立任务结果回归，不让相对分数替 solver 批准正确性或执行权限。<!-- source-family:SF-2026-ARXIV-2605-15721 -->

多类别规则不一定逐项手写或依赖每个实例的反馈搜索，也可先改变示例的迁移层次：保留少量跨属性的专家seed，用属性与类别定义为每个属性生成若干跨类别示例，再用同属性示例为目标类别制备规则。最后的消费者只读取与当前类别/属性对应的固定规则；[受限auto-prompt cascade](https://arxiv.org/html/2510.23941v1#S3)因此把离线规则生产与逐实例判断分开，不是给每件输入重新优化prompt。人工seed、类别/属性定义、两层派生规则、生成器和消费者须共同版本化；错误seed或定义仍可沿级联扩散，生成示例不会自行获得专家真值。

“没有训练标签”也不等于没有监督或选择偏差：原对照用有标签dev选择迭代数与示例数，私有任务结果只测下游效果，未直接认证每条规则正确。不同语言和模型仍有precision反退，减少人工写作时间也不包括全部规则生成、上下文读取、调参、人审与更新后的独立回归费用；规则可复用的摊销收益取决于同一接口的实际调用量。类别、属性含义或消费者改变后须重验派生规则，保留来源链与人工例外；支持不足、规则漂移或净质量不合时，回到短人工定义、直接示例或原固定prompt，不由更多合成规则和更高平均F1批准全域知识、自动正确与免费迁移。

<!-- source-family:SF-2025-ARXIV-2510-23941 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-20512:start -->
## 指令文件的组合与维护

Repository guidance不必只由一次通读写成，也可用合成bug probes暴露当前消费者的失败：同一模型逐个single-shot提出patch并判断预期行为，再聚合诊断、机械修改和压缩指导；这段优化不执行工具或多步codingagent，真正的交互修复只发生在下游issue评价。[Probe-and-Refine的受限对照](https://arxiv.org/html/2606.20512v1#S3)因此让synthetic诊断只拥有guidance候选权，而不是测试通过证据；repo owner仍需独立实际任务验收及发布/回滚。指导可使更多轨迹产出可评patch，却不保证每个已评patch更正确；长度、有效step预算、fallback与模型的执行习惯会共同改变收益，另一消费者上同一指导还可妨碍实际行动。原长短指导未等长、localization消融未做、较低预算与跨模型仅单trial，不把局部结果升为普遍能力阈值或可迁移repo知识。全部probe/自评、额外指导context、探索及失败fallback和独立测试均计费；诊断无可核依据、目标commit/harness或消费者变化时，保留短人工规则、原已验guidance或无guidance基线，不由自评改善、可解析patch或更多steps批准正确性与发布。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-20512:end -->

<!-- source-family:SF-2026-ARXIV-2605-27784 -->

当多个 system、project、user 与 tool instruction 同时出现时，仅靠文本顺序和人工 review 解析 precedence，在规则少且冲突罕见时足够；规则增长后，同一组局部合理约束可能不存在共同可满足解，或只在某些输入上冲突。可执行的 prompt specification 可以先把候选约束编译成逻辑谓词，用 SAT/SMT 类检查发现 collision，生成最小 witness，并把选择的 resolution profile 绑定到部署版本。

形式检查拥有的是“抽取后约束是否一致”，不是自然语言意图真值。抽取错误、开放世界知识与概率行为仍需 regression、canary 和人工判断；过度形式化也会抬高维护成本。短 prompt 仍可直接审阅，只有多层 policy、重复继承与高代价冲突出现时，才值得用 executable spec 提前暴露不一致，并让 witness 成为可复现测试，而不是把求解器当作模型行为保证。

### 追加规则容易，可逆地删除规则很难

长期维护的 Prompt、`AGENTS.md` 或 procedural skill 往往从一次次局部失败中追加规则。每次追加都可能
合理，但若只保存“以后不要这样做”，没有保存它防止了什么失败、在什么条件下成立、如何证明已经
失效，后来的维护者就很难安全删除。规则老、触发少或与别处相似，都不等于它已经无用：最昂贵的
不是删掉一行文本，而是重新证明所有相关 constraints 仍被覆盖。

因此 Prompt change 应同时保存 decision rationale 与 falsification condition：

```text
instruction + scope / guard
+ observed failure and evidence
+ expected outcome
+ supersedes / conflicts-with relation
+ validation that permits removal
```

随着规则增长，维护流程也会从 append-only 演进为 typed consolidation：先把 trigger、workflow edge、
tool argument、exception、stop condition 与 output field 抽成 contract，再区分重复、修订、新增和需要
局部重构的 patch。压缩目标不是“最短文本”，而是在保留稀有 guard 和不确定原文的前提下，消除重复
表达；结构检查只能证明抽取出的 contract 没有丢失，不能证明任意自然语言改写在所有模型、task 与
decoding 条件下行为等价，最终仍要经过本章前述 regression 与 canary。

这条路线不会否定短小、人工维护的 Prompt。规则少、owner 明确时，直接 review 更透明；只有长期
自演化、重复 patch 与上下文成本开始成为主要矛盾时，rationale ledger、局部 consolidation 与周期性
全局 repack 才值得引入。2026 年关于 agentic instruction files 与 SkillZip 的两篇预印本分别提供了
“缺少 rationale 会形成保留棘轮”和“typed contract 可保留稀有要求”的受控证据；前者的真实仓库
部分是观察研究，后者的 fidelity guarantee 只覆盖抽取 contract，均为 `Status: Experimental`。

即使规则已带版本，主动收到一次Add/Edit/Delete也不等于已有足够反馈来安全改写整套prompt。可把旧值留在不对solver展示的shadow评价中，同时检查当前active set、非目标回归和删除后的默认行为，避免均值掩盖旧规范回弹；shadow不是要求模型继续服从已删除规则。[受限delta-only实验](https://arxiv.org/html/2606.06698v1)中，现有self-play适配未明显胜过每题直接附完整active set，内部fitness还可能伴随陈旧约束、拒答或格式污染；把全约束也交给适配能恢复大部差额，却新增显著token成本。因此不能把协议结果升级为全部主动适配不可能，也不由更多self-play批准删guard；没有真实反馈、约束枚举或净收益时，保留短人工prompt、明确当前规则与独立regression，制备/测试及所有适配调用一并计费。<!-- source-family:SF-2026-ARXIV-2606-06698 -->

提示的接受条件也可以先被协商为带权criteria，而不只交一段自由文本给worker：manager询问或重构rubric，rule/model verifier对worker候选逐项求值，再以声明的线性utility指导冻结worker或重排。[ARCANE的受限分支](https://arxiv.org/html/2512.06196v1#S4)使rubric、权重、验证者与实际候选支持成为分别可编辑的对象，不把criteria可读认证为真实偏好完整。固定候选上的单调变换可保argmax，却不一般保持随机policy的expected utility或固定KL下同一最优策略；有限SFT/GSPO也不能直接继承正确target/严格proper population loss与全局最优的校准条件。较差返回的replay不是fresh on-policy，cost放advantage外与先扣后归一也不自动相同。全部consultation/gold、worker/API/verifier、rubric候选与SFT/RL/replay和独立人审都付费，重排更多候选不等比较同一pool，部分任务仍退步。偏好语义、worker/候选身份或预算不合时，保原明确prompt/固定rubric与独立结果验收，不由更高代理NDCG、可编辑权重或局部GPU小时批准忠实效用、免费协调和可靠执行。<!-- source-family:SF-2025-ARXIV-2512-06196 -->

### 从固定 Prompt Score 到 Constraint-residual Feedback

例如质量至少85%、工具调用不超过3次：A候选90%却调用5次，B候选86%且调用2次，只有B满足这两条经验门槛。高质量不能用加权总分抵销硬预算。对最低质量可写`g_quality=0.85-quality`，对调用上限写`g_calls=calls-3`，正残差分别标出违反；改写器据此决定优先修哪一项，真实权限与高风险动作仍要由外部执行器检查。

Prompt A/B test 或自动改写常先把 task accuracy、tool cost、handoff、长度、安全和格式压成一个固定 scalar。
当约束少且优先级稳定时，这种方案便宜、容易比较；但部署中的 active constraint 会随 domain 和候选变化：同一
权重可能在 Airline 场景过度调用工具，在 Retail 场景又因过度保守损失成功率。Pareto candidate set 也不会自动
决定哪个点满足必须遵守的 threshold。

若这些要求能够被独立测量，可以把 Prompt search 演进为一个受限反馈回路：

```text
versioned prompt pool + objective + explicit thresholds
→ evaluate objective and each constraint residual
→ residual-conditioned rewrite proposals
→ feasibility-aware candidate retention
→ update per-constraint multipliers
→ offline regression / canary / rollback
```

这里的 multiplier 只改变“下一轮优先修哪个 failure”，不把 Prompt 升级为 hard-policy owner。Schema、authorization、
privacy 和 side-effect safety 仍由模型外 validator 与第 72 章 enforcement 执行。若一个候选在有限 evaluation set 上
满足 threshold，它只是 **empirically feasible**；model、chat template、tool schema、traffic slice 或 judge 改变后都要
重新校准。

这条路线比固定 penalty 更能适应 constraint 轮换，也允许 task model 保持冻结，却新增 candidate-evaluation 成本、
threshold/judge noise、multiplier oscillation、Prompt overfitting 和 constraint gaming。离散 rewrite 也不是可微梯度；
任何 primal-dual 收敛类比都依赖 surrogate smoothness、rewrite alignment、bounded pool/noise 等假设。CAPO/DCAPO 的
作者实验在若干 Agent、assistant 与 privacy tasks 上支持 residual-driven search 的受限价值，但硬件、完整 API cost
与生产 SLO 未披露，不能把“feasible”写成安全证明或跨模型行为等价。

人工 Prompt + deterministic regression 在约束少、风险高或评估数据稀缺时继续成立；固定 scalar 在业务 trade-off
稳定时更简单；Pareto set 在需要人工选择 operating point 时仍有价值。Constraint-aware search 只在 metric owner、
threshold、holdout 与 rollback 都明确时成立，下一阶段压力是处理相互冲突约束、反馈漂移和线上不可逆动作，而不是
让 rewriter 获得更多 authority。

搜索对象也可从一份prompt变成有依赖的skill bundle：任务solver先产生失败trace和pass/cost，另一个消费者提出删除、替换、重排或重写的child，并更新下一轮使用的optimizer提示。每个child仍需重新执行原任务；可按pass与调用cost保存非支配archive，再以parent-relative质量guard拒绝明显回退。这分别拥有候选生成、局部继承约束和最终operating-point选择；relative guard不是固定绝对发布门，optimizer提示也不得在同一反馈上自行提高verifier权限。<!-- source-family:SF-2026-ARXIV-2604-09297 -->

[SkillMOO的有限三任务对照](https://arxiv.org/html/2604.09297v1)支持这一bundle-search分支，runtime只是末级tie-break，不是另一个独立优化目标。最大原bundle、单模型、population1/五代及同扩展test反馈不证明held-out任务泛化；删除/替换频率只是观察，不能独归某类编辑因果。原bundle与空skill在不同质量/费用点仍可合理，共同计入全部solver、optimizer、test扩展与搜索花费，不能用HV相对小分母提升替净收益或break-even。新任务、verifier或依赖身份变化、质量退步或搜索摊销不成立时，保留已核bundle/人工改写与独立holdout，不从Pareto archive批准部署。

对一份反复修改的procedural skill，还可以把编辑强度和负反馈显式变成优化状态：失败/成功minibatches先各提局部patch，再合并冲突并按本轮edit budget截断；候选只有在固定selection split上严格胜过当前版本才接纳，失败patch连同分数下降留在epoch内rejected buffer供后续反思。跨epoch的slow guidance写入局部patch不能覆盖的保护区，optimizer-side meta经验只帮助提出编辑，不随部署skill输出。保护区保持的是编辑责任边界，不是不可错的知识或安全证明。

[SkillOpt的有限对照](https://arxiv.org/html/2605.23904v1#S3)支持这条有界文本优化分支，但反复用于筛选的holdout不是每次新独立检验，严格加分也不保证全局泛化或部署单调改善。Rollouts、optimizer、被拒绝候选的评价与更长skill的在线Context都计费；没有新增optimizer calls不等于零部署成本。任务、harness、judge或依赖改变后须重验，反馈不可靠、规则冲突或净预算不值时，保留人工短skill、旧已验版本与独立最终测试，不让更高selection score获得事实、工具或发布授权。<!-- source-family:SF-2026-ARXIV-2605-23904 -->

相同 skill 的表达也应随实际消费者验收，而不按模型大小预设“更短”或“更详细”：在 task model 冻结时，可把其能力描述与失败轨迹交给 teacher，先搜索通用指南，再固定它们搜索各任务类型的规则；另用这些高分改写训练小 rewriter，将后续适配从环境搜索摊销成一次文本生成。[MASA 的受限对照](https://arxiv.org/html/2605.30723v1)支持 model-conditioned 文本分支，却不使 model card 成为能力真值，环境状态未变化也只是停滞代理。No-skill 与不同粒度在部分模型/任务可更好，有限跨环境迁移不授任意新消费者可直接复用；搜索结果更非全局最优。全部探索/弃选、teacher 与 card、检索/更长 Context、rewriter 训练和生成均计费，较少交互步不证明净省时。消费者、harness 或反馈改变时，保留无 skill/原已验版本与独立任务回归，不让改写器取得事实、工具或发布授权。<!-- source-family:SF-2026-ARXIV-2605-30723 -->

## 本章在知识树中的位置

Prompt 给出了工单任务的边界和提议格式，却没有决定本轮实际送进模型的是现行条款、旧对话，还是一段过期摘要。[下一章](./75-context.md)接手这个问题：在有限 token budget 中，把指令、证据和工具状态组装成一次调用真正看得见的工作集。

## 从机制演进到系统设计

Prompt 从临时文本演进成影响行为和权限边界的版本化输入 artifact。system instruction、task data、retrieved evidence 与 tool result必须保留来源和优先级，不能因为拼接到同一 Context 就获得同等 authority。

模板化和自动优化提高复用，却增加 injection、版本漂移和隐式 policy 变化。Prompt 只能提出行为约束，真实授权仍由 Tool/Workflow/Platform执行；高风险请求或来源冲突时，应缩小能力、请求澄清或拒绝，而不是让更长提示词代替 enforcement。

## 自检问题

1. Prompt 为什么不会更新模型参数？
2. Prompt 与传统程序最重要的语义差异是什么？
3. Schema constrained output 能保证什么、不能保证什么？
4. 为什么可读 Chain of Thought 不是正确性证明？
5. Prompt injection 的 enforcement boundary 应放在哪里？
6. Prompt version 为什么必须绑定模型和 tool schemas？
7. 一条长期 instruction 要具备哪些 evidence，才能被安全删除或 consolidation？

## 小结

Prompt 是概率模型的运行时接口，可以表达任务和软约束，却不能承担确定执行和权限隔离。下一章把它放入完整 Context assembly，研究有限上下文如何成为 Agent 的工作状态。


## Review notes

- `SF-2025-ARXIV-2512-15076`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3.2/Alg1/4/5，writer§33标准层；仅连续BO→aux离散prompt→base/test consumer gap深入。保4×4096→4×64、20init+50BO/5seed/每prompt三base生成与aux费、HumanEval+164/test-per-task/A40主机、OPRO预算异及15最改进样本选择，precision/全wallND，不认证回投/公式完整recipe，未核代码复现；PRE/SAVE/自读/POST据实际。

- `SF-2025-ARXIV-2512-14982` — Daily2025-12-19补Dec18；exact-v1 §1/2/4、A.2–A.3，2+1+2=5，标准后仅同调用重复/输入可见性具体gap深入。七模型/Feb–Mar2025官方API、七任务及两custom；47/70是McNemar p<.1口径、reasoning5/1/22、长Anthropic延迟反侧，保输入/prefill/KV费；未来只留第二份KV未采用，未核复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-15358` — Daily2025-12-19补Dec18；exact-v1§4–5/T4–6/D2–3，2+1+2=5，仅双密度prompt接口gap深入；保符号≠信息保证、TokenSkip时延反侧、4096/2048/temp0.7/三seed协议与ND配置、全分类/展开费用，未核代码/复现。PRE/SAVE/POST仅按本日真实层。

- `SF-2025-ARXIV-2511-09700` — Daily2025-11-15补Nov14；exact-v1 §3.1–3.3/§4/§6必要，2+1+2=5，固定集合排列搜索与跨任务反侧缺口深入。只采selection/order分账与dev选择/test验收，保0.5–27B＋GPT5-nano/英语accuracy、finite search及transfer回落、全候选费；不授统计独立/全排列最优/通用模板。未复现实验；实际PRE/保存/POST状态以本日canonical及sole review为准。

- `SF-2025-ARXIV-2510-27410` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27410v1) §3/4.1实际核心读、R82全必要/直接反侧复用，2+1+3=6，仅通用belief/问句credit与规格消费差额深入，不采科学应用。保hardparser非truth/点态KL不等、offline reference资格、同100题重复/额外迁移训练与全部费用，不授全域最优问询或运行时Prompt改权重。未核代码/图像/训练复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2026-ARXIV-2610-41743` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.41743v1)§3–5/C/E必要，2+1+2=5，具体hidden-control坐标缺口深入。sole reader R14 Source/R25 actualowner通过，root授2510-08734后/结构化接口前两段及本注；保等预算random与独立集合限制/全费，不误归Ch30参数task vector。未核代码或复现；actualPOST待本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-38120` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §3/4.1–4.3/5.1–5.3/限制及uniquev1/notice/Fri30组，作者复用其必要域，不冒称同附件亲读。仅input执行绑定/权威分责差额，组合recipe/残余/质量与全费近正文，不执行攻击实现、不授硬权限。按root精确窄授真实保存与完整新增/两侧/本人注自读，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24528`，Daily2025-10-30补Oct29，2+1+2=5具体gap深入；exact-v1 §4–5/相关App必要R192。仅source结构提名→LLM少量target seed→querychoice图传播→冻结ICL bank消费，保MEC符号/未闭recipe、伪100-v-gold100不同支持/预选source、Financial/ARC/social反侧和200/400成本3.8>3.6全费。少调用非零训练/全链净省，未核源码/复现，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2026-ARXIV-2610-37651` — Daily2026-10-29，2+2+2=6；作者EVIDENCE_ORG必要与root R66独核复用，actualCh74优化噪声/排名与Ch80反思参数边界已读。主CL Oct28new598+唯一v1/无notice；temporary反思人口与cleananchor资格，保GitLabvalidation/特定numeric基线/75诊断无错误率、单search及Hotpot反侧/API估费1.31x。root授08801后两段+本注，SAVE/selfread待actualPOST；未核实现/复现。 后到行政同步：root R74 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-23941` — Russell，Daily2025-10-30补Oct29；[exact-v1](https://arxiv.org/html/2510.23941v1) §3/Alg1、§4–7必要，2+1+2=5，仅分层seed→规则制备/逐实例消费者。保有标签调参/私有gold、precision反退、人工effort非全费与独立回归；未核代码/复现。Hypatia R31必要/完整两段PRE通过，root仅本指定两段/本人注ownership已协调；作者真实SAVE/完整自读后，R38实际完整新增/直接两侧/本人注POST通过，本指定窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2606-20512` — Daily2026-06-20补Jun19；[exact-v1](https://arxiv.org/html/2606.20512v1) §3–9/T1–12必要，原2+2+2=6，旧body/trace误归纠偏深入。Probe仅sameLM single-shot synthetic attempt/judge/mechanical edits，无tool或多步codingagent；保length/fallback/跨模型与低budget单trial、全部费用和独立实际验收。唯一reader§160完整binding/trace/note PRE通过，root授本人窄位；已保存待自读/独立POST，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2606-19559`，Jun20补Jun19；消费sole§44 exact-v1§3–8/A1.1/A3.1必要，2+2+2=6，作者actualCh74优化噪声/澄清channel完整前肩及数值prompt后肩、Ch73/75交接已读，仅request欠规格-v-actionconfidence两个消费者差额深入。保baseline同问询权限、人工50%删除/完整goal揭露、F1-v-SR反侧/单run与全费，Eq16geommean不采指数坍塌通律；未核实现/复现，sole§51完整PRE通过，SAVE/selfread/actualPOST仅本日实际层。

- `SF-2026-ARXIV-2610-33201` — Daily2026-10-28；exact-v1 §3/4.3–4.6/Limits必要，2+2+2=6。只采serialized role/label/position及多路冲突不能从二路胜负外推；保1080合成场景/五seat、1.887m回复非独立样本、decided人口、工具定义相对位置与thinking/sampler/serving混杂，不授后置安全或角色层级无效。唯一reader必要/实际owner/PRE通过；未运行实现，实际SAVE/POST以本日ARXIV_AGENT及REVIEW为准。

- `SF-2025-ARXIV-2510-05921` — Cicero，Daily2025-10-09补Oct08BJT；[Prompt reinforcing exact-v1](https://arxiv.org/html/2510.05921v1)R297唯一首次必要§3–6/Eq1–5/T1–3/伦理/复现/A–B与Ccaption一次采用，2+2+2=6，仅逐turn文本反馈/replay→持久instruction consumer深入。保TD非数值value、goal权限/10interactions非全epoch、.477/.333与54.2%聚合未合、选参/原能力及全费，不采收敛/医疗效用/真实goal完成或免费。未核图片prompt/曲线像素/代码或prompt优化复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-02648` — Meitner，Daily2025-10-07补Oct06；[SoT exact-v1](https://arxiv.org/html/2510.02648v1)§3/式1–4/§4/T1–6/Limitations及A1/A2必要，2+1+2=5，pivot/源语言关系规则与派生输入差额深入。保抽取非真值/内部无关性、语言反退/译题支持、计时.1与四格均值张力及全费，不采全语言无损、英语普适或零成本。未核像素/全附表/代码/复现；PRE/SAVE/POST仅本日canonical真实层。

- `SF-2026-ARXIV-2606-14314` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14314v1)§3–6/Alg1/T1–4/A/D/E/G/J/Limitations必要，2+1+2=5，monotonic/评价权限受影响深入。只沟通channel-prompt版本与三目标分责，保重复val非独立泛化、persona成功条件分母/Cost代理、SWEpatchF1非执行正确与真实反退，不授硬预算可行/真实个性或UI部署；未核像素/code/复现。作者唯一首备，reader§113必要/actualowner/整体PRE修精度句通过且直接窄授，已真实SAVE且reader§114唯一实际POST通过，指定窄位释放，不预DAY。

- `SF-2026-ARXIV-2606-14155` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14155v1)§3–7/Alg1–4/T1–3与A.1–4受影响证明，2+2+2=6，逆向localtarget与prompt更新/实际credit分责深入。保单hiddenlayer/多后继冲突、λ未求解/缩entry非语义稳定、Eq17与globalrate未获支持、预算/architecture混杂和全费，不采任意DAG/真实gradient/最优收敛；未核图像素/实现/API复现。作者唯一首备，reader§84必要/actualowner/整体PRE通过直接窄授，已真实SAVE，reader§87唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-06698` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06698v1) §2–4/Limitations，2+2+2=6，主动delta-only与shadow旧规范评价具体gap深入。保prompt-only/四backbone/72条件、full-set适配恢复但未胜baseline及2.8×token直接反侧，不授主动适配不可能或生产发生率；未核实现/复现。root SUP_REVIEW §9/10实际准入/date/必要/owner与literal通过，授本单段+注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §12唯一非writer实际POST已通过，指定窄位已释放，不预DAY。

- `SF-2025-ARXIV-2509-15447` — Singer，Daily2025-09-23补Sep22；PILOT exact-v1方法/实验/T1/Discussion/Limitations及A/B/C必要A239→Sartre R163通过，原2+1+2=5，仅teacher profile producer/冻结生成consumer与聚合输入身份差额深入。保25组/250合成persona、额外分析混杂、内容纯度非persona纯度、n-gram反侧、588/567与检验口径差异、未显著非等价及全费；不授真实人格/公平或结构独占因果。未核像素、实现或复现。A259原三项经Sartre R178 purePRE/root本轮fresh独立新窄授，原技术段/standalone/本人注已按批准窄位真实保存，A275已实际完整自读/限定检查，Sartre R189本项soleactualPOST通过，I30生效/指定窄位释放；本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12451` — Socrates，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.12451v1)§3–4/式2–8/T1–6/Limitations/A/B必要，2+1+2=5，proxy/归一化反侧深入，reader53必要Source通过。仅互补topic选择与有标签正确率知识proxy；保非集合union/非单调、零分母、prior不等accuracy及式4非完整softBCE，六任务/三seed/API5shot人口分开，37x只retrieval、不授全费用/普遍优势。未核代码/复现；原三项按root独立fresh窄授真实保存并完整自读，Helmholtz71唯一actual完整新增/完整两侧及binding/本人注POST已通过，I11生效且指定位已释放；本尾仅同步既成行政事实，不第三正文/Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-13196` — Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.13196v1)§III–V/TablesI–IV/Figs5–8正文与图注必要，2+1+2=5。仅示例数量/选择方法/模型与label协议相关的非单调和metric分验；保80/20搜索与10fold排名不同人口、DeepSeek/Mistral反例、重标注混杂及全费，不采8B阈值/架构因果、TF-IDF普遍最优或1%通用优势；API snapshot/解码/seed与端到端费用未披露，未核图像全部点/实现或复现。

- `SF-2026-ARXIV-2610-25064` — Daily2026-10-21窗Oct20；exact-v1必要域与采用边界见本日AUTHOR R-A39，reader R194已核必要Source、实际owner及完整PRE。root按批准原单段保存并自读完整直接两侧；reader R197已一次非writer actualPOST通过并生效释放，不预签日级或实现/复现。

- `SF-2026-ARXIV-2610-27190` — Daily2026-10-22，[Composition Fragility exact-v1](https://arxiv.org/html/2610.27190v1)§3–5与必要协议/反侧，2+1+2=5。只同dataset独立任务prompt composition与每task预算诊断，不授预算缩短唯一因果、混域/依赖任务或长程Agent。保tag遗漏、forced截断非完美因果、目标预采样/预测器反侧和全部费，不采用headline净节约。作者E15/reader R60条件Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-23904` — Daily2026-05-26补May25；[SkillOpt exact-v1](https://arxiv.org/html/2605.23904v1) §3–4/B/C，2+2+2=6，有界patch/rejectedbuffer/protectedslow/meta具体差额深入。严格selection gate非独立反复检验或部署安全，保新harness/更长skill、训练/弃选/评价全费；未核完整prompt/artifact/复现。指定reader必要Source/actualowner/逐字PRE通过，root授本两段及本人注；指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2604-08801`，Experimental：[exact-v1](https://arxiv.org/html/2604.08801v1) §3.2–3.3/Eq4–5、§4–5、§7。二元/iid response假设下分拆两类variance，选择用扣除噪声后的signal非不稳SNR；Qwen3-4B prompt generator，4B/1.7B冻结响应，4H100/3日预算，K×M大致固定。Ktop1过拟合，IFBench全量优于子集，不能将数学结果变成通用小数据规则；precision、完整服务并发/SLO未披露。本次必要原文与实际正文/相邻交接已由root独立复核通过，未复现实验。

本章承接第 18、20 章的条件生成语义与第 72、73 章的安全/发布契约。Prompt engineering 保持在 runtime input 层，不与 SFT 或模型能力本身混写。

Primary-source 入口：

- GPT-3 / in-context learning: https://arxiv.org/abs/2005.14165
- Chain-of-Thought prompting: https://arxiv.org/abs/2201.11903
- BIPIA / indirect prompt injection: https://arxiv.org/abs/2312.14197
- Catastrophic Remembering（Status: Experimental；instruction rationale 与删除边界）:
  https://arxiv.org/abs/2608.11095
- SkillZip（Status: Experimental；typed contract consolidation）:
  https://arxiv.org/abs/2608.11079
- CAPO / DCAPO（Status: Experimental；constraint-residual-driven Prompt search）:
  https://arxiv.org/abs/2608.16068

### Daily integration evidence trace

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26356**：Primary `arXiv:2606.26356v1`；Method `https://arxiv.org/html/2606.26356v1 — §3.1 Operational Definition`；Evaluation `https://arxiv.org/html/2606.26356v1 — §3.3 Existence Proof on a Deployed Agent; §5 Deployed-System Risks and Predictions; §5.1 Regression Testing Framework`；未证明边界 `https://arxiv.org/html/2606.26356v1 — §Prompt/module families tested do not establish universal isolation or adversarial robustness`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-13449:start -->
- `SF-2026-ARXIV-2606-13449` — Daily `2026-06-12`；primary `arXiv:2606.13449v1`；Books review `books-review:SF-2026-ARXIV-2606-13449`。

  **已吸收的语义增量：** repository instruction 文件是可执行 control surface；评价必须区分规则存在、被读取、进入 context、被遵守与最终 outcome
<!-- daily-books-trace:SF-2026-ARXIV-2606-13449:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20512:start -->
- `SF-2026-ARXIV-2606-20512` — Daily `2026-06-19`；primary `arXiv:2606.20512v1`；Books review `books-review:SF-2026-ARXIV-2606-20512`。

  **本日已核采用边界：** sameLM single-shot syntheticprobe→attempt/judge→mechanicalguidance edits；probe阶段不运行codingagent/tool。只保下游evaluablecoverage与model/budget条件，撤回已定位真实失败step或已证跨模型可迁移的归因。发布/回滚是工程要求；旧历史字段保留。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20512:end -->

- `SF-2026-ARXIV-2601-09141` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09141v1) §3–6/Limitations 与 A 必要配置。5分针对身份语义相关性/核心与风格分责gap深入；不采唯一生成因果、公平安全保证或隐式身份全覆盖，误删/误留、质量反侧与调用成本相邻。root必要原源/owner写前通过，root实际两段/邻接及末注非作者POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2602-20332` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.20332v1) §3/4/5/A.1–3/Table7。2+1+2=5具体gap深入；仅feature→rewritearm选择与reference feedback边界，筛选人口/canonical非因果污染/额外调用/不授无标签在线自证近正文。root必要源/actual owner PRE通过并授两段+自身末注窄锁；作者actual正文/完整邻接/末注顺读，root非作者actual正文137–165/自身末注297 POST通过，锁释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2603-08806` — Daily `2026-03-12`补充Mar11自然日；[TDAD exact-v1](https://arxiv.org/html/2603.08806v1) §3–6/§8、§4.1–4.3/Table4/Appendix1必要操作定义。2+2+2=6，生成test oracle、hidden更新/激活mutation及成功编译人口分责的具体差额；18/24成功与失败账、未激活/排除人口和mock/singlemodel边界留证，生成/验证/mutation全费、冲突/预算失败与原Prompt退路近正文。必要Source/date/actual owner/逐字PRE经reviewer通过，root授指定单段及本人注窄锁；作者实际完整邻接及本人注顺读，root非writer实际正文/完整邻接及本人末注actualPOST通过，窄锁释放，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2604-09297` — Apr14补Apr13，exact-v1§2–5/T1–4，2+1+2=5具体bundle支持域差额深入；仅failuretrace-driven bundle edits/optimizer prompt共同状态、pass-cost archive与parent−.05 guard分责，不授三objective/heldout泛化/净省费。保GLM5/三最大bundle/GPT5.4扩40test/pop1/5gen/10run及search2.2676/1.8611/1.7641、no-skill成本反侧与编辑非唯一因果；reader必要Source/date有效，reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回，未核实现/复现。

- `SF-2026-ARXIV-2604-09418` — Apr14补Apr13，exact-v1§3.1–3.3/§4–6，2+1+2=5具体labelled-contrast→rule修订支持域差额深入；K5 inputcluster/output分布balance、THEN/IF/exception与mistake/anchor分责，不采ruleID因果/anchor语义certificate或未测online更新。保test64/30/78/60/60异metric、dev8/5/12/60/60、GPT4.1mini/GPT5reflection/QA5.1judge、AIR95.31<GEPA96.88/QA42.08<81.67/IE35.90<36.54、PUPA8steps5无改善b3、完整tokens与美元/runtime/hardware/seedsCI ND。reader必要Source/date有效；reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回，未核实现/复现。

- `SF-2025-ARXIV-2508-21762` — Godel，Daily2025-09-02补Sep01；[exact-v1](https://arxiv.org/html/2508.21762v1)2.1–2.4/3/4.3–4.4/T1/6/C必要，2+1+2=5。仅batch-error prompt与独立数值aggregator两consumer；保标签构造/感知非truth、NMSE/CCC/逐题分责、局部反退/不同budget与全费，不采内部因果/完整rewardrecipe/通用65%。独立验收/退路为项目推导，未看全prompts/像素/核实现或复现；Newton63实际必要Source/具体owner/本逐字PRE通过，root已协调本指定单段/独立marker/本人注；已按稿实际保存，Newton67一次真实完整新增/完整直接两侧/本人注POST通过，本指定窄位生效释放；不预整日DAY。

- `SF-2026-ARXIV-2605-15721` — Daily2026-05-19补May18；exact-v1 §2–4/T1–2/A Al1–2/B/C/E/F必要域reader R134唯一原证、作者实际完整消费，2+2+2=6。只离线catalog/线上router接口；保ξn/ε界错误简写、upperbound非global天花板、allfail观测契约/recipe未闭、K反退与density收益饱和及全部GT/API/router费，不授最优/显著支配、实现或复现。

- `SF-2026-ARXIV-2605-30723` — 作者jun02_supp_author_b；Daily2026-06-02补Jun01；[MASA exact-v1](https://arxiv.org/html/2605.30723v1)必要域见本日B3，原6。只consumer-conditioned文本资产/搜索蒸馏分责；保card非能力真值/NoSkill反侧/完整费用与原版本退路；未核实现/复现。jun02_supp_author_a A9.1必要Source/完整owner邻接/原B3 PRE通过并本轮新授，作者原单段/唯一marker/本人注保存，jun02_supp_author_a A11唯一实际非writer POST通过生效释放，不预DAY。
- `SF-2025-ARXIV-2509-10818` — Bernoulli，Daily2025-09-17补Sep16；exact-PDF-v1必要pp3–5/7–24、Alg1–4/T1–2，正式2+1+2=5/唯一AGENT-PROMPT Ch74条件知识制备小gap，Lovelace141必要Source/owner通过。只采用因素/ordinal及已确认单调前提的专家问答供给，不授因果发现、通用询问量或幻觉减少；保specification不等已学model、专家偏好非事实/授权及全部制备/回归费，未核全图/旧证明/代码或复现。Lovelace143原三项纯PRE通过，root本轮fresh仅授本三项窄位；现按原稿真实保存并完整自读新增/全部直接两侧/本人注，Lovelace148唯一实际完整非writer POST通过，I24生效/窄位释放，不授整日完成。

- `SF-2025-ARXIV-2510-08734` — Daily2025-10-14补Oct13；Planck R52独占exact-v1 PDFp1–10/13–19及renderp3–5首次必要，writer只p3–5原式/OLS关键核，2+1+3=6，逐点exact与固定样本拟合的prompt→参数边界gap深入。保非零activation/inverse条件、乘加patch身份差额、翻译低原prompt/择step和全费；不采固定patch全输入精确/生产。未核代码/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12246` — Herschel，Daily2025-10-16补Oct15；消费Cicero R8与本日既成最低/独核§9、meta-prompt/operator/ablation实际层，2+1+2=5，仅section×operator联合候选/实际diff差额深入。保Q/prob/loss/算法引用冲突，未采完整MSGD-RL recipe/收敛/普遍因果，全部失败/feedback与回归费保留。未第二Methods/代码/复现；整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-20909`：Daily2025-10-28补Oct27；exact-v1§3–4/限制必要、2+1+2=5，R14受限Evidence通过。仅跨题示例utility与本题reward分责，保跨版本/AIME反侧与全部候选验证费，不采普遍省时或正确教学保证；未核实现/复现。完整PRE/SAVE/全自读/sole actualPOST按同日canonical实际层，不预签。

- `SF-2025-ARXIV-2510-22993`：Daily2025-10-29补窗；复用sole已成exact-v1必要支持/反侧，writer已实际读具体结论与owner差额，未核代码或复现。按R40实际gap补单skill监督与组合接口可辨识性，不重复已有示例数量/主题互补/teaching utility；理论权限不外推真实模型。

- `SF-2026-ARXIV-2606-24381` — Daily2026-06-25补Jun24；[exact-v1](https://arxiv.org/html/2606.24381v1)§3.1–3.5/4.1–4.2/T1–3/5必要Source R15，2+1+2=5，唯一AGENT-PROMPT的greedy题子集argmax稳定性差额深入。保相关pairs/LOSO人口、LCB heuristic与反退/全费，不采coverage、统一改进或泄漏臆测；未核实现/复现。sole reader R39完整逐字PRE通过，root精确窄位已授，作者按稿真实保存并完整自读；R40实际完整正文/直接两侧/本人注POST通过，指定窄位释放。

- `SF-2025-ARXIV-2511-00215` — Sagan，Daily2025-11-05补Nov04BJT；exact-v1 §3–4/T1–7/§6及current-v2 §4–7/T1–13必要，2+1+2=5，仅邻接类别问句→外部按桶筛选及分类/过滤资格分责gap深入。保v1 construction/heldout与v2新增1991人口、非法JSON不报非真negative、只flagged标注不识别recall、V6 recall反侧、current synthetic/real与GPT4.1 flag非语义质量及全费，不采内部memory因果/全域净效。未核图像素/代码/数据运行或复现；完整PRE/真实SAVE/fullselfread/同sole实际POST仅本日后到层，不预签。

- `SF-2026-ARXIV-2611-04497` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04497v1)，3+2+2=7；R67 exactv1 3–5/Limit/T5–6必要及完整PRE；只文档编译artifact与内容/通用prior分验，保点估计非McNemar/TOST等价、单任务家族与random两seed、非所有skills空载/净速及全费；作者实际完整双肩接受/窄SAVE/fullselfread，sole实际POST只据后到本日记录，不预I/DAY；未核代码/复现。

- `SF-2025-ARXIV-2511-06826` — Daily2025-11-12补Nov11；DA4ICL exact-v1 Methodology/Experiments/Eq1–9/T1–2与A数据权限/B/C1–4/D1–5/T5–11/14由writer首次必要，2+1+2=5；径向投影方向与全费反侧深入。仅demo端全层状态调节-v-query TV/显式prompt gap；保负gain反例、共享来源独立性未全闭、Lu42-v-32/T1-v-T2差异、selected best非均值及48GB约33倍耗时。不采临床/语义保持/全层必消费或零成本，未核图像素/代码/模型运行；PRE/授权SAVE/fullselfread/同solePOST仅以后到canonical真实层为准。

- `SF-2025-ARXIV-2511-06757` — Daily2025-11-12补Nov11；IFed-ICL exact-v1 Framework/Eq1–7/Experiments T1–3由sole R270首次必要、writer消费，2+2+2=6，仅client example均值-v-4L residual系数梯度校准/consumer gap深入。保等client非N加权反侧、同坐标/多token位置未闭、多轮有梯度非trainingfree、隐私未证明、初传向量/逐轮系数字节与所有forward/反传/通信费；2LLM/3分类/10clients/α.5有限，AGNews/FedAvg-v-local文字反侧和计时边界ND保，不授DP/edge实机或20–30倍全链净速。未核图像素/代码/真实分布式运行/实训；PRE/授权SAVE/fullselfread/sole实际POST仅后到canonical。

- `SF-2026-ARXIV-2607-07504` — Daily2026-07-10补Jul09；exact-v1 §3–6/组件、等token与priority对照/直接限制，2+1+2=5，root R22标准必要/R23具体owner与完整PRE通过。只四single-shotfamily flatuserprefix内容-v格式及null检出资格差额，保同错/CI非等价、17informative/四实例无专家正控、非多轮tool/按需加载及全费，不授skills无效或注入权限。未核code/复现；按窄授实际SAVE/fullselfread，actualPOST以后到root事实为准。
- `SF-2025-ARXIV-2511-20233` — Daily2025-11-27补Nov26，exact-v1§3–4/C–E/T1–8/T10/T13必要；current-v5§3–4/5.2/Limitations/C全Alg/D全T7实质评价/方向受影响域深入，2+1+2=5，仅gold条件base-SFT双翻转人口→probe候选/选层强度gap深入。保标签非因果解耦/KV符号与probe权限、主表真实修订/transfer反退/全费，不倒填后稿，不采普遍factstyle分离/label-free，未核全附图/code/复现；PRE/实际POST依后到。

- `SF-2025-ARXIV-2512-01420` — Daily2025-12-03补Dec02；exact-v1 §3–5/B1–5/D，2+2+2=6/sole R195；仅modelpair校准-v文字mapping/下游promptconsumer差额深入。保54tasks双侧搜索、test50/feedback权限未闭、temp冲突/内部重试与反退/全费；未核代码复现，不授免费heldout泛化，实际POST以后到记录。

- `SF-2025-ARXIV-2512-05732` — Daily2025-12-09补Dec08；exact-v1§3–6/T1–4/Limitations必要；2+1+2=5，仅候选集合→例支持/skip资格gap深入，非2024机制首创。保marginal非最终/条件保证、DBpedia与prompt反侧、固定seed/配置未齐和全费，不采普遍不会更差/净速；未核实现复现。完整PRE已通过，真实SAVE/自读/POST据后到事实。

- `SF-2025-ARXIV-2512-05594` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR68 exact-v1 §4–6/T3–10充分标准层；仅同输入/目标type拆独立调用再聚合差额深入。保strict gold非closure、precision-recall/shot反侧、公开污染和全费，不授逻辑完备；未全ontology/附件，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-07218` — Daily2025-12-10补Dec09；R51 exact-v1五阶段/Eq1–6/Alg1/设置/T1–3标准，2+1+2=5；仅时序载荷-v-prompt自检而非独立solver差额深入。保Qwen2.5-7/Qwen3-8/14/GPT4omini/temp.1三run、各任务反退/预算权限与全费，未核全部prompt/代码复现；不采已证faithfulness/所有逻辑，PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-06196` — Daily2025-12-10补Dec09；原2+2+2=6，sole R73 exact-v1 §3–6/式1–16/Alg1/T1–2/A短定理与E必要训练成本标准有效复用。仅criteria-weight-verifier-v冻结worker/候选support gap深入，保ordinal-vexpectedpolicy反侧、cost/advantage与batch/worker身份未齐、operational退步及全费。不采全偏好等价/GSPO单调保证/可靠协调，未核全B/C/D/质性或实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06867` — Daily2025-12-10补Dec09；原2+1+2=5，writer§87/soleR165 exact-v1 §3.1–3.4/§4.1–4.2/式1与映射/§5–7标准充分复用。仅persona→inventory/weight→外部规则consumer gap深入；保50选择非真人/六H100及GPT端点、negative-vpositive缩放/ratio-max-vcap未齐、PI-vDH跨run反退、2player与全费。不采真实人格/在线战略或精确心理量尺，未核全A/代码或游戏复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06573` — Daily2025-12-10补Dec09；原2+1+2=5，soleR166 exact-v1 §3/式1/§4.1–4.4/T2–5/caption/§5标准充分复用。仅显式belief prompt-v报告强度/实际语义/多peer暴露gap深入；保MMLU100/Aporia46规范人口、Llama/Phi/Ollama/GPT4omini、非单调/双向误改、2000相关output split与两predictor管线不同、全费。不采心理真值/人数因果/精确更新方程，附录scale未返回正文不追认已读，未核全prompts/图像素/实现或真人实验，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-12175` — Daily2025-12-17补Dec16，事前2+1+2=5；exact-v1 Problem/Methodology/Experiments及式13–16标准，仅support类中心/candidate-v-unknownquery变换→原demo消费gap深入。保四base/roberta-large-v1/8shot/A800/1000题×三抽样、Llama3十档选择未闭独立dev、MNLI/RTE反退/rerank小且不显著与全费；不采一般Transformer=LP或生成新文本/真label、未核全proof/代码复现。完整PRE/真实SAVE/自读/soleactualPOST以后到为准。

- `SF-2025-ARXIV-2512-13598` — Daily2025-12-17补Dec16，3+1+2=6；R146 exact-v1§3/4.1–4.3/5.1–5.2/6/limits与A/B必要标准/实际纠错，仅生成-v反馈-v选优及power/少数类中心差额深入。保Claude3.7Sonnet/.5/topP.95/5000/10step/b3/naive30-vvalidated5、power.12非等效/随机可碰真、WoL shortcut与MSA反侧、35.82亿in/21.19亿out估$42536.69及预试验全费，不采普遍无梯度定理/错标签无害；未核全模板/实现复现，PRE/SAVE/selfread/POST依实际。

- `SF-2025-ARXIV-2512-12072` — Daily2025-12-17补Dec16，2+1+2=5；R45 exact-v1§3/4/Alg1–4/4.1–4.2/Lemma1/§5关键与limits标准，仅det接受→anchor/explorer→rejected critique改变生成prompt gap深入。保GPT4omini/embed3small/RBF-Jaccard.7/.3/b3/k10/T200/目标500、Taylor非全局界、movie质量退/695-v550call、reasoning约393/399-v50及全费，不采语义覆盖/全局MVS/普遍净省；未核代码或全图像素/复现，PRE/SAVE/fullselfread/solePOST按实际。

- `SF-2026-ARXIV-2611-17481` — Daily2026-11-17窗Nov16，exactv1 Ch2/Ch3必要反侧/Ch4，5标准必要，仅内部干预target→离散输入consumer差额深入；保German/refusal与迁移反转、单seed/小样本、状态loss非行为或安全、全搜索准备费。未核实现复现；PRE/SAVE/selfread/actualPOST依本日后到。不在Ch17重复写。
