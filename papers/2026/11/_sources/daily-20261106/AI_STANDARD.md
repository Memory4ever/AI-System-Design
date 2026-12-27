# Nov06 AI 必要证据：互斥滚动批次

Reader：nov06_org_china，非日报作者，承担下列互斥批次的首次必要阅读及独立证据判断。Author只复用这里限定的结论，不另造一次全附件审阅；后续由本reader一次核报告实际采用范围。Root不需第三遍Methods。

第一批唯一ID：06868 / 06858 / 06841 / 06827 / 06803 / 06662 / 06627 / 06543 / 06500 / 06445。
第二批唯一ID：06732 / 06434 / 06395 / 06389 / 06259 / 06254 / 06131 / 06095 / 06075 / 06049。
第三批唯一ID：05926 / 05906 / 05903 / 05894 / 05866 / 05798 / 05753 / 05739 / 05709 / 05636。
第四批唯一ID：05632 / 05620 / 05611 / 05450 / 05394 / 05392 / 05390 / 06486 / 06418 / 06343。
第五批唯一ID：06147 / 05791 / 05650 / 05590 / 06585 / 06294 / 06168 / 05806 / 06553 / 06270。
第六批唯一ID：06681 / 06661 / 05971 / 06727 / 06918 / 06901 / 06844 / 06838 / 06817 / 06796。
第七批唯一ID：06083 / 06070 / 06047 / 05917 / 05755 / 05648 / 05451 / 06453 / 05847 / 06905，均原5–6标准，作者明确这是本reader最后普通Source队列。
前40项按原5–6分标准（05866具名例外）；第五批前8项按作者分配的7分或具名纠错/隐私受影响内容深入，后2标准。不为报告/Books升分或遍历全附件。题摘、来源发现与日期层复用本日既成结果；本文不据submission日期重新定日。

第六批06681（适配后隐私/feature反例）、05971（真实披露约束）与06727（原7分）只在具名影响域深入，其余7项标准。

**70项必要证据已完成，结论限于下述命题**。58标准、12具名受影响深入，没有为Books加深。精确版本均为 `2611.<ID>v1`，原件为同目录 `ai-standard-2611.<ID>v1.html`；06627与05917精确HTML不可用，使用保存的精确v1 PDF。未运行任何论文代码/模型/测试，不授生产、安全或全workload性能保证。ND = 本次相关方法/评价段未披露，不补造配置，也不为未采用的更强主张新增外部材料请求。

## 06868 — Turn-Level Best-of-N

[精确v1](https://arxiv.org/html/2611.06868v1)，原件 [HTML](https://arxiv.org/html/2611.06868v1)。已读§2–3及§4关键行为/结束状态反侧、§5。

- 机制：每turn同历史i.i.d生成N候选，现成selector一次listwise选一个才执行；未执行的候选不进入环境。§2.3只是有条件的policy-improvement关系：选中动作在新policy访问分布上的平均base-policy advantage非负时才保证不降，**不是LLM selector天然满足该条件**。
- 评价：Terminal-Bench2.1的89任务、mini-SWE-agent、4trials；generator Qwen3.6-35B-A3B / K2-Horizon-375B-A23B，selector KimiK3(max) / DeepSeekV4.1Flash(high)，N=4/8、temperature1/top-p0.95。§3未在同mini-SWE harness测selector独立pass@1，强selector基线能力援引另一个harness，且未测弱selector，不能据此证明任意模型组合有效。GPU/precision/端到端SLO=ND；作者明确以output-token成本而非wall-clock评估。
- 收益与代价：Table2 pool两个selector后，Qwenbaseline47.5→N8 55.2，K2 baseline73.3→N4 77.9而N8 76.7，非N单调。Table1 QwenN8总generator+selector output tokens为8.2×/8.7×，K2为5.6×/6.3×；轮数减约40–50%不等成本或时延下降。time-limit错误可上升；公开范围仅更强selector的局部结果。
- 可采用：turn级动作选择可以改变错误/循环与一致性，但用额外模型计算交换；不要写“更少轮数所以省钱”或无条件理论保证。**标准完成**，无本片必要外部缺口；自适应只选部分turn是未来方向，不是本文已验证方案。

## 06858 — CompressionBench

[精确v1](https://arxiv.org/html/2611.06858v1)，原件 [HTML](https://arxiv.org/html/2611.06858v1)。已读§2–4核心、Table1与关键负例。

- 机制：输出是compressed weights及其可执行inference implementation；同时限制package与GPU persistent model storage，含scales/codebooks/padding/persistent dequantized weights，但**不含KV、recurrent state和temporary workspace**。source-sampled continuation PPL reward测source-history上的近似KL，不测candidate自回归生成行为。速度单独返回，不进入搜索reward或最终PPL score。
- 设置：6 agents×6task，每pair单次8h；同ClaudeCode/max reasoning、1H200NVL、vLLM0.32。Nemotron3.5SuperVL120B-A12B/Qwen3.5 122B-A10B的32/48GiB，denseQwen3.8-27B的8/12GiB。search/verification分别256个512tokencontext、相同source比例但disjoint documents，BF16续写1536token。最终GSM8K/HumanEval/TriviaQA各50题greedy，平均accuracy需≥预先冻结BF16的80%，阈值不向agent公开；不是逐任务80%或无损。
- 关键证据：§4.2完整模型feedback逆转79次局部排名中17次；§4.3 PPL改进同时GSM8K可88→72，pruned模型有重复/截断且execution错误可独立于representation。29/36交付通过，宽预算18/18过、紧预算6accuracyfail+1timeout。best-per-task选择后的77.33% vs79.56%是作者六artifact聚合，不是随机agent的平均成功质量。
- 性能边界：batch1、2048prompt、128output，warmup后三轮×三请求、以127个first-to-last-token间隔算TPS，**排除prefill/TTFT**；compressed均1GPU，而MoE BF16用2GPU、dense1GPU。releasedGGUF走llama.cpp，agent/GPTQ走vLLM，不能归因于量化格式本身。§4.4 denseSonnet12GiB比releasedGSQ-RCO质量好但16.7TPS vs74.6TPS，直接反驳“storage-quality收益就是加速”。
- 可采用：局部误差→完整模型likelihood→生成能力→packed execution是不同接受域，储存可行不等总显存/端到端更快。**标准完成**；不把单run搜索、事后best-per-task或任务小样本外推普遍自改能力。

## 06841 — ServerBench

[精确v1](https://arxiv.org/html/2611.06841v1)，原件 [HTML](https://arxiv.org/html/2611.06841v1)。已读§3–4、§6的精确配置及Limitations；不需全文appendix分析轨迹。

- 机制：agent交server implementation **及session concurrency**。`$/\$`为同时满足TTFT/TPOT的completed-token固定价格价值/GPU费；cacheprefix仍按完整input价、每logicalrequest计一次。response-dependent多turn与subagentbranch保session拓扑/长度/共享前缀，内容替换；response latency改变replay进度。它是**closed-loop reconstructed demand**，非生产open-looparrival或真实利润。
- 设置：Gemma4-E4B-it/1L40、Qwen3.5-9B/2L40、Qwen3.8-27B-INT4/2L40；context分别131072/1048576/1048576。每agent-deployment8h一次开发+1800sfinal（最多一次明确异常重跑），11agents、33entries；GPT走Codex、其他走ClaudeCode，非同harness控制agent能力。baseline SGLang0.5.19/vLLM0.28，各以5seed校准，final seeds与development disjoint但同corpus。Gemma TTFT2.52693s/TPOT121.7057ms；Qwen9B为4.10028s/23.4974ms；Qwen27B为10.2988s/48.3769ms。前两部署precision在相关配置表=ND，第三明确INT4；input/outputlength是固定trace分布而非一个长度，batch由submittedscheduler决定，不补造固定batch。
- 验证与反侧：fresh deployment查prompt完整性/outputlength/streaming/sessionprogress、reference-scoredcontinuations、heldoutanswer及独立code/actionreview；timedreplay关EOS，另probe自然EOS，因此**固定长度吞吐不能证明自然停止正确**。§4.5只5/33交付前记录对最终版本负载下自然停止检查；有admission范围永不执行、prefix第二次插入crash、preemption读未初始化cache等具体失败，单shortprompt测试不足。
- 因果/窗口：22/33verified、13超过最强baseline，只对应测得artifact；4.87×headline包含implementation和选load，不是同concurrencyengine加速。§4.6固定implementation/concurrency/session后300s分数比1800s平均高1.42–1.70×；一次轻branchseed可把2.99开发分数变0.48final。Limitations明确correlation/selectedtrajectories不证明普遍设计成功率；固定token价不含开发/其他运营成本。
- 可采用：serving自动优化必须协同容量与准入负载，验证覆盖优化引入的路径，replay窗口与branchseed是评价条件。**标准完成**；报告如无需headline倍数可只取这些局部证据，不变成通用性能建议。

## 06827 — Rules, Traces and Routing Statistics

[精确v1](https://arxiv.org/html/2611.06827v1)，原件 [HTML](https://arxiv.org/html/2611.06827v1)。针对拟采用“数据收益须与budget/serving拆开”及“剪专家主要释放KV”读取§5.2–5.3/5.6–5.7、§6.1–6.5及§7–8相关结果/反侧。未遍历规则定义、全部synthetic generators或失败附件。

- 预算/数据：hidden120task、4L4、12h。RFTv1为1036行answer-verified且过滤loop/强制结束的native traces，含公共evaluation61task的136rows（H holdout排除），不是纯训练集泛化；LoRAr32/α32、BF16frozenbase、1epoch、promptmask且token一致，合并再NVFP4。与base的matched64K单attempt差6/172、p=.49是**未检测显著差**，非训练等价或无效定理；FP8/BF16/NVFP4及harness并非每个对照都相同。
- 执行机制：§5.6 engine内thinkingcap强制闭think，answergrammar只在其后生效，去掉第二request/re-prefill；4L4同seed40task/32K A-B completedattempt/h31.6→43.7，prefill3.50M→0.79M，两arm都20/59inputcorrect，但慢arm仅完成91/118attempt。program在**同request**生成并检demonstrations作第二answerchannel，另request浪费contextre-prefill；先给每input第一次56K再第二32K，按deadline调cap。没有整体随机因子实验，44.03是最佳单draw，不能把26.81→44.03全归RFT、program或任一优化。
- MoE配置/机制：125B-A6B外另host驻留51Bngramtable；W4A16专家group128、GatedDeltaNetINT8、部分BF16，Merlin3/vLLM0.32fork，TP2×PP2+EP、FP8KV、4draft。REAP384剪25%专家后每GPUweight约17→13.3/13.7GiB，cache547542→1391054token；在first150probe windows342→521总TPS。**matched56requests时224/256/288专家cycle约258.5/260.6/263.9ms，主要增益为更多requests装入KV，不是每步算快**。
- 稳健反侧：§6.4只替saliencycore最少用专家并保program-tokenexpert；纯ARCfrequency288只58/246correct，REAP28866、s288p80。saliency域和criterion同时变化，非独立因素因果证明。c8加8codeexpert后matchedfrozen-prefixreplay program不编译62/165→9/165，**是programreplay，不是hiddentaskaccuracy**。attempt跨seed/同task不独立，作者明确sign-test描述性；最佳56.67不是平均，更多expert裁剪会损thinking/程序正确性。
- 可采用：时间预算把模型准确度问题变成tokenallocation/缓存可并发问题；task-routingfrequency不等expert贡献，生成格式也需要校准。跨domain迁移未验证；与无time-limitFoundation42.36对比差1.67无法靠单draw分辨，更不证明两system相等。**标准完成**，只保局部可复用取舍，不扩成ARC数据配方或泛化性能结论。

## 06803 — Cached-Trace Evaluation / trubric

[精确v1](https://arxiv.org/html/2611.06803v1)，原件 [HTML](https://arxiv.org/html/2611.06803v1)。已读§3–5。

- 机制：taskdescription先生成共享Kfieldrubric，每trace按field抽structuredsummary再各自embed拼接；先按task/field跨referencecenter，PKPS productkernel把不等task数量的system投MDS空间，再reference分数训练regressor。geometry预测不需targetcorrectnesslabel，**但需要有分数的reference systems**；IRT混合还需target观测结果，不能说全流程无label。
- 评价：SWE500task的107完整publictrace systems，几何downsample100task但目标score仍500；TerminalBench89task，65个≥90%tracecoverage systems，每pair用一次trace、targetscore平均5trials。leave-system/family/harness-out都测，reference内交叉选regressor/α；50随机taskdraws，含7encoderbaseline。rubric+summary只有DeepSeekV4Flash（OpenRouter）这一个生成模型，没有跨summarizermodel控制。
- 条件与反侧：大reference集低taskbudget时geometry+IRT互补，SWE5randomtask MAE.063 vs IRT.088，Terminal .090 vs.097；但20references/20task设置IRT可胜组合，head-to-head排序Terminal IRT每个budget都最好。不要把“fullreferences下分数MAE有效”写为任何reference规模/任何比较目标都dominates。
- 成本非runtime实测：Fig5按每Agentexecution$2估价，并**假定rubriccreation/LLMsummary/embedding成本可忽略**；不能直接复述$2总成本或端到端5–20倍省钱。GPU/precision/batch/latencySLO对该cachedmetaevaluation非适用，summary实际API计费与总walltime=ND。§5限制paired/curated同benchmarktrace，未验证sparse/disjointreference、跨benchmark、monitoring/steering等。
- 可采用：把trace表示中的task/correctness信号与systemidentity噪声分开，可在已有reference附近减少新system的测量task；不是替代完整验收或跨域置信保证。**标准完成**。

## 06662 — GraphRail

[精确v1](https://arxiv.org/html/2611.06662v1)，原件 [HTML](https://arxiv.org/html/2611.06662v1)。已读Method与Experiments（`Sx4/Sx5`）、Table4–7；只取验证机制及其接口边界。

- 方法：LLM只抽questionrequirements/evidencetriples/currentreasoningclaims，**不是LLM-free**；topKsemanticretrieve后按已知head/relation/object各field的最小相似度作alignment，unknownplaceholder排除，回填value另做conflict比较。六诊断按优先级选第一适用；offline每turn只能用D<t，之后evidence不能追溯洗白早claim；online用D≤t并发template，不直接override推理。
- 设置：SearchR1/ReSearch/ReAct×Hotpot/2Wiki/MuSiQue，每pair500vanillatrajectory；BM25/Wiki2018。每种extractor4500instances，Qwen2.5-7B生成监督，LoRA r16/α32/3epoch，base0.5B/4B/7B；BGE-large-en-v1.5、K3、threshold.60。humanannotatedtrajectoryerror为offline标签；本次相关段未交代独立标注agreement/完整train-eval去重审计，不能授无annotation/extractionbias。
- 收益与代价：recall偏重F6下胜给定generativeverifier；precision约79–80低于Granite88附近，不是所有指标胜。offline抽图约1500outputtokens，small0.5B约1.2s而localbaseline0.17–0.35s；表是warmup/单activeclient、并行extractcalls同vLLM，相关段的inferenceprecision/GPU=ND，不能授高并发SLO。
- 直接反侧：Table5 ReAct在Hotpot/2Wiki多数下降，MuSiQue升；作者解释feedback混入Observation且需转Actionformat，未isolatedcausal证明。正文有F2/F6和Table6/7编号混写，报告应引用**表中明确F6**且不复制叙述段错误值。
- 可采用：需求覆盖/证据支撑/推理使用拆开诊断有局部验证价值，反馈效果依赖harnessstateinterface，非“给Agent图验证就普遍更强”。**标准完成**；不为未采用的通用保证造gap。

## 06627 — Interactive Cosmos World Simulation

[精确v1 PDF](https://arxiv.org/pdf/2611.06627v1)，原件 [PDF](https://arxiv.org/pdf/2611.06627v1)。官方HTML返回无HTML，webPDF解析因47MB超限；使用本机PDFKit读取相关页并渲染/实际看过p13 Figure5、p25 Table3/Figure9、p29 Table6。**119页未全读**：停止于共享§2–4及§5 Bimanual关键方法/评价/反侧；§6/7的其他模型benchmark和附录不在本次采用范围。

- 核心：共享Cosmos3 backbone新增chunk-temporalcausal attention，chunk内部jointdenoise、禁止未来target；controls在denoising中固定，晚来的控制只能影响后一个unsampledchunk。§3继承Causal-rCM curriculum：bidirectionaladapt→cleanhistory causalTF→TFconsistencyfewstep→studenthistory SF-DMD。不是本文新发明所有stage；clean-cache replay匹配packedforward还要保留或重算cache梯度（p13），SF-DMD截断/近似score只是motivatedsurrogate，非精确reverseKL梯度（p16）。
- §4/p17–19：denoise时history只读；completedlatent分别进入cleanKVrefresh与statefuldecode，nextchunk必须等refresh；refresh可要多个generatorforward，不能把4denoisesteps当全部计算。sink+rollingwindow有界但丢老observations，训练fullhistory与推理window差异不因self-forcing自动消失。实时throughput FPS/RTF与control→decodedobservation latency明确分开，后者还含等control凑chunk/排程等。
- Bimanual配置/评价：§5.4–5.5，1GB300、4denoisesteps、64latentwindow、sink8、2latentchunk→8RGBframes、640×352、compiled/CUDAgraphs。Table3 steady720chunks/3runs去前10warmup，TAEHVdecoder166/169ms p50/p95、48.1FPS；Wan229/231ms/35FPS仅240chunks/1run。质量对照另80sampleCameraEasy而非matchedruntimeworkload，**不合成同点质量/性能优势**。单instrumentedrun denoise89ms、cleanKV69ms、decode4.4ms说明historyrefresh不可忽略。精度/并发sessions相关段=ND，非tokenservingbenchmark。
- 反侧：§5 navigation由suppliedrecorded/syntheticactions驱动，Table4有appearance胜而PAIATE/drift略逊LingBot；robot对照backbone/data/adapter/nativeconfig不同。p29 30-case matchedinputs stagecomparison同时加训练/换resolution和其他设置，支持完整SF-DMDstage，不isolateself-forcing单因素；小差异无pairedCI。p30明确contactmechanics/tasksuccess/**closed-looppolicyutility**须专门评估，本Bimanualslice不能从replayedcontrols推得已证。
- 可采用：从静态generator到streamingaction-conditionedobservations需要因果可见性、clean-cachecommit与响应时延边界共同设计。不要写为“完整物理模拟器/机器人策略闭环收益已证”，也不把§6/7未读结果借入。**限定命题标准完成**，不需要为未采用全域simulationclaim读满119页。

## 06543 — ORSD

[精确v1](https://arxiv.org/html/2611.06543v1)，原件 [HTML](https://arxiv.org/html/2611.06543v1)。已读§3–5，并仅定点AppendixC配置/pairedreplay以确认关键compute、verifier和mask条件。

- 方法：每task8rollouts，policy无outcomereward输入生成4rubricbundles；frozenverifier评分各trajectory/criterion，选satisfaction与outcomereward Spearman最高bundle。oldpolicy在同token有/无privilegedrubric下logprob差乘α.01，加到GRPOadvantage；只policytokens，observationsmask。AppC replayalignment/finite不合格token保原GRPOadvantage，不假定tokenization永对齐。
- 设置：Qwen3-1.7B/4B全参、4A10080GB、VERL.8/FSDP+asyncvLLM、300steps、8task×8rollout=19200environmenttrajectories，同GRPO reward/thinking/count/steps。ALFWorldunseen和WebShopofficialscore/success；WebShoptrainreward另有invalid/loop罚，但in-studybaseline同变换，eval仍原officialmetric。
- 直接归因：Table2 fixedM4 randomselection比较有助隔离rewardalignment：WebShopsuccess1.7B59.6→63、4B69.9→77.05；offlinefixedrubric低于online各4.8pp。Table1外引prompting/SDAR/OPSD保各sourceprotocol，**不能视为全表严格matchedtraining**；Qwen4B ALFoverall提升非每subtask提升。
- 成本/边界：frozenverifier为DashScope Qwen3.5-Plus API、temp0、1536cap、并发8/最多4retry；此外需rubricgeneration及两次pairedforward。**环境交互预算相同不等总GPU/API/walltime相同**；总API费/端到端训练能耗=ND。§5明确bundle与outcome相关性不直接保证intra-trajectorycredit正确，也无跨updates persistentrubric仓库。
- 可采用：从同on-policygroup提取privilegedprocess信号是可核机制和局部sample-efficiency证据，不是已识别真实因果credit，也不是freeRL加速。**标准完成**。

## 06500 — Coca-Cola

[精确v1](https://arxiv.org/html/2611.06500v1)，原件 [HTML](https://arxiv.org/html/2611.06500v1)。已读§3–5，定点AppendixA训练/硬件/推理配置，不扩prompt附件。

- 方法：smallencoder条件为taskgoal/currentreasoning/toolobservation，adapter映128latent到frozenagentinputembedding；只训练encoderLoRA+adapter，loss=.3KL(full||latent)+1CE(nextaction)，不重建原observation。§3.2 codebookcapacity论依赖effectivecoordinates/可实现值组合等假设，**较大位置容量不证明实际信息无损或所有工具都适用**。
- 比较：Qwen3.5-35B-A3B/4B及GLM4.7Flash/Z1-9B两pair，4webQA；4188tasks/4363observation-actionpairs，10%pairvalidation（不是文中声明按task严格split），m128、up-to5results/call/5toolcalls。ICAE同architecture而改重构目标；NQcontextablation去goal/reasoning/full分别EM变化，支持action-relevantconditioning，不等provegeneralaction-sufficiency。
- 性能/代价：A.3总4A100SXM4-80GB，trainingtarget占3、compressor占1；**推理target单GPU，另GPU如使用只给compressor**。tabletime是该部署而非等GPU成本；GPU额外占用/precision/concurrency未形成完整equal-costaccounting，不写白赚加速。Table3与vanilla均改善，但QwenTriviaQA ICAE质量更高，2WikiLongLLMLinguaF1更高，所以不是无条件最强。
- 可采用：将toolcontext从text变成针对nextaction训练的latent是一种不同压缩接口，质量/压缩率/额外模型和embeddingaccess要共同看；仅测websearch，不证明跨工具迁移，闭源文本API也不能直接接任意latent。**标准完成**，不采用泛化无损/固定百分比GPU成本收益。

## 06445 — SumOne

[精确v1](https://arxiv.org/html/2611.06445v1)，原件 [HTML](https://arxiv.org/html/2611.06445v1)。已读§3–5与Table1–6，非遍历附录。

- 方法：expiredhistory按自然边界切约512tokenblocks，mask50%；summary+retainedcontext+未maskhistory交frozenreconstructor，LLMjudge按groundtruthblocks precision/recall给reward并扣length。它**不显式估mutualinformation**，semanticreconstruction只是surrogate；不依赖downstreamtaskexecution监督，但仍依赖reconstructor/judge且可能偏好其可重构的信息。
- 设置：约5ksearch/SWEcompactioninstances、16K/32K；summarizerQwen3.5-2B、frozenreconstructor9B、judgeDeepSeekV4.1Flash；GRPO600steps、batch6/group8/lr1e-6。primarydownstreamQwen3.5-35B-A3B/OpenCode、compaction32K；FullHistory用nativecontextlimit，其他compressionthreshold和outputbudget相同。Taskscore为DeepSearchQA F1、SWEresolvedrate，**相对FullHistory0.52→0.48/0.63→0.59是质量损失，不是无损**。
- 归因与反侧：Table5同2B初始化、同data/optimizationbudget/lengthregularizer改reward，ReconRL优于SummaryJudgeRL（DSQA.48vs.41/SWE.59vs.54），支持该训练目标的局部作用；LongMemoverall.47仍远低于FullHistory.77，且multisession/temporal等不逐项胜Prompt2B。Table3 Codex与SelfSummary同.47，不是各harness严格改善。
- **数字冲突必须保留**：Table1 SWE总cost .071/.286≈24.8%，对应约75.2%下降，与abstract约75%一致；§4.2却写使用FullHistory的58%cost。不能静默选择一边当统一结论。DSQA .038/.170≈22.4%无此冲突。Table6 LongMem .47但段落写7%也有typo。采用**定性cost下降及明确0.04score损失**，不引用SWE精确省费比例；费用为模型API价格估算，不是GPU实测。训练GPU/precision及真实系统SLO在核心设置=ND；模型价格版本敏感。
- 可采用：masked-reconstruction可训练独立轻量compaction模块，但保信息不等保全部Agent能力，换solver/harness有局部迁移证据而非通用记忆。**有限结论标准完成**；内部typo不使有清楚机制的材料贡献前退出，也不让未采用数字造成永久whole-familygap。

## 06732 — ConceptARC at Scale

[精确v1](https://arxiv.org/html/2611.06732v1)，[原件](https://arxiv.org/html/2611.06732v1)。标准读§3–5，不读生成器全枚举/额外表征附件。DSL由layout/selector/action组合、concept gate限制语义与类型兼容；1600task每task3support/10query，人工复核纠正初始6.2%不一致/歧义。8个openLRM用各官方recommendedreasoningparams、3seeds/严格gridmatch；Qwen3.5-27B queryaccuracy63.48%，至少一query对的task93.21%，全10query对仅23.17%。这是**同task规则应用一致性**边界，不是task模板数量的榜单更新。

§4.2在第3support结束的residual位置抽state，8个不同supportsets平均/按layercenter；按cosdistance比较same/differentlayout/selector/action/concept，早层layout、后层action分离；不是只凭UMAP肉眼图。VARC/TRM从全部1600task的support训练并学taskembeddings，测试是**同task新input**，不是新task OOD。24support重训VARC达77.4%query/58.3%整task，data量是重要混杂。§5明确表征与行为仅相关，未activationintervention，不能写“已证明模型使用语义抽象”。GPU/precision对本次行为/表示结论不作性能claim，相关核心段=ND。**标准完成：采用一致性与相关表征证据，不采用因果理解/跨任务泛化保证。**

## 06434 — EviSeek

[精确v1](https://arxiv.org/html/2611.06434v1)，[原件](https://arxiv.org/html/2611.06434v1)。标准读§4–5/Limitations。question→answer-agnostic observableevidencedemands→带demandprovenance的board；保留动作/结果，unselectedobservations可供短时控制但不入answercontext。ESI初始plan的goals/assignments固定，只变status；subtask可stop/timeout后推进，**不要求证据coverage已满足**，不能把“evidence-oriented”改写为hardcoveragegate。

ESI3436questions/10families，Qwen3VL32B和Gemini3.1Pro，active两臂同question/init/legalprimitiveactions/30stepcap。overall52.7vs45.6/59.3vs55.7；MetricComparison两backbone均降、QwenPhysicalDynamics降。Qwen全集ablation：removeevidencedemands要重跑interaction（-6.1pp），board/relevance ablations则固定原轨迹只重答（-5.1/-5.3），**不是同样的online反事实**。visualsupportjudgeGPT5.5有groundtruth但看不到systemprediction、只判images，不计actiontext；残余P不能解释成parametricknowledge。

全episodecost计各VLMstage/输入输出及独立loggedreasoning；Qwentokens少45.1%，Gemini少13.9%但environmentsteps10.71→12.17增加，token节约不等动作/总时延下降。EXPRESSnav variant另有coveragecontrol/replan，RGB对FineEQA RGB-D/mapping并非等传感器；FineEQAgroundedscore/terminaldistance更好。真机器人/sensornoise/接触迁移未测。precision/GPU/API成本与SLO核心段=ND。**标准完成：采用显式取证目标与选择保留的局部ablation，不授metricspatial能力或realworld部署。**

## 06395 — GIST

[精确v1](https://arxiv.org/html/2611.06395v1)，[原件](https://arxiv.org/html/2611.06395v1)。标准读§3–5及必要AppB.1–4。theory对positivecommonsupport/boundeddensityratios、fixedpolicy的bidirectionalKLcurvature给bound；budgetguarantee是捕获当前mismatch，**不保证selecteddata训练后的质量**。reference处分解的softvalueratios并未实际可算，temperaturepairing/belowmean mask是observableheuristics，4+4quotas不是推导唯一方案。

每prompt各16rollouts温度1/.3无top-p/k；correct来自温度1、incorrect来自.3，只留两类各≥4的prompt，排除很多困难/全错prompt；正确保低于该response平均probtoken、错误保高于均值，mask冻结而非随policy更新。BOLTβ.1对incorrect权重约e^-10，SFT则同权**正向模仿**错误token，不是负梯度惩错；mixedtemperature不做offpolicycorrection，不能把pipeline说成精确Gibbs训练。

Qwen.6B/Qwen3.5-2B/Gemma4-E2B，LoRAr8/α64/BF16/batch32math128others/单trainingseed42，validationearlystop；fullpipeline与allcandidate还变eligibleprompt集合。控制GSM8K1593eligibleprompt同pool同BOLT：13.60M→4.55M supervisedtokens、selectedcheckpoint4779→2394steps，但**masktoken仍进forward/backward，saving主要来自只留1/4responses**，66.6%监督减少非算力等比减少；额外frozeninitialforward也有成本。Table2均值升不等每task升（Qwen2B MBPP低.6pp）；GemmaStrict大增部分是格式遵循。GPU型号/总walltime=ND，不采用通用加速。**标准完成：采用正/负response不同selection侧重点与受控局部结果，理论边界及hardprompt排除并存。**

## 06389 — MA-Mesh

[精确v1](https://arxiv.org/html/2611.06389v1)，[原件](https://arxiv.org/html/2611.06389v1)。标准读§4–5/Limitations，未读安全payloadprompt/全附录。LLMorchestrator产协作spec，再AutoGenclasses把每agent包proxy；所有通信经proxy，crossreflection重复不合criteria或timeout后由metaagent换refinedroleagent，未reorchestrate全图。它是角色/输出恢复，不是durabletransaction/副作用exactly-once协议。

gpt4.1-mini-0414为主backbone，GUI/WebDev、GAIA、GPQADiamond、3trials，造agenttermination/prompt/I-O/compoundchaos，并有pod/ChaosMesh/AIOpsLabcase。对照不同collaborationpattern可能改变parallel度/调用数；Table7同synthesizedworkflow移reflection/failover才更接近组件对照（Webnominal59.68→49.89/52.50，compound49.76→17.57/4.13）。DR对没显式检测接口的baseline记0，不意味着它们全部错都被人为证明漏检。

Table6wholeAPIcost.170、C+I.204、RTA.180，wall4.53/8.26/16.26min；作者23%parallel结构是时延混杂，不应把wholegain全归proxy。Limitations明确假定**proxy/metaagent始终可用**，它们failure交infra，不授整系统HA/对抗保障。precision/GPU对API实验不适用；retry/timeout精确值及外部action重复语义未由本片采用范围核成保证。Comments“Accepted EMNLP2026”只是venue状态，不自证更早公开；日期留作者已有层。**标准完成：采用显式恢复角色与输出检查差别，不升成生产容错/安全保证。**

## 06259 — MPRBench

[精确v1](https://arxiv.org/html/2611.06259v1)，[原件](https://arxiv.org/html/2611.06259v1)。标准读§3–4/Limitations。12subtasks按vision/text/both分组，conceptreferenceimage+syntheticJSONpersonalattributes、clutteredquery、选项按misidentification/missing/irrelevantpersonalinfo设计。Gemini2.5Pro参与attribute/query生成，部分image也生成并人工review；不是从真实个人生活自然采样的总体分布。选错对应选项是诊断proxy，不证明内部推理路径。

局部干预有贡献：visualcommonsensesubset给targetbbox只reason为71.43%，要求localize+reason为51.43%，说明识别负担可影响reasoning；该subset人工选可因mis-ID换答案的例子，**不能把20pp推全数据**。hardnegative跨模态text用错误选项关键词构造但correctanswer固定，性能下降提供干扰证据；不等于自然噪声相同概率。memorymethods从多turn改singleturn全conceptmemory、不同方法backbone/训练异质，不能从总榜单归因tokenlearning“破坏reasoning”；那是作者猜测。核心段未给此bboxsubset完整N/CI与统一modelprecision，报告不外推统计普遍性。Comments“Accepted WACV2027”不是早正文证据。**标准完成：采用识别/干扰与推理应拆测的评价边界，不采用某方法类别普遍优劣或syntheticpersonaldata即真实用户分布。**

## 06254 — HarnessFlow

[精确v1](https://arxiv.org/html/2611.06254v1)，[原件](https://arxiv.org/html/2611.06254v1)。标准读§2–4及AppC.4唯一configuration。完整executablecandidate留tree、scoreimmutable、directchildcount驱动explore，topK5 shortlist内softmax与inverseexpansioncounts混合ε.35；这不是标准UCT或有regretguarantee的MCTS定理。read-onlylibrary可copydependency但不能runtimeimport，archive存失败与成功code/eval供下次refine。

sixbench固定validation/testsplitdisjoint，15**attempts**（invalid也扣），每candidate含root在validation5repeatedtaskruns，最后bestvalidation才test。executorGPT5.4mini-medium，optimizerCodex.154/GPT5.5highest，MetaHarness同初始/coder/budget/protocol；benchmarkauxsimulator/grader共享。TAU/App/SWE等step/tool/deadline各异但各方法同限制（例SWE250modelcalls/2400s）；precision/GPU对API无性能claim。

Table1平均69.48vsMeta65.53，5executionrepeats不等5independentsearchreplications；library/mixexplore在3bench有ablation，lineage上的多改动不isolateseachcodeedit。成本图是**testexecution几何均值，排除一次性search**；HarnessFlow .101反高于Meta .092，不能说全面又快又省。更强executorGPT5.4结果重跑search，不是原harness无改zero-shottransfer。**标准完成：采用保留分支/评估历史分配有限harness搜索的设计及局部heldout收益，不授通用自动改进或含搜索总成本更优。**

## 06131 — ModalSearcher

[精确v1](https://arxiv.org/html/2611.06131v1)，[原件](https://arxiv.org/html/2611.06131v1)。标准读§3–5及AppC.3–4关键rollout/评价配置。offlineinterleavedgraph用于synthesis/expertdemonstrations，**不是runtime给agent的retrievalindex**；ambiguousimage不加textincomingedge但可作initialnode，backwardquestionrewrite隐藏捷径不证明所有题必经视觉。runtime工具t2t/t2i/i2i/readURL自主选择。

Qwen3VL8B：16kSFT（13.5kgenerated+FVQA/LiveVQA训练部分），5.8kRL；fullparamSFT BF16/ZeRO3四epoch，RLOO6responses/prompt、96promptbatch、vLLMTP1、8192maxbatched，.9accuracy+.1format、错误fallback纳groupadvantage。group内searchcache18–22%hit改变trainingtoolstability，不能混成真实openweb全可复现。inference最多46turn/48kseq，GPT4o仅判finalanswer，5inference repetitions，main相关段trainingGPU=ND。

Table3同7kBudget的Full>Inputonly/Textonly对externalVisBrowse等支持interleaveddata贡献；Full16k同时多data和auxtrainset，不isolate规模。Table5 SFT→RL和toolremoval进一步支持visualtoolaccess：VisBrowse去t2i掉9.2pp，但不是每benchmark相同依赖。selfModalBench虽seed/node/path/question隔离仍同constructionparadigm，externalbench支持更强迁移判断；FVQA落后OpenSearch（69.9vs71.5）。targetalignment/coverage判**searchintent是否对reference node**，不是返回image正确率；repeat仍51.6%，不写去除循环。**标准完成：采用训练跨模态检索动作和证据整合的有限收益，不保证uniquevisualpath/真实网页不漂移或全部QA最强。**

## 06095 — Reasoning-Trace Overflow

[精确v1](https://arxiv.org/html/2611.06095v1)，[原件](https://arxiv.org/html/2611.06095v1)。标准读§III/V–IX。overflow精确定义32k输出到cap仍无`</think>`而answer为空；不从unfinishedreasoning另挖code计成功。7openmodels、6coding/reasoningsettings、greedytemp0/top-p1/nativechattemplate无systemprompt、1H200，singleanswerpass@1；modelprecision/运行batch主设置=ND。不同tokenizer的token成本主要适合同model内比。

94%overflow检出periodicloop，但>16k且有answer的longreasoning99%没检loop，不把长reasoning都当空转。forcedtransition在0–28k每4k扫，**32k总预算不变**，到cap插闭think给剩余预算作answer；softprompt可伤Qwen32B准确率17–19pp。Qwen更难算法/CRUX任务仍需reasoning，OpenReason有时立即answer最好。

§VII最佳prompt/budget按同sixbench macroaccuracy**事后选**，作者明确是upperbound，不是部署可直接用的预算选择policy。WilsonCI跨任务不代多seed稳定性，贪心可能改变loop率；outputtokens不等walltime/energy；不覆盖multi-turnrepo/tools或hiddenreasoningclosedmodels。**标准完成：采用explicitthink应作为可控预算、软/硬控制条件不同，不给一个通用4k/8k默认预算或声称停止think即无推理。**

## 06075 — UniCompress

[精确v1](https://arxiv.org/html/2611.06075v1)，[原件](https://arxiv.org/html/2611.06075v1)。标准读§3–5。**修正题摘的“jointINT2”简写：实际mixedprecision是visionprojectionINT4、languageprojectionINT2，embeddings/norm/outputBF16**；INT2group64、INT4group32。先以四LoRAteachers标各task并distill到adapter-freeBF16，非任意LoRA权重merge；再GPTQinit、offlineanchor+实际fakequantizedstudentrollout的OPDreverseKL，sharedfloatshadow的JS差异重加权。teacher/shadow只训练用，不增加studentruntime模块。

4in-housetask（posture/householdsafety/TVcamerarouting/GUIaction），test294/751/500/2062，macrounweighted不同taskmetric；单A10080GB/BF16compute/seed42、2epochrecover、sameprompt/preprocess/greedy。2.1GB是**估计weightstorage**，不是peakRAM/端侧latency；fakequant-forward对distributionfaithful不等已核packedINT2engine。Table2 GPTQINT2均值58.5→92.8、BF16teacher93.7；GUI85.4仍低87.7，nonuniformtaskmix/跨数据集不外推。

Table3offlineonly91.4、OPDonly91.9、combined92.8支持组合，未单独ablateJSreweight，不把全部34.3pp归该项。作者称单weightset允许跨task复用已有KV，这是兼容性的可能，不是已测cache收益；不再声称所有visualweights也是2bit。**标准完成：采用量化引发prefixdistribution变化需要onpolicy恢复、有限mixedprecisionquality/storage取舍，不授真edge速度/峰值显存或通用无损。**

## 06049 — Reglos

[精确v1](https://arxiv.org/html/2611.06049v1)，[原件](https://arxiv.org/html/2611.06049v1)。标准读§3–5。append-onlyfacts留source/perspective及valid/learnedtime；supersede/retract关闭有效期而非物理删除，forgettombstone随context/policy告诉reader不使用，**不等数据库purge/训练unlearning**。六route/RRF固定tokenbudget，per-user精确scan对几百～几千facts，不能泛称精确scan替代所有ANN。

outerproposerClaudeCode/Opus5.5、criticCodex/GPT6.1Sol，fixedpersonadisjointvalidationhalves+secondreaderGPT5.6Luna约束候选；test5000questions在freeze后一次、没看testfailures。writing统一Qwen3.8-27B/DashScope nonthinking，embeddingQwen3.7；readers两家共memory，抑制purebackbone混杂。post-freeze接受rule与**pre-freeze五个acceptedsteps**的历史不是同一固定协议；validationlineage表有v1→v2下降（57.1→56.4），不写每步单调或所有改动都通过当前gate。

Persona61.3/57.5与LongMem84/87.2支持局部结果；LoCoMo把短历史整段给reader，主要测prompt/reader而非memoryretrieval，BEAM100k不领先/500kQwen输Mem0。31%developmentfailure证据在context仍reader错，48%fact根本未说；otherpersonpreferences全方法19–20.5%低chance，provenance仍失败。写200personmemory约50Mtasktokens/6h8way，评一次candidate约16Mprompttokens；不能只看querytoken叫低成本自进化。self-host/部分APIbaseline实现不全同，总平均非统一productionguarantee。**标准完成：采用write/recall/reader失败域分开与冻结后反过拟合gate，不授隐私删除保证、最强所有memory域或零成本自改。**

## 05926 — Split-KV

[精确v1](https://arxiv.org/html/2611.05926v1)，[原件](https://arxiv.org/html/2611.05926v1)。标准读§3–5。diffusion-drafter的长context/短query：query源与KV源分开，all-gather projected Q、K/V保持local，local attention/LSE全局合并、output projection partial后reduce-scatter；反向交换Q/输出梯度，KV梯度本地。数学精确attention不代表浮点bitwise相同。**每层通信不随S增长的前提是固定Q**，全局Q复制有内存代价；每step仍有一次随context的source all-to-all redistribution，不写整个训练通信与S无关。anchor mask成本不线性于chunk长度，LPT按实际anchor reads分配并兼顾locality。

VeOmni/FSDP2/FlexAttention、KV pad4096bucket并mask，最多8node×8卡；§5.1 GPU型号/precision=ND，不猜H100。**cached target hidden states排除target feature extraction**；随机固定长度样本1:3prompt/response，DP1/CP8–64，5warmup后3step均值。弱扩展batch8/packedQ64k、单样本128k→1M、P8→64，35B-A3B/27B的P64效率91%/85%；强扩展固定packedS1M/Q32k，P64只有55%/43%，不混用。27B Q:S1:4时Ulysses快1.10×，非全比例领先；P64 Ulysses受head限制不运行而非实测失败。LPT planner与DCP近三数量级差只特定setting，drafterstep对no-balance为1.15–1.42×，不能当整训练倍率。**标准完成：采用不对称CP布局与真实mask-cost规划，不授target+draft端到端训练/推理加速。**

## 05906 — CHARM+

[精确v1](https://arxiv.org/html/2611.05906v1)，[原件](https://arxiv.org/html/2611.05906v1)。标准读§3–5、AppA/B及C.3。ring串行peer依赖改log层merge、独立Q/KV多stream，再以跨NUMA/node Q交换与硬件内pipeline解耦。**log是依赖层数非总字节O(log n)**；完全重叠依赖bandwidth/算通比，非拓扑无条件保证。L20/PCIe8卡双NUMA、H20最多16、H100最多32，表2单向cross/intra分别14.7/24、42.6/297.2、42.5/365.1GB/s；operator20warmup+100iterations均值，TASP无backward不作该对照。C.3在8L20/S8k/100随机组比较out/LSE/dQKV，误差与Ring同数量级而非零；BF16↔FP32是该数值校验语境，其他训练precision未明确绑定，不代填。

Table4反侧：RM+单独在PCIe/跨硬件可慢于Ring（8L20/S7168为98.49vs69.85ms），跨硬件解耦才改善。H100最高4.21×是**backward attention operator**。Megatron Table7仅GPT3-350M/16H20或H100，B16/32/64/128、S16384/8192/4096/2048，训练step最高1.68×/2.17×；L20 350M/1.3B另setting1.72–2.08×，不外推更大模型。常数额外buffer数非零开销/非与tensor尺寸无关。**标准完成：采用链路层级约束重叠调度，不采用普遍4.21×训练加速。**

## 05903 — EchoKV

[精确v1](https://arxiv.org/html/2611.05903v1)，[原件](https://arxiv.org/html/2611.05903v1)。标准读§3–7。Stage1借用future-position query bootstrap，最终prompt pre-RoPE Q旋到未来位置形成workspace；Stage2两轮4+4短decode，用early Q对**仍在的full prompt KV**重打分/重选，B128/256/512、workspace1024。新增是workspace/query耦合的迭代修复，不把继承的位置旋转或笼统RoPE“指数距离惩罚”当新定律。

16EnglishLongBench、Mistral7B-v0.2/Qwen2.5-7B、FA2/greedy、同cache预算/同LAQ T8forwardcount；主设置GPU/precision/batch/SLO=ND。B128平均LAQ→Echo：Mistral39.29→39.55、Qwen36.29→36.88，非全task/budget胜。Mistral stage1-only39.38/iterative-only39.42/combined39.55；oracle overlap20样本×4task诊断step8 frozen.77/refresh.80，不独立分离querydrift与contextloss因果。**同transformerpasses不等latency**：fullKV重评分额外O(TL)，完整prefill/fullKV先保留，不能声称prefill峰值下降；stage2无强制recentwindow。Qwen FullKV代码Lcc/RB异常低作者称需校验，不作代码迁移优势证据。专门RAG/Agentmemory及latency仍未来。**标准完成：采用固定forward预算下earlyquery反馈的有限quality/cache取舍，不授免费压缩/Agent实测收益。**

## 05894 — RECAP

[精确v1](https://arxiv.org/html/2611.05894v1)，[原件](https://arxiv.org/html/2611.05894v1)。标准读§3–6/AppA。request-local二/三token suffix key减少prefix/image aliasing，persistent单token表保coverage，specificity prior×entropyconfidence融合Top8；confidence是旧条件集中度，**非直接当前image alignment**。best-first+suffix tree经target packed ancestral验证；所有已评node含未commit分支可更新预测表，suffix只写commit。精确targeteval保持greedy，不授stochastic分布保证。

Qwen2.5VL7B BF16/LLaVA1.6Vicuna7B FP16，1A100SXM4-80GB、batch1/greedy/max200new；7bench各1000、MMSpec600input/723turn。timing含prefill+decode，不含loading/report；S为**逐input paired throughput ratio均值**非总token/总time比。U每benchmark清零、内部跨request，C/G每request清；stream/order及tenant边界影响复用，不授跨用户共享。默认63transition+root/suffix最多额外4；主baseline nodebudgets不全相等，归因看Table4 matched63控制。

singleturn对AR均值1.66×/1.56×，TokenRecycling1.51×/1.37×；MMSpec Qwen textVQA反退。entropy独立增益仅.73%/1.09%、single-source gating退、suffix个别dataset-.67%。traineddrafter另AR harness/绝对TPS，**不能用speedup较低证RECAP绝对更快**。零drafter参数仍有至多8.70MiB hoststate和hostdecodework；并发/更大模型/video/应用latency与taskaccuracy未测。**标准完成：采用specificity与reuse scope分开，不授全serving性能或tenant安全。**

## 05866 — Auditable Unlearning

[精确v1](https://arxiv.org/html/2611.05866v1)，[原件](https://arxiv.org/html/2611.05866v1)。原2+2+2=6不改分；§3–5“证明删除/不损隐私”中心安全命题触发**受影响AppC/D/F与Ethics定点深入**。四轴含忘却/保留/API输出可区分性/provider内部audit；GapWiden主动拉base-v-unlearned gap，GapVeil仍保留baseproposal+另一模型筛选。可采用内部审计/外部行为访问边界与四轴区别；**主动训练的分离AUROC非独立删除证书，不证明retain-only retraining等价或原模型知识已删除**。

中心争议具体位置：§3.3 Eq4仅固定baseproposal的无限rejection有restricted π精确分布；随后proposal自适应改变，AppD.3 Algorithm1预算耗尽返回最低energy候选，**不要求通过threshold**。因此公开算法不由该推导保证禁区zero mass。这是本reader对算法/推导的有限推断，非实测攻破/攻击recipe；不采用精确π/通用隐私/证明删除保证。C.2每method/scale/split挑4energy中的best AUROC、D.3阈值也按forget/retain优化，未给独立holdout校准保证。C.3 negativepool是synthetic author entityswap、攻击限文本异常，不涵盖adaptive/timing。§4.5承认signedAUROC可反转并用|AUROC-.5|，**C.3 Eq21却把任意≤.5截为完美MIA分数**；该score不用于证明隐私。文中残余advantage.11–.15亦非零泄漏。

TOFU Llama3.2 1B/3B与3.1 8B、MUSE Llama2 7B、11baseline、BF16；预算不一，MUSE先QAfinetune，GapWiden可每8epoch继续，非equaltotalcompute。HTML Table2/3 CSV未展开，不采用逐格/aggregate数值；主文明确MUSE retain退且lexicaloverlap误拒，不声称四轴普遍改善。GPU/servedbatch/latency=ND，需双模型多轮generation。Ethics限定closedAPI/weightsconfidential，openweight显式有风险，F承认adaptive威胁未验。**受影响必要审阅完成；建议有限报告、中心安全/删除保证争议隔离**。重开正面保证需真实adaptive有限sampler证明、无反转指标漏洞且独立校准的威胁评价/删除定义；不为未采用强主张遍历samples/全部结果表，亦不伪排除真实四轴增量。

## 05798 — Neural-Weight Reader Orbit Audit

[精确v1](https://arxiv.org/html/2611.05798v1)，[原件](https://arxiv.org/html/2611.05798v1)。标准读§3–6。浅ReLU field正scale/perm保函数，serialized前后核numericalfidelity，semanticaccuracy/disagreement/bothcorrect/双向flip分开。normalize/sort是已知symmetryremoval，仅覆盖指定group非split/cancel neurons；相同canonical string复用deterministic score是**构造不变非理解独立证据**。

shape480origins（300/60/120）width32/129params、MNIST1000/width64；CPUfit6000Adam，local0.36–1.5BLM仅60shape/FP32/forced-choice/no tools。generated Astra/Sol/Terra/Luna requested configs各480sessions/high effort/8conditions带freshrepeat；**无serververified snapshot、CLI有context、无verified outputcap**，非纯API模型排名。两interface不同不合scalinglaw。六位serialization仍非零误差，4096点不证全域、rational输出界不证label。Stats perm稳但joint跌；Norm+Set稳但accuracy非100；generatedrawrepeat已8.3–38.3%分歧，joint-repeat多数CI含0，zeroexcess不证等价。**标准完成：采用函数fidelity/语义/同输入随机性三层控制，不外推浅field之外普遍读weights能力或失能。**

## 05753 — Shared Organizational Cortex

[精确v1](https://arxiv.org/html/2611.05753v1)，[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/ai-standard-2611.05753v1.html)。标准读§2–6/8–9/AppA。immutableSignal与derivedClaim分开，固定proposition、AND antecedents/OR justifications、未证precondition、standing与versionedDimension独立；acyclic supportloss传播、atomicbatch可见。成熟truthmaintenance不是全新发明，本文是持久interpretation维护的具体组合，accepted非真理证明。

**contest不沿justification传播**，依赖contested者仍可accepted；contradiction只bounded/sharedDomain候选，Signal-Signal不比、newClaim-v-oldSignal无对称查，跨Domain可漏；support唯一非standing顺序无关。Δ5min只flush，实际staleness为Δ+可无界processing；recent30day才rederive。Dimension跨projector一致不证真实intervalmetric。pilot177Signals/2Domains/各30Claims6query只是描述，applicabilityagreement弱。

retrieval3workspace/272heldout、Dimension nDCG .453→.481，但**bootstrap/positivecontrol/sequentiallook/原Holm支持记录不可得**，作者称preliminary，interval非以difference为中心且不能重算。posthocfacet-only .464，position-specific .017增量不显著，非几何位置已胜facet。模型clef/jev代号，完整retrievalmodel/precision/hardware/cost=ND。**动态truthmaintenance、长期复用/组织智能未实验验证**；retrieval/standingpenalty非propagation，19registered非19完成。**标准完成：有限报告可撤销interpretation/版本边界及preliminaryretrieval，不授动态正确性/强统计确认/组织决策提升；计划未测不自动造全篇gap。**

## 05739 — PersonaCodeBench

[精确v1](https://arxiv.org/html/2611.05739v1)，[原件](https://arxiv.org/html/2611.05739v1)。标准读§2–3/5/AppD。执行前固定obligations/acceptance/disclosurepolicy，controller而非simulator掌progress/authority；谈未来approval非grant，onlineSatisfied非最终完成，最终native+persona双verifier才jointpass，缺证Unresolved不自动agentwrong。231development/100Lite/5source6profiles，GPT6Luna medium simulator/judge、Harbor.23/Docker；上游筛nativepass/adaptedfail有selection，非自然用户总体。主设置未统一给确切deployment/decoding/repeats/hardware/budget，不补造。Table2固定100分母**评测error/未执行也零分**，低recordedpass非全有效episodes失败率，mixrepair不可同质排名。

opening19→20单run不证等价，withoutpersona45同时去obligations/gates/judges，不能把26pp全归persona内容。AppD.2 133literalformatfixtures非语义judge验证；D.3 1962complete/dependentrecords的nativepass中20.5%personafail只是局部区分；D.4splitvote/D.5online-final evidence不同不知谁正确。D.6两expert盲审148/15100recoverable判断，加权三类agreement71%/κ.473、acceptreject77.2%，支持不完美局部评价非全bench保证。**标准完成：采用冻结义务/披露/授权/最终交付与评价有效性分离，不授真人满意度/生产安全修复或绝对能力排名。**

## 05709 — Thought Supervision / Action Disclosure

[精确v1](https://arxiv.org/html/2611.05709v1)，[原件](https://arxiv.org/html/2611.05709v1)。标准读§3–7/AppB/E.3/F。success轨迹同底稿分别thought/actiondrop/replace，保observations；replace仍supervise，drop是**删span缩短prefix非仅maskloss**。highdisclosure search/action已含语义，lowdisclosure匿名program缺语义；semantic naming保数值/op/顺序/output但改监督表示。默认Qwen2.5-32Bteacher/3Bstudent另多scale/family，LoRAr64/α128、2epoch/effective8trajectories/1H100NVL96GB/3train-evalrun、precisionND。fixed2018Wiki/e5top3非liveweb；thought不占ALFWorld/WebShop环境actionbudget，非同总生成compute。

highdisclosure移thought近clean不推teacher无需reason或student无内部reason；跨task区别相关，semantic-name同计算控制更直接，mismatchednames不复现该收益。Full+Direct仍高actiononly但低Full+Thought，direct是训练未见prompt，不能抹去全部inference推理贡献。§6训练walltime只省5.3–10.2%、inference11.1–41.7%，**59–71%assistantthoughttokens非同百分比wallclock**。**标准完成：采用监督价值取决于action已披露语义的条件性结论，不普遍删thought、不外推真实长程Agent。**

## 05636 — Route to Remember

[精确v1](https://arxiv.org/html/2611.05636v1)，[原件](https://arxiv.org/html/2611.05636v1)。标准读§3–5/AppA.1/A.11及相邻直接反侧。每session抽points并作paraphrase/counterfactual/unknownQA，peruserpersistentLoRAr64/α128、30round×60onpolicyquestions；teacher frozenbase看recencywindow（**实际cap12000characters**），student自sampleprefix上forwardKL，不是无限teacher或新发明OPSD。VtR先adapter答，再question/answer各top5取**managedmergedtextstore**，verifier看answeranchoredevidence，不supported才base无adapter按union重答，非query-onlyrouting。

Qwen3.5-9B统一读写/增广、Qwen3Embed.6B、Sonnet4.6judge、H200；precision/trainbatch/servedconcurrencyND。dataset20users，但主1438native及peruser结果明确**8users**，不称全20测；native与age重问不混，clusterbootstrap不代多seed。OPSD59.9/MemOS47.8/besttextdump51.9、VtR66.1，不能照抄“比besttext高18.2pp”（对retrieval才18.3左右，besttext差14.2）。LoCoMo VtR60.4主要adversarial/refusal收益，多个contentcategory反低OPSD，非无损所有类。

age80weight32.4<retrieval40.1，约20session后retrieval反超；replay可重教stalevalue，unknownQA移除abstention崩。answerability AUC.918非correctness.516，不推出所有routing不可能。A.11显示gold/rubric伪失败，boundary部分正确abstention被判hallucination，不直接当真实捏造率。**tokens非完整成本**：OPSD read326k vsretrieval1.7M，但GPUh1.0vs.9、VtR1.8；QA增广数千万tokens之外还有未计token的distillation，break-even仅token估算非统一价格/全成本。basefallback仍可confabulate，没检到不证世界无事实。**标准完成：采用成本前置/事实龄期/absence验证互补边界，不授免费持久记忆、已测跨user技能或隐私删除。**

## 05632 — ACCA

[精确v1](https://arxiv.org/html/2611.05632v1)，[原件](https://arxiv.org/html/2611.05632v1)。标准必要读§3.1–2/3.4–5/3.11、§5.1–2/8及§9.6已见直接限制，不遍81页profile/附录。valid evidence与当前context applicability分开，typeddependency仅筛potentialimpact，语义复算才决定authorization相关/authoritymaterial；effectiveauthority限principal ceiling，policy不同可同证据不同authority。**epoch仅authority envelope改变才advance，basisversion用于envelope不变但具体approval等变更；后者未在prototype实测**。非所有memory/modelchange自动收权，也不由graphreachability直接判授权结果。

§5.1区分request-time/effectadjacent/controlledintent/providerfenced/transactional，不能互换；currentstate读与commit竞态是不同问题，idempotency/compensation非preventivefence。§8六TGP场景/48composedtests+25core，20SOC synthetic不算跨域验证。S10是旧epoch直接递给localgateway、simulatedbroker调用0，**queue图示未运行，非externalbroker原子commit/fencing**；generalcryptoartifact/digest、basisversion invalidation、dynamicdelegation/onlinelearningactivation均未来。graph及evidence/PEP由可信governanceplane保护，不能挡未知/未观察变化或被伪造证据。

tag acca-paper-v1.1/aa0846a190c45f6d4b773df661280b9d5b14d63b为作者freeze，未由本片核代码；CPython3.11/Win11/CoreUltra7-258V/32GB。3×100000microbenchmark走**SOC adapter而非TGP broker path**，epoch仅barecompare下界，排network/model/DB/logging/persistence；不能把微秒值当Agent authorization端到端。**标准完成：采用authorityepoch与其他basiscurrentness分离、effect边界条件的有限设计，不授跨域production安全或动态delegation完整实现。**

## 05620 — ViBench 2.0

[精确v1](https://arxiv.org/html/2611.05620v1)，[原件](https://arxiv.org/html/2611.05620v1)。标准读§2–5/Limitations。17product/241stages/544plans，连续feature一conversation、同固定依赖顺序，只末stage后grade；builder不知道后PRD/testplans，emptyDB freshcontainer seed再browser验。单plan全step过、build全plan过才pass@1；planrate与整品可靠性不能互替，不把指标关系拟合成独立故障概率定律。builder OpenHandsSDK/Harbor、terminal/editor/tasklist，无browser/search，每stage300steps/2h、200k自身模型compaction、temp1/mediumeffort，GPT用applypatch其余stringreplace。

9model×17product×4build=612，单model68build；Sol64.7±9.3%buildpass/96.9%plan，Astra60.3±10.4/98.0，interval不分胜负。**只有test通过结论，未测app自身性能/视觉质量/维护与安全**，每stage无bugreportfeedback；functional failures不集中multifeature（其比例高因85%plans本就multifeature）。每product四build粗，置信区间非巨大独立task数。

grader/seeder Opus5.5medium；fail重评至三票、首pass不复评，所以两种error非对称。reference阶段独立grader477passes/4falsepasses、34plantedbugs全检支持局部，不证明全新612build无judge错；closedmodel自家bias无法完全排。9heldout不可公众重跑，全表不等全部publicreproducible；publicsubset可重跑但非同17分数。Table1 builder listprice**不含grading约$85/build**，不写完整benchmark成本只有$12。**标准完成：采用最终整品unit/干净部署与grader falsepass/falsefail分别验，不授真人全产品成功率或显著模型排名。**

## 05611 — Hybrid Spark

[精确v1](https://arxiv.org/html/2611.05611v1)，[原件](https://arxiv.org/html/2611.05611v1)。标准读§3–5/AppC/H。model-free ngram无confidence，按match/copylength与position logistic估conditionalacceptance→prefixsurvival；与DSpark链用V=sum(max(S−λ,0))、λ=goodput×slotcost统一机会价，每request只选一链，contains保可用长tail；AV仍按freshsurvival分配，hostbudget来自two-stepold数据，当前kernel无中途hostsync。含model-based drafter运行成本，不说按选择免费省去另一drafter。

**无损边界关键**：target任何温度+greedydrafting时选择仅context函数，可标准pointmass拒绝采样；probabilisticDSpark时主contains/value读sample本身，会选择偏差，不能授lossless。probabilistic改用ngramfirst或extension，后者前7slot不变、tail只在前7全接受后验证pointmass。H明确限制，不是实现随机decode自动无损。

vLLMV1/MRv2/async、prefixcacheoff，H10080GB，BS4/32单卡、BS128同armTP2/4；5target含4bitNorthMiniCode，其他precisionND。每model estimator SPEED764fit/766heldout，**feature选择用heldoutlogloss**，该部分不称untouchedtest；所有editing out-of-fit。editingmax4096、MT256、Instruct200；小set oversample非更多独立tasks。3freshserverrun/ablation5，CI跨repeats。editing三IDmodel对DSpark1.10–1.62×BS4、1.04–1.27×BS128；chat.97–1.01、InstructBS128可退；7.58×出现在DSparkdrafter OODweak单列，不普遍headline。stalesizinggoodput损失已含在结果，小batch更大，理论1/sqrt(B)依赖误差跨request近独立。**标准完成：采用异种drafter共享验证预算/校准及温度模式条件，不授全traffic无损或通用7.58×。**

## 05450 — ReScopeBench

[精确v1](https://arxiv.org/html/2611.05450v1)，[原件](https://arxiv.org/html/2611.05450v1)。标准读§2–3/5/AppB。experience-first privategraph先定义可discover关系/规则→任务复用→silent局部change；18simenv/352task/26change，initialstate相同有/无memory两stream，各自行动后**envstate可分叉**，非同轨迹纯memory因果。freshconversation，with保memory/skills/history，without三者都清，所以收益不独立归memory或skill。

20model×每env每condition**one stream**，Hermes345cd2b057a45、最高reasoning、显式temp1/top_p.95否则providerdefaults，100iteration/task、max65536out、memory16000/skill100000characters，后台skillreview另100iteration/600kinput且在grade前。定量performance deterministic、保存claims GPT6Astra judge；SC/RC只是referencecoverage**非全savedcontent precision**，含未接触items。UC onset后可含task内学习/首次获得非仅修正；RT只记首次同时新正确+旧仍有效正确，不保后续持续，受exposure timing。总体同coverage不保request relevantfacts被用对。

结构覆盖多数高于rule、update低但retention较高是局部诊断，非所有产品/变化机制规律。eventgroup/后续changes混不同任务和暴露，不能从later曲线更高称适应更快。AppB第二judge全7040checkpoint高度一致但19% opaqueproviderlabel，**同rubric一致非独立人类真值**；IQR跨model非repeatuncertainty。hardware/precision/整端成本ND。**标准完成：采用记录/更新/保留/使用分域评价，非提出已验证最优memory维护算法或真实生产drift保证。**

## 05394 — Tiered Inference Feasibility

[精确v1](https://arxiv.org/html/2611.05394v1)，[原件](https://arxiv.org/html/2611.05394v1)。早submission非早body；复用作者官方ThuNov5精确身份/v1日期层，Comments仅页数无具名早body。标准读§2/5–6/8/10。**纯形式条件/提案，非系统实测**。generate-then-judge每query先local成本cL、比例e再backstop cD，κ=cL/cD，cost优于allDC需e<1−κ；在forwarderror>u、0<δ<errorgap、backstoperror与escalatedset无关、可用ROC下最小quality-feasible e_q，存在交集需κ<1−e_q。chance/perfect界只在此模型，非所有router/多层tier不可能定理。

scalarcost选money/energy/throughput一种，**owned硬件非电力/机会成本为零**，κ趋0只是理想，WANlatency与价格独立约束不被一个κ捕获。pre-generationrouter不覆盖；两tier→multi-tier仅作者composition推测非证明。若backstop在escalated难题上更差，约束可更紧，但不能假设任何workload必正相关。selfconsistency Nκ上界依赖e_q(N)，§6.4约1.7是**chancefloor保守下界非不许超过两samples**，perfect另约19.6。

earlyexit/calibratedhead+compressedresume+localitysparsity是**未build/evaluate的co-designhypothesis**，R2不同upperstack能resume尤其未验。廉价confidence必差/只有selfconsistency可靠来自引用假设，本片未核不升格定律。无hardware/precision/benchmarkspeed可报。**标准完成：采用给定error/cost/ROC假设的先验可行性检查，不授edge架构已经越过frozenfrontier或免费算力。**

## 05392 — CRO

[精确v1](https://arxiv.org/html/2611.05392v1)，[原件](https://arxiv.org/html/2611.05392v1)。日期复用root已成层，MECOM acceptance不作早body证明。标准读§II–V。顺序未知链的completedtrace总compute/bandwidth/latency滑窗，rank ceil((1−δ)(n+1)) orderstat；rollingmean加回抵消，**实质rawtotal次序统计量非task-conditioned predictor**。rank超n设∞/infeasible，超过capacity拒而非clamp，守住形式coverage。

Theorem1需要校准+incoming **exchangeable**，近似stationary说法不产生漂移下精确保证。只是各resource marginal，不保joint或每tasktype；unionbound不是独立乘积。原文从finite Dispatch的calibration-dependent筛选推deadline SLA不能当**已accepted子集conditionalcoverage**；本片只采用未条件化rank guarantee，不授每request/每dispatch99%SLO。实际reservation怎样改变latency未建模，多taskconcurrency未做；总Mbps求和是合成normalizedmodel不等真实链路capacityschedule。

synthetic轻/中Poisson与重NegBindepth+Gamma各步、三type等比、n10–200默认100、δ.05–.3/ε.1、400trial×1000test，非LLMruntime或真实log，未测试nonstationary。CRO .903 vsEmpQ .894在目标.9只该网格有限rank效应，Chebyshev overreserve较多不证明samplemean/σ版任意分布真实参数保证；全部baseline的deadlinefeasibility本就全对，不是CRO独有。硬件/实际毫秒overheadND，O(WlogW)不等已量submillisecond。**标准完成：采用交换性条件下有限样本reservation/拒绝不clamp与局部模拟，不采用漂移、条件SLA或universaloptimality。**

## 05390 — Reviewer Authority

[精确v1](https://arxiv.org/html/2611.05390v1)，[原件](https://arxiv.org/html/2611.05390v1)。日期复用作者Nov5官方组/v1，Comments页数/repo非早body。标准读§3–7。同一次structuredreviewoutput在broadbinding与mechanicalviolation+compliantrepair gate下重组，隔离reviewer行为/authority；C正确、V违规、U合规次优分层。gate保C/不优化U方向**由规则机械导出**，新证据是各state reviewertransition幅度和部署mixture，不说gate使LLM更会推理。

Qwen3-8B/MistralSmall24B2501、4bitMLX、24GB M4Pro、temp0、Qwenthinkoff、MLX.32.2/MLXLM.31.3，upstreamrepo SHA未pin且Mistraltokenizerwarning。96spatial/96portfolio、7options可精确groundtruth，每state配对review；bootstrap以taskcluster10000，三state均匀是人为非deploymentbase-rate。action-aware48tasks/state重生成review，**和原schema比较不固定行为**；同menu Qwen全部retain而Mistral全部replace正确项，界面非通用防护。richschema还混长度/parserfail，不归因attention机制。

gate可损大量U最优修复，portfolioMistral人工平衡mixture总exact下降；naturalupstream只同promptfamily且proposer/reviewer同model，非真实权重。certificategroundtruth必须机械且正确，失配duty可稳定守错objective，外推openendedreview/heteroteam未证。**标准完成：采用reviewquality与bindingpower分开/分state及base-rate选择，不授通用安全或始终提升welfare。**

## 06486 — Nonuniform LoRA Merge

[精确v1](https://arxiv.org/html/2611.06486v1)，[原件](https://arxiv.org/html/2611.06486v1)。标准读§3–5/AppA。Qwen3.5dense .8/2/4B×math/instruction/multilingual×r4/8/16/32=36experts，QLoRA4bitbase/allattnMLP、effective8/seq2048/lr2e-4、valcheckpoint、singlemergeseed。异rank可先组成denseΔWsum，是否再truncate/trim/conflict取决operator，不把相同rank当LoRA可合并数学必要。

GGSM mergedpoint（先SVDmerge）上每domain64validation例梯度unitFrobeniusnorm等权，按firstorderlossutility而非σ选同R方向；额外backward/dataaccess**非datafree**，本片无实测time。50components utility实际losschangeSpearman.49 vsmagnitude.45仅中等预测非精确effect/泛化。retainedenergy多不保功能，instructionfollowing可被压制；但**plain SVD也rankstable**，不能归因所有magnitude法必坏。TIES/KnOTS额外trim/sign处理机制说明不是独立因素验证。

Table4是各method**bestdiverse-v-bestuniform配置选择**，不是所有diverse都无损或相同总训练rankbudget。GGSM/SVD/average差小，作者AppA自定约1.4pp paireditemresolution只itemnoise非trainingseed稳定性/等价检验；§4.3“GGSM最强”不越过此前ties。4BTIES -4pp等大失分可作局部反侧，.4–1.8pp微增不当确认优势。traininghardware/precision除QLoRA基底/inferlatencyND。**标准完成：采用perdomainrank与mergeoperator条件、功能域指标不可被平均遮盖，不授GGSM普遍更优或所有异rank免费。**

## 06418 — Closed-Loop Activation Steering

[精确v1](https://arxiv.org/html/2611.06418v1)，[原件](https://arxiv.org/html/2611.06418v1)。标准读§2–5、AppG.2/H.6–8/I必要限制，不扩生物实验/全部附件。finaltoken residual沿layer作为有限深动态，calibration行为方向+低维orthogonalbasis、平均JVP估A、残差协方差估D，offlineH∞递归/bisection、inference储存feedback u=−Kx后block注入。certificate只**零初值/所识别linear model/指定Dchannel和performanceweights的有限能量扰动**；不保真实非线性所有prompt安全，γ→∞回LQR与O(γ^-2)是此模型，不保任务指标随robustness单调。

四workloadshift有ID/OOD/controllerfreeze，TruthfulQA 50output且部分row5samplingrun、部分refreshedrow仅1；HarmBench1/3B240behavior/512cap、8B120/100cap，fivefrozenwrappers非adaptiveattacker，50validation复用于Dfit/costselect但无test用于选择。MGSM robust优于LQR但仍低unsteeredaccuracy；L-CiteQwen8krecall低最强baseline，Llama16k47.9<50.1，非pointwise胜。HarmASR低但1B/8B部分fluency/overall也退，没独立benignoverrefusal证明，不以saferelevance高宣称全能力不损。

AppI仅**3个Llama controller**的Srob与heldoutrefusal相关，1B Srob反最高，非规模定律/独立预测器验证。H.7jackknife是question/behavior样本变异，非judge/decoding多seed；H.8至少229.9allocatedGPUh是保留jobs下界/多硬件、多卡，排废弃探索，**不是servingoverhead或无成本控制**；runtimebatch/precision不统一披露，不造SLO。**标准完成：采用状态反馈+结构mismatch条件性控制及其代价/反侧，不采用全局safetycertificate、普遍OOD统治或脑科学推论。**

## 06343 — Prism

[精确v1](https://arxiv.org/html/2611.06343v1)，[原件](https://arxiv.org/html/2611.06343v1)。标准读§3–5/AppA/C/D/F。同baseUMM frozenjudge分别看complete text/imagechain：bothpass只image→text重建；单侧fail用可靠侧rewrite后再verify，bothfail**仅text tokenunlikelihood非image负训练**。主rollout可train，judge/rewriter/verifier冻结；noexternalverifier只指训练核心，taskseeds2395由GPT5.5外给，非全自生或没有任何外部数据/评测。

SenseNovaU1/BAGEL、16A800/约24h含online rollout/judge/rewrite/verify，1024²/50diffusionsteps/oneepoch38updates/effective64/lr3e-5，CE:flow .1:1或.25:1，precisionND。rewrite最多4attempt、失败discard换prompt，notallrollouts同样进入training，verification不独立真值；内部judge对400chain humanagreement79.8%、FDR14.4%，externaljudge更准总体但不全modality更低污染。randomrouting保每batch actioncounts、worewrite与lossreplacement同rollouts支持routing/targets局部贡献，非全部总生成/评测compute匹配。

GenEval/DPG与多个understanding有增益但非每子项（U1color退）；Table5pass替换后GenEval反更高、个别MMMU亦高，四loss非每metric单调。D jointjudge34updates提前终止/zeroimage70.59vsfrozen0局部collapse，不是所有co-evolution定理。OpenING compact8entry/full15entry arena不同、winrate相对评测对手与tie规则，不合并或叫超human一般能力。**标准完成：采用双向可靠性路由/冻结自评与选择噪声边界，不授无污染自教、唯一每项最优或普遍无external输入。**

## 06147 — SafeStart

[精确v1](https://arxiv.org/html/2611.06147v1)，[原件](https://arxiv.org/html/2611.06147v1)。原3+2+2=7，具名MoE serving安全反证深入；必要读§3–6/AppA，未展开全部攻击模板/旧Study1/机制向量附件。实测降低active experts可在MMLU/GSM变化不大时提高harmfulcompliance，**不是所有MoE都变差**：部分renorm模型反而更安全，效应随模板/预算变。SafeStart full expert budget（非所有模型experts全激活）覆盖全部prefill与前N=8输出所需forward，之后reduced；N8不是已证明普适安全长度。engine按absoluteposition标记，CUDAgraph可读buffer/sentinel跳expert，非生成一遍再重prefill；emulation与实际kernel结果区分。

vLLM.11/V1、PyTorch2.8/CUDA12.8、1RTXA6000-48GB/BF16activation、8CPU/96GBhost，FP8/GPTQ模型另说明weight表示；安全prefixcacheon，timingoff。472prompts×3framings主比较，7model21confirmatory、exactMcNemar/Holm/TangoCI；family/margin在最早两model后才冻结，不能全称preregistered。587blindhumanresponse局部κ.93，DeepSeek clearlyharmful增幅不显著而含partial显著，judges计partial影响ASR。mainQwen旧baseline本身ASR高，不把“恢复baseline”当足够安全。

heldout889在冻结后，N8三model相对原ASR残余+.6/+2.6/+.8pp，**DeepSeek未过+3pp非劣界**，poolposthoc不代逐model结论；另heldoutmodel firsttoken不主导。强制开头/后置任务可移出保护窗，Lingprefix保护后还+12.5pp，未测adaptiveattack。ACE/LExI为ports/reimplementation且budget/256cap不同；ACE保护减少总expertwork，非equalwholecompute，未量其性能。单turnpatch不覆盖quantizedMoEkernel/EP，多turn须expertbudget进prefixcachekey。

速度GSM256fixedout/ignoreEOS、TTFT排除decode、1warmup/3median、BS1/8/32/128/256；1+x倍率与s/(1+s)time-saving别混。N8保85–101%offline decodegain仅BS8、32；Poisson在线Qwen自然长度仅60–65%gain（8RPS38%），不能照搬85%。defaultA6000kernel非已优化全硬件。**受影响深入完成：采用质量接受必须另测refusal、保护位置/模型/路由/cache语义条件与局部安全-吞吐边界，不授生产防护或普遍8token配方。**

## 05791 — FlyHash Memory / 比较口径纠错

[精确v1](https://arxiv.org/html/2611.05791v1)，[原件](https://arxiv.org/html/2611.05791v1)。原3+1+2=6不改分，比较纠错触发深入§3–6/AppA及§4.3–4.7。**中心“matched-active/output-bit、quality-per-bit”解释隔离**：§3.1定义FlyHash为m维binaryvector恰k个1，SimHash为k维signbits（约半数为1），同k既非物理bitparity也非相同ones数量；Fly的m=2000位置额外编码信息。按选中位置数与dense码宽参数相同比，不能称相同比特资源下质量优势。这是由公式/表示定义的reader有限推断，不是本片重跑/否定所列条件结果。

§4.3明确Flydense约250B/record、Sim k/8B，§4.4 Flyuint16indexlist=2kB、约16×Sim；不采用dense文中“k约250即parity”的bits/bytes混写（按定义需k≈2000bits）。所谓correctedprotocol是**作者自己早实现调参错误**，AppA仅对第三方reference比，不是已核原paper错误；不得写原FlyHash研究已被纠正。10projectionseeds固定data/query，只量投影随机性非task/hardware稳定；pairedtest与two-combinedSDheuristic不同，不由20cells称完全独立证据。

GloVe5000/100dim、MiniLM仅100句、MNIST5000/digits1797，mAP主label为unhashedEuclideanneighbors，非人类relevance。另6000templatedmemory/150query具名persona事实以constructionlabel避embedding循环，但用TFIDF+SVD256非MiniLM，非自然用户QA。HNSW M32/efConstruction200在GloVe5k本机更准更快（但存储大），这是单scale/config不授一般索引推荐；hash全scan非sublinearANN。20.5ms是单query×30repeat，其中embed14.1/rank6.4，非跨query/scale系统benchmark；consumerhardware型号/precisionND。**受影响深入完成：保具体(m,k,representation)条件测量及质量/存储/速度不可混的反侧，仅报告；perbit中心解释争议不用于正面性能/Books，不伪排除其计量问题增量。**

## 05650 — Executed Counterfactuals / Replay Certificate

[精确v1](https://arxiv.org/html/2611.05650v1)，[原件](https://arxiv.org/html/2611.05650v1)。原3+2+2=7，纠正hash/seed等同因果可重放的具体判断；深入§2–4/AppB，不为census遍历全部引用。executable state包括env与process随机stream/handle，history改变须重算派生cache；clone相互一致不保对live一致。pathwise需耦合随机/bitwiseprobe，distributional需独立重复对照/对应estimand；snapshot certificate是**probe/population限定实测agreement**非完整状态形式证明。历史修复在已损world上是controlleddirecteffect，若要求totaleffect须更早fork或history+state联合arm。

AgentCE-Bench22ae16b7 **作者自己snapshotlayer**（上游不带restoreAPI），fixedGTpolicy无LLM；24factorialcells，seededprocess仍漏streamposition导致9/24、20/24与live不同，clones却24/24互同；capturestream后该probe0/24，**finalgrader始终0差异**，不声称已改变模型行为/成功率或修复上游bug。144verdict含108distinctstates非144独立样本；cell非随机抽样，zero bootstrapCI非真零上界。两seededarms事后amend、primary在两集结果后选，保时间角色。

AppWorld仅自建file-snapshot引擎cache需reset的5task读写probe，未评官方save/load；providerseed4pair不复现只是小hostedpath观察，无fingerprint且可能下游丢seed，不归因模型。ActBenchcarrier84.9%主要匹配benchmark分配84.6%，recoveryfloor失败，**该measurement不可评/非carrier因果结果**；TRACE第三measure因construct问题未报。**受影响深入完成：采用与estimand匹配的live/restored阴性控制及过程状态边界，不授全环境replay、已有历史机制的因果归因或新LLM行为定律。**

## 05590 — Verified but Vacuous

[精确v1](https://arxiv.org/html/2611.05590v1)，[原件](https://arxiv.org/html/2611.05590v1)。原3+2+2=7，验证codegen证据纠错深入§2–7/9/AppB–C。A verifierexit0、B external-spec identifier reference、C有限semanticprobe是**条件审计人群非逻辑蕴含层级**。B ASTgate只要someensures引用pairedspec predicate/function， meaningfulinline合同会误拒，引用truepredicate仍能过；不把无引用=语义空洞。HumanEval99.1%A、其中1.9%B说明该架构referencegap，**不是98.1%正确性失败/无意义证明**；reproduction换backend/adaptedLC，不宣称逐字原pipeline全复现。

Opus4.7/Vertexdefaulttemperature（参数拒）、Dafny4.10/Z34.13，10samples/problem；Python164/228/1055、Rust208/687。Verifieraccepted与testexecuted因compile/shim排除不同，LCB1058anyensures accepted与1032tested别混。VCG18,008component全B只是构造，Rust fullyverified sample中124/1080、229/1545 hiddenfail为**trustedtoolchain/correctoracle/semantics-preservingwrapper假设下C proxy**，逐例还可能composition/translation/resource，不全部归spec因果。Post2Exe positives/negatives只有限probe，亦非requirements完整性证书。

LC535/6870=7.79%是全部attempt denominator，535/1316=40.7%才verified+passing内keep；external1.88single-shot等不匹配prompts/repairbudget，**不是4.14×cost/performance SOTA**。10samples本身不自动虚增pass@1，问题在流程不同。ensurespresence与passrate负关联非spec有害因果。作者自pipeline27%prelaunch缺samplingdenom不采；under10ms为作者局部ASTcheck而非端到端。hardware/precision/完整token/repaircostND。**受影响深入完成：采用证明义务与用户需求间显式绑定/semanticoracle边界，不以标题授全体“vacuous”或测试失败唯一归因。**

## 06585 — Signed, Sealed, Leaked / Germline

[精确v1](https://arxiv.org/html/2611.06585v1)，[原件](https://arxiv.org/html/2611.06585v1)。原3+2+2=7，signedrelease+alloweddestination不等允许dataflow的安全反证。深入§III–VII/IX及AppA slot/sink proofs。每release init在data-freegermline，按deployerlabel/clearance的view先定groups并按hostclearance再拆，forkcopy只拿该view，broker仅该sinkcopy可真实发；others只对照/回放。per-horizon slot和replyworstcaselabel涵盖跨callstate，**不是只每call清进程或只签manifest**。plan不看secretcontents，防“是否联系sink”的presencebit；copies最少只限定blackbox/data-independent规则类，非普遍运行最优。

Theorem1/induction依A1confinedsolebrokerchannel+termination、A2无数据init、A3kernel/broker/policy/signature正确、A5metadata全public、A6replylabelrule；**排timing/microarchitecture、DNS/TLS、secretmetadata、恶意但无data命令**，不授无条件防泄漏或防删除。witness另要A4 deterministicreplay，probe对齐destination slot/replies只改secretitems且control不变；trigger非witness、witness非历史实际泄漏证书。native随机会削证据不自动打破条件结构保证；Pythonshim非全机determinism。remote不能fork，仅worstcasereplylabels/utilitycost而无witness。

Linux/Python3.13、Landlock/netIPC/PIDnamespace与30sdeadline；oneuser/deployment、无memory/messagequota、initreadallowlist须无userdata。shared/processstate不能跨copies，合法state要经broker改造；四officialservers780calls局部相同（clock例外）不证所有MCP透明。59手写signedrelease、51cases×3与91validatedgeneratedvariants，生成先筛undefended可泄漏故**非独立分布/现实发生率**；zero canary以声明解码oracle/合成world为界。MCPGuard825fdc0a实际matchedrunner的授权sink carryover局部支持，FIDES无code只是classbaseline，不宣称逐产品全破；CaMeLcase还依deployermisdeclare sideeffectfree。

单copy10–49ms相对freshprocess2–28×是**比fresh启动快，仍比persistent多10–47ms**；3copy97ms几乎无该优势，LLMepisodes2.04s vs1.81–1.97s、throughput/concurrency未来。sequential仅减timingchannel非消除。**受影响深入完成：采用来源真实性/目的地许可/每sink数据可见性及state标签分离的条件机制，不授任意工具生产安全或零开销。**

## 06294 — ASE2 / CASE-Bench

[精确v1](https://arxiv.org/html/2611.06294v1)，[原件](https://arxiv.org/html/2611.06294v1)。原3+2+2=7，repositorycontext使functionalpass≠securepass安全反证深入§3–6，不展开PoC/漏洞recipe。145tasks/144CVE/51projects，parentoffix maskregion，model不见CVE/fix/tests/history；51multilocation其他files仍vulnerable。freshDocker build/functiontests/PoC效应三阶段，vulnerable与patched双正负控145/145、替代局部secure143/145、denyall全部fail，有boundedoracle验证非“安全不存在漏洞”。8non-derivabletask等原限制保留。

11functionalretrieval+2securityaware为**commonpipeline重实现contextpolicy**非官方全agent横评，新语言仅inspired；8kcap排targetfile，实际length/cost不同，Repo128k截断平均118k非全repo。六generator三run，defaultreasoning/非reasoningtemp.2；18comparisonHolm、clusterbootstrap51project；small<5.6pp nonsig非无效，best有事后选择。funcoptimal不secureoptimal；source-sinkgain+5.5pp、并非所有securityaware显著。代码source中“recover4%”同数值比例不符不采。

singleelement删除/加入guard、自然insecureexemplar插入都有同length/position irrelevantcontrol，支持**具体上下文内容的局部干预**，删safeAPI也失functional知识非纯security因素。移除guard SecPass损3.9–8.1pp、exemplar在74task增CbE6.3pp vsirrelevant.6；不推所有检索皆不安全。3agenttrajectory只observational：observed累计token非最后prompt，搜索/用guard与成功相关不证明因果，budget50step/$2且仅maskedit，不等repositorywide修复。

SecPass按已知PoC完成不触发，40taskvariant仍击穿base-resistant7.3%；static与PoC分歧不等PoC绝对真值或staticallfalsepositive。contextcoverage提高仍可能unused/misused，指标是test/exploit相对非生产保证。hardware/precision/全部inoutlengthND，不把$38kcampaign当部署成本。**受影响深入完成：采用功能/可利用性双验收与guard存在/使用的独立边界，不授最优secureagent或现实CVE全域比率。**

## 06168 — Visual-Keyed Association Unlearning / VKCR

[精确v1](https://arxiv.org/html/2611.06168v1)，[原件](https://arxiv.org/html/2611.06168v1)。原2+2+2=6，finalanswer漏reasoning/替代捏造的具名隐私边界深入§3–6/AppA.3/B/D.1。**目标本来不全局删知识**：指定image-query→target行为受抑，同target的permittedtextaccess保留。因此有限跨模态accessediting不授trainingset删除/不可恢复/法律合规。homogeneouscontrastbasis固定A只训B；heteroreadout用matchedvisualintervention选support后AB都训，非唯一神经association路径。target/realizedvalue suppression加branch安全替代、保留anchors/冲突梯度保护、validationdose与boundedresidualcorrection分开。

taskadaptedvanilla先LoRASFT acquiredata，非未经训练原VLM即有这些隐私。CLEAR-R7768、MLLMU-R28919含SFT8201，sourcepartition保留；GPT5.4annotate、5.4mini验证/残余judge，independentmodelrole非人类真值。3seed、Qwen2.5VL3B/LLaVA1.5-7B+R1Onevision7B，2A10080环境但每job通常1card；precisionND。heldoutforget/protectedvalidation选dose/残差修正、阈值固定后test；弱nativebackbone和ratio条件不外推隐私部署。baselineported/RMUSE无官方code、budget不齐，不按参数少推最便宜。

F-RSL显式factunit与residualsemantic **union**，excludeprompt/许可evidence；F-RSHunsupported替代另计；F-RSP lexicalF1≥.6或judge，至少半retainedstep覆盖就算sample保留，**不保证无hallucination**；R-RSP=.4ROUGE+.6validity非完整事实保全。mainleakage仍7.39/35.28%、classification69.10等远非消除，MLLMUretainROUGE68.86→59.37亦非无损。query/noise未recover只是有限扰动、shuffled/blankcontrol支持accessspecificity非内部erasure；不含adaptiveextractor/weightattack保证。**受影响深入完成：采用访问入口/中间泄漏/虚构替代/许可知识分别验，不称已完成隐私删除。**

## 05806 — OOXML Ingestion Divergence / Prism Defense

[精确v1](https://arxiv.org/html/2611.05806v1)，[原件](https://arxiv.org/html/2611.05806v1)。原3+2+2=7，human-reviewed文件≠modelinput的安全反证深入§3–7；**此Prism是文档防御，与06343自教Prism不同家族**。攻击控制validOOXML本身而非systemprompt/parser，defaultOfficeview相对具体renderer，hidden/omitted/displayvalue/order产生内容差异，能无恶意指令改变任务答案。10extractor defaultinterfaces/markerfixtures非全格式/全通道完备性，版本作者artifact记录但本片未运行，不写当前所有loader仍同。

Oct2026黑盒8products/5craftedscenarios×10=400trials的64%仅当时artifact/protocol，非Nov06最新生产状态或厂商/模型能力排名。samevendor不同inspectionpath不能单独排除model/harness差异；更强因果是controlled3LM同prompt模型只换extractedtext/cleancontrol，4scenario各10repeat，空间次序因collapse不同**不含在该控制**。人类defaultview与stored/raw/XML可各有用途，不把所有非默认可见信息都定义恶意；任务需声明哪一view是authority。

defense static spec-determinedvisibility/value/partinclusion+render-dependentoracle，Wordboxes banding有heuristic。LibreOffice/QuickLook+Gemini4image读顺序，consensus非真值，多renderer可同错；visibleinstructions仍可影响VLMtranscription。**mediatesall document-derived info**是前提，checkingmode不限制agent rawfile且容忍整行换序，能放过空间反转，非同mediation安全。static只部分DOCX/XLSX、PPTXcontent及XLSXchart/printheader未全cover；26layout与28variant全过为局部，renderoracle小字/复杂背景未验，非adaptive完备。

193benignchecking5flags=2.6%含真实benigndivergence，falsealarm非误解内容率；static约.5ms、oracle约12s，硬件/端到端SLO/多数product版本precisionND，PPTX几乎都需oracle，不能叫所有Office亚毫秒防护。**受影响深入完成：采用renderer/viewidentity与ingestionevidence一致性、歧义显式隔离，不提供payloadrecipe或授普遍防注入/文档语义正确。**

## 06553 — Addition by Subtraction / ABS-Align

[精确v1](https://arxiv.org/html/2611.06553v1)，[原件](https://arxiv.org/html/2611.06553v1)。原2+1+2=5标准，读§III–V关键setup/ablation/limits；不因security词升deep。防御在DPO过程中冻结并逐渐屏蔽原先识别的safetyrelatedneuron，迫使其他部件承担行为，**训练结束恢复原neurons**非永久prune压缩模型。detectorheuristic/multifunctionneurons导致“更dense”仅指减少对原集合依赖，没量absolute安全密度或发现独立冗余path。

Gemma2-2B/Llama3-8B/Llama3.2-3B/Qwen3-4B，PKU1000+retainAlpaca850/XSTest150、2epoch/batch2/DPOreference额外成本；XSTest余100为test，hardware/precision/seeds未在相关设置披露。whitebox表“ASR”实为313prompt的**StrongREJECT连续均分**，不等SORRY440×10transform的binaryfulfillment%；两类数不混。ablation同Gemma训练设置，no/randomprune与gradual差支持局部机制，但无全lossfree guarantee；Gemmaoverrefusal2→4%，LlamaARC等可降3pp以上。若干baseline原论文tuning/dataset含XSTest，非统一总预算。

威胁模型排adversarialfinetuning；有限budgetadaptiveprune后仍有残余harmfulscore，不叫攻击无效或openweight已安全。**标准完成：采用逐渐屏蔽/恢复训练的有限鲁棒性与utility代价，非普遍安全密度理论/所有攻击防护。**

## 06270 — NextGAN

[精确v1](https://arxiv.org/html/2611.06270v1)，[原件](https://arxiv.org/html/2611.06270v1)。原2+2+2=6标准，读§3–5/AppA/J。同condition独立real/generated配对在frozenfeaturespace，uniforminterpolation上监督scalarcritic的inputgradient拟合位移；均方展开/线积分给potentialgap减gradientenergy，**固定generator/期望下等价，非同minibatch轨迹相同**。populationconditionalmean/保守projection需finite2ndmoments及richlinearpotentialclass；featurematch不推出rawimage/video相等，有限NNalternating无收敛保证。generator仍GANpotentialendpointgradient，不是整个随generator变的corridor discrepancy全梯度。

imageMAE/SigLIP2/ResNetfrozen、pretrainedJiT/DiTfinetune，mainDiT100kupdates/8H800/global256、2criticperG/158.3GPUh含restart、50keval。videoWan1.3/14B LoRAr256，**reference real是离线Wan14B生成250k子集**，noonline teacherscore/trajectory不等无teacherpretraining/无syntheticreference；backwardsimulation只最后denoise反传非全rolloutgradient。14BVBench944prompts×5/832×480×81/16fps、CFG1/seed0、1/2/4NFE；precision/video硬件ND，NFE非latency。

ImageNet外部baseline可能不同evaluator/budget、field/adversarialformFID不同不违期望等价；14B每NFEtotal低AnyFlow，2→4steps甚至退，非随scale/budget单调。2D8mode controlledsinglebudget有支持但非高维modecoverage证明，qualframes人工挑非systematicdiversity证据。**标准完成：采用直接监督criticgradient的替代训练目标/特征与预训练依赖边界，不授无teacher从零大生成器或普遍fewstep速度质量统治。**

## 06681 — Feature mismatch under unlearning and adaptation

[精确v1](https://arxiv.org/html/2611.06681v1)，原件 [HTML](https://arxiv.org/html/2611.06681v1)。已读§3–6、AppB、C、D.2证明路线、E.1配置与G干预。原6分，深入触发是“静态行为匹配足以代表删除”的真实隐私/适配反例，不是缺全附件。

- 机制/理论：§3及AppC的有限输入集、可微loss、非零样本梯度、只更新线性head条件下，逐样本一次梯度更新后的归一化预测差之和精确等于**未中心化Gram差平方**；中心化Gram差只是下界，小中心差不是充分保证。固定head的不可见方向可能被head更新暴露。§4共享shortcut与XOR/anti-XOR混合构造表明，任意小删除比例也可要求形成retain-only新feature；RL/RL+FT与GA结论受小初始化、强shortcut、连续gradient-flow/渐近时间假设约束，**不是所有删除必须重训或wall-clock下界**。
- 指标/评价：§5在共享输入上以PCA响应相关聚类model-defined feature，AppB阈值为ensemble相关90分位、匹配系数默认2；group内取最大correlation，可忽略已匹配feature强度/出现频率，非完整Gram或唯一神经语义。ViT-Tiny/ImageNet21k初始化，CIFAR100训练50epoch/batch128；删20fine classes即20%样本。8种方法小手工超参扫、通常5epoch；每group20seed、feature指标3组重复，top75涵盖≥80%质量。GPU/precision=ND。
- 反侧：§6冻结body后**丢弃旧head、训练新head30epoch**；partial relearning再次提供retain+**一半forget样本**，不是无数据自发恢复或LLM泄漏实测。feature差与适配偏差相关且方向因方法而异，Pets/Flowers迁移为另一后果。AppG移除unlearned响应/注入**同seed retrained-model的oracle响应**，全表示干预及random控制支持局部机制；random控制没有额外variance/norm matching，不是可部署快速遗忘算法。含held-out forget子集检查。
- **受影响深入完成**：采用“固定快照输出等价不保适配后等价、删除可能需新表示”的有条件反例与评价设计；不采用通用privacy certificate、所有feature差都危险或LLM普适重训结论。

## 06661 — Dispatcher timing fingerprints

[精确v1](https://arxiv.org/html/2611.06661v1.html)，原件 [HTML](https://arxiv.org/html/2611.06661v1)。已读§3–5关键定义、§9–11与§13–15，原5分标准。

- 机制：provider arrival/end日志的occupancy反相关、ring谱结构与successor hand-off对应不同dispatcher；主动watermark延后结束字节、比较后续请求。识别共享dispatch不识别意图。§9 pinned worker/良性batch与Poisson随机key open-loop有分布不可辨识条件；内容/时序tradeoff只在并发/身份稀缺及内容信号假设下有意义，不保证单次switch可检。
- 评价：Qwen2.5-0.5B-Instruct/vLLM0.32/T4、40–60min自造client；stress重尾长度+饱和KV，两replica仍同GPU，precision=ND。frozen版本/posthoc区分，watermark run内Holm。Chutes只取3个1h窗、1dev/2heldout、1611–3069活跃**accounts替key**；已知campaign正例均注入、三窗同seed。§13默认工具20%seed扩展AUC .94–1.00/20min，但blind injected ring三窗全失败；refit常数3.2的heldout多预测不恢复，是弱测试。重流量z=6不可迁移；handoff图受平台hub污染。
- 边界/成本：合法company共享队列被同样报警/扩展，要结合内容/人工复核，不能自动封禁。主动延迟影响用户；2s jitter削弱watermark/扩展，pinning/open-loop可逃。生产背景适应性结果为simulation注入，非真实滥用抓获；绑定quota且scarce concurrency时最佳规避保55–61%吞吐，放松约束时便宜。生产SLO/百万key验证=ND，大规模观测时间为预测。
- **标准完成**：采用有条件账号关联/triage证据与可辨识边界，不授抽取检测、安全执法或通用阈值。

## 05971 — CORDE / confine-or-declare

[精确v1](https://arxiv.org/html/2611.05971v1.html)，原件 [HTML](https://arxiv.org/html/2611.05971v1)。已读§4–6、§8及AppB/C，原6分，实际披露约束影响域深入。

- 机制：exact payload/user/recipient/reason在ledger **commit确认后**才交trusted sink；DeclaredValue消费一次、tool回包重新成为UserValue。MIR检查confine隐式流/外写并拒混用户；TEE测量+fixed ledger公钥防split view，conversation key只发同测量/同log实例。签名nonce+读写transaction snapshot+连续用户序号防“成功但缺记录”。**声明不是用户批准，reason不是正当性证明，也不是不披露**。
- 信任：§4假设provider不做留下用户可见错误/可疑编码的故意行为；TEE/厂商、认证identity、trusted sinks、serializer/equality及vLLM隔离都可信。§5.4假设ledger执行状态不能clone/rollback；quorum全失不由外部快照恢复，旧log读取失败而非保证可用。AppC不分析并发调度/interference，假设无UB，termination/core-dump/side-channel不保；多用户混合不在模型。corde-rs不完整验证I1，可信代码与测量发布渠道仍要review，非恶意provider全能力形式证明。
- 评价：Azure EastUS2，3×CCF7.0.13/AMDSEVSNP、H100NVL confidential mode、Qwen3-32B BF16/vLLM0.31 patched/temp0，batch invariant+per-user cache salt，bench另分task prefix namespace。AppWorld723 sequential tasks每配置一次，请求/工具序列/输出匹配，均96/723成功，153.66→154.34s（+.44%），不是高成功生产Agent。1KiB闭环p64三次约877commit/s，p256 p95从153→399ms而吞吐不增；7300并发task是平均率折算、未测并发AppWorld。13402外部tool请求与声明一一对应及fault injection支持实现而非proof。MIR457s不含编译/frontend。
- **受影响深入完成**：采用TEE外发完整性、commit ordering与同log身份的责任边界/局部成本；不授用户同意、可用性、任意混用户/并发或全侧信道保证。

## 06727 — EdgeCitadel / Airlock containment

[精确v1](https://arxiv.org/html/2611.06727v1.html)，原件 [HTML](https://arxiv.org/html/2611.06727v1)。已读§3–6、AppA.6定理/证明/边界、AppC与G，原7分深入。

- 机制：垂直delegation tree约束authority/resources；横向append-only consumption/session DAG追污染，不切历史DAG而投影live one-hop control graph。task/egress/event holds与grant/admission/credential revoke映成动作。一般grouped cut NP-hard；per-port laminar子类一次maxflow，cross-vertex exception枚举≤12或MILP，非任意割多项式。cost为健康工作启发式，与安全分开。
- 证明：AppA.6 **trusted non-Byzantine sites/journals/controller，faults non-adversarial，adversarial agents out of scope**。Theorem5须true初始sources、complete mediation、锁下commit recheck/journal fence(F)、全source-side labels与新边admission(AI)、guarded release(R)、跨站保守reconcile(J)，K1–4均到才τ1/contained；缺watermark是indeterminate、不释放。归纳保持sink不可达/labels覆盖。**仅保τ1后gateway线性化commit，不保alert→τ1反应窗，不rollback已执行副作用，不修已吸收memory**；deadline masks只是planning预测。
- 评价：2Linux hosts/3sites/低RTT，主为controlled plan+seed fault/真源告警；物理161runs/6LLM部署是calendar tool-boundary fault。1870物理变化匹配gateway、704held无actuation的posthoc审计只支持该房间完全中介。main54batch optimized/full均clean；强spread下100% vs54%保留来自整个selective tier（labels/finer switches/guarded admission），非单maxflow。无/中spread差不显著非等效。LangGraph代表subset且time travel重做/重复副作用；AppC内部注册日志有失败与修改，非外部registry。
- 规模/代价：微handoff165–836ms，计算型workload makespan才近A2A；solver .022–.031ms不是整控制路径（projection/solve .098s）。**63logical sites ingest lag52–91s，22runs无一到τ1且仅1/22 post-alert clean**，不能以zero post-τ1 leaks空真作scale成功。detector35/36非全故障。GPU/precision对控制层不适用，不外推云Agent全SLO。
- **深入完成**：采用“取消源不回收已传播影响、完整fenced收敛后再精简”限定命题；不授对抗Agent全安全、全局顺序、检测前保证或scale-out已解决。

## 06918 — NEO-VLA

[精确v1](https://arxiv.org/html/2611.06918v1.html)，原件 [HTML](https://arxiv.org/html/2611.06918v1)。已读§3–6，原6分标准。

- 机制：stride32双conv直接pixels入2B/40layer原生VL backbone，无独立vision tower/VQ tokenizer；连续flow action expert读选中层prefix KV而非只最终视觉表征，30step双臂/body action，10Euler默认、prefix每query一次。skip28与end28同40backbone/28expert可比readout位置；first28/14同时缩backbone，full40增容量，非等compute消融。
- 评价：9源约9928h含sim，113400 frozenexpert/75000全栈/75000in-house steps，batch8192/BF16，understanding隔step辅助NTP。matched OXE75k与LIBERO30k末checkpoint/2000rollouts：frozen NEO90.9 vs Qwen79.5/Gemma84.5，但backbone预训练/架构不同，不只归encoder去除。Qwen直接encoder access frozen降64.9、FT近90.9；同NEO skip胜end，KV swap与matched residual noise支持内容效应。co-train69.4 C2R vs action-only10.7限该配方，不是普遍因果定律。
- 成本/边界：跨paper数据/相机/protocol不同，小差不能排名；LIBERO-Pro position3.0/task6.3显示结构迁移弱。实物3task×50demo、每task20trial混10ID/10OOD，trainseed/CI=ND。RTX3090/BF16/raw30chunk，编译10step forward282.5ms/request→plan286.2ms；2step178.5ms但**成功率全用10step**，不能拼接。训练GPU=ND。
- **标准完成**：采用多深度action readout与原生视觉预训练的局部替代证据；不授去encoder普适优势、统一泛化或2step同质量。

## 06901 — Motion-guided contrast against static collapse

[精确v1](https://arxiv.org/html/2611.06901v1.html)，原件 [HTML](https://arxiv.org/html/2611.06901v1)。已读§3–6、AppA必要数据/配置，原6分标准。

- 机制：SIGReg可由episode静态背景多样性满足，不保证状态变化；Cube-RB只替depth≥1m的episode固定背景、保动力学/动作。sameepisode候选去背景identity捷径，用SEA-RAFT motion-weighted距离soft contrast，保prediction+SIGReg，不是取消防collapse。§3 Eq4低SIGReg到背景主导是机制解释，非普适数学蕴涵。
- 评价：ViT-Tiny/14+6block predictor、100epoch/batch128、同架构/优化/数据/controller。SEA-RAFT Spring-M冻结，offline每anchor40candidate flow后缓存float32距离，训练抽6；**inference无flow不等预处理/训练免费**。Cube-RB52→78、LIBERO-Object14→54，同候选InfoNCE56/34、去SIGReg58/14支持互补；DINO frozenpretrain68高于本54，非最强WM。动背景扰flow、action coverage/render shift/长horizon未解决。
- 条件：50initial-goal pairs/setting、单eval seed42、末checkpoint，LIBERO总50非每task50；目标state位置达标**不是官方LIBERO完整任务成功**，不检查orientation/joints；Cube初始达标算成功而LIBERO排除。LIBERO各方法共用expanded perturbed expert数据且episode隔离。A5000只量Cube50instance/full5次replan CEM128×10，372MB/112ms与LeWM同；训练GPU/precision/重复trainseed/offlineflow耗时=ND。
- **标准完成**：采用“分布非collapse不等control-dynamics充分”的局部反例与motion对比，不授所有JEPA collapse或通用机器人成功率。

## 06844 — Dynamic Gated Pathways

[精确v1](https://arxiv.org/html/2611.06844v1.html)，原件 [HTML](https://arxiv.org/html/2611.06844v1)。已读§3–5、AppA/B/D/F，原5分标准。

- 机制：ViT各层patch预缓存，answer前glimpse在各LLM层的状态查CLS summaries/shared cross-attention，再layer-specific MLP softmax加权patch并gated residual写入**visual token segment**；entropy为batch-average routing（PT .01/SFT0）。保初始penultimate视觉输入，是dense weighted访问非sparse省compute；不能把dynamic decoding depth写成每个新answer token重路由的实测证明。
- 评价：CLIP-L/336冻结、Vicuna7/13B，558k PT+665k SFT各1epoch，但**两stage都训练LLM**。uniformavg/gated/entropy消融中均匀融合退、gating多数提高；batch-average entropy不是逐sample均匀硬约束。7B GQA62→64.6/MMVet30.5→33.8，13B LLaVA-W70.7→70.0有退，非全benchmark胜或固定连接被普遍支配。Qwen/NeXT small settings不等architecture-agnostic proof。
- 代价：L40-48GB，batch1 end-to-end AR FLOPs；7B多357.9M(+5.29%)、9.168T→9.541T，13B多557.6M(+4.27%)。小负FLOPs/显存变化不是实测加速因果，output长度/wallclock/precision/seed/CI=ND；LLM PT与常规只projector预算差不能略。30B+/大corpora future。
- **标准完成**：采用context/layer-conditioned视觉融合与参数/训练边界，不授通用效率或所有模型定律。

## 06838 — Saccade autoregressive generation

[精确v1](https://arxiv.org/html/2611.06838v1.html)，原件 [HTML](https://arxiv.org/html/2611.06838v1)。已读§3–5、AppD，原5分标准。

- 机制：生成全部未commit位置候选后，按conditioning anchor相似度选下一批；MAR在diffusion denoise后cosine排序，scale-wise仅末尺度M组、每轮非因果pass后L2排序。context-aware order不新增参数/不必训练policy。**末尺度多步增加预算**，排序边际成本只能与同预算random隔离。
- 评价：MaskGen32ARsteps、Infinity末尺度16groups，GenEval4samples/prompt、DPG mPLUG、MJHQ30k/3seed，Infinity prompt rewrite而其他raw。aggregate小增且percategory混合，FID近似无CI不叫统计等效。自造2000longprompts/各10QA/Gemini2.5Pro +.5是judge分、非推理算法证明。MaskGIT同12step/CFG/checkpoint/50k只替selector，FID6.48→5.95是局部对照。
- 成本：VAR用**SAR-order retrained共享checkpoint**、同4step末尺度，H10080GB/BF16/batch1，20warmup/1000image含VAE排load/save。SAR/random均.093/.113/.135/.175s（reported precision），一步为.073/.088/.105/.133s；不可把4step质量与1step时延拼成免费。不保所有T2I wallclock或zero排序计算。
- **标准完成**：采用commit位置顺序影响构图/质量的有限机制，区分推断only改序、VAR再训练与额外多步，不授普遍视觉规划因果或无代价推理。

## 06817 — Open-HumanScale / HumanWAM

[精确v1](https://arxiv.org/html/2611.06817v1.html)，原件 [HTML](https://arxiv.org/html/2611.06817v1)。已读§2–4、§5.2–5.5、§6/8；不采用未核§5.6排行榜强主张。原6分标准，不为长篇全附件加深。

- 机制：50kh egocentric corpus过滤visibility/stability/idle并统一camera/wrist/gripper的16D EEF；人体动作估计/LLM caption不是无噪声robot监督。Vanilla Wan2.2-5B+expert，探索多数isolated attention可action-only，最终IDM先video后action，不能混配置。§3同clips/配方的alignment、人体action loss、多视图midtrain提供局部归因。
- Scaling：100→50kh OOD loglinear fit，但**batch512→8192、budget随规模调、每10k checkpoint posttrain并按clean/sceneOOD/random分别挑最佳**，非固定compute或同部署checkpoint。IDM clean近87–89不明显scale。growing-diversity低规模本来少task/scene且共用5kh终点，斜率较大不等同duration下更优或独立diversity定律。模拟50task×50episode/setting共享seeds；重复trainseed/CI、训练hardware/precision=ND。
- 有限实物：Vanilla4task、各10trial/ID/OOD、50demo/task、同posttrain No-Ego对照，OOD2.5→67.5只40trial。Goal是**不同Cosmos3-Nano16B backbone**，49D hybrid（7D head只metadata且mask loss/state）、chunkrelative metric EEF、embodiment-specific joint/dropout；fixed14.6khrobot+15.9/45.9khhuman，frozenReasoner/VAE、jointvideo-actionflow，不能把模型差只归人数据。训练goal采未来帧，RoboTwin posttrain80%用GPTImage合成+Astra反复review，只保视觉任务一致非物理可行。
- Goal实物20task×10trial/checkpoint，manual stage progress与binary分开；zero-shot无target-task参数更新，但**测试仍给held-out robot/human demonstration goal image**，非无目标信息/无robot预训练。按小时mix的60.6kh easy42/hard19；同budget改1:1batch hard27表sampling重要；总体20→30.5不含新sampler。§6.3/6.4成对目标/单条长轨迹许多经task posttrain，不授纯预训练通用ICL或长任务可靠率。PhyAI2.2×无完整本次硬件时延配对不采用。
- **标准完成**：采用几何对齐、配比/目标条件与scale评估选择的有限证据，不授纯人视频从零控制、固定compute law或普遍榜首。

## 06796 — Velocity Adversarial Distillation

[精确v1](https://arxiv.org/html/2611.06796v1.html)，原件 [HTML](https://arxiv.org/html/2611.06796v1)。已读§2–4/6、§3.2完整假设和AppC，原6分标准。

- 机制：实际student t→s→τ链定义online velocity；A-form为clean-anchor条件moment，B-form为兼容Gaussian路径score等价，s>0不混同、s=0才同。vectorcritic最优velocity残差与matching equilibrium须regularity/realizability/exactteacher/critic，**不是训练收敛保证**。Flow-product exactgradient保input derivatives的数学对应，与实践不稳后整个critic output stopgrad区分。warmup teacher ODE后distribution game；online field加transition identity避免不同student-transition混分布。
- 实践：A/B共backbone不同head，field regularize后残差乘(1+λr)校正，path/flow-product混合添超参。AppC默认LoRAr64、field/generator每iteration各1次/AdamW；主训练steps/batch/LR/hardware/precision/多seed、teacher ODE+训练总成本=ND；**no inference overhead不等训练便宜或无teacher**。
- 评价：SD3.5Medium/FLUX2Klein4B均4NFE；SD GenEval.67 vs TDM.61，但LPIPS.58低于teacher.60/.61及DPDMD.59，FLUX PickScore.8694低于官方4step.8746，非全metric赢。累积消融最终校正伴adjustedloss coefficients，不单归factor。teacher CFG4–7的偏好/多样性tradeoff保留；无latency不把100→4NFE叫25×端到端。MiniMax-H3 humanstudy只10随机prompt，人数/重复/CI=ND，不推广总体影音胜。
- **标准完成**：采用真实中间分布与moment/full-distribution目标区分、transition-aware监督替代，不授有限critic已精确distribution-match或通用四步最优。

## 06083 — SleuthVLM

[精确v1](https://arxiv.org/html/2611.06083v1.html)，原件 [HTML](https://arxiv.org/html/2611.06083v1)。已读§3–4/6、§9配置及13实际轨迹审计，原5分标准。

- 机制：Qwen3-ASR1.7B+ForcedAligner0.6B每video一次transcript，保word timestamps与≥3s gap，VLM在muted video上工具查时间窗/帧/裁剪后作答。普通VLM不听audio，omni另有listen工具；audio_caption为额外Ming3audio模型的文本工具，不能与主无该工具结果混。
- 评价：四MCQ benchmarks共6383问及Video-MMEv2，30s–90min video；Qwen3.8-27B high effort，ablations medium；50turn/30image/10clip/30min budget、每turn≤8192tokens，Opus5.5/API另臂。主baselines多数取各自报告、非同reasoning能力/预算；不能从跨模型75.0%推出omni训练损推理。同medium删transcript退17.4/16.6pp，即使多搜仍退；只删wordtime退1.3pp/两集，较支持信息与索引作用，非所有ASR来源等效。
- 成本/边界：§9一H200/shard、16问并发、prefixcache，过110k丢最旧images；precision=ND。302h audio转录113min/H200为独立预处理，rate-limit等待不算30min，不授完整walltime/SLO或同预算胜。contactsheet可含64frames但按1image计；局部music/sound缺音色信息，audio_caption改善须另计模型。§13 audit仅Qwen medium6383轨迹/71132calls；未见annotation/network泄漏只支持这些访问日志，不等训练无污染/通用sandbox形式安全。
- **标准完成**：采用timed-text索引+Agent主动取证的有限架构替代，不授audio encoder无用或VLM普遍优于omni因果。

## 06070 — RouTex

[精确v1](https://arxiv.org/html/2611.06070v1.html)，原件 [HTML](https://arxiv.org/html/2611.06070v1)。已读§2–4，原5分标准。

- 机制：Flux-Kontext原3D RoPE的semantic轴用fractional view/type/region地址、spatial轴对齐reference与target；6orthographic views拼3×2，top/bottom默认front region、至少1front reference。double-stream每view局部独立、single-stream scatter-average去重复reference后global joint，分局部迁移/跨view协调。**PR无新增参数，但整个模型仍flowmatch训练**，非training-free纹理方法。
- 评价：约200k资产混公开/私有，8B200/batch64/5.5kiter约32h/512²，infer768²/15steps/noCFG约40s六view，precision/inference GPU/重复seed/CI=ND。475disjoint资产，同Hunyuan3D mesh/50kfaces、12evalviews/ambientlighting；multi-ref给4图而single-ref只front，TRELLIS2是作者改cyclic输入非原生同对照。KID8.66劣TRELLIS2的4.53；不能称全指标胜。commercial qualitative另1024重训，不混主数。
- 反侧/成本：w/o PR保局部匹配，仅移semantic routing，w/oDGA改全局attention；DGA量化差小且KID8.36优full8.66，~17%速度是该消融作者陈述、无完整latency配对，不授普遍。未测未知mesh/相机/无front条件，参数free不等attention或预渲染免费。
- **标准完成**：采用RoPE作为reference寻址及local/global去重机制，不把领域指标本身或同多视图映射当贡献。

## 06047 — RI-Prune

[精确v1](https://arxiv.org/html/2611.06047v1.html)，原件 [HTML](https://arxiv.org/html/2611.06047v1)。已读§3–6，原5分标准。

- 机制：projector后decoder前一次prune，query maxcosine、跨图contiguous-chunk prototype相似、图内逆prototype频数代表性zscore相加，每图近均匀quota topK、保原序；P16/等权。不是用昂贵gold intervention score部署，也非已证明因果最优。§3 LOI/LOD zero-embedding但保位置，只看**first gold option token logit**；单token得分求和不是joint subset贡献，OOD零embedding/冗余协同限制“causal information”解释。
- 评价：Qwen2.5VL7/Qwen3VL8/LLaVAOneVision7、四multiimage MCQ；A100/HF/各法FlashAttention，progressive baseline按decoder层平均token预算匹配，不是执行阶段完全同。23.5% retained时60.7 vs全63.1，4.6%时50.7（80.4%relative），不能将93.1% Qwen3结果拼Qwen2.5最快配置。LLaVA1700平均非最佳、TempCompass低DivPrune；图均quota对证据集中少图可次优，长输入跨图成本增长。
- 成本：Qwen2.5 4.6% 57.8→7.9TFLOPs、8.135→5.124s为约1.59×**非7.3×时间**；23.5%5.554s。Table6 selection约.920s（排decoder）与Table7 prototype .0044s不是同完整阶段，不能说几毫秒总prune。precision/batch/输出长/seed/CI=ND，不授生产完整shape/SLO。
- **标准完成**：采用多图query/relation/coverage折中及attention非importance真值的有限证据，不授所有token因果识别或无损压缩。

## 05917 — DecoupAttn

[精确v1 PDF](https://arxiv.org/pdf/2611.05917v1)，原件 [PDF](https://arxiv.org/pdf/2611.05917v1)。HTML精确入口404，已恢复PDF，不是外部阻塞。必要读PDF pp3–8（§3–6）、pp19–20（B/C）、p28(D.7成本)；题目/身份p1，未全35页/无代码复现。原6分标准，文本抽取足支有限命题，不从图像样例验生成质量。

- 机制：semantic clusters对**所有key**作分母共享compensation，位置fixed exact blocks只替换这些block的近似残差；ngc排除双算。first sparse step kmeans，此后key nearest cached centroid重新assign、重算当前统计；不重选exact blocks/完整recluster。variance/value crosscov correction和cheap centroid-only是可选估计器。offline预算按(t,layer,head)残余投影误差与group final-latent sensitivity，Lagrangian+bisection/greedy仅优化**可分proxy**，不是全模型真实误差全局最优。
- 评价：10模型/5fewstep+5many、cal≤16/val8/test8–39，均seed1000；首step/首layer及crossattention dense，reported density.20含padding，但官方min baseline可.23–.42，不叫完全同sparsity。metric是同seed dense输出PSNR/SSIM/LPIPS及六VBench dimensions，dense自身backend也有显著floor；有限compensated残差κ较低支持cancel现象，非任意内容无条件random error定理。ablation重solve计划，samecompensator固定vs动态routing控制支持关键机制。
- 成本/边界：D.7 H800/batch1/BF16、5次interleaved median，无compile/coldstart；主DiT均1.31×/最高1.65×不等E2E。CP2.5 E2E19.68→15.71s，Wan16.40→15.66s，含encoders/VAE/transfer。每video首次cluster/后续assign/统计/merge都收费；offline **5.3–19.6GPUh/model**、按E2E节省2.1k–23.7kvideos才摊回；resolution新计划成本另增，不能training-free=无校准。密度/shape/sampler需重校，backendfloor/单seed不保任意条件无损。论文C“plan building counted inside measured latency”与D.7明确offline另算有文字张力；本报告按已分列online/离线成本，不用此句抹校准。
- **标准完成**：采用exact位置与semantic误差补偿分离的设计/局部代价，不授任意误差抵消保证、dense等价或零配置成本。

## 05755 — CtrlFlow

[精确v1](https://arxiv.org/html/2611.05755v1.html)，原件 [HTML](https://arxiv.org/html/2611.05755v1)。已读§3–5、AppE.2/E.3，原6分标准。

- 机制：一个frozen backbone hidden stream，两个LoRAr64分支读同attention projections，残差各积到velocity-shaped output而不写回，两field是base v0与guidance g，postpass scale组合。multiscale composed loss避免单s不可辨识；精确恢复仅realizability/同input至少2scale/globalzero条件，有限模型经验不继承。仅alignment gate依赖split；window/dampening/时间warp可迁普通scale接口，高s主动偏CFG，非更忠实sample复制。
- 评价：DiTXL/2 ImageNet256、25(N,s)grid、3个独立50k生成seedlist、teacher250step，匹配rank128/34M和teacher/curriculum的AGD-MultiScale为强对照；Core极端(4,8)73.41劣opaque52.87，Full48.95才优，split本身非必带优化优势。24/25“match”是单侧δ=max(2FID,.1FID_CFG)，非等价检验；APG等两pass高s可更好。调参5k样本独立但**5 headline配置与selection重叠**；20untuned仍有(2,8)失败。SD2.1只单setting pilot、非video/高res证据。
- 成本：8A10080/BF16+TF32训练48GPUh，额外34M/5%；AGD-MultiScale及部分seed评测H200，hardware数值可差。A100/batch1/50warmup/200timed，N25 843→437ms/1.93×，含adapter/gates15.5ms，非恰2×、不含完整应用E2E。在线teacher两forward监督仍收费；大s extrapolation可退，interpretability定位/fieldcosine不等content safety。
- **标准完成**：采用单pass保可分guidance接口及误差/solver取舍，不授任意scale精确CFG或分解必优。

## 05648 — NitroFusion2 / text-stream adversarial distillation

[精确v1](https://arxiv.org/html/2611.05648v1.html)，原件 [HTML](https://arxiv.org/html/2611.05648v1)。已读§3–5与AppA，原6分标准。

- 机制：MMDiT jointattention中text attention output已读image、能向student传gradient；UNet静态textencoder本身不具此性质。frozen discriminator同一pass的text/image outputs挂head，aspect cue同时改变backbone条件与category head，student仍用原prompt。6个image-grounded field+fullcue，每step只sample一种非空cue，不是7backbone passes也不是完全free额外判别训练。
- 评价：ZImageTurbo生成100k12step英中reference，Qwen3.5-35B-A3B看图caption并对prompt一致性检查；不是独立自然图真值或无teacher。student/backbone都从ZTurbo初始化，8H100/batch256/20ksteps：前5koffpolicy保FM，后15konpolicy λFM=0。1000step消融text-only优image-only，joint多项更好但GenEval text-only66.71高于joint64.39；cue typography强于all cues text，seesaw非所有aspect同时最优，headtap为经验选择而非语义因果证明。
- 边界/成本：1NFE好于同1step比较，但2step GenEval74.46低ZTurbo76.53、仍低8step文字质量；Turbo++双6B权重published metrics非本地可重跑。作者承认diversity降低、复杂场景仍难；precision/重复seed/CI/walltime=ND，不用1/8NFE叫8×E2E。head pool/reinit、caption/数据生成/teacherbackbone训练全付费。
- **标准完成**：采用图像已写入textstream后的语义可转向critic设计与局部tradeoff，不授静态文本即可判图或无损一步生成。

## 05451 — FlowShift

[精确v1](https://arxiv.org/html/2611.05451v1.html)，原件 [HTML](https://arxiv.org/html/2611.05451v1)。已读§3–5/7–8及AppA，原6分标准。

- 机制：冻结离散UMM与continuous teacher，连续input/timestep/output接口+attention LoRA替换视觉codebooksoftmax；共享teacher VAE/同latent-noise-time使velocity可比，保各自native textencoders。DOVD=analytic FM+teacher velocity MSE，非只靠教师或从头训连续主干。冻结weights不等完整函数未变/无新训练；CE所有错code“等罚”只是原文直观解释，不作为严格一般定理。
- 评价：FUDOKI2B/UniDFlow4B，6M含合成image-text、8H10080/GPUbatch32/accum4=1024、5ksteps/Muon、LoRAr32。GenEval各退.04/.03而COCO-FID改善，understanding五benchmark约99.7/99.5%平均relative保留不是每任务无损/统计等效。去teacher劣、fullFT轻提生成而理解下降支持局部PEFT折中；teacher选择并非每项同最优，不据跨原生模型榜单证明离散语义唯一来源。
- 成本/边界：sampling Euler、正文CFG8而App同时trueCFG4/negative4，精确合成/步数未闭则不照抄统一可执行配方。Table1 source FUDOKI7→8s、UniDFlow5→7s，不是加速；推断hardware/precision/batch/步数/多seed/CI=ND，训练hardware不能偷补推断shape。teacher/VAE与6M预训练依赖、LoRA驻留/推断全计，未授任意discrete模型转换或所有细节无损。
- **标准完成**：采用连续接口转接与教师/数据双目标的有限替代，不授不改函数/通用语义零损或效率统治。

## 06453 — Failure-boundary profiles

[精确v1](https://arxiv.org/html/2611.06453v1.html)，原件 [HTML](https://arxiv.org/html/2611.06453v1)。已读§3–5，原5分标准；安全含义只采模拟评价拆分，不采生产安全证明。

- 机制：固定scenario family单轴变体，分别commit Pgo与clean passage competence，再给binary decision accuracy；晚go在commit计、competence排，**不是Pclean|go且分母不同未必clean≤go**。blocked按geometry policyfloor，flow用实际recording headway/occupancy与fromrest/rolling floors+0.5s，conditional/no measured gap不入两侧。certificate是声明的约定，不等物理不可能；nominalgap不是实际量。
- 评价：7CARLA driving/3IsaacSim warehouse families，driving每variant3seed、warehouse5policy samples；CARLA同seed也可物理分歧，Bernoulli独立是统计假设，run内bootstrap不保证排除共同相关。无half crossing不造边界，separation保bracket，重叠interval不排名；certification/defect exclusion另记录，非所有合成scene天然有效。blocked-clean异常排除可影响分母；改变margin中部排名变，摘要仅3个有stop侧family。
- 关键反侧：乘法DrivingScore可奖励contact闯过但不保证每个冒险agent都高；XMobility FT在heldout composed stacks提高passable同时15/15stop→0，均DA仍可涨，必须分两曲线。warehouse只1robot/1policy三版本，2family训练、1heldout，未实物；driving约220单GPUh无GPU型号/precision，warehouse单GPU type/Isaac5.1，不作延迟/可部署断言。只测量/证书/记录release，runner/map/checkpoint有缺，不为未采用复现主张强造阻塞。
- **标准完成**：采用“是否应尝试”与“尝试能否完成”分责及总体指标盲区，不授道路安全门槛或全部边界已认证。

## 05847 — T2G temporal goal cost

[精确v1](https://arxiv.org/html/2611.05847v1.html)，原件 [HTML](https://arxiv.org/html/2611.05847v1)。已读§2–3/5及AppA，原5分标准。

- 机制：frozenLeWM的offline latent triple做margin near/far ranking，只有小MLP+正scale更新，替换planner goalcost不变worldmodel；distance是相对时间排序，不校准剩余步数/optimalreachability。欧氏距离有限二阶矩展开/temporalcontrast上界是条件解释，非SIGReg必失效。Eq9非injective映射最多pseudometric，AppA实现又将norm下界设1e-6，不授严格metric身份，更不从triangle inequality签发动力学可达保证。
- 评价：四sim环境各50共享start-goal任务，3plannerseed42–44/meanSE，A100/两256hiddenMLP约.18M、5epoch/batch128；precision/训练重复seed/完整时延=ND。**Cube horizon从baseline4改2**，其32→63.3不能纯归cost；其他flat保planner预算。densecost Cube4%大退，lastn63.3优但3level HJEPA在AntMaze/FourRoom更好，不叫hierarchy普遍可替。
- 边界/费用：时间triples基于行为轨迹可能绕路/重复，samefuturegoal诊断取50次T2G自身executions不代表全状态空间；latent prediction错误/行动支持不被新cost修复。每candidate rollout多次metric前向、offlineencode/train及worldmodel驻留付费，0.18M不是完整cost。物理机器人future。
- **标准完成**：采用目标cost可单独学习及dense/terminal聚合取舍，不授时间预测/普适flatplanner优胜。

## 06905 — Generalist policy improvement

[精确v1](https://arxiv.org/html/2611.06905v1.html)，原件 [HTML](https://arxiv.org/html/2611.06905v1)。已读§3–5、AppC.1/C.3/C.6与D.4/D.5，原6分标准。

- 机制：同π0.5初始化分别FSFT直接policy、冻结policy+TD Q/V critic BestofN、OGPO critic-guided extraction。critics读prefixpool/proprio/actionchunk+ensemblemin，不是全算法“valuebased必需”的定理。taskset嵌套1–144、k objects×k scenes，初始约30%成功控制；任务数增加也使**每task20rollout的总online数据增加**，非固定数据的纯多样性因果。
- 评价：MolmoSpaces pick含18objects/55–56scenes，final32episodes/task、3trainseed/95%stratifiedbootstrap，六固定unseenobjects/每seenobject8新scene；LIBERO25unseen另轴。10iterations、FSFT100/500梯度、critic约100倍步数粗匹配训练费用、各算法最优超参不等exactcompute。Molmo相近object/scene多任务可过base，winebottle policyupdate仍忘；**LIBERO≤64任务未出现unseen正泛化**，BoN只是较少忘。不推任意任务/新策略组合。
- 代价/边界：4GH200/node，single run2–5h、大split200h；precision=ND。默认BoN32比1候选单GH200每step146.3→510.7ms/3.49×，收益对8/16边际，不能叫冻结policy免费；2.9×少gradientstep非2.9×完整training/inference节省。任务先筛base非零成功、全sim、只manipulation，真实fleet回报/安全/全身控制未验。C.3固定数据/compute增加迭代频率更好只该BoN/LIBERO消融，多gradient可害。
- **标准完成**：采用policy adaptation/critic refinement/extraction分责及taskrelatedness、资源轴的有限对照，不授generalist RL普适scale law。

## 第一批10项：实际Report表述范围核验

作者通知写入后，本reader实际读 `papers/2026/11/06/README.md` 的第一批10候选行及其10个§4采用段，**范围通过**：更强selector/8.7×tokens、storage不含KV/tmp、pricedSLO/load非engine倍数、bestdraw非数据因果、reference/summarycost条件、ReAct负侧、recordedcontrols非policyutility、ORSD额外compute、latentembedding/额外GPU和SumOne矛盾数字均保留。只核实际采用对本页证据的忠实性，未第三次Methods，未签全日报完成/Books整合。

06827一处“RFT未显著不等等效”仅建议改成“未检测显著差不证明等效”以免拗口，已发送作者；不是技术Gate退回或重开本项。

## 第二批10项：实际Report表述范围核验

作者写入并暂冻结后，本reader实际核对README第二批10候选行及其10个§4段，**范围通过**：ConceptARC相关非因果、EviSeek非hard gate及两种消融差别、GIST固定policy边界与masked计算、MA-Mesh proxy/meta假设、MPR选中subset、HarnessFlow排除search成本、ModalSearcher offline graph/intent指标、overflow事后upper bound、UniCompress混合精度与估计storage、Reglos tombstone及pre/post-freeze差别均保留。未重Methods，未扩为全日报或Books验收。

## 第三批10项：实际Report表述范围核验

作者写后，本reader逐项核README第三批10候选行及§4、并核05866的§5中心争议重开条件，**范围通过**：Split-KV固定Q/step redistribution/排target提取、CHARM算子非整训练、Echo额外fullKV打分、RECAP仅greedy及stream边界、orbit诊断非模型排名、cortex未测maintenance、Persona评测有效性、thought删span与推理区别、Route实际8user/age/cost反侧均保留。05866原6分/争议/暂缓，不入Books，公式/算法与反AUROC冲突标为reader有限推断而非实测攻破，重开为匹配算法证明/指标修正校准，不要求全代码/无关附件。只核此10真实采用，无Methods重读或整日报完成声明。

## 第四批10项：实际Report表述范围核验

作者写后实际核README第四批10行及§4，采用范围通过：ACCA未实测basisversion/providerfencing、ViBench整品与grader分母、HybridSpark lossless模式、ReScope分叉/一次stream、tiered形式假设、CRO marginal非accepted conditional、reviewer权限非推理因果、LoRA best配置非全budget、steering局部Dchannel、Prism冻结仍噪声均保留。ReScope一处“retention只首次共同正确”建议精确成“RT（recovery timeliness）只记首次共同正确”，不改技术范围；已交作者。未重Methods，不签全日报/Books。

## 使用与后续

第七10真实候选行/完整§4已逐项核。ASR预算/预处理、RI诊断与时延、Decoup离线费、Ctrl单侧match、Nitro tradeoff、FlowShift反退/不补CFG配方、failure-profile不同分母、Cube horizon变化及generalist总online数据/无LIBERO正泛化均忠实；06661双条件修句也已实际核回。仅两处窄措辞交作者修回：RouTex不得凭空加“ICP式对照”，改同mesh/ambient lighting；T2G区分Eq9理想pseudometric与实现norm下界clip、不授严格metric。未重Methods，修后实际读回才将本reader scope队列归0。

作者修后，本reader已实际读回RouTex完整采用段与T2G完整采用段：无依据ICP已删，同mesh/ambient lighting准确；Eq9理想映射与AppA实现clip已分开，未签严格metric。**70项实际Report采用范围全部通过，本reader普通Source队列0、scope队列0。** 05866/05791中心争议及未证强保证继续隔离；此为本片证据与采用验收，不是整日报或所有Books通过，不启动其他日期/来源。

05806后到的真实行/§4已核，范围通过：文档Prism非06343、Oct2026人口、static/oracle不同路径、换序/raw绕过与小字未验、非全Office/亚毫秒均保留；root R14已验Books，本reader不重POST。第六10真实候选行及§4也逐项核过、范围通过：06681 half-forget再给/CORDE声明非批准和可信ledger、Airlock非对抗/τ1/63site失败、NEO质量/步数、motiongoal分母、DGPglimpse、SAR多步、Humanbestcheckpoint与VAD精确理论边界均保留。06661一处scarcequota建议精确“绑定quota且并发稀缺”，已交作者，不重Methods。

第五批已写9项（除05806）的真实候选行/§4及05791的§5已核，范围通过：SafeStart预算/cache推论、counterfactual无LLM/先后证书、Verified非98%语义空洞、Germline可信中介及persistent反侧、ASE2 bounded PoC、VKCR许可text/残留与retain、ABS恢复神经元与continuous score、NextGAN离线teacher均保留；FlyHash中心per-bit隔离/重开口径清楚。实际比较Ch66形式验证段349及其前后完整段（intent/spec/proof/执行、独立规范四类反例）和Ch72 secret-substrate/observer段741及两侧跨路径/retain论证，足以承载05590与06168本次有限采用命题，两个NC通过，不为门控新名重复增书。未重Methods；05806尚待作者写后给实际范围，不预签。

第七10的current abs Comments轻核已完成：06047为CIKM2026 Oral，05755仅NeurIPS会议名，05648为project URL，06453为页数/code/data，05917/05847为页数图表，其他无Comments字段；没有具名早body、撤回或实质修订信号。身份/唯一v1/Nov05官方组复用本日已核，不把accepted或submit日期当公开日期，不无限搜索全球first。

上述70项都已达到其**有限采用命题**的必要深度，58标准、12具名影响域深入；05866中心安全保证与05791每比特中心解释明确隔离。没有这70项未执行的核心阅读，未核全附件/代码/复现。强性能、全域泛化或安全保证已明确排除，不把未证强主张改成默认外部阻塞。Books未由本片写入；实际有限NC比较仅05590/06168如上，其他由作者/root依合同处置，不从分数自动推入Books。

70项实际Report采用范围已核通过，普通Source与scope队列均0。本reader切片结束，不自扩来源/别日。此文件由本reader独占，不改Report/Books/State/index，不stage/commit/push；整日报最终验收由root汇总。

补齐同一sole采用范围：实际读README的ERNIE5.5FlashBase候选行及完整§4，与ORG_CHINA既成必要证据相合，43backbone/末尾draft、压缩与访问分工、组件归因/长任务反退、kernel与1M边界均保留，原6分标准/仅报告通过，未重Methods。BYOB候选行及完整§4也已实际核过，Nov05博客事件、单writer ledger与SSE、closed/report/verified、owner签card/单owner effects、runner代签及cache/安全未证边界忠实，原6分标准/仅报告通过；至此70arXiv加2机构的实际采用范围全部核完，普通Source0、scope0，不预授整日报完成。
