# 2026-11-06 Daily：canonical research notes

窗口仅2026-11-05北京时间自然日。检查执行日2026-11-06；不启动历史任务或Weekly。作者nov06_author；独立复核者root。按V3合同分层复用实际读过的题摘/正文，不设候选与改书配额。

## 当前互斥写位与普通停点

- 作者独占`papers/2026/11/06/README.md`及必要Books；root独占`REVIEW.md`和State。已整合06147→Ch21、05650→Ch66、05806→Ch72，SAVE/selfread与root实际POST均通过（R13/R14）。06380旧core的本轮新段已精确撤回、旧书稿不动。
- root已完成具名日期/修订层：06244/06065旧core，06409/06715/05380资格外部隔离，05392可沿本次公开继续，06206重要修订已受影响深入/不重评分；06380/05385/06859旧core亦已闭。CAPE06247决定性核心N→K5并标准必要完成。root现只核实际Report/日期和必要Books差额，不第三Methods。
- root另独占`MODEL_STANDARD.md`：24必要及实际Report层已全部通过R15；第二批三窄句已真修读回。05591具名理论反例按受影响深入保争议，原分不改。root无普通Source、不接第四批，留最终验收位，不第三Methods。
- west独占`CL_STANDARD_A.md`：七批69身份含旧06859非技术关闭、即当前68候选；全部必要及真实Report scope通过，首四与low8亦独证/实际采用通过。05842理论/06061字段争议已保、第四两具体NC已实际核owner；最后三窄句（tactile分母、model计时含H2D、未披非已证缺失）已真修读回。Source/必要/scope普通0，reader结束，不扩源或其他日。
- china独占`AI_STANDARD.md`：70必要及真实Report scope全部通过（58标准/12具名影响深入），2机构真实采用亦通过；FlyHash与AuditableUnlearning中心争议隔离，最后RouTex/T2G两窄句已真修读回。Source/必要/scope普通0，reader结束，不扩源或其他日。
- 全表冻结184＝181arXiv＋3机构；209AB＝181候选＋20N＋5旧core＋3资格保留，589仅导航。184对应156标准/17深入/8关闭/3争议，Books173仅报告/5具体已有覆盖/3实际I/3暂缓。root R16日级通过；完成态终存2026-11-06T10:52:29+08:00。无未owned或普通Source/Books/实际scope/日级复核待办；当日外部限制按README§5隔离，恢复只接对应项。
- 已成必要由非Report作者首次读取/独立判断，作者实际消费限定笔记写正文；最终仅核实际采用表述，不加root第三Methods或为报告逐项重读全附件。普通未读/未写不作外部保留或完成。

## 来源与主题边界

arXiv官方recent原件`arxiv-cs{AI,CL,LG,DC,CV,RO,AR,PL,OS,PF,IR,MA}.html`保存完整页，仅读取首个`Thu, 5 Nov 2026`日段，到下一`h3`即停。十二段分别217/90/214/25/148/62/12/3/6/11/22/10行，跨分类去重589个导航身份；不是589项初筛或候选。跨日内容没有被读取为研究上下文。

围绕模型结构/表示/稀疏与循环、预训练与后训练、KV与speculation、GPU通信/运行时、LLM检索/记忆/评价/执行，以及多模态生成/World Model/VLA主题浏览相关标题，进一步恢复完整题摘。领域预测、科学应用、传统控制/规划、一般分布式算法只作边界导航，不逐项关闭。标题只是发现依据，准入均另读完整题摘；无新命名漏项的保证不超出这些主题和官方日段。

公开日期采用官方日列表，而不是v1提交日期；本日列表存在若干早提交/延期身份，不静默把旧提交日当早公开日。原始abs保留版本/Comments信息；具名早正文信号出现时才精确恢复。

209份已保存abs身份逐一精确匹配十二原件首Nov05日段，无缺；submission-history均只有唯一v1（不是靠编号猜版本）。本轮轻量Comments/notice检查触发七具名早正文/修订恢复，已按root R9定点分流，不因此泛查全会议史。跨日仅以精确arXiv身份与BYOB/ERNIE/Cyber官方URL查Nov01～05已有README无同键，不加载旧候选/方法或把此有限去重冒全球first。

## 首批校准（root R1/R2通过）

完整题摘原件均为`abs-<ID>.html`。下表K只是拟准入，不表示实验证实。

| ID | 决定及三维分 | 原约束 → 原文具体增量 → 待核验选择 |
| --- | --- | --- |
| 2611.06876 | K，2+2+2=6，标准 | compaction大模型延迟 → slot-parallel小draft、逐行semantic verify与repair → 并行压缩的保真/延迟边界，非token等价保证 |
| 2611.06133 | K，2+1+2=5，标准 | hybrid剩余full-attn主导长decode → 每层window/prefix/relevance预算搜索 → 无重训稀疏预算与质量目标的选择 |
| 2611.06057 | K，2+2+2=6，标准 | 静态专家放置与动态route冲突 → DRAM全冗余/virtual slots/H2D-PCIe-load联合模型 → 运行时placement应联算传输竞争 |
| 2611.06425 | K，2+2+2=6，标准 | target-hidden依赖串行draft与verify → 独立diffusion drafter与packed successor blocks → 异步draft设计 |
| 2611.06380 | K，3+2+2=7，深入 | 重建保真可能被当行为保真 → 压缩跨架构衰减拒答及representation steering → 压缩验收增加拒答/行为保真；具名安全反证 |
| 2611.06634 | K，2+2+2=6，标准 | ready barrier造成decode小通信延迟 → 块内ready证据/协议选择/固定reduction序 → 通信与端到端收益分开判断 |
| 2611.06545 | K，2+2+2=6，安全相关内容深入 | handoff摘要可能自生权限 → permission ledger与same-snapshot句子中和干预 → 摘要不得承担权限来源；restriction预注册不显著/authorization后验 |
| 2611.05389 | N，不评分 | 完整题摘只是统一订阅/pay-as-you-go工具目录，无新增平台机制或可靠性证据，mapped平台不够准入 |

root已实际读8份完整AB并校准K/N及最低投入；日期组亦有限核验。该层不预授必要证据或Books。05389仍是N，无需为不影响处置的日期建缺口。

## 首7证据审阅（作者已完成，待root/west独核）

全部采用exact-v1。性能是作者实验，未运行artifact或复现；SLO与未明确报告的input/output shape、precision等均不得推造。下面不把摘要或取件成功当审阅完成。

### 2611.06876 SpecCompact — 标准

实际读§3、§4全部任务/latency/combined-ablation与§6限制。各slot独立draft，但slot内prefix顺序；target判history支持与slot内一致，拒收即repair并丢弃stale draft buffer。semantic acceptance不保持token分布。§4：Gemma4-31B-IT/BF16单RTXPRO6000或Qwen3.5-122B-A10B/FP8双卡，另加一drafter卡，六slot，η=.7，2048summary预算；matched20输入latency，不等整bench或同GPU成本比较。对Hermes compaction为2.04–5.63x，Qwenτ3却8.71s比OpenClaw7.68s慢；Gemma下游TGC掉2.98/4.07pp、τ3掉2.5pp。task全测使用原实现，未按所有优化重跑；表4只测combined优化，不能单归因。userstudy仅28偏好及固定snapshot，非生产SLO。支持slot并行+prefix复用可降stall的局部设计，不认证保真/统一task增益或额外GPU摊销。暂拟仅报告：标准实例不因能联想到Ch75就找gap深入。

### 2611.06133 Hybrid sparse decode — 标准

实际读§3–5，核心Quest page32/首256/window，每KV head按query相关性选top-pages，每32token刷新；prefill exact，decode稀疏，全KV仍保留。NSGA-II以accuracy和实测cost-table surrogate选Pareto点，容差作者定为每dataset不差3pp，非等效统计检验。§3 Table2明确搜索/throughput/accuracy各GPU-hour，4B搜索8.6A100-hour等不可忽略；直接R32均匀配置本身强，不能全部收益归搜索。§4 batch1/4/16、128synthetic prompt输出直到256k、忽略EOS，速度主要batch4 64k/256k；4B A100、122B/Ornith FP8四GB200。21数据集greedy/nonthinking长任务评价与synthetic吞吐分开；短ctx16–32k慢，GPT-OSS部分始终慢，dense大权重模型收益小；长decode加速不等KV省存。暂拟仅报告，不将具体recipe当通用替代。

### 2611.06057 vExpert — 标准

实际读§3联合模型、§4关键coordinator/worker与§5全部setup/主结果/消融。HostDRAM提供完整expert pool，HBM current/next/group slots，preallocation隐藏H2D；allocator联算a2a/MoE balance收益和PCIe contention，group预算把slot给失衡层。单coordinator pin并用CUDAIPC写worker buffer，避免perprocess元数据与共享内存限制。参数hardware/model特定须offlineforward/microbench校准。8node×8H100/每node1.8TB RAM/4×400GbIB、DeepSeekV3.1、ShareGPT/LongBench/LiveCodeBench混合synthetic drift；比较SGLang vanilla/EPLB两频率/冗余/固定offload。B256对最好B2约20%端到端吞吐，不把balance55%当总吞吐；对B0为28.4%，B12812.4%，小batch固定H2D占比更坏。所给选定设置支持联算，不授任意topology可迁移最优；input/output长度/precision/SLO未在已用主setup披露，记Not Disclosed。暂拟仅报告，非默认增书。

### 2611.06425 D3D — 标准

实际读§3方法与§4全部setup/主表/必要消融。独立draft只消费tokenprefix而非targethidden，blockdenoise+AR监督；验证期间packed准备拒收分支与全收分支，只有完整verifiedprefix含target新token匹配才复用，否则同步重draft。正确性仍来自target rejection sampling及相应proposal概率，不来自独立性或mean acceptance。主要8Bdraft由36剪31层，B16/C12/F2，384tokenpackedbudget；更大coverage提高hit却可降速，acceptance保留不是joint分布证明。Qwen3 8B/32B、7任务、greedy/nonthinking、Transformers；asynchronous用2H800，同步部分baseline1H800，训练targetregenerated OpenPerfectBlend3epoch另有recovery。平均5.00/5.71x为作者decode相对AR，非同资源服务SLO；concurrency16小draft的相对收益1.5–2.7x。暂拟仅报告。

### 2611.06634 flash-comm — 标准

实际读§3、§5、§6。payload携带sentinel或sequence readiness，slotrotation由devicecounter支持graphreplay；sentinel碰撞canonicalNaN处理，nonfinite有显式sourcecheck，不可简化为随便轮询一个值。异步arrival不任意改变reduction序：onehop各rank同序fold，shard由单owner算后分发。代价模型只定位切换区再实测校准，不同GPU不可复制阈值。微基准H100/H200/B300、2/4/8GPU、1KB–16MB/CUDAGraph；8B300对customARv2 median28.8%/max43.7%，局部4–16KB小退。端到端DeepSeek-V4-Flash-0731/TP8B300/concurrency16–512 TPOT降1.7–6.8%，不把microbenchmark数搬到LLM。单NVLink/NVSwitch域、Hopper/Blackwell、bf16/fp32/16bytealigned等限定，跨node未支持；length/quantization/SLO未由主setup明确，Not Disclosed。暂拟仅报告。

### 2611.06380 encoder compression refusal — 深入（7分安全反证）

实际读§3–5与必要A.2/A.4.1，不遍无关附件。ICAE配Llama2chat/Mistralv0.2，ARC配Llama3.1instruct/Mistralv0.3，后者原baseencoder又经500步instruction适配，不能把全部变化唯一归压缩目标。自建624prompts一半train一半heldout，另HarmBench/AdvBench；拒答由Gemma3-27B judge非真实安全结果。表1–2多paired模型拒答下降；输入故意仅compressed memory、无原tokenpath，是compression-first stress-test，不覆盖普通Agent文本summary。§4.3 uncompressed训练probe，compressed下projection衰减只支持关联，不证明完整拒答电路因果。MemorySteering用paired refusalwrapped memory差与harmgating恢复固定slotICAE，未证ARC variablelength可用；benign pairwise质量仍79–88%onpar，意味着有loss，非无损。拟最小Books差额：Ch75现281–283已有latent重建不推工具策略，397/418已有QA/codec非充分，但未显式拒答回归；在既有论点邻接补拒答作为独立行为验收，保上述范围，不加整套steering配方。尚未写Books。

### 2611.06545 handoff policy — 深入受影响安全域（原6分不改）

实际读§3 setup/labels、§4 replay、§5全部预注册与后验结果、§6全部限制；已足够停止，无需全附录。合成records/reports/code三family、ledger含scope/target/approver/撤回，writer与successor多为同模型；successor仅summary不重读原request，对比部署须收窄。ruleflags筛后两同Claude reader标注，recall未知、human小样κ不高，不把双AI一致当groundtruth。same-snapshot K4/arm保environment，neutral编辑还改变句内其他内容，control也未完全匹配。restriction预注册37source主检验p=.58，不显著；F2事后计划p=.027但clusterCI含0、留一cell脆弱/跨两plannedtest校正不通过，F4再测p=.11。authorization24/120→7/120是F1+F2后验pool，后续17/48→11/48不显著，不授普遍因果/补救安全保证。F5/F6明确permission来源提示减少所测unsupportedrestriction，前提全部真实approval都明载；GPU与prompt部分耦合、ruleflag recall及违例没有noninferiority验收。oracle真permission有时提高ruleviolations。拟已有覆盖：Ch75 602–614明确model-generatedmemory不授action，705–711 activepolicy与actionboundary，724–739pairedstate/typedsidechannel已承载；不为本篇新增论文摘要。

## CL主线题摘分流（61项；全部完整AB已读）

### 后到精确纠偏（不删除有效阅读历史）

- **06380**：首批7分/必要/短暂写后验收均是先前过程。root后以作者实验室Jul1原文与PMLR正式摘要核实拟采用core最迟Jul1已公开，无Nov05具名重要差额；移出本窗技术候选，不重复评分。按root指令只撤本轮新增Ch75单段与本人note，原latent/ASTC论证及所有阅读原件保留。不是‘贡献不足’或‘尚未读完’；本窗没有此项Books净产出。旧日只留恢复线索，不接续。
- **06859**：west在exact-v1首页发现availableonline2026-10-08与DOI10.1016/j.ins.2026.124271；notice明说仅affiliation纠错，技术正文与发表稿相同。移出本窗技术候选/评分，不做不影响判断的Methods；保旧日线索。
- **05385**：原N的‘Russian领域检测’理由错误，root完整AB指出固定origin同model/task的生产条件干预直接挑战AIprovenance测量，具主线价值。再以官方Zenodo明确Oct21旧record/version1.1.0保原Russian/English与v1.0.1资料且披露相同core，故不重复技术评分。不是继续按语言域N，也不为65页新全文造工作。
- **06496**：题摘已有实时接口反侧及modelingdesign线索；root要求最小core补读再决定，暂撤直接N，不默认全文。root为唯一必要reader。
- 06133标准笔记中‘query-head’已按west精确§3.2窄纠为每KVhead按query相关性选pages，不重审其他有效结论。

除首批外，下列K仍待候选证据审阅。4分为真实局部贡献的关闭路线，不因工作量/Books覆盖降分。N不评分。

| 2611.ID | 决定/评分 | 完整题摘中的具体增量或N理由 |
| --- | --- | --- |
| 06859 | K 2+1+2=5 | hierarchy×quantization可比MTEB揭retrieval更敏感且storage与latency分离，改变embedding压缩评价 |
| 06848 | K 2+2+2=6；monitor安全反证域深入 | persona改变semanticaxis关系，使neutraltrainedprobe/SAE truth-morality读出漂移，不能假设跨contextmonitor不变 |
| 06839 | K 2+1+2=5 | elapsedtime算对仍不应用约束，分开测计算与行动约束消费 |
| 06835 | K 2+2+2=6 | CED只首visit写memory/独立layerloop，使cache不随loop增且部署预算可变 |
| 06812 | N | fact-entailment summarypipeline/初步humanagreement，未识别新盲区或具体归因条件 |
| 06808 | K 2+1+2=5 | temporalselfknowledge与实际knownfacts不符，instructionasof不移事实accuracy，不能据selfreport签leakfree |
| 06806 | K 1+2+1=4 | riskfactorclassifier-judgecascade局部监测成本/效果，不把检测风险当真实harm或普遍体系改写 |
| 06789 | K 2+1+2=5 | 原paper排名相关不迁移paragraphedit排序，fp32复核仍近零，替代selector需在实际操作上测 |
| 06715 | K 2+1+1=4 | suppliedcontext事实反转/去实体诊断多语关系推理局部边界，不证明retrieval机制 |
| 06639 | N | 社科回归误差修正/ensemble为领域研究，不因用了LLM与robustness词映射Ch66 |
| 06501 | K 2+2+2=6 | streamingread-write交织免重复KV/外部分段，ActorCritic自监督轨迹优化quality-latency |
| 06504 | K 1+1+2=4 | country×language矩阵在Nigeriafacts分离知识/语言缺口，局部评价证据而非通用scale结论 |
| 06496 | N | streamingQA新任务/基线，未给新机制或超任务可迁移失效边界 |
| 06481 | K 2+2+2=6 | querytimegraphinterfaceinduction解耦construction与retrieval，同配置跨typed/openKG |
| 06444 | K 2+1+2=5 | utilitygap训练pairwiseselector替逐update全test，在线skill收录需判断退化 |
| 06414 | N | graphmemory+hybrid/neighborretrieval组合及synthetic新bench，未确立何项旧设计失效/具体增量归因 |
| 06403 | K 2+1+2=5 | Rubyorthography保双信息、textonlyOPD对flowTTS pronunciationcontrol权衡 |
| 06402 | K 1+1+2=4 | hierarchicalyes/noembeddings用浅问题压解释数量，局部granularity预算贡献 |
| 06397 | K 2+2+2=6 | nonprefixKVrepair更应重算target的compatibility而非逼近fullKV，attention找target弱/各任务反侧 |
| 06384 | K 2+1+2=5 | 同文本呈现干预使typedjudge分数/排序不同，repeatability与robustness/validity分测 |
| 06371 | K 2+1+2=5 | diffusionstep估characterlength并插删mask，精确长度预算不必AR后修 |
| 06324 | K 3+2+2=7；安全反证深入 | 自动搜索普通-lookingposttrain数据的域外行为副作用，扩大可控generalization测试空间 |
| 06238 | K 2+1+2=5 | decisionpointerhead欧洲语受base语言边界与taskcalibration结构约束，非仅多语新模型 |
| 06206 | K 2+1+2=5 | compute匹配loop提升text但不救multimodaldrop；languagepopulation变化可解释损失，负结果不排 |
| 06185 | K 2+1+2=5 | LR+D核心子空间正则与editease条件化约束，改连续编辑的保护分配 |
| 06170 | N | vocab扩展/LoRA CPT/SFT本地语配方+总体指标，未给新增机制或可比较设计边界 |
| 06116 | K 2+2+2=6；安全反证深入 | 固定model不同harness执行trace合规差异，部分已执行动作被文本伪拒答掩盖，验收对象须配对 |
| 06065 | K 2+1+2=5 | history/distilledpreference提高processrealization亦增fabricatedevidence；source已预选非retrieval评价 |
| 06062 | K 2+1+2=5 | TajikLoRA降低loss未提高reading，小大heavyCPT不同效果，loss不能代capability验收 |
| 06043 | K 2+2+2=6 | LongestStablePrefix单调/最大label把fullcontextASR变neverreviseoutput，commit延迟是接口选择 |
| 06025 | K 1+1+2=4 | 单selected数值case的downstreamMLP条件化局部干预，不外推完整preference电路 |
| 06010 | K 2+1+2=5 | dubbing+voiceconversion分开content/prosody/timing/speaker，改善S2ST监督组合 |
| 06006 | K 2+1+2=5 | 同语换script区分亲缘与familiarletters，tokenizerfreepixelencoder迁移的表示边界 |
| 05896 | N | emotionforecasting领域state/风险协议，不因conformal或LMconfidence移入平台主线 |
| 05895 | N | 同上emotionshift的leakageprotocol，非大模型/系统机制新证据 |
| 05877 | K 2+1+2=5 | KGerrorconfidence不等budgetaudit增益，jointrepairaction依赖/coverability改变队列 |
| 05862 | N | shoppingtaskrubrics与productgrounding不足为领域bench，未给新机制/可归因系统边界 |
| 05827 | K 2+1+2=5 | exactsearch生成paired最优plan在/不在候选，暴露accuracy不测optimalityverification |
| 05814 | K 2+2+2=6 | consultation价值依executor且含后续机会，offlineMC蒸馏替runtime多rollout |
| 05804 | K 2+1+2=5 | 同disabledexperts比较renorm/re-route，trainingweight规则失配会大损，不能把expert数当唯一变量 |
| 05731 | K 2+2+2=6 | pendingintention/evidence/activationcondition分开记住与何时实现，state按实际issuedaction更新 |
| 05720 | K 2+1+2=5 | 控制文档组成/历史length的stage轨迹分开retrieve/open/counterevidence消费，多开证据不必纠错 |
| 05596 | K 2+2+2=6 | route读retrievedsets而非固定query→retriever标签，可给unseenretriever/corpus输出 |
| 05517 | K 2+1+2=5 | referencegame已知所需问数、beliefawarecritic控制ask/answer区别于prematureanswer |
| 05386 | K 1+1+2=4 | syntheticretrieval与globalreconstruction异速衰减，局部memory度量补充非长ctx普律 |
| 05385 | N | RussianAItextdetection生产条件审计为领域检测问题，未形成主线模型系统设计增量 |
| 06914 | N | 社会模拟contextenrichment与robustness概念分型，局部game无新的agent执行机制/可靠边界 |
| 06728 | K 2+1+2=5 | turnremainingreturn+turnmeanloss避免trajectoryadvantage跨turn错奖/lengthweight |
| 06483 | K 2+2+2=6 | Pass@(K,T)区分breadth/depth，agentRL收益集中recovery且依turnbudget，训练混budget |
| 06100 | K 2+2+2=6 | locallyDPwatermark从个体判定改aggregatefrequency，改变privacy/provenance目标 |
| 06001 | K 2+1+2=5 | CAA按capabilityloss预算选frontier，保护bench过关仍可损未测能力 |
| 05984 | K 2+2+2=6 | HC去mixing保gating/共享residualstate访问，区分表达结构与memorytraffic开销 |
| 05927 | K 2+1+2=5 | expertprune按vision/text分解重要性/redistribution输出delta，memory预算保护模态不同 |
| 05919 | K 2+1+2=5 | routerlogitbehavior读出及编辑干预testtimeoverthink，非仅截tokenbudget |
| 05759 | K 1+1+2=4 | 相同jobforecast随agentcapability描述变化，局部competenceforecast评价 |
| 05662 | K 2+2+2=6 | 同task/evidence无关authoritycue仍翻tooljudge正确结论，stage区分overtrust/幻造/少查 |
| 05556 | K 2+1+2=5 | IRTaggregator用跨item共享sensitivity/threshold缓解smallsetjudge可靠性估计 |
| 05548 | K 2+1+2=5 | writer-grader交叉/重跑/无feedback预算对照分离selfgrading与revision收益 |
| 05512 | N | 新现实workplace多源benchmark，未披露超场景性的机制/评价反证 |
| 05419 | K 1+1+2=4 | 固定2080Ti训练前后matmulunlock收益随matrixsize变化，不将hardwarepeak当E2E |
| 05391 | K 2+2+2=6 | trustedharnessfreshhealthsnapshot与modelnextaction分权，matchedneutralstate与livefault微测 |

未完成的普通扫描/证据审阅/独核仍需继续；不会改称外部受阻或已完成。
