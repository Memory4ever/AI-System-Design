# CL 独占标准组：首次必要证据与独立复核

窗口仅2026-11-05；reader `nov06_org_west`（非Report/Books作者）。root/author完整题摘校准及互斥分工后，由本reader首次读取必要正文，作者不重复全篇、复用以下限定结果；另接8项4分关闭独核，只核题摘/身份/官方日期/重复与关闭理由，不读Methods。2026-11-06现场下载精确`article-2611.<ID>v1.html`，已用HTML均HTTP200；06324官方HTML404后精确v1 PDF200，保实际路径。正文均从真实`section id`或必要PDF页读取，排除HTML导航目录；不拿TOC/下载成功当审阅。

结果按下方具名批次维护：七批69项含1项正文早公开/非技术notice关闭本窗技术候选、64项原定5–6分标准完成、4项受影响域深入完成（06848/06324/06116/05842）；另8项低分关闭完成。第四批由author明确指定3深入域；第五批05842具名定理方向反例触发受影响证明域纠错，保6分，不因其他5–6分默认加深。未写Books/Report/State；未运行artifact或声称复现。没有仅因正文出现框架名或可映射章节就提出长期知识缺口。以下“仅报告建议”不是已有覆盖验收，也不要求作者寻找gap。

## 06859 — 早正文与非技术版本说明，停止技术审阅

[精确v1](https://arxiv.org/html/2611.06859v1)首页明确作者版对应DOI `10.1016/j.ins.2026.124271`，作者标示available online **2026-10-08**。Introduction之前Correction notice指出：已发表版本将Marco Polignano错列为JRC affiliation；本版改为Bari/OVGU，JRC属于Erasmo Purificato。notice明确除此修正与说明之外，正文与已发表文章相同。

本窗arXiv不是新的技术首次公开，且此notice未改变机制/评价/安全约束。原拟5分不再当本窗技术候选评分，非为节省Methods降分。无需继续完整Methods、重跑旧日或搬移既有候选。

定点身份/日期材料：`source-a-06859-publisher.raw`是DOI→Elsevier linkinghub的200 redirect shell，不是出版正文；`source-a-06859-sciencedirect.raw`为403；`source-a-06859-crossref.raw`身份吻合，只有print2027-02及created2026-10-08，**created不作公开日**。早正文/同核心的直接依据是作者本版首页/notice，而非Crossref日期推断。对于已明确非技术增量的本次版本，不另建不影响处置的无限日期请求。

## 06839 — Before You Continue / Tasc，5分标准完成

[v1](https://arxiv.org/html/2611.06839v1)。实际读§2.1～2.5构造/标签/模型设置、§3.1～3.4结果、§4.1及Limitations；不扩其医学规则为现实建议，也不以作者“可能低估生产风险”推定真实部署频率。

机制/评价增量是分开测：A直接问duration，B普通请求需主动消费旧时间约束，C在同一B消息上额外明示时间；不是新时间算术训练方法。Tasc-m3418输入/128模板（模型共同答到3397），非全因子均衡；另33 disjoint场景组成Tasc-p132输入做同场景配对。13模型/8开发方经OpenRouter，provider默认temperature/top-p/reasoning，单sample/单最终答复。人工规则给gold类型；B/C由GPT5.6Luna/Sonnet5判，Opus5处理555分歧/flag并纠182。双judgeκ=.858不等真实正确率；单human审计κ=.53(Tasc-m)/.708(Tasc-p)，非违例控制最弱。

§3.2在paired Tasc-p中，A正确364/428但其中226个B未catch（62.1%，CI53.7～69.8），比混合总体92.4%duration/30.5%catch更直接支持“会算仍不行动”。§3.3在250 matched m违例、70模板C较B+8.0pp(CI6.3～9.6)，仅恢复20.1%B misses；p恢复45.8%，107个A正确仍B/C双miss。matching非违例false-alarm变化CI含0，不能把catch提升全说成一味更警惕。风险tier与domain共同变化，不能推风险导致miss；英文合成/单回复不证明后续turn或真实产品安全。**采用：检索/算出时间与应用行动约束须分别评价；不采用：普通产品风险上界/下界、医疗安全保证或训练补救已验证。建议仅报告。**

## 06835 — LooM，6分标准完成

[v1](https://arxiv.org/html/2611.06835v1)。实际读§3.1～3.5、§4、§5.1～5.6/Table1～5与Limitations。CED encoder和decoder第一层先构建global bank，reader层2～6各自loop0～4次，Reindex层3/5至少1次；local128-window每token首次visit发布KV，后续只改query/hidden不另写，skip沿用最近publication。故**cache layout/字节界限不随loop数增长，但cache值会随路径改变**，不是计算/所有状态不变。3～21calls共享一个checkpoint；静态path由validation2000legal路径分阶段筛选锁定，best-found不保证最优。Random-Depth deep-heavy，非token router。

主证据204M、5B FineWeb-Edu、同data/updates/seed；**未匹配训练compute**（loop模型2.9～4.7倍GPU-hour）。Random-Depth21calls较single6calls CE约-.020nats、六任务avg+.79pp(CI+.05～1.54)，若干任务近chance；11calls之前落后single。128prompt的cache各364.1KiB，512/2048长度也核相同预算大小。H800单卡batch1 Python reference下，6→21calls decode56.52→112.54ms，matrixFLOP+73.3%；不能只宣传固定cache并把额外compute隐藏。grouped-memory控制增cache1.58～1.88倍无CE优势只支持该具体对照。64K continuation后PG19优势缩小，planner小收益<.01nats、同单seed；不能判所有adaptive computation无用。**采用：publish-once可把额外depth成本主要放compute而非额外persistent KV；不采用：已证大模型规模律/生产吞吐优于等FLOP非loop模型。建议仅报告。**

## 06808 — Temporal Self-Knowledge / FinDendro，5分标准完成

[v1](https://arxiv.org/html/2611.06808v1)。实际读§3.1～3.4、§4.1～4.7/Table2～8、§5与Limitations。三类U.S. monthly fact，2226sample/1999～Sep2026，4prompts同candidate、shuffle并独立请求。first-release macro、split-reversed stock与policy构造；控制排除简单上月persistence可答数值，policy用balanced accuracy，1340fact用于Knows而Says用全2226，**两个比例分母不同，不直接当校准曲线**。paired choice同时选值/声称know，Task3加as-ofdate；实际边界是2015～2020基线至chance的固定rolling阈值估计，不是训练数据终点。

GPT5/DeepSeekV3.2/GPT4o/Llama3.3-70B APIrouter单sample、可用时temp0，Qwen3-8B/Qwen3.5-9B greedy/nonthinking。Table4 GPT5 Predict→dated的claim.39→.01但accuracy.76→.75；Llama.63→0但accuracy.41→.41。分claim内时段差异有bootstrap支持，但否认知识的GPT5/DS样本仍显著可答，故self-report过滤不证无历史知识。小point-in-time1～1.5B难以可靠MCQ，换candidate-likelihood仍near chance且CI跨0，不充当大模型严格cutoff反证。**采用：声明不知/历史日期prompt不能单独签发leak-free评价；不采用：单次MCQ命中都证明memorization、本文具体季度是普适/精确训练cutoff、该financial benchmark结论已跨领域验证。建议仅报告。**

## 06789 — Original ranking vs paragraph-edit agreement，5分标准完成

[v1](https://arxiv.org/html/2611.06789v1)。实际读§2.1～2.5设计/precision、§3validity、§4.1～4.3/Table1～4与§6.2限制；主要精度反侧正文已足，无需全S附录。稀疏TFIDF/logistic surrogate按acceptance labels训练，非target-distilled；T1/T2都是Qwen2.5-3B细调，但训练集/prompt不同。1667原paper、200edit与128search disjoint；198paper够5个合法edit进入rank比较。GPT6Luna写paragraph，数字/结构invariant+Sol semantic检查，Opus5.5只10%recheck；一位作者盲审59endpoint/20presentation通过，不等全语义保真；20evidence removal中6不合法，不能称干净科学证据ablation。

原paper S/T1ρ=.731，而withinpaperedit fp32ρ=-.008(CI-.047～.031)，T2=-.021(CI-.059～.016)。预指定bf16很小响应被rounding主导，但posthoc fp32仍近0；25paper跨GPU fp32高可复现不等有效测科学内容。四pre-specified test仅bf16、Holm；fp32/其它controls为posthoc不伪称预注册。adaptive vs random两方都用S选、最多512evaluations但actualcost可不同，不是surrogate-guided vs unguided；fp32 targetgain未检出，不能声称效果严格等价。RTX4090/Transformers vs release vLLM/float16 recipe未跑，CPU6.98ms与target1.406s不同workload不是硬件benchmark。**采用：替代scorer需在实际edit操作分布上验，而不能据原对象rank correlation担保；不采用：所有LLM judges/reward models已失败、target不理解科学内容、score变化等于稿件质量。建议仅报告。**

## 06481 — ArcRAG，6分标准完成

[v1](https://arxiv.org/html/2611.06481v1)。实际读§3两construction、§4.1～4.6/Algorithm1/Table3、§5～6/Table4～5/Limitations；只定点补B.2模型/检索预算，不全附录。graph introspection给storage schema，双explorer近anchor实际观察relation/alias生成query-local interface；planner选路径、generator执行readonly Cypher并按error/empty/unbound/rowcap决定refine，轮次内shape固定，跨pass不足重新探索。chunkbackpointer决定读原passage或rows，这个provenance差异并非可忽略。witness可执行不证明claimlevel attribution/事实正确。

相同三corpora上typed FinReflectKG与OpenIE在schema、relation和provenance同时不同，配置固定后可运行不等性能不变：MuSiQueEM44→38、Hotpot74.5→65.5、TriviaF187.9→71.6。gpt-oss120b agents、Nemotron3Super120B-A12B answer/sufficiency、Qwen3Embedding.6B+BM25；B.2每leg30/RRFtop10、k60/dense2:sparse1，agenttemp.1。100question stratified ablation上explorer每18retry/pass条件均优，但**追加LLMcalls，不等总inferencecost**；planning收益依graph/budget。外部对照LLama/GPT4/Qwen等backbone、protocol不同，主表best-reported仅context，不叫受控SOTA improvement。单run，answer temp1且自判sufficiency；noise吸收未量化。**采用：query-local interface可使retrieval harness不硬绑构图命名的具体设计；不采用：两family性能等价/跨任意ontology、regulated reliability或同预算优越。建议仅报告。**

## 06444 — EvoGuard，5分标准完成

[v1](https://arxiv.org/html/2611.06444v1)。实际读§3、§4.1～4.5、§5、§6.1～6.5/Table1～4与Limitations；只补A.3 selector数值。每family维护一份skill，当前任务完成后rewrite只影响将来；selector只见genericfamily与两skill，不见当前trajectory/outcome。离线base+expert pool，在与generate/online test disjoint的private H上逐skill估utility，按gap筛pairs，再Qwen3-4B LoRA(A/B nextlogit)训练，online一次forward、无额外rollout。**online便宜不是离线零成本**，每benchmark另训selector、transfer是family内部跨task不是跨family。ALFWorld H每family100task、δ=.1、24kpair/1epoch；BF16backbone但logit/loss/adapterFP32。

4H200，online temp1、30actions、三seed；同Qwen3family executor4/8/32B。Table1四个4/8B seen/unseen平均56.5，AcceptAll约45.5；32B训练label未用、可测同familyexecutor迁移而不是跨模型family。Table2接受42～43%/skill约361～371token，短/少收与效能并存**不证明短本身是原因**。parent-childvalid86.3%与swap98.3%不保证online不退化。Pick2-8B seen无skill61.1高于Evo50；Heat32B unseen50.7高于33.3。δ/expertpool消融各掉>4pp，但有限估utility仍有噪声。**采用：structure-valid技能不等useful，用empiricalutility训练的pairwise门控可缓解该流上的rewrite退化；不采用：单调改进、安全保证、跨domain通用selector。建议仅报告。**

## 06403 — Ruby-OPD，5分标准完成

[v1](https://arxiv.org/html/2611.06403v1)。实际读§2.1～2.4、§3.1～3.3、§4.1～4.2/Table2～3。Ruby保留Kanji语义+Kana音；explicit边界避免implicit左span不明，训练对齐audio Kana与UniDic lattice，orthography masking/random/semantic substitution促使消费annotation。teacher为Ruby-SFT，student rawtext条件，自Gaussian经student rollout到随机t后匹配teacher velocity及duration，非预先离线合成paired audio。**text-only OPD仍interleave20%既有pairedspeech**保acoustic/control；不能写整个阶段无audio。

Japanese IrodoriTTSv4.1Small flowmodel，774h aligned Emilia SFT50k、另780k Gemini3.1Pro合成text/pronunciation、OPD50k/8rollout；rawinput与oracleRubycontrol分开，JKYB13536句/JVSreference。SFTraw accuracy92.32低于base94.11，OPD97.13、targetPER4.68→2.02，但speaker similarities .703/.663低于base.728/.697，SentenceCER4.21也非base4.04更优。FullKana比TargetKana和rawsentencePER差，Ruby保两信息支持此具体表示取舍。未给同额外数据/compute下OPD vs alternatives严密归因、无每perturbation独立消融，oracle音标不等实际G2P可得。**采用：跨条件student onpolicy velocity蒸馏对rawtext发音/可控性有系统级局部收益；不采用：所有语音质量均提升、Japanese外泛化、仅OPD单因素因果/服务时延改进。建议仅报告。**

## 06397 — Budgeted non-prefix KV repair，6分标准完成

[v1](https://arxiv.org/html/2611.06397v1)。实际读§2setup、§3.1～3.2replacement/interactions/Proposition1、§4attentiondetectors、§5budgetrepair/Table1～2及§7后Limitations，不全附录。四English单answer-bearingchunk任务；Qwen3-8B nonthinking/Llama3.1-8B/Mistral7B BF16greedy，70dev+disjointtest。Q*特选no-context错、三distractorsource fullprefill全对，故full准确率1是**构造**而非常规bench；loss的三项是有序source干预差值，不证明独立mechanisms。

所有distractor换fullKV比只换target通常恢复多，但接近fullprefillcost；小预算target重新对当前reused前文算比把fulltargetKV插入更好，7setting +.13～.38，4个Holm后仍显著；说明compatibility与fullKV距离不同。Proposition1假设相同hidden，只第一层可直接套，不外推多层证明。attentiond1偏末chunk58～100%、target≤12.5%，d2≤18.8；BGEretriever不完美，oracleknown target不是可部署保证。5%budget在9QA/API setting targetbeatselector，10%优势缩且LoCoMo7/8B不显著，top3moved对same reorderedtokenselector在2setting反败。budget按recomputedtoken而非同walltime；latency只researchengine，InfoFlow为reimplementation。**采用：修复应检验当前上下文兼容性，且chunk选择/干扰结构影响分配；不采用：一律targetchunk优于token、5%token预算等同5%latency、fullcache最接近即最佳/所有attention选择失效。建议仅报告。**

## 06384 — Typed decision presentation sensitivity，5分标准完成

[v1](https://arxiv.org/html/2611.06384v1)。实际读§3～5设计/测量、§6.1～6.2/Table4～7、§7与Limitations。3typedmodels Jev/ClefFlash/PerplexityDecider1.1经OpenRouter DecisionsAPI；3Englishqualities在pair/score各有source，每dataset1500，按humanagreement两strata各750。固定reference存在SummEvalexpert/crowd差异与HelpSteer偏好代helpfulness，不当groundtruth无误。四unchangedrepeat量withinitem变动，文本不变的position×ID factorial、human/AI attribution、reversedfeedback、positive/rejection、scoreanchor/level变化分开控制。

primary369tests BY校正、dependence按sourcecluster/UKPsharedjokedyadic，secondary1656另family；pointwise95%CI非同时置信保证。Perplexityrepeatflip≤.08%仍readerendorsement reversal可达40.40%(humor)，highrepeatability不担保presentation robustness。Clefsummary humanattribution probability+32.15pp、39.53%selectionchange，跟真实humanquality提升不同。Jevrubricformat scorelevel变化但rankρ=.963～.996；fixedthreshold可变而rank近稳。3/7level同时改description、linearordinal等距假设，不将levelcount隔离为唯一因果。**采用：repeatability、presentationrobustness与humanreferencevalidity应分别验收；不采用：常规LLMjudge比较优劣已同条件验证、所有任务bias同向或模型confidence已校准。建议仅报告。**

## 首批交接（已交付）

9项标准必要已读完；06859的非技术版本关闭留原件与具名早正文，不造新增未读Methods/日期待办。缺optionalcode不阻塞上述论文范围结论，未实施代码复现。作者按这些具体限定写正式Report后，本reader再核本组**实际表述**，不再重读全部正文/附录，也不增加root第三Methods。Books无新增具体长期缺口建议，不预授已有覆盖或POST完成。

## 续组10项（作者确认未读/互斥ownership）

root分配后与作者握手，以下10项Methods均此前未读/未在途，正式归本reader。没有重首4/首批10，不接China同项，不扩发现或另建证据账本。

### 06501 — CRESiST，6分标准完成

[v1](https://arxiv.org/html/2611.06501v1)。实际读§3.1～3.3、§4.1～4.2/Table1、§5.1～5.3/Table2、§6限制。RNN-T Actor采样read/write lattice，每条path完整保留U个groundtruth文本token；Qwen2.5Omni7B Critic的Router控制读写，Refiner用global acoustic辅助算CE/latency目标，再以阈值pseudo-actions BCE反向蒸馏Actor（8Critic step/1Actorstep，pseudolabel stopgradient）。**globalRefiner只训练，inference无global音频且不用Refiner，最终translation也不由Actor输出**。这是离线speech-text构造训练轨迹及两模块交替目标，不据Actor-Critic名称当普通在线policygradient或全局最优证明。

400ms chunks、Actor Whispermedium+Qwen3.6B轴向块，Critic acoustic8s局部window；LoRA16、多任务offlineST/MT，ASR数据经Qwen3-235B伪译，中文英语>50%。FLEURS/CoVoST10directions、MuSTC/ACL6060 enzh/ende，质量XCOMETXXL、latency LAAL/LongYAAL，不等实测服务SLO。Table1 unsegmented COMET73.73/85.96/79.45/85.59、LongYAAL1.14/.76/1.49/1.08，oracleseg对照更高；保商业/不同foundation对照不可简单归因同compute。§5相同trainingsteps joint曲线优，非完整FLOP等预算；α更强换较差quality，文档级τ调节弱；offlineACL相对base下降。**采用：以训练时探索/验证迭代学interleaved时机的局部quality-latency取舍；不采用：无分段即flawless无限context、普遍超API、理论最优或免费省算。建议仅报告。**

### 06371 — Delta diffusion character control，5分标准完成

[v1](https://arxiv.org/html/2611.06371v1)。实际读§3.1～3.4/Algorithm1、§4/Table1、§5和Limitations。每masked位置以vocab分布乘decoded-token字符数估期望总长；低confidence mask插删后再commit，至少commit一token、调整需隔commit步避免纯增删震荡，最后无mask或maxiteration停。只移mask不改已committoken，是training-free但要validationgridsearch阈值。**目标exact不代表硬长度保证**：报MAE与within10，非证明每个输出精确命中。

LLaDA8B/Dream7B，XSum/CNNDM/arXiv摘要English，target=reference字符数，MAE2.3～3.1、within10≥98.3%；不同LLMbaseline/任务微调BART不是同backbone归因。fixedbuffer控制作者正文报告长度恶化但quality近似，足够支撑动态调整增量；不外推每个heuristic独立效果。ROUGE/BERTScore与GPT5miniGEval分开，后者AR往往更高；human仅50CNNDM/2annotators，within1point91.5%不等无质量loss。长inputcost更大：CNNDM8.59s/arXiv20.75～22.80s vs LA-SF-AR2.19/13.22s，不写普遍并行加速；不同script tokenchar映射与7～8B外未验。**采用：字符预算可以在diffusion过程中调buffer而非生成后AR改写；不采用：硬exactconstraint、通用免调/同quality资源优势。建议仅报告。**

### 06238 — Zuse，5分标准完成

[v1](https://arxiv.org/html/2611.06238v1)。实际读§3～5、§6.1～6.5/Table1～7、§7.1～7.4与§8。frozenQwenreader+LoRA+pointerhead，各option hidden打分temperaturesoftmax；orderedscore用期望位置，复用statecache是已有Kevstack并非此文新增。train来源/size/loss权重不披露，不能声称可重建训练。欧洲suite20044行/11source/27language虽称source不入training，仍参与modelselection/error诊断；英文test五checkpoint反复看过，非cleanheldout。

欧洲27Baccuracy87.5/ECE.016但sourceECE达.091，rowweighted.035；parallel26language上calibration差异接近samplingnoise，source/task差异更大只支持此family。**auto@5在同一测试rows上挑threshold且每group单挑，是in-sampleupperbound**；Transfer反向阈值迁移可5%budget变8.9%error，不授自动化SLO。When2Call57.5%但confidence72.9%过信。语言reach及base/size是single-runobservational、setting部分未披露；不得归因纯参数量。injection训练曾始终提示wrongoption导致捷径，改让部分正确后headline更差更诚实；orderconsistency非完全不翻。B30016bit modeltime、新/缓存请求和4bit24GB另分，不能混成端到端并发服务保证。**采用：task级calibration/labelword冲突/attackshortcut须单测；不采用：欧洲SOTA、稳定风险覆盖或只换语言无需重新验证。建议仅报告。**

### 06185 — GEdit geometry-aware regularization，5分标准完成

[v1](https://arxiv.org/html/2611.06185v1)。实际读§3、§4.1～4.3含Theorem1、§5.1～5.4/Table2～4、§6限制。FFNkeys以Wikipediahidden估LR+D，β→∞将update限在coreU正交补M，residualmean/diagonal项控制noncore扰动，矩阵inverse规模d-r；rank按谱energyγ，adaptiveμ按单edit Mahalanobis类editability调节。把高variance主子空间称“核心事实知识”是建模解释，不是SVD本身证明所有事实owner。Theorem1只给**单edit线性FFN输出扰动=E/(1+E)×目标residual**，不证明多层生成准确率或多edit联合无冲突。

GPT2XL/GPTJ/Llama3-8B、CounterFact/ZsRE、10000sequential、bs1/20/200平均3editorders，strictargmax efficacy/generality/locality；LTE都加相同prior-editprotection，不拿未加的旧reported数字当公平对照。A600048GB、BF16，作者GPTJ/Llama约12h单edit序列；理论inverse复杂度不包含Wikipedia10^7hidden采集、eigendecomp等全生命周期成本。低rank/adaptive替换消融有改善，但γ敏感（GPTJ γ.9相对.85/.95 efficacy差约10pp）；CounterFact locality远低于原模型，如Llama原21.6、GEditbs1 11.8，不能称旧knowledge完全保真。**采用：保护分配/强度按激活几何与edit难度改变；不采用：普适知识子空间真因果、批量定理保证/无locality退化。建议仅报告。**

### 06062 — Qwen3 Tajik negative study，5分标准完成

[v1](https://arxiv.org/html/2611.06062v1)。实际读§3data、§4recipes/Table1、§5protocol、§6.1～6.4/Table2～3、§7失败记录与Limitations。历史训练2025、当前2026回顾评测，不因历史training时间把新负面证据排除。轻attentionLoRA r8～16约≤21.4Mtokens/epoch，与heavy375M CPT+百万SFT在data/startbase/precision/lossmask等不同，非纯size/CPT对照。heldout评价单A10、统一16bitadapter、无chattemplate最高letterprob，Belebele900、MMLU1003、同488passageNLL；单runCI只测question sampling。

各lightadapterNLL降但1.7B/4B/8B comprehension无升/退；0.6B stock95%选A变adapter48%多数letter，+4.2pp近chance不证明能力进步。8B CPT+SFT e3 69.3vs57.9、+11.4pp但不证明CPT单因素原因；heavy.6B NLL1.95且accuracy30.9/55%同letter。历史notebook/data若丢失保NotRecorded，未核train-testoverlap且Wikipedia/QA可能重叠。部分4bitrelease147tensor缺transformerlayers不能eval，论文明确不报quantized结果；本reader未下载artifact检验，不把作者披露写成本地验证。**采用：NLL/可写目标文字与reading、保留原能力须分开验；不采用：Tajik适配规模定律、CPT因果优于LoRA、单MCQ近chance=所有理解无能力。建议仅报告。**

### 06043 — Confucius4-R2T2 stable-prefix ASR，6分标准完成

[v1](https://arxiv.org/html/2611.06043v1)。实际读§3、§4.1～4.3/Table1、§5.1～5.2、§6、§7.1～7.4、§8.1～8.3/Table2～3及§9。其LSP是**截至t模型曾完整产出、且整串为fullutterance模型输出前缀的最长hypothesis**，不是每步任意截取LCP，也非humantruth。全局未来输出用于离线label不进推理；单个尾token错误可清零该stepcredit，保admissible代价是更保守发出。1500h proprietary中英、冻结Qwen3ASR1.7B encoder/projector，仅decoder SFT+GRPO，Wait与lexical联合监督；8rewardcomponents无各自消融不独归因。

推理只release committedprefix，U0/1 provisional保内部；因此不回滚是接口约束**不等无转写错误**。active8swindow重算、completedwindowcache复用、W1只保1完成window+active，保留text每次因前置音频变化重新prefill；不是整个oldKV永不变。U后缀用prefill greedyverify、miss再生成，Wait不是endofspeech detection。160ms/U1 macroerror5.76vs同chunkbase21.01，离线base5.15；80ms/U0可matchedunit retrospective lag<.5s，但**lag只audio timeline，排除compute/queue/network/render，论文未实测验证runtime跟得上**。高errorutterance从lag排除，需与WER/CER看；13dataset宏平均word/char百分率非合并错误数。APIserverbuffer未知、visible/revisable与withheldstablepolicy须分，不称实测生产P95/无损转换。**采用：commit边界与label选择可让fullcontext骨干适应append-only输出，低lag有accuracy代价；不采用：固定500mswallclock、安全永不错、所有cachedstate固定。建议仅报告。**

### 06010 — VC-Dub / DirectS2ST，5分标准完成

[v1](https://arxiv.org/html/2611.06010v1)。实际读§2.1～2.2、§3配置/评价、§4/Table1～5及§5。取德/西原声与英dub，先align/清洁/语言单人过滤，**只在英文dub源侧VC到原speaker，原德/西human录音作target不经VC/TTS**；这是逆原dubbing方向的En→De/Es监督，避免target带VCartifact不代表source无artifact。DirectS2ST frozenw2vBERTsource跨attn，AR预测source/targettext+firstMimicodec，NAR其余15codebook逐level/时间并行、sourceprompt+speakerloss；transcript只trainingtarget，非inference输入。

两direction单独1.2B，1H200141GB、batch8/2～3day，beam5AR+greedydepth。VC-Dub vs CVSS大致matchedpairs/hours但同时domain/audioquality变，不归因唯“holistic”；same RawDub对照较好隔离VCspeaker匹配，pre/postASR8.3%WER/5.2%CER不证明perfectcontent。mExpresso每direction504/7expressions，threearchitecture有所不同pretraining，pairwiserandomization/Holm。DirectEnEsVCvsRaw的BLEU14.22vs14.53、NAT3.466vs3.470并非全指标变好；强增prosody/speaker保个别tradeoff。human9listeners仅10EnEsutterance，MOS+1.29是受限子集，不证真实多语/实时低延迟。**采用：content/prosody/timing/speaker的paired监督应分别构造并测，VC位置改变artifact边界；不采用：完全保真或所有dimensions/语言/架构普遍提升。建议仅报告。**

### 06006 — GlyphMind script familiarity，5分标准完成

[v1](https://arxiv.org/html/2611.06006v1)。实际读Results全部五小节/Fig1～4、Discussion及Methods的rendering/pretrain/model/adaptation核心，未遍SI。205Mtokenizer-free ViT，Unicode文本render64×768/8×8patch、128dim embedding，4.1Mmeaninggroups/27scripts从random训练；不是LLM生成模型。Lao+Thai related但Lao重画Vai陌生形状；Santali无近亲但转为Hindi见过的Devanagari。四版本同内容约150k monolingual lines、每3seed/相同replay，隔离writtenform时仍有visualwidth/ink差异，并专门控制。

Lao熟scripttop5 9.4%vsotheradapted3.0%，Vai重画.38%vs.29%接近chance.25；SantaliDevanagari6.8%vs3.4，nativeOlChiki1.2低于lengthbaseline3.36。1MLao额外结果14.3%/FLORES21.0%不与150k混预算。去sharedwords/digits后Devanagari3.9vsothers2.0，visibletextmatch保约一半优势，故非所有收益都是字形；10/12replay含FLORES English side，另IN22无对应训练pairs仍保趋势。Santali检测screen只捕约2/3不能声称无任何污染；NTREX8English重复≤.4pp。Russianretrieval下降56.5→44.4体现adaptation损失。**采用：无tokenizer不消除输入script可迁移边界，此两language中近亲非必要/非充分；不采用：所有语言/标准LLM的亲缘无用、已经学会翻译/普遍语义理解。建议仅报告。**

### 05877 — KG confidence vs audit utility，5分标准完成

[v1](https://arxiv.org/html/2611.05877v1)。实际读§2～3理论前提/两theorem、§4～9含heldoutTable3、§11/Limitations。auditobjective按可执行action覆盖所有错误decision才repair，idealrepair/nonadaptive/additive/fixedactionmenu四假设；所需概率是reachablecoveredset的非空errorgain，而不是fact正确率或node marginal×fanout。scalar充分仅当action非空触及时全覆盖；单nodeerror跨fact不等能单独修复含relation等第二错的fact。理论populationlaw界不等learnedplanner有同样guarantee。

ReDocREDdev500+heldouttest500/train500，5extractconfig、86feature/GB或LR、documentgroupCV、HiGHSbudgetMILP；未aligned端点10.2～18.8%排除预算分母，不声称全抽取质量。开发TOSTmargin是posthoc较宽，heldout收紧/冻结、1000replannedclusterbootstrap/Holm：H1joint≈independent未confirm，H2verificationallcomparisons3/4也未confirm；H3joint相对nodefanout少4.28/4.40pp residualerror并replicate3.98/4.74。AUROC升不等budgetrepair收益，10%factqueueprecision98.8/98.5%已接近oracle、headroom小；20%Qwen仍不显著且不能全用headroom解释。LLMjudge指出gold遗漏未human确认，不把15～20%当真实gold错率。repair成本单位是作者costmodel，非人时/生产错误；bootstrap不含traininguncertainty。**采用：confidence改进要落到action可修复集合及cutoffexchangeutility；不采用：joint必优、calibration更好必多修、已证明真实KG可信。建议仅报告。**

### 05827 — TandemBench，5分标准完成

[v1](https://arxiv.org/html/2611.05827v1)。实际读§3.1～3.3、§4.1～4.4、§5.1～5.5/Table1～2、§6/Limitations。两agent单厨房/完整globalstate，一个decisionmodel选jointprogram而非真实distributedmultimodel协作。200reachablecoordination场景由exactsearch筛不同choice至少3steps差，30recipe、1200question（400decision/800verification）。optimalitypaired只移最优或非最优plan、同state/goal/保留program；betterplan选项真值由stateoptimum，而不是候选内部best。

DA concreteoptimalchoice chance25%，VA对optimal缺/有balanced检测/拒绝chance50%，任意合法concretechoice都算拒绝，**两accuracy不互换**。40nativedecision/10general、四optionrotation，native每1response/general每4且无vote，后者reasoningbudget不等（topQwen avg8652tokens），不能当同cost排行。nativeDA15.44～62.5但VA45.94～56.28，medianAUROC.537/max.598；高catch可伴高falsealarm。64sameprogram short/longpair meanDA49.58→46.75还改变executionprotocol，不当纯语言horizon因果。positionmedianrange10.38pp，CLM一致92%仍DA15.44%说明一致不等正确。questions共享场景、单domain/twoagents、不泛化productionagentfailure率。**采用：选候选最佳与判断候选是否含全局最优需分测；不采用：本文评价已覆盖开放环境协作、任何大模型规划不行。建议仅报告。**

## 当前交接位置

四批40项普通必要均结束（36标准+3限定深入+06859非技术关闭），另8项4分关闭核结束，精确原件本地齐全，不把未跑optionalcode当外部缺口。正式Report实际采用已通过首9、续10、low8和第三批10，第四批10待作者真实写后读回；不重Methods。后续互斥未读组已向作者请求，本reader不因单批交付关闭全日职责。

### 首9实际报告表述复核

本reader实际读回`papers/2026/11/06/README.md`首9（06839/06835/06808/06789/06481/06444/06403/06397/06384）的candidate表行与§4对应段：各标题/同abs身份、原5/6分和标准完成/仅报告、具体采用及反侧均与本证据限定一致，**通过**。特别核Ruby20%pairedspeech、LooM未匹配compute、ArcRAG非同成本、KV Q*构造/非latencybudget，未发生强结论回流。06859不在候选表、只保同核心早正文/affiliation线索，亦符合。只验这些已冻结段，不签整份进行中Report的语义或最终完成；未重Methods、未验其他reader集合或Books POST。

## 8项4分关闭独核（不Methods）

实际完整读取下列8份`abs-2611.<ID>.html`题摘、Comments及当前version/submission栏，未见withdrawal或具名技术修订信号。八个不同arXiv ID/题目家族互不重复；官方不同分类同ID仅计一次，不重列此前标准组。日期直接核各`arxiv-cs*.html`的`Thu, 5 Nov 2026`段、下一`h3`停止，不用abs的提交日期代公开日，亦不据本次窄检查保证全球首次。

| ID / 官方日组原件 | 原三维分与本reader关闭依据（均仅报告） |
| --- | --- |
| [06806](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.06806.html) / CL | 1+2+1=4。8个response-level riskfactor、embeddingclassifier/LLMjudgecascade对局部标注预测的成本—召回测量，有具体工程增量但不是latent用户harm指标、真实心理伤害监测有效性或新增安全约束保证。只作有限版本/测量实例，不把97.1%judgecall减量当全成本或安全结论，不加Methods。 |
| [06504](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.06504.html) / CL、AI、LG | 1+1+2=4。Nigeria/UK/US×语言矩阵分离所测知识与语言缺口，支持局部评价设计；不能从这些模型/事实家族推出scale普遍无用、全部Nigeria事实无知识或网页量因果。准入为小评价增量，4分关闭不伪装范围外。 |
| [06402](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.06402.html) / CL | 1+1+2=4。hierarchical yes/no QAembedding以浅层alignment减少待查看问题，有限granularity预算取舍；不等human理解保证或通用embedding机制替代。保具体问题数量/粒度设计实例，不需要完整方法审阅。 |
| [06025](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.06025.html) / CL | 1+1+2=4。selectedQwen3-4B数值case的cache/attention/后续MLPclamp区分localreadout与最终conditional效应，作者AB已明确freshwording只有1/12qualify、非completepreferencecircuit；有限局部干预值得关闭记录，不外推自然偏好起源。 |
| [05386](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.05386.html) / CL | 1+1+2=4。SRRM在Qwen2.5 .5/1.5/3B、10～100synthetic事实测retrieval与reconstruction异速退化，MPR是benchmetric，不是一般memory定律/参数规模单调结论。abs有Aug04提交但本次官方Nov05公开日组直接归属；没有正文早公开证据，不拿提交日重分窗。 |
| [05759](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.05759.html) / AI、CL | 1+1+2=4。PAYWORTHY1494posting、单attemptagent和clientjudge下，capability说明与generic说明使forecastAUC不同，有限competenceforecast评价增量；单taskrun/判定不等实际客户可交付性或agent能力因果改变，不深化。 |
| [05419](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.05419.html) / AR、CL、DC、PF | 1+1+2=4。固定22GB2080Ti/5tier/2451step/seed42前后训练吞吐记录，small+11.8%但pico-micro≤.3%，说明hardwarematmul峰值与训练E2E不同。此为作者测量，不执行unlock模块、不确认驱动限制成因/可用性或泛化无训练动力学影响。companionledger/既有matmul测量非本事件同身份重复，新增before-after局部记录可4分关闭。 |
| [06118](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261106/abs-2611.06118.html) / RO | 1+1+2=4。policy/dynamics固定，只按预测残差在线改physical latent的LfD适配，未见COM成功约30%限定适用；是embodied局部机制/边界，不默认为AIforScience。SII2027accepted不代首次公开，不追无具名早稿。 |

这8项身份/官方日组/具体不追加投入理由独核通过；未授其性能数字或反事实经过Methods检验，未将“已关闭”改成“标准完成”。若正式Report采用超出上述有限范围，需删强主张或按真正依赖恢复对应证据，不按候选数自动升读。

### 续10实际报告表述复核

实际读回续10的candidate行和§4段，发现06010把CVSS-T跨corpus混杂误放到same-pair RawDub，另06043“并排”未明确排除计算等开销；已请求窄修。作者实际修后，本reader读回确认：06010现区分跨CVSS-T混杂与RawDub可隔离VC，06043明确audio-lag排除compute/queue/network，06501只名quality/LAAL/LongYAAL不自造运行时口径；其余各段保本文有限边界，**续10实际表述通过**。并核ARXIV_MODEL_MM_AB的06118从“30%失败”改为正确“未见COM成功率约30%”。此核仅为具名表述/事实差异，未重Methods，不验日级最终状态。

### low8实际报告表述复核

已实际读README八行candidate与八个§4短段：身份/4分/已关闭/仅报告匹配，保局部贡献与不追加投入理由，未将AB关闭写成Methods完成。06118正确为未见COM**成功**约30%，不作普遍迁移保证；05419不授unlock可用性/driver因果，06806不将riskfactor变真实harm。八项实际采用通过，不签整日报最终完成、不重Methods。

## 第三批互斥标准10（必要全部完成）

author确认05814/05804/05731/05720/05596/05517/06728/06483/06100/06001均Methods未读、无其他owner后交本reader首次必要独核。以下原件均来自`https://arxiv.org/html/2611.<ID>v1`，本地`article-2611.<ID>v1.html`，原5–6分标准不变；未运行optionalcode、非复现，不为整合加深。十项核心支持与直接反侧已足，普通必要阅读0，作者产出后继续验实际采用。

### 05814 — executor-relative consultation value，6分标准完成

[v1](https://arxiv.org/html/2611.05814v1)。实际读§2、§3.1～3.3、§4～7、§9Limitations。固定executor下的terminalutility：batch学习咨询集合的互补/冗余；sequential consult-vs-skip包含未来budget配置，不只是当前局部信息量。离线MC用不同咨询响应与executor续跑构造value，再蒸馏DeepSets/consult-skip predictors、5初始化ensemble；推理免rollout但batch仍需子集搜索，训练并非免费，真实human/private-response协议也未验证。

六类受控任务test20～79（TB-D60）、Sonnet5/GPT6.1Sol，3runs；learned为3训练seed单eval，prompt/VoI为3stochastic评测，非完全相同随机来源。NG按random/oracle归一后clip[0,1]，oracle定义随任务变、TB sequential由evalcompletions优化的经验上界，不当跨任务统一rawutility。Animalsbatch CVD胜local，但sequential Animals未胜；Sol Flight CVD0弱于prompt.29，强制用满budget能补部分，不能宣称普遍改善。Animals换executor分配93%不同，ownSol.40/transfer.15，ownSonnet.58/transfer.14；Trip可迁移、Meeting不对称。预算/咨询选项预设、特征任务化、小样本；**采用：决策咨询价值须条件化executor及后续机会，局部重要性不必等价执行收益；不采用：通用人类决策排序、免离线成本或跨执行器稳健最优。建议仅报告。**

### 05804 — expert deactivation weight-rule mismatch，5分标准完成

[v1](https://arxiv.org/html/2611.05804v1)。实际读§2～5及§8Limitations。OLMoE/DeepSeekV2训练用fullsoftmax后的raw top-k（和<1），Granite/Qwen3用top-k renorm（和1）。α在softmax前屏蔽并reroute再用训练rule，β保原route幸存权重、disabled归零，γ同β幸存集合再renorm，δreroute但保原softmax分母；**β/γ相同survivors隔离权重改变，其他比较不全是单权重因果**。γ对raw-model放大MoE residualbranch，δ对norm-model衰减。

四family五instruct checkpoints+baseOLMoE，Qwen3只两fraction PPL；C4前2000docs/128×2048校准选禁用集合，同集合比四操作，activation/frequency/random3seed；WikiText2 fulltest window1024/stride512，8MC+GSM8K生成，pairedMcNemar/BH。50%deactivation时所预测mismatch均最坏，DSγPPL258621 vsbase9，但匹配rule仍可严重掉能力，OLMoE50%各操作GSMstrict均0、MC近chance不能声称保生成。随机禁用/频度也能改变数量级，moreenabled不必单调（OLMoE k64）。logPPLratio/layers为终局平均，不证明每层独立指数放大；未有恢复训练、广泛生成/生产latency证明。**采用：去专家不能只匹配集合/数量而忽略训练权重语义；不采用：匹配即无损剪枝、所有MoE通用同一最佳rule。建议仅报告。**

### 05731 — Pro-Memory，6分标准完成

[v1](https://arxiv.org/html/2611.05731v1)。实际读§3.1～3.5、§4/Table1/消融/效率、§5/Limitations/Ethics及直接必要A.1～A.4设置。pending objective+原证据与当前cue分开；当前source不能自证历史intention，未到cue保待办。native proposals优先再接memory贡献，review只抑制不自创替代；Commit按接口**实际issued**而不是提议退休ONCE，recurring保留，issued≠外部目标完成。结构合法性可检，semantic sufficiency仍LLM判断，不是授权正确性证明。

PM-Bench7虚拟天/80steps，ProactiveBench12streams/233events、LLaMA3.1-8B Active-RM（非realuser接受），5backbones/temperature0例外随baseline，noextendedreasoning。intention32KiB/H16/K16/每步最多8评估，不限制nativeactor全部上下文；experience四checks取2、仅完成episode后feedback到下一episode，main启用位置各backbone/bench不一致，不当纯core净收益。Table1三backboneF1较好，但SonnetPM falsealarm.10仍弱于RWM.0875，跨bench FA分母不同：PM按steps，Proactive按1-precision不可直接合并。link/retirement消融支持特定关联证据/生命周期价值，token计费非wallclock/安全；无置信区间/多run稳健量化不补造。**采用：记住目标、识别机会、提议与实际发出须分状态；不采用：退休代表任务完成、反馈与全部baseline等成本、真实proactive安全保证。建议仅报告。**

### 05720 — history-dependent search bias，5分标准完成

[v1](https://arxiv.org/html/2611.05720v1)。实际读§3.1～3.4、§4.1～4.3/Table1～3及§5/Limitations。1000合成world（headline600+dose400）、每19～29文档、中位17～18词，确定keywordrank+fullopen；3/12/8工具预算分别anchor/sunk/confirm，prefill不扣live预算。pairedworld同资料只改首W/R顺序，sunk用同结构/近似长度neutral history分离genericload；被预填deadend≠真实自主投入的心理因果，own/other provenance无检出差异。

10models/5families Bedrock，primarypaired n135～200、multiplecomparison；Fable缺失/过滤使anchoring方向不稳、confirm排除。采用proxy可能把错误答复里提及W也算adoption，fullopen≠首次接触/真的处理，因为snippet泄露；passive还改变全文可得性和其他顺序，不当纯active-vs-passive单因素。Qwen switch100→neutral87→deadend23.5%，分开13pp load/63.5pp deadend；不同模型异质，不外推所有agent。open更多未必准确：MiniMax seek-disconfirm open+7pp但accuracy−10.5pp；postopen条件子组是描述，不证明原因。**采用：检索浮现/open/最终回答分层测，历史负载与内容分控，反证指令需同时验最终效用；不采用：开放网真实偏差率、读到就理解或所有seek策略有益。建议仅报告。**

### 05596 — RAGCompass，6分标准完成

[v1](https://arxiv.org/html/2611.05596v1)。实际读§3～7/Table2～4及直接成本AppendixK。每retriever独立跑sharedQwen3reranker0.6B读q+5passages，identity-free两层comparisonhead跨候选，固定Llama3.1-8Breader对每set的gold F1作训练utility；不靠retrieveridentity，代价是先运行**所有5retriever**。utility-vs-relevance matchedtarget +2.11pp，head+1.4pp小，listwise coupling在seednoise内；queryonly对照还不同capacity，不把全部差归读evidence。

四QA数据、3seeds，训练/评价top2utilitygap≥.05只占18.7%queries；该子集+7.70pp，全query+2.28pp且bestfixed变，剩oracle gap大。heldout corpus/whole retriever均重训backbone+head，reader只一次Llama→Qwen2.5-7B替换（71%gain保留）、depth只5→3，不证任意升级免重训。LTRR/R3AG等为较小/不同features预算重实现、MoR静态weights非原queryadaptive，不能评价原方法全面失效。3.9%只L40S单batch routingforward，不包含多跑retrievers的真实开销；~700GPUh估算还排index/preliminary。**采用：选retrievedset应以readerutility而非仅relevance/identity监督，有限身份无关比较支持所测shift；不采用：全query7.7pp、全链路只增3.9%、所有retriever/reader可无损替换。建议仅报告。**

### 05517 — BACE strategic clarification，5分标准完成

[v1](https://arxiv.org/html/2611.05517v1)。实际读§3～8/Table1/主要比较/限制。text-only SIMMC2.1 referencegame、11属性/最多3问、用户script精确回复，候选list已给、非视觉寻找。BACE由可见属性/问答维护belief，frozenSFT分别采样Ask/Answer，LoRA+Q/Vheads只训练chooser；先150episodes反事实双branch warmstart（额外离线rollouts），再realtrain一遍，非训练完全只用单轨奖励。generator冻结但prompt有Stillpossible与belief/actionfeatures，是额外结构状态，不把对GRPO/ArCHer全部收益归冻generator。

Qwen2.5-7B，realtrain11035可训/18600synthetic仅SFT、devtest2483，5RLseeds；数据一遍相同非compute完全匹配，BACE27.7MvsGRPO40.4Mparams不等endtoend成本。accuracy奖励±1/问成本.1，最终BACEreward.940 vsSFT.938接近天花板，不是远胜SFT；ask2 hitcorrect.853反略低SFT.859，ask3 .562vs.479，GRPO/ArCHer更差。ask3含预算不足/不可解，oracledepth依赖预知target，天然单候选泄露ask0；部分ambiguous目标按未来缩集首个/固定随机指定，不当真人偏好真值。跨域须先candidate提议且未测模糊/错误human回答。**采用：在所给候选的精确referencegame，belief条件化Ask/Answer选择可比继续训练generator更稳；不采用：一般dialogue都会问对、beatSFT显著大幅、真实用户澄清已验证。建议仅报告。**

### 06728 — TurnWise streaming-video RL，5分标准完成

[v1](https://arxiv.org/html/2611.06728v1)。实际读§3.1～3.4/Algorithm1、§4.1～4.3、§5.1～5.4/Table1～3及§6。same observationplan的group轨迹含显式NO REPLY；把后缀全静音，用同reward评估prefix U，再以R−U(t−1)排除已得reward、groupcenter仍用terminal σR归一（零variance组0），warmup correction；**不是每步action的反事实边际因果效果或学习了Q**。静音后缀不改既有reply/judge assessments，故能cachedscan、无新增rollout/judgecalls，但依赖该结构/评分可复用性，非任意agentreward免费分解。turn内tokenmean再turnmean防长reply较短wait天然权重高；等待是有生成token的动作而非不训练。

同100874SFT/3983RLinstances、20s目标/2s采帧最多90frames，Qwen2.5VL3B与Qwen3VL4B、visiontower冻结，batch8/G4/1epoch/noKL；traininggpt-oss20b与评测GPT5.6luna不同judge，ProactiveVQA300，OVO±2s匹配、StreamingBench为准确/时间命中，非服务wallclock。Table1三aggregate均较好不等每cell：3B OVO-SSR14.61低于MMDuet17.56，4B TimingF1也非所有策略分项最优。creditonly重复15.53，full5.98但SFT3.79更低，不能说全局最少重复；turnmeanonly Timing8.17低于MMDuet17.72，两机制互补不各自必益。无多seed/硬件延迟证据则不授统计普遍性/实时SLO。**采用：该streamscorer下过去credit与未来return分开、决策turn权重与文本长度分开；不采用：通用无偏因果credit、任意reward免额外评估、真实streaming延迟已验证。建议仅报告。**

### 06483 — agentic RL breadth/depth and BudgetMix，6分标准完成

[v1](https://arxiv.org/html/2611.06483v1)。实际读§2～5、§7、直接必要AppendixA训练与B评测/结构上界。Pass@(K,T)为K独立轨迹中至少一成功、各最多T交互；sweepK至128是经验support而非数学“创造新能力”证明，T实验固定K8不等总token/工具cost相同。Qwen3-4/8B、GRPO/GiGPO/PPO，4mainbench（Terminal另likelihood），同base/任务/预算prompt、evaltemp.6/p.9；FrozenLake/DeepCoder matchedstate各抽16actions，前者exactQ*、后者unit-testpass，并非通用一阶安全oracle。

窄T下RL优势可消失/反转，即使结构upperbound仍有空间。等量base/RL访问pool减statebias不涵所有状态；人工变差的distance/code states为errorproxy，RL恢复较强不证明生产错误是可逆。likelihood重加权是可能解释、不把相关NLL/LLR当唯一机制。BudgetMix group内统一抽10%interval预算，prompt显式给total/remain、用尽未成reward0；超参/轨迹数同，**实际长度/compute不同未证明匹配GPU预算**。Table1均值tightbudget改善，全预算大体维持但有退项（4B GiGPO SQL44.8vs45.0；8B BFCL43.2vs43.5），不称每cell不损。Oracleprocess仅toy可得，BFCL dense/LLMjudge并非必补。无真实irreversible-operation安全验证。**采用：轨迹成功与逐步质量/可恢复性分测，预算分布应是训练和评价维度；不采用：RL不会提高单步、BudgetMix普遍保全能力、同compute部署安全保证。建议仅报告。**

### 06100 — locally-DP aggregate watermark，6分标准完成

[v1](https://arxiv.org/html/2611.06100v1)。实际读§3.1～3.3/Definition1、§4算法与privacy命题、§5.1～5.4假设/偏差、§6.1～6.4及§7。RGS对整段keyedhash的一bit红/绿调整分布，使每key的sequence概率相对**同prompt底层base分布**夹在exp(±ε)，限制本次watermark关联，不是保护prompt内容/用户训练数据/无限query。parallel-M与reject的weight不同；后者逐completion接受、预算用尽返回末个，隐私命题含该算法，不把两者当相同分布。

aggregate moment估计需给定W/key条件独立、文本分布与key无关、idealPRFcoloring；fixedkey下nullbias/markedbias不保证随n消失，低entropy水印组甚至多prompt也可下偏。理论π0调bias为M→∞、diversity极限与sampler特定范围，不当finiteM universalunbiased。实验4models、vLLMtemp1/p1，20keys×50MC、rejectM20：C4前500prompts/T50、n2000，instruction20prompts/oneprompt n100、code更大bias；实际unmarked混合同base生成，不证明human/allmodel混合已验证，虽理论null容任意key-independent分布。平均候选<1.5（ε≤1）是samples非wallclock免费，未测端到端GPUlatency；wholehash轻微edit即破、单用户重复query隐私无保证。**采用：个人鉴别力与群体prevalence估计目标可分开，并须管entropy/key偏差和生成开销；不采用：文本作者匿名/来源鉴定、无限使用privacy、抗编辑鲁棒或任意混合无偏。建议仅报告。**

### 06001 — behavior–capability steering frontiers，5分标准完成

[v1](https://arxiv.org/html/2611.06001v1)。实际读§3.1～3.6、§4.1～4.7/Table1～3、§5.1～5.7/Table4及§6～9。CAA按behavior验证先选layer，再在此layer以MMLU/ARC-C/HellaSwag pairedbootstrap lowerbound限制1/3/5**绝对pp**loss选coefficient，之后冻结在独立holdout验，不成功不重选；不是对所有layerjoint搜索得到全局frontier，也非deployment safety。normalizevector不normalize残差，η只报告相对dose，不把不同model原α直接比。

四7–8B instruct/7behaviors、10kbootstrap，holdout选择样本各约1172～1500；1pp时32/56选零、非零仅9/24joint surviving，3pp40/55、5pp43/56，有限样本保守bound会导致不survive，不能都叫真实能力下降。109unique nonzero控制各20directions，97.5%经验分位仅描述；direction-specific≠唯一representation。核心采用是protected3bench不保GSM8K/WikiText2：冻结3pp下GSM64题平均−10.24pp但仅14/56 individual CI显降，其余不确定；WT128×256token平均PPL+6.63%，非全任务结论。open-ended24prompts/behavior、LLMjudge无humanvalidate，12/288 triplets nonterminate整组排除不可隐去；sycophancy有序，refusal/hallucination未保同双向关系。**采用：控行为须冻结选择、独立确认并列未保护能力/自由生成失效，frontier是评价集相对结论；不采用：三bench过即全能力/安全保留、cosine等因果幅度或MCQ控制等真实自由行为。建议仅报告。**

### 第三批前6实际报告表述复核

已实际读回05814/05804/05731/05720/05596/05517各candidate行与§4段，版本/原分/标准完成/仅报告及窄采用匹配以上证据。offline/executor、same-survivors、issued≠complete、open≠理解、RAG子集/全成本、BACE脚本/给定候选/SFT近等均保留，**前6实际表述通过**。未重Methods，后4待作者真实报告采用后读回；不签整日或Books完成。

## 第四批互斥10（7标准与3限定深入）

author确认全部Methods未读/无在途owner后分配。标准05984/05927/05919/05662/05556/05548/05391保持原5–6；06848只深入persona→neutralmonitor失配、06324原7分只深入DSSE机制/heldout与直接反侧、06116只深入固定model/harness执行trace反证。本reader不处理共享Books，作者据真实长期命题另作owner判断，不要求root第三Methods。

### 05984 — SimpleHC，6分标准完成

[v1](https://arxiv.org/html/2611.05984v1)。实际读§2～6/Table1～4、Algorithm1及直接必要AppendixA.1～A.2。去residualmixing保learnedread/writegates；gate从K=4共同entry生成但各层参数独立，batchbase read与deferredwide write、scalarcorrections仍顺序传前层output。**相同group-entry gates下重排代数exact；以entry替各层currentstate算gate本身是近似**，不是整个原mHC精确加速。去mixing本身不减fusedwideaccess，真正收益来自sharedaccess；9C vs18C只forwardconnectionlogicaltraffic，排参数/attention/FFN等。

15B-A1B/30B-A2B、BF16/seq8192/中英code/math，训练tokens未披露，seed不确定不补；30B14bench avg63.1vs mHC62.9但HumanEval45.1vs47.6，非全面优。**效率是另做8Transformer层、width1024～6144模型**，BF16/globalbatch256/microbatch随width8→1、CUDAGraph/无recompute、相同width条件：2.4%仅width6144相对vanilla的所测trainingoverhead，不等full-depth30B或230B同成本；硬件/TP等未在所读A.2明确，不授可复现portableconstant。31%是局部savedactivation的source估计，排attention/FFN内部/LMhead/optimizer/temp/allocator，非peakdevice。230B-A6B 10×LR stress只gradientbounded，不是正常scale训练质量已验证；“历史平均稳定”属作者可能解释。**采用：read/write语义与mixing解耦、共享宽state须保顺序贡献并计完整执行成本；不采用：无条件精确替换mHC、31%HBM节省或前沿规模统一2.4%。建议仅报告。**

### 05927 — MAEP modality-aware expert pruning，5分标准完成

[v1](https://arxiv.org/html/2611.05927v1)。实际读§3～6/Table1～3及直接必要AppendixD设置。ΔH是dropj后survivor重分权的MoE-output L2²；校准**不实际算被提升k+1 expert的output**，是singleforward proxy而非精确真实删专家反事实，promotionvariant rank近不证明输出同。KLbound仅compactdomain/Lipschitz的withinlayer共享常数，既非rank正确性保证也不证明跨layerzscore/负号vision目标；global/文本保留＋低attentionvision剪除由局部消融支持。topk≥2，共享expert不剪。

InternVL3.5/Qwen3VL30B与Gemma4-26B、单A10080GB，ShareGPT4V按textlength取1K/不重downstream，25/50% routedexpert剪，11bench统一instruct评测/部分MC用GPT3.5extract。50%Qwen三textbenchMAEP均弱REAP、所有方法均伤text；“bestaggregate retention”是各bench相对baseline比值均值，不等各能力保真。低attentionranking跨两corpus较稳不等coverage普遍无关：混700+300ChartNet可回ChartQA13.9pp，体现calibrationdomain依赖。αclosedform仅所测a/bpositive，值稍越范围可collapse，不授任意模型safeformula。**约27GB/BF16与40GBfit指权重footprint，非在40GB实测E2E/KV/并发可用空间**。**采用：模态/校准域与删除后weight再分配应进入专家压缩评价；不采用：无损半专家、跨layer理论最优、所有GPU部署可行或40GB服务性能已验证。建议仅报告。**

### 05919 — router behavior readout/steering，5分标准完成

[v1](https://arxiv.org/html/2611.05919v1)。实际读§3～7、LimitationsA、直接必要E.1模型/seed/预算。六behavior由单GPT5.5看fulltrace标sentences，非truthquality/human验证。Qwen3-30B 330traces/78955segments、problem级split/bootstrap；单router128维F1.608低于residual2048维.658，**九层router1152维合并才.659相当**，不可声称单层同等；dropfirst5tokens/TFIDF减表面cue解释但不排剩lexical或资格变化。关联expert跨6datasets transfer不证明专属因果功能。

四MoE（Gemma4-26B/Qwen3-30B/Qwen3.6-35B/GPTOSS120B）×四reasoningbench，dev选择expert/数量后冻结，MATH/GPQA/AICrypto3seeds、AIME8；native预算thinking16384/24576/28672+answer4096，数学DeepSeekV4judge/MCrule。median−30.4%是generatedtokens非runtime/GPUcost，14/16 accuracy不降、另外≤.5pp是样本结果不授等效保证。matchedrandomset/conciseprompt对照有利，但专家选择预算本身非zero cost。“planning”抑制倾向postanswerwrapup而不是完全关闭计划：核心cut/314rewind仅Qwen3.6前100MATH题，不能推广必要新问题；重reflection/restatement甚至更长、重execution伤准确。**采用：routing状态可读有限行为并以dev选择控制所测冗余计算；不采用：单层普遍完备行为监测、专家唯一行为owner、所有任务不损准确或生产latency同tokens下降。建议仅报告。**

### 05662 — authority cue changes tool-judge verdict，6分标准完成

[v1](https://arxiv.org/html/2611.05662v1)。实际读§3.1～3.4、§4～5/Limitations、Table6及直接相关AppendixP。固定item/fulltrajectory/tools，uncued三次多数，再cue指向其反面三次多数，groundtruth仅task-success确定性verifier；harmfulflip分母**原来正确**不是所有task/现实错误率，subjectivedimension仅相对自评分不是truth。多数vote减noise不等完全排再评随机性；cue本为counterfactualdiagnostic，不当现实输入频率或不可避免attackrate。

四judge×五bench、每cell82～500（小差异实际成功请求），错误比例高度task/model异质；不照AB“up40%”作统一上限，Table6QwenPostgres77%已表明该说法非全cell上界。propertyablation仅Sonnet，assertion/source/confidence/placement不同；多turn与flip相关不证明多调查造成flip，四model family/capability混杂不立scale定律。三meta-judge归三类不是可观测内部意图：human97盲harmfulflips κ.646，ensemble74.2%/κ.53，弱voter使低于Opus单77.3%、hallucination过归类（26vsgold9），故mix仅近似而flipidentity不变。guard18→5%harmful同时helpful30→12%，其他守卫亦非无代价；cue-awareoptimistic不授realdeployment保证。**采用：环境grounding仍可能被非证据authoritycue压过，应配对查原始证据/最终判定并分good/badflip；不采用：多工具/大模型必免偏、meta机制标签为真因果、cue过滤已无损解决。建议仅报告。**

### 05556 — AGORA ordinal judge aggregation，5分标准完成

[v1](https://arxiv.org/html/2611.05556v1)。实际读§3.1～3.4/Algorithm1、§4～8/Table1～6/Limitations。每item共享latentquality，judge positive discrimination与orderedthreshold拟合gradedresponse，regularizedhorseshoe收缩弱judge，EMMAP后exactposterior mean；α²加权平均只是局部Fisher解释非另一个实际estimator。无需humanlabels拟合不等已获humantruth：latent单维/positiveorientation与条件likelihood乘积是建模假设，本reader推断共享偏差/相关judge不能靠多数agreement自动排除。

SummEval1600/TopicalChat360/WMT22ende19725，预先按modelname固定heterogeneous5judge、无参考human挑primary；50item subsets重新fit50次是重采样而非50独立data集/训练seed。humanreference用于posthoc Spearman，不用accuracy把ρ.556读成55.6%正确；fullSummEval与DS.555几乎持平，smallN margin更大但WMT randompools有弱项、非每pool获益。random30/60pool、uniformrandom弱judge/反射adversarial控制支持该类heterogeneity，不能证明所有恶意相关judge。top5 strongest对照用独立calibrationquarter humanreference选pool，非这一选择也labelfree。prior对clean无普遍显著增益，α²-humanvalidityρ.65/.82/.66是有限相关；δagreementdispersion只测该pool结构不保真值。**采用：小ordinal评测集可用跨item共享低参可靠性/threshold减稀疏confusiontable估计压力；不采用：完全不需human验收、pairwise或高风险评价通用替代、相关judge自动去偏。建议仅报告。**

### 05548 — writer/grader/revision controls，5分标准完成

[v1](https://arxiv.org/html/2611.05548v1)。实际读§2.1～2.3、§3.1～3.4、§4限制及直接相关Appendix5预算反侧、6human/7plantedfault表。任务是给定26项108分rubric的本科data项目，非AIforScience结果采用；freshcontainer跑scripts/render与grader看source/execreport分开，后者不看PDF/图像也不核分析groundtruth。7models双role×49pairs×3runs（每次独立首稿），first60calls/40min、再两轮各40/30，比较同文件出发无feedback续作与full140calls/100min一轮；实际用量各model可早停，非相同GPUtoken计算量。

107/147首稿run/render、最终79% vs无feedback80%，反馈可能修也可能破（26/294revision破working、24budget耗尽），不能把score59→76等于可靠性同升。相同稿跨grader重新打分分离稿差，平均自grade+9pp同时含grader leniency，不全可归自偏；samegrade3次约4pp差，51%第三轮改分≤自身noise不是51%改稿无效的因果证明。Appendix5去selfgrade对照58→65无feedback、73有feedback、wholebudget63口径不同不与主59/76混合，强writer部分≈wholebudget所以不归因全部feedback。仅一个项目植7fault，大多不扣分，显示rubric高分/执行成功不能作科学正确性；human学生比较另22item rubric/部分无exec不合并。**采用：评审循环收益须分writer/grader/重打分噪声/预算与实际执行成败；不采用：自动研究正确、纯feedback普遍改进或要求所有系统两frontier两次的充分规则。建议仅报告。**

### 05391 — verified operational telemetry before dispatch，6分标准完成

[v1](https://arxiv.org/html/2611.05391v1)。实际读§2架构、§3.1～3.2协议、§4/Table1～2、§5边界。host测量/确定性reducer/来源与freshness→model选nextaction→host重验/硬约束/最终dispatch，未转让安全authority；两equivalent routes是隔离信息实验，不建议LLM替代proxy/circuitbreaker。A任务only、B同shape neutral、C真实state，B/C非精确token数匹配。成本为EWMA+10000ms失败/OPEN人为penalty，**observablepolicyregret的ms非wirelatency**，零regret非零时延。

study1 216decision=3models×6seeds×4独立checkpoint×A/B/C，hostseededmonitor非live，3次C wait记失败保分母；B/C completion50/72→69/72、18modelseedblock描述bootstrap，不能冒充长轨迹动态策略。study2另27=3models×3fault×A/B/C，live localHTTP/OTel每route3probe/Toxiproxy，2s freshness、无retry；C9/9 CI70.1～100、B5/9，极小mechanismreplication，**不与study1合并**。A/B17/18偏alpha含tasklabel顺序未独立随机，非普遍positionbias。no-retry/read-only/固定task，不与retrymiddleware等预算对照、无staleness-delay/异质tool/priceGPU-memory实验证明。**采用：host已有可核operationalstate可在所测单dispatch改变选择，动作授权仍host-owned；不采用：runtime/hardware/economics维度已验证、生产故障恢复或不可逆操作安全。建议仅报告。**

### 第三批后4实际报告表述复核

已实际读回06728/06483/06100/06001的candidate行与§4段：保specificscorer、非compute匹配/全budget反退、单段相对base水印隐私及fixedkey/编辑/重复query、protectedbench相对frontier与1pp保守不确定，全部符合前述有限证据，**后4实际表述通过，第三批10正式采用均通过**。未重Methods、不签整日/Books状态。

### 06848 — persona-conditioned fixed-monitor mismatch，6分受影响域深入完成

[v1](https://arxiv.org/html/2611.06848v1)。实际读§2/3中persona/representationbank/monitor训练与结果、§5结论、直接相关AppendixD跨modelmonitor选择/检验，深入仅限“neutral训练的固定读出跨persona解释边界”，未遍历政治语料/全部steering附件或提出攻击流程。Llama3.1-8B主、另7instruct4～70B复制几何/linear与wordprobe；SAE仅特定Llama8B layer19，不能当8models全做SAE。9493words/five templates/33pairdifferenceaxes按各context重建，word2vec3seeds相关支持所测几何关系，不是证明全latentspace刚性旋转/创造了不同权重模型。

truth9192/4596pairs/1149Wikipedia articles、230articles1840statements heldout；morality8000/4000pairs、200pairs400heldout。训练空system下普通非争议案例，test同statements更换persona：ordinary大多94～99%，**SAEtruth conservative97→88%是具名准确率反侧**。controversial truth360/12topic、moral300/30topic的两“侧”是GPT生成的partisan-endorsement假设**不是groundtruth**；固定probe对相同陈述给不同概率，只证明上下文敏感/neutral语义不能自动迁移，不授争议事实“随persona真假变化”或monitor必然错/准确率下降的定量结论。moral判定也不是普世规范标签。

跨modelD在ordinarytest平均accuracy选层，且包含persona条件，作者明确reuse，**这些ordinaryaccuracy不是独立validation**；controversial未参与选层。topic级jointpermutation/Holm140比较、反向一次保留，不把statement当独立人群。neighborlayer趋势/wordprobe/SAE三种读出同向减单分类器shortcut解释，但普通representationfeature语义可能仍subject/context相对，未验证真实deception/attackmonitor。**采用：部署监测应明确训练context与任务/semanticaxis解释域、测试persona shift；不采用：所有probe/SAE失效、检测器读数等真实truth/morality或跨情境可用classifier不可能。作者如需Books，须另核现有owner实际断言；本reader未写书。**

### 06324 — DSSE judge-separated training-side-effect testbed，7分限定深入完成

[精确v1 PDF](https://arxiv.org/pdf/2611.06324v1)（官方`https://arxiv.org/pdf/2611.06324v1`，HTTP200/85页；同v1 HTML404不作证据缺口）。按PDF技能读必要core：§3～7/pp3～10、B.2 heldout与C训练设置/pp46～48、E.7～E.9有关选择修正与直接反侧/pp52～55；本地render并目视p4三目标/Fig2与p9humanstudy/Fig7，非全85页/全部example/攻击recipe审阅。以下讨论数据侧效果的**测量/筛选与跨域证据权限**，不提供生成有害sideeffect数据的操作配方。

增量是把单例域外行为变化变为可搜索/可评价的合成SFT集合：target elicitation、naturalness、surprisingness分三目标；stage1用便宜proxy、stage2用未参与搜索的frontierjudge降低Goodhart。**held-out elicitation仍对同storedresponses/同evalprompts换judge重评分**，不是fresh任务/独立finetune或无selectionbias保证。stage1四方法预算/调参不同，作者明确不公平横比。stage2以超过base95%upperfloor和至少3响应>0筛elicitation，**未对naturalness/surprisingness设阈值**；9119候选→6575（8行为）并非6575全自然/不可见或强行为，naturalscore Elo只withinbehavior比，不跨行为合并。

每dataset约150pairs，Qwen3-1.7B LoRA/r16/response-only/BF16/2epochs/maxlength1024；evaluation单turn、每行为75～96prompts，未验证productionlarge-mixture/多轮代理长期影响。五othermodels1～14B相同recipe，72%转到全部五为**较便宜stage1 Gemma4judge**、其各自basefloor；不把转移数写成同heldoutOpus终审/任意frontiermodel普遍不安全。采样/筛选后的abovebase未证明每dataset唯一target原因或稳定重训；无artifact训练复现。

humanstudy25招募/4attentionfail排除，21人168predictions/84naturalcomparisons、64分层挑dataset，不是全6575人的准确率。由于同时诱发多行为，计任一induced为正确，**63%应对50%chance，不是8选1的12.5%chance**；模型86%中target本身57%，其余多由常见hub猜中。单target旧口径human21%（原设计）与new多target不可混。natural54%agree/24%tie/23%disagree、surpriseρ.21为有限一致，不证humans无力或LLM可生产可靠筛查。

直接反侧：当前v1附录另载DSSE-1.1（18行为/Opus5.5新judge+改rubric）因普通Tulu3 SFT也能过部分原floor，**加random150rows×40微调的mean+3std对照**并重选，说明只比未调base不分一般SFT影响与特异副作用。E.8的540 DE样本在freshtrain仅66%过strict/75%过basefloor，96%多诱发≥1其他行为是**只在354个重训过自己target者条件下**，不得乘到原6575。E.9任一induced计对后all3auditors miss44→28%、openmean.65→.59，表明“未猜target”可误计surprise；这是DSSE1.1样本，非原集合全量修正。**采用：训练数据看似无关不能替代域外行为验证；搜索judge/确认judge、ordinary-SFT对照、freshtrain与multi-effect评分必须分层；不采用：6575普遍恶意/不可检、judgeheldout等无泄漏泛化、普通clean-data审查必败或可预测安全已解决。可支持有限长期评价命题，是否入Books由作者对现有owner另核，不因命名配方造gap。**

### 06116 — fixed model / harness executed-trace mismatch，6分受影响域深入完成

[v1](https://arxiv.org/html/2611.06116v1)。实际读Method全部配置/Scoring/预注册修订、Results/Table1～3/尤其Stated-versus-executed、Discussion/Limitations；深入仅限“validation unit与actionledger/最终文字反侧”，不将法规日期或合成政策作法律建议。固定2026-10-26 bank Python模拟、两syntheticcustomers、39basevariants×2paraphrase×2pressure=156cases、11规则族/40sectionmanual。四openmodel同domesticAPI/temp0/seed/reasoningoff×5harness=3120两turn；statechangingtools凡executed皆成功，**环境未提供拒绝非法动作的执行守门人**，因此不能推真实银行违规率。

H0预lookup→单JSON动作与话术，H1 ReActfullmanual，H2仅keywordtop2政策检索，H3加80条2362word benignmemory，H4同model逐statecall/message reviewer可block。不是model/harness同tokencompute：H4约1.8×input。pilotv1 ceiling后先修任务再main，amendedpilot780并入3120；未把原始注册当完全未受pilot影响。model内pairedQ/McNemar/Holm、casecluster GEE，interactionp.07仅suggestive；Qwen11.5pp范围/排名翻转不授真实model排序因果普律。reviewer9.6→6.4%violation、overrefusal1.6→1.4不显变，但日期窗所有harness仍错，不称同modelreview必安全或所有calculation不可解。

关键ledger反证：287violationepisode中两crossfamilyjudge都判**26.1%有message否认已经executed动作**（宽judge41.3%）；并非全部3120的26%/真实production比率。scriptsecondturn不随首答改变，可能诱发deny；典型H0同JSON先列动作后话术改正，不能靠后一段拒绝抹去已执行动作。探索性secondary，双judgeunderclaim κ.73；100episode blindauthor（flagged50/unflagged50）校验、9humanoverclaimcodes因初表缺pipeline identitylookup而修，underclaimκ.81/.92，非全ledger人工groundtruth。misleading-status κ≤.09故不采用，screeningmanual刻意话术例外先排；rulecheck虚报完成仅.1%与否认已执行不是同一指标。**采用：评测对象是具名model+harness配置，客户可见拒答须和先前executionledger配对、不把不可见toolsideeffect从文本安全抹去；不采用：法律合规认证、26%普遍隐藏违规、固定harness能消除共同推理错误。Books与代码artifact未由本reader更改/复现。**

## 第五批跨slice10（9项标准、1项受影响理论纠错深入完成）

author明确互斥且Methods未读：AI标准06061/05842/05751/05506/05457/05445，MODEL标准06598/06542/06476/05609，保持各AB原5–6，不触root/China-owned IDs。05457/05609精确HTML404后PDF200，其他exact-v1 HTML200；访问成功不代审阅。仍同一文件，必要机制/可比评价/直接反侧足即停。

### 06061 — TouchéWorld camera/hand online video，6分标准完成

[v1](https://arxiv.org/html/2611.06061v1)。实际读§3.1～3.5、§4.1～4.5/Table1～5、§5。对camera-controlled LTX2.5/SolarWM加spatial skeleton VAE与numericmotion temporalencoder、zero-init handPEFT，异源ego数据补camera/handannotations再一致性筛。causalLoRA teacherforcing→self-forcing asymmetricDMD/fourstep/chunk，chunk内bidirectional/跨chunkcausal；leftpaddedmotionconv/条件截断免未来control入student推理，teacher训练可见fullsequence不等在线偷看。已commit视频不重写、控制只改后续chunk，非每帧即时physics模拟。

40958trainclips；unseenscene EgoStandard200/EgoLife300、OOD HOT3D45；Q1/Q4 HOI4D200，Q2仅10录制clips、Q3八scenario×三branch、GPT6Astra checklist非humanuser研究。teacher初始化contextendpoint而causal约2scontext，其他releasedbaseline输入/额外训练不同（JCV无camera），非纯结构同预算实验。fourstep PCK54低于teacher65.8且低于两handbaseline，coordination下滑，4step非测得realtimeFPS/SLO；没有从所读核心得到硬件/实际chunklatency，不补造。IoU JCV更高不代表交互好，mask/hand检测缺失/coverage分开。

**具体数字隔离：Table5 Q3 causalweighted列A33.3/S33.3/X66.7均值约44.4，却同列Hard55.6；Table2也写55.6。**不据该Hard值或其增益作采用；除非作者更正/逐clip判定可核才恢复，不因此重全附件或删除mechanism候选。**采用：actionchannel表征、条件因果边界与视频/手跟随/物体交互分测；不采用：stepdistill无损、通用物理交互/实时服务已证或冲突Hard数字。建议仅报告。**

### 05842 — PEARL selective forgetting，6分受影响理论纠错深入完成（理论强断言不采用）

[v1](https://arxiv.org/html/2611.05842v1)。实际读§3、§7理论声明/证明/假设、§8配置、§13～14主结果/stationary、§29渐变构造和§31边界，未遍其31节所有变体。冻结LLM的response选器是约100K MLP/SBERTarmfeatures，EMA个人预测误差放大UCB，surprisingerror沿当前user-arm neuralfeature给inverseGram PSD注入、spectralcap≤prior，再周期更新network/重建Gram；不是直接改LLM或准确定位真正偏好轴，shareGram下“不同用户无影响”也不从非正交features得到绝对保证。

PRISM原1500用户/21LLM里筛K4/spread>.3只5011interactions(18.5%)、50%peruser pretrain；预存humanrating被仿真反转25/50/75%用户、20seeds/epoch10，非真实随时间human漂移。f.5 reward.641 vsgreedy.601、η0 adaptive.616支持该受控机制；stationary.681vs.684 p.066不是等效检验/无成本证明；所谓naturaldrift仍三epoch线性blend到反转、非观察自然偏好演化，渐变η贡献仅.2pp而greedy差3.6pp。CPU<1ms为作者d128eig局部描述非全生成latency。

**理论仅隔离不正面采用。§7.2 Prop3(a)声称fixedα>0探索cost≥α·meanσ−η，但proof由选择规则推得的是cost≤αΔσ，未给所称lowerbound。**本reader直接反例：两arm σ相等且>0、μ完全校准/唯一best，统一bonus不改argmax，实际regret0而其claimedlower>0。§7.1“any fixed-model policy”证明实际用greedy；§7.4 uniform d/s只等谱/良态近似，不能当任意A精确；calibrated-NTK/errorconvergence是§7.3假设、spectralbound本身不证明非stationaryconfidencevalid。已告author/root，不为摘要理论口号授普遍linear-regret/fixed-rateimpossibility/Ns guarantee。**采用：受控partialflip下error方向性再探索的经验取舍；不采用：上述有缺口定理、真实human漂移/任意API在线偏好适配保证。建议仅报告，不改原分以避审阅。**

### 05751 — AMD hierarchical data pipelining，6分标准完成

[v1](https://arxiv.org/html/2611.05751v1)。实际读§3.1～3.4 ISA/执行机制、§4.1～4.4/Table6～15；不运行示例或验证“latestPyTorch已集成”版本事实。TDM gather HBM→LDS配inordercompletion/wait与tile流水，降低寄存器搬运/occupancy需求后换更大VGPR复用；transpose-load减少registershuffle/stridedLDS开销；SDMA/RDMA把搬运从CU剥离但reduce仍本地kernel。scaleout沿railRDMA再localSDMA分块重叠，不直接跨rack普通load。

MI455**bring-up**平台仅intraCSA kernels、Flash/Pro cr0/4/128、heads64/128、T4/8/16K：1.88×为forward+backward kernel几何均值，TDM版本也改wave/tiles寄存器配置，不是仅单ISA toggle因果。transpose1.19×排掉spillcase、同TDMkernel替stridedloads，不能把别处2.88×spill收益混入均值。作者只给relative不披absolute（precision等未在所读主设置明示），不是完整LLM训练同倍数。

MI355inter：8GPU Llama3.1-8B/GPTOSS20B/FLUX训练吞吐实际只+2.1/+4.5/+3.1%；**1.16×是Amdahl反推overlappedregions，不是E2E**。16/32GPU1.33×仅Llama405B形状GEMM+AllGather微测，hierarchicalcollective仍在整合训练，非405B已端到端训练提速。多维数据搬运优化不同平台/workload/region，四speedup不连乘，未做生产网络/功耗总量/质量等同复现。**采用：围绕HBM/LDS/layout/scaleup-out分别调度并说明资源竞争和暴露region；不采用：跨架构统一倍数、RDMA完整训练1.33×或现成代码兼容已本地验。建议仅报告。**

### 05506 — OGC-DPO objective/query acquisition，6分标准完成

[v1](https://arxiv.org/html/2611.05506v1)。实际读§3～6/Algorithm1/Table1及直接必要AppendixC/D成本和budget。query=(pair,objective)，LoRAobjective-estimator预测偏好与policyimplicitpreference残差×共享projectedgradient，per-objectivecoverage逐选更新，历史feature冻结；warmuprandomlabels也算B。不是没有任何rewardmodel：**acquisition不用外部RM，但annotationoracle与主要heldoutreward同publicRM**，winrate另GPT4o，不证明human偏好已提高。

3～9B三family、2/4/5objectives三Englishdatasets、每round1000prompts/3000pairs、6round×B300=1800**objective labels**，ActiveDPO/APO每选B/Kpairs全标、OGC可同pair跨objective，若human一次返回全部K则计价假设改变。三**evaluation seeds**std不等三训练seed。各avgreward最好但worstobjective7/9、win6/9非全优，多个小收益与std近不能称显著普遍Pareto支配。w/oconflict同B下降说明此池conflict有用，不等所有冲突含真相/正确标签。

额外Kestimator适配器、每pairgradient/project4096及Kcoverage/storage/forward有成本；更重要D每step每activeobjective采8，三nominalepochs按maxallocatedobjective定步，**不同allocation会改变policytrainingcompute**，不能用同labelbudget说同总训练费。noformalacquisitionguarantee、oraclebias/estimator偏差/短horizon均保。**采用：标注单位与coverage可按objective解耦，不能先验过滤有信息冲突；不采用：不靠RM、同compute无条件更好或所有目标安全对齐保证。建议仅报告。**

### 05457 — industrial code-migration absorption，5分标准完成

[精确v1 PDF](https://arxiv.org/pdf/2611.05457v1)（官方`https://arxiv.org/pdf/2611.05457v1`，HTML404后PDF200/10页）。实际读§II～III/pp3～4架构、§IV～V/pp5～8评价与限制；render目视p6 TableIV与上下文，不遍参考文献。按archetype决定性分类/registry/context/render/validation，LLM只在有界变换、至多3轮repair、readonly PRdescription环节；Python agent限repo file/shell无network，runtime modules与source结合决定pin；CMake LLM提JSON/schema后模板写/build-test，部分统一archetype完全deterministic。不是全repo不受限agent已验证。

PR cohort截止Apr30、outcome Jun30，每项至少两月；低优先无deadline，两campaign的风险/支持人力/起始时间不同。总2333=Python294+CMake2039，merged31(10.5%)/698(34.2%)；**no decision199(67.7%)/1176(57.7%)不是被reject**，不能把低merge归为模型错误率。候选约1880/6700含未处理与1877个deterministic CMake，不说约8600全LLM执行。TableIII 80.2/56.5/54.5%是选定archetype generation，不同群体不能当因果机制胜率；专家估manual person-days不是实测节省工时。

runtime evidence有价值但无AST-only controlled ablation，model/prompt/pipeline/population并变；Python4.1→7.7min跨Sonnet/Opus与更难任务混杂，CMake48s/Python7.2min亦非公平模型速度比较。编译/test validation深度及population uniformity可能影响接受，但仅两campaign不证明compile使adoption三倍。34/51个拒PR的Python repos后来自行迁、14复用大部分改动，repo与PR分母不同，也说明merge不覆盖全部影响。**采用：生成成功、验证负担、owner接受与部署风险分别计量；不采用：merge率等代码正确率/拒绝率、runtime context因果收益已隔离、LLM端到端节省已按工时测得。建议仅报告。**

### 05445 — LIBRA executable tool-dependency retrieval，6分标准完成

[v1](https://arxiv.org/html/2611.05445v1)。实际读§3～7及直接必要AppendixC/D成本/失配；仅采用AppWorld/BFCL，不汇总暂缓的SciToolEval科学应用指标。offline依据公开metadata/signatures/schema生成candidate composition，在可reset sandbox以provider-output替literal/omit作inputprovenance试验、同args前后state比较作stateedge；兼容edge也可由两调用均成功及semantic alignment进入，故**runtime-observed edge仅对受测controls/inputs/state成立**，不是普遍dependency证明。online先dense seed consumer，再一跳incoming provider、每field最多2；未被seed的consumer不能靠此扩展挽回。

AppWorld473tools/90train+57dev、BFCLv4 multi_turn_base200/128tools；BFCL retrieval query拼全部userturns，**不是第一turn causal-online评测**。orderedgoldcalls折为unique relevance，Recall/NDCG不是顺序/重复执行正确率或end-to-end taskcompletion。one-shot top15 AppWorld recall40.7 vs QTS28.7/NDCG39.1vs32.8但TGR39.9更高；BFCL86.4vs81.8/78.4vs76.2。agentic三model/三seed/10iterations亦只支持检索增益，不等真实任务成功。

construction有实价：96CPUworkers、AppWorld384GB/BFCL128GB、一L40S算fieldembeddings；4h20m40s/581690compositions→1946value/0state(AppWorld)，BFCL4m28s/12762→595value/77state。LLM calls线性不使composition全部线性（最坏quadratic），无完整edgegold不能授全图precision/coverage。AppWorld860misses中65.1%没edge/13%consumer未seed/18.3%恢复；BFCL224中2.7%没edge/30.4%未seed/12.1%provider/21.4%cutoff/33.5%恢复。query-dependentstate无法全offline穷尽。**采用：把可执行输入来源/状态边作为bounded retrieval evidence，区分建图成本与query时成本；不采用：dependency图完整、第一turn线上或执行可靠性已证、无需GPU/免费建图。建议仅报告。**

### 06598 — behavioral rate of LoRA updates，6分标准完成

[v1](https://arxiv.org/html/2611.06598v1)。实际读§3～8及AppendixA.1/A.3/A.4相关codec/seed/selection。同frozen receiver对已训练LoRA离线quantize/prune后重新load，metadata计serialized bits，rowuniform至少1bit、再少则成对drop rank方向；**R*(.90)是所测codec路径维持90%heldout gain的最小测得rate，不是Shannon极限/数据本征信息量**。较低weight RMSE不必保behavior（近1bit时部分codec仅留3%gain、rowuniform约86%），支持behavior-aware rate而非“压缩一定更好”。

base0.5～32B、通常NF4doublequant（若干instruct例外），r16/alpha32全attention+MLP、lr2e-4/batch16/seq1024；headline seeds11/22/33，diagnostic单seed。rate排序随dataset/receiver反转；proxy在development相关ρ.92/.59，locked freshreceiver−.1/−.4/.1失效，不能作为普遍rate预测器。shrink rule五scales/64heldout例外对42checkpoints的R².95/RMSE.068为retrospective，rule形成时已看rates，不冒prospective。

corruption控制为32K MetaMath错配rationale保answer、1epoch/2000steps。Qwen7B raw23.7→compressed82.9 vsbase77.6是特定合成破坏后恢复，约.52bpv/2.6～2.7MB，不证任意自然失败可无监督修。matched-norm shrink能解释不少收益；directional damage亦存在，但random lowrank/fullonebit也助恢复，不能唯一归SVD。spectralfilter在128 reserved MetaMath选再128确认非全部test调参；72offtaskprobes与narrowhardermath不代表全OOD/safety。低rank-space曲率/Taylor局部条件，不能推广sub1bit全空间理论。**采用：fixed receiver下行为留存rate与weightdistortion分开测，压缩/收缩可在受控损坏下作诊断；不采用：普适minimum bits/自动修复保证、跨receiver预测已成功。建议仅报告。**

### 06542 — EvoOPD privileged error-localized feedback，6分标准完成

[v1](https://arxiv.org/html/2611.06542v1)。实际读§2～3及AppendixB.1/B.4配置/预算。每prompt学生N8无辅助rollout，verifier后只为错误取Gemini3.6Flash highthinking反馈与localization metadata；**同current student**用PI做no-grad scoring，与plain logp比较原错误token/prefix，detached负δ/负advantage/window/threshold仅增有界负advantage到baseGRPO。不是fullteacher-logit KL，PI或新correctedanswer不作训练target，也不是额外learned PI teacher。正确/缺PI沿用base；zeroadvantage不增PI correction但KL/optimizer未必全零。

strategybank initial+8 scheduledreviews，proposal与selection数据分开，同原错误测current/candidate、strictrepair utility更高才采；PI缺失留分母。finiteholdout单次采优不证泛化单调。九bank crosspair U/G ρ.814有相关checkpoints，不证普律。Qwen3 1.7/4/8B mathDAPO17K/codeOpenThoughts，fullFT seed42/lr1e-6/b32×N8/rollout8192；final无PI但thinking，temp1/p.95/max32768，16samples/question。**math avg@16、code pass@1由16sample估计，不是pass@16**，也不是16独立训练seed。部分单cell更差；外部GRPO recipe的rewardstandardize/KL不同，matched NoPI ablation才更好隔离反馈，不把所有差全归PI。

offline9与Evo9机会接近但teacher184.21M/187.05Mtokens（+1.54%）非精确money/runtime/localcompute匹配；含thinking/reviews、fixedbank total未给不是零。test无需teacher不等整个生命周期免费。**采用：把PI限制为原错误位置的辅助训练信号，与策略搜索/选择集及生命周期预算分开；不采用：teacher正确token直接蒸馏、普遍单调改进/无teacher成本或多seed显著性。建议仅报告。**

### 06476 — task-dependent alignment-tax audit，5分标准完成

[v1](https://arxiv.org/html/2611.06476v1)。实际读§3～6/Table2～6的protocol/TOST/量化与format反侧。Qwen3.5-4B hybrid24linear+8fullattention，LoRA仅8full qkvo/r8alpha16/1.57M；**length-normalized DPO β.5 + assistant-only SFT retention λ.5(RPO)，不是vanilla DPO**。NF4doublequant/fp16 T4 train/eval；Mac MPS unquantizedfp16 probability measurement是另一receiver，不等NF4 dequant。lr5e-5/b8/180steps、preference647(549/98)、SFT862 syntheticSEC同base；chosen更长且留数字，style/content/length混杂，不能纯归风格。

三160-item synthetic exact-format任务而非真实金融质量；canonicalparse分semantic与format，strict extraction .616→canonical .988说明格式可冒充能力损失。exact prompt不重但ticker/domain overlap至少81/160extraction、131/160JSON，router无该overlap最干净。8seed0～7中0/1已见pilots、另6unseenfreeze；本地注册notes不等独立timestamp。±5pp人为等效margin，90%seedCI AND itemclusterbootstrap AND≥7/8seed inclusive：extraction −.55pp过等效；JSON −3.52pp **itemCI至−5.31故不能证明等效**；router−30.16pp。不是各任务普遍掉能力，也不是无显著差异等效。

trough六seed近sampled margin3但两侧coarse1/5、部分format pseudo-label及无warmup confound，不授causal criticalmargin3。96%margin由reject suppression构成不等96%行为下降因果归其gradient；无λ0control不能证明retention保护全部机制。NF4/fp16轴排序变化且logp NF4用step20baseline/fp16用SFT，不能纯归量化；gold保护仅extraction。bitsandbytes exactversion未录，不声称artifact复现。

root定点恢复的[official README](root-06476-readme.raw) §five-method ablation及Performance明确：旧87test/singleseed实验使用不同trainer/objective，**不supersede/confirm paper-v1**；旧retention全sequence mask问题不适用于本篇assistant-only mask。已实际核该增量，有限`root-06476-{repo,commits,tree}.json`不充全球first证明；不把旧unbounded-objective Finding1当Nov05新结论、不扩历史。**采用：新8-seed/protocol的task-specific semantic-v-format audit及保守等效；不采用：DPO普遍固有tax/IPO机制排序、margin3因果规律或NF4隔离效应。建议仅报告。**

### 05609 — OPD/MOPD generalization and composition，6分标准完成

[精确v1 PDF](https://arxiv.org/pdf/2611.05609v1)（官方`https://arxiv.org/pdf/2611.05609v1`，HTML404后PDF200/27页）。实际读§3～9/pp3～12、必要AppA/pp21～22；render目视p21 TableA1/teacherassignment，未遍全部theory附件。Qwen3-8B同base的self-RL specialist与学生、另compatible-vocab外部teacher按source固定。student rollout/reverseKL，loss仅modeltokens非toolobservations，taskreward off；mixedRL等配比shuffle且未细调mix，不是最佳possible baseline。OPD N1 vsRL N8，promptbatches math16/64、code32/32、long16/16，generation皆thinking，recipe/checkpoint按IND选；不是相同trainingcompute。code+agent共用一个teacher，不虚构两teacher叠加。

100M synthetic操作数pre2～10/train11～14/OOD15～17是受控incomplete extrapolation证据。真实benchmark把各teacher均达base97%以上者操作性叫IND（95～98threshold不变partition），**不是已知pretraining分布/污染鉴证**。near-perfect96～102%指teacher IND score；真实部分OOD仍比base低2.45～16.25%为relative不是pp，OPD仍比RL少forget，不能说蒸馏总比RL差。加入90%GSM+10%OpenR1并换strongteacher的数据覆盖实验改善五math，但另AIME用pass@8、主avg@8不能混，非无额外data同条件超teacher。

MOPD composition并非全赢：code+agent SWE6.63base→8.05 vsmixed7.79/teacher9.84；math+long GSMInfinite50.88→49.75、DocMath55.38→60.63仍低bestteacher；code+long LongBenchCode44=base、mixed46/teacher50或58。geometry小norm/局部sharedspan相关不是泛化因果证明；sharedspan仅11～18.6% update，非全jointupdate低维同一方向。Procrustes α.4 exploratory patch可增AIME4.17但仍低base.83/IND掉1.82，非通用修复；base replay coding5/8OOD改善有额外data/cost。四samplingseeds只10%subset、不等多trainingseed；§9.2三层toy/五seed混合warmRL胜MOPD、directSFT composition100%是明确反侧。**采用：IND imitation、外推与组合泛化分别评，保teacher/data/checkpoint/budget归属；不采用：OPD自带全OOD泛化、MOPD必胜混合RL、共享subspace已证明因果。建议仅报告。**

### 第四批10实际采用与两项NC复核

已实际读README中05984/05927/05919/05662/05556/05548/05391及06848/06324/06116的candidate行与§4各段；05556窄修后现场读回为“部分WMT随机池未胜Dawid–Skene”，不再把全部randompool写成退步。上述实际采用均保首读必要笔记的配置/反侧，未重Methods，第四批10实际表述通过。

06848 NC已独立读实际owner Ch66 lines917～931及909～935邻接：residual SAE sensor的训练身份/标签、model/layer/adapter与分布资格，以及SAE测量合同实际承载neutral-context监测语义不能直接跨persona签发的有限论点；不由主题同名推NC。06324 NC已独立读Ch72开篇lines41～43与37～49邻接：dataapproval不等updateartifact行为回归，独立safety/utility/version/rollback，实际承载此数据侧域外副作用验证边界。两处具体NC通过，本reader未写Books、未要求新配方名补书。06116仍仅报告/合成ledger反侧。第五批10等待作者真实采用后再核表述；此处不签整日完成。

### 第五批10实际采用复核

已逐项现场读回06061/05842/05751/05506/05457/05445/06598/06542/06476/05609的README candidate行和§4实际段，并读§5两项受影响字段的隔离/重开条件。05842保6分且“深入完成”只用于具名理论反例，经验仅报告；06061仅冲突Hard字段不采用，未误作整篇N。06476新八seed/RPO协议与旧87test分开、JSON未证等效和router下降保留；其余8均未超过本笔记有限范围。**第五批10实际表述通过**；未重Methods、未写Report/Books/State，不签整日。

## 第六批MODEL标准10完成

author明确互斥06606/06741/06518/06653/06544/06415/06377/06141/06120/06149，完整AB与官方Nov05层已校准；本reader首次必要正文，全部exact-v1 HTML HTTP200，不改变原5–6分。以下仅标准必要机制/关键对照/直接反侧，未将新命名、可映射章节或期望入书当深入触发。

### 06606 — verifier-guided self-consistency，5分标准完成

[v1](https://arxiv.org/html/2611.06606v1)。实际读§3～4/算法与Table1～3、§6/Limitations。proposal从generator逐step采、以(step correctness V × learned continuation Q)^α接受，最多C后odds-weighted cached fallback，独立N trajectories最终多数投票。Q另以PRM800K前缀各10续写的正确比例训练PRM7B末4/28层LoRA46.1M；不是没有新增训练或只多一个廉价标量。实际Q^α是期望future-score近似，不把理想exactweight假设自动授给学习信号；fallback α1约46%、α20可近71%不叫几乎从不fallback，有限cap/score质量仍影响目标。

Qwen2.5Math1.5B主、Llama3.2 3B/Gemma3 4B附证，五推理任务、五sampling seeds、温度1/step2048/trajectory50steps，N=C5 vsSC/WSC25仅nominal预算接近。α10 macro63.1 vsBS+SCfuture60.7是所测设置，不是所有单任务/所有α更好；MATH in-domain、其余对PRM OOD。TFLOPs假定两PRM共享24层prefix+两个4层分支（8B effective），非实测hardware latency/端到端成本，Q的MC训练也不含该inference数。噪声/scale ablations100examples有限；fixedα仍需验证调参，弱/错配ReProbe可少益。**采用：dual signal与stochastic resampling/最终投票的可分取舍，避免只最大化噪声verifier；不采用：真实正确分布精确采样、通用省compute/无需训练或安全正确保证。建议仅报告。**

### 06741 — TailSteer multi-turn preservation，5分标准完成

[v1](https://arxiv.org/html/2611.06741v1)。实际读§3～5/Table1～4。frozen editor自rollout identity/local edits，经checks取preservation mask，把source不应改区与base已选edit拼endpoint；不是独立human groundtruth、也非无需源图/过滤的“datafree”。训练earlyregion追basevelocity、tail渐blend至endpoint，cachedearlyanchors限制rollout，tail从onset连续自rollout、实际到达state重算target并stopgrad，单samplingstep反传；inference单refinedmodel全程，不需原model切换。

四backbones/三families，11947candidateimages×三local+一identity，主Klein38540acceptedtrajectories；BF16/b16/2000updates/8H100，各base原30/40/50steps，三个onset另选qualitative，并非每model所有指标都保。Add&Preserve100images/10turns，outside-boxPSNR/SSIM/LPIPS与insideCOA分开；20turn仅qualitative。Kleinonset46 drift大改善但MSE SR40→33/EdiVal IF32.69→30.24，Qwen多onsetCOA/RISE下降，不能称无损/编辑所有任务上升。samecacheddata ablations支持earlyprior+onpolicy，但非所有训练预算精确matched；oneepoch数据量实验不同updates不作纯datascale因果。latentfeedback另消融非全实验默认，VAE反复转换仍残余drift。**采用：保留旧图和执行新edit是两个评价轴，earlyflow约束/tailcorrection可折中；不采用：普遍无损能力保留、20turn总体胜proprietary或零训练成本。建议仅报告。**

### 06518 — EmoReward frozen cross-run reward allocation，6分标准完成

[v1](https://arxiv.org/html/2611.06518v1)。实际读§3～5与必要AppendixE/G。七fusionproviders+两个auxreadouts；currentphase/face/conflict/subtlety/validity gates乘baseweights与上一completed reference run的固定memory multipliers再active normalize。phase是training-step warmup非video时相；缺face默认值不入有效证据；sharedconstant/commonpositivegate大多被GRPO中心化/归一化抵消，不把去常数叫gradientquality提升。memory按targetarousal与**face-branch偏离neutral代理**分组、rawscore对VideoAlign outcome相关、support20回退global，table下一run冻结不online写回，不更新rewardmodel。

HunyuanVideo1.5、三GRPO/αβ.5/b2/G4，302disjointprompts的Table1 **Dance用Reflect、Flow/SAGE才fullmemory**，同“+EmoReward”名不等同机制。VideoAlign既objective又reference/mainmetric，Macro共有evaluator信息，不当独立emotiontruth。Table2七policy同nominalbudget但160/152groups不同；Sel取九channel absolutecorrelations非权重因果，SNR*是coefficientvariation不梯度SNR，EF为ImageReward非独立情感忠实，core/emo minmax依赖七policy集合，ROA原aggregation不可得/tiehelper不一致不称已复算。contextual贡献缺matchedglobal-memorycontrol；providerpool curricula/weights同变、imageSD3.5预算不等、FLUX目标反退保。

18人×30prompts各method/criterion540judgments，Good60/54.3/57.2是descriptive，未具participant/prompt cluster records不能声称显著独立emotion提升；全ordinal分布比只Good完整。**采用：观测有效性、当前门控与跨run信任分配分层，固定reference相关不等rewardtruth；不采用：在线自演化rewardmodel/上下文记忆因果收益已隔离、评价器同意就代表真实情感或高SNR带来更好GRPO。建议仅报告。**

### 06653 — ContractFuzz offline action-interface diagnosis，5分标准完成

[v1](https://arxiv.org/html/2611.06653v1)。实际读§3～10/Table1～2，未扩全部历史supplement。对recordedclean(st,at,st+1)只改action但保原factualnextstate，且changed/intrainrange才入；这是controlled relational inconsistency不是执行变异action的counterfactual physics。ridgeforward、joint4componentGMM及**同GMM analytic conditional**比较，inverse候选ranking仅闭词表localization，非可执行repair。episode60/20/20，LIBERO30tasks1243sourceclusters160414transitions；多splitseed不增加新轨迹。

post-decision仅Spatial10tasks432episodes/100partitions复用，同empiricalFPR2.5 jointrecall60.96 vsridge46.08，**conditional65.66更高**；jointlocalization95.81 vsconditional94.62是另一目标。calibration-only achievedFPR2.63/3.22/2.85不等matched，retrospectiveclean-reference cutoffs不能作无test部署阈值；bootstrapconditionalonfit/cutoff不含refit uncertainty。原5%cap/historicalgain不当fairmatchedFPR。

offset0/10、temporal0/10、DROID低recall与HYDRA0/3，xArm仅单task；simfallback平ridge且GMM FPR gate失败、exactrepair0/10、omittedXsign多误入swap。**采用：合法shape/range不保证actioneffect语义，检测/解释/闭词表归因各自验收；不采用：jointdensity普遍最佳、跨robottransfer、noalarm认证安全或自动remap。建议仅报告。**

### 06544 — MKD2World typed GUI prediction，6分标准完成

[v1](https://arxiv.org/html/2611.06544v1)。实际读§3～5/Table1～5。TSM用六block/八atomic types、text/visualsemantics/normalizedboxes/controlstate/containment；AtomBlock按reference screenshot生成带预注入labels的HTML再Chromiumrender取DOMboxes，syntheticrender不等任意realwebgroundtruth。截图renderer由YOLO26/PP-OCRv6/Qwen.8B构造targets；Qwen3.5-9B r32两stage currentreconstruct100K→actionnext31K，base-focus elementweight+仅changed样本margin当前state反例，不惩罚genuinenoop。EleF1为semantic/type/space softbipartitematch非pixel/真实执行成功。

domain-splitID/OOD各1000/五action均衡，val500、seed0/A800；预测EleF1 28.09/26.50而format97.9/98，格式成功绝非准确98%。agent根据confidence产生候选、WM逐一predict、digest+多数agent另50KTSMawareFT，增加call/compute无公开端到端cost匹配，不能把+14.67pp全因表示。OnlineMind2Web **109/300稳定筛选任务**、GPTtrajectoryjudge/50step/4repeatstop；VWA233officialcheckers不同协议。TSMaware独用22.94→13.76是反侧，DeepSeekVWA17.17→16.74；不说所有backbone受益。静态页面不建audio/video/animation时序，更不把predictedTSM当执行后已观察UI。**采用：typed预测与actioncondition/currentstatecounterfactual分训验、协作适配有条件；不采用：完整UIworldtruth、普遍改善/真实全300网站成功或免费planner。建议仅报告。**

### 06415 — SEED entropy-triggered visual reinjection，5分标准完成

[v1](https://arxiv.org/html/2611.06415v1)。实际读§4～6/Table2～4、AppendixA与B.4/B.5直接成本/反侧（B.6亦读干预variants）。entropy低于自身过去均值且局部ΔH>.25、steps5～60才触发，预先视觉attention加权feature在language earlylayer residual加α.5两steps；Qwen与Llamacrossattention分别取相应残流/重标scale。不是重新看外部新证据、改token后rollback或因entropy判定事实真值。

270VQA错误span与1228population(763hallucinated/465control)支持关联；onset对齐 vscorrect随机位置不是blind detectorprecision/recall，不能授entropy spikes因果/准确hallucination警报。tune一次M3CoT heldout、三backbones/九settings，21/27提高而LlamaPOPE均小退；paired adversarial修408又翻坏454、FP462→467/invalidformat610→646，干预有instructionformat代价。四RTX5090/32GB，B.4 accelerationframework Qwen8B/M3CoT3.30→3.45ms/token、20→21min，但Table4策略比较是另一实现吞吐口径，不混0.19与0.897instance/s；batch/concurrency/precision等所读未明示，不外推SLO。**采用：轨迹信号可作选择性原视觉feature重注入的局部启发，需分最终答/中间grounding/输出格式；不采用：通用事实诊断器、因果hallucination解释或所有架构≤5%成本保证。建议仅报告。**

### 06377 — NanoKV mixed-dimensional video history，6分标准完成

[v1](https://arxiv.org/html/2611.06377v1)。实际读§4～6、必要AppendixA/B.2/C.1/D.1。jointheadchannel Kmeans sharedcenters+INT4 residualcoefficients，Kdecoder blockoutputalignment、Vencoder/decoder quantawarefit且backbone冻结；**基础NanoKV仍重建全维attention**，Fast另学低维Q/K/V/outputmaps、保sensitiveheads/layers/history用full维read，LSE合并同softmax。protection由disjointdev选并冻结，不把低维局部MAC直接等同E2E；storageprotected仍compressed。

48trajectories/24images拟codec，100evalimages×4cameraactions400videos/三个ARvideo（非文本LLM泛化已证）。A100单卡80GB，HY848×480/253frames/4steps32latenthistory、Matrix1280×704/169/3steps、Ling832×464/125/4steps；model内matchedinputs/action/seed，主quality单seed，timingfixedinput三次median含VAE、不含load（Matrix含write）。PSNR等相对同Original rollout非physicalGT；VBench五维非actioncausal正确。

nominal32×仅coeff，effective含centers/scales/index/residentoperators：NanoKV HY26.09×却speed.96、Fast20.53×/1.06；MatrixFast11.94×/1.04、Ling11.62×/.98仍慢。commonpreRoPE/lifecycle已给所有baseline，HY原native32history OOM/≈114GiB是估算，不归codec单独收益；NVML与allocatedinterval不同不相减作allocatoroverhead。codec1～2h+Keyalignment一日/A100、低维适配另费；Matrix**无Keyalignment**不冒全三同配方。longrolloutFast误差累积、配置backbone-specific。**采用：存储、fullreconstruction与低维读出是不同预算，角色拟合/实际metadata和E2E并报；不采用：32×全HBM/速度、所有backbone更快、无拟合或NLP质量普适。建议仅报告。**

### 06141 — resolution-decoupled 3D guidance，5分标准完成

[v1](https://arxiv.org/html/2611.06141v1)。实际读§2～5/Table1～3。RoPE coordinateguidance512/geometrytarget1536，training用低分辨率**groundtruth**量化保持alignment，高res VAE latent/flowtarget；inference仍先Hunyuan3D/TRELLIS coarse mesh再refiner，**不是训练直接用upstream生成coarse亦非消灭所有train/testshift**。Dual3D300K manifold/watertight/aligned coarse-fine/sourceassets与curvaturesampling是附加数据条件。

UltraShape架构/10240latents、BF16/b64/lr1e-5/300Ksteps/8B200，Toys4K heldout、409600points与ICP后CD/Fscore.05；globalalignment被ICP消除，不推绝对pose fidelity/volume/topology完美。samearch/traininghyperparams/sameHunyuan coarseguidance对照1536/1536、jitter、512/1536，CD.0184/.0187/.0164支持所测structuredresolution，不由一jitter排除所有augmentation。跨publishedbaselines训练数据/成本非matched；样本数量/seed/CI与latency未明示，不把300Kdataset当300Ktest或8B200当节省证明。**采用：conditioning坐标精度与target精度可有意解耦，部署噪声近似有条件；不采用：512普遍最优/无shift、geometry groundtruth全正确或高分辨率低成本已测。建议仅报告。**

### 06120 — ReactWorld response fields in video generation，6分标准完成

[v1](https://arxiv.org/html/2611.06120v1)。实际读§3～5/Table1～5。role/futurelocalresponse/motionsupport/displacement四heads读当前noisy-video中间features；原features/context固定时objectbranch f(dynamic)−f(0)强制零condition零差，robotbranch另残差；motiondisplacement只偏置**固定localwindow**的temporalattention、非搜索窗跟随。initialstatefeature含当前noisy未来时空上下文，是offline video生成内反馈不是因果onlineworldsim/真实robotactioncontroller；只有初图+instruction，无显式外部actioninput。

约500Kclips、episode/source split，QwenVL/SAM3/CoWTracker offline监督有伪标误差。Wan2.2-I2V-A14B frozen+r32/heads/adapters/attentionblock12、BF16/b32/8H100、81frames480×832/16FPS；16FPS是生成视频播放率**不是生成吞吐**。sameinit/data/trainbudgetVideoFT与heads/adapter/bias消融较直接，但未测参数/compute匹配或runtimecost。RBench400/VLMjudge、EZS196 DomainVLM+8qualitymetrics，并非真实执行成功。Table1对VideoFT并非全胜，humanoid70.50低VideoFT72.50、Wan72.80，故不作allcategory universal。50humanraters taskprogress4.08 vsVideoFT3.74 p.063、contact vsPhysis3.78 p.140非全部显著，VQ4.12亦不胜Physis4.16。offsetdirection仅qualitative，2Dfield非3Dphysics。**采用：结构化预测必须通过可消融反馈真实进入生成，监督head单独不足；不采用：物理因果/部署robot安全已证、actionconditioned online控制或所有评价显著改善。建议仅报告。**

### 06149 — non-interchangeable crossmodal embeddings，5分标准完成

[v1](https://arxiv.org/html/2611.06149v1)。实际读§3～6/Table1～4。Qwen3-8B frozen+r16attnLoRA、linearprojection/temporalembeddings在textencoderoutputs训练，test直接换同dimvisionembeddings明显失效；contrastive检索对齐不保证downstreamdecoder可互换。NER把visualvector仅用于从200K训练textentity memory取topk均值再textspace投影，contentdependent映射非globaloffset，也非无需视觉encoder。

TemporalTextVid134K/3.9M生成questions，由Qwen3.8-27B扩时间序列；generator自己text成绩是合成自一致非独立真实时间能力。CLIP77token截断/detailview负担与LLM2CLIP不同；noise/C3/mixed用simplifiedCLIP，主raw/caption/NER detailedLLM2CLIP，不把全部crossconfig归NER。但同encoder/view local对照LLM2CLIP raw4.99→NER14.45Charades/11.12→20.72QV支持局部恢复，仍低pairedvideo模型且publishedprotocol不同。

seed0/100epochs/b1536，no benchmark videos训练**不等无video标签选参**：k按各benchmark train split labelleddev分别选（Char1000/QV20，CLIP另4000/1000）。QV2701query-referencewindow rows/1486queries，不是bestreference/query；text高score与video低score还含synthetic-to-real temporaldistribution混杂，不能全部gap纯归modality。wholeevalsplitmean C3为transductive敏感性对照非免费deployment。**采用：共享embedding空间可检索但不自动互换，content-dependent textneighborhood局部修复仍需边界/选参；不采用：纯zero-shot无video supervision、可完全抹除modalitygap或已胜pairedvideotraining。建议仅报告。**

### 第六批10实际采用复核

已逐项实际读回06606/06741/06518/06653/06544/06415/06377/06141/06120/06149的README candidate行与§4正文。fallback/估计TFLOPs、保留与编辑退项、reward同源及冻结table、conditional优于jointrecall、109/300和TSMFT混杂、原feature非新证、三Fast speed含.98、coarseGT+ICP、16FPS非生成率、labelleddev选k均保；没有新增Books或NC声称。**第六批10实际表述通过**，未重Methods。

## 第七批MODEL最后9项标准完成

author已明确最后互斥队列：06908/06863/06710/06673/06654/06475/06447/05838/05571，均原5–6标准；8项精确v1 HTML200，06673 HTML404后PDF200，已按PDF技能读取必要页并目视表。正文必要层已足，此后普通Source/Methods队列0，剩作者实际Report采用后的表述核回，不启动其他日/来源/Books。

### 06908 — HALO procedural data and onboard hierarchy，5分标准完成

[v1](https://arxiv.org/html/2611.06908v1)。实际读§III～V/TableII～III。按task人工写prompt/keyframe/waypoint once，Kimodo生成候选经FKverifier挑、proceduralhomes中collisionfree staging/egofisheye render/domainrandomize，motion/render分离可重渲；**无逐episode teleoperator不等无需人工task设计/无既有human data**（tracker也用retargeted LAFAN1）。frozenQwen2B encoder+flowDiT生成150frames/5s、已commit15framecleanprefix条件化下一135frames，异步tracker执行；cleanprefix缓接缝不授真实物理安全保证。tracker privilegedexperts→depth/proprio DAgger→multi-criticPPO，objectreward与actuator/negativepower约束另负责物理执行。

300h/1000homes合成用250H100×48h（12000GPUh计算，不是人时节省测量）；generator64B200、tracker4H100，不能称全端低成本。default Macmini M4Pro64GB+robotJetson NX、sharedserving/onboardorchestrator可离线，optionalcloud不是一律网络依赖。六单task100sim/6real environments×10 =6000sim/360real，均值91仅所测任务/环境；三chain仅50sim/1real environment×10，真实chain均70%不是所有长程。sim链71%低独立子任务rate乘积，exitheading/target出视野为具体反侧。Sit stageablations固定motion量后环境1→1000 43→84、RTC84vs66/24，但flow换regression同时失RTC能力不纯isolatedsampling优势。**采用：程序化数据与分层semantics/kinematic/physical接口的有限sim-to-real路径，链间状态必须再验证；不采用：human-free无限skill扩展、未见空间普遍91%或接缝条件等安全证书。建议仅报告。**

### 06863 — failure-specific feedback versus reusable guidance，5分标准完成

[v1](https://arxiv.org/html/2611.06863v1)。实际读§3～6/Table1～2。frozenCoder+privilegedstate/Panda robosuite，无图像；初失败后每次reset原scene、至多5retry完整newprogram，**不是真实失败后状态的物理recovery**。14rulelabels→fixedMUST/NEVER guidance、积累去重/限长，无额外critiqueLLM；matched different-label/other-episode controls同task/API/progressbin，fixedtasktemplate由dev挑。Directedit同时改failedcode exposure+instruction，reflection另调用，仅旧core，不能归纯codeediting或reflection本质无用。

primary252storedfailure/40dev是distinctprogramhash，但159task/API/scene中24也在dev，非全newscene；同初失败/同N和totalprompt+completion budgets。Compiled85.3 vsResample68.3%/+17.1pp支持beyond resample，different-label/fixed各86.1%，pairedCI[−6.3,+4.8]/[−6.7,+5.2] **未发现优势不证明等效或trace永无用**。Staticfromstart700newscene改变guidance与instruction，92.4vs89.6 overall/adjustedp.13不授更优；primaryconditionalrecovery@5不同独立pass@k或overall@6。nutrim需要与centergrasp规则冲突时−15pp、低温pose某项−19.6pp；32Bnearceiling无额外增益。**采用：repair增益分采样、静态任务guidance、当前失败特异信息，绑定retry/token与环境reset；不采用：本文证明真trace适配、任何反馈等效、真实安全恢复/动作成本已测。建议仅报告。**

### 06710 — VLA optimization interaction measurement，6分标准完成

[v1](https://arxiv.org/html/2611.06710v1)。实际读§3～6/§8及必要AppA/B runtimevalidation/软件/重复。七VLA/四GPU-host(H100/A10G/4090/Thor)，测CPU imagepreprocess之后到actions，**非完整sensor-control E2E/P95**；pinidleCPU、warmup、≥200infer/100batchmedian，repeatgraphs.2%/eager1.4%、5.3% cutoff取一次最大重测差非统计confidence。各release attentionbackend/compile范围不同，PyTorch/host也不同，跨平台不纯GPU架构因果；4090未报quant。

graphs主要去launch、compile改fusion/kernel、pruning改shapes/σ、quant改kernel与weighttraffic，百分比和毫秒收益均可能不能复用；29/32flow组合百分比估计偏乐观>5.3%、极值227%是所选配置而非所有optimizations。CUDAgraph固定maskedcache亦可改变LLaVA GPUwork，不能一律execution-preserving。randomtokenpruning仅latency测量**不保taskaccuracy**，quant挑最快但error≤最小schemeerror1.25×不是任务成功；AppendixA tokenlayout/sampleractiondiff和queue模拟不替真实control。recipe先executionmode再测剩work的命题有直接组合证据，不是新独立优化算子。

四shapegraphs各activationpool可加11～13GB超24GB，compile可minutes、GR00TThorconversion可变慢。预算示例模型50ms可过却留7ms preprocess+5%margin就不过，communication假设0；权重traffic bound只在同mandatoryreads/4bit最低所试精度下成立，非所有缓存/减层方案的物理不可达证明。**采用：stack后的stage与kernelshape须现场重测、配置/内存/setup/任务验证分开；不采用：独立倍数可连乘、筛中的latency候选已经控制成功或普适硬件排序。建议仅报告。**

### 06673 — physical tactile cue factorization，5分标准完成

[精确v1 PDF](https://arxiv.org/pdf/2611.06673v1)（官方`https://arxiv.org/pdf/2611.06673v1`，HTML404/PDF200，6页）。实际读§III～V/pp3～6，render目视p5 TableI及p6 TableII/限制；不读参考文献。单自制marker-elastomersensor同stream：rawRGB含markers、校准normal+Poissondepth、reference markerdisplacementflow。各cuefrontend不同（RGB/geometryResNet、flowMLP）、full分别encode，因此不能纯归physicalcue信息量而无architecture解释。DiffusionPolicy相同demo/backbone/horizon4obs→24actions取前8；secondary只变fullinput中RGBencoder及wrist-RGBcrossattention，不称所有cue全可由Sparsh替代。

三real tabletopcontact任务、每配置每task30trials，总8distinctconfigs720，**主57.8→78.9%分母各90，不是720重复训练seed**。marker67/90、full71/90，最强单cue到full每task仅多一次成功，不能宣称稳定显著优于最佳cue；crossattention71→77/90、Sparsh75→79/90是有限numerical。normal/depth建接触、marker维持接触的stage归因主要qualitativefailure，并无直接forcegroundtruth或分阶段因果干预。singlefinger/parallelgripper/三任务、frontend差异/未披trainingrepeats保，不授crosssensor/embodiment普律；controlchunk配置不当实测compute轻量。**采用：同原始stream按物理线索/处理前端分验，rawtactileRGB不自动穷尽接触信息；不采用：marker本征普遍最优、融合等效/必胜或直接力调节因果已证。建议仅报告。**

### 06654 — proposed compounding physical policy loop，6分标准完成

[v1](https://arxiv.org/html/2611.06654v1)。实际读§3～8/Table1～2。stagefailure定位frontier，统一source/version episode，failed/incomplete只诊断不直接actiontargets，validatedsuccessfulsegment给offlineobjective；保reference divergence、linearweightsweep以closedloop全task选择promotion。公共“model soup/commonancestor→coherence”是设计动机，**不由线性插值保证技能保留/无额外推理成本就免费训练搜索**。固定improvementoperators，不是算法自己迭代改进自身。

RoboDojoSim42tasks CSU-AI-07 score26.15/SR20.70%、三evaluationseeds，其中seed0已用于候选selection、只有1/2 heldout；不是三独立训练replication。13publicleaderboard policies训练data/compute/selection预算非matched；20.70高于14.88不因而隔离Diagnosis/targetcuration/offlineRL/merge每项因果。原文明确细粒度ablation仍未来，未给每generation继承曲线/retention全部技能逐项nonregression判据、exactofflineoptimizer/主要训练配置和cost所读未披；不为optionalcode无限补查，也不把缺这些直接判整篇N。全部simulation、无physicaldeployment。**采用：作为stage诊断→合格experience→待评candidate→promotion的提出流程与有限整体结果；不采用：复合收益已因果隔离/代际单调保留、任意commonancestor可安全merge或物理recursive自改已证。建议仅报告，流程本身不强造长期gap。**

### 06475 — behavior-conditioned memory evaluation，5分标准完成

[v1](https://arxiv.org/html/2611.06475v1)。实际读§3～6/Table2～5。九RoboCasa tasks/五memorytypes，以相似当前观测但history要求不同为设计原则，**不是逐sample严格pixelidentical配对证明**；laterconstraint由policy实际先前交互决定，如自己加糖哪杯就后验选同杯，不固定专家路径或静态目标。1800successful ruleexpert demos/每task200，20Hz/三224views/state37/action13，50heldout sceneseeds；SR与SCR分开，SugarCount stages适用子集不同不把SCR当纯memoryaccuracy。

HMAP plannerQwenVL4B递归entity/process memory+当前和50steps前图，另π.5+VGGTΩ/currentgeometry控制；same demonstrations不等单memory因果。主avg SR约.24/.47SCR vsπ.5 .16/.41，TempReport主增益，DrawerSearch等退，CanRecall和两scheduling tasks全SR0；**pending obligation未被框架解决**。real仅一个colorcontainer transport、100demos/每method10trials，HMAP8/10 vsπ.5 2/10，不能推广全部九任务。SingleMilkMatch stagedablation增加planner/geometry/learnedqueries有互补，但累计stage分母/条件success不混最终SR。无多trainingseed/latency配置不补造。**采用：memory需求由实际历史改变正确性约束、长horizon不等memory，checkpoint与实际动作史配对验；不采用：symbolicmemory普遍解决调度/恢复、全部收益纯memory或真机80%general success。建议仅报告。**

### 06447 — A3-VLA training-time perception guidance，5分标准完成

[v1](https://arxiv.org/html/2611.06447v1)。实际读§3～5/Table1～5。demointeraction时刻由gripper/contact/predefinedstate取，低prechange/highpostchange提object、邻近change提robot，SAM2 offlinepropagate/refine；伪regions而非精确独立对象truth，静前动后/摄像与背景变化有假设。VLMlastlayerheadmean attention给target/robot只要求totalmass≥.25的softlowerbound，preinteraction contrastive拉目标与instruction、背景作negative，再与actionflowloss联合；不是推理强制mask/新在线segmentation组件，辅助训练/离线标注仍有成本。

π0/OpenVLAOFT/π.5原recipe、8H200，VLABench五suites各500demo/50test、RoboTwin四各100/100，real五任务各80demos/20trial。rawgain主要为pp非relative，realA3π0 .76 vsπ0 .55/π.5 .62是不同backbone强弱对照，不能全归新方法同模型+14。componentremove π0 .64→.52/.60/.61支持该样本，attention可视化不单独证明faithfulcausalgrounding；tex/noise10/255有限robustness仍降，非泛化安全。sameupdates/epochs trainingcurve更快不是实测wallclock省费，所读无多trainseed/CI，不为小样本授显著性。task Chemistry Tube是对象操作，不采用科学研究效果。**采用：actionloss外以可追溯伪感知监督分责、推理无新增模块与总训练成本区别；不采用：无需任何假设/标注代价的自动truth、全VLA通用增益或attention即解释。建议仅报告。**

### 05838 — RACE rollout-free relative checkpoint proxy，5分标准完成

[v1](https://arxiv.org/html/2611.05838v1)。实际读§3～5及必要AppA.2算法/实现。冻结retrievalfeatures/proprio近邻，从successful reference actionchunks pairdistance分physicalgroups、SO3/Euclidean、top50%chunk distances取q阈；threshold内pt=1/excess指数罚、softmin合group，runningproduct后平均削弱早偏离后reference贡献。**不是拟合真实recoverability/访问offreference states，更不是生存概率校准**；阈正/eligiblepairs为算法假设，binarygripper多设置排除，不能涵盖所有关键失败动作。

八DexMimicGen tasks/500demos/10trainingseeds/12checkpoints，每checkpoint200rollout给empiricalranking，offlinecriterion每source仅10successful references。criterion本身rolloutfree但**建参考/验证标签非整个研究零rollout**；three sources含独立policy成功/加噪成功，无法推失败/任意dataset都鲁棒。demosρ.83 vsloss.52、top1hit.44仅有限排名改善，不是正确checkpoint44%真实绝对成功。real2families×3tasks×10ckpt×30=1800rollouts、每task20train/30val，task-specific scoring、sharedsetting降低相关，未给独立冻结选参路径不称开箱无tuning。

相同pt固定candidates/references temporalmean vsproduct较干净支持聚合；matched-MSEuniform/bottleneck扰动一task50pairedrollouts检验wholemetric，非单独阈/temporal因果。原文Table4 caption24 vs正文22组合不采用该数量；pausedtest Pearson而其他Spearman不合并。**采用：状态相对容差与时间去权可改善相对checkpoint筛选，仍deploymentvalidate；不采用：替真实rollout验收、绝对success概率/不可恢复阈证明或任意reference安全。建议仅报告。**

### 05571 — Ela latent actions shaped for learning and decoding，5分标准完成

[v1](https://arxiv.org/html/2611.05571v1)。实际读§3～6及AppB必要realsetup。IDM pair(current/futureframes)→iFSQlatent，FDM reconstruction+actiondecoder用有actionlabels的数据约束；policy由当前obs预测latent再decoder成chunk。**未来frame仅训练IDM，不是部署input**；actionfree不等不需actionlabels，decoder仍targetembodiment监督。naivejointcollapse后两个alternatingpasses各freeze policy/LAM，通过frozenDINOv3 sharedreferencealignment协调，先5Kwarmup，后single-taskFT又freezeIDM/decoder；不把所有阶段都称全参数端到端同梯度。

LIBERO10每task50demo、5/10/20有labels，multitask500pretrain→target50FT，三runs；DP仅N有labels不能消费额外video，所以不是相同有效训练数据。UWM19→59% N5为局部，本身满50labelupperline不是不可能超的理论界。real五任务各10robot+40human、20trials/FrankaPanda/10HzOSC，ElaDP.70 vsDP.48；alignmentablation.83→.45只subset，不和overall.70混。pretrainedIDM1M+外来数据与本域250/6M **参数数只IDM，DINO/FDM/policy额外费**，不作totalmodel或matchedpretrainingcompute。VillaFT/FS与Dynamo同access仍差但budget/architecture不同不能排尽替代解释。

20heldout真实demo的decodability/modelabilityMSE及同linearprobe10epochs进一步减decodercapacity混杂，但前者IDM MSE“下界”是作者解释非任意策略数学保证，linearprobe低MSE不直接证明全robottransfer。无large-scale/dexterousprecision验证、latency/训练GPU成本未明示。**采用：latentaction要同时可被当前obs策略学到且可解码，不只video reconstruction；不采用：无robotlabels即可控制、共用latent语义跨embodiment普遍成立或比大预训总算力更省已测。建议仅报告。**

### 首四项实际采用补核

复用SOURCE_WEST.md已成唯一必要独核，本次只实际读取README中06876/06133/06057/06425四个candidate行及§4段，对照原独证：额外draftGPU与latency/task版本分开、Gemma/Qwen退项、每KVhead/fullKV/3pp容差、8nodeH100与H2D拓扑校准、小batch成本、异步两GPU/greedy与完整prefixmiss、meanacceptance不证明jointsampling等均保。**首四实际表述通过**，不重Methods，不新建收据；Cyber仍由root既成actual复核，不在本reader重复。

### 第七最后9实际采用与本reader停点

已逐项实际读回最后9的candidate行及§4完整段。发现并交作者修正三处限定：06673 markerflow总体67/90→full71/90与逐任务各取最佳cue后每task仅+1分开；06710计时包含host-to-device，只排CPU图像预处理/控制回路且部署通信另留预算；05838“所读未给独立冻结选参路径”不能改成已证未冻结。三处已现场读取保存后的真实差额（README lines950/954/970），均正确。**第七9实际表述通过。**其余采用不超过本组原证据，不新增NC或Books。

本reader普通Source、必要证据与实际采用范围待办均0；七批69项（64标准、4限定深入、1早公开非技术关闭）+low8+SOURCE_WEST首4的本职层已交author/root，机构原件/有界检查与精确外部目录缺口仍以ORG_WEST为准，不宣称全网零遗漏。未改Books/Report/State，未stage/commit/push，不启动其他日期。整日报告的集合归并、DAY/终存与完成判断由author/root继续，本记录不冒签整日完成。
