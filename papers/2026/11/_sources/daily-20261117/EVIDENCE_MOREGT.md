# 2611.18315v1 — cross-schema relational pretraining

Experts Across Schemas: Agent-Guided Mixture-of-Relational-Experts for Cross-Database Generalization；exact https://arxiv.org/html/2611.18315v1 / RAW_html_18315.gz，Mon16资格既有。2+2+2=6：schema-specific参数难迁新库、contentrouter易依值/分布→row-cell共享编码/metadata-age router与sameLODO对照→routing输入身份与内容处理/目标适配分开。一般relationfoundation模型/token表示/预训机制采用，不扩具体业务或医学科学应用。实际§3–5/A完整文字及Bcost必要；3.2截断已完整重取，Bcost只首段完整非全runtime图，未代码/像素/复现。A表连带domainformula不采用临床解释或操作。

RowPKFK图/role不同FK保身份；cell含值+frozenname，cellattention无结构mask，rowattention只self/FKedges，pool按ownrow的columnname key但query含rowembedding所以attentionweights仍可依内容。**不能说pool选择完全value-independent**；value-free指router读取signature不是全backbone不读值。timedrows≤t*、untimed不滤，log1+age比值有物理单位近似，unknownage另offset；不完整pointintime数据库审计/真因果。

Routercellname/type/age，rowtable/firstreachedrole/hop/age，专家消费混好context的hidden；route不直接读cellvalue但metadata和age可相关label、routerweights后训受labelgradient，故不授“cannotencode label”/labelindependence/privacy。rowfirstrole BFS tie规则/方向folding是接口限制，col同schema不同age可走不同route。Top2routed+shared cell2/row1，orthogonalrouterrow不等专家行为正交；cell无balance/row有balance，继承Switch非全新算法。

Pretrainseedtargetcell+同row其他maskable.5mask，contextcells不mask；numericalHuber/categoryfrozenembedding预测，额外mask减sibling捷径但非保证只关系推理。134M7LODOtrunks各其他6DB/pretrain18h4H100/BF16，validationtime之前末10%内部选checkpoint；targetfine-tune全部params，pastlabelscontext，不是zeroshot。名字QwenEmbedding4B/文本MiniLM离线继承外部先验，LODO未见target限新trunk阶段不授encoder从未见schema/无记忆。

AgentClaudeOpus5只readprofiletool/schema/值统计、藏keys/time/tasktable/label/modelscore；rowlocalgrammar禁aggregate/shift/crosstable/otherproposal，parser/evaluator/finite/range/missing/correlationchecks，feedback无模型score。labelblind仅此loop不等全system无label，datafullname/taskdescription/semanticdomain知识仍可含目标相关信息，未独核manifest/工具allowlist实现。profile/statistics时窗未明确完整权限，不能自动无未来泄漏；timedrow同timestamp约束不解决所有untimed更新/统计fit时点。

Derivedvalue不新增Shannon信息但改有限learner可用性、额外token占1024cap可能挤证据；invalid/missing→0混真实0。210/230accepted/8–14task/200turn+3feedback/$28.59API只是这批agentfee，表述合法/范围自报不是真值，需semantics另验。

Main21tasks7DB/3finetuneseedmean±SD，officialtemporal splits/valearlystop；tablebaselinesmostlyleaderboard/不同pretraincorpus/tasktraining-vincontext，不fullmatched。Classificationmean79.63vs79.60 withinseedvariation，不能0.03定优；withoutagent78.45/reg27.91 vsagent79.63/26.98仍各task反退，finiteactual贡献在同trunk和samepretrainrecipe ablations非排行榜。T3f1 allvariants从头相同LODO/同agentcolumns，hiddenrouting comparableparams劣full三task，但driver-top3 92.00±.26vs92.06±.76微差不明确独立显著；noFKrole这项92.33更好，不能allcomponentsalltasks必要。

Nameagreementpretrain44→84随cos、chance58.5，init/frozentype近100chance；rel-event匿名c1..100例外。是同路由/名字相关读数，不等专家任务因果语义或通用跨schema保证。Featuretools对照agent8/9好但driverposition32.56优37.70，RT+agent显退/不同trunk，不能agentfeatures通用或只tokenrepresent设计唯一原因。

A pretrainbatchmain64与A64perGPU不同明确不补唯一globalbatch；18h预算固定而208–237ksteps各fold不同，all sevenpretrain/selection/frozenembeddings+profiling/derived列/全部finetune都费。B理论dominantS²阶非runtime等价/免费moe，rowattention另一R²即使maskFK也未证明实际sparsekernel。推理timing图未核，不授当前runtime倍率/LLMserving结论。Books具体owner待比较，不预I/NC/Only。

## Ch21具体差额/窄PRE

实际读513–540完整路由条件/任务监督/ClusIR/权重耦合/linear nullspace/无参数及subspace接口，759–767 phase时钟对照。现书有contentrouter/外部任务label/学得phase，但未承载schema-name/type/age metadata-only路由与content-expert双输入的跨schema共参数消费接口。拟“Linear projection加Top-k…”总述后/MoSE任务监督前单段+本人note；不把agentderivedcolumns机制另复制到Agent或科学应用。

> 路由输入还可以与被处理的内容显式分开，而不从当前token hidden中推断全部匹配：用冻结编码器给出的列/表名称、类型和记录年龄构造signature，让router只消费这份metadata，expert仍处理已经混入上下文的cell或row表示。[一条受限关系模型分支](https://arxiv.org/html/2611.18315v1#S3)因此可在新schema上重建输入buffer而沿用同一组参数，用相近名称提出共享expert选择；这不是专家已拥有真实语义部门，也不表示整个模型不读值。名称、年龄和任务标签可相关，router参数又受训练目标更新，所以不直接读取当前值不等于label独立、隐私或无捷径；取样时点与metadata构造仍须有合法的时间支持。相同预训协议下的hidden-router对照只给有限跨库证据，部分关系bias去除还更好，匿名列名也削弱迁移。编码器/名称版本、schema与年龄、router/expert、取样和目标适配应共同绑定，全部编码、预训、调参及真实任务/负载回归计费。名称失真、时间或质量支持未过时，保contentrouter、较窄固定schema与原dense/shared路径，不由相同路由、较少目标库预训或总均分批准通用迁移和净提速。<!-- source-family:SF-2026-ARXIV-2611-18315 -->

本人note拟：`SF-2026-ARXIV-2611-18315` — Daily2026-11-17；exact-v1§3–5/A与B首段cost必要，2+2+2=6，只一般跨schema relationfoundation metadata-age路由/内容处理双输入差额深入，不纳具体科学/临床应用。保poolquery含value、label相关/训练梯度、LODO与外部encoder/targetFT、profile统计时窗未闭、T3微差/noFK反侧与batch口径/全费；不采全B timing或实现复现。PRE/SAVE/fullselfread/同solePOST仅后到真实层，不预I。
