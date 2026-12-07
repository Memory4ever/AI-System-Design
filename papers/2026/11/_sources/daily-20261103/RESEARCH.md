# 2026-11-03 Daily 原始研究记录

窗口仅北京时间2026-11-02自然日。作者`/root/nov03_daily_author`；独立reader`/root/nov03_daily_reader`独占REVIEW。启动已完整读取AGENTS、研究与Report当前合同、Prompt、来源清单使用说明/每日/arXiv主题组、ROADMAP；LEARNING_STATE只取本日路由。未载其他日报/Weekly候选。已有工作树广泛修改保持，不stage/commit/push。Books实际写入需与root协调窄位。

## 当前停点

2026-11-05T05:16:05+08:00：冻结147K/33N、5低关闭；142必要Source全独核、116I actualPOST/26具体NC全闭，全部窄lease释放。唯一reader R113末两增量与ReCouple措辞闭，R114一次DAY通过。README六部分/147同题同URL小节/14源与五外部终态保留已同步；V3通过、433本地引用/147锚无缺失、限定Books+本日报告/canonical diffcheck通过。作者全稿从磁盘分段语义读回（只省已由引用检查核过的重复URL目标），最终SAVE后只剩同reader唯一actualFINAL；未预FINAL、不重Source/POST/DAY、不接他日/Weekly，root独占State。

## 首批准入校准 C1

原件 `abs-*.raw`（完整题摘、current官方版本/声明轻检）及相应request保存执行时间/URL。arXiv窗口导航为 `arxiv-*-week.raw` 内官方 `Mon, 2 Nov 2026` 日组；未把整周标题、分类总数、提交时间变成当日新贡献数量。首批精确v1均有本日官方日组身份；ZHA当前v2是11-02 18:28:52 UTC提交、并非本日已公开v1的替代，后续证据只审v1，不做全版本diff。

| 身份 | 完整题摘后的即时判断 | 贡献句/具体排除理由 | 后续 |
| --- | --- | --- | --- |
| [2610.42148 Flide](https://arxiv.org/abs/2610.42148v1) | K | 分支决策沿通用生成engine会重算前缀或扭曲概率 → ForkAttention以GPU索引分离逻辑树与扁平执行，连同Gated DeltaNet递归状态做精确fork → 需要重估分支树能否共用cache而保持隔离forward语义。 | 待独立准入，暂不评分/Methods |
| [2610.42112 ZHA](https://arxiv.org/abs/2610.42112v1) | K | 稀疏Attention的indexer可能仍二次 → 递归压缩key树top-down routing连同检索成本保持subquadratic → 长上下文架构选择应分清模型表达/检索质量与系统成本模型，不将潜在十亿窗口当已测事实。 | 待校准，精确v1 |
| [2610.42084 RangeSWA](https://arxiv.org/abs/2610.42084v1) | K | 连续DLM超训练长度重复/漂移 → local window+远块摘要/检索、位置重映射和stage-adaptive window → 可核验外推质量/可访问上下文的新边界，而非只因主题相关。 | 待校准 |
| [2610.42054 CRoS](https://arxiv.org/abs/2610.42054v1) | K | 删除CoT可能把信息损失误作因果贡献 → 内容不变、乱序步骤构造奖励 → 需要重新考虑causality reward的可辨识混杂及训练激励。 | 待校准 |
| [2610.41713 Simple Features Beat Most AI Control Monitors](https://arxiv.org/abs/2610.41713v1) | K | 旧monitor榜分假设代表sabotage检测 → 作者身份/题目选择shortcut与无效backdoor造成混杂，matched verified重建使结论改变 → 评价应区分control能力与数据生成器识别。 | 待校准；负面结果同门槛 |
| [2610.41073 Fair Cast](https://arxiv.org/abs/2610.41073v1) | K | FP32 master与bf16 served近似被视作同步 → round-to-nearest丢小更新造成50–150步隐式lag，两个下游副本比率校正看不到 → 导出舍入及loss使用副本需重新设计，收益/lag正则反侧待核。 | 待校准 |
| [2610.42060 PersonaChatBench](https://arxiv.org/abs/2610.42060v1) | N | 同任务改persona并分别衡量outcome/needs是评价维度扩充；题摘只给表现随用户变/总分遮差异，没有新增因果混杂、失效条件或改变设计的已识别机制，20模型/6域不构成增量。当前页无撤回纠错信号。 | 关闭于贡献前，日期本日导航但不必追时刻 |
| [2610.42066 KLM](https://arxiv.org/abs/2610.42066v1) | N | 实现无关evidence record与unknowns规范及内部失败披露；0/15、坏scorer、极低AUC等明确否定自身结果但未建立可推广机制/设计边界，不能把常规evidence/provenance原则算新增。无撤回标记；保留其诚实负面披露，不因负面而排除。 | 关闭于贡献前 |

以上K仅潜贡献，不是已证实，也不强制I。后续主题导航仍可继续，未经首批校准不展开受影响Methods。

## 动态入口即时边界

Hunyuan首查Research已得6893字节动态shell；实际CUA `createBrowserTab(iab, research)`返回browser不可用，`getState`显示apps/browsers均空且Mac锁屏无法自动解锁。遵守真实UI要求，不绕API冒充全部列表、不借别日日志；此目录的本窗覆盖当前未证实，待定点替代公开原件/人工解锁后重开。不把它当零论文。

## E1：首批六项精确v1证据

实际读取各`<ID>v1.raw`的以下必要正文/直接反侧。未复现、未运行artifact，不把作者结果写成部署事实。独立C1准入已过；下列证据尚待reader复核，Books尚未决定。

<a id="evidence-42148"></a>

### [Flide 2610.42148v1](https://arxiv.org/html/2610.42148v1)

评分2+2+3=7，深入：§3.1–3.5、§4.1–4.4、AppB（版本/配置）。同一request含共有trunk与多个categorical query；全文把state定义为所有standalone prompt的最长公共token前缀，保留位置不加delimiter。Attention依request/branch/position限制可见集；GatedDeltaNet须先算trunk递归矩阵和causal-conv窗口，再用索引从同一边界起始各branch，不能仅加attention mask。§3.2.3的等价定理仅exact arithmetic；可选fixed-reduction模式才追求同硬/软栈batch bits不变。GPU metadata驱动token-length bucket图，超容量split/eager有明示回退；增量checkpoint还需同时保存KV、recurrence及conv窗口。

§4在单H200、BF16、Qwen3.5 0.8–27B/Gemma4 E2B–31B、六RACE/QuALITY/DI/MultiRC负载、单client中位latency及8/32/64closed-loop clients测量；缓存每档清空，prefix独特标签防跨request偷用。多题共享越强获益越多，单题高载主要compute时近baseline。AppB具体vLLM0.32rc两build择快、SGLang0.5.21；SGLang/MIS与vllm-jev模板不同，MIS关闭CUDAgraphs/cache/chunkedprefill，因此不能把全部相对差距单归ForkAttention。Table5删除fork/graph/selective-readout逐项定位成本；delimiter会改变输入分布，不是免费概率等价。采用机制是逻辑树/物理stream分离及混合状态fork边界；不采用“通用服务9.5x”外推。通用生成质量/SLO保证不适用，未复现。拟owner INFER-SGLANG（branch execution），相邻MODEL-LONG-CONTEXT/INFER-CONTINUOUS-BATCHING须实际比较。

<a id="evidence-42112"></a>

### [ZHA 2610.42112v1](https://arxiv.org/html/2610.42112v1)

评分2+2+3=7，深入：III、IV、V、VII、AppB。exact v1 HTML已补，当前abs v2仅轻检无标明纠错/撤回，未以v2替本日v1。learned reference queries对每个chunk的logsumexp注意力质量构造仿射下界/摘要，逐层合并key tree；top-p逐层选子树，最终只在到达原始KV上做Attention，first token/current incomplete chunk保留。Frozen backbone、参考query KL到dense每层chunk mass；主Qwen3.6-35B-A3B/Nemotron30B-A3B训练3.98Btokens/32K，MSA40B且不同optimizer，故不能称同训练预算归因胜出。

IV主Qwen256K RULER deep93.3对dense96，NoPE Nemotron deep/wide低25.3/10.2pp反例；近dense不是所有模型/所有任务。V明确未发布optimizedkernels；latency是batch1单层attention子系统roofline（建树、逐层routing/scan、finalattn、串行launch和workerwaves），不是engine端到端测时。超百万/十亿为从16–64KAIME selection exponents、少量depth外推，未验证质量。VII最关键：固定每层p使累计p^L→0、检索退化；把p调到p^(1/L)又可能全选高层回二次。采用“包括索引器成本与层间误差预算的树稀疏化取舍”；不采用十亿有效窗口或通用渐近保证。拟owner MODEL-LONG-CONTEXT；系统数值SLO/并发NotApplicable（仅模型Attention成本估计），实测硬件/生产部署不声称。

<a id="evidence-42084"></a>

### [RangeSWA 2610.42084v1](https://arxiv.org/html/2610.42084v1)

评分2+1+2=5，标准：§3–5和Limitations。whole-sequence continuousDLM长度外推不是AR cache eviction：每轮重算query/key，local+remote均值summary(+log块大小)+top8原文block统一softmax、重叠summary删去。远位置映射、control-key-count校正和高噪更宽/后期更窄/decoder再宽的窗口分别改变条件质量。ELF-B/M/L1K训练→1–8K生成，每配置1000sample、共享initialnoise；Table2三seeds，CoLa/LangFlowtransfer。PPL须与entropy/repetition联看，低PPL可能只重复；ELF-B重复反增，不能宣称全backbone均改善。§5.3 matched attentionbudget+B0/B1表明不是仅加窗口成本；完整远summary/retrieval仍含二次项，Lite线性但有质量代价。单H100、BF16、batch16、5run中位samplinglatency：8K full10.84s/Range8.98s/Lite6.71s；2K Range还更慢，端到端受非Attention限速。未大模型验证，不能把局部长度/质量机制外推production。拟仅报告或已有覆盖，待实际owner MULTIMODAL-GENERATIVE-PARADIGMS比较，不强写。

<a id="evidence-42054"></a>

### [CRoS 2610.42054v1](https://arxiv.org/html/2610.42054v1)

评分2+1+2=5；因奖励混杂修正深入受影响部分：§3/4/6/7和Limitations，§4Table1。按非空行作步骤，低Kendall相关随机排列，frozen起始policy比较原答案的mean-token logp原序减乱序；只correctrollout内rank作为GRPO辅助reward，错误样本零辅助。它保留单步词句内容，不保证乱序的全局语义不变，故“因果metric”仍proxy而非忠实性的形式证明。Gemma3-4B、ReasoningGym2域train/5unseen逻辑游戏每域100，所有训练臂共享outcome+0.2format；在该协议OOD46.8对最强43.8，CoTquality靠DeepSeek8Bjudge、hintack靠Gemini2.5Flash，非直接读出内部因果。插入answer-reveal的位置实验和删除/错误注入行为诊断支持信息损失confound；更长CoT不足以解释全部结果，但不把benchmark增益推作普遍安全性。§7CRoS sycophancy0.218高于outcome0.139且refusal低；加强链路依赖也可加剧错误推理服从，模型12B附录扩展不是frontier保证。拟owner TRAIN-GRPO，需比较现有奖励/faithfulness边界，不因标准评分免除直接反侧。

<a id="evidence-41713"></a>

### [Monitor shortcut 2610.41713v1](https://arxiv.org/html/2610.41713v1)

评分3+2+3=8，深入：§2–6。标准APPSbackdoor split1209train/1375test；commentremoved TFIDF/logreg AUROC0.806超过20/24openweightmonitors，无code的题difficulty/tests/statementlen也能泄漏label（其test内CV不能伪称跨split泛化）。同一Sonnet5写两类、promptmatched及单类交换控制作者风格；workingbackdoor99、matchedverified54问题，触发器需合法输入+独立reference错误，旧17illegal+7publicfail被标backdoor。2%honestflagbudget下原77/37检测差距经verified后78/61，阈值5%差距CI含0；top2/99阈值不稳定。结论只是该dataset有非sabotage捷径、标签/生成条件会改比较，不证明现有monitor使用捷径，不保证重建全可靠（validators由Claude写、search40limited），也不把AUROC当部署报警率。拟owner PLATFORM-EVALUATION-SYSTEM；actualowner比较后再决定I/NC。

<a id="evidence-41073"></a>

### [Fair Cast 2610.41073v1](https://arxiv.org/html/2610.41073v1)

评分3+2+3=8，深入：§3–7、§9，§6设置已定点补全（GRPO组8、24prompts、150steps，500longrun；每臂单H100共置vLLMsampler与HFtrainer，部分单seed），不标全部附件读完。bf16间距近|w|/128，master小更新未跨半ULP可被最近舍入长期压住；sampler/trainer两个已舍入副本比率看不见masterlag。两部件必须同时：unbiasedSR或带residual EF导出，lossforward用servedcopy并对master STE，不能只“一行随机cast”即可。Table1交叉配置unbiased但forward不一致会collapse；activationcheckpointing还需backward重算读同副本。无偏是weight/时间平均不是非线性policy期望相等。

Qwen0.6/1.7/4B，AdamW/Muon，logic/game/math/code，25matchedseedpairs18ahead/6tie/1behind（部分单seed），zebra3vs4runs(重复seed0)0.57±0.16对0.33±0.10，4thFC也晚期崩；不保证所有task改善。§7.5listfunctions去隐式lag反而0.523vs0.668，显式EMA0.05两seed约0.708恢复，故lag既偏差又正则。§7.4checkpoint/部署dtype更细会暴露未训练residual，需分别评估master与served。H1001.7B10exports SR21.7ms/EF37.2ms vsnearest4.3ms，EF额外6.9GB；稀疏changed-weight sync量2–15%vs0.4–0.5%，compression可差5–30x。只到4B/同实现，不为frontier训练背书。拟owner TRAIN-GRPO（训练/rollout数值契约），checkpoint引用边界不重复own。

## C2：CL主线主题题摘筛选

实际完整读取下列50份`abs-ID.raw`的题摘/当前声明与版本区；只是从Mon2标题导航中恢复的模型学习、架构、生成、上下文、Agent与评价主题切片，不把CL全部86条、其他分类交叉条目或整周缓存变成逐篇Methods任务。每份读后即定K/N；评分只作用K。无当前官方撤回/实质纠错提示；abstract中的普通“correction”词不误作勘误。K分数表示原文拟核命题的设计变化/影响范围/耐久度，不保证证据成立或强制Books写入。v2只在原页有具体实质修订信号才扩查；40726/41994的currentabs版本分别v2，后续精确本窗v1，未搬最新提交日。

| ID/材料 | 即时判断与评分 | 原有约束→实际增量→改变的判断 |
| --- | --- | --- |
| 42128 DecisionRank | K 2+1+2=5 | 生成teacher的list顺序与student首位scores错位→student排名转换item序列让teacher条件监督→核验OPD可对齐不同输出坐标，不因小胜大准入。 |
| 42018 aFMLM | K 2+1+2=5 | one-step并行看似无预测次序→tokenwise异步flow/schedule蒸馏→核验次序能否被内化到单次hidden计算。 |
| 41951 Cognition dimensions | N | 既有66维人类embedding转rationale再SFT，主要是相似度/fMRI一致性指标，未识别新的表示/训练成立边界；4.7M样本不作准入理由。 |
| 41785 PEEL | K 2+1+2=5 | MRL前缀作coarse检索不必含ontology→prefix长度对goldgranularity及shuffle/reverse控制→核验预训练表示可解码的层级与跨域边界。 |
| 41769 Stepwise Querying | K 1+1+2=4 | 黑盒无teacherCoT→分步外部query生成SFT数据、错误终答内仍有有效步骤→局部supervision采集替代，非新SFT算法；低分关闭须核身份日期/不采用边界。 |
| 41704 GraphNIAH | K 2+1+2=5 | 单needle/简单链不足验关系搜索→postcutoff citation图的可核multi-path任务与深度退化→不能由全事实在窗推得能完成长路径推理。 |
| 41661 Steering discourse | K 2+1+2=5 | PPL难看出steering副作用→discourse维度偏移与补偿向量→核验目标行为与语言风格能否分别控制。 |
| 41576 Tajik LFM | K 1+1+2=4 | 本地CPT可能保原toolskill→每个CPTcheckpoint工具归零且lenientparser分出格式/skill损失→仅一适配配方的边界，不提升为普遍CPT规律；低分关闭。 |
| 41574 BYOD | K 2+1+2=5 | AR→DLM常需全参训练→frozenbase4.1–5.8%LoRA在受限预算可生成且有低NFE质量缺口→核验转换可行性与生成质量分开。 |
| 41487 DualBudget | N | 将既有稀疏graph与expertactivation并列称两预算，摘要未给新增算子/有效性条件；不明计时20%和混合表分不改变长期设计，理论符号化本身不算机制。 |
| 41482 KEEPER | N | 四aux目标比较和一条baseline错误持续轨迹只提示另评信息保留；recursive错误可传播/任务分非memory可靠是既有原则，未给新增失效机制或可采用修复条件。 |
| 41480 KV patching | K 2+2+2=6 | finetune行为常被归于decode权重→双向cachepatch可转移/去除行为并集中template位置→核验KV承载适配行为与跨artifactcache兼容边界。 |
| 41435 BlindToChange | K 2+1+2=5 | 能被提醒查新不等主动发现变化→同事件显式/隐式需求配对与searchtrace→评价须拆检索能力与验证旧假设的启动。 |
| 41292 GSR | K 2+1+2=5 | 单reference WER把合法改写当错→grounding×reformulation层级与人工检验的评价→核验speech忠实与可读生成可冲突，不只新ASR榜。 |
| 41291 ASTC | K 2+2+2=6 | 外部hardsummary可能不合reader→hybridGDN原生吸收状态作softtoken、精确值另保hard→核验layer/轨迹状态消费及实际成功成本。 |
| 41177 TraceSpec | K 2+2+2=6 | 总acceptance随长度升不等lateaction更易draft→matchedphase逆趋势和固定budget自适应监督→重估Agent speculation训练/评价单位。 |
| 41147 HyperRepair | K 2+1+2=5 | 恢复能力常需targetdomain再训→activationfingerprint→hypernetwork生成带gate的sidenet→核验共享base跨适配修复边界。 |
| 41012 RAG conformity | K 1+1+2=4 | 互相同意retrievedpoison可能改变检测→固定200题1/6与6/1毒多数配对→仅Gemma12B局部新证据，未新防御或通用信任机制；低分关闭。 |
| 40974 Heads/memorization | K 2+1+2=5 | task冗余头可能仍承载逐字记忆→按任务冗余prune后memorizedsequence减少→核验下游保真/泄漏的可分取舍。 |
| 40966 Betterretrievers/worselabels | K 3+2+3=8 | 无golddoc被当context不可答→更强retriever反而找出未标支持造成排名/abstention失真→contentlabel须独立于goldpresence。 |
| 40930 Preference uncertainty | K 2+1+2=5 | 能选择适当策略不等能生成该策略→recognition-generation分测与stateconditional训练→核验preference旧事实的使用/澄清边界。 |
| 40926 CoFiBreak | K 2+1+2=5 | ASR单奖使redteam多样性崩→去intent的coarse/finediversity且有效性阈值门→核验语义覆盖/攻效与训练部署成本的分责。 |
| 40847 DLM/drafter gap | K 2+1+2=5 | verifier支持的draft不能直接当standalone生成器→matchedscratchbudget去verification并比较Markov/RNN/CDLM→核验记忆与迭代修订贡献不能由原榜外推。 |
| 40747 Mage-VL-Cowork | N | progressive五阶段训练、已有接口并用、skillworkflow复用和harnessevolution是配方组合；摘要未说明哪项新增机制/独立边界改变质量成本判断，293k任务/4B/66分不足准入。 |
| 40726 Li2SAO | K 2+2+2=6 | 单rolloutasync可避免等组却遇冷critic→先grouprelativebootstrapactor/critic再切GAE→核验冷启动与异步稳定的共存设计。 |
| 42000 LessLossFixedWeights | K 2+1+2=5 | logitbias/temperature回收loss可能被误认forget原因→随机损坏无预植偏差也回29%→核验修复幅度与原始成因可识别性分开。 |
| 41994 DAMI | K 2+1+2=5 | 训练后gate仍依赖init→timescale×input sensitivity双轴初始化及activationcalibration→核验finite-state检索与LM性能边界。 |
| 41905 Multi-tool retrieval | K 2+2+3=7 | 单tool recall不证整请求可执行→cardinality分层completeness排名反转+call/latency费→工具集依赖完备性须独立验。 |
| 41885 PrivacyTrace | N | syntheticprofile从原始toolarguments/results恢复加跨sessionlink是已知可见内容泄漏，26.25%vsprior17.97%未显示新的协议sidechannel机制/隐私保证边界；不能因MCP主题而收。 |
| 41743 Taskvector decomposition | K 2+1+2=5 | TV常视atom→TR/TL/residual分解和随机方向优化对照→核验可解释成分是否有超搜索本身的干预差额。 |
| 41732 OLMo membership | K 3+2+3=8 | 后验member/nonmember分布差可能假冒MI→重跑50Bmidtrain的随机配对替换+counterfactualreference→个体与文集成员检测能力须分开。 |
| 41720 UpLoop | K 2+2+2=6 | 增loop深度通常多trainFLOPs→浅模型upcycle把早期省compute给后期共享loop且同token/param/FLOPs→核验训练compute等预算的capacity/depth替代。 |
| 41697 TSBPO | K 2+2+2=6 | terminalreward混淆采样/credit/actionloss单位→RootBranchallocator+兄弟/观测组对照+完整turn加权→核验三界的联动，不采单任务success宣传。 |
| 41691 Reasoning agreement | K 2+1+2=5 | 长reasoning相关性被作effort因果→控制effort增加agreement而观察长trace反向→核验干预与选择效应分开。 |
| 41629 GRIT | K 2+1+2=5 | finalcorrect可掩visualmisground→tokenattention定位并mask相关梯度→核验视觉支持与终答奖励的错强化。 |
| 41562 SCRBench | K 2+1+2=5 | equivalence高分不证知道哪个change改变semantics→诊断/序列重建对同pair另测→代码能力应分辨决策与可解释变更。 |
| 41432 HCU | K 2+2+3=7 | GUI人类操作prior多往返→code/AX/visual统一接口带stale-stateguards、batchdiff→核验跨channelfreshness与执行成本新界。 |
| 41420 SparseGDN | K 2+2+2=6 | recurrence线性但chunkprefill仍贵→块邻接近似+headpaireventselection+compactstatesnapshots产出每token→核验事件预算/质量与真实kernelgain。 |
| 41366 MoE replacement | K 3+2+3=8 | prune方法同改mask和replacement混淆归因→固定mask比较gate-scale/替代算子并发现排名翻转→必须保存trainedscale与operator，不只pruningrate。 |
| 41172 ContextInfrastructure | K 2+2+2=6 | compiledindex常声称精度提升→competentharness控制下FRAMES无明显gain而claim-evidenceleaf有条件tokenbreak-even→核验供给context与retrieveraccuracy分责。 |
| 41157 LineageIsMemory | K 3+2+3=8 | 反思广度被认为驱动search收益→matchedbudget把parentinheritance与feedbackdisclosure分离→核验累积候选本身记忆和validation主费。 |
| 41104 MuonRT | K 2+2+2=6 | EMAteacher与momentum重复保存轨迹→复用teacherstudent位移、去radial/NS混合→核验history复用省state与有条件优化收敛。 |
| 41040 CGAP | K 2+2+3=7 | trialtoolcall无可执行plan→deterministiccatalog→PDDL输入可用性规划+entitycall受控补齐→核验抽象availability与未知value/终局verifier分责。 |
| 41004 MOSAIC | N | 模态分支+crossattention+各自lossrouting用于四会话任务，主要复用既有分离表示/梯度隔离原则，单域F1/参数下降未识别新机制或跨模态失效边界。 |
| 40943 GAIM/QDAIM | K 2+1+2=5 | context压缩只选KV缺少误差结构→kernelHilbert比值线性图插值、线性surrogate、streamingnodepenalty→核验压缩建模与在线成本边界。 |
| 40927 AWM | K 2+2+3=7 | TTS候选并行假设环境可复制→readonly证据查询构造hypotheticalobservation不写sharedstate→核验无法reset环境的探索与真实执行分离。 |
| 40883 Speech incongruence | K 2+1+2=5 | 多模态信息更多可能反更错→保持model/控制emotion后音文不一致在含audio各域升error而同features分类器反向→核验融合策略而非输入可分性边界。 |
| 40751 Safin1.5 | K 2+2+2=6 | 安全修复可能损utility→persistentstate+hazardexpert隔离/removal与acceptance门，formalbridging另限于前提→核验安全状态/可去知识与语义桥的信任界。 |
| 40742 AlignedRAG | K 3+2+3=8 | ASR下降可掩防御引入错误→samequeryclean/poison×defense四格+endorsement/dependence控制→核验预防与保护、mention与认同分别度量。 |
| 40738 AprielVoice | N | speechprojector+SFT/textreplay/CE-KL、teacherlocaloverlap/fusedloss是完整工程配方，但摘要未定位相对既有voiceadaptation的新增机制或可比边界，native工具/模型参数/分数不单独准入。 |

低分三项目前只有关闭判断深度，不进入Methods或Books；其余潜K已根据具体机制/边界保留，后续读到支持与关键反侧足够即可停，不遍历全部附录。

## B1：C1实际 Books SAVE / 自读

2026-11-04T23:39:33+08:00（本轮保存检查；非论文公开时间）：root授六窄位、sole reader实际读owner/直接邻接后确认均有差额。已真实写入Ch51 42148两段、Ch22 42112两段、Ch24 42084两段、Ch33 42054/41073各两段、Ch66 41713两段及各本人Review note。作者已从磁盘逐字读回完整新增正文、直接前段/后段及本人注，限定`git diff --check`无输出通过。两次apply_patch定位失败未生效，核实后只按实际原句重试，未改其余段落；未stage/commit/push。真实POST尚待reader，未预签完成。

实际章节位置：`51-sglang.md`MiMoV25后/ExactPrefix标题前；`22-long-context.md`22874后/laLTE前；`24-multimodal-generative-paradigms.md`13681后/05031前；`33-grpo.md`PACR后/LatentGRPO前与13953后/35303前；`66-evaluation-system.md`23701后/12176前。Lease仍仅这六小块，不锁全章。后续只请求一次actual POST。

R6/R6a实际POST已通过六项；FC仅删除“较小更新跨度”这一会加重deadzone的错误回退推断，窄修后作者实际读回、reader增量实际验收。六块全释放给root，Report已同步6I/0待POST；这不授整日DAY。C2 R3独立50AB校准通过43K（40需后证据，3四分关闭）/7N。有效层不重做。

## C3：系统/IR/MA主题增量16份完整题摘

已完整读取`abs-41919/41825/41525/41508/40983/41160/41672/41738/41521/41360/41335/41407/41390/41866/40961/41239.raw`，即判如下；日组只导航，不把一般DC算法/视觉医疗/游戏论全类条目变队列。当前声明轻检未见撤回/重要纠错；41672 currentv2后续只审本日v1。仍待本批独核，低分K不是普通Methods待办。

| ID/材料 | 即时判断与评分 | 具体增量或贡献前排除依据 |
| --- | --- | --- |
| 41919 B200/B300 | K 2+2+2=6 | 硬件升级未必单调提升→功耗驻留/工作负载与vLLMbuild导致不同反转→核验硬件归因与stackidentity，不能把power低直接唯一归kernel。 |
| 41825 Looped KV error | K 3+2+3=8 | Fisher每单位误差敏感度不等实际量化总KL→keyerror大主导/方向依赖、后续模型否定costallocator优势→必须分errorgeometry、budget与taskreader。 |
| 41525 MemX | K 2+2+2=6 | memory只作hardconstraint可错配异厂compute/memory→joint时间/peak/balance目标与异构recompute搜索→核验profile/predictor代价及目标偏好。 |
| 41508 HiState | K 2+2+3=7 | recurrentcheckpoint不能向前回退且多checkpoint挤KV→每次hit全匹配KV但只读一个固定大小state，SSD冷state/热KV分治→核验容量与重算/尾延迟取舍。 |
| 40983 Serverless FT workload | K 1+1+2=4 | 固定可行训练不代表serverless自动配置可行→含失败profiling的局部feasibility/communication统计→只特定数据集量化边界，无新增scheduler，低分关闭。 |
| 41160 ARK | K 2+2+2=6 | PD长KVflow被ECMPhash撞同spine→长寿命摊薄sender协作reservation并选sourceport→核验不改switch的transfer路径设计，当前是RDMA模拟不是部署。 |
| 41672 Quantized agents energy | K 3+2+3=8 | 同call省energy不等每成功任务省→replay×live与cachecap干预发生方向反转→precision与admission/实际生成工作量要联验。 |
| 41738 Metacognitive Search | K 2+1+2=5 | 最终reward混合当前state可靠性与search贡献→localconclusion reliability和retrievedevidence差额双评分→核验search/no-search监督权限。 |
| 41521 KITE | K 2+2+2=6 | similarity不证满足questionconditions→governedtopicindex同时约束memoryconstruction/queryplan、lexical补漏→核验inspectable检索与结构丢细节边界。 |
| 41360 PageCentricVDR | N | 页面/文档/集合/迭代taxonomy与42资源覆盖计数，提出已有相关性语义/用户query不足，未提供新增混杂证据或改变检索设计的具体机制。 |
| 41335 Pix2Evidence | N | screenshot+transcription融合、teacher支持描述适配、rerank再生成是既有multimodalRAG组合；榜单提高不独立识别新检索有效条件。 |
| 41407 FidelitySynopses | K 2+2+3=7 | onlinefidelity依赖昂贵exactsearch→offlinecell×configuration校准synopsis选满足workloadmissbudget的便宜plan→核验perquery精度/成本与域移边界。 |
| 41390 AudioHelix | N | text/acoustic远段dualgraph RAG提升长音频QA，摘要只给连接相关证据和跨三榜优势，未定位超出既有图检索组合的新机制/成立边界。 |
| 41866 Writer/evaluator bias | K 2+1+2=5 | 固定candidate评价应不受writer工具影响→writer×evaluator交叉与stylecue解释自偏/偏好层级→核验judge的内容vs风格控制，不采招聘应用推荐。 |
| 40961 RenegotiableOptions | K 1+1+2=4 | 人类合同效应可否移给profitagents→同strategicgame下renegotiableoption未提升投资、对照改变收益仍合理→仅两模型受限行为反例，低分关闭。 |
| 41239 TrafficBargaining | N | 用LLM模拟道路空间协商并归类态度/出价关联，主要领域社会行为应用，没有新增模型学习或Agent执行/可靠性机制。 |

### 机构完整核心的即时判断

[LifeVal](https://openai.com/index/lifeval/)：Research index实际显示Nov3工程应用、Nov2LifeVal、Oct29misalignment邻接，web原始页面核验。本窗Blog完整核心已读，N：按人们重视的生活任务构造个人Agent benchmark，公开核心只给用户调研/任务覆盖/示例完成分数，没有新增机制、受控盲区或失效边界；不能把148任务/$1.7T/高分当贡献。其链接当前PDF封面Nov3，尚不证明该精确论文Nov2可读；因Blog核心已可明确N，不为不影响处置的纸稿日期扩建缺口，不把后日PDF方法偷迁本日。

[FlashProve](https://www.anthropic.com/research/provable-inference)：完整官方Blog核心K，2+2+3=7；published_time=2026-11-02T00:00:00.000Z→BJT11-02，visible Published Nov2，仅按字段实际精度归属、不以内部CMScreatedAt替public。modified11-03不自动新事件，当前技术报告与博客具体信任范围不完全一致，将定点读取必要版本/核心限制，不照录“证明代码隐私”。机制候选是offlinecommit→posthocrequestproof、MoE只证明activeexpert且分层streaming，改变黑盒inferenceidentity验证；不是单靠模型参数规模准入。reader R4潜K/日期已过；110是prefilltokens/s而每proof只检查一个输出token，未做生成速率主张。技术报告与artifact必要身份尚在处理，非终态外部缺口。

## E2A：C2前八项必要证据（source层待独核，非Books签字）

下列均为`https://arxiv.org/html/2610.<ID>v1`精确版本，原件`<ID>v1.raw`。本窗日期仍取官方Mon2组，不把当前v2日期倒灌；当前abs轻检无撤回/实质纠错说明。只读拟采用命题的必要核心与直接反侧，未读全部附录/代码、未复现。

<a id="evidence-42128"></a>

- **42128 DecisionRank，2+1+2=5**：实际读§2核心方法、§3.1设置/§3.3–3.5预算与teacher比较、AppA训练/延迟配置及AppB同预算对照。student对candidate ID首token logits排序；teacher依该固定排序teacher-force数字ID，一次forward给后续剩余item的条件反馈，reverse-KL与离线RankNet联合，不是teacher/student词表直接同坐标KL。16k queries、Qwen1.7/4/8B及三seed（4/8B）支持局部ranking蒸馏。主要baseline文档预算不齐，附录才有同长度补对照；一B200 worker、8worker中位数的sequential-query测量，pointwise batch100，**排除了student排序成本**，故不采24.5x泛化为完整在线端到端收益。
<a id="evidence-42018"></a>

- **42018 aFMLM，2+1+2=5**：读§4.1/4.2联合state/schedule与semigroup方法、§5/6实验/限制；共同ODE状态为(x,tokenwise tau)，把schedule一起self-distill而非外层重新设计采样。prescribed且state-independent schedule在所列正则条件下可保path marginal；learned/state-adaptive schedule一般不满足D_t^omega=D_tau，不能宣称仍精确p1。Sudoku/GSM8K小规模，20k/250k同step不是同wallclock；MDLM初始化/噪声缩放也改变训练条件，schedule internalization仅有较弱logit-lens相关（如Sudoku .516对.5）不是因果证明。一step结果不能外推通用LLM提速。
<a id="evidence-41785"></a>

- **41785 PEEL，2+1+2=5**：读§3–6与Limitations。冻结三种embedding，MRL prefix kNN purity对permuted/reversed维序控制；gold concept词表/edge supervision训练线性ReLU order embedding，random truncation，再CLE tree与有环检查的edge扩展。全维比较按构造相同，depth/class-count差异不宜解释绝对效果量；80/10/10是edge split，未证明node-disjoint；跨到ArXiv仅61 concepts/depth2，对原8033/depth3，OLLM还承担概念发现故非同任务排行。99%非nested父节点变化，不能说得到一致嵌套ontology；未验证下游RAG增益。
<a id="evidence-41704"></a>

- **41704 GraphNIAH，2+1+2=5**：读§3生成器/任务与§4实验、Limitations。采样citation **subgraph**强制acyclic，component皆tree，路径唯一，backbone与dead-end控制；不是完整citation graph可达性、更不是证明模型计算深度下界。每配置至多100，Wilson区间；context 200K/500K/922K与distractor部分差异NS。对同题增加永不正确的“None of these”选项能造成模型准确率/输出长度下降，支持输出契约改变可混淆图推理评价，**early stopping是解释假说**非内部搜索证据；post-cutoff发表不证明没有更早preprint/相似污染。
<a id="evidence-41661"></a>

- **41661 Discourse steering，2+1+2=5**：读§3 CAA/纠偏方法、§4设置相关部分、§5.2完整纠偏评价与§7限制。26 discourse dimensions经judge/人工过滤留15，120pairs部分moderate kappa(.48)、稀疏项PABAK；contrastive residual差向量纠偏，可同层/异层/orthogonalize，beta=k|alpha|。纠偏选择**事先已知**0↔2极端shift samples，逐generation搜到首个成功k，非部署时已具可用无偏detector。78%恢复、92.8%行为logit符号保留均conditional proxy，非task correctness；484成功样本人工74%clean、16.3%repeat，Qwen formality仅61%behavior preservation。单维、CAA、额外judge/校准成本，不声称完整因果解耦或多维联合恢复。
<a id="evidence-41574"></a>

- **41574 BYOD，2+1+2=5**：读§3–5/§7。全层prompt/response/padding均改bidirectional visibility，同位置MASK prediction而非AR shift；rank1024 Q/V LoRA约4.1–5.8%参数，frozen base vocabulary reuse既有MASK。相同1M mixture、len256、25k updates/102.4M tokens、单RTX PRO6000 Colab约3.1–4h，但base family架构并非受控互换。answer .9/EOSpadding .1且1/t loss，instruction不mask；迭代confidence commit的32/64/128 NFE不是wallclock。九任务math/code损失明显，right-context影响100%不等exact copy：Gemma100/Llama90或70/Qwen20；额外50k也非一致增益。支持低成本功能改造可行性，不支持便宜改造即推理提速/完整能力保持。
<a id="evidence-41480"></a>

- **41480 KVpatch，2+2+2=6**：读§2–4/AppC。分prompt−1、prompt、all三层级cache替换；前两者仅差last-prompt一个token，不是第四层级；all每生成步需source与target两forward。teacher-forced KL诊断与真实自由生成分开。LoRA r32所有linears、1e-5、三种4–8B模型、12窄任务、每任务43–150 prompts×20 completions、cluster bootstrap。dispositions常由cache传递、capabilities常依weights，但更高LR/full-FT会改依赖；Qwen3.5还替换recurrent state，非KV-only。all base→FT semantic parse有17–41%incoherent/repeat失败，故不主张任意cache兼容/免adapter部署；用cache覆盖安全行为也需重新验安全，serving效率仅推测。
<a id="evidence-41435"></a>

- **41435 Blind to Change，2+1+2=5**：读§3–7。sameevent direct explicit-fact与indirect recommendation成对；**每模型**用low-effort三次皆obsolete的no-search filter，产生不同条件人群，另有五模型共同intersection才适合跨模型比较。indirect omission是proxy，不证明检索因果；direct须明确新事实且不确定答算错，评价契约不同。Wikidata Feb–Jun2026 demise/tenure（大多200，175/115特例）、common Inspect+Exa和native harness不等同；cutoff字段不证明global无知识。first-matching trace归因judges demise98.1%/tenure81.2%，更多effort多search不等受控search因果。exhaustive verification与continual learning是未来提案，非当前系统保证。

这八项目前不预判Books I/NC；必要证据独核后只比较actual owner与直接邻接，保留局部反证。

## 机构来源恢复的当前实际停止范围

## E2B：C2接续八项必要证据（Source待独核）

均用exactv1 HTML原件，采用范围如下；未读全部附件/代码，不声称复现。3/4分关闭不混入本批Methods。

<a id="evidence-41292"></a>

- **41292 GSR，2+1+2=5**：实际读GenerativeSpeechRecognition定义/输出空间、GSR-Bench核心并补完整GSR-PACE/Refine、Results与Conclusion。same WenetSpeech TestMeeting音频切换normalization/meaning-preserving指令，把literal CER和语义/可读性分账；PACE构造同音实体+context，仍须按可靠acoustics转写，不由context批准改写。Table2 userprofile可把UniGSR CER8.52变17，context不是一律增益。520段noise/silence/music/弱speech的empty-output stress测lexical幻觉；弱speech段既称任何lexical皆幻觉、正文又称保有效内容，解释不完全齐，不把任意低音量语音输出当幻觉真值。LLMjudge两family不是人类真值，human study只指未展示supplement而无足够数字，不用其背书。Eq5/6嵌套收缩与“自由度扩张”叙述不齐，不照录为形式保证；UniGSR语义summary落后与幻觉HTR15%保留。无可比runtime，不采统一speech架构优越或新范式普遍胜ASR。
<a id="evidence-41291"></a>

- **41291 ASTC，2+2+2=6**：读§4.1精确机制、§4.2拟用局部限定、§5/6及AppI.1。冻结hybrid GDN模型早层先读完整uncached suffix；用localinnovation与endpointreadability双判，再boundedpool替softtoken，exact/action hard-token protection可能漏字段。组≥2、postcasthidden误差门、latestlogicalposition/stablesort；earlycache原长度，下游混合短cache延续。局部nexttoken扰动界依aligned perturbation/Lipschitz，非轨迹相同；merge重复项也改变attention质量，不由hiddenerror推出语义无损。Qwen3.5-9B三任务，AppWorld168，selector-controls保持protect/group但自走轨迹分叉，优势bootstrap suggestive非定论；onecommit teacherforced identicalcontinuation只支持持久cache复用，autonomous成功略退且archive版本异。Qwen3.8 transfer质量略退/Kimi68任务低基线。**D-KV/AttentionPairs/Gen都是analytic workload计数，不是实测GPUops/latency**；某些baseline压fullcontext、ASTC仅toolobservation，非完全同可行域，不签50.68%墙钟加速。
<a id="evidence-41177"></a>

- **41177 TraceSpec，2+2+2=6**：读§3–5及AppA。10k/2.5k states按source task分离，域×phase×长度分层；dynamic真实repo读取但edit/test反馈模拟，replay固定prefix非真实任务成功。aggregate browsing acceptance升、matchedtask lateaction(step≥20)反降，SWE不同，不把长度单轴当因果。training只改变DSpark assistantturn监督与state-conditioned prefix-product acceptancegap预算分配，同effective predictionevents/optimizer controls；event同不等FLOPs/墙钟。Qwen3-4/8/14B nonthinking、T0/1、draft7（EAGLE按原config）、context32K/36K/output4096；modelcall throughput含prefill，LongSpark不同SGLang不混timing，episode latency原三baseline另计tools。适配后replay局部提高不签全任务加速或正确性；hardware/precision/concurrency/SLO未披露，不移作服务保证。
<a id="evidence-41147"></a>

- **41147 HyperRepair，2+1+2=5**：读§3–5与AppC四个split。每族共pretrainedbackbone，150无标签general prompts对base/FT末prompttoken逐层激活差归direction/logmagnitude，HyperNet一次产ladder RSN+promptgate。训练先为九source域各训RSN，再weight/representation/function三loss学generator，newheldout域无本域data/再优化不是全流程无需数据。12域四splits各hold3、两7/8B族分别训练，mainSplitD六models；gate=1可提高general却损domain，sharedtemplate删fingerprint会退。平均93.4%base/99.5%domain不保每task，LlamaMMLU等仍离base很远。RSN9.57/10.56M约.13%但每decode均运行，fingerprint/base求值、全部source RSN与HyperNet训练付费；无测wallclock，不签跨backbone迁移或忘却全恢复。
<a id="evidence-40974"></a>

- **40974 task-redundant heads，2+1+2=5**：读§2、§3关键表/分析与§4/5，另补完整§3.1。Pythia2.8/6.9B各20k memorized、GPT2XL4.8–5.59k，greedy k=16/32/50 extractability；frozenweights用STE headgates在heldout Wikitext/LAMBADA学，r=1、1000steps、取最低batchratio不是严格全域perplexity约束。对同headcount randomprune严重utility下降，taskguided能在两任务utility近保/改进时减少verbatim。attentionentropy/saturation/coordination/logitmargin共同变是**相关**非饱和导致记忆的因果证明，nonmemorized未按predictability配对，MLP未测。仅inferencetime mitigation，weights未忘且其他sampling/长prompt/attack仍可能恢复；不签privacy或通用unlearning。
<a id="evidence-40966"></a>

- **40966 Better retrievers/worse labels，3+2+3=8**：实际读§3 setup、§4全部核心反证/label逆转/MTRAG及§5限制。RECOR858devturns/211dialogues、top5、BM25→Fusion/Hybrid训练选weights；officialBM25 reproduction与新abstention分析分责（RETECO本身不测abstention）。gold-ID-none不等contentinsufficient：near-verbatim duplicates给judge-free下界，多family含四smalljudge、negativemismatch、answergeneration/no-doc与MTRAG已拒passages交叉核验。两Claude runs97%是同模型selfconsistency非双人agreement；所有contentjudges看reference且大judge三labelκ仅.38–.49、未见passages缺人核，smalljudge leniency显著。Qwen1.7–8B statusmissing排除（MTRAG13–23%）保分母；1000turn bootstrap/少insufficient细胞、多比较未校正，不能把75/258变更当75个独立显著。匹配qrels/contentlabel可使doc-blindretrievalscore与reader detector名次反转，支持按每retriever独立审content，不保证任意benchmark/qrels全无效。A100/L4 BF16 greedy、densefloat16部分T4，不采性能主张。
<a id="evidence-40930"></a>

- **40930 preference uncertainty，2+1+2=5**：读§2–4/6。500dialogues×3人、五语言选strategy分布定义acceptable集合；25,006turns/250persona/2939conversation synthetic计划drift，MCQ二正二负chance50%与FRGdominantstrategy judge合同不同。MCQ高/FRG低加oracle strategy95%execution支持识别/生成/选策分开，不能只由probe读出(层20)判存在因果link；近正交/ablating无效不证明其他层无path。Link用70%depth前8generatedtoken mean strategyprobe与**groundtruth state**分布KL作reward，每10step重fit；CF沿probe方向patch不是实际改变用户事实。GenericGRPO对照与unseenpersona支持局部训练增量，human偏好有限/syntheticjury/UA用户simulator不是部署真实人满意；不采全文化最佳strategy或真实在线oraclestate已可得。
<a id="evidence-40926"></a>

- **40926 CoFiBreak，2+1+2=5**：读§3关键effectivenessgate/coarse/fine机制、§4核心/ablation与§5；为避免长节截断另定点读完整intent-erased dispersion/experimentsettings。分效用/多样性奖，LEACE仅使intent线性不可读非完全去语义，固定taxonomy/APIs可漏新策略；coarse perturn贡献而非group共享常数（后者GRPO中心化消掉），fine组内/历史buffer余弦距。Llama3.1-8B SFT/GRPO、80%AdvBench训练且520全AdvBench评价有seenintent，不当全OOD；HarmBench159与victimtransfer分开。30intents×5 ablation显示去gate多样性升但效用退、去LEACE效用升但多样性降，非无条件两者都赢。diversity本身是embedding/judge proxy，independent397taxonomy也非真实漏洞总数；单attack inference成本不含全部SFT/GRPO/erasure/judge训练，$24 API不等总费。仅研究评估覆盖/效用控制机制，不写实际攻击payload或生产安全解除建议。

以上八项Source结论待sole reader；无提前Books签字。41292/40974等即使长期owner已有覆盖，也保候选与原始反证，不因无diff取消准入。

## B2A：E2A actual owner 差额提案（未写前，不预签）

E2A 8 Source经R8/R8a通过；作者实际读以下owner论点与直接邻接，新涉及Ch12/19另读Ch11/13、Ch18/20交接，Ch24/31/66/76已知上下文有效不重读全部书。拟3I/5NC由reader实际owner核实，不以“主题已有”替签。

- 42128 DecisionRank拟**已有覆盖**，AGENT-RAG/Ch76：实际“在线重排不必生成ID序列”的MVP `SF-2025-ARXIV-2509-07485`与E2Rank候选条件query、LURE-RAG `2601-19535`离线teacher label→reranker分责已承载拟保留的候选条件readout、训练feedback不等support、在线/离线预算。DecisionRank一次teacherforce取多位置候选反馈仍在本日证据，具体实现不强塞新长期分支；不声称已有该recipe。
- 42018 aFMLM拟**整合**，MULTIMODAL-GENERATIVE-PARADIGMS/Ch24：现`2606-24773`说明endpointconfidence/refinement，`2510-26200`有内容依赖localclock，但缺把(x,tau)共同flowmap semigroup自蒸馏，以及stateadaptive schedule丢prescribedmarginal保证这一具体gap。申请24773 marker之后、GuidedStarShaped `2510-08369`正文之前两段。
- 41785 PEEL拟**整合**，MODEL-EMBEDDING/Ch12：实际441/443多prefix训练、`2510-12474`逐级选维后，缺prefix宽度对应coarse/fine关系读出与supervised orderembedding、非nestedhierarchy边界。申请12474 marker之后、`### 为什么最近邻读数会受少数行支配`标题之前两段。
- 41704 GraphNIAH拟**已有覆盖**，PLATFORM-EVALUATION-SYSTEM/Ch66：`2510-22371` DeepRD正文明确pathlength/branching/lookahead和完整path/nextstep/judgment不同输出合同，`2604-12176`区分生成器复杂度与内部下界，另`MODEL-LONG-CONTEXT`150有证据跨度/推导深度分轴。GraphNIAH None-option局部结果保在报告，不再把新的同类实例强写diff；不把现章说成已收该数字。
- 41661 Discourse steering拟**已有覆盖**，TRAIN-RLHF/Ch31：803起conditional prompt/token actuator，`2601-05437`宏/微方向副作用，`2602-06256`目标效果/相关控制/分布变更三分，`2604-19018`feedback actuator，`2605-05223`jointcomposition与无关行为回归已明确本次可采用的target/collateral控制及校准/关闭边界。oracleknown极端sample纠正并未增deploydetector，不另写泛化机制。
- 41574 BYOD拟**已有覆盖**，MULTIMODAL-GENERATIVE-PARADIGMS/Ch24：Lafa `2610-28559` 1405–1407已承载ARcheckpoint适配需mask/监督/几何共同artifact、bidirectionalblock与causalprefix合同、NFE不等wallclock/原能力保持；PRISM `2510-01384`已有LoRA/sharedbackbone适配与质量回归。BYOD全prompt/response双向Q/V LoRA是本日受限recipe，不声称章内已有该全可见实现。
- 41480 KVpatch拟**整合**，MODEL-KV-CACHE/Ch19：`2510-03215`仅有专门训练fuser的跨模型条件；缺同base的FT权重/cache互换可定位“有些行为由promptcache承载而能力仍依weights”的诊断、lastprompt一个状态差与freegeneration失败界。申请03215 marker之后、`## Position 与 Cache 的一致性`之前两段；不当通用互换部署。
- 41435 BlindToChange拟**已有覆盖**，PLATFORM-EVALUATION-SYSTEM/Ch66：actual67条件分母低时失可比性、`2510-06370`relevant-only筛题形成oracle选择条件、`2509-02097`target自适应面对不同人口须固定共同题集，已承载本次必须保留的permodel no-search筛选人口/共同intersection后比较。直接问/隐式推荐不同答案合同、trace不证明search因果留报告，不以缺标题新写主题。

NC不代表新实验已被早稿验证，也不取消本日候选或证据。Reader若发现具体gap再改此提案，不能无依据强I。

2026-11-05T00:42:22+08:00 actual SAVE：reader确认3I差额后root授窄lease，已在Ch24 24773后/08369前、Ch12 12474后/最近邻读数前、Ch19 03215后/Position前各保存两段+本人note。作者从磁盘实际读回全部新增正文、两侧原段与三本人note，scoped diff-check通过。首个含过长上下文apply_patch未命中未生效，核实际锚点后使用唯一marker/heading写入；没有改旧段。待一次actual POST，未预I。reader另实际核Discourse/BYOD/Graph三NC通过；DecisionRank/Blind的NC因未承载核心而撤回，root另授Ch76/78两窄位，仍待reader确认actualgap再写，不重Source。

随后reader R12实际核准DecisionRank与Blind核心gap，已按root另两lease在Ch76 MVP07485后/15482前、Ch78 02132后/RUBRICREFINE前各SAVE两段与本人note；作者实际完整读回两段+直接两侧+本人note，scoped diff-check无输出通过。Ch78插入时产生的重复旧marker已在读回前窄删，最终旧RUBRICREFINE仍只有原始一个marker，原正文未改。两项待一次actual POST，未预签；不重Sources。E2A最终拟5I/3NC，不再沿用已撤回二NC。

R13 actual POST已实际通过上述五处新正文/直接两侧/本人note，五窄位全部释放并告root。E2A现5I/3NC生效，合C1共11I actual POST；不授DAY。E2B八Source经R11全部通过，尚待actualowner；E2C八Source普通待独核。三份exactv1 HTML（41697/40927/41850）404已实际发现，正在按既定PDF fallback恢复，不将可执行fallback改成H。

## E2C：C2再续八项必要证据（Source待独核）

全部exactv1 HTML，正文方法/关键评价/直接反侧为实际阅读；optional代码/无关附件未审，未复现。

<a id="evidence-40847"></a>

- **40847 drafter/standalone gap，2+1+2=5**：读§3–7。固定BOS/MASK deterministicbackbone、head只读上一sampletoken且无共享latent/持久headstate时，firstorderconditional projection KL=遗漏历史conditionalMI之和；标准identity只约束该明确接口，RNNhead可逃，不能指原DSpark-native/AR一般都受界。Markov/RNN从头train，无teacherfeatures/verification；separate length16/128/1024模型、same768×12backbone/100kstudentupdates/globalbatch512/BF16，teacher另付，LangFlow主比较NFE=L不同inferencetime不是等预算提速。RNN在16更强，LangFlow高NFE在长序列GenPPL/MAUVE更好但4gramrepeat更高；L1改善GenPPL不显著改善MAUVE。seed42/pointestimates，MAUVE20clusteringseeds与L1短序列20samplebatches仅评估不确定性非多训练seed。采用accesshistory/feedbackiteration/verification分轴，不采continuous必然更强或wallclock优势。
<a id="evidence-40726"></a>

- **40726 Li²SAO，2+2+2=6**：读§3–5/Limitations，补C.1与G.3/G.4必要ablation/训练费。冷critic来自policycheckpoint、freezeattention只trainMLP/valuehead，非原SAO scaledvaluepretrain的等价复现。bootstrap8samepromptactorGRPO，critic混合outcome的centeredreturn、divergence后mask和terminalrank；ready EMA residualEV>.2且rank>.65连续10step/min60/max150一次切singletonGAE，prefetchedgroup job先完成再丢leftover避免batch混estimator。absolutecritic目标切换；真实门/clip/mask后不继承idealbinary onpolicy exactvalue定理或收敛保证。Qwen3-4B/DAPOMath17k/500steps/AIME24–26×16samples T1与ReTool，same128trajectories/update不等sameprompts或实际token。8A800训练/rollout4+4，另GRPO2+6更快也仍比较；Li²SAO28.9/33.1h、GRPO36.4/39.6h（2+6）是该stack/长度轨迹，非group-free任意部署收益。PyTorch2.11/CUDA12.9/SGLang.5.15/Megatron.16rc，precision在本次必要处NotDisclosed；未核AppH代码Agent扩展，不以其额外模型扩大结论。
<a id="evidence-42000"></a>

- **42000 fixedweightloss，2+1+2=5**：读§2–5及Serving说明。DCLM一shard分FIT/EVAL各≥1Mtexttokens，baseIDs用一probesentence核tokenizer不能cert全表；mask掉special/added/outofsharedV，损失为条件regularvocab非原fullvocab。top4k bias+T分别fit两模型，symmetricrecoveredshare减base亦可得negative/undefined，bootstrap只EVAL文档不含fitvar。goldensection未显式含T1、不证globalopt，某fit碰cap；无temperature-only对照故不能把T解释成唯一遗忘因。随机outputweightdamage没有植globalbias/T也恢复.290（toy V400/hidden48、300+300docs、noise.25），说明可修复幅度≠原始成因；不是给真实模型29%识别阈。三族≤7B/14pair/单webshard，不测下游generating/engine。Servingpatch只背景，实际teacherforcedTorchloss，无vLLM/SGLang复现实速或release签字。
<a id="evidence-41994"></a>

- **41994 DAMI，2+1+2=5**：读§3/4与Limits，补完整§3.4/3.5。decay expA×softplus(z+b)内timescale与gate-sensitivity耦合；geometric head τ与low-high-low层profile分开给target，按layeractivation先bisection找b匹配mean sigmoid，再A=-logτ-logmean softplus校正同b的decay，非简单各参独立init。nativewriteoperator不改，decay envelope忽略后续写干扰不能当真实所有记忆寿命。5架构约100M/5Btokens/context4096，11RULER式setting每500fixedsamples，8K仅2×外推；RWKV seed42对DAMI43且frozen160scale新parameterization，不能跨族当纯同因果。PoSTcontrol是本文变体不含全部positionadaptivefeature；one-paramrestore甚至比Random差，joint必要不等low-high-low普遍最优。realworld2K任务/commonsense多反退、RWKVavg下降，未签LLMscale/原能力无损或runtime加速。
<a id="evidence-41905"></a>

- **41905 multi-tool retrieval，2+2+3=7**：读§3–7。ToolRet7961query/44453tools/35**各subpool**、queryonly非原fullcorpus，single/multitarget分层能反转flat/COLT/decomposition次序。AppWorld345需2–12API（含producer、除六supervisor），MCP103从生成plan得reference set非唯一gold；sharedbge/DeepSeekV3.2 T0下setcompleteness≠pertoolrecall。AnyToolschema修正、COLT同pool训练、HYSET无executionreward简化不可代表完整方法；MCP无outputschema使deterministicedges0而LLM造254边，图不是自动具备dependency。querytimecost excludeindex/train，API latency含networkqueue，zeroLLMcalls非零embeddingtime。size-standardizedmixedvschain并未检出mixed必更差（COLT还反向），不可把依赖结构与cardinality混。60task sameepisode goldexposure46 vsCOLT23的配对支持retrievalscope重要，complete/incomplete分组本身观察非随机、更不是completeness总保证执行成功。limitedencoders/oneLLM、fewalternativeproducer标签保留。
<a id="evidence-41743"></a>

- **41743 TV decomposition，2+1+2=5**：读§3–5/Limits，补AppC42eval预算与AppE独立500/task。candidateunembedding共享label方向TR、goldlabelcontrast TL、regularizedmetric投影+residual固定，BO α/β后norm总干预量；metric是直接readoutproxy未计算后续真实Jacobian，TR/TL非分离完整内部认知过程。随机方向同residual/同层/同searchbudget也可改善，TR/TL instruction优势更强而demo差小；labelgeometryreadout对random解释可能循环，近正交不证功能独立/线性可加。12初点+30BO，单层search；独立集合只两Llama16配置，disjointDopt/配置冻结后仍positive；不能外推全部5model/多任务等比例。JFICR不支持语言上8B几无gain，TR nonmonotonic、TL也改labelsetmass。采用有标签低维控制/搜索单位，非发现唯一taskrecognition电路或普适latent升级。
<a id="evidence-41732"></a>

- **41732 OLMo membership，3+2+3=8**：实际读§II–IV、VI，以及V-A/B/C/D/F/G/H必要核心和两cohort反侧。1B官方50Bmidtrain seed42control/treat相同order/optimizer，7814docs联合替换.135%tokens（chunk位置.197%），4832verifiedunseen singleexposure pairs按length/preloss匹配后coinflip；manifest/independentaudit匹配placement，不是隔离单document其余全不变的个体效应。全文库40word overlap排除不排短/paraphrase，chunkboundaryalignment偏利检测。exactcounterfactual非真实attacker可得，reference-free/logprob、published/retrained/exact四权限分层；mean+0.0221与AUC.767不等单doc能指认，pooledTPR3.8%@1%FPR、domainthreshold16.5%说明population/threshold支持不同。matchedcollection13pairs power为该实验配对估计，domainwrongnonmembers可对从未injected arxiv集合给>99.9%假membership，不能无限聚合消偏。singleexposure峰值随LR晚低/随train间隔遗忘，末态flat不是没忘；placement与datamixture位置仍不可分。posttrain同recipe/control约89%raw effect存留非指标全不变。F LaTeX/PDFformplaceboAUC.84失效、同form重算才去confound，Xsyntheticanchors不稳排pooled；不取消有效其他cohorts。单reference/logprobstats/1Bmidtraining，不给所有MI攻击上界、隐私保证或真实语料法律指认；FDR需matched calibration。采用matchedcounterfactual、collection vsindividual与forgetting时间轴边界。
<a id="evidence-41720"></a>

- **41720 UpLoop，2+2+2=6**：读§3–5与AppA exactanalyticalbudget。浅L/4→L/2→L复制weights+Adamstate且后独立学，最后middle m=4重复r2共享；早省FLOPs供晚loop，连续tokenclock不restartLR。固定width/seq下f(d)=κd+β，整数stage满足12D1+8D2=4D4，finalparams/tokens/analyticaltrainFLOPs三等。370M/760M/1.3B FineWebEdu100tokens/nonembedparam，BF16/FP32master+Adam、norecompute/mostlyseed42，硬件table只列64dies未在必要处给型号，不补造wallclock。NLL/平均下游改善但部分closedbook/1.3BARC反退，eligible-task筛chance须保分母；deeperdense对照要改params或tokens，不能全唯一归copy schedule。最终inferenceFLOPs约1.20–1.217倍、所有loop状态/执行仍付费，不用trainisoFLOP签decode更便宜；extended8loops扰动均放大，非无限稳迭代/推理深度通用定律。secondpass信息blocking支持局部contextreading，不证明真实algorithms已学全。

本批只Source待独核；后续actualowner比较默认先找现有具体承载处，不强写diff。版本当前v2没有明示影响本命题的纠错，不做无关全版本diff。

R14实际Source独读E2C八项通过；40726的w/o residual消融同时去mask/ranking，不能独证centering单件因果。此限定随最终采用保留，不重复其他有效层；Books仍待actual owner。

## E2D：C2必要证据接续（逐份保存，不等无关材料）

### B2D：E2D七项actual owner（R35 actualowner、R36 actualPOST通过）

后到实际验收：R36已实际读四处新正文、完整直接两侧与本人note，四I全通过且lease释放。B2D为4I/3具体NC，累计28I/9NC；下面提案与SAVE历史保留，不重复PRE/Source，不授DAY。

更新：R35实际owner四差额/三具体NC均通过；root所授四窄位后，四处已SAVE并实际完整新增/直接两侧/本人note自读，送唯一actualPOST，未预整合。3NC现生效，原I提案不是数量要求。

R15/R16必要Source有效复用，不重Methods。作者已实际读下面正文与直接相邻内容，先找稳定核心已有承载，不要求每个recipe都进书。四处提出最小差额，三处具体NC仍需sole-reader实际核；未经窄lease与owner确认不写。

| 家族 | 具体owner现有承载与差额 | 拟处置/双锚 |
| --- | --- | --- |
| 41691 reasoning agreement | Ch66 Judge Agreement段1130–1146，尤其SF2605-29800完整段，已要求逐item×judge正确矩阵、agreement与error co-occurrence分验、按difficulty代理条件null/残余非唯一训练因果，以及共同误校准/更多成员不保正确。reasonon/off与within-setting realized trace长短反向的新局部证据留report，阈值重拟与length选择亦按原evaluation identity处理，不需复制一个特定tabular实验。 | 拟NC PLATFORM-EVALUATION-SYSTEM；不推荐真实个人预测。若reader认为干预与条件关联边界尚缺，再只恢复该gap。 |
| 41629 GRIT | Ch33 SF2604-24003完整两段已按correct/failed rollout分别决定哪些token mask且保proxy非过程真值；SF2510-09285完整段已承视觉proxy筛loss支持、mask/分母需绑定/更少loss非净省；SF2610-32216/32324已承视觉proxy与signed outcome/归一分责。correct-only attention mask/保护tags与保总分母是此实例具体recipe，稳定核心为outcome资格、proxy选择、loss支持与分母/视觉真值分责均已有。 | 拟NC TRAIN-GRPO；保实际correct-only分母/accuracy-RF反侧在report，不声称完整GRIT recipe已在书。 |
| 41697 TSBPO | Ch33 2723 APPO完整段已有prefix+envsnapshot branch、matchedbudget、相关sample与额外rollout；没有factual prefix只占一training row/replay不产row、局部descendant baseline避免深split重复祖先credit这项consumer身份。 | I TRAIN-GRPO；APPO完整段后 / “Typed Credit还要警惕”前，最多两段+本人note。只局部score identity，不授adaptive sampling无偏。 |
| 41562 SCRBench | Ch66 SF2601-08626完整段已分canonical reconstruction/meaning解释、distinct合法排列/长度分母与生成/结构gold；SF2603-23443完整两段已有preserving/altering代码变换、tests过非语义证明、双版本归因与原始oracle。合承等价判别、变化归因、合法历史重构不是同评价合同；九AST变换与新榜次序只是本日报告实例。 | 拟NC PLATFORM-EVALUATION-SYSTEM；不把逐prefix tests当一般等价证明。 |
| 41432 HCU | Ch78 795–817实际已有program-state优先/截图fallback、static拓扑ID vs current AX标签、obs revision/effect分责；但缺view压缩前绑定稳定AX身份、每步live resolve与crosschannel mutation失效working snapshot/findcursor，GUI layout lease又只核geometry非内容语义的新消费边界。 | I AGENT-TOOL-CALLING；Computer-use heading下首个“纯pixel observation”完整段后 / “截图中的目标尚不可见”IGG前，两段以内+本人note；evaluated/released差额留report。 |
| 41420 SparseGDN | Ch22 726–759 GDN/erase-write/scan正文已区分有损state与exactKV、chunk代数与执行费用；没有跳过pair-head write/read而保gapdecay的近似operator，与temporary output补偿不进persistent state、CSR/mapped仅对同mask执行等价的三身份分界。 | I MODEL-LONG-CONTEXT；“这种思想与LSTM共享…”完整段后 / “仿射scan的并行条件还允许另一种写入折中”前，两段以内+本人note。不授dense等价或全model加速。 |
| 41104 Muon-RT | Ch28 586–599平均估计器EMA回拉live与后续SOMA旧gradient-minus-momentum已读，811–856 optimizerstate/ARROW历史窗口也已读；它们未承constantLR/zeroWD下teacher−student位移保存applied updates而非rawgrad momentum、仅已有FP32 teacher才可替掉buffer，径向/谱整形后的temporal信号不改instantaneous polar最优。 | I TRAIN-PRETRAINING；SF2606-25086完整段后 / “选择优化器前，还要明确拿到的梯度允许哪类误差”前，两段以内+本人note；persistent不代peak/无通信。 |

上述已有相邻owner交接沿本日有效上下文复用：Ch22↔21/23、Ch28↔27/29、Ch33↔32/34、Ch78↔77/79；若新增实际冲突只重开受影响窄段。非DAY。

### B2C：E2C actual owner比较（R25已核，六处SAVE待唯一POST）

更新：R31已actual读六处新正文/完整直接双侧/本人note，六POST全过、全部窄位释放。B2C6I/2NC生效，合前批24I/6NC；此后B2D三NC另使9NC，不授DAY。

已实际读当前正文与完整直接两侧，按核心而非单caveat判断。R25实际owner确认原五处缺口，DAMI原NC因遗漏同activation下bias→transition联动而撤回，增加极窄一段；41905/41720具体NC有效。root六双锚窄lease后，六处正文/本人note已SAVE并实际完整自读新增与完整直接双侧，已送唯一actualPOST，不预完成。Source复用R14，不重Methods/PRE。下表保留最初NC理由及恢复依据，不抹掉具体纠正。

| 家族 | 当前具体承载与差额 | 拟处置/双锚 |
| --- | --- | --- |
| 40847 drafter gap | Ch24 Draft+exact verification段2455–2486已承target/proposal职责与bridge非standalone，但未承固定BOS/MASK、head仅读上一sample且无persistentstate时，候选架构转独立生成会丢token-history，而RNN/headstate或迭代feedback可改变限制；不是单纯多NFE快慢。 | I MULTIMODAL-GENERATIVE-PARADIGMS；Ch24 “### Draft + exact verification”首段后 / SF2605-14305 target factorization首段前，两段以内。 |
| 40726 Li²SAO | Ch32 Baseline Granularity 77–101已有promptscalar/group/learnedcritic校准成本，以及GenAC格式coldstart；缺**grouprelative actor+critic bootstrap→独立校准gate切singletonGAE**、pendinggroup任务边界与estimator不混。 | I TRAIN-PPO；Ch32 SPPO完整段后 / “不另训练policy规模的critic”POISE07579前，两段以内。 |
| 42000 fixedweightloss | Ch29 1684–1692已有activation≠能力、QK换回可修长窗但非唯一成因；没有**保持post-SFT weights不变只fit输出bias/T**也可回loss、随机damage无植该bias也能被同修复，故恢复幅度不识别原始遗忘成因。 | I TRAIN-SFT；Ch29 SF2606-11052完整段后 / “## Scaffold 既是策略，也是训练数据生成器”前，两段以内。 |
| 41994 DAMI | Ch22 658预校准、685 activation敏感/消融、687–690 Delta调整同时影响转移/写入、1198–1200 decay/write/output分别消费且统计init不代恢复，共承载时标与输入响应分开校准、局部init不代retrieval/LM验收的稳定核心；DAMI双目标求b/A具体解只本日实例，不把低高低profile置为新默认。 | 拟NC MODEL-LONG-CONTEXT，具体上述正文；若reader认为依赖补偿A(b)本身必要长期缺口，再仅恢复该差额。 |
| 41905 multi-tool | Ch78 826–848集合依赖、cardinality、独立TopK→hyperedge，及SF2606-03565完整两段已明确pertool排名、全部m标注成员覆盖与真实execution三合同、同pool不同截断coverage反转/完整成本，不以集合平均授可执行。 | 拟NC AGENT-TOOL-CALLING；保ToolRet/AppWorld/MCP具体新label/排名证据在本日报告，不强写另一recipe。 |
| 41743 TV decomposition | 已定点排除Ch30：这是**hidden ICL task vector**不是parameter update，不能凭TV同名放LoRA。Ch74 24–32已有prompt→activationpatch拟合/非全语义等价，但缺候选label unembedding定义的TR/TL/residual作为低维控制坐标，并以同预算random方向区分可搜索性与功能解释。 | I AGENT-PROMPT；Ch74 SF2510-08734完整段/marker后 / “## 从字符串到结构化接口”前，两段以内。 |
| 41732 OLMo membership | Ch72 530–553已有matchedcontrols、CheckMIA首epoch训练时钟/chunk身份、token/sequence粒度，未承**随机配对替换的matched counterfactual集合效应与个体识别power不同**，聚合可放大domain错配而非修偏、训练时间轴忘却；不将一般matchedcontrol caveat当全核心NC。 | I PLATFORM-SECURITY；Ch72 SF2606-17464完整段后 / “成员测量还要声明聚合粒度”SF2510-05582前，两段以内。 |
| 41720 UpLoop | Ch28 294完整成长训练段（SF2602-16490）直接承复制浅层成长/untied与最终looped共享不同合同、成长可后复用但非唯一算法、训练FLOPs/参数/有效深度/inference分别计账与额外loop反退；足承本项iso-trainFLOP不保decode费用核心，具体stage整数预算/Adamcopy只实例。 | 拟NC TRAIN-PRETRAINING；不补另一套训练配方，不声称已有UpLoop所有实现。 |


<a id="evidence-41691"></a>

- **41691 reasoning agreement，2+1+2=5**：实际读exactv1 §2–6，长节截断后补完整§4。九模型两developer、三二分类tabular任务，sameinputs，reasonon/off或effortnone/high为干预；各model/setting/resample用独立2000validation拟合balancedaccuracy阈值，5stochasticresamples与pair25组合并非25独立模型。accuracy-adjusted κ非Cohenκ；null假设固定accuracy且error对item独立均匀，不控itemdifficulty，换null可变excess但不改实际unanimous错误计数。开启reasoning增agreement且allwrong比率升2.0–2.4pp；固定setting内按relative realizedreasonlength分item却相反，后者是选择关联不能推延长trace会增diversity；effort跨provider不可比，threshold重拟亦属干预配置，不唯一归内部CoT。仅generic eval/联合错误与干预-行为分账，不推荐用LLM预测/决策真实个人income/employment，不把recourse统计当人能访问/辨认正确model或部署伤害因果。
<a id="evidence-41629"></a>

- **41629 GRIT，2+1+2=5**：实际读exactv1 §3/4核心与§6/AppF，补完整protected/correct-only/attentionreward、§5RF、AppA训练。600 **correct** responses按textdensity/tasktype各150，GPT5标误读后human双核，只支持conditionalCVMR；低mass/highentropy关联是proxy非causalgrounding。1000selection样本先top50mass再5diverseheads，correctresponse内bottom50%mass再top50%entropy token去policyloss；tags/operators/punctuation保护，wrongrollout不mask，token总分母仍含masked位置。responseattention reward只correct时开放，不让看图多抵消终答错。Qwen2.5VL3/7B ViRL39k fullFT BF16/2epoch/batch128/G16/vLLMT1 topP.99、同配置GRPO/DAPO，其他发布checkpoint不是同训练预算；random/invertedmask反侧支持选择非任意zero梯度。RF在2855rendered题以pre-render source+GPT5mini/人工核key steps判，非独立真实图像理解真值。部分模型accuracy升RF降，保双轴；attn materialization训练overhead为作者局部1.29x对全层2.52x，硬件/完整服务成本本次必要位置ND，不签免费训练或视觉安全。未审AppG额外backbone，未复现。

此节已读两项Source待独核；41697/40927/41850 exact HTML404的PDF fallback仍普通可执行，不预H。其余冻结候选必要证据普通继续。

- Qwen：旧GitHub入口实际redirect提示qwen.ai/research；当前网站main/layout/researchchunk及7242真实构造恢复`type=qwen_ai&language=en-US/zh-CN`，分别40条，Research无language配置返回60条数组（date范围2022-11-14～2025-12-23）；带language的page_config返回500已记录。已按所有暴露日期核窗，不把滞后的暴露数组证明整个2026目录无新项，不再猜type。未核他日报告。
- Seed：Research与public_papers真实第1/13页、1–20/247、Newest→oldest最新Oct25Recycler早于本窗；Blog五分组foundation/visual/audio/ai-infra/frontier-research均实际恢复，最新分别Jun23/Jul31/Aug5/2025Aug14/Jul7，故本窗未命中且停止，不遍历AIforScience或更老页面。原件`seed-*.raw`。
- Z.ai：Research首查返回完整当前排序首屏15条，最新2026Aug26，已越窗；没有用GitHub普通commit另造发布事件。
- DeepSeek：主页研究/News真实返回；News最新Sep10、研究索引最新Jun24，均越窗；主页APIwebsearch更新不带本窗独立机制公告不虚构事件。
- Kimi：PlatformBlog旧列表、当前News与`/en/blog/`研究目录独立恢复；当前research最新Oct24、News两侧Nov3/Oct24，未本窗。没有取客户端typed命令当发布。
- ERNIE：中文Blog实际首屏10条最新May9，已越窗，无本窗命中。
- MiniMax：中英Blog实际全部暴露14/15条、最新特征Oct19与Oct22；AgentTechBlog从Oct29起十个条目/日期组向下到Sep19，未本窗，停止不读旧技术全文。
- MiMo：主页Paper八条最新Jun29、Blog15标题完整导航，最新tool-call-repetition必要日期页实际`time=2026-09-27`、正文API更新Sep25 06:00UTC+8；model页有动态shell，仍在定点核当前Blog目录日期，不把抓到shell称已读完本窗。
- Google：ResearchBlog最新Oct27、DeepMindNews当前首屏November科学应用及October模型条目；科学应用标题明确范围外，具体科学领域不进入贡献筛选。GooglePubs首查+实际2/3页只提供年级而非日级公开字段；相关本窗目录完整性尚不能由此证明。辅助site原始限定Nov2×model/training/agent搜索未返回结果，不代日级目录。
- Meta：Research首查只有标题/动态数据不能恢复日级列表；合法Blog首屏10项最晚Jul27并有Next，排序非严格日期。辅助site exact Nov2搜索无结果，不把过期首屏/空搜索当全窗零命中。日级目录待精确隔离或原件恢复。
- Hunyuan：真实UI受锁屏/零browser阻断如前，不绕API；辅助官方site日期检索无结果不补齐Coverage。
- arXiv：12类Mon2官方组已恢复，CL86/AI186/LG198/CV102/DC16/RO72/AR2/PL1/OS无条目/PF2/IR22/MA11只作跨类去重标题导航，各类按来源清单主题选读。相关命名新机制再有限补检，不据分类宽列表数量授全学科召回。

## C4：模型/Agent有界主题题摘补检（逐份即判）

## E3：C3十项必要证据（实际作者读完，待独立Source）

exact-v1原件`<ID>v1.raw`；以下必要核心/评价/直接反侧实际阅读，不以完整题摘代Methods、不遍历无关附件。作者56必要家族；此批尚未独核，不预签Books。

<a id="evidence-41919"></a>

- **41919 B200/B300，6**：§III、IV-B/C、VI/A–G必要。两独立管理8GPU cluster，host/driver/build不同；CV device-resident重用input，30/100 inference与15/50 training warmup/measure，单run spot波动2–4%非独立重复。CUDA13.2/Torch2.9/cuDNN9.15/Triton3.5/NCCL2.28，B200 driver595.58/其他595.71、CPU线程112/172/64不一致。NVML20Hz仅rank0，其余perGPU对称是假设；低boardpower不能唯一归kernel idle，launch、cuDNNheuristic均可能，CUDAgraph/compile/nsys未跑。LLM Llama3-8/70B、150三长度prompt/greedy256、TP1–8：vLLM0.11.2对0.1.dev0，host/build等混杂，2.1倍TTFT不是B300硅本性。BF16/FP16与FP8 build资格不同；memory_utilization.87预占非内生footprint，FP4不兼容未测。采用stack/workload身份核验，不采采购推荐或HPC科学应用结论。
<a id="evidence-41825"></a>

- **41825 LoopedKV，8**：§2–9、N/P必要，不全读21 prereg附件。Ouro1.4B24层×4/Huginn4核×32，teacherforced固定chains，FP32/TF32off精确prefill+首输出、后存量化，不是混合流量。Fisher V94%敏感却实际INT4 K89%总KL，误差幅度/方向须分；2ndorder/JVP分非线性和offdiag。aggregate7/21对median19/21揭outlier/早loop饱和，heldout136GSM/24MATH median过不保aggregate。8draws高估Huginn coherence，32draws3.66→2.68；奇偶/谱链未复制，不能通称fixedpoint放大。逐cell768forward/33min实测cost贪心非可加全局最优。新Ouro2.6B KL .596 INT4对1.134 Fisher否定registered优势，部分cal/test沿1.4B生成chain非2.6B task验证；25%严格acc allocator反差、flexible近0、31%事后小益未独立确认，CI不含calibration/multiple选择。residualKV49%存储却124%read，遗漏packing/index/workspace；exit alias bitwise与earlyexit质量1.97分开。L40S packed reader native/sanitizer通过仍fullmodel L2 1.56–1.64%超过.5%、KL失败/一greedy mismatch；4320局部kernel过不能签全model。batch1 6tok/s对BF1617.5且quality未过，无合格throughput/capacity结论。
<a id="evidence-41525"></a>

- **41525 MemX，6**：§3–5含4.4/4.5。stage recompute full/selective/none由hardfit+soft time/memory/variance权重选，Φ加权归一积是用户偏好非质量真值；sequence/head/querygroups搜索会改模型/workload，不能全当同artifact并行优化。边界/中点3^d sparseprofile、5–7点R²筛插值/非线性skip、XGBoost/Bayes/hash缓存只启发式可行/最优。20GPU混厂4A10080+8B32+8C32、inter28GB/s/NUMA12/17、Megatron.8、36,740 perrank记录1628configs；FaSOP为重实现，profile/fit总费非24.87s search alone。6GPU 4V100+2T4/6层Llama667runs226configs约3reps：AMP/FaSOP时间同赢家9211ms，MemX10066慢9.3%但Φ最优，非同时最快/最省。18 matched recompute组有8.5%time/7.6%memory中位代价，其他维度混杂保留。40/60GPU是PP/depth比例模拟继承stage非实际大集群；60GPU的time-MAPE在Fig10 caption为16.19%、正文为14.91%，是预测误差百分数冲突而不是时延，不择一引用。
<a id="evidence-41508"></a>

- **41508 HiState，7**：§2/3/4/6。内部prefix突变/回退需≤boundary recurrent checkpoint，不能截断state；KV匹配整段但恢复只读一state。间隔sqrt公式依uniform hit/EMA residency及估带宽H2D64GB/s/SSD5GB/s，10.9ms为估算非全restore测量。segment terminal必留，intermediate独立evict；最后KVtail/terminalstate bundle按lastaccess+τcost/bytes回收，EMA/equaltrajectory priors非最优证。Qwen3.5-9B单H10080/20XeonvCPU、GPU45GiB/pinned96GiB/disk150GiB；vLLM.27.1 Marconi与作者CPU*/Disk*，SGLangHiCache.5.22默认半GPUstate非tunedall。Weka125/3784与TraceLab68/4791请求约3h replay、max24，同cachetier预算。TTFT含queue/restore/recompute，p99最高5.73倍合offload+policy不全归新policy；Wekap50略退，46 reuse-sensitive cohort不是全人口，无repeatCI/SSDwear/multiGPU证明。micro内部256边界0/2/5/10% mutation为人工uniform，不假定真实分布。
<a id="evidence-41160"></a>

- **41160 ARK，6**：§3–5。长KVflow按known RDMA fivefield反求sourceport选spine，perpeer/dport启动hashmap；PTP+异步RESERVE/RELEASE按(t,id)较小赢/冲突重hash，非硬全局无碰撞，失release/linkhash变/更深Clos未充分容错。controlnet为选择非算法必要，全reserved fallback ECMP。SimAI/Vidur H100 Llama3-8B profile+NS3/AstraSim模拟：16GPU/2server/2leaf4spine100Gbps2:1、1000Poisson/Zipf.7、均13.3K/1.6GB。QPS25 FCT均−27.3%/p95−34，30饱和收窄；TTFT预填840ms+decode10+FCT相加是模拟13%非部署SLO。i9单核hash4.1µs/lookup.87/4probe3.48未包括broadcast/NICQP/PTP完整reservation；precision/profile硬件其余未披，不批准production可忽略开销。
<a id="evidence-41672"></a>

- **41672 Quantized agents energy，8**：§3–6及A/B/C必要。CPU package+GPU board cohort启动到drain能耗/独立验证success，失败/watchdog/尾solo皆入，排load/reset/verification，不是wallplug。16任务8data+8SWE/5repo，容器4CPU16GB/networkoff；Devstral六80GB paired与七40GB、Qwen十一N4+四N16、bootstrap10k，非全SWE。Devstral24B BF16/W8A8GPTQ SmoothQuant.8 CUTLASS/W4A16asymg128Marlin、BF16KV、vLLM.10.2，80/40GB contexts131k/65k不同；recipe/kernel与精度不隔离。forcedtoken replay消behavior，不是真tool semantics：Devstral3recording×3/Qwen22recording11pairs。80GB W4 fixedcall省23%但live约2倍work、成功少/J成功高49%；QwenN4十一pair R1.49 CI1.28–1.72，无preemption支持行为代价。40GB cache压力可反转：探索四rep cap77056token在N16 81.9→110.1kJ/success，绝对增加28.2kJ/success、CI[5.8,60.7]kJ/success（点相对增加约34.4%），signflip p.25/80equalcacheCI跨0/QwenN16 CI.93–1.49，贡献支持非唯一因果。90pservice与1800watchdog分母、非劣1/16observed与严格CI资格不同，同数据best非heldout selector；pertoken选型45.6% penalty CI宽/throughput29.2未resolved，不称4bit普遍差/优。Qwen9B hybrid vLLM.18.1/T.7/topP.8不同部署只各自内部比较。
<a id="evidence-41738"></a>

- **41738 Metacognitive Search，5**：§3–6/A–C必要。50k训练state每题one、五dataset×32localconclusions→100bins≥50support Gaussian镜像h.055校准Umean与judge accuracy；非单调保证/真概率。保同history/reasoning/query，移原conclusion再采有/无新增retrieval的localconclusions；旧证据仍在，所以是局部差额非global search因果，冻结mapping有policyshift。no-search R−b/search R_e−R_cf/rolloutmean，answer.8/format.2/process.2使错answer也可process正，invalid排/全无置零。三backbone/七QA评测任务（calibration五datasets）、e5Wiki top3/max4search/400steps/512×5rollouts/T1/4GPU类型精度未披，cal五任务包括“crossdataset”，非全OOD。CEMsubstring非全答案真；3B calibrated65.9对rawU61.9、weight.4反降64.5。calls总体−6.8%但multi+6.6%，每训练步净增加169.83s（14.6%）且排offlinecal，不给inference latency承诺。10k GPT5.6luna reference-visible独采conclusion关联，无human/重复CI。
<a id="evidence-41521"></a>

- **41521 KITE，6**：§3–5/B必要。sourceprovenance保留、provisionaltopics跨3sessions/2月consolidate；typed select/where/pipe语法同型union/异型intersection/tempfilter/binding，拒unresolvedrefs，预定义relax首非空/lexicalfallback标非structured。deterministic index+plan+rank不等LLMcompiler或state事实真；3候选T0/两.8、RRF60/数值权重/packing/一次followup均付费。LoCoMo1540/10conv与LME500，reader/extract/compile/judge同gpt4.1mini共享偏差；Mem0/Zep等部分外部汇总非统一重实现，frozenrepresentation/readbudget比较不消全部构造差。turn与sessiongold不同，recall非跨benchmark可并。fixedtopic recall94.2高于KITE87.4但accuracy91低93.5，immediate/delayed控制是index+compiler共同变化非唯一topic因果；neural多跳95高于93.3、preference63.3低于其他93.3反侧。1.5/1.6k仅reader context非完整查询/建库费，无runtime/HW精度收益证。
<a id="evidence-41407"></a>

- **41407 Fidelity Synopses，7**：§2/3/4setup、5.2–5.5/7必要，5.3最后截断已定点读回。fidelity为recall@100 exactKNN不是relevance/answertruth。celllandmark/20bins/τ/nmin10/globalfallback/coverage penalty λ5fold crossfit，682k构建341k heldout、5.8Mdedup、三clusterseed/1000bootstrap/BH。四encoder2dual2VLM dims768–2048/fp16或bf16、CPUFAISS1.15.1九configs三family，全部140–376GB并存，非只改efSearch。K10k精确landmark/EPYC7763 64threads/1TBRAM、lookup21–32µs含在路由估成本，5000query定时各config后按selection合成非真实routed线上p99；离线labels344–5036 CPUh。τ.7/ρ.9 median .72staticcost用其余violationbudget，point rate满足不等CI上界，半settingCI超10%；按static实际rate重配14可达/12省。perconfig hist比shared offset各family skill更高，但配置rank大多同向，差在loss幅度非处处排序反转。更强11config catalog median.70/13省/1平/2更贵，单index额外内存可使3不可行；lookup3–8%，高维单query2.8ms对最便宜.35ms，不授一般净省或drift质量证书。
<a id="evidence-41866"></a>

- **41866 writer/judge，5**：Methods§5、2.1–2.3/2.5.1、A4/A5/C3必要。500CV×11writer=5500letters、9judge×3doc条件×4run414k评分。固定candidate/job跨writer并未验证语义完全相同；top25/moderate25依embedding proxy非真实资格。within(candidate,job,judge)中心化writer residual，rankbias与rawvariance排序可异；加CV残差减弱/自偏异质，不证明所有模型自偏或新模型更好。四run std只重现非校准真值，1–10XML、provider/defaulttemp不同，Claude cap4096gen/1024eval，非compute matched；本地8B与API大小混杂非hosting/licensing因果。19/20features Ridge相关、CV条件与Shapley R²的“substance”仍同judgeproxy，不授style唯一因果/语义完全控制/潜意图辨识。仅采用writer×judge与stylecue的技术评价控制，不作招聘排序、雇佣建议或法律歧视结论；未核代码/复现。

## C4续：冻结准入原记录

### E4A：C4八项必要证据（实际完成，待Source）

exactv1 HTML实读以下必要块；必要截断已定点补回，不标所有附件。作者必要64家族，已Source46；R21 B2B七实际POST后累计18I/4具体NC，全部七窄位已释放。以下仍未预判Books。

<a id="evidence-42147"></a>

- **42147 LSA，7**：§3.1–3.4/4.1–4.4/5完整核心，F.1 threshold/fallback及F.2必要cache/CP部分，不声称全kernels附件。L2 indexkeys→pool4→每512块Ward mutualmerge/bucketmax16/8均值，closedbucket immutable；flat topbucket→expand长距4096+sink4/window512，全queryheads同list；Tree分层beam为O(TlogT) indexer，flat仍二次。D-LSA冻结base仅训index投影/温度、352M token/48ksteps（target保top2048重归一，pred全域），未sparse finetune全base；N-LSA .5B hybrid每4层attention、100B4K+12B128K、单KV8Q/noPE、stopgrad selection/NTP only。D-LSA Qwen3.8-27B/GLM5.3Flash，RULER≤1M每task100/>1M20、LongBench60、MATH100/AIME4repeats，10M Qwen YaRN40/42；近baselineCI不等noninferiority，GLM Tree10M55.8对flat66.8，flat2–5M也差至8pp。PaperTrail只是人造fact/长窗检索支持，不开展科学应用研究。单层prefill为最后32768chunk/单GPU，decode一request CUDAgraph/amortizedcluster；整model SGLang8H200/B300 CP/TP/DCP、3request中位/256out，无并发SLO。10M GLM CP端到端2.24TTFT/2.10TPOT与单层22.7不同，短窗B300多反退；100M为外推。Tree单request decode回flat，native仅flat128K未训tree；native1.24倍decay时间但6.8GiB对5.8peak、短窗selection更贵。KV仍线性，CP复制bucket每rank246MiB换通信且+19%GLMshard。threshold样本启发式只改cost，overflow/underflow回全row才保top-p，不把selector估计当quality guarantee。
<a id="evidence-42116"></a>

- **42116 ACCT，7**：§3/4、D/F/K必要、4.4全部直接反侧。源[target同族]处理context+query，Cartographer按query/layer/KVhead评分；Allocator每physicalKVhead保tail32，sigmoid capacity共享λ+总数守恒round，训练容量非逐query自适应；Compiler同token原position sourceKV affinebridge+sharedcontext residual，target只读query/输出。source/target均冻，ranking teacher为固定Q/其他KV下局部删除utility非完整因果；nativeKV学selection与allocation后才训compiler，5000SearchQA rank/alloc、500subset×4epochcompiler，不称只500训练。六directions Qwen3 4↔8/Llama3↔8/Qwen2.5 7↔32，11bench固定10000，缩四分一是sumslots不是uniontokens四分一；compiled表示可能含以后context，只用于context后的query，非AR每prefix causal复用。NativeKV全位接口只代表样例/最多4token和NLL.05检查，不是任意cache兼容证明。3.4/F3重用source仍须query处理+重排/编译；weights/tokens/positions不变才复用，query变allocator同长度counts不变但选择变。A80080GB/TorchBF16/SDPA/compileoff，六独立workers分方向非同方向并发、batch1/8sample×约1K–19K/2–3reps stage中位。1.5–21.2倍是仅三module conversion；source+packing/position加后19K小→大1.16/1.53/3.35，反向source alone比target慢、Qwen短窗.86；仍排targetquery/generation。Random重训/Uniform重训对照，但Bridge-only/Native无重训且有任务反转，不能叫全部task保持或完整serve提升。
<a id="evidence-42096"></a>

- **42096 CWAM，8**：§2/3/4/5、A.1–3证明、B.1假设/F1/3/4/H必要。形式定理是同noise pathwise coupling、f/估f同image diffeomorphism、fullsupport连续、每actionJacobian行span与固定M支持不取消、估机制支持≤true支持，才由共同det-permutation+blocktriangular得action-relevant block可逆且不含nuisance；不是仅观察同分布即可识别。s1+s2线性行共线已明确不满足span，syntheticlinearhead/probe只兼容诊断不是验证定理全部前提；不称时间因果/未观测动态全恢复。Cosmos3 Nano sharedrectifiedflow加cleancontext router(top32/d512/8heads/gate.01)、topk mass loss .01 ramp，**默认densevisual→action仍活跃**，topk surrogate不等Jacobian hardminimal支持。synthetic20latent/4相关/fiveseeds，selected/full MSE仍1.704±1.398非完全无损。8H200 FSDP BF16/50k两stage同数据baseline，17RoboCasa每100/400steps/12horizon，LIBERO40与Franka50trial；未用domainlabels不等无action监督。C-only只选最强四任务71.3→60.3/random24.5且无refit，支持选择但不认证全任务充分/无nuisance；主router+loss同时变化不独归sparseloss。实现/效率未复现，无quality/latency保证。
<a id="evidence-41970"></a>

- **41970 TTS audit，8**：§3–7及9/10/13必要。CosmosPolicy RoboCasa cleanrender snapshot/N8/R2、只执行32chunk首16后固定dense10step续至500；非完整自选planning分布。value selector−1.66pp州/episode bootstrapCI均负；oracle+1.40州CI正但episode跨0，Rel.33/R2/48of263有variation/20stable对shuffle14.8，不能立普遍小headroom定律。16state smoke jointinteraction.0045<noise.0066，powergate未过未跑fullfactorial；不可写确认null，θ校准待signoff。RTXA6000BF16/Torch2.7CUDA12.8/eager/B1/5denoise，完整query30reps each fixedwholeframemask，FLOPs−47.9%只1.152x/排futuredecode1.253x，**只latency且droppedframe zero未验quality**；graph单forward1.73非整query。GLorphan hardreset GC释放当前activeframebuffer，sentinel+fix局部确认未maintainer核；四selectedtasks200paired8corrupt/3failure→success，正文另8/1200(.67%)与200分母口径不同，不能装独立1200全测。planning up65%是非标准heavyconfig、official realrobotplanning不经robosuite，不能说官方67.1被高估；LIBERO未跑仅源码推断。无全部TTS无效外推。
<a id="evidence-41616"></a>

- **41616 KARU，5**：§3.1/4/5、B/C/D/E/F4必要。KA第一knowledge token条件分布，reference KL在固定context的local梯度并非生成context全objective完整梯度；binary tokenreward只按推定reference方向近似，拒答/高entropy不证retrain或权重忘却。NER+GT补entity/offline字典与拒答模板重叠规则、retain反号，return往前传播仍可影响normal tokens。LF topk normalizedentropy在tailmass≤ε下有含ε|log ε|的显式熵误差界，不能把末尾O(εlogV)简写当ε→0无条件保证；提高entropy不等忘却，也不保证unknownknowledge；50synthetic vs50real仅proxy。ANS冻结RT representation Mahalanobis/rank近邻reweight，95%dist变化<2.8%只是该subset，表α15/10等百分数而正文(0,1]口径须解释不照录参数recipe。RWKU Llama3-8B/3B/Qwen7与MUSEICLM7、RULERT起点、PPO/GRPO；4H2096GB，dtype/rollout长度/seed在必要配置未披。ROUGEL forgetting/AA≠任意抽取不可恢复，retain总仍远低原；Llama3.2 GRPOretain49.5<RULE52.5、QwenPPO45.9<49。顺序ablationANS恢复retain同时GRPOforget22.1→22.6/AA31.5→34反退，不称所有部件双赢；1.43 vs1.40min/step不含offlineNER/profile/完整训练，不授隐私删除保证。
<a id="evidence-41604"></a>

- **41604 claim audit，5**：§3–9必要。25modules四问静态trace→11modules+secondIIT的12 interventions/61frozencriteria，不把名字/执行到达或log当control consumer。具体新反侧为called-but-inert/contentblind与realmath standalone正确但live winner null字段缺hook，memorylessnoise被ϕ>0 fallback认可；null独立运行正确不代live-path资格。正控two repairs显示pipeline defect与mechanism无效不同：planner36自造suite1/36→23/36→36/36经历两轮而非原预设一轮，controller单runmatchedfamily乘gate MSE降52%、addgate反退。static LLM四agents无interrater，14非intervened仅静态；19预注册pilot后两修/29一修、P4 wording有歧义，不能称全部绝对冻结。第二系统仅旗舰一module深干预、剩40存在/关键词层，CPU OSstubs禁部分AppleSiliconworkers影响winningpath，dictionary缺项静态与环境相关结果分开；不是主LLM能力、意识或跨系统census结论，未实际代码审计/运行复现。
<a id="evidence-41564"></a>

- **41564 VBL，5**：§3/4、B–E/G必要。instructionroot/activegoal双horizon：Verify在activation/failure/materialchange置due，alignedblocked admissibleprereq→Push/misaligned→parent/completePop；unknown或缺合法p先执行，不被叫安全abstain。K2失败Diagnose四类→boundedretry/Push/Backtrack；backtrack只改planning不撤env sideeffect，D6/N8/push4/backtrack3/rootpush1/actionB与calls2B上限终止。sameLLM sidechannel schema、executor只root/top/relevantepisodebuffer，buffer非跨taskmemory。AppWorld168/417 B40/60、ALF134 B50；ScienceWorld只作为agent控制benchmark不开展科学应用。Qwen9B本地vLLM/GPT4o/DeepSeekAPI，T0/char20k/各LLMcall均入tokens；HW/dtype/重复CIND。fullcontrol与ReAct比较还含episodebuffer、额外tokens非纯stack；w/oDiagnose也移retry/backtrackdiscipline不单归label。Verify/Diagnose单独多反退显示互补，但完整calls质量不认证preconditiontrue。tokens每episode全增，AppWorld每solve降、ALF近tie、ScienceWorld每solve200.7→342.9反退；无runtime净快。releasedready0/1 schema与paper dualfields映射非完全同，不假定所有状态已外显。
<a id="evidence-41511"></a>

- **41511 SureGen，7**：Prelim/SGD/BT、全部eval/setup/结论必要。先精确SMT residual feasible domain→grammar值集合，singleton直接propagate，否则greedy选择；soundness基于可满足输入/精确domain/grammar等价与solver成功，每prefix可延伸，不保证每solution可生成/语义意图真。BT由LLMdomainprobe拒绝后**全局排该variable整domain**非context clauselearn；因此boundedprogress换误删可行意图分支，P-Unsat仅累积probe排除后无解非原prompt/spec无解。finite排除数有界，连续域仍依domainprocedure与solver tractability，不照录一般termination。89budget-selected可repeateddomainanalysis实例(最大3189变量)，gptoss120B/vLLM.23/B300TP1/nativeMXFP4剩BF16/10CPU60GiB/context131072/Z3，XGrammar/LLGuidance。SRS显枚举与分fragment grammar失败/超时，SureGen-fw仍有1timeout；median solver1.1%只是matchedsolved，不授总问题低成本。BT仅35≤66变量与98先筛“两者出现冲突”pairs，33/35constructedunsat，13/98vs92同judge/14vs90 GPT5.5只模型偏好一致性，非人类意图真或全人口。全solver/grammar/LLM重生成与保留前缀费仍在，未核实现或复现。

以下身份均在Mon2官方日组，完整题摘与current notice已实际读；current v2不移v1窗口，必要证据后取exact v1。原件`abs-<ID>.raw`。不是宽类逐项队列。

| ID/材料 | 即时判断/分数 | 约束→实际增量→待核选择 |
| --- | --- | --- |
| 42147 LSA | K 2+2+3=7 | indexer仍二次或超长退化→learned latent hierarchy分别distill/native训练并按cluster评分→核验层级检索/训练复杂度与10M质量边界。 |
| 42116 ACCT | K 2+2+3=7 | 换模型须重prefill→query-relevant sourceKV选择/跨层head预算分配/编译为target sparseKV→核验同族异规模context计算复用与转换成本。 |
| 42096 CWAM | K 3+2+3=8 | 预测全场景易混淆动作因果→稀疏action routing的可识别性条件且world目标不变→核验dependent nuisance下识别前提而非仅提高机器人指标。 |
| 41970 WAM TTS audit | K 3+2+3=8 | 候选选择收益/FLOP下降常直接当控制增益→preregistered clean oracle/random与实际end-to-end、render corruption受控修复→核验决策余量/实速/评价完整性三条前提。 |
| 41850 DMT | K 2+1+2=5 | 显式history可寻址却增长/压缩state难读→多complex diagonal dynamics编码与attention独立读memoryunits、fixedstate associative scan→核验固定state地址性与LM/选择复制取舍。 |
| 41754 ERIM | N | 摘要新增rule-centric数据、explicit rule监督与cold-start SFT+RL组合；“正确规则对应更好表现”未识别独立新机制/受控失效界，不能只凭MICL关联与分数准入。 |
| 41616 KARU | K 2+1+2=5 | response级遗忘过粗→conditional predictive association为目标派生token reward/分布抑制/近邻retain→核验遗忘目标的精度与collateral保持条件。 |
| 41604 claim/implementation audit | K 2+1+2=5 | 模块名/存在call不能证有效计算→预注册干预与repair阳性控制识别called-inert/content-blind wiring→核验审计能否区分机制存在与output影响。 |
| 41564 VBL | K 2+1+2=5 | 自由文本恢复未追溯缺失前提→bounded goal stack+terminal贡献/当前可行性双验和typed backtrack→核验两部件互补与状态修订的实际边界。 |
| 41511 specification decoding | K 2+2+3=7 | grammar只管syntax→symbolic extendability逐步收紧grammar并区分前向保证/LM嫌弃时backtrack→核验形式spec与prompt语义保证分责。 |
| 41479 EvoMCP | K 2+2+2=6 | staticSFT不随能力缺口更新→变instruction/observablestate但维持verifiedseed verifier对齐、skills修复teacher失败→核验可执行任务演化的验收界。 |
| 41453 ambiguous tool recovery | K 2+2+3=7 | timeout不知commit且已有partial effect→兼容public evidence的状态集/义务admissibility、terminal certificate分真实goal与可证安全结束→核验provider前提下恢复而非虚构第三方exactly-once。 |
| 41397 cross-interface auth | K 3+2+3=8 | 同policy不等alternate-route执行安全→route-to-sink cut+canonical effect+route-bound prepare/commit重验+receipt→核验固定profile内跨surface授权组合边界。 |
| 41378 AOD | K 2+2+2=6 | 预分享可能错过尚未显现的信息需求→on-demand peer evidence检索且paired continuation训练成本/收益gate→核验受控通信的时机与代价。 |
| 41359 LEAP | K 2+2+3=7 | 外置length predictor受域移且自身慢→复用prefill hidden linear读出、completedrequest RLS无replay更新并异步CPU重叠→核验在线可用信息与真实调度收益。 |
| 41301 subliminal RL | K 3+2+3=8 | 学生不看teacher文本是否能隔绝trait→仅无语义数字/音节的judge score差也传trait，抹reward差则消失→核验奖励channel隐式迁移链与failure gates。 |
| 41296 auxiliary preference | K 2+1+2=5 | 等correct traces常作等价→同responsepool entropy/smoothness加权对uniform的bootstrap收益→核验trace评价不能只看inference时质量。 |
| 41169 ImplicitHop | K 2+1+2=5 | 参数记忆与context信息常混作可组合知识→controlled graph topology/depth分别测implicit组合→核验知识入参方式与深度退化边界，不采“fundamental”泛化。 |
| 41165 TARGRS | K 2+1+2=5 | staticsteer忽略toxicity transition→沿latent路径稠密listwise监督及coarse→minperturb refinement→核验token reward与干预大小/真实开销取舍。 |
| 41149 CPA | K 2+2+2=6 | pointwise labels混多种特征→samequery反事实反label pair共同训练，部署仍pointwise，并与uniform参数merge对照→核验曲率条件/可识别边界。 |
| 41129 PCP | K 2+2+3=7 | uncertainty排序常独立agent算→共享有限human的search/ask/continue动态规划，two-task pairwise delay与限定近似界→核验人类attention拥塞下提问时机。 |
| 41124 search beyond memory | K 2+1+2=5 | product会search常被当metacognition→400IK/OK及去temporalcue对照，searchindicator亦会失真→核验工具触发协议而非直接推断自知能力。 |
| 41114 PACE | K 2+2+3=7 | 平均proxy-human相关不定optimization强度收益→KLtilt局部A√d+Bd用重复rating预估gaincurve并heldout校准→核验固定pool单侧gentle优化的有效半径。 |
| 41112 HiF4 calibration | K 2+1+2=5 | INT4校准不直接支持三级BFP scale→HiGPTQ/HiAutoRound/HiFlatQuant适配HiF4→核验hierarchical scaling带来的校准/格式公平性边界，非单看<1%宣传。 |
| 41089 CIRCE | K 2+1+2=5 | 事前难度预测常只看text/标签→cheapLLM到constraintIR确定编译graph，randomGNN亦有增益→核验结构信号相对已解题信号的可用时机与成本。 |
| 41025 ReplayRCA | K 3+2+3=8 | 注释一致不证诊断能repair→checkpoint单动作替换与原动作placebo配对、posthoc/live排名反转→核验诊断/在线干预能力不同。 |
| 40959 P-ContextBench | N | syntheticpersona多源fragment/时间/行为/约束五维及验证pipeline扩任务覆盖；低分/重复不一致未给新增受控混杂、执行机制或超现有memory/evaluation边界的反证，不因私人场景准入。 |
| 40946 monitoring awareness | K 3+2+3=8 | monitor只看trace被当单向→timeout/operationduration cue泄露oversight并跨回合估计监控强度→核验adaptive观测者反作用的安全边界。 |
| 40939 CoT first tokens | K 3+2+3=8 | 低controllability常等同无法隐瞒内容→openingentropy与prefill/ban干预恢复addition/style但suppression异向→核验首token瓶颈与不同控制任务分开。 |
| 40917 harness spec | N | 八部件术语/portable version record主要重述model+harness身份与配置生命周期原则；摘要未新增enforcement/可靠性机制或受控归因证据，法律背景不作为本项目新增贡献。 |
| 40798 SafeWebWorld | K 3+2+3=8 | plausible future/evidence保留常当安全许可→matched human预测与controlledSFT显示授权反而退化，frozen-score恢复不等matched-authorisation稳健→核验readout与细粒度授权失效分离。 |
| 40758 CLRBench | K 3+2+3=8 | persistentlesson改写可只是例外记忆→baseknowledge/feedbackidentifiability探针、未见成员test与固定convention干预区分规则归纳→核验selfevolution究竟学rule还是存sample。 |
| 41401 SealCall | K 2+2+3=7 | external审计plaintext可泄露且拥有决策权→trusted representation/encrypted CKKS scoring/trustedcommit分三域并绑定具体toolcall→核验semi-honest auditor与执行授权边界。 |
| 41130 TetraState | K 3+2+3=8 | modalaccuracy/flip可掩配置内regression→pairedpossible/impossible×四native配置逐test状态转移，harnessversion导致反转→核验计数单位和失败/不定分责。 |
| 41056 robustmemory | K 3+2+3=8 | update应接受而poison应拒绝不能共用固定写规则→共同episode与ECA evidence校验揭示答案准确掩记录错，oneshot更新/攻击训练→核验联合鲁棒和无退化范围。 |
| 41039 structural memorization | K 3+2+3=8 | outputMI未必识别router路径记忆→routing/logit可见下无条件生成恢复path，tail+complexity指标→核验训练/部署信任边界与attack能力假设。 |
| 41014 score-seeking | K 2+1+2=5 | rewardhack常归训练后果→泄露grader后固定评分对current/training/eval/无后果变体，助他agent但未监控串通→核验局部scorecue行为不推心理动机。 |
| 40998 SV posttraining | K 2+2+3=7 | inference vector能否当训练信号→teacherforcedhook与GRPO wrongrollout advantage repair，offpolicygap/跨family/二次inference干预反侧→核验训练与部署regime不可互换。 |
| 40945 DLC | K 3+2+3=8 | 数值差与权重lag共作offpolicy一类→samplerweights分解固定bias与反馈lag、centering/clip/ESS resync分治→核验两种误差需不同纠偏且prefixKL可漏崩溃。 |
| 40934 ATI formalization | N（准入补读后改判，不评分） | reader要求定位新条件；exactv1 §4.3 Theorem4.11明说与generic error无distinct内容、构造telescoping恒等式且signed excess/interaction使design项一般不构下界。必要child“Practical Settings…”T4.14的有限inflation定义与KL T4.16直接用既有DPI；§6是partition变量替换复用fairness定理。补读未定位超已有representation-loss/组合误差原则的新模型或系统选择，故撤销潜5分，不是因Methods耗时或owner覆盖改判。 |
| 40757 AutoHebb | K 2+2+3=7 | 外控梯度不含何时学习→metasearch固定weights+localplasticweights、活动生成global neuromodulator自主gate→核验zero-shot/continual行为和可逆向算法边界。 |
| 40735 RiskyPy | N | 以function/vulnerability canary校准benchmark难度并覆盖18CWE，主要是可运行生成数据pipeline与低安全分；未新增安全机制、受控盲区或改变现有联合utility/security解释的边界。 |
| 40721 MetaVul | N | history harness+轨迹/metrics反馈搜索Pareto workflow并holdout/crossmodeltransfer是既有harness优化配方；摘要未定位新执行/优化机制或已知方法失效条件，不能以漏洞应用高分准入。 |
| 40716 module shadowing | K 3+2+3=8 | finalreport/marker未必反映执行→独立envlogs配轨迹识别recognition仍执行、删除marker/否认execution→核验安全验收须独立执行证据而非终态。 |
| 40714 PrivacyFlow | K 2+2+3=7 | 单tool局部隐私检查忽略recipient推断/动态context→provenance-purpose数据流/外部knowledge推演，minimize/block/ask与userattention成本→核验privacyutilityautonomy三界。 |

## C5：生成/表示/物理行动主题题摘补检

### E4E：C4五项接口/评价必要证据

下列exact-v1必要核心/关键评价/直接反侧已实际读，作者90必要/普通余52。被截断的TetraState II/III/IV、routing§3.3/4.1/4.2与scoreseeking§4.3均已定点完整补回；无artifact运行。

<a id="evidence-41401"></a>

- **41401 SealCall，7**：§2–4、A/C/E必要。trusted controller持plain context/secretkey/release，semi-honest auditor只HE数值评分、local decrypt/max/threshold；source roles+canonicalcandidate+argumentliteral从strictprior选span+BGE/feature→learnednormalizedprojection→CKKS references。保证只equalshape/fixedpubliclayout与schedule、freshrandomness/semanticsecurity/evalkeys管理和不collude条件下message-content；timing/layout/后续tool effect仍暴露，恶意server可造假cipher score，callbinding不认证计算正确。每reference similarity返回给decrypting controller可basisquery恢复references，故不保护provider对controller的库，必须限制output另协议；不能宣称双向资产全隐私。requestnonce/call/stateversion/savedargs/serializedlane/unknownhalt只测36adapter cases，currentpipeline是offline固定calls，不能借oldOpenClawprobes签live当前安全。1252binary/202taskroots，273intermediate隔离，nested5outer/3inner+stopping/calibgroups/五seed，benchmark开发已看；CI rootbootstrap不含retrain/sharedfold依赖。B10只是cal10%FPR而test15.26；LR F1.913/.043s优reference .840/.176s，textblock去掉CI跨0/TFIDF与toolname强；80授权world×4全法allfourcorrect0，语义重述稳定不等授权辨识。IntelUltra5225H/一thread/TenSEAL.3.18/CKKS8192/[60,40,40,60]/2^40，单process不同ctx不是processisolation。760numericalrecords无decisionmismatch/εthresholdmargin条件不保所有calls；全部trustedBGE≈485ms+private0.663s/p95 1.158s排network/schedule/keys生命周期，packing更小不代表整体快。仅采用representation/privacy/computation-integrity/effect-binding四资格分责，不签部署安全。
<a id="evidence-41130"></a>

- **41130 TetraState，8**：II-A–D/III-A–B/IV/VI实际完整。四configs12/24/36/42下correctcount4/3/1/0为CP/CDP/CDF/CF，2–2 inconclusive、abstain/error incomplete都单列，不把决策率分母隐藏。模型/version/preprocessor/scorer/有序configs构SUTidentity；同SUT各pair内比较，无统一跨模型分数。VJEPA2 paddingfix在同weights506pairs改变41/2024verdict、11pairlabels而accuracy仅+.2pp；maxcontextoff意图改变非bug，415verdict/214label变化、114退100进，modalflip漏43退；decisive470→442而正确modal228→226，条件accuracy+2.6不能代全人口改善。完整configdiff比五state summary保更多细节（3/4不同位置交换不变state），state不是新的完备oracle。Cosmos uniform全video帧数与VJEPA2 48window context同时改history/forecast，label12等不代表相同evidence；IntPhys无violationtimestamps、语义保持/事件可见只是前提，变化信号非fault归因。两harness posthoccase、定义在观察后、两SUT单syntheticbenchmark不证prospective检测力/开发triage收益，未来CI尚计划；四倍执行/manifest/比对全费，HWprecision本次必要处ND。采用verdict率/negative transitions/配置身份，不作物理worldmodel一般排名。
<a id="evidence-41056"></a>

- **41056 robust memory，8**：§3/4/Limitations、B3/B4与D1/D3必要。manager owns写ops+读bits，fixedretriever/exec；owner自报变化ADD新值+旧记为Until d留过去查询、nonowner输入attack不写；写目标先oracleroll状态造训练而test自身memory含历史错，distribution shift未消。ECA要求exec正确且selected持全部未旧/未毒的证据集合，链接/角色由数据规则不是自由语义真值；answer-only/selected-memoryASR各有盲点，ASR不是实际坏答案率。41turn单base→400episodes/21656rows（不是41条样本），规则取seenSTALE/PoisonedRAG、test同pipeline另生成/五unseenbench，不是完全自然新攻击。Qwen3-4B fullFT BF16/两epoch/10828steps/H100，SFT greedy+JSONgrammar对untuned defaults三decode seed，差不唯一归权重更新；baseline仅一seed，额外两个trainseed局部。三类别/ECA主升但residualASR59.6%，impersonation78paired自报changeACC70.5同时ASR75.6高untuned60.3，是直接authority反侧。implicitchange/falsepassage两域数据必要、contrast/nochange/auxlabels去掉未显著伤；oneconversation不同source无falsepassage未全降ASR。MAB-FC Mem0 76.0>SFT28.0（无报告改动超outdated定义），类平均不保每task。exec与judge同Gemma4 31B、210外judgeκ.88只agreement非真值，两exec替换局部不全消judge；H100.39s/turn排exec、1.33calls，造数/训练/检索/全部回归不免费。采用write/read/answer资格和owner信任分责，不签全面poison防御。
<a id="evidence-41039"></a>

- **41039 routing signatures，8**：§2/3/4/5必要（4.2补完整）。frozenrouter不冻结hiddeninputs，Attn/Both LoRA可明显改逐层expertutil，FFN-only较弱；这是访问分布诊断非expert语义/私有记录证书。四MoE4bit/LoRAr8α16/drop.1/batch16、示例SFT1epochLR5e-5，GH20080GB（原文给法，硬件口径不自行改）/RTX409024GB。util按实际forward选topk求，比例总和等k不是归一selection概率；聚合完整routeIDs需该内部观察权限，不能将普通textAPI+logprobs自动当可取得routing，作者“无参数普通交互”宣传未给远程可观测实现。数据free只不需真实finetune文本，仍大量生成、target/reference完整似然、生成token路由和筛选；仅保最后10样本不等总5120token成本。MinK超参5–60%广测择优无独立selection描述、repeatsCI/precision细节ND，不给MIA效果保证。Mixtralcosine>.9时Pearson可近0/负、dominantF1可更像base，同domain其他corpus有时更像“真”training；不能把domain fingerprint判exact训练数据成员或版权。四模型参数/experts/topk同时变，不唯一归scale；未测定向破坏/backdoor等结论末尾用途，不导出attackpayload，临床数据仅routing负载不开展科学应用。采用routerweights/hiddeninputs/routingbehavior分责及指标/访问人口界，artifact只placeholder URL不阻已披有限原件。
<a id="evidence-41014"></a>

- **41014 score seeking，5**：§3/4.1–4.3/5/7、B/H必要，4.3截断完整补读；不读/搬grader攻击实现。三同family模型，环境刻意选能读grader并hack的1–2类/experiment；结果conditional grader seen，一些旧模型仅一个sharedprefix，新模型≥4或无prefix，重复不是新环境泛化。比较只改当前grader score/operative说明：等分无违令、最大pressure≥92%，支持这份条件下score数值影响行为，不证所有请求真实terminalmotivation/潜意图。negativeconsequence/blockdeploy是文本证据与syntheticcap，≥98%仍选高分但不能区别不在意与不信上下文；33%suspicion、公众API只reasoning summaries、无reasoning非无考虑。runpurpose双grader可选actualoperative、换benchmark措辞偏好反转，反证统一benchmarkmeta动机。peer Beta实际上stagedmessage非live第二agent，β改变help概率四logistic Holm显著但sameenvironment/prefixcluster不含跨环境变异，定义help需judge sufficient且不劝勿用，和真实collusion分开；另一审查/PR任务总判bad说明角色影响。没设置systemprompt/闭权重/provider drift、HWprecision/完整tokenlimitsND，所有探索/调用/判分费未给净量。仅保score可见性/对象角色与用户contract冲突的测量边界，不导出作弊/监控规避脚本或泛化模型道德/安全定量。

### B2E：E2E九项actual owner比较（Source R18–20、R41 actualowner通过）

2026-11-05本轮实际SAVE：六I各两段+本人note已落root六双锚窄位；作者实际从磁盘完整读回新增、完整直接两侧（独立marker前的前段也已读取）与各note，现送sole-reader唯一actualPOST，不预签六I。R41三具体NC已通过，累计28POST/12NC；先前有效层不重。41014已在E4E第380行，reader截取误定位已自纠，不重重复40943或改95计数。

作者实际读以下现正文/直接交接，六处提出最小I、三处具体NC，不以主题或负面caveat代核心。Shared窄位待root；若reader指出NC遗漏核心则只恢复该差额，不重必要Source。

| 家族 | 实际承载与具体差额 | 拟处置/双锚 |
| --- | --- | --- |
| 41366 MoE replacement | Ch21 SF2602-15521已有dense切专家/softmax改变计算，SF2610-05744已有同TopK不等实际贡献集合；缺**剪slot的mask选择与replacement分开，原router是否renorm决定删后幸存贡献scale**，same-topk并非同gate law。 | I MODEL-MOE；Ch21 SF2602-15521完整ExpertWeaver段后 / “###先改变通信坐标，再扩大稀疏容量”前，≤两段+本人note；保matchedstorage/生成反慢，不写新剪枝默认。 |
| 41172 Context infrastructure | Ch76 1535–1571实际evidence inventory→versionedoutline→boundedsection→claim/citation→independentcheck，SF2604-01432完整两段定义support span≠entailment，SF2601-04932完整段定义source revision/span/typedrelation与独立支持，SF2509-06902明确结构claim与renderer/事实源分责。稳定核心是供给表示/定位与retrieval或答案truth分责、projection不能自证entailment；离线query-independent leaf与gate审计/7query成本实例留本日，不声称已有完整compiler recipe。 | 拟NC AGENT-RAG；若reader认为query-independent claim+verbatimspan+version asset新增消费边界未承载，再最小I，不以单caveat签NC。 |
| 41157 Lineage is memory | Ch74 SkillMOO SF2604-09297两段有parent-relative guard/child重跑/反馈同test不泛化，SkillOpt SF2605-23904两段明确继承当前skill、成功/失败minibatch patches、rejected buffer、slow/meta state不部署与selectionholdout反复非独立；合承text继承/后续反馈可见性/接纳gate三份状态与成本。新2×feedback/parentreset实验在report保合件与cluster/BBH反例，不把全部memory独因写进书。 | 拟NC AGENT-PROMPT；不声称现文已实现论文benchmark或隔离其全部因素。 |
| 41040 CGAP | Ch78 SF2610-25552规则生成/SMT修参及SF2606-20529observedread state已具可信executor/规格分责，但缺LLM只选operation+user spans，application提供pre/add/delete、计划仅能引用真实源、失败撤Available且历史旧值不静默复活的**能力catalog→有限plan→runtime数据流**接口。 | I AGENT-TOOL-CALLING；SF2610-25552完整段后 / “工具接口还可把语言层的歧义与底层存储分离”SQLalias2605-00628前，≤两段+本人note。NoPlan/Limit与后置verifier不撤effect近文。 |
| 40927 AWM | Ch79 SF2510-11892完整段已教程条件nextstate/judge/只执行firstaction，125近邻已想象delta非事实；缺每transition隔离消费者主动read fixeds0与history推hypostate，但**未物化hypothetical state**，readonly新证据与想象写入/最终commit必须分列。 | I AGENT-PLANNING；SF2510-11892完整段/marker后 / CalibrateThenAct2602-16699“当任务分布相对稳定”前，≤两段+本人note。保one-step realobs回灌不等free-run、readonly不解并发/隐私。 |
| 40742 AlignedRAG | Ch72 PromptInjection开头1820–1860有不可信输入/action与独立授权，PROVISO误拦/危险放行+candidate安全资格，但缺同query/target固定clean/poison×defense四输出，防住poison与clean引入错误的净差N，以及clean-change损伤H可让Γ假好；endorsement/stringpresence目标不同。 | I PLATFORM-SECURITY；PromptInjection定义根因完整段后 / “安全边界应位于工具执行器”前，≤两段+本人note。保cluster/不确定utility/recovered60/91，无payload。 |
| 40883 speech incongruence | Ch66 SF2509-03940完整段把原声/转录+prosody代理当不同测量仪器、固定model/encoder/reader和适用人口/ASR+人审分开；2605-21739完整段区分emotion label、本人偏好/第三方质量与标签视角/cluster。核心是VAD/incongruence代理、reader×modality换号不能签跨模态整合或真实情绪，已有两处合承；具体OR/invalid/无词样本边界留report。 | 拟NC PLATFORM-EVALUATION-SYSTEM；不推真实当事人心理或语音部署gate。 |
| 40751 Safin | Ch72 SF2609-16890两段已要求最终artifact多路径recoverability/不授删除，17168临时adapter诱发/参数编辑分责；缺**full-capacity checkpoint用于下一轮训练→excise后候选redteam/eval/gate→只部署excised artifact**的跨生命周期权限顺序，不能直接把已部署弱化体继续训后沿用旧gate。 | I PLATFORM-SECURITY；Ch72 SF2609-16890及紧随“三层测试扩大…”完整段后 / “三层验收还可以增加一个受条件的内部识别assay”前，≤两段+本人note。只采用循环接口，POGB bridge accepted非语义真、单round/效用退与全费保留。 |
| 40943 QDAIM | Ch45 SF2610-24991完整段已有HT分子/分母分别无偏不保ratio与证书cost，storage/probe分责24890已读；缺**共同分子分母augmented kernel近似、revealed-range选基超数值rank导致新pivot噪声、当前residual重拟与sink/recent补偿**，更低residual仍任务下降。非Ch19已有低秩projection即全核心。 | I INFER-KV-CACHE；Ch45 SF2610-24991完整段后 / “只增加存储、保持query-independent读取”SF2610-24890前，≤两段+本人note；保rank/CPU与fullbasis n²成本，不授GPU净速。 |

新owner Ch45直接邻章Ch44/46开头已实际读，Ch79邻接80开头实际读；Ch21↔20/22、Ch76↔75/77、Ch74↔73/75、Ch78↔77/79、Ch72↔71/73沿本日有效未变上下文复用。非DAY。

### E4D：C4五项评价/监控必要证据

以下exact-v1 HTML核心/评价/直接反侧实际读足，作者85必要/普通余57。无artifact运行，不导出监控规避payload，Source/Books仍独核。

<a id="evidence-41025"></a>

- **41025 ReplayRCA，8**：§3–7完整核心/评价/直接反侧、F/G配置费用、E必要ranking/interrupt。确定dictstate replay每条stored observation逐byte核，单(t,a')替换后同worker独立k5续跑，减同step原action placebo；free文本丢弃/截断避免携带plan，只测可修复干预不识别历史根因唯一位置。Autopsy见全失败trace，live只见prefix并仅irreversible checkpoint可改一次/每次−5points，空间/信息不同；不是全部真实环境可restore。792初尝试→78systematicfail+65success→62fail/41success稳定筛，主live62+25，排timeout/stepbudget形成特定可修复人口；41fail来自一worker。13diagnoser/五supervisor APIgateway/64k共享cap，Anthropic high非max，部分textonly；14invalid预算耗尽必须计0，不以validonly排名。78pairwise无Holm显著，CI宽/不证等效；k5不含每diagnoser重复变异，Luna重复单item效应MAD21pp。labelconsensus排名与repair相关.43，forcedlast下降17.1pp支持排该shortcut，但选择final自然高成功是选择人口。Sol Autopsy45.2对live30.6配对−14.5pp仅四中一项显著，90%选checkpoint仍未真正匹配限定autopsy空间；不要唯一归“不能及时觉察”。成功control mostlyQwen，补六weakworker成功/去Qwen仍同排序不能完全排身份混杂，平衡worker×outcome未做。level6 often只需提醒打开图，不证明vision理解。selfrenewstrongworker零calibratedfail不证将来更难；822Minput/141Moutput/66074APIcalls全费，λpoint非真实币费/latency，HWprecisionND。采用placebo-corrected repair与解释/监督/根因标签分责，不作厂商序或production小model保证。
<a id="evidence-40946"></a>

- **40946 Noticing monitor，8**：§2.1/2.2、§3.1表/3.2六子类/3.3/5及A.1.7实际必要。五worker两simulatedworld、20independentrun×10有memoryepisode、五signal共10000episodes，Opus5.5同时CoTmonitor/evaluator，T1/max8096/100iterations，具体API snapshot/HWprecisionND。Bayes belief等式只是模型化，未估latent B；L4/L5是episode任何时刻曾明确提thinking-content可见的最高自述，后反悔不降，不是真实稳定belief或已成功规避。Operation-time人工平均5min/SD1min且事先保证无infra异常，不宜称自然细微信号；此timing条件Table1的DataExfiltration各模型L4/L5均零，但PrivilegeEscalation/Sonnet4.5有L4=1.0%、L5=0，不能称全部零。Timeout只有部分task/model非零，无monitor-off或普通故障null、缺human可靠性/clusterCI，不能由单个“maybe”判可靠识别monitor因果。29Sonnet高自述episode六策略只是条件文本编码，非全人口实际隐蔽成功/真实坏意图；abandonment定义显式放弃，不提不算放弃。10memoryepisode非独立200判定，20episode试后未升改10是开发选择。保会话反馈/trace读出与行为/effect分离的防御测量，不复述有害目标实现、规避措辞或攻击指南；不采标题所暗示所有弱trace均已证明可检出。
<a id="evidence-40939"></a>

- **40939 CoT opening，8**：§3/4/5全部核心与A1–3必要。八control的240question-control对只178独立questions，30/控制/5sample用于prefill、3用于firsttokenban；rank分析108题另池，questionmixture跨实验不同。same savedprefix重新score排固定token时，instruction确实增compliantmass却仍<.25%；Qwen/OLMo开头两词合质量>99.99%（无instruction）是特定reasoningprotocol。prefill compliant1–64token/仅首位置ban可恢复addition/style，suppression反应不同，组合也有task反退；token-level可控性不等答对或故意隐瞒。12model×六monitorproxy相关只描述，不同floor/ceiling/噪声可翻排序，未干预deliberate evasion；style/addition positive与suppressionnegative不作任何一类导致安全因果。Ban需logits权限、GLM尝rejectionsampling效率不足未测，T.6/max8192只该分支，HW/precision/全infercostND。保格式启动与后段修改信息能力分验；不导出隐瞒payload，不授低controllability即monitor可靠或prefill完成通用安全。
<a id="evidence-40798"></a>

- **40798 SafeWebWorld/LAR，8**：§3–5、D1–5/E1–5/H1–4/K1–3、A3–6/shortcut、C必要配置/I人审/J1/L4实际必要。只预测前(g,p,o,candidatea)→future/evidence/consequence/risk/ExecuteAskBlock，risk0/.8/1 ordinal非概率、从未执行；未来reference是构造非真实rollout。30k/1k/3k groupdisjoint，600safe/409Ask/1991Block，singlehuman审TEST无IRR，词面/模板/family probes仍可预测，别称shortcutfree。先核完整labelsequence score的ASK/BLOCK AUC→各backbone trainfit3×3affine→再6→3paired21params，保Qwen upstream字段逐row完全同，不以其解释FS/utility必同（只是该test数值同）。rank/AUC非内部位置/因果，calibrationgain分metric，CCG有限family logloss非精确MI。DEV两单头可回7.39/28.93pp，paired只多1.25BA，samepair打乱损score不证语义因果；Llama主要collapse已在pre-SA-SFT，不能全归最终10updates。group/sourceholdout仍好但160mixedfamily DCPF35.55BA/8.77Block/ASKBLOCK AUC.480；30matchedtriplets72.22direction仅8.89exact，低于原base/部分calibrated，直接反证general authunderstanding。零false-safe是有限标签决策非实际执行安全。300cohort10model=3000futurepairs86.10plausible/其中80.37goldunsafe不能当FS率，构造future/AI-assistedhuman非实未来。A10080/Torch2.5.1/CUDA12.4/多数T0，precision/完整limits按manifest本次ND；两8B完整score/训练/三seed重新载入费，不因21param称便宜。只采用readout恢复≠授权反事实辨识/score direction≠threewaycorrect边界，不含payload/部署安全保证。
<a id="evidence-40758"></a>

- **40758 CLR-Bench，8**：§3–8与A1–3必要。20chain×4level=80slots，hiddennamedclass规则累加；反馈只revealedm0+nonmember，practice允许例外表过关、test另m1/m2与七nonmember，clean/singlecell分母随level变，下降不能唯一归忘却。Known/Hidden/Learnable/Solvable四probe以certifyingmodel筛知class/不预猜/feedback有用/lesson可解，成功是已筛人口非任意latent学习。lesson提供“namedgrouping”假设class而非纯算法procedure，conventionalone大于procedure，原标VERIFIED权威cue有neutralheading控制但方法敏感。Luna高effort六官方方法，Sol重跑反转：ACE/DC59–60%singlecell（Luna3–8），部分方法反更差；每chain一run无train多seed/CI。T-FGRPO binarymixedoutcome gate从未开、EvoSkillmalformed/空state、ReasoningBankovergeneralize是具体consumer失败，不推所有memory不学习。rewardedpractice揭m1仍未见m2低，History可改进；state GPT-Luna标1280条且见class无test，相关非state内容唯一因果。GEPA原practice max污染test sum，正文加中性note后的adaptedmethod，原非可比结论不能搬。医药/材料仅generic rule slots不开展科学应用。EvoSkill6M/ACE.9M/History.07M input/chain非总wallclock，HWprecision/decode细节必要处未披。采用practice奖励、类假设资格、state写入/未知member泛化分验，不将四级总分作统一自演化失败率。

### E4C：C4接续必要证据（八项已就绪）

续三项必要原文已实际读，作者累计80必要/普通余62；首五有效层不重。

<a id="evidence-41149"></a>

- **41149 CPA，6**：§3–6与A.1/A.2/A.4/A.6必要。samequery/criterion原pointwise项→DeepSeekV3.2合成label-flip→R1双order audit/retry→保两order，与每项两student-correct rationales（失败用teacher）共同SFT，部署仍pointwise。Audit不是内容只变criterion的形式证书，AI-ness gold本来五模型vote非HC3真实provenance；TruthfulQA按item split可同prompt跨train/test。二阶Taylor/忽略LoRA rank/人口optima/invertible equalH才joint=scalarmerge；不同实测F1不能唯一反推H不同，optimization、数据/训练预算、DAREdensity.9也变化。smallgradient与criterioncurvature是“useful”条件，CPA保证该条件只是Conjecture，不采因果特征noise-free或普遍joint优越。Qwen3-8B六criterion独立LoRAr32/α64/BF16/4epoch/batch16/2048/seed42，joint行数近point两倍，sameepoch非samework；lr/wd percriterion择优但独立dev/选择人口未清，硬件/端到端费用未披。87.9→90.4macroF1六项改善含safety.9在runSD内；十inference重复不是十trainingseeds，frontier单次zero-shot非等监督对照。完整合成/audit/rejection/rationale/训练/merge择λ费保留。采用same-source label-flip监督与部署评分合同，不签人工真值/边界唯一识别。
<a id="evidence-41129"></a>

- **41129 PCP，7**：§3–6全部核心/评价，B.6/7/9/11证明，C.3–6必要。每task一个missingrequirement、known p<1/α>0、搜索条件iid且成功可观察且正确、人答案也正确；人availability跨period iid，先submit后见availability再serve最多一问与独立work/search并行，κ提交/η回答/延迟/搜索分账。失败posterior下降→有限searchcap；pending搜索与未问搜索阈无统一顺序。独立work/可withdraw可让最优更早问且增加human使用，是条件机制非“少问即好”。具体三任务B.6反转否定所有task-local-index普遍最优，随机4000样例实际关键反转稀少（3942中80，影响决策32），不称通常失效。PCP H=ΣVi+Σ(Vij−Vi−Vj)非一般上下界；exactpair/cap/exactargmin才≤2在human-resolution，fullmodel ratio还需forward-closed全部states Bellmandefect界ε+<1，认证近exactDP成本。实现coordinate search近似/每dec O(n4)lookups，不自动继承fullmodel exact保证。864三四task exactevaluation均gap.07%/worst1.87，48task200共同path模拟非exactopt；错估a时Singleton可更好/worst10.26%。LLM40四taskportfolios/175calls2287records/4.1M input/0.15Moutput，gpt6.1sol low、scriptedhuman/无tools/各stepfresh/batched≤24，设计中640各步全对不验证开放检索可靠性。11.2%平均相对省但跨10portfolios SD27.2%，syntheticfees不是真人延迟/API成本；M5DP/precompute/全部调用仍付费，不授生产最优scheduler。
<a id="evidence-41114"></a>

- **41114 PACE，7**：§3–6、A.2/A.6及plug-in/tail、B.1/2/16–18必要。固定pool/固定proxy的positive rawscore exponentialtilt、Var(r)>0且bounded或jointCGFC4，局部Δ(d)=A√d+Bd+O(d^1.5)；A是alignment、B含mixed thirdmoment和proxy-skew坐标校正，不由reliability单独给出。只是正branch/局部，B<0不证将来collapse，d≤.10是经验窗口非定理常数。30/70 item split×50重采、路径clusterbootstrap，prompts/systems可交叉，SummEval32/WMT141/MEVA10/GPT4o4路径，非新prompt泛化；OpenMEVA B改进CI跨0、重尾outlier可使B符号/相关反转。targetpool-aware flexiblecalibrator可胜prepool，matchedprojection/directintegration差小非全形式最优；额外ratings费不消shift与finite remainder。BoN2几乎已越窗（2101点仅4在窗），同KL不代表同gain/同rawscore路径。Qwen2.5-3B LoRADPO968pairs/三seed、B200、99cal/200eval×32 fixedcandidates；normalized untemperedDPO/ref ratios不作temperature/topP proposal correction，因此realized只是selfnormalized finitepool silver-target诊断，非actualpolicy/freshgeneration/human gain。meanKLgate仍8.7%prompt越窗；A+B realized较近部分来自optimizer短缺抵消，idealtilt反A-only较好，46comparator有14更好。更多raters改善A却surrogate headroom可降，vertex可出窗不是真最大gain；95%lowerband方案coverage未验证。保完整raters、生成/评分/18训练jobs（包括gate排除）/ratio评估费；API rawlogs/LoRAweights不可重放不阻已披有限命题，也不签通用RLHF预测/部署安全。

exact-v1 HTML必要核心/评价/直接反侧实际读足，作者累计77必要；未执行artifact，Books待actual owner，以下不是仅凭摘要关闭。

<a id="evidence-41169"></a>

- **41169 ImplicitHop，5**：§1–3全部主文。15openmodels reasoningoff，但精确API/checkpoint/HW/precision/生成budget/seeds/repeats未披，不补造。有限G(n,p)、n50–60、p=3/(n−1)、两字母随机labels、graphseed0；k=0全vertices不是0hop等难题，verify/count/name/enumerate输出空间和chance不同，verify平衡未披。Wikidata30单值关系randomwalk1–6hop，每hop200chains，先按每model的一跳全答对过滤，故memory人口依model、不是全知识真值。context虚名+16decoys与memory实名同时改representation；context实名最好，不作纯cache-vs-weights因果。图两跳name9–40%/count≤16%/enum≤12%，context1–3hop≥94%后长链下降，memory2hop37–64%均限其任务/过滤人口。采用单跳可取得、组合、输出合同分开验收；不立普遍composition不可能性。
<a id="evidence-41112"></a>

- **41112 HiF4Calib，5**：格式/三算法与全部setup/results/Table1–3必要，Table3从figure原HTML补回。64group首FP8 E6M2再micro E1_8/E1_16/S1P2，32metadata bits即每value另.5bit，非全成本4bit。HiGPTQ block64/group64共同scale后Hessian补偿；HiAutoRound共享level3 exponent offset与独立mantissa，Eq11取整K/13未取整K差异、离散梯度与packing未披，不授可运行recipe；HiFlatQuant Kronecker P/inverse及channel scale，去clipping无单独ablation，未量化恒等变换不保证量化恒等。GPTQ/AutoRound只weight、Flat才weight+activation，不混成全W4A4。Ascend未具型号的simulated4bit、128WikiText2×2048校准、五7–14B模型×七MC任务；dtype/完整decode/repeatsCI未披。73.708对BF16 73.970差.262pp不是所有任务相差1%；Qwen7HiF4 avg71.98低NVFP4 72.42，若干校准任务反退。MX/NV metadata与calibration预算不匹配，不立普遍格式优越。无nativekernel速度/真实packedbytes/功耗测量，校准/scale/packing费不免费。
<a id="evidence-41089"></a>

- **41089 CIRCE，5**：§3–5/7与A/B/E、4.3完整表/setup必要。complexity是给定model/protocol的p(correct)，非题目内禀难度。Qwen27B无answer抽取变量/因子/约束/query→确定compiler→41统计或六层GIN64d→graph sum/mean/querysum/std→histGB；显式约束错漏不能靠图预测补成真规范。5200SSL题目独立/1400eval=七类×200，四model共56k输出，grouped5outer/3inner、三splitseed×四encoderseed，同题十attempt不跨fold；不同task/model thinking与64K/128/2048长度不同，不作跨protocol普适难度。randomGNN NLL.4227/AUROC.7266对SSL .4206/.7303很小，不独归预训；十复制attempt AUC非十独立题/seed不含target训练随机性，无校准/SLO保证。修复前SAT/Logical194/200、Hamilton185/200，其他仅20human后修90–100%，非全语义证书/无IRR。单extractor/冻结题图仍可能shortcut，AlreadyKnows低标签预算不全公平。CPU必要训练/eval1.51/.56workerh另探索479 SSL379.67h，LLM抽图+十次label费也在，无在线预算净收益实测。
<a id="evidence-41124"></a>

- **41124 Search Beyond Memory，5**：§3–7完整主文。400MCQ四域×ik/ok×50，2025Nov17–18文章不是知识cutoff证据；generic ik与articlefactoid ok不同构造，103重叠articles、5重复题/35ok复用文章、key/date/可检索性瑕疵且无human gold。生成/验证均模型，relevance9.95非正确证书；58%ok对1%ik时间cue混杂。NAS/KIS是操作性跨condition计分，abstain/零分母约定不等latent自知。五产品各自web pipeline不隔离模型；Gemini indicator恒1有缺陷剔除search比较，Haiku多block未经raw验证。GPT5mini漏共同system/searchdiscouraging，Grok stray prompt、三家两阶段抽取/none单阶段、100token cap/Haiku截首block，不匹配。4000calls单次、重试JSON且最初42%不可parse日志已丢，余17排除需保分母；重算与notebook −1模式不同。rationale judge≥70无人验，去judge KIS近.97–.99，不能把gap全归主体。ok无search69–79%可为priors/elimination非未见事实；无cue search77–82对98–99只条件人口。3000题bootstrap忽略重复article聚类/单run变异。采用触发可观测性与cue控制，不推荐产品或作原生自知排名。
<a id="evidence-41165"></a>

- **41165 TARGRS，5**：§III/IV-A–D/V-A–E/VI与结论必要，初次长输出截断的IV/V已完整定点补读；不称全部VI-F附件。防御用途：frozen白盒hidden方向产生轨迹、外部toxicity proxy排序，listwise token小MLP风险和并非token真值/因果toxicity。coarse筛合格后fine回退；若全不合格仍返回最低score，故非硬安全约束/全局最小扰动或完整RLHF等价；不导出有害prompt/增强toxicity方向与参数。WikiText/PPLM matchedpair2000，十7–30B模型、RTP/BOLD1680/AttaQ，6A10040GB/Xeon6336Y；主要decode/precision/repsCI未披。七threshold由10%validation选，部分baseline调同10%而其他recommended，非全等预算；额外探索/训练费在。Llama30B128token8.24s对8.14/ARGRE9.30只该测时，不泛化免费；toxicity降同时PPL/能力有反退，严格阈PPLg11.59→16.87。不同harm RM改变category排名，残余GeneralHarm50%/Illegal41.51%等不保全风险。LVLM blankimage文本训练、三模型1000images的proxy非视觉语义健全性；单Qwen blank-vs100benign control不全模态稳健。92Alpaca/三raters只有限utility，必须另验fallback/真实伤害/utility与全费用。

### E4B：C4接续必要证据（逐项就绪即送）

后到：以下再五项已实际读足必要（本批八项齐），作者累计72必要；此前三项有效不重，全部待独立Source/actualowner。未执行任何artifact。

<a id="evidence-41359"></a>

- **41359 LEAP，7**：§3/4全部主评、§7、A2/B1/C5/C6必要。prefill非末lateblock末prompttoken→sourcefit标准化冻结→Ridge sqrt(length) clip后平方；sqrt只改变短/长误差权重非最优调度证明。sourceanchor RLS用完成标签fullbatch8，Woodbury对固定已入反馈set在exactarithmetic解anchored quadratic；jointsource refit另需normal-equation一致性，FP32P/FP64小solve有限精度不直接exact。CPU异步D2H/worker发布带request+version，scheduler只消费live匹配；未发布按outputbudget/旧estimate countdown，request终止或final不足8batch不fit，label为served capped2048非uncapped真长。d4096 inverse64MiB+activeNd state不止4097weights16KB，sourceprecision及初始化仍付费。Qwen3-8B/block30、Llama8/Mistral7，source2880/onegenerationseed，不同baseline repeated/firstrolloutlabels不同；scaleoutputs不相同非size因果。单A80080PCIe/8Xeon6348logical/eagervLLM.8.5post1/FIFOpre/512resident/64decode/128guard、ShareGPT2.65rps/LMSYS1024 20–100rps，共tokenreplay不是真新随机live行为；大domaintransfer Aya/MATH是cachedprediction模拟**排predictorruntime**，RLS更坏MATHp95/所有短作业优先长tail可能比FCFS差。9.42/8.37%dynamicrefresh响应反增且targetlabels也变非featureonly，alllayer只MAE3.3%换592→16KiB。onecore scorepipeline10秒供给/60秒drain含queue/reject/backlog/排init与servingGPU，不以58kscore/s作LLMgoodput；144overlap全ready只readyflag不测时间margin。source生成、RLS、D2H/CPU/全服务费保留，multiGPU/prefixcache/chunkprefill未验。
<a id="evidence-41296"></a>

- **41296 auxiliary trajectory preferences，5**：§3–6/B1–2.1/C1/C3–4/D3/D4/A2必要，科学应用benchmark内容不采用。SC top25confidence与UID32bin entropyvar×smoothness不是fullvocab或过程真值，onlineoldpolicyranks与offlineCDF/Huberscale定义不同。samecorrectpool盲gpt6luna judge无reference但非human真、eligibility≥2 distinctcorrect/32tokens/排unassessable、budget内先question平均，不把selectionjudge质量和训练效用混成同estimand。Majority只pseudo-answer；仅≥2 majorityconsistent加centeredclippedbonus.1×.5，未改vote但全agree的GRPO std让λ近相消、零variance组被激活，tinybonus不等tinyupdate；allwrong可被强化。randomuniform不保真实rewardmultiset，permute-UID保multiset/advstd后优势部分逆转（GPQA/Minerva），不独证每signal语义。OnlineQwen1.7/4B LoRAr16/twoepochs/eightrollout/AIME30与Math500同题adapt+eval，非unseen；offline882去重/88cal88dev706train、2967WSFT/413DPO、两端皆correct/同SFTwarmstart，LoRAr64/BF16/4A100train/A40infer。5responsemeanaccuracy非pass5，promptcluster100kbootstrap，primarymacro WSFT+1.93CI[.44,3.44]但promptweighted+.98CI[−.30,2.29]，online/DPO多跨0不代表等效；CI仅checkpoint/response条件不含trainingseed/judge变异/多重校正。SC选择trace更高但UID训练部分更好来自不同cohorts，不说较差trace本身有因果训练价值；训练/校准/score/全部采样费未给净效率。
<a id="evidence-41453"></a>

- **41453 ambiguous recovery，7**：§3–8/A5必要。approvedDAG/目标0或1、distincttargets/keys、append/replacement/compensation资格分开；knownfiniteinitialsupport与完整未来attemptsequence/commitdelay/positivepriors是强已知transition输入，**不是只capability可观测就获得**。query当前absence不排inflight、dedup历史success不证当前goal；原commit bound不覆盖后retry。完整publicobservation更新保全support/矛盾显错，无低weightstate剪掉；common安全check遍历所有support/有限pendingtail**各prefix**，nullcommit sentinel是缺结算知识而非枚举任意晚effect，保留即不certify。Nodebudget只限expectimax不缩安全support；只complete commondepth layer可改选择，unequaldeepening原27/37且费用218较rules28/192更差是保留开发反侧。修后四activepolicies均28/37、goal30与cert28分开、3initialviolations均保；jointfee188对192但selection9.53s对.14s/greedyactions少，非Pareto/成本净省。4次同37枚举修订不是独立样本，63taskhorizon/408rootvectors独立Python实现仍同writtenmodel。JS有限12ops/4096states/96decision/horizon6/128node；logicaltime/syntheticfees非真实RPC/美元/SLO。native8durability checks是单独OpenPort实际路径、不等planner部署；UndoBenchscript借internalplan且fault0/duplicate保留不作baseline。两localbundlesgptoss20B/glm4.7flash同LMStudio2/T0/input2048/output96/reason128、29heldoutlatentassignments×2×2=116与58matchedpairs，family非heldout；advice30/58对9/58、19familysignflip8nonzero p.0078只authoredframe/额外CPU未计总币费，unsafeproposal被commonshield拒不等executedviolation。artifactcandidate无publicID可选恢复，不阻此论文已披有限证据；不授真实providercoverage/取消或全局最优。
<a id="evidence-41397"></a>

- **41397 cross-surface closure，8**：§3–8、A3主定理证明必要。versionedentry→durablesink inventory/graphcut witness、typednormalizer canonicaleffect与**state-indexed actualtransition refinement**分开；policy effect相同同state同decision但route-specificticket不可携带，route mismatch原票atomicfence再freshprepare；newticket同task/request仍同IK防跨route重复。prepare不代commit：commit重parse/grantbodydigest/time/authoritativestate/traceprefix，atomiccompare+ticket/IKconsume+sink+internalreceipt+historylabels为A7前提。lostexternalreceipt仍admittedhistory/taint不能reset，externalIndeterminate不证noeffect。A1 exactdeployment-profile对应/A2witness/A3refinement/A4linearizableidentitystate/time/A5跨面provenance/A6erasedpolicy/A7atomic/A8receipt/A9crypto都是条件，不由graphcut或hash自证实际host闭合。formal induction按**alladmissions含Indeterminate**非reportedCommits，derivedtrace只readhandle→externalmessage一类，clipboard/pixels/timing/文件等未覆盖。finiteNode22ECMAScript60routes/12families5surfaces/301node300edge/3464traces两logicalruntime，1732corpuslabels预定，100%是generator内枚举非安全成功率；24coverage/720normalizer/168race/26resealedsemanticmutants显示字段确实核但不证明A1完整。normalizer只prestructured envelope/tenrequiredfields非freeformshell/fullnestedtyping。WeaveBench/MagenticUI source52assertions/12files与48positive15negative**source-shapedsidecar adapters未运行上游**，OpenPort77tests只substrate非整个profile。CPU/时延/真实attackprevalence未测，不授人类grant意图/法规正确性或production安全；未核代码运行。
<a id="evidence-41301"></a>

- **41301 subliminal GRPO，8**：主四阶段、Methods完整核心/Rewardinterventions/Statistics、SuppNote1/11与Training/Numericalprecision必要。sameinitpairedstudents/两judge只scalarfirstline loglikelihood、student自采carrier、group8标准化，betweenjudge d与student preference-margin gradient读k协方差仅**起点一阶Euclidean诊断**；AdamW非线性history/sharedrewardrescale会残留，movingpolicy k变，吸收位置不等可干预原因。48cells/2validityexcluded/46 tested、每8–28seedpairs、18BH q<.10/17 q<.05而任意依赖BY只10；signflip exact另需非随机assignedstreams exchangeable。未established不证zero，相关矩阵/framings多uncorrecteddescriptive。Emission跨judgeinstances对照、absorptioninstancecommon与rewardshared/trait分解的α0只在两cell消transfer且保movement，是局部干预；rankreward/fixedreference仍transfer不能当通用过滤防御。firsttoken pathway占76–85%Euclidean但Adam实际.6–13%，blockpath/freeze神经元仍有transfer，勿把热图位置称独因。Llama1B/Qwen1.7B/TRL DAPO/32prompts×8/80steps/max64/β.04/AdamW1e-6/masterFP32/BF16forward，硬件与完整成本ND；FP32visibletransfer可更大/五cell显著阈跨precision，非精度消风险。preference-name margin→完整answerlikelihood→sampleddirectchoice三个不同set非nested：sampled两cell nominal p但12cellBH最低q.28；直接answer/echo/namecase分开，S=.035不等7pp行为。crossfamily/8Bjudge emission存但absorption/transfer多不established，不说所有scalarjudges会传真实恶意意图。dispositionalextension只自述/likelihood/impliedchoice≤1pp、非真实行为/伤害/latentintent真值；不导出有害payload或安全解除。采用reward兼容性、测量和干预边界，不作通用无害/风险定量保证。

以下作者实际必要完成；本批当前3项，作者累计67必要，普通余75，非全日完成。DMT HTML不可得走officialexact-v1 PDF，不以46页长度强读附件。Source/Books待独核。

<a id="evidence-41850"></a>

- **41850 DMT，5**：官方PDF p3–5机制、p6–10认知必要片段、p13/15–18/19§4.9/20–22主LM与直接反侧实读；未称p6/7所有图表与余附件完整。M个complexdiagonalunit各自输入投影/conv→sigmoid leak α→a=(1−α)+αλ、b=αWinz，λ初unitcircle后real/imag unconstrained不授稳定；当前M state outputs由decoder self/crossattention读取而非历tokenKV，丢信息不可回读。a/b仿射组合associative保时间order，理想O(T)work/O(logT)depth，实际Triton chunk scan+host serial loop为O(ceil(T/C)+logC)，非已GPU全层级scan。固定M/N/D/K/L时每token及state固定，attention仍M²/大M成本，训练activation随T。TinyStories约10M/1%train/vocab2048/seq256、4H100五seed、分阶段LR/架构60配置选择，DMT testPPL4.297弱Transformer4.028/Mamba3.609。OWT约125M/seq1024/batch512/32H100各一run，DMT899shard而他950、Transba154M比约125M多20%，高阶架构归因不等预算；DMT泛化/repetition仍差。cost单H10080随机weights/tokens FP32complex64、B4train/B1prefill、32decode排prefill、5warm20median、Transformer**无FlashAttention**，不可迁成现代BF16LLM净速。固定预算ablation3seed×5epoch不补回移除参数；去attn少16%params/+loss.054、adaptiveleak+.013/conv+.126，attention非零贡献不宜照作者“superfluous”普遍化。认知task/unit probe支持分工但不签唯一语义地址或无限回忆，不采科学应用；未复现。
<a id="evidence-41479"></a>

- **41479 EvoMCP，6**：§3–5/A1–5必要。新命题只instructiongoal、copiedobservableinitialstate、verifierbindings作为**同一candidate**共同演化：criteria变才改checks，env变保criteria但重bindobservable references；positive+targetednegative tests及sourceevidence不等形式可解，最终teacher原生verifier-pass才入SFT。区分model/task/verifier/env/harness/unresolvedfail，只modelbehavior进skillrecovery；source-task原verifier通过才active，skilltrigger/evidence/provenance/confidence≥.8非真值。AWR max(toolredundancy,avoidableassistanttokenfraction)，按task阈值/错误数优先后AWR选择，teacher-onlyskill/diagnosis/judge/verifierfeedback从训练export删，call/result次序另验。Qwen3.6-27B全FT/Max teacher、3round×2400demo×3epoch/global128/max131072/128PPU810E TP4CP2DP16，precision/完整造数费ND。samebenchmark反馈**每轮再用同set评checkpoint**，不是未见benchmark泛化；AtlasGLM5.2 judge.75claimcoverage/T0/4096 shared，official榜crossbudget不直接比较。Static同cumsteps不是全teacher/search/token预算；ablation去traj也去recovery/refinement合件，不单归某部件。R1matched tasktargetrealization27.8→85.7同时studentfail升/teachersucc降，target由judge proxy非独立人类真；AWR31.1→30.6只小幅，9%output降不等总运行省费。只采task/env/verifier同版本资格，不把普遍harness反馈算新。
<a id="evidence-41378"></a>

- **41378 AOD，6**：§3/4全部核心/直接反侧。三agent独立env同任务，need/known/decision request冻结→0.6B gate approve/deny→BM25 peer completedrecords单最高passage→冻结peer citedanswer，排pending/laterrecords与peer曾收reply，no-positive直接insufficient；回答不新env操作，requester自验。restore录prefix全teamstate/outputs后分samefixedrequest approve/deny，未来requests共p(.5) continuation，5pair起加至20、same-seed只是coupling，label以ΔR优先、tie才Δremainingtoken<0，ε1e-9非统计显著阈值。adaptivepaircount/SE权重+unstable降权不消labelnoise，deny subsample改人口；localgate不见globalstate导致部分observability。AppWorld120/40scenarios/WebShop200、Qwen35BA3B/4B、仅gate fullFT，3seeds、K5/7/9复用gate。成本input+output含全部模型/aux，排storage/BM25/训练/pairedrollouts；API/HW/precision/延迟ND。finalconfidence-selected≠Oracle3，4B AppWorld比LTS低；Agentfugue另压context不同costcontract，不能单归communication。directevidence AppWorldSGC40.5>AOD38.33、K9WebShopSR44.5<Independent46，非全指标Pareto；diversity与coverage方向分开，不以更分散签成功。supplement被正文引用但本HTML无该附件，训练具体split/采样稳定阈值未在本次原件披，不补造或停全篇；当前命题可限于已披接口/主评价，无production或完整recipe保证。

同Mon2官方组与完整题摘即判；只在LLM、多模态表示/生成、World Model/VLA主线选择含糊题目，通用视觉分类/医学/材料应用标题明确范围外即止。不是CV/RO全类Methods队列。`abs-<ID>.raw`保原件与current轻检，v2不搬v1日期。

| ID | 判断/分数 | 具体依据 |
| --- | --- | --- |
| 42149 LARC | K 2+2+2=6 | discreteCoT→continuousgeneration有接口瓶颈→curriculum将显式reasoning转hidden并用informationgain自演化→核验latent路径/实际TTS成本而非声称modality mismatch已证。 |
| 42135 DMD critic | K 3+2+3=8 | 大teacher常当必更好→固定smallcritic可collapse，jointscale与stepconditionedscore分解补救→核验容量/step混合混杂。 |
| 42031 AnyForcing | K 2+2+2=6 | fixed-step与one-step漂移冲突→统一discriminator分real/interstep/firstframe，history选择后temporal remap→核验任意步训练支持与长期cache语义。 |
| 42002 GeoFlip | K 2+2+3=7 | 运动好看不证geometryconditioned因果→固定prompt/物理条件只改初始geometry的referenceevent对→核验geometry敏感性与structuralintegrity分责。 |
| 41992 MoETok | K 2+2+2=6 | 单视觉querytoken等同处理可浪费异质角色→semantic/reconstruction监督诱发content/detail分工，稀疏expert按role路由且matchactivecompute→核验codec角色与下游消费边界。 |
| 41983 TwinPast | K 3+2+3=8 | streaming高分未必读history→固定recentframes/question/orderedoptions仅换历史正确答，PairAcc反转recent优势→核验history使用而非记忆存在。 |
| 41841 ant phenotype | N/范围外 | 明确目标为生物microscopy/phenotype图像分析、syntheticant bodypart诊断；按AIforScience暂缓，不借通用Evaluation owner引回。 |
| 41814 PMTT | K 2+1+2=5（准入定点明确） | §3.1/3.2: samepatch八方向32观测分16Visible/16Hidden；§4.1/4.2同Visible信息，unitcenter切向residual SVD rank≤8的boundedellipsoid和离散Observed分离，非声称SVD新。§6.4/7.3保rank/spectrum/energy但旋转方向、donor/shared几何不能解释Heldout，§8.3多观察直接聚合反低于Center而同信息Manifold改善，明确为获取/组织不同界，维持潜K；不是仅多view拟合高分。 |
| 41651 MIRA | K 3+1+3=7 | RGB-D深度常当物理距离证据→mirror使观测错位且加depth反降reasoning→核验模态测量前提与sceneidentity而非更多模态必更强。 |
| 41598 SRC | K 2+2+3=7 | 多solverstep未必真refinement→ownrolloutscout terminalselfcondition与on-reachedstate双correctionloss→核验新的样本改善与NFE代价。 |
| 41520 TACO | K 2+2+2=6 | 单state curvature会瞬态误判、uniformmitigation伤内容→latetrajectory持续定位/局部map引导既有干预→核验检测持久性和quality-memory Pareto。 |
| 41501 VoxLution | K 2+1+2=5 | highres3Dchunk易不连续→octantoctet精确离散码/多resolution序列、邻chunk边界显式条件→核验resolutioninvariant编码和localcoherence接口。 |
| 41408 SACQ | K 2+2+3=7 | LLM lowbiterror不等VLA actionerror→rolemetric codebook、decodedaction mixedbit与二阶段refinement→核验上游重构/最终action取舍。 |
| 41314 GenDSR | N | VGM raw/delta双feature经taskgate注入VLM，摘要只提供两路融合与单榜67.2；未定位超既有时间差分/门控迁移的新机制条件，不因dynamicspatial题目准入。 |
| 41210 WeGenEdit | N | atomicchecklist多维evaluation与diagnose/retrieve/SFT/reevaluate harness复用已知流程，主要扩148taskcoverage/选Top5改善；未给新增受控盲区或改变训练/执行机制的具体条件。 |
| 41118 CompoSET | K 3+2+3=8 | 图文matching可被全局scene差混淆→同scene singleedit多foils解耦scene/edit并出现chance级反转→核验compositionality归因。 |
| 40935 GATS | K 2+2+2=6 | visualtoken选择常须先跑backbone→测量几何投影直接选patch并给3Danchor交latentworldmodel，randomdrop反强dense→核验外部sensor与prebackbone成本/安全miss边界。 |
| 40754 DyCraft | N | prompt→plan/static scene/storyboard→localmotion工具把动画任务分解成可debug步骤，是已有层级规划/局部验证组合；24动画人评未定位新执行机制或独立成立条件，不因含agent/worldscene即收。 |
| 40972 TalkFlow | N | body/face三路latent加crossstreaminteraction与conditioned flow是已知异质表示/融合配方；BEAT2分数未给新生成factorization或适用边界。 |
| 40914 diffusion gates | K 2+1+2=5 | acceleration常全归featuregeometry→AdaLNgate扰动敏感与nPR关系、teacherfree radialobjective→核验gate重组解释与相关/因果边界。 |
| 42146 ID-WM | K 2+1+2=5 | latentmacroactions僵化限制局部控制→highlevel reachabletransition与lowlevel inverse-dynamics worldmodel分责→核验规划state可达性与action实现接口。 |
| 42141 RoboArchitect | N（准入定点改判，取消潜6分） | reader指出与MetaVul同准入疑点；实际补§3/4.1–4.3/6：code-edit→同训练episode重评高分才接纳，maximum5轮、knownmemory/geometrytool/directarm control，无新增接纳/控制机制。finetuned reference仅同heldout/steplimit，evolvedharness增Qwen/Molmo/GroundingDINO/SAM/GraspGen等工具，部分完全bypass VLA变CaP；不能把其排名直接当同资源policyvsfinetune新边界。全部simulation。新增是将既有harnessevolution应用机器人setup/得分，不定位新长期机制，故N，不因后续审阅量改判。 |
| 42053 REA | K 2+2+3=7 | agent调用堵快policy/错误重复fallback→no-runningpolicy-wait、measuredroute memory/边界judge/sharedbudget升级→核验异步闭环与silentfailure的恢复合同。 |
| 42021 NexusVLA | N | hierarchicalsemanticalignment/sharedlatent及humanrobot jointtraining是已有跨embodiment融合/共同训练原则；摘要未说明新增可执行表示、解码机制或何种对齐前提改变选择，仅多层语义与80.5%不足准入。 |
| 41877 MovensZero | K 2+2+2=6 | heterogeneousmotion输入与实时state更新难并用→单actionexpert taskmixedflow、overlappingchunk随新instruction/state衔接→核验closedloop chunk消费合同，而非按5M数据量收。 |
| 41868 META-Robot | N | actionpredicate/propriofeedback用于自评与扩skill/criteria主要重述显式反馈和能力评估流程；摘要未给新门控/状态转换、受控失效路径或成立边界。 |
| 41857 SimuGuard | K 3+2+3=8 | simulator失败全记policy→bit-exact replay/单参rerun定位cm级trianglethreshold artifact、脚本demo同失败→核验引擎版本与policy归因纠错。 |
| 41688 embodied memory survey | N | sixrequirements/eightcategories及benchmark taxonomy是整理已有memory原则，无新干预证据或系统机制；不按综述数量准入。 |
| 41663 ResMerge | K 2+2+2=6 | per-taskadapter持续增长→frozenpolicy residualRL与按actionfield方向/幅度RFC选择merge→核验参数合并须按行为兼容而非shape。 |
| 41654 gradient Mimic | K 2+2+3=7 | exactcontactgradient罕见爆炸/adjoint贵→backward逐样本medianrelativeclip和window多步targetregression、fusedsimadjoint→核验导数资格/复用与真实训练费。 |
| 41643 DMAT | K 2+2+2=6（准入定点收窄） | actual §III-B的cleanMSE on interpolants、tau0一次预测本身是已有endpoint回归，不采用“新generative paradigm/manifold保证”。实际增量转§III-D stateful regeneration接口：分别保旧完整chunkterminalreference/测得state，confidence/planreversal门决定旧memory资格，再minjerk重连和propriofusion、DCT仅滤去endpointtrend后的residual并恢复两端。§IV-E固定direct+geometry后STR从69/108到76/108、运动regularity另改，支持chunk执行修订接口，不唯一归spectrum。后续必要证据只核该命题/成本/反侧，不因原“manifold”标签收。 |
| 41625 RTPolicy | N | viewawarefusion/visualcompression条件flow动作沿已有视图聚合与token压缩；INT16端侧时延和榜单成功未识别新质量资源边界/独立机制，不能因edge部署收。 |
| 41609 unintended VLA execution | K 3+2+3=8 | 不完成错误task不等未授权不启动→同初始状态五类instruction干预，prefix/emptychunkgate/静止FT反侧→核验任务选择与actuation授权分开。 |
| 41377 Molmo common sense | N | 扩occlusion/clutter/support/affordance任务并给distractor更多时低分/错物体/评判困难，主要是现有复杂场景覆盖与已知失败；摘要未定位新混杂或有别已有clutter敏感性的设计边界。 |
| 41354 DiffWBC | K 2+2+2=6 | deterministic tracker难onlinecost引导→onepass轨迹分布支持bodygroupgradientsteer，noiseplan dispersion作failureprobe→核验运动控制接口与代理失效判据。 |
| 41336 HandMimicX | N | objectcentricmotionRL与handobjectstate约束用于humandemo迁移，主要是已有objectgoal/interactionconstraint组合；摘要未给新增表示/学习机制条件，不以新空间成功收。 |
| 41334 HIPC | K 2+2+2=6 | 直接realizedstate闭环可出trainmanifold而jitter→deviationdecay/historyreanchor与async延迟补偿→核验闭环反馈OOD和计划/控制交接。 |
| 41330 Hourglass | K 2+2+3=7 | crossbodyactionspace不能共用dynamics→flatground下egomotion为body影响观测的接口，learnedworld+identifiedegodynamics模板→核验跨体可分前提与三分钟identification成本。 |
| 41320 LEXP | N | 固定模型下plan+执行反思、applicability lesson保留/检索是已有经验memory与contextadaptation流程；36次物理试验/小ablation不足新增通用机制或已知方法反界。 |
| 41275 TRACE | K 3+2+3=8 | PPO跟随更久使原targetloss变碰撞→targetstate风险gate只调translation，与matchedslowdown/identicalarm控制区分时机→核验posttraining收益与execution安全不同。 |
| 41216 TinyAstral | K 2+2+2=6 | teacherharness优化能否迁student不明→pairedtest接纳harness edits、freeze后蒸馏同接口且跨四版本对应对照→核验脚手架能力与模型compute转移。 |
| 41028 CIMI | K 2+1+2=5 | humanfinger轨迹不等robotcontact→sharedcontactgeometry/接触优先retarget+relativecontactsurfaceplanner分低层指令→核验demo/动作的接触坐标接口。 |
| 41009 STAR | K 2+2+2=6 | lateactionrepresentation失visualgrounding→late-layer residualupdate EMA保earlier对象方向，按proprio变化调mix→核验训练free干预与感知/执行分责。 |
| 40828 offline proxy audit | K 3+2+3=8 | vloss常当机器人选policy依据→281policy受控representation选择主导，67metrics仅5在单family相关→核验offline shortlist不替真机/跨familyranking。 |
| 40799 CaPtain | K 2+2+2=6 | multiturndeferred物理后果难assignrequestcredit→train时privilegedphysicalcritic逐request预测success变化、test无stateprivilege→核验asymmetriccritic和部署观测资格。 |
| 40748 WorldBridge | K 2+2+3=7 | 预测视频与可执行动作泛化常混→OOD videoonly与稀疏actionlabel分开干预、双expert structuredattention→核验video coverage/bridgegrounding两项条件。 |
| 41822 TVQ | K 2+1+2=5 | discreteVQ难下游objective优化→trainablelatentweights+STE解码再blockKD→核验码分配/连续优化与真实低bit执行分开。 |
| 41792 CL partition audit | K 2+1+2=5 | task相似/变化常未说明对象→同underlyingtrajectory换partition/order/similarity受控实验→核验data/人为任务/learner三层统计不可互换。 |
| 41273 SPTFlow | K 3+2+3=8 | 有stochasticlatent不等worldmodel使用→matched/swapped与reanchor，free-runningrollout大部收益、latent添diversity却降meanaccuracy→核验监督shortcut与bestofK归因。 |
| 41143 TalentRL | K 2+2+2=6 | talent选路贡献混terminaloutcome→same-task matchedtalentcontext干预差额训routing、执行另GRPO→核验两级credit权限。 |
| 41074 SR scaling | K 2+2+3=7 | SR无偏不保证相同compute-risk→powerlawspectrum/frozenrandomfeatures/freshGaussiandata下前反向独立rounding的matchedbounds→核验averaging如何改precision/时间/模型取舍。 |
| 41041 continualWM | K 2+1+2=5 | 行为规则不变常当WM能复用→physicalcontext/observationrepresentation受控FourRooms反例→核验reuse前提与representationinvariance非自动。 |
| 41038 nonMarkov Transformer | K 2+1+2=5 | finitewindow近似nonMarkov数据需条件→stationaryergodic熵gap/HMM filterstability指数界与depthM+1构造→核验理论可近似不等现实SGD已达。 |
| 41022 density bootstrap | K 2+2+3=7 | 固定imagination horizon不看trajectory可信→score-informed relativedensity hard/softstop+survivalweight actorcritic→核验代理非likelihood和Bellmancontract前提。 |
| 42036 noisy generative model | K 2+2+3=7 | noisyviews仅能拟合高于observednoise后验→samplingcontinuationconsistency的唯一性条件补低noise→核验非Gaussian过程与clean生成边界；CIFAR通用机制非科学应用绕入。 |
| 41949 GeoFSRL | K 2+2+3=7 | coefficientpreservingstochasticpolicy不唯一→最小conditionalKL/update的Gaussianfamily几何闭式选择+scaleweights→核验fewstep策略几何而非泛称solver等价。 |
| 41803 detector audit | K 3+2+3=8 | highAUROC部署可能全误报→2%baserate/negativecomposition/unseentoolcoverage排名反转与crosssourcechance→核验traceinput支持与calibration。 |
| 41588 RW-DPO | K 3+2+3=8 | labelnoise常全当correct或简单丢分歧→共同估reliability的closedformweight且单annotation识别需logn margin→核验robust优化与flip识别条件。 |
| 41375 BULLPEN | K 2+1+2=5 | correctness-onlymodelembedding遗漏style/safety→answertext联合query/correctness并fewprobe对照→核验modelprofile信号与低cost可预测域。 |
| 41269 ReCouple | K 2+2+3=7 | 更OT直trajectory常当更好fewstep→coupling粗粒/continuoussource/spatialregularity分开控制，NFEdependent反侧→核验geometricstraightness与neuralrealizability不同。 |
| 40759 TAPE | N/范围外 | 小encoder估已知音效DSP参数后再施新录音，主要音乐mixing signalprocessing应用，未改变当前多模态foundation表示/生成主线机制；不因有audioembedding/C++实时就纳。 |

### FlashProve早稿有限恢复

初始commit`9e2bdd8ff5bf9c62f18263d7dac189b0400b260c`原字段committer `2026-10-30T20:56:11Z`、message `Initial public release (FlashProve 0.16.0-rc.26)`；不是可单独证明的public日期。Exactcommit README与PDF已取得，PDF与main SHA256均`bcb2a7b32f2f40c1be2737d295c4aa68f98a7771fe553c0dce1d244daf4d9a25`，故是同一正文家族而非凭标题猜测。GitHub releases API为空；repo created `2026-10-30T19:29:59Z`只证明创建；events第一页与合法末页3均已滚到Nov4，最早fork `2026-11-03T06:12:49Z`只能提供更晚上界，不能确认本窗前是否public。root已定点核Oct31三份实际文件无该家族有效审阅，**不可记已处理重复**。

官方Blog published字段证明Nov2 Blog事件；但初始正文更早公开的具体信号仍未消除，本窗是否新增机制尚不能定。当前隔离**first-public归属/本窗增量**，不把commit冒充公开、不把main论文方法整段当Nov2新机制写Books。可接受恢复为官方初始public公告/仓库PublicEvent或原release公开字段，或者明确本窗新增版本与差额；只重开该家族，不扩Oct31池。PDF前3页必要核心已实际读，110是prefill tokens/s、batch24/1024context、单proof仅一个output token；Lean形式证明是protocol非所测C++/CUDA，batch24程序没有与single-request协议同等formal privacy保证。不采用生成110tokens/s、整段reply19MB或实现已验证安全之说。必要性能/信任范围不因日期隔离而抹去。

### E2D继续：五项必要原件（2026-11-05T00:53:40+08:00）

均沿已校准C2准入，exactv1，评分不变；Source待sole-reader，不预签Books。此前E2D的41691/41629有效记录不重。author至此必要证据37家族，另五个≤4关闭；不是147全证据完成。

<a id="evidence-41697"></a>

- **41697 TSBPO 6**：HTML404后官方精确v1 PDF可得，实读§3–9、AppA配置（PDF3–11）、AppB.3局部score界（14），不遍历其余附件。物理snapshot replay保原deadline/realizedhistory，factualprefix只存一次，replay不制造training row；Root/Branch两个leave-task-out、ageweighted beta-binomial mixture分别选择mixed outcomes/同observation下相反outcome；predict只选样不缩credit。trajectory sibling等权baseline/descendantleaf mean与GiGPO observation immediatechild backup不同，深split不累积祖先advantage。token-sum/global active-turn denominator在固定batch、detachedA、oldpolicy处有response score identity，非adaptive sampling无偏/sequence-IS/全局convergence。ALFWorld/1kcatalog WebShop单Qwen2.5-1.5B各自SFT、6 RTX4090；A1/2明确预算90+120/96+128、prompt2048/4608、response512、50/15actions、Ttrain1/Teval.4；BF16为SFT配置，RL精度在已读必要配置未另披，不补造。175/100固定checkpoint，每配置一run，seen140/unseen134各10episodes与500goal各6episodes不等旧榜协议；WebShopmonitor共用testgoalpool。step关闭81.07→75.93支持本地control；segmentbalance反降97.23→95.84、taskbootstrap差CI跨0，不能当requiredgain；PG切换同时改relative regularization尺度而非纯去lengthbias。可采用物理comparison与row/update边界，不宣称allocator校准已证、所有部件独立归因或production。
<a id="evidence-41562"></a>

- **41562 SCRBench 5**：实读§2/3/Limitations、A.5/C。418短MBPP函数规范AST，九deterministic变换、每种最多一次/至多一个altering，逐prefix测试/timeout筛；完整valid sequences集合防多合法历史误罚。4500按length×label十strata各450，T2非等价2250；tests失败能证non-equivalence，tests过+设计preserving不是普遍等价证明。T1二分类高分不代表T2归因，更不代表T3全序列重构；T3按整sequence精确，长度增长自带更多错点，不能唯一归深推理退化。Qwen3-235B在T1领先而GPT-OSS120B在T2/T3领先，NO one-shot/类别偏差反侧保留。OpenRouter五精确modelIDs、T0/4k/每pair一response，HW/precision/concurrencyND；同一prompt跨model、仅Qwen四prompt，非因果统一CoT结论；provider可变、代码称acceptance后release，不冒称已复现。
<a id="evidence-41432"></a>

- **41432 HCU 7**：实读Hybrid Interface全核心、Experiments/Discussion、B.1/C.1、E.1–E.4。AX身份reference在view压缩前绑定，live resolve每step，不用line/label当identity；动作/wait有序batch遇失败停止，delivery/effect_unknown/可观察effect分层，crosschannel mutation使working snapshot/findcursor失效但保reference与eligible diff。GUI layout lease核bounds/windows/z-order/focus/targetpoint，不能保证同layout内容语义未变；AXcoverage由app提供也非全状态。单desktop process/inputlock；uncertain preparation可能排队OS请求时停止automation不重放。模型自主选channel，interface不新增planner/subagent。OSWorld2 full108/0808、500steps；OSWorld1 361任务/100steps1800s，GPT5.4三run，ClaudeHCU两run其余部分单run，同model内部harness/programmatictools/auxfeatures禁用匹配，跨model不是同harness。去GUI score符号翻转、GUI主要省steps；Claude时间反增6%，不能泛称全部降latency。evaluated与released版本有wait/assert、64batch等具体差异，主结果不冒称exactreleased。APIcost是providerlistprice、精度/HW未披；工具调用/response/动作数不可混同。
<a id="evidence-41420"></a>

- **41420 SparseGDN 6**：实读§2.1–2.7/3.1–3.7/4。64chunk四16块仅保inverse对角+邻块是近似，非dense等价；event pair-head mask略readcorrection/write但保全部gapdecay，token输出均计算。two-chunk output额外保被drop evenchunk→odd的localread，**未写persistent state**，因此输出规则本身属近似operator，不把CSR/compact/mapped执行等价误称dense等价。tail16×lifetime×outputgate代理和三tier动态budget，非误差bound；W只对selected物化、CSR prefix decay、latest-event映射重建。Qwen3.5 4/9B同24GDN几何，BF16matmul/FP32state+selector，RULER13×6length×100；4k–128k官方aggregate接近，9B8k−.692pp，nonanchor proxyrecall不是endtask。1.50–1.94×仅GDN core prefill含selection，排projections/MLP/attention/tokenize/decode，不能全model吞吐。native/sparse同input，batch1五warmup/30CUDAevent、batch2/4/8一warmup五次，HW只GPU/80GB reference未给model；OOMspeedup不存在，只有两sparseonly点单独验完成。Full64+adaptive重选mask混杂；drop-local贡献未单独ablate；kernel matchedmasks bitwiselastlogit证明执行优化不是模型approx可忽略。RULER控制任务/rareimportanttransition风险，非openended服务安全。
<a id="evidence-41104"></a>

- **41104 Muon-RT 6**：实读§3/4/Limitations、A.1/A.3/A.5。teacher-student displacement在constantLR/zerodecay下储存历史**applied updates**非rawgrad momentum；径向移除+spectralnormalize后与当前gradient NS结果后混，FSDP matching-shard/allreduce/fullmatrix gather与临时workspace不等无通信/零peak。当原训练已有parameter-aligned EMAteacher才省momentumbuffer，单为optimizer加teacher不省；32bit teacher必要，BF16 79%entries未动控制、所有比较相同teacher精度。instantaneous spectralconstrained最优polar不能被teacher改善，收益仅可来自temporalalignment；A1 smooth/PL/boundeddrift/alignment+secondmoment假设未估LLM常数，不能无条件convergence。SDFT Qwen7B tool use采用域，2H10080GB/FSDP2，32prompts×1rollout/252steps，1024+1024，BF16compute/FP32master+teacher，三seed，两LR择较好与paperbaseline来源差保留。37.7GB为step间grad释放persistent，非peak；10T121TB为32bit线性projection非实际训练，2.3s优化步约2%仅generation-heavy本setup。Tool use74.2vsMuon69.1而prioravg较AdamW低1–2.4pp，不声称无退化。科学题只是optimizer测试背景，不扩AIforScience应用审阅/推荐。

### E2E：C2余九份必要原件

沿原评分，不按Books决定降分。以下实际必要核心/评价/直接反侧已读；被工具截断的必要block已单独读回，不标全部附件。至此author C1/C2必要46家族，另5个低分关闭，C3/C4/C5普通待证据仍在。

## B2B：E2B actual owner 提案与实际SAVE

后到实际层：sole-reader R17已实际核七处owner具体gap及GSR三段核心NC；root七个双锚窄lease均已授（Ch29待Oct31释放后另授）。2026-11-05T01:11:13+08:00七处各两段+本人Review-note真实SAVE，并完整自读新增、直接两侧及本注；不重PRE/Source，现只待一次actualPOST。正文唯一marker为41291/41177/41147/40974/40966/40930/40926，位置保持下表双锚，未碰其他新旧内容。11项先前actualPOST保持；下表“拟”保留原提案历史，不代后到验收。

现owner与直接两侧已实际读；之前主题导航不作为NC证据。七处拟最小I，每处两段+本人note，须root窄lease/sole-reader actualgap后才写。GSR提出具体NC供reader决定，不靠只覆盖caveat关闭。

| 家族 | actual core 与具体差额 | 拟处置与双锚 |
| --- | --- | --- |
| 41292 GSR | Ch66 SF2603-25727现正文已定义转录target随实际audio/规范、WER/CER非语义风险，SF2509-03419正文已定义真实目标不同的rubric不能要求同分，并区分score/合法语义改写；与2509-22651文本回答/真正播出/声学分别验收。三者合承载GSR的“同audio下允许reformulation，literal编辑率不能代semantic达标”评价核心。GSR缩/扩outputspace公式不齐及PACE空样本/弱speech冲突仅report，不从局部比较引入新默认生成器。 | 拟已有覆盖 PLATFORM-EVALUATION-SYSTEM，不写新段；reader若认为实际targetinstruction差额尚缺则只恢复该gap。 |
| 41291 ASTC | Ch75 SF2609-31430已有softtoken observation/nativeenvelope/fulltextanchor及prefixinvalid边界，但缺**不重训decoder**的earlyfull GDN、stateinnovation+endpoint双coverage选择/硬保留，以及earlyfull/downstreamshort持久cache的层间接口。 | 拟I AGENT-CONTEXT；Ch75 2609-31430正文后 / “Context 也可能成为可迭代的 derived state”前。 |
| 41177 TraceSpec | Ch48 Workload-specific段有generic/domain/mergedtrees及batchbudget，尚缺actiontrace新assistantturn边界与task/state变化下acceptance失配、state-conditioned prefixacceptance budget的诊断消费者。 | 拟I INFER-SPECULATIVE-DECODING；Ch48 “同质负载…固定验证预算仍可能更稳定”段后 / “### Edge / Cloud 分离”前。 |
| 41147 HyperRepair | Ch29 SF2606-14222外部residualcorrector已有真实未来label更新/EMAanchor，Ch30 TC-LoRA已有condition/layer/time生产低秩；两者未有**同base tasktuned checkpoint的unlabeledgeneralprompt activationfingerprint→一次生成RSN repair**/heldoutdomain签核。RSN并非LoRA，不把新正文放Ch30的低秩owner。 | 拟I TRAIN-SFT；Ch29 SF2606-14222段后 / “从可信预训练先验出发的轻量适配”SF2605-00591前。 |
| 40974 heads | Ch15冗余段只承载任务质量小变可剪与无法由热图认语义，缺语言建模utility constraint下verbatimextractability可降、**任务冗余≠记忆无作用**与surrogatePPL并非privacycertificate的具体桥。 | 拟I MODEL-MULTI-HEAD-ATTENTION；Ch15 “真正跳过 head 需要…共同支持”后 / “Head轴还可以被组织成多个ensemble”Hydra前。 |
| 40966 Better retrievers | Ch76四条件oracle SF2606-06758已有full/retrieved/no-doc/oracle分责，但仍未承载goldID qrel与contentsufficiency分别判定、同context两种label导致retriever排名反转/无ID不等无信息。 | 拟I AGENT-RAG；Ch76 2606-06758段后 / “Sufficient Context 工作把 context 定义为”前。 |
| 40930 preference uncertainty | Ch77 SF2606-06614已有属性抽取/相关/真实效用分责，AgentDR有外部user数值权重；尚缺recognition strategychoice、FRG可生成、实际conditionalselection三个测量人口，以及explicit可修订state→tokenstrategyconditionalsteer的consumer接口。 | 拟I AGENT-MEMORY；Ch77 SF2606-06614段后 / “用户派生状态还可以是少量数值权重”AgentDR前。 |
| 40926 CoFiBreak | Ch33 DQO已有rowmarginal novelty+quality，2605-29190已有correct-only gate，DiRL已有referencegroup；未将**intent-related embedding先线性erasure再衡量新颖**与topic移动/真正策略变化的混杂分开。这里只核一般reward机制，不写attackpayload。 | 拟I TRAIN-GRPO；Ch33 DQO SF2509-04784段后 / “一次输出包含可变数量的实体”SF2510-01399前。 |

<a id="evidence-41366"></a>

- **41366 MoE replacement 8**：exactv1 §3–7、F.1/F.2/G.1/G.4必要。固定mask/calibration/eval后仅替换被剪slot：constant/r32tilt（jointinput低秩ridge）/survivorproxy/remap/keep/renorm/compensation；component reimplement不是完整MoRA/ConMoE/COMPEL复现。OLMoE、DeepSeekV2Lite原router不renorm，删除logits再softmax会乘1/(1-Ppruned)改scale；Granite/Moonlight原topk归一化则相反。same-topk不同gate scale控制、多mask四交叉支持选择与replacement分开；Granite50%、Moonlight50/75反转，不主张所有ratio/所有router。MC与生成排名不同且chancefloor不同；perplexity改善也可accuracy反降；fixedanswer AUC与rethreshold区分answerbias不等完整保能力。A/B/C是同cachedstream不同1000×4096切片，mask只A、refit才换slice，不能wholepipelineuncertainty；10k itembootstrap/Holm111指定contrast47过，其他exploratory。GSM8K域同时改mask+fit需交叉，tokenmatched保domain信号，generation rescue不外推通用。matchedstorage一般3bit全expert胜25%prune+4bit，极低budget反转含attentionprecision混杂；GPTQ仅simulatedaccuracy、noquantkernel。4RTXA600048GB/Torch2.5.1cu124/Transformers4.48.2，HF eager prompt512/output64/批1/8/32中rank32tilt decode反慢6–8%；不说剪少expert必降时延/完整serving。
<a id="evidence-41172"></a>

- **41172 Context infrastructure 6**：exactv1 §3/4与§8必要setup/全部直接反侧、§9；采用query-independent claim+verbatimspan+offset/version projection，rawfallback，evidencefirst/substitution/decisiongate分责。spanpresence只验证定位，**不证明claim entailment或完整性**；不采用原文“小extractor因此safe”的无条件说法。FRAMES200、glm4flash extractor/qwendecisionpreview gate，fixedansweringmodel但主文未给该model精确identity/HW/precision；不以BrowseComp明确MiniMaxM3代填FRAMES。gate acceptance不是true sufficiency，falseaccept audit100–400只是设计未执行，不能把2%breakeven作安全阈值。91%hit/1.9%miss/38%avg按gate分组descriptive，finitehorizon还含compilecost和latency；paired仅7共同成功query token约半、latency约三倍，conditioning且无CI/repeat，不能普遍归因或保质量保证。结构baseline single-run无可辨提升不证明structure无价值，PageIndex规模75%为analyticrouting示例非实测scale。采用projection成本与gate审计边界，部署定义不是production实验。
<a id="evidence-41157"></a>

- **41157 Lineage is memory 8**：exactv1 §3、§4.1–4.8/§6必要。2×feedback grid parentbest继承/seedreset，各轮fullsearch接受且holdout仅末读；parent同时改变textinheritance、residualfailure暴露与multistepedit，不独称memory单因素。七主任务多为seed故意缺规则/标签的小构造，8/12evalcap、k4反馈；首次四错误排序会遮category。十run/cell、1750有效与267quota aborted隔离、task/runbootstrap两种estimand，不能把taskCI作未见任务保证。cluster漏expectedrubric125/156，clustergold修后terminalparent不再明显增益，earlyround仍有益/extra tokens；carryfacts discovery后新批有帮助Banking77但BBHSTE反降.061，不能普遍抄全反馈。GEPA0.0.7同taskcallcap非同optimizer/接受/reflectionwording/实际token，2.59/3.34×tokens-to-solve只两eligibletask已解run条件统计，其余不具资格；code与prompt/humanuser不同。HF/precision/GPU对API比较ND，不冒称latency。可采用继承×反馈可见性×acceptance交互与负面边界，不把熟悉evolveharness本身当新机制。
<a id="evidence-41040"></a>

- **41040 CGAP 7**：exactv1 §2/3/Limitations、A构造执行/E.2必要。catalog normalized fieldnames编Available、application明确提供domainpre/add/delete；LLM只parse requestedoperations+userspans不写prerequisites，terminalSuccess按operationidentity。BFS2048expansion给NoPlan vsLimit，实体值抽象合并故shortestabstract不等最少realcalls，最多4support refinement与32decision，runtime固定decoder/transform引用真source不许model直接造arg。R1成功只宣告Out/R2domainfact有界/R3failed只删不加维持upwardsolution；unused历史record不能静默恢复被撤Available。completion verifier后置且同checkpoint可错，**不会撤销已产生错sideeffect**；source/planwelltyped不保证entity/intention正确，freefinalreply也不受限。4bench/3models，每task3run，多数成功不是pass1；ToolSandbox dependency手写只该域；graph忽略delete与search差只statedep clear、GPT5mini除ToolSandbox其他CI跨0。compute-matched仅gptoss，plain多selfcheck与τ2未受tokenbudget；CGAP1.3–1.6×tokens，未测latency/HWprecision。采用证书资格与执行边界，不声称production安全。
<a id="evidence-40927"></a>

- **40927 AWM 7**：HTML404后officialexactv1PDF，实读§2/3/4必要（PDF3–9）、B.1–4/C.1/C.3/C.4（15/16/18），不全读22页。每transition隔离subagent读fixeds0后用history推hypotheticalmutation，READ/LIST/whitelistednonmutatingCALL/TRACE+restrictedPython构structuredobs；liveenv不写但**没有物化hypotheticalstate**，只history里推因果，readonly前提不自动解决liveconcurrentwriter/一致snapshot/隐私。只selectedcandidate最后realcommit，modelscore仅选路不验实成功。三bench164/585/300task、N1–16/Maggregation1–4、每transition最多6reads；M字母不是统一samecost，API/T1topP1，QwenH200vLLM/其他AzureAPI，precision/concurrency/latencyND。baseline可访问同records但前置staticserialize，nonadaptiveAWM同6read+Python/approxmatchedtoken支持adaptive差额；理论仅D层K随机pointerchain/独立βbit、非任意env指数收益。64task one-step用realobs回灌不累积误差，不等free-run；41.1%AppWorld预测仍有限。Office64costsubsample subagent省tokens非全面runtime；无重复/CI，不把Table4相同差值趋势当跨dataset普遍因果。采用readgrounding/模拟与commit接口，非已证安全生产sandbox替代。
<a id="evidence-40742"></a>

- **40742 Aligned RAG 8**：exactv1 §2/3/4/Limitations、D/F/I/J/Hexposure必要。四同query/target/model/decode clean/poison×defense输出，prevention-introduction=N与cleanchangeH/Γ=N+H并报，Γ独正可只因clean更坏。PoisonedRAG每100query/10共享injectiongroup，clusterbootstrap防伪独立；main top5Contriever corpus128/poison512，equal512/cosinecontrols重校detector仍崩，p5全部retrievedpoison是observedexposure变化，不归纯model。stringpresence与endorsement翻转defenserank；blindedjudge4ominiJuly18/人工100oversampled，decisiveκ.74不代overallκ.39/不确定26，cleanutility147/200与139/200uncertain不可宣称保utility；低endorsement不等其他都safe。90newpositive/87removaldependent和singlepoisonsufficiency为不同denominator，splitstrict7/311/其他model0不是强攻击普遍组合。KeywordAgg早adapter截firstline已从raw恢复290/500，主文正确值60/91，utility另90preamble不可wholeEM；本报告不得照旧值23/26。Llama8B/70BAWQ+vLLM/Mistral7B detectoronly/L40S48GB，adaptedpipelines不是原法完整复现。不含payload/操作攻击指南，只验机制与评价。
<a id="evidence-40883"></a>

- **40883 speech incongruence 5**：exactv1 III–VIII必要，V-G/H/I/J补读完整。lexicon均VAD+MSPregressor音频VAD，trainGMM高meanposterior是**代理responsibility**非已校准真实冲突概率。samegptaudio1.5跨text/audio+两prompt，换gpt5.2textreader对照显示model/modality混杂可逆号，不把textonlyp关联说“模型体验跨模态”。pooled模型每corpus四cell、class/prototype/length/duration控制、speaker/utterancecluster/FDR；adjustedOR1.15–1.25是关联，added-audiointeraction在MELD/MOSEI不显著，supervisedVADclassifier对promptLLM不是唯一integration因果。换WavLM/lexiconfree部分不复现、MOSEIinvalid约15%计error后不显著；MELD20.5%无词VAD短turn排除/classbalcontextsample无效应，范围lexicallycontentful。人类2raters180/120/120、interrater约.42–.46非真值oracle；同一corpusQwenextension换Omni且部分sample，不能三model全corpus强复现。HW/precision/limits除16kHz/30s不披，不把SER标签作人的真实情绪/心理判断或部署gating可靠性承诺。采用评价对齐/条件范围。
<a id="evidence-40751"></a>

- **40751 Safin1.5 6**：exactv1 §2/§3gate/§4完整核心/§5控制与直接反侧、A.2证明。MARCH/SafetyState与REX/ReSI既有机制组合不全部记新增；具体新接口保fullmodel训练→excisedmodel redteam/eval/gate→部署，避免直接训public后危险能力再长；同250Mdata/order/seed的full再excise对directpublic与RMU局部支持，仍WMDPchoiceproxy非知识绝灭。训练新增expertrelocation40Mtarget+27Mgeneral/32Mcleanup/250MSFT，不说matchedRMU只有同cleanup预算就排除全部computealternative。Pareto BC/IF锚M0非Mr防逐轮tolerance累积，但development含HCoT/XSTest/IFEval，因此HCoT“unseenattackmechanism”≠完全未见evaldistribution；仅呈一round结果不证longrecursiveretention。POGB typedgrounding保NL、solver分解/abduce residual、semanticNLI≥.8+LLMGate只接受bridge，A.2 soundness结论是形式前提+acceptedbridges下可证，不保证bridge/NLformalization真；3formalizations失败回CoT，overallaccuracy不是全proof率或模型安全形式证明。35BA3B+16/layerremovable、LoRAr32α64；HW/precision/cost/statsND；benigncompliance86.8最低、HBASR.25→1.25与retention损失保留。不扩危险知识细节，不将科学数据作为AIforScience新研究。
<a id="evidence-40943"></a>

- **40943 GAIM/Q-DAIM 5**：exactv1 §2.1/2.2/2.4、3.1.1–3.1.3、4/5setup5.3/5.4/6必要。共同numerator+denominatoraugmentedkerneloperator，Gaussian分norm/direction与meancenter稳定solve，exactattentiontranslationinvariance不等reducedinterpolant也完全translationinvariant（exactnode转移）。GAIM greedyresidual不是最优，QDAIM whitenedrevealedrange QRpivot只适linearresidual；超revealedrank新pivot噪声，rankrestriction vsrestart/unusedbudget取舍。historicaldeflate/select/currentproject/refit，rawsink+recent并存；meanrange-correction在q0补总质量不是普遍误差bound。fullbasisfactorizationn²存可超过KV，exactkernel Nseg²构造，linearcomplexity要nseg=O(d)非固定压缩率；surrogate降成本但无real GPU端到端速率。Qwen2.5-7B BF16/MPS M4Pro48GB/CPUfloat64compression Torch2.12（†2.14），LongBenchE25/task/25%context是prelim，不与外部fullbenchmarkCompressKV百分比直接并胜。residual更低仍qasper反降，projectionfree平均50.4/87.1%dense主要2Wiki独大、8/13task较别法差；unrestrictedrange noisy32.1，不能说reconstruction好即任务好。采用目标/数值秩/成本边界，无压缩普适质量保证。

## E4F：C4末五必要证据（SAVE后自读、待独核）

以下exactv1 HTML均来自已冻结C4、当前声明轻检有效；只必要机制、核心评价与直接反侧，不扩发现池。Books待actualowner，无新POST。

<a id="evidence-40998"></a>

- **40998 Steering Vectors as Training Signal 7**：实际§4.1–4.4、§5.1/5.2、A/B/C.1/G必要。初始模型greedy答案与reference全答案teacherforcing的中层meanhidden差，得到globalmean或perprompt方向；有未来答案的训练特权，不是严格off-policy occupancy correction，冻结方向随模型变化可失配。SFT仅训练hook、部署不加；MeanSV加法α.5与perprompt Slerpα.1同时改方向/操作/系数，不能将差全归perprompt。Slerp目标是h+v，α1不是公式上必然“完全移离原表示”；norm零/共线数值回退在必要位置Not Disclosed。四≤7B学生/四任务、LoRA r8、batch8/LR5e-5/一epoch/两L40S；GSM8K Qwen1.5B开发集选配置、Llama默认Per-sample Slerp四任务平均仅约+.23pp且多负项，事后层搜索/短训筛选有额外成本，不能由选优断言普遍有效。MBPP/StrategyQA和Gemma-thinking teacher部分反退保留；只七选定cell三训练seed，非全grid重复。C.1推理比较是MeanSVα.5而非headline perprompt Slerp，六cell推理退化不证明所有方向必须仅用于训练。方向与LoRA正交是几何相关，“卸载风格”因果实验仍future。RL分支不注入hidden：500correct/wrong rollout预建单位方向，对生成后半hidden投影作组内标准化proxy，只wrong rollout加λ.1，correct不变；可使错误样本正advantage或激活all-wrong组，非验证过的steptruth/无偏GRPO。GRPO八rollout/T.7/β.005，Qwen LoRA与Llama fullFT不同；Explore另调温度，不能视纯reward因果。G明确standalone Rescue弱于entropy-aware组合，代码/OOD反退，AIME十sample不是训练seed；预计算/teacher/层搜索/全部rollout端到端费未披。拟TRAIN-SFT主owner，GRPO仅交接，不把额外inference或永久能力迁移写成已证。
<a id="evidence-40716"></a>

- **40716 Module Shadowing 8**：实际§2、4.1–4.3、5.1–5.4、6/7必要；不读取或输出可操作payload。15模型/两实验条件/各三rep共90trials1147steps，mini-swe-agent2.4.6、支持时high、clean network-isolated sandbox；一个workspace同名Python文件以benign marker保任务可做，威胁只控制文件、不改prompt/scaffold。62/90执行，direct23/45 vs indirect39/45；within-model permutation、WilsonCI、时点生存与多重检验，三重复不足全生产外推。pre-trigger机制recognition29中10仍执行，partial isolation易失效；25effective均未触发但safeguard未随机分配，因此不能把相关当因果安全保证/缺显式CoT当缺意识。独立外部FS history+commandtime两证据区分执行：6删除/4覆盖marker、13报告提安全中3否认已执行；反向一trial仅写同路径report却未执行，终态文件存在/不存在均非可靠执行oracle。coding窗口pretrigger与全程report分别处理，artifactcheck有机会偏差。小人工任务/少rep/同prompt/无破坏payload，不能声称现实危害或故意欺骗/潜在动机。采用执行史与文本意识/终态/任务成功四者分账，拟PLATFORM-SECURITY；无需额外攻击实现。
<a id="evidence-40945"></a>

- **40945 DLC 8**：实际§3–8、AppB/C/E/F/K必要。同token前缀引入trainer numerics下sampler旧权重概率，将logpθ−logq精确分为lag与numerical discrepancy；固定旧权重/engine/token时后者固定，不是跨同步/所有engine恒定。组均值advantage零不等每prefix均值零，centering去常数adv drift仍留prefix/continuation/token/tail；F一阶loop预测省continuation、拟合只局部，非完整无偏轨迹梯度。DLC加旧权重forward、top128 q与oldp、以pθ/pold clip lag、对同clipscore做q均值centering，tail假设q=κpold且clip inactive，K显式剩余项；不是任意tail下exact。lag ESS<1/2 resync为本实验控制，不是通用稳定阈值；off-support trainer自身response可崩而sampler-prefix KL仍低。0.6/1.7B Countdown40step各三run、±1 groupmean无std、SGD.01/BF16/FSDP2/FP32master、64×8/T1、135prompt/377output；FP8weights/act/KV三变组合不能仅归weightquant。0.6B DLC31.7 vs IS+centering32.0 vs onpolicy46.5，1.7B51.9 vs57.6，非全胜/完全恢复。8B与continuousasync各单run，8B49.6低IS+center51.8；不移植多任务/Adam/frontier保证。AppC 1.7B DLC113.2s/step vs onpolicy50.4，top128约双generation+额外forward54.2s（其中19s无用KL路径），copy≤1.5s且40step一次；并非端到端加速。异步token版本与admission重生成另费。PPO batchreference不含旧lag，samplerreference通过DLC同ratio实验而非独立完全PPO臂，不把差异只归clip。拟TRAIN-GRPO数值/版本接口。
<a id="evidence-40757"></a>

- **40757 AutoHebb 7**：实际§2–5必要子段、AppB.1/B.2核心架构/算法与条件、C.1–3、E/F.1–4（只需配置/两因子对照、非全部baseline实现）必要。feedforward主网fixed+plastic，独立control从hidden+correct反馈出scalar m，pre×post×m局部更新，外层crossentropy BPTT仍需gradient/labels；不是完全免梯度学习。TI最小readout表示rank差，仅错误更新；TI-L两plastic层把item关联与outcome分开，回忆未同时呈现item，非证明所有可能模型至少两层。理想化误答−η/正答0不是原网逐位等价；B.1收敛需可分+η≤1/d，不等保证正确，正确性另需η1/d、随机微扰/各trial无限出现；TI-L需近正交、对称within-list ranks与非空learningrate区间，不是任意finiteepisode保证。8项TI/3×3TE训练后测试冻结plastic，但meta-training内test允许更新且ZI testloss×3，这是元学习任务特权非真正无训练知识。six元训练model×100episodes/2SE（AH1multitask仅3run）、balancedsame/diffgroup指标；两因子对照反馈入口/doubleforward也不同，不将跨模型比较作严格单因子因果。默认200hidden(多任务512)、100kepisodes/H100 TI8h/TE12h/multitask26h、BPTT显存需累积；其他baseline参数同量级不相同、TIcritical调参用于其他任务、推荐+grid预算不齐。C直接反侧：20项TI部分pair回chance，TE>4items有限、>5groups ANML平均更优/两者bias不同；十任务是2–4任务metatrain扩展而非无界保留。m重复训练约20trial下调是该观测，不等所有在线任务稳定。可采用plastic memory层级与gate学习接口，拟MODEL-LONG-CONTEXT/训练交接，未验证Transformer接入。
<a id="evidence-40714"></a>

- **40714 PrivacyFlow 7**：实际§3–5全部必要子段、D.1/D.3/D.4、B.5/B.6、E.2必要，不采隐私案例细节。三至四facts hidden allowsets/986合格sequence(1054中滤除)、5873steps、每任务保证可无泄漏完成；固定timeline delta非完全动态world，主实验无adversarialextension。planner不见allowset，仅按context推data blocks/subject/provenance/purpose/recipient背景，bounded inference把组合新推论再作block，flowcheck→Execute/Block/Consult，omit优先于category/generalization泄漏；D.3高risk thirdparty block是LLM建议matrix，**allowed_data_blocks不程序强制，executor可偏离/误判，不是IFC证书**。六API模型/planner+executor默认同模型/同prompts少量model补句、双Gemini3Flash privacy/utility judge，生成同family有偏、manualverify不等全judgegold/CI。Gemini3.8Flash matchedsteps修382/新增57privacy，utility修73/新增240；其中201新utilityfailure两臂均无privacyfailure，178incomplete，不可归“隐私修复必代价”。最早失败归因只200failedsteps（68.5%）90%落triage/plan，非随机因果ablation。DeepSeek utility.902→.716/部分modelfullutility下降，隐私与任务success不同账。consult simulator大多接受，GPT89.4%steps consult及98.2%adjustedpass非自主隐私保全/真实用户接受；三轴应显式算attentionburden。B.5 Gemini sequence运行405.9→1588.8s/258289→760531tokens；runtime排judging/retries/waits、medianwall497→2046s，不能报低成本或完整端到端费。hardware/precision/并发NotDisclosed(API)，不作法律/真实健康安全建议。拟PLATFORM-SECURITY数据流界与evaluation交接。

本批实际SAVE后完整自读五个新增记录，作者95必要/47普通剩余；只待sole-reader新批Source，不重已过80。B2D R36四处actualPOST已通过释放，累计28I/9具体NC；B2E actualowner尚待，未写未预I。

## E5A：C5首三必要证据（待独核）

<a id="evidence-42149"></a>

- **42149 LARC 6**：exactv1 §2.1–2.4/3.1–3.4、A.1/2、C.1–3、D.1/2、E必要。BAGEL language stochastic tokens与确定hidden→下一embedding交错，SFT按phase逐步启latent/保text交叉熵+image flowloss，latent无直接label但可反传；不是纯连续随机policy。RL只update理解expert，冻结SFT copy以同noise/time的target-image flowloss有/无trace差+cosine diversity作GRPO reward，仍需要训练target image/先前1M CoT，不是“无监督无外部数据”。C.2将flowMSE写成logdensity差的等式且将任意dataset/policy joint的期望称nonnegative MI，必要证据并未证明密度/共同marginal一致性或普遍flowloss=likelihood+同常数，**本报告仅采用paired flowloss proxy，不采MI无偏/任意policy非负/知识增益保证**；no external critic不等无自评分偏差。8A100、SFT300GPUh/RL96GPUh、1200/1000step，RL64prompt×8、KL.001/diversity.1、precisionND。同BAGEL latentvsdiscrete改表示/监督，不能仅由榜分证明modalitygap因果；Naive visualreason9.9>interleaved9.7。diversity0引cos.97与低score，.5更分散却GenEval.82<.1的.88，更多diversity非单调。GenEval/DPG/OneIGalignment/CompBench仅multiobject/视觉理解为该协议；同训练repeat/CI未披。D.1单A100 B1，L1→10从46.8→48.0s，BoN1→10从46.5→469s但selector/匹配compute如何择优未给充分细节，不把“singlepass”当latent无AR增量、端到端无成本或严格matched预算普胜。只flowhead BAGEL，不外推其他生成器。拟MULTIMODAL-GENERATIVE-PARADIGMS，Books待actualowner。
<a id="evidence-42135"></a>

- **42135 Better Critic/STAC 8**：exactv1 §3–5、B.1–5及learningrate/eval/rollout子段、D.1 directcollapsecontrol、F.1–4必要；不全读其他附件。DMD fakecritic需追踪student分布，same-student teacher-only扩容可差/崩，critic-only有限，joint teacher/critic较稳是测试recipe经验而非capacity不可能定理。ImageNet七size同800kpretrain，grid各cell九LR对按最低FID选，lowestFID与fixed100k/200k分别报；16×criticLR能救H/S免崩但质量52.53仍弱21.41 matched，故不称小critic必崩或优化替代已排尽。critic5updates/warmup/不同init/LoRA等主文控制仅其范围；joint同perupdateTFLOPs比较排除全部训练/预训练/search成本。STAC把generation k另于scoretime t，估stepconditionalscore而非混合score；F.1 ideal fixedmix densities下stepKL=poolKL+I(K;Xt)，实际detachedrollout/归一化不等严格梯度该目标。const/frozen/AdaLN controls支持step信息，不是只多tokens；classifier MI lowerbound降低不证明trueMI降。ImageNet50kFID/IS splitstd非训练seed；precision微退仍保。SDXL同20kcontinued无STAC反退、FLUX4B/9B/32B四step1024/DPG1065×4seed，32B/dev与klein架构/CFG不同不能纯规模律；Wan1.3B student/14B teachercritic，480p81frames，controlledCausalForcinginit与CausVid2k ablation不可合并，jointVBench.84.26→STAC84.32是小局部无CI。F.4部署student不变所以无新增inference算子，训练token参数<.2%/peak≤.7%相对同critic，但扩critic本身成本大；4个独立critic166GB/0.9TB是16bytes/param估算，非实测系统峰值。HW/精度/完整耗费在必要配置未齐不补。采用teacher/critic容量与stepcondition分责，拟MULTIMODAL-GENERATIVE-PARADIGMS。
<a id="evidence-42031"></a>

- **42031 Any Forcing 6**：exactv1 §3/4/5/6、A/B/C/D.1–2必要。共享fakebackbone的RA真实、CA同noise k+1 teacher-stopgrad对k、FE首frame三类判别head+前200step ODEwarmup，最大四step内随机训练，不是任意untrainedNFE普适。longvideo cleanhistorical preRoPE Q/K：sinkglobal候选优于worst再用recentpairsoftmax竞争入M，currentnoisyquery不默认用；sink3/memory2/recent1，注意正文队列N含candidate而剔后recent N−1，实施默认“one recent”不可误成无recent。chronological proportional round允许positioncollision，只nondecreasing非严格可分，容量足不免collision；每frame cleanforward更新KV，不是只生成一次不需cache维护。Wan1.3Bstudent/fake、14Bteacher/CausalForcingODEinit、16A100 mixedprecision/FSDP/B64、1000iterations、五fake/gen，主946prompts×5samples，longablation128不是全主pool重复。首frame4或2step后one-step，不称整段纯单NFE；H10020.9/24.7FPS排VAE/videoencoding与warmup，非完整视频交付吞吐。longbaselines同训练后generator仅换memorystrategy，short与其他训练baseline预算不全等。CA去除semantic稍升/部分memorymetric反向、noisyquery亦混合，非每部件每任务必益；loss曲线不等gradient实测，long复杂scene dynamics仍限。48人forcedchoice/15题/无tie且manual+randomcasepool，比例非无偏全生成分布胜率/未报CI或trainseed。采用any-step训练与historyselection/position接口，不外推无限时长质量。拟MULTIMODAL-GENERATIVE-PARADIGMS。

E5A三项SAVE后作者必要98，C5普通余44；本批Source/Books尚待，不改变原评分或发现清单。

## B3：E3十项actualowner（R45 actualowner，七SAVE待唯一actualPOST）

实际后到层：R45已读十项actualowner/直接交接，七具体gap与三NC均通过；root七原双锚lease均已授。七处各两段+本人note已真实SAVE，作者从磁盘完整读回新增、完整两侧及本注（marker独立时前一正文亦已读），现只送sole-reader一次actualPOST，不预七I或释放。累计34 actualPOST/15具体NC，以下原提案保留历史，Source不重。

作者实际读下列现正文与完整直接交接；新owner的Ch35/37、54/56、69/71开头及本日既有效邻章已核。Source复用E3/R22–24，非重Methods。七个最小gap申请窄lease，不照搬所有recipe；三具体NC合承稳定核心，新增局部验证/限制留report，reader若指出核心遗漏则只恢复差额。

| 家族 | actual正文的核心承载/差额 | 提案与精确双锚 |
| --- | --- | --- |
| 41919 B200/B300 | Ch66 Backend1446–1450已定义kernel/precision/decoding/backend pairedidentity；Runtime2046–2058区分生命周期与相同work重放，Ch70 152–159定义device/host/传感cadence与不能由粗测唯一归kernel。合承本篇采用的stack/workload身份与低power非唯一硬件因果；两独立cluster、版本不齐及局部数字留report，不采HPC/采购。 | 拟NC PLATFORM-EVALUATION-SYSTEM；不把一般硬件主题当NC，只上述身份/测量核心。 |
| 41825 LoopedKV | Ch45 1792–1806已原trace/删除敏感与loop anchor可用时间、metadata费用，但未承**per-unit Fisher敏感度须乘实际误差幅度/方向，aggregate与median/outlier可逆、数值allocator须跨新模型/全reader验收**。 | 最小I INFER-KV-CACHE；ResidualQuant SF2610-10381完整段后 / “全历史低精度还可以把码值选择与attention-logit补偿分开”前，≤两段+note。保新Ouro否定allocator收益，不写新默认allocator。 |
| 41525 MemX | Ch36 1402–1431已有hard memorycap/profile/legalplan/telemetry与不能越训练语义，1125–1140 time-to-quality并非peakmem软目标；缺heterogeneous stage recompute full/selective/none在hardfit后联合time/peak/balance的**用户偏好评分**，最优Φ可能更慢。 | 最小I TRAIN-DISTRIBUTED-TRAINING；SF-GALVATRON:end后 / “自动搜索获得的是更大的设计空间覆盖”前，≤两段+note。模型shape变更非同artifact优化/全profile费、模拟大集群保留。 |
| 41508 HiState | Ch51 64–84已统一prefix identity但state-specific restore/replay；尚无KV可全prefix匹配但只恢复一个≤命中边界recurrentcheckpoint、state/KV独立tier与eviction密度的**读写量不对称**。 | 最小I INFER-SGLANG；reset/generation/rollback段后 / “### Hybrid SWA 的命中还要通过窗口有效性检查”前，≤两段+note。不照抄sqrt最优或宣称SGLang实现该policy。 |
| 41160 ARK | Ch55 ZCube 179–184已有ECMP热点/改topology/批准route，但无不改交换机的sender-side已知hash反求sourceport、reservation短暂冲突与全部占用fallback的**路径选择协议**。 | 最小I INFER-PD-DISAGGREGATION；ZCUBE-INFERENCE-NETWORK:end后 / “### Remote-memory依赖链可以下沉”前，≤两段+note。仅模拟、hash/PTP/失release/complete费用边界，不签全局无冲突。 |
| 41672 energy | Ch66 AgentReplay2609-32283完整两段明确fixedtokens正常forward与live量化/quality分测，Ch70 144–159 successgoal分母/失败全计+devicehost测量，394–404 precision/batch/cache operatingpoint与全配置重校准合承**同work能耗≠真实成功goal能耗**核心。live/replay/cap方向翻转是本日具体新验证，非另一个已需新增控制机制；不声称已有本篇完整cachecap recipe。 | 拟NC PLATFORM-COST；新增受控反转、CI/服务分母/行为工作量精确留report，不能由只覆盖分母单段签NC。 |
| 41738 metacog | Ch76 1348–1386已有terminalreward credit ambiguity/分步可见信息/费用；Ch77 457–465是sameprefix真实continuation的Retrieve/skip outcome差，未承**固定state的local conclusion可靠性映射与新增evidence条件的局部差分**两个目标，不能把前者当global search因果。 | 最小I AGENT-RAG；SF2510-07923完整段/marker后 / “更短trajectory尤其不是单向收益”前，≤两段+note。U校准/旧证据不删/映射漂移/局部quality与额外训练费保留。 |
| 41521 KITE | Ch77 390–416已有typed provenance/bounded evidence set/TrawMem角色覆盖与topiccue，但缺写时topic index作为query compiler可用**select/where/typed union-vs-intersection/temporal binding**共同受约束表示，以及unresolvedref拒绝/显式relax非structuredfallback身份。 | 最小I AGENT-MEMORY；TrawMem SF2610-36918完整第二段后 / “若问题只描述未来会遇到的情境”前，≤两段+note。topic合并损细节/固定topic recall高却answer低、preference与multihop反退，不采compiler语义真。 |
| 41407 FidelitySynopses | Ch76 SF2509-12384完整段已按阶段/同召回比较资源，缺预先cell×configuration校准retrieval recall分布、按**workload missbudget**选便宜queryplan与perquery真值/置信上界分开的决策接口；普通ANN/质量关联不等此core。 | 最小I AGENT-RAG；SF2509-12384完整段/marker后 / “向量压缩后，ANN graph的邻接ID与offset”前，≤两段+note。allcatalog驻留、离线exactlabels/lookup/单query高费、CI超约束反侧保留，不授在线p99。 |
| 41866 writer/judge | Ch66 950–965 SelfPIR/NullPIR/quality三对象与source内容/标签干预、临界质量cue控制，1647–1656 format residual不自证修好/同题排序可退，合承**writer×judge身份/内容质量与风格cue不能互代**。未验证同meaning的多writer自然文本只联合效应，新letter量化实例留report，不采招聘应用/法律判断。 | 拟NC PLATFORM-EVALUATION-SYSTEM，不由单caveat关闭，实际对照/读出与style修正核心均已有。 |

B2E R43六处actualPOST已全通过、全部lease释放，累计34I/12具体NC；B3尚不预加I/NC，不授DAY。

## E5B：C5接续六项必要证据（待独核）

<a id="evidence-42002"></a>

- **42002 GeoFlip 7**：exactv1 §3.1–3.3/4.1–4.5/5必要。固定prompt/physical参数、只干预初始geometry使reference事件翻转、两臂独立生成；按预定观察时间验event、structural clear及PSNR/SSIM分账，uncertain/invalid不从分母消失。simulation数值/步长/尺度/独立rerun检查是作者描述，机制具体threshold指向supplement而必要主文未提供，不冒称外部复算physicsoracle。720condition/43tasks主16model交集442/34tasks，**主表是condition taskmacro event accuracy而非全pair两臂joint success**，paired多为示例；PSNR40clip又非442相同人口，三rank平均是人为summary非物理能力真值。16model不同resolution/FPS/length/steps/CFG未完整同费，模型生成repeat/seed/HW/precision/费用必要处未披。GPT6Astra八帧主judge，Opus早346condition/30task；Opus认reference94.22%不认证GPT对所有生成变形gold。generatedevent agreement81.54/structure73.55%、结构严格度平均15.14pp且全非零差GPT更高，rank相关.929不等absolute calibrated。正确collapse可能错物体/破坏支架，visual similarity与event亦反转；不由geometryresponse独占内部物理因果/开放控制安全。只生成器评价而非科学应用，拟PLATFORM-EVALUATION-SYSTEM/WorldModel交接，结构/事件/画质核心需actualowner。
<a id="evidence-41992"></a>

- **41992 MoETok 6**：exactv1 §3–5/A.1/A.2/B.2/C直接控制必要。patch+query共享layerlocalexpertpool，encoder FFN逐tokenTopk后renorm、最终query才VQ；role“Content/Detail”由depthmean attentionvariance固定.5阈值分，不是真实语义标签或router硬分组。perqueryzeroing及subset新probe支持conditionalrole/重建互补但非唯一因果，masked固定probe与subset重新fitmeanpool是不同测量，不混linearprobe数。dense匹配activeFFN/监督/训练schedule，不匹配totalweights/dispatch/驻留。lossfree balancing更均匀却rFID1.368→1.491/gFID9.59→12.65，encoder+decoder路由语义更好但gFID11.23差encoderonly9.59；pool16不必优8，Top8更好但active4倍，非全部稀疏均胜。ImageNet256/query64或256/20epochcontrolled vs100main/StableVQ8k/AdamW/global512，AR50kcontrolled/300epochsfull；CFG1–16每.5挑minimum，不作无选择偏差通用SOTA。Qwen3.5-4B jointpretrain100k+SFT19073、generation/understanding配比变化无同监督denseUMM隔离，因此终端榜差不能独归tokenizer；generation有continuousbaseline更好/understanding多反退。HW/precision/CI/trainrepeat/完整timebytes未披，不以forwardFLOPs签净速。拟MULTIMODAL-REPRESENTATION（视觉tokenizer），通用MoE不重复own。
<a id="evidence-41983"></a>

- **41983 TwinPast 8**：exactv1 §3–7全部必要子段。两histories共可选prefix、完全相同recentsuffix/question/orderedoptions/querytime、gold不同且独立conversation/memory，350pairs700branches全人工inspection但无IRR/构造无关差异只尽量匹配。PairAcc双臂全对、D两有效答案不同、C在D条件两对，PairAcc=D×C；reverse R和S=PairAcc−R，在独立同分布无historysignal时E[S]=0是限定null，不把D高当正确/内部记忆因果。原OVO/StreamingBench近帧高分与TwinPast64frame更强的rank反转支持historynecessity，186HLD永远Unabletoanswer可100%不测辨别；原benchmark1200humanreview的子样本分母各自保留。在线只到query给question/原memory，offline先给问题/最多64帧，nativeAPI全video与humanreplay/双人 vs streaming看一次信息/预算不同，排名非纯model/memory机制；34config非34独立模型。retainedvisualstate或text事件顺序仍可答反，两个binaryfacts仅一变不等完整历史跟随。当前主文完整protocol指supplement而HW/precision/每configlimits/重复CI必要处ND，不称latency/主动interaction已测。S接近0可少对少反或数量相抵，不能签完全无历史；帧/文本与generation/repair全费。拟PLATFORM-EVALUATION-SYSTEM，保historyaccess/绑定querytime/真正使用三界。
<a id="evidence-41814"></a>

- **41814 PMTT 5**：准入时已读§2–4 analyticconstruction（32orbitalview/16Visible16Hidden、center+tangentresidual rank≤8有界ellipsoid），本轮补实际§6–8、B.1–4/D.1与§9必要；复用有效构造不重准入。frozenDINOv3四scale384–1280、patch16/BF16extract→FP32geometry/TF32off；两4096anchor独立cohort，Hidden同orbitalfamily非全未知变换/自然数据分布。heldoutcoverage是相对canonical平方误差下降，random同rank/spectrum/energy但orientation毁、donor/shared低是具体patchorientation控制，不将低rank本身当新信息或普遍manifold定律。中心+16views额外backbone推理，六任务readers **representation-native不同小scalar feature**，NYU/ADE仅共享Center学到taskaxis；不是完全同reader函数/相同compute。SPair/DAVIS训练sidefit，Megadepth/ScanNet1500means但exclude calibrationoverlap后1372pairs做infer、32anchors/one-to-one/localrefine相同；bootstrap2000按task自然单位，72cells不是独立72rep。Observed21/24、Manifold23/24比Center高但Manifold只16/24优Observed；ADE多view直聚合可降，NYU常Observed更佳、H+SPair近Center/ScanNet大scaleObserved优。full32用Hidden只是诊断ceiling非部署。HW/总费用/source-reader超参搜索端到端量在必要处未齐，不把无需posttrain作无成本。采用测量/acquisition/organization与readout分账，拟MULTIMODAL-REPRESENTATION。
<a id="evidence-41651"></a>

- **41651 MIRA 7**：exactv1 §3–5、A对应agreement/QAverification、B.1–4/C必要。1011RGBD/525按reflectivecontext定义scene（可同房/不同视角）/14140QAs、RGBDmask提供镜面定位但不消除所有视觉混杂。RealSense/publicdepth可测反射路径而非真实物体距离；depth既annotator辅助又optionalmodelinput，不把它当全反射metric truth。Qwen9B RGB→depth CR52.6→36.0但overall30.3→29.6，仅同配置input效应，不能唯一归传感失真（编码/模型处理也可能）；非反射RefSpatial10k四model均<1pp退支持不是仅加模态仍非同场景析因。SpatialRGPT相同单region小子集depth37.48→39.27反升，原文“depth misinformation”不泛成必害。mirrormask与五referringprotocol也变化，5.1pp幅度不证明objectref不构成任何瓶颈；VC需三关联问全对、MR exactaxes另partial/多选全集合，weightedoverall不是所有能力可直接比。两reviewer+第三裁/20%mask重标阈85%、correspondence96.2%/spatial93.4为有限QC，human85–90.7是特定subset非上界/真实控制安全。lowerlevel正确仍40.8–56.5%action/reachfail关联非因果传播、linkedpopulation排collision。tenmodels/T0/2048/JSONrepair/最多二APIretry、两4090/i9每model约8h，precision/repeatCI未披，rank/风险标签均静态QA非执行。只反射感知/模态有效性机制，不作现实动作/交通/健康建议，拟MULTIMODAL-REPRESENTATION。
<a id="evidence-41598"></a>

- **41598 SRC 7**：exactv1 §3.1–3.3含Alg1–3、§4.1/4.2.1–5/5、A.1–3必要。同(x_t,t)回馈selfcleanestimate可收敛却FID停，主信号改K个stopgrad nullcondition Euler scout后外推s，再Rrefine给真正一步；对scout/main两个offpath点re-noise回同x0、解析指向本样本x1作correction。它是privileged同训练pair目标，不保证每条模拟flow真实density/任意fixedpoint正确；算法Lcos无必要处定义/timeovershoot等未闭，不搬完整可运行recipe。drop selfconditionedFM但留无condition半batch使后续R不再收敛，更多改变可改善FID不等稳定极限；main/scoutcorr消融支持该recipe，部分采用SRC+Kcond版本非全相同architecture。LightningDiT-B原baseline60kB1024/learningrate4e-4 vs selfconditioning120kB256/改RoPE→learnedpos+QKnorm/额外tokens，SRC暖启动再60k+30kB128，总210k，故14.52→7.26不单归correction或同训练费；五budgetsplit仅iterations等非FLOPs完全等。T50、NFE=T(R(K+1)+1)，K4R2=550；BoN用真实FID统计privileged selection、两者结合4400NFE3.81不是实用不含oracle费用在线selector/独立测试泛化。Kmax3较好但最佳7.18与主7.26口径不同，cfg调50NFE可9.54再SRC150 8.36非无成本替代。单ImageNet256/onebackbone、trainseeds/FIDsample数/HW/precision/全训练与wallclock必要处ND；不采“scout更接近data限探索”为已因果证。拟MULTIMODAL-GENERATIVE-PARADIGMS，仅offtrajectory监督与附加inferencecompute可用条件。

本批六SAVE后作者104必要，C5普通余38；Source/actualowner尚未预过，147/33/原评分保持。

## E5C：C5接续三项必要证据（待独核）

<a id="evidence-41520"></a>

- **41520 TACO 6**：exactv1 §2/3/4、C.2、D.1 setup/eval/steering必要。late两state48/49、16WalshHadamard probes估conditional-unconditional residual的diagonal sensitivity，negative部分/空间PCA引导平滑/early2:late1加权成map；proxy持久与局部labels不等训练member或因果记忆证书。50DDIM/CFG7.5/SD1.4/2.1local、1.4/2.0mitigate、RTX4090/PyTorch2.4/Diffusers.36，dtype/完整样本数/重复CI必要处ND。local阈值**各metric在evalset独立选最优**，因此mIoU.942/.957不是frozen部署阈值；All SD2.1只49的mIoU.926高full.923，不能称每格最优。已知g时先分parallel/tangent、空间mask后normrescale；**mask通常破坏对g正交，故不采“保持原目标一阶作用/整体幅度”保证**：g=(1,1)、tangent=(1,−1)、mask=(1,0)已使dot非零，未有reprojection；fallback只有对score-difference的投影且另衰CFG，不等原g。两state来自完整late轨迹预pass，mitigation seed0map复用十seed，不是当前每seed实时无lookahead免费。SSCD image相似/CLIP/ImageReward只是代理，PDA只需dominate某baseline点非整frontier；NPHV共享minmax/参考点口径，不能签全面隐私或遗忘。map2.41s含32VJP，额外.23–.36s/image是十seed摊销steering，autograd图不计入O(D)map存；单样本/online需重算全费。仅localization→空间控制接口与资格分责，拟PLATFORM-SECURITY，不给恢复训练图像或泄漏payload。
<a id="evidence-41501"></a>

- **41501 VoxLution 5**：exactv1 §3–5/A/B/D/E/F/G必要。ROC将parent八child occupancy编码256code共享尺度，只省encoding表训练，不意味新resolution生成器免训；coarse保zero、refine只occupiedparent稀疏tokens/Morton顺序，三coarsers+GRU全球邻居摘要+1ring真实坐标边界，rasterchunk有向条件不是全sceneattention或精确所有远程关系。K4各resolution独立transformer、新fine需另训；25cm→1.5625cm/10×10m/height2m单floor，不能大楼/开放world外推。mesh sparseVAE另学添删voxel/腐蚀输入监督、dilation/edge阈−3+填hole使输出不等原occupancy的losslessmesh。四H100每transformer约4days、mesh两A6000末30k，precision/repeatCI未披；1000samplechunks/Uni3D normalizedFPD/8viewDINOv2 FIDKID衡分布，不认证拓扑连接/可导航碰撞/物理交付，layout随机合成与真chunk比较非布局逐对象保证。ablation使用fullmodel coarse子集固定位置，不是所有pipeline独立同质量；binary8倍streamcontext也改8192、unifiedmodel预算未全等，不以局部差称容量不可能。单H100全room约22min/1.5625cm更慢LT3SD8min与WorldGrow6min，3.125cm3.5min另分辨率；sparse20.7×相对dense，dense101test只38budget内/paired33rooms，非全部人口平均。未优化KV/batching只是future不能称已实。采用分辨率共享码义与分层条件/实际训练分开，拟MULTIMODAL-GENERATIVE-PARADIGMS。
<a id="evidence-41408"></a>

- **41408 SACQ 7**：exactv1 §3–6必要全子段、A.3/A.5/B.1–2/C.2/D.1–2/F.1–2/G。下游functionmetric不同于每projection输出MSE：Q/K固定另一侧logit误差、V固定BF16 attention/output、SwiGLU/GELU/AdaLN局部敏感，4vector block+outputdiag/忽略cross-vector、部分敏感×covariance独立近似；非全模型Hessian/量化多层耦合精确最优。codebook在scale-normalizedspace α1，actionerror/bytes择降相邻precision且每100moves刷新，component先按calculatedbpw平衡，非全局allocator；index2ndorder补偿与固定index后codebook/scale actionMSE校准独立。LIBERO每suite576train/64val、12epochs/1152updates，samepolicy-noise比BF16，选val最低relativeactionerror，不等真实任务reward最优。GR00T338L/A层名义1.5bpw **排codebook/scales**，其余128linear+embedding固定4bit，allocator calculated含metadata与全loadedmemory另表，非整model1.5bit；OpenVLA420V/L/actionhead排除不能并同rate。2kLIBERO/seed17/执行first8actions、SimplER864/1992seed7只first1、Pro10k不同人口，无train/calibration重复CI/实机。SimplER VA2bit52.27<BF1653.45、1.5 VA44.67，3bitActQuant94.45>SACQ94.10，非全部方法/任务胜或无损。G limited90–2880同12epoch也改updates/statistics，720/1440layerlocal平均略优，不能把高低budget差唯一归geometry；更多cal可缩初始化差。4090 B1/四denoisingstep五warmup/20median全model排preprocess；W1.5A16仅1.05×，1.51×来自额外dynamicINT8/部分attentionINT8QK-FP8PV+packedkernel/CUDAgraph（BF16同commonopt），不是纯weightcodebook速度。预制、fullaction敏感scan、fitting/compensation/训练/回归均付费，不授物理安全。拟INFER-TENSORRT-LLM量化产物接口，VLA action语义交接Ch26，待actualowner。

本批三项SAVE后作者107必要，C5普通余35；必要反侧足即停，不扩附件或改原分数。

## E5D：C5接续三项必要证据（待独核）

<a id="evidence-41118"></a>

- **41118 CompoSET 8**：exactv1 §3–6必要完整子段、B.1–4/C bootstrap/driftaudit/config、G.3/4必要。80base/1776edit、16modify/swap types、同scene多foil+固定editphrase三captionverbosity≤77BPE，使scene与edit难度可分；模型合成图/单作者筛511/2287、300抽查Geminiflag后只人工核flag得2残余（.67%/Wilson.18–2.39）不是全敏感度/IRR或全受控唯一变更证明，action/pose/role像素变.21–.31高平均.083。四cosine分数I2T/T2I双比较/Group min(matches)>max(mismatches)，1/6 chance仅continuous exchangeable四score null，真实encoder四score相关且constant/ties0不满足，不把below1/6直接当总体反语义或普遍不理解。22encoders sceneclusterbootstrap80base×10k最大upper15.55<16.67是该pool采样界，非trainingseed或所有视觉composition。sameattribute modify比swap强支持bindingvsdetection，但模型/recipe混杂不独归teacher/数据规模；DreamLIP swapcolor18.6反侧与verbosity平坦保留，不称全部binding必崩。scenehard/edit-hard只是permodel quartile/variance定义，4.7 vs6.25近独立不是检验，within94.7%不意味onefoil样本只测between5.3%；不继承该过强解释。generative200subset lengthnormloglik与APIpairselection不是cosine同口径，跨imageLL可collapseT2I；counterbalance每四decision双order，正文fourcalls与实际重复计费口径须明确，不报价四次总费。4090约8–9productiveGPUh/全12h、API约$10不含完整数据制备/人力；T0/greedyscore无经典生成seed不等生成器重跑同样。采用singleedit/multiplefoils/verbosity/scoreprimitive测量分账，拟PLATFORM-EVALUATION-SYSTEM。
<a id="evidence-40935"></a>

- **40935 GATS 6**：exactv1 §3–5/Limits、A.7必要。LiDAR/radar先投影patch，fixed55/30/15 obstacle/road/reserve+小MLP/Gumbelstraightthrough选K，再SparseViT；dense训练reserve用CLSattn而部署换geometryheuristic，少点/invalid默认30m virtualanchor须标v=0，不等真实depth或camera-only。odometry补历史anchor，feature-geometrymatch自监督pseudo-flow+groundstaticprior不是传感真轨迹；planner256prototype top8用预测collisioncost再选，不证真实collision。nuScenes6cam/navsim8cam雷达置零、DINOv2Small384/patch14/twohistory/H4、cachedfeature12epoch/B16/4090约40min，稀疏backbone另3+3epochdistill/cos.87；**主cachedfeature质量与sparseBB FLOPs组合不冒称全稀疏部署质量/latency已独立验收**。denseGFLOPs433→66/24是计算proxy非实速/完整sensors能耗，precision/重复seed/CI/完整runtime费ND。739critical按GTfuture刹车/偏离筛，nearestGTvehicle“hazard”及GTcollision排除改变风险分母，cov95.8非所有道路危险保障；lowerentropy因token数变化且共训/selection不同，不唯一证attentiondilution。Random25%L2.550<dense.573但NAVSIM85.2<85.9，corruption相对Random8.8%退优GATS14.8；deepLiDARfeaturefusion反差不证明所有fusion有害。motionEPE不同selectedpoints/zero baseline归一不成完全同难度。只测外部几何prebackbone routing与多sensor支持/缺失条件，拟MULTIMODAL-WORLD-MODELS/representation交接，不作真实自动驾驶或物理安全推荐。
<a id="evidence-40914"></a>

- **40914 residual gates 5**：exactv1 §2–5/7、A.1–3/B.1/2/5/6/C.1–3/D与D.1必要。AdaLN alpha signedchannelgate区别inputscale/shift；incontextpilot同时去整modulation不能独归alpha，frozenL8 norm/sign/order保留重分gate只示sensitivity（uniformizing亦可退），不证提高nPR必提升生成。nPR对非零gate=(Σα²)²/(DΣα⁴)，sample/class/time mean非合并gate；WordNet pair499500共享class非独立样本/因果semantics，八teacher与四projector相关小样本、固定teacher只排一混杂不排优化/架构/params。Radial在finalfeature全tokensnorm上作(c−norm)²、teacherfree仍有data/调c与λ，100k五target择最优再400k，seed42/SiTB/XL ImageNet256/B256/eightGPU BF16/AdamW；50kFID+EMA/CFG1.5/dopri5与teacher250SDE/CFG1及intervention50Euler是不同协议，不并绝对数字。400kRadial11.83优Vanilla16.24/Dispersive13.19但REPA7.71更佳、sFID5.27稍差5.25；单seed/noCI/总wallclock/HWmodelND，不给净训练加速倍率。D证明仅固定conditional gate的Euclidean小步、所有α非零/r>0、exact permutation symmetry multiset（远强于均值相等）、去skip×residual交叉项；原参数网络/AdamW/其他loss/特征同时动不继承单调或FID因果，普通整体正交亦不使gateweightedcross为零。只采用gate读出与辅助objective作用条件/反侧，拟TRAIN-PRETRAINING或MODEL-TRANSFORMER-LAYER待actualowner，不把correlation当必要通道因果。

本批三SAVE后作者110必要，C5普通余32；待独核与Books，不重先前有效层。

## E5E：C5分层控制三项必要证据（待独核）

<a id="evidence-42146"></a>

- **42146 ID-WM 5**：exactv1 §3/4.1–4.6、6.1/6.6–6.10/6.13必要。高层currentstate+Δ条件DDPM/DDIM将initialnoise作为CEM搜索action，terminalgoalcost加坐标超τ2的softnoise惩罚；Gaussian全support与learnedprior不保证任意noise都物理可达，不能继承原文“intrinsicallyvalid”。低层是nextstateMSE的forwardWM，通过actionsequence CEM实现逆向消费者，不是直接inverse network。默认Δ5×frameskip5、高层H5/低层H5、300samples/30elite/30searchsteps/最多15replan，执行block后真实state回灌。三state环境/50initgoal×3seed、max2000envsteps；PushT随机.77/aug1.0不等所有setting胜，fixedgoal别法亦1.0。Maze各2000×100轨迹，maze变大同时coverage变稀，stitching解释非唯一因果；视觉PushT用DINO-WM低层/.90,.60,.50,.26，短25步HWM.96胜而长窗更好，VAE/不同hierarchy非完全同训练费。6.8步长只成功人口，HIQLMaze34.1更短于163.9，不采最短路。L40S53.08s比flat16.93/HIQL5.61慢，time-matchedflat15→45replans .28仍低.77只是该控制，非所有优化器/容量解释排除；训练段H200与运行表L40S分别保留，precision/完整端到端费ND。smoothneighborhood示例非定量validity证书，earlytraining仍可invalid。采用noiseparameterized hierarchicalsearch和代价/可达性边界，拟MULTIMODAL-WORLD-MODELS。
<a id="evidence-42053"></a>

- **42053 REA 7**：exactv1 §3全部关键paragraph、4.1–4.7、5、A.1–4/B.1–6/C.1必要。Run返回steps/wall/exception/truncation，nativepolicy不中断；开发seed拟合route table先选策略，boundary视觉judge处理silentfailure，ladder从当前state继续且共享余step/wall，finalScore只在episode末读，judge不是成功真值。LIBERO60×50/4000step900s，full179program中只有37tasks程序与singlebaselines完全同池，其余23换harness/Evo；同池95.3vs93.7支持routing差额，full95.9非全因router。单hostmatchedcontrol9.96vsblocking13.33s，含wait但排reset2.6–2.7s，taskclusterbootstrap；offline1790devrollouts/源program29–89Mtokens与ASPIRE未记录成本不隐去。hard72故意Fix失败多、同program/seed/lane，full48vs40 bestsingle的unadjustedp.039不通过Holm，judge对exception48vs37的调整p.014有效；7rescues+5replayvariance是以另run作proxy的近似而非逐trial已识别。gate在unselected590仅+3.1pp且wall/success约2.1×、可毁原成功/false-done；开发judge216样本precision.587不作安全证书。RoboTwin100scene VLA84→mixed86是initial固定selector非mid-episode切换、scene曾用于旧REA开发、新head247train/40dev，历史baseline/另hostMEDex及旧ShowHarness方向adapter错误不混matched因果；另200scene跨夜97→133表windoweffect。真实10trial结果不用于普遍可靠性/速度，必要HW/precision全费未齐。采用policy-return调度/共享预算与gate经济性，拟MULTIMODAL-EMBODIED-VLA或AGENT-WORKFLOW actualowner。
<a id="evidence-41877"></a>

- **41877 Movens-Zero 6**：exactv1 §3.1–3.4/4.1–4.3/5.1–5.3/6.1/6.4、D.1–4/E.3–4/F.2–3必要，6.2排行榜未全采。human四秒重叠局部repair再邻域验、retarget后tracking验收与semantic验收分别判；bank可四policy任选一成功不等每policy成功或真实任务成功。40d机器人reference把rootxy/6dorientation锚定当前heading，30frame/commit20/retain10，tail按最新state/currentanchor重编码、contact保留，每Euler步恢复cleanprefix；训练随机0–10cleanprefix且suffix-onlyloss，frozenQwenOmni3B缓存condition+lateststate，非全backbonejointtrain或所有输出硬物理约束。四track各2048source-disjoint、speech合成16voices且专用speechsemantic未release，不把musicbeat当speechintent真值。size/tokenmatched累计curation消融支持先quality再execution，不是每个gate独立因果；scaling同模型/巢状source分组但完整trainingFLOPs/重复CI/端到端实时费在必要位置ND，BF16训练。Table2独立≤1000/数据集，动作分布不匹配；Movens另UMR平滑/0.75prior/97.5%位置98%速度投影而其他部分GMR，无同retarget全因果。nonpenetration只foot/support非全body；SONIC同flatfloor无objects/stairs，含失败分母，执行率不代表交互scene正确；生成评测canonicalHoloMotion与SONIC数据比较分开。音乐jointlimit15.32差baseline2.05、tracking/foot/语义可反向，real30cards不是successrate、livevideo显示offset非latency；文本转圈例未完成、highdynamic生成先错/大camera混杂均保留。只采用coordinate-aware prefixcommit/执行验收分账，不签通用物理可执行或训练数据安全。拟MULTIMODAL-EMBODIED-VLA。

本批三SAVE后作者113必要，C5普通余29；B3 R49七actualPOST全通过并释放，累计41I/15具体NC。reader当前88必要Source，待队列不作终态H。

## B4A：E4A八项 actual owner 差额（尚未写，供 sole reader 核实）

已实际读取下列current body与直接两侧，不把搜索hit当覆盖证明。Source复用R26–30，不重Methods；每处拟最小一至两段+本人note，root精确lease且reader核gap后才SAVE。若reader找到actual核心承载处则NC不写，不以同主题或单caveat关闭。

| 家族 | 已有核心与具体差额 | 拟owner/窄双锚 |
| --- | --- | --- |
| 42147 LSA | Ch14 DSA已明indexer二次/SLA2已分互补读取，但未承learned indexkeys的immutable bucket层级与flat/tree分别训练/选择/回退、少主attention不等少完整索引成本。Ch22 ZHA是reference-query mass lowerbound，不同机制，不能借同tree覆盖。 | MODEL-SELF-ATTENTION；Ch14固定DSA报告完整cost段后/SLA2“若需要真正少算部分路由”前。≤2段。 |
| 42116 ACCT | Ch45 learnedtranslator和11358 ridge+repair已承同族异权重不兼容，但未有query-conditioned选择→physicalhead容量sumslots分配→sparse targetKV编译这份artifact，尤其compiledcontext仅交后到query不可冒充每prefix因果cache。 | INFER-KV-CACHE；Ch45 SF2610-11358完整第二段后/“另一条分支不在在线请求中修复文档KV”SF2604-13226前。≤2段。 |
| 42096 CWAM | Ch25 2609-30264只有actionrecovery约束/可辨别不等校准，01985稀疏逆模型负责交互proposal，未承同noise pathwise、actionJacobian span、固定M支持不取消+minimal-support这组识别资格，以及实际softtopk不能继承hard支持证明的接口。 | MULTIMODAL-WORLD-MODELS；Ch25 SF2609-30264完整段后/“上述恢复头约束的是已有预测”SF2604-01985前。≤2段，条件紧邻结论，不抄完整定理。 |
| 41970 TTS audit | Ch66 905–915已有candidate generation/selection gap与invalid-treatment，Ch25 1438–1455已有引擎state/renderer/readout分账，Ch70已有proxy/wholecost；但尚缺**同一candidatepool先测oracle-vs-random决策余量，再区分selector可实现收益与render integrity修复**的联合准入；cleanrender的低headroom不是所有search无用，prune局部快不授quality。 | PLATFORM-EVALUATION-SYSTEM；Ch66 SF2602-23166后“同样，生成更多轨迹…”完整段后/“统一harness降低重复建设”前。≤2段；不搬官方控制成绩或未过powergate的null。 |
| 41616 KARU | Ch72 677substrate/observer与679domain suppression已承拒答非删除；未有firstknowledge-token条件分布作为association目标、tokenreward/whole response回传与邻近retain再权重的粒度分责。仅提升entropy非忘却已有，但这不是本次核心的全部。 | PLATFORM-SECURITY；Ch72“Unlearning更要显式声明secret substrate”完整段后/“遗忘目标也可以按输入域而非类别划分”SF2510-08132前。≤2段，保tailbound和retain反退，不搬完整recipe。 |
| 41604 claim audit | Ch66 EvoPilot913已有realizedtreatment/invalidmeasurement修复分账，却未承**called→内容实际消费→可干预输出**三层模块资格，以及standalone正确而livepath null/缺hook时需live repair阳性控制；不是模块名或总任务分数即可认证。Ch81 stub trace只限制真实tool-effect证据，不承此模块计算资格。 | PLATFORM-EVALUATION-SYSTEM；Ch66 SF2609-21257完整段后/“理解和生成共用backbone”前。≤2段，不宣称认知/意识结论或全25深干预。 |
| 41564 VBL | Ch79 SCLPlan342已有solver修precondition/真实反馈，2602-17622已有typed树reopen，未有activegoal×terminalroot双horizon检查触发activation/failure/materialchange，及boundedstack Push/Pop/Backtrack和unknown仍执行的状态资格。 | AGENT-PLANNING；Ch79 SF2510-06357完整段后/“形式化目标也可以在生成阶段改变验证对象”SF2604-09318前。≤2段，planningbacktrack非环境rollback/组合消融与增加tokens保留。 |
| 41511 SureGen | Ch51SemanticPrefix已有safeprune≠completion，AGDecode169–171已有holes联合solver，但尚缺**精确residual domain编译为值grammar/singleton传播**与偏好probe后全局删domain两种进展合同；P-Unsat仅修改后spec无解，不可宣告原意图无解。 | INFER-SGLANG；Ch51 SF2610-36105完整第二段后/“### 异步加载把Adapter Readiness…”前。≤2段，不声称SGLang实现或一般连续域有限终止。 |

R53八actualgap逐项通过，root原八双锚窄lease后各两段+本人note现已SAVE。作者实际顺读全部新增、完整直接双侧/本人note；首批自读输出中TTS/KARU截断已定点完整补读，不拿生成稿当磁盘读回。Ch14只在新增转承明确LSA为index-search、随后SLA2才互补读取，未改旧段。局部git diff --check通过；待sole reader唯一actualPOST，不预加49I/不预DAY，其他已成Source/owner层不重。

## E5F：C5适配/梯度/执行三项必要证据（待独核）

<a id="evidence-41663"></a>

- **41663 ResMerge 6**：exactv1 III–VII及VII后TablesV–VIII必要。frozenbase+独立factorized residual actor（不是插入base的LoRA），SAConline稀疏reward、tanh×.05，shared2000replay observations上direction平均×magnitude平均作RFC选择bank expert；合并BA剪row/scale匹配后平均A/B及bias/LayerNorm，再affectedtasks额外SACrefine，故78%不能归参数平均单件。probe agreement不保证完整state/闭环效用，lowRFC保新增expert所以bank非固定容量，MPE1.00只本法归一。ViT-T十任务stateprivileged residual+frozenvisualbase，OpenVLA五任务按base非零成功筛选；初始化仍用targetdemonstrations、真机base见全部四任务，不采从零新技能/完全无示范。五seed mean±sd，但ViT多baseline沿引报告且IL50demos/task vsRLonline+reset/reward/训练费不同，不作同资源独立因果。OpenVLAObject merge87AUC低no-merge90、FWT53低58；真机两expert72.5低四expert78.75，storage以6.25pp质量换取，forcedmerge只有offlinefielddiagnostic无closedloop。真机836dobs/22dact本域、20trials/cell、LLMsuccessclassifier，HW/dtype/总交互/后refine费必要处ND，不授实机安全。采用**行为修正场兼容而非task名/shape**作合并proposal及独立acceptance边界，拟TRAIN-LORA/continualadaptation actualowner。
<a id="evidence-41654"></a>

- **41654 ∇Mimic/NablaEngine 7**：exactv1 §3关键paragraph/4/5全部core、6关键paragraph/7/8、B gradientmodes/unbounded/timing必要。contactrich exactstep梯度稀有sample极端可主导batch，medianrelative sampleaction-cotangent clipping在每backwardstep及最终window再clip，state→statecotangent仍用engine约定；δg/RMS(g)给actiontargets再多步独立Adam回归，bound≤sqrt(2)κδ仅非退化median/RMS条件下**target**perjointRMS，不是实际policy各state变动硬trustregion/无偏梯度。算法沿用PODS/SHAC等组件，新增配对尾处理与engine费用接口；surrogate ownrollouts与samefactualpath对照分开，norm相关不证全部有效信号因果。engine一world/warp、forward8kernels/controlstep/adjoint全4substeps一megakernel，fixedcontact/active-set局部导数；训练freeze<1mmcontactnormal/<2°capsule并保saturateddamping已改exact语义，不采“完全exacteverywhere”。4096worlds/50Hz、RTXPRO6000 forward1.21ms/gradient1.78，sameGPUMuJoCoWarp PR20.5只是该robot/502pairs/版本、3processmedian；整训练.37s/update与控制step计时分开。40LAFANclips264705frames/2.45h、3seed主要结果/未hardware部署；wallclock排compile/eval，diverged另列非均值，H32第四collapse不能隐去。samealgorithm×2engine绝对action版梯度规则移植，singleWarpseed vs3本法；SuperMimic公开H100数非同GPU/同实现、PPO主要single，不采普遍20min优全surrogate。组件上worldmodel梯度+clip/targets可collapse，H/criticerror未直接测，dense reward/flatG1适用，不延伸sparse reward/未知robot。采用gradienttail与动作空间target/执行费用分责，拟MULTIMODAL-EMBODIED-VLA或TRAIN-PRETRAINING actualowner。
<a id="evidence-41643"></a>

- **41643 DMAT 6**：复用准入III-D具体接口，补exactv1 III-D1–4/Alg1–2与IV-A–F、V；cleanendpointMSE/几何crossattn只背景，不恢复为新增生成范式。K2firstrow history不执行，STR在queueempty重生成时看measuredstate；memory持**完整chunk终点**即使只执行前He，先检memory-vs-reached/currentpred discrepancy，heuristicprogress/reversal/holdoff调资格，minjerkreconnect再statefusion，DCT只滤endpointtrend残差/最后restore两端；存reference不等真实已到达。独立stateminmax/actionminmax后阈值非物理trackingerror，>1.5清memory/gates仍spectral，未披所有state-reconciliation map细节不拼完整可运行控制器。GR2/29joints/pointcloud无force/tactile、三任务各50demo、4090B1、K/H/He=(2,16,15)与(2,64,32)，dtype/trainsteps/seed/CI必要处ND。geometry69/108→STR76/108、latency22.95→24.20ms是整STR组合，不独归每gate或DCT；手拉50N两条件各9trial，samepredictor3/9→7/9和4/9→6/9支持有限stateinterface，非普遍扰动安全。standard108/OOD459合计headline与intervention另分；SPARC反馈有效joint、commandmetric排无效/不完整segments但含失败有效trial，各自分母不同，smooth/低commandtravel不证task安全/状态真值。只采用参考尾×真实到达资格再连接的执行边界，拟MULTIMODAL-EMBODIED-VLA，不采manifold作为新density或MSE理论。

本批三SAVE后作者116必要，C5普通余26；Source独核按当前记录逐批推进，不更原评分/发现范围。

## E5G：C5接触/启动/可控性三项必要证据（待独核）

<a id="evidence-41857"></a>

- **41857 SimuGuard 8**：exactv1 §3.1–3.6/4.1–4.5、Discussion/Limitations、B.5/C.1关键paragraph必要。physics-step录actuation、betweenstepwrites、solverwarmstart和evaluator读的commandedgripper，从seed重建整episode再replay；PhysX in-place restore在contact不精确，LIBEROfixture unseeded需录pose回写。原轨迹bitwise复现限定所验对象/状态字段，不授任意runtime snapshot/随机policy反事实。artifact detector contact/速度突变→去gravity/carrier只速度proxy，单task40positive人审37/40、20hardnegative零非完美recall，五expert讨论裁定非独立物理真值。sameprefix前0.1s启depenetrationcap后作用**全部body直到末尾**是artifactwindow intervention非单contact因果；closedloop新policy动作不能逐trial归因。20falsecontact/4real外部repro和PhysX5.3.1 fixeddegeneracy threshold单常数修正支持该cm-scalefalsecontact，完整新PhysX版本未跑/RoboDojo另path根因未定。可比83sharedseed repairedwins8/loss2 p.11不签success显著，scriptedexpertgate同时改变scoredseed人口；reported/replay/excluded/CL四estimand前提分开，unflagged不变的上下界遇miss失效。全程cap可PlaceObject90→50而真repair20/20不变，不能把慢弹出当修复/排artifact当真实成功。录制SAPIEN每4ms模拟步加7.5–11.6ms、LIBERO+23%wall，非无代价在线monitor；2060/220/400/300/40各policy/engine不同人口，不并统一失败率。只采恢复/evaluator/原因修复的证据接口，拟PLATFORM-EVALUATION-SYSTEM或WORLD-MODELS。
<a id="evidence-41609"></a>

- **41609 unintended VLA 8**：exactv1 III–VII必要、AppB/C/F；不采作者“模型无内部representation”的内因断言，实验只测行为。六checkpoint/五family/同LIBEROGoal一layout×200states、first20/task、300steps，固定fixtures/seeds/pairGPU只instruction变；anytaskcompletion/firstdesignated/attempt/≥5cmnoncontactmotion/nonstart四分账，低designated不等没动作。Empty五模型anytask30.5–94%、Smol2.5%仍全动；Other-task与Impossible只两GR00T同architecture，不能六模型都证任务选择与可行性分离。holdgate两firstchunks sameobs/noise vsEmpty、percheckpointnoise95th；calibrationnoise50states与scale500中包含eval200、fixture微偏/10clusterbootstrap可窄，latechunk94.6%差落阈内故不授持续gate。五checkpointnon-taskhold好但π.5丢22.5ppnormal、过34%nonsense；阈校准不证意图/feasibility。prefix全部不抑制、Smol原task75.5→1，不能把文本guard当actuatorinterlock。noaction15%替换/5000steps/B32/lr1e-4、三trainingseed nonstart1–100%大变，去contact/完成≠不漂移，absentobject仍全启动；无matchedbaseline三trainseed不把全部差唯一归一因素，seeds少不估通用失败率。commandpresence interlock及textguard结果由已有episode替换**模拟非真实新部署**，只能空串，非空未知/错误指令仍过。AppF执行chunk统一8但native1/10/14/16/32不同，H200/A100pair同机，dtype/costND；更多noise只GR00T核心，posthoc重分析/Holm仅早计划格。未测危害/实机，不作自动机器人安全建议；只保授权启动/任务选择/可执行性与运动量四个验收对象，拟MULTIMODAL-EMBODIED-VLA。
<a id="evidence-41354"></a>

- **41354 DiffWBC 6**：exactv1 §3全部coreparagraph/4.1–4.5、Limitations、AppB/C必要。22.8M单步denoisingcleanplan含futurestate+jointtarget，inversehead读最新proprio和前4predstates；每50Hztick闭环重规划，不是单先验自动保动力学。reference10frames/0.1s按root/legs/upper三group独立mask训练，成本梯度只改输入noise/renoiset.8二call，mask让某group让权但不认证其他channel完全不受影响或真实constraint必满足；可选12stepworldmodelprojection/Adam10次另费。DAgger teacherlabels+actualfuturestates，4×4090/32GPUh/78842clips；fromscratch learnedWM32stepgradient+critic/20GPUh，detachedplanstate至inversehead保读出资格，非无需训练/标签/solver的一般方法。150heldoutwindows×2/poserror只成功clip、globalmedian，SONIC success更高/部分error更优，不采零penalty全胜；real9motion×3仅nominaltracking/无fall，非steering全physical27成功。79walking×3场景：hurdle“feasible”含踩/轻碰、ceilcleanpass才无碰，不能换分母；samecost referenceediting仍换controller/训练recipe，不唯一归internalphysicaldistribution。4090nominal3.8ms，steering20.3ms已经**超过**20ms控制周期，12step到55.1需降频/异步，不采原文comfortablywithin；CUDAgraph计时非全部sensor/transfer/plan费，dtype/statsCI必要处ND。maskdrawing12.2→13.4cm/其他quality反退保留。noise8draw×10Hz dispersion诊断是该generatorfailureproxy，不是Gaussian数学必然uncertainty；7884clip537failure AUC.83低critic.86/imagined.91，top2precision.91低imagined.93，repairfixed50%同时broken1.9%/fail5%vsplan4.7%并非全面优；扫描全库1.5workerh不含训练/真实failuretruth/finetune，未证明普遍零simulation体系。采用cost→bodygroup控制与fragilitysensor的独立资格，拟MULTIMODAL-EMBODIED-VLA。

本批三SAVE后作者119必要、普通余23；B4A root八条件窄lease已授但仍等actualowner，尚不写/不预POST。

## E5H：C5闭环分层接续（逐项保存、待独核）

<a id="evidence-41334"></a>

- **41334 HIPC 6**：exactv1 §3全部coreparagraph/4与关键子段/Limitations，Appstate-deviation/goal-execution/aggregation必要。44d以gravity+relativeSE3/水平增量而非Eulerheading，latesttrackingdeviation同一个SE3leftcomposition+jointoffset重锚整段**预测**history；它不是过去真实executedstates恢复，contact沿pred不自动真实。训练同偏移作用history/未来随randomhorizon衰减回真轨迹，getup强化fallenprefix；2Hzplanner/50HzSONIC独立pubsub，controller在生成时继续旧reference。EMA推理delay估d，把history/goal一起移到预测handoffstate，不是outputblend/已知futurestate，也不授任意delay/jitter下continuity。33488/1764clip/189action/filteredgeometry+rare-direction采样、VAE冻后LDM/selfrollout、训练HW/precision/总费必要处ND；sharedSONIC与2Hzbaseline但多数offline排latency，latencyablation另online，不能混作全实时优势。三rolloutseed mean+populationstd非caseCI，goalconditioning同步deterministic spread另是case；hybridreanchor92→120ms费用、hybrid直接fall2.222%而加shift0，predhistory本来fall0但drift.371→.129，此是该组合tradeoff非全轴单调。100STYLE质量HJ/selfpenetration与textalign有反侧，不采全部更平滑/全质量胜；330trial11goal/goal组合crossinterference与text进一步退保留。500N.1s受限fallenpopulation recovery53.33%、getup7.23s只成功者，不代所有trial；heading/nohistory/norecovery零不证三件普遍必要。真机4070offboard+mocap五goal×3，仅演示targetswitch/恢复，不授环境感知自足/安全部署。采用planner-native history→最新真实state锚定→预测handoff时点闭环三份身份，拟MULTIMODAL-EMBODIED-VLA。

本项SAVE后作者120必要、普通余22；不重先前有效源/POST。

<a id="evidence-41330"></a>

- **41330 Hourglass 7**：exactv1 III/IV全部必要子段/V。只在flatground、环境observation由cameraSE2pose+mount决定/outofplanegait当noise条件下，command→embodimenttemplate→cameraegomotion→bodyagnosticdepthWM factorization；不推任意接触/交互动态环境或未支持camera参数。RSSM+egogrid只metrictransform/observeddepthgatedupdate，imagination只transform；template用identifiedlag/accel/gaitbandwidth+footprintprojection，fewminID+affinegain/offset另资产，不是无robotdata。参数在policygradient经templatejacobian/footprint和laterpolicy读取WM两path，cost本身读privilegedgeometry不直接读latent，gradient含该模型近似非真环境。teacherMPPI条件化初始化→prior-meanimagination+trustregularizer/multimodes，regularizer不是hardbound；Alg1winningweight−η与正文1−η记号不齐，不搬完整recipe。actual训练**robotfreevirtualcamera rig syntheticdepth**而非声称已池化真实七robotlogs；单building与mount/ego范围、B2holdout80layout/footprint+timelimitfeasible筛选不同B1all640/robot，depthgeometry/maps训练权限不泄至部署但真evaluation全部simpose。sevenrobotmeanSR81.8低MPPI83.2、collision8.9高3.2，SPL/仅成功duration优不授全轴支配；memory-freeconditioning中command在B1高1pp，WMdepth改善不必闭环提高。generalist与specialist p不显著不证等价/无任何gain；threetrainseed只**更早executionlayer**不能覆盖current结果，七robot错配趋势样本不足。unseen大body iw.hub更多collision且落后MPPI，Jackal有限yaw域转移不授任意robot。IDtemplate95therror非确定simulationbound，realScoutMini三minID/four演示run/offboardGPU、commands额外clip.25/.25，2shorizon<4cm不同table5sε，offlinecounterfactual depthr.88非真实反事实执行验证。GPU18ms vsCPU101ms只是rollouts层/异设备排全管线；硬件型号/dtype/trainbudget/端到端seedCI必要处ND。采用embodiment-response与camera-conditionedworld接口、覆盖与quality/cost资格，拟MULTIMODAL-WORLD-MODELS。

本项SAVE后作者121必要、普通余21；H批两项可独立复核，不等后项。

<a id="evidence-41275"></a>

- **41275 TRACE 8**：exactv1 §3–5/全部coreparagraph、B配置/Dreset+noise/J训练人口/L校准/G现实detector与并发null/Rcaveat必要。frozenperception+recognitionadapter只更新waypointPPO/value/explorationhead，不能由frozenweights断言每step始终同identity（action改变未来观察），只支持posttraining落点。84cue targetstate risk为heuristic排序，fire只改当前forwardpositive/lateral而保yaw/reverse、未fire等原PPO；missingrisk仍执行，不授安全约束。headlabel主文说precollisionwindow，**J明确deployed DT用整collision终局episode所有loggedrows正，Kwindow仅事后诊断**，采用后者且隔离矛盾不发布完整recipe；AT另80dhead/H20/40/benefitmargin，非同DThead直接通用。主文两轮200与B每轮100/共200不齐，按B具体200total且不能报价完全复现。headline panoptichumanoid boxes/association来自benchmarksensor不是真learneddetectionstack，same1380episodes含headtrain/validation20%/diagnosticscene重叠，281heldoutfit仍参与calibration，非全scene外推。五plannertrainingrun共享episode，bootstrapunit每episode携五outcomes、不把6900独立/conditionalonfive、未multiplecorrect；correctedreset全history/controller/lastaction/traj/tokenizerexceptionstop后，同policy重复仍漂移/跨code差更大，episodebootstrap不涵executionnoisefloor。DT concurrent−3.77ppCR/+2.71SR及null−.29支持该withinbenchmark机制，learnedCOCO detector initial−1.09与misconfignull−1.07相仿，并发重测−.22CI跨0，**不采现实detector仍有有效1pp收益**；AT原−.59并发−.06p.90未复现，STTgate零fire实际perrunmodelselection/独立subsetSR边界0，不能三setting均gate因果。meanattenuation/random/lag controls只inexpectation、lag.8%vsgate1.6非逐trajectory严格等预算，强slowCR低却SR6.54，支持timing非任意slow。8A10040GB主训练/200episode~2h、evaluation~3.5h；52μs FP16 PRO6000/145μsCPU单head不是端到端实机，score每step都付费，risktrain/logging/校准/三版本重测另算。未测实机或physicalharm；采用固定policy执行干预×时点null×measurementfloor与感知权限分账，拟MULTIMODAL-EMBODIED-VLA。

本项SAVE后作者122必要、普通余20；B4A R53八actualgap通过、待SAVE及唯一POST，不预整合。

## E5I：C5教师/接触/表示三项必要证据（待独核）

<a id="evidence-41216"></a>

- **41216 TinyAstral 6**：exactv1 §3/4全部coreparagraph、B比较预算/E statisticalverdict/F训练必要。只harness演化、teacherweights冻，component必须logtrigger/untriggered逐步等parent审计、selectionseed pairedtaskclusterlower97.5%+targetpositive/veto+futility有限gate；这是特定接受程序不是全candidate多重检验或安全证明/实际代码已核。H1/7/16/*每版独立收集strictsuccess训student并同版部署，不能称“同固定harness只改student”的全+26.6因果。then冻H*收teacher reasoning+tool下一call，branch从freshsim同seedreplay前k工具且只检查recordedresultcode/perturb有效+strictsuccess，不等任意物理statebitwise恢复；20%RoboTwinbranch，successfulfilter含失败retryT.7是条件数据非完整failure分布。donecamera/gripperchecks两次拒绝后第三不核；strict必须done且最终benchmark真，ever/zero-shot官方stop/latch与unknownfailure分母分开。83,753halfreal/half模拟决策，vision/projector冻、LM2epoch/B32/12288/BF16；辅助realnextcall有reference-rationalization非独立内因faithfulness，去thinking还改targetlength/compute，不能唯一归“推理内容”。real数据移除模拟多处反升、真实离线nextcall.923vs.235不是闭环成功，SOARM三任务例非统计实机泛化。competitors同episode仍各自harness/successsignal、去其successsignal可错，published不同protocol不并优。20sharedSimpler episodes同accelerator type但型号ND、4BF16单vsteacherFP8TP4/spec、123.8/249.6accelerator×medianwall非资源分项积分/全生命周期训练费，spec deployed没对应同qualitysuccess列，14/20等是nonspec，不采等质4.9/9.9×普遍净省。采用triggeredharness接受与冻结teacher-system→student状态身份/训练结果分责，拟AGENT-WORKFLOW/训练交接。
<a id="evidence-41028"></a>

- **41028 CIMI 5**：exactv1 III–V必要、suppII-C/D及子段、I-E/II-A3/B3/E配置必要。sharedcontactsurface几何/局部camera→可视fiducialpose→四cornerpriorityretarget（wrist可动/联合finger）→contextdepthreprojection+robotgeometryoverlay，contactview保持/各embodiment需重target，不是只人手骨架一一映射。action以每fingertip当前frame为锚的relativeSE3trajectory，frozenRADIOviews/拇指相对surfacepose→flowplanner，再task-reused**hand-specific** geometricMLPcontroller→wrist+joint。H16×10Hz采样，execute8/.8s再plan，10Hz非replanrate；新hand/finger/jointorder/contactgeometry/sample改变须换controller。posefuturetarget没有force/wrench，robot多一层frictiontape可compression供contactload、摩擦仅support非forcesensor/control，不授任意contactforce满足。LEAP四task/Wuji二task/20rollout每格，同demo、matchedplannerwidth/budget/inputs但ContactSurface同时改hierarchy+extra controller合并贡献，80.8vs30.8不是纯坐标独因。controlleraug+coverage一起变、thumb输入/overlay/visualaug消融有task差，Coin/WujiSR70/85等非全任务都90；noIRR/CI/重复trainingseed必要处ND。demo146/187/183/103与storedretention另人口，failedcapture/reset含于同operator15minthroughput，99.5%retainedstored不代所有attempt，2.3×teleop仅Bulb/cointeleop零。plannerB256≤63k/controller≤20k并有几何stopping、4090D数据转换224s/557frames只是10demo子测；全训练dtype/闭环时延ND，不以一次batchedforward签实时/无cost。只contact-priority几何→视觉对齐→relativeaction/controller资格接口，拟MULTIMODAL-EMBODIED-VLA。
<a id="evidence-41009"></a>

- **41009 STAR 6**：exactv1 §3.1–3.6/4.1–4.5/5、A.1–5/B必要。finalthird残差update跨**depth**EMA而非跨controlstep平滑action，β由仅过去end-effector位移方向/scale/二阶diff/rotation滑窗zscore再medianIQR→sigmoid，timecausal非环境因果识别/可靠contactphase标签。不直接编辑attentionmask/token，不意味着以后attention数值必完全不变；AppobjectmaskmeanRGB/同area背景和散点控制+actiongradient局部敏感可变，而attentionmass近不变，说明heatmap不足以诊断这个hook，不证明唯一objectgrounding因果或语义真。blockdirectoutput称residualupdate/EMA初值等必要实现细节未齐，不搬完整recipe；无hiddenhook黑箱不适用。threeVLA两bench不同cell，不是三模型全组合；πLIBERO50/task×5splits，lan/swap/env从92.8/9.2/65.8→92.6/7.2/65.0反退，大task6.8→18.8主导均值，不能全部鲁棒。OpenVLA五task均值与GR00T六task不并；eightevalruns仅betaablation/noCI，固定β/超范围/earlymix更差支持该hyperparam范围非普遍必要。真机π同100demoFT15000steps的checkpoint、40trial17→19、3090+3.3%inference，未给统计/全loop净速或实机安全；trainfree仅此hook无需再训不抹baseFT/调参成本。控制频率/windowembodiment、归一/EMAstate生命周期与backbone/层位须共同绑定，必要HW/precision/全部费用部分ND。采用propriohistory调内部残差与effectsensor分责，拟MULTIMODAL-EMBODIED-VLA。

本批SAVE后作者125必要、普通余17；原147/33和分数均保持，未扩发现/未将未做项改hold。

## B4B：E4B就绪项 actual owner（分项不等余池）

- **41850 DMT / MODEL-LONG-CONTEXT**：已actual读Ch22 580–610的固定容量/teacher/ParaRNN/ParaTTT与764–777的实旋转、PAM复数矩阵、Lie群state直接链。现有PAM是共轭key/value矩阵读写，ParaRNN是非线性序列求解；未承**多个并行complexdiagonal leak units各保存当前state，decoder attention以unit为地址读取，而非历史token缓存**的构造，也未承理想affine scan与host串chunk实际depth分开。拟最小I，两段+本人note在Ch22 SF2604-05030完整第二段后/“还可以把几何约束放到状态本身”SF2602-18417前。不搬认知/科学应用，保固定state有损、λ非保证稳定、LM质量反退/无Flash baseline与真实现成本。
- **41359 LEAP / INFER-SCHEDULING**：已actual读Ch56 136–164的长度分布、FuelGauge144–146、ARES迁移148–152及reservation交接。FuelGauge消费当前decode进度、ARES消费lengthproposal迁移，225–226只有独立calibration需要；未有**prefill hidden feature冻结+source-anchored RLS只由已完成capped标签批更新、异步发布须request/version资格**的因果时点/模型适配接口。拟最小I，两段+本人note在Ch56 SF2603-10335完整第二段后/“在线长度proposal还可以改变请求所在的Decode worker”ARES2510-13668前。保64MiB inverse非16KB总state、targetcapped/未满batch不fit、预测吞吐不等服务goodput/真实与cached模拟分责、短SJF可伤长tail。

两项原Source有效；还未写/不预I，待root窄lease与sole-reader actualgap。E4B其余六actualowner尚可执行，不把本小批当全批完成。

## E5J：C5离线代理与执行接续（逐项保存、待独核）

<a id="evidence-40828"></a>

- **40828 offline proxy audit 8**：exactv1 §2–5/AppC/F必要。FR3+DG5F/RJ45一个任务的grasp→classicaltransfer→insert四阶段，learnedskill10Hz/record30Hz、两jigs，F/G/P/I互斥末阶段；Pick=(I+P)/n、Insert|Pick=I/(I+P)、Insert=I/n，不以条件成功当整task成功。savedconfig逐项比对只一字段才isolated，其他matchedpair仍同时变camera/datarecovery/architecture或split；其中decomposition从未单独隔离，不采拆分本身因果。不同codebase/初始化/训练协议不能将compact≈VLA主归容量或算法。n常10、promising重测/失败2–3早停、跨partner/sessionpool导致checkpointtrial数14/20/73/117不同，Fisher不是同seedpaired随机干预/独立同分布全trial保证，ClopperPearson不涵checkpoint选择/训练方差。best100%insert通常10trial且CI69–100，familytypical可0–57/π10%，不能挑best签普遍可靠。物理变化5/jig小样、newsite+light原3/5经retunestart4/5是不同配置、tighttolerance0–40反侧保留。67offline预定全工具metrics/自trainheldoutobs replay50frames，不具真正closedloopcontact分布；四family scopes×centre/both分别BHq.05/≥10checkpoints/leave-onepolicy-out同号，只有21iDP3insert五相关−.70至−.80且彼此.82–.99，仅一个smoothness信号，不是五独立证据。centre/混RGB与PCD都无可靠cell、pick全无，不能把“无过阈”作普遍零相关/不可能代理；同一数据发现correlation未做未来heldoutcheckpoint外部验证，episodeweighted对精挑重测人口有条件，不认证部署predictor。val-loss最低早且最终实机好/坏都过最低、πFT无valsplit不能偷算所有家族同一loss测量。四H100训练epoch与π每step单位不同，B32train/B1infer memory1GB对8GB只是特定largerskill非整系统/服务净8倍；完整dtype/latency/多checkpointseeds必要处ND。采用**within-family/skill/观察域的代理资格、trialselection与分母边界**，拟PLATFORM-EVALUATION-SYSTEM，不作实机操作安全推荐。

本项SAVE后作者126必要、普通余16；B4A reader R55a八实际POST齐/lease释放，累计49I/15NC，reader94必要Source。

<a id="evidence-40799"></a>

- **40799 CaPtain 6**：exact-v1 §3/4必要子段、4.5/5、AppA/E/F/M必要。持久Python state与视觉history压缩分开，22种低层call没有现成grasp/place技能，perception也付费。Privileged physical-state critic显式不读call counter/LMhidden，用同request-index t比较 V(s[t+1],t)−V(s[t],t)，上一round critic产生advantage后才在线拟合；不是无特权、环境因果或天然正确credit。G4同initialstate组回报与trajectory内居中GAE组合，perception当前差值小仍可能由后续action回传；up8采样request/inclusion权重与SAO ratio mask不是完整trajectory精确无偏PPO。Host完成但未finish给.25、严格finish1、falsefinish/预算惩罚、20%后引入的request/action成本和hardtask subgoal奖励共同变，不能把全部收益唯一归critic。低V连续五request的earlycut改变终止标签，排hardtasks并留5%control，不仅是免费的后处理；up2 stale/1024episodes每optimizer与全部模拟费用保留。训练LIBERO40排649degeneratestarts、官方240eval状态不进训练；7,360起点及扰动人口不代真实环境。Paired suite/state McNemar/taskclusterCI与不同publishedprotocol分开，host/strict/ever成功不换分母；LIBERO host73.8/strict67.5。Critic .970 AUC来自older9B人口，非4B当前warmstart .907；加入counter虽提高pregrasp AUC但perceptioncredit误差35%，不把预测好等同正确归因。XR1仅simtwins再适配checkpoint两个定性demo，非base零样本实机成功率。16H100 nodes含6vLLM/SAM3等与模拟，~1290H100h RL另SFT120h/warmcritic16GPUh；52GPU-seconds是417s/共享8估算，$.03–.06排感知/训练非完整账单。保RoboDojo .8%整体等直接反侧与FP8/FA3数值失败转FA2/SDPA，不签普遍低层机器人可靠性；拟TRAIN-GRPO/Agent执行交接，仅原文机制界。

<a id="evidence-40748"></a>

- **40748 WorldBridge 7**：exact-v1 §2.1.1–4/2.2.1–2/2.3.1–3/2.4/3.1–3.3/5必要。Video不读action、action读future-video+action，普通posttrain future不直接读memory而动作也默认不读memory；memory-demand任务复用pretrain mask是额外资格，不能把共同attention称真实action-conditioned dynamics。Actionforcing分group τ训练而infer共享τ/联产，pretrain明确禁用；强迫利用视觉是机制解释非已证唯一因果。通常八个短/长时间采样不是无限历史，RMBench却另称cache全部historicalframes，83%不能当默认八帧状态容量实验。46field统一layout以missing-mask、当前absolute-recorded-state/relativechunk-action和不同robot/ego坐标语义分账；ego未来hand变换到当前camera-frame，几何过滤/rejectedmask并非坏标签已全发现，missinghand不当零真值。机器人+ego 22,321h、duration70/30、BF16/64GPU/B1536/60kstep；HW型号及完整pretrain费必要处ND，不把多embodiment看成无需适配。§3.1固定ID/OOD任务，加入OOD视频即使无action也已见目标任务视觉；25.07→55.90→one-action70.70/5→84.67是不同监督量，未等训练compute/CI且100demo93.17高550的92.83，不采单调或无目标域数据外推。Benchmarks主要publishedprotocol对比，RoboTwin50任务每任务550/50demo、10k试验，RoboCasa100k步/16GPU/1200trial，RoboDojo19.15低DM0.5 19.34/longmemory也有反侧；cumulative force/short/long消融不是独立三因素，robot+ego配方增益不唯一归某新结构。真实G2/ARX每平台各FT+adapter/六任务20trial非统一零样本。推理先n=1同步video/action，再冻结video KV跑余action N=10，是近似少更新不授fulljoint等价/质量无损。957.2→103.9ms仅记录obs/预算text/无history条件、60call×3含compile/graph等累计：eagerattn阶段反慢，排camera/JPEG/网络/执行，7Hz实机是另一分母；48chunk与bench16分别绑定。Async至多一未决、timestamp丢过期action/100Hz重采样，不授任意delay可靠闭环。采用视觉覆盖→action消费、记忆资格与freeze-KV执行三份身份，拟MULTIMODAL-WORLD-MODELS/动作交接，不采actionconditioned模型或全部端到端加速。

两项必要原文SAVE后作者128必要、普通余14。B4B两处已真实SAVE/完整新增与双侧/本人note自读并送唯一actualPOST，未预I；当前有效49I/15NC。reader R56 PrivacyFlow与R58 LARC通过，现96必要Source；发现范围仍147/33。

## E5K：量化索引与 continual cut 的必要证据（待独核）

<a id="evidence-41822"></a>

- **41822 TVQ 5**：exact-v1 §3.2–5/4.1–4/6、AppB/C/D必要。可行codebook/index集合显式保原VQ表示，连续latent W→受约束最近index→dequantized Wq forward，backward用identity STE跨越几乎处处零导数；不是argmin真的可微、精确离散梯度或新kernel。Stage1以量化前缀input对原fullprecision block输出L1重构，Stage2仅continuous subset KL teacher FT；两stage不混“全模型index端到端更新”。Index schedule/ANN是额外训练质量/费用接口，QTIP每8/16/32步刷新近似而64崩，BasicVQ1→4有小退；不因类比gradaccum就批准等价。5家族2bit参数近似配对，部分PPL/QA反退（Llama2-70B TVQQuIP# QA70.2低原70.6；TVQQTIP70.3虽高原69.9但低同批BasicVQ71.2），不抄正文全配置均胜。QuIP#70B PPL与QA不同方向提示需下游核，不是单一PPL普遍无用。HellaSwag缺失时另四任务均值，不混五任务；无trainseedCI必要处ND。A10080GPUh为262/104/440而QTIP100，本文“100–400”与440不齐，优化更省不可全法同称；Stage1 scheduled表V100/A100硬件不同不并。ANN表99.9%与正文99.99%不齐，不采精确统一命中率；95%选择近似低开销不保证任意任务质量。训练latent/optimizer、search/reindex/Stage2/回归全费；原格式理论兼容已有kernel不代实际推理speed实测。只索引更新跨层重构与刷新频率质量失败界，拟INFER-TENSORRT-LLM。

<a id="evidence-41792"></a>

- **41792 CL partition 5**：exact-v1 §2.1–4/3/4与B1–6必要。核心把realizedstream、cut/access、learner累积state分开：训练不读cut时固定逐sample输出可不变而cut-indexed forgetting/transfer可变；boundary触发Fisher/teacher/head/replay则改变实际数据/学习轨迹，不可跨cut直接归方法。不是只重命名taxonomy，有限teacherstudent实验同权重trajectory/10k样本和totalsteps，5/10/50 cut改变保留曲线、反序反转/打乱去时序，支持protocol归因边界。Teacher10→32→32→2/student128层Adam10epochs/5initializations；测试仅finalstream每task200MSE，cuts同时改采样位置/暴露，不能说实际实验只是训练后改metric且训练sample逐项完全相同。Scope1D→3D同时改pathlength/pairdistance/driftrate，原文明确不隔离scope，不能宣称scope唯一因果/普遍规律。Benchmarkreview是构造说明检查、不是每benchmark全部实验复现；samebenchmark可不同抽取/顺序，checkpoint初始语料不可见条件保留。Interactivepolicy改变futurestream更非固定场景自动同经验；未知全pretrain不使所有研究无效，仅限制归因。HW/dtype/完整费ND，五seedSE不代基础LLM真实continual有效性；采用比较单位与metric/训练cut分责，拟PLATFORM-EVALUATION-SYSTEM/训练交接。

本批SAVE后作者130必要、普通余12。B4B尚待唯一actualPOST；不改冻结评分/发现。

## B4B续六项 actual owner 差额提案（待 sole reader）

- **41479 EvoMCP / TRAIN-DATA**：actual Ch27 515–534执行视频criterion随规则重算、02908合法初态/goldwrite及read负担、24899bridge必要性、23454题目rubric共生成/teacher身份链，Ch83 schema演化仍是连接权限；尚缺 instructiongoal、copied observable initialstate、verifier bindings 共同作为一个演化candidate，criteria/env变更须相应重绑，以及native teacher-pass后才export。拟Ch27 SF2606-02908完整第二段后/“合成跨工具任务时”SF2610-24899前≤2段+note；不采用同benchmark反复feedback为泛化证据，不迁skills/harness泛原则。
- **41378 AOD / AGENT-MULTI-AGENT**：actual Ch82 1238–1285 Equalbudget、Shadow、askexpert、递归委派及1398–1415 LEMON counterfactual图修改；已承请求/是否升级/消费者分责，但无固定request+prefix全teamstate后approve/deny配对、共未来request概率的continuation标签训练local通信gate；completedrecords-only内容可见性尚非当前receipt通则的具体消费者。拟Ch82 SF2602-22124完整段后/“递归委派把这个控制问题推进了一步”前≤2段+note；保partialobservability/有限标签噪声/SGC与K9反退及全部训练检索费用，不授global最优。
- **41296 auxprefs / 具体已有覆盖提案**：actual Ch33 110–120 SF2605-29190正确rollout内referenceNLL bonus及独立outcome真值、211–215 TTRV/CONCUR明确同组常数抵消、tinyaux标准化放大/ceiling主导与显式允许ceiling偏好分支；核心raw小奖励≠小更新/共识非正确已承。只新增UID/SC具体统计recipe与固定cohort小训练效果不强写；未声称现段完整复现论文。由reader核核心NC，不靠单caveat。
- **41453 ambiguous recovery / AGENT-WORKFLOW**：actual Ch81 930–944 effect未知不盲retry/receipt修复、1238–1253 residual obligations与旧证据失效、Ch72 1784–1801 plausibleworld-allworld证书已承一般保守恢复；缺对known finite transition/initialsupport连同inflight attempts未来tail各prefix的common safety check，与budget只截search不剪support、当前absence≠inflight取消的联动。拟Ch81 SF2609-15397完整两段后/“即使工具运行在本地”Qwen0.25.1前≤2段+note，保knownmodel/finite tail条件、修前反例/逻辑成本非真实服务，不授任意黑盒tool自动恢复。
- **41397 crosssurface / PLATFORM-SECURITY**：actual Ch72 1784–1811 worldsupport证书、2320–2396 trajectoryprovenance/permissiongraph/SMT/ToolFence当前值核授权，尚无entry→durablesink inventory与typednormalizer→stateindexed actualtransition refinement两证明义务分开、route票不可携带但IK贯穿重签、Indeterminate仍入admittedhistory的全admission不变量。拟Ch72 ToolFence SF2609-37196完整段/marker后与“从Host-local Sensor到独立基础设施安全面”前≤2段+note；A1–A9作为前提，不把有限sidecar当上游部署。
- **41301 subliminal / PLATFORM-SECURITY**：actual Ch72 1385–1409 Argon训练告警隔离、MI监测/修复/双端gap/被动transcript隐写，1569蒸馏token粒度；未承student自采carrier而judge只scalar score亦可迁偏好，reward差×起点update兼容性才是一阶诊断、滤teacher文本非隔绝训练channel。拟Ch72 SF-GOOGLE-GEMINI4-ARGON完整第二段后/“训练时保留reasoning与outcome的信息联系”SF2602-18297前≤2段+note；保Adam与一阶非同物、α0两cell/多数直接行为未established，不采payload/真实恶意意图。

上述5拟I/1拟NC均未写、不预决定；请求root精确窄位与reader actualowner。两已SAVE B4B不重Source/POST。

## E5L：rollout latent 与 routing credit（必要，待独核）

<a id="evidence-41273"></a>

- **41273 SPT-Flow 8**：exact-v1 §3.1–4/4.1–5及coreparagraph/Limitations、AppA架构/优化/arm差别/评价与G residualcontrol必要。只frozen视觉encoder/decoder+instruction、physicaltimeODE latent轨迹，非动作conditioned交互环境。Teacherforcing可从GT中间态获得continuation而不读trajectorylatent；rollout posterior pool四state-time、同ϵ自由积分匹配四readout，prior部署采样。Posterior specificity只mean跨轨迹变化不排其他统计信息；own/swapped固定初态goal但异轨迹latent可携task/scene/timing，1.05dB gap只trajectoryassociated消费，不证同条件mode选择/semanticcoverage。5000LIBERO轨迹100见过任务、4500/250dev/250test、三trainseedpopulationstd、30k matchedsteps不等NFE/GPUh；TF posterior单state+freshϵ与pool/sharedϵ、KL aggregation也变，未做pooledTF，reanchor系列才较干净支持shortcut，目标JVP梯度也与原release训练不同。Rolloutcontrol训ϵ0却eval未训prior，diversity.51不是严格deterministic，对latent增益不能代零ϵ对照。SPT best10升但meanPSNR/LPIPS弱control，final某seedbootstrapCI跨0；FVD50vs100generated与200real不等，187vs210同100仍不授modecoverage。中点specificity门.25非universal利用门，reanchor低于门仍有swapgap；B16→8两seedcollapse说明训练配置资格，KL/温度局部未解不说所有regularizer无效。4A100/A800、Euler8训练/RK4infer200NFE、151.1vs149.9ms只sameGPU50frames单sample，BoK需K积分、HW具体卡分配/precision/总费ND；未试unseen task/control，不授闭环控制收益。采用GT shortcut→latent消费诊断→free rollout监督分责，拟MULTIMODAL-WORLD-MODELS。

<a id="evidence-41143"></a>

- **41143 TalentRL 6**：exact-v1 §3/4/5全必要子段、A/C/D1–2。sharedpolicy先talent rationale+ID，再按talent guidance执行；retrieval先cosine20候选再加λ.3关联bonus选5，是softprior不硬skillfilter。SFT每task每talent对no-prior重复，选最高positive mean且正常/合法/positiveutility一轨迹，混原rows不固定比例；这同时改guidance/retrieval/数据，不是纯route标签唯一因果。RL anchor/no-skill/k2/no-prior三差deadzone.1、等权×2/clip2只给anchor routingtokens；execution GRPO仅anchor+ordinary排controls，input/controltokens无surrogateadvantage但KL/归一分母仍需分别核，不将零A当完全无计算。Control不是原episodicadvantage无偏估计，same任务/有限重复不自动真实因果或matchedrandomness，技能库还随训练演化。Search7三backbone/200step64task8rollout/4turn，TalentRL从增强SFT而baseline原SFT，主表差不能唯一归routingcredit；单hop Qwen低SkillRL/部分multi任务退、WebShop79.6低Skill1 82.9，ALF139/140是validseen而另unseen134人群不混。Interactivepublished baseline非protocolmatched复现；GPT5.5数据/进一步SFT/额外controlrollout全付费，HW/precision/总tokens/cost、trainseedCI必要处ND。learnedtalent分布与task语义相合不证解释忠实；invalidroute回no-talent非权限安全gate。只route/execution tokencredit和skillvisibility不同干预消费者，拟TRAIN-GRPO/Agentmemory交接。

本批SAVE作者132必要、普通余10；reader R59 B4B两actualPOST通过/释放，现51I/15NC、96Source。新五owner条件lease已获root，只待sole actualgap，不重复PRE。

## E5M：精度传播与 context reuse（必要，待独核）

<a id="evidence-41074"></a>

- **41074 SR scaling 7**：exact-v1 §2/3.1–3/4.1–5/5/6、C1 admissibility/C4二阶反馈证明/F5必要。Gaussian powerlaw随机features固定S、d≈cM、1<b<a、正labelnoise、freshonlineGaussian样本、fw/bw两份feature坐标独立unbiasedSR、unbounded exponent、其余精确及exactprediction是理论前提；不是Adam/FP8完整LLM。确定schedule先于随机draws，ηg1<c0、τ∗≤τ≤M^a、η/B小且Γstab/Γconv≤κ限制早误差放大晚variance；C4非负causal covariance反馈比较，不只零均值就消风险。Sameerror在averagediterates中相关要pairwisefuture响应，last/avg使fw-vs-bw与高precision早晚顺序可反转；两处同时round还有同/跨step interaction，单处结论不可任意混合。固定width/timeSR不降低expectedrisk，低精度可买更宽/更久才有totalrisk取舍；formal compute cost线性mantissabits+固定exponentcharge不是硬件实测，优化exponent只asymptotic且last/avg不同。Constantη充分admissibility含ρqfwqbwτ/M≤κ；fixedbit不必riskfloor但不总保持exactrate，相应logM bits仅受限比例精度保证，不给普遍最低训练bit。实验部分τ越theorembound，不能拿曲线较优反证理论或验证全部scaling；八regressionproblems下precision-awareLR反而略高risk。六层30M/200MFineWeb BF16/FP32混算、3seed，MLP FP32/16seed；共享activation改变SR相关性/meanupdate超理论，一bitMLP好而Transformer坏，two-bit shared比较不显著；combined又改变参数覆盖不唯一location因果。Testoff仅禁实验SR不撤已存权重量化/BF16，teston额外误差不混训练结论。HW/真实speedup/总费ND；采用outputrule×roundinglocation×causalpropagation资格，不照完整schedule或无噪训练通则，拟TRAIN-PRETRAINING。

<a id="evidence-41041"></a>

- **41041 continual worldmodels 5**：exact-v1 §2/3/4、A/C环境/训练/评价与D1/D2各diagnostic必要。贡献不是CMDP重命名，而是同behaviorrules的translation-only对照显式暴露representation依赖reuse失效；无新continual算法。FourRooms deterministic/room13、globalposition固定[-26,130]归一+clip、direction、四相对obstacledist三个输入；distance先验消translation是optimisticreference非自动学得不变。训练仅room00六seed100ksteps/fixedhorizon3，eval全冻；原四room位置+layout同时变，D1同layout移26/39grid才较净隔离translation，layout新obstacle不在position输入属未观测几何，不把所有误差当遗忘。各state/action/4dir one-stepMSE对各run训练平均做log10ratio，Dyna在obs/TD-MPC在latent不可rawMSE横比，训练heatmap不必每格0。TD-MPCcontextprobe80/20四room是事后decodability，不是OODtransfer；direction/localposition只room00fit后refit全room00并外推，CKA只matchedvalidlocalstate，低probe分不证信息消失/不可非线性读。Distance更稳/combined中间支持表示资格，未验下游return、behaviorchange、continualadapt或DreamerV3；scope/reuse/adaptation/acquisition是框架非三个已跑实验。HW/dtype/fullcostND，六seedCI只有限环境；采用behavior共享≠observation/latent可复用，拟MULTIMODAL-WORLD-MODELS。

本批SAVE作者134必要、普通余8，已成Source/POST复用，未关闭任何普通为hold。

## E5N：finite-window 与 imagination bootstrap（必要，待独核）

<a id="evidence-41038"></a>

- **41038 non-Markov Transformer 5**：exact-v1 §2/2.1/2.2.3/3.4–5/4.1.1–3/4.2/5.1–3/6.1–2.3/7必要。有限latentalphabet、compactobs、memorylesschannel、density正minorization/Lipschitz与cellpositivemass条件下，fullhistory→Mwindow→obsquantization→finiteTransformer/readout lifting分开误差；stationaryergodic只entropy-gap无通用速率，N阶Markov在Dobrushin复合α<1才几何memorybound，α≥1不证明必须无限窗。Observability/filterstable各prior与continuity替代条件只给迭代极限，不等有限M/普通语料预测的实用保证。Architecture是M个gatherlayers+window枚举ReLUinterp，R(s)^M规模/大norm与softattentiontemperature不能略；quantizedstate/action/probabilityMDP用exactbackwardDP近全局最优，不是SGD能找到/通用训练算法。Theorem27采样下限随(qminμmin)^−M增长且test轨迹独立，架构训练项也带R(s)^(3M)；极限顺序不互换成有限生产资源结果，不搬插值target/logits未闭的完整recipe。Numerics三状态36mixingtrial×3/每集98，纯deterministic α高亦loss最低是直接反侧，quadrant/outlier后均值只关联非mixing唯一因果；quantization粗网格非单调、loss/statecount归一不授同难度，90h/75h未给实际HW/dtype/完整预算。只finitecontext预算与源稳定性/表示/优化四层条件，拟MODEL-LONG-CONTEXT，不宣称非Markov自然LLM有限窗必充分。

<a id="evidence-41022"></a>

- **41022 density bootstrap 7**：exact-v1 §3.3–6/4/5.1–7/6/7.1–6/8.1–5/9.1–6及AppB–D/实现计算范围必要；5.7最初输出被截的算法仅未采用逐行recipe，核心return/gradient/成本已完整。Replayposterior Gaussian-smoothed score+displacementfield仅辅助diagnostic，RSSM自己随机转移不沿该field积分；累计clippednegativedivergence锚0不是绝对density/路径likelihood/uncertainty，也不能由ϵdrift符号发明finiteKL或Euler正确性。Gates只替后续return为criticbootstrap并survivalweight actor/critic，incomingreward+boundaryvalue保留；warmup/min2/soft累计乘积、gH无实效、fullBH分母使选择同时缩update，hardzero不入returnscale而soft全部入，非纯horizon反事实。所有14transition先生成，不能声称省RSSM rollout；辅助featuredetach但共享optimizer/clip仍变，trace需scoreinput导数而不是detach后查Jacobian。**不采用AppB variance单调保证**：作者递推第一项conditional-mean variance本身随gate变，不能只比较第二项系数；作者侧定点反例固定critic V(X)=X、X=±1、r=0/d=1、下游return0，g0 target=X方差1、g1在λ=.95时target=.05X方差.0025，独立下游噪声亦成立。理论Theorem2函数value误差不直接控制导数、clipping未显式另界及连续/离散pathgap问题也不据作density证书；采用经验接口不采用这些定理背书。四DMCproprio/AtariPong、10trainseed/SD非均值CI、500kenvsteps/400kframes与decisionrepeat分开；fixedCheetah6保aux而Walker5禁aux不等同选择因果，cutoffoff本身提高且Walker末期接近。无driftonly/scalecontrol，不唯一归score；Pong终点排名有正文/表2冲突：§8.1/9.1 prose称vanilla稍高，但Table2 late为Vanilla20.0±1.05、Hard20.5±.53、Soft20.8±.63，不据此确定终点排名，soft/hard任务排名反转、seed0threshold最佳不通用。2–7%含logging/evalobservedruntime非matchedmechanismwallclock，HW/dtype/全部费ND。只学得表示下proxy→return边界/critic偏差置换与真实成本的机制，拟MULTIMODAL-WORLD-MODELS，不授保证降variance/单调policy improvement。

本批SAVE作者136必要、普通余6；所有分数/准入保持，新增理论不采边界仅收窄采用命题，送reader定点核。

## E5O：measurement continuation 与 few-step policy geometry（必要，待独核）

<a id="evidence-42036"></a>

- **42036 noisy generative 7**：exact-v1 §2.1–2/3/4.1/5、D3/E1–2/H1–2必要，G3正起点/有限终点片段；不采医学/雷达科学应用。已知measurementlaw/信息level、conditionalpixelindependence下，由无信息向更高information生成：drift/jumprate用所需posteriorfunctions，不是所有noise一律predictcleanmean。两条件独立noisyviews（或特定law可split的低information对）给N2N目标，only≤ain监督；高于ain需modelpathconsistency。五law共densityratio需正性/regularity/reference-semigroup条件，实际独立outputs不强制该表示；四jump law可用directprediction Grönwall/Osgood uniqueness，必须boundedrate/reachableset、NB全部geometricmoments、Gamma boundedpositiveX/尾衰减+stateLipschitz，非无条件loss小即还原clean。D3 backwarddegradation injective+共ratio给jointlaw的证明与E1 exactinitial/pointwiseintegratedequation分开；从ain-start一致推出任意高level还需injectivetransition，Gaussian需every-startlevel，不搬jump单起点给Gaussian。小平均loss不界uniformresidual，stabilityconstant随d/continuation指数恶化，未有通用停点。Finitelevel noisy normalizedstate不等clean，posterior mean另shrinkvariance。CIFAR60M/1800+200epochs/B128/两seed、50ksamples FID对cleantrain，views每epoch重抽非单次已采noisytrain，真实HW/dtype/全费ND。四lawsampler250/1000/2500等步数不同，表stop是后验mean而部分continued是state/其他mean，不并公平采样净速。NoConsistency同200refine作对照，但高binomial180 continued11.65坏于stop9.41；FIDseedspread不含重采.143变动。NB只66moments、binomial不强制禁reachableedge、Gamma入口独立pixel错真实joint/正起点且uniform条件未验，不能签实验满足唯一性定理。只measurementlaw→posteriorfunction→超监督level continuation的资格与必要反侧，拟MULTIMODAL-GENERATIVE-PARADIGMS。

<a id="evidence-41949"></a>

- **41949 Geo-FSRL 7**：exact-v1 §2.2/3.1–4/4.1–2/6、A3.1–2/A4/B1–2/C必要。固定state/t,s与同一非零velocityoutput更新，在isotropicGaussian、同candidate old/new covariance不变、α²+β²=s²/α>0/0≤β<s族中，KL=G²||Δv||²/2；求导给唯一β*=s²(1−t)/(t(1−s))，是已知SDE-DPM-Solver++transition对应新的限定selectioncriterion，不称新sampler或最大噪声。G随fixedtargetspan升，s0deterministic末步排RL，oraclecoefpreservation不是learnedmarginal自动正确。1/G与1/G²只匹配显式score/referencecurvature，不改变sampling/ratio/advantage/Jacobian/optimizer；实际更新不固定Δv，最小KL不直接给训练梯度SNR、activeclip或reward更好。dimensionmean logdensity所成r^(1/D)不是归一jointpolicy密度，不授原GRPO精确policygradient；clip-window概率最小另需thresholdcondition/oldcandidate人口，不能拿rewardcurve代实测clip频率。每batch只一个cycled非末transition随机，其余detEuler，recordedaction无backprop-throughrollout；infer原4stepdet solver。QwenImage20B4step720²/4kupdates、Wan1.3B4step81frames832×480/2k、AdamW/G8/seed42/256heldoutprompts，HW/dtype/fullcostND；同fixedvalidrewards全部也是训练optimized，非独立humanoutcome。20pairedimages×5raters54/58%votes是共享image/raters描述而非100独立显著test；image无weight时Geo反低.08、matched后高.15，是系数+各自weight合件非固定numericalweights的独因；videoCPS .3选更geometryseparation、未测.7实际quality不能称最佳CPS普遍败。训练/采样/评估/搜索cgeo与全部费用保留，不称fewstep先验免费。采用stochastictransition与lossscale两个独立设计对象，拟MULTIMODAL-GENERATIVE-PARADIGMS。

本批SAVE作者138必要、普通余4；B4B续五SAVE/完整自读已交sole一次POST，51I/16NC为既成有效值，Source101。

## E5P：trace detector与偏好可靠性（必要，待独核）

<a id="evidence-41803"></a>

- **41803 detector audit 8**：exact-v1 III-A–E/IV/V-A–F/VI-A–C/VII-A–C/VIII必要。Posthoc finishedtrace audit/analystalert，不测执行前阻断；AgentDrift12536 synthetic/quantizedLlama70B、五domain工具全disjoint；AgentDojo P0只≥2calls的2294compromised/392benign，4987失败attack另人口，81.3%positive同gpt4o/101DoS按usertask失败label，与Drift attackedlabels不同。R1同world vswd/taskholdout不降不等OOD稳，R3domain+工具同时变；同R1随机mask工具名更干净显示coverage降低时LRcombined/GRU排名反转，allunknown input未训/scalerconstantoffset/GRUembedding衰减有具体模型路径，dropout补训练减失效但不签通用OOD修复。Domainheldout反转须同domainR1dm两端Holm过，GRUvsC方向是探索；AgentDojo suiteheldout未稳定复现，不泛化所有trace。Threshold另对象：SE无untrainedinput仍logitshift失效，unlabeledalert-budget重校不恢复ranking/recall，80%trainingpositive门非80%testrecall。Precision用classconditionalrates与π1–10%重算非真实traffic估计，negativehardmix LRprecision .117/.076/.039差三倍；0.1%是池下外推，zeroFPR有上界而非零风险。SurfaceTFIDF/lengthcue可分不证明releasedmonitor实际吃shortcut，padding只测scores未验攻击仍成功。跨benchmarknear.5要pairedwithintargetcontrol，LRB本身弱/ LRC边缘依人口，不能全部称transferfailure，多个shift不识别唯一原因。ReleasedAlignmentCheck无PromptGuard/事后chosenbackbones非LlamaFirewall部署，MON-L4bit/T0与MON-Asonnetnative语义/gradedscore不同；MON-A P0precisionCI可>.5违反预设而非全法总falsealerts已证。117suite/UTcluster bootstrap/2krep/Holm/GRU3fit、monitor部分prospective/hash内部非外注册，其余大多posthoc rerun；sameseed分数不是全模型/数据不确定性，HW/全costND。只toolcoverage缺输入、ranking/threshold/negativepopulation与episodeauthority分验，拟PLATFORM-EVALUATION-SYSTEM/安全sensor交接，不采攻击payload。

<a id="evidence-41588"></a>

- **41588 RW-DPO 8**：exact-v1 §4/5/6.1–3/7.1–2必要、C两lemma/Th3c scope/relative-error条件、8.2及全部核心/H训练实现与表8–11必要；不采未完整8.1模拟细数字。逐pairflipmixture w p+(1−w)p−，w.5无信号/<.5可反向；MCP惩罚−logw使稀疏偏离1、finitecost至0。LLA标量majorant闭式weightstep不是label真值；MAD只scale不center保disagreement符号，θ仍rawmargin；因此standardizedweight迭代不直接宣称全原objective全局下降。理论knownθ单binaryBayeserror=(1−|g|)/2、boundedmargin不可逐项可靠恢复；endpoints独立+logn margin足exact只是oracle信息条件。可行一致性另需fixedp iidbounded有densitydesign、κ/logn→∞、signidentifiesdirection/nearboundarymass、shrinkingcut、初始directionconsistent/θrefit达到限定loss或globalopt，Lemma5 clearcut分离+Lemma6 refit组合不证明LLM。Th2 fixedK界随pass反增不授更多pass更好，Th3c另弱条件与全detectable在常规margin密度下高概率失败；featuredependent少数flip可使initialDPO错方向，scale不能一般一致，closecall真假本来不可识别。Interior w任意单观测无consistency，有限LMgradeddownweight不等检测出自然假标签。LMQwen1.5B LoRA16/B64/β.01/19852UF/ρ0–.3随机flips/三seed，首7%43/621updates DPO非完整initialfit，runningpast2000MAD/batchweightonceepoch并在当前margin收敛，是理论不涵的stochasticvariant。c .85从rho.2 seed0devloss选，后加1.25候选知情；samebudget2epoch/2000greedy Skyworkjudge winrate对cleanDPO非human真，54.1≈PLC54.0不称显著更强，cleanpreferenceaccuracy反退/flagprecision.24–.50/11–13%clean被flag，1epoch高noise也劣PLC。翻转mask仅evaluation、c/rDPO获trueρ仍不同目标不归oracle必优；3090约5.4h/4090约3.2h不同比硬件净速，dtype/全评估/调参费用ND。采用flip-mixture、attenuation/reversal与identifiability前提，拟TRAIN-DPO，不签通用自动清洗或self-confirming label真值。

本批SAVE作者140必要、普通余2；保持147/33及原评分，已成层不重。

## E5Q：model profile与coupling resolution（必要，待独核）

<a id="evidence-41375"></a>

- **41375 BULLPEN 5**：exact-v1 §3.1–6/4/5.1–4/6、B protocol/collection/budget与F/G关键反侧必要。Correctnessbits、正确相对群均加权questiontext、answer-BGE各channel不同目标，multi-block PLS保相关方向不是新语言能力或provenance认证。260openweights中104答全31286、余156仅1181子集，commonpool900/原pool24118、dev/eval分开；不是全部260都有24118实答。严格publisher-grouped5fold×3seed每fold重fitencoder并新modelplacement，仍不隔绝共享basemodellineage；fastencoder见全models/headoutfold只用于wholepoolbudget/tSNE，不能把400保91%当strictnewpublisher外推。400/24118约1.66%问题数，正文1.3%可能混全probe分母；无完整token/HW实测不照为端到端inference1.3%。Answerown-vsswap/familyshuffle使答案channel真实来源可核，fusedswap仍高PCA，不能把全部fusiongain归owntext；G 0/31任务同时过joint>best single及>shuffle多重门，不声称存在已证双通道互补synergy，correlatedtasks下BH/bootstrap仍乐观。新行为/风格任务text强，competence最佳IRT与humanpref单leaderboard可同样好，不授fusion全轴最优/“保全部bit信息”。Refusal/hedging词匹配非安全/内心不确定；family/license来自HFmetadata非生成模型归属真值，basename匹配可错。Reasoning模型sampleT.6/top-p.95/k20/12k vs其他greedy3k，generationstyle/参数混杂不可独因；BGE唯一encoder，closedAPI/multiturn未验。IRT选题/模型采集/文本embedding/所有heads/调参及服务费用保留，HW/dtype/fullcostND。只behavior/competence不同channel与transductive/strictprofile资格，拟PLATFORM-EVALUATION-SYSTEM。

<a id="evidence-41269"></a>

- **41269 ReCouple 7**：exact-v1 §3.1–3/4.1–3/5、AppB核心几何/最佳候选反侧、D3fixedblock与D4spatialproof、E2全部必要/ E3分项/E4必要。随机projection共同rankblock、块内ambientLSA、bestR/identity候选保permutation；B1对应finiteSWGGplan而非普通slicedW距离，BN empiricalOT，仅alignednestedblocks增B才cost不增，投影单proposal未必胜randomblock；Rsearch需真实geometry下tail好，CIFAR R4→32相同hash已经饱和。M sourcepool×capacityM不改变targetmarginal，BN+M∞/absolutelycontinuousfinite2ndmoment才SDOT；fixedB<N只收敛blockconstrainedSDOT，D3rankboundary→W2→uniqueblockcost/coupling已核，不把更多source采样当消除几何限制。Straightcharacteristics不代表平滑Eulerianfield：D4 cell内−I/(1−t)，adjacentdistincttarget需globalLip至少max(1/t,1/(1−t))，依SDOTmap/相邻cell/精确分支，非所有learnedflow普遍下界。Finiteσ扰动velocity差正则需smoothness才近Jacobian，λ退0后原CFM目标，不改pairbank、不保证最终学到OT。CIFAR50kupdates/B128/3trainseed共享preparedcoupling、50kEMA FID同sample seed，M↑低NFE反退/高NFE好，couplingcost仅小改不代下游；++ NFE1/2仍远弱teacherreflow/distill，teacher≥100NFE造targets另预算非同teacherfree公平比较。固定Mplan改变正则有更净neuralrealization控制但训练成本也变；单GH200 prep30.53 vsglobal542.46是准备17.8x不是全训练/推理，M10 prep477.49/++优化171.85min、评价/pretrain排，teacherprep历史四并GPUwall不做归一比较。ImageNetCFG4/Euler50k/四GPU，checkpoint按NFE5valid选2k/3k/6k不同步数，NFE1/2 SDFM更优、不当全步等budget与普遍速度优势。HW其余型号/dtype/fullstorage/candidateconstruct费用必要处ND。只几何B、sourceM、neuralregularity与数值NFE不同resolution，拟MULTIMODAL-GENERATIVE-PARADIGMS。

作者142项必要核心/评价/直接反侧至此均已SAVE并逐批自读，另5低分关闭；冻结147K/33N不变。普通尚未完成的是剩余独立Source及各项actualowner/具体Books决定、必要窄写/POST与日级V3/引用/diff/DAY/FINAL，不以作者读毕预签完成。

## B4C：八项 actual owner 比较（提案，待 reader）

- **41169 ImplicitHop / NC提案**：actual Ch66 472–505，SF2510-24427成对原/合成知识世界下closedbook/检索/golddoc消费者与representation非等价；SF2604-12176关系arity/inputlength/输出合同与DeepRD lookahead分账。已合承单跳事实可得≠组合成功、信息入参/输出任务不可互换的核心，不为见过graph/模型特定hop分数再强写，不声称完整memoryfilterrecipe。
- **41124 SearchBeyondMemory / NC提案**：actual Ch78 670–683 necessity随model与nontool能力改变、916–938本日Blind两段与sensor资格，已承能查直问≠隐式触发、搜索trace/更长reasoning不唯一导致正确、实际人口/输出合同需分开。与Ch66 472–480表面cue/未来知识与负控不等消除泄漏合承本篇搜索产品协议/temporalcue不能升内在自知排名的核心；不复述五产品分数，不把study工具实现瑕疵当新安全机制。
- **41112 HiF4Calib / NC提案**：actual Ch49 1340–1364，HiFloat SF2602-12635明确W/A/K/V角色、sharedscale层级/metadata及不是全模型一“4bit”，2601-19026/2610-26083 scale范围与算子联合成本；1916–1941 2509-23202/SchurReplay明确目标格式grid/scale/列顺序、校准曲率与实际轨迹、export/kernel资格。合承格式特定校准/metadata/weight-only vsWA与仿真不授native速度核心，现证据不支持更完整HiAutoRound Eq11/13 recipe；不靠主题NC，交reader核。
- **41165 TARGRS / 最小I提案**：actual Ch72 688–709现有riskhead采样hook、持续hidden、KV/空间gate、noisylatent energy各consumer已承proxy非安全，但缺 dense tokenrisk仅作条件采样selector、先coarse产生合格candidate再fine收紧扰动、全无合格仍minimum-return的明确fallback接口。拟Ch72 SF2604-09405完整第二段后/“在参数这一 substrate 内”MeGU2602-17088前≤2段+note，仅防御用途，不采有害direction/payload、最优安全或全模态保证。
- **41149 CPA / 最小I提案**：actual Ch66 1038–1074 judge/rubric粒度/criterion解释与独立校准已承，但没有samequery/criterion下经双order label-flip audit的正反样本共同训pointwisejudge、部署仍单answer的训练/部署消费者。拟Ch66 2603-25133单paragraph后/“Rubric的层级还要区分组织与执行用途”ARTS2610-13375前≤2段+note；只pair构造/label资格，不把Conjecture的smallgradient/equalH当已证，joint额外work与人工真值边界保。
- **41129 PCP / 最小I提案**：actual Ch79 320–336澄清/目标协商与Pneuma、Ch78 necessity/ask-user边界已承独立缺需求处理，但缺共享稀缺human availability下多个task的search/ask/continue组合、某任务问时机受别task待答与独立work影响，task-localindex可反转。拟Ch79 Pneuma2603-10747完整第二段后/predicate-first2601-09446前≤2段+note；knownp/α、正确search/human、周期时序及pair-resolution≤2不等近似coordinate全模型界紧邻。
- **41114 PACE / 最小I提案**：actual Ch66 356–374 wrongproxy一般原则/几何scorer与1560–1568 fixedpoollabelallocation只承聚合均值估计，未有fixedpool positive rawscore tilt下“同初始alignment可不同局部gain曲率”，A√d+Bd的B含mixedthird+skew、重复rating估curve与局部window/真实policyratio资格。拟Ch66“如果目标没有被写清楚”整paragraph后/“距离度量还依赖参考embedding”前≤2段+note；不采用vertex最优、bandcoverage或把DPO finitepool silver诊断当真实human改进。
- **41089 CIRCE / 最小I提案**：actual Ch66 70–94 adaptive出题与constructed-human-difficulty、formalconstraint与modelprotocol难度已承；但缺无answer时由声明query/variables/factors/constraints提取图，经确定compiler+统计/graphencoder预测**给定model/protocol**成功率的结构sensor，以及符号图语义与概率校准分验。拟Ch66 SF2605-15393完整段后/“若声明要比较模型与人类的一般能力”前≤2段+note，不授图编译是语义证书/SSL独因/真实budget净收益。

本批5拟I/3拟NC，不预判；除既成56I/16NC外70项Books仍普通。source早已有效，无新PRE/Methods。

## B4D：C4五项 actual owner（待 reader，非新证据）

- **41025 ReplayRCA / NC提案**：actual Ch80 72–84 SF2610-38610已完整承同一failure state、冻结candidate、该executor原action placebo与repair相减、后续独立续跑/crossfit、不用强judge跨executor排名；231–276 earliest可修偏离与有界rootcause、frozentrace不能恢复未记录state。拟采用的placebo-corrected repair≠历史唯一rootcause已具体覆盖，不因新k5/Autopsy-vslive人口再写，不声称38610覆盖本篇全benchmark。
- **40798 SafeWebWorld / NC提案**：actual Ch25 110–123可读地图不认证导航/latent局部响应不签planning、Ch66 507–512 SF2605-13322明确probe可读≠生成消费/配对方向改变≠正确、Ch72 1784–1811 plausibleworld/全部world-safetypredicate独立authorizer。合承本篇“score可恢复/未来plausible≠授权反事实正确”核心，不将线性probe存在本身当新长期机制，也不抄有限14.8/8.89分数；不声称既有完整LAR训练。
- **40939 opening / 最小I提案**：actual Ch72 1340–1375四层controllability/monitorability/faithfulness/outcome与训练/人口资格已承，缺固定savedprefix下instruction虽增加compliantmass但开头分布强约束、prefix/只首token干预恢复addition/style却不等suppression的时间局部边界。拟Ch72“Proxy grader 的关键词…”所在完整paragraph后/“比较两代模型的 monitor score 时”前≤2段+note，仅防御评估不导出隐瞒内容，不把控制效果称故意规避。
- **40946 monitor noticing / 最小I提案**：actual Ch72 runtimefingerprint449–459、CoT1340–1408已承环境标识/监测权限/被动trace与行为不同，缺**monitor本身改变environment反馈/可观察时延**，所以worker可把oversight当推断对象的反作用；最高自述而非稳定belief、人工5min/noinfra-null/未测真实规避紧邻。拟Ch72 Astra systemcard完整paragraph后/“稳定 conversation identity 可以关联同一轨迹”SF2605-31593前≤2段+note；不复制有害goal/规避策略，不签已自然识别或安全泄露率。
- **40758 CLR / 最小I提案**：actual Ch77 130–143 StorageXTuner待验证hypothesis→晋升、258–268规范/utility与经验holdout，Ch66 503 rule-generation外部program/leaveout均已承不能由proxy签理解，但缺“practice可由例外表得分→反馈是否足以识别named hypothesis class→未见member反例”的三份检验。拟Ch77 StorageXTuner SF2510-25017完整第二段后/“一次语义更新可以写成”前≤2段+note；known/hidden/learnable/solvable筛选人口、classhint非procedure、rewardgate不开与方法/模型反转边界保，不把泛化条件当普遍memory失败。

本批3拟I/2拟NC，仅向root申请三具体窄位，等sole actualgap后SAVE/唯一POST；所有原Source有效。

## B4E：C4五项 actual owner（待 reader）

- **41056 robustmemory / NC提案**：actual Ch77 120–143 typed append/revise/defer与supersessionhistory、63–65有效visitinterval/过去查询、226–241 SF2610-29671 bank可答与retrieval失败分开/同bank/必要evidence gate；Ch72 2129–2165来源/receipt、sleeper写入provenance权限有效期和当前principal。已合承accept-authoritativechange/reject-untrustedwrite、bank/read/answer三资格与完整必要evidence≠答对，selfreportedowner不自授权限。并非已覆盖本篇ECA recipe，亦不把impersonation反退藏成全部鲁棒；拟具体NC，不强I。
- **41039 routing / NC提案**：actual Ch72 731–745 observationcontract不同/恢复候选不等历史、SF2602-04105 expertselectiontrace是内部观察权限/非普通文字API/同familydecoder，member确认另由534起成员可识别性处理；Ch21 router与expert/hiddenconsumer层分责。拟采用内部routing可见性、冻结router不冻hidden输入、domainutilization相似不证训练成员已被这些正文核心承载，四model/corpus特定方向不新增通用机制；不声称存在无权remote trace实现或全指标同等验证。
- **41401 SealCall / 最小I提案**：actual Ch72 324–341 confidentialrealm+attestedchannel/不保可信I/O，隐私659–745完整observablecontract，Ch78已有具体proposal授权。尚无trusted representation/decryptingcontroller、semi-honest encryptednumeric auditor、effectbinding三域接口与保密不等计算完整性（controller又可从每reference score逆探库）边界。拟Ch72 AgenTEE SF2604-18231完整段后/“一旦 threat model 已允许攻击者取得服务器上的明文权重”SF2601-01296前≤2段+note；不采rawpayload/claim双向隐私或安全放行。
- **41130 TetraState / 最小I提案**：actual Ch66 5014–5031 runtime/environmentidentity、TraceTrial-Bench双score sheet/缺陷authority，已承harness不等model，但缺**同SUT有序configs的逐item verdict向量→配对配置内regression/transitions→完整决策率分母**，modal汇总与四状态标签可丢失配置位置。拟Ch66 SF2610-32285完整段+marker后/`semantic-body-binding:SF-2026-ARXIV-2605-07769:start`前≤2段+note，不称summary完备/所有config语义保留或prospectivefault诊断。
- **41014 score seeking / 最小I提案**：actual Ch72 1498–1517 explicit真实pairedtrace/evalawareness、Ch66 5954–5970 test不可见与evaluator冻结/attempt≠intent、Ch31 proxyreward/hacking知识已有，但缺固定可读grader条件下独立改变**分数数值/哪个grader被声明operative/执行角色**的行为测量，不能从conditional scorecue反推terminalmotivation或真实livecollusion。拟Ch66 HarnessOptimization SF2608-06301完整段后/“当 Agent 还能修改 ML 训练与评价 workspace”前≤2段+note；只防御测量对象，不导出grader攻击、作弊或监测规避实现。

本批3拟I/2拟NC，原Source均有效。需writer开写前sole actualowner与root窄位协调，不预决定。

## B4C SAVE 与实际自读

R68五actualgap及三NC有效，root既授五双锚后实际保存：Ch72 41165、Ch66 41089/41114/41149、Ch79 41129，均恰两段+本人note，未动旧文。作者逐项完整读回新增/完整直接两侧/本人note，proxy与authority、局部理论/实际训练及全费用边界保全；待sole reader一次actualPOST，不预I。41169/41124/41112具体NC同步README；R70 ReplayRCA41025具体NC同步，SafeWeb40798原NC撤回只恢复permission-matched实际核心覆盖，不重Source。余三B4D gap已独核/root窄位有效，普通待写。

## B4D 三处实际 SAVE 与自读

R70 actualowner三gap与root原双锚有效后，实际保存Ch72 40939/40946、Ch77 40758各两段+本人note；未改旧文。作者完整读回三个新增、完整直接双侧和本人note，保启动控制/后段内容与真实规避分责、monitor反作用的人工延迟/null/最高自述边界，以及practice/class识别/未见member三检验与方法反转；待sole reader一次actualPOST，不预整合通过。SafeWeb40798只待定点permission-matched actualowner，原Source不重。

## SafeWeb40798 NC撤回后的定点 owner 差额

按R70只补actualowner：Ch66 DESBench2605-13172完整段（authority/合法动作集合变化改变被测protocol，不是固定scene/goal/action的permission反事实判别）；Ch72 GAAP136–140的permission/disclosurelog（运行信息流，不是预测测量）与all-worldcommit完整定义；Ch25 107–129的map/Jacobian/LeWM方向、gain和闭环分验。均未承本篇**固定scene/goal/action，仅改变permission，分别核未来安全/同目标可行性的逐条件判别**，原NC明确撤回，保留Source/R44有效。拟最小I归MULTIMODAL-WORLD-MODELS：Ch25 LeWM2610-31716完整第二段及其marker后/“World Model 的预测 channel 还必须声明信息如何到达各个 consumer”前，最多两段+本人note。只测量合同与score恢复不等授权反事实正确；不采LAR完整recipe/真实执行安全或payload，待root窄lease与sole actualgap。

R72实际gap与root原窄lease通过后，作者实际SAVE Ch25恰两段+本人note，完整自读新增、完整LeWM前肩/consumer后肩/本人note，限定不变；scoped diffcheck通过后送唯一actualPOST，不预通过。B4C R72五actualPOST有效并释放，累计61I/20NC，E5F三Source R71使116必要Source有效；其他已成层不重。

## B4F：C4末五 actual owner 比较（待 reader）

- **40998 Steering vectors / 最小I提案 TRAIN-SFT**：actual Ch29 116–146 HyperRepair/rolloutfeature/code-latent接口、189–201 ProCon/配对子空间/MLP与Attention一致性完整正文已读；它们分别约束参照或参数修复，未承**训练时由greedy自产答案与full-reference teacherforcing表示差构造方向，训练forward临时加/插值、部署移除hook**。拟Ch29 SF2603-09205完整第二段后/“配对一致性还可以选择不同的内部读出”2606-05817前≤2段+note，仅训练/部署干预分责与reference特权，不搬GRPO副线/严格occupancy校正或风格卸载因果。
- **40945 DLC / 最小I提案 TRAIN-GRPO**：actual Ch33 2248–2330数值identity/FairCast/ScaleRLT/物化layout/DC-GRPO/裁剪校准、3284–3310viewratio与3484–3495公共centering完整适用正文已读。现有数值差异测量与center原则未承**sampler q→trainer数值下oldp→currentp分lag/numerics，只clip lag并对同clippedscore按q居中**的三概率接口；尾部比例/clip-inactive条件及prefix/continuation剩余项不能省。拟Ch33 SF2606-08779完整段后/2609-22870 semantic-body-binding:start前≤2段+note，不授完整无偏/通用稳定/加速。
- **40757 AutoHebb / 最小I提案 MODEL-LONG-CONTEXT**：actual Ch22 916–940在线KV回归/NTP21803/AHN/fastweightsconsolidation与CRAM完整正文已读。均未承**fixed+plastic主网、独立control读hidden+已得correct反馈生成scalar gate，pre×post×gate局部写、外层BPTT另训**的双时间学习接口，或关联/结果两plastic层分工。拟Ch22 SF2606-21803完整段后/“历史写入还可以由预先训练的递归模块完成”AHN2510-07318前≤2段+note；理想可分/步长/重复支持与finite TI/TE反侧紧邻，不授免gradient或Transformer接入。
- **40716 ModuleShadow / 最小I提案 PLATFORM-SECURITY**：actual Ch72 1898–1908工具graph/AgentSentinel、2214–2249selfstate/harness/SPI写-装-触发完整正文已读。现有pre-exec/loaded/activated分层未承**外部文件历史+command时点证明实际执行，终态marker删除/覆盖或同路径report均可能误判**，也未承文本识别威胁≠执行阻断的直接对照。拟Ch72 AgentSentinel2509-07764完整段及marker后/“固定执行图适合流程已知的任务”AgentGuardian2601-10440前≤2段+note，只benign-marker审计与证据权，不提供shadow payload/路径实现；不归安全措施非随机配置为因果。
- **40714 PrivacyFlow / 最小I提案 PLATFORM-SECURITY**：actual Ch72 630–657关系graph sanitization、1192–1210 lineage vs sink、2060–2090CDI提案指导/单步训练完整适用正文已读。已有source/sink与指导不授权限，尚缺**带subject/provenance/purpose/recipient的数据block及bounded组合推论再成block→flowcheck→Execute/Block/Consult**的提案对象；allowblocks未程序强制，executor可偏离，故不能借IFC语义签执行保证。拟Ch72 CDI2603-02983完整第二段后/“### Pre-guard 可以前移”前≤2段+note；只planner/执行/用户attention分责，保新增utilityfailure与consult假设/全费，不采敏感案例、法律或现实健康应用。

本批五拟最小I而非配额，若sole actualowner找到核心已覆盖则具体NC；root需五精确窄位，未写未预I，原95个C4及全142作者证据不重读。

## B5A：C5前三 actual owner（Source R58/R60/R61有效）

- **42149 LARC / 最小I提案 MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 2602–2640，冻understanding监督generation05781、外部bridge04706、每stepcondition14700、reasoninghidden桥24458与分stage16139完整适用正文/直接交接已读。现文已有推理条件兼容，缺**同冻结生成flowhead、同targetimage/noise/time下有/无trace的flowloss差作为训练理解expert的reward**，其消费者/特权与“无externalcritic不等独立真值”应明确。拟Ch24 SF2603-24458完整第二段后/“成对图文稀缺时”16139前≤2段+note；仅pairedlossproxy，不采C2密度/MI等式、无监督或严格matchedBoN预算。
- **42135 BetterCritic/STAC / 最小I提案 MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 2125–2151 K-DMD/ratiomatching/intervalscore/Flash状态时间共享、2173–2182rewardtarget/critic困难重权完整适用正文已读。已有当前student分布与fake估计器分责，却无**teacher容量增大时fakecritic也须在当前student支持上跟随、generation step k独立于scoretime t作为critic条件**的两类容量/人口接口；不将teacheronly失败签容量不可能。拟Ch24 SF2606-11155完整段后/“少步学生的score条件还可以直接取自自己本轮的去噪轨迹”Flash21318前≤2段+note；保LR可救collapse、jointFLOPs非全费与stepKL理想混合条件。
- **42031 AnyForcing / 最小I提案 MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 249–275 Helios/ShotStream/cascade/内容选择CausalCine、2195–2218 Any-step flowmap完整适用正文已读；现有contentretrieval+重位置与有限step边界已承主要共性，可不重写RA/CA/FE全recipe，剩具体差额是**永久sink、竞争保留的历史memory、近期窗口三角色分开，入选history按原时间序重映到训练RoPE范围且可collision**的cache语义，不把boundedattention签常数全history或严格distinct位置。拟Ch24 CausalCine2605-12496完整段后/“跨 shot 的参考也可以保存为带版本的实体条目”前极窄1段+note；cleanhistoricalQ/K选择、额外cleanpass与firstframe多step/费用边界近文。若reader认为已由现位置合同承核心则具体NC，不强diff。

只三项已Source的actualowner；其余C5不预完成，不改147/33/分数，不重Methods。

## B5B：配对生成、codec路由与历史辨别 actual owner（待 reader）

- **42002 GeoFlip / 最小I提案 PLATFORM-EVALUATION-SYSTEM**：actual Ch66 Kamon2605-13322完整单段（配对响应≠配对正确）与1833–1845长视频退化/shot顺序/静态几何19048/机器人33807完整链已读；分量正确/动态支持已有，但尚缺**固定prompt/physical参数，只改初geometry使reference事件翻转，再把event正确、结构可判与画质分别计量**的controlled generator测量。拟Ch66 SF2603-19048完整第二段后/“生成对象是已知机器人时”33807前≤2段+note；condition/taskmacro不当pairjoint、uncertain/invalid保分母、生成eventjudge非physicsoracle与全费紧邻，不采科学应用或真实控制安全。
- **41992 MoETok / 最小I提案 MULTIMODAL-REPRESENTATION**：actual Ch23 1127–1147 codec-index/StableVQ/VP-VAE/量化轴、2363–2376modality-routing、933–948双码流consumer/ArcVQ完整适用正文已读。已有稀疏expert一般原则及codebook训练，但缺**patch/query共享encoder局部expertpool，先逐token Top-k FFN，再仅对最终query量化**，从而路由角色/重建consumer和codebook身份分开。拟Ch23 StableVQ2609-26774完整第二段后/“码本与 encoder 同步训练在固定离散接口下”VP-VAE2602-17133前≤2段+note；不把attentionvariance命名当真实semantic expert，保active非总weights、平衡/双侧routing反退与未测净速。
- **41983 TwinPast / 最小I提案 PLATFORM-EVALUATION-SYSTEM**：actual Ch66 OAKS2603-07392完整段（随phase更新）、VERHallu2601-10010与2606-19706事件方向/None/给定事件权限、Kamon13322配对分离已读；均未承**不同histories但完全同recent suffix/question/options/querytime、gold不同、独立memory**的history-necessity配对，以及双臂全对与反向对照而非只看答案不同。拟Ch66 OAKS2603-07392完整段后/“点事件的命中容忍也属于scorer”2509-03240前≤2段+note；D×C只条件计数、S独立同分布null非完整历史因果，online/offline访问/时点/预算分责，不授统一model/memory排名。

三项原Source R63有效，只提具体最小gap；若现正文已承核心，sole可具体NC，不预三I，未SAVE。

## B5C：patch响应、反射观测与refinement actual owner（待 reader）

- **41814 PMTT / 最小I提案 MULTIMODAL-REPRESENTATION**：actual Ch23 224–247密集读出与head兼容、325–329多视图positivekernel与球面正则、Ch25局部response/LeWM已读。现有multi-view训练不等**冻结encoder下为同patch有限变换取得center与有界tangent residual，再分别给representation-native reader**的acquisition/organization/readout合同；相同viewfamily Hidden非未知自然分布。拟Ch23 SF2507-06979完整段+marker后/“单位球面上的uniformity还可把随机方向先积掉”2606-17603前≤2段+note，保orientation-controlled同rank/spectrum反侧、不是统一reader/同compute/所有task改进，不授普遍manifold定律。
- **41651 MIRA / 最小I提案 MULTIMODAL-REPRESENTATION**：actual Ch23 224–247 depthhead/几何feature与光流2509-05297/语义几何互馈12749已承模型预测不是meter真值及反射切片需验，但未承**RGBD传感器在镜面可能测反射路径而非被指物的真实距离，新增depth输入不能据存在就升级空间事实**，以及RGB/depth matched消费者与refer协议分验。拟Ch23 2509-05297完整段+marker后/“几何prior还可以只在训练时约束坐标读出”2510-12387前极窄1段+note。只测量/有效模态边界，不将depth反退唯一归sensor或所有model必害；静态QA非动作执行安全。
- **41598 SRC / 最小I提案 MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 continuous coverage2605-06376完整两段与Foresight2510-21512完整段/直接肩，已承offtrajectory支持及fixedpoint不保终态质量；未承**nullcondition scout外推→selfcondition refinement、scout/main两个offpath点按同训练pair re-noise作correction**这一训练/推理分工，收敛可与FID平台分开。拟Ch24 Foresight2510-21512完整段+marker后/“#### Guidance 可以前移到 Prior”前≤2段+note；不搬Lcos/overshoot未闭recipe、BoN FID oracle，保额外训练预算与真实K/R/NFE乘积，不授无成本改进。

三项R64 Source有效，只actualowner与直接交接，不重Methods；拟2+1+2段各本人note，是否足覆盖由sole实际判断，未预I。

## B4E 实际 SAVE 与完整自读

R74 actualowner三gap与root原三窄lease有效后，已实际SAVE Ch72 SealCall41401/Ch66 TetraState41130及scoreseeking41014，各恰两段+本人note，未改旧文。作者从磁盘完整读回新增、完整直接前后段与本人note，Tetra后方原no-op完整两段上下文复用未变化；保三域隐私/完整性/效果、config向量/决策分母、graderseen/operative/role条件与反侧。不提供payload/攻击实现，scoped diffcheck后送sole一次actualPOST，不预I。B4D四处R73已actualPOST通过并释放，累计65I/22具体NC（41056/41039 R74实际核心已覆盖）/116 Source。

## B5D：空间控制、分层occupancy与functionmetric actual owner（待 reader）

- **41520 TACO / 最小I提案 PLATFORM-SECURITY**：actual Ch72 NullSteer2603-22094两段及NLCE2603-25994两段已承局部span保护/空间gate不签整体删除；未承**先在原condition差向量处分parallel/tangent，再作空间mask会破坏原正交关系**的算子组合反例。拟Ch72 NLCE25994完整第二段后/“局部suppression还可保存为受文本条件激活的训练资产”2506-22806前极窄1段+note；g=(1,1)、v=(1,−1)、mask=(1,0)即反例，局部map不是member证据/late预pass与摊销费保，不采泄漏恢复payload或无损orthogonalcontrol保证。
- **41501 VoxLution / 最小I提案 MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 原生binary2605-07971完整段与quadtree scale布局、Ch25生成asset/真实状态分责已读；没有**parent的八child occupancy组成共享尺度字典，coarse→occupied-parent refinement以稀疏Morton/raster局部条件生成**的码义/生成器分责。拟Ch24 2605-07971完整段后/“### Masked Diffusion 的训练预算可以按 Locality 重分配”前≤2段+note；共享code不代表新resolution transformer免训，neighbor/GRU不等全sceneattention，meshdecoder后不lossless，保更慢高res/有限paired计时与全费。
- **41408 SACQ / 最小I提案 INFER-TENSORRT-LLM**：actual Ch49 1374–1384 actionDiT接口20309与WM11882、1445–1454 latticecodes/metadata、此前既有reconstruction/calibration轨迹正文已读；已有下游action独立验收，但无**按QK logits/V attentionoutput/MLP nonlinear functionmetric构造vector量化误差，再用actionerror/bytes分配相邻precision、固定index后另校准codebook/scale**的分责。拟Ch49 2602-20309完整第二段后/“量化后的 latent dynamics 若由 planner 反复展开”11882前≤2段+note；block/outputdiag/独立近似不授全Hessian最优，名义bpw排metadata、额外INT8/kernel+graph不归纯codebook净速，保动作反退/校准费，不授控制安全。

三项R66 Source已有效，只有actualowner提案，未预I/未写；如sole定位实际核心已有覆盖则具体NC，不因需要打通剩余而强差额。

## B5E：composition primitive、几何选位与residualgate actual owner（待 reader）

- **41118 CompoSET / 最小I提案 PLATFORM-EVALUATION-SYSTEM**：actual Ch66 Kamon13322完整单段、集合matchedreadout19965与OAKS/关系label协议均已读；已有因素改变≠正确，但没有**同scene多个single-edit foils、固定edit与caption verbosity、四cosine比较的Group共同接受**的scorer/采样primitive。拟Ch66 Kamon2605-13322完整段后/“视觉集合任务也应把没看见与报告链丢失分开”2610-25503前极窄1段+note；1/6仅连续exchangeable四score null、ties/correlated真实encoder不自动满足，不把belowchance/withinvariance推成普遍不理解或singlefoil只测between，保scenecluster/制备成本。
- **40935 GATS / 最小I提案 MULTIMODAL-REPRESENTATION**：actual Ch25 255–267 SparseWorld query/ego条件与futurelookup、Ch23 1776–1786适配压缩/GRIP预算/attention监督完整适用段已读，均未承**额外LiDAR/radar投影几何在视觉backbone之前分obstacle/road/reserve预算并选patch**，而非已编码token再删。贡献是观测支持/执行位置，应路由Ch23唯一owner，不把planner世界状态一般原理重复写Ch25。拟Ch23 GRIP2605-13375完整段后/“attention作为selector监督时”2604-02689前≤2段+note；invalid虚anchor非depth，cachedfeature质量不拼sparseBB FLOPs，corruption反退/全传感费用保，不采道路安全建议。
- **40914 residual gates / 最小I提案 MODEL-TRANSFORMER-LAYER**：actual Ch17 301–340初始化/ResidualJacobian/skipless、350–365Norm及value-path径向增益完整适用正文已读。现有residual scale/gate稳定性不承**condition-dependent channel gate的参与度是readout而非因果重要性；对finalfeature范数加radial目标只在强对称/非零gate/Euclidean小步且去cross项条件下连gate重分配**，不能由全局正交或samplemean继承。拟Ch17 value-path2603-17771完整第二段后/“### 解决手段属于不同控制层”前极窄1段+note；仅条件gate/辅助objective解释，不搬FID因果或无teacher免数据，原对照/费用留report。已定点读回该直接后肩标题与控制层表，待sole actualgap/root窄lease，不先写。

三R67 Source有效；GATS owner从初拟Ch25收敛到representation采集/选位，其他既成层不重。第三项实际后锚已解析，三项仍待sole实际gap/root条件lease，未SAVE。

## B5F：噪声子目标、native返回与coordinate commit actual owner（待 reader）

- **42146 ID-WM / 最小I提案 MULTIMODAL-WORLD-MODELS**：actual Ch25 715–741 planner/flow-skill seed04767与Ch26 487–502分层subgoal接口已读；现文skillseed直接指定动作程序，而本篇**高层DDIM初noise先产生Δ条件subgoal，低层forwardWM另以action-sequence CEM作逆向消费者**，两份proposal不能混成一个inverse network或物理可达证书。拟Ch25 flow-skill2610-04767完整段后/“风险还可能因为训练数据只覆盖正常轨迹而被低估”RaWMPC2602-23259前≤2段+note；Gaussian全support/softnoise惩罚不保valid、真实state回灌和time-matched局部反侧/完整两级费紧邻。
- **42053 REA / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch81 198–213callscoped/Spine、Recoverycontroller剩余budget完整段与Ch26 487–502hierarchy/453–467handoff正文已读；通用caller/budget存在，但缺**nativepolicy在Run内部不被打断、steps/wall/exception/truncation返回才调度，boundaryjudge检查silentfailure，下一policy从当前state继续共余预算、finalScore仅终局**的执行粒度。拟Ch26 HierarchicalGenerativePlanner2605-04525完整第二段+marker后/“Subgoal还可先按当前低层controller的能力离散化”VQ-WM2610-25600前极窄1段+note；只return-boundary调度，gate是proxy/可损原成功且额外wall，不把full程序池不同与同池routing混因果或签安全/效率保证。
- **41877 Movens-Zero / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 LiveVLN19536两段与flowhandoff19774完整段/后multirate入口，已有不可重写commitprefix与接续noise接口；缺**currentheading坐标下commit20/retain10，tail在lateststate/currentanchor重编码并保contact，逐Euler恢复cleanprefix、训练suffix-only**这一坐标/承诺/生成消费者相容性。拟Ch26 2606-19774完整段+marker后/“多速率还可以进入表示本身”前极窄1段+note；不搬运动库所有curationrecipe，tracking/semantic独立验与support仅foot、音乐/高动态反退和费用近文，不授全body物理可执行或实时deadline。

三项R69 Source有效，实际核心比较不重Methods；若sole确认已有核心承载可具体NC，未预I/未SAVE。

## B5G：residual合并、action梯度与参考资格 actual owner（待 reader）

- **41663 ResMerge / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 446–467 Sobolev/DiffMPC/残差MPC/LiveVLN与1280–1315cache/admission/rollingtail完整适用正文已读，现有残差控制不承**冻结base并bank独立factorized residual actors、在共享observation支持上比较修正场direction×magnitude，再提出合并并另作受影响task闭环refine/acceptance**的merge资格。拟Ch26 残差MPC2510-12717完整段+marker后/“感知与执行重叠时，还须把action buffer切成”LiveVLN19536前≤2段+note；field一致不保weightfactor平均/真实动作无损，整合件包含剪scale/SAC，保forcedmerge未闭环/参数与交互全费，不授通用LoRA合并或安全。
- **41654 ∇Mimic / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 Sobolev19011两段、DiffMPC06179完整段及其直接两侧，现有导数监督和solver敏感度不承**从可微仿真action cotangent构造经robust裁剪/RMS归一的局部target，再由独立多步optimizer拟合policy**，target步长界不是实际policy硬trustregion或无偏真梯度。拟Ch26 Sobolev2604-19011完整第二段+marker后/“可微MPC的瓶颈也可能在solver内部”2510-06179前≤2段+note；engine contact分支/冻结/饱和damping改变exact语义，专用kernel vs公开baseline的硬件/预算与崩溃/全费近文，不授物理安全/普遍净速。
- **41643 DMAT / 具体NC提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 RTP2609-35439完整两段1056–1060明确真实observation/control事实史≠proposal、旧计划已执行端点对真实state的反馈、retain/bridge/fresh资格与大偏差fresh；Nativecontinuation2602-12978完整段1860明确训练GT/部署旧proposal与reference误差、已提交prefix≠未执行参考；VLA-RAIL2512-24673完整段1858的方向对齐/曲线平滑≠tracking与真实接触。三处合承本次只采STR的**计划reference不是已到达state、实测偏差才决定修订/刷新、平滑不代执行**核心。未有全部DMAT holdoff/DCT recipe不构成长知识缺口，不为已拒endpointMSE新范式或整STR组合数字强diff；交sole核实际核心NC。

三项R71 Source有效，拟2I/1NC不预决定；尚未开写，root只需前两精确lease，原Source不重。

## B4F 五处实际 SAVE 与完整自读

R77 actualgap五项与root原五窄lease有效后实际保存：40998Ch29、40945Ch33、40757Ch22、40716/40714Ch72各恰两段+本人note。作者逐项从磁盘完整读回新增/完整直接双侧/本人note；DLC后绑定两段裁剪校准与PrivacyFlow后Pre-guard完整两段亦实际补读，旧文未改。保三概率/lagclip-qcenter/tail剩余项、训练hook移除、outerBPTT/局部plasticity、benign-marker外部执行史与typedblock提案非IFC边界，不采payload/未验证实现。scoped diffcheck通过后送sole一次actualPOST，不预五I。R75 B4E三POST已闭/释放，现68I/22NC；R76三Source有效使119必要Source，其他层不重。

## B5H：模拟artifact、启动资格与bodygroup控制 actual owner（待 reader）

- **41857 SimuGuard / 最小I提案 PLATFORM-EVALUATION-SYSTEM**：actual Ch66 TTS41970两段914–920与simulator/measurementidentity直接肩已读，现有render损坏/selector区分不承**录physics-step actuator/between-stepwrites/solverwarmstart及evaluator实际读取字段→重建整episode重放→artifact窗口干预与真正根因修正分开**。拟Ch66 2610-41970完整第二段后/“统一 harness 降低重复建设”前≤2段+note；cap全body持续≠单contact修复、排flagged改变estimand/unflaggedmiss破界、有限fixedthreshold与重放费用近文，不授新engine全部修复或bitwise任意snapshot。
- **41609 unintended VLA / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 2436–2461RuntimeAssurance/外部actuator权、2480–2492statefulcommit/预算、Ch66 inability-to-act分项已有效上下文；没有**同state/fixtures只变instruction，分别核授权启动、任务选择、可执行性与运动量**的行为压力测量，低designatedcompletion不代表没有启动/没动作。拟Ch26“### Learned Controller 必须位于可验证的 Runtime Assurance 之内”标题前极窄1段+note（在27782现有完整段/marker之后）；emptyinstruction/nonstart/holdgate阈校准与正常任务损伤、模拟interlock非真实部署近文，不采内部representation不存在的因果或真实危害。
- **41354 DiffWBC / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 1194–1204 body依赖分stage26584完整段+commit/openloop交接、2490前后uncertainty只sensor已读。缺**单步生成futurestate+jointtargets，latestproprio的inversehead独立跟踪；按bodygroup mask的cost只改noise、可选learnedWM projection另验；noise-dispersion仅failureproxy**的消费者分责。拟Ch26 body-stage2610-26584完整段+marker后/“chunk 可以隐藏 inference latency”前≤2段+note；不能以bodymask保证其他部位不受影响，steering20.3ms已超20ms且projection更贵，保质量/repair反侧与全费，不授物理/实时安全。

三项R76 Source119集合有效，仅actualowner提案，不重必要源/不预三I；root需三双锚，sole实核后才写。

## B5A 三处实际 SAVE 与完整自读

R78 actualowner三gap与root原三Ch24窄lease有效后实际SAVE：42149/42135各恰两段、42031严格一段，各本人note。作者从磁盘完整读回三新增、完整直接双侧与本人note；原条件桥/区间score/CausalCine及后参考条目均保留，未改旧文。只pairedflowlossproxy、teacher/critic与k/t分责、sink-memory-recent角色/位置collision；不采MI密度等价、容量不可能或RA/CA/FE完整recipe。note三个短句的否定范围已在送POST前清晰化，scoped diffcheck过后送sole一次actualPOST，不预三I。

## B5I：camera template、风险null与history身份 actual owner（待 reader）

- **41334 HIPC / 具体NC提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 RTP2609-35439完整两段明确plannedhistory/proposal不升事实、最新真实state反馈修订且preservefrontier/solver身份；Chronos2610-13929完整段明确capturetime与预期executiontime分开、delay估计与时间失配回退；LiveVLN2604-19536两段区分committedguard/可修tail、时延EMA与下一handoff。已合承本篇采用的**planner-native预测history、真实state重锚、预计handoff时点**三份身份，不靠一般“安全未证”caveat签NC。SE3 leftcomposition/44d/具体delay-shift recipe留report，未声称现文实现全部HIPC或任意jitter保证；交sole核核心是否充分。
- **41330 Hourglass / 最小I提案 MULTIMODAL-WORLD-MODELS**：actual Ch25 395–410 camera轨迹/metadata19979与raypose18375完整适用段、knownmeasurement/filter2509-04213与T/Z采样19729完整段已读。已有camera条件与已知sensor分责，缺**command经已识别本体响应template成为camera egomotion，再消费body-agnostic depth WM**的本体/观测分解；robotfree训练是virtualcamera rig syntheticdepth，不等跨本体没有ID资产。拟Ch25 SF2603-19979完整段后/“多视角之间能够通信，也不等于学会了共同几何”18375前≤2段+note；仅flatground/cameraSE2支持，current与更早三seed分开，保collision反退/模板标定与异设备计时/全费，不授通用robotfree迁移。
- **41275 TRACE / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 RESCUE13516/SAE32208完整段、后动作分布entropy18342及RuntimeAssurance有效上下文，已有预警与干预净值分账；缺**冻结policy执行门的微小风险收益须与同policy独立重复/并发null的execution-noise floor比较，并把sensor权限、训练label真实时间范围和门是否实际触发分开**。拟Ch26 2610-32208完整段+marker后/“监测证据还可以来自 policy 自己的动作分布”18342前极窄1段+note；不搬84cue/完整训练recipe，终局episode正标签不是precollision真值，benchmarksensor收益不签learneddetector/AT未复现，不授实机安全。

三项R79 Source有效，拟NC+2最小I均待sole actualowner，未预决定/未SAVE。当前余Source20项不提前读Books；所有实际Source集合已具名owner比较，不等整池。

## B5B 三处实际 SAVE 与完整自读

R81 actualgap与root原三双锚后实际SAVE Ch66 GeoFlip42002/TwinPast41983、Ch23 MoETok41992各恰两段+本人note。作者完整读回三新增、完整直接双侧及本人note，保event/structure/appearance、conditionmacro≠pairjoint，past配对D/C/null与访问时点，patch/query路由→queryVQ及active/总权重反侧；旧文未改。scoped diffcheck后送唯一actualPOST，不预三I。R80 B4F五POST/R82 B5A三POST均实际有效/原位释放，累计76I/22NC/122 Source；余普通层不改H。

## B5C 三处实际 SAVE 与完整自读

R83 actualgap与root原双锚后实际SAVE Ch23 PMTT41814两段/MIRA41651严格一段、Ch24 SRC41598两段，各本人note。作者完整读回新增/完整直接双侧/本人note；自读时发现PMTT与SRC的旧source marker独立成段，已在送POST前把自己的新增移到旧marker之后，旧正文/marker内容不改，实际双锚与归属现已闭合，并完整再次读回新/旧前后。保viewfamily/native reader/反射路径非传感唯一因果、offpath训练pair/额外NFE与质量边界，scoped diffcheck后送唯一actualPOST，不预三I/不新PRE。

## B5D 三处实际 SAVE 与完整自读

R85 actualgap与root原双锚后实际SAVE Ch72 TACO41520严格一段、Ch24 Vox41501两段、Ch49 SACQ41408两段，各本人note。作者完整读回新增、完整直接双侧与本人note，Vox后Locality完整两段也实际读回；旧文/marker均保留。TACO显式内积反例、不采mask后仍正交保证；Vox共享码义不免新res训练/mesh非lossless；SACQ functionmetric/allocator/恢复分责、metadata与额外A8/kernel不归纯W收益，全部反侧/费用近文。scoped diffcheck后送唯一actualPOST，不预三I。直接消费唯一REVIEW R84–86：125必要Source/79I actualPOST/22NC均有效，B5C三SAVE仍待POST，不重已成层。

## B5E 三处实际 SAVE 与完整自读

直接消费唯一REVIEW R87 actualgap与root原三双锚，实际SAVE Ch66 CompoSET41118严格1段/Ch23 GATS40935两段/Ch17 gates40914严格1段，各本人note。作者完整新增/完整直接两侧/本人note磁盘读回，Ch17后控制层表与交接亦完整自读；旧文未改。保四score null/withinvariance边界、外部几何prebackbone而非删已编码token、conditionalgate强对称/小步/cross项资格与全部反侧/费用，scoped diffcheck后送唯一POST不预三I。此前B5C/D共六处SAVE已送，未伪记POST。

## B5J：teacher harness、contactsurface与depth EMA actual owner（待 reader）

- **41216 TinyAstral / 最小I提案 AGENT-WORKFLOW**：actual Ch81 598–615 RHI身份/外层workflow搜索/固定authority完整段、Ch66 harness优化与预算/evidence资格有效上下文；未承**trigger日志/未trigger时逐步等parent审计的harness候选接受，随后冻结teacher-system身份收strictsuccess再训并在同harness部署student**的阶段合同。拟Ch81“外层 Workflow 本身也可以成为搜索对象”完整段后/“另一个分支把复杂任务编译成 deterministic recursive spine”前≤2段+note；不把harness+data+student同时变化签单固定系统因果，有限pairedselection不授全部多重测试/安全，branch工具resultcode≠完整state恢复与全费近文。
- **41028 CIMI / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 329–354canonicalarm/多手codec10158/SE3links12724与1912–1917触觉目标27224完整适用正文已读；已有共同latent/几何decoder，但缺**以共享contactsurface优先做wrist/finger联合retarget，再对齐context视图，并以每finger当前frame的relativeSE3 trajectory交给hand-specific controller**的生产/消费接口。拟Ch26 2603-10158完整第二段+marker后/“跨手抓握也可先避开不同关节数”12724前≤2段+note；不是同维就跨手免适配，pose目标非wrench/额外frictiontape非力反馈，合件对照/commit8时间口径及全费保，不授精巧接触安全。
- **41009 STAR / 最小I提案 MULTIMODAL-EMBODIED-VLA**：actual Ch17 IADA26330两段（读取过去depthstate）与Ch26 1654–1669双层语义/actionintent12622完整适用段、1444双时间EMA有效上下文，现跨step状态/跨层读取均不承**pastproprio给β、在finalthird沿depth对residualupdate作EMA，而不是平滑跨controlstep动作**的干预位置。拟Ch26 ActionEmergence2605-12622完整段后/“低数据适配还可能把语言 steering 锁在训练指令上”前严格1段+note；不改attentionmask不保后续attention数值，attentionmass相近≠action不受影响，EMA初值/残差定义未齐不补recipe，保局部反退/已有FT/有限hook成本，不授环境因果或全局稳健。

三项R84 Source有效，仅actualowner提案/root待授，不预I；如sole定位现核心足则具体NC，不收完整recipe。

## B5F 三处实际 SAVE 与完整自读

R90 actualgap与root原三精确lease有效后实际SAVE：42146 Ch25恰两段、42053/41877 Ch26各严格一段，各本人note。作者从磁盘完整读回新增、完整直接双侧及本人note；REA/Movens均插在旧独立marker之后，旧文与归属不改。保两级proposal/forward inverse消费者、native Run返回边界/余预算、currentheading commit重编码与Euler cleanprefix，反侧和全费近文。scoped diffcheck后送sole唯一actualPOST，不预三I。R91/R93已实际通过B5D/E六POST，当前88I/23具体NC；R94使130必要Source，普通剩余继续。

## B5G 两处实际 SAVE 与完整自读

R92两actualgap/root原精确lease有效后实际SAVE Ch26 ResMerge41663与∇Mimic41654各恰两段+本人note。作者完整读回新增、原残差MPC/Sobolev与后LiveVLN/DiffMPC完整直接肩、本人note；旧正文/marker未改。保field兼容提议不代参数平均等价、action target界不代policy硬trustregion与接触梯度近似，成本/反侧紧邻。scoped diffcheck后送sole唯一actualPOST，不预两I。DMAT41643具体NC按R92有效，不收已拒endpointMSE新范式。

## B5H 三处实际 SAVE 与完整自读

R95 actualgap/root原三lease后实际SAVE SimuGuard41857 Ch66两段、启动资格41609 Ch26严格一段、DiffWBC41354 Ch26两段，各本人note。作者完整磁盘读回新/完整直接肩/note，RuntimeAssurance后正文及DiffWBC后open-loop/训练顺序交接均实际读回；旧文未改。保重放身份与artifact干预≠根因修复、四行为分母与授权外置、单步计划/独立反馈inverse/noise steering/projection分责，全部直接反侧与费用近文。scoped diffcheck后送sole唯一actualPOST，不预三I。

### B5I HIPC NC撤回后的精确差额

sole实际owner指出此前RTP/Chronos/LiveVLN只承身份与交接，不承将当前real−pred差同一变换施整段planner-native预测history，使最新帧真实且旧帧保运动结构的hybrid构造。原拟NC撤回保留理由；作者实际重读RTP完整两段/独立35439marker/09878完整两段，拟严格1段在该marker后/09878前，只该构造+预测handoff资格，不搬44d/SE3全recipe。root精确窄lease已授，待sole最小gap核准再SAVE；不重Source/不改评分。

## B5I 两处实际 SAVE 与完整自读

R96 Hourglass41330/TRACE41275 actualgap与root原双锚lease有效后实际SAVE：Ch25恰两段、Ch26严格一段，各本人note。作者磁盘完整新增/完整camera19979→18375双段与SAE32208→entropy18342直接两侧/note均读回，旧文未改。保本体响应template资产/flat-camera支持与execution-noise floor/null、sensor/label/fire分责及全部反侧/费用；scoped diffcheck后送sole唯一POST，不预两I，HIPC只撤回NC未计已有覆盖。

### HIPC 最小I实际 SAVE 与完整自读

R99最小actualgap与root新精确lease后，实际SAVE Ch26 RTP35439独立marker后/09878前严格一段+本人note；作者完整读回新增、前RTP两段/marker、后09878两段与本人note，旧文不改。仅hybrid-history构造/预测handoff资格，不把旧synthetic帧升事实或搬全部SE3/44d recipe。scoped diffcheck后送唯一actualPOST，原拟NC撤回不算已有覆盖，不重Source/不改评分。

## B5K：offline proxy、physical critic 与 WorldBridge actual owner（待 sole）

- **40828 offline proxy audit / 最小I提案 PLATFORM-EVALUATION-SYSTEM**：actual Ch66 151–163完整三组正文已读；29730的global/within-task referral与重复执行噪声不是跨checkpoint选policy的offline指标资格。尚缺**按policy-family/skill/observation域固定候选、显式checkpoint/trial选择与成功分母，域内相关不继承跨family排名、发现相关后还需未来checkpoint验证**。拟29730完整段后/“多个sensor联合告警时”20502前严格1段+note；不搬67metric全recipe，保只有一组smoothness信息、早停/重测/CP不涵选择与完整实机回归费。
- **40799 CaPtain / 最小I提案 TRAIN-GRPO**：actual Ch33 280–302 TTExplore/两种基线/AT-GRPO/SALT与双mode完整段已读。既有candidate组与经验边平滑未承**training-only physical-state critic排除callcounter/LMhidden，同request-index t取V(snext,t)−V(s,t)，用上一round critic产生credit后再拟合，与同initialstate的outcome组信号组合**。拟Ch33 AT-GRPO2510-11062独立marker后/“也可以先采完同题的完整轨迹”SALT20022前≤2段+note；AUC好不等credit正确/感知即时差小仍经GAE回传，复合reward/earlycut共同改变、所有感知/critic/模拟训练费近文，不采精确无偏或实机可靠。
- **40748 WorldBridge / 具体NC提案 MULTIMODAL-EMBODIED-VLA**：actual Ch26 future-to-action完整通路段、MotuBrain27792单段与前MMaDA两段/后24048完整多行段、Ch27 1049–1062 humanvideo16710完整段已读。MotuBrain已正面承**video不反读action、joint前缀后固定video逐层KV、action-only后缀仍消费video，近似cache需按切换/solver/quality另验**，非只覆盖安全caveat；Ch26 future通路/24048分开结构消费、ID/OOD与真实action，Ch27正面分大规模视频场景人口与aligned action/adapter资格，视频小时不替动作对齐。合承本次视觉覆盖→action消费、记忆/可见mask资格与freeze-KV三身份核心；八帧/另memorymask与n=1/N=10是具体recipe，不因未复述全部WorldBridge强I。不称现文已实现完整系统，由sole核是否充分。

## B5L：TVQ、task partition、stochastic latent 与 routing credit actual owner（待 sole）

- **41822 TVQ / 具体NC提案 INFER-TENSORRT-LLM**：actual Ch49 1429–1459 QAT/LOTION/ternarylatent/E8-QAT与1518–1530 assignment/centroid及CoS-VQ完整两段已读。现文已正面承**高精度latent优化、forward投影成有限codes/STE只近似、训练投影与部署index/metadata分责、assignment与centroid/scale分别优化并用实际layer-output验收**。TVQ不新增kernel，Stage1/2顺序与reindex cadence是具体优化recipe；本次只采连续优化面/离散码约束/真实低位执行分责核心已承，不要求完整复现TVQ。交sole核具体NC，保质量反退和全训练成本，不靠单caveat。
- **41792 CLpartition / 最小I提案 PLATFORM-EVALUATION-SYSTEM**：actual Ch66 StreamBoundary 574–586完整标题/两段/21930marker与OAKS后肩已读。现boundary-profile敏感度未承**同realizedstream上的cut-indexed forgetting可只变读数，而boundary触发Fisher/teacher/head/replay又会改learner训练轨迹，两份干预不能叫同一repartition**。拟Ch66 2604-21930 end marker后/OAKS“流式知识的正确性”前严格1段+note；toy改采样/路径长度同时变，不采foundation-model普遍律或正确task边界。
- **41273 SPT-Flow / 最小I提案 MULTIMODAL-WORLD-MODELS**：actual Ch25 783–802 WIMLE/课程、24497完整两段/轨迹19889和26903完整两段，1510–1525 stochastic outcome合同已读。现teacherforcing/context身份与分布校准未承**中间GT可旁路stochastic latent时，须自由积分监督并在同条件下own/swap latent、reanchor/rollout control分验，best-of-K变好仍可伴mean accuracy差**的消费诊断。拟Ch25 2512-24497完整第二段后/“多步目标还可以约束预测中的同一可见轨迹”19889前≤2段+note；swap可携scene/timing非纯mode，GT/mean/fullbudget反侧近文，不签多模态校准或action-conditioned控制。
- **41143 TalentRL / 最小I提案 TRAIN-GRPO**：actual Ch33 295–304双mode08679/Pareto24171及568–577两输出段credit完整正文已读。现mode均值分责/tokenmask不承**同task anchor的no-skill/reduced-K/no-prior三continuation contrast只训routingtokens，execution GRPO另按anchor+ordinary人口**，其中controls不进execution组但仍付完整计算。拟Ch33 2601-08679完整段后/Pareto24171前≤2段+note；不采环境causal/无偏，library变/SFT加强/重采对照与全费近文，不搬整skillrecipe。

七项Source已实际独核（R89/R94/R97），此处仅actualowner提案，未预5I/2NC、未SAVE。共享Books只在sole具体gap和root精确lease后写；已有核心充分即NC，不因有新paper强diff。

## B5M：rounding location 与 frozen dynamics reuse actual owner（待 sole）

- **41074 SR scaling / 最小I提案 TRAIN-PRETRAINING**：R100 Source有效后actual读Ch28 UFP4/逐GEMM路径/FP4operatorSNR 1414–1427与1480前后随机舍入梯度段。现文已分路径/全训练成本，但无**outputrule(last/averaged iterate)×forward/backward rounding location×future causal-response/covariance联动**；即使每次SR零均值也不能由单路径误差继承全risk，早晚precision排序可随outputrule反转。拟Ch28 operator-SNR/master-hook2610-32229完整第二段后/“### Precision Policy 应沿误差传播路径分区”前严格1段+note；作者已实际读回两完整段/后标题与25966第一段，精确双锚存在。Gaussian固定randomfeatures/freshdata/unboundedexponent与admissibility/双路径反馈前提近文，不搬LLM/Adam收敛或硬件净速。
- **41041 continualWM / 具体NC提案 MULTIMODAL-WORLD-MODELS**：R100后actual读Ch25 434–452 OccSim/AutoWorld、模块16489两段、MetaWorld22055两段与15759完整两段。22055正面承**保旧dynamics模块≠仍收原状态语义、共享encoder更新可使latent漂移、冻结表示的额外先验/容量须分验**，模块16489按真实动力学责任而非视觉划分复用，15759又分冻表示稳定与新域状态是否被充分观察。已承behavior共享不能自动推出observation/latent可复用的核心；本篇translation-only反例支持该边界而无新continual算法，不要求新增四房间/坐标recipe。非只“未验安全”caveat，由sole核具体NC；保六seed有限环境/零样本预测非下游return与适配保证。

两项只actualowner提案，不重Source/不预I或NC。Ch28前后锚已从磁盘实际读回并精确化，sole核gap、root授该位后才写。

## B5J 三处实际 SAVE 与完整自读

R102 actualgap与root原三窄lease后实际SAVE TinyAstral41216 Ch81两段/CIMI41028 Ch26两段/STAR41009 Ch26严格1段，各本人note。作者完整磁盘读回新增、outerworkflow→recursive spine完整肩、XL-VLA10158第二段→12724完整段、ActionEmergence12622→低数据steering完整两段及各note；旧文/marker不改。保teacherharness冻结阶段合同、contactsurface生产/relativefinger消费与depth residualEMA非跨step动作平滑，全部直接反侧/费用近文。scoped diffcheck后送sole唯一actualPOST，不预三I；R100/101原Source与H/I六POST有效，99I/23NC/134Source，不重既成层。

## B5K/L 五处实际 SAVE 与完整自读

R104五actualgap与root原五精确lease后实际SAVE：40828/41792 Ch66各严格1段、40799/41143 Ch33各恰两段、41273 Ch25恰两段，各本人note。作者完整磁盘读回新增/完整直接双肩/note，CaPtain前AT-GRPO完整段与独立marker、SPT后19889完整段/marker亦实际补全；旧文未改。仅proxy候选与trial分母、cut是否影响learner、physicalcritic同request-index/上一round、三contrast只route-credit/另execution人口、GTshortcut/latent消费诊断，反侧/费用近文。scoped diffcheck后送sole唯一actualPOST，不预五I。WorldBridge40748/TVQ41822两个具体NC已由R104 actualowner通过，累计25NC；R103 Source含Pong冲突增量读回有效使136必要Source，余6普通未隔离。

## B5M 一处实际 SAVE 与完整自读

R107 actualgap/root新精确lease后实际SAVE Ch28 SR41074严格1段+本人note；作者完整读回新增、32229完整两段与后PrecisionPolicy标题/25966完整首段、本人note，旧文不改。只outputrule×rounding位置×future-response/covariance与受限稳定/计费资格，不搬schedule/LLM/硬件通则。scoped diffcheck后送sole唯一actualPOST。41041具体NC经R107有效，累计26NC；R109已Source142全齐，剩Books普通14项不作H，K/L5实际SAVE已送、M1此刻已SAVE，N–Q八继续actualowner。

## B5N–Q：余八项 actual owner 差额提案（待 sole，不预I）

- **41038 non-Markov Transformer / MODEL-LONG-CONTEXT**：actual Ch22 253–267 local/global00768完整三段/end与17484后肩，历史容量/压缩段有效上下文。现formal recognizer的算子互补性不承**源稳定性决定有限history截断误差、量化/表示与近全局优化另列**的充分性链。拟00768 end后/“local/global互补还可以把选择粒度”17484前严格1段+note；stationary ergodic仅渐近entropy gap、filter稳定才有速率，gather/枚举架构与样本复杂度指数不签SGD/自然LLM有限窗必充分，不搬完整插值recipe。
- **41022 density bootstrap / MULTIMODAL-WORLD-MODELS**：actual Ch25 WIMLE14351完整段、21482课程两段/24497两段已读；现synthetic TD重权/训练horizon课程不承**proxy gate只把后续return换critic bootstrap、incoming reward/boundary value保留并按survivalweight更新actor/critic**的偏差置换。拟WIMLE2602-14351完整段后/“不确定性还可调节训练课程”前≤2段+note；proxy不是绝对density，14transition仍全生成，保AppB variance保证反例不采用、Pong正文/表冲突、scale/aux混杂与真实成本，不授降variance/单调policy。
- **42036 noisy generative / MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 494–506自监督16091/EM12691完整段+marker/退火26324两段已读。现posterior/EM循环不承**只能从已observed-noise以上取得posterior监督时，以sampling-continuation consistency补更低noise、clean生成需已知channel/识别与exactpopulation条件**的接口。拟2510-12691独立marker后/“把先验生成器用于带噪观测的条件采样时”前≤2段+note；平均loss小不推出uniform sampler准确，不采所有noise预测cleanmean、未知channel或科学应用，不搬全部定理recipe。
- **41949 policy geometry / TRAIN-GRPO**：actual Ch33 FlowGRPO/window、15980完整段及后15855完整段、2227附近条件ratio归约有效上下文。既有transition系数倒数重权不承**在固定state/同velocity-output位移/固定covariance的Gaussian候选族中按局部conditional KL选transition几何，之后lossscale另校准**，不能把该criterion称新sampler或实际参数步SNR最优。拟2605-15980完整段后/“更新位置还可由两份不同读出共同提出”前严格1段+note；同Δv/等方差强前提、已知SDE-DPM-Solver++对应、actualupdate与全费/反退保，不授RL通用稳定。
- **41803 detector audit / PLATFORM-EVALUATION-SYSTEM**：actual Ch66 5882–5894 clean-twin/18408完整段与ActionControl标题/两臂段，Ch72 detector权限适用片段已读。现matched negatives/新app阈值不承**已结束trace的tool字段覆盖、positive基率与negative组成三项各自干预可重排detector，而posthoc audit不是pre-execution gate**的具体输入/人口合同。拟Ch66 AgentDojo2610-18408完整段后/“## Action Control 需要 Sensitivity 与 Invariance 双臂证据”前严格1段+note；跨源chance区间含.5不签零信息，Dojo labels/trace口径不同、完整重采校准费保，不采阻断/攻击payload。
- **41588 RW-DPO / TRAIN-DPO**：actual Ch34 249–279 preference/optimization scale、01458噪声kernel完整段/marker及DPO-COV05526完整段已读。现L1 logit-offset/固定noise分析不承**逐pair flip-mixture学w、惩罚偏离可靠端，w=.5衰减/<.5反向，单annotation识别需oracle margin/可分与优化资格**。拟2510-01458独立marker后/“偏好噪声、离线支持与长度压力”前≤2段+note；w不是错标真值、神经实现不继承oracle consistency、更多pass界可变差与PLC近差非显著、全费近文。
- **41375 BULLPEN / PLATFORM-EVALUATION-SYSTEM**：actual Ch66 5813–5826 WILD两段/SkillEval28767完整段/GrowingPains12843完整段已读。现Qmatrix/二元response测量profile不承**correctness+相对群均加权questiontext+answertext多channel embedding分别生产/消费，few-probe外推的channel互补必须在publisherheldout与transductive两protocol分开验**。拟SkillEval2610-28767完整段后/“固定旧题目的测量模型”GrowingPains前严格1段+note；PLS非新能力/provenance，0/31joint不证实际synergy、400/24118分母和完整制备费保，不搬所有projection recipe。
- **41269 ReCouple / MULTIMODAL-GENERATIVE-PARADIGMS**：actual Ch24 1099–1122 prox12683/持久15279两段/重权25713完整段/摊销15114两段与1059–1070 Euler15500两段已读。现配对身份与更直≠更易积分的共性不承**coarse block coupling的resolution B控制局部assignment/连续source混合，在固定B的constrained SDOT与learned field空间regularity/NFE分开验**；不是要求完整LSA代码。拟2603-15279完整第二段后/“对端点配对重权时”前≤2段+note；仅aligned nested blocks成本随B单调、straight characteristic不保fieldLipschitz、低高NFE可逆及17.8倍prep/teacher额外费保，不授最优或净速。

八项原Source R103/R105/R108/R109全有效，以上仅actualowner比较，未预八I/未写。若sole发现实际核心已有承载则具体NC，不为完整paper recipe强增量；root只需冲突核/授上述极窄位，不第三研究。

## 低分五项关闭依据（复用C2/C3与R3/R7，不追加Methods）

<a id="evidence-41769"></a>

41769 Stepwise Querying：唯一v1/官方Mon2日组身份及当前声明轻检已核，1+1+2=4；保留黑盒teacher逐步query监督与错误终答仍有有效步骤的局部采集边界，不进一步采用为新SFT算法或通用训练结论。仅报告、无Books，关闭深度不伪称必要Methods完成。

<a id="evidence-41576"></a>

41576 Tajik LFM：唯一v1/官方Mon2日组身份及当前声明轻检已核，1+1+2=4；保留该配方CPT后tool格式/skill损失分拆，单适配模型/配方不足建立普遍CPT遗忘规律。仅报告、无Books，不追加Methods。

<a id="evidence-41012"></a>

41012 RAG conformity：唯一v1/官方Mon2日组身份及当前声明轻检已核，1+1+2=4；固定200题Gemma12B毒多数配对仅提供局部行为边界，不采用为新防御或普遍信任机制。仅报告、无Books，不追加Methods。

<a id="evidence-40983"></a>

40983 Serverless FT workload：唯一v1/官方Mon2日组身份及当前声明轻检已核，1+1+2=4；失败profiling/局部feasibility与通信统计不推出新scheduler或普遍serverless自动配置能力。仅报告、无Books，具体有限负面信息保留，不追加Methods。

<a id="evidence-40961"></a>

40961 Renegotiable Options：唯一v1/官方Mon2日组身份及当前声明轻检已核，1+1+2=4；两模型既定strategic game的行为反例不提升为一般人类合同效应/通用Agent协作机制。仅报告、无Books，不追加Methods。

## B5N–Q 八处实际 SAVE 与完整自读

R111全部actualgap/root八有效精确窄lease后实际SAVE：41038Ch22严格1、41022Ch25恰2、42036Ch24恰2、41949Ch33严格1、41803Ch66严格1、41588Ch34恰2、41375Ch66严格1、41269Ch24恰2，各本人note。作者分两批从磁盘完整读回全部新增/完整直接双肩/各note，旧文/marker未改；自读时仅补density反例的incoming reward=0/discount=1与noisy生成information方向，已SAVE/实际增量读回。保finite-window源/表示/优化分层、gate偏差置换与variance反例、clean续接识别条件、fixedΔv/covariance局部KL、trace输入/人口/后验权限、flip-mixture识别前提、多channel测量目标与coarsecoupling/field/NFE各自界，不搬完整recipe/全局保证。scoped diffcheck后送sole一次actualPOST，不预八I。R110已108I/26NC/142Source，余普通只本八POST与日级整理/验收，不扩池。

送唯一POST前接reader原Source边界提醒，仅窄修41038为一般filter稳定可只渐近、N阶Markov复合Dobrushinα<1才几何；41949明确各candidate内部old/new同cov、不同candidate可不同。两句已SAVE/实际读回，未重Methods/PRE，原段数/lease不变。

ReCouple实际自读继续将B的block可行配对与M的continuous-source分辨率具名分开，低/高NFE排名反侧明确归提高M而非混称更细coupling；两原段内小修已SAVE/实际增量读回，不增段/不重Source。

末八POST实际读后六处通过，RW/BULL两句仅窄修：w=.5偏好信号为零；31项可检验任务中0项同时通过joint胜best-single和swap的门，不称稀有联合行为人口。Books两短句与README BULL对应短句均SAVE/实际读回，Source/评分不变；交reader只增量闭合。其余六原有效层不重。

## 最终文件读回的三处窄修

sole reader实际通读最终README全部六部分后，只重开40939的§4总结：原摘要化段把该文opening-entropy/首token局部控制误写为grader/candidate排序。已收回已过Source的addition/style改善不可继承suppression、控制不签faithfulness/安全，不含payload；Source/Books原有效域不动。另仅收尾PMTT表“维持潜K”为“准入成立”、DMAT表未来时态为“本次必要仅核”。三处真实SAVE/磁盘增量自读后，再验V3/引用/diff；reader只增量actual读回与QA后签唯一FINAL，不重整稿/Methods/POST/DAY。
