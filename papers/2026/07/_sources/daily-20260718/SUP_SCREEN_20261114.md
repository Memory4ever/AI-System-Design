# Jul17 自然日主题导航与贡献判断

所有当前文件由作者 `/root/jul18_supp_author_nov14` own；REVIEW 唯一由 sole reader own。宽列表1188条 DataCite registered NAV（两页1000+188），以及 cs.CL 月目录1833条均不构成逐项关闭队列、有效贡献或本日论文数。发现边界为ROADMAP模型/训练/推理/Agent和多模态系统主题；仅相关或含糊线索读完整题摘，明确领域应用标题可止。

## 首批准入校准待sole

以下题摘均由精确 abs/v1 页读取全题摘及当前submission history。v1请求页显示后版摘要的风险另以精确HTML/PDF处理，不把网页版本选择当历史逐字证明。

|ID|拟判|原约束→实际增量→改变的选择|最低审阅|
|---|---|---|---|
|2607.14647 D-cut|P|长draft在高并发浪费verification→跨request置信度剪枝＋环境成本模型→批验证不以最大MAT为唯一目标|2+2+2=6，标准必要；INFER-SPECULATIVE-DECODING|
|2607.14541 Atrex|P|合成kernel正确率忽略production占用与fallback→trace-weighted roofline及真实生成核检查→代码生成评价需分开pass与有效kernel|2+2+2=6，标准必要；PLATFORM-EVALUATION-SYSTEM（owner名待ROADMAP精确映射）|
|2607.14516 RK-Adam|P|高阶优化器按step对比掩盖grad成本→等gradient预算＋固定step/控制器反事实→不能以更低train loss认定更好优化选择|2+1+2=5，纠错/反证仅其必要域深入；TRAIN-PRETRAINING|
|2607.14390 Git memory|P|检索排名好不保证答案充分、无门episode注入可降质→区分seed与assembly并做confidence路由→memory不应只优化retrieval指标|2+1+2=5，标准必要；AGENT-MEMORY|
|2607.14952 LongStraw|P待精确v1|长prompt RL存量图随group分支放大→无autograd公共前缀状态＋分支replay→显存容量与完整梯度正确性必须分离。abs当前有完整训练正确性未完成信号，不取后版替代v1|2+2+2=6；先精确v1/版本信号必要域，非遍历全版本|
|2607.14989 OmniaBench|N拟|完整摘要给跨场景taxonomy/task/routes、低pass与规划弱点，但未具体指出相较现有评估改变哪个重要判断的诊断/混杂因素；规模和难度不自动准入|不评分；如sole发现具体新评价盲区再定点|
|2607.14396 CatalogAgent|N拟|完整摘要是catalog属性场景内generator/evaluator冲突由supervisor调解并总结入上下文；没有明确新记忆/可靠性机制、失效条件或足以改变既有判断的对照证据；不因业务场景本身排除|不评分；同类组合局部收益不是自动拒收理由|
|2607.14097 RegNetAgents|N|标题明确cancer genomics领域研究，ROADMAP暂缓AI for Science，不借Agent重引入|标题止；日期未核，不评分|
|2607.14835 Real Estate Re-Ranking|N|标题明确地产检索应用，未出现主线机制或纠错信号|标题止；日期未核，不评分|
|2607.14166 Stop Means Stop|日期cue|全题摘具有effect-gate/cancel/replay具体安全反证；v1 Jul15提交但registered Jul17，单独不能把跨日区间裁为Jul17。先读官方Jul17列表/精确原件定日，不先确认为当窗候选|有安全信号不能按普通N关闭；暂不评分|
|2607.14106 TTCD|日期cue|v1唯一记录May7（ID月冲突），现abs另有Nov4 v2；旧NAV Jul17登记不证明Jul17首次公开。只定点恢复该身份日期，不扩所有假想旧稿|暂不记当窗P|

首批已交sole校准（见REVIEW R2，实际编号以sole文件为准）。方向通过5P；两个拟N不可按摘要漏写具体条件而关闭，现按具名证据局部恢复：

- 14396 作者亲读v1 §2.5，明确golden非退化约束，§3.4/Table7需继续本人核；改P 2+1+2=5，采用命题是冲突样本提炼prompt需要独立回归gate，不是新业务场景本身。
- 14989 sole指出§4.2/4.3 Overall不能分辨tool efficiency、Pass@k与Pass^k分离；作者将亲读必要域再判，不按题摘缺少实验细节直接排。
- 两例只重开“摘要只列组合/benchmark，未明确具体条件→N”的同理由子集；不把NAV转全筛队列。
- 14647 本人已读v1方法§2–3、§4.1–4.4/Table1–2，及Appendix B/C/D的distribution、pipeline profiling与serving必要域。当前proposal-inclusive confidence若直接接RS会把p(A)=.5变.55；shifted score还需要causal stopping或history-fixed K。实测deterministic drafts＋target-only verification；不从greedy吞吐外推通用RS正确性。作者结果并非每配置全胜，Qwen3.5-35B-A3B个别case有损；profiling为整个spec step，prefixcache/async disabled。未复现。

## 第二批精确v1题摘已读

14698/14499/14962/14386/14651/14236/15065/14895/14522/15142/14252/14480/14497：都先由DataCite作NAV，再实际读保存的精确HTML v1题摘；其中后版数字/措辞不同（14698 v1 47.5%、97.5/92.5；15065 v1 30+fps/17×；14895 v1<$3），不得抄当前摘要替代。下步逐项贡献说明与必要域，未授Evidence完成。

第三批只读DataCite当前题摘作潜线索：14345/14945/14306/14186/15263/14852/14711/14169/14119/15178/15278/15277/15267/15257/15253、15232/15200/15193/15175/15163/15161/15143/15115/15053/15004/14974/14966/14947/14921/14919、14898/14890/14888/14811/14791/14777/14765/14739/14695/14682/14672/14642/14635/14630/14618；有后版者仅NAV，不能作为已完成历史准入。14345等15份精确v1HTML已保存，但尚未本人读，不把保存等同读取。

第二批实际准入如下，待sole分批独核。下列date全部已读精确DOI记录的唯一v1字段、arxiv.content/findable/registered，按已独核公告规则组合在Jul17；registered两页原件可逐ID查。除拟采用命题必要的当前安全/修订说明，不遍历后版。

|ID|贡献链与拟评分|处置层|
|---|---|---|
|14698|光照增强可误把任务所需颜色也去掉→v1灰度诊断＋保chroma防御→robustness不可以牺牲具因果任务属性；2+1+2=5|具名反证/安全域深化，VLA|
|14499|静态单问低hallucination不代表交互可靠→图引导examiner/gradee/grader与history累积实证→需多轮及premise拒绝测试；2+2+2=6|标准必要，evaluation|
|14962|单样本reward趋同→多轴max@K只奖励提高该轴group最大值样本→group credit可促进mode覆盖而非同质高分；2+1+2=5|标准必要，RL与生成|
|14386|初始plan影响后续轨迹→生成N/选M后并行聚合并对策略消融→test-time预算需分generation/selection/aggregation；2+1+2=5|标准必要，planning；采用v1不抄v2全局最优宣传|
|14651|逐条write-time干净不保证联合/trigger检索安全→L1/L2/L3与influence分解→读时上下文组合也是memory防御边界；2+2+2=6|具名安全反证域，memory|
|14236|vision action chunk接触反应迟→copied expert＋zero-init force cross-attn＋causal memory/DAgger→保初始prior同时学chunk内力反馈；2+1+2=5|标准必要，VLA|
|15065|world-model多步采样压制action search预算→action-conditioned drifting训练/单步rollout→生成开销与决策收益须共同量化；2+2+2=6|标准必要，world model|
|14895|无reasoning trace SFT可破坏reasoning模式→SFT后与原RLM按ratio合并→适配质量与reasoning保留可分阶段控制；2+1+2=5|标准必要，SFT|
|14522|dLLM GRPO仅terminal/昂贵轨迹likelihood→CTMC控制与连续时间policy gradient/采样trajectory→允许中间advantage且明确ratio参数化；2+2+2=6|标准必要，RL|
|15142|强MBRL agent不等于可单独模拟world→freeze＋异源policy/zero-shot训练揭露ball失效及CGSReg→agent分数不代替world fidelity；2+2+2=6|具名设计反证域，world model|
|14252|被动clip或static graph不维持经验state→typed stores＋online edit/offline consolidation→持久经历应评价memory-grounded新目标planning；2+1+2=5|标准必要，memory（非把预测world state当事实）|
|14480|多语言pairwise准确不保证threshold一致→同义样本23语与global accept gap→judge排序与跨语言绝对校准必须分开；2+2+2=6|具名安全/评价反证域，evaluation|
|14497|ego graph以现成视觉模型解析空间关系供VQA，为局部输入接口变化；1+1+2=4|P已关闭：身份/Jul17日期与新旧图增强关系已核，当前公开题摘未确立可供全书采用的跨任务机制/条件，不以单任务8pp效果推广；仅报告|

除14647外以上尚未本人完成标准证据，不以准入表代替审阅。14497若sole发现具体漏掉的可改变设计证据，仅恢复此项。

## 第三批精确v1题摘准入

本人已实际读下列精确v1 HTML完整abstract（14169的第一次抽取误碰公式“1”而截断，已修helper并重读完整abstract；未把截断当完成）。当前版本/元数据只作日期和信号参考，不抄后版结果。只有明确潜贡献/成立条件才送证据，不因模型或系统名自动收。

|ID|具体准入链与评分|边界|
|---|---|---|
|14345|按用户事实问题回答可被模型自身价值偏置且不披露→成对values/披露测量→alignment不只sycophancy与拒答；2+1+2=5|具名安全/评价反证必要域|
|14945|concept erasure可被adapter绕过→inference attention抑制/重平衡→安全策略还需在生成过程做条件控制；2+1+2=5|只核受测unsafe概念与保真反侧，不采“ensures deployed safety”|
|14306|用权重解释行为忽略语料条件分布→ENTD与LLM next-token精细比较及长尾偏离→模型/语料scale与行为归因可分验；2+1+2=5|标准；不把CE无约束最优当有限模型必拟合|
|15263|同success不等同总预算→red/blue同费用曲线不同→test-time spend收益必须绑定任务/工具费；2+1+2=5|标准，安全任务作为系统评价，不做攻击实施|
|14852|适应新任务与保旧skill冲突→短长两LoRA/gate＋stochastic replay→任务序列的plasticity/stability/resource选择；2+1+2=5|标准，有限机器人任务|
|14711|full space-time昂贵→spatial local/global与temporal split并给rank条件等价→不能把便宜attention直接当无条件同算子；2+1+2=5|标准；理论只核假设/结论及实验对照|
|15178|跨token hidden只能经词面压缩→middle-layer recurrent link→局部层状态可替全层loop的设计；2+1+2=5|标准，matched data/params不等所有compute匹配|
|15278|streaming与全序列revision冲突→tree latent coarse-to-fine＋SHAP→保全局规划再流式commit的生成路径；2+2+2=6|标准，不由视频任务分数外推world safety|
|15277|prompt条件概率可违反total-probability聚合→partition树的统计自一致测量→persona/aggregate回答需与条件人口分开；2+1+2=5|设计反证必要域，reference-free不等真概率|
|15267|投毒内容需先穿过crawl/curation才进训练→public discussion注入＋HalfLife估计留存→训练集威胁须测入选链，不只payload有效性；2+2+2=6|具名安全域；不执行注入或攻击|
|15257|多agent搜索可能重复loop/覆盖不透明→schema completion/shared frontier/evidence/coverage/failure状态＋pipeline refill→调度状态与引用grounding可单独测；2+2+2=6|标准，不让状态术语自身成为准入依据|
|15253|静态doc utility忽略后续query桥接→删除单doc再重放轨迹的CTU与SRU分离→retrieval评价需区分当步可答与后步导航；2+1+2=5|具名设计反证必要域，相关不等独立/全因果|

本批日期未解决cue：14186 NexForge、14169 CWM与14119 Semantic Register。精确v1全题摘有真实主线潜贡献，但最早界跨Jul16/May至Jul17登记上界；先定点恢复日公告或更早正文，不裁成Jul17、不评分、不当已审重复。14119另有后版“corrected English prompts”具体信号，仅受影响机制域保留，不全版审计。没有任何本批Evidence完成声明。

## 第四批首10项精确题摘准入

作者逐项读精确HTML/v1完整题摘并核精确DOI原记录：本组均唯一v1、arxiv.content/findable，Submitted全部Jul16 EDT cutoff前，官方规则下界Jul17 08:00BJT，registered上界Jul17 10:23–10:28BJT；整个区间同日。实际字段保原响应，helper只复算不替代核原件。当前abs只轻量检查身份/已存在事件信号，不遍历版本史。

|ID|具体贡献链与拟评分|必要层|
|---|---|---|
|15200|只优化masked LM token预测忽略unmask顺序→两阶段token/masking action MDP分解PG→diffusion RL的动作/likelihood项需共同计算；2+2+2=6|标准，核真实mask policy/ratio与对照，不预信SOTA|
|15193|GUI失败后全局重跑易丢已做进度→persistent editable plan及局部screenshot-grounded修复→人类干预需有可检验的执行状态落点；2+1+2=5|标准，六人formative非大规模用户验证|
|15175|概率排名混合频率/语义不独证语法表示→mass-mean probe及跨现象/语言混杂控制→可解码语法与likelihood应分验；2+1+2=5|标准，学习/表示主线，不因传统CL标签粗排，不把probe当内部因果|
|15163|BFM扩大单一数据/架构未必更好→global-frame motion tracking、rollout量×reference diversity及HumanoidTransformer协同→泛行为控制的规模选择需条件化；2+2+2=6|标准，只核受测whole-body控制，不从82%泛全机器人|
|15161|直接模仿teacher混入base已有分布→reasoning-tuned teacher与base的delta作token信号→distillation应区分已有先验和适配增量；2+1+2=5|标准，核delta定义与teacher/base/预算对照|
|15143|setup文档会诱导依赖安装外部代码→name/source/version与harness-model交互反证→pre-install资格不由模型或README签发；2+2+2=6|具名供应链安全域深入，只防御阅读不执行攻击|
|15115|精确故障时点预测信噪低→历史稳定模式的相对GPU风险排序→调度可选risk-priority而非伪精确时间；2+2+2=6|标准，production population/label horizon与在线对照必要|
|15053|多agent连通数不等净协作价值→coalition-size模型和自组织共识protocol/复杂度→异质协作应核假设/通信轮次而非套互联网类比；2+1+2=5|标准，潜贡献在实际protocol/可证条件，非Sarnoff/Metcalfe名词自身|
|15004|occlusion后动作错误会累积→空间/visibility结构接口与闭环恢复训练→须分open-loop预测和自身动作导致的恢复失败；2+2+2=6|标准，shared oracle state history必须保，不认真实无oracle自治|
|14974|多阶段跨模态攻击可能互相抵消→具名cross-modal word选择及简化对照→复杂管线不必更可迁移，需同预算/攻击定义验证；2+1+2=5|具名安全/设计反证必要域，不执行攻击|

本组仅准入与日期层，作者Evidence仍待；不把45份已保存HTML或reader前读变成45项已采用。15232单独有正文印式Aug24具体cue，有限核精确v1 PDF/版本身份后再作贡献/日期采用，不仅凭印式否定已有公告日期组合。

## 后续明确贡献链与代表N（非保存数队列）

本段各项本人精确v1完整题摘已读，潜贡献决定后才逐项核必要域。逐DOI原字段实际读取均为唯一v1/arxiv.content/findable，registered Jul17 02:13–02:29Z、官方公告最早界Jul17 08:00BJT；精确abs题名/v1提交记录一致，无新增撤回/纠错说明。登记上界不作实际公告时刻。下述早稿cue另有限处理，不因后期收录移动日期。

代表N已same sole校准：

- 14672 DSTD：实际增量为LIF/TTFS spike-time solver从输入依赖候选轴改固定M的离散近似与synfire时窗正则，实验是CIFAR/FashionMNIST深SNN。没有建立到当前foundation/Transformer主线的直接状态/训练机制，也未呈现改变模型系统基本设计的主线外突破；不因SNN标签、小规模或数字大小排除。完整题摘可作该判断，未评分、不当候选。
- 14921 RLS：本人另读§4/5/6.1/6.5/7具名安全反证域。成熟positive scaling保持argmax、扰动score仅在VGG/ResNet/WRN的CIFAR/ImageNet定类条件下，迁到token概率采样不保原行为；尚无主线机制或基本设计突破，不凭CNN标签排。保其实际威胁模型返回scaled logits时单次向量归一化即可消去随机m的解析反侧，EOT Square不覆盖所有adaptive攻击、残余ASR/无认证/decision-based无效；这是原公式推断非攻击运行。same sole必要原件独核同意范围N，不把它称完整安全防线。

以下为新增P贡献链，待same sole逐批准入/日期及作者Evidence，不预授Books：

|ID|具体链与拟评分|最低/受影响层|
|---|---|---|
|15232|词表固定使新增语言碎片化→continued-BPE保source分解/copy rows+两阶段适配→词表升级需同时验质量与每token成本；2+2+2=6|标准；PDF首页Jul17已双人视觉核，HTML Aug24差异只采用PDF必要域|
|14966|global prompt丢细节/local prompt丢关联→双模态多粒度上下行prompt路径→跨任务表征需保context/detail控制；2+1+2=5|标准，不以U形名称或17benchmark数量准入|
|14947|纯自蒸馏可固化suboptimal velocity→固定pair线性RF/ridge的混合系数及正负号条件→self-distill收益须绑定regularization路径；2+2+2=6|标准，核原假设/结论与非线性外推|
|14919|复用既有ACP update/permission/cancel至robot UI，局部接口移植；1+1+2=4|初拟D2五分，经本人III/IV-A/C/D/V方法和sole具体准入校准确认无新增cancel绑定/状态机制，改D1四分关闭Only；不是因为审阅费时或Books已有主题|
|14890|agent自报review/test/done不等现证→tracked-state-bound receipt与admission→生命周期迁移须验当前证据；2+2+2=6|正确性/评价保证域深入，不采hash即真或budget完全配平|
|14888|窄域看似正常SFT可能跨域迁移价值偏移→paired ideology/幅度与prompt对照→局部数据通过不代表全域行为保留；2+1+2=5|具名安全反证域|
|14811|静态doc风险忽略query→query-conditioned层次替换/选择→privacy的输入人口与组合预算需随query核；2+2+2=6|具名DP保证域深入，不采未成立端到端DP|
|14791|transcoder可解码不等deception诊断→feature steering/label与heldout边界→必须核被测行为标签和干预人口；2+1+2=5|具名安全/标签反证域|
|14777|长agent终奖稀疏→当前policy分析轨迹提hindsight skill再比较有/无skill token概率→训练时hindsight与部署policy可分责；2+2+2=6|标准，核self分析反馈与真实on-policy/预算|
|14765|常见属性先验压过罕见组合→counterfactual CFG分支强调直接prompt贡献→指导组合的条件而非单靠更强CFG；2+1+2=5|标准，NDE命名不当因果识别证明|
|14739|future feature只给终点缺路径→稀疏2D tracking与feature-foresight交互→VLA可将目标/运动监督分开比较；2+1+2=5|标准，核独立组件/任务反退|
|14695|flow时间条件使部分KV失效→static/sliding/dynamic缓存分区与条件等价→实时VLA须核producer与输入不变性；2+2+2=6|正确性采用域；ICML举行日不是出版日，PMLR实际issued Sep29，不否定Jul17组合|
|14682|grounding任务长reasoning不必更好→identical reward reasoning/direct对照及语义/几何分歧→多模态优化验收需分轴；2+1+2=5|具名设计反证域；workshop accepted不单独定早稿|
|14642|static tools不能评价接口演进适应→11mutation/多版本MCP执行→能力与schema变化须分验；2+1+2=5|标准，非因benchmark新名字入选|
|14635|action loss可能重写继承语言/grounding→instruction-conditioned QFormer接口→表示可塑性与action读出需分责；2+1+2=5|标准，核representation/closed-loop对照|
|14630|逐层量化残差积累→joint跨层error+有限feature统计loss→局部重构与全网络目标可分；2+2+2=6|具名正确性/理论边界域，不采finite stats等于完整分布|
|14618|任意混bit难高效CPU执行→activation-aware allocation与compile-time permutation聚类→fractional budget与layout执行需共同设计；2+2+2=6|标准，只核受测CPU/编译适用条件|
|14611|memory跨session保留会跨信任时点→已植入payload的复用/持久性与外部诱写分开→memory接纳与未来effect门分验；2+2+2=6|具名安全域，不把preplant当全链攻击率|
|14586|3D文本serialization可丢连续结构→frozen encoder/VLM间entity soft-token transfer→representation接口需匹配对照；2+1+2=5|标准，不把所有softtoken都判胜|
|14580|负prompt之外让latent classifier控制局部accept/rollback；1+1+2=4|P关闭Only拟案，已本人补读III/IV/Alg2，不能因AUC<.5改N或抄正面image质量保证|
|14578|teleop leader-follow差隐含接触信息→2×2 target/torque对照→改变action label也会改变观测可识别性；2+1+2=5|具名设计反证必要域|
|14570|任务成功仍可能隐蔽削弱安全→IFG security-delta monitor/同步阻止→完成率与pre-effect监控分验；2+2+2=6|具名安全域，非形式IFC/零风险|
|14568|旧GPU自写kernel ceiling/低bit越快判断可错→vendor GEMM/4bit反退/数值tie实证→端到端归因须拆kernel与算术一致性；2+1+2=5|具名自纠域，不因2011硬件标题排除|
|14552|gold-conditioned正确终值也可给坏推理监督→matched生成指令与prompt反事实→correctness filter不鉴过程；2+1+2=5|具名设计反证域，不泛一切gold可见都坏|
|14548|小GUI模型的数据/环境反馈规模受限→resettable mock factory/失败归因与规划反思→数据量与interaction可恢复性须协同验；2+2+2=6|标准，独立SRC-ARXIV发现，不补Hunyuan受阻目录/不追项目页|
|14547|turn上限截断前常无答案→budget条件与forced-answer边界训练→partial evidence终决应显式训练；2+2+2=6|标准，核train/inference预算与scheduler成本|
|14543|最终task成功掩过程关系风险→pre-action spatial trigger与非空间对照→过程安全和终态分验；2+2+2=6|具名安全必要域，不执行robot任务|
|14528|base准确率高不保等价改写一致→controlled reformulation家族对照→accuracy与family invariance分验；2+1+2=5|标准，核等价性/effort反退|
|14506|RLVR泛化难以量化→PAC-Bayes compression+Gumbel随机性与TinyLoRA/量化→可验证reward泛化须计编码/随机性条件；2+2+2=6|标准，理论核必要假设/最小支持结论|
|14494|lexical候选property可类型不兼容→bidirectional type state/known-incompatible过滤/缺schema permissive→检索与可执行语义资格分开；2+1+2=5|标准，非SPARQL场景本身贡献|
|14493|日志数据存储后可延迟影响LLM→跨log-entry拼接及分层防护反证→trusted query不信任历史数据指令；2+2+2=6|具名安全域，不执行payload或宣真实外传率|
|14485|终轨迹偏好难定位中间选择→module-conditioned人类步骤偏好+SFT/DPO与importance-only对照→局部memory改好不等全决策链协调；2+1+2=5|标准；作者已定点4.3/5.2/6.2确认非仅57K数据规模，DPO额外收益小且不均|

窗外14898 FlashDecoder：官方CVF OpenAccess同题/两作者/同完整题摘与June2026 proceedings正文身份相合，已有更早六月出版正文，不以Jul17 arXiv再收录改变first-public归属；不补造六月哪天、不冒已完成早日审阅。原响应`SUP_RAW_FLASH_CVF_20261114.json`。14695官方PMLR metadata date/issued明确Sep29，06–11Jul只conference，故该accepted cue有限核后不能否定Jul17公告组合；不碰OpenReview挑战，也不为所有accepted论文建立无限早稿请求。

## 本次有界标题补检后的语义待办（不是全NAV队列）

八个主题查询各只有一页、官方CL仅ID相交91标题，实际停止范围见SOURCE。它们相互重叠，原1188/1833不转逐条关闭。以下是标题明确相关或决定准入的事实仍含糊，后续只读完整题摘判链，尚不记P/分数/日期归属或Evidence：

- 核心新命名/系统：14530 xHC、14614 Contrastive Policy Optimization、14557 diffusion-MLP truncation、14908 CODA、14622 ExaGEMM、15123 NIFA、15068 FPGA DSE、14331 history-ad Transformer、14371 SFT-v-ICL congestion。
- 模型/生成/控制：14976 one-step video removal、15094 AlphaWiSE、14886 temporal-KG reachability、14725 BridgeFlow、14455 model-based motion diffusion、14424 ConFlow、14510 VLT、14514 VTM-Nav、14675 cloud-edge robot interaction、14539 collaborative-perception communication、14733 GAttNHP。标签不自动准入，domain使用本身不建链。
- Agent/检索/反馈：14561 MARS、14661 SmartRAG、14903 FirmPilot、14818 CoreForge、14659 automotive interoperability、14709 financial programmatic distillation、14830 Figma decomposed agent、14574 spatial multi-LLM learning、14713 debate feedback、14865 Energy Society、15095 Digital Pantheon；科学应用不通过Agent重引。
- 评价/安全具名问题：15190 IRT、15092 Rubrics on Trial、15081 DataShield、14754 FlowGuard、14573 Payment Integration、15205 MM-IssueLoc、15241 trustworthy VQA、14439 real-world robot factors、14846 voice EQ、14816 multilingual code quality、14673 Kaleidoscope、14660 visual-impairment VLM evaluation、14607 fairness/privacy、14406 group privacy、14479 BioTIER、15166 MedFailBench、14399 honesty instrument、14205 tokenizer privacy、14628 code-security routing ceilings、14905 reasoning-graph attribution、14967 latent-trajectory detection、14729 autistic-writing misclassification、14131 shortcut/length-confound。15176科学可视化literacy与14703病理slide多教师distillation也先读题摘判断是否实际有主线方法/评价反证，不仅按科学词排除。若医疗/科学项只领域应用而无主线机制应N，不因Safety字面自动全深审；确有具名设计反证/安全主线则必要域不能略。

明确范围外标题例（不评分、不为不影响N的日期另请求）：14640电池degradation、15195金融portfolio RL、14875Hubbard量子态、14544牙齿alignment、14410spatial-omics、14951/14678材料物理diffusion、14208星团/14196大气forecast、14708草莓采摘领域流程、14097癌症genomics、14178数学科学发现、14512化学retrosynthesis、14870放疗/14581脑肿瘤报告、14158电网studies；不把这些科学应用通过model/eval/agent关键词重引。通信/OS同名词如15151纠缠通信、15148beamforming、14701天线/14700量子RIS、14383spin-chain memory、15122fluidic hysterons等不是LLM通信/状态，不自动类比为主线。其余含糊项仍按上一列表语义判断，不由关键词决定N。

此前已实际读DataCite完整题摘但尚未精确v1/日期/准入的旧线索继续保留：14456/14443/14431/14427/14423/14408/14398/14367/14340/14336/14333/14327/14309/14285/14280/14277/14275/14272/14256/14250/14242/14228，不能因本次新标题覆盖而丢失；不得冒已P或全Evidence。

日期cue/相关题摘先前已读但未同日：14106/14108/14112/14119、14166/14169/14186及14202/14194/14189/14187/14182/14181/14180/14172/14171/14167/14159/14157/14149/14147/14145/14125。精确日期组合失败只说明当前区间跨日；仍须有限恢复原始公告/更早正文或准确隔离，不改名为零命中。14118/14114/14113/14111/14110/14107/14105/14103/14102/14101/14099/14096/14095等剩余题摘只按已见潜贡献取必要项，非全ID遍历。

## 有界新命名补检首10题摘判断

下列10项本人实际读精确HTML/v1完整abstract（包括15092与当前v2不同的真实v1措辞），并核DataCite精确DOI/client/state/v1提交：registered Jul17 02:12–02:28Z，合法公告最早界Jul17 08:00BJT，整个区间同Jul17。15092当前v2、15190当前v3不抄后版abstract替v1；仅轻查当前事件说明，不全版本。

|ID|原约束→实际潜增量→重考虑选择；评分|必要域|
|---|---|---|
|14530|mHC N>4成本高/收益递减→temporal writeback+sparse update4/dense read16与traffic改写→residual容量与更新/读带宽分开；2+2+2=6|标准，kernel/实测与拟合compute界须区分|
|14614|entropy不区分正确探索与错误混乱→reference-guided/vanilla token disagreement重塑advantage→训练correctness信号需核条件；2+2+2=6|理论/具名正确性必要域，不因作者‘reliably’采用保证|
|14557|diffusion预留EOS尾段浪费→step0 MLP sparsity/SNR定boundary并配hybrid batch→早停判据与真实动态长度成本需共同验；2+2+2=6|标准，不以31倍单数字准入|
|14908|CTC cache落host仍被compute交错拖累→operator分拆xPU/NMP、coalescing/CFG独立支路重叠→cache重用须计通信串行费；2+2+2=6|标准，核模拟/硬件/质量与E2E分母|
|15092|query-only rubric缺效用检验/会惩有效替代→synthetic rubric-conditioned pair与valid-alternative反证筛条款→rubric必要性不能由文字合理性自证；2+1+2=5|标准，仅v1空集演进框架，不抄v2多agent摘要|
|15190|human IRT样本条件不等少model多item的AI矩阵→18k模拟估计器/分布/样本条件比较→rank/item可靠性须与scale工具分验；2+1+2=5|具名评价反证域，理论/模拟不外推全部benchmark|
|15205|repair得分混入patch synthesis→同issue有/无image与VCE paired定位→视觉证据使用与定位/修复能力分验；2+1+2=5|标准，非652数量或低排行榜本身|
|15081|single-model安全方向不稳→多模型safe/unsafe consensus subspace用于filter/segmentmask→数据风险proxy需跨模型/训练效应验；2+2+2=6|具名安全域，不把subspace相似当毒性真值|
|14754|语义scanner把placeholder当泄露→runtime证据与metadata风险分责、schema-valid probes/逐步refinement→执行风险须实effect证据；2+2+2=6|具名安全域，只阅读，不执行任何probe/扫描|
|14439|真实robot因子组合全测昂贵→probabilistic surrogate+active信息增益选试验→局部test节省与未知区域performance估计分验；2+1+2=5|标准，2331trial非全分布可证明证书|

这些是具体潜贡献的P拟案，不是10份已审结。作者尚未读必要方法/对照，不由reader前读代替；当前入表45已成层不重审。

## 14919贡献前误收更正（same sole实读后）

精确v1 III-A–C/IV-B–D逐项复用ACP-defined primitives；三UI/代表session仅演示成熟协议在robot接通，没有新增状态/取消绑定或能修正主线判断的对照。先前把接口接通当D2、又因曾P强留4分的依据不足，现更正贡献前N；不是因费时、访问或Books已有而缩池。保本次已读全部反证，不影响其他两项低分关闭，也不动运行前旧候选（原表为空）。以下完整保留被纠正的补查原表行/原§4作为历史，不继续正面候选计数：

| [ACP for Human-Robot Interaction](https://arxiv.org/abs/2607.14919v1) | 2026-07-17 | 既有协议至robot UI的局部接口适配；1+1+2=4 | 已关闭 | 仅报告：方法核明是既有ACP primitives移植，无新cancel绑定/物理stop机制，不以组合给D2 |

### [ACP for Human-Robot Interaction](https://arxiv.org/abs/2607.14919v1)

精确v1，作者为准入定点读III全/IV-A/C/D/V：ACP session/update/request_permission/cancel放到UI↔robot agent，MCP连ROS2执行，raw TCP承载原stdio协议。三UI互换和一代表session展示局部适配，但没有新增取消执行状态/下游ack机制；P2取消排在平均之外，P1/P3/P4平均36.94s与协议开销不证明cancel-to-physical-stop延迟。‘immediate’文字不是所测硬实时stop保证。

首拟D2五分经实际方法与same sole具体校准改D1：潜增量仅局部接口移植，既有协议组合没有另一份新执行机制，故1+1+2=4关闭Only；不是按主题已有、访问受阻或工作量缩池。终端/file等coding能力不天然适合robot，live telemetry还需协议外机制，不把演示或小平均开销扩成任意硬件互换/安全资格，未运行机器人。

## 同义词补检的三个定点抽样cue

本人读DataCite完整题摘：14264 MonteRET只有CT全局/解剖区域表示、medical-condition/region知识检索和report rewriting，受测改变量为CT报告质量/clinical recall，没有独立foundation-model/通用检索机制或适用条件的新主张，N（不是仅标题含CT而排；该医学应用按暂缓范围，不为N追日期/全文）。14566 CTI playbook统一生成/执行/failure-type-aware恢复、14707 academic harness的2×2 model-harness ablation仍需精确v1题摘/必要歧义核，不能仅标签‘安全’全深审或仅领域标题N；两精确v1入口正在恢复。此仅三个实际cue，不扩66条全队列。

14566本人已进一步读精确HTML/v1完整题摘及§3.4/5.1：真实恢复是四类既有regex错误分类（syntax/dependency/missing-env/timeout），累积logs/revision置prompt、最多三次局部重试，unmatched错误不重试；没有新状态提交、真实effect验证或独立权限机制。对AURORA的收益混合scratch generation-v-working library与额外repair（初始32.90低于60.72，修后65.17），不是新的可迁移恢复边界或主线机制证据。N：成熟分类+带历史重试的CTI领域工作流及execution率，不仅因安全/攻击标签排除；不声称CTI coverage=真实attack effect或授权安全，也未运行任何playbook/命令。所需歧义已得到判断，止此域、不全读攻击附件或追不影响N的日期。14707精确v1 HTML404，正常PDF HTTP200/591807bytes，原稿有限恢复继续。

14707本人已读精确v1 abs完整题摘及PDF p3/5–11，首页真实render核原题/作者/完整摘要，15页v1与后版15→16页有别；不是用v2摘要排除。方法自称成熟七patterns组合，核心是metadata filter→embedding、typed JSON、LLM judge最多三轮、HITL、加权risk加LLM narration、SQLite/audit。2×2确实运行，但只三场景、12 outputs/五人评分，matching因固定embedding本来不受chat模型影响、risk level因固定函数本来不受chat影响，roadmap按typed object/judge字段而非markdown评价；§6.1/6.6明确rubric retarget以使较大模型无法靠prose得分。由此没有一项独立新执行机制或修正主线判断的条件/反证，而是成熟harness满足其结构要求的领域演示，N拟案（待sole对此原件校准），不以高校领域/样本小/文件404或Books已有作理由。保真实2×2和评分范围、不宣较小模型普遍更好；没有独立风险真值/真实institution outcome及全生命周期降本证据，未运行系统。

后到：14566/14707两N均已same sole定点原件通过，14707不再待校准；14264也已全题摘N通过。

## 已列语义cue第一组实际判断

本人完整读DataCite作者题摘：15176 SciVis literacy、14818 CoreForge为N。前者只是标准49题/6model/485human的技巧/任务分组表现与错误归类，没有paired干预或独立机制/条件证据，不能从benchmark换域或texture/quant-estimation得分推出新主线设计边界；不是仅因科学图形名或人数排除。后者是真实MaxSAT solver开发经验，ChatGPT讨论→Codex实现→LLM audit/外部fuzz/人引导是成熟流程，新增lookahead是solver算法而非模型/Agent基本设计突破，未给新执行/验证机制或足以修正主线的对照条件；不因低于手工solver而排，不把有限fuzz无错写形式正确。

14561 MARS、14661 SmartRAG、14903 FirmPilot、14703 multi-teacher MIL题摘含潜在具体接口/权重或恢复链，但决定准入事实仍需有限方法核，未评分/入表。前两DataCite当前v3/v2须回精确v1题摘，后两不以firmware/pathology领域词自动N；14703只核angular-dispersion loss是否新增可迁移监督平衡，不扩病理领域指标；14903只核execution-accepted recovery机制，不运行任何firmware/后续attack工具。

## 上四cue后到有限核心判断（待same sole准入校准）

四项本人精确HTML/v1完整题摘已读（14561/14661不抄后版）；精确DataCite v1分别Jul16 04:40:05/07:28:31/12:23:58/08:04:25UTC，registered Jul17 02:14:45/02:16:54/02:22:06/02:17:49UTC。每个唯一v1/client/arxiv.content/findable原件与前述合法公告最早Jul17 08BJT结合，整个区间同Jul17；current abs已保存，事件说明轻核待补，不因版本号扩全史。

- 14703本人§3：teacher-wise projection与angle error / running teacher dispersion（clamp.05）真实存在，不仅通用multi-teacher。单一监督尺度会令不同teacher贡献失衡→局部angular归一化替代→改变共享distill目标权重选择，拟2+1+2=5；病理数据结果不能直接授主线普遍净益，后续只必要对照/归因，不扩医学知识。原句“小σ不会dominate”不由除法自动成立，采用前保真实公式及边界，不为此自动扩全proof。
- 14661本人§3：reserved output rows不改head维度、仅base-label subspace KD、teacher一轮冻结后晋升，确有label支持与旧/新约束的局部接口；新label塑性与旧域保留→增量classifier而非LLM backbone反复改训，拟2+1+2=5，不靠四模块组合或1.7B-v18倍数字准入。必要评价/实机全费尚未作者读。
- 14561本人§3/6/7：EL+pattern topN+LLM决定hop本身成熟；但gold-entity phased factorial有aug/cls在高N负交互、fullfeature N100/20的token-v质量代价与context window约束，可能具体改变context enrichment/粒度选择，拟2+1+2=5仅此局部条件，不以SPARQL新名字或pipeline组合准入。准入最终取同sole校准；不可把train-set消融当普遍多语机制证。
- 14903本人§4全：typed delta/render/next-exec固定probe，NVRAM key/value/source/guard与三域恢复明确；但没有新增accept/rollback状态或可修正主线判断的可迁移条件，形式化状态/分工只是既有probe-driven recovery在firmware场景的实现，作者拟贡献前N而非评分候选。read-only retrieval与typed限定本身是成熟权限原则，reachability收益不证明新Agent控制/基本突破；安全相关不运行QEMU/下游attack/fuzz。若sole认为实际有新接受/失效语义，只重开该必要歧义，不全附件。

15176/14818 N已same sole完整题摘校准通过。14707另发现Table3称1–5但.80/.90低于量表下限，未解释变换，只作为不采用数值的限定，不改原成熟组合/retarget主线N依据或再追附件。

## 相关标题第二组实际题摘（尚非全部准入）

本人完整读14131/14205/14331/14371/14399精确v1题摘。14205无ltx_abstract container已实际读标题后完整structured Background–Conclusions，不把解析空当无摘要；14131 v1是Urdu两dataset，当前v2英文/讽刺扩展不可回填。14131/14205为跨日日期cue，不因created/reg而裁Jul17。

14399仪器grammar/success-criterion披露与engine真值的matched反证有潜贡献，拟P5（measurement接口→固定player被测结果变化→honesty disposition不能由单run直接推）；14371 explicit congestion/coverage/SNR改变SFT-vICL选择有潜贡献，决定是否为新系统条件仍有限核设定而非被platform profit吸引。14131 length confound与双向transfer、14205 fixed architecture tokenizer泄露比较皆有潜主线评价/隐私条件，日期未闭不先入表，后续只精确原件/必要日期。14331长历史user encoder→featurestore异步cache→短实时模型为成熟广告ranking分工，具体staleness是否有独立新条件待有限核，不因ad标题一概N。

14406 DataCite摘要本身在数学不等式处截断，未当成完整摘要；14424/14455/14479/14510完整DataCite题摘已读，前者training barrier/conditional GP source与negative demonstrations、后者time-centric gradient alignment各有潜一般生成/优化接口，14479只必要risk-tier/控制机制不读生物危险prompt。14455已知动力学analytic-score trajectory优化，iALM+CFS scheduling是传统planner组合，未见foundation学习/表示或可迁移基本采样机制突破，拟范围/贡献前N，不能只因非VLA或robot小样本排；若发现具体新一般方法cue再定点恢复。

后到same sole R89：以上四cue正式均P5=2+1+2、精确日期组合独核通过。14903拟N经实际反证重开：本人补V setup/V-B/C，10,033共同人口/2400s、同DeepSeek V4 Flash底模，leave-one role保QEMU/render/probes，只换相近deterministicfallback；generic Claude Code harness受同evidence/budget/probe但无typed领域接口。这个控制证据足以修正“coding能力可替领域execution substrate”的局部判断，不能只因typed原则成熟而漏掉新验证。原拟N链保留，未曾移除既有真实候选或因费用缩池；其余3P仍只窄机制/条件。此准入层不代必要证据/实际采用。

14903作者必要采用界：RQ2 paired loss实际条件于full成功5256，不自动代表全10,033因果率；general baseline仍不同prompt/actionspace且有231个独有成功，不能称单一能力/全领域支配。291倍是reported token聚合，不含全生命周期/同信息预算；没有独立安全防御或新rollback证明。未执行系统/攻击/工具，RQ4不作为本项目采用。

## R96后到校准与下一小批

14399P5（instrument grammar/criterion披露与固定player对照）、14371P5（统计personalization/显式congestion条件）、14622P6（register LUT与新select/feed ISA支持可行性/成本frontier）、14628P5（synthetic prompt收益-v-real OOD反退/再校准反退）均same sole R96正式准入/精确日期通过。作者完整精确v1题摘已读、四DOI/client/findable/registered与v1/current abs原件已亲核：Submitted Jul15 21:17:42/22:33:53与Jul16 06:38:49/06:45:08UTC均最早Jul17 08BJT，registered Jul17 02:10:39/02:11:15/02:16:04/02:16:12UTC相合；不是created/Updated公告。14628只采用域安全/设计反证深入，不授router或domain-independent机制；ICCAD accepted不作早稿cue。14399本人§3/4.1–4.4/6必要齐，Only实际稿已写；另三必要仍普通。

14331本人精确v1全AB及4.5/4.9/5后N、same sole定点通过：成熟长history encoder→featurestore cache→online ad ranking，报道5day embedding lag .38和6month model age3.40是不同时间尺度，不建立新foundation/system的一般staleness条件；新domain ranking指标/refresh配置本身不足主线贡献，不因广告标签、已读费用或Books已有排。14659全AB仅Ecore/SysML汽车metamodel mapping/merge与结构validation，未建独立模型/Agent验证机制，N经sole全题摘通过；14455按已知dynamics analytic-score+iALM/CFS传统planner组合N，同sole代表抽核通过。与先前13合为当前reader已查N16 identities，但按source/theme/reason分层/具名定点，不是全部N或随机16。

14406完整摘要已从精确HTML/v1恢复（DataCite截在不等式处的原始不足保留）：fixed disjoint group/add-remove-one、zero-tolerant relative error、shifted-log Gaussian的n^-2上/下界与r=1退化情况是真实题摘主张。是否构成主线privacy设计或主线外基本突破仍待有限scope/贡献判，不按DP关键词自动收；current只有v1却Comments称revised exposition/results unchanged，UpdatedJul22不当公告，也不自动全版本，必要身份/内容边界须处理。14673/14660决定是否有新的reliability/online反证仍有限核心，不预N/P；14510一般gradient-scale接口也有限核，不把科学应用本身引回。14424精确题摘待读，其他只NAV相关标题尚未判者不因这一批文件保存变Evidence队列。

## 后到R100–R104实际判断

14673 P5：同开发集judge scope/augmentation反侧，不以persona/rubric组合准入；作者主4–6和原B1–6/Table4–14实际读完。14510 P5只time-anchor norm/confidence正尺度update替代，作者III-A/E与IV-A/D/TableI必要齐；14660 P5只TPAD frame末hidden probe/触发-生成分验，作者3–5/7.1–7.4/8.1–3/8.5/11必要齐，不把whole-video自动当在线。三者唯一v1/current abs/client arxiv.content/findable原件已本人核，Submitted Jul16 07:38:39/02:53:54/07:25:17 UTC，registered Jul17 02:17:10/02:13:37/02:16:53 UTC；结合适用规则最早Jul17 08BJT，整个区间同Jul17，不用Updated代公告。三actual Only由same sole R104通过，当前94实际全过。

14424 P5只violation-gated velocity监督/conditional GP source训练-采样接口，14479 P5只同prompt/grading时间漂移与refuse-permit分验；same sole R102/R103准入/日期通过。作者已实际核两唯一v1/current说明与精确DOI client/findable/registered：Jul15 23:27:04/Jul16 01:52:54提交，Jul17 02:11:47/02:12:58登记，合法下界与上界同Jul17。RSS workshop标签不单独作早稿证；BioTIER只采用安全评价域，不读危险prompt/模型shopping附件。作者各方法及必要评价齐，actual Only已写，待sole读回，不冒第95/96已验。

14406 Better Privacy Guarantees for Larger Groups正式贡献前N：固定不相交组计数的zero-tolerant utility修复/局部privacy下界是真实数学增量，非无学术价值；但未直接改变本项目model training/representation、Agent或模型平台具体发布机制。把任意private histogram类比平台aggregate release不足准入，亦未达到主线外基本模型/系统设计突破门槛。无需为不影响处置的日期继续请求。已暴露双向Gaussian high-order信号由same sole只§7必要核（不把deterministic Gaussian等同随机Algorithm1）；不扩大全lower proof或旧史。R104定点N通过，已核N样本现17identity，非全N。

## 原相关cue25停止边界及后到语义

本轮只既有相关标题25：14514/14539/14573/14574/14607、14675/14709/14713/14725/14729、14733/14816/14830/14846/14865、14886/14905/14967/14976/15068、15094/15095/15123/15166/15241，完整DataCite题摘已本人读到最后15241，不新增术语查询/分类入口；只其中有后版/决定歧义者读取精确v1，不把25全部转methods队列。八主题查询停止点仍原样。宽1188/1833不是分母。

14514/14574/14607/14713/14725 P5链经sole原题摘校准；14539/14573决定歧义本人有限核后P5经R107。14514精确v1原题是Hierarchical Visual-Topological Memory，不抄current Harnessing Cross-Episode Experience；III-C/D/IV-A–E本人必要齐。14574只首轮instruction初始化控制，3/4.2–3必要齐，不泛ToM；14539 III-C/IV-A–B实际同CERPE减EM rotation改善/translation反退，是连续性条件非SALAD/VGGT组合名；14573 3.3/4.1/4.3–4.4同repo paired skill/多method证据失配，不把不同rubric子集当evaluator准确率。四actual Only R108通过，100实际齐。

14713本人2–3/4.1–2/4.5/5、14725 III-B–E/IV-A–C、14607 IV–V/VII必要域齐，三actual Only已写待sole读回，103作者稿齐。七项DOI的client arxiv.content/findable、唯一v1提交、registered和current事件说明本人逐个核：v1全Jul16 03:11–08:54UTC内，合法下界Jul17 08BJT与02:13–02:18UTC登记上界同日；不能用后版提交/Updated做公告。14607有限会议cue恢复：官方CrossRef精确DOI 10.1109/eurosp68448.2026.00048仅published[2026,7]，eventJul6–10、createdJul30各按本义；CCI作者机构原站web同题作者PublicationJuly30（CLI SSL失败不当网页缺失），没有更早正文证据，不无限旧史，R109通过。

14709拟N经本人精确v1 3.3/6.1必要歧义核后确认：明言RFT/STaR-inspired，每teacher-failed例学生sample5/T.7，同execute-gold filter再LoRA一轮，只TAT-QA/模块改动局部增益，无新恢复状态/学习机制或修正主线的新条件。不是因finance/规模/negative排，R107定点N通过。14729原拟N理由已撤：本人精确v1 3.1–4.2见300words matched截断后subcorp差仍在，是真实潜评价条件，不可按“旧classifier/新人群”关闭；但Springer精确同题/Chambers-Kelley/完整AB，DOI10.1007/978-3-031-98420-4_7的FirstOnline和Published均2025-07-15，正常原HTML已捕获/实际读，窗外早正文，不作N样本、不搬日或冒已审2025。

其余语义状态（不是全部已校准N）：14675 exactv1全AB只有CBAM/DIoU YOLO+cloudedge/LLM成熟组合和domain指标，拟N；14733全AB为TKG专用Hawkes/groupmask+NCQ，无foundation直接机制或主线外基本设计突破，N样本R109通过。14830 exactv1全AB为既有decompose/RAG+human feature-list edit换技术栈/多语GUI，拟N；14886全AB为成熟reachability pretrain→RL在TKG增益，未见新学习状态/条件，拟N；15068全AB为六general numerical kernel HLS pattern spaces/估计剪枝，非LLM支持点或基本compiler突破，拟N。15095 exactv1全AB为SFT/DPO/RAG+既有clause provenance在政治模拟，未建独立Agent控制/验证机制，拟N；15241全AB九endoscopy系统相关性回顾，无独立mainline新机制/可迁移条件，拟N。范围外不因关键词收或标题领域排。

14816（同task人工翻译/codequality）/14865（objective/price controls）不能仅因现象已知/人工simulation判N，旧拟N理由经sole指出需有限核心重开，尚未裁。15166精确v1是100cases和weekly real model response，不抄current44/无模型；是否只是severity/gate taxonomy与成熟archival pipeline仍有限必要安全域，未预N。14846 exactv1全AB与5.1/5.2 matched audio-only/transcript-only两set方向反转潜P5；14905 exactv1全AB与4/7 relation-graph-v-Longformer版本shift取舍潜P5；14967 exactv1全AB与3.3.3一阶window差分offset-invariant表示潜P5，不采AR唯一内因（4.2截断不算完整已核）。14976/15094/15123精确v1全AB潜P5/P5/P6分别为draft-privileged→pseudo-draft接口、两冻结checkpoint按tensor拟alpha、ACAM nonlinear/DIMM支持directTransformer；待同sole正式校准/日期与作者必要层，不预审阅完成。

后到R111：上述八潜P全部正式准入/日期通过（15123=6，其余=5），本人逐个DOI/client/findable/uniquev1/current说明已核；Submitted均Jul16 10:35:25–15:32:44UTC，registered Jul17 02:20:14–02:26:47UTC，合法最早Jul17 08BJT至最晚登记均同日。14905只v1，后v2不冒Jul17。14816本人3.1–3.3/3.6/4.1/6后恢复P，中文优势不复制ClassEval、Claude反转，非“bias已知”可N；14865本人3.2–4/4/5.2–4/7后恢复P，uniform价格全agents efficient与abstract亏损概述矛盾、discussion删calls与信息同变，不能按simulation理由N。纠正轨迹保，不因费时或Books已有缩池。

八项本人必要域已齐、actual Only至README111，待sole读回；14976 M1known-vr>τ invalid、GTCL Eq3.7 Z-v三角mask不拼recipe，NIFA仅VTR/analytical估算不认证实制/signed-log通用精确。15166本人exactv1 2.4/3/5和same sole必要域核后N通过：临床taxonomy/自动archival preview未建立本项目模型/系统新机制或可迁移条件，不用无模型/current44/医疗标签；3model五prompt与结果只Qwen口径保，不采任何安全量化。此时readerN20身份为分层/具名定点样本，不是全量N验收。

## 此前22旧具体线索的贡献校准（不是新发现入口）

只恢复上文155所存具体22：14456/14443/14431/14427/14423/14408/14398/14367/14340/14336/14333/14327/14309/14285/14280/14277/14275/14272/14256/14250/14242/14228。完整DataCite题摘曾读，本轮精确v1完整题摘已全部本人读，stop14228；14280 HTML无abstract container但标题后完整AB已读，正文只有AB+refs，后续必要可用精确PDF，未误判空摘要。没有新增分类/术语或宽列表条目，不等于22全方法配额。

作者拟P链（待same sole正式校准/评分）：14443 P5 action-grounded native/OCR/visual states与sameagent middleware控制；14431 P6 own-position deterministicKV restore-v能力/context/HBM区别，具名unique-byteexact必要域；14427 P5 token固定点halting-vlearnedrouter、depth FLOPproxy不等speed；14423 P5 frozenDINO intermediate dense correspondence/label初始化职责对照，不以face领域收。14456本人3.3/4.1/4.3决定歧义后拟P5：同backend/BPMN/API下initialE2E全过仍runtime TUE57.69/adhere54.68，以及specialist-vgeneral工具差，非成熟compiler名；不能归纯harness/无限可靠性。14408 P5 pairwise validator accept/parentselection替代reward；14398 P5 fixed-noise-schedule unrolled rollout优化采样state；14367 P6 activation-insensitive动态subspace分配/FL聚合条件；14340 P6 prover-vspec/KAT/interoperability实际反证；14336 P5 PG-CoW operation/session效应评分与工具面修正。

14333 P5 controlled multi-image perturbation+BDA laterstep信用配置，不靠in-domain涨分；14327 P6 layerwiseKV preserve/refresh-token及phase-separated训练；14285 P6 alignment-vdeployment tool-effect冲突；14280 P6 linear-decodable不等steerable/flowVLA distribution matching；14277 P6 frozen latent heads早handoff/control；14275 P5 fixedmodel context-only变动与独立contextscore控制；14272 P6 Lyapunov pseudo-projection guidance条件；14242 P6 implicit conceptchain预训练偏置/可察觉性反证；14228 P6 SE3拓扑/几何probe-v重建接口。均只是清楚的潜贡献，不预证据成功，不读无关附录/运行payload。

14250本人2/3.2/AppE决定歧义：same-info Memory-vschema/structure-only/semantic-only、utility小反退是真实格式条件，拟P5而非六axis新名；14256本人3/4.2/5.1决定歧义：Hard-vRegular-vholdout池、k与novel/mutate对照，拟P5只curation接口/目标边界条件，consensus不当objective truth，后续只必要threshold/FPR域；不执行危险image或读无关prompt。14309本人4.5/4.8/5.2后拟贡献前N：span-end标签/keyword分类、hashedledger+法规映射与illustrative loan示例，未新增执行/identity/真值绑定机制或修正主线的控制证据；posthoc block标签/裸hash不证明实拦截、来源真实性或隐私。该N尚待sole必要校准，不作法律实施建议或跑SDK。

22精确DOI/client/findable/registered及current v1/事件说明已本人逐个核：全部uniquev1，Submitted Jul15 18:00:31–Jul16 01:06:38UTC、registered Jul17 02:07:34–02:12:29UTC，合法最早Jul17 08BJT至上界同日。无所见撤回/具名纠错；ICML workshop accepted本身不证明早公开，不OpenReview挑战绕行。14309日期只是顺带identity原件已读，不为N追加请求；拟21P不得因methods成本/已有Books或访问情况缩池，正式准入/后续采用仍普通待办。

same sole R114正式校准旧22为21P+14309N通过，分数沿上方（14256/14250/14456五分），不再是拟P。14431 identity cue由exactPDF首页视觉与HTML主体KV-State相合、metadataKV-Cache差异有限关闭；R115/R116先五actual通过，14427只采用实际Ch17两段已有停止状态/正确性与全费分责NC，不声称本稿epsilon规则已有正文。后14408/14398/14367/14340/14336/14333本人必要域及实际Only已融README，122作者稿待后六sole读回；未预日级通过。剩十普通必要身份见AUTHOR末，无新增入口/全队列。

## 固定旧日期/相关cue尾部归处（不是新增发现）

上方157式旧句的16身份本轮重新完整DataCite题摘读完：不由跨日丢潜贡献。另末13标题都相关或含糊，故完整题摘补齐才判断，不由保存量转Methods配额。原件是REG_P1/P2，精确abs/HTML日期identity恢复只针对下述潜链；current摘要可能含后版，不回填v1判断或确定本窗候选。新增采用层已same sole R118/R120/R121至128，最后四作者稿至132待其actual读回。

六拟贡献前N（不评分、不为不影响N的日期追全史；待sole分层/决定歧义校准）：

|ID|完整题摘后原文实际内容与关闭理由|
|---|---|
|14182|audio fingerprint/semantic retrieval选曲段或speech→既有imitation skills，共用scheduler/RL执行；未给新skill资格、cancel/effect/转移机制或独立对照修正主线条件，非因humanoid/music标签排|
|14189|MR2AV多reference组合benchmark/14子指标/MLLM rejudge；题摘仅总体room for improvement，尚未建立具名binding失效对照、评价器有效性或足以改判断的新条件；不是以新任务名/数量本身准入|
|14110|MAPS domainprofile+GRUmemory+tokenattention对dialogue基准涨分，未有独立新Agent执行/恢复机制或修正主线的受控条件，不以人格/情感领域排|
|14102|UniSAGE hierarchical静/动态属性graph与hyperstructure用于数据预测；题摘增量仍通用属性建模局部方案，未连foundation能力/训练/系统机制或主线外基本设计突破，不按financial标签排|
|14096|IMEX PCS在三synthetic验证个体feature解释，高阶PCI仍方法构想；未直接建立foundation表示/行为或系统设计的新证，不能以任意解释模型的类比准入|
|14095|HG-RAG entityanchor上下/横向KG traversal相对flat检索的局部收益，成熟图展开+RAG组合，尚无新主线机制、独立成立条件/反证；不因图小或单作者排|

其余已见具体潜贡献全部保留，**32身份**只待日期/版本/潜链核，不先评分或全Methods：

- 原9：14106 per-token continuous diffusion；14108 tool marginal utility-vaccuracy测量；14112 reliability/scale条件；14119 intermediary transformation-videntity控制（current有具名英文prompt修订）；14166 control barrier-v真实effect（current有重要扩展，必须精确v1）；14169 transition accuracy-vplay adequacy；14186 requirement-driven executable任务合成；14131 length confound-vcrossdataset（v1仅Urdu、不抄v2）；14205 fixedarchitecture tokenizer-vFL leakage。
- 旧16中的14：14202 keyframe密度/执行忠实-vquality条件；14194 T2V concept suppression与preservation/effect定义；14187 joint language/visual planning监督；14181 quantization-vcode quality/prompt条件；14180 imagined dynamics preference/uncertainty修复；14172 AI训练/推理的orbit网络roofline界；14171 branching sandbox rollout/advantage条件；14167 samebudget feedback字段/format-vinformation控制；14159 percase harness experience检索/缓存费用；14157 inferred-to-true domain contamination认证条件；14149 oracle-vselfextract symbolic grounding反侧；14147 response-site-vprompt-side拒答干预；14145 counterfactual toolset expansion；14125 class-specific promptweight替代与自预测估计条件。
- 末13中的9：14118 sharedpool预算refinement/随机baseline；14114 graph token evidence与CoT联动；14113 attribution embedding对扰动regularization；14111 yes/no injection偏置控制与定位/强度读出；14107 diffusion staleKV/commit共同drift信号；14105 reference任务条件写作与underspecification；14103 SAE latent信息保留-v任务收益负证；14101 hardlabel query-budget位置采样；14099 aggregate-vtrajectory flip/turn预算反证。

全部32的v1提交下界早于Jul17而registered Jul17，当前组合只能跨日；不能截取Jul17、不能由“已公开到当前”证明目标日或拿后版数字补历史。现正按精确abs/HTML、正常原始替代和有限具名早正文cue恢复，只这些身份，不扩旧NAV/分类/所有版本。贡献校准与潜日期不等标准/深入证据完成；若原件未闭则精确列保留/重开条件，外部终态只能在仍可执行恢复处理后定。

上述六拟N中14110/14102/14096/14095已same sole R123通过；14182/14189经决定歧义有限核心撤回拟N，恢复potential，R124同sole独核方向相合：14182本人§3 timed rules/Stand priming和§4.1–2 M20-vM30真实反侧说明retrieval不等端到端skill切换可行；14189本人Rejudging/FurtherAnalysis/HumanPreference Alignment原件有same-item跨output语义重判例及aggregate VT掩Action/Wearing反侧。不以全新的benchmark/音乐领域准入，也不按成熟组合静默关闭。保原拟理由/纠正轨迹，只潜日期、不评分或全Methods。真实日期保留集合为上32加14182/14189共34，具体原字段/有限正常替代及会议cue见SOURCE末表。

14835旧title止的排因本轮也纠正：本人补完整DataCite AB，确有conversation-context re-ranker、960k query-item标注及online A/B CTR/visit收益；N只依已有重排机制在房地产的局部业务/领域提升、未新建主线机制/成立条件，不依标题或样本。该N具体理由交同sole窄核，不因此把全N变方法队列。显式N总52的身份范围和27独核样本边界见SOURCE，不从1188/1833减候选算N。
