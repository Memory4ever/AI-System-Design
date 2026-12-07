# 2611.18163v1 — explanation existence depends on selection order

On the Limits of Sufficient Explanations；exact https://arxiv.org/html/2611.18163v1 / RAW_html_18163.gz，Mon16资格既有。2+1+3=6：保留片段后label不变常当充分解释→任务classifier与selectionorder共同决定全域充分性存在、deletecriterion严格弱→解释指标须先定量词/允许扩展，不用局部删减成功签全context sufficiency。仅通用structured/text分类，不纳科学应用/分子蛋白具体结果。实际§3–4.6、§5定义及SST2有限结果、A2/A9完整短证明；§5提取连带科学dataset统计未采用，不展开实例/操作；未其余全proof/AppendB–E/代码复现。

DomainS含instances/subinstances，inclusionpartialorder；selectiondomain与selectrelation由formalism固定，不随label/单instance改，Ass3.1uniformselection/3.2reflexive给transitivepartialorder。e function选subinstance，不是自然语言自由解释或逐模型因果faithfulness。Consistency同解释→同label；sufficiency解释可从任何另一instance选→同label，非只当前删除/同分布平均。

co-bound是完整instance x可从异label更大x′选，任何e(x)经transitivity也能选入x′所以无充分解释；反向无co-bound则wholeinstance trivial sufficient，存在不保证短/有信息/可计算解释。A2已核必要反证与反向逻辑，适用wholeinstance可选formalism。Antichain/constant-size条件只保证trivial存在非任意proper解释；nodeinduced-vanyedge改变order也改结论。string“great”可入“notgreat”是languageclassification有限例，不推任意LLM答案不可解释。

Monotoneclass按downwardclosure定义；其他类都downwardclosed是classwise存在充分条件，非所有class都不可能。Theorem4.4需positivecoverage，me≤1−ct(1−mt)；A9利用Xx包含于Xe(x)与c_e≤1，局部最坏upperbound非整dataset平均分下界。实测M=minx U(x)不表示所有instances ≤M。若真实分布未知，经验labels/order图不能证明所有population完整覆盖，但实际见证可否定包括该pair的任务。

Deletion只检查e(x)≤z≤x，与任意superinstance/外部context不同；wholeinstance总delete-sufficient，一些downwardmonotone类连empty也过，是指标区分能力限制不是所有解释无价值。Consistency可用class编码标点投机，同explanation class一致不保sufficiency/语义/机制。实际任务类别/关系与可选substructure是条件，不授generativeCoT/神经circuit普遍不faithful。

§5datasetrelation图按groundtruthlabel并非训练model/explainer：SST2含parse-treephrase使substringrelation多，66973中14105/21%co-bound，reportedminimumaccuracyrelabel44%是让relationconnectedcomponent统一label的代价，不是任何模型当前accuracy必须掉44%。interclassrelation24%分母relatedpairs非allpairs/co-bound比例；minprob86%只至少一个instanceupperbound，非平均最高86。未独立跑2hCPU算法或核全部pair。当前科学dataset表不采用，不扩AIforScience。

Books具体owner/处分待比较；理论关系与有限language实例足标准6，不为生物统计/完整附件加深。

## Ch66具体差额/窄PRE

实际读547–568完整judge校准交接、校准器容量、波斯语Comp/Suff完整段与tabular-SHAP两段后交接。原文承载校准映射改变Suff数值和语义/因果权限，不承载delete-sufficient与所有可包含解释context充分性的量词差别及task+selectionorder联合可实现性。拟波斯语2511.19719完整段后/tabular字段自解释前一段，不搬所有理论/科学表。

> 解释的“充分”还必须先指定检查哪些输入，而不只选择一个分数：删去未选部分后保留原分类，只检查当前输入的删减区间；要求所有还能包含这份解释的输入都保持同类，则是更强的跨context命题。[一项结构化分类分析](https://arxiv.org/html/2611.18163v1#S4)给出简单的存在性见证：若完整输入本身可作为另一异类输入的可选子结构，任何更小解释也会落入那个异类输入，连完整原输入都不能满足后一要求。反之，没有这种见证时，完整输入可成为平凡充分解释，却不保证存在短而有信息的解释；结论同时依赖分类任务和允许的选择关系，不能由一种删词或子图规则外推所有解释方式。应一起保存classifier、选择关系/可比较输入域与量词，分别报局部删留、跨context反例和分布条件；这些结果不证明生成式理由或内部电路忠实。关系搜索、全部评测调用及独立语义核验均计费；证据域不闭时保留原归因读数和Unknown，不把一次删留通过、解释一致或自然语言合理性签成全域充分与发布依据。<!-- source-family:SF-2026-ARXIV-2611-18163 -->

本人note拟：`SF-2026-ARXIV-2611-18163` — Daily2026-11-17；exact-v1§3–4.6/A2/A9及§5定义/SST2有限，2+1+3=6。仅task+selectionorder的解释存在性/删除-v跨context量词接口差额深入；保wholeinstance平凡存在非短解释、co-bound条件与M最坏局部不冒平均、groundtruth图非实际模型/生成理由因果。未采用分子蛋白应用表/实例与操作，无代码复现；PRE/SAVE/selfread/同soleactualPOST只后到真实层，不预I。
