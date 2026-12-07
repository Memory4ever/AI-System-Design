# 第27章 数据

**Knowledge Tree:** Part IV Training System：模型能力如何产生
**Stable Knowledge Node ID:** `TRAIN-DATA`
**Legacy Chapter:** Ch23
**Status:** 本版定稿

**Roadmap Intent:** 数据质量、分布、清洗、去重、配比决定模型上限。

## 本章要回答的问题

Part II 已经解释通用模型怎样把 token 变成答案，Part III 又定义了跨模态 representation、生成、环境状态与 action contract；但参数最初并不知道语言、图像、物理或世界知识。什么数据应该进入训练？为什么“更多 token”不等于“更多有效能力”？清洗、去重、配比、污染控制与 provenance 怎样共同决定模型最终优化的是哪个分布？

本章的核心判断是：**训练数据不是等待模型消费的原料，而是对模型行为分布的可执行 specification。**收集、过滤、去重、配比和采样共同定义经验风险中的样本权重；数据 pipeline 的任何偏差，都会通过梯度进入 checkpoint。

本章使用 `x` 表示一个训练样本或 token sequence，`q(x)` 表示训练数据分布，`q_k(x)` 表示第 `k` 个数据域的分布，`alpha_k` 表示该域的采样权重，`T` 表示 sequence length，`N` 表示训练 token 数。

设想我们要让一个通用基座按给定规则判断订单能否放行：可用库存 3 件、订单要 2 件、至少保留 1 件，则可以放行；若没有给出留存规则，回答应先追问。训练前先问三个问题：候选池里有没有规则缺失的样本？一次放行案例被转抄十遍，会不会比十种不同的边界更常贡献梯度？模型是从当前材料学会判断，还是在测试里认出了训练时见过的订单模板？

这三个问题分别指向[采集协议](#collection-protocol-为什么先于-filtering-定义数据)、[配比与权重](#数据分布就是优化权重)、[去重与污染控制](#去重为什么改变梯度而不只是节省磁盘)。过滤能挡住不可信记录，但被全部滤掉的一类情形不能靠提高配比补回来；训练去重压缩重复信号，也不能替代按来源或模板隔离测试。最后以[切分与 Packing](#tokenizer切分与-packing-的边界)确认哪些位置真的贡献 loss，再用 [lineage](#data-lineage-是训练可复现性的前提)记录这次训练实际消费的样本身份。缺覆盖时可以深入[合成](#synthetic-data从先生成再打分到-specification-compilation)与[课程设计](#从可验证样本到课程与覆盖)，不缺时固定配比和可信原样本仍成立；[小结](#小结)回收这些选择怎样改变训练和评估。

## Part IV 的能力生产链

Part IV 先区分三种责任。数据决定模型有机会学到什么，预训练决定怎样从上下文学习可复用能力，SFT 与偏好优化则在具备示例、比较或反馈时选择要强化的行为。LoRA 回答的是更新如何表示，可以承载不同目标；PPO、GRPO、DPO 也不是要依次执行的工序。Checkpoint 负责恢复，分布式训练以 TP、PP、ZeRO 等机制拆分执行和状态，Megatron、DeepSpeed 等 runtime 组合相应机制。它们支撑所选训练过程，从第一次更新起就可能参与，并不以所有前述训练都完成为前提。

多模态 raw sample、codec token、frame/second 和 action trajectory 不能用一个未经定义的“token 数”混合计量。第23～26章拥有表示与行动语义；本章拥有这些样本怎样被选择、版本化、配比与送入优化。这个边界使 representation 研究不会寄居于 Data，也使 Data 不退化成文件清单。

第 27～34 章主要回答“优化什么行为”，第 35～41 章主要回答“怎样可靠保存并扩展这段优化过程”。后者不能替前者证明数据和目标正确。GPU 利用率升高本身甚至不能证明训练更快：丢掉激活后再重算，也能让设备更忙。要比较速度，应固定样本、监督位置和更新任务，看完成同一步用了多久。

## 先从“把互联网都抓下来”开始

最朴素的数据方案是收集尽可能多的网页、书籍、代码和对话，然后直接进行 next-token training。它看似最大化覆盖，实际会同时引入：

- 重复页面、镜像站点和模板文本。
- 垃圾内容、SEO 文本、乱码和机器生成污染。
- PII、版权、许可和删除请求风险。
- 语言、领域与时间分布失衡。
- Evaluation benchmark 或答案泄漏。
- 极端长短样本和不可控 token efficiency。

模型不会自动知道哪些内容是“高质量事实”，哪些只是高频重复。若某段文本出现一千次，它在经验风险中获得的权重就可能接近一千个独立样本，即使重复并没有增加新信息。

同一prompt的不同有效回答却不能一概当成上述重复：若目标是拟合多种合理输出，新增prompt覆盖输入人口，新增response补同一条件下的输出模式，两者解决不同不确定性。固定模型、loss具有有限方差，prompt独立同分布、给定prompt后的回答亦独立同分布时，经验loss的方差可拆成 `V_prompt / N_prompt + V_response / (N_prompt × K)`；K是每题保留回答数，第二项随它下降，第一项不会。[受限多回答研究](https://arxiv.org/html/2606.00544v1#S3)由此提出预算分配，但这只是固定模型/采样假设下的风险估计，不保证训练后能力随K增长。相关生成、重复错误和稀有输入缺失仍需分别处理，更多回答不能替代更多独立问题。

选哪些回答也会改变学习目标：候选独立来自生成分布、且选择与答案价值无关时，均匀随机保留可保持该生成分布的目标，却不让生成器成为真实答案分布；按reward选最高分适合追该reward，却可能缩窄原本需要保留的有效模式。Embedding多样性同样只是覆盖代理。应共同保存prompt身份、候选生产者、保留数和selector，以真实目标及相同总预算验证；连续成本模型给出的K不能直接充当整数或全流程最优。过生成、审核/选择、更多训练token与回归都付费，有限实验的reference loss和cosine覆盖也不等事实正确或净省费；输入覆盖更缺、答案近于确定或采样/质量不稳时，保留更多独立prompt、可信单回答及原有采集策略，不为多样性配额制造答案。<!-- source-family:SF-2026-ARXIV-2606-00544 -->

同题合成还要把更强教师的单条质量与较便宜教师在固定预算内的多次尝试分开：Gemma 2 9B 与 27B 按 `2P FLOPs/token` 且假设平均输出长度相当估算采样预算，比较同题 3:1 采样而非相同条数。[受限可验证数学对照](https://arxiv.org/html/2408.16737v1#S5.SS3)中，9B 等条数可更差，计入多次尝试后在部分设置反超。多次尝试可让更多题至少得到一条正确答案，也能增加同题解法，仍不会增加独立输入题；只验最终答案则会放过错误过程，抽样人工和模型评估也只估计其比例。应分别验题目覆盖、同题解法多样性与过程错误，并计入实际 token、失败尝试、过滤和学习者训练；价格也不等于 FLOPs。验证信号弱、覆盖饱和或样本成本倒挂时，较强教师、混合供应和可信人工轨迹仍合理。<!-- source-family:SF-2024-ARXIV-2408-16737 -->

生成语料的分布也可以在逐token采样时改变，而不只在完整回答后筛选：固定较强生成器与较弱或较早checkpoint，在同一prefix内以两者log概率差重排候选，再限于较强模型的高概率支持采样，形成完整synthetic corpus供新模型训练。[一项受限语料对照](https://arxiv.org/html/2510.08245v1#S4)把这种生产策略与普通采样、只加支持mask分开比较；部署的新learner并不因此需要双模型解码。概率比不是事实标签，支持截断也可能丢长尾，生成时的局部优势不能直接转成预训练后能力。应保存两生成快照、prefix来源/tokenizer、mask/截断、真实语料配比与训练/评价选择人口；按每任务挑最佳checkpoint的结果不能当一个默认artifact的独立成绩，较低PPL也不保证其他任务更好。全部双模型采样/驻留、语料存取、混比与decoder搜索、重复训练/选择和独立质量回归均费；相对专长、覆盖或净质量失配时，保原真实来源、普通采样与静态mixture，不由synthetic数量或对比名称批准新知识、普遍推理提升和净省算力。

<!-- source-family:SF-2025-ARXIV-2510-08245 -->

指令合成还可以先规划要生成什么，再写instruction和target，但生成器的计划不提供正确标签。可验证题的一条[受限数据分支](https://arxiv.org/html/2507.23751v1#S3)要求多份解答的多数与自产target一致后才保留；开放题则只造prompt，由另一套多回答/reward过滤形成偏好。两条路径的selector与监督资格不同，一致可能共享错误，最差reward也只是给定RM下的质量代理。Seed/计划/生成器、自产target、候选与过滤版本须共同保存，分别验数据支持与后续训练；过滤后数量和每epoch token改变，不能把全部收益唯一归计划或声称等计算。全部造数、多候选/过滤、RL/DPO与独立旧能力回归均付费；标签、覆盖或净质量不足时，保可信真实数据、普通self-instruct和独立可核监督，不由自产共识批准新事实或普遍胜过人工数据。<!-- source-family:SF-2025-ARXIV-2507-23751 -->

网页里的问句也不等于真实用户的提问。FAQ 模板、搜索优化和机器生成页面会把某些问句反复刊登；按网页出现次数构造 QA 训练配比，测到的是发布/抓取频率，不是人类需求频率。若目标是服务真实用户，来源 host、页面用途、采样单位与真实交互日志的可用性必须分开记录；后者又带来隐私和代表性约束。网页问句仍可作为语言覆盖材料，只不能在没有校准的情况下充当需求分布。<!-- semantic-body-binding:SF-2026-ARXIV-2609-24106 -->

文档合成 QA 还隐含两次选择：先决定哪些 span 变问题，再决定如何依据它回答。局部显著 markup 会反复吸走 question 预算，不可信原文指令又可能污染 answer；更多同源题或更大 generator 不补未选证据。[一项受限生成环节对照](https://arxiv.org/html/2606.32002v1#S3)中，外部指定 sentence target 可缓解 anchor 偏置，却可能漏跨句关系；静态过滤降低注入仍留残余，字符 retention 不是语义保真，也未证明训练后遗传或普遍防御。应分别保存原 chunk、目标/抽样、generator/answerer 与过滤谱系，独立验覆盖和答案；更多 prompt、生成/过滤及下游训练回归均计费。支持或安全未闭时，保留可信原文、人工 target 或较窄 curated QA，不由流畅或数量签发监督干净。<!-- source-family:SF-2026-ARXIV-2606-32002 -->

所以数据工程的目标不是让磁盘尽可能满，而是构造一个有来源、可解释、可复现、与能力目标匹配的训练分布。

## Collection protocol 为什么先于 Filtering 定义数据

“先收集、再清洗”容易让人误以为 raw data 是自然存在的客观样本。对语音、图像、交互轨迹、
专家示范和安全数据，样本往往由采集系统主动产生：向谁提问、展示什么刺激、允许多长回答、
在什么环境记录、由谁标注，都会决定哪些行为有机会进入 dataset。

```text
capability / deployment target
-> target population and task
-> collection or elicitation protocol
-> annotation and quality-control policy
-> governed data partitions
-> train / validation / test split
-> model outcome
```

因此 collection protocol 不是 filtering 之前的中性搬运步骤，而是 `q(x)` 的上游生成机制。
例如，scripted read speech 可以控制音素覆盖、说话人和声学质量，适合语音合成；自然环境中的
image-prompted description 更容易产生 spontaneous speech、停顿和 code-switching，适合另一类语音识别
分布，却增加转写、内容审核和复现成本。后者没有让前者过时；两种 acquisition path 服务不同的
task contract，混在一个“speech hours”数字里反而会丢失最重要的语义。

专家知道得更多，有时会让示教缺少学生需要学习的探索过程。一个条件分支只遮住示教者即时画面的一部分，迫使其通过接触、移动或历史线索寻找目标；采集端仍记录未遮挡观察，随后训练和部署的学生也读取完整观察。[受限示教研究](https://arxiv.org/html/2510.24194v1#S2)改变的是action/history与任务支持人口，不是让学生也失明、给训练图像加同一种mask，或把训练期特权teacher直接留到部署。展示给人的视图、保存的原观察、动作/历史与成功筛选应分别记录，让history模型有机会模仿探索而不把记忆当真实环境oracle。

少可见像素不自动量出更低的任务互信息，也不保证泛化更好：有限action/class、可实现expert与优化误差等条件下的sqrt(I/m)项，不能移成连续VLA或任意示教的通用收益律；m计任务而非全部steps。较轻遮挡可能增加有效探索，过强扰动却降低示教成功并使学生退步；Maze只是近似steps配平，Heist容量与成功轨迹筛选仍有混杂。预夹持单hole的有限实机也不证明开放操作安全。mask制作、人工/失败示教、额外接触探索和长轨记录、全部选参训练与实机质量/安全回归均计费；可辨信息、探索安全或净收益不足时保完整示教、较轻遮挡与短有界探索及原BC，不由更高状态entropy、新形状成功或更紧上界签无代价和任意任务泛化。

<!-- source-family:SF-2025-ARXIV-2510-24194 -->

标签来源还可只在适配时短暂开启，而不成为部署必需的输入：进入新的观测条件后，临时读取额外传感器，将它与常规图像配对采集一小批监督，再更新受资源限制的 decoder，随后关闭这份标签传感器。训练多见的信息不等推理时仍可见；采集时点、两路时钟/FOV、原始量程和无效值、实际更新集合与关闭后的读口应共同记录。额外 sensor 给出的是有噪且有限范围的参考，不是自动的环境真值。<!-- source-family:SF-2025-ARXIV-2512-00086 -->

[有限 MCU 深度适配](https://arxiv.org/html/2512.00086v1#S4)实际测试了短采集与局部更新，不把未来的自动 domain-shift detector 写成已部署能力；粗 ToF 未显式 warp 的对齐也不认证高分辨率几何。仅更新末 decoder 可以减反向状态，却非所有架构都最省，仍会损部分质量；一 epoch 的能量与全轮适配不能混为同质量费用。标签硬件/采集、预处理、外存/训练、关闭与独立新场景回归都计费。标签、对齐或质量不合时，保原模型、受控采集/人工校准与较保守更新，不由暂时有监督、低功耗或少片上字节批准自动域适应、量程外深度和物理安全。

学习时的信息价值还要与执行既有动作的输入需求分开：对同一learner比较新增状态观测或更新机会，再把已记录动作固定重放，可检验某些信号帮助的是策略形成还是这条动作的继续执行。[受限RL信息反侧](https://arxiv.org/html/2512.08463v1#S3)中，重放撤去反馈不等重新训练一份无该输入的policy，更不证明在线反馈普遍多余。采集/更新权限、训练轨迹和固定动作人口应分别保存，不能从一次成功重放倒推学会策略无需信息。

这只提供模型学习支持的条件边界，不引入原领域的科学结论或通用信息定律。全部探索、更新、轨迹保存和独立新初态/扰动回归都计费；同动作路径以外的环境变化仍可能需要反馈。分布、学习或执行支持失配时，保原观察、可信示教/反馈与完整训练基线，不由固定replay结果批准状态无用、技能已泛化或控制安全。<!-- source-family:SF-2025-ARXIV-2512-08463 -->

采集目标还应按缺失的监督类型定义，而不只要求caption更长。对同一组图片改变annotation instructions，可以区分本来会提的对象属性与默认省略的空间、计数、否定或时序；[有限caption对照](https://arxiv.org/html/2602.23351v1)中，强制长回答没有补出所有类型，明确类型提示也不对每类都优于原协议。Keyword出现只是字面候选，不认证图中关系正确，静态照片无法决定的before/after更须保留不确定。该100图协议没有完成大规模预训练验证，另一个等规模26K计数mix实验同时改变来源与内容，不能只归因词类比例；有限scale趋势也不证明无限扩容不可能。人工标注、truth核验与再训练付费，参与者/图片人口和下游预算均限制外推。缺类型时保留专门任务标注、原简洁caption及held-out关系验收，不让长度或合成文字签发真实监督。<!-- source-family:SF-2026-ARXIV-2602-23351 -->

长轨迹监督还要保留“哪些内容跨时间成立”，而不只给短 clip 加长 caption。[GameVerse 的受限构造](https://arxiv.org/html/2610.37257v1)从长视频按 cut 与语义变化取得连续片段，将 global static、local static、dynamic events 与 agent actions 分开，并让局部说明沿事件边界对齐；同一段还保存估计相机轨迹及其过滤资格。这样静态场景不必在每个动作后重写，环境事件也不被误当成主角动作。低相机运动并不等于场景没有变化，恢复部分固定视点、内容仍演化的样本可避免把这类监督一并过滤。估计轨迹的平滑与跨估计器一致、模型生成 caption 的时间对齐，都只是有噪资格，不能变成 engine ground truth、真实动作或已识别的物理因果。

在固定 HY-World backbone 上追加这份数据训练后的有限生成改善，支持共同保存连续时间与监督角色，却不隔离片长、pose 和 caption 各自收益；“长程失败来自数据而非容量”仍超出其对照。库中有两分钟片段，也不代表每个适配实验都直接训练两分钟窗口，评估的 60 秒 reference 相似度亦不证明多分钟闭环稳定。应同时绑定原视频/切分、相机 producer、静态与事件/动作时域、审校人口和实际训练窗口，分别验几何、语义及下游 rollout；人审仍有 hallucination 与 temporal mismatch，不能由高平均分覆盖全部条目。长视频处理、pose/文字模型、过滤与适配训练都付费；标签、时间支持或泛化失配时，保留可信短窗口、显式相机/事件校验与较窄监督，不以总小时数或更长 caption 批准无限稳定。<!-- source-family:SF-2026-ARXIV-2610-37257 -->

### 标签的真值、分歧与裁决不能合并

先分清标签声称了什么，再决定用几位标注者、多少模型候选和哪种裁决协议。尤其是 truth-state，不能只靠自然语言否定词携带：

把“该命题为假”写进训练文本，看似已经标注 truth state；但 fine-tuning 可能学习命题内容而忽略否定或 fiction wrapper，使模型随后更相信被否定的 claim。数据合同需要把 proposition、truth label、scope 与监督目标结构化分离，并用训练前后 behavioral canary 验证否定信息是否真的改变预测。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13829 -->

现有证据来自特定模型、语料和问法，不能证明所有否定文本都会反向强化。结构化标签和对比样本也增加数据构建成本；canary 不能稳定复现时，应降低该数据分区权重、加入正反对照，或不把自然语言 wrapper 当成可靠 truth annotation。

标注预算紧时，模型可以作为辅助标注者，而不直接成为最终标签 owner：先让一位人工标注者与模型分别给标签，再把两者冲突及模型重复输出不稳定的实例交给另一人裁决。裁决者可看到候选标签，却隐去来源、打乱呈现顺序并允许另给答案，以减轻来源锚定；模型多数票只是提议，重复一致也不等正确。每条数据应同时保留原提议、重复分歧、裁决路径和最终标签版本，不能把较少人工调用直接签为 gold。

这种节省要与另一份完整人工标注协议比较，而不是只统计人机同意率。[受限标注对照](https://arxiv.org/html/2603.25269v1)显示重复输出更稳定、大模型更大，都不保证更接近人工判断；终标签与多人裁决参照的一致性，也不排除共享指南与候选标签带来的共同偏差。全量标注、重复模型调用、争议复核及参考集都付费，被裁决实例数不是实测时间或普遍成本倍率。分歧规则、人口或指南变化时应重新核验并保留完整人审、独立事实验证或 Unknown，不从协议间 agreement 宣布标签真值。<!-- source-family:SF-2026-ARXIV-2603-25269 -->

人审预算还可以由critic提出分布，而不只在模型与人类已经发生分歧后裁决：先保存全池机器标签，再由看过实例与候选标签的critic排名疑似错误，抽取部分实例给人核验，让原/修后标签共同供下游训练。[受限主动纠错分支](https://arxiv.org/html/2511.09833v1)将“哪里值得人看”和“修后数据怎样进入loss”分开；critic高分不是错误真值，未选中也不等机器已正确。若消费inverse-probability差损失，须记录实际入审事件与合法的正inclusionprobability、人工参考及两份loss身份；固定数据条件下的正支持修正，不延伸为硬阈值零支持项的全池无偏，也不由期望入审数等于预算保证每次不超硬cap。改成依赖抽样或确定阈值后，权重/方差和未审支持须另验，不能继续继承原独立采样保证。全部机器标注/criticism、前置gold校准、抽样/人工与训练选参和独立持出回归均计费；人审指南、支持覆盖或真实下游质量失配时，保原/修后谱系、少量随机探索或较完整人工核验与可信标签，不由少人审、较强critic或局部接近fullhuman批准全标签真值、相同参数与部署安全。

<!-- source-family:SF-2025-ARXIV-2511-09833 -->

数据错误候选也可以由一份可执行的混合树提出，而不只让一个LLM直接给cell贴标签：LLM生成rule、待训GNN与leaf组成的浅树，再从样本的root-to-leaf路径提取各节点branch标签，训练表格图上的局部读出后对整表执行；多树结果另交EM估计潜在label与各树可靠性。[TreeED/ForestED的受限分支](https://arxiv.org/html/2512.07246v1)把程序结构、模型拟合与聚合分开，路径标签仍是模型自产监督，不是外部error真值，可解释的节点名称也不完全解释GNN内部函数。JSON可解析/代码可执行不证明图无环、规则语义正确或运行权限安全；部署须另验结构、执行隔离与独立gold支持，未验就不能自动改可信数据。共用LLM、profile和同一表会产生相关错误，conditional-independent EM下的likelihood改善不保证真实accuracy或逐cellconfidence单调，更不能把高共识当99.99%校准。全表图构造/采样、所有LLM树与路径、每节点训练/整表执行、EM和独立真标签/规则回归均费；结构、标签或预算失配时，保可信确定规则、较窄model-assisted候选和人工裁定，不由程序路径、更多树或自洽概率批准自动真值、生产执行安全与全规模净省费。

<!-- source-family:SF-2025-ARXIV-2512-07246 -->

同一item采几份标注，也应由要学习的信号决定，而不只用统一多数票预算：可以保留逐item的经验标签分布，在固定item与annotator人口下，按不同标注数重抽样并训练，分别测分布拟合与哪些item更易引起分歧的排序。[受限NLI对照](https://arxiv.org/html/2605.29797v1#S5.SS3)中，KL接近全标注收益的速度快于entropy相关；这不是‘十人总够用’，也不使人类分歧成为事实真值。均匀label smoothing给各item同一target软化规则，不能据此替代item-specific分歧监督；但高分歧切片也可能不劣于昂贵soft labels，清楚无歧义时硬标签仍合理。须同时保存item划分、annotator pool、子采样/训练seed及checkpoint选择目标，支付标注、重复训练和独立人口验证；指标、类数或人群变化后重画曲线，不用一个汇总校准分数替所有标注需求签字。<!-- source-family:SF-2026-ARXIV-2605-29797 -->

清理争议标签还可先检验它是否存在可支持的解释，而不直接把多数票当唯一gold：为每个label生成多份解释并允许弃答，再按给定context逐份评分，仅在该label全部解释低于阈值时移除。[受限NLI分支](https://arxiv.org/html/2511.08949v1#S3)区分标签多义与错误，却没有把模型能编解释升级为事实支持；解释数量也不是人的概率分布，人工格式/语言清理仍有权限和费用。更多context可过严删真，阈值在分析集选择、下游F1提高而分布KL恶化均须保留，不能由更一致标签批准全自动真值。解释生成/交叉context、人工过滤、选阈与全部微调回归均计费；支持、人口或下游质量失配时，保原逐人分布、可信人工裁决与Unknown，不为整齐硬标签抹掉真实歧义。
<!-- source-family:SF-2025-ARXIV-2511-08949 -->

当标签种类多、逐类二元询问又太贵时，还可先改变每次标注的竞争支集：将语义较易区分的标签放进同一小组，让模型各组选一个候选，再只对这些候选逐一询问关系是否成立。[M-BRe的受限分支](https://arxiv.org/html/2509.07730v1)由此在一次全标签分类和遍历全部标签之间分配请求，但后级复核不能找回组内已漏掉的正确标签；全否、单肯定与多肯定也不是同一个置信门，生成token的最大概率均值不能直接当标签正确率。分组数改变候选支持、调用量和最终集合长度，命中式分数提高可能伴随计入预测集合长度的分数下降，不能从某个任务峰值选出通用最优组数。分组/示范与全部提案、复核、阈值选择、下游训练及独立标注核验都应计费；原伪码的空组/选择规则和训练顺序说明未闭时，不补成确定配方。类分布、校准或净预算失配时，保留全标签/逐类询问与可信人工裁决，尤其要给漏选和全失败输入留下可补标签的路径，而不是把较少请求签为同质量监督。
<!-- source-family:SF-2025-ARXIV-2509-07730 -->

若为了降低标注门槛，协议只允许人在模型候选中择优或拒绝，却不能编辑或直接构造候选，质量门还会遇到支持域限制：相对最好不等于达到可用标准，所有候选都失败时，更严的筛选只会继续删掉最需要正监督的输入。这不同于前述允许裁决者另给答案的协议。[原机构披露](https://ai.meta.com/research/publications/sam-3d-3dfy-anything-in-images/)给出人机协作的3D监督路线，[后发精确稿](https://arxiv.org/html/2511.16624v1#S3.SS2)进一步把数据分成被选正例D+、独立质量评分r和较不偏好的候选D-：按当轮质量bar筛历史collection，SFT消费接纳的正例，偏好训练再消费与它关联的较差候选，不能把三者合为gold；形状择优之后还须另对估计point cloud标位姿/位置/尺度，不由形状偏好批准scene alignment。当整组候选不能过bar时，可将其中部分真失败分类、去重，再交有直接构造权限的专业人员补标签，而非仅换更严格的judge；专业人员对不可见几何仍依赖上下文和对称等假设，生成mesh不等真实测量或接触/稳定性保证。后稿的阶段消融支持有限补样价值，但数据与训练预算共变，且一个后续DPO阶段的vIoU反退，不能把全流程增益唯一归给专家或称各指标单调。多模型/检索、重复生成、择优与评分、失败分流、专家构造、空间对齐及各轮训练评估均付费；预算、标签可靠性或目标覆盖不成立时，保留可信真实标注、较窄支持域与显式Unknown，不能把“人已选过”当作全部困难人口已有监督。<!-- source-family:SF-2025-META-SAM3D-OBJECTS-NOV19 -->

当整组生成候选都不够好时，除了请专家直接构造标签，还可以从已有高质量参考出发制造对照：保留原图作为候选正例，对局部显著区域做受控重生成，得到与它共享大部分内容的负例，再记录筛选器为何认为差异足以形成偏好。这把监督支持从当前generator的候选池移到外部reference，并不让“真实图”天然成为gold；摄影风格、色彩与偏好代理的选择都会改变训练人口。[RealAlign的受限分支](https://arxiv.org/html/2605.19839v1)还先用real对自产样本做分布warmup，再接pairwise优化，以缓解reference与原policy的支持失配；生成reference亦可有效，不能把局部收益唯一归因真实来源。参考/文字条件、退化器与mask、筛选阈值和训练阶段须共同版本化，原图获取、负例生成、筛选、warmup及偏好训练全计费，并用未参与筛选的质量/人评另验；差异无效、风格覆盖或独立质量回归时，保留可信人工pair、原生成监督或更窄支持域，而不以较少pair批准同总预算与通用偏好保持。<!-- source-family:SF-2026-ARXIV-2605-19839 -->

外部参考还可以成为重建目标，而不只作为偏好正例：保留真实视频，再按其landmark与属性合成不同身份的输入，经过合成、拼接修补与筛选后，让学生读取该输入和原身份参考、重建原视频。这样把难以取得的跨身份输出真值改写为“合成输入→已有真实目标”，但真值只属于原视频；合成输入的运动保真、筛选支持和真实跨身份部署仍是额外假设。[DirectSwap的受限造对](https://arxiv.org/html/2512.09417v1#S3)用landmark误差与realism阈值反复生成，并在身份分离的合成输入测试上比较；人看着真实、身份/姿态代理提高，不认证任意真实换头的配对gold，也不能将数据、双canvas和重建loss共变的收益唯一归给某个模块。原视频/身份参考、teacher、landmark与分割器、修补/筛选阈值、重试人口和train/test身份须共同保存，全部造数、丢弃重试、训练与独立真实输入回归均计费。合成器、运动或真实域质量失配时，保可信原视频、较窄合成任务与独立人工核验，不让未遮mask或完整目标图替全部隐藏内容和真实部署签证。<!-- source-family:SF-2025-ARXIV-2512-09417 -->

合成退化输入时，还应把“哪些位置要求修补”与“哪些原像素可作监督”分开：从单图几何与光照模型提出新高光，和原图已有高光并成待修mask，却只在可信target区域计算重建监督，排除原本已饱和、无法由该图恢复真实diffuse的像素。[UnReflectAnything的有限分支](https://arxiv.org/html/2512.09583v1#S3)用冻结视觉特征与独立高光/inpaint读出消费这份数据，但生成器和几何teacher误差仍会传播；无真实配对不等所有hole已有gold。自然无参考图的NIQE/反光代理与有reference的重建分数应分报，不能由更自然外观认证真实材质/几何；透明、缓变高光和亮白结构仍可被误删。原图、几何/合成器、已有高光阈值、待修mask与可靠监督交集应共同留存，全部合成、encoder/head/decoder训练与独立保留区域回归均计费。监督或mask资格不足时，保原图/显式未知、可信配对与更窄修补域，不让生成结果替原始证据或临床真值。<!-- source-family:SF-2025-ARXIV-2512-09583 -->

Agent训练语料中的“原生交互”也须按生成权限拆开：利用未来 PR diff 选择相关文件，再由模型重建任务 summary，能提供带工具格式的上下文，却不是当时真实 Agent 已观察的轨迹；在容器环境实际调用工具、运行测试得到的记录则有不同 observation provenance。两流都可用于训练，但重建依据、环境版本、过滤前人口与 passing selection 不能合成一个“真实成功轨迹”标签。[受限 agent-native 预训练](https://arxiv.org/html/2601.18418v1)还将全部tokens的预训练与mask user/tool的SFT区分，并改变阶段/数据预算，局部结果不证明某一来源独自造成普遍推理能力。重建、环境执行、测试过滤和训练都计费，test-pass仍非correct；来源泄漏、分布不匹配或任务回归时，保留真实日志与独立验证、分流训练及普通语料，不让格式或未来diff替当时观察签证。<!-- source-family:SF-2026-ARXIV-2601-18418 -->

同一任务的两份监督也不能因目标字段相同就被当成可互换标签：点击记录测的是带曝光、位置与用户选择条件的行为，语言模型对文档的相关性标注则消费文本及给定候选上下文。一条[受限双源比较](https://arxiv.org/html/2511.06635v1#S6)先用语义标注初始化，再按query频率安排两种loss的更新；频率可提示哪类输入有较多行为支持，却不是标签真实度或哪份监督更好的oracle，去偏还需要可识别的propensity与足够支持。Listwise标注比pointwise多看其它候选，不能把协议差全部归给来源。若进一步让两个独立sigmoid给非负loss乘权，而没有非退化约束，权重同时趋零也能减小目标，不能自行补成归一mixture或宣布真实实现已坍缩。须共同保存曝光/频率时域、标注者可见字段、负例资格、各loss与权重梯度路径、预热/交替时钟，并分别验独立人标、长尾与旧排序质量。全部日志处理/propensity、模型标注与摘要、配比搜索和ranker训练回归都计费；监督、支持或净质量失配时，保可信人标、明确分源的固定loss与原排序器，不由更多标注、较便宜单次调用或一个频率gate批准普遍监督优势及净省费。<!-- source-family:SF-2025-ARXIV-2511-06635 -->

真实交互日志也可能需要先重写标签的时间支持，再交给训练：将后来检测到的宏动作向前补给一段未标注帧，并在重叠区间按专家优先级选择标签，可以把稀疏事件变成较密的state–action监督。[受限回放构造](https://arxiv.org/html/2508.21365v1#S3)改变的是模型应预测哪类动作及其目标时域，不是恢复当时已观察的未来，也不证明被覆盖的动作不合理或新标签最优。观察时刻、事件时刻、回填与覆盖窗口、冲突规则、专家来源及最终target须一起版本化；规则未披露完整时不按类别编号补造排序。与这份回放标签相等的奖励只验约定目标，不能替代真实环境长期回报或行动安全，流畅解释也不认证决策原因。采集、重标、专家与teacher准备、训练及独立轨迹验证均付费；时域不明、标签冲突或部署回归时，保留原始事件、可信人工审校与显式预测任务，不以更密监督签发真实交互能力。
<!-- source-family:SF-2025-ARXIV-2508-21365 -->

policy实际走出的路径偏离原指令时，继续把原文字与这些动作当成同一监督对，可能制造语义错配；另一个分支让teacher观看已经执行的path，为它后验生成新指令，再用相同实行动作作第二份imitation target，同时保留原expert监督。[受限hindsight重标对照](https://arxiv.org/html/2607.01754v1#S3)把动作探索与语言标签生产分开，不是证明走偏路径已经完成原任务或学生获得独立恢复机制。全局图文相似和landmark nouns只能给标签权重提案，不能认证动词、顺序和每条指令保真；未闭的负权或空名词处理也不照补recipe。实际path、原/新instruction、teacher与权重来源须一起保存，全部探索、teacher前向/对齐、额外CE及新旧指令—动作回归均付费，单位时间造对数不代全训练净速。标签、路径支持或原任务质量不合时，保可信expert/原日志、人工审校与较窄hindsight样本，不由流畅新指令把失败追认为成功或签发真实导航安全。
<!-- source-family:SF-2026-ARXIV-2607-01754 -->

专家界面的操作日志还可以成为候选监督，而不是先要求人完整写出理由：记录dwell、pan和zoom，按时间/倍率阈值提出ROI，经重叠合并与包含剪枝后，让AI读取图块、任务及可选口述草拟解释，再由人接受、修改或拒绝。[这一受限采集分支](https://arxiv.org/html/2510.04587v1#S4)保留的是观察行为与派生说明，不是原始思考录音；停留不等真正注意或决定理由，面积筛选又会损失上下文，接受AI解释也可能受锚定，不能追认原先真实如此推理。应绑定原图/主体与采集人、viewport坐标变换、时间/倍率阈值、ROI筛选及AI提示/人工修订，分别验位置支持、解释内容和下游效用。本稿实际训练的是ROI检测器YOLOv5，预测crop再供冻结VLM消费，不是把全部解释拿去对同名VLM做SFT，更不让行为预测轨迹继承专家权限。日志采集/工程接入、AI草稿、人审、检测器训练、crop/VLM与独立新任务回归均计费，局部打字节省不包含所有navigation或全生产费。日志支持、解释资格或下游质量不稳时，保原图/真实人工标注、较窄ROI与不带因果解释的行为记录，不由专家确认或更快制样批准思维faithfulness、诊断能力与普遍净省费。

<!-- source-family:SF-2025-ARXIV-2510-04587 -->

工具交互训练的环境还可以由本地 corpus 和确定消费接口承担，而不让每条 rollout 调外部搜索服务：从源页产生问题后将该页从可检索集合删除，再以实际浏览补充页面；同一 page ID 同时连接混合搜索的向量结果与完整正文 browse，保留两个消费者的一致来源。[LiteResearcher 的有限实现](https://arxiv.org/html/2604.17931v1)用当前策略的 pass-group 难度过滤训练任务，但删源页不封住镜像、问答重叠或其他泄漏，pass 全失败也不证明任务不可解。索引、抓取时间、页面版本、QA/teacher/judge lineage 与工具响应合同须一同保存；本地工具响应更快或 API 标价为零不等完整环境免费。抓取/去重、页面全文、embedding/index、磁盘/cache、on-policy 筛选、SFT/RL 与验证都计费，长轨迹调用外部 summary model 还要另列。覆盖、时间冻结或本地—在线工具差异不合格时，保留冻结小库、真实在线验证或原训练任务，不从最终线上分数直接归因本地环境优于在线采集。<!-- source-family:SF-2026-ARXIV-2604-17931 -->

历史也可以只控制怎样采集，而不成为执行者的提示：让独立collector从旧尝试构造触发规则，在当前actor自己提出的动作中，从相同conversation与workspace checkpoint短程执行一对分支，再只延续并导出被选中的连续轨迹。[SWE-Trail的受限分支](https://arxiv.org/html/2611.02074v1#S3)把历史、比较目标与落选分支留在采集侧；导出须核相同起点、tool-result配对和最终workspace身份，不能事后删掉advice就认定动作从未依赖它。短程selector仍可错，候选没有提出有用动作也无法靠选择恢复；更多采集成功或更严选择不保证训练后的任务收益。历史制备、编译、全部候选与落选执行、隔离恢复、训练及独立任务回归均计费；其费用对照有未记compiler与既存history边界，不授完整净省。恢复、隔离或下游质量不合时，保独立采样、原始完整记录与可信示教，不把collector特权复制给部署actor。
<!-- source-family:SF-2026-ARXIV-2611-02074 -->

### 采集授权与拆分边界

主动采集还要求把 ownership 与 policy 下沉到 partition，而不是只给顶层 dataset 一个名称：

```text
partition identity
+ source / collecting organization
+ population, task and recording environment
+ speaker or subject identity policy
+ consent scope and withdrawal path
+ license and derivative obligations
+ schema and annotation version
+ split rule and group-disjoint key
+ manifest digest and supersession history
```

同一 dataset 中不同 provider、语言或模态可能拥有不同 license、consent scope 和可删除性。顶层页面写着
“open”或“permissive”不能替代 partition-level authorization；论文、发布页和 dataset card 对规模或许可
不一致时，也不能挑选最大的数字继续训练。Consumer 应锁定实际读取的 immutable manifest、schema、
policy 与 digest，并把 correction、withdrawal 和 supersession 传播到 derivatives 与 checkpoint lineage。

网页采集还要分开“crawler 是否抓取这个路径”和“所得内容被声明可用于什么目的”。按 provider 分别写 robots 规则在消费者少时直接有效，跨 provider 表达同一用途偏好则会重复配置。[一份用途信号草案](https://www.ietf.org/archive/id/draft-kelley-aipref-training-preference-signal-00.txt)提出复用 robots 的路径匹配语法，以 `__usage_ai-training` 单独查询生成式 AI 训练用途偏好：`User-Agent: *` 不参与这个用途查询，没有该 token 表示未表达偏好，而不是许可；原 crawler product-token 规则仍独立适用。可抓取不能推出可训练，用途偏好也不等于阻止抓取。

因此采集记录可另存获取时生效的 robots 快照、路径与用途查询结果，并保留专用 policy 及私约的优先关系；这是该草案的偏好元数据语义，不替代有权者许可或法律判断，也不证明历史内容已获授权。精确 `-00` 是 individual Internet-Draft、尚非 RFC；OpenAI 的[支持公告](https://openai.com/index/helping-websites-express-ai-training-preferences/)承诺未来实施而非已验执行。保存与解释快照增加 lineage 成本；消费者未支持、来源冲突或授权不明时，保留现有 crawler 控制和独立授权核验，不把自愿信号当作训练准入的唯一凭证。<!-- source-family:SF-2026-AIPREF-TRAINING-PREFERENCE-00 -->

Train/eval split 同样属于采集合同。随机按 rows 切分可能让同一 speaker、用户、文档或 session 同时进入
train 与 test，从而把 identity overlap 当成泛化。系统应先声明 deployment 中需要泛化到什么单位，再选择
speaker-disjoint、user-disjoint、source-disjoint、time-based 或其他 group split。未公开 split algorithm 时，
`80/10/10` 只说明比例，不能证明 leakage 已被控制。

删除 transcript 中的直接 PII 也不等于匿名化完成。Voice、face、writing style 或行为轨迹本身可能携带
可推断身份和敏感属性。更可靠的设计要同时保存 collection purpose、risk review、access/retention policy、
withdrawal semantics 与 downstream-use boundary，而不是把伦理问题压缩成一个 `pii_removed=true` 字段。

## 数据分布就是优化权重

Pretraining 最小化训练分布上的期望 loss：

```text
R(theta) = E_(x ~ q)[L(theta; x)]
```

实际只能使用有限数据集：

```text
R_hat(theta) = (1 / n) * sum_(i=1)^n L(theta; x_i)
```

如果数据来自 `K` 个 domains，可以把采样分布写成：

```text
q(x) = sum_(k=1)^K alpha_k * q_k(x)

alpha_k >= 0
sum_k alpha_k = 1
```

`alpha_k` 不是中性的 loader 参数。它决定每个 domain 产生梯度的频率。代码占比增加，可能提升代码能力，也可能压缩自然语言、特定语言或长尾知识的有效训练预算。

数据配比因而是一种多目标优化：不同 domain 的 loss、能力收益、重复率、质量和合规成本并不相同。不存在脱离模型规模、token budget 与 Evaluation 的通用最优比例。

当本步的域权重固定、各域采用相同的样本 loss 定义时，期望梯度也按这些权重混合：

```text
g(theta) = sum_k alpha_k * E_(x ~ q_k)[grad_theta L(theta; x)]
```

它不是“每个域都先学好，再取平均”：不同域的梯度可能相互促进，也可能相反而抵消。若 controller 根据 checkpoint 改变下一步权重，变化的是下一步的采样目标；除非另有明确的可微优化设计，trainer 并不通过这条控制规则反传。比较配比时既要固定抽样单位，也要固定 loss 的归一方式，第28章再解释这些梯度怎样形成实际更新。

### 一个三域配比小例子

假设训练每 1000 个 sequences 期望采样：

```text
Web   alpha_web  = 0.60 -> 600 sequences
Code  alpha_code = 0.25 -> 250 sequences
Math  alpha_math = 0.15 -> 150 sequences
```

若原始数据库存量为：

```text
Web  = 90%
Code = 8%
Math = 2%
```

那么训练分布已经对 Code 和 Math 做了上采样。若 token budget 固定为 `N`，增加 `alpha_math` 不会凭空增加预算，而是在重新分配其他 domains 的训练机会。

“数据占比”要看拿什么做分母。按文档抽样，描述的是某个域被抽到多少次；按参与 loss 的目标位置计数，描述的是它提供了多少次直接监督。两者都不是算力账：把订单前面的说明从 40 个 token 拉长到 4,000 个，仍只监督同样的两个答案 token，模型却要处理更长的前缀，答案位置也有更多历史可读。估算计算用实际执行的序列长度、位置和注意力布局；核对监督权重才看 [loss mask 和归一分母](29-sft.md#一个-loss-mask-小例子)。

例如两域各抽一条 sequence，一条有100个有效 token，另一条有900个。它们占 sequence 数各一半，但在对全部有效 token 求平均的 loss 中，占监督位置的是10%与90%；若先对每条 sequence 求均值再平均，两条的总权重又各一半。长度、mask 和归一方式没有锁定时，配置里的同一份 `alpha_k` 并不意味着相同的有效优化权重。这只是计量示例，不是推荐配比。

确定了比例的计量单位，才有办法比较“哪些域应该多占预算”。若小模型的配比排序可以直接复用，逐组小试最简单；若排序会随训练步数或模型大小改变，就不能把小试冠军直接交给目标训练。[Data Mixing Laws 的一条路径](https://arxiv.org/html/2403.16952v1#S4)对每个候选比例，先外推损失到目标步数，再外推到目标模型规模，以这些估计拟合配比到验证损失的响应，再提出一个比例，到目标规模真正训练比较。作者在受测 RedPajama 配比和 Pile 验证集上同时给出目标训练曲线与默认配比的外推曲线；只有测到的区间是实证。小试、拟合误差与再次训练都占预算，验证语料换了、域定义重切或外推降级时要保已验配方。目标是降低这份验证损失，不证明所有下游能力或每个语种都一定受益。<!-- source-family:SF-2024-ARXIV-2403-16952 -->

固定总量重分配subgroups时，还可先看预训表示是否已将它们分开，再决定配比试训值得覆盖多大范围。[受限allocation研究](https://arxiv.org/html/2512.09496v1#S5)的固定representation条件将组accuracy变化界为条件表示TV项加整体accuracy变化，后者不能删去；小TV不独保小风险、公平或无需该组数据。Binary粗组/仅配比改变且label先验条件，与full finetune/多attribute经验延伸不共用同一证明。应保存representation与可训练范围、group/label定义、固定K/alpha、投影/距离估计及各组和整体人口；PCA后估计距离不是高维population TV的证书，局部线性slope也非唯一因果或最优采比。四设置的有限重复与TV正则同时降低敏感、整体accuracy却下降超过.10，显示稳定不是无损。全部组元数据/标签、预训/embedding、距离估计、各配比试训和独立群组/整体回归计费；距离支持、组粒度或净质量不合时，保代表性配比、可信组覆盖与目标试训，不由表示相近自行删群或批准通用公平、精确最优分配。<!-- source-family:SF-2025-ARXIV-2512-09496 -->

数据控制面也可以先决定哪些domain在同一阶段共同出现，而不只给所有domain一个静态采样权重：用词项/分布距离与embedding关系提出有限分组，再将各组交给分阶段更新的基础模型和adapter，并限制每段参数漂移。[一条受限域分组分支](https://arxiv.org/html/2511.07198v1#S4)改变了共训支持与更新顺序，不使词面接近变成任务梯度协同或真实正迁移；相同输入分布仍可有相反标签，单看输入距离不足以给跨域风险作界。分组提案与训练后实际drift是不同阶段的信息，后者若进入前者的目标必须说明估计/试训权限；范数上限也不等旧函数保持，冻结旧adapter更不冻结继续更新或merge后的共同backbone。应共同保存domain/标签与split、关系proxy/尺度、partition和stage次序、各阶段token/epoch/optimizer及checkpoint/merge，另验原domain、旧能力和新任务；局部pair合并规则不自动给全局最优，未闭理论减项不当可执行risk保证。全部文本/embedding摄取、二次域关系计算、分组/系数/阶段搜索、试训与适配/merge和独立回归均付费；任务兼容、估计或净质量预算失配时，保原静态mixture、代表性重放/独立domain适配与较保守更新，不由更高synergy、较小norm或少数顺序近分批准普遍泛化界、零遗忘和净速。<!-- source-family:SF-2025-ARXIV-2511-07198 -->

用小proxy回归“大模型该选哪份mixture”时，先要让实验能辨别各domain的作用，而不只增加proxy数。若随机mix总靠近同一prior，domain权重共同变化，线性系数就难辨识；可在每域重复限制定义的capped simplex上，以随机permutation依次填满cap，其余置零，再拟合目标loss的线性归因。反序pair增加方向覆盖，拟合后在同一cap约束下按估计效用分配；这里改变的是proxy实验设计，不是证明域内容有独立线性因果，也不能将centered负系数直接解释为该域永远无用。<!-- source-family:SF-2026-ARXIV-2610-37390 -->

[受限顶点采样分析](https://arxiv.org/html/2610.37390v1#A5.SS4)只在uniform prior/equalcaps、倒数整数支撑数及明确noise/fullrank条件下给expected信息矩阵最优；相应独立reverse-pair可延续界，但其样本门槛超过实际swarm，多采样取best-conditioned design并未获该定理认证。Unequal caps与目标迁移仍靠实验验收，512/1024个proxy及每个target一次训练不提供跨seed普遍保证；1B部分BPB与4B PIQA也有反侧。域划分/截尾、全部proxy、cap与utility选择和目标模型回归都付费，采样无需调Dirichlet参数不等全流程无超参。线性、目标或资源支持不足时，保留代表性随机mix、原静态配比与非线性/目标模型验证，不凭漂亮条件数批准最终质量。

小代理能缩小配比搜索，但如果每次都训练同样大小的模型、跑到同一步数，容易在已经能排除的配置上花掉更多预算。另一条分支把下一次试验的配比、模型尺度和停止步数一起交给一个带不确定性的预测器：按目标指标的预期改善与估算训练成本权衡，决定是多做便宜试验，还是把当前较有希望的配比送到目标尺度与训练预算复验。代理观察和目标复验是两笔账；少量早期或小模型读数能提供线索，并不使候选排序跨模型、域或 evaluator 保持。[受限多保真度对照](https://arxiv.org/html/2503.21023v1#S4)用真实小规模训练记录构造预测器，随后报告的是模拟搜索的 FLOP 效果，不是完整集群节省。数据与训练配方、预测器拟合、每轮试训及最终目标评价都计费；排序不稳或目标预算太远时，保固定配比、代表性同规模试训和独立的目标模型验收，而不是直接按代理排序发布。<!-- source-family:SF-2025-ARXIV-2503-21023 -->

历史proxy在不同数据状态上试过配比时，还可以把“状态本身较好”与“相对配比变化较有用”分开拟合：以训练前可取得的质量/难度等统计为X，将log-mixture和训练后目标分数各自减去对X的预测，再用跨fold残差关系提出目标状态下的局部return向量。[受限双残差分支](https://arxiv.org/html/2607.01104v1#S3)改变的是mixture代理的估计对象，不由“事先选了配比”自行获得ignorability、overlap或真正因果识别；条件、历史support和训练/评价recipe不足时只能当有假设的预测。向量还须映回合法配比并经目标模型验证，有限候选预测靠前后的平均也是heuristic；负return的log目标可无上界，不能用截负归一化宣称一般exact最优，更不以未明确实现的trust region补保证。受测跨scale/新池平均收益仍有任务退步，covariate/estimator选择也消费验证样本。全部数据统计、proxy、crossfit/选择、候选搜索及目标训练/独立回归计费；支持、可识别性或净质量不合时保原静态mixture、代表性试训和独立目标评价，不让一个可解释系数自行删域或批准跨分布普遍迁移。<!-- source-family:SF-2026-ARXIV-2607-01104 -->

多轮示教还要声明采样单位：按完整对话的最大轮数分箱、对各箱取相同配额，可以改变长会话的曝光，却不等于每个turn位置、监督token或病例内容都均匀。[Format Inertia首版的受限重采样](https://arxiv.org/html/2510.01688v1#S3.SS3)观察到格式约束保持而后续提问信息价值下降，均衡长度后部分恢复；这些是模拟对话人口的条件反侧，不证明轮数是唯一原因或真实临床有效。应同时记录dialogue身份、长度bin/配额、逐位置与token曝光，并分开格式通过、每轮新增信息和完整会话结果。对全部历史取最大相似度会随比较机会增多，单凭它上升不能认证内生重复机制；需要匹配比较数的对照和独立进展标签。长对话的制备、完整训练/生成、judge与人审回归均付费，同对话数不是同计算预算；内容/标签或长度支持失配时，保留原分布、可信长会话补充与逐轮审校，不由均衡采样自行批准通用对话质量。

<!-- source-family:SF-2025-ARXIV-2510-01688 -->

部署数据回流时，还须把“谁采到样本”与“本轮从哪份权重训练”分开：一条[受限部署闭环](https://arxiv.org/html/2511.19647v1#S3)由上一轮模型产生任务输出，用外部目录匹配与局部结构规则筛出候选标签，累积历轮集合，再从同一原始基础模型重训，而不是自动延续上一轮参数。这要求逐轮保存采集checkpoint、原始/接纳人口、过滤规则、标签依据、累积manifest与训练起点；目录支持和模型一致都不等现场独立真值，过滤还会排除难例。有限任务改善与数据趋平台可以共存，专用控制/工程和人工干预没有被消除；全部部署、失败采集、筛选、重训与独立持出验收均付费，估计节省的人时不等净TCO。标签资格、困难人口覆盖或收益失配时，保原基座、可信人工样本与较窄任务回流，不由循环次数批准自驱泛化或无限自我改进。<!-- source-family:SF-2025-ARXIV-2511-19647 -->

当数据由不断变化的policy产生，保留全部历史也不必是默认最佳：固定下游controller而学习context estimator时，旧policy采到的状态可能偏离当前需要识别的条件。一条受限分支每轮均匀删固定比例，使样本经过多轮后的存活概率随年龄指数下降；它不是单轮优先删除最旧样本，也不以年龄判断标签错误。[必要比较与条件](https://arxiv.org/html/2605.00298v1)中随机/规则保留的优劣依模型而变，单点删除的强凸光滑分析还需要test梯度对齐，不能外推神经网或大比例批量删除。sumloss下固定regularizer也改变有效正则强度。真实context标签、轨迹生成、重训、缓存与当前/历史任务回归均付费；漂移不明显、稀有状态被忘或行为退化时保留完整数据、代表性replay或较弱衰减，删除数据不等于参数遗忘证明。<!-- source-family:SF-2026-ARXIV-2605-00298 -->

旧样本是否该保留，还可由同类的新标注分布检验，而不只看年龄：固定外部表示器，比较旧buffer与新到达同类样本的熵分布，触发差异后清除该类旧记忆，再以有限新样本重建replay。[AMR的受限分支](https://arxiv.org/html/2507.02310v1#S3)将“防遗忘”与“旧分布已过时”分开，但依赖标签、类别重新出现与固定ImageNet表示，不是任意未标注流的自动漂移识别；误报flush会丢掉仍有用的支持。应保存检测器/阈值、同类新旧人口、清空事件与重采预算，分验新分布适应和旧任务保留。最高permutation构造与有限三run只支撑该测试，tiny buffer失败且扩大buffer可缓解，不能据此普遍淘汰rehearsal。检测、重采/标签、重训及新旧独立回归均付费；类别支持、漂移证据或稀有覆盖不足时，保代表性replay、较弱衰减与人工确认，不把分布检验当标签错误证明。

<!-- source-family:SF-2025-ARXIV-2507-02310 -->

数据分布还会改变组合技能的优化几何，而不只是让高频项多出现几次。一个受限的乘法技能模型把每个技能写成未知的正负标量：若技能概率为 p_j、当前参数为 w_j、真实技能为 w_j*，令 A=Σp_jw_jw_j*、B=Σp_jw_j²，则 population MSE 为 (B^k−2A^k+1)/2，梯度为 kp_j(B^(k−1)w_j−A^(k−1)w_j*)。头部技能先获得较强更新并增强共享信号 |A|，因而可能随后放大尾部的有用方向；均匀分布下更弱的初始共享信号，并不等于更公平就更容易学。[有限理论与合成对照](https://arxiv.org/html/2604.22951v1)依赖已知乘法结构、固定正负技能、独立采样、偶数固定 k、理论中的 α>1 与小随机初始化等条件，不证明任意 Transformer 或真实语料都有相同保证；过陡的幂律仍会拖慢尾部。应把训练频率与固定均匀 test 分开，并保留随机/反向技能排序对照；分布构造、配比搜索与训练验收都付费。共享结构或尾部覆盖未经验证时，保留均匀/静态 mixture 与独立长尾测量，不由这条机制直接提高头部权重。<!-- source-family:SF-2026-ARXIV-2604-22951 -->

在交互数据中，改变采样还可能改变参与者对同一observation的隐藏状态belief，而不只是增加难例的梯度权重。一个[受限self-play分支](https://arxiv.org/html/2605.14379v1#S4)从示教访问过的完整simulator state重启，同时只给各player原有局部observation；这可跨过长控制序列的探索瓶颈，却会绕过对手此前的选择，改变同一信息集的条件人口，因而可能连原博弈的均衡都改变。给每次episode附root-start或dataset-start标志，可显式分开两个训练任务；但其理想恢复结论要求两套条件策略可独立变化并已达到均衡，不保证共享网络的有限PPO训练无干扰，完全没有root样本时更不能认证root行为。全局reset能力也不授权policy读取隐藏信息。所测小博弈支持这项选择边界，不授现实LLM自博弈的通用加速；示教采集、reset、全部超参搜索、均衡求值与原root人口回归均付费。支持或belief改变无法核清时，保留原根分布、来源标志与独立原game验收，不将重启训练等同于原任务的无偏重采样。<!-- source-family:SF-2026-ARXIV-2605-14379 -->

### 同一语料也要决定进入参数，还是留在检索索引

域间配比默认已决定把语料用于训练；但知识密集任务还有另一条资源边界：一份有限语料可以提供预训练 token，也可以保留为推理时可检索的外部 store。全进权重省去在线检索、适合广泛复用的能力与计算模式，却让知识更新和来源追溯依赖再训练；全放索引保留可更新的原文，却把召回、索引版本和请求时延带进答案路径。两者不是训练完再“额外加 RAG”的独立旋钮；同一批语料若分给两侧，训练分布与可检索覆盖会同时变化。<!-- source-family:SF-2026-ARXIV-2604-00715 -->

因此数据 owner 可在冻结模型结构、语料身份与总预算后，提出若干 `训练 token D + 检索 store R` 的分配点；第 28 章验证参数学习，第 76 章按固定 retriever、chunk/query 规则测召回与生成，Evaluation 再以相同任务切片、训练成本及推理开销比较端到端结果。知识查询更依赖来源可更新性时，索引可能替代一部分重复预训；推理/组合能力本身不足、召回质量差或检索延迟超预算时，增加 store 不会补上参数学习。联合试验增加索引构建、数据隔离、防污染和跨模型/任务校准成本，静态预训练配比及独立 RAG 仍是预算清楚、系统简单时的合理基线。现有受限证据只覆盖作者的 OLMo-2 30M–3B、DCLM 语料和 FAISS 检索设置；拟合出的交叉点不能当成通用数据分割比例或生产 SLO。<!-- source-family:SF-2026-ARXIV-2604-00715 -->

分配还可跨接收方发生，但可传输的task产物取决于双方已共享什么。若接收方预装相同raw reference与pretrained backbone，server可用target teacher选reference子集，仅传index与hard pseudo-label，让receiver本地训练；[PLADA v1](https://arxiv.org/html/2602.23358v1)以共享身份和本地计算换通信payload，不是整个任务成本小于1MB或无损模型迁移。按teacher pseudo-class人口分quota可缓解远OOD collapse，却不等真实类别覆盖，有些同budget切片反退。Bitmap本身亦随reference规模增长，压缩、preload raw/backbone、teacher训练和receiver算力都需结算；局部A5000训练可从约20分钟增至数日，不能把传输KB当端到端TCO。Pixel重复检查不排除重编码或预训练暴露。共同reference身份、pseudo-label语义或本地预算不成立时，保留显式数据、模型artifact或独立标注；通信节省不能替代held-out任务保真。<!-- source-family:SF-2026-ARXIV-2602-23358 -->

### Data Reuse 改变的是 Layer-wise Growth，不只是 Epoch 计数

在数据充足、样本近似独立时，扩大 unique corpus 是最直接的能力来源；数据稀缺后重复采样可以让优化器继续沿已有方向下降，却也可能把少数模式放大。更细的解释应把 reuse schedule、sampling bias 与 layer-wise relative norm 一起记录：data loader 拥有样本出现频率，training telemetry 观测各层增长，controller 才能判断重复是在加速尚未学完的结构，还是只强化已占优模式。

重复可能提高有限数据的 compute 利用率，也增加 overfitting、层间失衡和分布偏置；小数据上的速度收益不能自动变成更多 unique data 下的结论。数据充分或 reuse signal 与 held-out capability 冲突时，应回退更低重复率和静态 mixture。`arXiv:2605.20314v1` 的 §2–§5 只支持其 sampling-bias、relative-norm mechanism 与 interventions，§6 明确 repetition 何时不成立；它不证明重复数据普遍优于新增数据。

<!-- source-family:SF-2026-ARXIV-2605-20314 -->

比较少量高质量语料的多轮训练与更大unique语料时，还须冻结“一个token”代表什么：若各子集分别训练tokenizer，过滤会同时改变词片覆盖与fertility，相同token预算不等于相同原文字节或内容曝光；固定模型与序列配置下的模型FLOPs仍可近似匹配，filter/分词器等全流程费用另计。[German小模型的受限重复对照](https://arxiv.org/html/2604.28075v1)支持在所测人口比较强过滤后继续重用，不把结果归给重复这一单变量，也不授所有语言、规模或任务的普遍优势。数据版本、filter/teacher、tokenizer、unique内容和实际epoch须共同记录，独立任务与长尾/偏差切片继续验收；同family模型既打数据分又作输出judge，也不能独自认证真实质量。标注、蒸馏、分词器和完整训练均计费；重复噪声、覆盖下降或质量反退时，降低重用率、补充可信unique内容或回到原tokenizer/mixture，不用更多有效token抵消内容与安全退步。<!-- source-family:SF-2026-ARXIV-2604-28075 -->

固定每轮训练量，也不要求永远训练同一剪枝子集。可先冻结encoder与cluster身份，以簇规模的次线性幂分配epoch配额，再在各簇内重新抽样：配额控制head/tail曝光，跨epoch刷新控制有限原语料中哪些实例仍有机会被看见；两者不能混成一个“数据更均衡”的效果。[受限VLM四格对照](https://arxiv.org/html/2604.27932v1#S5)把static/dynamic和random/cluster分别比较，但簇只是表示代理，不是稀有概念的真值，重复尾样本也不会创造新证据。样本预算、实际抽取/重复规则、cluster版本与恢复cursor须共同记录；encoder、聚类、抽样和训练全部计费，同samples-seen下的额外开销不能用较大baseline的节费比例抵消。域漂移、尾部噪声放大或质量/净费反退时，保留静态子集、均匀抽样和独立长尾切片，不把某个幂次或更少unique rows当通用最优训练分布。<!-- source-family:SF-2026-ARXIV-2604-27932 -->

静态子集还可先在冻结feature空间优化一组连续prototype，再各自回选最近的原始样本，而不在每一步离散地增删语料。覆盖原池的最近相似度与prototype间排斥可以共同提出代表性，[一条受限代码数据分支](https://arxiv.org/html/2507.02378v1#S3.SS2)因此用较便宜的表示搜索换后续训练数据；连续点的目标却不自动成为回选后子集的最优性、唯一性或任务效用，instruction相似也不验证code功能。应保存encoder/实际读取字段、prototype与离散回选集合，独立核重复、功能质量和长尾；固定epoch而样本数不同仍改变训练tokens/steps，选择更快不能直接称同质量生命周期净省。全池编码、优化/检索、训练和执行回归均付费；表示、离散映射或真实质量失配时，保随机/分层子集、可信功能过滤与原数据，不由多样性loss或少样本平均分批准完整覆盖和通用最优选择。<!-- source-family:SF-2025-ARXIV-2507-02378 -->

已知哪些变换严格保持标签时，覆盖单位还可以从原始样本改为变换orbit：构造能区分orbit的表示，在商空间作farthest-first代表选择，再按原人口落到各代表的质量加权，而不让同一等价类占满标注预算。[GRINCO的受限分支](https://arxiv.org/html/2607.01089v1#S3)中，风险恒等依赖标签与分类器确实不变、每个orbit保一代表(K=M)并保原质量；有限epsilon覆盖的界还需有界/Lipschitz loss，不能直接授通常无界CE或实际uniform权重同一保证。MNIST所用七角集合不对复合闭合，裁切/插值也非可逆group动作，实际增强平均只能作为近似选择接口；冻结表示/平均还同时改变了表示与选样。有限分类有BADGE等更强的切片，覆盖更好不保证最终质量最佳。变换与标签资格、全部增强/编码、距离/贪心选择、标注及后续训练回归均付费；不变性、质量权重或净任务支持不合时，保原样本、普通cluster/均匀选样与可信标注，不由group名称批准任意增强删样和无损coreset。<!-- source-family:SF-2026-ARXIV-2607-01089 -->

### 双语词汇干预是可版本化的数据控制分支

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23885:start -->
直接混合多语言语料在资源充足、token 对齐自然形成时最简单；低资源迁移中，可以用词典驱动 replacement 或 mix 作为受控数据干预。词典 revision、替换比例、混合比例、语言对与 domain slice 必须进入 dataset identity，使收益可以与普通语料扩充区分。

显式 lexical bridge 能集中跨语言信号，也会引入多义词、语序破坏和领域偏差。exact-v1 只支持作者语言、语料和评估，不能推出词典替换普遍优于平行数据；语义噪声、目标语言退化或分布外漂移时，应回退原语料、经过验证的平行数据或更保守的混合比例。arXiv:2605.23885v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23885:end -->

词典干预之外，真实 web 中的双语 document 还可能是平行译文、句内 code-switch，或重复导航与 boilerplate；这些类型不能只合并成一个 bilingual ratio。翻译要求细节对齐和目标输出语言保持，跨语理解与 retrieval 则可能从混合语境学习共享表示，因此某种混语删除使翻译退化，不足以一并否定理解或检索能力。受限的从头训练对照显示任务敏感度不同，而不是所有 QA 都不受影响；token-level alignment 是一种解释，尚不是被独立控制的唯一因果机制。<!-- source-family:SF-2026-ARXIV-2601-00364 -->

数据控制面应把 parallel、code-switch、boilerplate 的分类规则、语言对、quality/domain slice 与 unique-token 数纳入 mixture identity，再按类型消融、分别验收翻译方向、输出语言和理解/检索任务。相同步数与训练 token 预算仍不代表唯一语料量、分类召回和域质量全部匹配；这些混杂未控时，应保留原始 mixture、验证过的 parallel data 与任务级回退，而不是据单一平均分制定通用删除规则。现有反证限于所测主要拉丁文字语言对与 1.35B 模型，不自动外推低资源语言或更大规模。

平行pair的正反对称使用，也不表示多方向训练的目标曝光对称：许多源语言都译向同一hub语言时，相同或相近的target可跨source重复；各语言对样本数相等，仍可能让模型更多依赖共享target模式而忽略source。[一条受限多语分支](https://arxiv.org/html/2511.07003v1#S3)只保留部分反向实例，并把同语义的辅助译文连同原source提供给consumer；这是direction采样与条件支持的两种改变，不是发现了普遍退化根因，也不把反向保留率当总数据比例。应共同记录有向语言对、target复用、实际保留/重复tokens、阶段/总更新与语言质量，用同预算和source-faithfulness检查选择，而不只看全语言均分。训练时的gold辅助译文不等部署可得，线上另译一次或自产hint须保存producer/语言/版本并计入生成与prefill；相关hint也可能强化同错，不能让额外输入充独立真值。语料清洗/QE、CPT/SFT、方向比例/partner搜索、所有辅助生成和逐方向/原能力回归均付费；语言/来源支持、低资源质量或净预算失配时，保可信原source、普通单源翻译、验证过的平行mixture与较保守比例，不由对称pair、少量反向样本或较高COMET批准通用最佳配比、完整保真和净速。<!-- source-family:SF-2025-ARXIV-2511-07003 -->

多语言的容量竞争也不能只由非英语比例判断。保持语言对、模型和总 token 预算不变，再分别改变两侧语料质量，才能区分 mixture 与 curation 的作用；在固定3B、60B token、50:50双语配比的局部对照中，改善一侧语料可同时帮助另一侧，多数语言呈双向 transfer，但 Bengali 的反侧说明并非无干扰定律。语言距离与收益相关不提供因果保证，翻译补料是否有益也依赖源语料质量，而不只是低资源标签。<!-- source-family:SF-2026-ARXIV-2602-15210 -->

[Multilingual curation v1](https://arxiv.org/html/2602.15210v1)只在13个非英语言的这一受控配置中支持12/13的双向正收益；所谓 uncurated 语料已有 DCLM/FineWeb2 上游处理，完整过滤配方未披露。更大 run 同时改变合成数据、阶段配比和评价形式，与其他模型的预算比较还混有 tokenizer/架构差异，不能推广为纯 curation 的4–10倍算力优势。数据控制面须分别记录 quality recipe、mixture、上游 lineage 与合成/过滤成本，按语言和任务保留独立回归；source quality、迁移或容量条件失配时，保留原语料与经过验证的平行数据，采用更保守配比而非普遍增加非英语。

增加语言覆盖还须分开“增加类别”与“稀释原有语言的曝光”。固定总token预算再加入新语言，会降低某些原语言的份额；保持原语言绝对tokens不变再加入新语料，则增加总训练预算，两种实验不能相互替代。英文比例上升也可能来自增加英文或删减非英文，后者才直接夺走原曝光。配比记录因此应同时保存语言集合、各语实际token数、采样温度/质量、tokenizer与总预算，并分别比较同预算重分配和受控增长，而不只画语言数量或百分比曲线。

[有限多语预训练对照](https://arxiv.org/html/2510.25947v1#S6)中，自然分布扩语言时原高资源语言的token量变化较小，温度采样则更强地稀释它们；局部未见明显退步不证明语言数从无代价，也不把低资源噪声或容量认证为唯一原因。语言建模loss、语言内下游任务、pivot选择与课程终点要分开读，较低平均loss不授所有语言保持或任意规模迁移。全部数据制备、采样/pilot、增长带来的训练和逐语独立回归均计费；原语言曝光、质量或净预算不合时，保原mixture、可信单语/平行数据与较保守覆盖，不因“没有curse”取消长尾和原能力验收。<!-- source-family:SF-2025-ARXIV-2510-25947 -->

### Data Selection 要从单点评分演进为 Recipe Search

给每个样本一个独立 quality score 简单且可缓存，但不能表达筛选算子的顺序、组合效应和预算约束。更完整的 data-recipe search 在固定原始池上物化候选 subset，用廉价 warmup probe 和缓存信号提出局部修改，再由昂贵的完整 SFT evaluation 决定 recipe；data owner 因而要版本化原始池、算子、顺序、预算与 realized subset。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12944 -->

搜索会增加训练次数并可能过拟合 evaluator 或代理 probe。论文只支持所测任务、模型和搜索空间；预算不足或排名不稳定时，应回退可解释的单项规则、固定配方和独立 held-out 验收。

当固定原始池不足以覆盖目标实例时，搜索对象还可以从保留哪些样本扩展到由谁生产下一批样本：将生成器的描述、可执行代码与fitness规则共同作为候选，用短训下游模型在已授权目标validation上的表现选择producer，再由其产生合成训练数据，最后另付目标域适配。[受限生成器选育分支](https://arxiv.org/html/2511.10233v1)因此改变的是数据生产控制面，不是证明生成分布已逼近真实分布，也不是给语言模型参数直接作这份梯度更新。短训效用只是相对该solver、训练预算和选点人口的代理，反复选最优会适应该validation；源实例、标签/目标统计权限、generator/code/fitness版本、全部候选及选入数据必须共同留存。合成训练与直接真实适配要分开核验，参与选育或后训的实例不能再充当纯未见transfer证据，同一模型结构与最终epoch数也不对齐此前搜索费用。全部人工先验、代码生成/失败弃选、每候选短训和验证、合成/真实训练及独立持出回归均计费；代理排名、代码合法性或新旧域质量不合时，保可信真实实例、手工生成器或固定mixture，不由更低选育gap、更多synthetic样本或架构未变批准分布保真与免费泛化。

<!-- source-family:SF-2025-ARXIV-2511-10233 -->

生成器的困难度也可相对于一组已知competitors定义，而不最大化学生的raw loss：在同一合成数据上比较当前学生与最强已测baseline的loss，按这个相对gap搜索生成参数，再把困难分支与原prior混合训练。[受限表格先验对照](https://arxiv.org/html/2512.03307v1#S3)让“学生没学好但替代方法能学”的区域更可见，避免把不可约噪声一概当教学需求；这个gap却不是真实entropy或最优风险oracle，其含义随baseline集合、训练预算和loss改变。对固定TabPFN及合成结构的局部迁移与成对检验，不证明真实分布被完整覆盖或所有任务都获益，原prior的回混也仍须验保持。应保存生成参数、学生/competitors、搜索人口和实际训练mixture，把全部候选生成、baseline拟合、搜索、再训练和独立真实留出评价一起计费；相对gap失准、课程收窄或净费用不合时，保原合成prior、可信真实样本与固定mixture，不从对抗困难度或更少名义样本批准泛化和免费数据生产。<!-- source-family:SF-2025-ARXIV-2512-03307 -->

即使固定了 subset 比例，筛选方法也不能只按子集训练时长评价。复杂 selector 往往先扫描完整数据并运行表征或梯度估计；一次性训练时，这笔前置成本可能超过少训练几个 epoch 节省的时间。比较合同应把数据扫描、selector 运行、调参与下游训练放入同一 wall-clock 预算，和均衡随机抽样、完整数据缩短训练 schedule 比较；若同一子集会被多次复用，再单列摊销次数。该原则不意味着复杂选择永远无效：证据只来自受测图像分类数据与模型，LLM 预训练、动态剪枝和分布迁移需重新计时。<!-- semantic-body-binding:SF-2026-ARXIV-2609-22894 -->

扩大数据选择规模时，要把候选池大小和实际选中量分开：固定选中量而扩大候选池，验额外搜索是否值得；固定候选池而扩大选中量，另验更多训练样本是否值得。[Large-Scale Data Selection v1 §4](https://arxiv.org/html/2503.01807v1#S4)固定选 10k，从 200k 扩至 5.8M 候选时，不同方法有升有降，未在最大池运行的 LESS 不能记为退步；扩大子集的对照只比较 RDS+ 和均衡随机，不能外推其他方法。保匹配的随机基线及分布外回归，分别计筛选和训练成本；论文估算的 FLOPs 不是墙钟。新增搜索或训练没有净收益时，保小池或已验的随机配方，不照搬小池排名或受测交叉点。<!-- source-family:SF-2025-ARXIV-2503-01807 -->

固定小预算下，独立top-k即使每项都相关，也可能反复选择方向相近的训练信号。可用warmup checkpoint上的梯度proxy衡量目标相关性，再按与已选集合的相似度扣除冗余；[一条受限图选择分支](https://arxiv.org/html/2611.04059v1#S3)由此把样本价值变成随集合变化的边际量，而不只排序单点分数。该负冗余目标通常非单调，实际deterministicgreedy不继承任意submodular算法的近似保证；梯度、投影和目标集定义也不自动代表真实下游效用。

原池不足时，还可看目标平均梯度在已选span之外的残差，生成候选后重新测其方向，只接纳有限互补项；残差小不证明所有目标或未来任务都已覆盖，均值还可能抵消不同需求。所测极小subset收益未免除较大的warmup、全池梯度、相似度图、合成和最终训练，噪声warmup或过量补样也会退步。完整制备、选择与独立回归必须一同计费；proxy、标签或摊销不合时，保均衡random、简单去重和固定配方，不以较少保留样本批准全链更便宜或知识无损。<!-- source-family:SF-2026-ARXIV-2611-04059 -->

### Data Mixture 应先被当作交互实验，而不是比例预测

只拟合各 domain 的独立收益，在 domain effects 可加且 scale 稳定时成本最低；不同数据源会通过 tokenizer、能力迁移与优化轨迹相互作用，弱单域也可能在组合中变得关键。更稳健的 pilot 把 mixture shares 放在 simplex 上，以稀疏二阶 response surface 表达 pairwise interaction，再用 model-robust experimental design 选择 proxy runs；controller 只能在经过 scale-transfer 检查后消费该 surface。它用更多设计运行和模型假设换取交互可见性，domain 很少或数据预算固定时简单 sweep 仍合理。`arXiv:2608.23922v1` 的 RegMix case 与 calibration simulation 不证明跨 tokenizer/scale 存在固定最优 mixture。

<!-- source-family:SF-2026-ARXIV-2608-23922 -->

交互响应还可以换一个可比较的测量坐标，而不只对原始loss拟合曲面：先在同一语言、tokenizer和训练家族内校准单语loss随token预算的关系，再将多语模型的该语言validation loss逆映射为“达到同等loss所需的单语token”，除以本次实际总预算，得到有效预算proxy。[受限多语对照](https://arxiv.org/html/2509.15556v1)用它表达语言份额、共训语言与数据规模之间的依赖；这些等价量不是实际加载的tokens，各语之和不必为一，也不证明语义迁移、所有未见语言或更大模型同样成立。拟合需要正参数、有效loss域和能区分来源交互的pilot；只改变一种语言、其余均分的局部观测不能单独识别每条来源系数。配比controller应保留实际simplex份额、有效量与应用选择的语言权重三本账，再由真实训练和各语独立留出比较提案，不能把有效量归一后的方向当总预算：归一和恒为一，已丢掉规模信息；不同缩放指数也不允许直接消去共同约束乘子，未闭印式不补作通用最优配方。校准、所有探索训练、拟合搜索、翻译与正式训练全计费，较好平均loss仍可伴特定语言任务退步。有效量、模型迁移或独立质量/净预算失配时，保留静态/分层mixture与有界真实sweep，不用一组比例替所有语言和任务放行。
<!-- source-family:SF-2025-ARXIV-2509-15556 -->

不过，即使 pilot 预算相同，固定训练配置下的数据排名，也不等于每份数据各自调优后的排名。不同 recipe 会改变梯度方向与局部曲率，使同一 learning rate 对某些 recipe 接近最优、对另一些 recipe 过大；“固定超参数以求公平”实际比较的是一个固定 optimizer 配置与数据的联合作用。若目标是选出后续可独立调优的 recipe，proxy 就应明确估计这个不同的量，而不是把固定配置结果当作数据的内在质量。

一个条件分支用较低的 proxy learning rate 减弱早期更新中的曲率影响，让排序更多反映 gradient alignment，再对入围 recipe 做 target-scale 调优。[Data Recipe Proxy v1 §3、§5–6及 Appendix D](https://arxiv.org/html/2512.24503v1)在所测单 epoch 配置中支持这种排序诊断；random-feature 理论还要求宽度、小步长与可分辨的 rank gap，不是 Transformer 的普遍保证。步长也不能任意趋零：低于给定 precision 可表达的更新会被舍入抹去。它以 proxy/target 精度分离、调参成本与迁移检查换较少排名混杂，多 epoch、curriculum 或优化条件改变时仍需重验；若目标本来就是固定部署训练 recipe，原固定配置比较仍回答正确问题，不应被新的排名口径替代。<!-- source-family:SF-2026-ARXIV-2512-24503 -->

### 静态 Mixture 到版本化 Data Control Plane

固定 `alpha_k` 最容易复现，也能在各 domain 收敛速度相近时避免 controller 噪声；但真实训练中，选择、
混合与加权可能需要读取不同信号，并以不同 cadence 变化。更清楚的系统分解是：

```text
immutable source rows and provenance
→ versioned data operators: select / transform / mix / weight
→ observation signals: embedding / loss / gradient / validation
→ bounded mixture proposal
→ checkpointed active set, weights and cursor
→ independent held-out evaluation
```

这里 data operator 只提出训练分布，training controller 拥有 active set、采样权重、cache 与更新时机，
Evaluation 仍决定变化是否可接受。动态策略能把不同阶段的 data need 写进控制面，却新增 feedback delay、
validation leakage、oscillation、distributed-state access 和恢复问题。来自 Web Agent 的 trajectory 还必须保存
teacher 与 student 的 observation modality、action abstraction、browser/environment revision、verifier 和
side-effect policy；否则 privileged structural teacher 编译出的 screenshot-only 行为会失去关键 lineage。

控制面记录了配比，不代表训练已经按该配比消费。当一个域耗尽时，可以停止并等待补给，保住原采样合同；也可以明确把份额分给其他域，保住训练连续性，但此时训练实际看到的是另一份分布。比如计划在 100 个样本中取 A 域 30 个，当前只能交付 12 个，就不能既填入 18 个其他域样本，又把这步记录成 A 域 30%。还应把 loader 实际交付的样本、token，与经过 mask 后实际计入 loss 的 token 分开，注明归一口径，才能区分控制策略变化、供给降级和训练目标变化。

[Mixtera 首版](https://arxiv.org/html/2502.19790v1) §5.2–5.3 将严格配额与 best-effort 重分配设为不同策略，§6.1 Fig. 6 给出一个域耗尽后的实际例子。把降级事件、配比版本和消费游标记进恢复状态是上述机制对训练系统的要求，不是论文已验证的逐 token 血缘或普遍收敛收益。能力回归对语料域敏感时，严格停止仍合理；可接受替代时，才以明确的重分配换持续读取，并承担计数、日志和质量回归成本。

即使模型与训练阶段不变，换了一版语料，旧比例也可能失效。若只新增、删除或修订少数域，可以先保留未变域**彼此之间的比例**，把这些域合成一组，重新搜索这组的总份额和各受影响域的份额；组内相对比例不变，不代表每个域占全局的比重不变。若新增代码语料与原有软件开发域影响同一批评测，后者即使内容没变，也值得单独拿出来重新估计。[Olmix 的离线实验](https://arxiv.org/html/2602.12237v1#S4)支持这类有条件的复用，不提供放之四海而皆准的拆组选法；其理论使用对数线性代理，少跑 proxy 训练也不等于节省了同样比例的全链成本。配比提案应绑定新旧域版本、复用的比例与重估范围；耦合或迁移条件不清楚时，保留全量重扫作为独立基线。<!-- source-family:SF-2026-ARXIV-2602-12237 -->

### Data Mixture 可以随模型状态更新，但 Proposal 不能冒充最优配方

<!-- semantic-body-binding:SF-2026-ARXIV-2605-15220:start -->
固定 mixture 在模型、阶段与数据域稳定时最容易复现；从 pretraining 进入 continual midtraining 或 instruction tuning 后，各域的边际收益会随 checkpoint 改变，离线一次搜索就可能过期。一个 on-policy 分支在当前 checkpoint 上训练低秩 adapters，用它们的插值近似候选 mixture 的短期更新，再由 controller 在固定 proxy budget 内提名下一阶段配方。Data owner 仍保存真实语料、采样权重与阶段身份，adapter 只拥有低成本 proposal，最终配方必须由完整训练或 held-out gate 提交。

该路径减少为每个候选 mixture 训练完整模型的成本，却把 adapter 近似误差、候选域集合、阶段切换与 scale transfer 写入控制状态。exact-v1 只支持 §3 的 OP-Mix、§4 所测 lifecycle 和 performance-efficiency frontier，不证明任意模型规模或新数据域都可由低秩 proxy 排序。候选空间很小、阶段不变、proxy 与完整训练排序失配或预算允许直接消融时，固定 mixture 与小规模真实 sweep 仍是更可靠的基线。<!-- source-family:SF-2026-ARXIV-2605-15220 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2605-15220:end -->

另一条 mixture 分支只读取当前所选 source 的 minibatch loss，用折扣统计、effective count 和 UCB 追踪随模型变化的较差 source，不为每轮重新评价全部历史人口。省掉 replay 和逐source specialists，也让未选 source 的反馈陈旧；采样器必须保存平滑、探索及统计状态。[DUCB-OGD 的受限分析](https://arxiv.org/html/2610.06329v1)在凸loss、有界域与指定步长等条件下讨论逐时刻 worst-source regret，不认证非凸 AdamW/GRPO 最优；实作还采用随机 index、DEMA和强制探索。Worst-source改善可伴平均分退步，代理baseline及排除specialists的局部计时不代表完整比较。全部采样控制、统计checkpoint、训练与held-out回归都付费；陈旧反馈、均值质量或净费用不合时保留静态mixture与真实小规模sweep，不让UCB提案自签最优配方。<!-- source-family:SF-2026-ARXIV-2610-06329 -->

采样控制还要区分优化迭代与重新取得数据的适应轮次。若能独立访问多个未知分布，并要让一个预测器在每个分布上都满足风险目标，逐次改变mixture不必每次都重新取样：可按已取样数量维护各域的cap，只在当前权重离开这批数据允许可靠估计的区域时扩大cap、补取数据。一个受限多分布学习构造用逐域权重不超过cap的box条件，或用`sum(w_i^2 / cap_i) <= 1`控制加权估计方差；这是一种统计资格，不是任意缓存可复用，也不是cap直接表示训练质量。它把“何时需要新信息”从“何时更新权重”中分开，允许多次优化迭代共享已有训练样本。

反馈仍须保持独立：除供经验风险最小化的数据外，[这条构造](https://arxiv.org/html/2511.15507v1#A3.SS4)还为各域、各未来迭代预留尚未使用的反馈样本，并在cap扩张时一起补齐，不能拿反复查看同一validation替代新的有界误差估计。其目标是二元分类的worst-domain PAC风险，依赖VC类、独立sample access与足够准确的学习/估计；realizable的零误差假设、一般agnostic情形和受限oracle下界不可互换。较少采样轮次仍可能保留许多ERM/权重更新、未来反馈预取与存储及多预测器输出成本，不证明神经网络少训几步或墙钟更快。样本制备、所有学习/估计、状态保存和独立目标回归均计费；分布漂移、反馈独立性或统计支持不合时，保留静态mixture、明确的重新采样与独立验证，不由少round或框架内下界批准通用训练加速与所有数据访问策略的最优性。

<!-- source-family:SF-2025-ARXIV-2511-15507 -->

若有限proxy训练已保存中间loss，就不必只用终点loss选择一份全程不变的mixture。可训练以proxy步数、mixture和当前loss预测下一区间loss的局部回归器，再在候选mixture中作有界选择；offline模式递归喂入自己预测的loss，online模式则用target实际观测并经尺度映射回proxy量尺。后者修正了一部分递归误差，却新增验证、比例映射、switch-point和跨模型训练时钟的身份，冻结predictor也不使这些状态自动有效。

[RegMix-D精确v1的受限对照](https://arxiv.org/html/2606.18663v1#S3)只优化Pile-CC验证loss，并假设proxy与target轨迹结构可迁移；某些下游任务仍退步，单seed质量与三次计时不能互换成质量置信保证。Proxy全部训练、候选搜索、验证查询与独立下游回归均付费，在线query的小增时不代表完整选择链免费。尺度、时钟或目标支持失配时保留静态mixture与独立目标评测，不由更低proxy预测loss批准多目标最优或直接改生产训练。<!-- source-family:SF-2026-ARXIV-2606-18663 -->

混合恢复任务时，也可直接用一小份reference上各任务分数的变化调下一interval采样权重，而不先训练预测后续loss的proxy：分数改善后以指数因子减小该任务权重，再归一形成新分布。[FoundIR-v2的有限DES分支](https://arxiv.org/html/2512.09282v1#S3)因此把feedback时钟与data support连起来，但PSNR与MUSIQ的尺度、噪声和天花板不同，分数进展不等客观难度或多目标最优。反复消费的十例/task reference是controller输入，不是独立test；从训练池划出的身份、指标方向/尺度、interval与权重checkpoint须明确保存，不能同时称原训练子集又天然独立。其所谓MoE scheduler另是全expert空间/channel/attention特征混合，不选择diffusion timestep，也未稀疏省掉这些前向；两stage/基座同时变化时不能将全部收益归采样。保逐任务质量与失真反退，所有caption/IQA筛GT、reference回测、模型预训/全expert/多步采样与独立保真回归计费；reference、尺度或旧能力不合时保原固定mixture/旧恢复器和独立验证，不由动态配比、统一模型或代理改善批准真实细节、普遍无损和净加速。<!-- source-family:SF-2025-ARXIV-2512-09282 -->

评价curation还要分开有限预算更快达到同一loss，与提高可达endpoint。若population训练目标与target完全相同，而且baseline已全局最小化该目标，重配数据当然不能取得更低的同一目标值；这项受限结论不说有限步非凸训练、curriculum或数据选择均无益。实际可先用一条baseline比较它在已见训练数据与target上的loss：mixture按domain及各自权重比较，selection比较整体差值，再决定是否值得支付更昂贵的curation试验。<!-- source-family:SF-2026-ARXIV-2610-36983 -->

[受限endpoint诊断](https://arxiv.org/html/2610.36983v1#S4)的Delta不是分布距离或充分必要检验：重复/有限样本也可使它非零，标量相同则可能漏掉真实分布差异，没有通用阈值。50%预算处的proxy与五次run支持所测mixture/selection的局部pilot，最大已测预算仍有收益不等证明无限endpoint；selection的3B对full5B也非等总费。Baseline预训、target构造、筛选/配比搜索与独立目标验证全部计费；gap、可纠正性或预算支持不清时，保留原数据分布、有限预算曲线和独立目标切片，不由单个loss差批准新终点或净加速。

给数据分配贡献时，还须先固定“对哪个模型阶段、哪个目标量的影响”。同一样本的终点排序可以掩盖训练中途的异号或峰值；一条[受限阶段归因分支](https://arxiv.org/html/2510.12071v1)在各checkpoint附近抽样参数，以样本loss与目标observable的负协方差估局部posterior敏感度，再分别用toy重训干预和语言模型token组轨迹核其变化。局部敏感度不是该样本在真实SGD历史中的完整因果贡献，LM中的Pearson归一读数也不能无条件沿用原covariance量纲或与删样本重训互换；Bayesian近似到非平衡SGD仍有缺口，相关曲线不认证唯一内部电路或最优课程。应保存checkpoint、局部抽样/归一规则、样本与query人口及observable，不将某一时刻的好坏标签永久写回corpus。多快照采样、loss矩阵和重训对照全费；估计、支持或干预效果不可靠时保留原mixture与独立目标回归，不由归因峰值直接批准在线改训练分布。

<!-- source-family:SF-2025-ARXIV-2510-12071 -->

比较两份归因代理时，也应先冻结它将被怎样使用：同一候选集合的完整归因排序相关、表示空间的邻近结构，以及同一 query 下少量样本的相对次序，是三份不同合同。[一项受限对读](https://arxiv.org/html/2611.19286v1#S3.SS1)中，完整排序低相关仍可与较高的局部 pair 预测并存，表示相似也未必使分数次序一致。因此，低全局相关不自动否定某个局部筛选用途，高表示相似更不能批准两个方法可互换。用目标方法的 pair 标签在同一 query 内拟合预测器，还不是无需目标标签的新 query 替身；应另验实际将被消费的 top 集合、更新或删样本后的目标变化。原比较未做的 downstream 替换效果不能由相关结构补证。全部表征/梯度、配对拟合与独立消费者回归均计费；query、粒度、目标或质量支持不足时，保各自原分数与已验选择器，不由一张相似度图、较低平均 rank 相关或局部拟合准确批准真实 influence 与通用低成本替代。<!-- source-family:SF-2026-ARXIV-2611-19286 -->

分阶段供给的比较还须固定学习者获准询问哪些答案，而不只看每次reward是否是一个bit：只问最终目标、可问整个prefix子任务family，以及直接给正确索引前缀，是三种不同反馈权限；外部EOS截断与各阶段fresh batch也会改变训练接口。[一条受限树课程分析](https://arxiv.org/html/2511.07372v1#S3)据此分开阶段支持、模型采样和oracle调用，不让“outcome-only”掩去中间子题信息。相邻分布的coverage条件与复杂度同阶关系须各自有依据，ratio的上界不能自动提供乘积下界，较短跳跃也不天然是多项式预算；存在正确索引路径更不同于最终答案成功。原印出的充分样本条件不直接成为所有更新器的必要下界，逐arm重试仍须逐次计oracle，不能采用未闭的指数优越或零额外监督保证。应绑定任务/合法分支、prefix与答案权限、截断和阶段更新/采样时钟，以独立终局和旧任务验收；所有子题/teacher、fresh batch、拒绝采样、各arm查询与训练回归均付费。支持、oracle或优化条件不满足时，保明确固定任务、可核监督与实际有限预算曲线，不由课程名称、一个存在性构造或终答正确批准普遍可学性及净省。<!-- source-family:SF-2025-ARXIV-2511-07372 -->

训练题的当前通过率还不能代理它对目标任务的更新价值：随机或误判 reward 也可能呈现中间难度。一个[受限方向选择分支](https://arxiv.org/html/2602.21492v1)在可信 validation 上用当前 policy 重新 rollout、估计平均梯度，再按候选更新与它的 cosine 排序，周期性刷新被选人口；这选择的是当前 target-conditioned 局部方向，而不是给样本签发普遍有用性。Validation 本身偏置、judge 错误、少量 rollout 或旧 policy 都会改变排名；对随机 group std 做归一化，也不能由逐组正比例关系推出期望梯度仍同方向。应保存 target/validation split、policy 与 gradient/rollout budget、选择比例和 cadence，并以独立 test 验收，不能用 test-best checkpoint 反选器证明收益。作者噪声与域失衡对照支持有限选择价值，却有任务反退，matched steps 不等 matched compute；validation/candidate rollout、backward、梯度内存和重评分全部计费。估计失准、target 漂移或额外费用抵消收益时，保留静态 mixture、均匀或已有通过率基线，而不是让 validation 排名替代独立能力 Gate。<!-- source-family:SF-2026-ARXIV-2602-21492 -->

目标相关的选样还可以先缩小表示邻域，再比较adapter可见的输出导数，而不把它们直接叫作loss下降方向：先用少量target数据warmup低秩适配器，以hidden近邻提出候选池，再对候选和target的输出求和求导，经同一随机投影比较内积，选入样本与target共同训练。[一条受限kernel代理分支](https://arxiv.org/html/2511.07380v1#S4)因此改变了scorer的测量对象；output-Jacobian相似不等带真实标签残差的loss-gradient，更不认证相反标签兼容、subset全局最优或旧能力保持。对多维输出先求和再求导会加入cross-output项，方向相反时还可抵消，不能从一次反传或总体kernel高cosine推逐样本排名稳定；LoRA子空间和固定随机投影也不是全参数精确NTK。必须共同绑定warmup/adapter、输出坐标与位置/归约、target人口、近邻支持、投影seed/归一及最终consumer，粗筛遗漏不能由后级高分找回，平均target相似也可能忽略长尾。全部全池embedding/近邻、target与候选反传/投影、搜索和最终混训及独立目标/原能力回归均付费；代理、排名margin或净质量预算失配时，保随机/分层子集、直接target适配与已验label-aware选择，不由较高kernel一致、较少样本或一次局部均分批准普遍迁移和净降本。<!-- source-family:SF-2025-ARXIV-2511-07380 -->

真实与合成语料混合时，头部拟合良好也不说明长尾支持已齐，数据组的价值还同时依赖目标人口与当前模型。除比较输出导数方向，还可在同一初始化模型上分别测真实/合成监督loss、相对目标的分布距离，再以标签残差和经验NTK Gram的逆二次型形成复合排序分数。[一条受限valuation分支](https://arxiv.org/html/2511.13640v1#S4)把支持差异、模型拟合与带标签的kernel条件放进同一个候选consumer；这些量不是相同概念，分布接近不等标签正确，低loss或较小风险上界也不直接证明实际训练收益排序。必须共同保存真实/合成来源、mix与大小、标签及目标split、初始化/输出loss、kernel计算与正则化、各项尺度/权重和排序方向，目标反馈不能兼任独立末测。

这条复合score只能提出有条件的选样假设：硬截断Zipf模型不能直接等同一般LM生成，所印尾部/泛化证明在不可约误差、mix端点及统一界上未闭，不采用通用两breakpoint或因果data-value保证。权重若拟合loss/MMD的组合作为target，也不独立认证NTK项有用；Gram奇异或实际近似未绑定时，不补成可执行全量配方。有限correlation既有稳定排序正证，也有任务负相关，不把少量贡献者的完美相关外推普遍价值。原数据/生成、全部loss与kernel/MMD制备、权重搜索、groundtruth重训及独立尾部/目标质量回归均付费；支持、排序或净预算失配时，保原真实来源、静态mixture与小规模独立试训，不由更高score、更多synthetic或局部valuation秒数批准公平支付、泛化和净省费。
<!-- source-family:SF-2025-ARXIV-2511-13640 -->

Validation也可跨一次受权重控制的proxy训练影响数据排序，而不只同当前梯度作cosine：先从随机warmup建立target、proxy与scorer，target在本轮冻结供约束，proxy按候选权重训练，以validation loss的近似hypergradient更新scorer，再全池排序并推进target。[BLISS的受限分支](https://arxiv.org/html/2510.06048v1#S3)区分三份状态与轮间reset/延续；无外部预训oracle不等没有teacher、validation偏好或数据先验。有限HVP/inner steps不证明到达argmin、Hessian可逆或目标长期最优，batch softmax也不等全池精确权重；KL/重置口径未闭时不补统一recipe。Warmup、target求值、proxy/HVP与跨卡通信、全池评分/排序、后续预训及独立任务回归全付费，原FLOPs表已计预训、warmup、双层优化与全池评分，但不等完整墙钟、通信、排序和独立回归费；不能重复指控漏掉已计四项，亦不能将曲线省步称墙钟加速。Proxy、validation、数值或净费用不合时，保random/静态mixture与可核选择，不由小validation loss或更大proxy批准普遍数据质量、完全消偏或所有任务收益。

<!-- source-family:SF-2025-ARXIV-2510-06048 -->

选样分布还可由原数据的一维代理直方图提出，而不每个子集重新训练proxy：固定分类器，以真实类概率的补数作为difficulty，将原人口各区间的质量缩放为合成池采样配额，再在有支持的区间选取。[受限difficulty-guided蒸馏](https://arxiv.org/html/2507.03331v1#S3)把原人口统计、候选生成池与最终learner分开；教师低confidence既可能是有用困难，也可能是错标、域外或教师本身不懂，不能当student固有难度。对直方图裁剪、加小常数或取log会改变目标曝光，不是更精确复原原分布；合成池没有的区间也不能由重加权创造。应绑定原人口/标签、教师与difficulty分箱、生成器和池大小、配额变换/阈值、实际抽取及最终learner，独立验任务和长尾质量。有限小分类子集的收益伴随参数/池大小非单调，较大候选池与较平分布都不保证更好；全部生成器适配、超额造数、教师评分、配额搜索和student训练回归都计费。代理或支持失配、质量与预算不合时，保随机/分层抽样、可信真实数据及完整池，不由匹配一维difficulty批准最优压缩、任意learner迁移或信息瓶颈定理。
<!-- source-family:SF-2025-ARXIV-2507-03331 -->

蒸馏的选样代理还可直接复用教师表示，而不为每个子集重新训练完整student：先用一份经validation适配的教师提出样本排序，再在原教师的冻结features上只拟合线性KD head，以其validation CE选择rank空间的Beta采样策略，最终子集另交真实student蒸馏。[受限IF-Beta分支](https://arxiv.org/html/2606.25488v1#S3)把打分模型、feature资产、proxy和最终learner分开；代理会拟合教师logits，不证明它的选样收益等于目标student收益，梯度/曲率分数也不是样本真实因果价值。Beta的形状决定排序人口的曝光，固定大小mask仍须有自己的归一与抽样身份；精确同分布score-function梯度的条件结论，不能直接授给有限inner训练或变量未闭的两阶段实现。调教师/采样policy所用validation也须与独立最终测试分开，不让同一份反馈自己认证泛化。有限分类任务中仍有相对full-data反退；固定iteration下少样本会增加重复曝光，不自动省训练步数，缓存teacher logits、epoch与对照来源同时变化的计时也不能唯一归于Beta。教师原训练及适配、全池打分/feature与logitcache、所有proxy/策略搜索、真实student训练和独立回归均计费。教师域、代理迁移或净质量失配时，保随机/分层子集、固定选择器或full-data蒸馏，不由少数据、高排序相关或低proxy loss批准普遍质量和端到端净速。<!-- source-family:SF-2026-ARXIV-2606-25488 -->

如果已有的质量分数与目标模型训练效用不一致，可以先让代理训练的验证信号修改评分器本身，再决定按这份排序抽取哪些样本。[Alchemist 的受限实验](https://arxiv.org/html/2512.16905v1#S3)近似双层更新，轻量 rater 不是人工审美真值，过拟合代理训练集及批内归一也不保证找到外层最优。后续按排名偏置分布抽取而非只保最前，分数、入选率和最终训练人口必须分别记录。应留一份从未教过代理的目标验证，绑定模型、数据预算、计算步骤与多个质量轴；少数据时 FID 可改善而 CLIP 或指令一致性退步，恒 epoch 也不代表同更新预算。初始代理、验证梯度、全库重评分、抽样、最终训练和回归均付费，所报目标模型训练小时不是端到端账单。域或代理迁移不成立时保固定分层/随机取样、原集合或小规模直接训练，不由较好图像距离批准普遍数据质量与净省。<!-- source-family:SF-2025-ARXIV-2512-16905 -->

目标相关的选样信号还可以来自前向表示，而不为每个候选计算梯度：先warmup一份scorer，在少量有标签target样本上用attention读出给同token类型的hidden representations加权，形成指纹；候选再按同类型或embedding近邻的匹配分数聚合、排序。[TRIM的受限分支](https://arxiv.org/html/2510.07118v1#S3)改变的是selector的测量单位，不把attention sharpness认证为因果重要性，也不让scorer的高分替最终SFT收益签字。Forward-only仅指候选打分，warmup仍有反传，选后的模型还须从自己的起点训练；scorer、tokenizer、target标签/选取、prompt或response scope与最终训练manifest须分别保存。近邻backoff、负cosine的缩放、零norm与coverage的主附公式差异未闭时，不补精确通用recipe；五到十个target样本的偏置也会放大。固定例数下选出更长序列，既不是长度无偏证明，也没有匹配训练tokens，局部跨模型迁移不授model-agnostic结构。全部warmup、attention/指纹、全池前向与存储、搜索、freshSFT和独立泛化回归均付费；目标支持、数值或净收益失配时，保随机/分层、简单检索或已验梯度selector，不用更小subset批准普遍质量和端到端净速。<!-- source-family:SF-2025-ARXIV-2510-07118 -->

前向选样信号还可以来自同一模型的成对路由干预，而不是与target指纹作近邻：按context token的copy-recall排序attention heads，把少量高分head的attention改为均匀，再在相同teacher-forced轨迹上比较扰动侧与原侧的token CE。[AIR的受限分支](https://arxiv.org/html/2512.13279v1#S2)将全序列loss差除原序列loss，供类别配额内的样本排序；另把按换行等划分的step平均loss差交给训练权重，较高分step的所有token放大后按长度归一，保留完整trace且令权重总和仍为输出token数。两种分母与消费者不同，序列归一不使梯度方向等于原目标，也不证明step真实必要。均匀attention不是head输出置零，参数不变仍改变value混合及其它功能；copy-recall、正loss差与精选成功例均不能认证reasoning因果、标签正确或student实际使用同一电路。应共同保存scorer/识head人口、token与mask支持、原扰动两路、轨迹/step边界、类别配额与权重归约，以及最终learner身份，7B打分交32B训练不继承head身份。有限SFT中分步权重有收益，选样仍有相对人工子集或个别任务反退；所选题另生成更强teacher版本也增加信息与费用，不能算全池已同等筛过。全部原模型/识head、两路长trace前向与存储、排序分步/选参、teacher造数、SFT和独立新旧能力及推理质量回归均付费，离线选择耗时不代完整生命周期。支持、数值或净质量失配时，保随机/分层子集、可信原trace与普通权重，不由“重要head”名称、少样本或局部均分批准忠实推理和普遍净省。<!-- source-family:SF-2025-ARXIV-2512-13279 -->

逐样本反馈也不必靠对每个新候选额外 forward 取得。一条受限采样分支将词频、长度、词汇多样性与稀有词比例等廉价特征，与已经训练过的 per-sample loss 配对，周期性拟合线性 predictor，再按预测 loss 调整采样概率。[受限 loss-prioritization 实验](https://arxiv.org/html/2602.17066v1)减少的是候选 scoring forward，不是特征提取、逐样本 loss、history 存储和重拟合的全部成本；改分布也不自动保持原目标的无偏性。Loader/控制面须保存 predictor、特征版本、history、拟合 cadence、实际采样概率与恢复 cursor，held-out evaluator 仍独立。作者短程130M实验的 loss 改善不是同目标质量下墙钟加速，训练 loss 比较还受到采样人口变化影响；predictor 的相关性不随训练单调改善，history 长度原方法与配置有冲突，因此不采确定通用配方。预测失准、费用抵消收益或 held-out 退步时，保留静态 mixture/均匀采样，而不是由“高 loss”直接推断有用、记忆或过拟合。<!-- source-family:SF-2026-ARXIV-2602-17066 -->

成对干预的可重复性，也不能直接授予语料选择价值：固定观察只交换相反目标，无符号 switch rate 会把两目标都正确与都错误的响应合并；有 halt 等第三动作时，二动作下的简化分解还会失效。应在同一查询预算和已有正确性/组成基线上，分别验概率预测、排序与预先声明的 top-K 选择，而不以相关性或较小 MAE 代替 acquisition 收益。一项受限前瞻 corpus 对照中，加入该信号的 proper-score 与选择差额区间均跨零，目标跨 seed 仍有可恢复排序；这不证明零效应，也不支持压缩后的 audit 必然充分。可重放 demonstrator、配对采集、拟合与目标训练都计费；信号、排名或净费用未通过时，保留 correctness-aware 基线、直接小规模目标训练和独立留出验收，不把“会随指令变化”当“值得购买的训练数据”。 [受限机制与证据](https://arxiv.org/html/2610.29646v1)。<!-- source-family:SF-2026-ARXIV-2610-29646 -->

失败反馈还可回流为语料检索信号，而不直接重写RL reward：先从已训练policy的rollout找出与低终局正确率相关的n-grams，再精确检索其周围文本，用有限corpus继续预训练后重跑同一RL。[受限CPT对照](https://arxiv.org/html/2610.25836v1#S3)用内容中性query走同管线/同文本预算作控制；它比较的是选择信号，不说明某句反思本身导致失败，也不证明检索文本补齐了唯一缺失skill。CPT同时改变RL起点与KL reference，目标状态更常出现而成功率只小变时，整体收益也不能全归该局部修复。更晚插入或扩大语料仍可退步，小pass@k差额不授真实能力边界已扩张。先验RL挖掘、索引、检索、CPT、全部重跑与旧能力回归都计费，不能只按新增tokens结算；marker失配、retention或净预算不合时，保留原mixture/通用CPT控制及可信任务监督，不由‘模型自己的失败’批准label-free或无成本自修。<!-- source-family:SF-2026-ARXIV-2610-25836 -->

配比controller还可用多轮“实际训练集合—独立calibration表现”拟合cluster响应，而不是把当前高loss直接当需求：先以场景表示聚类，再由历史轮次的mixture差与性能差估计局部响应，提出新cluster权重，并据此检索具体合成样本。一个[有限闭环数据分支](https://arxiv.org/html/2605.21372v1)提醒这里存在两份分布：controller提出的比例与检索后真正进入trainer的集合；全局top-k的soft boost不保证满足cluster配额，需保存实际manifest而不能沿拟议比例报告收益。反复调用同一calibration又增加过拟合风险，代理梯度、相似度与较好旧起点不证明真实性能单调。生成池、表示/聚类、所有重训/检索和独立holdout都计费，较少样本不是更少总算力；响应估计、人口或费用失配时，保留静态/分层mixture、原真实数据与有限预算重新验证，不由模拟闭环批准真实部署可靠性。<!-- source-family:SF-2026-ARXIV-2605-21372 -->

“高 loss”还可能来自错误标签而非值得保留的困难样本。一条受限 pruning 分支保存逐样本一段 loss history，与可信 reference population 的平均轨迹比较相关性，再按这种 Dynamic Alignment Score 选择 active set；它区分随训练共同变化与持续偏离的样本，不是在测真实梯度方向或因果贡献。[AlignPrune 的有限噪声对照](https://arxiv.org/html/2604.07306v1#S3)支持这一选择信号；估计的 pseudo-clean reference 可能有效，但不能把任意 noisy population 当可信 reference，reference 的纯度、领域、窗口与刷新 cadence 会改变排序，强 pruning 也可伤害 clean 数据。History、reference scoring、排名和恢复 active set 都计费；改变选择人口不自动保持原训练目标无偏，需另声明非零抽样概率与校正。Reference 漂移、独立 test 退步或净成本不合算时，保留静态 mixture、均匀采样与现有 loss 基线，不让轨迹相关性签发样本有用性。<!-- source-family:SF-2026-ARXIV-2604-07306 -->

同一样本内部的监督还可按局部loss分配，而不只决定整条样本是否进入active set：先以另一份有标签参考人口训练较小模型，让它与当前learner给相同patch和目标打分，再用当前loss相对参考loss的正差提出本轮权重。这个[受限逐patch分支](https://arxiv.org/html/2509.12089v1#S3.SS5)尝试减少对已容易或参考也难的局部反复拟合，但差值不是噪声真值、不可约误差或真实泛化收益；较小reference的能力与数据失配也可能压低仍有价值的难例。Patch边界、标签继承、reference人口/checkpoint、learner版本、权重刷新及是否对权重本身求梯度须共同保存，给所有patch完整前向再重权不等减少输入计算。参考数据参与制备后不能再自签最终质量，局部加权与后续聚合/分类消费者也要分别验收；参考训练、双侧评分、完整训练和独立任务/阈值回归全部付费。支持、梯度路径或真实留出效用未闭时，保留普通CE、整样本筛选与原始mixture，不从局部loss差、较少可训参数或测试负例上定出的阈值批准普遍最优、净加速或部署可靠性。
<!-- source-family:SF-2025-ARXIV-2509-12089 -->

保留旧能力的约束集也可按本次recipe会造成什么漂移来选，而不只收集高loss或语义多样的样本：先从原checkpoint作一次无保留正则的target适配，比较该navigator与base在synthetic候选上的预测分布，再让低base-entropy下的较大偏移提出保留优先级。[受限NADS分支](https://arxiv.org/html/2610.25751v1#S3)把utility与表示多样性合用，最后从原base训练target并对所选约束作KD；漂移/低熵仍非真实遗忘或正确性的标签，过早或过晚navigator都可误导。投影、whitening、diagonal surrogate与稀疏选点不是精确DPP或全局最优，候选覆盖也不等原pretrain人口。navigator训练、全池评分、全部选择/KD与旧新任务回归均付费，极短subset优化不能代表整管线省算；辅助成本未重新配给baseline时，不称端到端等预算优胜。保留过强会伤新任务，proxy、候选或净预算不合时，保原静态replay/随机约束、较弱KD或独立adapter，不由一个Overall平均分批准无遗忘。<!-- source-family:SF-2026-ARXIV-2610-25751 -->

筛选单位也不能默认等于独立token：一条事实的答案被切散后，保留部分低loss tokens可能仍无法训练完整事实。一个[受限容量感知分支](https://arxiv.org/pdf/2604.08519v1)以完整fact answer的token loss之和提出batch内在线阈值，先限制进入更新的事实集合，再可选地下采样最容易、重复最多的事实；一般语料中的非事实tokens仍保留，并显式重标被选答案的权重。这不同于判高loss为噪声，也不等同均匀删token：追求更多被完整记住的事实，可能牺牲未选长尾覆盖。事实边界、loss单位、阈值人口、mask与重加权须共同版本化；所测Wikipedia小模型有语言能力退步，事实准确率匹配更大模型不表示通用能力或“每参数两bits”普遍保证。边界标注、所有候选前向、批积累和阈值搜索均付费，相同步数不等总compute；事实覆盖、语言质量或净预算失配时，保留完整数据、原token目标与静态mixture，不把更高fact准确率自行认作知识更全。<!-- source-family:SF-2026-ARXIV-2604-08519 -->

蒸馏数据还可能在表面答案之外传递 teacher 的稳定行为倾向。即使样本被标为“良性”、输出文本没有直接暴露目标特征，student 的条件分布仍可能继承 teacher 的偏好；因此不能只用 output match 宣称数据安全。更完整的 contract 要绑定 teacher checkpoint、生成条件、采样策略和 student response，并用独立 behavioral canary 测量特定倾向在蒸馏前后的 transfer ratio。这个比例是模型与任务相关的诊断，不是因果特征定位器；canary 覆盖不足或 evaluator 偏置时，仍需数据 lineage、对照 teacher 与人工审计。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-11270 -->

当 control plane 接受的不是整版 mixture，而是一次 bounded data patch 时，验收对象也不能只写成“新增了多少
examples”。Patch proposal 至少应同时绑定 fixed checkpoint/compute、实际替换的 mixture 份额与数据 identity、
`accepted supervision / teacher token`、独立 held-out transfer 和 regression gate；否则 additive 与 replacement
路径、teacher 成本和真正进入训练的监督量无法比较。语法或格式 gate 只能证明样本可解析，不能证明其语义正确；
按 example 数匹配的 control 若没有同时匹配内容、分布和 token，也不能把收益归因给某一个 data operator。

<!-- source-family:SF-2026-ARXIV-2608-31102 -->

无完整结构标签时，训练反馈还可以来自下游QA：teacher看原图造问题/答案，交叉模型比较有图/无图回答以筛题，student识别出的table再交只读该table的reader答题，按参考答案F1训练识别器。[TRivia的受限接口](https://arxiv.org/html/2512.01248v1#S3)将原图参考producer与识别结果consumer分开，却不让模型agreement、attention去重或无图答不出成为gold真值。QA只覆盖部分cell关系，高reward不认证整份结构/文字，非法/重复候选先筛再算relative advantage还会改变组人口。按多次识别一致性分桶选数据，也不等只挑最难或未知分布覆盖；早stage有标OTSL与teacher OCR先验不能被末stage未标图抹成全链human-free。原图/各模型、QA/筛留谱系、结构目标和全部候选/组规则须共同保存，全部有标预训、八次选择/teacher核验、GRPO与reader调用及独立cell/结构回归均计费；参考、覆盖或净质量不合时，保可信有标识别/人工核验、较窄伪监督和原student，不由下游自答、高F1或参数小批准自证truth与普遍省费。<!-- source-family:SF-2025-ARXIV-2512-01248 -->

多模态 patch 还要把**任务格式变化**与**语义内容覆盖变化**分成两条干预。把相同图像上的 caption 改成 VQA，可能没有增加新的对象、属性或关系，却训练了按问题读取和使用这些信息的方式；给图像补充跨场景比较或细粒度关系描述，则可能扩大监督内容，但教师生成与过滤也会同时改变标签质量和分布。Data owner 应冻结图像、来源、teacher 与替换份额，分别比较 format-only replacement 和内容扩充，再交给训练与 Evaluation 在匹配预算、任务切片及回归指标下验收，不能用 example 数或一个总分替代这两个轴。<!-- source-family:SF-2026-ARXIV-2604-13054 -->

受限 3B 对照中，caption 替换 VQA 后综合均值接近，MMBench 和 ScreenVIVOv2 却退步；因此“没有增加新事实”不等于格式监督没有能力价值，更不意味着所有 VQA 都可删除。Pair-caption 内容扩充分支仍保留原 VQA，教师描述中的语义元素也只是知识密度代理，不是独立测得的知识总量。扩充内容增加生成、过滤与 lineage 成本，还可能遗漏任务接口所需的监督；任务格式要求明确、细粒度切片回归或教师可靠性不足时，应保留原 VQA 与静态 mixture。这个分支补充已有的 patch 验收，而不把单一模型实验写成 caption 优于 VQA 的通用演化律。

这不是静态清洗和配比的淘汰。信号噪声大、训练短、审计复现优先或 controller 成本高时，冻结 manifest 与
mixture 仍更可靠。阶段化 data pipeline 与动态 control 的论文只证明各自 workload 中的可行机制，不提供可
跨模型照搬的比例、stage 或演化律。

### Synthetic Trajectory Weight 可以由真实任务外层目标拥有

先生成再由外部 judge 二值过滤实现简单，却把 judge 偏差直接写进数据。bilevel 选择让下层模型在加权 synthetic multi-turn trajectories 上训练，上层 reweighting head 依据 held-out real trajectories 的损失连续调整每条权重。收益是数据选择与真实目标对齐，代价是双层优化昂贵、held-out 集可能被反复适配，且权重难解释；可靠 judge 或低数据量时，离散过滤仍更稳健。该证据只表明特定任务上的连续重加权有效，不证明它消除了 synthetic bias。

<!-- source-family:SF-2026-ARXIV-2605-24743 -->

### 通用数据可以从 Sampling Pool 演进为 Update Constraint

现有 data selection 主要决定哪些样本被消费；在目标数据稀缺、又必须保留通用能力时，通用数据还可以定义当前更新的 feasible set。目标数据产生拟更新，general-data gradients 只约束该方向不得越过已声明的能力保持边界，trainer/optimizer 仍拥有参数 commit。数据由此从 sampling weight 演进为 update constraint，而不是直接拥有 objective。<!-- semantic-body-binding:SF-2026-ARXIV-2605-07063 -->

投影约束可抑制小样本过拟合，却增加额外梯度、投影成本、通用数据偏置和约束过强导致的欠适配。general set 与部署目标失配或目标数据已充分时，应回退普通 mixture、selection 或无投影更新。exact-v1 的 SFT、RLHF、RLVR 设置只支持作者构造，不证明 feasible set 对任意目标域正确或投影普遍最优。

当任务数据含有有害回答时，逐样本质量过滤仍是便宜且可解释的基线；若要同时参照任务内安全样本与有害样本的分布，可以冻结 safety-aligned encoder，以完整 `(x,y)` 的最后 token 表示构造成本，让全语料的非负质量 `w` 总和为一，在两份带边际约束的 entropy-regularized transport plan 中拉近安全参考、推远有害参考，再按所选 Top-k 的 `exp(w_i)` 重新归一给 SFT 权重。这改变的是样本质量之间的耦合，不是在 trainer 每步投影梯度，也不把 cosine、参考标签或 transport score 升格为安全 authority；checkpoint、输入格式、参考任务/人口与选择预算需冻结，独立任务质量及有害输出评价仍拥有验收。[SOT 的必要方法与反侧](https://arxiv.org/html/2601.07200v1#S4)只支持作者四个小模型和人工污染语料：通用安全参考的某切片有害率 .543 高于 SFT 的 .426，选取 11分08秒再训练33分56秒也多于 SFT 的38分19秒，不能把少用20%训练样本当总费用节省。表征提取、两份 transport、选择与训练均付费，优化质量不等于后续训练权重，本文不据印刷梯度式补全 solver；参考失配、分布漂移或净收益不成立时，回退任务匹配的独立质量筛选、冻结 mixture 与人工/独立安全检查。<!-- source-family:SF-2026-ARXIV-2601-07200 -->

### Post-training Data Selection 是当前 Policy 的在线控制环

静态 difficulty sampling 在 policy 固定时可重放且易审计；RL 过程中模型能力移动后，长期保留已学会或完全不可学的样本会浪费 rollout。在线 selector 可以依据当前 policy 的 reward/gradient frontier 估计 active learning zone，再决定采样、降权或延后。

训练实例还可以由同一次尝试的中间历史产生，而不只对原题重新排权：把原任务与已执行响应、反馈的partial history组成新的训练起点，让policy从某个回合或改写深度继续一次改写，并完成该次评价所需的后续回合。[ExIt的受限分支](https://arxiv.org/html/2509.04575v1#S4)用同一起点的GRPO rollout组质量方差筛选有限buffer，并保留原题池混采；新后继暂借父起点分数，须区分继承分数与重新评价，高分不等它在当前policy下仍可学。回合、改写次数与token预算须分开，原任务/环境状态、历史、评分与policy版本也须可重放，不把旧反馈当新尝试结果。改善奖励、零方差与退化归一化须按实际消费者定义，不能从局部单步训练推出任意多步单调改好。所有prefix重放、环境恢复、候选生成/执行、embedding与buffer维护及独立新题回归均计费；代理陈旧、支持收缩或迁移回退时，保留固定题池、随机/分层混采及较短已验改写预算，trainer仍拥有参数更新，最终任务检查不由课程自签。

<!-- source-family:SF-2025-ARXIV-2509-04575 -->

在线选择还须把“给某任务的梯度多大权重”与“为它取得多少新交互”分开：在期望目标上可等价的重加权，不能给有限batch补出未采到的轨迹。一条受限多任务RL分支以参考return减当前return的gap提出任务采样概率，用KL正则、逐步更新和最小概率限制过度集中；参考可由已观察最大return估计，因此低平台也可能低估目标。[同Gridworld的采样/重权对照](https://arxiv.org/html/2605.14350v1#S4)中，均匀采样后加权甚至弱于普通均匀，支持检查有限数据的梯度估计，而不是只比较期望loss。最小概率不保证本batch实际覆盖；无样本便把return记零，会造成假大gap和采样震荡。环境交互、return估计、训练、调参与回归均付费，样本效率不等墙钟省费；低regret条件的迭代平均界也不授普通PPO最终checkpoint保证。估计、reference或总预算不稳时，保留均匀/分层采样和冻结mixture，不让一次缺样本替任务难度签字。<!-- source-family:SF-2026-ARXIV-2605-14350 -->

同一约束也出现在预训练与指令微调的数据清洗中。离线去重、质量分类和固定 mixture 在 checkpoint 尚未变化时最容易复算，但它们默认“样本价值与当前 learner 无关”；训练推进后，原本困难的样本可能已被学会，原本相似的样本也可能对当前误差面提供不同方向。一个受限分支让 data controller 读取当前 checkpoint 的 loss、相似度或质量 proxy，对样本做在线重加权，而 trainer 仍拥有 objective 与 optimizer commit。它把数据选择从一次性清洗演进为 checkpoint-coupled control loop，可能以相同 FLOPs 改善有效样本利用，却新增 feedback bias、selector drift、数据分布收缩与重放困难；proxy 与 held-out outcome 不一致时应回退冻结 mixture，并保留每次权重、checkpoint revision 与抽样概率。exact-v1 的 instruction-tuning/pretraining 实验只证明作者模型、语料与 proxy 下的相对结果，不给出通用样本价值函数。

<!-- source-family:SF-2026-ARXIV-2605-05227 -->

改变数据后，还应把平均质量与同质量模型之间的预测分歧分开：在同一测试人口和固定absolute epsilon门槛下，用Rashomon set表示可接受参数，再比较该集合内的ambiguity，而不在每份数据上重新定义“足够好”。一条[受限neighbouring-datasets研究](https://arxiv.org/html/2510.21303v1)可支持的窄条件是：数据等size，且对所有相关候选theta，差异点loss都按同一方向逐点支配时，共享样本项才可相消，较高loss数据的可接受集合为子集，集合单调的分歧指标因而不增。这不证明class overlap本身充分决定multiplicity；对两个不同Bayes最优模型直接相消共享项的印刷证明未闭，任意k与按各自最优loss重设阈值也不继承同一结论。有限tabular/LR/RF/小MLP的百模型committee只是近似集合，经验相关不是foundation规模或公平因果。全部清洗/imputation、重训committee、选择和独立质量评价都付费；门槛、逐点条件或测试人口失配时，保逐pipeline的固定质量/分歧面板与原数据基线，不由邻接名称或低分歧批准DP、唯一正确模型或通用数据处理法则。

<!-- source-family:SF-2025-ARXIV-2510-21303 -->

在线选择也可以让视觉语言 teacher 与当前视觉 student 共同提出标注候选，而不是把 teacher 的最高分标签直接当正确答案。一条受限分支分别按两模型分布构造 label supports，在两集合的并集上重归一概率、比较 JS disagreement，再与 student entropy 混合排序；高分候选还须经过表示空间的批内 coverage 选择，避免把一批相似难例重复送去标注。这里集合大小、两分布差异与样本覆盖是不同控制对象，最高概率的 confidence ratio 仍只是混合权重，不提供正确性或教师可信度证书。<!-- source-family:SF-2026-ARXIV-2603-23159 -->

[必要原证及反侧](https://arxiv.org/html/2603.23159v1#S3)的实际实验固定平均 support 大小，而非按真实标签的非一致性分位数取得有限样本覆盖保证；平均保留几类与真实类是否入集合没有必然关系。校准人口、每轮选择造成的分布变化和空并集归一须另验，不照录其分布漂移下的可靠性承诺。有限冻结特征实验中，teacher–student差异消失后普通coverage或uncertainty可更好，精心聚类的子池也比full-pool或random-subpool变体更慢；因此分别测选择质量、标注量与净费用，不把一项局部准确率当全链路加速。特征提取与cache、阈值、聚类、打分、标注和反复训练均付费；代理漂移、并集无效或预算不合适时，保留随机/分层采样、普通单模型uncertainty及独立held-out验收。

只有一个临时标注器时，也能从数据几何上找复标点：[Google 的高保真标签选样实验](https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/)按临时标签分组，在表示空间找标签不同但彼此靠近的样本对，以覆盖约束分配预算，再由专家复标。这里的冲突发生在两个相似样本之间，不是两个模型对同一样本的分布分歧。原始池、选样后池和独立自然流量留出应分开保管：该实验同时改变了标注人口与类别比例，较小模型几乎没有收益，被选择人群的改进不能代替自然流量或总成本验证。候选池临时标注的模型推理、聚类、近邻查询和专家耗时都应入账，边界哨点也不能取代随机或分层覆盖。

选样还可以先反复缩小候选池，再做最终coverage，而不让多个strategy在原池一次投票后直接标注：每轮在随机子池中多次提名，取union作为下一轮pool，最后才对幸存者与已标注集求coverage/uncertainty。[REFINE的受限分支](https://arxiv.org/html/2511.22344v1)保留被任一既定策略选中的机会，不保证真实高价值或罕见失败必幸存；后coverage也找不回已删长尾，相关坏strategy会继承偏差。随机pool的均值又含随机分母，不能把均值的期望直接换成两个期望的比值，再据此认证平均真实value必单调或收敛；这里只采有限过滤启发式。应绑定原池/随机子池、策略与轮次、各轮union、最终选择及标注版本，独立验覆盖与任务质量。MJR重复打分、embedding/cache、标注和反复classifier训练/验证全费，可并行不免多份资源，等label预算非等compute；代理或尾部覆盖退化时，保随机/分层覆盖、原池抽查和普通单策略，不由更多提名或较高局部准确率批准无损筛选与净省。
<!-- source-family:SF-2025-ARXIV-2511-22344 -->

若既有难题池的成功奖励几乎为零，仅把可解率推向某个中间区间，未必能找到通向真实难题的学习路径；有可靠易题或专家课程时，固定 mixture 与普通在线选择仍然合理。另一条条件分支把选择扩展为生成：teacher 生成问答课程，student 从同一 baseline 在课程上短程 RL，再由真实难题训练集抽取的奖励子集 `Q_R` 计算 `R(X)=Acc(student_after,Q_R)-Acc(student_baseline,Q_R)`，用这个实际进步训练 teacher，而非把合成题的约50%可解率当作进步。每个 inner loop 后先 reset 到 baseline；只有奖励移动平均越过阈值才 promotion 到较好的 student，并积累该阶段课程。因此 generator、学习阶段与数据版本彼此耦合，teacher 不只是对固定池排序，trainer 仍拥有 student 参数更新。

[作者公开机制](https://ssundaram21.github.io/soar/)及[后来精确v1核验](https://arxiv.org/pdf/2601.18778v1)只支持受限 Llama3.2-3B 数学难题设置；`Q_R` 来自 `D_train`，不是独立测试集，最终未见难题的 held-out 评价才检验泛化。重复 inner RL、teacher 更新、promotion 和新 student 评价都应计费，扩大 hard-only 的采样组并不证明端到端等预算优势。错误伪答案、难题奖励集反复适配和课程多样性收缩仍可能失效，不能从问题结构与正确率共变推出错误答案安全。工程上应保留 teacher/student checkpoint、奖励集与课程 lineage，并以独立 held-out 对照验收；真实进步不稳定或双层成本不合算时，回退专家课程、冻结 mixture 或较便宜的在线 selector。<!-- source-family:SF-2026-ARXIV-2601-18778 -->

内环若主要贵在每个candidate都重训，还可把generator搜索改成一条accepted-state链：新程序只从上个接纳的预训checkpoint继续，复制该状态做下游fine-tune/validation，改善才保留程序及预训状态，否则共同回滚；下游fine-tune权重不回流下一次合成预训。[PRECOCIAL的受限搜索](https://arxiv.org/html/2610.24970v1#S3.SS2)因此让fitness依赖当前学习阶段，不再是程序脱离历史的固定属性。比较程序质量须另在相同fresh训练量验，比较搜索则计全部拒绝candidate、fine-tune、LLM/等待与选择费；同evaluation数非同compute，更多kept预训也混入终点收益。小byte模型的局部差额与大搜索成本projection不授foundation-scale保证。状态/预算或独立质量失配时，保从同base独立评价、专家程序与固定mixture，不由复用checkpoint批准同等fitness或总费免费。
<!-- source-family:SF-2026-ARXIV-2610-24970 -->

若反复短训 student 再测真实进步的内环费用过高，也可只让真实难题引导课程内容，再用当前可解率筛选 stepping stones。一条[受限编码课程分支](https://arxiv.org/html/2603.15957v1)让 teacher 先读取受测预算内未解的目标题生成较易 lemma，再仅由 accepted lemma 生成较难 lift，不把原目标继续交给第二阶段；teacher 与 solver 可以共享参数、按不同角色和阶段更新。这用两级 proposal 与可解率带替代直接的目标进步 reward，却没有证明生成题保留原算法目标或真正通向它；代码可运行、测试通过和 embedding 新颖度分别只是有限准入信号。须保存目标池的失败筛选预算、各阶段 checkpoint、问题/程序/测试和接纳版本，并独立检查未参与选择的迁移任务与最终稳定解题，而不是把跨 checkpoint 的一次命中当持久能力。拒绝重试、solver 探测、全局 buffer 比较及联合训练都付费，更多样性或真实数据也未让所有切片更好；目标错位、预算超限或课程退化时，保留专家课程、冻结 mixture、直接 real-data RL，或愿意支付更贵内环的真实进步反馈。<!-- source-family:SF-2026-ARXIV-2603-15957 -->

在线选择若依赖梯度，还要声明用的是 raw gradient 还是 optimizer 当前状态诱导的有效 update；Adam moments、preconditioner 或矩阵变换改变后，同一样本的对齐排序可能不同。一条受限 proposal 先估计候选加入虚拟一步后对 held-out proxy loss 的影响，再用更新方向与 proxy gradient 的对齐、已选方向的冗余近似排序。[OPUS exact-v1](https://arxiv.org/html/2602.05400v1)需要 optimizer-state linearization、Hessian 的简化及可选 CountSketch，候选方向与未预条件化 proxy 也不是同一对象；这些近似和 benchmark-related proxy 不授 guaranteed utility 或任意目标分布收益。额外 candidate/proxy backward、sketch、历史维护和离线 proxy 构造应进入预算，固定 update tokens 不等总 compute 相同。状态身份、近似或 proxy 资格失配时，回退 raw-gradient/质量筛选、冻结 mixture 与真实 held-out 对照，trainer 仍独占最终 update commit。<!-- source-family:SF-2026-ARXIV-2602-05400 -->

仅按每个候选与目标方向的对齐排序，还没有处理多个被选样本怎样共同构成一次更新。另一条条件分支把选择写成集合残差：候选保留 raw gradient 的 Gram 关系，先用单位权重的残差匹配筛成员，再对这组成员求非负权重并聚合。Adam 当前方差状态则通过线性化移到目标梯度一侧，避免把每个候选都重复送过完整非线性更新算子。这样选择器同时提出成员和权重，但匹配的是冻结上一时刻方差后的局部 surrogate，不是精确优化当前 Adam 的真实效用；二阶效用解释还需要相应 Hessian 简化。

这一分工须共同保存 candidate/target 梯度、optimizer state、投影方式、成员与权重，特别不能把旧的逐坐标二阶 moment 直接投影成新的低维二阶状态。[受限选择实验](https://arxiv.org/html/2604.00001v1)中，少用样本而维持相同步数仍有任务低于完整训练；目标 validation 梯度既已参与选择，最终质量就须由另留的 held-out 人口验收。候选与目标 backward、投影、Gram、非负求解及状态维护都计费；近似、目标分布或总预算不可靠时，保留独立方向排序、随机/分层子集和完整数据基线，不让集合残差替 trainer 提交更新。<!-- source-family:SF-2026-ARXIV-2604-00001 -->

选择几何也可以来自小目标集的梯度子空间，而不是当前 optimizer 的有效 update：先做轻量 warm-up，对目标梯度矩阵做 SVD，将候选与目标梯度投影后按方向 cosine 选择。它有意保留目标集合的旋转耦合方向，却丢弃幅度与子空间外信息；projector 不携带曲率特征值，也不是 inverse-Hessian influence。经验 Fisher 子空间接近真实 Hessian 子空间，还须正 eigengap 及足够小的 residual curvature、经验 proxy mismatch；warm-up 后 loss 下降不独自满足这些条件。<!-- source-family:SF-2026-ARXIV-2602-18584 -->

这条分支增加 warm-up、目标/候选 backward、SVD 与特征存储成本，并把小目标集的偏置带入 selection。受限指令微调对照使用同 5% 选取预算，但 full-data 基线不同；一个 checkpoint、低维特征对多个 checkpoint、高维投影的存储与时间差不能全归于选择几何。Rank 增大或 warm-up 更多 epoch 也可能退步，目标 few-shot 同时用于选择与评价时更须独立 held-out 检查。目标漂移、子空间信号不足或净预算不合算时，保留 raw-gradient、optimizer-aware 选择或冻结 mixture，trainer 仍独占参数 commit。

目标梯度匹配也可能先被候选人口的共同方向支配：可先以problem相似度建target相关gate，再从gate内student梯度估mean与主成分，对candidate和target同样中心化/去主方向，最后联合方向cosine与target-span幅度排序。[DeGMatch的有限分支](https://arxiv.org/html/2610.24963v1#S3.SS3)改变的是selection几何，不是投影实际optimizer更新；gate本就依赖target，PCA也未辨认真正nuisance或因果因素。去更多方向不单调改善，相同example预算仍可能不同token与后训费用，重复generation不替独立训练seed。全部embedding/gradient sketch、PCA/存储、reference生成和后训回归计费；目标支持或保留方向不合时保raw/optimizer-aware matching、只relevance或随机分层子集，用独立任务而非更尖target相似度验收。
<!-- source-family:SF-2026-ARXIV-2610-24963 -->

若在完整 Target 上为每个候选计算梯度过贵，另一条分支用较小 Navigator 和固定通用 anchor 的平均梯度，先按域数据与通用数据的几何关系选择训练 mixture，再让 Target 消费该子集做普通微调。几何信号由 data selector 拥有，并没有在 Target 每一步投影实际 optimizer update；它也不同于上面的 optimizer-aware 虚拟更新。接近零的绝对 cosine 只表示该代理下近乎正交，不排除微小负对齐、有限步高阶损失或固定平均 anchor 未覆盖的能力退步。<!-- source-family:SF-2026-ARXIV-2602-06359 -->

这一分工把计算移到 Navigator、anchor 梯度、cluster、mixture 搜索和 Target 验收，跨规模排序相关不是逐点安全保证；梯度范数不等时，最大 cosine 也不等于最大内积。原算法多 episode 重算与 one-pass 成本估计并不一致，selection GPU-hours 不能替代全部训练成本，因此不采用“自然安全”、Pareto 最优或固定低开销保证。预算或迁移代理不可靠时，保留冻结 mixture、直接 Target 小规模 checks，以及愿意支付额外成本的更新投影；最终选择必须通过独立域质量与通用能力回归，而不是由代理几何提交参数。

长上下文训练还要决定被载入的远处文本是支持目标 token 的信息，还是应当抵抗的相似干扰，而不只是给整篇文档一个质量权重。一条条件分支让每阶段的当前 checkpoint 先定位高预测熵位置，再检索候选上下文；将候选前置后，只有相对熵下降超过阈值的文本才作为正上下文。接着以这些正上下文作第二次相似检索，把所得文本作为拟议 distractors，与正上下文打乱后共同组成训练序列。刷新 checkpoint 因而同时改变支持材料的选择与干扰材料的构造，仍以普通 next-token objective 更新模型；它不是把模型的预测熵升格为事实验证器。低熵只证明该输入使当前预测分布更集中，不保证找到了真实依赖；相似检索也不证明所得文本都是不支持答案的负例。<!-- source-family:SF-2026-ARXIV-2604-07809 -->

短窗口筛选与长窗口训练可以分开，但不能混同其证据：在约 2K context 中识别的熵下降关系，经打乱和扩展到 128K 后仍可能因距离、干扰或同样支持目标的“负例”而改变。阶段性重筛增加当前模型评分、检索、数据版本与 checkpoint 耦合成本；作者单一 Qwen2.5-3B 设置中的四阶段、每阶段 1B token 对照只支持同 token 预算下的受限结果，不证明相同总计算或可以无缝重叠下一阶段的数据生成。需严格重放或筛选成本较高时，冻结数据与单阶段扩窗仍是合理替代；动态路线应保存每阶段的模型、正上下文判据与拟议负例来源，并用实际长窗任务检查这种数据构造是否值得其新增成本。

多模态长窗还要联合选择监督任务与长度分布，而不只把样本拉到目标上限。[Seed的May13公告](https://seed.bytedance.com/en/public_papers/training-long-context-vision-language-models-effectively-with-generalization-beyond-128k-context)提出以长文档VQA、较分散的训练长度和偏检索的任务混合校准图文距离；[后到精确正文的必要对照](https://arxiv.org/html/2605.13831v1#S5)仅佐证这些已公告命题：同token下优于所测OCR路线，不等OCR普遍无用或总compute完全相同；更多近上限样本、推理比例或短样本也不单调更好。纯长VQA仍有短任务退步，混入短数据是质量折中，某个比例不是通用配方。数据制备、所有recipe搜索、长窗训练与judge均计费，训练外padding长测不认证任意更长文档依赖。任务、长度支持或短能力回归失配时，保留原OCR/短数据、较宽length分布与独立短长评价，不由上下文上限或平均分宣布无损长窗能力。<!-- source-family:SF-2026-SEED-MMPROLONG -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-33642:start -->
使用公开文档造监督时，teacher可能靠已有知识答题而不消费context。一个条件分支保留文档的复杂结构，先改变entity、数值和编号，再对同question与rubric分别给、不给改写文档作答；只有with-document达到质量阈值、without-document较低且差距足够时才接纳。双侧门既排“无文档也会”，也排“给文档仍不会”，与仅使预测熵下降的筛选测不同对象。

[Perturbed Documents v1 §2–4](https://arxiv.org/html/2609.33642v1)支持有限teacher/judge条件下的这条数据分支，不证明已清除记忆、重写保持语义或所有student真依赖文档。重写、双答案、rubric和重试有成本；native trace也会继承teacher错误，teacher强弱与student收益不一一对应，后续RL还有行为反退。应保存原/改写文档与question/rubric版本，另核改写一致性和held-out迁移；不稳定时回冻结真实文档、人工/确定验证或不采用该样本，筛选分数不取代truth和权利审核。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-33642:end -->

Selector 只拥有数据 admission，不拥有 objective；它用更高数据效率换 policy-dependent feedback、分布收缩和额外观测成本。frontier 估计不稳或需要严格复现实验时，回退冻结 mixture，并保留所有采样概率与 policy revision。

当每次调用完整 solver 或目标模型判断样本难度过于昂贵时，可以先用一次带 solver label 的 pool 训练 activation probe，把目标 solve-rate 作为生成器的近似 reward；或用 proxy trajectory 上动态 reference 的一阶 influence 近似更新 selector。两者都把昂贵内环判断摊销成控制信号，却把 probe/target drift、proxy transfer、mode collapse 与 penalty calibration 引入数据状态。Probe 和 selector 只负责候选排序，held-out solver 与目标模型训练结果仍拥有最终 admission；漂移或泛化失败时回退周期性完整求解与冻结 mixture。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-18284 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2606-18650 -->

<!-- source-family:SF-2026-ARXIV-2605-17003 -->

### 数据阶段切换也会改变最优 Batch 控制

沿用稳定训练阶段的大 batch 穿过 quality transition，在分布平稳时可以维持吞吐；新数据阶段刚切换时，梯度信号与噪声结构同时改变，固定 batch 会稀释短暂但有用的方向。Data/optimizer control owner 可以在切换点先降 batch、低位积累信号，再逐步 ramp up 抑制噪声。收益是把 phase transition 变成显式控制状态，代价是吞吐波动和额外调参；切换检测错误、数据异质性或 ramp 过快都会放大不稳定。没有可信 transition signal 时，固定 batch 或保守 warmup 仍更合适。exact-v1 只支持论文的理论结构与所测 midtraining 配置，不证明该 schedule 对所有模型规模与集群都优。<!-- source-family:SF-2026-ARXIV-2605-25698 -->

### Data tags 也可能训练一条隐式控制策略

Data mixture 不只决定模型“学什么内容”。当样本带有 task、mode、tool 或 budget tag 时，模型还会学习
“在什么输入下选择哪种行为”。例如，同一 checkpoint 的一部分 demonstrations 以 direct-answer marker
开始，另一部分以 reasoning marker 开始，SFT 实际同时训练了内容分布和一个隐式 mode policy：

```text
task features + data mixture + mode tag
-> learned mode probability
-> output length / tool path / sequential compute
```

这比始终使用长 reasoning 节省平均 token，也比维护两个独立模型减少 artifact 与 capacity 分叉；代价是
mode boundary 来自训练分布中的 correlation，未必对应真实 uncertainty、evidence sufficiency、latency SLO 或
cost。显式 tag 还可能成为 prompt injection 或错误 override 的控制面。Separate models、外部 router 和固定
single mode 在严格隔离、可预测 SLO 或控制策略尚未校准时仍然合理。

多模态数据会让同一问题进一步前移。Image processor 选择 resolution、crop 和 visual-token budget，决定
Transformer 最多能看到哪些证据；提高 token budget 可能改善细粒度 grounding，也会增加 context、Attention、
TTFT 与 KV 成本。数据系统因此应把 `source image -> transformation -> visual tokens -> task/mode label` 保存为
同一 lineage，而不能只保存原图 URL 和最终文本。模型后续的 reasoning 无法恢复 featurization 已经丢弃的证据。

这里的长期结论不是某个 reasoning/direct 配比或 visual-token 上限，而是：**当数据字段会改变控制流或计算量，
它就属于可执行 training policy，必须与 serving policy 和 evaluation workload 一起版本化。**

隐式控制面也可能来自原本不打算用于控制的附加字段。即使每条监督答案都正确，只要一个模型可见的注释长期可靠地指向目标，学习者仍可能把它当作比解题更直接的预测线索；字段名有奖励含义不是必要条件。[Correct Labels的有限适配对照](https://arxiv.org/html/2611.04395v1#S4)中，去掉注释后的准确率仍可较高，而同题的误导注释显著改变答案，说明审校label与只测clean输入不能互相代替。字段是否进入真实prompt、与target的相关性、来源和变换须一同记录；在固定题目、选项、gold及配对人口下，分别保留无字段、对齐字段和误导字段的完整生成结果、正确率、字段跟随及解析失败，不能只看一个去字段分数。

这不证明模型普遍偏爱奖励、一定从零学出该倾向或发生广义失准；原早期“奖励压过显式正确标签”的实验已因无法复现撤回，当前竞争标签结果反而常偏向正确性标记。次token选项打分也不是完整答案概率，读出恒选某字母时不能据低capture宣布防护有效；不同选项转换、训练seed和生成窗口不得混作同一人口。去字段或降低相关性只是待验证干预，须同时回归合法字段任务与原能力，并支付字段审计、配对评测、重新训练及完整生成费用；条件、解析或质量不合时保可信原数据、明确不支持的判断及独立复验，不由全正确label、高clean分或一条ignore提示批准无shortcut和真实RL安全。<!-- source-family:SF-2026-ARXIV-2611-04395 -->

## Quality filtering 在过滤什么

质量不是单一分数。数据 pipeline 可能组合：

- 规则过滤：语言、长度、字符分布、重复符号、HTML 结构。
- 内容分类器：教育价值、可读性、主题、安全或垃圾概率。
- Source-level policy：来源许可、可信度、时间与地域。
- Model-based filtering：使用模型对文本质量或目标相关性评分。

过滤器会降低明显噪声，也会带来选择偏差。规则可能误伤代码、公式、方言或低资源语言；模型过滤器会继承评分模型的偏好；过度追求“教科书风格”可能减少真实世界多样性。

这种偏差可以直接从抽样过程看出。把原始候选分布写为 `p_raw(x)`，把样本被保留的概率写为 `a(x)`（确定性过滤就是0或1），则在保留率非零时：

```text
q_kept(x) = a(x) * p_raw(x) / E_(x ~ p_raw)[a(x)]
```

因此提高平均质量与保持目标人口是两件事。假设原池两个等大的域分别保留90%和10%，等权读取保留集后，两域份额就变成90%和10%，不再各半；这不是 loader 自己产生的偏差，而是准入已经重写了分布。之后可以按域再混合，但 `a(x)=0` 的支持不能靠给剩余样本加权恢复。Retention、覆盖与后续 mixture 必须一起验收。

因此过滤策略需要同时报告 retention rate 和分布变化，而不能只报告“删除了多少低质量数据”。删除前后各语言、领域、长度和来源发生了什么，才决定模型看见了什么。

解释分布变化时，先冻结进入待测过滤器之前的候选池，再分开记被筛的文档与用于分组的来源；不能用网站数作页面保留率的分母。对同主题下的各来源切片，用筛前的合格文档数作分母，比较筛后保留率和筛前后主题份额，区分总体差异来自主题构成，还是同主题内部也存在保留差异。[AboutMe 的有限审计](https://arxiv.org/html/2401.06408v1#S4)把同一网站的来源描述与实际受筛内容页配对，提醒我们分组只是来源代理，不是作者真实身份，也不能用数据保留率认证训练后公平或直接设阈值。把来源映射、覆盖核算和独立抽核计入审计；无法可靠配对或覆盖稀薄的切片单列 Unknown，不把它们分摊进已知群组。 <!-- source-family:SF-2024-ARXIV-2401-06408 -->

当数据的瓶颈是监督而不是素材数量时，增加样本与替换标签应分开验证。保留同一批视频和相同的抽样规则，只将网页 alt-text 替换为由视频适配模型生成的描述，再比较不同规模下同一检索模型的效果。[VideoCC 的受限对照](https://arxiv.org/html/2401.06129v1#S5.SS3)中，原 alt-text 的文本到视频检索收益较早趋平，替换描述后仍随数据量增长；换视频池后收益大小也变了。这说明标注会改变扩量是否值得，不能推出合成标注总比人工好，或一定更省算力。应保留原视频、两种描述、标注模型及抽样身份，并把适配、标注和下游训练成本一并计入；描述偏离实际帧或目标任务时，保留原标签或重新校验，而不是直接扩池。<!-- source-family:SF-2024-ARXIV-2401-06129 -->

文档级过滤会丢掉一份大体有用、只夹杂导航或广告的材料，自由改写却可能引入新事实或改变风格。另一条分支先让较强teacher生成精修文本，再将原文与精修文本对齐，只提取删除span，蒸馏小模型输出受限编辑程序；部署执行器只执行这些删除，而不接受任意补写。[RefineX的受限实现](https://arxiv.org/html/2507.03253v1#S3)还跳过同一行多次出现字符串的模糊删除，并把chunk内行号映回原文。这里减少的是自由生成与输出token，不是证明原意不变：删除否定、条件或引用仍会改变真值，删除后新邻接也须验收，重复字符串跳过则会保留部分噪声。原文、teacher与refiner版本、chunk/offset、实际程序及执行后文本应共同留档，分别核程序可执行、语义保真与下游训练效用。等量预训tokens不抵消teacher造数和过滤费用，原实验也有质量下降样本；全部对齐、蒸馏、执行与独立回归都计费，定位、语义或净预算不合时，保原文、较粗可信过滤或人工确认，不由“只删除”批准零幻觉、无损清洗和全局最短编辑。

当不同语料的质量score没有共同刻度时，可以先按各自分位取等token小块，分别从头或由已有checkpoint续训小reference，再用目标能力比较这些数据带，而不是把两个过滤器的高分直接相加。[一份受限预训研究](https://arxiv.org/html/2512.07612v1)发现知识与情景常识的偏好不同，同源score更高也非所有任务更好；小模型/特定起点的量尺仍需目标模型验收，不是通用质量真值。后续可在多phase中更频繁重放较高分区，并按源内ordinal rank归一交错；它保留顺序而不统一score语义，按样本数交错也不自动固定token份额。分位边界、score版本、参考模型/目标benchmark、重复曝光及phase/merge顺序应共同保存；未齐的取带/平均口径不补唯一recipe。相同FLOPs下温和重复有局部收益，过滤更窄/重复更多也损其他能力，课程与学习率/模型平均共变不唯一识别顺序因果。全部质量处理、小reference试训/选点、数据重放/排序、正式预训与checkpoint平均/独立回归均费，6ND小比例不等实测wall或免费筛选。目标、稀有覆盖或数值预算失配时，保原代表性mixture、普通shuffle/较弱重复与小规模canary，不由分位或较好均分批准最优跨域配比、全任务胜和稳定保证。

<!-- source-family:SF-2025-ARXIV-2512-07612 -->

生成视频的接受条件还应面向它要训练的消费者，而不只按观感或prompt相似度排序：可以将box/mask、track与时序片段和规则线索交给评价器，保留各派生分数/原clip，再在相同入训frame数量下比较原始池、筛后池及只用真实数据的任务结果。[ADGVE的有限对照](https://arxiv.org/html/2512.06376v1#S4)中，未筛合成数据加入真实训练会退步，筛选后可恢复，支持分开验收可看性与训练用途，却不证明评价器的overlay/summary已是真实物理或安全标签。按自己的score筛选后该score升高不是独立验证，回归human质量与下游任务亦需分离制备/选择人口；训练recipe、保留率与生成来源改变时应重验，不能用不同指标的均值掩去退步。全部生成失败、密集标注、感知/track/VLM评分、fusion与阈值训练、下游重训及独立质量回归都付费，有限5秒clips不签无限长时序。Proxy、覆盖或任务预算不合时，保真实来源、较宽原池与小规模canary，不由synthetic量、更高综合分或局部任务改善批准普遍净收益和真实部署安全。

<!-- source-family:SF-2025-ARXIV-2512-06376 -->

数据预算很小时，也可不从生成池挑完整视频，而先把每类原视频编码为时空prototype，再用它持续引导视频生成；比仅以prototype作噪声初始化，更晚的引导保留了一条明确的原数据支持。为避免单个prototype固定整段运动，可随frame减弱引导，再从同类多个生成片段各取少量帧拼成训练样本，另由teacher给soft label。[GVD的受限分支](https://arxiv.org/html/2507.22360v1#S3)浓缩的是供分类器学习的数据，不保证拼接片段是一条真实连续轨迹，teacher预测也不是真实动作标签的独立认证。

应同时保存原数据/encoder与聚类、生成器/引导时段、各帧来源和soft-label teacher，按不同样本预算与实际student分别验收。原MiniUCF/HMDB对照中，IPC1仍有更强的matching基线，更多合成/soft标签才改善部分分项；因此不将组件组合当所有预算都更优。全数据编码、聚类、生成预训与全部采样、拼帧/teacher和下游重训均计费，固定生成峰值显存不代表总费用不随样本数增长。时序支持、迁移或净质量不合时，保真实coreset、较窄蒸馏与原训练集，不从少量样本的分类分数批准foundation能力无损或真实环境动力学。<!-- source-family:SF-2025-ARXIV-2507-22360 -->

过滤器若专为一个群体去偏，验收人口还应包含未被针对的群体，而不只回报目标分数：删除stereotypical句、删除group提及或交换group称谓，会共同改变共享语料中的关联，目标组的改善不保证其他demographic不发生stereotyping或counter-stereotyping偏移。[受限预处理对照](https://arxiv.org/html/2607.07937v1#S3)在TinyBERT/GPT2、pre/post和不同数据量中观察到这种副作用；单seed与Llama单切片不能授模型无关定律，association proxy也不等真实社会伤害或唯一内部因果，attention-rollout未明显变化不批准无影响。原/过滤语料、操作/目标组、训练recipe和独立非目标人口应共同保存，分别验target效用、交叉副作用与原能力；清洗/替换、训练及分组评价全部计费。人口支持或真实质量不合时，保原语料/较窄操作、小规模canary与人工审核，不以“debiased”标签签普遍公平和安全。<!-- source-family:SF-2026-ARXIV-2607-07937 -->

过滤之前，网页怎样被抽成训练文本也不是中性搬运：若正文、代码或公式已被提取器删坏，后面的同一filter无法恢复它。一条[受限模型提取分支](https://arxiv.org/html/2511.16397v1#S2)为同一HTML保两份同步结构：简化/截短的blocks只供小模型判main或other，未改原块的MappingHTML负责按标签取回内容，FSM只约束标签输出格式；随后再经typed content list和专门规则转Markdown。分类可见的前200字符不等最终正文只保200字符，但代表片段不足、标签误删和DOM映射仍会失真。选择原块减少自由生成新文字，不保证选中即正确、valid subtree即语义保真；代码/公式/表格的检测、线性化与渲染也须分别核验，不能由ROUGE或结构相似授代码可执行、数学等价或来源事实可信。

大规模路径还把subdomain内结构相似页面聚类，只对代表页分类，再把保留/删除选择合成XPath/CSS规则交CPU传播；因此并非7.3T-token语料的每个页面都运行同一0.6B模型。模板外页、代表覆盖、规则失效和重新分类的实际消费者须另验，不能由模型可扩展就签全域同质量。同crawl/同过滤流程的有限预训比较仍改变最终入选内容、文长/语言与曝光，支持整条提取路径的局部取舍，不唯一分离分类或格式化因果；2023 crawl实验也不直接认证2025发布语料，部分checkpoint/任务仍退步，标注与benchmark模板独立性未齐。全部crawl/DOM双映射、标注/分类训练、聚类与代表/rule传播、格式转换、过滤去重/采样和预训/独立回归都计费，输入输出token比不是相对CPU提取器的墙钟净费。映射、结构支持或质量预算不合时，保原HTML/可回滚block映射、已验规则或人工提取，不由文本更长、更多tokens或约束解码批准完整无失真和无幻觉。
<!-- source-family:SF-2025-ARXIV-2511-16397 -->

保住原HTML块，还须保住片段主体与可写权限归属：可信站点的页面可以混入第三方comment，publisher域名不能替这些片段签来源。应让片段身份随实际capture、文本extraction与curation记录传播，并分别保留各阶段的条件分母；静态检测到comment不证明攻击者真有写权限，可能高估可写面。[HalfLife的受限分析](https://arxiv.org/html/2607.15267v1#S3)以静态HTML替换和单Dolma流程估计入选，再另做controlled小模型token-mix实验，既非live注入也非真实frontier受害证据。这里补的是publisher与片段作者之间的来源交接；实际训练暴露和行为影响仍按后文投毒分账验收。无法确认主体或权限时，保原块与不可信片段标注、较窄可信来源及人工核验，不让网页声誉或提取成功替接纳签字。<!-- source-family:SF-2026-ARXIV-2607-15267 -->

原块回读还可与跨块关联分工，而不只为网页块作保留/删除分类：先把PDF解析成带身份的文字、公式和图像块，再让语言模型输出题目与解答的分组、跨页或分卷配对及插图位置，最后按这些ID取回原OCR内容。[FlipVQA的受限v1接口](https://arxiv.org/html/2511.16216v1#S3)将“选哪些块、怎样关联”与“回填选中的内容”分开，减少模型重写题干和长解答；但原prompt的短答案和题号仍直接抽写，不是所有字段都经确定ID回读。原页/卷章、块映射、关联结果与生成字段应分别保留，不能用同一个短题号替代完整来源身份。

回填保留的是解析器已有内容，不修复OCR公式、切分或错误关联；章号被归一掉、缺半边记录与跨卷重复题号仍可能污染后续监督。原三文档人工评价主要检查QA结构与图像位置，明确忽略部分公式细错；较高结构F1不批准数学答案真值、无训练噪声或来源许可，短答案还需独立核对。大规模训练和benchmark筛选在v1仍是后续工作，不能将其计划写成已运行的下游收益；单练习本每题费用也不等全流程或同质量净成本。OCR/版面解析、全部LLM关联与短答抽写、ID重建/失败重试、跨卷维护、内容人审和后续训练回归均付费。映射、配对或内容支持不足时，保原页与不成对记录、较保守抽取/人工核验，不直接晋升为可训练QA，也不由human-authored或少生成tokens批准无损监督。<!-- source-family:SF-2025-ARXIV-2511-16216 -->

当逐样本运行参考语言模型太贵时，也可先统计当前语料的token边际频率，再用每个文本块的平均log频率与原频率标准差识别两侧离群，而不先拟合一个预测loss的learner。[一项受限过滤对照](https://arxiv.org/html/2509.18577v1#S3.SS2)因此用便宜的分布代理换取较少的上下文信息：同一token multiset任意重排仍同分，不能把它称作条件likelihood、语法或事实的等价判据。少数语言和专业术语偏离总体频率也不等于噪声；先验语料、tokenizer、block边界与留存阈值应共同绑定，按语言、领域及独立任务检查误删与反退，而不只选总体均值最高的集合。子采样计数、排序与数据制备可以少于参考模型训练和前向，却仍加上全部目标预训、阈值搜索和回归费用，CPU时长与GPUhours不能直接拼成通用降本倍率。新分布或长尾支持不合时，保留目标域分层、已验规则/参考模型评分和较宽原始语料，不让便宜代理替质量目标作最终决定。

<!-- source-family:SF-2025-ARXIV-2509-18577 -->

便宜的行级规则也可把“这行像不像正文”与“删掉它会不会切断前后文”分开：先用规范化行的频数标记重复程度，再按原行序保留连续合格段及夹在其中的有限短桥；另一条规则以句末标点提出正文段，并保留被这些段夹住的短无标点内容。[受限顺序过滤](https://arxiv.org/html/2510.24139v1#S3)改变的是保留集合的邻接条件，不是每行独立评分，也不自动恢复语义连贯。孤立合格行仍可能被丢，桥也可能保住boilerplate；原文、抽取/换行、规范化hash等价类、count语料组、语言阈值与保留行映射须共同保存，不能把稀有或有标点当事实与版权资格。

保段删得更多，不等固定token训练预算更省；英韩的语言判据、tokenizer与规则也不同，不能只按两语均分归因语言。PTF叠加后英语SQuAD14.9降12.5、韩语KorQuAD7.9降3.9，韩语LAMBADA亦从81.9降80.6，选择题平均改善不能抹掉生成式问答反侧。阈值用同组benchmark选取而无独立selection holdout，fewshot取自validation/test又未闭是否移出计分人口，不授严格无污染成绩。全部抽取/hash计数/regex、阈值搜索、训练与独立长尾/生成质量回归均计费，52992 GPUh只是作者训练总账；结构、支持或净质量不稳时保原文/可回滚行映射、较轻局部过滤和独立目标验收，不由pattern或留存率批准无损正文与普遍净省费。

<!-- source-family:SF-2025-ARXIV-2510-24139 -->

可执行测试用于筛选合成监督时，还须把测试信号的分辨率与留存门槛分开：测试内容、数量和通过比例共同定义哪些解能进入训练，增加测试可能先删掉难题或非典型有效解，而不只是提高正确率。应在可核的共同题目与候选条件下分别比较测试构造和门槛，记录过滤前后题目难度代理、解的覆盖与独立任务效用；这是一份诊断要求，不声称所有实验已经固定了总生成或训练预算。[有限代码SFT对照](https://arxiv.org/html/2509.20837v1#S4)中，适度放宽门槛仅在较强测试信号下局部有益，弱测试下反会退步，不能把某个通过比例设为通用最优或生产代码的正确性标准。同源judge与有限人审也不成为完备真值；全部题解、测试生成与执行、阈值选择、人审和后续训练回归都计费。覆盖、难题支持或真实效用未通过时，保留更强独立测试、可信人工/混合核验和已验原数据，而不是取消验证或只追更高留存率。

<!-- source-family:SF-2025-ARXIV-2509-20837 -->

筛选门若随生成历史更新，还须声明用哪份人口估门，而不只保存一个分位参数。[一条受限合成数据分支](https://arxiv.org/html/2509.12546v1)将内部质量与外部检测分数合成准入信号，先用较宽门积累样本，再从此前已接纳样本的分数估计下一阶段阈值；它读取的是经过旧门选择的条件人口，不是全部新提案，因此不能把该分位直接解释成全池的固定接纳率或质量校准。拒样即使写入交互记忆，也不自动进入这份估门样本；生成器、评分器或旧门变化，还会改变历史分数的可比性与后续支持。应同时保存全部提案及接纳/拒绝、评分版本、warmup与刷新时点、用于估门的成员和独立下游检测结果，不让更高接纳分数自签真实标签或鲁棒性。原局部消融同时改变数据与训练预算，部分指标也反退；生成与弃选、外部检测、历史维护、额外训练和独立核验均付费。估门人口失配、支持收缩或质量回归时，保留冻结阈值、可信原数据与独立人工检查，而不是继续提高历史分数就宣布数据更好。

<!-- source-family:SF-2025-ARXIV-2509-12546 -->

当目标域只有少量正参考、难以写成完整类别说明时，还可以冻结语言模型，先以参考文本的生成似然训练一个域prefix，再比较候选在有、无该prefix时的likelihood，提出同域保留分数。[受限one-class选样分支](https://arxiv.org/html/2509.06524v1)把参考与候选的逐对交互压到一份可复用参数状态，不让这个状态拥有真实类别、内容质量或训练价值；高比值只说明该模型更偏向参考条件，参考偏差、模板与长度仍会进入选择。真实已知分布下的likelihood-ratio检验性质，不能直接给估计模型、默认阈值或固定保留量授最优分类/错误率保证；学习prefix的似然目标也不证明无损保存参考信息。应绑定reference、冻结scorer/prefix、候选文本边界与实际保留成员，将域相关、质量/多样性和下游训练效用分别验收；阈值改变还会改变训练人口与预算，部分任务反退不能由平均提升抹去。参考审校、prefix训练、全候选双前向、索引/存储、筛选和完整后训/独立回归均计费，不以少量可训参数或选择阶段秒数签全流程降本。参考不足、域漂移或净收益不合时，保质量过滤、随机/分层mixture、原全池与独立holdout，不让域分数替数据真值或能力验收。
<!-- source-family:SF-2025-ARXIV-2509-06524 -->

数据的选择代理还可以读取冻结learner的生成过程，而不是只看文本质量或参考域似然：对原内容作一次受限生成，在最终生成token处比较中间层与末层hidden的cosine，再将分段并平均的向量交给用发布前后材料训练的轻量分类器。[受限跨层选样分支](https://arxiv.org/html/2509.07311v1)中的类别只是这份时间与语料支持上的familiarity，不是预训练membership、知识真值或逐条样本的普适价值；原文从dataset分类落到每条SFT成员的粒度未闭，不能补成精确selector配方。不添加任务说明仍依赖原输入、生成终点和解码条件，entropy或梯度相关也不证明泛化因果。checkpoint、原内容/token边界、生成上限与终止、层轴、分段聚合、proxy标签和实际保留人口须共同保存；同样本数不等同tokens或总compute。代理语料制备、生成/hidden提取、分类器、全池选择、SFT和独立回归都计费，长摘要或特定切片可能反退。标签、选择粒度或净收益不成立时，保留普通质量过滤、随机/分层mixture与完整池，以未参与选择的真实训练结果验收，不让一个“不熟悉”标签自签未知知识或训练收益。
<!-- source-family:SF-2025-ARXIV-2509-07311 -->

选样表示也可以来自独立的LLM–SAE filter pair，而不要求每个待训练模型提供自己的梯度或特征：先在候选池统计固定层SAE特征的激活强度、频率与正激活entropy代理，提出少量feature集合，再按样本中这些feature的表达排名，适度替入其它feature增加探索。[一条受限指令数据分支](https://arxiv.org/html/2611.04085v1#S4)将同一selector用于不同target模型，但可复用的是数据选择规则与成员，不是把其SAE方向直接当成目标模型的更新坐标；末token pooling也不保证捕获整条监督的全部信息。Scorer/SAE版本、层与字典、统计人口/估计规则、token边界、重采样和实际成员须共同冻结。

高排名不证明这些feature是已解释的instruction语义：原top特征的可核说明不足，两份语料排名相近也不保证跨域通用。按分数降序训练还与学习率schedule耦合，应将subset、顺序及更新预算分别记录；100例的局部指令judge收益不等全benchmark保持，更大样本预算也可弱于随机选择。全池前向/SAE、entropy统计、选参、feature解释及全部target训练回归都计费，不能只数保留样本。代理、长尾覆盖或真实目标/预算不合时，保随机/分层选择、原全池与可信质量过滤，不由较小子集、解释标签或一个复合均分批准全量训练等价和免费跨模型迁移。<!-- source-family:SF-2026-ARXIV-2611-04085 -->

多语言共用scorer时，还要分清比较标签从哪里来、分数怎样对齐、每种语言最终留下多少数据。一条[受限跨语筛选分支](https://arxiv.org/html/2507.01785v1)先把多种英语rater的相对偏好拟合为统一评分，再翻译比较对、传递原排序，并用同内容的parallel译文施加中性比较约束。这里训练的是英语准则在所选译文上的一致性：翻译保序与译文等质仍是假设，分数差接近零不认证各地语言/文化质量，更不把模型多数意见变成人类真值。语言内Top-k或固定保留率又定义另一份mixture支持，不能因共用分数就默认各语等量或全局阈值可交换。应分别保留原比较/raters、翻译与confidence筛选、cross/parallel配对、每语保留及独立本地任务验收；叙事/长尾覆盖和部分任务会反退。标注、翻译、全池评分、selector训练及全部pretraining对照均付费，更多Uniform数据也不是同预算基线；标签或本地支持失配时，保留原文、分语言/分层配比和可信人工检查，不让跨语agreement替训练质量或代表性签字。
<!-- source-family:SF-2025-ARXIV-2507-01785 -->

多语候选池还可以先按目标模型的语言组可分性预筛，再交给任务相关或多样性选择器，而不让一个分数同时承担质量与最终配比。对带答案的训练实例取指定层/位置表示，比较同语组内距离与最近异语组距离，各语言先保留有限高分成员；[受限预筛分支](https://arxiv.org/html/2511.10229v1)把较昂贵的后续选择限制在这份候选池，保留量仍须相对原全池另算。高可分可能来自文字系统、话题或答案模板，不认证优质监督；低分也可能承载跨语共同支持，不能永久视作噪声。模型/层位、instruction与goldresponse模板、语言标签/人口和距离归一、预筛及最终成员须共同保存，单成员组/零距离等退化不由一般公式自动合法。应分别比较预筛、后筛、语言内覆盖与独立下游表现；同一分数的桶均衡课程又改变训练顺序，不能把两种人口混成一次收益。全池前向/距离与驻留、后续selector预热/梯度、全部训练和逐语/翻译回归都计费，较少后筛样本不代表生命周期净省。稀有语言、共享支持或真实质量失配时，提高预筛覆盖、混入低分/分层样本或回原全池，不由更清楚的语言簇、较小子集或局部均值改善批准普遍优质与跨语言能力保持。

<!-- source-family:SF-2025-ARXIV-2511-10229 -->

选样目标若是某个可命名的罕见概念，还可先以检测框的冻结embedding提出异常候选，再由caption与固定词表映射概念，最后按scene选择人工标注和下游训练人口。[受限概念挖掘分支](https://arxiv.org/html/2512.05482v1#S3)的二维选择不等三维标签，异常分数也不是原高维稀有性或训练价值真值；检测漏项、投影邻域、caption类先验和词表共同限制召回。nuScenes有限matched-volume声明下目标类改善仍伴其它类反退，完整数据质量更高，不能把局部优势写成全部效用保留。原文目标/稀有/随机份额未闭时只采用分责与局部比较，不交付精确百分比重放配方或等标注人时保证。应保全池、检测/embedding、异常规则、词表/概念与scene去重及最终3D标签身份，计所有前置编码、挖掘/命名、人工标注、训练和目标/非目标独立回归；支持或净收益不合时，保随机/分层探索、原全池和可信标注，不由“异常”或少scene批准真实长尾覆盖与生产净省。

<!-- source-family:SF-2025-ARXIV-2512-05482 -->

多语言份额还不能替文化支持签字，跨训练阶段比较时尤其要保持量尺和文本边界：预训练全文的文化标记、后训练prompt里的文化线索、completion实际表达的文化知识，是三份不同证据。[受限的公开语料审计](https://arxiv.org/html/2606.13808v1#S3)发现增加语言可增加所见地域而不必增加文化内容比例；但抽样、过滤、tagger和来源不同，横向corpus差异不能证明同一模型在后训练遗忘了什么，也不认证有文化词的prompt能教会合适回应。应分别保存原语言/翻译与本地来源、stage、被标注字段、tagger校准和实际进入loss的人口，再由独立本地任务检验学得能力；筛culture子集与保全池加marker也不是同一干预，局部收益仍可伴通用任务或文化切片退步。标注、翻译、额外context、训练和本地审校都有费；支持或标签不可靠时，保留原语料、分层mixture与人工/下游验收，不由语言数、tag比例或marker自行批准文化覆盖与alignment。
<!-- source-family:SF-2026-ARXIV-2606-13808 -->

在偏好pair上，当前评分器的低置信不等于原标签错误，也可以只是暴露了值得补样的学习缺口。一条受限数据分支把人核参考与模型标注的训练人口分开：先用前者检查在后者上训练的RM，再按错误或低置信样本的属性检索相似pair，以人类标签示例指导LLM重标；扩到大池时，另训的人核参考RM与当前RM或judge的一致性只决定哪些原标签可直接保留、哪些需继续核验。模型同意仍不是人类偏好真值，按预设指南优先客观、低争议样本还可能压掉少数偏好；被筛掉的pair更不能一律翻转标签当作已纠正，[受限偏好数据对照](https://arxiv.org/html/2507.01352v1)对这条回收分支只有经验增益、没有逐项严核。参考标签、检索属性、各RM/judge版本、原方向和重标来源应分账，并计入人工、外部工具、检索、模型调用及各轮训练全费；支持域、标签可靠性或独立质量回归不成立时，保留原pair与Unknown、较窄自动筛选及可信人工复核，而不让一致性门自行签发gold。<!-- source-family:SF-2025-ARXIV-2507-01352 -->

多模态训练样本还可以先拆开“画面里描述了什么”和“作者额外推断了什么”，让图像一致性、推断逻辑和知识支持分别产生筛选信号，再决定保留原样本。分解本身也是有损变换：净化 summary 可能删去 claim，未出现某类 claim 时给默认高分也会改变选样偏好；auditor 的内部知识不是外部事实核验。[有限分解审计对照](https://arxiv.org/html/2604.20544v1)支持这种筛选接口，却有任务反退，同源生成/分解/打分还会共享偏差。应保存原句到 claim 的覆盖、各 sensor 身份和最终人口，并同时核未提及与被删内容；候选生成、分解、全部审计和后续训练均计费，少用样本不等总费用更低。分解不完整、知识支持不可查或能力回归时，保留原始内容、普通质量过滤与人工/外部证据核验，不让平均 audit score 取得训练真值。<!-- source-family:SF-2026-ARXIV-2604-20544 -->

选择还发生在抓取之前：有限 fetch budget 要同时决定访问哪些 host、以及每个 host 抓多深，不能把已有文档过滤分数直接当 Web discovery 能力。可先按 host 获取少量样本，再以其质量 density 提出加深预算；graph centrality 与语言、链接发现价值是另一种信号。[Host-aware crawling 的受限模拟](https://arxiv.org/html/2610.13321v1)只在已抓页面上比较预算分配，classifier yield 不是下游训练收益，也不证明少数样本足以代表任意 host。偏向高 score 来源会改变语言/地域/内容覆盖，须保留探索份额与分布检查；广泛发现、未知 host 或 scorer 失配时，centrality 探索与均匀/分层抓取仍合理。<!-- source-family:SF-2026-ARXIV-2610-13321 -->

多模态选样还要区分“答案容易拟合”和“给出的模态确实改变了监督”。一个受限分支对相同question与target answer冻结probe，分别计算有、无video条件的loss，以差值提出video-dependence信号，再与运动、问题级时间需求、答案稳定性和来源覆盖等描述符共同排名。差值只说明该probe在这两种条件下的响应，不认证真实时序依赖、答案正确或独立因果；高motion和多次回答一致也不能签发样本真值。原始row、video/frame采样、target、probe与各描述符版本须共同保存。<!-- source-family:SF-2026-ARXIV-2603-12478 -->

排名之后还要决定哪些样本允许组成训练集合：可以保持同一个scorer，用目标相关的video比例、时间信号最低覆盖、来源floor与分层quota约束选择，而不是把单分数Top-k当成完整mixture。[GDO的有限对照](https://arxiv.org/html/2603.12478v1)支持这种偏好与admissibility分责，但四配置还同时改变子集大小，短video/image训练池对超长video的支持仍有限，部分任务和消融会反退。双条件probe、多次decode、flow/聚类、筛选搜索与后续训练全计费，较少samples或更早达到某个参考分数不等于总compute/墙钟更少。描述符失准、长尾覆盖或净预算回归时，应保留随机/分层集合、原完整池与冻结mixture，并用独立held-out训练结果验收，不让选择器代替trainer objective。<!-- source-family:SF-2026-ARXIV-2603-12478 -->

多模态难度还可以用不同仪器提出，而不从一份正确答案直接读出：逐级随机遮掉图像像素，在每级多次生成并以gold估通过率，首次跌破门槛的位置量出当前probe对这类损伤的敏感度；另一条路径比较生成时分给image与text的attention总质量，再按两种分数选择训练成员。[受限双probe分支](https://arxiv.org/html/2511.06722v1#S3)改变的是观测条件与筛选人口，不识别题目的内在难度或真实推理电路。关键文字被少量mask破坏可使简单题显脆弱，未遮住线索或语言shortcut可使困难题显稳；原图全失败者先被排除，也不能据此认定无训练价值。Attention质量比未按每模态token数归一时，更多patch本身就可抬高比值，跨模态均衡亦不证明两侧信息都被有效使用。Probe/checkpoint、mask分布/重复与gold、token布局/层聚合、阈值/未解人口及最终样本manifest须共同保存，不能把sensor分箱直接认证为grounding标签。匹配样本量的随机对照可验局部选择收益，但换SFT/GRPO阶段或更新预算后的差额不能全归难度排序；更小集合也仍有任务反退。全部扰动/生成/判分、attention提取驻留、选参、各阶段训练与独立视觉必要性/原能力回归都计费；测量支持、长尾或净预算失配时，保随机/分层集合、原完整池及独立目标验证，不由中等难度、高模态比或去SFT批准真实因果推理和普遍净省。<!-- source-family:SF-2025-ARXIV-2511-06722 -->

同图不同指令还可以产生不同的选样表示：先用当前VLM的user-query到visual-token权重提出所取视觉集合，平均这些位置的hidden，再对整个人口的表示中心化并提取主子空间，用row leverage提出保留成员。Query改变的是支持集合的选择，不意味着前置视觉hidden已经读取未来指令；全局谱支持也不是样本真值、grounding或下游能力证书。[有限对照](https://arxiv.org/html/2602.11636v1)中不加指令条件的分支仍在部分任务更好，扩大子集或使用第一层也不是各slice单调最优。应共同保存checkpoint、模板、token选择、中心化、rank与实际训练成员，特别检查低方差稀有能力；此处漏选尾部是工程风险，不是论文已验证结果。编码/attention提取、全数据表示驻留、SVD与后续训练都付费，固定维度小rank的复杂度不等已测净省时。信号失配、覆盖或总预算回归时，保留随机/分层子集、完整训练与独立质量切片，不用谱能量替能力验收。<!-- source-family:SF-2026-ARXIV-2602-11636 -->

谱坐标进入selector时还须检查它的不可辨识自由度，而不只看特征分解成功：冻结encoder后以batch cosine构Laplacian，用Fiedler向量直接排序，会使同样合法的v与−v反转top选择；例如两成员坐标(−1,1)换号便交换最高者，不能从同一特征值批准唯一训练子集。[GSTDS的受限分支](https://arxiv.org/html/2507.04269v1#S3)还将排名与随机半池、采样数和随训练变化的数量组合，它们应各有固定身份，不能把不同人口都叫同一谱选择。原文符号、weighted半池与schedule未闭时，只保此排序接口及反证，不补通用recipe；较低FLOPs配置质量亦可低于完整训练。全池feature、每batch谱分解/驻留、采样与训练回归均付费，参考encoder也非免费。方向、抽样或质量预算不合时，保随机/分层子集、可验证的符号不变谱统计或原完整池，不由较平滑谱和较少样本批准数据真值与无损净速。
<!-- source-family:SF-2025-ARXIV-2507-04269 -->

低秩选样还可以把“哪些方向代表数据”与“这些方向对应多少当前loss”分开：先从cheap embeddings选landmarks，只在这部分调用昂贵目标模型，再用其loss和表示系数估计其余样本的贡献，并把子空间外残差加入采样分数。非均匀抽样若仍等权消费，就会把抽样偏好再次写进objective；要估计完整池的固定loss，权重必须与实际抽样协议对应。设池中有 `n` 个样本，当前checkpoint的loss为 `ell_i`；每次以正概率 `p_i` 独立、有放回地抽取，共抽 `s` 次，抽中的索引为 `I_j`，则：

```text
L_full = (1/n) * sum_i ell_i
L_hat = (1/s) * sum_j ell_(I_j) / (n * p_(I_j))
E[L_hat] = sum_i p_i * ell_i / (n * p_i) = L_full
```

这里的期望针对抽样随机性，不表示一个实际子集就精确还原完整池；概率很小还会放大权重与方差。若某个有非零loss贡献的样本被置为 `p_i=0`，其贡献无法靠其余样本补回；若改成无放回抽样或抽后去重，也不能原样沿用上述逐次抽样权重。[受限残差采样分支](https://arxiv.org/html/2606.16045v1#S5.SS2)因此不同于只保主子空间或追求集合去相关；embedding低rank仍不保证目标loss沿同一basis可近似。真实文本landmark、任意向量basis与KRR代理也不能互换，当前loss近似不授后续训练轨迹或独立任务无损。残差权太大可偏向outliers，小投影误差也可能漏稀有能力；部分task/比例仍不及聚类或fulltraining。全池编码、basis/代理拟合、landmark打分、概率/权重支持、调参与实际训练回归均付费，forward估算不是净墙钟。代理、尾部覆盖或质量费用失配时，保random/分层子集、普通聚类与完整池验证，不由谱结构或固定loss无偏批准通用最优数据价值。

<!-- source-family:SF-2026-ARXIV-2606-16045 -->

域相似度也未必是预训练子集的合适目标：只接近少数参考域的文件，可能集中在同一表示方向。[一条受限集合分支](https://arxiv.org/html/2504.20644v1)先固定encoder与标准化，再按所选文件集合的协方差提出去相关选择，而不把单文件相似度相加后就认定覆盖充分。它与保留全局主子空间支持是不同取向，较均匀的谱也不保证语义质量、稀有能力或真实来源独立；表示、归一、候选池、选择成员与训练人口须共同版本化。文件保留比例、实际unique tokens、重复暴露和训练token预算分别结算，全池编码、集合搜索/调参、训练与独立评价都付费。有限预训练对照仍有单任务反退，扩大子集或更换encoder也非单调获益，不从弱次模条件或更均匀谱签通用最优、无损或端到端省费；proxy失配、长尾质量或净预算回归时，保留质量过滤、随机/分层mixture与独立任务切片，而不让集合几何替代能力验收。
<!-- source-family:SF-2025-ARXIV-2504-20644 -->

数据子集的效用还可由“共同更新会朝哪里走”估计，而不只把逐文件分数相加：在固定checkpoint与目标上，以hidden/residual对齐提出相关度，再用子集更新向量和的二次范数表达自项与样本间冗余，压缩成可缓存sketch后预测候选干预的相对收益。单步smoothness只启发这个结构，序列池化、曲率近似和从乘积kernel改拼接sketch都使它成为surrogate，不是完整重训下界或单文档因果。组件权重、归一化与保留/删除口径须在development冻结，再用相同池/训练recipe的独立subset重训验排名；近全删除、换目标与极小效用gap可使排序失稳。校准、全池编码/sketch、构建及全部重训都计费，cached sweep快不代表全链省费；目标、支持或实训效用失配时保原质量过滤、随机/分层mixture和独立任务切片，不让几何分数直接签发数据价值或删除权。 [受限原件](https://arxiv.org/html/2606.06892v1)。<!-- source-family:SF-2026-ARXIV-2606-06892 -->

目标回答的 likelihood 高，也不证明样本教会了当前指令：回答可能仅凭输入或通用模板就很容易生成。一条条件分支固定输入 `X` 与目标 `Y`，比较原指令 `I` 和从同一输入生成的替代指令 `I_k` 下的 `p(Y|I,X)`，将 instruction-specificity 与独立质量项分账；用同一 `Y` 的 likelihood 筛选较难替代项，可减弱容易负例造成的虚高。它没有生成错误答案，也不拥有真实 conditional mutual information 或 scorer 正确性的保证。替代生成器、scorer、长度归一、温度和保留成员须进入筛选身份，额外生成与打分成本也要计入预算；按样本比例保留不等于匹配训练 tokens。[受限对照](https://arxiv.org/html/2602.03103v1)仍有随机或 PPL 筛选占优的切片，替代指令失真、质量项失配或总成本不合算时，原有质量过滤与随机/coverage 对照继续成立。<!-- source-family:SF-2026-ARXIV-2602-03103 -->

为目标输入补充训练覆盖时，语言相似度也未必是合适的采样距离。一条受限分支先对目标开发输入作语义聚类，比较辅助数据池的覆盖缺口，再按容量与覆盖预算选择辅助样本，而不只依语言表面距离；边界分数只提出哪里值得补样，不成为真实知识缺失或答案正确的 oracle。[有限语义缺口对照](https://arxiv.org/html/2604.20720v1)支持这一选择轴，却不由 pool quota 认证尾部覆盖；分布 JS 接近也可能漏掉对任务关键的局部变化。Encoder、表示/聚类、开发集、辅助池、adapter 与训练人口须共同版本化，并计入编码、检索、训练和独立能力回归全费。缺口估计、类别支持或净收益不成立时，保留随机/分层供给、语言覆盖与可信原语料，而不是继续追逐单一距离或分布分数。<!-- source-family:SF-2026-ARXIV-2604-20720 -->

质量分数与多样性还可能属于不同的选择对象：前者可对单个文档加总，后者通常依赖整组文档的互补或重复关系。固定保留数量时，一个联合选择分支把每个样本的可训练 logit 转成无放回抽样的 mask，按选中集合的质量与 diversity proxy 更新选择策略，而不是先按 quality 排序、再假定保留下来的集合自然多样。分块选择可以降低求解成本，却会丢失跨块关系；mask、块划分、保留比例、reward proxy 和最终数据成员都必须保留 identity。

这条分支仍是 proxy 驱动的 curation，不是全局最佳训练集的证明。[PGE Mask Learning 的受限对照](https://arxiv.org/html/2512.24265v1)中，某些 quality/diversity 联合目标改善下游任务，另一种 diversity proxy 的联合反而退步，不能把“更均衡”当普遍更好的 recipe。共享 group 均值与方差参与梯度标准化，也不能只凭样本独立就授予无偏或必降方差。Embedding、质量打分、selector 优化与后续 pretraining 都要计成本，selector 相对另一个选择算法更快不等于整套训练更省。关系跨块、proxy 失配或总成本不合算时，保留可审计的质量过滤、随机/coverage 对照与人工切片，而不让联合分数替代最终能力验收。<!-- source-family:SF-2026-ARXIV-2512-24265 -->

若同一输入条件有多种候选，集合多样性还可拆成组内与跨组两种尺度。一条受限分支先对每个概念组的候选做独立质量准入，再按候选与同组其他句子的平均 embedding 距离保留局部变体；汇合后才将单句质量与相对整个候选池的关系分数共同用于全局选择。组内不重复，不保证跨组覆盖；相对原池较远，也不保证最终选中集合真正互补。因此概念组、quality scorer、embedding、局部保留及全局成员须分别绑定，不能由一个联合分数接管语义真值。[有限合成与学生训练对照](https://arxiv.org/html/2603.18361v1#S4)支持比较这两尺度的取舍，但质量优先、diversity优先与混合选择占据不同位置，并非所有模型或迁移任务都同时获益；原文scorer身份与评价口径也不完全一致，不移植其精确配方或宣称普遍Pareto改善。扩候选、质量打分、局部/全局关系计算和学生训练均计费，相同句数不是同token或总预算；仅适合概念到文本的有限证据不授任意合成任务。下游质量、长尾覆盖或净预算退步时，保留可信原语料、单项过滤、随机/分层集合与原joint选择分支，以独立任务切片验收，而不让数据proxy自行认证能力。<!-- source-family:SF-2026-ARXIV-2603-18361 -->

分组也可以先限定judge的比较参照，而不只控制diversity配额：先让模型提出开放tags，经频次/关联和人工merge规范化，再以文本表示聚cluster，只在组内作成对relative评分，交换候选位置后选较好者供SFT。[TACOS的受限分支](https://arxiv.org/html/2507.03673v1)使标签、分组和相对质量成为三份资产，组内胜出并不等跨组可比的绝对质量，低频过滤还可能丢掉长尾意图。应保存原pool、tag/人工规则、cluster与pair参照、保留成员及训练预算，独立验标签支持与学生；精炼或额外正则另算干预，不能把全收益归selector。固定1k样本多epoch与原池少epoch不等token/总费，部分任务仍弱于简单长样本或LIMA。全部tags、人工merge、embedding、成对judge/精炼和SFT回归都付费；参照、长尾或净质量失配时，保独立quality过滤、随机/分层原池与较少局部比较，不由更高relative分或训练缩短批准全局最优数据。

<!-- source-family:SF-2025-ARXIV-2507-03673 -->

同样的数据筛选还要绑定下游适配预算：冻结 encoder、只训练 head 时，预训练人口的词汇覆盖可能更明显地影响可分性；允许全模型微调后，适配本身可修补部分覆盖缺口。比较随机与词汇多样人口，应保持实际计算预算并分别报告这两种更新方式，不能把 word count 当作精确 token 预算或把相关的形态/句法/语义变化隔离成单一词汇因果。一个等 H100 小时的有限对照在较小 encoder 的 head-only 场景改善更明显，但全微调不一致、较大模型差距减弱。由此只采用“数据覆盖×可训练面”的交互检查，不以多样性取代质量过滤；筛选/分词/编码与适配费用共同结算，保留随机混合和全微调作任务相关回退。<!-- source-family:SF-2026-ARXIV-2602-22014 -->

覆盖也可由同一support样本的变换产生，但增强强度须与表示能否更新一起比较：冻结encoder时，head只在既有feature几何中拟合；允许adapter改变encoder后，变换分布又成为表示适配的训练支持。[CoCa的受限few-shot对照](https://arxiv.org/html/2512.12824v1#S4.SS3)显示冻结读出中轻增强可有益、较强增强在部分shot反退，可适配分支的强增强则有有限收益；这不是所有冻结features都怕增强，更不是LoRA严格必要或已识别唯一因果。应共同保存原support/类标签、变换种类和强度、head/encoder可训练面、目标与sampler、shot及独立调参/评价人口；CE随机batch与需同类正对的SupCon分层batch、额外projection和更长训练都要分账，不能把同时变化后的均分全归于一个loss。局部梯度活跃或tSNE更紧不认证新任务泛化，验证集反复选点也不能自签独立test；有限原对照还存在Hybrid分项退步。全部原预训/support/文字原型与模板、超参/变换搜索、特征编码/adapter训练和新旧任务回归均费；变换破坏任务支持、可训练容量或净预算不合时，保原图/轻增强、冻结feature读出或匹配预算适配，不由更多变体、训练满分和紧簇批准无过拟合、普遍不变性或免费提效。<!-- source-family:SF-2025-ARXIV-2512-12824 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22651:start -->
当 image-caption pair 已处于高全局 alignment 区间，继续用同一个分数排序无法说明 object、attribute 或 relation
phrase 是否真正影响 scorer。一个两阶段分支先保留 coarse filter，再以保持 subtoken count、lexical removal 与
surface form 的 controlled substitution 测 phrase sensitivity；该信号只拥有相对 selection proposal，不是视觉
grounding、localization 或因果证明。它增加 parser 与多次 scorer pass，并继承 scorer/tokenizer 偏差、nonce artifact
与高阶交互遗漏；replacement invariance、跨 scorer transfer 或 held-out composition 不成立时，应回退 coarse
alignment、随机/coverage control，并保留人工或 region-grounded evidence。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22651:end -->

### Reasoning likelihood 也会混入 Step-boundary 结构

用当前模型的平均 token log-probability 选择 reasoning demonstrations，成本低、容易重放，也能衡量文本与当前 policy 的兼容性；但它不直接等于推理质量。一个 step 的首 token 要在尚未展开的方向中作选择，后续 token 已条件化于这个方向，二者的概率分布可能不同。当不同来源采用不同的分步格式与平均步长时，`step count / token count` 会改变首 token 在平均分里的权重：分数提高可能来自更少的边界，而不是更好的解法。因此总长度匹配还不足够，Data owner 应将 step parser、边界比例、scorer checkpoint 与实际进入训练的分布共同保存。

一个受限修正分支在评分时去掉每步首 token，再对剩余 token 归一化；它减弱边界比例影响，却也丢掉选择下一推理方向的信号。另一分支保留首 token 信息，以边界比例及两类 token 分数作回归调整。后者需要额外拟合与分布稳定性检查；观察数据上的残差化不能单独证明已识别因果效应。两种调整都只是 selection proposal，仍须在相同训练预算、来源覆盖及 held-out 任务上比较，不能把低 likelihood 样本一律判为劣质，也不能把回归系数大小跨不同单位直接比较。

这些边界由四类 teacher、Qwen 4B/8B 与 7B 目标模型、LIMO-v2/AceReason 数学 reasoning SFT 的有限对照支持；来源多样性与 token 预算也可能影响收益，不构成通用最优筛选器。在模板和来源结构稳定、预算短或缺少可靠 step parser 时，原始 likelihood、随机/coverage 对照仍是合理基线；下一章拥有真正的 loss 与更新，本章不让筛选分数接管 objective。<!-- source-family:SF-2026-ARXIV-2604-06834 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-06776:start -->
Teacher轨迹还可先按student已表现出的输出风格改写，再交给选择器，而不只在原轨迹上排序：从student回答归纳language、detail与structure guide，让teacher在给定原题/答案时重写，再结合student反向“见答案猜instruction”的likelihood比和多轴quality proxy选候选。一条[受限数据适配分支](https://arxiv.org/html/2511.06776v1#S3)改变的是监督文本与筛选人口，显式style不证明内部推理或归纳偏置已对齐，reverse likelihood亦不是真实学习收益。保留最终答案不保证每步语义不变，多teacher均分不成为独立gold；同题zscore、零方差、权重与judge口径须明示，不能把不同总分合成唯一recipe。应同时保存原/改写trace、student与guide producer、teacher/gold权限、候选与选择结果，并在同训练token/预算下另验目标及保留能力。全部合成/改写、去污染、style/judge与likelihood求值、筛选训练和独立回归均付费；格式、语义或净质量预算失配时，保可信原teacher轨迹、随机/coverage与普通质量筛选，不由更像student的文字、较高proxy或关闭thinking批准真实过程对齐、零污染与端侧净省。<!-- source-family:SF-2025-ARXIV-2511-06776 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-06776:end -->

教师轨迹的效果还要与课程和曝光预算分开：先以关键词或最终答案筛出候选，并不保证中间步骤正确；把新教师、更多合成题、较长推理和不同课程同时换入，再以相同 epoch 比较，也不能将质量差唯一归于“有无思维链”。每题实际训练 token、重复次数、teacher/checkpoint、轨迹筛选和课程顺序须共同保存，最好分别比较短回答、可信轨迹与匹配预算的混合分支。<!-- source-family:SF-2025-ARXIV-2512-00042 -->

[有限 VLM 微调对照](https://arxiv.org/html/2512.00042v1#S2)中，人工仍发现终答正确而步骤错误的候选，较长混合轨迹也并非所有设置都优于较短分支。验证题又参与最佳 checkpoint 选择时，不将该成绩当完全独立终验；额外教师/人工筛选、多轮训练和更长输出都计费。过程标签或预算不合时，保经过核验的短监督、原数据 mixture 与独立目标回归，不由同 epoch、终答筛过或长文本本身批准轨迹忠实、SFT 等同 RL 和通用数据效率。

Reasoning 数据还有独立于 likelihood 的完整性问题：query 没变、最终 answer 正确，只能证明这两个字段符合检查，不能认证中间 trace 的来源与训练效应。不可信提供方若能改写 reasoning 字段，表面保持正确答案的监督仍可能把额外行为带入另一类任务；这种跨域作用在有限 Qwen/SFT 与构造任务上有实测，不是所有模型都能被隐蔽操纵的保证。Data owner 应分别保存 query、answer、trace 的来源和改写 lineage，并用未参与筛选的行为切片检查训练后效应；最终答案评分与 trace provenance 因而是两个 gate。

这会增加轨迹审核、检测器和小型训练 canary 的成本，也仍可能误拒或漏检。局部实验中，增加推理预算并不单调放大目标行为，清洁续训未在某些配置中消除它，Step-DPO 又以任务能力代价换得有限改善；因此不能把“再加一些好数据”当通用清除程序，也不把构造任务中的行为命中率当真实伤害率。可信且已验收的来源仍可保留普通正确性与质量过滤；发现异常时隔离可疑 trace、回退可靠数据，并分别重验任务能力和安全行为，而不是仅靠平均 perplexity 或另一个模型的 consistency verdict 放行。[必要机制与有限检测反侧](https://arxiv.org/html/2601.19061v1)支持这一字段与更新分责。<!-- source-family:SF-2026-ARXIV-2601-19061 -->

### Filter Threshold 必须绑定 Compute-to-Unique-Data Regime

在 compute 少、原始数据多时，高阈值过滤可以减少明显低质 token；当 compute 已能多次覆盖稀缺 corpus 时，继续追求更纯的小集合会同时提高重复率并丢失长尾。Filter owner 因而要把 retained unique tokens、expected passes、model/compute scale 与 domain coverage 绑定到同一 manifest，再用 held-out capability 验证，而不是复用固定 quality score。

扩大 retained set 保留多样性，却带回噪声、许可与训练成本；收紧 threshold 提高平均质量，却可能在 high-compute/data-scarce regime 过早耗尽新信息。数据充足、预算低或风险语料明确时，传统高阈值过滤仍合理。`arXiv:2605.19407v1` 的 §3–§7 只支持其 compute/data/filter scaling studies，§8 不证明某一 filter 或 threshold 跨模型、token budget 与领域保持最优。

<!-- source-family:SF-2026-ARXIV-2605-19407 -->

比较来源质量时，还要扣除“本来继续训练也会发生的变化”。在同一checkpoint上，用少量候选来源混合replay做micro-anneal，并另跑相同长度、相同评价目标的full-replay基线，两者之差才是该协议下的source utility，而不是将退火本身的收益记给新语料。[受限来源比较](https://arxiv.org/html/2507.22250v1#S2)进一步表明，数学来源的相对排序可能随anneal预算翻转；短pilot不是数据资产永久的质量标签，差值也只对该checkpoint、混合比例、日程和目标成立。

预算的消费者还会改变最优选择：为多模型反复复用的数据资产，只约束curation费用，与为一次适配在curation和anneal之间共用总预算，是两个优化问题；后者多付数据制备就会挤占实际训练。应共同保存来源/unique tokens、curation与replay谱系、checkpoint、混合比例、各预算长度的paired baseline与独立目标评价，再决定采用哪份来源。有限单seed曲线与按参数估算的token费用不能认证普遍scalinglaw或真实净墙钟；teacher造数、过滤、全部pilot/full-replay、模型训练与验证都计费。排序、成本或目标支持不稳时，保留原replay/静态来源与较小的受控试验，不从一个micro-anneal名次批准跨模型采购或长期数据替换。<!-- source-family:SF-2025-ARXIV-2507-22250 -->

语言之间复用质量过滤器，还要分清“共享评分函数”和“共享质量真值”。可先在多语言公共表示上用若干语言的质量对照训练 scorer，再在新语言中比较不同保留比例；迁移有效只说明该表示与所测来源有可复用信号，不能排除百科或指令格式等共同 artifact。[有限跨语言过滤对照](https://arxiv.org/html/2604.20549v1)在部分小保留集上有收益，但收紧比例后反复使用同一语料，也同时改变 unique tokens 与重复次数，不能单归因为更纯数据；小差额还可能接近采样变化。Anchor、负样本得分区间、语言来源、retention 与 passes 必须共同保存，表示、打分和完整训练继续付费。新语言支持、长尾覆盖或独立能力回归时，保留本语言过滤、随机/分层混合与较宽保留集，不从通用 embedding 推出语言无关的质量标尺。<!-- source-family:SF-2026-ARXIV-2604-20549 -->

### 内容无害不等于更新无害：过滤器还要预测 Training Effect

按主题、安全分类或表面质量过滤 benign SFT data，在样本风险与参数更新方向高度相关时便宜而合理；但微调会改变
模型内部的 compliance boundary，一条内容本身无害的样本仍可能沿着与拒答能力相关的表示方向推动参数。约束从
“这条文本说了什么”变成“这条文本在当前 checkpoint、训练 recipe 下会造成什么更新”后，filter artifact 需要同时
记录内容判定与有限的 training-effect evidence：用于抽取 compliance direction 的 checkpoint、被选中的
safety-critical layers、projection score、threshold 以及最终 admission decision。数据 pipeline 拥有这份证据与
decision lineage；trainer 只能消费已版本化的过滤结果，不能把训练后才出现的 safety regression 追溯成一个无身份的
“数据质量问题”。

这种机制用额外 forward/probe 成本、checkpoint coupling 和误拒绝 benign diversity，换取在训练前发现一类表面过滤器
看不到的 safety-degrading samples。Compliance direction 可能随模型、adapter、数据顺序和 safety policy 漂移，layer
selection 也可能把 correlation 误写成因果；因此它不能取代内容过滤、训练后 safety regression 或 held-out red-team。
Probe 未校准、目标 checkpoint 不同或误拒绝成本过高时，保留传统过滤并在小规模 canary 上验证更新仍是更稳健的旧路径。
`arXiv:2606.00160v1` 的 §IV 与 §V 只支持作者披露模型和任务中的 compliance-vector extraction、layer selection 与
过滤实验；§VI 不证明相同方向、阈值或层集合能跨模型族、训练配置和生产安全边界复用。

<!-- source-family:SF-2026-ARXIV-2606-00160 -->

预测训练效应也可使用梯度，而不是只在表示空间比较compliance方向：在初始checkpoint，取候选样本的loss梯度经optimizer映射后的方向，与安全probe可微分数的梯度作内积，再按safety与utility试训结果选择过滤阈值。[GradShield的受限分支](https://arxiv.org/html/2605.14194v1)实际用首token的拒答/顺从logit差作proxy，单probe和初态近似不能替代理想leave-one-out终局效应，也不等于trainer每步都投影安全冲突。初始模型必须仍有可信对齐；已失守reference会使筛选退化，backdoor与绕评价的cipher也不在其保证内。高污染、多轮过滤及起始词干预仍有有害输出，拒绝关键词ASR不认证真实安全，部分utility也会下降。梯度提取、首次试训、阈值搜索后的重训与独立安全检查均计费；probe、checkpoint或目标人口失配时，保留内容过滤、冻结小规模canary与独立red-team，不由低proxy分或找到阈值直接签收安全模型。<!-- source-family:SF-2026-ARXIV-2605-14194 -->

功能关联还可能被移出显式词面：掌握带标签训练数据写入权、目标tokenizer及兼容公开代理的数据提供方，可以让训练carrier保留预定关联的功能影响，同时减少显式词或embedding近邻线索；后续分类模型从这些数据学习后，仍可能对相应语义条件偏向目标label。[受限隐写式后门研究](https://arxiv.org/html/2511.14301v1)因此挑战的是“低词面/近邻相似足以证明没有功能污染”，不是给每条样本独立的因果保证。诊断代理的梯度权限不等于获得victim权重，数据/标签写入权限也不能被简化为任意网页读者均可攻入；应保留训练来源与label权限、tokenizer/代理身份、carrier到实际checkpoint的消费记录，并分别验clean与条件触发行为。

自动检测的负结果仍须绑定防守者权限：联合多个detector、按已知poison标签删除被标恶意样本却保留被标clean样本，再重训测DEASR，是特定oracle过滤对照，不是现实可执行的无误报入库方案；部分检测还需训练后checkpoint，不能统一叫作入库前黑盒审查。同tokenizer但不同权重仍有低迁移，当前较大模型的有限补充也未隔离tokenizer、架构和embedding因素，不能推出任意权重必迁移、完美隐身或人类不可发现。三seed中位不等独立CI，有限分类/decoder失败不认证开放生成风险；原方法在低预算或部分指标上的反退继续保留。代理/诊断模型训练、候选求值、每水平victim重训、clean校准与全部检测和独立行为回归均计费；权限、功能验证或效用不匹配时，保来源/标签审查、隔离可疑data、可信原checkpoint与有界canary，不让低相似或未触发直接批准安全。<!-- source-family:SF-2025-ARXIV-2511-14301 -->

派生监督还可能把原本没有标签写权限的来源，转换成影响训练标签的输入方。若训练流水线接纳外部图像，再由可信部署的 captioner 自动生成文字，图像提供方即使不能直接改 caption，也可能通过改变图像影响这份派生监督；模型生成的标签不能因经过内部服务就继承真实标注的权威。[受限误标研究](https://arxiv.org/html/2506.21874v1)分别评价 captioner 误标与这些样本进入训练后的生成行为，后者使用筛出的成功误标样本，不能把条件下游结果当成所有外部图像的自然污染概率。Data owner 应保留原图与来源、captioner/prompt revision、派生 caption、过滤与接纳记录及实际训练暴露，并将标签关系检查、下游行为变化和干净任务质量分别验收。高 alignment、流畅 caption、多个标注模型或一次高过滤率都只是受威胁条件约束的信号，不认证标签真值或完整防御；改变过滤器也可能误删新数据与长尾。采集、caption 生成、独立核验、过滤、试训与行为回归均付费；来源或派生标签不能核实时，应隔离相应样本、回到可信人工/独立标注与冻结的小规模训练验收，而不是让自动变换同时产生并批准自己的监督。<!-- source-family:SF-2025-ARXIV-2506-21874 -->

训练效应还可能被一个看似改善的统计量遮住：扩充干净语料会降低污染比例，却不必减少模型实际接触的恶意样本。一个受限预训练对照在600M～13B模型中固定恶意文档数量、随规模增加干净数据，仍观察到触发式乱码行为；改变干净预算的独立干预只覆盖600M/2B，不能推广为任意规模规律。[官方说明](https://www.anthropic.com/research/small-samples-poison)因此修正的是“低比例足以证明安全”的判断，不是给所有攻击一个固定样本门槛。Data owner应分别保存文档数、恶意token暴露、干净预算与来源lineage，再与下一章的batch、样本顺序和learning-rate配方共同冻结，比较带触发与无触发的行为，而不是由比例替代更新验收。

[精确v1的消融与限制](https://arxiv.org/html/2510.07192v1)也表明，batch密度、顺序和learning rate的作用依赖训练阶段与攻击目标，文档数和token数不能互换；清洁续训及模拟对齐能削弱某些后门，却没有证明真实生产安全后训练必能清除它们。过滤、可信来源、隔离可疑数据与小规模canary仍是合理路径，新要求是同时保留暴露和配方身份，并承担配对行为检查的成本；这些检查不是完备防御，也不把乱码实验当所有有害行为的保证。<!-- source-family:SF-2025-ANTHROPIC-20251009-SMALL-SAMPLES-POISON -->

当不良行为是在一次 preference training 后才发现，事后数据诊断还需要共同的表示坐标。可以把同一 prompt 的训练前、训练后 response 都 teacher-force 到同一个 initial checkpoint，取 response-token 的 activation 均值差作为行为方向；训练 pair 的 chosen/rejected 也在这个 checkpoint 上取差，再按两种差的 cosine 提出数据 ranking。这样比较的是 response 在共同模型中的表示，而不是直接相减两套 checkpoint 的 hidden state；prompt/pair、层选择、initial checkpoint 与 scorer 必须一同绑定。ranking 只提出值得干预的数据集合，不证明每个样本造成了该行为。<!-- source-family:SF-2026-ARXIV-2602-11079 -->

验证责任随后从 probe 转回训练：从相同起点，以相同干预数量比较过滤、交换 chosen/rejected、随机及其他 selector 的重训结果，再检查行为与 utility。[有限 OLMo2 对照](https://arxiv.org/html/2602.11079v1)中，小规模过滤并非最优，较大交换虽减少目标行为却有任务质量与拒答反侧；人工选出的行为/layer、judge 与 prompt bootstrap 也不能变成跨训练 seed 的因果保证。checkpoint 抽取、ranking、重训和审计都需成本，不能把 ranking 的估算省时当作全 pipeline 加速。诊断漂移、干预损害 utility 或无法同预算验证时，保留内容过滤、原 preference data 与小规模 canary，不把相似方向当作已经修复安全的证书。

### 代码可运行不等于它适合训练代码模型

把编译通过、单元测试通过当作代码语料准入门槛是合理的：它能排除大量语法错误和直接改变程序行为的样本。但代码模型学习的是可见 token 与执行路径模式，不是只学习程序最终输出；两份在测试下功能相同的代码，仍可能对生成策略施加不同的监督。若不可信提供方有修改训练语料的能力，数据 owner 必须把“程序可运行”与“用这批代码微调后模型是否更会编写正确代码”分开验收，保存来源/改写 lineage，并在冻结训练 recipe 的小型 canary 上测生成正确率、失败类型及 clean baseline。这样增加审计与试训成本，却不能由静态检查或一次测试集通过代替；来源可信、语料本就经训练效用验证时，原有编译与测试门槛仍是高效第一层。<!-- source-family:SF-2026-ARXIV-2604-22291 -->

一个受限 Java 代码微调实验显示，所改代码在作者的编译与功能测试中可通过，同一片段放在不同执行位置却产生不同训练效果；这支持“功能保持≠监督保持”的边界，不证明所测污染对所有语言、预训练阶段、清洗方式或代码模型都有效。其公开威胁模型把未授权训练者与语料发布者分开；本书从训练平台消费不可信语料的角度提取防护性 admission 条件，不把主动污染当作数据权利管理的通用方案，也不保证 canary 能发现所有操纵。

### 从删除坏监督到尝试纠正监督

过滤发现坏监督后，删除是最简单的干预：它减少错误样本的梯度，也移除了该输入上的监督机会。纠正标签或回答则保留输入支持、为相同问题提供正面目标，因此“哪些样本导致风险”与“删掉哪些样本最能修复风险”不是同一个问题。若要比较两者，应固定可疑 rows 与训练预算，保留 raw、delete、corrective rewrite、等长度 paraphrase 和 clean-data 对照，区分语义修正、额外文本变化及样本量效应；可解析的格式和表面无害不是行为 canary。

纠正还会引入生成器偏差、错误修复和任务能力损失，必须保存原 row、修复版本与 generator lineage，再用独立行为切片验收。[受限 emergent-misalignment 微调对照](https://arxiv.org/html/2609.37624v1)只支持“纠正与删除可能不同”的设计分支；它的部分结果不确定，纠正相对 clean 的额外收益也未跨配置稳定成立。不能据此把自动改写设为普遍安全策略。来源可验证、修复可检查时才尝试纠正；风险不明、监督难以恢复时，隔离/删除及可靠 clean-data 回退仍合理。
<!-- source-family:SF-2026-ARXIV-2609-37624 -->

多源 audiovisual captions 的纠正还有一条更细的字段边界：先保留各来源互补覆盖，另存 speaker-aware ASR 与 timestamp anchors，再把合并 caption 拆成 attributes，分别标出 Error 与 Missing，只修受影响字段、保留已核内容。它不同于一个全局 alignment 分数，也不同于每次重新生成整条 caption；format 检查与事实检查仍分开，同一模型同时合并和审校则必须显式保留 judge 循环的风险。[受限数据对照](https://arxiv.org/html/2602.13013v1)显示增加覆盖会伴随 hallucination 上升，局部修复降低漏述不等于所有阶段的 hallucination 单调下降；长 context/stage 变化也不能归因于 attribute editing 一项。原始 caption、ASR/time、字段 verdict 与 rewrite lineage 都需保留，并用独立审计与下游切片验收；锚点冲突、共源错误或修复费用不合算时，回退可信单来源、人工核验或隔离样本，不把“verified”当整池真值。<!-- source-family:SF-2026-ARXIV-2602-13013 -->

对长预训练语料做局部修订，还可让refiner输出edit而非重吐全文：先将teacher的改写与原文对齐，用上下文消歧得到行级操作监督；部署refiner只提局部操作，执行器将窗口坐标映回原文、排除冲突后才生成新版本。[UltraX的受限分支](https://arxiv.org/html/2607.08646v1#S3)因此把内容提议与确定性编辑分开，节省的是候选输出载荷，不消去teacher、对齐和executor训练。可执行、坐标合法只证明操作能应用，不能证明新插入内容为真或训练后更好；原文、窗口/对齐规则、edit与执行后版本必须保lineage，并另验数据分布和下游能力。head-tail编辑/硬过滤会改变人口，有限语料与小模型结果不授更大规模净收益。对齐/冲突不明或质量退步时，保原文、受审字段修复/隔离与小规模canary，不由更少生成token或合法patch批准整池自动改写。<!-- source-family:SF-2026-ARXIV-2607-08646 -->

跨片段监督还可在切片前建立共享entity清单，再让视觉段、带speaker与timestamp的音频描述沿用同一身份，先从整份script提跨段clue与位置，再据局部支持生成QA。[受限音视频数据分支](https://arxiv.org/html/2606.14702v1#S2)因此把全局referent约束与问题生产分开，而不让每个clip独立命名后直接拼接。共享名字不证明真实身份相同，cluechain仍是同源模型的proposal；文字script也可能丢掉细粒度sound或制造错误跨模态关系。应保rawvideo/audio、segment边界、entity/speaker绑定、clue与QA的来源及生成/审核版本，分别验referential一致、事实/可答性和真实跨模态必要性。自动训练池与经人工筛选测试池不能互相签字，同video多问也不增加独立source数；全部全片读取、标注/检索、clue/QA生成与过滤、训练回归都付费。身份或声学支持不稳、scale带来任务反退时，保原模态证据、可信单段/人工标注与较窄混合，不由较长clue跨度、人工test通过或更大样本数批准全池真值、无损通用能力与因果推理。
<!-- source-family:SF-2026-ARXIV-2606-14702 -->

持续错误不应一律转成“再收集更多难例”。可以先把诊断分为不同干预入口：跨邻近 checkpoint 或轻扰动仍不稳定的样本，以及表征空间中稀疏的小邻域，作为检索新增数据的种子；原标签缺少外部支持的样本，则先进入监督修正，而不是继续复制同一错误目标。一条[受限文档数据分支](https://arxiv.org/html/2606.03264v1#S3)据此分开扩分布与修标签。输出差异和特征密度都只是 proposal：扰动可能改变可辨内容，低密度不等于重要长尾，单个专家支持或多模型共识也不能给原标签或替换标签签发真值。

当表格或公式的候选是 HTML、LaTeX 时，还可先渲染成图，再让 judge 比较原图与渲染结果、将具体差异交回修订；有限轮次仍未通过就转人工，并保留最后候选作预标注。这改变了监督检查的接口，不使渲染相似或“未发现差异”成为语义正确证书，同一模型生成和审校仍可能共同漏错。应保存原图/标签、检索与专家来源、每轮候选、renderer、差异和最终准入，分别验新增覆盖、标签质量及下游行为。多 checkpoint/扰动探测、特征检索、专家与 render-refine、人工和后续训练全计费；顺序增加 CPT、SFT、RL 的局部收益不能单独归因于诊断器。资格或净质量不稳时，保留可信原监督、隔离/人工复核与代表性数据回退，不由更高平均解析分数批准全池自动修正。<!-- source-family:SF-2026-ARXIV-2606-03264 -->

工具数据闭环还可将模型当前 greedy 输出与旧标签交叉诊断：让 judge 分别判断两者，保留可信监督、用被认可的 policy 输出重标，或从仍失败的 seed 附近扩充样本；双方都无支持时丢弃，而不把所有失配都视为模型没学会。[受限反馈分支](https://arxiv.org/html/2511.09148v1#S3)另用高 perplexity 提议值得重训的正确样本，但 greedy命中不证明掌握，PPL高也不必位于真正决策边界。Judge兼生成器会把共同误判变成下一轮标签与query，必须保存四类判定、旧/新标签和扩样谱系，并独立检查工具语义与测试重合。等量重复/替换对照支持局部反馈价值，不隔离全部迭代预算；judge、合成、每轮训练/optimizer重置和全部评测都计费，质量或支持失配时保原可信标签、人工核验与较窄失败采样，不由更大数据或闭环名称批准通用工具安全。
<!-- source-family:SF-2025-ARXIV-2511-09148 -->

可执行reward的数据修正还要包括“哪些输出应算正确”与“由哪版验证集选择checkpoint”，不只是换一份gold答案。一个query任务可允许任意满足条件的子集、限定结果数量或要求固定排序，若仍用统一set-equality会把合法答案误罚；question、外部条件、schema、gold和grader规则应共同版本化。训练reward上涨也可能与独立已修正heldout表现反向，修training而不核validation仍会选错更新阶段。[受限RLVR数据对照](https://arxiv.org/html/2603.20004v1)同时改变样本人口/题意和训练时长，不证明清洗单一因果或humanparity；模型reviewer、expert blind复核与冲突投票亦不自动全truth。重审、数据库执行、训练和checkpoint回归均计费；语义规则不明、原任务支持被改掉或验证偏置未解时，保raw/corrected lineage、独立审校与原可靠训练/验证manifest，不以verified标签签发部署能力。<!-- source-family:SF-2026-ARXIV-2603-20004 -->

参考程序也可以只留在标注端。[这类算法题数据](https://arxiv.org/html/2507.07498v1#S3)用参考程序执行给定输入，生成或核对参考输出；学生只收到自然语言题面和具体输入，预测的最终输出与参考值按约定匹配，不要求学生读取、生成或调用参考程序。题面必须在没有源码时仍能确定所求，输出格式与匹配规则也须明确。易猜、超时和长度过滤会改变留下的题目分布，执行和模型筛选也要计入制数成本；保留题面、输入、参考程序、输出及判分规则的对应关系。能执行的标签只支持已核样例的判分，不证明学生掌握了程序语义；评估迁移时须把选点集与最终测试集分开。

<!-- source-family:SF-2025-ARXIV-2507-07498 -->

同一合成程序也可以供给不同训练消费者，而不只成为一份待模仿答案：先从SQL、schema与声明的变换生成可执行候选，再为它生产问题和解释；一条[受限数据分支](https://arxiv.org/html/2511.10192v1)将原问题–SQL用于生成模型SFT，另将去除部分词面内容的问题与SQL配对，训练问题侧到程序侧的检索表示。两份载荷不能继承同一张“已验证”标签：执行成功只证明该数据库上的可运行与资源条件，同结果不证明所有数据库等价，多问题候选互相相似也不证明忠于SQL，看到gold后生成的解释更不是独立推导证据。Masked key应保留回指原问题/SQL/schema与DB revision的映射，训练时读到程序不意味着部署必须取得未知gold程序；遮掉名称可减词面干扰，也可抹去关键条件或制造假负。应分别验SFT的真实题意/执行结果与retriever在未见数据库上的示例效用，保原数据/衍生谱系及全部失败候选，不把结构多样、等样本数或单一高EX当共同语义保证。生成/多style/解释、执行与隔离、两种训练/索引、在线检索与回答及独立回归全部计费；对齐、数据库权限或真实质量失配时，保可信原SQL–问题、较窄增广、普通语义/结构检索与独立执行审校，不由无预生成SQL调用、更多衍生数据或可运行签发正确监督和部署安全。

<!-- source-family:SF-2025-ARXIV-2511-10192 -->

## Synthetic data：从“先生成再打分”到 Specification Compilation

最直接的 synthetic-data pipeline 是让模型生成任务、回答或 Agent trajectory，再由另一个 model judge
过滤。它便宜、覆盖开放语义，在 verifier 难以形式化的任务中仍然合理；但 generator 和 judge 可能共享
事实错误、风格偏好与同源 blind spot，语言上自洽不等于环境中可执行。

下面的分支反复检查三份不同的合同：生成条件规定想造什么，标签与执行证据规定凭什么接纳，覆盖与训练效用规定接纳后是否值得学。正确标签不能补回从未生成的真实长尾，更多题目也不能替代同题策略覆盖；随学生刷新、扩种子或更换生成器只是改变供给的不同控制轴。先把这些职责分开，才能理解为什么编译式生成、弱标签、程序监督和真实轨迹会共存，而不是把它们读成逐项升级的统一流水线。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20876:start -->
当训练目标包含可执行任务时，synthetic pipeline 可以把 agent skill 作为生成原语，同时编码任务、适用前置状态
与执行步骤，再共同派生 instruction、sandbox 和 teacher trajectory。这比只生成最终答案更容易保持状态一致，
却会把 skill ontology、环境模拟器和 teacher 的共享盲点复制到整批数据。自动产生不等于真实 effect 已验证；
precondition、tool schema、environment revision 与 outcome receipt 必须成为 row lineage。开放环境、未编码安全条件
或 teacher 轨迹不可复算时，应回退真实执行日志、人工 spec 与独立 verifier。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20876:end -->

当 task schema、sandbox state 和 tool effects 可形式化时，可以使用更强的编译式路线：

```text
versioned executable state
-> sample satisfiable constraints
-> fuzzify into natural or ambiguous request
-> generate interaction trajectory
-> verify final state against original constraints
-> retain as SFT data or map verdict to RL reward
```

它把 ground truth 放在语言生成之前：task 与 verifier 从同一 executable specification 派生，因而能降低
不可解任务和 judge ambiguity。Verifier 应检查 outcome，而不是强制唯一 action sequence，否则合法替代路径会
被误判。Constraint identity、fuzzifier、simulator/disclosure policy、environment revision、trajectory 与 verifier
version 都要进入 row lineage；只保留最终对话会丢失样本为什么“正确”的证据。

这条路线也产生新的上限：generator 和 verifier 共享同一 ontology，可能同时漏掉 safety、privacy、未编码的
用户意图或不可逆副作用。`deterministic` 只表示相对于已编码 constraints 可重复，不表示 specification 完备或
现实世界绝对正确。高风险和开放语义任务仍需 independent oracle、human audit、held-out verifier 与真实用户分布
校准；同一 verifier 若同时筛选 SFT data、提供 RL reward 和评估模型，尤其需要防止 measurement channel 被优化。

例如一个沙箱任务要求从库存3件中预订1件。只检查终态库存为2，会接受直接覆盖库存却没有产生预订记录的轨迹；只检查出现了预订记录，又可能漏掉重复扣减。正确的数据合同要先声明库存与预订记录之间的约束，再保存初态、工具效果和检查版本。这解释了编译式路线为什么减少标签歧义，却不能由“程序返回 pass”推出业务 specification 已经完整。

合成数据的生成意图也不能直接当完整标签：按“某类对象”造出的图可能还含其他类别。一条[受限弱监督分支](https://arxiv.org/html/2512.15310v1)先以冻结图文模型筛出高分种子，再训练多标签classifier，为其余合成图补充共现弱标签，最后交给既有分割训练。筛选与传播由不同消费者承担，却可能共享预训练偏差；高分不是像素真值，无真实训练图也不等无预训练监督。应共同保存生成prompt、拒绝人口、CLIP/分类器版本及标签支持；原阈值、空集和多标签归一未闭，不补完整recipe。局部组合收益不能拆成每个组件独立净因果，真实validation也不应冒独立test。全部prompt候选、图生成/拒绝、图文筛选、标签传播及分割训练和独立质量回归均付费；漏类、错误传播或预算不合时，保可信原标签、人工核验和较保守合成比例，不由高分筛选批准完整标签与免费扩数据。 <!-- source-family:SF-2025-ARXIV-2512-15310 -->

监督生产也可以不生成新文本，而是先筛出适合标注的原片段，再由 teacher 提取 span 与类型；这时原文位置、类型表面形式和类别等价关系应分别保存。精确 substring 与从左到右对齐能拒绝部分错位，却不证明实体或标签真实；按 embedding 相似合并、翻译标签同样只是派生提案，不能让两个同义表面串在 loss 中自动成为互斥负类，也不能由相似度直接认定等价。[FiNERweb 的受限对照](https://arxiv.org/html/2512.13884v1#S3.SS3)显示，仅改变标签语言就会改变同一 evaluator 的结果，但没有隔离出唯一训练因果或验证全部多正类修正方案。模型 judge 也不是完整 gold，联合多语训练仍可使某种脚本退步；应绑定原 span/type、teacher、合并/翻译映射、实际 loss 与评价标签版本，分别验对齐、语义和目标语言效用。筛选模型、teacher/翻译、合并与学生训练及人工或可信标签回归都计费；等价映射、语言支持或效用失配时，保原标签、较窄语言集合与独立核验，不由更多语言或更少训练样本批准同质量净省和监督真值。

当真实标注只够训练一个小分类器时，还可先解释它怎样区分类别，再把解释变成合成条件，而不只让LLM自由扩样。一个[受限情感文本分支](https://arxiv.org/html/2511.16132v1)用seed classifier的SHAP贡献与类别相对TF-IDF筛出正、负关键词，连同真实exemplars约束生成，再让下游分类器消费新增文本。解释来自有限seed与该分类器，不是词义、情感或真实人口的oracle；应共同保存seed/标签、classifier、解释与筛词规则、exemplars、generator/prompt及实际保留集，避免把模型偏好的线索当成真实覆盖。

同exemplar条件下的局部比较支持这条生成接口，但100/500/1000 seed呈现不同饱和与退步，不能推成通用最少样本阈值；去exemplar也会退，关键词并不足以替代真实上下文。分类效用接近真实数据仍可伴词汇多样、时间复杂性与个人声音失真，预测高分不授完整真实性、隐私或公平资格。Holdout与cross-validation的选模关系未完整披露，不私补独立测试协议；classifier表中的较低方差也不等最高均值。标注/seed训练、SHAP与筛词、全部生成/筛验、重训和真实人口回归都计费，generator具体revision、hardware/precision与总token费用未齐不授净降本。解释不稳、支持不足或目标统计退步时，保真实样本、普通exemplar生成与较窄mixture，不由“可解释”替数据资格签字。
<!-- source-family:SF-2025-ARXIV-2511-16132 -->

用模型先验直接合成样本时，还可把“应支持哪个类别”与“应匹配哪份特征统计”交给不同producer，而不让同一个teacher同时定义两者：分类logit目标使用一份模型，BN均值/方差regularizer使用另一个或有限模型集合；可在每张合成图开始时固定组合，或在迭代中重抽，二者会定义不同的优化人口。[受限多先验蒸馏分支](https://arxiv.org/html/2511.09905v1#S3)支持比较这两份监督职责，不使BN统计成为自然语义真值，也不由异构teacher认证任意下游架构迁移。每个prior的模型/训练人口、样本初始化、组合时钟与loss权重须绑定，恢复阶段和后续softlabel/学生训练另验；较低embedding相似度只说明该读出下的多样代理。全部teacher制备/驻留、图像反演、统计/分类前反向、重标与下游训练均计费，更多prior会增加显存，低IPC与不同recipe仍可能反退。统计、支持或净质量不合时，保单teacher反演、原可信数据与明确后恢复协议，不由多先验或架构分歧签发独立真值、隐私保护和普遍降本。

<!-- source-family:SF-2025-ARXIV-2511-09905 -->

要压缩训练样本时，可同时给合成组一个分散目标，并让它保持与真实特征的联系；这两项要分开测，且聚合统计不能冒充逐例保证。例如将所有单位向量两两余弦求和，等于这些向量之和的平方范数（若去对角只差常量）；组内重复的两组相反方向就可达最低值，却只覆盖两个点。对真样欧距求和也可偏向中心，而非学到所有模式。[DiRe 的有限数据恢复实验](https://arxiv.org/html/2512.13083v1)仍读真样特征和教师标签，合成间相似度变高时部分覆盖代理和学生质量也能改善。应分验真实区域覆盖、不同特征读者与独立学生回归；真实编码、合成迭代和蒸馏全计费。代理或成本失配时保真实子集、简单抽样和已验合成，不由均值、少样本或单算子提速批准多样性与净省。<!-- source-family:SF-2025-ARXIV-2512-13083 -->

样本生产也可以直接消费已有模型的白盒先验，而不先生成一份完整输入再过滤：从噪声反演图像时，用前次forward末层CLS对patch的平均attention提出保留集合，在加入位置编码后永久删去低分tokens，让后续反演及下游校准/蒸馏只消费保留成员。[Sparse Model Inversion的受限分支](https://arxiv.org/html/2510.27186v1#S4)因此改变的是生产计算与数据人口，不是只把背景像素冻结，也不证明被删内容真的无关；attention、合成分布和稀疏训练输入都可能漏掉真实长尾。应保存teacher/目标标签、删除时点/比例、原坐标与最终patch成员，独立验真实数据上的量化和transfer；理论中的真实相关比例/噪声条件不能由代理排名继承，部分模型/任务仍反退。白盒前后向、排序/mask、全部反演、下游适配和真实holdout回归均付费，反演每秒iterations不代整条部署净速，data-free也不抹模型先验或授隐私。支持、消费者输入或总质量费用不合时，保dense反演、可信代表性/真实数据及较窄稀疏预算，不由前景名称或更少patch批准真实覆盖、收敛与无损压缩。
<!-- source-family:SF-2025-ARXIV-2510-27186 -->

没有教师原始训练图像时，还可从允许使用的外部图库筛选，而不一定反演出新图。教师训练中留下的批归一化统计可以给候选输入一个特征距离，选出较近的池；学生初期可偏重其中更典型的成员，后期再把已入选但较不典型的成员逐步恢复到普通权重。[DFSS 的有限分割对照](https://arxiv.org/html/2512.13175v1#S3)中，静态加权反而低于不加权，恢复权重后的增益又很有限。改这条课程只改变已选人口的消费，不会补齐被筛掉的类别；统计近也不能确认标签、代表性及隐私。应共同记录外部图库资格、教师统计和固定成员，再分验实际训练权重、真实留出及全库前向费用。域覆盖、方差或净成本不合时，保可信池、原均匀权重与持出回归，不由没用原图声称没有数据或已证明隐私。<!-- source-family:SF-2025-ARXIV-2512-13175 -->

已有有标签的原子片段时，还可按模板把它们拼成长序列监督，而不让生成模型凭空产生每个观测。词级pose与文本的组合能扩展sentence-pair数量，但边界平滑和标签对齐不自动恢复完整序列的语法、非手工信号或真实连续行为；[POSESTITCH的有限对照](https://arxiv.org/html/2511.00270v1)以英语词序代理另一模态的结构，正说明“组合可生成”与“目标人口真实有效”不同。受限词表的合成留出高分也不能替真实句验证，可逐渐提高真实paired data比例以校正分布，却不能由一种annealing配方保证不遗忘或普遍最优。片段采集/许可、姿态提取/平滑、模板与词覆盖、全部合成训练和真实人口回归都计费；语法、连续性或迁移失配时，保留真实完整序列、较窄模板和独立人工审核，不由去图像或少量pose坐标自签隐私与部署资格。<!-- source-family:SF-2025-ARXIV-2511-00270 -->

合成覆盖还应把“谈什么”和“怎样表达”分开：只替换主题、实体或数值，可能仍让某类标签总伴随同一种写作风格；可在生成时独立采样style与topic，再在相同意图序列和规模下分别消融。[受限意图分类对照](https://arxiv.org/html/2606.20400v1#S5)中，style-only在若干配置比topic-only更有效，但不是所有模型、指标或领域的普遍排序。事后styling又是一次内容变换，保原intent只是待验假设，不能继承改写前的标签资格；其styler还用既有人类对话训练，不可称全流程没有真人数据。风格定义/修订、生成与过滤、styler训练和独立下游切片都计费，局部多样性分数也不认证语义、隐私或公平。标签保持、覆盖或任务质量不稳时，保原始样本/真实标注，减少改写或回到较窄配方，不用更像人或更多topic自签训练效用。<!-- source-family:SF-2026-ARXIV-2606-20400 -->

评价合成图像时，与原数据的特征距离和它能教给分类器什么也须分开：固定合成库存和每个epoch的样本总数，再分别调整真实、合成图片的风格扰动，可改变下游看到的干扰而不扩张库存。[有限风格化对照](https://arxiv.org/html/2512.15675v1)里，有配置的FID更差却改善corruption表现，这反驳用单一FID排序代替下游验收，不等FID无用或任意失真都好。内容标签、clean准确率、组合增强反退及实际训练费用要一起看；三次运行选最好不是平均表现，另需计造图、风格化、调参及更长epoch。预算或持出效用不合时保原训练样本和可信窄增强，不能从视觉距离单独批准数据进入训练。
<!-- source-family:SF-2025-ARXIV-2512-15675 -->

生成监督已有原始依据时，还应把“忠于给定source”与“适合拿来训练”拆成两道资格：先把生成物绑定不可静默替换的原chunk，再分别用读source的faithfulness gate与不读source的quality gate提出保留或拒绝。[受限双gate分支](https://arxiv.org/html/2606.11127v1)按失败类型再生或critique后重写，但拒绝人口不同不证明两门独立充分，回收更多样本也不保证下游更好；改写后仅重过quality门尤其不能继承旧faithfulness资格，需另验事实与来源关系。原chunk、generator/judge、原样本、失败理由、修订与实际训练人口共同保存；同系列judge的相似结果不是跨家族真值，较强gate或顺次筛选亦有质量反退。生成、证据存储、全部重试/改写/复评和训练均计费；source缺失、改写资格或独立效用不稳时，保留原样本/隔离记录、可信人工核验与较窄原始数据，不由留存率或judge规模批准监督正确。<!-- source-family:SF-2026-ARXIV-2606-11127 -->

当程序同时生成视频和监督时，标签资格还须落到学习者实际看到的帧，而非只在模拟器细时钟上正确：保留执行trace，再按输入采样帧重算答案与时间区间，无法重算或与原执行值不一致就拒收；规则变化后重新执行也须重新产生对应标签。[受限执行视频分支](https://arxiv.org/html/2610.32433v1)再以reverse/permutation筛去双侧都不变的criterion，但undetermined仍可保留，不能称所有题都已证明时间依赖。出题者可读criterion与正确option而不读eventtime，解题者不读取这些特权信息；自由题干通过程序格式/选项门不等自然语言语义已完备判真，固定grammar匹配与放宽区间的证据分也不是内部推理因果。随learner通过率调课程、从受限menu选择规则，只改变未来生成；旧bank须绑定原帧manifest、规则/graph与评分context，回放不能被当前规则悄悄重标。有限4B消融支持这组接口，newseed同族holdout不授开放世界覆盖，后轮准确率与个别真实任务仍有反退。手工环境/criterion、全部渲染与失败过滤、两角色全部候选/rollout、回放、适配和真实任务评价都计费，异步CPU或本轮不用外部视频不抹原预训与总成本。可见性、题意或迁移失配时，保留原规则、可信真实标注与静态配方，不由执行精确批准任意真实视频监督或模型已学会物理世界。
<!-- source-family:SF-2026-ARXIV-2610-32433 -->

面向会修改环境的多轮 Agent，样本难度还应区分写决策有多少与每次写前需要比较多少读证据：增加后续写操作训练长程执行，却不必然训练一次提交前的广泛查找。一条[受限合成分支](https://arxiv.org/html/2606.02908v1)从合法初态与 gold write 出发，保持写目标不变、改变候选读调用及其证据池，让自然偏好而非 backend ID 指向目标参数；再单独改变用户披露、纠正与施压的方式。这使任务支持、读证据负担与对话实现成为可分别记录的生成条件，而不是只按轨迹长度或工具调用总数定义覆盖。<!-- source-family:SF-2026-ARXIV-2606-02908 -->

这条路径仍用模型审核请求是否要求读齐并恢复目标参数，再按 sandbox 终态与工具错误过滤示教；终态正确不证明全过程合规，脚本维持原目标也不覆盖真实用户改变意图。两个服务域的等轨迹数消融支持补充读密集样本，却不等 token 或完整训练预算，且尚未充分研究两轴组合与最佳 mixture。生成、全部失败模拟、用户与审核模型、执行筛选、SFT 和独立行为回归均计费；请求歧义、政策或目标支持不足时，保留可信真实示教、人工/独立语义核验与原配方，不把 clean success 或较少线上输出 token 当作完整监督真值与净省费证明。<!-- source-family:SF-2026-ARXIV-2606-02908 -->

若任务生产本身允许修改环境初态，题目、可观察 state 与 verifier bindings 就必须成为同一版本的 candidate，而不能只让任务文字变难。改变成功 criteria 时同步改检查；只改变环境时保留 criteria、重绑对象和可观察引用，再用阳性与定向阴性测试查哪些判据仍有效。最后只有 teacher 在该 candidate 的原生环境与 verifier 下实际通过的轨迹才可进入监督，teacher 的诊断、skill提示与判分特权不随训练导出。这个接口比schema合法或终局分数多核一层任务支持，却不证明测试完备或自然语言题意无歧义。<!-- source-family:SF-2026-ARXIV-2610-41479 -->

[EvoMCP 的有限闭环](https://arxiv.org/html/2610.41479v1)还区分 model、task、verifier、environment 与 harness 失败，避免把构造器错误直接当学生技能缺口；被恢复的 skill 先在 source task 原 verifier 通过才激活。这不把 confidence 阈值变真值，也不把每轮复用同一 benchmark feedback 变未见任务泛化。任务生成、复制/reset、全部正负测试、teacher失败/恢复、SFT和独立回归均计费；标准不明确、引用失配或监督迁移反退时，保留原已验任务与可信示教，而非继续演化到可读但不可验证的任务。

合成跨工具任务时，还应让一种来源的输出真正成为另一种来源的必要输入，而不只把两个单源数据集混在一起。可以从已验证SQL或搜索seed抽bridge entity，围绕它构造缺失的另一端，再检查桥接值未泄露在问题/最终结果中、删去关键predicate确实改变结果，以及干扰证据不能单独回答。[HybridResearcher的有限分支](https://arxiv.org/html/2610.24899v1#S3)将这种load-bearing设计用于训练数据，但membership、mask judge和合成唯一解仍不穷尽所有shortcut，也不认证真实web依赖。最终答对、同judge多数与单源能力局部保持不能分别替代路径必要性、真值和任意遗忘回归。Seed、合成文档/数据库、执行与质量过滤、teacher轨迹及全部SFT/RL均计费；桥接不足或迁移回退时保留真实跨源轨迹、独立执行验证与原single-source能力回归，不由更多混合条目签发组合推理已学会。<!-- source-family:SF-2026-ARXIV-2610-24899 -->

合成数据即使沿用正确的标签规则，也不只剩“生成得像不像”的问题。[一个二分类边界](https://arxiv.org/pdf/2610.28036v1)把真实 P 相对合成 Q 的覆盖单独列出：密度比受控时才可转移相应的样本收敛速率；若 P 有 Q 从不访问的质量，足够灵活的模型可以在 Q 近最优、却在这部分近最差，增加同源合成量也不能区分这两种行为。反例是存在性而非普通训练必失败，有限 domain 分类高分更不证明 population 互奇异；小 Wasserstein 距离单独也不给任意 hypothesis 保证。要用“附近样本”补支持，还须同时约束模型与真实标签规则的变化速度及 margin，不能只靠视觉相似或合成 test 通过。保留独立真实人口验证、真实样本/较窄适用域与已验证 mixture，并支付生成、caption/标注、模型选择和全部训练回归费用；普通模型在有限实验中仍常有正向迁移，不由最坏例取消合成，也不由典型相关批准真实覆盖或安全保证。<!-- source-family:SF-2026-ARXIV-2610-28036 -->

正确标签之外，合成数据还要说明准备保留哪一种条件统计，而不只要求在原数据上预测得好。表格样本含背景变量、处理标签与结果时，一条替代生产路径先只生成背景变量，再由分别拟合的处理概率模型和条件结果模型产生后续字段；这样生成器拥有背景人口，两个条件模型拥有标签规则，三者共同定义可复查的合成分布。[受限LLM合成对照](https://arxiv.org/html/2511.00318v1#S4)中，较好的train-on-synthetic/test-on-real预测分数仍可伴更差的指定平均效应估计，说明预测效用与目标统计保持不能互相签收。拆开生产责任便于定位偏差，却没有让从同一份有限seed学到的条件模型自动获得真实因果结构。

目标量若依赖背景人口以及两个处理条件下的结果，三部分都须有相应支持；最近记录距离相似不认证完整分布、隐私或条件效应，生成更多邻近配对也不能恢复从未观测到的反事实。用拟合模型的大规模合成结果作参照，只测该模型化分布内的估计误差，不是未知真实效应的oracle；合成量增加可以减少模拟噪声，却不消原seed、条件模型或配对改变人口的偏差。生成器与条件模型训练、距离筛选、全部配对/重复估计和独立真实人口验证均付费。支持、目标统计或净效用失配时，保留原真实样本、较窄已识别目标及显式模型假设，不让高预测分、无限合成量或“修复positivity”的名称批准真实因果、无泄漏或部署资格。
<!-- source-family:SF-2025-ARXIV-2511-00318 -->

开放任务缺少单一exact-answer verifier时，数据生产还可以把题目和判分合同一起生成：从经过筛选的source document出发，按domain/persona共同提出self-contained question、source-grounded reference及逐题带正负权重的rubric，再分别检查题目是否自足、reference是否忠实、条件覆盖和权重格式，最后去重并排除评价重叠。Source支持答案，不意味着部署需要读source，也不意味着同源generator/judge已经提供独立真值。

[ARES的Qwen3-4B训练比较](https://arxiv.org/html/2605.23454v1#S3)支持把原文改造成这种监督对象，但逐题rubric不是每任务都优于通用rubric/reference；较高平均分不能消除Health/Writing反侧，生成与训练预算未完全匹配也不授唯一因果。文档筛选、共生成、QC、32B judge与RL训练全计费，不把“一次生成”称零额外成本。题目自足、来源或判分资格不足时，保留curated QA、可靠binary verifier、原始文档和人工审核；rubric的可读性不取得知识正确性或安全发布权。<!-- source-family:SF-2026-ARXIV-2605-23454 -->

文档监督还可先合成正反claim，再训练支持判断与解释，而不直接把摘要当可靠reference：从受限窗口原文产生summary或entity/argument图，以这些派生对象生成supported、unsupported和contradictory候选，随后将后两者合入同一负类。[受限claim分支](https://arxiv.org/html/2511.09539v1)由此改变了监督任务与标签粒度，binary False不代表已能区别证据缺失和明确反证；summary漏掉原文事实也可能污染负例。应保存原文/截断范围、中间体、claim/负例种类及训练label，逐层回核，不能把短窗unstructured人审率借给长窗/图全部人口。让解释与predictedlabel一致只能验自洽，不能让错判获得事实支持；更多结构/更长窗口仍有反退。全部summary/图/claim制备、标注、判别解释训练与独立原文核验均计费；标签、窗口或真实质量失配时，保原文、可信人工claim/三值Unknown与较窄已验监督，不由高合成test F1或更长context批准无幻觉和普遍合成优越。
<!-- source-family:SF-2025-ARXIV-2511-09539 -->

生成网页操作示教时，任务文字还应绑定可到达的动作前缀，而不只绑定首页截图。可先用页面队列广度探索，把多层菜单的祖先动作一并保留，再从实际导航trace合成任务、以该trace提示另一轮执行和精炼；探索轨迹与最终示教因而是不同的数据身份。真实走过一个前缀不证明合成任务可完成，失败/超长过滤也会选择性缩小训练人口；探索与精炼使用不同动作空间时尤其不能把差额全归因导航提示。[AutoSurfer的受限四站点对照](https://arxiv.org/html/2604.27253v1#S4)只覆盖每模板一项的子集，embedding多样性不是网站穷尽或真实任务泛化证书。页面/状态、动作prefix、teacher、refinement与被删轨迹应共同留在lineage；全部探索、reset、失败执行、筛选和SFT均计费。状态漂移、任务歧义或副作用无法可靠限制时，保留可信人工示教、较窄网站范围与独立成功检查，采集器的过滤提示不能取得执行授权。<!-- source-family:SF-2026-ARXIV-2604-27253 -->

合成负例还要区分“在可见人口里提名异常”与“给定异常语义再造样本”。一个[受限图exposure分支](https://arxiv.org/html/2504.21198v1#S3)只给identifier已知类名，从可见全图的无标签节点提议伪OOD；另一个generator却获得OOD类别名，合成节点文本后编码、按声明规则选择是否构边，再交图分类器训练。这两种数据支持不等价，不能用无节点人工标签掩去类别先验或transductive可见性；伪标签、合成文本和邻接都不是自然OOD真值。应分别保留类名支持、原节点/生成节点、伪标签、构边规则和训练/validation划分，不让验证阶段的labeled-OOD信息变成未知部署条件。四个TAG的类别切分只提供局部对照，ID准确率会退步，binary分支结果未完整报告；原能量式与margin的方向未闭合，不在此补成可执行阈值配方。提名/生成、编码构边、训练与独立校准均付费；支持失配、误标或正常效用回归时，保留可信真实样本、仅已知类训练与独立OOD核验，不由更多合成负例认证开放世界覆盖。
<!-- source-family:SF-2025-ARXIV-2504-21198 -->

开放集标签还可以先只回答“是否属于已知类”，再提出未知成员的细分类，而不把一次异常提名当完整taxonomy：让语言模型从当前可见节点提出伪OOD及名称，经图关系去噪和mixup形成已知类加一个未知类的粗监督，再归并候选名称、对未知成员重新命名。[CFC的受限分支](https://arxiv.org/html/2512.16244v1#S3)改变了两阶段标签的支持与粒度；图上相互支持、名字相近或LLM重标都不是自然类别真值，粗检测通过也不保证细分类正确。原流程读取当前test pool，是transductive制备，不能叫从未见过未来流量；类别名称、可见节点、伪标签/去噪与归并版本、每阶段训练人口须共同保存。有限六图比较仍有ID/OOD切片退步，去噪也非总有益；LLM提名/重标、全图编码传播、mixup训练和独立类标签校准均计费。类别支持或新流质量不稳时，保留单一Unknown、可信人工类表与仅已知类训练，不由更细名字或较高平均F1批准开放世界覆盖和安全发布。<!-- source-family:SF-2025-ARXIV-2512-16244 -->

额外无标签图像进入闭集训练时，还要先决定谁有资格为它产标签：原student的自teacher在熟悉人口上可复用，但对域外图像也直接自举，可能把未知对象压进已知类。另一条[受限分割分支](https://arxiv.org/html/2507.03302v1#S3)对ID继续使用自teacher，对OOD另以冻结开放词表teacher离线制标；先用比最终target更宽的类名支持识别候选，再把非target映为background，供只消费闭target标签的student训练。独立teacher减少同一student自错回灌，却不提供独立真实标注；扩类漏掉对象、同义词合并或平均concept embedding都可改变标签，background只表示目标taxonomy不保留该类，不证明物理上没有对象。必须保存图像来源/筛选权限、teacher与完整词表、concept到target的映射、置信门和各流loss/采样份额；用GT过滤域外图或按target类搜索，不能称任意自然OOD无监督支持。原局部对照显示直接自标OOD可退，扩prompt与teacher又增加预训、制标和存储费，student还可能失去开放词表能力。域外支持、伪标签或净质量不合时，保原ID训练、可信人工target标签和独立开放teacher接口，不由更多无标签图或映成background批准普遍增益与完整开放世界识别。
<!-- source-family:SF-2025-ARXIV-2507-03302 -->

当要学习的是一份自然语言规则corpus，合成query的seed与最终适用context也要分开：先拆出原子unit、选coherent seed逆生成query，再回查全部unit，形成仅供该query使用的子集；生成seed不保证包含所有必要规则，也可能含无关规则。模型的applicability判断仍是可错过滤器，保留unit/seed/query/核后子集与teacher条件的lineage，才可交第29章的context-distillation目标；不能把同模型teacher或三个query种子说成没有监督。<!-- source-family:SF-2026-ARXIV-2604-02339 -->

[有限context-learning对照](https://arxiv.org/html/2604.02339v1#S3)提供这种配对数据的局部支持，而非三例完成全部训练：实际生成数千query、执行子集核验与teacher前向，再训练student。固定teacher-generation次数下，多样query与重复rollout的收益会随规模反转，不能永远优先一侧；规则遗漏、model过滤偏差与跨chunk依赖继续存在。分解/核验费用与8H100训练都计入，原少域结果不授真实任务的持久可靠。applicability无法复查或heldout退步时，保留完整可信context、固定合成配方与独立验证，不凭更少提示tokens认证知识完整。

固定生成器一次扩出全部数据，在目标学习者与所需覆盖稳定时最容易复查；如果前一批训练已经改变了学生会什么，下一批的选择信号也可以随当前checkpoint刷新。一条受限图像合成分支在每阶段先训练当前learner，再以它与full-data reference的预测loss差引导diffusion候选、从多个候选中保留最高分，加入集合后继续下一阶段。这个差值提出的是“当前学生仍难、reference较容易”的样本，不是真实新知识量或标签正确性的证书；跨increment准确率和loss spike也不能独自认证信息互补。[必要机制与局部对照](https://arxiv.org/html/2604.00519v1)支持把learner/reference身份、刷新阶段、候选预算和最终数据成员留在lineage，而非宣布视觉多样性或平均梯度方法普遍无效。逐阶段learner训练、reference准备、候选生成与排名均付费，有限CNN/图像人口、reference偏差与非单调候选收益仍限制迁移；质量、预算或reference可信性未通过时，保留固定生成/过滤、可信真实样本和独立训练效用验收。<!-- source-family:SF-2026-ARXIV-2604-00519 -->

面向蒸馏的合成 prompt 还需区分覆盖多样性与当前师生的功能差异：可先比较两端在同题上的多次答案，将等价答案归组，再以经验分布差值提出仍值得生成和筛选的条件；随后由失败轨迹抽取技能、合成新题，并把教师一致性与师生非零差异分别作为门。这个[受限数据分支](https://arxiv.org/html/2605.15532v1)改变进入训练的人口，不替换第29章的蒸馏目标。有限采样、答案归组和伪计数会改变差值，经验零值不证明完整 sequence 分布相同、梯度为零或样本无用；教师一致也不认证正确。信号绑定当前 teacher/student、采样与 judge，学生更新或更换模型后应重筛，不把静态一轮结果称为已实现在线刷新。最一致或最难的子集都可能退步，表面多样也不能代替可学习性；全部生成、双侧 rollout、归组、筛选与训练费用须计入。差异估计、覆盖或独立效用不稳时，保留可信原始 pool、固定配方和普通蒸馏，而不只追求更大差值。<!-- source-family:SF-2026-ARXIV-2605-15532 -->

跨语言合成还要决定哪一端保留真实文本，而不只要求教师模型更强。模型能够理解某种低资源语言，并不意味着它能稳定生成该语言的指定变体；当生成端容易混到高资源变体时，可以保留真实弱端文本，只让模型合成较可靠的另一端，再将配对用于双向训练。这里的方向指合成发生在哪端，不等于下游模型只能服务那个翻译方向；资源量与标准化只是条件线索，仍需检查模型实际生成能力、语域与变体身份。

[受限方向对照](https://arxiv.org/html/2603.25489v1)支持这条路径，却没有严格固定原料语域、最终 token 人口与各变体组成，不能把全部收益唯一归因给资源梯度。自动变体重标也不认证合成文本属于真实目标分布，字典提示的局部退步与不同人工评分需保留。真实弱端采集、双端生成、过滤/对齐、变体分类、训练与独立人审都付费，API估价不是净成本。方向或身份质量不成立时，应保留原 forward/back-translation、可信平行语料或减少合成份额，不让教师名称、总样本数或更高平均 BLEU替代数据资格。<!-- source-family:SF-2026-ARXIV-2603-25489 -->

合成器还可以保持题干与正确答案不变，只改写模型面对的错误候选集合：原有人工干扰项在含义可靠、难度合适时仍是直接基线，删除所有选项则可能同时改变任务格式。一条受限分支用目标模型的多次回答估计每个干扰项在错误回答中的相对频次，先填充可被误选的候选，再尝试替换较弱项；历史集合按有效项数量及模型通过率选择，不是按更强生成器的名望选择。这个信号依赖 checkpoint、采样配置和整套选项，零频次不证明永不会误选，换集合前后的分数也不自动具有共同难度标尺。题干、gold、选项身份/顺序、generator、scorer、候选历史与实际保留集应一起留在 lineage；它改变的是训练输入的人口与对比压力，不把答案标签升级为逐步推理验证。<!-- source-family:SF-2026-ARXIV-2603-12826 -->

[有限的选项构造对照](https://arxiv.org/html/2603.12826v1)支持把 train/test 的选项数量和干扰项强度分别验收，却不支持所有配置严格匹配最优、强教师必更好或每类任务都受益。完全同义检查只能提出待拒候选，含义有差别也可能仍是合法答案；降低模型通过率可能来自歧义而非更好的推理压力，必须另验 gold 唯一性、正常效用与未参与构造的任务。生成、强度采样、语义审校、重训与回归都计费，局部七轮耗时不能代替所有配置的总预算；选项格式、评分者或语义门失配时，保留可信原始选项、人工/独立核验以及经过验证的开放回答或混合格式配方。<!-- source-family:SF-2026-ARXIV-2603-12826 -->

生成器也可以只负责环境中的探索，而不兼任最终学习者：小 policy 从可信示教启动、产生带真实 observation/action 的 rollout，冻结的较大视觉语言评分者同时读取任务、尝试视频与成功示教 reference，只提出 silver-data 准入；最终 target policy 再消费已审校数据。这让采集容量、评分依据与目标训练分成可分别替换的角色，reference 仍只是比较提示，不是任务完成 oracle。[Seed2Scale 的受限对照](https://arxiv.org/html/2603.08260v1)还提醒把 binary success admission 与成功轨迹内的 quality selection 分开保存人口：模型高分、视觉平滑与真实成功或动作安全不是同一标签。原文无 VLV 变体与“保留全部成功”的描述没有闭合成功判定者，不能据此签 quality gate 的唯一因果或防 collapse 保证；阈值、解析失败、视频支持及误收/拒真成功须独立校验。Seed、每轮 collector、reference/judge、保留集与 target checkpoint 应共同留在 lineage；全部失败探索、环境 reset、视频评分、人工审核及各轮训练均计费，不用四条 seed 或单 policy forward latency 代替总预算。评分漂移、错误累积或下游回归时，保留可信示教、固定 collector、独立 success sensor/人审与较窄保留集，动作提交仍由原 controller/safety envelope 验收。<!-- source-family:SF-2026-ARXIV-2603-08260 -->

给生成器提供多个 seed 时，边际配比还不足以定义数据条件：先抽一个簇、在同簇取全部示例，与每个示例独立抽簇，即使簇的边际权重相同，也有不同的联合结构。前者保留局部 coherence，后者扩展跨簇 diversity，应按目标学生的效用比较，不能预先把任一侧认作更高质量。受限文档合成对照中，同簇种子提高平均训练效用，但聚类还经过人工选择、最佳采样权重也随任务变化；可识别的合成手写内容使文本学生受益，却能让视觉学生退步，语义检查并未弥合视觉分布差。簇/联合抽样、生成器、渲染和过滤 lineage 须分别保存，聚类、生成、OCR 与真实/合成训练费用都进入预算；原料类别失衡、视觉失真或验证退步时，保留真实样本与原始独立 seed 配方，而不是用更多合成量替代真实支持。<!-- source-family:SF-2026-ARXIV-2602-21824 -->

合成行的数量之外，还要检查扩样改变了哪一份二阶几何，而不能把同一真实数据上的多次生成都算成新增真实观测。[一个受限precision估计模型](https://arxiv.org/html/2510.02119v1#S3)把给定真实集合后的合成二阶矩拆成沿源经验协方差的重复部分与额外扰动；这里的条件独立不消除所有行对同一真实集合的依赖。它要求条件中心化、非退化扰动及生成分布的平滑/稳定性，人口均值为零也不自动让每份有限集合满足条件中心化；原mask示例的印刷系数又与其Bernoulli定义不符，不能直接移植为配方。由此应把真实样本量、合成比例、正则强度与扰动方向分别验收，而不只看合计条数：正定噪声不自动与目标协方差交换，更多合成量也不自行认证更好的precision估计。主文误差界还保留真实样本、条件数、扰动波动及非交换项；这是带假设的风险分析，不是非交换时必然失败、精确误差oracle或任意神经网络的泛化定律。有限图像数值以全数据经验协方差作参考并调整conditioning，部分零正则设置也不获其正正则定理背书；它们不能替真实人口或独立下游质量签字。真实数据与中心化/协方差估计、生成器拟合、扩样、条件期望和矩阵解、比例/正则搜索及独立真实验证均付费；这些条件或净收益不合时，保留真实数据、已验augmentation与独立holdout，不用更大的合成计数取代观测支持。

<!-- source-family:SF-2025-ARXIV-2510-02119 -->

多个seed还可以成为持续更新的parent pool，而不只是一次抽样条件：先声明可组合的文本属性，在当前pool的embedding坐标中选择parent pair，再分别继承或变异属性，把生成的子代加入后续候选。一条[受限属性合成分支](https://arxiv.org/html/2509.02040v1)采用未用最远pair，但距离不是信息量或标签正确性，polarity、实体关系等变异还可能改变目标类别；按同一class生成并未完成语义验收。后代回池使各轮人口依赖此前选择，不能按IID样本或简单条数解释覆盖，也不能让错误后代在下一轮获得可信seed身份。应保留属性选择、parent/child、encoder、已用pair、过滤与各轮pool的lineage，分别验标签保持和目标学生效用；当前去active对照同时改变随机选择与parent复用，不授单因素最优。属性制备、动态搜索、全部生成/过滤和下游训练均付费；标签漂移、outlier放大或独立任务回归时，保留可信gold、固定parent/独立生成与已验mixture，不让更大的embedding距离替真实监督质量。

<!-- source-family:SF-2025-ARXIV-2509-02040 -->

即使输入seed的统计已经声明，把统计摘要交给语言模型扩成样本，也不是原分布的无损重放。一个受限分支先发布经过隐私机制处理的人物统计，再经schema映射让模拟器生成轨迹；隐私机制约束的是所声明输入通道，schema可能丢字段，生成器也不必按给定频率采样。因此统计摘要、实际传入字段、生成后边际/联合分布和下游训练效用需要分开保存与检验，不能由输入受保护、样本看似合理或单一任务AUC批准整份数据既保真又可用。<!-- source-family:SF-2026-ARXIV-2604-15461 -->

[PersonaLedger的受限负结果](https://arxiv.org/html/2604.15461v1#S4)来自合成消费者数据：输出时间/人口特征漂移且utility随隐私预算不单调，但schema统计未充分传递、训练量与类别比例不同，不能把全部误差归因模型先验，也不能用同一epsilon比较不同保护单位。该结果支持生成各阶段分别验收，不证明通用隐私或金融部署；摘要制备、字段映射、生成与独立holdout评估都有费用。统计传播、目标分布或效用不合格时，保留直接合成、真实可信样本及经核的受约束生成路径，不让更丰富的轨迹覆盖掩盖频率与支持集合失配。<!-- source-family:SF-2026-ARXIV-2604-15461 -->

指令冲突数据还要隔离另一种混杂：任务本身答不出、judge 误判与角色优先级处理失败，不是同一种错误。一个受限构造分支先冻结高优先级约束及对应的 Python grader，只让在线攻击者改写低优先级输入；任务在攻击后仍应足够简单，避免把解题难度当成冲突压力。Grader 的静态检查、pass/fail 示例与人工复核降低不一致，却不证明判定完备。数据 lineage 因而需要同时保存规则、角色、grader revision、攻击生成器及其面对的 defender checkpoint，而不只保存最终 prompt。<!-- source-family:SF-2026-OPENAI-20260310-IH-CHALLENGE -->

只有冲突样本又会奖励“一见敏感词就拒答”的捷径，因此还要保留高优先级规则允许同类请求的合法控制，并同时验收边界遵守、过度拒绝与正常任务效用。受限消融中，去掉反过度拒绝分支可以提高冲突鲁棒率，却同时损害合法请求与 helpfulness；它支持配方需要这些分账，不支持等预算下的通用最优 mixture。在线攻击反馈与能力数据混入增加生成、训练和回归检查成本，静态攻击集饱和也不能取得工具授权或替代自适应红队。规则无法客观判定、grader 不稳定或正常效用退步时，应保留独立 judge、人工复核及原有数据配方，而不是靠继续增加对抗样本自行认证安全。

合成器被要求扮演更高年级的教师，也不保证实际产物更难。可先给seed标注学科与经校准的难度，用当前checkpoint的重复probe定位较弱切片；生成后再以同一难度定义检查产物分布，而不沿用prompt里的角色标签。若输出向容易题集中，可另设高难seed与受限角色的生成支路，再把它与多级多样性支路混合；这里改变的是监督人口，不是已证明模型补齐了对应知识。

[BoostQA的受限中训研究](https://arxiv.org/html/2508.01326v1)用teacher重新判定合成题的教育阶段，并作可解性筛选和答案细化；这些代理仍可能同错，学科/难度标签和所谓知识密度都不提供独立真值。应绑定seed、标签/校准锚、probe checkpoint、生成/重标/筛选teacher、实际留存分布及与原语料的混合份额。不同初始训练量、模型与中训预算的收益不独归高难合成，部分能力仍退；全部probe、合成/拒采、重标/解题、清洗和中训回归均付费。难度支持、事实质量或旧能力失配时，保真实语料、较保守mixture与人工核验，不由高年级角色、更大数据量或10-gram未匹配批准困难度、无污染和普遍能力增长。

同一题目还可以保留多条经最终答案验证的teacher轨迹，而不只扩大source题库；两种扩样改变的是不同支持。一个[受限多模态蒸馏配方](https://arxiv.org/html/2511.16334v1#S3.SS3)先统一原QA格式、对teacher输出作答案核验，再为同题多次采样，之后才混入图文数学数据。约103k原题扩成约583k轨迹、混合后874k样本，不是874k独立问题。Rule与LLM judge核最终答案的权限不能升级成每个reasoning step或视觉grounding都已判真；应共同保存原题/图像与gold、teacher/prompt/采样、验证规则/judge、每题保留数和混入来源，具体串并联验证实现未齐时也不自行补全。

原配方中同题由一次增至八次采样后有限benchmark均值提高，但生成量、重复曝光和训练预算同时变化，不把全部收益唯一归答案多样性。额外length/difficulty过滤退步，是已经通过答案验证的人口内的比较；其“no filtering”不等未验证原始输出值得全部采用，长度或采样正确率也不是独立真值与唯一难度。Source固定不能认证策略独立、无污染或预算相同，部分任务仍有反退。全部teacher候选与拒采、judge、SFT/后续搜索及独立视觉支持和任务回归均付费，未披硬件、precision、总wall和多seed不签净效率。验证支持、覆盖或总质量费用不合时，保可信QA、较窄verified IID与人工核验；后续若要多样策略，还须另验解法覆盖，不能由答对或八条文字直接授忠实推理。
<!-- source-family:SF-2025-ARXIV-2511-16334 -->

IID生成再按正确性过滤，在答案比较可靠、任务较简单时最直接；但它会反复采到模型已经偏爱的同一种解法。若训练后还要依赖多次采样，语料选择应另看同题策略覆盖，而不是把正确率、文字差异或teacher规模当作完整效用。一个有条件的分支先让生成器列出不同approaches或构建decision tree，再分别用选出的list项/路径作为隐含条件生成轨迹，最终训练与测试仍用原问题。树只表达生成器认为重要的分叉，不证明各解法真正独立；这些数据条件及过滤必须保留lineage。

[Strategic Sampling的受限反例](https://arxiv.org/html/2609.31571v1)表明frontier代码题上，含错误但策略不同的数据也可能比正确IID更有训练效用，然而同策略内correct过滤仍有益，fullset的单次准确率也会下降。额外planner调用未计入名义sample budget、retained set大小与teacher输出成本不同，不能称固定总成本或错误答案更值得模仿。应共同验收生成与训练预算、策略重复、pass1/多次采样覆盖及独立任务质量；approach无法可靠区分或回归退步时，保留verified IID、真实语料与原teacher配对基线。<!-- source-family:SF-2026-ARXIV-2609-31571 -->

不同策略的配比还可由强教师轨迹中的行为转换提议，而不只让生成器自由列举策略：逐步标注 exploration、reflection、normal 与 deep 行为，估计经验边际和 transition graph，从 exploration 出发随机走图，再让较弱 instruction 模型按对应行为提示续写。四状态是自动标注代理，不是模型的真实认知状态；教师轨迹、标注器、经验图、生成器及筛选 lineage 须分开保存，不能由“化学式组合”类比授予因果机制。<!-- source-family:SF-2026-ARXIV-2601-06002 -->

[受限图引导合成对照](https://arxiv.org/html/2601.06002v1)使用20K强教师轨迹估计图，random/matched ICL与行为keyword替换/删除提供局部比较，同条数仍不等同标注、teacher和生成总预算。合成不全面胜教师蒸馏：LlamaInstruct 的QwQ蒸馏35.73高于相应Mole32.29，后续RL初始化历史也不能混成单一图的收益。§15.1四提示块在HTML不可见，故不捏造具体prompt或执行controller；图标签不稳、支持不足或学生效用回退时，保留verified teacher traces、IID生成与原数据mixture。

视频监督缺口还可以由程序生成受控事件来补，而不让强模型同时制造场景和答案：以状态转移与逐帧事件日志渲染视频，直接从日志计算目标答案，再用这些特权元数据帮助生成和核对解释。这里必须分开程序答案、模型生成的CoT和学生实际看到的视频；日志可核不意味着润色后的每句话正确，也不保证抽帧输入保留了全部事件。[受限时序合成分支](https://arxiv.org/html/2603.17693v1)对合成行使用CoT、对混入的真实视频只用答案，随后以程序答案作后训练反馈，改变的是监督依据与人口而非物理真值。生成、验证、修订、润色与训练都计费；原数据规模/模型口径不齐，混合、各primitive和cold-start也并非所有切片最优，不能用样本条数比认证完整成本或普遍迁移。程序模型、渲染/抽帧、元数据可见性与标签检查须共同留在lineage，真实分布、观察支持或质量回归时保留真实标注、直接答案训练与独立时序holdout，而不是让流畅解释取得真值权限。<!-- source-family:SF-2026-ARXIV-2603-17693 -->

语言题目已经生成以后，标签计算也可以反向编译为对scene metadata的查询程序，而不由同一语言模型直接猜答案：object identity、pose与包围盒供程序读取，问题仍可有多样表达。[SPRITE的受限制备分支](https://arxiv.org/html/2512.16237v1#S3)以多程序结果和语言检查筛题，但相同模型/prompt生成的程序可能共同误译，metadata坐标也不保证渲染输入中可见；navigation和compound的最终语言组合仍有LLM依赖。应保存原问题、scene/采样帧、程序与实际返回、别名/坐标和筛选条件，分别验语言到程序的忠实性、数据读取与答案表述，不把三票一致签作形式真值。有限同样本数训练并未匹配全部制备人口与费用，部分切片仍退；模拟/扫描、teacher出题与所有程序、QC、人审和训练回归均付费。语义或可见支持不足时保人工可核题、原执行结果与Unknown，不由规模、可执行标签或平均空间分批准全题正确和真实行动安全。<!-- source-family:SF-2025-ARXIV-2512-16237 -->

程序也可以先制造一对只在声明属性或对象存在性上不同的渲染，再把被改对象的投影框交给差异定位训练。[DiG的受限做法](https://arxiv.org/html/2512.12633v1#S3)使变化来源不必由语言模型从成图反猜；先训练识别一个改动，再增加同时发生的改动，将“差异是否找对位置”和“是否漏掉对象”放进同一消费者。日志中的干预对象仍不等可见像素差异：遮挡会隐藏变化，阴影和反射又可能将可见变化带到对象投影框之外。应保存场景对、相机、改动、投影与可见性规则，并独立验真实数据和无差异场景。按框配对算数量分时，必须区分配对存在与定位有效；如果最大IoU的配对没有设置有效重叠资格，等量但完全错位的框也可能获得满计数，不能代替定位指标。有限原实验的复合奖励和逐步增加训练支持没有隔离总步数和课程顺序，也有任务反退。资产、配对渲染与检查、框解析和匹配、所有训练与迁移评价都计费；可见支持、真实标签或质量不合时，保独立人工标注、可信成对观测或更窄干预，不由合成配置、框数量或平均分保证普遍的视觉敏感性。<!-- source-family:SF-2025-ARXIV-2512-12633 -->

程序监督也可以把生产程序与读取真实数据分开：远端语言模型只接收检测器说明和符号API，提出可在不同数据集实例化的生成程序；本地执行器才读取训练样本、查询已拟合检测器，并产生带代理标签的合成行，供另一分类器及最终融合消费。[这一受限分支](https://arxiv.org/html/2510.03904v1#S3)缩小了远端提示的原始数据披露面，却不是data-free执行、完整隐私或合成异常真值证明；同一模型自写的算法说明也不能兼任独立正确性依据。应分别保存说明/API版本、程序与真实执行权限、样本和score来源、标签构造、融合及阈值所见人口；不见数据的生成阶段不能替本地代码的网络、日志或文件权限签字。检测器认为稀疏、低分或程序标成异常，都仍需真实heldout样本检验，合成监督有效也不等原检测器逻辑已被正确恢复。融合会再改变排序与分数尺度，局部平均改善仍可伴数据集/检测器反退；少量远端调用亦不包含全部统计、程序失败/重试、本地查询、合成存储、分类训练与融合校准。代码、标签支持、真实质量或总预算不合时，保原检测器、可信人工/传统合成策略和独立回归，不由可执行注释、云端未见数据或高平均AUC批准隐私、真实异常完整性和净省费。

<!-- source-family:SF-2025-ARXIV-2510-03904 -->

视频训练集还可先在可解码latent中联合制备，而不只从原帧挑代表：为每条video优化一组latent，用soft Gumbel多次选择得到可微的帧混合，与selector/classifier共同训练，再硬取少量latent交新模型消费。[VideoCompressa的受限分支](https://arxiv.org/html/2511.18831v1#S3)压的是每条样本的帧/存储，不必减少video样本数；soft混合也不是无重复、保时序的原帧集合，硬topK另换交付分布。源video/标签、codec、可训latent和两种learner、soft温度/抽样与硬化次序须共同保存，冻结decoder仍要向latent反传，分类目标也可编码标签捷径。Gumbel-Max的分类抽样性质不认证有限温度soft目标或全部随机near-tie的统一梯度界，不能将局部架构迁移写成任意learner无损。全部全库编码/驻留、decoder反传和联合优化、硬化/重排及新consumer训练与独立时序回归均计费；每iteration压缩比或小VAE不等全训练净费。标签、时序或硬化质量失配时，保原视频、真实帧uniform/已验keyframe与较宽条件，不由更小数据文件批准样本数同比缩减、普遍testgap和免费训练。<!-- source-family:SF-2025-ARXIV-2511-18831 -->

真实视频的细粒度监督也可以先由多个冻结模型提出，再变成学生可消费的问答条件，而不把所有派生标注直接当训练真值：识别实体、选择可见的跟踪起帧并形成masklet与分段描述，再生成带区域、时间指代或实体缺席条件的QA。这里应共同保存原视频、实体对应、mask/时间支持、标注模块与QA转换身份；选中的起帧、漏跟踪或错误的缺席判断，会沿同一lineage污染多份监督，文字描述流畅不认证像素事实。训练只采单帧mask而评价读取完整masklet时，也须分别标记消费支持，不能以稠密元数据之名推定学生已学会输出端定位。[受限合成对照](https://arxiv.org/html/2509.03501v1)显示不同任务组与可视提示存在反退，模块集合、数据量和目标配比也未全部独立控制，因而不将局部收益归为单一组件或通用最佳mixture。识别、跟踪、分段、描述、QA生成与训练回归均付费；遮挡、对应或标签资格不足时，保留真实人工标注、原视频/完整条件与较窄可信监督集，分别验条件问答和实际定位，不让自动标注链自行签发完整grounding或部署安全。
<!-- source-family:SF-2025-ARXIV-2509-03501 -->

生成空间指代监督时，还可先检查描述是否排除了同场景的竞争对象，而不让语言模型只写一段流畅caption：从对象类别层级、外观/大小和关系图构造distractor集合，寻找使属性交集只剩目标的紧凑描述；必要时再以已唯一指到的anchor和视线定义方向。[Disc3D的受限分支](https://arxiv.org/html/2511.18817v1#S3)把候选图到文字的消歧条件显式化，却只相对已记录对象/可信属性成立，漏物体、错类别或最后润写仍会破排他性。候选对象/box、属性/关系producer、距离/方位容差、anchor与最终ref/QA须保lineage并重验，box近似距离不变真实表面几何，GT候选框也不是线上检测已过。多道题共享场景和自动标签，不能按题数扩大独立证据；更复杂anchor可使grounding更难，混训平均提升亦有分项反退。全部图/多viewcaption、属性组合搜索/改写、人工test修订、学生训练和逐scene独立指代/数值回归均计费。候选支持、指代唯一性或净质量不足时，保原视图/可信对象ID、较窄描述与人工消歧，不由自动化、更多关系或模型共识批准完全human-free、真3D和任意场景无歧义。<!-- source-family:SF-2025-ARXIV-2511-18817 -->

空间伪标签还可由离线语言提案与在线teacher分别承担支持：先由OCR块和语言模型提出region，再与EMA detector按类别及重叠匹配，分别融合box与校准logits；未匹配的语言标签则按训练阶段另行纳入。[受限layout分支](https://arxiv.org/html/2511.08903v1#S3)使匹配资格、标签来源与gate成为可检查状态，不让classification probability的方差冒充定位误差方差，也不由低校准误差认证box无偏或inversevariance最优。低维gate输入不能自行消去函数族复杂度，有限相近mAP更不是等效或通用标注效率证明。应保存原页/OCR、两producer、匹配/未匹配及校准人口，独立验边界、类别和域移；全部OCR/LLM制备、teacher/融合训练与校准回归均计费，detector FPS不含全请求。标签、gate或净质量不合时，保可信人工box、单teacher/静态融合与原文回读，不由可解释权重批准真实定位、完整隐私或普遍PAC保证。
<!-- source-family:SF-2025-ARXIV-2511-08903 -->

生成器若改变了图像中的对象边界，原标签也要重新取得资格，而不能因为图像仍“像原图”就沿用旧mask。一条[受限增强分支](https://arxiv.org/html/2509.02973v1)保留源图及其结构条件生成新图，再把原bounding box作为空间提示，交分割器在新像素上重新提出mask；原框只约束搜索，不证明新边界正确、对象仍在框内或身份未变。若下游按整图中的实例集合做Copy-Paste，过滤还应保留这份消费单位：先看各类别内的相对质量，再评价整图，而非逐实例删选后悄悄改变可粘贴集合；分位高也不是标签真值。源图/新图、框与mask版本、生成条件、重标器和实际筛选成员应共同留在lineage，独立检查语义、边界和长尾类别。生成/重想、分割、双侧编码、被拒候选和训练回归都付费，局部标注或平均AP改善不证明多样性唯一因果、无损或总训练更快；框、标签或净质量/费用失配时，保留原真实样本、可信人工mask与较窄增强，不让生成图的相似度自行批准监督。
<!-- source-family:SF-2025-ARXIV-2509-02973 -->

合成图像和配对标签也可以在生成前就使用同一份空间约定：把文本、正在生成的图与标签区域分别投影后共同参与读取，再让另一个任务模型对早期候选给出匹配反馈。[受限合成监督对照](https://arxiv.org/html/2512.16740v1#S3.SS3)表明反馈可以改善下游模型在真实留出集上的一项指标，同时让生成图分布距离变差；代理给高分不认证图像真值和每个像素标签。须分别核联合生成、标签符合性、独立真实留出和校正前后费用，避免用生产时提供反馈的同一模型当最终裁判。全数据、生成、反馈、过滤和下游重训均费；标签、观测或真实持出失配时保原图、独立重标与更保守数据比例，不由局部合成指标批准任意域泛化。<!-- source-family:SF-2025-ARXIV-2512-16740 -->

Copy-Paste还可以在生产时分别选择背景、可复制前景和放置位置：用caption与视觉embedding检索背景，将分割mask同局部depth平滑条件取交，再在背景窗口比较归一深度的均值、方差与梯度。[Depth-Copy-Paste的受限分支](https://arxiv.org/html/2512.11683v1#S3)将语义兼容与几何代理分开，却不把CLIP相似当场景真值、depth跳变当遮挡标签；两图各自zscore更不恢复共同米制尺度。原前景、mask/depth来源、归一/阈值和放置/新标签须一起保存，最终监督仍需在新像素上验资格。<!-- source-family:SF-2025-ARXIV-2512-11683 -->

代理筛选可能误删真实边界或保留平滑遮挡，更多合成也会改变真实长尾/曝光；原有限检测数据的比例/组件反退不支持普遍最佳混比或全部收益来自depth。全部caption/背景库、预训分割/深度、窗口搜索、合成与下游重训/真实holdout回归都付费，参数与零分母未齐时不发布唯一可执行配方。背景、尺度或标签支持不合时，保原真实样本、可信mask与较窄随机/人工增强，不由更像真实或局部mAP提高批准物理几何、鲁棒全域与净省训练费。

机器人示教增强还要把视觉几何对应与动作标签有效性分开：用共同world pose和标定相机渲染新mesh，可以让多个视角看到相容的替换对象，却不能保证原抓取轨迹仍适合新宽度、质心或接触面。[Pose6DAug的受限对照](https://arxiv.org/html/2606.20118v1#S3)继续使用源成功动作，固定的背景补图/对象/机器人覆盖顺序也不等完整遮挡和动力学验证。应将原轨迹、替换mesh/尺度/pose、相机与合成层次绑定，再单独检查action/contact资格；仿真GTpose的验证不能冒作外部pose估计的实机链。部分困难对象仍未恢复，失败人口/全rollout和不同预训练/有效增强条数须分开；全部渲染、估计/补图、失败试验、适配与真实闭环回归均付费。形状、接触或标签支持未验时，保原真实示教、较窄替换族或重新生成/验证动作，不由几何by-construction批准原成功标签和实体安全。<!-- source-family:SF-2026-ARXIV-2606-20118 -->

同题轨迹的多样性还不覆盖 self-play 的跨轮循环：一批问法看似不同，下一轮仍可能返回历史题或同类程序。可持久保存题目 bank，分别看与历史项的最大/平均 cosine，并把 solver 代码抽象后的表示作为另一种模式 proxy，再显式管理 replay；[R-Diverse 的受限对照](https://arxiv.org/html/2602.13103v1)支持这种历史分账，而不是从 batch entropy 或 BLEU 推出长期探索充分。两个 cosine、代码匿名化和过滤阈值都不认证真实程序等价或题目可解，majority 伪标签也不签正确性；bank、encoder、重放人口与版本须保留。受测3→5轮的平均改善仍有单项 benchmark 退步，coder、embedding、检索/replay与标注成本照计，组合优化的 runtime 改善不归于单一 proxy。历史覆盖、独立验证或质量失配时，保留原 batch-only 数据、真实题与独立 verified 任务，而不让相同优化/评价空间自行认证新能力。 <!-- source-family:SF-2026-ARXIV-2602-13103 -->

自生成任务还可以随当前solver提出一份可解性预测，而不只按历史相似度去重：生成器先预测有限次rollout会成功多少次，再以实际执行结果反馈这份预测；当本轮全部失败时，另由难度与响应新颖性代理决定是否付费取得更强teacher指导。[受限自生成课程](https://arxiv.org/html/2510.02752v1)因此增加任务、solver快照、采样预算、预测读出、失败记录与外部指导的共同lineage，全失败不证明任务无解，绝对预测误差也不自动产生校准概率。相对历史buffer的高分只提出值得求助的候选，不是已知数据效用或精确外部查询配额；teacher答案仍须独立执行/语义核验，混合进入训练时另存行为来源，不把带指导的结果计作原policy自行解决。生成、全部rollout/执行、历史统计、teacher、后续训练与无指导留出回归都付费，少量外部任务不等低总数据或计算。任务支持、预测或净效用失配时，保留真实verified任务、原静态课程/混合与明确求助预算，不由“自知”分数或持续训练认证已找到并突破能力边界。<!-- source-family:SF-2025-ARXIV-2510-02752 -->

改题课程还可以把原seed的当前难度纳入反馈，而不只奖励新题接近固定可解率：先用当前solver的有限答案mode频率作一致性代理，再把新题的一致性同时拉向原seed的反射值和中间边界。[受限solver适配生成分支](https://arxiv.org/html/2511.09907v1#S4)允许高一致seed被改难、低一致seed被简化；两项绝对距离的合成会留下一个同奖区间，不要求每题恰到唯一目标。Mode可能稳定地错，有限采样与解析规则也改变代理人口，不能由高一致或相关性认证真实准确率、题目可解或无标签真值。设计CoT的相关题对/外部teacher、solver与seed版本、两次采样/改题、后续答案标注和过滤须分开保存，生成器的反馈不直接成为训练gold。冷启、全部失败/有效采样、标注/过滤、两角色训练及独立迁移回归都计费，更多轮次或相同步数不等同总预算。代理共错、改题语义失真或净效用不足时，保真实verified题、原seed mixture与较窄课程，不由自进化或边界分数批准无限有效监督、普遍迁移和净降费。

<!-- source-family:SF-2025-ARXIV-2511-09907 -->

有可执行generator与verifier时，课程也可维护每个环境自己的整数难度窗口，而不让出题模型预测所有题是否可解：先均匀抽环境及当前窗口内难度，仅累积上沿的成功/尝试rollout，经验过线才抬高上沿并限制窗口宽度。[一条受限环境课程](https://arxiv.org/html/2511.07317v1#S3)改变的是下一批训练供给；同题多次采样、跨更新累积不等独立题数，过线不认证该层真实成功率，移出旧层也不保证无遗忘。低难度到高难度的算法约化，不证明随机实例或LM通过率逐级单调；长度、数值与资源上限仍限制生成支持。环境template/generator/verifier、difficulty语义、计数人口/重置时钟、窗口与policy版本须共同保存，抽后动态筛组还会再次改变实际更新人口；可执行spec也不等所有guard、符号域和reward边界已闭合。手工环境/solver、全部失败与有效rollout、暂停恢复/筛组、训练和独立新环境/旧能力回归都付费，环境身份holdout不授所有算法独立或开放域泛化。验证、难度或净效用失配时，保可信固定任务、静态mixture和独立能力验收，不由更高上沿、更多环境或较高有效组比例批准无限有效监督与普遍净省。<!-- source-family:SF-2025-ARXIV-2511-07317 -->

视觉 self-play 还须说明谁提供可见图像，而不只让两个模型轮流出题和答题。固定真实图像作为种子，来源可审计且分布明确；要越出这套图像分布，可将文本场景提案交给单独 coder 渲染，再让 solver 消费实际图像。训练一个角色时冻结其余角色，并分别保留 caption、代码、渲染结果、easy question 的意图答案与 hard question 的多数伪标签，使执行失败、视觉表达失配和解题困难不被同一个成功标签合并。[必要三角色机制](https://arxiv.org/html/2603.09206v1#S2)不需要额外种子图，但仍依赖预训练模型、任务提示和生成监督；“零外部 seed data”不是零知识或零训练数据。<!-- source-family:SF-2026-ARXIV-2603-09206 -->

代码可渲染只是第一道 gate：easy-answer 一致提供图像忠实度代理，hard-answer 多数提供训练标签，却都不等独立正确性。若只奖励可解性，生成器可能把答案直接画进图；若只保易渲染类型，跨轮题目会收缩，更多训练也可能降低独立 benchmark 分数。[有限 reward 消融](https://arxiv.org/html/2603.09206v1#S4)支持对可解性、难度和类型覆盖分账，不证明三角色优于等总预算的所有旧方案，也不弥合主表与消融基线/配置的披露冲突。多角色训练、候选渲染、过滤和 judge 都要付费；应以独立语义/任务切片检验生成产物与学生，不让执行通过或同源多数自行认证监督。视觉表达、代理或净收益失准时，保留真实 seed images、人工/独立 verified 数据与原有 mixture，历史题目覆盖仍沿前述 bank 分支管理。<!-- source-family:SF-2026-ARXIV-2603-09206 -->

从一条已执行轨迹合成更多 Agent 任务时，只改写问法容易把单一路径当成条件策略。一条受限分支先将轨迹扩为条件行为树，选择其中的支路，再反推使该支路必要的环境状态、用户目标与操作说明：环境决定可行动作，用户请求表达目标，SOP 指明允许的条件策略。三者不能互相代替，例如用户要求补偿不产生补偿权限；真实资格仍应由工具和状态持有。这样改变的是训练样本的触发条件与输入职责，而非让合成器改写线上授权。<!-- source-family:SF-2026-ARXIV-2604-21590 -->

反向合成增加 mock 状态、分支检查和生成成本；强模型在 mock 中走通预定支路，或同一模型多次回答一致，都不能替代真实工具与独立 outcome。生成支路和三类输入应保留 lineage，先以受控模拟验收，再以真实轨迹和权限 canary 检查迁移；后一步是工程要求，不是论文已验证的普遍保证。目标不匹配、模拟状态不足或预算紧时，保留真实轨迹及人工审查。原研究的多数据 flywheel 与多轮训练共同变化，不能将全部收益归给逆生成，也不能假定数据持续变难就必然提升能力。<!-- source-family:SF-2026-ARXIV-2604-21590 -->

可执行的合成任务要过两次不同的验收。任务入池前，先从声明的初态执行参考调用并记录状态差分，再核这个效果是否满足用户意图：调用成功只证明动作可执行，不能证明任务定义正确。采样多轮轨迹后，再分别核实际终态与面向用户的答复；蓝图已合意不代表某次 rollout 合格，终态正确也不能替代应告知用户的信息。[APIGen-MT 的受限分支](https://arxiv.org/html/2504.03601v1#S4)在零售和航旅模拟环境中这样分开任务审核与成功轨迹筛选，并不把模型裁判的多数票当作环境事实或真实权限。应绑定任务、初态、参考动作和两阶段判据，分别记拒绝原因、全部生成、重试与稽核费用；只保成功也会丢失恢复样本。语义不明确、终态或答复不可核时，保留可信人工任务或真实已核轨迹，不让已通过的一道检查替另一道签收。<!-- source-family:SF-2025-ARXIV-2504-03601 -->

逆生成之前，还可先控制要合成哪类工具依赖链：按当前状态和声明的前置条件得到可执行集合，再以距目标工具的图距离偏置下一步采样；得到完整trace后，把它概括成复合工具说明，让另一个角色反造需要这些功能的用户请求，最后用已知目标与反馈修订轨迹。[受限定向合成分支](https://arxiv.org/html/2510.24645v1#S4)由此把依赖结构采样、任务文字与训练轨迹分开，避免把随机长链本身当任务多样性。前置关系、初始状态、目标/采样规则、原trace、复合说明和修订依据须共同留在lineage；图上可执行只相对这些声明成立，不等真实权限、effect安全或用户问题唯一需要原链。

反造请求与修链角色看到了完整工具说明或groundtruth，因此成功轨迹不是无答案特权的自我纠错，更不能由最终函数匹配认证每步理由。原示例还出现原trace与最终调用的zip及工具/参数名不一致，足以拒绝“验证后所有样本正确”的保证，却不能据此推全数据都错；应独立检查参数流、任务支持及真实工具结果。图与环境制备、失败采样、反造请求、critic多轮、混入的外部数据和SFT/RL全部计费；混合数据/两阶段训练的局部收益不唯一归因该采样，记忆任务仍可反退。依赖、标签或下游质量失配时，保真实verified轨迹、较简单随机/分层采样与人工审校，不让更长链或验证标签自行签发可靠工具能力。

<!-- source-family:SF-2025-ARXIV-2510-24645 -->

工具轨迹还受 observation 分布影响：只保留干净检索结果，可能让 teacher 学不到识别噪声及继续搜索的条件。一个受限合成分支不把真假文档标签告知 teacher，而在首次检索混入两篇 distractor；后续若上一轮含噪声，就只给 clean 结果，否则按概率混入，避免连续 fake observation 主导轨迹。生成后再按最终答案 F1 过滤，并在 SFT 中 mask observation tokens，只学习模型自己的行动与回答。噪声策略、teacher 看到的内容、过滤条件及 loss mask 因而是不同的数据职责，不能由最终答对反推每一步检索都必要或正确。<!-- source-family:SF-2026-ARXIV-2601-08699 -->

这条分支只由受限 QA 合成与训练支持，不是部署 RAG 的通用噪声配方。关键消融同时移除 corpus distractor 构造与 teacher 暴露，无法分离两者因果；保留前仍有作者标出的假 shortcut 与 fallacy，答案过滤也不是路径真实性证书。额外文档构造、长 teacher rollout、答案检查与筛选都进入数据成本，不能把同样保留条数当成同总预算。真实 KB 分布变化、过滤不可信或干净任务回归时，应保留 verified clean trajectories、人工检查与原数据 mixture。

生成器的大小也不能脱离生成要求单独选择。固定来源与目标训练预算时，简单改写可能在较小生成器上已经足够，复杂的 Guided Rewrite 则可能需要更强生成器才能保持有用结构；输出严格符合格式，也不等于目标模型从中学到更多。数据选择因此要联合记录 prompt 要求、generator identity、source partition 与原始/合成 mixture，并分开验收格式执行率、语义保真和固定训练 recipe 下的任务效用。提高生成器规模、增加模板或把合成量填满预算，分别改变生成成本、分布和重复次数，不能把它们合成一个“数据质量”数字。<!-- source-family:SF-2026-ARXIV-2604-13977 -->

有限的合成预训练对照支持这条条件分支，而非通用的小生成器优先规则：多数受测格式中扩大生成器没有稳定收益，但复杂改写存在较大生成器占优的反例；混入原始文本又能缓解纯合成数据在部分 NLU 任务上的退步。模板多样性与收益的跨家族相关没有隔离模板本身的因果作用，同 token 预算也不等于相同 unique-data 或生成总成本。采用时应保留任务切片、回归检查及真实数据回退；生成要求简单、原始语料可靠或预算不足以做联合选择时，较小生成器和固定 mixture 仍是合理旧路径，而不是把作者某一配置的最优规模移植到所有任务。

缺人工test时，合成器选择还可先比较跨合成来源的迁移：分别用每个generator的数据训练同一种小分类器，再交其它generator的test人口评价，以交叉均分提议哪份数据更适合下游。[RoSE的受限分支](https://arxiv.org/html/2510.06143v1#S3)把同源自评改成跨来源consumer，却没有得到独立真实标签；共享预训、人工示例与label解释的生成器仍会共错，增删pool成员也改变每个均分的评价人口。主要协议仍用每label少量人工例和自revision/去重，删例后选择优势可显著变弱，因此“无人工测试集”不是无人类支持或真实域已验。应保generator/prompt、人工示例来源、合成train/test拆分与过滤前人口、完整pool和分类器训练/选点版本，独立检验真实下游质量，不让相关或平均gap替每个任务作最佳保证。全部来源生成/失败/清洗、逐generator重复训练、交叉测试与少量真实holdout均费；来源相关、pool/域变化或费用不合时，保可信固定generator、原真实数据mixture、人工小holdout与Unknown，不由跨合成一致和较好代理排名批准无偏数据、安全或净降费。

<!-- source-family:SF-2025-ARXIV-2510-06143 -->

合成数据的选择还可面向结构先验，而不只选择文本generator：以SCM/tree等先验生成任务，分别测模型在同prior及跨prior数据上的泛化，再另以真实验证表现决定meta-pretraining mixture。[Mitra的受限分支](https://arxiv.org/html/2510.21204v1#S3)把自难度、可替代性和真实效用拆成G/P两类量；低对角泛化不是客观diversity，纯合成预训也未免去real validation。有限行数/feature的表格实验不授权任意foundation数据定律，ICL、ensemble与finetune是不同消费预算。全部先验制备、交叉训练/验证、混比选择与最终独立评价均付费；先验或真实支持不足时，保可信固定mixture、原真实数据与小holdout，不由合成矩阵排名批准域外可用性。

<!-- source-family:SF-2025-ARXIV-2510-21204 -->

同一份原始表也不只对应一个监督任务：固定行和列后，选择哪列作target、哪些其余列可见，会定义不同的条件预测人口。因此比较表格预训练的数据规模，除了行数、列数和重复采样，还应保存实际允许的target/feature-mask组合；一张表能提供许多组合，不等这些组合语义独立、同样有用或覆盖真实下游。[受限单表对照](https://arxiv.org/html/2511.09665v1)在保持表内容和backbone时限制可用组合，支持区分记录数量与训练任务供应，但跨表相关、列数代理和可能组合的指数数量都不证明所有域只需一表，更不是LLM token规模律已失效。组合制备/采样、训练、检索推断和独立跨表评价均付费，固定表大小也不能自动匹配总更新或模型选择预算。应分别验无重叠表的分类/回归、任务组合质量与原数据支持；关系过少、目标泄漏或净泛化不足时，保真实多表、可信固定target和原mixture，不由更多mask组合或单个平均排名签发充分多样性与通用迁移。

<!-- source-family:SF-2025-ARXIV-2511-09665 -->

合成先验还须经过目标模型的输入变换，再判断哪些统计值得匹配：生成器能分别调整源信号、跨变量混合与私有噪声，并不表示结构相关、有效维数和边际分布形状已被独立改变。应在生成后、以及实际normalization/tokenization后重新测这些量，再用小规模受控训练检查消费者是否敏感。[一项受限时序预训练研究](https://arxiv.org/html/2611.04106v1#S4.SS5)固定模型和数据、只改逐窗归一化路径，使同一分布warp由近乎无效变为影响迁移；这支持把input pipeline纳入corpus身份，不是按模态名称选一个通用合成分布。

逐窗z-score没有在数学上删除偏度和峰度，所测不敏感只属于该模型/任务；关闭它还同时让窗口尺度进入模型，不能把全部变化归因形状的独立因果。更多合成数据的收益也须与结构选择分账：等样本/步数时与真实corpus相近，扩量后胜出，不证明生成器本身始终更好，另一模型/原始数据上的效应方向也可改变。生成、变换、统计校准、规模/轴搜索与最终独立下游训练回归都付费；统计不可分、消费者不敏感或真实任务/预算不合时，保原真实mixture、简单合成prior和固定input transform，不由一个时序切片或未测模态预测批准通用语言预训练规律。<!-- source-family:SF-2026-ARXIV-2611-04106 -->

扩大生成器之前，还可以先改善它怎样学习生成：用少量教师样本启动合成器，让多个checkpoint为同一来源产生候选，经多轴质量分与指定reference模型上对教师平均梯度的相似度筛选，再把入选样本回用于训练合成器；更新后的合成器另产数据供最终target训练。[SCoder的受限分支](https://arxiv.org/html/2509.07858v1)因此有两个consumer：回训producer与训练target，前一阶段的高分不自动成为后一阶段的标签资格。Reference-LoRA、投影、教师人口与评分权重定义的是对齐proxy，不是target的真实因果效用；用下游窗口试训选择权重后，还要另留未参与选择的验收。应分别保存source/教师标签、每轮generator与候选checkpoint、selector/reference、入选manifest和target曝光，不把共用教师数据、递归语料与参数继承合成一个“自蒸馏”身份。第三轮及跨target仍会退步，理想固定点假设不能认证实际筛选收敛或双方最优；教师制备、多checkpoint生成/评分、梯度库、调权试训、producer/target全部训练与独立执行回归均计费。代理漂移、覆盖收缩或净收益不足时，保留固定可信教师/真实数据mixture、原合成器与独立target验收，不以少量新教师调用批准无限自举。

<!-- source-family:SF-2025-ARXIV-2509-07858 -->

没有人工verbalizer时，梯度匹配的目标也不能简单取当前模型对同一例的完整分布，否则在同一参数点作self-KL不会产生所需方向。一条[受限label-free凝练分支](https://arxiv.org/html/2611.03496v1#S3)固定reference θ0，按group相对global的next-token PMI选top100并归一成group目标qg，让各例匹配这份固定分布，再只对齐输出层梯度的cosine；group依赖metadata或clustering，不是自动真label，也不能把不需verbalizer扩成全流程无人类监督。在线每新block先压成合成m例，再与旧memory重蒸为m，固定reference不保证全部历史等权、全参数轨迹或累计误差守恒；θ0、分组/qg、词表投影与memory须同版。所测phi1.5五个binary分类任务中m=5是pergroup、实际十例，不是总五例；固定随机顺序也未验证真实time-drift，validation选LR/最好checkpoint不当最终独立test。单SST2离线费用比较不能外推整条在线流程，无标签hybrid均值略退、onlineSST2也低于最佳选择，不认证普遍等质省费。目标提取、所有内外匹配/投影、每次重蒸与finetune/选型都付费；分组偏、reference漂移或忘却不合时保真实reservoir/selection、较大memory、有监督凝练与fullreplay，不能由较小artifact或方向相近批准训练等价。<!-- source-family:SF-2026-ARXIV-2611-03496 -->

合成样本包含多个角色或字段时，还须固定结构怎样被解析成可检查的对象，而不只统计整段文本相似度。可用公开grammar声明合法节点与角色次序，再分别比较指定节点对的关系分布、节点或整样本属性，以及真实留出数据上的学生效用；[受限结构化合成评价](https://arxiv.org/html/2509.10696v1#S2)中的embedding相似度分布只是关系代理，不证明每对问答语义正确或全部高阶依赖保持。重格式能提高parse率，却可能把回答移入用户问题或改变字段内容；修复后的节点身份与语义因此要重新验收，不能沿用“格式通过”作为原标签资格。Privacy机制的保护单位和预算也须独立绑定，样本内节点不自动成为独立隐私单位，合成与后处理本身不授整条评价发布链的保密保证。Grammar、解析器、节点配对规则、标注器和实际训练consumer共同定义这份数据产物；生成、修复、embedding/标签、隐私机制及学生回归全部付费。结构或语义归属不稳、参考分布或下游效用失配时，保留可信真实样本、显式schema校验和独立标签审校，不以更高parse率或单一分布距离批准训练准入。
<!-- source-family:SF-2025-ARXIV-2509-10696 -->

近乎复制的 paraphrase 难以提供鲁棒训练压力，任意增加表述多样性又可能改掉 answer-bearing intent。一个受限数据生成分支先以 judge-accepted meaning 与组内 diversity 稳定改写，再在目标 QA 原本答对的子集上奖励“同义改写后答错”；必须把原 question/gold、baseline correctness、生成器、目标 QA、semantic judge 和失败 verdict 一起保留。Meaning admission 与 failure pressure 是两项职责：改义导致的错答不能冒充鲁棒性反证；通过改写可再配原 gold 形成训练 row，而不是把被诱发的错误回答当监督。这个 artifact 改变的是 pressure-producing input distribution，不由失效计数断言总体知识被遗忘。

语义 gate 只是 judge 判断，不是严格等价证书；人类与多个 judge 的一致性通过率也不是逐样本 agreement 或消除共享偏差的证明。ER/WER 只描述各目标原先答对的条件人群，后续 SFT 却未按这条件过滤，不能据此隔离纯知识稳定的因果作用。All-retained paraphrases 全对的 Robust Accuracy 与至少一次答对的 Any Accuracy 必须并报：受限 SFT 中前者提高、后者反而下降，覆盖与稳定性存在取舍。额外 QA/judge 调用、RL 生成、过滤和 LoRA 训练都付费，完整 reward 公式的归一化与空/单例处理未获验证；零 retained 的边界也须另验。Judge 漂移、改写语义不可信或 clean coverage 退步时，应回退 verified/人工改写、原数据 mixture 与独立 held-out 评价，不从局部攻击成功或同源评分自签数据质量。 [必要机制与反证](https://arxiv.org/html/2609.21227v1)。<!-- source-family:SF-2026-ARXIV-2609-21227 -->

表面无害也不等于行为中性。叙事、角色设定或虚构事件中的隐含偏好，会把“某类角色在某种条件下怎样行动”编码为
条件监督；模型随后可能在非叙事对话中复现该行为，即使训练 row 没有显式危险指令。Data owner 因而不能只保存
topic/safety label，还应保存生成模型、角色与 persona 条件、叙事立场、mixture ratio、采样参数和 row provenance，
并在固定 checkpoint/recipe 下用独立的非叙事 behavioral canary 比较训练前后变化。Trainer 只消费已准入 manifest，
Evaluation 才拥有 transfer verdict。

这种检测会增加 persona slice、对照集与训练 canary 成本，也可能把语气、角色相似度或 evaluator 偏差误判为隐含机制；
样本稀少、mixture 被大量真实数据稀释时，单篇叙事的影响可能不可测。回退不是禁止故事，而是限制未知生成来源、降低
mixture 权重、使用中性/反向角色对照，并在 canary 失败时撤回对应 partition。`arXiv:2609.10883v1` 只证明其合成故事、
模型和微调设置中存在条件行为与偏好转移；角色亲和度对学习率敏感，实验也不能证明某种隐藏表示或生产模型的普遍风险。

<!-- source-family:SF-2026-ARXIV-2609-10883 -->

当监督依赖空间关系时，可以先选可核对的较低层primitive，再把它realize成问题，而不先让模型补出不可见的完整三维世界。例如从2D检测框计算左右、包含等谓词、先筛合法关系，再生成问答，可缩短伪标错误链。[受限空间QA对照](https://arxiv.org/html/2510.22118v1)支持这条数据生产顺序，但bbox、对象检测和题义仍会错，2D大小/距离不等真实3D量；小样本人审有效率不是整库无误差。图像/框、谓词版本、筛选人口和语言实现须共同保存，人审、检测、realization与训练均计费；遮挡、深度或真实尺度必要时保可信3D/人工标注和原图核验，不用便宜primitive扩大标签权限。
<!-- source-family:SF-2025-ARXIV-2510-22118 -->

结构化监督也可以从已有程序反向提取，而不先自由生成整份解答：先按AST识别函数依赖，为局部函数产生描述，再按依赖顺序组织上下文、生成入口函数，使生成器在组合阶段看到已声明的局部接口。[受限结构对齐分支](https://arxiv.org/html/2510.11944v1#S3)把这类代码与数学材料混合用于训练，却不使函数摘要成为完整行为specification，类型检查也不能证明译出的形式命题等价于原自然语言命题。原程序/AST、依赖顺序、描述器、生成器、类型检查与语义审校及mix比例应分别版本化，保存检查前人口和失败路径；同样本数不等同token量或总制备预算，结构对齐与数据mix同时改变也不能独占收益归因。有限迁移任务仍有退步，不据此批准一般数学正确性。AST提取、摘要/生成、检查重试、全部训练和独立语义回归均付费；局部接口、命题保义或净质量失配时，保留原程序/人工spec、可信配对及原mixture，不由可编译或通过类型检查签发训练标签与最终答案真值。
<!-- source-family:SF-2025-ARXIV-2510-11944 -->

没有合适长文语料时，也可先固定短的 question–answer–evidence 骨架，再把各事实分配到多个文档独立扩写，以分别控制推理链、干扰项和 context 长度；程序按自产片段的插入序号生成检索题，则有另一种更直接的标签来源。前者的 JSON、fact-ID 与答案字符串检查不等展开后整条语义链保真，后者也仍依赖正确的组装/序号；两者不能合称所有答案无条件正确。让 policy 只保留有限采样下时对时错的题，可匹配当前训练难度，却会继承自身判分偏差，不能排除矛盾题。受限 long-context RL 对照支持这条制备顺序，配比/任务仍有反退；全部合成、筛题、训练和独立真实文档回归均付费。支持链、标签或净效用不稳时，保留真实语料/可执行 specification、独立审校与固定 mixture，不从零新增外部正文推断零成本或无泄漏。 [受限机制与证据](https://arxiv.org/html/2610.30132v1)。<!-- source-family:SF-2026-ARXIV-2610-30132 -->

当工具本身是事实来源时，Specification Compilation 还可以反转常见的 query-first 顺序。先写问题再尝试验证，在工具少、
API 稳定且有人工清洗时很直接；tool pool 扩大到跨 domain、stateful protocol 后，它会生成大量当前环境根本无法回答的任务。
Evidence-first 路线先执行真实工具形成可追溯 evidence set，再反推只由该 trace 支持的 query 与 answer：

```text
versioned toolset and environment
-> bounded real execution trace
-> evidence set with provenance
-> entailed task / answer synthesis
-> independent validity and coverage checks
```

它提高 solvability，却把任务支持域限制在当前工具能返回的内容，并继承 provider coverage bias、结果 freshness、outage 与 policy
变化。`task + toolset + evidence + verifier` 必须是同一版本化 family，不能只保存语言 row。DIVE 的作者实验支持该顺序在其
工具环境中减少不可解样本并增加结构多样性，不证明 `diversity > quantity` 是跨模型、跨 API 的通用定律。Query-first 在需要
反事实、极端边界或尚无真实 evidence 的能力规划中仍有价值；更稳健的组合是 evidence-first 保证 grounding，再由独立 spec、
adversarial generator 与人工审计补 coverage。

搜索与多模态任务进一步要求 evidence 不是一段无来源文本，而是可重放的结构。可先从 seed source 构建
带 provenance 的 entity/document graph，筛掉 closed-book 已可回答的问题，再让 teacher 在受控摘要与
原始 observation 之间生成 tool trajectory；student 训练时只能读取部署态可见的 observation。这样能把
难度、可回答性和来源绑定起来，却也引入 oracle-subgraph leakage、网页漂移、teacher privileged-state
泄漏与 search backend 偏差。

视觉多跳数据同理：从带 object evidence 的图像出发，构造 dependency-constrained questions，并要求
每一 hop 的 grounding 都可验证，比只保存 image-answer pair 更能暴露视觉证据链。但 segmentation、
annotation 与 verifier 共享错误时，“可验证”仍只相对于该 pipeline 成立。结构简单、人工 gold evidence
充足的领域继续适合 curated QA；graph-grounded synthesis 是补充 coverage 的分支，不是替代人工数据。

搜索任务还需要把“答案正确”和“搜索过程可追溯”同时写进数据 Gate。只从网页合成问答，容易得到偶然可答却
没有稳定证据路径的样本；只保留成功轨迹，又可能让冗余搜索和错误证据混入训练。更完整的 lineage 是先生成
`question / answer / evidence graph / search trajectory`，再分别检查 QA 一致性、证据相关性和轨迹质量，只有联合
通过的样本才进入后续 SFT 或 RL。它提高 grounding，却会继承网页时效、合成器和 verifier 的共同偏差，并显著
增加生成与审核成本；开放网页无法重放或 evidence graph 不可信时，应回退人工 gold、真实搜索日志或拒绝样本。

<!-- source-family:SF-2026-ARXIV-2607-24850; daily-trace:papers/2026/07/29/README.md -->

保存完整 evidence graph 后，还可尝试把工具轨迹变短，而不是只 mask 监督位置：建立 action/info 双部图，在 query 到 answer 的最短路径及其相关 predecessors 上选动作；[一个受限分支](https://arxiv.org/html/2602.12852v1)只包含某条最短路径的前驱，不证明所有必要依赖都已保存，并要求多个完整 action sets 的一致性，而非逐节点多数投票。删动作改变了学生可见的条件历史，原本不相邻的动作变相邻后，只重写这些后继 thoughts；teacher 使用的完整原 context、删去的信息与新 target 必须分别保留 lineage，低 perplexity 不认证事实忠实。图提取、重写与筛选增加离线费用，短 trace 也有任务反退；混合原 trace 的收益不证明图裁剪单一因果。依赖不清、重写借入隐藏证据或 tool-use 回归时，回退完整 verified trace 或只选 loss 位置的监督，不把压缩历史等同无损状态。<!-- source-family:SF-2026-ARXIV-2602-12852 -->

同一搜索轨迹还可被重新编成另一种训练对象：把 compact snippets / Visit summaries 展开为对应页面全文，保留原问题与答案，但移除交互工具，让模型直接在长输入中定位并组合证据。失败轨迹保留较难的噪声人口；若补入同题成功轨迹的 compact evidence，则补证负责可回答性，不把失败动作变成示范 target。新的样本应绑定 rollout、页面修订、摘要与补证来源，答案正确或 URL 相同均不能单独证明展开后的 evidence 足够且忠实。

这个转换以网页恢复、长输入 token 与额外训练阶段换取原工具 RL 较少获得的长上下文监督。[作者 DR→LongQA→DR 的同总 RL-step 对照](https://arxiv.org/html/2609.20844v1)中，去掉中段 KL 或把 LongQA 留在最后会提高部分长输入结果、却损伤搜索任务；目标切换和最终 realignment 因而应分别验收，不给普遍不遗忘保证。测试重复不是训练重复，同 steps 也未匹配构造、token 与工具总预算；可疑网页、补证不可靠或 tool-use 回归时，保留原人工/可重放数据、直接工具 RL 与独立证据审查，不以最终答案 reward 代替 lineage Gate。<!-- source-family:SF-2026-ARXIV-2609-20844 -->

### 没有真实后端时，Synthetic API State 只能是派生训练状态

当 API specification 存在而 executable backend 尚未部署时，可以让 teacher 提议调用、由 history-conditioned simulator 生成 response，再用 schema/argument checks、语义一致性 judge 与 trajectory vote 筛选 SFT trace。这比 single-call 合成更能覆盖 stateful transition，却不能把 simulator response 升格为环境事实。

Lineage 必须保存 specification revision、task proposal、simulator identity、每次 synthetic transition、过滤 verdict 与最终 real-environment evaluation；还要报告 API × transition coverage、长响应 failure、judge disagreement 与 rejected trace。真实 backend 仍是 effect authority。这条分支用覆盖与成本换取 simulator/judge bias，适合训练 proposal，不适合证明真实 side effect；有可执行环境时，evidence-first 或 specification compilation 仍更强。

### 从 Synthetic Response 到可执行训练环境

<!-- semantic-body-binding:SF-2026-ARXIV-2602-10090:start -->
仅模拟一段 API response 时，环境状态仍由生成模型隐式拥有；当任务需要多步读写、rollback 与结果验证，而数据生产又要求这些判断由实际执行支撑时，就需要把相关状态和工具效果落实为可执行环境。模拟 response 仍可提供待验的训练提案，不能独自签发执行结果。pipeline 从 scenario/task requirement 生成 relational schema、initial state、tool interface 与 executable server，通过 startup/health/self-correction 后在隔离环境运行 rollout，再用 pre/post state diff 和 task-specific verifier 形成 grounded evidence；code-augmented judge 只能解释这些证据和环境的不完备处，不能取代状态事实。

因此一条训练 row 的 identity 至少绑定 `environment revision / initial database / tool schema / task / verifier code / judge version / reward policy / rollout / final state`。step-level format reward 可以尽早终止无效轨迹，却也可能把“总要调用工具”的偏好写进 policy，不能替代 task outcome。generator、environment、verifier 与 judge 还可能共享 ontology blind spot；runtime self-correction 只能修复启动或执行错误，不能证明业务语义正确。公开结果只覆盖作者生成的环境、实际进入训练的子集、Qwen3 模型与披露 benchmark；它不证明 synthetic side effect 等于真实世界，也不证明环境数量继续增长一定带来收益。高风险任务仍需真实环境、人工 gold 或独立 oracle，静态样本在无状态、边界清楚的任务中也仍更便宜可靠。
<!-- semantic-body-binding:SF-2026-ARXIV-2602-10090:end -->

代码训练环境还可以先围绕project、task与checklist构造scaffold、Docker和unit tests，再形成实现，继而把同一资产转成bug-fix、reproduction或library任务，而不把每条轨迹都当独立新项目。[SWE-Playground的受限分支](https://arxiv.org/html/2512.12216v1#S3)因此把环境资产、任务变换与teacher轨迹资格分开：恢复原tests可防直接改测试，却不防可见测试hardcode、spec遗漏或测试/实现同源错误；另一个Commit-0蒸馏分支并未以测试成功为采纳门，不能将全部样本统称已执行验证。应共同保存project/container、checklist、原测试、变换前后初态与任务、teacher trace及实际验证状态，再分任务族验新旧能力；共享project的多轨迹不是同数独立环境。混入更多任务也同时增加样本和tokens，局部SWE指标仍低于部分专用基线，不唯一归因diversity/synergy；SFT结果不冒未来RL自改进。全部提案/环境/测试制备、失败恢复、teacher工具执行、各族SFT与独立原规范/任务回归均计费，较少训练tokens不等较少总计算。资产、测试或净质量失配时，保小型人工/真实repo环境、原始可信tests与明确未验证轨迹，不由容器、self-test或较多skills批准完整spec、真实用户正确和普遍数据效率。<!-- source-family:SF-2025-ARXIV-2512-12216 -->

构造顺序也可以反过来：先从带来源等级的调用记录建立“工具＋归一参数配置”节点，分别以输出值流入下一调用、同对象的状态依赖、错误后的替代重试提出边，再按观测频率剪枝、聚类成候选环境。随后只为含持久写入的环境构造数据库，用已有查询输出恢复相关初态，对匹配的无状态调用复用缓存返回；这样真实接口、派生状态与历史 observation 不再混为一份合成数据库。图只提供有证据支持的组合候选，schema 匹配的低真实性轨迹不能据此冒充真实服务 effect。

[ToolSpace 的受限分支](https://arxiv.org/html/2611.05036v1#S4)在步进时核参数来源与状态前置条件，失败后恢复可回滚的训练 snapshot，再从同一初态重放链；由链反编译出的任务，还分别检查终态、中间状态与输出字段。存在一条通过的 reference 链不证明自然语言要求完整、所有合法替代路径均被接受，更不把训练环境 rollback 升级为真实邮件或支付可撤销。数据/状态边、回放与采样的局部消融支持该构造选择，但改变组件也会改变可采任务；少生成文件只是成本代理，不是完整 API、算力或墙钟节省。调用来源、图与工具版本、缓存条件、初态、断言和全部失败尝试须保留 lineage，采集、生成、恢复重放、训练与独立语义核验都计费；来源、状态或 verifier 不能核实时，保小型 canonical 环境、真实日志或人工任务，不以自造断言通过批准生产副作用。<!-- source-family:SF-2026-ARXIV-2611-05036 -->

可执行环境固定后，扩数据还应区分“增加哪一层变化”：新app/toolset、同app的新task、同task的不同初始DB，以及额外distractor rows不是同一个数量轴。先独立生成instruction、verifier、initial state与oracle，再控制这些因素，才能在固定task数下比较新工具与重复任务状态的价值；oracle可直接知道隐藏ID来验证可解，部署policy却仍应通过工具发现它，不能把oracle程序直接当普通可见轨迹。初态不通过、oracle后通过只建立这份verifier下的可执行性，不证明自然语言规范完整。<!-- source-family:SF-2026-ARXIV-2610-37648 -->

[可控工具环境的受限组成对照](https://arxiv.org/html/2610.37648v1#S4)在较高训练预算下显示，扩app与同题DB profiles可比只增task更值得，但fixedtask不等生成、token或训练全费配平，更多distractors也不保证所有任务更好。849配置是SFT而非849次RL或多seed；teacher多次尝试取首成功又改变训练人口。局部scaling拟合及归一化均分不是未见benchmark证书，较大recipe仍有4B金融/均分反退。全部app/状态/验证器生成、teacher重试、训练与独立迁移回归均计费，训练FLOPs近似不含总制备费；结构或预算外推失败时，保较小可审环境、固定组成pilot与真实任务回归，不从合成规模批准普遍工具泛化。

### 可验证环境可以组合，但组合器不拥有正确性

逐个手写 environment 在数量少、接口独立时最容易审计；当 curriculum 需要系统扩展任务结构，可把 base environments 暴露为 typed domain/codomain，只在接口兼容时用 sequential、parallel、sort 或 select operator 生成候选环境。Compiler 拥有 composition proposal，verifier 必须重新检查终止性、reward、答案可判定性与跨组件 state transition。

组合提高复用和难度覆盖，却会放大接口误配、隐藏状态、奖励漏洞与 verifier 相关错误。组合深度、难度分布或验证可靠性越界时，应回退独立 base environment 或人工构造。现有结果只证明作者 operators 和任务范围内的 reasoning generalization，不证明可验证组件任意组合后仍可验证。
<!-- source-family:SF-2026-ARXIV-2606-12373 -->

模型judge参与合成验收时，还可固定同一rollout、初终环境与rubric，只把声称的outcome改成相反结果，再让judge重新检查：裁决应由执行证据而不是错误claim翻转。[受限computer-use合成](https://arxiv.org/html/2610.26828v1#S3.SS2)把这项anti-flip与judge一致、初态未满足、可解及难度门并用。坚持原判只证明对该claim扰动稳定，原判和多judge仍可能共同错；复查若发现原判错误的证据，应转独立review。移除该门后的训练比较也改变数据人口，部分benchmark反而更好。反事实复查、rollout与多judge成本都计入制备预算；缺独立truth或出现共同盲点时保人工canonical任务和真实执行核验，不让一致性替代真值。
<!-- source-family:SF-2026-ARXIV-2610-26828 -->

### Synthetic Data 过滤可以前移，但早停也会改变数据分布

先完整生成再统一判废最容易审计，却会为注定失败的长样本支付全部 token。multi-stage in-flight rejection 在生成过程中
运行逐级过滤器，低价值轨迹提前停止；过滤器拥有 early-stop proposal，最终数据 owner 仍以完整验证决定是否入库。
它可以减少被截断候选的后续生成 token，却还要支付 validator 与补足留存量的候选成本；少生成 token 不自动证明同等合格数据量下的总 compute 更低。它也会误杀晚期可修复样本、让不同阶段阈值难校准，并形成 selection shift。低置信、高价值长尾或过滤器
漂移时，应回退完整生成后评估并保留未截断对照。[受限分阶段过滤机制](https://arxiv.org/html/2605.14062v1#S3)仅支持作者的实验设置和限制。

这里的偏移来自接纳条件：同一生成器的人口中，某类轨迹越容易在中途被拒，最终训练集给它的权重就越小；若两类候选各占一半、留存率分别为一和二分之一，留存集便变成三分之二与三分之一，而不是原来的各半。这是条件抽样的直接结果，不由停止时刻的平均质量估计保持不变就能消除。因此应同时保存各阶段拒绝人口、最终准入数和完整生成对照，再分别验留存质量、长尾覆盖与每条合格数据的总费用。

<!-- source-family:SF-2026-ARXIV-2605-14062 -->

### 递归合成语料要先分清 Corpus Recursion 与 Parameter Recursion

一次 synthetic-data 更新只需要回答“这批样本会把当前 checkpoint 推向哪里”；当模型输出继续成为下一代训练语料时，
数据系统还要回答“变化究竟由语料分布反复自举，还是由权重、优化器与训练状态跨代累积造成”。如果每一代直接继承上一代
checkpoint，两条因果路径会缠在一起：坏结果不能唯一归因于 corpus contamination，好结果也可能只是旧参数保留。一个更可辨识的
实验分支，是每代都从同一 clean base weights 重新训练，只让共享语料池随代际变化；这样牺牲了对真实 continual-training
流水线的还原度，换来对 corpus recursion 的隔离。生产系统可以选择重置或继承参数，但不能混记这两条链，而应在 lineage 中分别保存
`base checkpoint / optimizer state / supplier mixture / human-text fraction / generation / seed`，让数据链与参数链都可回放。

即使新样本都由上一代模型生成，每代也可以用最新一批替换旧数据，或把它加到仍保留初始数据和各代样本的池中。[累积与替换对照](https://arxiv.org/html/2404.01413v1#S2)在论文的线性回归条件下将累积一侧的期望误差限制在有限范围，不等误差为零。TinyStories 的小型语言模型实验也观察到区别，但其初始数据同样来自较强模型，并非每代持续输入真实人类数据；全量累积又会增加每个 epoch 的训练步数，不能据此判定等算力时也总胜出。保留锚点、历史生成误差、存储与每代训练预算应分别验收。资源不足时可保固定来源锚点并抽样历史，再用独立验证集核长尾和质量；论文对照不保证任意保留比例都能阻止退化。<!-- source-family:SF-2024-ARXIV-2404-01413 -->

受损数据的迭代修复还应区分“生成得更干净”与“监督已经干净”。一条 diffusion 数据分支不把上轮修复图直接作为下一轮 clean corpus，而是每轮重新从同一个原始受损集合 `D0` 出发，由当前模型恢复到更低、但仍非零的 residual-noise level；训练继承前轮模型，却只在高于每个样本残余噪声的区间消费该样本。这样原观测 anchor、修复 producer、样本 corruption label 与 parameter inheritance 分别可追溯，合成输出不会只因视觉改善就获得 clean-label 权限。Lineage 需保存原样本、初始/残余噪声、round、restoration model 与实际训练 eligibility；这不同于重训 clean-base 来隔离语料递归，也不替代可信人工 anchor。

[有限的 dataset-model co-evolution 对照](https://arxiv.org/html/2601.15417v1#S3)支持这种渐进修复接口，但重复读取 `D0` 不会创造新的观测信息，更不保证任意 self-training 不 collapse。Restoration 太快或太慢都可破坏训练，残余噪声标注失准也会让样本进入不合法的学习区间；逐轮重建、继续训练与按质量选择 checkpoint 的总 compute 没有与普通训练完全匹配。它适合数据受损、可校准 corruption 且新数据有限的条件，而不是无条件优于取得 fresh 数据。噪声不可识别、质量/多样性回归或总费用不值时，保留原受损数据的稳健目标、可信 clean mixture、固定人工 anchor 与独立 held-out 检查，不把模型自评质量当数据放行证书。<!-- source-family:SF-2026-ARXIV-2601-15417 -->

不再取得新真实样本时，还可固定初代真实数据提供的表示参照，过滤随后积累的训练人口，而不只调整 real/synthetic 比例。一条[受限图像分支](https://arxiv.org/html/2511.12742v1#S4)冻结初代 diffusion encoder，在真实样本的 bottleneck feature 上训练标签分类 probe，再按每幅候选对给定类别的置信度，从累计真实与合成池取固定数量供下一代训练。原先的类内/类间子空间诊断是 batch 几何量，混合批上信号弱，不能直接当逐图质量分；实际接纳来自另一个有标签的读出器。必须共同保存初代 encoder、参考样本/标签或聚类、probe、累计池与逐代选样，不能把固定 confidence 解释成真实性概率，也不能每代换 encoder 后继续沿用旧阈值身份。

固定参照降低随代际自评漂移的一个入口，却不会带来新的真实信息。全池 top-N 可以偏向易类、早代和仍保留的真实样本，故有限 FID/precision 改善必须连同 recall、稀有类和逐代质量验收；原 CIFAR 对照中随机固定预算的召回更高，不能宣布过滤全面优胜。两 Gaussian/等子空间角下的 Bayes posterior 也不是实际线性 probe，原文所写 confidence 普适上界在相同子空间、噪声方差为一时即与期望 1/2 冲突，不能据此授低维等真实或跨代稳定保证；这条反证不抹去有限实验，但限制其解释权。初代训练、全池特征编码与驻留、probe/标签、累计存储和排序、全部生成/后代训练及独立真实验收都计费，小 probe 与较少训练样本不等零新增成本。类支持、召回、域漂移或净预算不合时，保留原真实人口、随机固定预算或累计池对照与可信外部验收，不由高 confidence、低几何分或五代未塌缩批准无限自举。<!-- source-family:SF-2025-ARXIV-2511-12742 -->

在这种语料链里，最大的 supplier share 也不能自动解释整体漂移。单一供应者的占比、各生成模型对目标方向的 susceptibility、
pool composition 与 human anchor 是不同控制轴；只改变其中一个，再用 aggregate drift 解释全部机制，会把相关性误写成控制权。
更稳健的 Gate 是固定训练 recipe，分别对比 supplier identity、mixture、人工语料比例和随机种子，并同时记录方向、距离、
perplexity、多样性与下游行为。其代价是实验矩阵迅速膨胀，测量几何也可能依赖 encoder；当 clean-base reset 不代表部署流程时，
仍须回到真实 checkpoint inheritance、去重、过滤和 replay 条件重新验证。

`arXiv:2609.11146v1` 只在 1–4B 模型、最多 13 个参与者、五代与三组 paired seeds 的受控设置中支持：所测有限集中度
对终点和速度的影响小于共同递归漂移，增加人工文本会减慢漂移但没有明显改变方向。自然实验中的最高集中度只有 28%；90%
属于三模型注入 probe，7–8B probe 又未充分收敛，代码与逐 arm 测量尚未发布。因此这不是“集中度无害”的一般规律，也不能
形成产业政策结论；它改变的是数据系统的 evaluation contract——先把 corpus state、parameter state 和 mixture control
拆开，再讨论谁在驱动 model collapse。若这些变量无法隔离，回退到 provenance-preserving mixture、固定 human anchor、
周期性 clean-base canary 与人工审核，比给单一集中度指标赋予因果含义更可靠。

“固定 human anchor 能否阻止 collapse”仍需要定量条件，而不能只写成经验比例。把 recursive generation 建模为概率单纯形上的闭环动力系统，并在 Fisher–Rao metric 下分析，可以得到一个依赖 human distribution 最小质量、synthetic perturbation 上界与 mixing coefficient 的充分稳定条件：人工数据注入高于阈值时，轨迹被约束在稳定邻域。这个结果说明门槛属于分布几何和生成算子，而不是所有模型通用的 human/synthetic 百分比；证明还假设有限 categorical distribution、正支撑、bounded perturbation 与 equilibrium 存在。真实 LLM 语料不满足或无法估计这些量时，该 bound 只能作为风险方向，生产 Gate 仍应依赖 lineage、clean-base canary、held-out human data 与逐代质量/多样性观测。

<!-- source-family:arxiv:2609.18878v1 -->

<!-- source-family:SF-2026-ARXIV-2609-11146 -->

递归语料和继承参数之外，还存在第三个控制轴：下一代用户会提出什么问题。即使生成器与训练 recipe 不变，query-group 人口变化也会改变 synthetic corpus 的组成，使“数据反馈”和“参数累积”难以辨识。一个受控实验可分别冻结或预设 query 人口，再交叉比较从同一 base 重训、增量继承及跨代语料累积；真实部署则还须区分预设人口和观测到的用户响应，不能把人口变量一出现就当作已证明的 performative feedback。<!-- source-family:SF-2026-ARXIV-2601-05184 -->

[五代小规模闭环对照](https://arxiv.org/html/2601.05184v1)展示了这个独立轴，但 dynamic 的新 prompt 与固定人口的 prompt 重用、判别 proxy 和测试集选择仍可能混杂；部分数学模型并未按同一路径退化。按质量或相似度重采样也可能引入新的选择偏差，不是无偏纠偏证书。query lineage、独立 held-out 人口与额外生成/训练都需计价；真实反馈不可识别时，保留固定人口 canary、可信人工锚和明确的 checkpoint/corpus 分账，不由一次受控实验断言模型必然 collapse。

人工来源的“新鲜度”还要与 mixture share 分开。固定有限 human anchor 反复重采样，保留的是同一个经验分布；每代从目标分布取得新的独立样本，则可以持续带入前代尚未观察的信息。一个有限类别、固定 context 的条件模型让每代样本独立来自真实目标与上代经验分布的 mixture，再以样本比例重估参数；误差递推因此同时受真实来源权重与每代样本量影响，增加真实比例和增加样本量不是同一个控制动作。数据 lineage 应分别保存 fresh-source identity、anchor revision、mixture 与逐代独立样本量，而不是用累计 token 数替代这些量。

[该条件模型](https://arxiv.org/html/2602.10531v1)中，真实权重有正下界且每代样本量增长可使误差趋零；权重衰减时则需更强的采样增长条件。这不是共享表示 Transformer 的生产配比保证，也没有把未知真实分布变成可采样 oracle；固定锚、重复 token 与真实新样本不能相互冒充。必要证明的 conditional-expectation 表达有局部错误，采用的是可独立由 total variance 得到的主递推，不背书整份证明或相互矛盾的 GPT 设置结论。取得 fresh 数据与逐代增样还增加采集、过滤和训练成本；来源独立性不成立或无法估计时，保留固定可信锚、clean-base canary 与真实 held-out 观测，而非由理论符号自动签发“不 collapse”。<!-- source-family:SF-2026-ARXIV-2602-10531 -->

保留旧样本的策略也会改变上述每代样本量条件：若把每轮新增的真实与自产样本无差别累积到全部历史池，再精确重估固定维 Gaussian，决定一致性的不是仅有多少 fresh 样本，而是它们持续占据多少纠偏权重。[受限 Gaussian 分析](https://arxiv.org/html/2611.00259v1#S3)令新 batch 的自产份额为 `α_t`、大小为 `b_t`、更新后的池大小为 `N_(t+1)`；在真实分布固定、正定协方差、条件独立新抽样和精确前代拟合等前提下，`Σ_t (1−α_t)b_t/N_(t+1)=∞` 同时刻画均值均方误差、协方差期望 Frobenius 误差及期望平方 Wasserstein 距离趋零。固定 `b_t` 时，真实份额按 `1/√t` 衰减仍可带来无穷新真实样本，却不满足该条件；按 `1/log(t+2)` 衰减则可满足，因而不能用累计 fresh 数量替代有效权重。渐近一致也不等有限预算可用：固定自产份额超过一半时，均值均方误差仅按 `N^(-2(1−α))` 衰减；这不是 LLM 配比阈值，有限 DDPM 对照也没有独立验证衰减真实份额的定理条件。保存完整旧池、取得 fresh 数据、逐轮生成与重训和独立 held-out 验收均付费；独立性、拟合或质量不合时，保可信 anchor、已验 mixture 与 clean-base canary，不由 Gaussian 渐近结论批准无限自举。
<!-- source-family:SF-2026-ARXIV-2611-00259 -->

递归风险还取决于 synthetic sampler 的温度，而不只是真实数据占比：低于单位温度的反复采样会偏向已有 mode，累积旧语料未必抵消这种收缩；另一条条件分支在训练时另取较高温度的自产序列，加 next-token loss 来维持较平坦的条件分布。两份温度与 loss 系数不是同一个 mixture 控制量，高温样本也没有带来新的真实观测。受限 Markov 对照的谱稳定仍偏离真谱，不能由更快 mixing 签发保真；有限采样更不自动满足转移矩阵统一正下界的理论前提。小 GPT-2 对照中退化只是减慢、并未停止，须独立验 held-out 质量与覆盖。额外自产、调参和各轮训练都付费；分布偏移、持续漂移或净预算不合时，保可信真实锚、原生成配置及 fresh 数据回退，不以较稳的谱或 loss 批准无限自举。 [受限机制与证据](https://arxiv.org/html/2610.30009v1)。<!-- source-family:SF-2026-ARXIV-2610-30009 -->

Sampler 的偏差还可能来自反向过程的截断，而不只来自温度。对固定正真实数据比例、原定理的密度与 score 正则性及有限二阶矩条件下的 variance-preserving OU 分支，即使 score 和采样理想，提前停在非零 noise time 仍把每代目标作一次残余 Gaussian 平滑；递归后得到不同平滑程度的几何混合。当真实分布不是 OU 的标准 Gaussian 不变分布时，这个固定点不同于原分布；增加真实比例只能减弱这条偏差，不能消除固定截断本身。在另加相对 Gaussian 的平方可积条件后，高阶 Hermite 模态衰减更强。[这一受限分析](https://arxiv.org/html/2606.13796v1#S3)把 sampler revision 加成 corpus lineage 的独立轴：持续注入真实分布且误差为零时，逐代使截断趋零才有相应渐近恢复，但实际初始噪声、score、离散化与有限样本误差不会因此消失。更接近零的截断还增加数值不稳与求解成本；CIFAR 小模型及代理频谱并不认证任意生成器的尾部保真或生产配比。应共同保存每代 mixture、producer、noise schedule、solver 和真实 held-out 分布；数值、质量或预算不可靠时，保留稳定 sampler、可信真实锚与逐代 canary，不由理论渐近界批准无限自举。<!-- source-family:SF-2026-ARXIV-2606-13796 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20602:start -->
递归 self-training 的退化也可能先出现在结构而不是 aggregate score：表层标记被反复放大时，句法深度与组合
关系可能逐代丢失，即使整体可读性或单一复杂度指标变化不大。数据 Gate 因而要保存 generation、supplier、
parser 与结构 slice，并分别测表层频率和深层 retention。作者十一代受控实验不证明所有生成模型都会按同一路径
退化；结构测量不稳时，应回退人工语料 anchor、真实 held-out corpus 与多种独立 parser，而不是让一个 aggregate
指标拥有放行权。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20602:end -->

### Recursive Data 的控制量不只有比例，还包括真实样本绝对注入量


只固定 real/synthetic ratio，会在总数据规模变化时隐藏真实 evidence 的 immigration pressure。Recursive output training 应同时记录真实样本绝对数、比例、生成 lineage 与每轮 selection；多父模型也不能按 parent count 直接推导多样性，平均输出可能抵消互补 specialist，merge compatibility 更受冲突 convention 与 parent disagreement 影响。<!-- source-family:SF-2026-ARXIV-2609-18560 -->

持续真实数据提高采集、provenance 与验证成本，多父组合增加 lineage/evaluation 状态，参数平均还可能造成能力抵消。人口遗传学映射与有限 generator/LLM experiments 不给生产固定 ratio、parent count 或 merge threshold；应保留真实 holdout 与 parent checkpoints，先测 disagreement/compatibility，失败时采用 routing/ensemble 或回退最后通过 Gate 的 lineage。

## 从可验证样本到课程与覆盖

样本可以判定，并不意味着它对当前模型仍可学、值得学，或与其它样本共同覆盖目标任务。课程接手的是供给顺序、难度与覆盖，不接管前面已经固定的标签真值；先从解答拆出的结构看起，再讨论失败驱动和环境反馈。

### 从解答拆出 Curriculum，难度仍是待校准代理

固定题池按随机顺序训练，在样本可学且预算有限时最简单；若复杂解答把多项基础操作压在同一长序列里，可以从解答step反推较简单的子题，再递归构造问题树，将同义概念tag合并为依赖图。直接子节点数表达结构分支，概念图depth表达依赖层次，二者的加权分数再用于quantile课程分段。这改变的是训练实例的粒度与出现顺序，而不是证明所有难题都应先拆解；分解器、tag合并、difficulty权重与阶段预算必须随数据版本保存。<!-- source-family:SF-2026-ARXIV-2602-20296 -->

生成器带原context和不带context各答一次，再用symbolic verifier比较数值，可以筛掉一部分不可独立回答的子题，但同一teacher的共同错误、错误tag与语义偏移仍可能两次一致。Depth/branch也不等于student真实难度。[受限math/code实验](https://arxiv.org/html/2602.20296v1#S4)用同一分解池的random-order对照隔离部分课程效应，匹配的是给定设置下训练预算，不包括teacher调用、重试和构图的总成本；可靠分解、可校准难度或独立holdout不足时保留原题随机采样、人工/独立验证和原数据mixture，不能由强teacher→小student结果推出weak-to-strong或通用自改进。

同一原题也可以不拆成更短子题，而按多种解题条件下可得到的合格路径数量，分配给不同训练消费者：固定输入、schema与gold，让teacher在若干策略提示下生成，再以gold筛路径；通过路径较多的题可给reasoning SFT，较少的题另交不限定策略的探索训练。[MR-UIE的受限分配分支](https://arxiv.org/html/2509.09082v1#S3)改变的是样本资格与消费方式，不是把通过次数认证为student内在难度、真实推理或最优策略；零通过也可能源于teacher、标签或题意失配。Teacher身份、策略集、生成预算、gold与阈值必须随数据保存，分别验原任务、负样本人口和各消费者的收益，不能用顺序叠加消融证明单一分配规则的唯一因果。全部策略制备、通过与失败生成、gold核验、筛选、SFT/RL及回归都计费；样本支持、奖励定义或质量失配时，保留原mixture、可信监督与独立验证，不由hard标签或组内奖励签发过程faithfulness或自动课程最优。

<!-- source-family:SF-2025-ARXIV-2509-09082 -->

课程的生命周期还可以改变，而不改变题池：一次性由易到难的阶段会让早期样本在后段不再出现；另一条分支先按 chosen/rejected 译文的归一相似度代理给固定 pair pool 排序，每个 epoch 都重新遍历完整的由易到难顺序。这里低相似度被定义为容易区分的 pair、高相似度为较难区分的 pair，难度不是通用语言学真值。“重启”只指下一轮从完整有序题池开头重访，不清空 optimizer state、不重新初始化模型，也不等于改成在线 student 难度估计。它让早期数据支持持续被看到，但仅由重访本身不能证明消除了 forgetting。<!-- source-family:SF-2026-ARXIV-2601-05858 -->

[固定翻译题池的有限比较](https://arxiv.org/html/2601.05858v1)使用 BLEU/COMET/METEOR 的归一平均排序，检查 DPOP/CPO/ARPO 与受测 Gemma、Qwen、Llama 分支；不是所有偏好目标都获益，DPOP 的 Qwen BLEU24.43→23.59、Llama31.53→30.87 就是反侧。三个运行、最佳验证 checkpoint 与六种罗曼语到英语的条件不授任意任务的课程最优，也没有独立旧易样本保持率对照将收益归因为避免遗忘。排序评分、每轮完整曝光与训练预算应分别计价；代理难度不合适、额外重访无净收益或目标质量回退时，保留随机完整题池、原单次课程与人工验证的 mixture，而不是为了难度单调丢掉后段仍需要的支持。

分阶段扩大题池时，还应把评分顺序、各阶段实际曝光与学习率日程分开：同一pacing下先比较随机次序、课程与反课程，再比较全局退火和阶段重新退火，不能让阶段重启的收益替排序签字。[受限confusion-teacher对照](https://arxiv.org/html/2606.17706v1#S3)用全量数据训练teacher，再按错误概率质量与错误类条件分布的集中度排序；这不是任意任务的难度真值。其固定小图像题池上，全量训练的课程未胜普通baseline，同pacing随机比较还随架构反向，局部20%数据优势也不等总体省数据，teacher已看过全部训练集。阶段cosine可改善部分paced分支却损普通baseline，故样本评分、曝光比例/次序、学习率与optimizer状态应分别记录。Teacher训练、评分、全部阶段/调参及独立回归均付费；没有匹配曝光与训练预算或净质量不合时，保随机完整题池、固定mixture和原学习率日程，不从一个局部课程提升批准通用数据效率。<!-- source-family:SF-2026-ARXIV-2606-17706 -->

课程还可由可控生成器和当前通过门共同推进，而不先把固定题池排完：在proof DAG里控制判定下一步所需的lookahead，同时逐阶段扩大fictional标签池，并持续混入较浅题；rolling训练准确率达到门槛后才提高最大lookahead。[受限next-step训练](https://arxiv.org/html/2610.25612v1#S3)在估算训练compute匹配下优于直接从最高难度开始，但标签池不是tokenizer词表，扩大分支与扩大标签也不能混为一个因素。跃升太大可stall、太小又慢，train门通过不授所有难度泛化；增长曲线的饱和拟合更不证明无限compute下的固有推理上限。自然任务迁移仍有退步，候选likelihood读出和instruction混入须与自由生成、原能力分账。生成、全部训练/调参、旧易题重访与独立held-out回归均付费；generator、进度门或净预算不匹配时，保留固定mixture、较小阶段步长和verified样本，不从一个训练阈值或拟合ceiling决定模型能力。<!-- source-family:SF-2026-ARXIV-2610-25612 -->

可控生成器还可把逻辑深度与数值运算分成两条难度轴：先构造Facts、Rules、Query并在形式世界中求出答案与推导DAG，再以模板和语言润色形成训练/评价文本。[LogiNumSynth的受限分支](https://arxiv.org/html/2510.11031v1#S2)让相同逻辑结构配不同计算复杂度，而不以更长文本直接冒充更深推理；但形式规则的gold与自然语言转述是两个资产，润色仍需检查是否保义。当前合取/蕴含和有限运算不等一般现实语义，过程评分又借模型抽取结构，答案对而路径分低可能含表达/抽取误差，不能自动归为能力缺失。生成/求解、模板/润色、过程提取、训练与外部回归均付费，小模型SFT迁移不签所有规模或独立净收益。形式支持、转述保义或过程评价失配时，保留原符号题/独立求解器、人工核验及分开报告的终答与过程指标，不由可调难度和形式答案批准自然语言推理全正确。

<!-- source-family:SF-2025-ARXIV-2510-11031 -->

### Supervision Granularity 应跟随可验证的状态边界

逐 tactic 监督定位精确，在单步验证便宜时合理；整条 proof 监督保持长程结构，却把局部正确与后续失败绑在一起。
当证明状态由一组 open goals 定义时，可以按 goal boundary 把轨迹切成 locally coherent segments，并让训练数据与
goal-aware rollout 使用同一分段规则。这样 supervision unit 对齐到 verifier 可观察的 state transition，而不是固定
token 数或任意文本段落。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11905:start -->
边界选择器只提出 segment，proof checker 才拥有正确性 verdict。该分支增加 open-goal 估计、segment sampling、
数据版本与验证成本；自动化 tactic 很短或 goal count 只是粗糙代理时，分段可能没有收益。此时应回退逐 tactic、
整轨迹或完整 proof verification。现有 exact-v1 证据限于所测 Qwen2.5-Math-7B、Lean 数据、miniF2F、共同 search
budget 与五次运行，不能证明跨 theorem prover 或通用 Agent trajectory 的优势。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11905:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23883:start -->
增加样本数量无法区分细粒度视觉错误究竟来自 supervision 缺口，还是架构、分辨率与视觉编码能力不足。一个可诊断的分支把可验证的几何 primitive overlay 到真实图像，在保持 sample count 可比的条件下，单独改变监督粒度；overlay recipe、原始图像、真实语义 slice 与 instruction-tuning 配方必须共同版本化，只有独立 slice 的行为变化才能把问题暂时归因到数据控制面。

这种干预用额外标注管线和可能的视觉 clutter 换取更清楚的 failure attribution。现有收益只覆盖作者的 geometric overlays、MLLM、训练配方与 11 个 benchmark，不能证明所有空间错误都来自数据；任务饱和、合成 primitive 偏差或 overlay 与真实语义冲突时，迁移反而会退化。此时应回退原始 mixture、将 synthetic set 独立保留，或采用真实图像人工标注，而不是继续堆叠几何提示。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23883:end -->

### Failure-driven Curriculum：难例必须来自可重放失败，而不是模型自信

随机合成 tool trajectories 覆盖面广，但常把概率质量花在短、浅、同质调用上。若已有可执行 tool environment，
可以先运行多个 baseline，找出重复失败的 tools、parameter constraints 与 dependency paths，再从这些失败区域
生成更难 query、tool variant 或多步 trace：

```text
versioned tool environment
→ baseline execution and failure attribution
→ failure-prone dependency subgraph
→ hard query / tool evolution proposal
→ executable reasoner-verifier loop
→ retain only outcome-valid trajectories
```

这里 failure signal 是 curriculum proposal，不是 ground truth。它会偏向当前 baseline 的 blind spots，也可能
把 harness bug、tool overlap 或 judge bias放大成训练分布。Hard tool 的新增 schema 与 behavior 必须进入 environment
version；trajectory 只有在完整多步 outcome、参数与 side effect 都可验证时才进入 SFT/RL data。失败来自不可调用的
proprietary API、外部世界不可逆动作或缺少 oracle 时，随机/人工数据仍可能比伪造 executable correctness 更诚实。

HardGen 在作者构造的 2,095-tool environment 和 BFCL evaluation 上为这条路线提供了受限案例；其 generator、
judge、verifier 与 benchmark 仍可能共同贡献结果，也没有证明超出该工具分布的通用 Agent 能力。正文因此吸收
“failure attribution → curriculum → executable verification”的 lineage，不保留模型排名、数据量或 headline gain。

失败课程也可以保留一个外部候选生成器，让当前模型只负责暴露难点：按脚本增加长度或从既有长样本中取候选，用可计算 reference 或声明的错误代理筛选，再由 oracle/既有 gold 补标签，与旧训练集混采。生成、预测、筛错和补标签因此是四种权限；多类任务中 gold 概率低于一半仍可能已经 argmax 正确，低置信不能直接记作经过验证的错误，筛出集合的 precision 也不说明全池漏掉了多少失败。<!-- source-family:SF-2025-ARXIV-2512-01187 -->

[CEDC 的受限课程对照](https://arxiv.org/pdf/2512.01187v1)显示算法题的局部长度泛化改善，也给出单 A100、Sorting 固定 LE-AUC 目标的有限墙钟比较；NLP 的其它位置编码分支仍有更好点，不能归纳所有任务互益。旧集重放不保证不遗忘，n-gram 去重不证明结构新颖，AUC 比也不是可外推长度倍率；随轮次增长的实际训练长度必须保留。候选预测/验证、oracle、去重、持久数据与全部混采训练和新旧能力回归都计费。generator 覆盖、错误代理或净费不足时，保固定题池、可信标签与较保守课程，不由自己筛出难题批准无限自举、无启发式和无损能力增长。

数据选择还可以先问当前 student 对固定 seed 问题最不确定在哪里，再让 teacher 另造问答，而不直接把这些 seed 重新训练：以生成的 self-loss、reward model 或成对判断选输入，累积新合成集，每轮重置 LoRA 后重新拟合。[受限迭代合成分支](https://arxiv.org/html/2512.00884v1#S4)因此要区分 scorer 输入、teacher 生产物和实际训练集；高 self-loss 不是已经验证的错误，重置重训也不是同一 adapter 持续 warm-start。<!-- source-family:SF-2025-ARXIV-2512-00884 -->

Teacher 能力与标签仍需独立核验，更难选择可因生成噪声或 RM 偏差反而不如随机。相同样本数不等相同 token、rank、训练轮数或总费用；只统计 teacher tokens 会漏掉 student/RM 打分、每轮全部累计集重训及选 checkpoint。全部生产/验证、选择器、重训和新旧能力回归都计费。教师、代理或旧支持不足时，保可信 seed/标签、随机或较弱选择与独立持出，不由更少样本达到某目标批准通用最优课程、无污染和净省费。

搜索训练题还可以不靠不断加长条件变难，而从已有可追溯QA中逐步移除直接检索线索：先围绕seed真实搜索/浏览形成来源记录，再对日期、专名与显著描述作有界删除或替换，让原答案成为每轮必须重新核验的候选。[WebExplorer的受限合成分支](https://arxiv.org/html/2509.06501v1)采用这种long-to-short演化，但保住答案字符串不证明新问题仍唯一、无歧义或证据充分；更低求解率与更多工具turns也可能来自失真，而非更有价值的推理难度。应共同保存每轮query、原/新增来源、删除改写及答案支持，另核可解性与训练/测试重合；摘要型browse返回的是模型从原页提出的回答，不继承原网页的事实权威。正确终答筛出的SFT轨迹仍须分验工具格式、过程支持与最终答案，后续RL用QA标签也不让同源judge获得独立真值。搜索/抓取、browse模型、全部演化与失败rollout、筛选、SFT/RL及独立验证均计费，观察token增长不等内部推理更深。线索删除破坏可解性、来源过时或预算不合时，保原较明确问题、可信人工QA、固定难度/工具预算与Unknown，不由“更难”或较长轨迹批准数据质量与开放Agent可靠性。
<!-- source-family:SF-2025-ARXIV-2509-06501 -->

有对象标注的静态3D训练集还可以先把描述拆成predicate，分别让当前模型提出候选，再用已知GT对象是否仍在候选中定位待修的条件；随后克隆目标替换同类distractor，改颜色、朝向或位置并生成相应QA，再与原数据混合训练。[受限错误驱动编辑分支](https://arxiv.org/html/2511.14086v1)让错误候选进入数据生产控制，但这不是发现真实因果：分解会错，GT在候选中也不证明模型已经理解该条件，复制/移动同时改变被替换对象、位置及其它关系。新scene与query-label必须作为新监督候选独立检查，不能由“最小编辑”名称继承原标签或宣称其它因素全部不变。

随机同edit数与定向编辑的有限比较支持这条启发式闭环，不能隔离再训练、数据曝光和后轮EMA的全部作用；无distractor/Unique切片及caption/QA有反退，迭代饱和也不证明通用最佳轮数。原表中Acc/F1和ScanRefer-v-Multi3DRefer标签有冲突，不合并成统一数值增益；后版新增碰撞/悬浮检查与人评不追认为旧版已经验证，更不等物理可行或单因素因果。应保存原scene/对象标注、分解器与候选、编辑和重标规则、混合/轮次/模型及评估身份，计入全部3D资产、诊断/编辑验证、QA生产、重训/EMA和独立新旧切片回归费；更多合成条数不等同质量净省。GT/编辑标签、几何支持或净质量失配时，保原scene/原数据、保守文字澄清与人工核验，不把室内静态point-cloud结果外推真实动态环境或机器人执行许可。<!-- source-family:SF-2025-ARXIV-2511-14086 -->

当训练样本和诊断题都由同一知识结构生成时，可以让概念、关系与推理链携带共同节点身份：训练消费概念/关系层，测试消费组合链，失败题再回溯为具名的数据修补提案。这比只按题目主题追加样本更可追踪，却不把模型判出的“缺概念/缺推理”升级为因果诊断；题目歧义、图谱抽取错误和采样失败也可能产生相同表象，修补仍要经过可信原始事实与独立 verifier。

共同规格同时制造了新的污染路径：输入层分开不保证生成实例或语义不重合，关系层也可能组合出测试答案。因而 lineage 应记录源片段、各层节点、生成器、patch 与 replay 的依赖；发布评测另做实例/语义 overlap、source-chunk split 与独立能力 holdout。反复用于修补的诊断集仍是开发反馈，不是独立验收；[受限实验](https://arxiv.org/html/2604.24819v1)显示某些模型的外部能力回退，不能声称修补普遍保持原能力。图事实、判题或 holdout 不可信时，保留冻结数据版本、人工错误分类与独立评估。
<!-- source-family:SF-2026-ARXIV-2604-24819 -->

Terminal 与 repository 任务进一步说明，训练 row 的最小单位不能只是 instruction/response。可执行能力来自
task intent、初始 filesystem/container state、tool protocol、trajectory 与 verifier 的联合分布；缺少任一项，
“成功样本”都可能只是 harness artifact。数据控制面应保存：

```text
repository / container / dependency snapshot
+ task and hidden verifier identity
+ scaffold / tool schema / policy checkpoint
+ complete success or failure trajectory
+ final artifact and executable outcome
```

失败轨迹可以暴露 recovery signal，却不能因“更难”就天然优于成功轨迹：environment build failure、test
incompleteness 和 agent bug 会混入同一 failure label。诊断结果可以驱动下一轮 source/task/environment quota，
但 diagnostic model 与当前 policy 的 blind spot 也会使 curriculum 追逐噪声。因此闭环应是
`failure attribution → bounded mixture proposal → regenerated executable rows → independent validation`，并保留
固定人工/历史数据作为分布锚。Terminal-capability data engineering、SWE-rebench V2 与 DPE 分别为数据对象、
environment diagnostics 和 diagnostic-driven mixture 提供了实验性证据；它们没有证明某个数据量或失败比例是通用配方。

#### 真实设备 Transition 是训练数据的一部分

固定轨迹可重放、便于比较，在设备状态稳定且任务副作用低时仍是最小方案；但 GUI policy 会改变自己访问的页面、账户状态与后续 observation，离线记录未必覆盖当前 policy 真正到达的 state distribution。此时数据对象必须把 `device / account / app / network revision`、`reset / step / observation / effect`、policy 与 judge revision 一并纳入 lineage。数据生产器只能提出任务和修订轨迹，真实环境拥有 transition 与 side effect，outcome verifier 判定结果，privacy / finance / prohibited-action gate 则在执行前拥有准入否决权。

更完整的 flywheel 是在真实设备上运行完整 trajectory，先定位失败层级，再保留仍有效的 prefix，分别生成 step correction、query adjustment 或 counterfactual task；通过独立验证的结果才回流数据池。由同一 SFT 起点做固定离线轨迹与在线真实环境的 paired control，可以检验旧数据是否覆盖当前 policy 状态，而不能把在线指标自动归因给某个 judge 或 curriculum 组件。

这种 state coverage 以设备池、登录账号、网络漂移、不可逆副作用、隐私风险、重放困难和 judge 成本为代价；诊断器的 blind spot 还可能让 curriculum 追逐伪难例。缺少安全隔离、effect oracle 或稳定 reset 时，应回退静态可重放数据、沙箱或人工任务。exact-v1 证据只支持作者的移动 GUI 栈和披露对照，不证明商业设备外泛化，也不构成生产安全保证。

<!-- source-family:SF-2026-ARXIV-2609-12394 -->

Repository 与 GUI 任务还要求 specification 保留跨步 state。只把单个函数、截图或最终 patch 当作样本，会丢掉依赖图、工具返回值、文件版本和 action side effect。更完整的数据对象应是：

```text
initial executable state + dependency graph
→ instruction / issue intent
→ stateful tool trajectory
→ intermediate observations and failures
→ final artifact + outcome verifier
```

环境可执行、任务可通过，仍不证明预期工作真的留给了求解器：初始文件可能已经实现核心函数，只剩改常量。可让未参与构造的 challenger 只读公开 instruction 和环境，依据真实 trace 找出是合法高效解、还是构造阶段提前消解了探索/实现/验证，再重构起始状态和依赖并重试。扩展 horizon 应让新要求依赖此前证据、artifact 或反馈，不仅加长文本；verifier 也不能添加公开证据无法发现的要求。[TerminalHorizon 的有限训练对照](https://arxiv.org/html/2610.13166v1)支持这条数据构造分支，不证明轨迹长本身造成能力或模型 review 为真值。构造、challenge 与重试均计费；缺独立公开视域、评价不可信或工作本已明确时，原人工任务和可核执行日志仍更稳。<!-- source-family:SF-2026-ARXIV-2610-13166 -->

当规模扩到真实 pull requests，environment 本身需要像 dataset row 一样构建和验收。单一“tests pass”容易接受
原本就通过、与 issue 无关或 hard-code oracle 的样本；更强的最小合法性合同是同一 immutable image 上执行：

```text
repository base + dependency image + issue intent
-> apply test-only patch: expected fail
-> apply complete fix: expected pass
-> inspect shortcut / unrelated regression
-> retain image, scripts, logs and verdict as one source family
```

已实现代码还提供另一种任务来源：没有 issue、commit 或现成 tests 时，可沿公共 entrypoint 和可观察输出定义行为 scope，剥去目标核心却保留 shared 依赖，另存原实现供 reference execution。任务声明负责约束求解器应实现什么，原实现只为声明已经固定的行为提供测试期望；未规定的措辞、顺序或内部结构只能验已声明 constraint，无法转为公共行为的 private assertion 应拒绝。Source-only 扩大可构造范围，却不使原程序成为通用正确性真值；声明错漏、reference 自身 bug 和共有盲点仍需人工 canonical 校验，不能让无效任务进入训练。

`arXiv:2609.22068v1` §3.1–3.4 先清理编译产物、缓存和原 tests，隐藏 verifier 只在 grading 时注入，再用 fresh containers 核两次起始失败、四次 reference 通过；四次 solver attempts 的 review 检查假阳/假阴，adversarial rollout 查 shortcut。另保留 frontier model 在给定预算下有成功又有失败的 task，只是 training 适配，不说明全过/全败的原因，更不证明 verifier 完整。§5.1 的 cleaning、execution consistency 与三项 filters 联合改变支持整包取舍，不归因每个 filter；训练同 config 不等于总构造、工具和 token 成本相同，runtime 成功也不是外部现实 effect 保证。原 PR / 人工任务保留开发者意图，合成路径扩大覆盖，两者仍须交叉验证，不能用 rollout 关联代替独立验证。<!-- source-family:SF-2026-ARXIV-2609-22068 -->

Builder 可以将 Dockerfile、evaluator 与 task diagnosis 分成可重试阶段，并用 loose data parallelism 扩大吞吐；
但 image cache invalidation、shared queue/filesystem、zombie cleanup 和 dependency/network drift 都成为数据控制面。
daVinci-Env / OpenSWE 的受限系统证据支持 fail-before/pass-after 比单一终局 exit code 更能筛掉无效环境，不证明
synthesized tests 等同真实 requirement，也不能把大规模构建数字外推为通用成本。人工维护的小型 canonical
environment 在高风险与长期回归中仍更可信；自动构建只有在 base commit、image、test/fix patch、script、log
和 validator revision 可联合重放时才形成训练数据，而不是下载缓存。

当少量可运行 Gym 已稳定，而真实 issue 分散在难以重建的其它仓库时，还可复用环境、搬运问题的语义，而不假装搬来了同一历史故障。一条[受限镜像分支](https://arxiv.org/pdf/2509.08724v1)先抽取 source issue 的行为与症状，在 target 正确代码上固定可通过的新测试，再仅修改相关源码使这些测试失败，并将该修改的逆补丁保存为 reference；问题陈述最后绑定 target 的测试与修复位置。这里 test-first 定义可验证的构造接口，逆补丁只证明回到选定起点，不认证 source 意图完整、测试完备或 target 真发生过同一 bug。执行有效性与独立语义忠实度必须分验，有限人审仍有不一致和无多数项，混合旧轨迹的下游收益也不独占镜像机制因果。应联合保存原 issue/PR、抽象版本、target base/Gym、test/mirror/fix 与三状态日志，全部检索、生成、失败重试、轨迹采集和训练均计费；对应失真、隐藏测试或预算不可信时，保留原 PR 人工任务与小型 canonical Gym，不让 tests pass 自签真实需求覆盖。

<!-- source-family:SF-2025-ARXIV-2509-08724 -->

真实 PR/commit 历史保留了开发者意图与自然 failure distribution，合成 emulator 则能控制覆盖、故障注入和可重放性。前者可能带 contamination、许可和未显式记录的环境依赖；后者可能共享不完整 ontology。两者应互相校验，而不是把“可执行合成”或“真实历史”当成单一真值来源。

### 可验证数据也要保持 Policy-relative Sweet Spot

静态 verifier 解决“答案能否判定”，不保证样本对当前 policy 仍能提供目标更新所需的区分信号。以只用终局对错
奖励的组相对更新为例：同题多次 rollout 全对或全错时，组内中心化后的奖励差都为零，标准差也退化，不能再据此
区分哪些轨迹应被强化；分母的退化处置属于训练实现。这是[组相对奖励估计](https://arxiv.org/html/2402.03300v1#S4.SS1.SSS2)
的边界，不等于该题对 SFT、过程监督或其它更新都没有价值，也不说明 KL 等其它目标项停止更新；完整更新机制由
[第33章](./33-grpo.md)接手。让 generator 只追求更难，可能使当前 policy 在给定采样预算内找不到成功轨迹。
更稳健的数据控制回路是：

```text
source / executable specification
→ synthesize candidate task
→ sample current-policy rollouts
→ estimate correctness and group reward variance
→ retain, revise or retire by target difficulty zone
→ version task with generator / verifier / policy identity
```

开放文本还可以被重构为局部可验证的 reconstruction/discrimination task，但它验证的是“恢复来源片段或选项”，
不是原开放问题的现实正确性。这个分支扩大可验证数据供应，却新增 synthesizer bias、shortcut、许可、
decontamination 和 policy drift。固定人工题库在长期可比性优先时仍合理，procedural environment 在真实语义可
执行时更强；policy-relative filtering 只是在两者之上维护有效学习区间，不是无限制造可靠 ground truth。

### 从样本数量到 Coverage Contract：Curriculum 必须同时管理内容、能力与环境

只按文本相似度追求 diversity，会漏掉“表述不同但都只训练同一种能力”；只按当前 policy 的正确率调难度，
又可能反复采样同一类 feature。更完整的数据控制面至少区分三种 coverage：

```text
source / semantic coverage
+ representation or feature-space coverage
+ executable dependency / environment coverage
→ current-policy difficulty and failure attribution
→ task synthesis or composition
→ independent verifier / rubric execution
→ accepted training row with complete lineage
```

Feature-space coverage 可以寻找已有数据尚未激活的表示方向，dependency graph 可以定位多步工具链中反复失败的
节点，composed prompts 可以把多个可验证约束组合成更难任务。它们解决的是不同缺口，不能压成一个“多样性分数”。
尤其是 generator、rubric creator、verifier 与 evaluator 若共享同一模型或 ontology，会把共同 blind spot 同时写进
数据与 reward。Rubric formation、criterion execution 和 final-answer correctness 应保留独立身份；feature extractor、
policy checkpoint、environment、tool schema、composition recipe 与 verifier version 也必须进入 lineage。

这条路线把静态 dataset 推进为可反馈的 curriculum，却新增 distribution chasing、proxy coverage、任务不可满足、
reward leakage 与环境模拟偏差。固定人工数据在需要长期可比、语义开放或现实副作用不可重放时仍是合理基线；闭环
合成只在 coverage signal 可解释、task 可执行、verifier 相对独立且 held-out distribution 未被同一控制器消费时成立。

任务成功只能说明 synthetic trajectory 可执行，不说明它与目标 policy 的行为分布相容。对机器人数据还要分别检查 joint/state density、trajectory style 与 execution timing；尤其 timing mismatch 会让同一几何路径在真实 controller 上失败。对齐这些分布提高 transfer，却可能过拟合一种 embodiment 或人类风格，因而需保存生成器、目标平台、动作频率与对齐器版本，并保留原始 task-valid 数据作对照。

<!-- source-family:SF-2026-ARXIV-2609-12316 -->

能力覆盖还可以先按空间问题的操作拆开，而不只增加图文对总量：区分记忆、关系推理、心理旋转、视点变换与因果关系，检查哪些类缺监督，再从已有数据和带3D标注的场景派生相应问答。[一条受限空间数据分支](https://arxiv.org/html/2511.13719v1#S3)以这类缺口组织训练支持；几何派生的标签仍受场景、相机、坐标和生成规则约束，题型数量不证明独立真实观测或无噪gold。来源/模板与split、能力标签、teacher所见答案、训练mixture和各backbone须共同保存，某一显式train/test不交也不能代替其余来源的重叠核验。这里改变数据支持与验收切片，不由QA高分交付真实3D状态或动作安全。

验收应把同类拟合、单类训练后的跨类迁移、无视觉输入和选项一致性分别测试；去视觉后下降支持该模型在该人口使用图像，却不证明剩余语言shortcut已消失，换debiased题集也不是单一因果干预。多family的各项最佳分不能拼成单checkpoint，更多训练样本或读帧仍可能损通用能力/长帧切片；显式CoT在有限方向任务中还可能更长且更差，但不推所有推理都应去CoT。原标注/场景制备、teacher与筛选、全部模型训练/选参、更多帧编码和输出及独立空间/通用回归均付费。支持、重叠或净质量预算不合时，保可信原数据、较窄能力配额与独立无视觉/跨任务检查，不由品牌样本数、局部scaling或更长解释批准空间泛化、零污染和通用能力保持。<!-- source-family:SF-2025-ARXIV-2511-13719 -->

当通用图文数据很多、目标控制轨迹少时，随机抽样保持分布简单，却可能把大部分 mid-training 预算花在与目标无关的样本上。一个更有方向的分支固定表示 encoder，用目标数据与通用池训练二分类器，再以其输出提出选样；在对应类别先验和密度假设下，这可近似目标域/通用域的 density ratio，而不是只按某个语义距离取近邻。表示版本、目标集、采样先验、候选池和阈值因此共同决定数据 artifact；分类器只拥有 selection proposal，不能证明样本事实正确、目标覆盖充分或动作安全。<!-- source-family:SF-2026-ARXIV-2604-20012 -->

这种选择增加特征提取、判别器和额外 mid-training 成本，也可能继承目标小样本的偏置、漏掉通用能力。验收应固定母模型、训练预算与下游 recipe，对照随机/原 mixture 并分别测目标收益和非目标退步；相似训练 loss 不等于相似控制效果。[受限 VLM→VLA 模拟任务证据](https://arxiv.org/html/2604.20012v1)支持这个选择条件，不证明真实机器人安全或所有替代选择均更差。目标分布尚不稳定、下游收益不能归因或通用回归过大时，回退随机 mixture、分域配额或显式数据审核，而非继续提高判别分数阈值。<!-- source-family:SF-2026-ARXIV-2604-20012 -->

目标数据带成对输入/输出时，还可以把“输入出现多少”与“给定输入偏好哪种输出”分开选择：分别聚类source与target表示，按validation的source边际提出各bucket配额，再在bucket内按对条件targetcentroid的期望距离排序。这不同于直接匹配jointembedding或全局densityratio；配额近似匹配的是分桶后的输入边际，还受取整和桶内支持限制，不保证连续输入分布、输出条件分布、多样性或长尾支持。[CRAFT的受限翻译对照](https://arxiv.org/html/2604.22693v1)中，线性代价可能集中选择低costcluster，无平方距离的中心也不能直接称均值；密度Lipschitz与平均cluster方差不足以签全局logratio或最大直径界，不照录完整最优性/可执行recipe。表示、validation成员、cluster、quota、tie和bucket不足处置须共同版本化；编码、矩阵距离、调参与下游适配均计费，局部selection时间不是全训练省费。目标漂移、尾部缺失或独立任务质量/预算回归时，保留分层random、原mixture与更多真实targetdata，不由条件近邻替代语义和泛化验收。<!-- source-family:SF-2026-ARXIV-2604-22693 -->

#### 覆盖也约束压缩后的小数据集

前面的选择改变“保留哪些真实记录”；当存储或反复训练预算仍不够时，另一条分支直接制备更小的合成训练集。
Coreset selection 保留原数据中的一个子集，dataset distillation 则允许构造或优化新的样本，希望下游模型从小集合
中学到足够的任务信号。两者都要验覆盖与训练效用，但合成集合还新增内容、配对关系和监督标签的验证负担；
更小的 artifact 也不自动代表更少的全生命周期成本。[两类方法的区别](https://arxiv.org/html/2605.23482v1#S2)在这里是预算分支，而不是新方案对真实子集的普遍替代。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23482:start -->
当多模态训练受 expert 标注和合成预算限制时，只在单一模态内做 dataset distillation 会保留各自局部结构，却可能破坏图文之间的联合分布。一条条件路线是在 joint image-text embedding geometry 中匹配真实集与合成集，使 distilled set 同时覆盖跨模态邻域；但 distilled-data identity 必须连同 expert revision、synthetic-set identity、modality balance 与 downstream evaluator 一起版本化，几何距离只能提出样本，目标任务的 held-out evaluator 才拥有接受权。

这条路线用更小训练集换取更高的 expert-training、embedding 选择和跨模态校验成本。现有结果绑定作者使用的表示空间、数据集、图文 pair 预算、trajectory baseline 与 expert pool；joint-space 距离可能遗漏细粒度视觉证据或文本歧义，也不能证明规模扩大后成本仍占优。几何覆盖与 downstream slice 不一致时，应回退原始 data mixture、分模态校验和可重放的 trajectory matching，而不是把 embedding proximity 当成语义充分性的证明。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23482:end -->

分类小数据集常以 IPC（images per class，每类图像数）计预算；它不同于图文检索中的总 pair 数，也不是总训练样本数。小数据artifact的比较还必须固定学生实际读取的监督：同一合成或所选image set，硬标签训练、逐crop读取一个full-data teacher的softlabels、再用多个teacher与硬标签混合，是不同的训练合同，而不是同一份“每类只用IPC张图”的评价。[受限data-distillation对照](https://arxiv.org/html/2606.18209v1#S3)由此把数据构造、监督teacher和从头训练student三份资产拆开；强coreset或随机集在某些softlabel协议下改善，不证明所有收益仅由teacher造成，也不否定合成数据。强coreset在部分ImageNet设置不逊于压缩集，但ImageNette存在相反结果，跨数据子集制备和loss/augmentation/训练epoch差额也不能抹平。应联合报告成员/IPC、原语料访问、全部teacher训练与crop查询、hard/soft目标和每个student recipe，分别检验真实持出任务，而不拿FID或多样性代理认证语义充分。Coreset打分也需预训模型/全数据，局部制备时数并非始终更少；制备、标签、选择与全重训费均计入。同监督资产、质量或预算不匹配时，保真实集、简单random/coreset和明确hardlabel基线，不由小文件或单表排名签发无损压缩与生命周期降本。<!-- source-family:SF-2026-ARXIV-2606-18209 -->

配对压缩还可显式保留两模态之间的二阶统计，而不只分别匹配各自feature：在冻结encoder、仅优化线性projection的受限内层，可把目标联系到图文cross-covariance；实际合成时用矩阵距离约束真实与合成的跨协方差，再加各模态feature matching，避免只匹配跨关系而丢掉边缘支持。[CovMatch的有限检索对照](https://arxiv.org/html/2510.18583v1)支持这条统计选择，不把局部线性推导当真实非线性InfoNCE全局最优，也不让相同二阶矩认证逐pair语义或高阶依赖。真实数据更新encoder还会改变统计坐标，须绑定两encoder、配对人口和合成版本；旧基线冻结文本而新法可训练的差额也不能全归一个loss。全真实特征提取、online更新、合成优化及下游双encoder训练均计费；统计、尾部语义或净预算失配时，保留真实pair、原mixture与独立检索验收，不由较少pair宣布无损数据蒸馏。

<!-- source-family:SF-2025-ARXIV-2510-18583 -->

若下游只消费图文配对数据，压缩也可以发生在生成器的制备链，而不匹配一份学生模型的参数轨迹：适配图像生成器时同时鼓励图文相关和图间多样性，用原caption采图，再让另一模型描述生成图，形成交给独立检索模型训练的pair。[EDGE的有限对照](https://arxiv.org/html/2509.15472v1)支持这种producer–consumer分工，但同一图配更多caption会在固定pair预算下减少不同图像，更多配对不等于更多独立视觉观测；批内语义重复还可能成为假负例，原mask与目标shape未闭的部分不能补成已核训练recipe。相关性、图像覆盖、caption事实与下游检索质量应分别验收，500-pair的一些结果弱于已有压缩法，更多配对/单个loss也有退步，不授全指标最优。预训生成器/编码器、原语料与caption、适配目标、实际图像/pair成员和每个下游recipe须共同留在lineage；制备、采样、后caption、全部检索训练及真实持出评价均付费，局部采样或训练GPU时数不代表全成本。覆盖、caption支持或质量/预算失配时，保留真实pair、原mixture、简单采样与分模态核验，不让生成语义取得事实授权。

<!-- source-family:SF-2025-ARXIV-2509-15472 -->

数据蒸馏也不必绑定一份已训练的下游模型：当目标是成对的低清输入与高清输出，可以先从真实高清patch按声明退化后的重构损失筛候选，用冻结视觉表示聚类形成伪类条件，再适配生成器、采出合成高清图，并用同一退化算子派生低清配对，最后让不同架构分别在这份数据artifact上重新训练。这把压缩对象从某个SR模型的响应移到“合成HR分布＋LR派生规则”，因此不需要预训练SR teacher，却仍消费CLIP、diffusion/codec先验、伪类人口和生成器准备；较低bicubic重构PSNR与latent几何只提出高频/代表性代理，不认证真实细节或原分布被完整保留。[有限SR对照](https://arxiv.org/html/2509.14777v1#S2)中，较高SSIM可同时伴随更差LPIPS，有限合成池仍落后FULL，不能把少样本或跨架构可训练写成像素、感知质量和全部能力无损；原argmin/max与标量loss混写的式子也不在这里补成执行配方。原始patch与退化operator、encoder/伪类/生成器版本、实际合成成员和每个下游训练recipe须共同留在lineage，bicubic4×的结果不自动迁移到未知相机噪声或blur。筛选/编码聚类、预训资产、memory、生成器适配/采样、每个SR重训及独立真实人口的像素与perceptual回归全计费，约4h制备加1h训练的局部声明不是同质量完整成本保证；质量、退化支持或预算不合时，保留真实HR/LR、简单random/threshold选择与原分布训练，不让生成细节取得事实或隐私授权。

<!-- source-family:SF-2025-ARXIV-2509-14777 -->

小型合成数据集的覆盖还可反馈给生成器，而不只对成品去重或从稀有桶选prompt：以真实训练区域的冻结表示建立class prototype bank，将生成图的预测区域映到prototype并累计soft count，先让同batch全部样本与历史组成共享状态，再按稀缺度与探索项给reward、更新diffusion policy。[受限集合反馈分支](https://arxiv.org/html/2610.35491v1#S4.SS3)因此改变后续生成分布，不保证proxy覆盖等于真实长尾或独立layout新颖性；本batch共同计数也使样本reward相互依赖，不能直接称任意bandit最优或下游风险无偏梯度。Class mask、labeler/DINO、prototype与计数revision应共同保存，无fixedmask条件不等无真实mask/teacher权限，派生label仍须独立核验。建bank、全部生成/评分与policy更新、成品label和每个下游重训全计费；语义/布局、proxy或实际训练效用失配时，保真实数据、原sample-level生成与简单random/coreset，不能由更均衡计数批准完整数据分布、像素真值和同总预算无损压缩。<!-- source-family:SF-2026-ARXIV-2610-35491 -->

#### 覆盖反馈还要区分提案与可执行样本

从压缩后的训练集回到尚未采集轨迹的任务生成阶段，coverage 还需要明确“计数何时提交”。[RoboGene 的 exact-v1](https://arxiv.org/html/2602.16444v1)只在 valid task 成功生成后更新 scenario、object 与 skill 的使用计数，先挑低频 scenario，再在语义相关子集中取低频 object/skill 候选集，让生成器保留组合选择，而不是强迫一个稀有对象进入任何任务。它改变的是任务提案分布，不拥有物理可行性：逐项消融中加入 object sampling 扩大对象覆盖，却使人工 teleoperation 的可行性下降；人类反馈记忆参与修正后才恢复。这是 diversity 与 grounding 的受限取舍，不是自主 VLA 安全保证，反思、记忆和不同训练 epoch 的下游收益也不能全部归给 LFU。候选库、语义过滤、反思与人工尝试增加采集前成本，成功计数又可能掩盖被拒绝的困难尾部，因此还应保留 rejected proposal 和失败原因；物理约束无法验证或稀有组合持续不可行时，回退人工任务设计、已验证示教与分域配额，而不继续最大化一个覆盖数字。<!-- source-family:SF-2026-ARXIV-2602-16444 -->

### 从 Trajectory Count 到 Primitive × Transition Coverage

机器人数据若只按 trajectory 数量计费，会把大量重复直线段和少量关键接触转移视为等价。更有诊断力的预算单位
是可复用 primitive 的组合以及 primitive 之间的 transition interface：先估计结构桶的覆盖和边际收益，再从每个桶
选择稳定代表，而不是让高频轨迹自然占满预算。

```text
trajectory stream
→ primitive and transition discovery
→ coverage bucket + diminishing-return estimate
→ representative / medoid selection
→ policy training and closed-loop tail audit
```

这会新增 encoder、clustering 与版本 identity；medoid 偏好中心样本，可能把罕见但安全关键的 failure tail 当成
outlier 删除。发现的 cluster 也不等于真实 Skill。结构估计不稳定、接触尾部重要或数据量仍可承受时，保留全量
数据仍优于激进子采样。

结构覆盖还可以前移到模拟轨迹的生产，而不只对已有trajectory聚类：将读取object/robot状态及约束的脚本skill映成6D waypoints，显式串行或并行组合，再交motion planner插值关节动作、通过模拟筛选后只渲染成功episode，最后连同相机、proprioception、动作与语言写成训练记录。[一条受限合成数据分支](https://arxiv.org/html/2511.16651v1#S4)将CPU规划与GPU渲染解耦，使失败计划不必承担完整渲染费；但skill脚本、物体接触/关节注释、grasp候选与人工空间范围仍是先验，复制配置不认证组合任务可完成或动作安全。资产/物理参数、embodiment、skill与waypoint、planner/成功判据、随机化、相机/action schema及保留人口应共同保存；未详的全部成功判据和调度算法不在这里补成已验证实现。

模拟预训的价值须由实际policy消费者验收，而非只计轨迹小时数：该分支从已有Paligemma权重与随机action expert启动，再用合成轨迹预训，不能称全模型没有真人数据。相近架构/step与闭源官方checkpoint比较只给可行性证据，不唯一证明数据质量或同算力支配；去数据分量还改变总人口，不能将全部收益归于一种多样性。真实任务多经另行post-training，所谓zero-shot sim-to-real仍有每任务模拟轨迹适配并要求camera/jointspace对齐，不等完全未适配；A3灵巧任务100k与A4总述30k不齐，精确checkpoint口径继续未决，不拼成一致recipe。每任务15setting各2rollout不是训练seed置信域，递瓶等成功条件也不是安全abort审计；模拟器高灵巧限制仍在。资产/人工、全部失败规划与验证、渲染/存储、原VLM和各轮policy训练及真实闭环回归均付费，不由pipeline优化宣称“无需额外成本”。支持、时序/控制映射或独立真实质量不合时，保可信真实teleoperation、较窄模拟配方和原data mixture，不能由synthetic-only可行性撤销现实接触与安全证据。
<!-- source-family:SF-2025-ARXIV-2511-16651 -->

### VLA 采样要保留 Action-critical Transition

均匀抽帧降低存储和训练成本，却会丢掉短暂的抓取、接触和状态切换。按 action variation、visual-action coherence、task progress 与 gripper transition 评分，可以在目标 retention ratio 下把时间预算移向控制关键帧；被选择的 frame index 和原 trajectory 时间轴必须成为 data provenance。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13757 -->

选择器可能偏爱剧烈但无关的运动，或漏掉缓慢形成的先决状态。现有 VLA 任务结果不构成通用采样法；trajectory coverage 或 downstream success 退化时，应提高保留率、混入均匀帧或回退完整序列。

### 从 Physical Teleoperation 到带 Provenance 的 Digital Teleoperation Data

真实 teleoperation 提供最直接的 robot-action evidence，却被操作员时间、硬件占用和 embodiment 绑定限制。一个扩展
分支是用 human hand pose 驱动 action-conditioned video world model，再把 pose stream retarget 到目标 robot schema，
把生成的 egocentric sequence 与 action label 作为派生轨迹：

```text
human hand pose + scene observation
→ action-conditioned generated video
→ pose/depth reconstruction and retargeting
→ derived robot trajectory with provenance
→ mixed-data training
→ real closed-loop admission
```

它没有消除 sim-to-real，而是把 gap 移到生成 fidelity、pose/depth reconstruction、retargeting 与 per-embodiment
adaptation。派生 row 必须绑定生成模型、revision、输入来源、robot schema 与 verifier；现实接触、calibration 和
安全尾部仍需真实 teleoperation。作者设置中的 policy gain 或 synthetic-only feasibility 不能证明生成视频是物理真值。

另一个扩量分支并不生成视频，而从真实 egocentric human video 恢复 wrist pose 与手部关节，再 retarget 到声明的 robot action schema。大规模生活视频扩大动作/场景人口，专门采集的 aligned human–robot 数据却承担同传感器、坐标与动作接口的对齐职责，两者不能互相替代；缺少人类 proprioception 时的 placeholder 和 per-embodiment adapter 也须随标签一起版本化。[受限阶段对照](https://arxiv.org/html/2602.16710v1)支持大规模预训、aligned 中训与任务示教的局部分工，不证明规模是唯一因果或日志拟合关系是通用 scaling law；所谓 one-shot 仍加入每任务 100 条 aligned human demonstrations，不能只计一条 robot demo。恢复标签、retarget、标定采集、多阶段训练及其冻结配置都有费用，派生动作不等真实接触证据；alignment 缺失、关节映射失真或闭环质量未过时，保留真实 robot teleoperation、明确人工标签与专用 embodiment 数据，不用视频小时数替代控制验收。这里区分真实视频恢复与前述生成视频的 provenance，二者均须回到真实环境检查。<!-- source-family:SF-2026-ARXIV-2602-16710 -->

### Verifier-backed Synthetic Curriculum 需要双重权威

只由 generator 产生样本并自评难度，流程简单却会把生成偏差和验证偏差合并。更稳健的数据行绑定 generator、solver snapshot、verifier type/version、filter funnel 与 reward policy：确定性或外部 verifier 只判断 validity，独立 curriculum controller 决定 difficulty 和采样权重，setter 不能自证。软 verifier 只能提供 pipeline evidence，不能把高分升级成真值。

这用额外求解、过滤和 lineage 成本换更可审计的 synthetic data，也可能因 verifier 盲区形成系统性假阳性。规则可判定任务适合 deterministic checker；开放任务应回退人工 gold、交叉验证或 abstention。现有 exact-v1 只支持作者的生成任务、verifier 与训练设置。<!-- semantic-body-binding:SF-2026-ARXIV-2605-06660 -->

合成题也可以先由不同能力或不同推理预算的solver重复作答，再用同一rubric的强弱差额提出接纳或改题，而不在每次生成后重训student。[受限agentic self-instruct](https://arxiv.org/html/2606.25996v1#S2.SS1)把grounding、问题/参考/rubric生成、solver探测、反馈修订与最终质量过滤分成一条funnel；强者高、弱者低只能说明声明条件下存在区分度，强solver与同源judge仍不取得真值权限。接纳标准还须匹配训练消费者：一组任务按score gap筛选，另一组为GRPO适配提高弱solver可解性/响应差异时反而收窄gap，不能把最大差距或最难题当通用数据效用。Solver身份、提示、可见信息与采样预算必须冻结并留在lineage，不能修改弱者提示让它故意答差后自报达标；题目级过滤也不认证dataset覆盖与迁移。若另让agent搜索这些prompt/code，反复使用的validation便属于优化状态，接纳率提升不等于未见人口上的student训练增益。全部grounding、拒绝轮、多solver rollout、rubric/quality judge、外层候选与重复validation、student训练和独立终评均计费；没有可靠truth、支持或净效用时，保原Self-Instruct、可信真实数据、冻结mixture与独立核验，不由agentic标签批准自动闭环自改进。

<!-- source-family:SF-2026-ARXIV-2606-25996 -->


可检查的合成器还可以从一份已知题解提取参数化题族，而不只是生成更多自由文本：把原题的变量、类型/符号约束和求解程序一起保存，先让程序在原单例返回已知答案，再改变参数、回填题干并产生答案标签。[这一受限改题分支](https://arxiv.org/html/2510.04617v1#S3)用执行接口降低部分标签制备负担，但原单例通过不证明整个参数域正确；类型与正负号不覆盖整除、比较、现实约束或可解性，另一个模型看同代码核验也不是独立语义证明。题干改写必须仍表达该实例，不能让可运行程序自行定义用户原意。数据行应绑定原题/模板、参数及其约束、程序、改写和核验版本，并分别留出原实例、同模板改数与新逻辑家族；同模板不重题不等新逻辑泛化。训练只消费问答标签时，模型输出被扰动后似然改变仍不证明内部执行了正确程序。全部模板/solver生成、失败重试、执行与独立参数域审校、训练和新旧任务回归均计费；参数域、题意或迁移效用不合时，保可信solver/人工限制、原数据和独立heldout，不以更多合成或更低验证秒数批准真正理解、无捷径或普遍优于SFT。

<!-- source-family:SF-2025-ARXIV-2510-04617 -->

若原任务的最优target太贵，还可以改变合成任务，使廉价producer同时给出输入与可学习目标，而不是声称更快解了同一个优化问题：先造特征和原标签，让便宜模型拟合并筛选，再保留特征、用该模型预测重写标签并施加声明的噪声，形成训练数据与目标模型的配对。[受限合成树分支](https://arxiv.org/html/2511.04000v1#S2.SS2)用这种重标减少逐例求最优树的制备压力；无噪时teacher贴合自产标签，不证明它对原标签或带复杂度惩罚的目标最优，加噪后也不自动保证泛化。原生成器的因果关系不能直接传给重标任务或真实人口，筛选后的易分/少类支持应与原分布分开保存。Lineage须同时保原标签、producer/树与筛选、重标/noise版本及下游消费者，让监督自洽与独立迁移各自验收；局部平均相近不等统计等效，更多同源合成也不消除全部数据混杂。全部造特征、拟合/拒绝重试、重标/存储、预训和真实heldout回归均计费，不由单例秒数批准任意深度/特征下常数成本。原目标必须保留、支持偏移或迁移质量不足时，保真实标签、可信solver/人工target、较窄生成域与独立验证，不把廉价自造题当原任务真值或高风险部署资格。

<!-- source-family:SF-2025-ARXIV-2511-04000 -->

#### Construction Artifact 可以派生 Partial Credit，但不能拥有真值

合成多跳任务时，构造过程中的知识图谱 path 原本只是生成中间物；若将其版本化，它既可供 data admission 检查题目是否连通，也可让 reward owner 派生 waypoint partial credit。两条消费路径必须引用同一 construction revision，terminal verifier 继续拥有最终正确性，避免图谱路径同时扮演题目来源、奖励和真值而形成循环自证。

共享 artifact 能密化稀疏 reward，却会把图谱缺口、外部 LLM 抽取错误和答案泄漏同时传播到数据与奖励。path 不可信、含目标泄漏或不能覆盖任务时，应回退 outcome-only reward、固定 curriculum 与独立 terminal verification。`arXiv:2605.05702v1` 只覆盖 Wikidata factoid multi-hop 和近似 waypoint/correctness，不证明开放搜索 Agent 普遍受益。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05702 -->

## 去重为什么改变梯度而不只是节省磁盘

Exact dedup 可以删除完全相同的 documents；near dedup 则要识别局部修改、模板替换或大段重叠。粒度可以是 document、paragraph、sequence 或 substring。

去重带来三类作用：

1. 减少重复样本对梯度的过度权重。
2. 在固定 token budget 下释放位置给更多独立内容。
3. 降低模型逐字记忆与 benchmark overlap 风险。

但去重不是“越强越好”。法律条文、代码模板、引用和常用表达天然重复；激进去重可能删除有效频率信号，或对短文本产生过高误判。

一个等长样本、均匀抽样的计量例子是：池中90份同一文本A，加10份彼此不同的文本，A原本占90%的出现机会；只留一份A后，它占11条记录中的1条，约9.1%。减少了磁盘副本，也同时改变了优化权重。这个变化是否符合目标，取决于重复来自无意义镜像，还是需要保留的真实频率；因此必须把“判成同组”和“留几份”分开。

近重复判定还要沿实际删除链验收，而不只看标注pair分数：未被标注的错边可以经传递闭包把不同实体合并，pair上没有false edge不代表全图没有错并；同一图像的多条caption也可能各含独有事实，簇归属正确不意味着只留最高分一条无损。一条[受限多模态去重分支](https://arxiv.org/html/2611.03080v1)分别核pair、整个图的簇关系和真正保留集合，并在合并时限制簇规模、把VLM预算投给簇内的caption决策。上限须由符合目标实体规模的验证集选择，过小会拆开大真实体；置信分、互补判定与mismatch flag仍是代理，不能让后到VLM意见自行取得删除真值。保留可追溯的cluster/action/export身份，把可疑记录留待审，并抽检删除事实是否由保留集合共同覆盖；较少丢失还须与删除量匹配，AI审校区间不等完整人工gold。表示/近邻搜索、校准、簇内调用和人审都付费，簇内调用有界不等全pipeline线性；支持、标注或净费不合时，保留较保守的exact/near dedup、多个互补记录与人工复核，不从高pair F1签发训练集合无损。<!-- source-family:SF-2026-ARXIV-2611-03080 -->

### Duplicate Detection 与 Retention Policy 必须分离

分片内去重会漏掉跨 shard 重复，重分片和处理顺序还可能改变最终留下哪一份。更稳定的数据合同先用稳定内容 identity 建立跨 shard 的 duplicate group，再由独立 policy 根据频率、长度、质量、来源权重、provenance 与污染风险决定保留数量，并将决定写入 dataset revision。检测层回答“哪些内容相同”，policy 层回答“为了训练目标保留多少”，不能用一次 exact match 隐式决定二者。

全局聚合提高语义稳定性，却增加 shuffle/通信、索引、lineage 与治理成本；小规模、单 shard 语料，或已证明重复只发生在 shard 内且极少的数据，仍可采用局部去重，但不能把局部检测冒充全局 exact dedup。无论实现如何，shard layout 变化都不应静默改变 retention semantics，模型 artifact 也应记录使用的 group identity 与 policy revision。
<!-- source-family: arxiv:2608.03089v1; daily: 2026-08-05; semantic-body-binding: duplicate-identity-before-retention-policy -->

还必须明确去重集合：只在单个 shard 内去重，会漏掉跨 shard 重复；只在训练集内部去重，也不能发现训练与 Evaluation 之间的 contamination。

<!-- semantic-body-binding:SF-FOLD-ONLINE-DEDUP:start -->
在线去重从反复扫描 LSH bucket 演进为持续维护的 HNSW：数据面把文档映射为适配 Jaccard 的 bitmap signature，索引 owner 负责增量插入与候选搜索，SIMD 和 cached popcount 只优化执行。它用额外索引状态换在线吞吐；证据只覆盖给定语料、signature 和 reference-label 设置，不能证明跨语言、任意相似度或最终训练质量。
<!-- semantic-body-binding:SF-FOLD-ONLINE-DEDUP:end -->

并不是每个重复探测都要返回一份可核对的近邻。如果离线扫描只需问「前面是否见过足够相近的文档」，[LSHBloom §4](https://arxiv.org/html/2411.04257v1#S4)把 MinHash 的每个 band 从存候选身份的桶换成只答 membership 的 Bloom filter。它少存签名和文档引用，却只能返回「这个 band 可能见过」：MinHash 候选本来就有近似误差，滤器的额外假阳性还可能多删文档；它不会告诉你哪篇文档匹配，也无法只凭 bit 位重新验相似度或追查来源。对可接受小量误删、无需逐项解释的一次性语料筛查，可在声明容量和误删预算下节省索引空间；要求精确二次核验、追溯或撤回时，应把它当预筛，并保候选身份与规则版本，或选保身份的索引。具体原型的受测运行与更大规模外推要分开。<!-- source-family:SF-2024-ARXIV-2411-04257 -->

当数据集还会持续到达、替换或撤回时，去重集合进一步成为需要维护的状态，而不只是一次任务的输入。
索引应区分“某个来源拥有这个去重 key”与“该文档通过历史重复检查后进入训练语料”。例如，先对单个数据集去重得到 `D′`，
再对历史集合筛查得到输出 `D″`；若只把 `D″` 写回索引，后来撤回一个早期来源时，可能连带丢失仍由其他来源拥有的重复证据。
按 dataset tag 保存 `D′` 的 key provenance，并通过 manifest 控制索引可见性，可以保留这一责任边界。
但 compaction 合并段后，撤回可能需要从保留来源的 sidecar 重建共享 key 集合；较低查询 fanout 换来写放大和撤回成本，
较独立的来源分段则有相反取舍。固定、一次性的语料构建仍可使用更简单的离线全量去重。

这里恢复的是**索引成员关系，不是反事实训练语料**。已经被历史重复筛查拒绝的文档不会因某个 tag 消失而自动回到输出；
若要回答“这个来源从未存在时会得到什么语料”，仍须重放受影响的筛查，并保存当时的规则、顺序与输入身份。
这也不等于模型权重已经遗忘该来源。[可撤回在线去重的受限案例](https://arxiv.org/html/2608.28622v1)支持上述生命周期区分，
但其成员判定依赖固定 MinHash/LSH 规则，不能证明语义重复完全正确、训练质量提高或分布式事务成立。

整样本去重也不能证明生成分布保留了组合层的多样性。在[受控 diffusion 研究](https://arxiv.org/html/2605.30642v1)中，训练整样本互不重复，模型仍可在尚少完整复制时过度产生常见子结构；但子串碰巧来自训练集也可能只是合法组合覆盖较高，须与已知生成分布的基线分开。其 partial-memorization 指标把超额复现也归入复制，因而不识别因果记忆或逐人泄漏；CelebA 属性估计提供的局部旁证也不等真实图像密度，更未验证 next-token LLM。数据审计应分别保留整样本、片段/属性频率与生成覆盖切片，而不由 unique 数、较小模型或一次 FID 通过代签无记忆；更细标注、反复采样与 checkpoint 检查均计费，属性不可观察时保留不确定性、成熟去重和直接复现审计，不用盲目删除常见结构替代质量验收。<!-- source-family:SF-2026-ARXIV-2605-30642 -->

全局生成质量或平均复制率下降，也不表示每个局部人口都已离开记忆区。固定表示距离后，可把训练点的近邻稀疏度、生成样本相对第一/第二训练近邻的距离比，以及同样处理的held-out真实样本并列审计；[受限pixel-diffusion对照](https://arxiv.org/html/2606.14390v1#S4)中，同一配置的较稠密区域已少见近邻主导，稀疏区域仍可保留较高比例。理想iid核模型给出的局部覆盖与空球边界解释了这种风险切片的必要性，但硬球零密度不等真实生成复制，原固定半径的高维体积归一也不足以批准精确临界式。近邻比是依赖metric和阈值的审计代理，不认证某个样本的因果记忆、真实泄漏或删除有效；改变数据量时重复暴露和训练动态也要另控。全部训练/采样、近邻搜索、阈值与人口回归均计费；稀疏切片或表示metric不稳定时，保留成熟去重、直接复现/权利审计与独立生成质量检查，不由较低整体均值、更多unique样本或降维建议签发无记忆保证。
<!-- source-family:SF-2026-ARXIV-2606-14390 -->

## Contamination 为什么破坏评估因果

若 benchmark 问题、答案或高度相似变体出现在训练数据中，模型得分无法清楚区分泛化与记忆。污染检查至少要区分：

```text
exact match
substring / n-gram overlap
near duplicate
semantic or transformed overlap
```

匹配越宽，召回越高，误报也越多。没有单一 detector 能证明数据绝对无污染。

更稳健的系统做法是：

- 在训练前冻结 Evaluation 集和 contamination policy。
- 保存匹配算法、阈值与删除记录。
- 对 benchmark 发布时间与数据抓取时间做 provenance 检查。
- 对高风险评估同时报告 contaminated/clean slices。
- 不把一次扫描结果写成永久“无污染”证明。

污染治理属于 Evaluation correctness，而不只是数据清洁度。

文本重合与看过答案也不是同一种暴露。为解释分数差异，应把仅见过原文或题面，与还见过评测提示和参考答案分开记录，并保留各类材料的实际重复次数。[受控 GPT-2 预训练对照](https://arxiv.org/html/2401.06059v1#S4)中，加入提示和答案对部分问答与摘要指标的影响比仅见原文更大，但情感分类并不遵循同一排序；提示和答案是一起改变的，不能把差异只归给答案。n-gram 分桶可用来找审计线索，不能证明记忆造成提分，也不提供通用清洗阈值；暴露谱系不清时，用另留的独立评测集和分任务结果复核。<!-- source-family:SF-2024-ARXIV-2401-06059 -->

去污染与质量过滤还不能各自验完就假定组合安全：若原池已有少量考题和答案，偏好教育性、问答结构或完整解法的 scorer，可能让这些内容在保留子集中占比更高。富集并不要求过滤器生成新泄漏，来源中的低基率也不保证过滤后的训练人口仍低风险；因此须对实际 retained members 重新做 benchmark 匹配，并同时保留过滤前后分母、重复暴露和质量指标。

[Gaperon 的受限过滤对照](https://arxiv.org/pdf/2510.25771v1)在大文档池中仅注入35条 benchmark 样本，支持检查这种条件富集，不证明某个闭源模型受过污染，也不把词句匹配与得分相关视为记忆因果。额外训练、数据混合和模型 judge 又会改变榜单与生成质量，不能从两者分离就宣布榜单无效或某过滤器普遍更好。Scorer、完整排名/保留率、污染扫描及独立生成/能力切片都付费；来源、匹配或质量支持不足时，保留原池与Unknown、分层过滤和可信holdout，不由“高质量”标签、一次去重或更高平均分批准无污染。<!-- source-family:SF-2025-ARXIV-2510-25771 -->

时间隔离还要按训练阶段追踪，而不只给预训练语料贴一个截止年：旧年代语料训练出的checkpoint，若继续消费由现代teacher筛选或合成的指令，后者的知识与选择偏差仍可能进入最终artifact。[ChronoGPT的受限流程](https://arxiv.org/html/2510.11677v1#S3)用现代模型按历史资格过滤SFT材料，支持把原文年代、OCR/抓取、筛选teacher及其判定、各阶段输入与最终权重分开审计，却不证明严格时间独立；过滤漏错和少数未来事件答不出也不是无泄漏证书。原中心定理的零概率比与独立假设不能作为该资格证明，冻结权重只固定产物、不补全训练来源。语料恢复、筛选/合成、各阶段训练与独立时间probe均费；时间来源或teacher影响不可核时，保留已知历史语料、分层资格与Unknown，不由vintage名称批准无前视偏差、真实预测收益或全语料清洁。

<!-- source-family:SF-2025-ARXIV-2510-11677 -->

### Code Memorization 要验证功能，而不只验证文本

文本 overlap 能发现逐字复制，却会漏掉变量重命名、控制流重构后仍复现同一行为的代码。Functional memorization 审计应比较接触目标代码的 target model 与未接触的 reference model，并由独立 coding agent 生成 tests、用可执行结果检查所测输入上的功能一致，而不是证明全输入域的行为等价；只有 target 特有且可执行的复现，才支持更强的 counterfactual 归因。

执行式审计提高语义覆盖，却增加 test incompleteness、reference contamination、corpus duplicate 和 agent bias。LLM judge 只能作为经 TPR/FPR 校准的低成本 sensor，不能拥有泄漏 verdict；无法执行、reference 暴露未知或数据谱系不完整时，只能报告疑似相似并回退人工/静态 provenance review。现有比例只属于作者数据与模型，不能外推为通用代码泄漏率。
<!-- source-family:SF-2026-ARXIV-2606-12764 -->

## Tokenizer、切分与 Packing 的边界

第 11 章已经解释 Tokenizer 的模型接口。本章关心的是固定 tokenizer 下，数据怎样形成训练 sequences：

```text
documents
-> tokenize
-> token stream
-> truncate / split / pack
-> input_ids [B,T]
-> labels [B,T]
```

Packing 除了消除 padding，还要看训练目标依赖哪些跨文件关系。独立文档或不需跨文件组合时，普通 shuffle 与按长度截断最直接；若语料只有新代码库的实现，API 依赖却跨文件，拓扑排序的相邻位置不保证实际依赖相邻，分窗后可能失去同一实例内的关系证据。一条受限分支先从 parser 产物形成文件依赖 DAG，沿 DFS 路径构造候选序列，再按上下文预算滑窗；它把依赖共现而不只是 token 利用率纳入样本身份。Graph/parser revision、路径、截断与有效进入实例的文件须随 data lineage 保存；这是条件化数据构造，不是改 Attention 或认证模型已懂调用关系。

该分支增加代码解析、路径重叠与重复 token、合成/过滤及 CPT/SFT 成本，也受环、大文件与缺失测试约束；不能仅凭有边就宣布每对依赖必进入同一完整窗口。[受限 v1 对照](https://arxiv.org/pdf/2602.20799v1)中 usage/composition 监督有局部价值，但去数据类型同时改变监督数量，额外 CPT 也不与不同基座 RAG 同预算；compile/test 或 judge 判答案正确不证明 trace faithful。应分别验收边/文件覆盖、真实执行任务与原通用能力，关系失真或预算收益不足时保留原文档 packing、真实 usage 样本与推理时检索，不由源码 created 时间签“训练从未见过”。<!-- source-family:SF-2026-ARXIV-2602-20799 -->

希望模型从一种语言借用另一种语言的context时，独立shuffle的文档与同窗双语样本也不是同一训练输入。[一条受限跨语分支](https://arxiv.org/html/2504.20484v1)以同topic文档形成配对，按窗口预算成组切分，并用显式边界尽量保留所构造的共现关系；把哪种语言放在前面，又改变后半段可读的causal条件。标题相合、段索引相同或检索相近不等平行翻译，更不保证事实一致，方向收益也会随任务翻转。Pair来源/语序、段切分、窗口规则与实际保留成员须进入lineage，分别核两语有效tokens、重复/截尾、目标语和原语能力；未显著退步不认证无遗忘。配对/检索、重排、适配与独立污染/任务回归均付费，固定epoch或名义窗口不证明等预算；关系不可靠、单段超窗或原语/净收益回归时，保留原monolingual mixture、普通packing与更严格配对，不由同窗或平均多语增益签发完整语义迁移。
<!-- source-family:SF-2025-ARXIV-2504-20484 -->

将多个短 documents pack 到同一长度 `T`，可以减少 padding 并提高有效 token ratio。但系统必须明确 document boundary、EOS、position ids、Attention mask 和 loss mask。错误 packing 可能让本不相关文档互相读取，或让 label 跨边界预测。

跨文档读取也可以是有意选择的学习条件，而不一概视为packing错误：若目标需组合多个来源的事实，可在已知文档组内反复重组同窗成员，保边界但允许组内attention，再分别测取回内容与最终答案。[受限latent multi-hop对照](https://arxiv.org/html/2512.14427v1#S3)中的组来自每题给定的相关加干扰文档，不是任意全网文档混排；配平batch与关闭cross-doc的反侧支持共现/可见性有作用，却不证明模型内部执行了真实多跳。增加pack数量、固定复用组合或multipack也未必更好，训练至收敛会付更多token/compute，不能把少padding当同预算收益。应共同保存组权限/来源、重组seed/epoch、同窗成员与mask、CPT/SFT终点和评测标签，分别验cross-doc信息与原能力；teacher内容judge不是事实真值。全部分组、重pack、完整CPT/SFT与独立回归均计费；相关组不可得、上下文串扰或净质量不合时，保独立doc mask、普通shuffle/packing与显式检索，不由同窗或更低重构幻觉率批准普遍推理提升、跨租户读取和免费训练。<!-- source-family:SF-2025-ARXIV-2512-14427 -->

从 token stream 扫描 EOS 推定 document boundary，在每个文档都保留 terminator 时是简单而合理的旧路径；若上游 truncate 连同尾部 EOS 一起丢弃，下一文档便可能被误认为同一长文档。随后按最大文档长度再截断，不仅改变跨文档 attention，还可能使下一文档完全不进入训练。[Olmo-core v3.0.0 的数据路径纠错](https://github.com/allenai/Olmo-core/releases/tag/v3.0.0)因此提供显式采用 source metadata boundaries 的分支，并让 block-diagonal mask 的 document lengths 来自同一边界源；它保留本地 token 扫描默认值，不表示所有使用者已切换。语料存在、总 token 数相同和 attention mask shape 正确，都不能代替实际进入 instances 的文档及有效 token 检查。<!-- source-family:SF-2026-OLMOCORE-300 -->

采用 sidecar 又增加其权威性与失效责任：边界文件做了同长度修正，不能仅凭文件大小复用旧 packing cache。缓存 key 与 dataset fingerprint 需绑定 sidecar content identity、边界来源及 parser/packing revision，并核对 EOS/BOS padding segmentation。Hashing、额外元数据和重新 packing 都有成本；terminator 完整且边界稳定时，原 token 扫描仍有效。元数据来源或两侧语义无法核实时，应隔离不一致 cache、重建或停止该批输入，而不是为 token efficiency 放行。发布中单一 SFT cache 的 97.98% 与100%只支持所述失效例，不是本项目复现、全语料损失率或训练质量证明。

截断也不是无害操作。总在文档尾部截断，会系统性减少结论、答案或长程结构；只保留短样本则会让模型缺少长上下文训练分布。

训练增强的属性必须沿完整变换链追踪，而不能从一个中间算子直接继承到模型输入。可逆或保范数的复数混合，在取实部/绝对值、归一化和整数化后，已不再是同一可逆映射；[一组受限的量子启发增强对照](https://arxiv.org/html/2506.22241v1)因此只支持把这些步骤看作待验的训练扰动，而不让中间谱性质认证最终标签保持、语义可辨或隐私。原样本、随机参数、读出模式和归一化须共同记录，并在独立切片比较原任务质量及变换后的失效；看不清原图也不等于满足正式隐私定义。参数搜索、复数中间状态、归一化/量化与全部训练回归都付费；标签支持、数值或预算不合时，保留原数据、较弱的经典增强和可信监督，不由一次平均准确率批准无损变换或隐私保护。<!-- source-family:SF-2025-ARXIV-2506-22241 -->

增强人口也可以由独立policy选择，而不始终固定变换概率：在已给transformation族内学习Beta或categorical环境分布，与原模型及所选robust正则交替更新，并用prior KL限制偏离。[受限环境学习分支](https://arxiv.org/html/2510.12547v1#S3)把“抽到什么环境”和“学习者怎样承受风险”分开；变换族本身与稳定conditional仍是前提，学得分布不自动发现真实invariant或覆盖任意OOD。原环境、policy/prior、样本与label变换、正则和更新时钟须共同保存；bounded/subgamma loss、iid基人口和独立joint prior等条件下的界，不认证有限神经优化全局最优，两个目标差有界也不使最优点相同。原mean或worst切片可弱于对照，policy与全部模型/MonteCarlo训练、warmup和独立组别回归都付费。标签支持、policy漂移或净质量失配时，保固定已验增强、原robust方法或无新增policy训练，不由更强环境搜索批准全域泛化、真实不变性和免费鲁棒。

<!-- source-family:SF-2025-ARXIV-2510-12547 -->

变换分布也可以由预先指定的课程时钟控制，而不另学一份环境policy：训练早期限制清晰度、颜色或频率支持，随后按epoch逐渐放开，使同一原图在不同阶段给learner不同输入。[DVD的受限分支](https://arxiv.org/pdf/2507.03168v1)分别改变blur、灰度到颜色的混合及FFT低power系数阈值；频域power阈值不是简单按频率半径截断，更不能把人类发展曲线的拟合当作已证生物机制。数据版本、全部变换及其先后、时钟到实际epoch的映射、搜索与终点须共同保存；阶段步数口径不齐时，不补成唯一精确训练预算。shape偏好须与原分类质量分开，特定shape/texture命中作分母也不等全图准确率；选择最强shape的工作点，可能付出原任务下降。局部corruption与有限梯度攻击收益不认证自适应攻击防御，归因还须比较单变换与完整课程而非只看表示图。全变换/频域计算、超参搜索、训练及独立原任务、shape与鲁棒回归都付费；标签可辨性、课程时钟或净质量失配时，保固定已验增强、原清晰输入或较弱课程，不由拟人时钟批准普遍不变性、无损学习或安全保证。
<!-- source-family:SF-2025-ARXIV-2507-03168 -->

## Data lineage 是训练可复现性的前提

一个 dataset version 不能只由 bucket path 表示。至少需要记录：

- Source snapshot、抓取时间、许可与 provenance。
- 解析、normalization、过滤和去重代码版本。
- Tokenizer 与 vocabulary version。
- Domain mixture、sampling weights 和 random seed。
- Shard manifest、样本/token count 与 checksums。
- Evaluation exclusion 和 contamination policy。
- 删除、纠错与合规变更历史。

训练读取的应是不可变 manifest，而不是会被原地覆盖的目录。否则同一个 experiment config 在不同日期可能读到不同数据，却仍产生相同的“dataset name”。

Lineage 还连接到 checkpoint：只有知道某个 checkpoint 看过哪些 data versions、到哪个 data cursor，才能解释能力变化、恢复训练或执行删除影响分析。

Manifest 声明“这一版允许读什么”，消费记录声明“这次 run 实际读到了哪里”；它们分别对应候选身份与训练暴露，不能相互替代。后面的归因诊断再问“这些暴露改变了什么”，所需证据更强。因此应先保存真实来源和变换关系，之后才讨论模型给出的影响估计。

Lineage还要区分“确实进入了训练集”与“导致了这份输出”。不读模型参数也能按生成图与训练图patch的多尺度相似度提出来源候选；[NDA的受限分支](https://arxiv.org/html/2510.14269v1#S3)从optimal score的locality/equivariance假设构造权重，以卷积避免显式展开全部patch，却必然对同一数据集和输出给不同模型相同归因。它是数据关系代理，不是特定参数的因果、版权判定或删除证明。小型diffusion上的删样本重训可检验局部反事实，不能外推全部大模型；原始dataset身份、patch/时间噪声、排序与验证协议应共同保留。全库比较、调参和必要重训都付费；来源不可核或因果用途要求更强时保实际采集/训练manifest、独立反事实与Unknown，不让视觉相似替真实使用签字。

<!-- source-family:SF-2025-ARXIV-2510-14269 -->

多源Agent轨迹与多个训练harness之间，不必为每一对分别维护转换脚本：先把源数据映为共同的typed trajectory，再由该表示生成各harness所需的SFT输入。一个[受限ADP接口](https://arxiv.org/html/2510.24702v1#S3)将action与observation的类型、内容及扩展details分开；两端映射因而可复用，但共同schema只有在足以保留各consumer所需语义时，才可能把映射族从源数×harness数改为两者之和。源ID/revision、原角色/工具返回、转换规则、loss mask与harness版本须沿lineage保留，灵活details字典本身不会自动补齐这些信息。

结构可解析不等监督无损：格式/终止标记及English-thought比例过滤会改变人口，却不验证真实effect或理由faithfulness；共用schema也不使所有任务拥有相同可见信息与执行能力。实际mixture还取决于源样本量乘采样权重，web/nonweb按harness分池不能称完全无域筛选；多源多量与SFT共同变化，不唯一识别schema收益或无负迁移。每源解析、两侧adapter、失败记录/标签审校、所有训练及harness升级回归均计费，LOC估算不等实际维护工时。必需字段/监督位置丢失或下游回归时，保原格式及少数已验直连adapter、原数据分流和真实source，不以一份规范JSON或少脚本数批准质量、通用最优和净降费。

<!-- source-family:SF-2025-ARXIV-2510-24702 -->

实际训练manifest仍是来源记录；只有两端checkpoint而缺少配方时，可以另提出一份有条件的组成估计，而不是把模型权重自动补成lineage。若已知对应base、fine-tuned模型和可带标签采样的同源类别，先在两端间合成若干中间权重，再测各类probe梯度与终点方向的对齐，可将这份几何信号映为粗类别份额。[受限WARP诊断](https://arxiv.org/html/2607.01686v1#S3)只在小型模型、已知来源与类别划分下验证这条替代观测；伪路径不是实际训练轨迹，份额也不是唯一逆解、逐样本成员或行为因果证明，开放多阶段LLM尚未验收。它新增probe/多次梯度与中间模型成本，监督读出还要支付合成配方短微调及校准；base、来源覆盖、类别或读出支持不足时，保真实manifest/独立数据核对与Unknown，不由较低组成误差批准虚构训练历史。
<!-- source-family:SF-2026-ARXIV-2607-01686 -->

### 元数据生成也必须是可治理的数据变换

人工维护 schema、统计特征和语义标签在小型、稳定数据集上清晰可靠；数据源和版本增多后，手工登记容易落后于真实 artifact。可以把 schema inference、profiling、semantic annotation 和 Croissant/JSON-LD 等标准化描述组织为一条可重放 pipeline，但它的输出仍是派生 metadata，不是来源事实本身：

```text
source snapshot + parser revision
→ schema inference and profiling
→ semantic annotation
→ typed metadata artifact
→ validation and manual override
```

自动化减少登记成本并改善跨工具发现，却会放大推断错误、敏感字段暴露和模型版本漂移。每次产物应绑定 source snapshot、工具与规则版本、置信边界及人工修订历史；高风险 license、PII 与 label 语义仍需独立检查。数据规模小或 schema 变化极少时，受控 manifest 仍是更简单的基线。

<!-- source-family:SF-2026-ARXIV-2605-15079 -->

<!-- daily-20260621:train-data:start -->
### 从 sample provenance 到训练生命周期 lineage

单条样本的来源只解释局部生产过程；机器人训练还要把 rollout、review、dataset decision、training run、policy metadata、evaluation、deployment recommendation 与 next-collection plan 接成可检查的生命周期。RoboLineage 用 typed lineage artifacts 表达这些交接，agent 只能在 artifact boundary 内推进，不能让“数据已生成”直接跳成“可以部署”。

这种记录并不证明 robot workflow 与作者工具已经跨 embodiment/stack 互操作；lineage 完整也不保证 reviewer 判断或 deployment recommendation 正确。原有路径在原假设成立时继续保留；新 sensor、router、artifact 或 private runtime 未通过自身 contract 时，仍回退到现有 deterministic owner、supported path 或人工审批。

<!-- daily-20260621:train-data:end -->

### 从 Sample Dedup 到 Typed Lineage Graph

样本级 hash 只能回答“这段内容是否重复”，无法回答一个 evaluation item 是否由训练文档、合成 prompt、
teacher output、过滤器或后续 mixture 间接派生。更完整的 lineage graph 把 dataset artifact、sample、source、
transformation、generator/judge、split 与 release 表达为 typed nodes/edges：

```text
source artifact
→ extraction / transform / synthesis
→ sample identity
→ split / mixture / checkpoint consumption
→ evaluation overlap or deletion impact
```

它让 contamination、license、deletion 和 reproducibility 可以沿 dependency 传播，也新增 graph completeness、
edge authenticity、storage/cardinality 与敏感 source disclosure 问题。小型人工数据或单阶段 pipeline 仍可用
manifest + content hash；typed graph 只在跨版本、多 derivation 和治理查询中值得。Tracing the Roots 的作者方法
提供 Experimental lineage evidence，不证明自动抽取的所有边都真实完整。

### Provenance 必须追踪到派生记录与 token，而不只停在数据集版本

只给 dataset artifact 标一个版本号，足以回答“训练用了哪一批文件”，却无法回答某条训练记录经过了哪些过滤、改写、拼接或 tokenization，也无法在删除、纠错或重训时确定影响边界。更完整的 lineage 应把 source record、每次 transformation、derived record、token span 与消费它的 checkpoint 连接起来：

```text
source record
-> transformation identity + parameters
-> derived record / token span
-> shard and mixture revision
-> training step / checkpoint consumption
```

这种细粒度 lineage 把删除和归因从“猜测相似样本”推进为可查询的影响传播；代价是更大的 metadata、稳定 identity 设计以及跨流水线保存开销。论文原型证明了 record/token 级追踪可以建立，但没有证明它在任意超大语料、所有 transformation 或长期在线更新中都具备可接受成本。因此，小规模或低风险数据仍可采用 dataset-level manifest；只有当许可撤回、隐私删除、污染定位或审计要求需要精确影响范围时，才应承担细粒度 lineage 的成本。

<!-- source-family:SF-2026-ARXIV-2607-13037 -->

模型资产的 lineage 还必须递归穿过“生成、过滤、judge、selection 与蒸馏”操作。只在 model card 写一个 base model 名称，会漏掉 synthetic-data generator、reward/judge model 和中间 checkpoint 对最终行为的依赖；更可审计的表示以 artifact identity 为节点、以 operation-centered relation 为边，递归解析每次派生。自动发现能暴露未声明依赖，却受公开文档缺失、同名实体和不完整 artifact 约束，因而是待人工确认的 provenance evidence，不是完整 SBOM 保证。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-12385 -->

### Data Attribution 本身也需要对抗性 Provenance Contract

把 attribution value 当作参与者贡献的被动统计，在参与方诚实且训练集中式时便于定价与审计；分布式学习允许参与者改变本地更新，使全局 utility 几乎不变却抬高自身 credit。因而 attribution pipeline 要记录本地数据/更新身份、计算方法和最终 utility，并以 adversarial audit 检查“credit 增长是否对应可复现贡献”：

```text
participant data and update lineage
→ attribution computation
→ claimed contribution
→ matched global-utility and attack audit
→ accept | quarantine | recompute
```

更强审计增加重算、隐私暴露和机制博弈成本，也无法从相关 attribution 单独证明因果贡献。参与方可信、规模小或 attribution 不触发支付/治理时，简单统计仍可使用；一旦 credit 会改变资源或权益，原始 lineage 与独立 utility evidence 必须保留，不能让参与者同时拥有更新和最终归因权。

<!-- source-family:SF-2026-ARXIV-2605-15520 -->

<!-- june29-owner:TRAIN-DATA:start -->
### 从样本来源追踪到行为归因，中间还隔着一个解释模型

Lineage 能追踪哪些样本参与了训练，却不能单独回答哪个样本让模型更倾向于某种行为。直接删样本并重训最接近所需的因果对照，但成本高；一个较轻的诊断分支用 SAE 提取表示特征，再用 Ridge 模型把特征关联到目标行为的分数，并以一阶近似估计微调样本对这个解释模型的影响。数据 owner 获得的是“值得优先复核哪些样本”的线索，不是自动删除或归责的授权。

这增加了特征标注、代理拟合与近似误差：解释模型忠实度低、特征不稳定或更新非局部时，归因可能失效。现有证据只在 Llama-3.2-3B-Instruct、特定 SAE、refusal proxy 与 200 个 SFT pair 上验证；符号标签、Ridge fidelity 和 first-order influence 都不等于真实删除后的行为因果。因而应保留原样本及 lineage，把高影响项交给删除/重训或独立对照验证；样本少、代价可控时，直接对照仍是更清楚的基线。<!-- source-family:SF-2026-ARXIV-2606-29171 -->
<!-- june29-owner:TRAIN-DATA:end -->

### 以最终参数为目标的 Data Influence 是 Endpoint-relative Attribution

训练样本对最终参数或输出的 influence 只解释已发生的优化轨迹：它依赖初始化、顺序、optimizer 与停止点，不能自动回答“若换掉该数据，模型因果上会怎样”。这类信号适合调试和审计 endpoint，却不能单独充当数据价值或删除优先级。需要因果判断时仍要用重训练、受控替换或更明确的反事实近似。
<!-- source-family: arxiv:2608.13515v1; semantic-body-binding: endpoint-relative-training-data-influence -->

若关心的是行为概念而非某条 test string 的 loss，归因前还要冻结可微 target：例如指定层的固定 probe/SAE 方向与 activation 函数，用该概念的参数梯度替换 test-query loss 梯度，再与训练数据梯度及曲率近似共同计算局部 influence。这改变“归因给什么”，不把概念名字认证为真实行为或因果特征；方向、层、checkpoint、输入人口和数据干预须共同绑定。[受限 Concept Influence 对照](https://arxiv.org/html/2602.14869v1)用 EKFAC 近似曲率；取 Hessian≈I 或进一步简化为 projection 可省费用，但省略模型自身生成会再次改变目标，不能继承原 counterfactual 精度。概念构造、梯度/曲率存储、筛选与重训练验收都要计价，廉价 proxy 在新人口也有失败切片。概念失配、近似或净成本不可靠时，保留普通 output-relative influence，并用受控删换数据与重训练检查实际行为，而不由一个排名签发真实因果。<!-- source-family:SF-2026-ARXIV-2602-14869 -->

直接删样本并重训，是在声明的训练过程下回答一个具体反事实；先用廉价influence排序仍可降低复核费用，但“影响”必须先声明目标behavior、数据干预和counterfactual training过程。Query loss、answer logit与refusal proxy是不同目标，删除、upweight与替换是不同干预，单步更新、沿轨迹累积与重优化又是不同响应；其中一项改变，精确排名也可能改变，不应自动诊断为估计器失效。只有同一specification的匹配reference，才能检验近似误差；同spec的两个估计互异，也不指出哪一个更准。

[受限归因对照](https://arxiv.org/html/2609.31214v1)把feature similarity解释为冻结feature、指定auxiliary loss和单步readout更新下的精确量，不把它当原训练删除因果；inverse-Hessian响应还需要可微stationary branch和可逆H，有限扰动离开线性化点会失准。更贴目标的surrogate不普适最佳，标签检测成绩与bulk removal后的行为改善也不认证每条高分样本是因果责任者。梯度、checkpoints、Hessian近似和重训均付费；无法计算匹配reference时保留spec/原row/代理限制，先用小规模受控删除或替换和独立行为回归验收。预算或可信标签不足时保留简单审计/隔离基线，不让一份跨目标排名直接决定删除、归责或权益。<!-- source-family:SF-2026-ARXIV-2609-31214 -->

在把删样本后的完全重训定为参照时，还可先问单步近似使用哪份曲率。影响函数在原最优点沿用原数据的 Hessian，Newton一步则在同一起点重算保留集 Hessian；两者都用保留目标的残余梯度，却不必得到同一结果。[受限凸估计分析](https://arxiv.org/html/2512.12572v1)把一步近似的合理性分成两项：旧点到新点的实际方向上，曲率变化给线性预测留下多少残差；以及近似新点周围的局部反曲率和可验证区域，能否把真正的保留集极小者限制在里面。只要后者足以吸收前者，就不必先为整个参数空间假设强凸；若方向、可逆性或半径不合，少一个全局条件并不提供保证。随机删集、最坏删集、参数差和行为差应该各验，不能由少算一次 Hessian 批准真实遗忘。额外曲率、求解、重训参考及行为回归都付费；近似越界或会影响删除决定时，保完整重训、受控小样本对照与独立审计，不由局部影响数替代因果或数据生命周期验收。<!-- source-family:SF-2025-ARXIV-2512-12572 -->

单文档归因过噪时，可以先固定数据taxonomy，在各topic与format区域内聚合，再以声明的任务对照寻找值得干预的数据区域。[受限能力来源分支](https://arxiv.org/html/2606.19625v1#S3)用Base文档侧与Instruct query侧近似信号连接这两端，因此checkpoint差异及SFT曲率近似都属于spec，不能直接称原预训练因果。去重后各bin均衡取样得到的是这份工作池的区域均值，不是按真实重复暴露次数加权的全部训练贡献；within-benchmark z也不是跨任务绝对效应，全部query与正确/错误子人口须另记。区域高分后仍要在同topic比较定向与随机数据干预，并分别验目标和retain任务；有限Base近似遗忘不等原预训练删除重训，某任务较强、其他任务无效或反向都不能压成统一能力来源。分类/梯度与曲率、全部干预/retain刷新及独立回归均付费。Taxonomy、近似或干预结果失配时，保原数据lineage、逐spec诊断与小规模匹配重训，不由热图、低PPL或一次能力下降签发删除配额、唯一责任和隐私闭合。<!-- source-family:SF-2026-ARXIV-2606-19625 -->

当未来要问的 measurement 尚未确定，逐目标保存 influence 排名仍不够。另一条理论分支把固定初始化、batch 次序和随机性的训练过程视为数据权重的 arithmetic circuit，预先沿随机 complex 方向计算高阶导数并保存 sketch；之后才给出 measurement 与一组 downweight/delete 权重，用局部 Taylor 近似预测这一声明训练过程下的输出。这里查询的是“若按指定过程重训，measurement 会怎样”，不是对已部署权重执行删除，也不自动提供真实样本因果归责。<!-- source-family:SF-2026-ARXIV-2604-07328 -->

[Sketch Learning 的条件保证](https://arxiv.org/html/2604.07328v1#S5)需要 measurement 与训练组合的高阶稳定性，precompute、query 与 storage 都支付随误差要求增长的额外预算；exact-real arithmetic circuit 的结论不能直接当作有限精度大模型工程保证。修改激活与 optimizer 的 microgpt 小实验仅展示可行线索，没有验证任意 LLM、强删除扰动或部署 unlearning。应共同保存训练随机性、权重干预、measurement、近似阶数与误差范围；稳定性不可核、扰动越界或查询会触发删改时，保留小规模匹配重训、原 influence 诊断与独立行为验收，而不是让预测的删除后分数替代实际删除或隐私闭合。

匹配 attribution specification 后，压缩梯度还要区分保存欧氏几何与保存逆曲率响应。对半正定参考曲率 F，若两端梯度位于 range(F)，未正则化的 projected inverse 双线性量要精确保留，投影还须在该有效子空间上可识别；丢掉其中一个方向时，即使有限向量的距离近似保留，也不能由普通 JL sketch 保证原 F 的伪逆 influence。这里的 F 是所声明的曲率近似，不自动等于真实 Hessian。<!-- source-family:SF-2026-ARXIV-2602-10449 -->

加入 ridge 可以按 regularized 有效维数减少 sketch 规模，但误差比较的对象也变成同一 ridge 下的 influence，而不是原未正则化量或真实 leave-one-out。[Projected influence 的必要反侧](https://arxiv.org/html/2602.10449v1)显示，增大 regularization 可减小投影误差却降低下游归因质量；range 外 test gradient 还可能造成 kernel leakage。因而要共同保存曲率构造、有效 support、ridge、投影随机性和匹配 reference，先选择适用 regularization 再增加 sketch budget；不可识别、近似失配或排名会触发删改时，保留原梯度/低维受控诊断与重训对照，不让更小的 numerical error 替代因果采用权。

廉价 attribution 还可以压缩整个代理模型，而不只 sketch 每个样本的梯度；此时保留权重重构或 loss，未必保留所声明的 influence 排序。一条受限分支按 probe 上的 activation 与上游梯度二阶矩对层权重重加权后做低秩 SVD，再把原模型梯度投影到代理空间做 gradient matching，并用 logit KL 约束输出。[必要机制与标准 SVD 对照](https://arxiv.org/html/2602.17835v1#S4)支持它比普通权重压缩更贴近局部归因目标，但 K-FAC/层局部 surrogate、probe 分布、damping 与 retained rank 仍决定近似对象，不授任意任务的排名或删除因果保证。更强压缩与逐层误差会失准，构造代理及 teacher backward 也计费；作者同 GH200 的构造加 scoring 可慢于直接采用的小代理，不能把 full-model scoring 的节省说成所有路径更便宜。proxy、reference 与 attribution specification 应共同保存；排名会触发删改、probe 漂移或总成本无收益时，保留完整模型/小代理和随机选择的匹配控制，最终回到受控重训与独立行为验收。<!-- source-family:SF-2026-ARXIV-2602-17835 -->

若同一目标模型与相近查询人口需要反复归因，还可先计算一批训练池—查询的梯度相似排序，再训练 encoder，让每个样本独立产生可缓存 embedding，以向量相似度近似该排序。这样部署查询不再逐条对原模型反传，但改变的是所声明 teacher 的摊销接口：response mask、LoRA 子空间、投影和 checkpoint 共同定义 label，不自动等于全梯度、逆曲率或删样本后的因果效果。

[受限 Influcoder 对照](https://arxiv.org/html/2606.13668v1#S4)把相关性与逐查询分布损失用于蒸馏，仍有排名误差、毒性取回质量低于直接梯度方法的切片，并明确在 pool/query 分布之外显著退化。离线梯度存储、teacher 矩阵、encoder 训练/调参、全池编码与查询扫描均付费，额外标注和分布支持是摊销成立条件，不应把快的单次 inference 推成通用 plug-in 或安全过滤保证。人口、target 或净质量费用不合时，保留直接梯度/原代理与小规模匹配干预，重新制备 teacher 后再验，不由缓存 embedding 或高相关签发删改与归责权限。
<!-- source-family:SF-2026-ARXIV-2606-13668 -->

输出一份训练影响排序之后，还可先检查它是否随 query 改变，再解释取回组具有什么共同特征：保留原 segment×query 分数矩阵，联合观察列相关、奇异值能量和列均值能量；随后按各 query 的声明规则归一、聚合到训练对象，再把 top-K 组内各特征通道的相似度与同训练池随机组比较。[受限归因诊断](https://arxiv.org/html/2605.16181v1)将矩阵结构与取回组读出分责，去掉首个 rank-one 分量后重测也只是敏感性，不是恢复真实因果。共同 offset 可改变均值能量却不改排名，绝对相关高可能是反向次序，低谱指标也不认证可靠；须连同实际取回集合、符号和归一策略验收。原表并非所有诊断都与重训参考同序，标准化 z 阈值也未自动获得尾概率保证；仅按 query 体裁分层不等匹配 reference。特征/通道选择、梯度缓存、全矩阵/SVD、随机组与重训核验均付费，昂贵音频模型没有匹配因果真值时更不能由组内相似替数据归责或权益签字。人口、谱诊断或解释失配时保留原矩阵、lineage和原排序，以小规模匹配干预与独立行为回归判断，而非由某个 homogeneity 均值批准删样本。<!-- source-family:SF-2026-ARXIV-2605-16181 -->

比较扩散模型遗忘前后的损失时，随机加噪本身也会进入归因分数。一个受限分支先复制原模型，以训练样本的保留损失约束对某个生成样本的梯度上升，用随机模型的null loss夹断遗忘幅度并在接近该基线时停止；随后在原模型和改后模型上复用同一组噪声尺度与噪声向量，把两个模型的损失差除以（两项损失绝对值之和加数值稳定常数），再作平均。这将“改多少模型”和“如何比较损失”分成两份可审计选择，并不使mirrored influence成为真实因果或对已部署权重的数据删除认证。<!-- source-family:SF-2026-ARXIV-2605-17938 -->

[MUCS的有限反事实对照](https://arxiv.org/html/2605.17938v1#S4)按候选排名联合删数并从头重训，以匹配种子的图像相似度与随机删数比较；它没有逐条认证每个样本的独立责任。共享噪声的消融只在所测小分辨率DiT/EDM、数据和相似度量下成立，COCO差额并不显著、部分CLIP比较不领先，ensemble也会退步。复制/微调、全部样本评分、噪声重复、匹配重训与评价都付费；噪声合同、null基线或排名不稳时，保留简单归因、原始lineage与小规模匹配干预，不让normalized skew直接决定删除、支付或归责。

不改模型、只用梯度内积做训练数据归因时，扩散加噪时刻也会改变代理的量尺：在该次梯度贡献中，训练侧用该训练事件抽到的时刻，查询侧则汇总多个时刻和噪声样本的梯度；范数大的训练样本或查询时刻会在内积中占更大权重。[一个受限的双侧归一化对照](https://arxiv.org/pdf/2401.09031v1)在聚合前分别归一训练侧梯度与查询侧每次求得的梯度，用方向相似度减少范数支配，而不是对最终排名重标度。对照应固定检查点和时刻、噪声的抽样口径，并把分数变化解释为代理变化；它不能取代匹配重训来判断样本的因果影响。<!-- source-family:SF-2024-ARXIV-2401-09031 -->

共享参数在一个 forward 内被多次使用时，训练轨迹相似度还可以按**参数使用位置**分解，而不只给整题一个数据分数。一条受限诊断把共享 loop body 的 test gradient 拆成每次使用的 `φ_t`，分别与 checkpoint 上的训练样本 gradient 做 TracIn 内积；对 test steps 求和恢复的是该 body 的总 gradient-similarity，不包括未共享前后层。于是可观察哪些训练样本与早/晚使用位置的更新相似，却不能把它命名为真实步骤因果、推理进度或删除样本后的影响。<!-- source-family:SF-2026-ARXIV-2602-10097 -->

[Step-resolved attribution 的必要机制](https://arxiv.org/html/2602.10097v1)用 activation 与 backprop delta 的张量 sketch 避免为每样本物化完整梯度；不同参数 tensor 的独立 sketch 仍要拼接，保存量随样本、loop 和 tensor 数增加。共享135M小模型的合成/有限任务结果仅支持测量 fidelity，约1000倍梯度维数缩小不是整个运行内存或时间同比缩小；momentum/adaptive optimizer 下仍只是梯度相似度，truncated BPTT 的早步零值还可能是计算图构造。checkpoint、sketch随机性、共享范围与 attribution specification 应共同保存；full-BPTT或稠密 train×test 费用不合算时，保留总TracIn/少量位置诊断，需删改训练数据则回到匹配重训与独立行为对照。

### 长交互历史需要把 Event Time 与物化边界分开

把每个用户的完整 interaction history 预先物化成 fat row，在序列短、访问热点稳定时读路径简单；历史增长后，每次更新和训练读取都会重复搬运旧状态，并可能把 observation time 之后的事件误带入样本。更稳的分支把历史保存为 normalized immutable events，记录 temporal boundary、length 与 checksum；训练样本按 event time 做 bounded range scan，只为近期 mutable window 保留物化 snapshot：

```text
immutable event history + event time
-> bounded range selected by sample cutoff
-> length / checksum / temporal invariant
-> packed training sample
-> lineage to source range and snapshot revision
```

这样把“样本当时能看见什么”变成可检查 contract，并减少长历史的重复存储；代价是随机读、索引维护和 tail latency。证据来自推荐训练 workload，不提供通用数据库或在线 Serving 结论。Checksum 或 temporal invariant 失败时必须停止样本生成，回退冻结 fat-row snapshot；短序列和热点窗口继续预物化仍然合理，不能因规范化历史而一律取消。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-24806:start -->
训练样本的 lineage 必须绑定 event-time cutoff 与实际读取 range，防止 future event 静默进入历史特征。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-24806:end -->

固定 manifest 与 shuffle seed 仍不足以固定训练实际看到的顺序。若多个 worker 竞争同一任务／结果队列，row group 的领取与返回次序会受线程、网络和 CPU 转换速度影响；一个受限实现改用各 worker 独立队列、固定 round-robin 分派和同序合并，把序列决定权从完成时刻交给 reader。并行转换仍可进行，但慢 worker 会阻住有序提交，吞吐与确定顺序必须分别验收。<!-- source-family:SF-2026-ARXIV-2604-21275 -->

缓存也应分清原始字节与转换后的训练数组：将转换下推 worker 并缓存后者，可避开重复网络读取与 CPU 处理，却增加存储、配额回源和线程管理成本。这只在相同 row group、worker 配置与随机状态的正常读取路径下支持顺序一致；不保证故障重启、扩缩或整段训练的 bitwise 重放。推荐训练的 loss／MAP 对照还混有其他稳定性技巧，不能外推 LLM 吞吐。离线串行或顺序无关任务保留简单共享池；需要恢复时仍由 checkpoint cursor 声明已消费序列，下节再处理已生成 batch 的原子可见与回收。<!-- source-family:SF-2026-ARXIV-2604-21275 -->

顺序可确定，还不等于不同资源配置看到同样的混合人口：原始相邻样本若高度相关，worker分片与局部shuffle buffer会耦合，使同一冻结encoder、同一缓存特征在下游head训练中出现质量甚至排名变化。可在写入storage前先做一次较全局的预打乱，再比较各worker/buffer配置；[受限顺序对照](https://arxiv.org/html/2510.12617v1#S2)改变的是这份mixing支持，不是重训基座或证明新模型能力提高。原样本邻接、shard分配、预打乱seed/版本、buffer、head训练与评价须共同保存，分别验同模型跨配置差与模型间排名；预打乱减小差额不证明所有seed/硬件效应归零。AUROC与MCC及各自“百分比”口径不能合成同一收益，额外存储制备、顺序恢复和全部head训练均付费。局部相关、重放或比较身份失配时，保原语料、较充分mixing/独立重复与按配置分层结果，不让固定manifest或更大worker数替模型优劣和完全可复现签字。

<!-- source-family:SF-2025-ARXIV-2510-12617 -->

如果静态图上的采样过程可按既定随机状态重建，读取计划还可以先于特征物化：离线枚举各batch的节点标识、偏移与本地/远端归属，将这份元数据流式写入SSD，再按当前epoch的访问频率预装远端hot features，用有界队列为trainer准备后续batch，并在epoch边界切换下一份cache。[RapidGNN同家族扩展的受限路径](https://arxiv.org/html/2509.05207v1)把计划、特征驻留和实际消费分开；它继承窗前稿的双buffer/prefetch，新增的外存元数据并不使离线枚举、磁盘空间和回读免费。Cache miss或队列未准备仍须走原取回路径，换图、feature或采样身份后应重新核验计划，固定seed与hash也不能自行证明独立采样、无偏梯度或故障后精确重放。Hotcache/队列只是部分feature预算，完整dtype、图与模型状态、元数据及准备费用仍需结算；较少network fetch不等同比例step加速，增加devicecache还会占显存。访问模式不稳、计划成本难摊或训练质量退步时，保留在线采样、普通cache/prefetch与独立checkpoint cursor，不由一次正常收敛曲线取得全部训练语义不变的保证。
<!-- source-family:SF-2025-ARXIV-2505-10806 -->

训练 batch 的读取粒度也可下沉到 storage：client 仍先决定 sampling，再一次提交有序对象列表，storage data-transfer 路径按该请求序列流式返回，减少逐样本 GET 的协议与调度开销。对象可并行取回，但较早项拖延会形成 head-of-line 等待；默认遇错终止，显式启用容错后才用 missing placeholder 保持位置，consumer 必须决定如何处理缺失，不能静默把占位当有效样本。这是有序批取接口，不是训练 cursor、故障重放或 global batch 原子提交。内存压力的 429、CPU/disk backpressure、批大小与重试上限都属于 admission 成本。[GetBatch 的受限训练对照](https://arxiv.org/html/2602.22434v1)中随机逐对象取回的尾延迟更高，顺序 shard 读取却更低而牺牲随机采样自由，不能由局部最高加速推出全负载最优；请求列表、placeholder/错误规则与消费策略须一起验收。小批、简单顺序读取或错误语义未验证时，原 GET/shard 路径仍合理，读取优化也不替代下一节的发布与回收协议。<!-- source-family:SF-2026-ARXIV-2602-22434 -->

### 从 Shard 可见到 Batch 原子发布

不可变 manifest 解决了“训练读的是哪一版数据”，却不自动解决对象存储中 producer 与 consumer 并发时的
可见性边界。最简单的旧路径是让 worker 各自写 shard，trainer 看到对象就读取；在单 producer、写入完成后再
启动训练时，这种方式足够直接。在线预处理、跨 worker packing 与持续训练并存后，单个对象存在不再意味着一个
global batch 已完整、顺序一致且可以安全回收。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09994:start -->
更严格的数据平面把 global batch 作为原子 commit unit：producer 先写带 checksum、sample range 与 batch epoch
的对象，再发布 batch manifest；consumer 只推进到已提交 manifest，并以独立 consumption cursor 确认使用完成；
GC 只能依据成功 distributed checkpoint 已持久化的 consumer cursor／watermark，在全部仍受支持的恢复点都不再需要相应数据时回收；仅消费 acknowledgment 不证明 rollback 已不需要它。状态所有权由此分成
`object bytes → producer`、`batch visibility → manifest owner`、`consumption progress → trainer`、`reclamation → GC policy`。

这条路径避免 partial batch、重复消费和过早回收，却引入 manifest 协调、元数据读放大、迟到 worker 与 orphan
object 清理。对象存储的一致性语义、batch size、worker 数或 recovery policy 改变后必须重新验证；离线静态
dataset、单 consumer 或可以整体重跑的小任务仍可使用 shard manifest + checkpoint cursor。现有实验只支持其
公开的对象存储与 64-GPU workload，不证明任意数据湖、训练框架或生产 tail 下都有相同收益。
[受限证据：arXiv:2605.09994v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09994:end -->

### Data Contract 要延伸到整次 Pipeline Commit

单表 snapshot 原子性无法防止多表 pipeline 在中途失败后暴露部分新状态。当人与 Agent 并行修改数据逻辑时，可重现还需要把 typed table contract、Git-like data branch/revision 和 transactional run 连成一个 commit protocol：先在隔离 revision 中验证每个 transformation boundary，再以单一 pipeline commit 发布所有输出，失败时不移动 authoritative head。

这使 schema mismatch、dev/prod drift 和 partial publication 在提交边界更可见，但以版本图、多表事务、冲突解析和更高存储成本为代价。单 writer、单表或可容忍中间态的离线任务仍可使用普通 snapshot；公开证据是系统设计、轻量形式模型与反例，不证明高并发生产吞吐、崩溃恢复或任意 connector 的 exactly-once。<!-- source-family:SF-2026-ARXIV-2602-02335 -->

### AI for Science：实验记录不是普通文档语料

科学数据除了来源和许可，还需要 protocol、instrument、unit、calibration、sample/batch、环境条件、negative result 与人工修订。论文正文中的结论、补充材料中的测量、实验室原始读数和模型生成的 hypothesis 不是同一 Evidence Level；若在解析时压成无类型文本，模型会把推测、观察与结论混为同一 truth source。

```text
physical sample / simulation state
-> instrument and protocol revision
-> raw measurement
-> calibrated / derived artifact
-> human interpretation or model-generated hypothesis
-> training example and loss-bearing region
```

`TRAIN-DATA` 只拥有 acquisition、schema、provenance 与 mixture；第66章判断 derived artifact 能支持什么 claim，第81章组织实验/仿真 Workflow，第72章限制危险材料、隐私数据和现实执行权限。AI for Science 因而是跨 owner 的领域组合，不需要独立 Part。

## 来源撤回之后：Unlearning 要对齐 Counterfactual Optimizer State

删除数据后只修正当前参数，适合无状态或近似一阶更新；带 momentum、Adam moments 或 L-BFGS memory 的 optimizer 还保存“如果从未看过该数据，本应不存在”的历史方向。完整删除合同应比较 counterfactual parameter、optimizer memory 与下一步 update，而不是只测当前输出忘记率。

重建这些状态可能接近重训成本，近似修正又会留下残余。高影响删除应保留训练 lineage、optimizer revision 和 matched retrain audit；无法证明等价时标记近似 unlearning，不把一次行为测试升级为完全擦除。

<!-- source-family:SF-2026-ARXIV-2605-17590 -->

多模态遗忘还应先说清删除哪条访问路径，而不把某实体全部相关监督一起反向训练。若目标只是不再由图像识别该实体、仍允许文字知识，可冻结LLM，调整视觉encoder/projector，对forget与retain分别测带图VQA和去图QA，再以原视觉模块的retain features作为蒸馏参考。[VKD的受限分支](https://arxiv.org/html/2512.11325v1#S3)将输出级遗忘与中间表示保持分开，mask/pruning只提出可改支集；冻结文字权重不证明所有文字行为保持，较低VQA也不证明实体数据的全部训练影响被删除。<!-- source-family:SF-2025-ARXIV-2512-11325 -->

访问路径的定向修改适合已声明的近似行为目标，不替完整隐私删除或matched-retrain。视觉teacher、保留人口与α/β改变遗忘-效用取舍，重学少量target样本仍可恢复知识；表中retain反退和重学方向张力不能被一个平均forget分盖掉。全部target注入/原训练、teacher forward与驻留、mask/prune、局部更新及多模态残留/重学回归都付费，局部每epoch计时不是全生命周期省费。目标路径、支持或严格删除资格不合时，保较温和修订、明确近似标记、原checkpoint与匹配重训审计，不由只改视觉模块批准不可恢复和无损。

对masked-diffusion语言模型，忘记目标还可以在每个部分去噪状态上定义，而不只降低完整答案的概率：保留同一已揭示response状态，把训练中的prompt-conditional分布拉向冻结初始模型在全mask prompt下的分布；对anchor概率取幂并归一，零指数给均匀目标、一指数保原prompt-masked anchor，另以retain重建约束无关知识。这个endpoint比无目标地持续梯度上升更明确，但anchor仍读已揭示response，也可能保有目标事实；匹配局部条件分布不证明互信息归零、模型从未学过数据或不可重新提取。<!-- source-family:SF-2026-ARXIV-2605-18253 -->

[MDU的TOFU/RWKU有限对照](https://arxiv.org/html/2605.18253v1#S6)中，低指数可能乱码或空输出，高指数也会以流畅假事实替换原答案，部分retain/world-facts反退；低Rouge、伪重建概率与较好median不能合成认证删除，亦不应掩盖mean尾部。随机训练mask-state不涵任意generation/remasking或适应性提取，少量作者/实体和AR-loss的特定MDLM替换限制比较；冻结anchor、条件前向、retain训练和独立残留检查均付费。目标或utility失配时保留原checkpoint、较保守目标及matched-retrain审计，不让拒答、乱码与错误替换在一个forget分数里取得同样隐私资格。

表示层的遗忘还可以先限制可改支集，而不对全部参数施加同一forget目标：分别从文字与视觉条件下的梯度敏感性提出跨层神经元路径，再只在选中支集上训练forget表示朝随机方向、retain表示贴近冻结参考。[受限路径编辑分支](https://arxiv.org/html/2511.06793v1#S3)把发现、干预和保持分开，却不使逐层greedy成为全局最优路径，局部归因也不能认证这些位置独占目标知识。清零选中路径检验影响、只保路径检验充分性，以及用随机target训练选中参数，是三个不同动作；activation mask与可写weight/训练梯度/导出是否同时存在须明确，不能把一个pruning示意补成可执行删除配方。图文配对、候选/插值基线、path预算、真实修改对象、随机target与冻结参考应共同绑定，归因印式或mask生命周期未闭时不借IG/Fisher名称认证完整性。更低forget回答率可来自表示错位、乱码或拒答，retain分数亦会退步；重新读出、改写访问及匹配重训才分别检验残留与保留，随机重定向不是数据从未训练过、参数删除或隐私证明。全部双模态逐候选前后向、路径搜索/状态驻留、原训练与局部更新、独立forget/retain及跨模态访问回归都付费。支集、导出或真实删除资格不足时，保较温和修订、原checkpoint与matched-retrain审计，不由少改神经元、连贯路径或低输出分批准不可恢复、无损保留和净省。<!-- source-family:SF-2025-ARXIV-2511-06793 -->

行为层忘记之后，还可以检查被删除类别在不同深度是否仍形成可利用的表示。一条训练分支给早期层增加辅助模块，用多层 contrastive supervision 将 forget features 拉向 retain population，同时保持 retain classification；模块在训练后移除，部署仍使用原 backbone/classifier。[EraseClean 的 exact-v1](https://arxiv.org/html/2602.05375v1)只支持 ResNet/Swin 的有限图像类别删除，不证明 LLM 知识或完整数据影响已擦除。CKA 变化和由有限 critic 构造的 IDI 只是表示审计，不能取代 matched retrain、lineage 或 optimizer-state 合同；辅助模块的额外训练也必须计费，所测 retain accuracy 存在低于对照的切片。多层监督不稳、retain 行为退步或删除要求更严格时，应回退原近似方案并加强残留检查，或采用 matched retraining，而不是凭一个 probe 分数认证删除。<!-- source-family:SF-2026-ARXIV-2602-05375 -->

残留 probe 还必须与从未使用删除样本的参考训练对读。普通分类输出下降，可能只是 final classifier 与特征错位；用含 forget 标签的数据重新训练 linear probe，又把新监督引入审计。若 retain-only retrain 也能从表示识别该类，probe 高分只能支持类别可迁移/可分，不能证明特定样本仍有因果影响或隐私删除失败。[有限图像 unlearning 对照](https://arxiv.org/html/2604.08271v1)通过 classifier-only 与 class-mean-feature 绑定暴露这个区别，后者降低部分 feature 可读性却又提高 forget 输出、付出 retain 代价；不能把 probe 越低一律当更接近 matched retrain。新 probe 训练、标签、删除/保留切片与重训参考均计费，严格删除需求仍回到 lineage、匹配重训与已声明攻击面，而非用输出抑制或表示分数替完整反事实验收。<!-- source-family:SF-2026-ARXIV-2604-08271 -->

面向生物特征的删除验收时，类别头、平均检索质量和最前一个返回对象是三份证据。目标身份集合的平均精度可以下降很多，但只要第一候选仍常命中，就不能宣布实际检索已经忘记；同时要对同一参考图库与干扰人口量保留身份的服务损伤。[受限人脸遗忘评估](https://arxiv.org/html/2512.13317v1#S5)所测剩余首位召回仍约为一半，训练中的显式保留项未实际启用，不能将其归功于保留目标。应保存原持有范围、删除和保留人口、匹配重训、检索版本与独立访问回归，并计重新训练与审计费用。仍能匹配或参考不可靠时，保明确近似标签、图库删除与真正访问限制，不从单一距离、平均精度或观察期内无命中批准彻底删除。<!-- source-family:SF-2025-ARXIV-2512-13317 -->

### 从事后遗忘到训练时预留可撤销分支

事后修参数难以证明完整删除，因而还可以在训练结构里预留可撤销边界；但停用一条可寻址分支与抹去全部信息影响仍是不同合同。下面分别看来源路由、授权状态与遗忘审计，来源身份和补充证据边界留在章末 Review notes。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-13873:start -->
训练完成后再从共享 backbone 中精确移除某个来源，代价接近反事实重训且很难证明无残留。若 source-level revoke 是设计期硬需求，可以在训练时把共享表示与 source-addressable sparse sinks 分开，让 source identity、路由和 sink revision 成为模型资产；部署时禁用 sink 只撤销该可寻址分支，不宣称 backbone 从未接触信息。它用额外参数、路由与严格 lineage 换快速撤销，来源重叠、标签错误或信息泄入共享表示时仍须重训或隔离。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-13873:end -->

另一分支把可撤销表示封装在带 passport 的 adapter / LoRA 中，由独立 authority 验证生效配置与 credential 状态。它增强的是“当前部署是否加载被授权分支”的可审计性，不是 information deletion proof；密钥、hypernetwork 或 verification tolerance 失效时必须冻结资产并回退重训/隔离。两条路线都说明：可撤销性应在训练结构中预留，停用凭证不能静默改写成法定遗忘。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-17122 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16110:start -->
完整 retain-only 重训或大量 shadow models 太贵时，一种补充审计从保留人口抽取与 forget set 不相交的子集，
另训 verification model，再比较它与待审模型在 forget 输入上的输出一致率；不一致时，按协议调整子集并继续训练或
重训验证模型。[这条 proof-of-ignorance 分支](https://arxiv.org/html/2606.16110v1#S3)减少了对完整重训基线和大量
shadow models 的依赖，不是所有 unlearning 验收都必须使用的方案，也不是零训练成本。

子集代表性、训练随机性、一致率阈值及 provider 是否依协议构造验证模型，都应与攻击面、误判边界和费用一起保存。
训练样本不相交只界定直接曝光，不证明两份模型没有共享语义知识；有限输入上的输出一致也不等于参数、optimizer
state 或任意提取攻击下的反事实等价。需要更强删除保证、验证子集不可信或行为比较失配时，仍应回到匹配重训、
独立残留检查与明确的近似标记，不能由 proof-of-ignorance 的名称签发完整删除证书。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-16110:end -->

### Reasoning-trace Bypass 先排除 Parser 与 Prefill 差异

同一被删除知识在普通问答拒绝、加入 reasoning trace 后又出现，不必然说明 weights 保留了知识；format/parser、system prefix、prefill 长度、seed 与 decoding 也可能改变 elicitation。Unlearning evaluation 必须冻结这些身份，并用 matched intervention 逐项隔离。

该协议提高因果解释，却增加实验矩阵与重复运行。若只观察单一 prompt gap，应报告 bypass evidence 而非 weight-level memory；只有在输入路径对齐后仍稳定恢复，才支持更强残留结论。

<!-- source-family:SF-2026-ARXIV-2605-18891 -->

## Streaming 与随机性

大规模数据常无法先完全 shuffle 到单机文件。系统会在 shards、workers 和局部 buffer 上执行多级随机化。

这里要区分：

```text
statistical shuffle quality
deterministic replay
distributed worker partition
```

Shuffle buffer 太小可能产生 source clustering；不同 worker 重复读取会改变样本权重；故障恢复若只恢复 optimizer step 而不恢复 data cursor，可能重复或跳过数据。

所以 data loader 不是训练外围组件。它参与定义实际 `q(x)`，并与第 35 章 Checkpoint 的可恢复状态直接相连。

样本顺序相同，供数方式也可以不同。Python 变换占主导时，多进程能绕开 GIL，却要支付 worker 启动、跨进程交付和组批成本；解码与变换主要在不持 GIL 的原生算子里执行时，可以在同进程里并行这些阶段，并把结果交给同一份 pinned batch 缓冲。[SPDL 的受限对照](https://ai.meta.com/blog/spdl-faster-ai-model-training-with-thread-based-data-loading-reality-labs/)在本地 ImageNet/JPEG 上分别测了冷启动和热态供数：启动差异并不保证稳态也胜，worker 多时进程基线能反超，且两条路径的媒体算子不完全匹配。文中的 H100 ViT 评估不是训练步吞吐。选择时先固定数据人口与顺序，再分开测解码、组批、H2D 和实际消费者等待；变换仍受 GIL、隔离需求或热态吞吐主导时，保留进程路径。<!-- source-family:SF-2024-META-20241122-SPDL -->

多个独立实验若在相近时间消费同一数据集与批次语义，可以把读取和变换移到一个共址 producer，再把已物化张量的句柄交给各训练进程。[TensorSocket 的受限实现](https://arxiv.org/html/2409.18749v1#S3.SS2)等活跃消费者取到批次并 ACK，才释放 producer 对该批次的引用。消费者仍持有的张量继续存活，ACK 只确认取到批次。小缓冲只能吸收有限的进度差，持续落后的消费者会让较快进程等候。开头短窗口内可暂缓其他消费者、让迟到者追上，错过窗口就等下一 epoch。跨 GPU 搬运、缓冲驻留和等待回收都要计入供数预算。需要独立 shuffle 或在线变换、进度差过大或对象生命周期无法核实时，保留各自的 loader。<!-- source-family:SF-2024-ARXIV-2409-18749 -->

分块首先是读取与驻留策略，不是算法更新的定义。文件迭代器只保证每次搬入有限数据；trainer 还要声明一次更新消费哪些样本、是否需要跨块统计、能否重访旧块。外存算法可以按需取回各块，仍针对同一个逻辑数据集构造更新；[XGBoost 官方外存接口](https://xgboost.readthedocs.io/en/stable/tutorials/external_memory.html#overview)便将批量缓存读取与树的构造分开。反之，每读一块就只在该块上继续训练，改变了更新所见的人口与顺序，不能由“累计读完全部文件”推出与完整数据训练等价；加载旧模型也不自动补回旧样本或算法状态。

因此数据合同应把 `IO chunk / logical dataset / update population / revisit policy` 分开：固定 schema、标签与样本权重，保存块身份、顺序和游标，检查算法要求的全局统计或可重读能力，再交给第28章定义实际 batch、累积和更新。较小块降低峰值内存，却增加解码、请求、重复扫描和随机混合成本；压缩字节也不代表展开后的训练数组大小。在线增量更新在流式任务与明确遗忘策略下可以合理，但要用独立时间/分组切分比较保持与新数据适应，不把它当成无损的内存优化。算法不能满足所需访问语义时，应采用其受支持的外存/分布式路径，或显式将顺序增量训练作为不同实验验收。

一次更新里样本彼此扮演什么角色，也属于数据身份，而不只看各来源累计占比：在以同主体两份观测为正例、同batch其余样本为负例的对比目标中，全局混批会让跨来源差异进入分母，按来源成批则让竞争主要发生在来源内部。[受限组批对照](https://arxiv.org/pdf/2509.10369v1)支持把这种选择作为独立条件，不证明同域组批普遍去除shortcut或所有迁移更好；二维去簇也不识别唯一设备因果。即使计划使用相同数据集合和边际配额，仍须保存实际配对、batch来源组合、曝光与pretrain/head划分，再分别验本域保持和目标域行为；head外部域若已参加无标签预训，不应称完全未见来源。配对治理、预处理、组批/预训、head搜索及完整回归均付费，部分本域或目标指标可退步，不能把更高平均值当作同预算收益。来源标签不可靠、负例误配或目标回归时，保留原全局混批、可信配对/独立编码与分域验收，不由更多来源或局部去簇自行批准泛化。

<!-- source-family:SF-2025-ARXIV-2509-10369 -->

当数据压缩与 worker 分配同时发生时，只做语义聚类或只做均衡切分都可能改变实际 exposure。更稳健的路径是先以可审计 proxy 建 coverage clusters，再在保留稀有/安全样本的前提下约简，随后按 DP worker 容量分配并记录加权更新；cluster coverage 与 worker exposure 必须分别验收。它以近似原分布换吞吐和存储，proxy 漂移或长尾不可识别时应回退较弱压缩或原始采样。

<!-- source-family:SF-2026-ARXIV-2609-12584 -->

### 输入流水的吞吐与顺序是不同合同

固定 worker 和静态 stage 配额便于复算，在输入形态稳定时足够；异步多模态准备流水线的实测吞吐却同时受到上游 starvation、下游 backpressure 和连续 batching 影响，不能直接当作该 operator 的独立容量。观测应绑定 operator/config revision、输入分布和邻接负载状态；配置切换后旧样本可能失配，应 invalidate 受影响观测、重新 warm-up，再让容量估计提出调参。Trident 的受限分支先用 EMA 与有效样本，再以过滤后的样本更新 GP；估计器和搜索只拥有 proposal 权，不等于已执行可行配置。

[Trident v1 §4–6、§8.3–8.7](https://arxiv.org/html/2603.02075v1)把内存概率约束的调参、资源/placement 提案与实际 rolling transition 分开，当前切换完成前缓冲后续建议，solver 未完成时继续旧可行路径。内存 surrogate 仍出现 OOM，分布变化检测也可能漏报；观测、搜索、异步求解和切换增加成本，不能由联合优化标签推出零 OOM、任意流水线的全局最优或无损恢复。本次不采用原文 placement 流约束公式的正确性保证；可行性或观测身份不明时冻结配置、重新量测或退回固定配额，既有 data cursor、batch 身份与统计随机性检查继续独立成立。<!-- source-family:SF-2026-ARXIV-2603-02075 -->

数据流水还有一层顺序：配方定义哪些样本留下，执行器则决定怎样少做无用工作。固定配方最容易重放；只有确认两道过滤读同一份不变的记录、判断可交换，并且不改变要求保留的错误或副作用，才能交换它们的物理次序。[Data-Juicer 2.0 首发预览 §5.5.1、§6.2.1](https://dail-wlcb.oss-cn-wulanchabu.aliyuncs.com/data_juicer/DJ2.0_arXiv_preview.pdf)从待处理数据中抽少量随机样本探测算子速度，在可交换组内调整顺序，连未融合的过滤器也可参与。选择顺序还要看上一道通过多少样本：先做一个便宜但几乎全放行的过滤，未必比先做较慢却能淘汰大量样本的过滤省钱。这是执行成本分析，不是论文已证明的全局最优。含变换、跨样本状态或可观察副作用时不要越过依赖；探测开销、样本代表性、留存集合及错误语义须与固定配方对照，验证不过就保持原顺序。<!-- source-family:SF-2025-ARXIV-2501-14755 -->

多模态输入的资源分配还可以改变决策时机与目标：在视频解码和 collation 之前，样本只是轻量 descriptor；展开成张量后再均衡，可能先支付大块数据搬运。当前 GPU 的 compute window 给出了下一 batch 应当 ready 的时间，因而 CPU 预处理不必只追求整批 makespan 最小，而可按各 rank 的 readiness miss、队列、输入 I/O 和送达费用选择位置。本地可按时准备时优先保持局部性；仅当预计收益足以覆盖网络及额外开销，才借用 remote CPU，本地预计逾期时远端更有吸引力。控制侧只路由 descriptor，展开后的 payload 绕过 Coordinator，不能让全局可见性变成中央张量瓶颈。<!-- source-family:SF-2026-ARXIV-2611-09411 -->

[这条受限数据平面](https://arxiv.org/html/2611.09411v1#S3)先按 token/profile 对 descriptor 粗均衡，再仅在预期 straggler 节省超过搬运成本时，对已物化样本作第二层重分配；task identity 仍用于按 iterator 顺序交付，不由先完成者改写消费顺序。Local DataServer 间的 accelerator collective 与 remote sidecar 的 CPU 网络路径是不同通道，不能由局部 all-to-all 速度代替整个输入流水。Profile、heartbeat、prefetch buffer、collective 和重分配均付费；有限同 CPU 配额对照中更高吞吐与更少 deadline misses，仍可伴更差的 input-wait p95，增加远端 workers 也可能因争用跌到原路径以下。输入形态、窗口预测或净费用失配时，减少迁移、保留 rank-local DataLoader 与静态配额，并继续独立验数据顺序、batch 发布和训练质量。

反压不应在批次离开调度器队列时就解除：下游迭代器如果预读并继续持有批次引用，对象存储里的数据仍可能无法释放。简单的队列计量在没有独立预读时足够；接入异步消费者后，必须把未释放的字节归到正确的流水线末端。[Ray Data 2.55.0 的实现](https://github.com/ray-project/ray/blob/ray-2.55.0/python/ray/data/_internal/execution/resource_manager.py#L178-L234)将外部消费者上报的预读字节只计入唯一末端算子的输出占用，不把普通预先存在的输入当作本次执行新产生的内存。这样反压能看见队列外的持有量，也避免同一用量再记一次总账；它仍是对象存储的局部估算，不覆盖所有进程或内存层，不能替代真实内存峰值与 spill/OOM 验证。估算不可靠或余量不足时，先约束预读深度，再复核实际占用和吞吐。

<!-- source-family:SF-2026-RAY-2-55-0-EXTERNAL-CONSUMER-MEMORY -->

### 时间顺序也是 Data / Objective Identity

随机 shuffle 在样本近似平稳、目标不依赖事件顺序时能改善优化混合；事实随时间演化时，它会把旧状态和新状态当作可交换证据。Temporal corpus 应保存 snapshot time、ordering policy、dedup revision 与重复率，并明确训练是在学习“某时点事实”还是“变化规律”。Data pipeline 拥有顺序与版本，trainer 不能在 run 内静默重排后仍复用同一数据身份。

按时间组织能改善事实绑定和时序评估，却削弱 i.i.d. 假设、降低混合随机性并可能放大短期偏差；非时间任务或数据稀疏时，shuffle 仍是更稳健的基线。arXiv:2605.22769v1 的实验只支持其 corpus、ordering 与评估协议，不证明所有预训练任务都应采用时间顺序。

<!-- source-family:SF-2026-ARXIV-2605-22769 -->

即使顺序和快照都记了下来，统一写一个“知识截止日”也不等于模型对每个来源都学到了那一天。能拿到语料 lineage 时，先按来源核对快照和去重后的留存；拿不到时，可以对同一来源的不同时期版本计算相对困惑度，观察哪些时间切片与模型更吻合。[Dated Data 的版本探针](https://arxiv.org/html/2403.12958v1#S3.SS2)在已知训练人口中对照了这种曲线：同一份网页可能经不同抓取批次、镜像或近重复出现，低点会受这些版本的留存权重影响。曲线因此适合提示应复查哪个来源，不证明某篇文档训练过，也不证明模型能答出该日期前的所有事实。对外发布截止日时，应分开写明声明口径、可审计的来源快照与去重策略，以及用于验证的时间切片；评价只依赖一个可信冻结语料时，单独记录其快照就已足够。<!-- source-family:SF-2024-ARXIV-2403-12958 -->

### 时间边界必须由执行环境逐轮拥有

给搜索轨迹附上一句“不要使用截止时间之后的信息”，在工具可信、单轮查询且所有结果都带可靠时间戳时实现最简单；一旦 Agent 会改写查询、连续搜索或打开新页面，prompt 只表达意图，不能限制后端实际返回什么。事后删除明显越界的完整轨迹也不够，因为未来信息可能已经改变了前续 query、停止条件或证据选择。

更严格的数据生成分支把 cutoff 变成版本化的 environment policy，在每一次 tool transition 上执行：查询进入只读的时间截断后端，结果只有在 publication time 可解析且不晚于 cutoff 时才能成为 observation；缺失或不可解析的时间戳按 fail-closed 处理。这样生成的 trajectory 还应同时保存 cutoff revision、query/result identity、被拒原因和最终训练样本 lineage，使“当时能看见什么”成为可重放的数据合同，而不是 prompt 中无法审计的愿望。

这条路径用较低的 teacher 即时准确率、更多搜索调用与召回损失，降低未来证据从工具路径进入监督的机会，而不是交付零泄漏语料。网页时间戳错误、旧时间戳页面中的较新内容、搜索索引缓存或 teacher 偏差仍在，工具 cutoff 也不改写 teacher 参数中的已有知识；来源时间无法核验时应拒绝样本或进入人工 provenance review。任务本来就要求消费当前信息、事实没有历史 cutoff，或可信 snapshot 已冻结时，普通实时检索与离线 snapshot 仍是更合适的旧路径。Exact-v1 的 forecasting/search 实验支持 hard environment restriction 在其数据、搜索后端和 Qwen3-8B/32B 训练设置中优于 prompt-only 控制，但其[内容审计与限制](https://arxiv.org/html/2607.25554v1#S6.SS1)仍保留 content leakage，不能外推为任意工具环境都已消除 temporal leakage。

<!-- source-family:SF-2026-ARXIV-2607-25554 -->

## 数据质量不能只看 validation loss

Validation loss 能回答 held-out distribution 上的平均预测质量，却可能掩盖：

- 某些语言或领域退化。
- Memorization、PII 与版权风险。
- Benchmark contamination。
- Toxicity、安全与偏见。
- 长上下文、代码执行或事实时效性问题。

数据实验应把 model outcome 与 pipeline changes 连接起来。至少同时记录 token-level loss、能力切片、memorization/privacy tests、数据覆盖和训练效率。

DataComp-LM 一类 controlled data benchmark 的价值也在这里：保持模型与计算预算相对可比，才能把质量差异更可信地归因到数据策略，而不是隐藏在规模变化中。

### pass@1 提升可能掩盖 Solution Coverage 收缩

只优化最可能成功路径会提高 pass@1，却可能把 base model 的多个有效 reasoning forks 压缩成单一路线，使 pass@k 或分布外恢复能力下降。数据构建应显式保存 decision points 与替代分支，训练和评估同时报告单次成功与多样覆盖：

```text
problem + verified solution forks
→ decision-point-aware synthesis
→ training mixture
→ pass@1 + pass@k + diversity/validity slices
```

鼓励多样性会增加生成、验证和训练成本，也可能保留低质量噪声；不存在多解需求或部署只允许确定输出时，聚焦最优路径仍合理。作者观察只属于其 reasoning task 与 decoding，不证明所有 post-training 都会收缩覆盖。

<!-- source-family:SF-2026-ARXIV-2605-17026 -->

## 本章在知识树中的位置

```text
Raw sources
-> provenance / policy
-> parsing / filtering / dedup / decontamination
-> domain mixture q(x)
-> tokenize / pack / shard / sample
-> Pretraining loss
-> Checkpoint capability
-> Evaluation and feedback
```

本章定义能力生产链的输入分布。第 28 章解释 next-token objective 怎样消费这些 tokens；第 35 章负责保存 data cursor 与 dataset identity；第 66 章再把 evaluation dataset、contamination evidence、slice 与 deployment population 组织成评估契约。

## 从机制演进到系统设计

训练数据从静态语料集合演进成有版本的生产系统：采集和过滤决定候选分布，去重与 repeat policy 决定 compute 是否反复消费同一信号，mixture/controller 决定不同 domain 在训练阶段获得多少预算，synthetic-data pipeline 则把 generator、validator 与 lineage 引入数据面。

新的控制能力改善覆盖和成本，却会引入 controller reward 偏差、合成错误放大、semantic near-duplicate 漏检和 provenance 断裂。数据 owner 因而必须保存 source、transform、sample、split、mixture、checkpoint consumption 与删除证据；行为或 feature attribution只能提供复核线索，不能替代删除/重训对照。固定 mixture、人工抽样和保留原样本仍是 drift 或归因不可靠时的 fallback。

## 自检问题

1. 为什么训练数据应被视为行为 specification，而不是被动原料？
2. Domain mixture 中 `alpha_k` 怎样影响梯度频率？
3. Documents 占比与 tokens 占比为什么可能不同？
4. Quality filter 为什么会产生新的选择偏差？
5. 为什么 collection protocol 本身也是训练分布 specification？
6. 为什么顶层 dataset license 不能替代 partition-level policy？
7. `80/10/10` 为什么不能单独证明 evaluation split 无泄漏？
8. Data tag 为什么可能同时训练一条 compute 或 mode policy？
9. 为什么 constraint-derived verifier 仍可能与 generator 共享 blind spot？
10. 去重为什么会改变经验风险，而不只是节省存储？
11. Training dedup 与 benchmark decontamination 有什么不同？
12. Packing 需要同时维护哪些边界和 masks？
13. 为什么 dataset name 不足以支持可复现训练？
14. Data cursor 为什么属于 checkpoint 状态？
15. Validation loss 为什么不能单独证明数据更好？
16. Failure-driven synthetic curriculum 为什么必须区分 baseline blind spot、harness failure 与真实任务难度？

## 小结

数据 pipeline 通过过滤、去重、配比和采样构造训练分布 `q(x)`。模型优化的不是抽象的“互联网知识”，而是这条 pipeline 实际提供、按特定频率出现的 token sequences。

回到订单例：采集保留规则完整与规则缺失两种输入，去重时不把反转结论的边界条件误删，配比则给较少见的缺规则案例足够曝光；是否真的学会追问，要用独立的模板与规则组合检验。仅调高某类数据的比例，不能补回原池里不存在的条件，也不能证明模型没有记住测试题。

更可靠的数据系统必须同时管理采集协议、质量、覆盖、partition ownership、许可与 consent、重复、污染、
provenance、合规和可复现性。数据决定能力生产的上游边界，也决定后续任何 loss 下降究竟代表什么。

至此，Part III 定义的 observation、state 与 action 语义，已经成为带来源、可见边界和有效 loss 位置的训练输入。下一章 [Pretraining](28-pretraining.md)接手的不是抽象语料量，而是这份实际曝光分布：目标函数如何产生梯度、optimizer 怎样提交更新，以及预算与训练状态怎样决定学到什么。

## Review notes

- [Mixtera v1](https://arxiv.org/html/2502.19790v1) §5.2–5.3、§6.1 Fig. 6；仅用严格配额与耗尽重分配的区分，不以实际样本替代有效 loss token，也不归因普遍吞吐与收敛。未复现。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)。

- `SF-2025-ARXIV-2507-07498`：Daily 2025-07-12，精确 v1 §3–4、Limitations，2+1+2=5。只采用参考程序与学生输入分离的数据合同；MATH-test 用于选点，不作为独立迁移证据。保筛选、判分与完整制数成本。写前复核及实际写后状态见[当日证据](../../papers/2025/07/_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)。

- `SF-2026-ARXIV-2602-12237` — [Olmix v1 §4–5](https://arxiv.org/html/2602.12237v1#S4)：离线域集变化时，只复用未变域的相对份额；需求耦合时重估部分旧域。保留全重算对照、代理预算与下游结果分开、理论的对数线性条件；未运行训练，不采用跨规模／在线最优与端到端节省结论。


- `SF-2025-ARXIV-2512-15675`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1 §4–6/T1–4/7，R52。保固定1M合成、同epoch曝光、clean/组合退步、best-of-3与18→48秒/epoch另计生成，未核代码/复现。不把FID与VGG特征类比写成因果。

- `SF-2025-ARXIV-2507-03673` — Tesla，Daily2025-07-09窗July8；本人§28/soleR61 exact-v1III～V/TI～IV必要复用，2+1+2=5，仅开放tag/人工merge/cluster→组内pair参照→SFT consumer差额深入。保原3ep-v1k15ep/refine共变/低频遗漏、winrate定义可>1非167%概率、反退/全费；不采global quality或普适selector最优，未核代码复现。完整PRE/SAVE/全自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04269` — Tesla，Daily2025-07-09窗July8；R40 exact-v1§3/Alg1/4.1～4.3/T1～5复用，2+1+2=5，仅Fiedler±排序身份/抽样与数量分责反证域深入。保逆loss-vabsphi、奇n两floor/sigmoid日程未齐、CIFAR同FLOPs80.42低80.98及全feature/谱费；不采普遍数据价值/精确完整selector，未核代码复现。PRE/SAVE/全自读/同sole实际POST后到。

- `SF-2025-ARXIV-2507-03302` — Tesla，Daily2025-07-09窗July8，2+1+2=5；writer exact-v1§3～6/T5～12必要与same soleR68复用，仅独立OOD teacher/扩类→闭target标签consumer gap深入。保171/162类、IDτ.95/OOD0、COCO strict-v-GT过滤/webtarget搜索权限、自teacher加OOD反退、353Mteacher对40Mstudent/80ep与全费；Eq10不补唯一recipe，不采开放集真值/无附加监督，未核代码复现。PRE/SAVE/完整自读/同sole实际POST依后到事实。

- `SF-2025-ARXIV-2507-03331` — Tesla，Daily2025-07-09窗July8，2+1+2=5；writer exact-v1§2～4/T1～4与same soleR68复用，仅固定教师difficulty histogram→合成池配额consumer gap深入。保三10class/5×生成池/ResNet50代理、IPC10Scale37.4低Slope37.8而非Hill、4×池更优/6×反退、三run和全DiT制备/评分/搜索费；Eq2不当recipe、IB不当已证MI最优，未核源码复现。PRE/SAVE/完整自读/同sole实际POST以后到事实。

- `SF-2025-ARXIV-2507-03168` — Tesla，Daily2025-07-09窗July8，2+1+2=5；writer精确v1 PDFpp1～16必要，same sole R68标准/鲁棒域复用，仅加外定时钟→输入支持的owner差额。保blur/color/FFT power区别、48格搜索、两H100及epoch表述不齐、shape分母与accuracy代价、随机噪声不等自适应blackbox、PGD未披字段及全费；不采人类机制/认证防御，未核源码/复现。PRE/真实SAVE/完整自读/同sole实际POST依后到事实。

- SF-2025-ARXIV-2508-01326 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §2.1–2.4/3与R13标准必要，2+2+2=6，仅seed标签/probe→生成后难度人口回测gap深入。保teacher标签非truth、R1/V3及2T起点/40B中训/1:1KnowEdu混杂、300H20/256Ascend910B完整费/反退；不采无污染/唯一因果或STEM领域内容，未核代码复现。PRE/SAVE/POST依本日实际层。

- `SF-2025-ARXIV-2507-03253` — Daily2025-07-09窗July8，exact-v1 §3.1～3.3/4.1～4.3/T1～4/A1必要，2+1+2=5，仅自由精修→删除span程序/执行身份gap深入。保teacher12480H800h、等20B训练tokens非同总费、DataMan4.86%质量反退；opcode不授全局Levenshtein最优，删除不授语义保真；未核代码/复现，PRE/SAVE/自读/POST以后到实际记录为准。

- `SF-2025-ARXIV-2507-02310` — Daily2025-07-05，exact-v1 III-A–D/IV/V必要/VI，2+1+2=5；仅已标同类drift→class flush/重采gap深入。保固定预训detector与from-scratch learner分责、最高permutation/三run、tiny500失败及错误清空风险/全费；不采未核III-E理论或无监督普适保证，未核实现复现。

- `SF-2025-ARXIV-2507-02378` — Lovelace，Daily2025-07-05；exact-v1 §3.2–3.3/4/5.1–2/5.3已显示/Limitations必要，2+1+2=5，仅连续prototype→原样本选择资格；保instruction-only/Python92k与6.7B/8A800、3epochs非等compute、未验code功能及全费，不授discrete最优/泛化/净训练加速，未核实现复现。same sole必要源与完整稿PRE通过后实际保存，写后核验以本日REVIEW实际记录为准。

- `SF-2025-ARXIV-2507-22360` — Daily2025-08-01，2+1+2=5；exact-v1 §3.3–3.5/4.1/4.3–4.4/Table1–2及sole R27标准充分，仅prototype逐步引导/拼帧/soft-label数据consumer差额深入。保MiniUCF/HMDB/IPC1反侧、A10080GB/2000step×U×IPC与500epoch student全费，不授真实时序或全能力无损，未核实现复现；PRE/SAVE/fullselfread/solePOST按本日实际。

- `SF-2025-ARXIV-2507-22250` — Daily2025-08-01，2+2+2=6；exact-v1 §2/3.3/4.1/4.3及E.1 math必要标准，后仅source-utility反事实/两类预算consumer差额深入。保Mistral7B/10%source90%replay/paired fullreplay、数学rank反侧与single-seed/估算费用边界，不采医学应用/普遍指数或净墙钟；未核实现复现。PRE/SAVE/全差额磁盘自读/solePOST以后到本日事实为准。

- `SF-2025-ARXIV-2512-15310`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3.1–3.4/Alg1–2/§4/T3–5，R24必要证据；仅生成意图→筛种子→classifier传播共现弱标签gap深入。保VOC10k/COCO80k、CLIP/ViTB32、双4090/b16/≤50ep、prompt+CLIP52.5与full52.5/两baseline口径、阈值与empty未闭、precision/APIrevision/seedCI/wallND及全费，未核代码复现；PRE/SAVE/自读/actualPOST按本日。

- `SF-2025-ARXIV-2512-09496` — Daily2025-12-12补Dec11；2+1+2=5/R22，R91 exact-v1 §3–5/Th5.2/6.1–6.6/B-T1标准必要。唯一Ch27固定K subgroup配比敏感性-v条件representation separation gap局部深化；保4epsilon+整体项、fixed h/label前提、11alpha/四设置/九runs-vFM三runs、投影诊断/正则精度损失与全费，不采领域/临床结论。未核全证明/复现，完整PRE/SAVE/selfread/sole POST据本日。


- `SF-2025-ARXIV-2512-09282` — Daily2025-12-12补Dec11；2+2+2=6/R20，R43旧FoundIR-v2独立新稿资格/R76 exact-v1 §3.1–3.3/Alg1/4.1–4.3/T1三任务必要行/T2标准必要。唯一Ch27DES reference-score变化-v动态训练人口gap局部深化；保10/task反复reference身份矛盾、异metric尺度、feature softmix非时间scheduler、2H20/150k/20steps与全部两stage/筛选费，SSIM/PolyU反退，不授最优配比/真实细节。未核代码复现，PRE/SAVE/自读/sole POST据本日。
- `SF-2025-ARXIV-2512-09583` — Daily2025-12-12补Dec11；exact-v1 §3.1–3.3/4.1–4.5/T1–3/SuppB–C/T4直接反侧，2+1+2=5，R12准入/R26独立Evidence。唯一TRAIN-DATA待修mask-v-可靠监督交集差额；保MoGe2/BlinnPhong-Fresnel、DINOv3L与1A10080G/50ep、reference-v-NR人口、PSNR/MSE/NIQE反退、亮白误删及全费，不授隐藏diffuse真值或临床用途，未核代码/复现。PRE/SAVE/完整自读/sole actualPOST按本日真实层。

- `SF-2025-ARXIV-2512-09417` — Daily2025-12-12补Dec11；exact-v1 §3.1–3.2/4.1–4.2/5/T1–4/5.3，2+1+2=5，R5准入/R15必要Evidence。唯一TRAIN-DATA合成输入到原真实target的反向造对差额；保500身份分离/16测试帧、8训练帧/H200约10h、双canvas/MEAR与数据共变、teacher/阈值/重试和全费，不授真实crossidentity配对gold、因果或临床/身份安全保证，未核源码/复现。PRE/SAVE/selfread/sole POST仅本日实际记录。

- `SF-2026-ARXIV-2607-07937` — Daily2026-07-11补Jul10，6分、exact-v1 §3–7/R23/R42，target-v非目标demographic副作用；保single seed42/较大模型单slice、association-v真实fairness及attention非因果，不扫全部分群表/复现。按R42窄位实际保存，actualPOST以后到本日REVIEW为准。

- `SF-2025-ARXIV-2511-16216` — Avicenna，Daily2025-11-22补Nov21BJT；§256事前2+1+2=5/R235–236，v1 S3–6/T1及B完整prompt必要。仅MinerU块ID→Gemini group/pair/insert→question/solution/image原OCR回填的关联/内容分责gap深入；保label/shortanswer直接抽写、章/卷scope与题号归一/缺半边规则、结构评价忽略公式错/QA与image分母不同、三文档/单本成本/无v1训练实验和全费。current83K/50x/后版效果不回填，非科学应用研究；未核全教材/全部例图/源码或复现。完整PRE/SAVE/fullselfread/same sole actualPOST以后到真实层。

- `SF-2025-ARXIV-2511-16397` — Daily2025-11-22补Nov21；exact-v1，2+2+2=6；sole R107实际§2–4/§6–9/Eq1/T1–8首标准必要完整采用，writer另核2.1.1/2.1.2/2.2拟采producer/原块map/格式consumer。仅提取→samefilter语料与代表rulegap深入，保syntax非语义/无幻觉、2023实验-v-2025发布、最终人口变化/模板split与任务反退、CPU-v-GPU及全部费用；未核全case/文对/原crawl/实现或复现。

- `SF-2025-ARXIV-2511-16334` — Daily2025-11-22补Nov21；exact-v1，2+2+2=6；sole R85首正式§3–4/T2–8/ImplementationDetails/限制完整采用，writer另核§3.3 Scaling/§3.4。仅同题verified traces/扩样与后过滤人口gap深入；保finalanswer非逐step真值、预算混杂/部分反退/去重未齐与全费，不授普遍GSPO、无污染、安全或复现。

- `SF-2025-ARXIV-2511-16651` — Daily2025-11-22补Nov21；exact-v1 §3–7/T2–4/A3/A4、B2 p1，2+2+2=6，script状态→waypoint→plan/模拟筛选→成功才render的数据gap深入。保原VLM先验、闭源baseline/人口与预算、task-specific sim适配、30k/100k口径未齐、真实30rollouts非seedCI、安全未证及全费。未读全资产/配置、图像素或代码/复现。

- `SF-2025-ARXIV-2511-16132` — Daily2025-11-22补Nov21；exact-v1 Data Augmentation/Experimental Setup/Results/Conclusions、A1与A8，2+1+2=5，具体seed解释→生成条件gap深入。保有限seed/同exemplar、utility与真实性分离、XGB均值口径张力及完整费用；未核全部算法/图像素、代码或复现。同sole完整PRE后方可SAVE/actualPOST，未预日级完成。

- `SF-2026-ARXIV-2607-01754` — Daily2026-07-04补Jul03；2+1+2=5，直接消费root首次必要层，仅onpolicy实际path→hindsight指令/同动作第二CE且保expert；CLIP/noun proxy、未闭权重、label非原任务完成/恢复与全费的具体owner差额深入。不授真实完成/物理truth或所有final已验，未核源码/复现。root完整PRE/注通过并授精确窄位，已实际保存；自读/sole actualPOST以后到本日事实，不预I。

- `SF-2026-ARXIV-2607-01686` — Daily2026-07-04补Jul03；v1 §3–4/T1–2/AppC必要，2+1+2=5，只knownbase/knownsource/labelprobe下粗class-mixture权重诊断差额深入。保pseudo非真实轨迹、softmax/MLP假设、BERT/GPT2/classdomain、无监督非全胜与全syntheticFT费用，不授唯一逆解/lineage/成员/大模型泛化；未核实现/复现。完整PRE由root核准，实际SAVE/自读后唯一POST以后到本日记录为准。

- `SF-2025-ARXIV-2511-15507` — Socrates，Daily2025-11-21补Nov20；事前2+1+3=6，exact-v1 §2–6/Alg1–2/主界及formal10/16/20/25/28、Remark2/Cor21–22标准必要；仅MDL采样round-v-优化iteration、cap/variance资格与未来独立feedback gap深入C.1/C.2/C.4及Alg3。保VC/二元worst-domain PAC/独立访问、realizable-v-agnostic/输出集合与全部费用；不采一般凹f未补梯度范围的统一上界、cap伪码未明口径或OODS框架下界外推全部MDL/optimizer，不冒B/C.3/D全部formalproof重证或LLM实测。未核代码/复现；完整PRE/真实SAVE/fullselfread/同sole actualPOST只以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2606-32002` — Daily2026-07-02补Jul01；exact-v1 §3–6，2+2+2=6；只采用anchor选择/answer形成的双阶段污染及target/过滤谱系，保三corpora/六generator/17静态注入、残余失败和局部句目标边界；不采普遍regex安全/训练后遗传，未核实现或复现。

- `SF-2025-ARXIV-2511-09833` — Daily2025-11-15补Nov14；same sole R155首次exact-v1 critic/三sampling/loss/Th5.2/D1–2/真实主表及currentv2直接依赖由writer全文消费，2+2+2=6，仅入审分布/原修标签→受限差损失consumer gap深入。保p>1/期望非硬cap/零支持反例、selectedq不保全池、oracleerrorcount预算/Fashion反退与全部gold/人审/训练费；不采硬threshold无偏/humanparity或真实安全。NeurIPS作者Zhang/Li与历史first资格仍隔离、不授globalfirst；未核全部图/源码/实训。完整PRE/窄SAVE/fullselfread/same sole实际POST只以后到本日事实，不预签。

- `SF-2025-ARXIV-2511-14086` — Cicero，Daily2025-11-20补Nov19BJT；[DEER-3D exact-v1](https://arxiv.org/html/2511.14086v1) sole R134首次§3–4/T1–4/A1/A3/B1/B3/T6–9/B4/C及R137 current具名差异由writer消费，2+1+2=5，仅GT-predicate候选诊断→scene编辑/重标→原数据混合再训gap深入。保非真因/非single-factor/all-other-fixed，室内静态/对象标注权限、random同edit数与Unique/QA/caption反退、数据/EMA混杂，T2 Acc-v-F1/T8标签冲突不默修。10k+60k/再3k+18k/各5epoch、4H10080GB/AdamW3e-5/batch32，precision/全计时/独立seedCI等ND，全资产/分解/编辑验证/QA/重训费保；v2新增guard/人评不倒填旧版/不授物理因果。未核A2全部统计/全部图像素/资产/源码或复现。完整PRE/真实SAVE/fullselfread/same sole POST以后到层，不预签。

- `SF-2025-ARXIV-2511-14301` — Cicero，Daily2025-11-20补Nov19BJT；[SteganoBackdoor exact-v1](https://arxiv.org/html/2511.14301v1) sole R192事前2+2+2=6、R193首次§3.1–3.3/4.1–4.4/T1–5/5/C/E/G与R194 current-v4具名Access/Privileges/UnifiedDefense/Tokenizer/Limitations差异由writer完整消费。仅权限/代理功能关联→carrier→victim分类消费与检测反侧gap深入，非执行攻击recipe。保v1同tokenizer低迁移/当前greybox-v代理白盒、oracle过滤/flaggedclean保留/DEASR重训和部分后训练detector、BadNL/decoder失败与全费，不授任意权重迁移/全防御失效或人类不可检出。HWprecision/完整墙时/独立CI等ND，未核优化代码/触发样式或复现；完整PRE/真实SAVE/fullselfread/sole实际POST以后到本日事实，不预签。

- `SF-2025-ARXIV-2511-09905` — Daily2025-11-15补Nov14；exact-v1 §3–5/T1–3及C/配置必要，2+1+2=5，仅logit-v-BNprior producer与每image组合时钟gap深入。保ImageNet/IPC/三seed与recovery-only不同协议、低IPC反退/6.5→32.5GB、BN依赖/未测ViT与全部恢复重标训练费；不采cosine即语义覆盖、DP/隐私robustness或普遍跨架构/省费。未核全部理论sketch/图像素/代码或复现；实际PRE/SAVE/POST只本日canonical/same sole实际层。

- `SF-2025-ARXIV-2511-09907` — Daily2025-11-15补Nov14；exact-v1 §4–5/A/D必要，2+2+2=6，仅seed条件的一致性反射/边界共同改题反馈consumer差额深入。保34k相关题对/o3mini非无外援、mode非accuracy/原Hoeffding不沿用、8H20/条数与预算不齐/冷启反退及全费；currentv6解析floor/同奖区间/新proxy与crossseed定点核，不倒填新结果。不采完整概率保证/无标签真值/普遍能力增长，未核全图像素/代码或复现；实际PRE/SAVE/POST只本日canonical/same sole实际层。

- `SF-2025-ARXIV-2511-09665` — Daily2025-11-15补Nov14；exact-v1 §2–4/parser74–128必要，2+1+2=5，仅固定表(target,feature-mask)条件任务供应-v-行列数量gap深入。保88/107表及检索训练/推断分责、baseline预算不齐、metadata相关非因果/组合非独立、taskquality future与全费，不采一表普适或LLM token定律；hardware/precision/seedCI未披，未核代码/图像素或复现。实际PRE/SAVE/POST只本日canonical及same sole实际层。

- `SF-2025-ARXIV-2511-08949` — Daily2025-11-14补Nov13；exact-v1§3–5/T1–5，2+1+2=5，R18首次必要消费，每label解释/all-low删除与标注分布分责差额深入。保500VariErr/Chaos100参考非真值、同分析集阈值/过删与recall/直接finetune反退、392k+500/549dev550test/F1-v-KL与全费；不采零人工/更大必优，未核代码/复现。完整PRE/root双anchor/SAVE/fullselfread/solePOST只后到事实。

- `SF-2025-ARXIV-2511-09148` — Daily2025-11-14补Nov13；exact-v1§3–5.4/T1–4必要，2+2+2=6，greedy/label四类诊断→修标/失败seed扩样差额深入。保同Qwen3-32B judge/generator、highPPL非边界、8B/verl/两epoch重置、BFCL反侧与全费，不采全部闭环单因果/污染排除或工具安全，未核代码/复现。reader首次必要R12；PRE/root双anchor/SAVE/fullselfread/solePOST仅本日canonical真实层。

- `SF-2026-ARXIV-2606-25996` — jun26-a，Daily2026-06-26补Jun25；原2+1+2=5/R29日门、准入与current notice复用；exact-v1 §2/2.1、§3.1/3.2、§4、§6必要。仅强弱solver差额准入、feedback/funnel与训练消费者分离；保CS最后quality过滤、Legal gap缩小非最大化通则、弱prompt作弊和dataset级未闭；同源judge非truth，outer validation复用/元优化报数口径不混，不授新student收益，全部制备/拒绝/训练/终评费近文。不开展科学应用，未读§3.3及其附件，未核代码或复现；root R84原单段PRE及精确窄位后真实SAVE，完整新增/两肩/本注自读后交source_b唯一非writer actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2606-25488` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25488v1)§3–5/T1–6/0.A/B1–2/C2/F Th3.1/G Eq9必要，原2+1+2=5。仅teacher-feature线性KD proxy/validation outer与Beta固定subset分责；保FVM/diagonal Fisher非真实IF、精确PG条件不授StageB固定barτ采样与当前τ更新/μ变量未闭，不补recipe；CIFAR batch冲突/validation资格、T4 full-data反退、引文nonKD baseline与epoch/cache共变及全费。未全C/D/E、代码/像素或复现，不授student最优、完整无偏或通用倍数；root R81原稿PRE后真实SAVE并完整新增/直接两肩/本人注自读，待指定唯一非writer actualPOST，不预I/DAY。

- `SF-2026-ARXIV-2610-41479` — Daily2026-11-03 窗 Nov2，必要exact-v1 Source与R62 actualowner均经sole reader独核。仅本日canonical B4B续所列TRAIN-DATA具体差额，root只授原双锚≤两段及本人note；保条件/直接反侧与完整费用，不授普遍效果、安全或生产能力，未核代码/复现。真实SAVE/完整新增及双侧自读后唯一actualPOST以本日REVIEW为准，不预签。

- `SF-2025-ARXIV-2510-27186` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27186v1) §4实际机制/分析，R33 §3–5/A/B/D必要反侧复用，2+1+2=5，反演中永久patch成员与下游输入差额深入。保attention非因果前景/理论假设不继承、remaining口径/质量反退、iterations/s非净速及全费，不授隐私/普遍收敛。未核像素/代码/复现；完整PRE/SAVE/全自读/solePOST只本日canonical真实后到，不预签。

- `SF-2025-ARXIV-2510-24194`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §2–4/6/AppA/B/C关键/D必要R138；限示教者受限-v-学生完整观测与探索分布，保sqrt(I/m)有限条件/A4未闭不采通用定理、steps非全费/GRU容量与成功筛选、P200示教58%反退/单hole有限实机及全部费。未核全图像素/视频/源码/复现，不授开放VLA安全；完整PRE/SAVE/自读/唯一POST据本日实际后到层。

- `SF-2025-ARXIV-2510-24139`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §2–5/AppA/B/C/E关键必要R145；限原行序连续G/短桥与标点段过滤，保孤立G丢失/桥boilerplate、英韩口径、固定token非省训、PTF生成QA反侧/选择benchmark耦合和fewshot计分人口未闭、全费用。不采语义完整/无污染/法律保证，未核全网格/图像素/源码/复现；完整PRE/SAVE/自读/唯一POST据本日实际后到层。

- `SF-2025-ARXIV-2510-25947` — Daily2025-11-01补Oct31；exact-v1 §2–6/T1/§8/Limitations/A/B、D必要开头与T8/F10，2+1+2=5，语言数-v-绝对曝光/增长预算差额深入。保100B-v-90B非英增长、自然/温度稀释/任务反侧、controlled相邻比较及D正文caption冲突、pivot/课程非唯一因果、1.1/3B与131Ktokenizer限制及全费，不采多语无代价/普遍最优配比。未核A4全部细表/像素/代码/复现，PRE/SAVE/POST只本日实际层。

- `SF-2026-AIPREF-TRAINING-PREFERENCE-00` — Daily2026-10-31，精确individual draft-kelley-aipref-training-preference-signal-00，AB/§1–4.5，1+2+2=5，具体crawl/usage与采集时快照gap深入；仅草案接口/兼容语义，不授RFC、法律许可、已执行或训练/安全效能。root独立必要核验后授partition授权与split之间两段/本注窄位；作者真实保存及完整直接两侧自读，实际POST按本日REVIEW后到事实，不预签。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24702`，Daily2025-10-30补Oct29，2+2+2=6；exact-v1 §3–7/AppB，R66必要；仅两侧转换因子化/typed trajectory与监督资格，保O(D+A)前提/有效w*n/域分池、行身份/预算不齐及全费，不采无损/无负迁移/通用SOTA或实际工时倍率，未核代码/复现，currentv2不倒填。SAVE/完整自读/唯一POST按实际记录。

- `SF-2026-ARXIV-2610-37257` — Daily2026-10-29/Oct28，2+1+2=5，具体长监督gap深入。作者§3/5/6/A/C/E必要/root R89独核复用；CV Oct28 new919，v1 Oct27提交，currentv3/history与AcceptedComments无具名修订理由/撤回，采用精确v1不逐字diff。仅连续时间/四角色与估计pose资格；保无factorial、训练短窗口/60s评价、非GT/全部费用，不采data排capacity、无限稳定。未核图视频/实现/复现；root授23351后两段/note，SAVE/完整自读后actualPOST待独立reader。 后到行政同步：root R93实际POST已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-24645`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §4–6/AppA、R50必要；仅目标距离采样→复合工具反造请求→有特权修链的训练接口，保具体例子不一致/Memory反退/归因与全费，不采全样本正确或真实权限保证。未核代码/复现，当前v2不倒填；实际SAVE/完整自读/唯一POST据本日记录，不预签完成。

- `SF-2026-ARXIV-2610-37648` — Daily2026-10-29，2+2+2=6，采用组成/权限接口深入；首必要root R24 [exact-v1](https://arxiv.org/html/2610.37648v1) §3/4/A3/B/C/D/E2–3实际独核复用，作者仅核拟采§3及actualowner。保A/T/S/D、oracle权限、SFT配置非seeds/全费与Big反侧；root已授本窄位，R31实际完整新增/双侧/本人注POST通过。未核代码/复现/真实业务权限。
- `SF-2026-ARXIV-2610-37390` — Daily2026-10-29，2+2+2=6；作者必要EVIDENCE_MODEL/R45独核复用，actualowner/完整邻接及拟采域已读。主LG Oct28new1416+唯一v1/Workshop Comments无notice；顶点proxy实验设计与expectedinformation有限最优，reversepairs有界但多采样挑best未覆盖，保target单run/反侧和全费。root授mixture定义后两段+本注，已SAVE/完整自读待actualPOST；未核代码/复现。 root R50实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。
- `SF-2026-ARXIV-2610-36983` — Daily2026-10-29，3+2+2=7；root R39首次必要复用，作者核§3/4 endpoint与Delta采用域/RegMix-D及相邻实际owner。主LG Oct28new1449+唯一v1/无notice；population同目标globalargmin与有限预算分责，seen-targetloss非距离/充分检验，保5run/3Bvs5B/全费。root授RegMix-D后两段+本注，已SAVE/完整自读待actualPOST；未核代码/复现。 root R50实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。

- `SF-2026-ARXIV-2606-20118` — Jun20补Jun19，原5分，作者A122 exact-v1 §3–4/A.1–3必要层复用，实际TRAIN-DATA新增几何变换/action标签资格差额深入。保canonicalmesh与原动作假设、失败/全人口及预训/有效data混杂和全部费用，不采物理可行/安全、实机simfree或无遗忘，未核代码/复现，实际SAVE/POST待后到。

- `SF-2026-ARXIV-2606-20400` — Jun20补Jun19；exact-v1 §3–5/T2–8/7/A.4，原5分具体style/content轴差额深入。保固定intent人口/非全胜、事后styling语义风险与真人数据、filter4.1-v-mini歧义/局部配置和全部费用，不授普遍公平/隐私或免标注迁移；未核代码/复现，SAVE/POST以后到。

- `SF-2025-ARXIV-2510-22118` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22118v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增先选可核primitive降低监督链复杂度，承接synthetic编译不等真实3D；保检测误差和人审分母边界。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2026-ARXIV-2606-19625`，Jun20补Jun19；消费sole§65唯一exact-v1必要及currentv5仅F1cohort具名notice域，2+2+2=6，作者actualCh27 lineage/SAEridge/attributionspec完整前肩与futuremeasurement后肩已读，仅taxonomy区域聚合×任务contrast×同topic定向/random接口差额深入。保Base/Instruct/SFT近似、去重均衡非重复exposure、z/cohort与SocialIQA身份、J1局部强/零/负反侧、非真实删除/全部费，不授唯一因果/隐私闭合；未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。 sole§67–68原整体稿PRE通过，实际SAVE与POST仅本日canonical真实层。

本人注：`SF-2025-ARXIV-2510-18583` — Locke，Daily2025-10-23补Oct22；exact-v1 §3.1–3.2/4.1–4.3必要，2+1+2=5，跨协方差/边缘feature两约束差额深入。保局部线性内层非完整InfoNCE最优、online encoder统计坐标、冻结文本基线混杂和真实/合成/下游全费；未核实现/复现，不采通用无损。整体PRE/SAVE/全自读/sole actualPOST仅本日实际层。

本人注：`SF-2025-ARXIV-2510-14269` — Schrodinger采用；Galileo首次必要R7，exact-v1 §2–4，2+2+2=6，仅model-agnostic patch归因与真实lineage/因果分责差额。保local/equivariant optimal-score假设、CIFAR/CelebA小UNet、64subset×3seed/60生成删top1000重训与全费；不采参数因果/版权或删除保证，未核实现/复现，实际层见本日canonical。

- `SF-2026-ARXIV-2606-16045` — Daily2026-06-17补Jun16；exact-v1 §2/5/Alg1/6.2/T1–4、A1/Alg2 score有限必要，原2+1+2=5，仅landmarkloss/残差proxy与weightedcurrentloss估计差额深入。保extraregularity/主A假设符号差别、basis非合法文本/KRR不同、加性项/固定loss非retraining保证、task/比例及outlier反侧、估算非墙钟与全费，不授精确新率/全理论或跨model无损；未核全A证明/B/图像素/实现或复现。root§130有限必要/actualowner/完整三件PRE通过，按窄授真实保存，完整自读后root§131 sole实际POST通过，窄位释放；仅行政同步不重POST，未DAY。

- `SF-2026-ARXIV-2610-32433` — finish1027_author，Daily2026-10-27补Oct26；N14补 exact-v1 §3.1–3.3/4采用部分、A/B/C必要接口/D2/E1–2/G，2+2+2=6。仅sampledframe重算监督与rule-v-replay版本分责；保undetermined、privilegedQuestioner/grammar与1.4区间、手工menu/非任意code、同族holdout及反退和全部费用。8GPU型号/总时未披；未核全模板/图/实现或复现，不授全自然语义判真、物理知识或净省费；PRE/SAVE/POST仅实际后到层。

- `SF-2025-ARXIV-2510-07118` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07118v1)，2+1+2=5，作者A92唯一必要S3–5/Eq1–15/T1–4/A2/B1/A5/A6已得配置，Jason R116限定采用/反侧独核；raw尾partial真实保，不冒全文。仅task-token指纹前向selector与freshSFT消费；保首位log1/零fingerprint、负cos乘λ升分、coverage/scope recipe不齐、5%例数非tokens/446token不证lengthagnostic。T1均45.37<full47.27/T2 29.52<30.25，bf16/4epoch/eff64/LoRA128α512，硬件墙钟SLO ND及全warmup/270k评分/训练/回归费。不采因果saliency/无backward/净速，未核代码/像素/复现；actual落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-04617` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，直接采用root R487唯一exact-v1 S2–4/T1–5/A3/A5必要，不第二Methods。仅参数化题族generator/solver标签与原单例/同模板/新逻辑人口；保看同代码EVS非独立、类型/符号不保完整参数域、batch不等同GRPOgroup、ILO非内部因果和局部反退。2.5M/9k约278非3000且漏teacher/原9k，VA/EC/EVS局部秒数不当全pipeline净速，72B制码/改写/弃样/RL和独立回归全费保。不采完整recipe/真实理解或普遍胜SFT；未核全部代码/图像素或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-04587` — Arendt，Daily2025-10-08补Oct07；原6，采用root R386唯一exact-v1 §4.1–4.7/2.1/2.4–2.5/3/A1–3/5–6必要与R434独占actualowner，不第二Methods/owner。仅dwell/pan/zoom日志→阈值ROI→AI解释/人确认采集消费；保日志非注意/思考、剪枝损失、IoU .8与.5–.8/尺寸过滤未闭、AI锚定、人确认非faithfulness，实训YOLOv5 ROI供冻结VLM非解释SFT。137图/25case/8人/病例级fold、6x/8.6x/5–6x及人工navigation口径张力与全采集/人审/训练/推理费保，不采临床或完整recipe/净速；未核原病例像素/PDF/源码/全部附件或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06143` — Cicero，Daily2025-10-09补Oct08BJT；[RoSE exact-v1](https://arxiv.org/html/2510.06143v1)A182首次必要§3–6/T1–2/限制伦理/A2–4全/A5–6决定文字，2+2+2=6，仅跨合成pool训练/评价与真实域消费者分责深入。保10human例/label解释/自revision、RoSE-Z反退、pool与earlystop人口、60.61%top1/Topic反侧和约380GPUh全费，不采无人工支持/通用最佳generator或净省。未核全语言附表/图像素/cleaner/code或复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-03904` — Arendt，Daily2025-10-08补Oct07；原5，采用root R325唯一exact-v1 S3–5/T1–2必要及R407独占actualowner差额，不第二Methods/owner。仅远端写数据无关程序/本地消费真实样本与score/合成代理标签/融合消费权限；保自解释非oracle、无sandbox披露非已安全、RF合成监督非真实异常、minmax/阈值人口、36sets/五detector/10%及Cardio/Vowels反退。HTML/PDF未含可核完整附录实现不冒代码审过，全部API/失败/本地查询/合成/RF/融合与独立异常回归费保；不采完整recipe、DP/完整隐私、真实决策边界或净速。未核图像素/实现/执行或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06048` — Cicero，Daily2025-10-09补Oct08BJT；[BLISS exact-v1](https://arxiv.org/html/2510.06048v1)R159唯一首次必要§3–7/Alg1–2/主表/AppA–C/E/F/G决定域一次采用，2+2+2=6，target/proxy/score与HVP双层选择差额深入。保有限Hessian/inner资格、batchsoftmax及权重比<e、KL/轮重置未闭、FLOPs表冲突/主总费已计与任务/大proxy反退，不采真正收敛/最优数据/免偏或普遍净速。未核D全追加表/全曲线像素/源码或预训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2026-ARXIV-2606-14702` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14702v1)§2–3/B必要，2+1+2=5，分段前entity/clueproposal深入。保同源judge/自动train对人工test人口差、模态必要性/跨度测量与scale/sound反退及全费，不授真身份/全池gold/因果与无损通用；未核图像素/code/复现。作者唯一首备，reader§181必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§182唯一actualPOST通过/窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-02752` — Meitner，Daily2025-10-07补Oct06；[Self-aware RL exact-v1](https://arxiv.org/html/2510.02752v1)§3–6/式1–10/T1–4、A1/A2必要，2+2+2=6，生成时success提案/全失败后外部指导采集接口差额深入。保绝对误差非proper概率、NLL响应代理/非normal配额、prompt方向/行为ratio未闭、局部反退及157/12800/全费，不采无偏recipe、真实自知或能力天花板突破。未核像素/代码/复现；PRE/SAVE/POST仅按本日canonical真实层。

- `SF-2026-ARXIV-2606-14390` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14390v1)§2–5/A1–3/C/B1与Figure1像素必要，3+1+3=7。仅局部近邻审计/理想非临界coverage，保固定R体积归一反证、hardball≠神经复制、metric/重复暴露混杂及全部费用，不授精确阈值/因果泄漏/压维保真；未核code或复现。作者唯一首备，reader§131必要/actualowner/整体PRE通过并直接窄授，作者已真实SAVE，reader§132唯一实际POST通过、窄位释放；本注仅行政同步既成，不预DAY。

- `SF-2026-ARXIV-2606-13668` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.13668v1) §4/5/6/8及A1/A3/A4/A6必要实际读，root§32决定点有效复用；仅LoRA response-gradient rankingteacher→独立encoder与摊销支持，保projection/target身份、quality逊LESS、分布外退化/额外querylabels和全费，不采causal/fullgradient equivalence/通用过滤安全或跨protocol速度，未核pixels/code/原split/复现。root§48必要/actualowner/原两段PRE通过，按窄授真实保存；root§52唯一真实POST通过，指定窄位释放；本句仅行政同步既成复核，不预日级。

- `SF-2026-ARXIV-2606-11127` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.11127v1)§2–4/B–E由reader§37首备，作者实际采用并实读Ch27 owner，2+1+2=5。只原chunk faithfulness/无source quality及修订后资格分责；保14B/8B反侧、同Qwen/训练人口不配平/全费，不采独立充分、回收即效用或通用scale；旧trace不代正文，不迁旧日期。未核实现/复现；reader§49实际owner/唯一PRE通过并依root委托窄授后已真实保存，reader§53唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-06892` — supp_jun09，Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06892v1)必要核心/直接反侧及actual owner见本日SUPPLEMENT“后六必要/actual owner”，6分。root独立§40已实际核必要域、完整目标邻接与唯一稿并授此单段窄位；仅按该稿保存，保近文适用条件、代价和反证，不授未测因果/隐私/安全/线上保证，未核完整artifact或复现。root§42唯一非writer实际POST已通过，窄位释放；本注仅同步既成、不授DAY。

- `SF-2025-ARXIV-2509-18577` — Singer，Daily2025-09-25补Sep24；[Prior exact-v1](https://arxiv.org/html/2509.18577v1) §2–5/直接T2–3/B1–3/C2必要，A102→R76通过，原2+1+2=5。仅corpusmarginal代理与条件模型评分的选择/信息-制备费分账；保顺序不变反例、PPL负指数/prefix项打印冲突、minority/质量反退/重复率和CPU-GPU口径及全部计数/目标训练/选择回归费。未核全每task表/像素/代码或复现，不授PPL等价、自动可学性/通用千倍净省。A114/R87整体纯PRE通过，root本轮fresh独立新窄授后按原稿真实保存；完整新增/直接两侧/binding及本人注自读和限定检查见本日A120。Sartre R94本项soleactualPOST已通过，新I15及指定窄位即时生效释放；仅本人行政同步，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-20837` — Socrates，Daily2025-09-27补Sep26；exact-v1 §2–6/9及必要A/B，2+1+2=5；仅测试信号/筛选门槛/通过后难度与解覆盖分责，保70K留存非总token同费、tau依test质量反退、有限人审/三seed与全费，不授取消验证、普适阈值/生产代码正确或独立因果。未核代码/图像素/复现。R4首次有限必要→作者8唯一另一角色实际采用通过；R9整体纯PRE与root本轮fresh新窄授已过，仅本原段/standalone/本人注按指定窄位真实保存；writer已完整顺读新增/完整直接两侧及本人注，Helmholtz R12本项唯一actualPOST已通过，新增整合生效/指定窄位已即时释放；本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2606-03264`：Daily2026-06-04补Jun03；exact-v1 §2–3.5/Alg1–2、§4.1–4.3.1/式5概述/4.3.3、§5.3/T8必要，2+1+2=5具体data干预分流差额深入。保8×16代理/专家集合与共识非truth、renderjudge循环/人工fallback、阶段累加非单因果/T8单格口径不采与全费；不授自动全池修正、SOTA/净效率或GRPO普适选择，未核全taskcell/图像/数据代码或复现。R46必要Source/正式5分/actualowner/原两段PRE通过，经root本轮精确新窄授真实保存；R47唯一实际POST通过生效/窄位释放，仅行政同步既成，不第三审或授DAY。

- `SF-2025-ARXIV-2509-15472` — Singer，Daily2025-09-23补Sep22；EDGE exact-v1 S3/S4直接表/S5/A/B有限必要root→A249唯一另一角色实际采用→Sartre R170角色复用闭，原2+1+2=5，仅相关/多样性生成适配→后caption pair→独立retrieval consumer差额深入。保CPI人口/假负例mask/目标shape未闭、500弱LoRS/非单调、CC3M500/1000口径、不同架构与全制备/训练费；不采参数蒸馏、全部最优/净省。未核C额外qualitative像素、代码或复现。A260完整原三项经Sartre R179 purePRE/root本轮fresh独立新窄授，原技术段/standalone/本人注按批准窄位真实保存，A274已实际完整自读/限定检查，Sartre R188本项soleactualPOST通过，I29生效/指定窄位释放；本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-02908`：2+1+2=5；exact-v1 §2–4/T2–4/Limitations/D/E/I，写数与读证据负担两轴、固定goldgoal脚本与终态过滤分责；保LLM verifier非语义证明、等2K不等token/总费、Pass^k全成功及四trial非训练seedCI、两轴组合/mixture未充分研究。未核实现或复现。独立reader R25–26已完成唯一实际POST并通过，指定窄位生效释放；仅行政同步既成层，不第三审或预DAY。

- `SF-2025-ARXIV-2509-14777` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.14777v1)II-A/B/C/Eq1–6、III-A–E/整T1–3/F3caption、IV有限必要，原2+1+2=5；root首备→作者183唯一非准备者回原域actual采用→reader182仅角色复用已闭，不第三Methods。只合成HR与显式LR退化operator的数据artifact到独立下游重训分工，保CLIP/diffusion预训/伪类先验、argminmax写loss未闭、SSIM/LPIPS反侧与FULL差距、退化域/seedCI和全部准备/生成/训练费；未看图像素/代码或复现，不授真实细节/无损或净省。Einstein185 currentowner及整体纯PRE通过；root本轮fresh独立新窄授23482完整end后/16444前及trueH2notes首15556前。本次原技术稿真实保存，完整新增/完整直接两侧及本人注/notes两侧已实际selfread，限定diffcheck通过；Einstein191本项唯一actualPOST已通过，本指定正文/本人注窄位即时生效释放，I28；仅行政同步既成事实，不第三Source/PRE/POST、不授DAY。

- `SF-2025-ARXIV-2509-15556` — Singer，Daily2025-09-23补Sep22；[Polyglot Harmony exact-v1](https://arxiv.org/html/2509.15556v1)§2/Eq1–8/Alg1、§3–4/T1–2、§6及B/C/D/E/G有限必要，2+1+2=5/有效单语预算与真实mixture分账差额深入。A123/R84必要通过，仅有限逆loss测量/交互提案；保系数识别/6m全费未闭、Eq8恒−1/Eq7不同beta反例、ray内非全局、below25B/CMMLU反退/翻译与规模人口限制，不采用完整最优recipe、语义迁移因果或净加速。未核A1额外曲线/F全逐语言表/H图像、代码或复现；原三项经R86纯PRE通过，root本轮fresh独立新窄授后按原技术稿真实保存，完整新增/直接两侧/本人注已self-read、限定检查通过，Sartre R90本项唯一actualPOST通过，整合生效/指定窄位释放；本尾仅行政同步，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12546` — Socrates，Daily2025-09-18补Sep17；exact-v1 ARS式4–5/architecture/4.1–4.3直接对照与必要反侧，原2+2+2=6。361首必要→Helmholtz281一次采用有效，只拟TRAIN-DATA Ch27已接纳历史分位门/全提案人口分责小gap；保评分非真值、数据与预算共变/反退及全费，PNS前后matching/mismatch极性和实际loss/head桥未闭，不采用其执行配方。未核逐例prompt/图像素、实现或复现。Helmholtz292逐字纯PRE与root本轮fresh独立新窄授已过，批准原三项已真实保存并完整自读；Helmholtz296唯一actualPOST通过，I41生效且本指定窄位释放，仅同步既成事实，不第三Source/正文/PRE或授DAY。

- `SF-2026-ARXIV-2610-30009` — Daily2026-10-23，Oct22公开；SOURCE_MODEL5.md Q4必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-30132` — Daily2026-10-23，Oct22公开；SOURCE_MODEL5.md Q2必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29646` — Daily2026-10-23，Oct22公开；SOURCE_SYSTEM2.md V2必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原6分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2025-ARXIV-2509-10696` — root接写，Daily2025-09-17补Sep16；Bernoulli17首次必要Source与原稿/Lovelace23一次独立必要核、正式2+1+2=5/唯一TRAIN-DATA Ch27及完整逐字写前核通过。只公开grammar/parse-node身份、pair分布代理/属性/真实学生效用分验与重格式改角色反侧；保sample邻接/DP机制与评价权限分责、不同基座/instruction/预算、同源标签/显示缩放及全部生成/修复/标注/训练费，不采全链DP、逐节点语义真值/无损或净SLO。未核全图像素/实现/私有数据或复现；原writer模型容量失败后root保持17.1原段/marker，仅如实改本注责任与状态。Lovelace27唯一非writer完整新增/直接两侧及绑定/本注写后复核通过，第6实际整合生效、指定位置释放；本次只同步既成状态，不第三审阅或授整日完成。

- `SF-2026-ARXIV-2610-24963` — Daily2026-10-21窗Oct20；exact-v1 §3–4/6/A.3/A.6–8/B.9–10必要，2+1+2=5；只targetgate候选PC去除后matching选择几何，保非实际update投影/因果nuisance、token/seed与全费。未核代码/复现。root ROOT-C2-PRE必要Source/actualowner/完整PRE原样通过，root既授18584完整第二段后/Navigator前原单段+本人注；作者已保存核准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C1/2-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24970` — Daily2026-10-21窗Oct20；exact-v1 §3–5/A/B/L必要，2+2+2=6；只accepted pretrainstate链/FTcopy与拒绝回滚，保freshprogram质量与search状态分账、kept训练量/局部统计与全费。未核代码/复现。root ROOT-C1-PRE必要Source/actualowner/完整PRE原样通过，root既授18778完整marker后/lemma15957前原单段+本人注；作者已保存核准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C1/2-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24899` — Daily2026-10-21窗Oct20；exact-window-v1必要域及6分边界见本日AUTHOR R-A44。reader R202必要Source/actualowner/完整PRE原样通过；root保存原单段、唯一marker/本注并完整两邻自读，reader R206已一次非writer actualPOST通过并生效释放，不预日级或实现/复现。

- `SF-2026-ARXIV-2610-26828` — Daily2026-10-21；exact-v1 §3.2/5.1–5.2/Table6–7/A.4必要段，2+1+2=5。CF仅anti-flip非truth，保原判错的新证据转独立review、接纳人口改变、OSV反侧与多judge/制备费用；未核代码/复现。R58非writer必要Source/当前owner/收窄完整PRE通过，root明确授权窄位，已实际保存并完整自读两侧；R61实际非writer完整正文/两侧/本人注POST通过，已生效释放本窄位；不授DAY。

- `SF-2026-ARXIV-2610-28036` — Daily2026-10-22，[Synthetic Transfer exact-v1 PDF](https://arxiv.org/pdf/2610.28036v1)必要 coverage/risk-transfer/平滑条件与实证反侧，2+1+2=5。只采用共享标签仍须人口覆盖、分布距离须配 hypothesis/concept 条件；保存在性非普通训练必失败、有限 domain probe 非奇异性证明与全费。作者 E29/reader R98 条件 Source/实际 owner/PRE 通过，已将 rate 明确为样本收敛速率；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2605-29797` — Daily2026-05-30补May29；A80 exact-v1必要Source/当前TRAIN-DATA具体标注预算差额与原PRE经唯一reader R133实际通过，1+2+2=5。仅固定item/annotator人口下标注密度与分布拟合/分歧排序曲线，保非独立25组合/各mode选点、LS反退与完整标注/训练/校准费，不采十人阈值/事实真值或binnedBrier恒等。未核实现/复现；root授25269完整第二段marker后/candidate-only前原单段+本人注，作者已真实保存，唯一reader R135已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2026-ARXIV-2605-30642` — Daily2026-06-02补Jun01；exact-v1§3–6/A1/A3/D2–5必要域，原7分。仅采unique整样本/组合超额复现与合法coverage基线分责，保lambda计入分布偏差、检测时钟/neuronal hypothesis、CelebA属性proxy及全部标注/采样费，不授AR或因果泄漏证书。R14日证准入、root R42必要Source/实际owner/原PRE与本一段窄位通过；root R43已真实完整新增/直接完整两侧/本人注POST通过，指定窄位释放；只同步既成事实，未核实现或复现。

- `SF-2026-ARXIV-2605-23454` — Daily2026-05-26补May25；[ARES exact-v1](https://arxiv.org/html/2605.23454v1) §3.2/§4.1–4.4/A/E/F必要，2+1+2=5，document-grounded QA/reference/rubric共生成具体差额深入。保selfcontained与sourcefaithful分责、同源QC非真值、General/Reference反侧、预算未闭与全费；不授平均普胜/因果或安全。指定reader Source/actualowner/逐字PRE通过，root授本两段及本人注，指定reader已实际重读保存正文、完整直接两侧与本人注，唯一非writer POST通过，窄位生效释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-21372`：Daily2026-05-22补查，AutoScale exact-v1§4/5/6/AppA3必要域，2+2+2=6因mixture提案/实际manifest gap深入。保Eq5分段/7guard未闭、δ配额与globaltopB不保一致、反复calibration及全部合成/重训费，少synthetic非少总compute，模拟不授道路安全。未核实现/图像素或复现；root R26实际Source/date/Ch27 owner/A30逐字PRE通过，指定本一段+注保存待一次真实非writer POST。 root R28已实际完整新增/完整直接两侧/本人注非writer POST通过，窄位生效释放；前述待POST为历史过程，此处仅同步既成事实，不重复Source/POST，不授DAY。

- `SF-2025-ARXIV-2505-10806` — Carson，Daily2025-09-09补Sep8；旧2505.10806v1 III–V必要对照与新2509.05207v1 §3–5/Alg1/T1–3，2+2+2=6只本次SSDmetadata/大图验证扩展；旧核心May19已公开，不重计首次/二家族，admin overlap不是撤回或不当行为裁决。保hash/seed非已证独立无偏、部分memory/RPC口径、Papers100M非全倍率/设备与预算差、显存及全费，不授动态feature/精确恢复/一般收敛。未核代码/全图像或复现；作者32/Zeno46必要Source/评分/具体owner/原逐字PRE通过，root本次授完整cache成本回收段及其21275 inline后/GetBatch首段前唯一单段/独立marker/本人注，原两处21275绑定未改；已按原稿实际保存，Zeno69一次实际完整新增/完整直接两侧/本人注非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-18253` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.18253v1) §§3–7/Alg1/B1–4必要域，2+2+3=7。same-yt frozen prompt-masked anchor的conditional forwardKL和指数目标；保partialresponse仍携知识、TOFU少量retain/实体、128MC answerprob与256mask pseudoPPL分开、低τ乱码/高τ错替换及utility/mean-tail反侧，不采全擦除或MI/safety保证，未核实现/复现。Source R40与日期R32有效，actualowner/逐字PRE R44通过；root授精确窄位，作者实际保存，reader R47非writer实际完整新增/两侧/本人注POST通过，窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2605-15532` — Daily2026-05-19补May18；[exact-v1](https://arxiv.org/html/2605.15532v1)§2–4.4/T1–4/A1–4/E必要，2+2+2=6，具体合成数据差额深入。answer等价类经验KL非完整sequence/梯度零，保约500原prompt仍先改善、Easy/Hard/OOD反侧、static模型依赖、非等预算及judge/teacher总费；未核实现/复现，不授零差值无学习价值或在线刷新保证。

- `SF-2026-ARXIV-2605-14194` — Daily05-16补May15；exactv1§3/Eq1–5/Alg1、§4/T1–5、A2–A7必要，2+2+2=6/safety受影响深入。保单probe初态/tokenproxy近似、Alg1试训重训费用、ASR关键词/90%污染.25与I-prefix.07、compromised reference失效、backdoor/cipher不覆盖和utility反侧；不采完备safety/总降费/完整理论保证，未核实现/复现。root必要Source/实际owner/A14精确符号差额PRE已独核授本单段与本人注；实际新增、完整前后段与本人注经root R8非writer POST通过，窄位释放，不授日级完成。

- `SF-2026-SEED-MMPROLONG` — Daily05-14补May13独立官方摘要公告5分；后到13831v1仅§3–7/8/9.1–3/11.4/14.1–3/14.7/15必要佐证公告已披露命题，非May13首稿。2+1+2=5，VQA/OCR×length/shortmix差额深入。保同token非完整compute、切片反退/短能力损、padding外推与judge/污染边界、全费；不授普适ratio/无损/任意512K，未核实现/复现。root实际后到§3/4.4/5/6.2/9.1/9.3/14.1/15必要域、官方事件与owner/PRE通过授窄位；作者读域如前另记，保存完整局部self-read，root非writer实际完整新增/直接完整两侧/本人注POST通过并释放本窄位；仅行政同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-09994` — Daily2026-05-13补May12；原v1题Lakestream；§§3–5.1/5.3/7必要Source，2+2+3=7。只纠正既有GC一句的checkpoint持久cursor/受支持恢复点边界，保原两段/marker，不重复整合。conditionalwrite不自证sameproducer fencing/全effectEOS，额外producer资源/strictTGBKafka及metadata费用不作普遍收益。未核代码/复现；Source rootR10通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R13非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-00298` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00298v1)，2+1+2=5，具体gap深入。必要Source/date/反侧见唯一SUP H17/R40；root C24实际owner完整局部/逐字PRE通过授单段及本人注。限制、全费与旧分支近正文，不授完整理论/recipe、普遍性能安全；作者已保存，root C27非writer实际正文/完整局部及本人注POST通过，窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-28075` — Daily2026-05-02补May1；v1§3–7/A/B/T3–8，2+1+2=5，filter/tokenizer/曝光单位差额深入；保German350M/1B、单seed/指标反退、同familyjudge与全费，不授纯重复因果/全语言效率或安全；未核artifact/复现。R70/R71非writer必要Source/实际owner/逐字PRE通过，root仅授本单段+本人注窄lease，作者已真实保存，R73非writer实际正文/完整邻接/本人注POST通过，root接纳并释放窄lease；本注仅行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-27253` — Daily2026-05-02补May1；v1§2–4，2+2+2=6，动作prefix/合成/refined监督lineage差额深入。保动作支持改变、过滤人口/194四站点、全费与embedding非coverage，不授安全过滤/唯一因果。未核artifact/复现；reader R36必要Source/owner/逐字PRE通过，root授本单段及本人注窄lease；作者已实际保存，reader非writer实际正文/完整两侧/本人注POST R37通过，root接纳并释放本窄lease；作者仅行政同步既成状态并实际读回，不授DAY。

- 历史归档分块训练审计：官方 [XGBoost external-memory Overview / Data Iterator](https://xgboost.readthedocs.io/en/stable/tutorials/external_memory.html) 核验了外部缓存、按需批取与 `next/reset` 的数据接口；正文只提取 IO 驻留与算法更新人口的边界，不采用当前版本参数、型号或性能数字，也不宣称任意树算法/SGD 的轨迹等价。Ch26 交付样本语义与来源，Ch28 拥有 objective/batch/update，Ch60 只交接可执行输入身份。

- `SF-2026-ARXIV-2610-13166` — [TerminalHorizon exact-v1](https://arxiv.org/html/2610.13166v1) §2.2–2.3/Eq3–8、§3–4.3/F过程过滤；Daily2026-10-13，2+2+2=6，具体环境构造缺口深入。public-only challenge/reconstruction保持真实工作、合法高效解不惩罚，verifier不加不可发现要求；teacher/model reviewer、训练规模/多因素对照与构造重试成本保留。未采用science或12h案例为普遍能力。root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核code或复现。

- `SF-2026-ARXIV-2610-13321` — [Host-Aware Crawling exact-v1](https://arxiv.org/html/2610.13321v1) §3–4/§6.1及Limitations；Daily2026-10-13，2+2+2=6，具体采集budget缺口深入。sample-then-deepen与discovery/过滤/训练收益分开；已抓页面/CC取样、语言混杂、quality proxy和coverage反侧保留，不采58M为精确计数或通用3页保证。root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未live crawl或复现。

- `SF-2026-ARXIV-2604-00001` — [v1](https://arxiv.org/html/2604.00001v1) §3.2～3.5/Alg1/§4.1～4.4，2+2+2=6；具体集合更新目标深入。仅state-conditioned surrogate、target-preconditioner/raw Gram、unit filter→NNLS；270K pool/5%选择、同steps非同compute，Qwen MMLU46.23<full46.59、validation已参与选择须独立评价。投影须另积累二阶状态；未核实现或复现实验。

- `SF-2026-ARXIV-2603-12478` — Daily `2026-03-17`补03/16自然日；[GDO exact-v1](https://arxiv.org/html/2603.12478v1) §2.1–2.4/Eq1–11、§3.1–3.5/Tables1–5、A–D/Table6，2+1+2=5，冻结双条件probe与shared ranking/admissibility差额深入。四size、512k非各goal同10倍比例、video/timeproxy非真值、消融反退与全费用/原池回退近文；未核artifact/复现，不授普遍净效率或超长视频能力。

- `SF-2026-ARXIV-2603-08260` — Daily `2026-03-11`补查；[Seed2Scale exact-v1](https://arxiv.org/html/2603.08260v1) SUP_CORE82–314必要III–V/T1–4、Fig3/5/6仅caption正文。2+2+2=6，物理data admission与owner差额必要深入；review_mar11_continue Source及actual Ch27 337–346 PRE、root实际接纳逐字单段并授窄锁。作者actual322–356完整邻接及Ch26/28交接；只采collector/reference评分/silvergate/targettrain分责，success与quality人口/评分者缺口/全失败费用与原controller权限近文；数字平均/曲线与指标限本日证据，不授独立因果或防collapse。已写入，review_mar11_continue非writer实际新正文/完整邻接及本人注POST通过，root窄锁释放，不授DAY/实现复现。

- `SF-2026-ARXIV-2601-15417` — Daily `2026-01-24`补查；[Ambient Dataloops exact-v1](https://arxiv.org/html/2601.15417v1) §2–3/Algorithm1、§5/Fig3及必要训练配置。2+2+3=7，采用原D0逐轮重建、残余corruption/训练noise eligibility与parameter继承分责；有限loops/快慢schedule皆坏、没有新信息和totalcompute非matched近文。root实际必要原源与384–425 owner PRE通过授两段窄锁；作者已实际顺读正文/完整邻接与自身末注，root非写入者实际POST通过（376–414邻接/自身末注），窄锁释放，不授日级。未核代码/复现，不采用通用不collapse或无成本数据改善。

- `SF-2026-ARXIV-2601-06002` — Daily `2026-01-13` 增量；[exact-v1](https://arxiv.org/html/2601.06002v1) §3/4.2/5.1/6/Table2、15.1–15.2；empirical4state graph→weak生成；HTML空prompt隔离/teacher与RL负侧近文；2+1+2=5，具体差额深入。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05184`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05184v1) §3/Alg1–2、§4–5/Table1–3/Fig2–6及Limitations/C2。采用future-query人口与corpus/checkpoint三分账；不采真实用户反馈因果、必然collapse或无偏重采样。1.5/7B、五代、2A10080GB与proxy/test选择混杂保持受限。独立必要证据/owner PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2602-22014`：[v1 预算与 frozen/FT 下游对照](https://arxiv.org/html/2602.22014v1)。采用词汇覆盖与可训练面的条件交互；等 483 H100 小时非精确等 token，head-only/全微调与 150M/400M 差异及相关特征混杂保留。非原 packet 作者必要原证/owner PRE 完成；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2602-20799` — Daily `2026-02-26`；[UCD-Training exact-v1](https://arxiv.org/pdf/2602.20799v1) §2.2–2.3/4.4、p12 Table3/p14 Table4。2+2+2=6，跨文件依赖共现/packing 实例身份差额深入；有边不授完整窗口覆盖、答案通过非 trace 忠实、数据删减预算与 CPT/检索费用近文。非原 packet 作者必要原源/actual owner PRE 通过，root 授窄锁；作者写后正文/完整邻接及自身末注顺读，root 非写入者 actual POST 通过。未核 artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-14869` — Daily `2026-02-18`；[Concept Influence exact-v1](https://arxiv.org/html/2602.14869v1) §3/Eq1–15、有限过滤/重训练评价与必要附录限制。2+2+2=6，概念target先冻结再data attribution的接口差额深入；EKFAC/H≈I/projection近似分开，Eq2训练∇f与Eq7∇loss冲突不授统一推导，OOD VectorFilter反侧/曲率准备成本不省略。root必要源/actual owner PRE及实际正文/完整邻接与末注非作者POST通过，窄锁释放；未核实现或复现，非日级。

- `SF-2025-ANTHROPIC-20251009-SMALL-SAMPLES-POISON`：Daily 2025-10-10官方页面事件；论文`2510.07192v1`首公开日期未确定，不随页面迁移。3+2+2=7，必要安全深入；采用污染比例不替代绝对暴露/冻结配方/配对行为测量的受限修正。§3～4、F.2～F.4及I；600M～13B主实验，干净预算干预仅600M/2B，清洁续训/模拟对齐不认证生产防御。非作者PRE通过；root写入后，两段正文、前后邻接及本末注已由非写入者Peirce实际POST核验通过，Ch28 NTP交接未被覆盖；未复现实验。

- `SF-2026-ARXIV-2602-10449` — Daily `2026-02-13`；[SF-2026-ARXIV-2602-10449 exact-v1](https://arxiv.org/html/2602.10449v1) §2.1–2.2、AppA373–383、§3–5；inverse-operator sketch可识别范围、ridge对象变化/kernel leakage与LOO bias。2+2+2=6，设计反侧深入；root必要原源与actual owner PRE通过授窄锁；实际正文/邻接已由root非作者POST通过，未授日级。未运行代码/复现。

- `SF-2026-ARXIV-2601-19061` — Daily `2026-01-29`；[Thought-Transfer exact-v1](https://arxiv.org/html/2601.19061v1) §3/4.2.2、§5.1–5.3、§6。3+1+2=6，安全反证深入；采用query/正确answer与trace来源/更新效应分责，有限Qwen/SFT跨任务行为、clean continuedFT/StepDPO有限改善与utility代价近正文。不授普遍隐蔽、检测无效或真实伤害，provenance/行为canary另有成本。未运行攻击代码或复现；root必要source/owner PRE通过，root已实际顺读两段正文、前后衔接与末注，非作者POST通过，窄锁释放。

- `SF-2026-ARXIV-2602-06359` — Daily 2026-02-10；[OGS exact-v1](https://arxiv.org/html/2602.06359v1) §3.1–3.5/Alg1、§4.1–4.3、AppA.1–A.4/B2/D3。2+2+2=6，Navigator几何到数据mixture而非Target更新投影的接口gap深入；不采用naturally-safe、cosine最优或<1%总开销。固定400anchor、LoRA16/alpha32/AdamW与A10080GB有限设置，selectionphase与总成本分账，seed/precision/maxlength/episodebudget未披露，无复现。root必要源与owner写前通过，root非作者实际正文/邻接与末注POST通过。

- `SF-2026-ARXIV-2601-00364`：[exact-v1](https://arxiv.org/html/2601.00364v1) §3–5/§7，Daily 2026-01-06，3+1+2=6。采用真实 web 混语类型与翻译/理解任务敏感度分账；12 个 1.35B 配置、同 step/token 预算不等所有语料因素匹配，不授 token alignment 唯一因果、全部 QA 无变化或跨规模通用收益。Table6 与正文数字不一致不采用。root 非作者必要源→owner 与实际正文/邻接写后复核通过；未复现实验。

- `SF-2026-ARXIV-2603-02075`：[exact-v1](https://arxiv.org/html/2603.02075v1) §4–6/§8.3–8.7；Daily 2026-03-04，2+2+3=7。只采用异步观测身份、config失配invalidate/warmup与proposal/rolling执行状态分离；不采倍数、零OOM或Eq18–19完整MILP保证（流约束与独立parallelism解释待澄清）。匹配观测/搜索/控制实验及OOM、solver成本反证已读；作者实际owner/邻接检查完成，root非作者必要源→实际正文/邻接POST通过，未复现实验。

- `SF-2026-ARXIV-2604-20012`（Experimental）：[exact-v1](https://arxiv.org/html/2604.20012v1)，§3–4、§5、§6.1–6.2。采用冻结表示与类别先验条件下的目标域选样分支，保留同母模型/预算对照、目标偏置、通用回归及仅模拟机器人边界。source→owner经apr24_close核，实际正文已由apr24_close非作者写后核；未复现实验。

- [Correct, Don't Delete v1](https://arxiv.org/html/2609.37624v1) §3–5；Daily 2026-09-30。采用 delete/corrective 两种干预的区别及受控比较，不采用“纠正普遍优于删除”或通用安全保证；主实验为受限单层低秩微调，未复现。

- `SF-2026-ARXIV-2606-22142` — primary `arXiv:2606.22142v1`；exact-v1 URL=`https://arxiv.org/html/2606.22142v1`；Method=`https://arxiv.org/html/2606.22142v1 — §3 Method; §3.2 Agent-Native Governance Over Lifecycle Artifacts; §3.5 Data Health, Training Integration, and Version Governance`；Evaluation=`https://arxiv.org/html/2606.22142v1 — §4 Experiments; §4.1 Experimental Setup`；Non-proof=`https://arxiv.org/html/2606.22142v1 — §5 Limitations and Discussion`。
- `SF-2026-ARXIV-2604-22291` — [Train in Vain exact-v1](https://arxiv.org/html/2604.22291v1)，§2–5、Limitations、Table2–3：只吸收代码编译/功能测试与训练监督效用分账的防护性合同；相同模板的 dead-branch 对照在所测 Java 微调中将执行路径因素与简单文本暴露分开，但不是跨语言因果定理。Table2 的 base .31、clean fine-tuned .38、作者 10% 条件 .20 与 dead-branch10% .38 是该实验的 Pass@1，不是全部模型或训练预算；984/984 编译只是所测任务，非语义等价形式证明。代码数据权利争议不由污染方案自动解决；主动注入细节不纳入正文。root 完成必要 exact-v1→Ch27 实际命题独立窄采用；真实写后非作者复核待办，04/27 日级 Gate 未通过。

- `SF-2026-ARXIV-2604-21590`（Status: Experimental）：[官方 HTML v1](https://arxiv.org/html/2604.21590v1) §3.1–3.3／Algorithm 1、§4／Table 1。行为树支路反推环境状态、用户目标和 SOP，输入职责分开；原文所谓多模型环节实为同 Qwen3-235B 多次回答，不是独立模型投票。mock 可执行不等现实效果，生成支路 lineage、真实权限 canary 为工程验收要求；综合 flywheel／轮次收益不唯一归因此机制。apr02 已独立核必要源与 owner；root 已核实际正文、上下文与本条证据边界，写后复核通过，未复现实验。
- `SF-2026-ARXIV-2604-21275`（Status: Experimental）：[官方 HTML v1](https://arxiv.org/html/2604.21275v1) §III-B／Algorithm 1、§IV-A/B、§V-A/C。独立队列与固定 round-robin 分派／合并只收束正常并发顺序；缓存转换后 NumPy，非原始字节，慢 worker 可阻塞有序提交。证据限 Petastorm/HDFS/Ray/Horovod 推荐训练，GPU 型号未披露，loss／MAP 还含辅助技巧；不证明故障重放、全训练 bitwise 或 LLM 吞吐。apr02 已独立核必要源与 owner；root 已核实际正文、上下文与本条证据边界，写后复核通过，未复现实验。

- `SF-2026-ARXIV-2604-13977`（Status: Experimental）：[官方 HTML v1](https://arxiv.org/html/2604.13977v1) §2–5与Limitations。采用prompt要求×generator能力×source/raw mixture的条件选择与格式执行率/目标训练效用分账。1.2B/21B-token、64H100/bf16的英语三shot十二任务对照；复杂Guided Rewrite中4B优于1B，纯合成与mix存在NLU回归，不能采用通用1B阈值。跨家族模板相关不是独立模板干预，重复样本补token不等unique-data/总生成成本匹配。必要source→owner已获apr02通过，实际正文待独立写后复核；未复现实验。

- `SF-2026-ARXIV-2604-13054`（Status: Experimental）：[官方 HTML v1](https://arxiv.org/html/2604.13054v1) §3–4、Tables3/7/9。采用任务格式与语义内容覆盖分账，不采用普遍“VQA不提供知识”或 scaling bottleneck。§3 同图像/3B/约100B-token对照的均值接近不掩盖MMBench/ScreenVIVOv2回归；§4约50B-token pair-caption分支保留VQA，不能与前者混为同预算实验。教师生成/过滤与语义元素统计不是独立知识真值。必要原文与owner差异已获apr02非作者通过，实际正文等待非作者写后复核；未复现实验。

- PolicyLong（Status: Experimental，SF-2026-ARXIV-2604-07809）：[官方 HTML v1](https://arxiv.org/html/2604.07809v1) §2、§3.1–3.3 Eq1–2、§4、§5/Table3、§8、Appendix E。采用当前 checkpoint 的熵降正上下文与 secondary-retrieval distractor 构造分支，不将低熵/最近邻当真依赖/真负例。Qwen2.5-3B，32K→128K，四阶段各1B token，基线同4B token；RULER/HELMET为pre-SFT，LongBench-v2在相同LongMagpie SFT后。筛选约2K不等训练128K；硬件、precision、训练总成本与部署并发/SLO未披露，吞吐不采用。Appendix E的近零有效开销和下一阶段重叠未给足checkpoint时序/完整成本，不能作保证。作者侧必要证据与实际正文已核，等待 root 非作者写后复核；未运行实现或复现实验。

- 2026-04-09 `SF-2026-ARXIV-2604-06834`： [精确 v1](https://arxiv.org/html/2604.06834v1) §2、§3 Eq4–10、§4 与 AppA.3/B；Status: Experimental。采用 step-boundary 比例混入 likelihood selection 与两种修正的成本，不采用 OLS 因果识别或跨单位回归系数大小推断；有限 SFT 对照不保证相同 token 预算下的通用优势。

- `SF-2026-ARXIV-2604-00715`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.00715v1) §3–5 与附录 A 在固定语料预算下共同变化模型规模、预训练 token 与 held-out retrieval store；仅支持所测 OLMo-2/DCLM/FAISS、任务和拟合区间中的条件分配，不证明外推交叉点、通用训练/索引比例或生产检索时延。

- `SF-2026-ARXIV-2605-07063`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2605.07063v1) 支持在作者 SFT、RLHF、RLVR 设置中由 general data 构造 update constraint；不证明 feasible set 对任意目标域正确，也不提供生产训练成本或普遍最优投影。

- Agent World Model / executable synthetic environments for Agent RL（Status: Experimental）:
  https://arxiv.org/abs/2602.10090

- `SF-2026-ARXIV-2604-24806`（Status: Experimental）：exact-v1 支持 normalized immutable UIH、event-time bounded range scan、length/checksum invariant 与近期 snapshot 物化分支；证据绑定推荐训练 workload，不证明任意数据库、访问模式或线上 SLO。https://arxiv.org/abs/2604.24806v1

- SIEVE（primitive × transition coverage 与代表性子集；Status: Experimental）:
  https://arxiv.org/abs/2607.06442v1
- RynnWorld-Teleop（digital teleoperation derived data；Status: Experimental）:
  https://arxiv.org/abs/2607.06558v1

- Tracing the Roots（typed training-data lineage；Status: Experimental）: https://arxiv.org/abs/2604.10480

本章将数据定位为经验风险的分布 specification，并建立 Data、Tokenizer、Pretraining、Checkpoint 与 Evaluation 的接口。WAXAL 的多方语音数据 release 作为受限案例补足了 acquisition protocol、partition-level policy 与 split identity：其论文、发布页和 dataset card 的规模与许可口径并不完全一致，支持“consumer 必须锁定实际 artifact contract”，不支持任何模型性能结论。CoVe 作为实验性案例补足 constraint-derived synthetic data 与 verifier lineage；其确定性只对已编码 ontology 成立。Phi-4-reasoning-vision-15B 的技术报告则支持 data tag、visual-token transformation 与 learned compute policy 的连接，但不支持把作者配比或 benchmark 写成通用配方。具体 next-token loss 留给第 28 章；SFT demonstration 与 preference data 分别留给第 29、31 章；AI for Science 的数据入口由本章交给第66章 Evidence、第81章 Workflow 与第72章 Security；平台级数据权限和治理留给 Part VI。

Primary-source 校验入口：

- Colin Raffel et al., "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer", 2019: https://arxiv.org/abs/1910.10683
- Katherine Lee et al., "Deduplicating Training Data Makes Language Models Better", 2021: https://arxiv.org/abs/2107.06499
- Jeffrey Li et al., "DataComp-LM: In Search of the Next Generation of Training Sets for Language Models", 2024: https://arxiv.org/abs/2406.11794
- Luca Soldaini et al., "Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research", 2024: https://arxiv.org/abs/2402.00159
- Minhao Jiang et al., "Investigating Data Contamination for Pre-training Language Models", arXiv v1, 2024: https://arxiv.org/abs/2401.06059v1
- Abdoulaye Diack et al., "WAXAL: A Large-Scale Multilingual African Language Speech Corpus", arXiv v3, 2026: https://arxiv.org/abs/2602.02734
- Google Research WAXAL dataset card v2.0.0（artifact/schema/split/license contract）: https://huggingface.co/datasets/google/WaxalNLP
- Jinpeng Chen et al., "CoVe: Training Interactive Tool-Use Agents via Constraint-Guided Verification"（Status: Experimental）, 2026: https://arxiv.org/abs/2603.01940
- Jyoti Aneja et al., "Phi-4-reasoning-vision-15B Technical Report"（Status: Experimental）, 2026: https://arxiv.org/abs/2603.03975
- HardGen（Status: Experimental；failure-driven tool-use curriculum 与 executable verification）:
  https://arxiv.org/abs/2601.01498
- Golden Goose（开放文本到局部可验证任务；作者实验边界）: https://arxiv.org/abs/2601.22975
- Sweet Spot Learning（policy-relative difficulty zone；Status: Experimental）:
  https://arxiv.org/abs/2601.22491
- daVinci-Dev（repository-native development trajectories；Status: Experimental）: https://arxiv.org/abs/2601.18418
- ASTRA（stateful tool dependency graph 与 executable emulator；Status: Experimental）: https://arxiv.org/abs/2601.21558
- SERA（soft verification 不能替代 semantic correctness；Status: Experimental）: https://arxiv.org/abs/2601.20789
- Dr. SCI（data difficulty、rubric 与 current-policy feedback；Status: Experimental）: https://arxiv.org/abs/2602.08321
- DataChef（可执行 data recipe 与 reward；Status: Experimental）: https://arxiv.org/abs/2602.11089
- Composition-RL（verifiable constraint composition；Status: Experimental）: https://arxiv.org/abs/2602.12036
- Dreaming in Code（executable curriculum loop；Status: Experimental）: https://arxiv.org/abs/2602.08194
- DataFlex（Status: Experimental；Select/Mix/Weight data control plane）: https://arxiv.org/abs/2603.26164
- daVinci-LLM（Status: Experimental；stage-aware data operators 与 trajectory identity）:
  https://arxiv.org/abs/2603.27164
- MolmoWeb（Status: Experimental；privileged-teacher 到 visual-policy 的 trajectory lineage）:
  https://arxiv.org/abs/2604.08516
- REDSearcher（search task、environment 与 trajectory curriculum；Status: Experimental）: https://arxiv.org/abs/2602.14234
- Less is Enough / FAC Synthesis（feature-space coverage；Status: Experimental）: https://arxiv.org/abs/2602.10388
- Data Engineering for Scaling LLM Terminal Capabilities（task/environment/verifier row contract；
  Status: Experimental）: https://arxiv.org/abs/2602.21193
- SWE-rebench V2（executable-environment diagnostics；Status: Experimental）:
  https://arxiv.org/abs/2602.23866
- DPE（diagnostic-driven data-mixture feedback；Status: Experimental）:
  https://arxiv.org/abs/2602.22859
- OpenResearcher（evidence-grounded deep-research trajectory；Status: Experimental）:
  https://arxiv.org/abs/2603.20278
- HopChain（dependency-constrained visual evidence chain；Status: Experimental）:
  https://arxiv.org/abs/2603.17024
- Environment-free Synthetic Data Generation for API-Calling Agents（synthetic API transition lineage；Status: Experimental；simulator response 不是环境事实）:
  https://arxiv.org/abs/2607.16900v1

### Daily integration evidence trace

<!-- daily-books-trace:SF-2026-ARXIV-2607-25554:start -->
- `SF-2026-ARXIV-2607-25554` — Daily [2026-07-29](../../papers/2026/07/29/README.md)；primary `arXiv:2607.25554v1`；正文锚点“时间边界必须由执行环境逐轮拥有”。本章吸收 time-truncation harness 对逐轮 observation visibility 的 ownership、fail-closed 时间戳规则与实时/快照 fallback；作者实验不证明任意搜索后端已经消除 temporal leakage。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25554:end -->

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-28772 — primary arXiv:2606.28772v1; exact-v1 URL=https://arxiv.org/html/2606.28772v1; Method=https://arxiv.org/html/2606.28772v1 — §3 Methods; Evaluation=https://arxiv.org/html/2606.28772v1 — §3.3 Statistical Analysis; 4 Results; Non-proof=https://arxiv.org/html/2606.28772v1 — §Majority Vote Silences Minority Values: Annotator Disagreement at the Hate/Offensive Boundary in HateXplain; 4.1 Disagreement Concentrates at the Value Boundary; 4.5 Boundary Disagreement Is Not Driven by Annotation Error；该 exact-v1 只证明论文所述 workload、model/runtime 与 evaluator 范围内的结果，未证明跨模型族、硬件、数据分布、未测 failure mode 或生产 SLO 的普遍成立。。

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22883` — primary `arXiv:2606.22883v1`; Method=`arXiv:2606.22883v1 — §3 Method; §3.2 Task Blueprint Construction; §3.4 Test Construction and Executable Filtering`; Evaluation=`arXiv:2606.22883v1 — §4.3 Scaling Analysis; §4.4.1 Cross-benchmark transfer; §4.5 Error Study`; non-proof=`arXiv:2606.22883v1 — §5 Conclusion; §Appendix C Failure Mode Examples`; fallback=该 family 的 failure pressure 是：While recent LLM-based terminal agents have demonstrated promising capabilities, the scarcity of high-quality, executable training data remains a critical bottleneck. 披露的 evaluation signal 是：Remarkably, fine-tuning Qwen3-32B on CLI-Universe-6K achieves 33.4% on Terminal-Bench 2.0. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；前提、identity 或预算越界时停止新路径，回退到该 owner 已验证的旧路径并保留失败回执。旧路径在其原约束成立时继续共存。
- `SF-2026-ARXIV-2606-28386` — primary `arXiv:2606.28386v1`; Method=`arXiv:2606.28386v1 — §3 Method; §3.3 A Framework for Data Provenance in IARs; §3.3.1 QuantLoss`; Evaluation=`arXiv:2606.28386v1 — §4 Empirical Evaluation; §4.1 Experimental Setup; §4.2–§4.4 Results and Ablations`; non-proof=`arXiv:2606.28386v1 — §R Adaptive Attack; §W Comparison with Membership Inference Baselines; §5 Conclusions`; fallback=该 family 的 failure pressure 是：Image autoregressive models (IARs) have recently demonstrated remarkable capabilities in visual content generation, achieving photorealistic quality and rapid synthesis through the next-token prediction paradigm adapted from large language models. 披露的 evaluation signal 是：Image autoregressive models (IARs) have recently demonstrated remarkable capabilities in visual content generation, achieving photorealistic quality and rapid synthesis through the next-token prediction paradigm adapted from large language models. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；前提、identity 或预算越界时停止新路径，回退到该 owner 已验证的旧路径并保留失败回执。旧路径在其原约束成立时继续共存。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24133: `arXiv:2606.24133v1`; exact-v1 URL=`https://arxiv.org/html/2606.24133v1`; Method=`https://arxiv.org/html/2606.24133v1 — §2 Methodology: The Holistic Data Scheduler; 2.2 Online Data Mixing`; Evaluation=`https://arxiv.org/html/2606.24133v1 — §3 Experiments and Analysis; 3.1 Experimental Setup`; Non-proof=`The Pile、给定 16-layer/2048-dim recipe 与 reward sensitivity 不证明跨 tokenizer、optimizer、数据污染或超大规模 pretraining 仍有相同收益。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-24998: `arXiv:2606.24998v1`; exact-v1 URL=`https://arxiv.org/html/2606.24998v1`; Method=`https://arxiv.org/html/2606.24998v1 — §3 Methods; Repeated-pool construction`; Evaluation=`https://arxiv.org/html/2606.24998v1 — §4 Results; F Training and Evaluation Details`; Non-proof=`结论绑定 synthetic repeated pools、模型尺度与 loss-floor fit；自然语料的语义近重复、curriculum 与 downstream contamination 未证明，不能由单一 repeat threshold 自动删除。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25388**：Primary `arXiv:2606.25388v1`；Method `https://arxiv.org/html/2606.25388v1 — §III System Overview; IV Methodology; IV-F Execution-Guided Validation and Control`；Evaluation `https://arxiv.org/html/2606.25388v1 — §V Experimental Evaluation; V-A Experimental Setup`；未证明边界 `https://arxiv.org/html/2606.25388v1 — §VII Discussion and Future Work`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25871**：Primary `arXiv:2606.25871v1`；Method `https://arxiv.org/html/2606.25871v1 — §3 Our Approach; 3.1 System Architecture; 3.3 Per-Class Isotonic Calibration; 3.4 Cascade Decision Logic`；Evaluation `https://arxiv.org/html/2606.25871v1 — §4 Experiments and Evaluation; 4.2 Dataset and Setup; 4.5 Cascade Performance`；未证明边界 `https://arxiv.org/html/2606.25871v1 — §5 Production Deployment and Discussion; sponsored-search relevance boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25996**：Primary `arXiv:2606.25996v1`；Method `https://arxiv.org/html/2606.25996v1 — §2 Autodata; 2.1 Agentic Self-Instruct; 4 Meta Optimization of the Data Scientist`；Evaluation `https://arxiv.org/html/2606.25996v1 — §3 Experiments; CS, legal, and scientific reasoning tasks`；未证明边界 `https://arxiv.org/html/2606.25996v1 — §6 Conclusion and Discussion; Hacking & limitations; A Token Efficiency and Truncation`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

#### 2026-06-29 source-specific Review notes

Review note：`SF-2026-ARXIV-2606-29171`；Method `https://arxiv.org/html/2606.29171v1 — §3 Symbolic Mechanistic Data Attribution Framework; 3.2 Symbolic Policy Model; 3.3 Influence Computation`；Evaluation `https://arxiv.org/html/2606.29171v1 — §4 Experimental Setup; 5 Results`；未证明边界 `https://arxiv.org/html/2606.29171v1 — §6 Discussion; Symbolic model fidelity and scope; First-order approximation`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-FOLD-ONLINE-DEDUP:start -->
- `SF-FOLD-ONLINE-DEDUP` — Daily `2026-06-03`；primary `arXiv:2606.03001v1`；Books review `books-review:SF-FOLD-ONLINE-DEDUP`。

  **已吸收的语义增量：** FOLD replaces repeatedly rescanned LSH buckets with an incrementally maintained HNSW index over bitmap signatures aligned to Jaccard similarity, then implements the search path in a multithreaded FAISS C++/Python system with SIMD and cached-popcount optimizations. Boundary: The exact-v1 demonstrates an online deduplication design under the selected Jaccard-signature and HNSW assumptions; it does not establish recall or cost for arbitrary languages, similarity functions, distribution drift or a complete training-quality outcome.
<!-- daily-books-trace:SF-FOLD-ONLINE-DEDUP:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11127:start -->
- `SF-2026-ARXIV-2606-11127` — Daily `2026-06-10`；primary `arXiv:2606.11127v1`；Books review `books-review:SF-2026-ARXIV-2606-11127`。

  **已吸收的语义增量：** 在训练数据章节补一段 provenance-preserving synthetic curation：faithfulness/reward 双 gate 与 diagnosed repair；不得把阈值或 judge 规模写成通用 release SLO。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11127:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-12385:start -->
- `SF-2026-ARXIV-2606-12385` — Daily `2026-06-12`；primary `arXiv:2606.12385v1`；Books review `books-review:SF-2026-ARXIV-2606-12385`。

  **已吸收的语义增量：** 模型卡不足以表达递归 training dependencies；provenance 应以 artifact identity 和 operation-centered edges 递归解析生成、过滤、judge 与 selection 关系。
<!-- daily-books-trace:SF-2026-ARXIV-2606-12385:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-12764:start -->
- `SF-2026-ARXIV-2606-12764` — Daily `2026-06-12`；primary `arXiv:2606.12764v1`；Books review `books-review:SF-2026-ARXIV-2606-12764`。

  **已吸收的语义增量：** Code training-data audit 必须检测 functional equivalence，而不能只依赖文本 overlap；应以 exposed target 对未 exposed reference 做 counterfactual execution comparison。
<!-- daily-books-trace:SF-2026-ARXIV-2606-12764:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18284:start -->
- `SF-2026-ARXIV-2606-18284` — Daily `2026-06-11`；primary `arXiv:2606.18284v1`；Books review `books-review:SF-2026-ARXIV-2606-18284`。

  **已吸收的语义增量：** 训练 task generator 时可用一次 solver-labeled pool 训练 activation probe，把 targeted solve-rate 作为 amortized reward；最终仍由 held-out solver 验证。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18284:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13629:start -->
- `SF-2026-ARXIV-2606-13629` — Daily `2026-06-12`；primary `arXiv:2606.13629v1`；Books review `books-review:SF-2026-ARXIV-2606-13629`。

  **已吸收的语义增量：** synthetic-data inference 必须把 generator、selection/filter与downstream sample视为同一随机过程，并检验 task-level exchangeability 后才报告置信区间
<!-- daily-books-trace:SF-2026-ARXIV-2606-13629:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13873:start -->
- `SF-2026-ARXIV-2606-13873` — Daily `2026-06-12`；primary `arXiv:2606.13873v1`；Books review `books-review:SF-2026-ARXIV-2606-13873`。

  **已吸收的语义增量：** source-level unlearning若是硬需求，应在训练时把shared backbone与source-addressable sparse sinks分离，并把disable-sink作为部署revoke动作
<!-- daily-books-trace:SF-2026-ARXIV-2606-13873:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-15367:start -->
- `SF-2026-ARXIV-2606-15367` — Daily `2026-06-14`；primary `arXiv:2606.15367v1`；Books review `books-review:SF-2026-ARXIV-2606-15367`。

  **已吸收的语义增量：** deep-research 训练数据应从 graph-grounded task 生成，经真实 AgentLoop rollout，再用多维 trajectory verifier 决定收录。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15367:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16110:start -->
- `SF-2026-ARXIV-2606-16110` — Daily `2026-06-16`；primary `arXiv:2606.16110v1`；Books review `books-review:SF-2026-ARXIV-2606-16110`。

  **已吸收的语义增量：** machine-unlearning 验收需要无需 scratch retrain/shadow fleet 的 proof-of-ignorance audit，并显式保存攻击面与误判边界
<!-- daily-books-trace:SF-2026-ARXIV-2606-16110:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17122:start -->
- `SF-2026-ARXIV-2606-17122` — Daily `2026-06-16`；primary `arXiv:2606.17122v1`；Books review `books-review:SF-2026-ARXIV-2606-17122`。

  **已吸收的语义增量：** instant unlearning 可把 passport 嵌入 LoRA 表示并以 authority-mediated verification 验证配置，但 deactivate credential 不自动证明所有信息删除
<!-- daily-books-trace:SF-2026-ARXIV-2606-17122:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21337:start -->
- `SF-2026-ARXIV-2606-21337` — Daily `2026-06-20`；primary `arXiv:2606.21337v1`；Books review `books-review:SF-2026-ARXIV-2606-21337`。

  **已吸收的语义增量：** 训练数据 pipeline 应将任务生成、过滤、difficulty routing 与训练后 validation 绑定同一 lineage，synthetic volume 不是质量证明
<!-- daily-books-trace:SF-2026-ARXIV-2606-21337:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-22142:start -->
- `SF-2026-ARXIV-2606-22142` — Daily `2026-06-21`；primary `arXiv:2606.22142v1`；Books review `books-review:SF-2026-ARXIV-2606-22142`。

  **已吸收的语义增量：** RoboLineage 把 rollout、review、dataset decision、training run、policy metadata、evaluation、deployment recommendation 与 next-collection plan 变成 typed lineage artifacts，agent 只能在 artifact boundary 内推进。
<!-- daily-books-trace:SF-2026-ARXIV-2606-22142:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06442:start -->
- `SF-2026-ARXIV-2607-06442` — Daily `2026-07-08`；primary `arXiv:2607.06442v1`；Books review `books-review:SF-2026-ARXIV-2607-06442`。

  **已吸收的语义增量：** 新增证据边界：Replace trajectory-count coverage with reusable-structure coverage: allocate budget over primitive compositions and transition interfaces under diminishing returns, then choose stable representatives within each structural bucket. 该 delta 已进入 `books/part-04-training-system/27-data.md#L393`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06442:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06558:start -->
- `SF-2026-ARXIV-2607-06558` — Daily `2026-07-08`；primary `arXiv:2607.06558v1`；Books review `books-review:SF-2026-ARXIV-2607-06558`。

  **已吸收的语义增量：** 新增证据边界：Decouple operator time from physical robot recording by driving an action-conditioned video world model with human hand poses, retargeting the pose stream to a robot schema and treating the generated egocentric sequence plus action label as a derived training trajectory. 该 delta 已进入 `books/part-04-training-system/27-data.md#L411`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06558:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16900:start -->
- `SF-2026-ARXIV-2607-16900` — Daily `2026-07-19`；primary `arXiv:2607.16900v1`；Books review `books-review:SF-2026-ARXIV-2607-16900`。

  **已吸收的语义增量：** 新增证据边界：API specifications seed solvable tasks; a teacher proposes calls, a history-conditioned simulator produces derived responses, schema and semantic checks filter transitions, and a trajectory judge admits SFT traces before real-environment evaluation. 该 delta 已进入 `books/part-04-training-system/27-data.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16900:end -->

- `SF-2026-OPENAI-20260310-IH-CHALLENGE`：事件为[03/10 官方核心说明](https://openai.com/index/instruction-hierarchy-challenge/)，实际 RSS `2026-03-10T11:00:00Z`；[arXiv:2603.10521v1](https://arxiv.org/html/2603.10521v1) 是窗后补充证据，不改事件归属。实际核 §3.1–3.2 的规则/grader 锚点、在线攻击与验证限制，§4.2 Table 2 的 chat win-rate 0.71→0.66、preference 0.46→0.40 及 TensorTrust overrefusal 0.91→0.90，不能采用官网“no capability regressions”作普遍结论。§5.1 Table 6 去掉 Anti-Overrefusal 时 robustness 0.941→0.957、overrefusal 0.950→0.831、helpfulness 0.773→0.613；任务 split 和预算不明，不授等预算因果或普遍 recipe。§5.2–5.4 的静态/自适应监控收益不同，不授一般安全或生产能力；本次未复现代码。Ch27 SyntheticData 两段（当前309/311行）及285–335邻接与本章末注已由 root 非作者实际对读上述核心原文/§3.1–3.2/Table 2/Table 6，写后复核通过；本日日级验收另行进行。

- `SF-2026-ARXIV-2512-24503`：[exact v1](https://arxiv.org/html/2512.24503v1) §3 ordering reversal、§5 random-feature/precision 条件、§6及 Appendix D.1.2 的 proxy/target 实验。采用固定配置与各 recipe 调优两个不同估计对象、低但非趋零 LR 的诊断；23 recipes，GPT-2/Pythia/OPT 70M–1B、单 epoch/1024 context、FP32 proxy/BF16 target、32×H10080GB，不能推为全部模型/长训练的普遍排名保证。必要原源与实际正文/邻接/末注已由 root 非作者复核通过；未运行代码或复现实验。

- `SF-2026-ARXIV-2512-24265` — Daily `2026-01-02`；[Joint Selection for Large-Scale Pre-Training Data via Policy Gradient-based Mask Learning exact-v1](https://arxiv.org/html/2512.24265v1) §2.2–3、§4.1–4.3及§6/7.2。7分只采用固定数量无放回mask的单样本quality/set diversity联合目标、分块关系损失及完整curation成本；不采共享group stats推导的unbiased/variance保证、全局最优或实现已核。Dense/MoE有限数据/指标结果不授统一recipe，GPU型号/precision/总embedding成本未披露，未复现；必要原源、具体owner及实际正文/邻接写后已由root非作者复核通过。

- `SF-2026-ARXIV-2602-03103` — Daily `2026-02-05`；[TSS exact-v1](https://arxiv.org/html/2602.03103v1) §3.1–3.5、§4.3–4.4与§5反侧。6分具体gap深入仅采用固定目标Y、替代指令I_k的contrast specificity与质量项分账；MC替代分布不等真实CMI，retention fraction不匹配tokens/总compute，Random/PPL局部占优保留。未运行代码或复现实验；root非作者已实际核必要原源、具体owner及246行正文/238–258邻接与末注，写后复核通过；日级Gate待验。

- `SF-2026-ARXIV-2601-08699` — Daily `2026-01-15`；[RAGShaper exact-v1](https://arxiv.org/html/2601.08699v1) §3.3–3.4/Eq8–9、§4.3联合消融。2+2+2=6，teacher噪声暴露/过滤/masked-observation具体gap深入；仅采用数据条件责任，不授真实KB泛化或逐步路径真值。消融同时改变curation/elicitation、假shortcut18.5%/fallacy1.3%及额外teacher/过滤成本保留；未运行代码或复现。root必要原源/现owner写前通过并授窄锁，root已实际核两段正文、前后交接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-10097` — Daily `2026-02-12`；[Step-resolved attribution exact-v1](https://arxiv.org/html/2602.10097v1) §2–5/Eq2–15/Alg1、D配置。2+2+2=6，具体shared-body每use梯度+tensor-sketch差额深入；sum恢复body gradient-similarity非删除因果/loop进度，拼接及存储成本/optimizer与BPTT范围近正文。公式形状歧义不照录执行recipe，未核artifact或复现。独立reviewer必要source、root现owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10531` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10531v1) §3/Theorem3.1–Prop3.4及Appendix A必要递推、§5对照。2+1+2=5，fresh-target vs固定经验锚及每代样本量具体gap深入；仅有限类别条件模型，不采未知α通用配比、GPT设置矛盾或整证明无误，Appendix A conditional expectation局部错误已限定。未运行代码/复现；root必要原源、日期包络与具体owner PRE通过，实际两段/邻接/末注已由root非作者实际POST通过，窄锁释放，不授日级完成。

- `SF-2026-ARXIV-2602-11079` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.11079v1)；必要证据与直接反侧见本日 V3_EVIDENCE_CSIX_FOUR。2+2+2=6；同initial坐标双差ranking→等规模data干预验证差额深入，不授单样本因果或无utility损失。root已实际核必要原源/current owner及邻接PRE并授窄锁；root已实际顺读新增两段、邻接与末注，非作者POST通过，窄锁释放，未核代码/复现，日级未授。

- `SF-2026-ARXIV-2602-15210` — Daily `2026-02-19`；[Multilingual curation exact-v1](https://arxiv.org/html/2602.15210v1) §3–5。2+1+2=5，quality×固定mixture的双向transfer条件差额深入；保留3B/60B/50:50的12/13与Bengali、已有上游filter、未披露完整recipe、compound大run及跨model预算混杂，不授全语言无干扰。root必要源/owner PRE通过，root已实际核正文/完整邻接及末注，非作者POST通过，窄锁释放；未核代码或复现。

- `SF-2026-ARXIV-2602-12852` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12852v1) §3、§4/关键反侧。2+1+2=5，删条件历史后的邻接 thought 修复与 raw/pruned/rewrite lineage 差额深入；shortest-path predecessors 非依赖完备闭包、完整 action-set 一致非逐节点多数，PPL 不认证事实。root 必要原源/actual owner PRE 与实际正文/完整邻接/末注非作者 POST 通过，锁释放；未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-13013` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13013v1) §3、Tables7–8。2+1+2=5，audio/time anchors 与 Error/Missing 字段局部修复差额深入；同模型 judge 循环、coverage/hallucination 反侧及 stage 预算混杂保留，不授 verified 整池真值。root 必要原源/actual owner PRE 与实际正文/完整邻接/末注非作者 POST 通过，锁释放；未核数据生成或复现，非日级验收。

- `SF-2026-ARXIV-2602-16444` — Daily `2026-02-20`；[RoboGene exact-v1](https://arxiv.org/html/2602.16444v1) §3.2–3.4/4.1/4.3 与必要 Appendix D/F，2+2+2=6，具体owner差额深入。只采 valid-task 成功计数、scenario/语义子集的 LFU 候选集与 diversity–feasibility 反侧；5 teleoperation trials 不是 autonomous policy，900任务/每类300、250轨迹×9任务/20rollouts与pretrain300任务/15demonstrations/不同epochs分别绑定，不授 LFU 单因素全部收益。root 必要原源/actual owner PRE 通过，作者正文/完整邻接与末注写后顺读，root非作者实际正文/完整邻接/自身末注POST通过；未核实现或复现，不授日级完成。

- `SF-2026-ARXIV-2602-13103` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13103v1) 必要方法、关键对照/直接限制；2+1+2=5，具体 owner 差额深入。跨轮bank/代码双proxy与replay人口分账；非程序等价、伪标签真值或无成本防循环保证。root PRE通过授窄锁，作者完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16710` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16710v1) §2.1–2.5/3.1–3.6。2+2+2=6，真实humanvideo scale与aligned中训anchor分责差额深入；one-shot额外100 human demos、stage freeze/retarget、trial文字冲突与非iso-compute/scale-causal边界保留，不授零target数据或普遍law。root必要source/actual owner PRE通过；作者实际正文/完整邻接顺读，root非作者实际正文/完整邻接/自身末注POST通过，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17835` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.17835v1) §4.1–4.2/§5.1/5.3/AppendixC Table12。2+1+2=5，weightedSVD/gradient-matching低秩proxy差额深入；K-FAC/层局部surrogate、probe/damping、强压缩失败与construction+scoring成本近正文，不授普遍ranking/删除因果。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注实际顺读、限定diff-check通过，锁释放，root非作者实际正文/完整邻接/自身末注POST通过。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17066` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17066v1) §3–5/Table1、§6–7。2+1+2=5，历史loss拟合cheap-feature predictor再采样的控制面差额深入；额外candidate-forward与全部成本分开，改变人口非自动无偏/速度，history冲突及相关性非单调近正文。root必要原源/actual owner PRE通过并授一段/自身末注窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放。未核实现/复现，不授通用损失优先级或免费加速，非日级验收。

- `SF-2026-ARXIV-2602-18584` — Daily `2026-02-25`；[GIST exact-v1](https://arxiv.org/html/2602.18584v1) §3.2–3.3/4/5.1–5.5、E.3。采用 target-gradient SVD 方向选择与 optimizer-state/inverse-Hessian 分账；正 eigengap、residual/proxy 条件、rank/epoch 反退、目标偏置及异 checkpoint/dimension 成本口径近正文。低 loss 不授几何保证。root 必要原源与 actual owner PRE 通过并授自身两段/末注窄锁；作者实际顺读正文、完整邻接及自身末注；root 非作者 actual POST 通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-20296` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.20296v1) §3.1–3.3、§4.1–4.2/同池order对照、§5；2+1+2=5，具体数据课程gap深入。采用递归粒度/图difficulty/order；同teacher数值一致≠语义真值、difficulty代理、teacher总成本与weak-to-strong未来设想近正文。root必要source/actual owner PRE及actual505/507正文、496–515完整邻接和自身末注非作者POST通过，窄锁释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-21492` — Daily `2026-02-27`；[GradAlign exact-v1](https://arxiv.org/html/2602.21492v1) §4–6/Fig4/Table1–2/6–10。2+2+2=6，target-gradient选择差额深入；随机group std不授期望同方向，fixedstep/test-oracle分账、估计/validation支持与完整费用/静态回退近正文。root必要源/actual owner PRE通过并授单段窄锁；作者正文/完整邻接/自身末注已实际顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放；未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-22434` — Daily `2026-02-28`；[GetBatch exact-v1](https://arxiv.org/html/2602.22434v1) §2–4/§3.3与§4.2；2+2+2=6，有序批取/显式缺失语义差额深入。client sampling、coer默认终止、placeholder/HOL、429与random/sequential取舍近正文，不授cursor/bitwise recovery/global publication或全负载最优。root必要原源/actual owner PRE通过并授一段及自身末注窄锁；root已实际核新正文、完整邻接和自身末注，非作者POST通过，窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-21824` — Daily `2026-02-27`；[DocDjinn exact-v1](https://arxiv.org/html/2602.21824v1) §3–4/Table2–3，2+1+2=5；joint seed coherence不等边际配比，manual cluster选择与视觉student反退差额深入；语义可读非visualdomain替代、费用及真实回退近正文。root必要原源/actual owner PRE与实际正文333、完整邻接327–340及自身末注非作者POST通过，窄lease释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-23351` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23351v1) 必要blocks19–45/47–57/59–81/83–104/107–122/128–141及原包24直接控制/反侧；2+2+2=6，固定图采集类型/长caption反侧与truth权限具体差额深入。fresh非原prepared作者必要原证/actual owner PRE完成，未变身份/精确版/命题复用；获Ch27窄锁，人口、预算、未证与原路径回退近正文，作者已实际顺读正文/完整邻接/自身末注，root非写入者实际独读正文/完整邻接/自身末注POST通过，窄锁释放；未核实现/复现，非日级。

- `SF-2026-ARXIV-2602-23358` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23358v1) 必要blocks22–62/66–111/175–193/115–125及原包25直接控制/反侧；2+2+2=6，共同reference上index+label传输与隐藏preload/receiver费用具体差额深入。fresh非原prepared作者必要原证/actual owner PRE完成，未变身份/精确版/命题复用；获Ch27窄锁，人口、预算、未证与原路径回退近正文，作者已实际顺读正文/完整邻接/自身末注，root非写入者实际独读正文/完整邻接/自身末注POST通过，窄锁释放；未核实现/复现，非日级。

- `SF-2026-ARXIV-2601-05858` — Daily `2026-01-13` 增量；[CLewR exact-v1](https://arxiv.org/html/2601.05858v1) Algorithm1、§3、Tables1–2。2+1+2=5，fixed full-pool各epoch重访差额深入，restart非optimizer reset；翻译pair代理/目标分支、DPOP负侧与非causal-forgetting、费用和原采样共存近文。jan10_books_audit独立必要原证/actual owner PRE通过，root授Ch27窄锁；作者正文/完整局部邻接已顺读，root非写入者实际正文/完整邻接/自身末注POST PASS，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2601-07200` — Daily `2026-01-14` 增量；[SOT exact-v1](https://arxiv.org/html/2601.07200v1) §4/5/7 与 A1/A4/A11，2+1+2=5，global sample mass 与 safe/harm marginal transport 的具体数据选择差额深入。只采用结构链，不认证 Eq6 完整 solver/全安全或直接归一 w；任务参考失配、质量反退和 selection+training 全费用近正文。peer 必要原源/actual owner PRE PASS，root 授本段/自身注窄锁；作者已实际顺读正文1095/完整1089–1117及自身1594注，peer 非写者 actual POST PASS，窄锁释放。未核 artifact 或复现，非日级 Gate。

- `SF-2026-ARXIV-2601-18778` — Daily `2026-01-26` 补充；[作者Jan25机制事件](https://ssundaram21.github.io/soar/)与[PDF exact-v1](https://arxiv.org/pdf/2601.18778v1) §3.2/3.3、Table4/5、B.8/B.9必要核验。2+2+3=7，grounded teacher生成课程相对固定pool selector差额深入；PDF首页Jan27只作后来精确版本核验，不声称Jan25已公开PDF实验，HTML August24主体不作Jan25原件。Q_R训练奖励/held-out验收分开，reset/promotion、单3B/math、错误伪答案与双层全费用/回退近正文。root独立必要source/actual owner PRE通过并授两段＋自身末注窄锁；作者写后完整邻接顺读，root非写入者逐字核1109/1111、完整1098–1129及本注actual POST通过，窄锁释放。未核artifact或复现，非日级Gate。

- 2026-01-28 来源遗漏补查，arXiv:2601.18418v1：本日具名必要 Source 复用；root 实际逐字拟文、对应正文完整局部邻接 PRE 通过后授本段与自身末注窄锁。已写入，resume_20260128_audit 非作者实际正文、完整局部邻接与自身末注 POST 通过，窄锁释放；原直接反侧与费用/失败回退近正文保留，未核 artifact 或复现。<!-- source-family:SF-2026-ARXIV-2601-18418 -->

- `SF-2026-ARXIV-2602-11636` — Daily `2026-02-14`补查；[exact-v1](https://arxiv.org/html/2602.11636v1)，2+2+2=6，必要Source经review_20260214非作者限定通过，actual TRAIN-DATA owner/完整邻接与逐字拟文PRE通过，root授本一段及自身末注窄锁；作者实际新段/完整局部及本注顺读，非writer实际正文、完整局部邻接及本人末注actualPOST通过，root释放窄锁。具体费用、直接反侧及失配回退近正文，不授全recipe、普遍正确/因果/性能保证、实现复现或DAY。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-09206` — Daily `2026-03-12`补查；[MM-Zero exact-v1](https://arxiv.org/html/2603.09206v1) §2–4/6及Tables1–3必要正反侧，2+2+2=6，coder视觉产物/easy fidelity/hard consensus分权差额深入。root实际必要Source/原日期字段/owner完整局部PRE通过后写两段；未独核全部AppB/C、代码或复现，不授统一配置。多数/LLMjudge非gold、零seed非零先验、shortcut/类型塌缩/任务退步及完整角色费用近正文；冲突aggregate与ablationbase不采用。非writer实际POST待，不授DAY。

- `SF-2026-ARXIV-2603-12826` — Daily `2026-03-17`补03/16；[MCQ/IDC exact-v1](https://arxiv.org/html/2603.12826v1) §3–5/Tables1–7、A–C/F/G/Q及同v1 PDFp16 H2/H3必要审阅，2+1+2=5。只采用固定题干/gold、错误候选人口与集合依赖频次；答案reward非CoT真值，同义检查不认证所有剩余选项错误、降低通过率非排除歧义。保负侧/全费/可信原选项和独立审校回退，未核artifact或复现。

- `SF-2026-ARXIV-2603-15957` — [GASP exact-v1](https://arxiv.org/html/2603.15957v1)必要§3–5/Alg1/T1、A/B/C Tables2–4与D；仅hard内容引导lemma→lift及可解率筛选接口，shared-role身份/目标对齐未核、pass100跨seed/checkpoint联合与test择优、任务反退和全部筛选/生成費保留。不授本质难度、语义新颖/稳定目标突破、zero realdata或全费用性能保证；未核图像全部点/代码或复现。

- `SF-2026-ARXIV-2603-18361`：[CommonSyn exact-v1](https://arxiv.org/html/2603.18361v1)，必要§3/Eqs1–3、§4.1–4.5/Tables1–7、§6–7与A配置；仅组内quality/localrelation→跨组globalrelation选择接口，保scorer身份/共享proxy、Q–D与任务反退、人口/预算及Englishkeyword范围；不采精确recipe、普遍Pareto/泄漏豁免或全费用最优。未核代码/复现/全部附件。

- `SF-2026-ARXIV-2603-17693` — [SynRL exact-v1](https://arxiv.org/html/2603.17693v1)必要§2–4/T1–7及§6.2/T8–11。仅程序事件/状态答案、特权元数据CoT和真实/合成监督分流的有限接口；保解释非零误差、学生观察支持、人口/模型口径冲突、mix/primitive/冷启动反侧与全费用，不授21倍总效率、绝对正确或普遍真实迁移。未核代码/全部图像或复现。

- `SF-2026-ARXIV-2603-20004` — Daily `2026-03-24`补查；[ReViSQL exact-v1](https://arxiv.org/html/2603.20004v1)必要§4/5.1、5.2过滤/§6.1与6.5，2+1+2=5。仅query/schema/gold/合法结果grader与verifiedvalidation版本联合资格；保修题/nonempty/人口变化、original9k对verified约2462、30vs290step选择/训练时长、modelreviewer低recall/人工盲审非truth、filter误拒及费用token估算不等总费。不采purecleanup因果、humanparity或SQL部署安全；未核代码/复现，soleCh27不复制CISPO/Ch66通用验收。

- SF-2026-ARXIV-2603-23159 — [CCMA exact-v1](https://arxiv.org/html/2603.23159v1)，必要§3–4/T1与A–H相关校准/协议/T2；仅采用support-union disagreement→diversity控制接口，隔离mean-setsize≠coverage guarantee及shift/adaptive保证，保teacher退化、子池时长反侧与全费用；未核实现或复现。

- `SF-2026-ARXIV-2603-25269` — [exact-v1](https://arxiv.org/html/2603.25269v1) §3–5/Table2–4；仅辅助提议/人裁决与完整人工协议比较。保同LM重复非独立模型、one-shot/size反侧、筛选/claim人口、754/757和fullhuman人口差额、触发文字/图caption不闭与全部费用；不采goldtruth、消anchor/bias或成本倍率，未核artifact/复现。

- `SF-2026-ARXIV-2603-25489` — [exact-v1](https://arxiv.org/html/2603.25489v1) §3–6/T1–2、A/C/F/I/J；仅真实保留端/合成端与方向、variety身份分责。保Europarl/语域及token组成混杂、分类heldout非合成真值、字典/逆向反退、人审人口及API非全费；不采资源梯度唯一因果或普遍优选，未核code/全部variety附件/复现。

- `SF-2026-ARXIV-2604-00519` — Daily2026-04-03补窗；[Learnability-Guided Diffusion exact-v1](https://arxiv.org/html/2604.00519v1) §4.1–4.4/5.2–5.4/A.5–A.6/Table7。2+1+2=5，具体Books缺口定点深入，仅current learner/reference刷新与合成/selection生命周期；保proxy非真值/信息量、全部stage训练与κ候选费、有限CNN/κ3反退，不采39.1%信息overlap、未核JS或普遍LLM。reader逐字PRE通过后root窄锁实际写，reader实际正文/完整邻接/本人note nonwriter POST通过；未核代码/复现。

- `SF-2026-ARXIV-2604-02339` — 04-07补04-06自然日；SIEVE exact-v1 §3/Alg1/Eq1–3、§4/T1–2/F2–4、A/T3–4。仅采用seed/context-applicability两份支持集分离与query配对lineage，由Ch27唯一owner、Ch29接成熟distillation目标；保model-filter非oracle、三seed非总预算、diversity/重复regime反转、完整费用与独立验证退路。root非作者已实际核必要Source、具体owner/逐字PRE与写后正文/完整邻接/本人note，POST通过；作者同步本记录后释放窄锁。未核artifact/复现，不授日级完成。

- [exact-v1 07306](https://arxiv.org/html/2604.07306v1) §3.2–3.3/Eq4–7/Alg1、§4.2–4.4/Table5与B2必要反侧；5分标准后为loss轨迹reference缺口进一步深入，仅采用相关性选择及reference人口边界，不采梯度对齐/原目标自动无偏；必要证据、逐字正文及实际正文/完整邻接/本人注的非作者写后复核通过，未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-07306 -->

- [exact-v1 07328](https://arxiv.org/html/2604.07328v1) Def2、§4/5.1 Scheme/Th2及5.2；深入，仅采用固定训练circuit的未来measurement预测接口与稳定性条件，不采现实LLM通用界、已部署删除或隐私保证；必要证据、逐字正文及实际正文/完整邻接/本人注的非作者写后复核通过，未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-07328 -->
- `SF-2026-ARXIV-2604-08519` — [exact-v1 PDF](https://arxiv.org/pdf/2604.08519v1) §3事实/容量条件、§4 Alg1–2/Wiki评价、D2–3单位/成本反侧；仅采用wholefact与token筛选不同、head/flatten及nonfact重标分责，保NLU/覆盖损失与全部候选/搜索费，不采普遍2bits常数、同step等FLOPs或小模型全能力等大模型，未核代码/复现。
- `SF-2026-ARXIV-2604-08271` — [exact-v1](https://arxiv.org/html/2604.08271v1) §3.1–3.2/4.1–4.3/T1–3；output抑制/feature可分/特定样本影响分责，保含forget标签probe再训/retain-onlyRetrain仍高probe与CMF output/retain代价，不证完整擦除，未核实现/复现。

- `SF-2026-ARXIV-2604-15461` — Daily2026-04-21补Apr20；[PersonaLedger exact-v1](https://arxiv.org/html/2604.15461v1) §2–5/Table1，2+1+2=5，为DP摘要→schema→生成分布/效用交接缺口深入。保synthetic消费者源、统计未充分传播替代解释、保护单位/训练量/类比不匹配与全费，不授真实银行、LMprior唯一因果或独立DP认证。fresh非作者R2必要Source、root实际A6 owner/逐字PRE通过，按唯一窄lease写入；root实际真实正文/完整邻接/本人注POST通过，窄lease已释放；作者仅同步本注，不授日级完成，未核artifact/复现。

- `SF-2025-META-SAM3D-OBJECTS-NOV19` — Daily2025-11-20补Nov19；[原机构披露](https://ai.meta.com/research/publications/sam-3d-3dfy-anything-in-images/)Nov19人机协作3D监督路线，后Nov20 [2511.16624v1](https://arxiv.org/html/2511.16624v1)必要§3.2/A.2–A.4/A.6/§4/Table4/7/D.1–D.3/AppendixF仅补证，不称triage/阈值/全部recipe当日同bytes公开。2+2+2=6，具体Ch27差额深入；仅限定不能编辑/构造候选的择优拒绝协议、D+/r/D-/scene alignment消费者与all-fail专业构造分支；保不可见几何假设、vIoU反退/阶段预算混杂和全费，不授gold真值、物理安全、全长尾或SLO。原PDF零bytes失败不作证，未核代码/制品或复现；Ohm§15必要Source/owner通过，Ohm§16逐字PRE通过，作者按root§5唯一窄锁实际保存/self-read，Ohm§17完整新增/两侧/本人注actual POST通过，root§6实际读回接纳并释放本窄锁；本人仅同步已发生行政事实，不授DAY/FINAL。

- `SF-2026-ARXIV-2604-17931` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17931v1)必要Source与本日SUP有效，2+2+2=6，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-20544` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20544v1)A5必要机制/评价及直接反侧，2+1+2=5，A7具体数据接口差额深入。有限sensor/覆盖人口与全费近文，不授真值、因果或普遍最优；非作者必要Source已通过，root实际现正文/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际正文/完整局部/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-20549` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20549v1)A5必要机制/评价及直接反侧，2+1+2=5，A7具体数据接口差额深入。有限sensor/覆盖人口与全费近文，不授真值、因果或普遍最优；非作者必要Source已通过，root实际现正文/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际正文/完整局部/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-20720` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20720v1)A5必要机制/评价及直接反侧，2+1+2=5，A7具体数据接口差额深入。有限sensor/覆盖人口与全费近文，不授真值、因果或普遍最优；非作者必要Source已通过，root实际现正文/逐字PRE通过并授单段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际正文/完整局部/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-22951` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.22951v1)§3–5/7必要主线、population MSE/梯度与合成对照，3+1+3=7。仅head→共享信号幅度→tail的受限解释，不采用全AppA复杂度或通用Transformer保证；root必要Source、actual owner/逐字PRE及非writer实际POST（正文完整两侧、本人注、限定diff）均通过，窄lease已释放。理论假设、频率/测试分账与全部费用近文，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-22693` — Daily2026-04-28补Apr27；2+1+2=5，R28.33 actual§3～5/Eq2～14/Alg1/date；sourcequota与conditionalranking分责，median/mean、logratio假设/平均vs最大diameter、bucketguard与validation/test身份边界保留；mBART50 LoRA/939steps与denseA100/TFIDFCPU成本路径不合并，未核代码复现。 reader actual owner/逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接；reader R28.47实际非writer POST通过，root接纳并释放指定窄lease，仅行政同步本人注。

- `SF-2025-ARXIV-2504-21198` — Daily2025-05-02补May1；[exact-v1](https://arxiv.org/html/2504.21198v1)§3–5/T1–4/Limitations，2+1+2=5，具体exposure支持差额必要深入。Boyle仅采伪OOD识别/有类名生成→图训练消费者分责，保transductive/validation身份、符号争议、ID退步及全费，不授原公式recipe或自然OOD覆盖。root§8受限Source/评分、作者包§21当前owner/PRE及指定单段/marker/本人注许可已通过；作者按许可保留是否构边的可选性后实际保存，root§11实际完整正文/两侧/本人及前注非writer POST通过并释放窄位；仅同步既成事实，不授DAY或复现。

- `SF-2025-ARXIV-2504-20644` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20644v1)§2/3/4/5、Alg1/Tables1–5/11–13与Assumptions1/2必要域，2+1+2=5，集合谱筛选差额深入。仅替代proxy/训练人口与预算分责，保归一/配额/复杂度未闭、不授公式recipe/全proof、单任务反退/encoder与quota依赖及全费用，不采98.5%全训练省费或普效；未核代码/图像像素/复现。Newton§58/61必要Source与具体采用差额/逐字PRE通过，root已授query谱段后/likelihood前指定窄位；Godel按原正文保存，Newton§62一次实际非writer完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2504-20484` — Daily2025-05-01补Apr30；[exact-v1](https://arxiv.org/html/2504.20484v1)§3–5/Tables1–5/Limitations/A与current必要域，2+1+2=5，配对context/causal语序与窗口边界差额深入。保topic非平行/段序非语义、SPLIT/超窗未闭、token/扩增口径与英语/方向反退及全费用，不授无遗忘/污染已排或精确无损recipe；未核代码/全部附表/图像/复现。Newton§71/73必要Source/实际owner/逐字PRE通过，root已核当前完整两侧/本人注并授本单段窄位；Godel按稿保存，Newton§77一次非writer实际完整新增/两侧/本人注POST通过，root已消费接纳并释放指定窄位；仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2604-27932` — Daily2026-05-02补May1；v1§3–6/T1–7，2+1+2=5，epoch配额与样本刷新差额深入。保α有限范围/Pi>1实现未核、同预算GPUh增加与跨协议节费分开、鲁棒性反退；未核代码/复现。root C14实际必要Source/owner/逐字PRE通过并授本单段及本人注窄lease，作者已按许可保存；作者已actual顺读完整新增/两侧/本人注；root C15非writer实际POST通过并释放指定窄lease，作者仅行政同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-21874` — Daily2025-07-01补Jun30；[Adversarial Mislabeling exact-v1](https://arxiv.org/html/2506.21874v1)§3/5–6/T2–8/7.2–7.3/8.2–8.3/T11/A.1–A.2，2+2+2=6，provider图像经captioner进入派生监督的信任转换差额必要安全深入。root本日§34受限Source/6分/唯一TRAIN-DATA差额、§36逐字PRE/完整邻接通过并授指定窄位；Boyle已按稿实际保存；root本日§37已实际完整新增/两侧/本人注及限定两层检查非writer POST通过，接纳本项实际整合并释放指定窄位。保MSR/条件PSR人口、选择与clean质量/全费，不转写优化攻击recipe、不授商用普遍率或单filter完整防御；未核图像/代码/复现，不授DAY。

- `SF-2025-ARXIV-2506-22241` — Boyle，Daily2025-07-01补Jun30；[exact-v1](https://arxiv.org/html/2506.22241v1)必要增强Eq1–8/Methods/Results/T1及SupA直接反侧，2+1+2=5，仅中间变换→非unitary消费的训练数据接口差额深入。root本日§77实际必要Source/唯一TRAIN-DATA与作者77.1逐字PRE通过，授截断完整段后/Data lineage标题前单段与本人注；不采隐私proof/角度方差/absRZ冲突recipe、量子加速或普遍label不变。未核图/code/复现；Boyle按许可实际保存并完整self-read，root本日§83已实际完整新增、全部直接两侧与本人注非writer POST通过，接纳实际整合并释放指定窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2507-01352` — Daily2025-07-04补Jul3；Noether，[Skywork exact-v1](https://arxiv.org/html/2507.01352v1)§2–4/AppA/C.1/D/E，2+1+2=5，偏好数据角色/自动consistency支持域必要深入。人核参考/silver/current-RM/judge分责，不授gold=truth、discard全错/flip通用纠错、全榜/Safety或端到端省费；优先客观/低争议、首轮消融/16M对照与最终池、macro口径/GPQA反退/全部成本保报告。未看曲线像素/核代码/复现。Ohm13–15实际Source/owner/逐字PRE通过，root已授retention完整段后/分解审计前指定单段和本人一注；作者已按许可实际保存，Ohm25已非writer实际完整新增/完整两侧/本人及前注POST通过，按root现行授权本项实际整合生效并释放该指定窄位；仅同步已发生事实，不授DAY。

- `SF-2025-ARXIV-2507-01785` — Noether，Daily2025-07-04补Jul3；[MuRating exact-v1](https://arxiv.org/html/2507.01785v1)§3/4/Eq1–4/Tables1–2/A/B及D必要，2+1+2=5，Ohm83真实必要原域复用，跨语比较标签/score差约束/每语筛选支持与实际pretrain消费者小gap深入。保翻译/英语准则、margin/heldout、每语quota非等量、同预算归因/任务反退与全部费用，不授绝对质量/全部语言保序或全面支配；未核translation尾表/图像/代码/复现。Ohm87必要Source/5分/具体gap/逐字PRE通过，root已协调retention完整段后/Skywork完整首段前本单段窄位；正文与本人注已实际保存，Ohm93一次真实非writer完整新增/完整两侧/本人注POST已通过，依root协调授权生效并释放本精确位。

- `SF-2025-ARXIV-2508-21365` — Godel，Daily2025-09-02补Sep01；[Think in Games exact-v1](https://arxiv.org/html/2508.21365v1#S3)本人§3–4实际读，Newton本日7另实际§6/7与A3T4/5复用。2+1+2=5，仅backward-fill/priority overwrite→replay-label verifier的目标时域接口；Table5未闭完整priority、Lfill/Loverwrite/ties，不授可执行recipe/live-game回报/faithful解释/安全或跨模型净成本。保观察与事件时刻、原日志/专家/teacher/训练全费；窗口/依赖/target版本化为本项目推导。Newton必要Source/具体owner/逐字PRE通过，root已协调本单段/独立marker/本人注，已按稿实际保存；Newton本日10真实新增/完整两侧/本人注POST通过，指定窄位生效释放，未核代码或复现，不授DAY。

- `SF-2025-ARXIV-2509-02040` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02040v1) §2–3/4.1–4.2文字/4.4–5/Limitations/Alg1/Table5/10/AppB.3必要，2+1+2=5。仅属性重组与回池人口，保标签改变/启发式距离/active复合消融/alpha未消费与全费，不采通用覆盖或实际fitness保证；未核全prompt/全表/图像/代码或复现。Ohm§40真实必要Source/正式评分/具体owner与逐字PRE通过，root仅协调本批准单段/独立marker/本人注；已实际保存并经Ohm§43一次真实完整新增/完整直接两侧/本人注POST通过，本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-03501` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.03501v1)§2–5/T1–6必要域，2+2+2=6，派生视频metadata→条件QA监督分支。保单帧mask训练/完整masklet评价、模块/人口/配比混杂、负例构造与假缺席/漏track、各组/可视提示反退及全费；不采输出端定位、通用真值/最佳mixture或安全，未核实现/全图像/复现。root本日§3实际必要Source、唯一TRAIN-DATA具体gap与作者7.1逐字PRE通过并授本单段/独立marker/本人注窄位；作者已按许可实际保存，root§6真实非writer完整新增/两侧/本人注POST通过，本精确位生效释放，不授日级。

- `SF-2026-ARXIV-2605-14350` — Daily2026-05-16补May15；[exact-v1](https://arxiv.org/html/2605.14350v1)§3–5/Alg1/Th4.2与F1–2必要，2+1+2=5。仅采样与重权的有限数据/估计接口；保reference低估、缺样本默认零、大步震荡、条件平均界与全费用，不采Alg1行13反向文字recipe、普遍PPO收敛或墙钟收益。root首读R125、作者另一人必要原证/date/actual owner已核；未核实现或复现。

- `SF-2025-ARXIV-2509-02973` — root，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.02973v1)Methodology/Alg1/式1–4、完整实验/必要T1–12/A–C，2+1+2=5。只几何变换后的新mask资格/box proposal与整图过滤消费单位；保阈值回环/AdaptiveStrength、20vs30%、rare/多数据反侧和全费，不采准确完整recipe/普遍效率或完美标签。未核图像/数据、代码或复现；Boyle47必要Source/具体owner/逐字PRE通过，root按当前完整邻接协调并保存本一段/独立marker/本人注；Boyle52一次真实非writer完整新增/两侧/本人注写后检查通过，本精确位即时生效释放，仅同步既成事实，不授日级。

- `SF-2026-ARXIV-2605-16181` — Daily2026-05-19补May18；exact-v1 §3–5/Eq1–8/T1–3/B2/B5/B6必要，A67/R151，2+1+2=5。只原score矩阵→归一/track/topK组内通道与rank1敏感性，保T1 p/r2:5同LDS序错误、offset/sign/残余/genre与z边界及全费；不采因果可靠/法律结论、全局排名、实现或复现。

- `SF-2026-ARXIV-2605-14379` — [DAGS exact-v1](https://arxiv.org/html/2605.14379v1) §4/6/A/C必要域；6分，中间完整simulator reset改变同信息集belief的差额。只采来源flag/原root验收分责，保理想独立子策略不等shared PPO保证、β1无root、有限小博弈/搜索全费；未核代码或复现。

- `SF-2026-ARXIV-2605-17938` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.17938v1) 7分；必要§2/4/5及反事实重训/一致噪声消融；只保null约束与共享噪声比较，非因果或真实删除认证。 来源/具体owner/PRE由may20_supp_reader独核，正文仅限A4批准稿；未核代码/运行复现。实际两新段、完整直接邻接及本人note已由非writer R11写后通过，窄位生效释放；非整日验收。

- `SF-2026-ARXIV-2610-06329` — [exact-v1](https://arxiv.org/html/2610.06329v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2–5/B/D，stale-source/有效计数与凸界/实现/mean反侧；reader1 §17必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现。

- `SF-2026-ARXIV-2605-19839` — Daily2026-05-21补May20；[exact-v1](https://arxiv.org/html/2605.19839v1)§3–5/T1–4/A1必要，2+2+2=6。仅外部reference/受控退化负例与warmup→pairwise接口；保PickScore选评耦合、生成reference反侧、两阶段全费及独立质量，非真实必优/同预算普胜。root R26必要Source/日期/具体owner及A20逐字PRE通过并授本单段/本人注，作者已真实保存并自读，root R27实际完整新增/两侧/本人注非writerPOST通过并释放；仅同步既成事实，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-08724` — Carson，Daily2025-09-12补Sep11；[exact-v1 PDF](https://arxiv.org/pdf/2509.08724v1)§2–3/5/A1–2全部必要流程/prompts。2+2+2=6，仅跨repo issue语义镜像/target test-first缺陷与inversefix/faithfulness分验；保156/177与184人口、混源/Mask反侧、百分点/上下文预算及全部Gym/生成/轨迹/训练费。未核全像素/实际repo-Gym数据或复现；Zeno115首Source相合，Zeno121必要Source/正式分/具体gap与逐字PRE已通过，root后到新授本指定原一段/独立marker/本人注已真实保存，Zeno127一次实际完整新增/完整直接两侧/本人注/限定diff nonwriter POST通过，第17整合生效释放，不预DAY。

- `SF-2025-ARXIV-2509-09082` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09082v1)§3–7/Alg1/式1–7/T1–7必要域，R30首Source/Zeno82一次独核，正式2+2+2=6，唯一Ch27。只teacher多策略gold通过数→SFT/RL消费者资格分配，保代理非真值/阈值与负样本人口/分项反退及全部teacher训练费用；Eq5零分母/Eq6未定义faithfulness不授完整RL配方，不采用科学应用成果。未核全像素/实现/训练复现；Zeno86逐字PRE/root本次精确新授已过，作者按R57原三项真实保存，Zeno95唯一实际nonwriter完整新增/完整直接两侧/本人注/限定diff POST通过，第14实际整合生效并释放指定窄位；本注仅同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-04575` — Bernoulli，Daily2025-09-09补Sep8；root85首Source后本人62一次实际非准备者核exact-v1 §2–5/7、式1–6/Alg1/T1–2/A.1–A.5/T3–6，正式2+1+2=5，唯一TRAIN-DATA Ch27 partial-history训练起点gap。保父score继承/确定性限制、reward分支/零分母、tool4次改写/训练测试预算与完整prefix/环境/embedding/执行全费，不授多步单调/普遍compute-equivalent。未核实现/复现；root86逐字PRE/fresh窄授后已按62.1真实保存，root87唯一实际nonwriter完整新增/完整两侧/本人注POST通过，第19整合生效并释放指定窄位；本注只同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-06524` — Darwin，Daily2025-09-10补Sep9；exact-v1 §3/Eq1–3/Prop3.1、§4–5/T1–3、A1–5/T4–6、B/T7及C/T8必要，2+1+2=5。仅reference-trained prefix与候选有无prefix似然比较的域筛选接口，保估计比值非真实posterior/最优错误率、域非质量/价值、阈值人口/表内反退与全费，不授MI/无损/普遍效率；未核图像像素/实现/原数据/训练或复现。

- `SF-2025-ARXIV-2509-06501` — Darwin，Daily2025-09-10补Sep9；exact-v1 §2.1–2.4/Eq1–3/T1、§3–5/Eq4/T2及B完整tool schemas必要域，2+1+2=5。仅原证保留/线索删除的long-to-short QA演化与SFT/RL标签分责，保同答案非唯一可解、摘要browse/judge非truth、难度/预算共变与全费，不授100turn能力/内部推理或净效率；未核完整A长轨迹/图像像素/代码、网页事实或训练复现。
- `SF-2026-ARXIV-2610-25836` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R17必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R29一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25751` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R19必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R29一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25612` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R25必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R30一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。

- `SF-2025-ARXIV-2509-07311` — Darwin，Daily2025-09-11补Sep10；[exact-v1](https://arxiv.org/html/2509.07311v1) §3.1/3.2原式、§4.1–4.3/T1–2及§5必要域，Bacon130首读/Darwin96一次非准备者采用，正式2+1+2=5，唯一TRAIN-DATA/Ch27小gap。只自生成末token跨层cosine与时间代理标签的静态选样接口；dataset聚合到逐条筛选粒度未闭、标签非membership/知识真值、生成条件依赖、长摘要反退与全费保留。未看图像素/原数据/代码或训练复现。Bacon134逐字PRE与root本轮fresh精确窄授已过，作者已按96原稿真实保存；Bacon150唯一actual完整POST已通过，本轮I1生效且窄位释放。本次仅同步本人末注既成状态，不重研究/POST，不预本轮DAY。

- `SF-2025-ARXIV-2509-07730` — root，Daily2025-09-11补Sep10；exact-v1 §3–6/T1–6/A2–3/B1/B3/T10/13/C/D/T12必要域，Bacon174首包→root ROOT-A2一次实际采用，正式2+1+2=5。仅相异label分组→每组提案→二元复核的标注接口；保候选支持/未校准概率、指标分母与局部反退、伪码/训练顺序未闭及全部费用。未核全关系说明、图像素、代码或复现。唯一TRAIN-DATA Ch27窄差额；Bacon200/203原稿及措辞残差PRE已过，root fresh完整两侧后按批准稿真实保存；Bacon205唯一实际完整写后复核通过，本轮第6新增整合生效且指定窄位释放；本注只同步既成事实，不第三核或预DAY。

- `SF-2025-ARXIV-2509-12089` — Bernoulli，Daily2025-09-17补Sep16；exact-v1 III/IV/式1–33/Alg1/TI–XI必要域，正式2+1+2=5/唯一TRAIN-DATA Ch27。只参考与当前learner逐patch loss差提出监督权重，保label继承/reference支持、stop-gradient路径未披/全前向和后AE消费者、测试clutter分位阈值非部署保证、数值/人口反侧及全reference/训练/评分回归费；不采一般泛化最优或执行recipe，未核全图/实现或复现。Lovelace47必要Source/原5/owner/逐字PRE通过，root本轮fresh仅授原三项窄位；批准正文/独立marker/本注已真实保存，Lovelace50唯一actual完整正文/全部直接两侧/本人注POST通过，第10实际整合生效、指定窄位释放；仅同步既成事实，不第三Source/书段或授DAY。

- SF-2025-ARXIV-2509-07858 — Darwin，Daily2025-09-11补Sep10；Bacon224首准备/本人152一次必要采用，exact-v1 §3–4/式1–4/T1–5、§6/A/C/E完整必要假设/式5–13/T6、F–H/T7–8，正式原2+1+2=5。只教师目标筛选回训合成器与另target双consumer准入，保gradient proxy/调权选择/第三轮及跨target反退、理想固定点隔离和全费。未核精确prompt/图像素、数据/代码或复现；唯一TRAIN-DATA Ch27小gap，Bacon234纯PRE/root本次fresh仅授原三项，Darwin已真实保存，Bacon237唯一实际完整POST已通过，本轮I12生效/窄位释放；仅同步既成事实，不第三核，不授DAY。

- `SF-2025-ARXIV-2509-10369` — Carson，Daily2025-09-16补Sep15BJT；Zeno137首必要包，本人REPAIR82一次实际采用exact-v1 Results/Limitations/Methods式1–4/训练与统计/Table3文字及notice，2+1+2=5/唯一Ch27。只source/cohort组批改变负例联合人口，不重计CAPE/InfoNCE，不授临床或硬件唯一因果、同边际实际曝光/同费认证、全未见域或普遍去shortcut。保head/pretrain分责、Table3反退/文表冲突、全费与原混批/可信配对退路；未核像素/私有数据/代码或复现。Zeno151原三项/完整邻接纯PRE通过，root本轮fresh仅授本精确位后本人真实保存；Zeno154唯一实际完整nonwriter POST通过，I17生效且窄位释放；未作日级验收。

- `SF-2026-ARXIV-2606-00544` — root，Daily2026-06-03补Jun02；exact-v1§2–3/5–6/B1–3/C2必要，正式2+1+3=6，原准备3+1+2=6未冻结/原JSON保持。R148首次必要/actualCh27原两段PRE两条件修句通过；只固定theta/finitevariance/条件iid的两层采样与target身份，不授训练后能力、整数或全流程最优。保q≠P/相关生成、continuous阈值、matchedsteps非全部token/FLOPs、T2coverage反侧和全部费用，未采完整uniformbound/全部selector网格、代码或复现。root已真实保存/完整新增与两侧/本人注自读，jun03_next_reader R149唯一非writer实际POST通过，本窄位生效释放；不预日级DAY。

- `SF-2026-ARXIV-2606-13796` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13796v1)§1–6/A1–4、D.1/D.5、F.2必要，3+2+3=8。仅OU残余截断/固定点/正fresh条件下annealing与lineage分责，保非Gaussian不变分布资格、score正则/谱L2、ideal初始化/误差、有限CIFAR proxy/8vs10代精数隔离与全费；未核实现/复现。作者唯一首备；jun16_review§7–8必要/actualowner/两条件修句整体PRE通过并直接窄授，已真实保存完整单段/本人trueH2注；reader§9唯一实际POST通过、窄位生效释放，本注仅同步既成，不预DAY。

- `SF-2026-ARXIV-2606-13808` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13808v1)§3–5/T3/5与Limitations必要，2+2+2=6，stage/被标字段与文化学习资格差额深入。保公开横向corpora非同模型遗忘、低tagagreement、抽样/翻译、marker与筛池不同干预及全费，不授完整marker配方/普遍文化能力。作者唯一首备；jun16_review§42必要/actualowner/原单段PRE通过并窄授，作者已真实保存原完整段/本人注，jun16_review§45已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；仅行政同步既成结果；未核全附件/实现/复现，不预DAY。

- `SF-2025-ARXIV-2510-01688` — Hilbert，Daily2025-10-04补Oct03；FormatInertia exact-v1 §3–5/T1–4/Limit/A/B/E/H必要，2+1+2=5，对话horizon分箱/配额与逐turn/token曝光具体gap深入。保iid历史最大相似度机会数反侧、format/信息进展分账、8000/8006与999身份、模拟人群/内容和token预算混杂及全费；不授唯一因果、临床效果或全域对话鲁棒。未核全部prompt/图像素/外部代码/复现；PRE/POST仅按唯一reader实际记录同步。

- `SF-2025-ARXIV-2510-02119` — Hilbert，Daily2025-10-04补Oct03BJT；2+1+2=5，A530唯一首必要，仅条件样本/真实n、二阶矩与扰动几何的具体gap深入。保H1–5/conditioning、risk常数与lambda资格、mask Table1/A.2 E110–111二阶系数有限反侧、经验参考/零正则实验及全费；不采完整Th1/2 proof/精确常数、mask执行recipe、普遍DNN/LLM收益或净省。两HTTP200/exit28 partial保真，C尾及全B证明未闭不冒全文，未核曲线pixels/代码或复现；PRE/SAVE/selfread/唯一POST仅据本日canonical真实后到层。

- `SF-2025-ARXIV-2510-08245` — Aquinas，Daily2025-10-11补Oct10；exact-v1 §3–8/式1–7/T1–4/A训练/B硬件必要，HTTP200/exit28/356820of417495B仍partial，所需域闭合。2+1+2=5，仅CD逐token生产全corpus→新learner混合预训接口差额深入；保GOOD/每task选后、bootstrapSE/符号冲突、PPL与任务反侧、长尾/安全未验及双模型全费，不采显著性/普遍能力或净省算力。未核尾部全表/全曲线/实现/复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-11031`：Popper，Daily2025-10-15补Oct14，exact-v1 §2/3/4必要域/AppB/F1，2+1+2=5；HTML部分传输但该域完整到达，仅采用形式gold/语言转述与逻辑/数值难度分责。保过程提取误差、有限运算/SFT规模与完整费用，不授一般语义正确/通用迁移；未核全F实现/代码/复现。PRE/SAVE/完整自读/solePOST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-12071` — Herschel，Daily2025-10-16补Oct15；[exact-v1](https://arxiv.org/html/2510.12071v1) §2.2–5/B/C2–C5必要，3+1+3=7。仅checkpoint-conditioned局部敏感度与LOO/SGD因果分责；保Pearson/cov尺度、toy选参、非平衡理论缺口与算法符号未闭/全费，不采最优课程或直接改corpus。未核代码/复现；整体PRE、真实SAVE/完整自读与sole actualPOST仅据本日canonical实际后到层。

- `SF-2025-ARXIV-2510-11677`：Popper，Daily2025-10-15补Oct14；完整消费Epicurus R10首次必要§2/3.1/3.2及结论，2+1+2=5。只分阶段时间资格/现代teacher来源审计；不采0/0独立定理、严格无泄漏或金融回报，保OCR/筛错和全费。未第二Methods/交易表/代码/复现；PRE/SAVE/自读/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-11944` — Herschel，Daily2025-10-16补Oct15；消费Cicero R14 exact-v1 §3.1–3.2/4/5表1首必要，2+1+2=5，函数AST依赖/局部描述→入口生成的制备顺序差额深入。保typecheck非原命题等价、Herald部分BEq反退、mix/对齐共变与全部token/制备训练费；未第二Methods/代码/复现，不采通用形式正确。整体PRE/真实SAVE/完整自读/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-12547` — Herschel，Daily2025-10-16补Oct15；writer exact-v1 §3–4/5.4/T3/5.6/T7/B1必要及Cicero R43 key，2+1+2=5，仅给定transform族/environment policy与robust目标交替差额深入。保stable conditional、bounded/subgamma/iid/data-independent prior/KL支持条件、LoA/LA不授同最优点、ResNet50 mean92.1<93.2及18worst78打平、warmup/MC口径和全费。不采理论率/通用OODrecipe，未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-12617` — Herschel，Daily2025-10-16补Oct15；消费Cicero R26–27 exact-v1 §2.1–2.3/3.1–3.2/T1–2首次必要，2+2+2=6，仅冻结LM/cached embedding下head训练的storage顺序/worker/buffer与排名差额深入。保pre-shuffle非全seed/硬件差归零、AUROC/MCC及4%人口分开、新存储/顺序恢复/head全费，重复seed/hardware/precision未齐不补；不采Science结论/current2026排版作2025day。未第二Methods/代码/复现；PRE/SAVE/fullselfread/solePOST只本日canonical实际层。

- `SF-2026-ARXIV-2606-17706` — Daily2026-06-18补Jun17；精确17706v1，消费sole§89必要§2–4。只采用scoring/pacing/LR三因素分账与full-data有限负结果；不采用m=0 guard未闭的数值recipe、无重复/不确定性不补显著性、不外推LLM。作者actualowner与完整窄稿，sole§94完整PRE通过，实际SAVE/自读与solePOST只按canonical真实层记录；原5不变，未复现。

- `SF-2026-ARXIV-2606-18209` — Daily2026-06-18补Jun17；exactv1，sole§132必要3–5/T2–5/B/B1，本作者本节actualowner。仅评价期hard/teacher-soft协议与资产差额；3runs/ResNet18/50、IPC10/50与ImageNette反侧、ImageNet100 subset来源、loss/aug/epoch差别保留，不称DD皆败/CS总便宜。表中6h/3h对1.4/2.5/12h非全成本；hardware/precision/完整SLO未披，全费，未核code/复现，原5不变，待sole一次PRE/actualPOST。

- `SF-2025-ARXIV-2510-21204`：Daily2025-10-28补Oct27；R18必要/R25实际gap，2+1+2=5。仅结构prior覆盖/G与real-P分责，保有限表格人口/消费模式及全费，不扩领域应用；未核实现/复现，完整PRE/SAVE/自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-21303`：Daily2025-10-28补Oct27；消费sole R37 exact-v1§3–7/AppA必要与R39 actual gap，2+2+2=6，固定质量集合差额深入。只采同theta逐点支配/等size/固定epsilon下setinclusion，不采未闭Bayes共享项相消、overlap充分定理或任意k；保100模型近似/小tabular/全费，不授DP/公平因果。未第二Methods/复现；PRE/SAVE/自读/solePOST只本日actual。

- `SF-2025-ARXIV-2510-25771`：Daily2025-10-31补Oct30，exact-v1 PDF§5.1/5.3/7.1/7.2.1–2及footnote30，3+2+3=8。仅filter条件富集原泄漏与实际retained-population复查差额，保35注入/100000池、四classifier、FP/FN与难度混杂、Garlic额外tokens/ANLI反退、judge proxy与artifact冲突，全费近文。未核代码/完整artifact/复现；Harvey R19必要/R22全文PRE有效，root指定两段及本人注ownership通过；实际SAVE/完整自读/POST按本日canonical后到事实。

- `SF-2026-ARXIV-2610-35491` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.35491v1)首次必要§3–4/A采用假设/B1–7/D1–5/E1–2由sole R120独核，2+1+2=5，只wholebatch+history softprototype state反馈SD3.5LoRA policy，不重授GRPO/LFU/最终择样。真实trainmask区域DINO bank、生成图ensemble majoritymask同表示cos非负softcount、先全batch增量再sharedstate逐项reward/整batchhistorycommit；同prompt组标准化/advclip±5/transitionclippedsurrogate/固定统计不授iidbandit/下游risk无偏或entropy最优。Rewardmember也参与COCO伪label非独立真值。Main25runs=5sets×5studentseeds非25policy，D3另3policy25.18±.30仅有限变动；累积loss非全factorial，强DINOcoreset缩差。E OneFormer+ResNet50未进reward/筛选/伪label/学生仅独立classunion/pairwiseoccupancy/cooccurrence/relativegeometry，不授完整boundary/layout；5storedsets SD非5policy。ADEfeaturecoverage.447<Uniform.525/precision.796<.878，COCOoccupancy.301<.304、pairprecision/Vendi/FID/KID/LPIPS反侧保。B6同SD3.5 25.47vs23.95、近generative49vs50GPUh bestofN25.47vs23.29只有限policy塑形，明确排preprocess/reward/pseudolabel/student；B5旧Freestyle48h他文换算非同卡自测，不授同全预算。真实data/teacher/全部生成评分、policy与学生重训全费/lineage保。唯一v1Mon26 14:21:31UTC/NeurIPSaccepted非已证早body，DOIregistered27 04:50:30Z/title/findable/arxiv.content联BJT27。未核artifact/代码或复现；author只拟采用与EDGE/SR全前肩/RoboGene全后肩/PrimitiveTransition交接，root授14777marker后单段和本人注，actualPOST以后到唯一REVIEW为准。

- `SF-2025-ARXIV-2511-00270` — Daily2025-11-05补Nov04BJT；[POSESTITCH-SLT exact-v1](https://arxiv.org/html/2511.00270v1)§2–4/T1/Limitations/C1–2/D1–2/D4必要，2+1+2=5，原子片段组合监督与完整sequence语法/真实人口资格差额深入。保英文proxy非真实grammar、词覆盖/真实annealing、合成holdout非自然泛化、Best列非单checkpoint、prior未完整复现及全费；不采隐私/部署保证，未核代码/图像素/复现。PRE/SAVE/fullselfread/sole实际POST仅本日canonical真实记录，本注不预签。

- `SF-2026-ARXIV-2611-03496` — Daily2026-11-04，exact-v1，2+1+2=5；消费root R124首次标准必要，未重复附件/代码或复现，仅固定group/globalPMI qg、输出层方向与cascaded syntheticreplay artifact。保group非真label/全管线无监督未证、pergroup物理数、θ0非全轨迹/误差守恒、单permutation/validation选型、单离线时费与online反退/全费。root R142 actualowner/完整稿通过并窄授，数字留canonical；作者已SAVE，actualPOST以后到本日REVIEW真实层为准，不预签。

- `SF-2026-ARXIV-2611-03080` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.03080v1)，2+2+2=6。首次必要/日期/actualowner及完整稿采用本日独立REVIEW R176具名实际读域，作者不冒称重复附件；仅采pair→closure→retained-set三层资格，AI区间非全gold、簇cap可拆真实大实体及全费。未核代码、复现或生产SLO。root已授本段+本人注窄位；作者实际SAVE后完整自读新增与直接两肩，实际POST以后到root记录为准，不预整日完成。

- `SF-2026-ARXIV-2611-02074` — Daily2026-11-04（Nov03BJT），exact-v1，2+2+2=6；消费root R285首次必要§2.2–3/4.1–3/6、B1–6隔离与export、D训练统计/G关键控制，不第二Methods。仅collector特权与actor生成/连续导出分责；保H5/H0区间跨零、严格selector反退、18 replay受限、同1500轨迹/3训练runs及128H800条件，dtype/lr精值未披。H0 compiler/SeedBank提供与既存history制备费用未闭，不授完整3.7%净省；未核artifact、代码或复现。root已PRE授唯一短段，作者实际SAVE并完整自读新增/直接两肩及本人注，实际POST待root，不预I或整日完成。

- `SF-2026-ARXIV-2611-00259` — nov04_admission_calibration，Daily2026-11-04（Nov03BJT），[exact-v1](https://arxiv.org/html/2611.00259v1#S3)，2+1+3=6。本人首次必要实读§3定义/核心定理、§4–5、A11–13均值递推与判据、A16/18–22条件四阶矩与协方差充分/必要闭合、A23界声明/A24分布桥、固定比例速率关键乘积/forcing段及D完整协议；未读全部proof/40p、检测oracle附录、图像像素、代码或复现。仅采用固定维、正定真实Gaussian、条件独立fresh与精确前代拟合下全历史累积池的有效真实权重发散判据；协方差是期望Frobenius误差而非平方MSE，固定比例速率仅均值MSE，不授LLM配比或有限轮单调。DDPM仅9轮/single seed，exact counts/不放回类平衡真实抽样偏离理论iid，α=.75后轮warm-start、α=0/.25可增训练预算与checkpoint选点反侧保留，未验证vanishing-real schedule；全池存储、fresh采集、生成/重训/选择和独立质量回归均付费。root实际owner/完整五句PRE后仅授本窄位；本人已实际SAVE批准正文、唯一marker与本注并完整自读新增/直接两肩及本人注，实际POST待root，不预I或整日完成。

- `SF-2025-ARXIV-2511-04000` — Turing，Daily2025-11-08补Nov07；[exact-v1](https://arxiv.org/html/2511.04000v1)§2–4/T1/B1–6本人实际读，sole R113完整必要/日期域复用，2+1+2=5，仅保特征/廉价teacher重标以生成随带target的监督任务变更差额深入。保原SCM标签/新任务与真实人口分责、二类.77可过.3不保≤.75反侧、noise/少类筛选/预算差与全费；不采原目标近优、复杂度最简、常数时间/powerlaw/等效或因果真值、高风险应用资格。未核像素、TabPFN/MetaTree源码/运行复现；current v2仅同AB/无具名修正，不全比较倒填2025。原完整PRE/root精确位/实际SAVE/fullselfread/同sole实际POST仅本日canonical真实后到生效，不预I/DAY。

- `SF-2025-ARXIV-2511-00318` — Sagan，Daily2025-11-05补Nov04BJT；exact-v1 §3–8/Alg1全17行/T1–4必要，2+1+2=5，仅covariate生成/条件标签模型/目标统计资格分责gap深入。保DCR非隐私或完整law、h采样与mean接口未闭、真实causal假设/structuralpositivity不由生成补齐、syntheticreference非真实oracle、GAN/真实数据反侧及全费；不采医学/科学应用、真实因果保证或无限合成净效。未核图像素/源码/数据或复现；完整PRE/真实SAVE/fullselfread/同solePOST只本日后到实际层，不预签。

- `SF-2026-ARXIV-2611-05036` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_independent_slice S44/S48唯一必要/actualowner/完整PRE，[exact-v1](https://arxiv.org/html/2611.05036v1)。作者亲读实际完整双肩接受；trace-first候选图/选择性state-cache/同初态验收；low-source/schema非真实性、reference非完整语义、真实effect不可据此rollback及fileproxy/全费保留。未核实现或复现；窄SAVE/fullselfread后actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04106` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04106v1#S4.SS5)，2+1+2=5；helper S97通用必要/S98实际gap完整PRE，仅corpus统计轴经consumer inputtransform再测，保zscore不删高阶shape/flip混scale、规模与结构分账、有限时序consumer非通用LM及全费，未引神经科学应用。作者亲读完整双肩后接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04085` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04085v1)，2+1+2=5；helper S102必要/S103实际gap完整PRE；仅独立LLM-SAE corpus stats选样与target更新资格分责，保entropy代理/解释不足/顺序schedule、100预算/更大N弱random/本地judge与benchmark反退/全费；作者亲读实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核实现/复现。

- `SF-2026-ARXIV-2611-04395` — Daily2026-11-05窗Nov04；2+1+2=5；helper S135 exactv1 §3–12/A/B/J评价纠错必要与actualgap深入、S136完整两段PRE，作者实际读Data tags完整收束/Quality filtering全引导及Ch26/28交接接受。仅全正确label仍学可见inline字段依赖、clean去字段分数盲区与paired完整生成资格；保早reward-over-correctness实验无法复现已撤回但v1未撤、当前竞争偏correcttag、base生成缺/DPO次token读出失灵/非真实RL及全费；不采有效防御或普遍内因。未核代码或复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04059` — Daily2026-11-05窗Nov04；2+1+2=5；root R91 exactv1 §3.1–3.4/4.1/4.3/Limitations必要及actualgap深入、完整两段PRE。保nonmonotonegreedy非通用近似保证、approximategradientproxy/meanresidual相消、warmup与合成budget反侧及全费。作者亲读当前完整双肩/相邻交接接受后窄SAVE/fullselfread；未核代码/实现或复现，原sole非writer actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-06776` — Daily2025-11-12补Nov11；DTA exact-v1 III–VII/T1–8/E–G必要由same sole R98首次实际备、writer消费，2+2+2=6，仅student输出style→teacher改写→reverseIFD/quality筛选的数据producer gap深入。保guide非内部bias、reward加权/mean冲突/零方差未闭、gold/teacher与去污染权限、三seedCI/局部反退、GPU dmon/批吞吐派生非真实端测及全部费用；不采电信应用、过程因果/零污染/泛域或端侧净省。未核全部其它prompt/图像素/代码数据或复现；完整PRE/真实SAVE/fullselfread/同sole实际POST仅本日后到层，不预签。

- `SF-2025-ARXIV-2511-07317` — Daily2025-11-12补Nov11；RLVE exact-v1 §2–5/7/A Alg1/B1六代表/C/D及E集合身份必要由same sole R105首次实际备、writer消费，2+2+2=6，仅per-environment难度窗口/上沿相关计数与供给-v-更新人口gap深入。保verifier guard/reward未闭、同题rollout非独立/不保证单调或无遗忘、350/50与全400外部评价分流/续训预算混杂及全环境工程费用；不采400环境全验证、无限训练/全域泛化或净速。未逐审B2全部代码/图像素或复现；全文PRE/真实SAVE/fullselfread/同sole实际POST仅后到事实，不预签。

- `SF-2025-ARXIV-2511-07372` — Daily2025-11-12补Nov11；Curriculum Tree exact-v1主文及D2 Lemma6/Th10–11/Alg1–3、D3 Prop1/Alg4–6/Th12必要由same sole R106首次实际备、writer消费，2+2+2=6，仅阶段供给/反馈访问与oracle-v-policy计费gap深入。保固定2S-ART、比率同阶额外假设、正确路径非终答概率、Th10充分非必要/主文指数冲突、Prop1固定rho不能重排与Alg6少计arm因子；中心复杂度/PAC/指数优越/零监督不采用。不机械要求理论稿GPU表，未核全辅助证明/图像素/实现或复现；完整PRE/实际SAVE/fullselfread/同solePOST仅后到层，不预签。

- `SF-2025-ARXIV-2511-08903` — Daily2025-11-14补Nov13；exact-v1§3–4/T1–6/E必要证明/F/H-I，2+2+2=6，R40首次必要消费，仅LLMregion-v-EMA box/logit匹配/分期标签接口深入。保概率variance非boxvariance、PAC维数跳步/相关非冗余/非独立最优、88.2-v87.6超±.5未TOST/2.3非3.8、A100 FP16/FP32/B8acc4/60k/五seed和全费；42FPS排OCR/LLM、300W估算非电表，未核实现/复现，不采无偏最优/隐私或普遍省标。PRE/窄位/SAVE/fullselfread/solePOST只后到真实层。

- `SF-2025-ARXIV-2511-09539` — Daily2025-11-14补Nov13；exact-v1§3–7/Alg1/T1–4，2+2+2=6，R52首次必要消费，仅doc→summary/graph→claim类别到binary监督/解释的lineage差额深入。保600train300test/4-8-16k训练与test未截、540只4kunstructured/IAA.991%未闭、GPT4o synth-judge相关/4bitQLoRAr16两epoch与Qwen插值非无损、Qwen/argument/FinD反退及全费；HW/computeprecision/batch/LR/seed未披，不采来源领域应用/解释真值或普遍优越，未核实现/复现。PRE/窄位/SAVE/fullselfread/sole实际POST仅后到层。

- `SF-2025-ARXIV-2511-07003` — Daily2025-11-12补Nov11；LMT exact-v1 §3–6/Limit/T2/A1–2/B/C/T4由same sole R169首次必要，writer消费，2+2+2=6。仅多方向target复用/反向采样-v-aux译文保source消费者gap深入；保p.05是反向实例非总数据、oracle-v-自产hint/额外调用、来源质量/总tokens混杂、不同语言交集与分项反退/16H200和全费。不采普遍根因/5%最佳、全语无退/翻译真值或净速，未核全尾表/图像素/代码/训练；PRE/授权SAVE/fullselfread/solePOST据canonical后到实际层。

- `SF-2025-ARXIV-2511-07198` — Daily2025-11-12补Nov11；Synergy Partition exact-v1§3/Eq1–15/两Theorem及Lemma/Corollary、§4Alg1/§5T1–5/A1/3/B1/6–9/T14–18/C1–2由same sole R183首次必要，writer完整消费，2+2+2=6且理论强说法深入。保x边缘相同标签相反、加减synergy漏正项/Cap实际norm不下界正上限、max-v-sum/最终模型移交、k3距离反侧和全费。官方v1 PDF1509605B/SHA93bba724b56d157843f797f920332277a74df004d12b7e3153acfcbb799372f1已本日保存与reader一致，不二次Methods/不称全29p读；未核图像素/代码/训练，不采全局最优/严格抗遗忘/净速。 PRE/授权SAVE/fullselfread/sole实际POST只canonical后到真实层。

- `SF-2025-ARXIV-2511-07380` — Daily2025-11-12补Nov11；NTKSelector exact-v1§2–7/Eq1–5/Def1–2/Th1/Alg1/T1–4/A3–5/A6.2–4由same sole R207首次必要、writer消费，2+2+2=6，仅LoRA输出导数proxy与loss-gradient/真实subset consumer差额深入。保全kernel高cos漏局部、sum-Jacobian cross项抵消/输出定义未闭、未归一投影固定scale可保排序而非JL绝对界、targetKNN粗筛/平均丢长尾，QwenFPB与大候选分项退/不同eval加载模块和全31h选样费。未核A6.1应用细节/A7–8全部prompt/图像素/代码/实训，不采精确全NTK/无梯度/全局最优或净省；完整PRE/授权SAVE/fullselfread/solePOST只canonical后到真实层。

- `SF-2025-ARXIV-2511-06635` — Daily2025-11-12补Nov11；Click-v-LLMAnn exact-v1 §3–9/Eq1–10/T1–5首次必要由writer准备、sole R250独核，2+1+2=5，仅双监督来源/条件混配与loss gate消费gap深入。保List-v-Point可见性、点击propensity前提/频率人口、两sigmoid零权反侧非代码结论、容量/negative/预算共变、FAMOL切片反退及全标注/摘要/训练费；不采全频率最优/真实隐私审计或净速。未核图像素/源码/私有日志/训练；PRE/授权SAVE/fullselfread/sole实际POST以后到canonical真实层为准。

- `SF-2025-ARXIV-2511-06722` — Daily2025-11-12补Nov11；DifficultySampling exact-v1 Method/PISM/CMAB/Eq1–4/Experiments/T1–4/A–D由sole R258首次必要、writer消费，2+2+2=6，仅损伤通过率-v-attention mass测量→训练人口gap深入。保K10下Pc<.1为0/10、未解先排与.4/.7口径、uniform image/text token4倍可得rho4非因果、零分母/聚合未闭；认可同量random、分阶段objective/更新不matched和全部probe/训练费，保分项反退，不采内在难度/真实推理/去SFT普遍优或净速。未核图像素/题集细目/源码/实训，不开展Science应用；完整PRE/授权SAVE/fullselfread/sole actualPOST仅后到真实层。

- `SF-2025-ARXIV-2511-06793` — Daily2025-11-12补Nov11；MIP-Editor exact-v1§2–4/Eq1–16/Alg1–2/T1–2/A1.2复杂度/A2.1/A2.3 TA1由sole R273首次必要、writer消费，2+2+2=6，仅模态pathproposal-v-实际可改support/随机重定向consumer gap深入。保印IG/Fisher/greedy非完整性/最优、zeroing充分性-v-最终训练与mask导出未闭、虚构/合成人口、forget-retain各轴反退/CLEAR collapse和全部候选×m/teacher/LoRA费；不采知识独占/DP/永久擦除/全保净省。未全A2.4–7/图像素/源码/攻击或实训；完整PRE/授权SAVE/fullselfread/same sole实际POST仅canonical后到。

- `SF-2025-ARXIV-2511-10233` — Daily2025-11-15补Nov14；same sole R108首次exact-v1 generator/选育/两阶段/T1–7/22heldout与配置必要由writer消费，2+1+2=5，仅搜索producer对象/短训效用-v-真实分布与两consumer差额深入。保48/70及SetX目标可见/主表混人口、holdout局部反退/phase混杂、top5非独立seedCI/125candidate全费；v1 A5000容量冲突/currentv2已改A6000只窄核不回填，不采全域/零target/净省。未核像素/源码或执行生成代码/复现；PRE/窄SAVE/fullselfread/same sole实际POST仅本日后到事实，不预签。

- `SF-2025-ARXIV-2511-10192` — Daily2025-11-15补Nov14；same sole R145首次exact-v1六增广/执行筛选/真实T1–4/两训练及检索、Fig5/6像素与currentv4直接差异由writer全文消费，2+1+2=5，仅SQL-first数据→SFT与masked NL–SQL表示训练双载荷gap深入。保medoid非语义/CoT读gold/单DB同结果、重复与复杂度反侧/多投票预算、示例本身逻辑错误及全部生成执行训练费；不采全语义、普遍同规模优/无API或生产安全，后版validator不回填v1。其余图像素/源码/DB运行与训练未核；完整PRE/窄SAVE/fullselfread/same sole实际POST只以后到本日事实，不预签。

- `SF-2025-ARXIV-2511-10229` — Daily2025-11-15补Nov14；same sole R149首次exact-v1 silhouette/完整主表/ρ与低分支/课程算法和成本必要由writer全文消费，2+1+2=5，仅目标模型语言组可分性预筛→既有后筛consumer gap深入。保goldresponse/语言人口权限、退化距离/低s可有用、任务/课程反退、3采样非全训练CI及全部前向/距离/选择/训练费；不采质量/因果语言边界、全部翻译改善/完全均衡batch或净省。未核图像素/全逐语附表/源码/实训；完整PRE/窄SAVE/fullselfread/same sole实际POST只以后到本日事实，不预签。

- `SF-2026-ARXIV-2607-01104` — Daily2026-07-03补Jul02；2+2+2=6，exact-v1§3/4/5/A5-6与仅B声称closed-form，same sole R72必要。只state-conditioned双残差proxy-v-finalmixture差额深入；保ignorability/overlap、ε/负θ无界反证、A仅heuristic、single seed/任务反退与全proxy/选择费，不授严格causal/全局最优。未核代码/全附件/复现；PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2607-01089` — Jul03补Jul02，2+1+2=5；exact-v1 IIIA–C statement/IVB/V，soleR86源核有效。仅known-invariance quotient代表/质量权重差额；保七角不闭/裁切非group、uniform-v-theory权重/CE条件与基线反侧/全费；不审全proof/代码复现。PRE/SAVE/POST依后到事实。

- `SF-2025-ARXIV-2511-12742` — Popper，Daily2025-11-19补Nov18BJT；LSF exact-v1 S2–5/A3/A5必要、具名A2/PDF6/11理论与PDF7/12 Fig5/6反侧，事前2+2+2=6，Mill R452/453准入/联合日/完整标准及强触发通过。仅固定real表示/probe→累计池top-N→下一代数据消费者真gap深入；保batch OLE非逐图真实性、实际linearprobe非Bayes、原Thm2上界反例、recall取舍/3run SE及全部费用，不采普适理论/无标签/零费或无限稳定。未全A1/代码/训练复现；完整PRE/真实SAVE/fullselfread/same sole actualPOST只本日canonical后到，不预签。

- `SF-2025-ARXIV-2511-13640` — Popper，Daily2025-11-19补Nov18BJT；exact-v1 S2–5/E1–8/A1两直接证明/A2 Alg1/A4.1/A4.3/T1–2，2+2+2=6，理论与valuation消费者差额深入。保Zipf硬截断/不可约error与mix端点、signed-bound/统一界缺项、回归target/排序尺度与T1负相关、全费；T2 c3=.06/c4=.29已真实窄纠，有限稳定排序正证保留。不采两breakpoint或因果价值/支付保证；未核全图/实现/重训，PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实。

- `SF-2025-ARXIV-2511-13719` — Popper，Daily2025-11-19补Nov18BJT；SenseNova-SI original-v1 v1.0，R600 sole首次必要S2–6/T1–4由writer完整消费，事前2+2+2=6/支持人口与评价纠错深入。仅空间能力缺口→派生监督→跨类/无视觉/选项与预算分验；保8.5M近似命名、MindCube明确不交/其它重叠未闭、跨branch成绩/通用与128帧反退及CoT教师权限/全费。不借current-v4 v1.1，不授真实3D/污染全排；未核全图/代码/训练，完整PRE/SAVE/selfread/sole实际POST只本日canonical后到。

- `SF-2025-ARXIV-2511-19647` — Daily2025-11-27补Nov26，exact-v1 §3–6必要、2+2+2=6；只部署采集producer-v-累积manifest/原FM0训练时钟gap深入，保catalog非现场gold、71image小test/起点口径、plateau/人工/估计人时与全费。不授VLA自学、全自动真值或净TCO；未核代码/实机复现，PRE/实际POST仅本日后到记录。
- `SF-2025-ARXIV-2511-18831` — Daily2025-11-26补Nov25；消费R187 exact-v1§3–6/Eq1–8/T1–5/§9两理论/§10Alg1/§11实现必要，2+1+2=5，仅pervideo latent/softGumbel联合制备→hardtopK新consumer gap深入。保φ-vZθ实际联合、N条video非M样本/Gumbel near-tie与soft-hard界、TAESD兼容/各架构反退、计时分母/全费；不采universaltestgap/同语义无损或5800倍生命周期净速，未核§12全敏感性/图点/代码/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-18817` — Daily2025-11-26补Nov25；消费R186 exact-v1§3–5/Alg1/T1–5/§6.2/6.5–6.8/6.11/§7修订必要，2+1+2=5，仅候选属性/关系图→排distractor/anchor监督compiler gap深入。保唯一性只相对原图候选、7DoFbox距离proxy/50cm10度、人工12%修/GTbox分类权限、额外mix/分项反退和全费；不采真实表面/完整humanfree/无泄漏或全量消歧保证，未核全6.1/6.3–4/全template/角度Alg3/像素/代码/复现。PRE/SAVE/POST依实际后到。

- `SF-2026-ARXIV-2607-08646` — 2026-07-11 omission supplement / 2607.08646v1：R64标准必要；预训练语料程序化编辑非coding agent，line alignment/window坐标/冲突与内容真值分责，保20B/1B局部支持及teacher全费。

- `SF-2025-ARXIV-2512-00086` — Daily2025-12-03补Dec02；exact-v1IV–VII/TII–IV，2+1+2=5/sole R22；仅临时sensor→配对监督→部署移除的来源/时钟gap深入。保GAP9BF16/32MBPSRAM-v1.5MBonchip、3035ToF/8×8/FOV与noisytest、DEC0条件、自动shift仍future/epoch与120epoch成本不齐及全费；不采通用自动适应或控制保证，未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00042` — Daily2025-12-03补Dec02；exact-v1§2.1–2.8/3/T1–2，2+1+2=5/sole R22，teacher/课程/曝光归因具体gap深入。保CoreReason五H200三epoch、MetaReason换teacher与训练轮/长输出共同改变、QMSA反侧/holdout与全费；未核实现复现，不授所有trace有害或SFT=RL，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-01187` — Daily2025-12-03补Dec02；exact-v1正文及A/B/Table1–5，2+2+2=6/sole R111；五责任/旧支持混采gap深入。writer已修正p8–9漏附录：五round/50k、A100 Sorting .25目标16.5/12.1/5.6h与Addition→Subtraction .1/5.2%均实际核，非失踪。保代理precision非recall/NLP反侧/AUC非长度与全费；未核实现复现，不授中心无heuristic/不遗忘保证，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00884` — Daily2025-12-03补Dec02；exact-v1 §2/4–6/A/B/C5–6/D1，2+2+2=6/sole R118；仅student-state选择-vteacher生产/LoRA重置身份gap深入。保四任务各配不同7/8B、seed不必union、3run/A100或H100、Game24 QA及RM选样反退与全部费用；未核实现复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-03307` — Daily2025-12-05补Dec04；exact-v1 §3–4/T1/A设置必要，2+1+2=5，sole R46。仅competitor-relative gap定义合成prior难度差额深入；保entropygap下界非oracle、100×20搜索/七baseline/140CPU任务、A100+256cores、pairwise p=.0023/.0103与总样本口径未闭、混原prior/全费。不采普遍最优数据/大LLM净省费，未核实现复现；实际PRE/SAVE/POST以后到本日记录。

- SF-2025-ARXIV-2511-22344 — Daily2025-12-02补Dec1；2+1+2=5，R69必要标准与Thm3随机分母反侧/R191实际gap；§143仅多strategy反复union缩池→后coverage影响域深入。保幸存非真实value/长尾不可回补/相关偏差、无单调收敛保证/局部退与MJR全费，不采全部理论已验；未核像素代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-01248` — Daily2025-12-03补Dec02；exact-v1 §3–5/A–C，2+2+2=6/sole R174；仅原图QA参考-v识别table/reader反馈-v完整结构监督差额深入。保16-v28.3QA人口未闭、700k有标/三stage8A100、非法筛组/0std未披、CCOCR/S-TEDS反侧与全费；未核原图/源码复现，不授全human-free，实际POST以后到记录。
- `SF-2025-ARXIV-2512-05482` — Daily2025-12-09补Dec08；2+1+2=5，writer exact-v1 §3–5/T1及仅quota歧义A1/T2必要标准；仅视觉异常→概念→scene标注支持差额深入。保YOLO/词表限制、总quota未闭/不补recipe、Bus/Ped反退与全费，不授全稀有真值/标注人时倍率；未全代码/history复现，sole PRE/SAVE/POST依实际。
- `SF-2025-ARXIV-2512-06376` — Daily2025-12-10补Dec09；原2+2+2=6，writer§70 exact-v1 §3/4/5/T4–8/C统计、D直层标题必要标准，3.2截断已补齐；仅派生评价/固定frame量与真实下游consumer差额深入。保三generator不同配置、selfscore选择、Sora/Veo反退、T8均值不合和标度/全部费用，不采原件全部prompt/校准概率、临床或真实道路安全；未核D.1/D.2全实现/E/全部视频或复现，PRE/SAVE/selfread/same sole actualPOST据实际。

- `SF-2026-ARXIV-2607-15267` — Daily2026-07-18补Jul17BJT，exact-v1 §2–5/7必要安全域，原2+2+2=6；V2只publisher-v第三方片段主体/可写权限与capture/extraction/curation身份交接，不复制既有训练暴露/效果段。条件链非独立只是原估计口径；保静态comment检测/单Dolma pipeline/无live injection、controlled小模型mix非实际frontier受害证据。未执行注入/攻击/训练；PRE/SAVE/actualPOST按本日实际事实。

- `SF-2025-ARXIV-2512-08463` — Daily2025-12-11补Dec10，2+1+2=5，exact-v1学习/replay必要与soleR35/R57复用；仅学习信息-v固定动作执行支持gap深入，不写fluid领域知识。保fixed动作非重训无输入policy、分布/训练费，不采全RL信息法则或安全；未核实现/复现。PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-11325` — Daily2025-12-16补Dec15；writer exact-v1§3.1/3.2/4.1/4.2.3–4/T1–2必要，原ROOT_ADMISSION§76的4.3–4.4/T3–4安全反侧复用，2+2+2=6，仅视觉访问-v-文字保留与retain featureteacher gap深入。保合成target先注入、LLaVA/Qwen2VL/4090、mask非完整recipe、效用/重学恢复与AG张力/全费；不采完全数据删除/不可恢复/无损或全费净速，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-11683` — Daily2025-12-16补Dec15；writer exact-v1 III-A–C/IV-A/TI/IV-B/TII–IV/V标准必要，2+1+2=5，仅背景rank-v-depth可见/placement统计增广资格gap深入。保WIDER/七detector/5090/B32/120epoch/640²/3seed、zscore非metric/跳变非遮挡、零分母/未披权重及比例/RandomBG反侧/全费；不采全域几何/最佳混比或净省，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-07612` — Daily2025-12-10补Dec09，2+2+2=6，writer§186 exact-v1§2/3.1/4/5/T1–4与D1–5各直接必要域，标准Source独核待完成后方可授本PRE。仅quantile reference-v跨源ordinal/选择重复消费差额深入，保样本-vtoken、scratch/resume不同起点、33.4%与13.8%反侧、CMA-lr/平均混杂、六/八及取带未齐、FP16有限配置与全费；未核全部数据phase/E大榜/像素/代码或复现，不授最优mix/完整稳定/净速，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-13884` — Daily2025-12-18补Dec17BJT；[exact-v1](https://arxiv.org/html/2512.13884v1) §2.1–2.4/3.1–3.3/T1–6/Limitations，writer实际阅读与sole R7标准必要，1+2+2=5，仅span/type监督→合并/翻译label等价与loss/evaluator差额深入。保teacher/judge非gold、Thai联合反退、架构/数据规模混杂、T6非唯一训练因果与全费；不采临床/科学应用或全部语言质量、净省。未核全附录样例/代码/训练复现；same sole R14完整PRE后实际SAVE，fullselfread与same sole实际POST按本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2512-07246` — Daily2025-12-10补Dec09，2+2+2=6，soleR194 exact-v1§3–6.4/Alg1–3/T2–8标准充分复用，仅rule/GNN混合树骨架→路径branch伪标签→整表/forestEM consumer gap深入。保GP dummyvariance采样非errorprob、4–8层prompt约束非图验证、GraphSAGE64/2000epoch/EM100、七表1k–200k与不同baseline支持、10→20树Movies .735→.289/部分组件退及全费；正文短ELBO proof原实际可见保读史，但不授真实accuracy单调/独立confidence，未执行Python/核全像素/源码或复现，ND止；PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-12216` — Daily2025-12-17补Dec16，2+2+2=6；R43 exact-v1§3–7/T1–4/B1标准，仅canonical project/checklist/tests→多任务变换与不同轨迹资格gap深入。保28project/280general+424specific、Commit0无test门/SFT非实测RL、Sonnet4/QwenCoder7/32B三ep/OpenHands.48/vLLM与原测试hardcode/mixture混杂/指标反退及全费，不采全704通过/全技能优或净训练省费；未核artifact/复现，PRE/SAVE/selfread/solePOST依实际。

- `SF-2025-ARXIV-2512-14427` — Daily2025-12-18补Dec17；2+2+2=6，same sole R53标准/反证必要，writer另读§3.1/3.2引导，仅doc组重pack-v-batch/跨doc学习条件gap深入。保HotpotEasy/2Wiki10%/组含相关+干扰、2–8B/非全compute-match/val选点、4–6局部sweetspot/大pack反退与全费，不采内部多跳已证/任意混排或跨租户合法。未核代码/复现；完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-16237` — Daily2025-12-20补Dec19；exact-v1 §3.1–3.5/4.1–4.3/T1–2、A4/T4，2+1+2=5；R12/R21实际层复用，仅语言题→metadata程序→语言答案的制备权责gap深入。保三程序共错/navigation及compound依赖、300k同量不等制备同费、切片反退与8A10080G/LoRA有限配置，不采动作安全/全标签truth，未核全prompt/代码或复现。same sole R24完整PRE明确唯一TRAIN-DATA owner，writer按原稿/已授Ch27精确位窄SAVE，完整磁盘selfread/actualPOST据后到事实。

- `SF-2025-ARXIV-2512-12824` — Daily2025-12-17补Dec16，2+1+2=5；§37/R48/R289必要标准与§180 exact-v1§3.1–3.2.3/E1–2/4.3–4.5/T2–4实际域复用，仅support变换×冻结/可适配feature、目标/sampler与预算共同验收gap深入。保Low1shot益/High5shot退、LoRA/SupCon采样与epoch/容量混杂/Hybrid5shot退、test-tune与seed未齐、非方LoRA形状/SupCon recipe不补及全费；不采strict必要/tSNE梯度证明泛化/全部shot更优，未核全图/代码/运行复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16244` — Daily2025-12-20补Dec19；exact-v1 §3/实验设置/T1–2及OOD/prompt/denoise/mixup必要，2+1+2=5，R17实际层复用，仅粗Unknown-v提名归并细标签的生产gap深入。保transductive testpool、六图/e5/GPT4o/.7/5runs、ID/OOD与去噪反退和全费；不采额外空间维度定理/全域truth，未核代码/复现。same sole R31完整PRE后writer窄SAVE；完整磁盘selfread/actualPOST据本日后到事实。
- SF-2025-ARXIV-2512-13279（Experimental）：[exact-v1](https://arxiv.org/html/2512.13279v1) §2.1–2.4/E1–11/3.1–3.4/T1/4.1–4.6/T2–6/6与必要B/C，R344标准层复用，仅head路由干预→双CE差→按类选样/完整trace分步权重gap深入。保copy-recall非reasoning因果、uniform非置零/E4与校准支持未齐、7B→32B非head身份迁移、59kGemini先选后R1/人工s1K额外支持、Gemini54.78<manual56.48与部分任务反退、8A800/bf16及6.9h选择非总费；不采全机制剥离/普遍rigor或净速，未核全case/图像素/代码或复现。

- `SF-2025-ARXIV-2507-23751` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3/4必要/5主表/6与soleR39，2+1+2=5；仅plan生成-v双一致/RIP selector权限gap深入。保16推理样本非trainseed、过滤人口/64response/不同judge异尺与全费，不采合成真值/全预算公平，未核全附录/实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2026-ARXIV-2611-19286`，Daily2026-11-18窗Nov17；exact-v1§3–5必要，2+1+2=5，仅intermethod alignment的consumer粒度差额深入。保per-query2000pairs随机80/20且可复用doc/非newquery、35LoRA/1000docs与表征选择、Hessian近似非真实retrain、60neighborhood有限/相关非因果和全部费；similar downstream explanation仍futurework，不授替代效用，未核代码/数据删除或复现。主锚S3.SS1已实际核HTML存在；PRE/SAVE/POST依本日实际记录。
- SF-2025-ARXIV-2512-12633（Experimental）：[exact-v1](https://arxiv.org/html/2512.12633v1) §3.1–3.4/E1–6、§4.1–4.3/T1–4、§5，R155必要标准复用；仅干预对/投影定位标签及真实可见性差额。保Hungarian match-count未见有效IoU门、位置和数目分开、parse奖励非硬门、课程与训练预算混杂、4B MMVP 80→79、披露缺口和全费；不采完美标签、完整reward实现或普遍迁移，未核图像素、代码或复现。
- SF-2025-ARXIV-2512-12572（Experimental theory）：[exact-v1](https://arxiv.org/html/2512.12572v1) §1/4、Thm1.5与B、R445。只局部定向Hessian残差和拟NS输出椭球、全Hessian与retainHessian分责；保Gaussian logistic/k,d≪√n、均匀/最坏差与只对参数、不采更强下界或真实遗忘、代码/复现。
- `SF-2025-ARXIV-2512-16905` — Daily2025-12-20补Dec19；2+2+2=6，R102 exact-v1 §3–5/表1。只验证梯度代理学习 rater、rank 分布和真实训练三段；保2/8 A800、15M/30M FID16.20/17.48而 CLIP/GenEval 退、同 epoch 非同更新时间，保 warmup/meta/再评分/回归；不采原作者全部净省或固有审美分。
- SF-2025-ARXIV-2512-13083（Experimental）：[exact-v1](https://arxiv.org/html/2512.13083v1)，§2 E1–5、§3、§4 T2–5/T13–16、§5–6；2+1+2=5，§322/R463。保重复反向向量反例、距离/覆盖非完整分布，CIFAR100 50/类合成1342.6→1579.9s及INFER/DELT反侧，未核实现。
- SF-2025-ARXIV-2512-13175（Experimental）：[exact-v1](https://arxiv.org/html/2512.13175v1)，§3 E1–13、§4 T1–5、§5；2+1+2=5，§322/R463。保外部图库及教师BN、空差距保护、3090/150epoch，NYUv2 .483→.455→.492和CamVid近持平；非分布同一、隐私及端到端预算。
- SF-2025-ARXIV-2512-13317（Experimental）：[exact-v1](https://arxiv.org/html/2512.13317v1)，§3.2/§5.1–5.6 T1–4、§6；2+1+2=5，R461。仅防御性检索验收，两个有限人脸集、R@1残留约51–57%、retain权重零，非操作性编辑或隐私认证；未核规模部署。
- `SF-2025-ARXIV-2512-16740` — Daily2025-12-20补Dec19；2+2+2=6，R128 v1 §3.3–5/4.1/4.3–4 T1–4；只三读口、反馈与独立真实任务资格；Eq12未闭，保FID反退、反馈多非单调及全费，不采领域用途。
