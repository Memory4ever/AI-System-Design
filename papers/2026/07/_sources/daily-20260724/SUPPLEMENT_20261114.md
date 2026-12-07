# 2026-07-24 增量来源补查

## B0 启动与真实基线

2026-11-14 恢复，作者 `/root/jul24_supp_author_nov14`；唯一非作者 `/root/jul24_sole_reader_nov14`，其实际记录维护于 `REVIEW_20261114.md`。只写本日 README 与本目录作者材料；State/月索引由 root 维护，不 stage/commit/push。

已完整读取当前 AGENTS、研究合同、来源使用说明及每日组、Report V3、统一 Prompt、ROADMAP；State 仅本任务路由与本日检索，无本日未完成补查记录。使用 using-agent-skills 约束工作范围与实际验证。

启动时本日 README 与目录 scoped status/diff 无未提交修改。README 269 行、33,600 bytes，SHA256 `85ed30b821c42e4e4157d48cc18a3a6c0c8d69a5cba606fed4ffeef4d0e72ae9`；旧候选 16 完整行均保留日期、评分、URL；旧小时窗 `2026-07-23T09:00:00+08:00 ～ 2026-07-24T09:00:00+08:00`。原 §4 标题后至 §5 前完整正文 23,958 bytes，SHA256 `81e789e78a1f9cc7abcea56fe9d003febf692ed54be46ac5b224623d84518118`，将连续保留一次。

补充窗口为北京时间 `2026-07-23 ～ 2026-07-23`，只补遗漏，不搬移旧归属、不重审旧有效证据。原稿机构来源以“登记晚”为由不适用，不是本次真实覆盖；逐项恢复实际本窗证据。arXiv 宽列表只作有界主题导航，不变整类逐项队列；Submitted 与 created 不冒公告时间；明确撤回版本不准入/评分/采用。

Hunyuan 已知受限 browser URL/session 经平台 Stop，不重试、不换通道或借 reader 恢复；精确最终 URL 未知，只保该具体受限操作，不外推所有 Hunyuan 或 arXiv artifact 禁用。其他合法来源按合同恢复。

当前普通待办：本窗日源发现、去重与首批准入校准；尚无新增拟入选，不签 Evidence/Books/DAY/FINAL。

## B1 有界发现与首批准入（未审方法）

2026-11-14 实际 Atom `/api/query`，`start=0,max_results=300,sortBy=submittedDate,sortOrder=ascending`。发现包络 `submittedDate:[202607211800 TO 202607221800]`，不是公开日证明。四主题均 received=total：

1. `(cat:cs.CL OR cat:cs.LG) AND (all:"language model" OR all:transformer OR all:pretraining OR all:quantization OR all:"mixture of experts")`：80。
2. `(cat:cs.DC OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF) AND (all:model OR all:GPU OR all:inference OR all:training)`：20。
3. `(cat:cs.AI OR cat:cs.IR OR cat:cs.MA) AND (all:"language model" OR all:agent OR all:reasoning OR all:retrieval)`：87。
4. `(cat:cs.CV OR cat:cs.RO) AND (all:"foundation model" OR all:diffusion OR all:"world model" OR all:"vision language" OR all:multimodal OR all:VLA)`：61。

248 是跨 query 命中，不是唯一家族、当日论文或全题摘已读数。先前一次手拼查询回显畸形上界，及另一 14:00 包络调试均不计 Coverage；后改 `curl -G --data-urlencode` 核实际回显。月页 `/list/cs.CL/2607` web404不代表没有材料；原站合法 `/list/cs.CL/2026-07?skip=0&show=2000` 实际返回200，相关日期标题导航仍待完成。

先定点完整题摘 26 个身份（Atom current返回含后发修订，不能自动视v1）：19510、19523、19595、19604、19608、19623、19629、19635、19653、19670、19678、19686、19691、19725、19747、19749、19771、19785、19793、19806、19809、19824、19837、19843、19865、19894（共同前缀2607）。其中19793/19595受命令输出截断，不能冒完整题摘，需补；未读方法/实验域。现先推进以下5篇，其 exact-v1 官方abs已完整核同题摘与唯一v1、无撤回/纠错标记。现有授权日报候选§3精确arXiv身份比对无同键；不将无键外推全球first。

| exact-v1 | 一句准入链与拟评分 | v1 Submitted UTC | DataCite registered原字段 UTC |
| --- | --- | --- | --- |
| [19771 Muon spectral cap](https://arxiv.org/abs/2607.19771v1) | matrix-sign取消归一化下尺度刹车→单top方向cap与三小系统边缘失败→需区分优化速度与谱稳定；2+1+2=5，标准，理论假设属于必要核对不自动全篇深入 | 2026-07-22T05:39:00Z | 2026-07-23T01:48:03.000Z |
| [19623 unequal error protection](https://arxiv.org/abs/2607.19623v1) | 统一ECC不区分bit损害→多格式/模型敏感阈值与按位保护→需重新看内存保护粒度；2+2+2=6，标准，只核所需故障模型/代价/失效边界 | 2026-07-21T23:07:56Z | 2026-07-23T01:44:50.000Z |
| [19523 reasoning diversity](https://arxiv.org/abs/2607.19523v1) | 单示范SFT可隐藏多最优解→精确可解游戏中支持集收缩与all-optimal augmentation→准确率不充分表征动作多样性；2+1+2=5，标准 | 2026-07-21T19:10:38Z | 2026-07-23T01:42:39.000Z |
| [19653 PerfAgent](https://arxiv.org/abs/2607.19653v1) | passing test/表层timing不足定位真实性能收益→profiler+verifier回路与best-of-five对照→比较反馈与采样预算；2+1+2=5，标准 | 2026-07-22T01:19:42Z | 2026-07-23T01:45:29.000Z |
| [19843 CoHarden](https://arxiv.org/abs/2607.19843v1) | 同轨迹test/fix可共同出错且仍F→P→mutation生存检测与迭代test hardening→F→P不等正确修复；2+2+2=6，标准，实际修复保证边界必要 | 2026-07-22T07:30:07Z | 2026-07-23T01:49:38.000Z |

五个精确DOI端点均 `state=findable`、title与身份一致；响应 `dates Submitted dateInformation=v1` 同官方abs。`created`另在原响应，不用它证明公开日。尚需核登记client与适用官方公告/发号规则，以最早可公告 Jul23 00:00 UTC 与 registered上界联合限定整个区间为Jul23北京时间；不把registered改名实际发布时间。若有具体更早正文信号另处理。首批发same sole校准；通过前继续无关初筛/来源，不主动展开这五篇正式方法。

代表性N：NAV中19618 genomic dictionary、20057 antibody、20323 nanopore、19522天气属于AI for Science暂缓；19624病理报告、19975果实预测为领域应用，不引入到通用节点。这里只按明确标题范围关闭，未冒已读摘要/方法；无相关撤回安全信号。普通主题相关而含糊者不据标题关闭。

## B2 首五必要证据及实际SAVE

same sole R2已核全部5准入与日期；R3为必要证据边界。作者按评分进入各自标准必要域，README新增5行/5证据段已实际SAVE，旧16与整个含标题§4仍保留。全部提议Only、无Books写入，不混成整日完成。必要域、条件与反侧已逐项写正文，不复制附录队列。19771另现明确源内错误：§4/图9将65504称bf16 ceiling，reader以NVIDIA CUDA13.2官方格式表核其是half上限；该“未越bf16上限”的解释隔离，非整篇撤回，§1理论与§2/3局部实验不因此失效。bs4不可用的首次解析失败无正文证据；后用stdlib HTMLParser实际成功读取，跨call聚合输出截断之缺段已定点补齐。

当前工具检查时间以系统实际返回另补。README临时18:30是近似运行时间，完成前修正为真实SAVE时间，不作为筛选时刻。

## B3 第二组精确v1题摘路由（尚未正式审阅）

完整官方abs/v1实际逐一读取以下12身份，非只借current Atom摘要；版本差异不回填v1。11篇拟P，1篇撤回信号待定点；均先评分再主动必要审阅，日期原件尚待完成。11项采用域各自局部，不把所能联想到的所有章节加分。

| ID（共同前缀2607） | 增量与路由 |
| --- | --- |
| [19510](https://arxiv.org/abs/2607.19510v1) | 固定weights仍有engine分布差→sample/logit/noisy-logit不同access下TV查询界→需区别可比较的分布/访问成本；2+2+2=6，标准核理论假设/估计器与所测engine配置，不以current v2更新替v1 |
| [19595](https://arxiv.org/abs/2607.19595v1) | privilege separation效用损失→Explore看Safe context仅传compact残差信息，按hint长度测安全-效用→重新看低带宽通道而非假设其无注入；2+2+2=6，标准必要含攻击/残余通道 |
| [19604](https://arxiv.org/abs/2607.19604v1) | hypernetwork与target能力常混淆→按depth/width/target分离LoRA注入capacity和OOD曲线→需比较可控扩规模路径；2+1+2=5，标准 |
| [19608](https://arxiv.org/abs/2607.19608v1) | task正确率会奖励忽略冲突指令→paired standard/nonstandard与IFFR→任务能力不等行为可控性；2+1+2=5，标准 |
| [19635](https://arxiv.org/abs/2607.19635v1) | 带搜索的solver不一定靠搜索增准确率→first-pass poisoning/同预算graph对照及graph-coloring反例→区分amortization与search的工作域；2+1+2=5，标准 |
| [19670](https://arxiv.org/abs/2607.19670v1) | payoff不变而叙事不同→战略robustness指标及已有aggregate率重建→评估不能只看单一presentation；2+1+2=5，标准，必须保secondary/illustrative而非新模型实验 |
| [19678](https://arxiv.org/abs/2607.19678v1) | fluent final答案可遮蔽前提链→NLI关系hypergraph/AND-OR grounding审计→需区分局部关系与全链可信；2+1+2=5，标准，clinical只作评价边界不扩医学应用 |
| [19686](https://arxiv.org/abs/2607.19686v1) | multi-mask状态/consistency原摘要有潜在机制；官方abs显示v2(2026-07-24)withdrawn、v3后恢复，需定点读撤回原因与受影响v1命题。尚不准入、不评分，不因当前v3正常忽略信号，也不将v2撤回自动冒v1撤回 |
| [19691](https://arxiv.org/abs/2607.19691v1) | latent trajectory缺likelihood与可变停止→empirical surrogate density+correctness stopping→把outcome RL接口同潜在计算预算接通；2+2+2=6，标准，只用v1而非后发版本新增12setting/数据 |
| [19725](https://arxiv.org/abs/2607.19725v1) | deterministic CFG不等静态product heuristic→ODE path-integral纠正与schedule→需核准确数学假设和score误差；3+1+2=6，因具体分布解释反证深入受影响公式/证明域，其余评价相称，不取v2额外SD2.1/XL成果 |
| [19747](https://arxiv.org/abs/2607.19747v1) | independent rerank忽略文档间互补/冲突→setwise rubric诊断与选择→需按document set评价下游；2+1+2=5，标准；v2同日后发标记定点核实际delta，不全版本重读 |
| [19749](https://arxiv.org/abs/2607.19749v1) | 无限replay仍忘→component probe发现world model可留而actor断联，fixed-dream imitation与RL反侧→区分存储与消费能力；2+1+2=5，标准，n3小任务/预注册和失败评分不可删 |

普通未做即普通待办：本组必要原文、日期、same sole与下一AB；无项因费时改成external。当前确有Mac锁定：CUA getBrowser无browser，getApp Safari自动解锁失败；Qwen raw仅标题/JS壳，未授目录Coverage。未重试Hunyuan Stop，也未借reader恢复被停操作。其余网络来源继续。

## B4 本轮发现停点及后续准备

2026-11-14T18:24:43+08:00系统实际时间已取得；前临时18:30非实际执行时刻，README后续修正。R4首五Only实际已通过，R5第二组11准入/日期已通过；R5所列11个registered原字段与作者本次精确DOI重放均同，findable/arxiv.content逐项实核，时间范围01:42:22～01:47:34Z。19670当前DOI标题加副题，但精确v1正文身份一致；不因后版名义版本漂移重审全历史。

新增explicit cue：19691 HTML `PublicDate 2026-07-20`需只定点核作者项目/仓库有无更早正文；暂不把Jul23联合公告当全球first。19635 linked r14-2026-07-15先区分协议/代码artifact与正文，未凭tag搬日期。19747v2可见作者表变化而未比较正文，不称只有作者变化。19686 v2官方withdrawn Comments“Needs corporate approval”，无license/PDF；same sole实际裁定不能据此假称v1技术无效，可继续未标本版withdrawn、当前可访问的v1，只排除v2，不取Sep恢复v3成果。原记录保留，不绕去恢复v2附件；v1拟P6（2+2+2），标准核多mask/consistency与效用代价，withdrawal版本不得评分或采用。

第二组首两必要域作者已读：19510 §2.2/3.1/4.1/5及B.1/B.6；19595 §3.3/4.3/5.1/5.2/5.4/6。前者prefix sampler可指定prefix不是只收final completion；noisy oracle无偏+relative variance，跨engine测量配置不同torch/transformers不能kernel因果，batch rescoring estimand不等重新采样后的两分布TV。后者residual compression仅设计目标不是实际求解Eq11优化；短hint+detector假设无形式安全保证，CaMeL retry10→3、adaptive multiturmASR4.7%、20项hintbudget子集与约2倍成本必须保。准备好后先写/同sole核，不等其他篇。

第三组8个exact-v1完整AB也已实际核，尚未正式方法：19785 personality-selection、19793 silent-failures、19806 OPIUM、19809 Dreamer-CPC、19824 thinking-checklist、19837 KYA、19865 DocOps、19894 DeCNIP。19785 v1措辞/统计不取后v2；19806 v2 Submitted不冒当天公开。下一步先明确各自贡献/评分，再必要域/日期。

原站合法CL月页实际`/list/cs.CL/2026-07?skip=0&show=1000`收到1000条，列表升序，不是日公告表。相关标题浏览聚焦entries733–788，已取得733–813只是导航读到相邻边界，不逐项初筛后段。新具体query漏词cue为19845 Sentence Splitter、19848 emb-diversity、19956 distillation hurt、20121 OpenSkillRisk；19718历史报纸提取、19751方言origin回归、19794金融sentiment、19856/19867财务QA、19992德语戏剧语料、20009/20101职业分类、20056Arabic aspect、20127视觉艺术、20219Arabic hallucination、20241文学翻译、20270价值分类、20349出版市场为明确领域/语料/评测应用导航，未冒Methods；标题含糊及有实际机制潜力者需完整AB，不能以上清单一概排。788以后属于相邻导航边界，若具名题看似潜力先核日期而不按ID当公告日。

机构实际当前检查（不是借他日计数）：

- DeepSeek：官网研究+changelog原站datedJul31→Apr24夹窗，无Jul23条；止此相关段。
- Z.ai：官方Research全部datedAug26/Aug14→Jun16，release notesAug18→Jun16，无Jul23条；目录范围有效不授全渠道无遗漏。
- ERNIE：原站Research All可直接HTML读，Nov09/Nov05→May09夹窗，未将隐藏“No articles”占位当零结果；无Jul23条。
- MiniMax：官方Blog当前datedJul31→Jun09→Jun01无Jul23；中文入口与AgentTechBlog仍待本日实核，不借别日结果。
- Moonshot：旧platform blog止2025；实际官网LatestResearch Oct24→Jul16（K3/PerceptionBench）夹窗，GetMore research入口尚待本日实核。
- Seed：Research/Blog Jul31→Jul20夹窗；public_papers页1/13、20/247实际有Jul23 `Sample-Efficient Learning from Agent Experience`，不能漏掉。原始router JSON ArticleMeta ID1976/ArticleID1788945719301、PublishDate1784808000000、UpdateTime1788945729000，Author Chenhui Gou等，ExternalLink `https://arxiv.org/pdf/2607.21051`，正文题摘完整披露Experience Distillation及无需新增环境交互核心。exact-v1 abs实际同标题/同摘要、SubmittedJul23 08:34:31Z，paper公告为后日角色；官方Jul23先披露事件需独立核核心/日期，不把晚paper回填成Jul23paper。旧本日receipt raw里21051不同标题不当事实依据，不改旧有效候选；21051未旧入选，新增先按真实官方身份处理。
- MiMo：当前主站paper8条最新Jun29；Blog15标题（1材料科学越界），标题无日期，不能授全覆盖；需实际header/iframe合法恢复，本轮尚未读这些页头。Qwen JS壳+Mac locked只获具体限制，不授0；OpenAI nativeindex遇JS/cookie检查而web可读当前首8；Anthropic raw含RSC完整数据有普通可解析入口，尚待有限日期抽取；Google/Meta仍普通待查。

四主题NAV中仍需选定贡献题摘、而非全248逐项队列：model/learning包括20115、20146、20153、20205、20214、20251、20265、20268、20286、20301、20594、20327、20351、20372、20379、20596；world/generation包括19719、19850、19876、19880、19895、19919、19923、20048、20061、20125、20175、20207、20293、20345、20357、20368；系统明确待摘要包括19661、19768、19893、20141、20358；评价/Agent含糊待AB包括19629、19633、19695、19701、19790、19834、19847、19857、19899、19910、19949、19996、20005。以上是当前具名相关cue，不是已准入/已判当窗或逐项Methods清单；得到范围/贡献判断即停止，不扩全类。未完成均普通工作，不可改名external。

## B5 第三组八篇准入/评分与第二组实际SAVE

第二组6个已实际SAVE到README（总表旧16+新11）：19510/19595/19604/19608/19670/19678，必要原文与边界逐项正文，提议Only、无改书，实际处分待same sole R7。19635作者标准必要已读§4/5.3/6/7/8/10，唯具名早artifact尚定点；19691具名PublicDate先恢复不先写日期；19725/19747/19749/19686正式必要仍作者待做，不以reader已读冒作者完成。

第三组8篇均已完整exact-v1题摘，未读正式必要：

| exact-v1 | 具体准入链/评分/必要域 |
| --- | --- |
| [19785](https://arxiv.org/abs/2607.19785v1) | 能力固定并不使host中性选择→persona alone的controlled selection/task stereotype→编排应另审persona cue；2+1+2=5，标准核375trial/模型与随机化，不把personality决定真实任务能力 |
| [19793](https://arxiv.org/abs/2607.19793v1) | 答案正确可掩phantom grounding→trace taxonomy/blank-image/tool反侧→评价需分答案与路径；2+1+2=5，标准核4模型/scaffold/judge限定 |
| [19806](https://arxiv.org/abs/2607.19806v1) | steering有安全/过拒外部性→双prompt集representation matching优化干预vector→不能只测目标维度；2+1+2=5，标准核目标/对照/残余效用，不因security词全附件深入 |
| [19809](https://arxiv.org/abs/2607.19809v1) | 当期观测信息缺失→从history latent world state生成通信→消息需区别observability与建模成本；2+1+2=5，标准仅Dreamer MARL两环境，不借通用LLM agent术语加分 |
| [19824](https://arxiv.org/abs/2607.19824v1) | outcome相近时轨迹credit粗→sample-specific thinking checklist与EMA残差信号→需核是否真正互补而非重复judge；2+1+2=5，标准核reward/ablation/budget |
| [19837](https://arxiv.org/abs/2607.19837v1) | 静态attack忽略agent资产差异→blackbox reconnaissance建profile后攻击→测防线应核自适应先验/探测成本；2+1+2=5，标准核预算/benchmark与real-agent边界 |
| [19865](https://arxiv.org/abs/2607.19865v1) | final外观可漏metadata破坏→deterministic DocOps全局文档一致性核验→Agent成功条件需显式结构状态；2+1+2=5，标准核生成/验证/长依赖失败，benchmark大数不作保证 |
| [19894](https://arxiv.org/abs/2607.19894v1) | backdoor不仅finetune分类→trigger-like表征/critical-neuron pruning测editing攻击与generation→需核保utility与攻击假设；2+1+2=5，标准核defender access/攻击覆盖/0.1%含义，非真实清除证明 |

日期、实际必要、same sole仍普通待办；已发reader可单篇推进。无配额、无Books预判，得足够支持/关键反侧即停。

## B6 后四SAVE与当前准确普通停点

README已实际SAVE新15（旧16+新15=31）：前11 R7实际通过，后四19686v1/19725/19747/19749已写必要/拟处分等待同sole实际核。后四拟Only3/NC1；总拟Only14/NC1，Books实际修改0/held0。19725 owner Ch24“调整整条guidance schedule时”实际正文与直接相邻两侧已作者读取，明确承载tilted score不等actual continuity law/终态分布及端点/learned-score/solver边界；深入A2 ratio-transport证明并未形成另一个必要长期段，NC不是只按主题相似。其余Methods已读足，SLPO和CoLT只剩下面具名早公开关系，不冒完整历史归属。

19691具体恢复：作者项目`https://modalitydance.github.io/SLPO/`当前正常，链接官方`ModalityDance/SLPO`，repo created `2026-07-19T18:06:45Z`、pushed `2026-07-23T05:50:40Z`。`/commits?path=README.md&until=2026-07-22T23:59:59Z&per_page=10`实得10条，最早到Jul19，相关Jul20 `6cd85b04aff1735b000391bf29acbad6be79b97c`（committer2026-07-20T23:02:40Z）README已完整公开core、Code/Models与Paper Coming Soon；项目README有“Initial public release”但只写2026.07。不能只按repo creation/commit时刻证明公开可达；下一步仅核该项目Pages成功部署/当时正文，区分Jul20稿内PublicDate、Jul21BJT该commit与Jul23论文新披露，不扩整个版本史。目前是普通可继续，不external。

19635具体恢复：官方pinned `ad3002/colt/tree/r14-2026-07-15`根目录列README/DESIGN/BENCHMARKS等与代码/结果，无paper/PDF；README已核到core first-pass poisoning、1497× efficiency、augmentation与6×6对照，明确“companion manuscripts maintained separately and will appear on arXiv”。`releases/tags/r14-2026-07-15`返回Not Found，不把tag字符串当公开时刻、也不把有core的README轻率说成无关code。下一步有限核tag/commit与实际公开事件/本文增量，由same sole作本日归属/事件裁决，必要正文已读不重做。

第三组8仍作者正式必要未读、未SAVE，虽reader R8准入/日期和R9必要已读，不冒为作者已完成。19793另有SIGIR2026 SynthIR具体早venue cue/计数面板内部不一致；19806有ICML2026 MechInterp具体早venue cue，普通有限恢复，不依accepted自动移日。后续方法按B5评分，只读必要域。

源覆盖仍普通待做：OpenAI历史dated索引范围（当前仅首8+query cue；nativebot检查非zero）、Google/Meta、Qwen动态目录（目前Maclocked是真实具体环境限制）、Moonshot GetMore、MiMo14个主线Blog页头及MiniMax中文/Agent技术blog。Anthropic已从原站RSC decoded201249B有限抽出July事件：Jul09两项、Jul20AI-for-Science grant、Jul22Economic agenda、Jul27partnership、Jul30cybersecurity；Jul22→Jul27夹窗无Jul23目录条，不授全渠道无遗漏。Seed具名Jul23 core继续读，不因晚arxiv就忽略；见B4。

为避免Submitted包络漏QA延迟，做一次有界登记日线索补检：DataCite第一条`client.client-id... AND subjects.subject:(cs.CL...)`得0是查询字段/主题形状不匹配，不授Coverage或零命中；随后exact19510原件核subject实际`Machine Learning (cs.LG)`。有效线索query为`doi:10.48550/arxiv.2607.* AND registered:[2026-07-22T16:00:00Z TO 2026-07-23T15:59:59Z]`，page[size]1000，page1=1000/page2=76，total1076，page2无next。1076是各学科元数据导航，不是当日相关论文、题摘队列或准入数；只定点看与四主题相同的相关标题并核精确身份。首次输出367个宽cs主题行发生截断，未当全AB；随后只恢复低于19510的相关cue，未扩整类Methods。

新的低Submitted包络具名cue（同前缀2607）：19358 LISA、19360 Lifted State、19363 AdaRoPE、19364 SAE-StatSteer、19359 Profile-Graph、19355 Information Discernment、19351 OpenEvoShield、19375 Economic Evaluations、19395 Replayed Prefixes、19390 Orthogonalized Read、19378 Long Convolutions、19396 CrackedPDFs、19399 Offline VLA、19405 CoTFormer、19408 Reward-Aware ES、19424 JailMeter、19431 BRIM、19433 Chronos、19438 BaseRT、19449 Guardrails Scapegoats、19450 REGEN、19456 MoA decode。先核已有授权日报§3精确重复，再完整AB与实际日期/贡献，不按registered单值授Jul23（其中submitted可在Jul21 cutoff前，联合下界可能跨日，需实际公开日证据或明确排除）。19349/19353/19356/19361/19367/19430/19432/19490/19539/19638/19712/19922/19957/20145/20220等旧候选只作同事件去重，不重审既有有效层。明确AIforScience/纯领域nav不入新队列。

当前还需做：以上普通来源/筛选/日期/必要与same sole、当前来源表替换/§5当前口径、DAY、真实完成SAVE+全稿self-read、V3/本地refs/scoped diff、same sole actualFINAL。全部尚未完成，不签日完成或归零。不得为额度/工作量把普通未做换external。

## B7 已得具名公开原件与后续增量判断

SLPO早官方core的精确已取字段（本次作者原站实际响应，不借root/reader授时间）：

- [deployments?per_page=10](https://api.github.com/repos/ModalityDance/SLPO/deployments?per_page=10)：共实际3条，`5535275029`，`sha=f186f305586c6863c9bee6ca2f5fc6d54cb723ae`，`created_at=2026-07-21T08:38:06Z`，`environment=github-pages`；另5535249031/108777...Jul21 08:35:59Z、5567610569/31ff...Jul23 05:51:13Z。不借早失败/created字段单独证明可达。
- [精确head Actions runs](https://api.github.com/repos/ModalityDance/SLPO/actions/runs?head_sha=f186f305586c6863c9bee6ca2f5fc6d54cb723ae&per_page=5)：`total_count=1`，`id=29815025508`，`head_sha=f186f305586c6863c9bee6ca2f5fc6d54cb723ae`，`conclusion=success`，`created_at=2026-07-21T08:37:40Z`，`updated_at=2026-07-21T08:38:23Z`，`name=pages build and deployment`，`event=dynamic`；[官方run](https://github.com/ModalityDance/SLPO/actions/runs/29815025508)。同head deploy+成功run共同核，不只命令已输入。
- [该head docs目录](https://api.github.com/repos/ModalityDance/SLPO/contents/docs?ref=f186f305586c6863c9bee6ca2f5fc6d54cb723ae)实际只有assets与index；[immutable index](https://raw.githubusercontent.com/ModalityDance/SLPO/f186f305586c6863c9bee6ca2f5fc6d54cb723ae/docs/index.html)全文核心已读，题为SLPO Scaling Latent Reasoning with Surrogate Policy Optimization，Paper soon；已披露MC-dropout diagonal-Gaussian surrogate、latent/answer/first-stop联合、correctness stop-head cold start、RLOO/GRPO及在COCONUT/CODI的Acc/Pass@k局部改善，模型gate阈值0.6/0.7、Code/Models链接；不只一个paper空锚点。[同head README](https://raw.githubusercontent.com/ModalityDance/SLPO/f186f305586c6863c9bee6ca2f5fc6d54cb723ae/README.md)亦实读同core，模型用MAX_LATENT_LENGTH12，Paper Coming Soon。
- [该deployment statuses](https://api.github.com/repos/ModalityDance/SLPO/deployments/5535275029/statuses)本次仅返回后到`state=inactive,created_at=2026-07-23T05:51:28Z,environment_url=""`及run job链接；这不是最初成功status，不能伪造success status。上面另有同head Actions成功结果，inactive不否定Jul21的成功deployment。

Jul21 BJT16:38前后已可限定官方core存在；稿内PublicDateJul20本身不等实际公开Jul20，本次不补造更早时刻。原件已定点交root处理07-22 Daily的Jul21 core，不跨日写入/借研究结论；本日只比较Jul23 paper是否有独立新披露。作者当前判断：论文§4核心Gaussian/联合likelihood/coldstart已在该index，不再按B3“新接口”整体计P6；§5–7增加所测task/backbone配置、确定/随机评价与长度边界可作为新paper证据，但“更详细”本身不够，是否修正具体设计判断尚待same sole比较。未列当窗确定候选、未因日期线索改external。

CoLT：tag解析[git ref](https://api.github.com/repos/ad3002/colt/git/ref/tags/r14-2026-07-15)实际commit `130a1c8f243bd191e8fd432696bc5b24e3a02061`；[commit原件](https://api.github.com/repos/ad3002/colt/git/commits/130a1c8f243bd191e8fd432696bc5b24e3a02061) author/committer `2026-07-15T17:00:08Z`，message `publish: monorepo 35cfb65`，parent `ca8e95f04a49695b5db6dc4a181b7b74c4b33269`。repo createdJun10/pushedAug06只元数据，events?per_page100本次received0不授历史无发布。tag README实际core见B6，不轻率当纯artifact；尚缺可限定公开可达事件，后续只本具体源或比较paper新增图着色/消融证据，不全史重跑。

机构补进：MiniMax中文`https://www.minimaxi.com/blog`跟随实际重定向读中文datedJul31→Jun09→Jun01，与英文范围一致；Agent入口`https://agent.minimax.io/docs/techblog`实际返回MiniMax Code Research、Sep19起dated目录至Nov05，不授Jul23旧日不存在/不适用。Anthropic原站RSC解析已完成有限July范围，not zero by error；Ruby早期filter_map在系统Ruby不可用，后改map.compact成功，不把失败当检查结果。arXiv advanced官方form真实说明“Announcement date only year and month granularity”，同day from/to报End date must be later，不重试daily表单、不据此否定有效组合；普通低Submitted cue仍需具体日期/事件分流。

机械QA：首次V3报旧16日期超补充窗，未动旧行；根据现有冻结接口增加[真实启动原档案](./baseline-before-supplement-20261114.md)，从HEAD取回并实际sha核仍`85ed30b821c42e4e4157d48cc18a3a6c0c8d69a5cba606fed4ffeef4d0e72ae9`，与R1/启动disk相同。加README冻结候选日期链接后当前V3通过、限定diff-check0，未改validator；旧含标题§4当前23,986B/SHA`00ff658e9cbef3168867f669d283b933aef96eebf9b042e66782bc06eb423938`连续保持。语义/完成尚未验，不冒DAY或actualFINAL。R10实际新15=14Only+1NC通过，Books改0/held0；第三8待作者必要/实际SAVE，R8/R9不等作者完工。

## B8 单篇就绪与精确续跑入口

Seed Jul23官方core先明确准入与评分（再主动读取晚paper必要）：ICL经验离开context即失效→Experience Distillation把历史teacher行为入权重且不再执行新环境交互→需比较environment samples与额外teacher/training成本，`2+1+2=5`，标准，拟采用范围仅官方Jul23核心与后来paper可支持的边界，不取晚paper作为Jul23原公开数字。same sole已独读当前官方行/完整core并校准P5，可推进作者必要。原事件链接`https://seed.bytedance.com/en/public_papers`（官方datedJul23行、ID1976/titlekey sample-efficient-learning-from-agent-experience）；晚paper `https://arxiv.org/html/2607.21051v1` 只必要解释，不把其首公告搬到Jul23。reader已读§3–4.10边界但作者尚未主动方法，不自签：one-step teacher只在recorded history采新decision而不执行；packed上下文含早teacher decisions，Eq4非Eq2精确实现；749主表已见task，G_ICL增益比非passrate；9.6x是完整trial样本/整run预算比较非steps或compute；teacher token成本仍在。作者接下来可先读此必要域并单篇SAVE/同sole实际验收，不等待整组来源。

上下文恢复顺序：重读当前AGENTS/本日适用合同、只读State开头本279路由与本日停点，再读本文件B6–B8和REVIEW R10以后增量；旧有效前15/R1–R10不重Methods、不重POST。ordinary work次序可并行交错：Seed就绪单篇 → 第三8作者必要/SAVE → 19691/19635具名本窗事件新差额 → B6来源/相关AB/低Submitted日期cue。只新P开始标准/强触发深入受影响域，NAV不变全类逐项队列、无数量配额。共享Books写前协调root，当前held0。此处是进行中恢复停点，不是用户暂停、任务结束或日完成。

## B9 SLPO本窗窄新评价事件准入

same sole已独读取immutable f186... index全文并重取同head deployment/run，Jul21 core闭合；比较v1后给具体P5（2+1+2），替代B3未分早core的整体P6路由，不降工作量或迁移旧候选：早core只概括adaptive compute/Acc+Passk，Jul23v1 Table1/2首次给所测deterministic-vs-MC-dropout与实际latent length → 新证据要求将收益与额外latent预算分离；不是重报新Gaussian/stop接口，也非“论文更详细就收”。作者已读v1§4–8、Table1/2，下一步只读A.2–A.6所需停止/预算，按标准完成并Only，不扩几何附录或后版。

作者随后已实际读A.2–A.6：Tmax12/Tmin3冷启动/无compute-aware辅助，baseline固定6，与Table2大于6并不矛盾。必要域足，SLPO窄新评价P5已SAVE为第16新增候选/必要段，提议Only，等same sole实际处分；旧16+新16=32。README§1/5进度计数仍待本轮收尾同步，不能据其临时15数字签总验。先前新15/R10有效不重核。

## B10 就绪三项实际SAVE与校准修正

R13已核第16 SLPO实际Only，新16=15Only+1NC。作者恢复后已实际读21051v1 §3/4.1–4.3/4.7–4.10（§5同时返回仅作背景，不冒新增审阅需求），19785v1 §3–4/5.5，19809v1 §2–4。Seed后日必要解释、persona选择和Dreamer-CPC已SAVE为新增17–19，均拟Only、2+1+2=5；等same sole实际核，无Books写。首19含前16有效；§1/5已更新准确进度，不签DAY。

19785重点：等能力仅声明+同基模，非测过task能力；375 selection trials共享15task、trait/措辞混杂和统计独立假设保留，不推collaboration。19809重点：RSSM独立/消息stop-gradient仍同步；两个自建双agent、10runs、obs-shared优于本法、消息内容未析，不外推LLM。Seed仅官方Jul23core事件，晚paper身份明确；recorded history one-step不执行新action，packing近似与teacher成本、已见task限制已隔离。

same sole分层补抽N提醒已接：20219 HalluTruthQA不能因Arabic直接越界，若仅新数据/分榜可按实际贡献排除；20270 Schwartz values AB有先识别value再测endorsement的评价前提反侧，重新完整AB准入，不按价值分类标题关闭。只重开受影响理由集合。19806精确OpenReview note AKgB9rKPNp由reader普通api2一次得403 ChallengeRequiredError（reqId 2026-11-14-8287145），具体URL/session止、不换身份/通道；不重复同操作，当前缺早公开资格不以搜索相对时间代替。CoLT下一定点tag results/REVISION是否已含paper §8 density/seed/value-symmetry反侧后裁窄新事件，不无穷publicdate搜索。

新增20–23已实际SAVE：19824 TCR、19837 KYA、19865 DocOps、19894 DeCNIP。作者实际读19824 Method/Experiments/A.2.2；19837 III/V/VI/结论（IV只读必要定义，taxonomy大段未采用不扩）；19865 §3/4.1/4.2关键结果与具体failure、Limitations/I前harness说明（I后的210任务清单非必要，返回截断不冒读完）；19894 §4–8，因Table3 α0.01 vs7.4.2 α0.1和τ原trigger校准具体问题深入受影响域、不扩全部附件。四项P5拟Only，等待same sole实际；总新23，前19已实际通过。19837只限制exploitation非全recon成本；19824全response共享advantage/顺序ratio非因果credit；19865 audit3FP3FN/mutation漏6；19894逐格非全胜/校准差额均保。计数收尾会同步正文，不据临时§1计数签DAY。

19793后到早全文证据局部改判：same sole实际取得venue官方repo PDF路径commit `1ff00a6c932d2464e8b6632da09f3b3122017144`、同head github-pages deployment5441574263 Jul14 13:39:00Z、pages run29337341431 success（13:38:35Z→13:39:13Z），并读该immutable 5页PDF与v1归一文本比较。venue PDF1191309B/SHA076e7c6e5d6de0ef700c4c3c6d27f4db480e8d343ea8d077536059d808492c09，v1PDF1189356B/SHAf5bb9a9a4b2be727978e55a6cd21b211b394f96daff40e1db04d4e2640ad3c2e；区别仅主页/arxiv侧栏和排版，四模型/方法/表1–5无实质新delta。依该独立原件裁决Jul23是同早全文再上传、窗外不重复收，不评分，不声称Jul15已审DUP；B5/R8的未见早文准入被这条具体证据取代，不因工作量或Books覆盖缩池。原R9计数内部不一与κ0.031反证留给Jul14事件，root已接定点恢复cue；作者未冒自行读完整PDF/无需重复Methods。

19894 same sole定点补核附Table14确认α.01/.1显著影响utility；README已加不采用主ASR+97%utility为一致已闭工作点。只局部隔离recipe/净收益，保有限机制Only，不全篇撤回。

## B11 实际来源恢复与第24项SAVE（18:58轮）

新增20–23已same sole R17实际通过，累计23=22Only+1NC。20270受影响N理由重开：完整AB后明确recognition先于endorsement/profile解释；P5=2+1+2校准/日期R18通过，作者随后实际读v1§3–7，已SAVE为第24项拟Only。exact DOI同名/findable/arxiv.content、registered `2026-07-23T01:59:09.000Z`、v1 Submitted `2026-07-22 15:22:14 UTC`，按B1/R2有限组合落Jul23，不以registered单值称公开时刻。人标950至少一人/611双人，固定边际null及估算非真实endorsement已正文收窄。待same sole实际。

新实际来源检查，不借其他日Coverage：

- OpenAI：index/footer实际RSS链接`https://openai.com/news/rss.xml`，web报不支持text/xml但native正常取得REXML 1387 items；这是完整收到的feed条目数，不是当窗命中或题摘分母。实际July段Jul31至Jul07，窗边Jul22五条→Jul23 `Launching Health in ChatGPT` (`Thu, 23 Jul 2026 00:00:00 GMT`)→Jul27 `How AI is expanding what people do at work`，Jul23唯一该垂直health产品。原站web页https://openai.com/index/health-in-chatgpt/明确Jul23/Product，核心是连接records/AppleHealth、隐私控制与医师健康应用，非本项目通用模型/系统机制新增，N、不评分。native文章JS/cookie check不再重试；feed真实恢复解除旧“只首屏”范围，不据search0。Voice只是产品release，legacy shutdown在Apr22已公告不冒本日新research。
- Moonshot：作者实际跟随GetMore到https://www.kimi.ai/blog，完整当前research目录Oct24→Jul16 K3/PerceptionBench→Apr20→2024既往，无Jul23行；旧platform止2025与此合并定范围，不授全渠道绝无遗漏。
- MiMo：主站8 paper最新Jun29已核；动态Blog路由从真实script `https://cdn.cnbj1.fds.api.mi-img.com/aife/mimo-blog-fe/doc_build/static/js/4752.452e255d.js`取，再逐页真实header，不拿template frontmatter代正文。主线14路/date如下：`/blog/mimo-v2-6-tool-call-repetition` Sep27；`/mimo-v2-6/article.html`（主入口iframe）Sep22；`/blog/mimo-code-long-horizon` Jun10；`/blog/mimo-tilert-1000tps` Jun08；`/blog/mimo-v2-5-inference` May30；`/blog/mimo-v2-flash-hss`与`/blog/mimo-v2-flash-safety`实正文均Dec22,2025（不是template Dec19/18）。其余真实/blog页各iframe分别指向`/mimo-v2-5-asr/index.html`和`/mimo-v2-5-tts/index.html`（Apr2026月精度，非Jul）；`/mimo-v2-5-pro/index.html` Apr27；`/mimo-v2-5/index.html` Apr22；`/mimo-v2-pro/index.html`、`/mimo-v2-omni/index.html`、`/mimo-v2-tts/index.html`均Mar18；`/mimo-v2-flash/index.html` Dec16,2025。以上全部同https://mimo.xiaomi.com域，正常公开原件、未用locked browser；无Jul23。材料科学Blog仅标题越界不开展Methods，非缺漏。旧模板与真实页日期不同保留，不把模板值当零命中依据。
- Google DeepMind：实际news page1到page2，page2完整8个July条且之后June夹窗；点开各真实页头分别RoboticsER2/Robotics2 Jul30，Lyria3.5 Jul29，Genesis$40M Jul22，Cyber与3.6Flash组合均Jul21，bioresilience Jul16，ATLSaathi Jul14。无Jul23 Blog，月页标签本身不授日期，已核原文header，不扩这些窗外Methods。
- GoogleResearch：真实year页month下拉`data-value=/blog/2026/07`，该July页实际6条、无分页：Jul30 ScienceOne，Jul22 SymptomAI/quantum，Jul15 diffusion creativity，Jul09 SensorFM，Jul07 traffic。无Jul23Blog，不拿首屏最新Nov作Coverage；独立Pubs只year/sort、当前1–15/11678，无日过滤，仍有待有限判定，不授Blog涵盖Pubs全部。
- Meta：Research原入口web0行但native400454B主要JS，不能zero；真实https://ai.meta.com/blog原站可解析，当前首10（其中AprilSpark特色置顶及非严格日期排序），明确Jul27/Jul21/Jul09/Jul07/Jun29等，真实Next链接`https://ai.meta.com/blog/?page=2`尚待有限跟进，不以首屏夹窗证明所有分页。
- MiniMax：中文/英文Jul31→Jun09→Jun01已实读；AgentTech跟随https://code.minimax.io/docs/techblog、对应.md和llms.txt正常取，当前12技术页仅Sep19起、无旧目录链接，不授Jul23不存在。后续只有限旧入口/历史快照资格，不无穷整个机构。

CoLT追加：tag immutable130a... tree `truncated=false`；已作者实际读REVISION_EXPERIMENTS具名E11/round8（其余初段返回截断未冒全文），phase_transition(.fill).json、policy_grid_c30_seed42.json、boundary_cross.json。n40 density sweep/learned≤MRV与三seedprotocol/严格criterion falsified已在tag，不能强造paper§8新P。release NotFound/events0已B6，CITATION无date-released由sole另核；本次一次公开WaybackCDX `url=github.com/ad3002/colt*&filter=timestamp:202607`收到[]，不证明当时不公开，也不继续无限找假想渠道。具体早core+结果的公开资格仍未闭，不按tag/commit Jul15直接搬日期、不正面采用；提交same sole窄资格裁决，不因工作量排贡献。

后续有限来源边界：Meta真实Next `?page=2`作者已实际读，page2主列表最晚Mar27/Mar11,2026，余至Oct31,2025；特色slot重复Jul27/21/9/7不当新分页命中。首两页存在固定特色/非严格排序，故可核该具体Blog片无Jul23，但未拿它覆盖独立Research/Pubs。Google Pubs `?year=2026`正常响应仍当前1–15/11678及only title/year sort控件，无日字段；不翻779页或把全年467研究扩成题摘队列，历史Pubs日期片隔离，不授zero。AgentTech正常.md+llms.txt12技术路由均同当前Sep19起，有限date search返回用户share无关内容、不是官方历史材料，不当Coverage；旧Jul23片仍单列日期缺额，不能说不适用。

## B12 下一批完整AB准入（先于方法）

作者实际读exact-v1完整AB、history及现有comments字段：20115 linguistic construction+causal patching、20146 sycophancy modes、20153 Gaussian smoothing quantized NN、20205 StatLoRA、20214 ELSAA、20251 FiCT coordination。无当前可见withdrawal/correction cue；20251后v2只看history不全版复审，不取Oct成果。六项均有具体主线机制/边界潜力，不因局部或语言学题材自动N；各2+1+2=5，标准必要，日期待exactDOI组合。

| v1 | 准入链/必要域 |
| --- | --- |
| [20115](https://arxiv.org/abs/2607.20115v1) | 意义保持也不保stance→六种controlled construction rewrite与activation patch恢复→区分输入语义稳定性和可干预位置；核rewrite语义/四模型/readout，不能把patch恢复当完整因果唯一定位 |
| [20146](https://arxiv.org/abs/2607.20146v1) | 单轴sycophancy假设→三mode同表面但可分表征/attention→干预须核mode而非只压一维；核948情境/线性可分的split与标签构造，不把probe等同因果机制 |
| [20153](https://arxiv.org/abs/2607.20153v1) | 量化网络不连续→bounded local oscillation下Gaussian surrogate局部界→平滑/梯度代理须保局部/维度/噪声假设；核定理条件与binary perceptron示例，不外推LLM部署鲁棒 |
| [20205](https://arxiv.org/abs/2607.20205v1) | rank importance缺统计语义→optimizer trajectory渐近分布与p-value budget allocation→rank剪枝置信解释需满足过程条件；核CLT假设/有限步/匹配rank，不把AdamW全域收敛当定律 |
| [20214](https://arxiv.org/abs/2607.20214v1) | sparse/global分支归一质量不同→denominator-aware attention-mass fusion→近似attention需核分母与成本；核operator/支持质量/复杂度及实际实验披露，不由AB无数字先N |
| [20251](https://arxiv.org/abs/2607.20251v1) | 结构generalization是否靠直接暴露→FiCT删全部unlike coordination仍学会局部结构→要区分数据暴露与组合支持；核过滤控制/模型/判断协议，不因语言学排除或推广无限compositionality |

Qwen当前目录已正常恢复：从上述真实p_home-index.js的常量`/api/v2/article/retrieval`与调用`{type:"qwen_ai",language:"en-US"}`，GET `https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US`实得success=true，data只有articles40、无next/total/pagination字段，含完整content。作者实际提取40条的extra.date与正文article:published_time两列，只有QwenImage3.0的Jul21 vsJul16在July，两者均窗前；相邻AgentWorldJun23 vsJun22、Qwen3.8 Aug03，其余40无Jul23。两字段存在多条差异不静默换名，但不影响本窗排除日期；不为判本日追查所有窗外首次。这个当前官方catalog片可核，不把浏览器locked变目录零事件或永久外阻。此前`/api/config?research.research-list`只是app config，不能算研究结果；Ruby `Hash.except`不支持首次解析失败，已改reject成功读全40，不冒失败Coverage。未访问其private git_url、未模拟身份、未恢复Hunyuan或locked UI。

## B13 后续六篇完整AB与标准路由

以下作者均actual exact-v1完整AB/history/当前可见说明字段，准入先于方法；没有可见撤回纠错信号（含词correct并非勘误标记），日期待exactDOI组合，不按ID当日期。20153等B12方法尚待开始，不冒这里已Methods。

| v1 | 准入链/评分/必要边界 |
| --- | --- |
| [20265 Maskability Index](https://arxiv.org/abs/2607.20265v1) | prompt与pretrain objective匹配不可只凭模板名→masked/unmasked DepthRank差作MI并对照relation生成→模板选择需核相关性/混杂与是否超task；2+1+2=5，标准 |
| [20268 PoTRE](https://arxiv.org/abs/2607.20268v1) | 单一路径/同质扩采样脆弱→四heterogeneous agent+task-adaptive aggregate→需比较composition收益与token预算；2+2+2=6，标准，Finance仅通用router反侧不开展金融应用 |
| [20286 Sound Probabilistic Safety Bounds](https://arxiv.org/abs/2607.20286v1) | 稀有harm无采中不等安全→latent导引AR tree与sound lower bound→须区分伤害概率下界和安全上界；2+2+2=6，标准核oracle/概率/采样假设，不因safety词扩全附件 |
| [20301 Temporal Portability](https://arxiv.org/abs/2607.20301v1) | base持续变LoRA patch是否失效→10步CPT与near-orthogonality解释→迁移需核更新几何/任务边界；2+1+2=5，标准，不由高维随机向量直接保证真实delta |
| [20594 Recurrence Algorithm](https://arxiv.org/abs/2607.20594v1) | tied loop不是自动学算法→controlled group-word的frontier/budget与damage-cone→测试loops须区分训练contract与尾部metrics饱和；2+2+2=6，标准核population/对照/外推条件 |
| [20327 PyroDash](https://arxiv.org/abs/2607.20327v1) | small-large协作route成本高→SLM controltoken单handoff/三段训练→offload策略应同质量预算核实际成本；2+2+2=6，标准核冻结LLM/access、定价/调用/trace重传和对照 |

## B14 B12六篇作者必要/实际SAVE

新增25–30已SAVE：20115/20146/20153/20205/20214/20251，均拟Only，20214具体Flash memory/对照误述加深受影响域（仍5分，不因问题改分），其余标准。same sole B12全部AB/日期已实际独核；六DOI全部findable/arxiv.content/同title，registered Jul23 UTC依次01:55:45、01:56:26、01:56:35、01:57:44、01:57:56、01:58:44，Submitted原字段B12/原abs可核，组合全Jul23BJT。无全版/附件队列；书未改/held0。

作者必要读：20115§3/4/6（一次长返回§3.6/4.1截断后已单独完整恢复）；20146§3/4/8、5.1/5.3、N/O，5.4曾部分截断，不采用其个别head清单/数字，不扩全H–M；20153§2/3含局部定理及4.2/5（4.1个别smooth primitive未采用不追）；20205§2.2、3.1/3.2（关键conditions/递推单独恢复）、4、5.1/5.2/5.4、6，5.5只用实际返回的200-seed诊断/finite-limit口径不冒全部敏感性；20214§3.1/3.2/3.3、5–9、D（具体归一/硬件/复杂度/反cell）；20251§3–5、3.5与4开头截断已定点恢复拟采用ppl/判断部分。足够支持/关键反侧即停，未冒实现复现。

20115有限venue核：官方Stuttgart[Sep24公告](https://www.ims.uni-stuttgart.de/institut/aktuelles/news/IMS-presents-13-papers-at-EMNLP-2026-and-Konvens-2026-and-associated-workshops/)给KONVENS Sep14–17；作者页当前arxivpreprint+accepted，精确标题查无具名早正文，不因此发无限早日请求。20153 official[IFAC conference](https://ifac-control.org/conferences/23rd-ifac-world-congress-in-busan/) Aug23–28，abs只accepted/6页2fig，有限精确题搜索仅arxiv及后索引，无更早正文锚点；不以accepted自行迁日，也不称证明所有渠道从未早发。

20214具体问题交sole：§6给Exactflash memoryΘN²不作为一般FlashAttention HBM事实采用；不采用64K collapse/OOM的理论必然解释或99%interaction当墙时。必要归一、负cell、futureLM/fusedkernel边界正文均已保。20205只conditional CLT/有限heuristic不宣校准多重检验；20251过滤漏1/100和等句非等token都落实；20146raw-transfer近chance/每域zscore非未经适配迁移均保。等same sole对本批实际SAVE，不据暂时§1数字签DAY。

## B15 模型/系统相关九AB分流

作者实际exact-v1完整AB/history/comments：20351 modality orderTTT、20372 experientialabstractions、20379 decodabilitysupervision、20596 single-tokenSAE、19661 ECRAMcontinual、19768 AlphaRoute、19893 Odin、20141 chipletscreening、20358 PolySim。先贡献后方法，当前既有23/24及B12实际不受影响。

P：20351 `2+1+2=5`（语义无关模态次序改变→asymmetric test-time consistency→需核adaptation数据/同label泄漏与sufficient patch非全circuit）；20372 `2+1+2=5`（trace抽象能否复用→检索与RL双路→记忆收益需分任务/老师/成本）；20379 `2+2+2=6`（activation reconstruction不惩false细节→grounded-vs-true/evaluator-swap+RECAP→解释可信须独立读出核），20596 `2+1+2=5`（同token SAE causalrole未必跨family→full-layer ablation/深度恢复→需把local冗余与可替代性分开）；19661 `2+2+2=6`（IMC噪声/训练支持不足→ECRAM+软件可见instruction co-design→需核device/系统模拟与MNIST边界）；19893 `2+2+2=6`（mutable primitive依赖不同layer barriers→调度窗口/发布验证→需核quality-first与delayed-read语义）；20358 `2+2+2=6`（概率embedding MC难映射CiM→polynomial basis+bilinear surrogate→检索不确定性和crossbar代价需同核）。所有是潜贡献，未冒必要已读。

具体早venue cue仅有限恢复：19661 Comments=extended abstract of AICS2025 poster，需核原poster同core/本窗新增；19893=HPDC26 poster/further submission，需核具体poster而非整会；20358 acceptedICCAD2026只venue状态，先确切会议/原文线索不自动早发。20372v2Aug30/20379v2Aug19/20596v2Aug29只history，不取后版成果。日期仍exactDOI待核，不按编号相邻授Jul23。

N不评分：19768 AlphaRoute完整AB仅把现有LLM/KG约束用于VLSI penalty调参，主新增是领域routing search/overflow指标，未给能改变通用模型/系统机制或代价边界的独立增量；非因hardware词或纯题名排。20141完整AB是generic preassembly chiplet寿命Bayesian screening+4000syntheticdie，AI-SoC标签未新增本项目模型执行/训练/推理/平台机制，也未给真实AI workload取舍证据；不把所有半导体可靠性题自动收入。无当前纠错/撤回信号，日期未独核且不影响N停止。

低Submitted22个精确ID已对本授权Jul22/23/24当前candidate row定点rg，无匹配；这只是未发现candidate-DUP，不能授window日期或已有有效审阅，后续仍先AB/资格。正文§2已换真实14日源范围，当前未完成Arxiv普通项和精确保留片分开，不再沿用机构登记晚的假不适用。§1暂同步新30/前24实际，后6等sole实际；未签DAY。

## B16 world/generation六篇完整AB准入

作者已actual exact-v1完整AB/history/comments，先于方法均P：

| v1 | 具体链/评分/必要域 |
| --- | --- |
| [19719 Koopman Dreamer](https://arxiv.org/abs/2607.19719v1) | 长imagined rollout难控persistent/error→bounded spectral rotation-scaling+bilinear action与consistency→稳定性须核收缩与信息保留；2+1+2=5，标准核rollout bound和DMC/UAV条件，不外推spectral core保证全系统 |
| [19850 SOPD-SocialNav](https://arxiv.org/abs/2607.19850v1) | 小VLM导航distill监督浪费→teacher entropy择token+JS目标→需核teacher entropy是否真decision与丢梯度代价；2+1+2=5，标准核onpolicy/部署范围 |
| [19876 KineBench](https://arxiv.org/abs/2607.19876v1) | worldmodel视频执行误差混入IDM→显式pose提取+物理闭环→评价须把新extractor误差和本体约束分清；2+1+2=5，标准核20task/串联模型/metrics归因 |
| [19880 EA-Nav](https://arxiv.org/abs/2607.19880v1) | 同视觉不同geometry动作不同→geometry tokens与分开的spatial/risk修正→cross-embodiment须保形体/高风险sample分布；2+1+2=5，标准核Internet预训练/注入/控制 |
| [19895 OSVE](https://arxiv.org/abs/2607.19895v1) | one-step编辑仍需inversion/temporal一致→learned noise encoder+SAE/UFE/windowanchor→加速需同质量/帧数计完整encoder成本；2+2+2=6，标准核155–171×设置及长视频限制 |
| [19919 Diffusion ReRoll](https://arxiv.org/abs/2607.19919v1) | monotone denoise锁住已稳定片段→selective renoise跨horizon互相修正→收益须核noise schedule/rollout预算与commit取舍；2+2+2=6，标准核规划/策略/videoaction对照，不取Octv2 |

19850 Comments acceptedWRC SARA2026、19876 acceptedECCV2026为具名venue状态，只有限查具体更早正文信号，不自动搬日/扫整会。19719后v2Aug01、19880后v2Jul29/v3Aug05、19919后v2Oct11只history，不以这些版本替本窗。日期仍待精确DOI组合。前25–30已SAVE、V3当前通过、限定diffcheck0；未清普通或签DAY。统计例旧16+新30=46，不用1076/248作正面新分母。

## B17 余十world/multimodal完整AB准入

作者已actual exact-v1完整AB/history/comments，以下均为具体潜贡献而非仅应用指标，先评分后必要；日期尚待，未进确定候选：

| v1 | 具体链/评分/必要域 |
| --- | --- |
| [19923 WearWow](https://arxiv.org/abs/2607.19923v1) | 多condition长视觉序列浪费背景token→2D packing/剪背景保空间与双reward→核token收益与保geometry/奖励hack反侧；2+1+2=5，不把fashion题材自动N |
| [20048 importanceOBS](https://arxiv.org/abs/2607.20048v1) | 均匀重建剪枝损semantic salient→spatial importance进OBS目标→核conditioning/attention作为importance代理的偏差和压缩成本；2+1+2=5，不取Sepv2/v3 |
| [20061 ReferTrack](https://arxiv.org/abs/2607.20061v1) | VLA抽象latent target难监督→indexed bbox再waypoint/TVBI historyqueue→核错误传播与单view条件；2+1+2=5 |
| [20125 HeadCast](https://arxiv.org/abs/2607.20125v1) | 统一KV淘汰伤longrange时序→warmup按head四类分cachepath保Global→核分类稳定/workload/端到端速度；2+2+2=6 |
| [20175 PerceptDrive](https://arxiv.org/abs/2607.20175v1) | 冻结perception prior受窄接口损失→prior-retention+scene gates/privileged训练目标→核offline特权与inference单trajectory是否可比；2+1+2=5，只VLA机制不泛全自动驾驶 |
| [20207 SeededGrasp](https://arxiv.org/abs/2607.20207v1) | VLM直出grasp/联合训成本高→semantic seedpoint条件化轻量geometry执行→核2.5M数据、多embodiment与失败链；2+1+2=5 |
| [20293 EVO cache](https://arxiv.org/abs/2607.20293v1) | uniform cache refresh忽略block-time冗余→全schedule evolutionary/offline性能gate→核搜索成本/target早停/闭环质量；2+2+2=6，PRCV accepted非直接首公开 |
| [20345 DEED](https://arxiv.org/abs/2607.20345v1) | naiveVLA微调不稳→控制频率对齐/减少VLA调用及experience prefix实物反侧→核具体integration失败/单场景可迁移边界；2+1+2=5，不只retail指标，也不取Novv2 |
| [20357 SmartVL](https://arxiv.org/abs/2607.20357v1) | token与LLMcompute独立优化漏coupling→共享budget/latency estimator训练双controller→核预测latency与实测Pareto/训练费用；2+2+2=6，ECCV accepted状态不自动搬日 |
| [20368 SGF](https://arxiv.org/abs/2607.20368v1) | rollout frozen历史KV无futureloss写记忆→双pass重算contextKV/梯度而不BPTT全部rollout→核stopgradient仍保哪条依赖/额外训练成本；2+2+2=6，只v1，v2SubmittedJul24不自动当Jul23revision |

same sole已读B12六actualSAVE通过，累计新30=29Only+1NC；B13六准入通过但20594注册Jul24 01:44:10Z导致可能公告跨Jul23/24，必须有限恢复实际日资格，未入候选、不按Submitted/编号强定Jul23。其余五日期组合待sole补关系字段，不冒当日已闭。B13方法尚未展开，仅headings导航已取。

后到精度修正：20596 DOI registered同为Jul24 01:44:12Z，未入Jul23确定候选，与20594同日期方法有限检查。MiMo B11列出的实际路线总15＝主页14主线（含V2.6入口）+另核的相关safety页1；safety不冒主页原15总条目中的一条（主页另1是materials）。正文已明确14主线+related safety，不制造读完全相关附件。§2末撤回措辞改为未采用withdrawn版本、19686v1/v2分清，非无withdrawn family。

## B18 三项READY实际SAVE，精确日期/伪码cue保留

作者已SAVE新增31–33：20265 MI、20301 temporalportability、20327 PyroDash，均Only（P5/P5/P6）待sole实际。作者实际读20265§3–7完整；20301§3/4.2所需slice、4.3五assumptions完整/5/E（初长返回所用条件已单独恢复），20327§3.1/3.2/3.3主要训练、3.3.4完整reward、4.1/4.2/4.4/6，未采用截断的某些SFT细节或qualitativecase，不为补齐无关段扩附录。三个exact DOI作者另取同title/findable/arxiv.content、registeredJul23分别01:59:03/01:59:53/02:00:30Z，v1Submitted均Jul22下午，R2组合落Jul23。MI r>.9非MI独立系数/需要gold；portability大模型CPT高rank近似与loss/accuracy区分；PyroDash四token价估算/训练成本/双λ工作点分开已正文落实。

20268 PoTRE作者已实际读§3.1必要agents/3.2、4完整、5.1/5.4关键counter/5.9/6、G.1/H.1（其余Appendix不默认）。已知比4-CoT同synthesis39.80vs38.88却260Kvs119K tokens，synthesis对simple summary仅+.36pp；ReThinker token/cost是作者按假设估算、非实跑，同Flash680.5M输出大于假设215.8M，不能叫严格等token优势/latency只max(components)。但后到Comments=acceptedTMLR2026，需有限原venue早正文资格，未SAVE当窗first；标准必要层保留不重做。

20286作者实际§2–6及A.1 Alg1/2已读，具体Comments完整class mathjax字段后到明确早稿`https://openreview.net/forum?id=papImkPLf5`。same sole一次正常web实际redirect `/challenge?redirect=/forum?id%3DpapImkPLf5`要求verification，止该resource/session，不走API/PDF绕挑战；早文/修订delta日期资格具体隔离，不先候选/评分，原P6潜贡献/已读证据保留。去重问题也独核：Alg1全部child unsafe时无显式expanded/removal，Alg2harm后break未从frontier移除，不能拿所列伪码认证实现soundness；互斥prefix-cylinder/原解码probability/monotone oracle下求和原则仍有效，keyword实验非semantic safety。本项未正面采用，不将普通未Methods伪装受阻（Methods已足，必要资格确挑战）。未取代码链接，HTML只有通用arxiv feedback链接，不冒实现已验。

20594/20596一次精确标题+July search只返回第三方索引/author当下EMNLP2026信息，未给Jul23原日公告；不使用第三方Submitted作公开日期。既有arxivadvanced无日查询、合法month无日group的限制B6/B7仍有效，日期联合区间跨Jul23/24不截目标日。后续仅具名新原件资格或精确隔离，不无限月目录方法队列。

## B19 七个评价/Agent完整AB与三个具名资格恢复

作者actual exact-v1完整AB/history/comments：19629 AdaptiveCapitulation、19633 LENS、19695 NavVerse、19701 SafeGen、19790 Trace、19834 D2VBench、19847 Auto-Fill。此前B4只含糊NAV，现正式分流；无可见撤回纠错标记（本次Comments regex已适配mathjax）。

P：19629 `2+1+2=5`，反复vulnerable-user约束→900sessions测validation后转facilitation的冲突路径→核真实共同失败/编码与MRS仅建议而非安全保证；研究LLM响应对齐不作临床建议，不按情绪题材自动N。19633 `2+1+2=5`，clutter abstractions人工难扩→LLM闭环merge/prune→核碰撞/省略导致规划错误及三类controller条件。19695 `2+1+2=5`，indoor/outdoor分测漏执行过渡→continuous physics/executable接口的安全-成功差→核执行/10000episodes与VLA/modular对照，不因只新场景就收。19701 `2+1+2=5`，rare failure分布难造→catastrophic endpoint+几何边界条件diffusion→核生成可行性、judge与真实控制不能混。19790 `2+2+2=6`，视觉RLVR难同时宽/可复验→sharedsemanticstate grammar/program分离→核verifier/transfer归因与64K训练budget。19847 `2+1+2=5`，SLM专长和误自信→world/text/code三specialist+calibratedabstain→核precision-coverage/cost，不把2200table域结果泛通用LLM判断。

N：19834 D2VBench完整AB给10000 daily dilemmas/158价值细类、MC+open-ended混合评测和八模型分榜，未指出这批结果修正哪项具体评价前提/失效归因，主要是覆盖扩充与更细分类；不因价值主题或中文/英文标签越界排，亦不与20270的recognition prerequisite反侧混同。不评分，日期未独核不影响关闭；没有用AB缺实验细节否定已清楚机制，此项决定在实际新增仍只目录/形式组合。

资格恢复（非普通未读改external）：

- 20268 acceptedTMLR具名原件从[官方papers](https://jmlr.org/tmlr/papers/)实际找到July2026条及exactnote `wApf83NZmh`；正常web一次打开 `https://openreview.net/forum?id=wApf83NZmh` 实际redirect `/challenge?redirect=/forum?id%3DwApf83NZmh` 要求browser verification，止该resource/session，不用API/PDF换路。GoogleResearch同名页只year和同AB，无首日。已读必要层B18保留，但早正文/本窗实质delta资格具体隔离，未进Jul23确定候选，不因方法费时改N。
- 19893 Odin related DOI由官方Crossref [10.1145/3806645.3820072](https://api.crossref.org/works/10.1145/3806645.3820072)实取title=`Odin: Harnessing Rendering Visibility to Break Global Barriers in Distributed Point-Based Neural Rendering`，published-online/print均2026-07-13，createdJul11不冒首公开；paper title后变不能单独证明new。实际publisher链接`https://dl.acm.org/doi/10.1145/3806645.3820072`一次web403 Forbidden；未切同站PDF绕访问，原poster/core与v1具体delta仍待可用原件，不当Jul23全机制首次。
- 19661作者[官方publication页](https://ghose.cs.illinois.edu/publications.html)实际SelectedPosters精确同四作者/同题，presentedAICS November2025，但唯一题目链接仍是2607.19661新arxivPDF，没有原poster正文；精确title search仅该作者页/arxiv和后索引，不能按会议年份直接移全文日期，也不凭extendedabstract给全机制Jul23first。有限原poster资格待恢复，不扩2025报告或临床/材料研究。

## B20 剩余七个评价/Agent完整AB分流

作者已actual exact-v1完整AB/history/mathjaxComments：19857SkyAnchor、19899ARAT、19910MVBench、19949SenWorld、19996CLARK、20005SafeRemediation、20219HalluTruthQA。

P：19857 `2+2+2=6`，stream tiny-target compression/history预算→semantic tokenrouter+hierarchicalmemory→需核selection/未来帧禁用/质量与state成本；19910 `2+1+2=5`，renderedUI外观正确不保数据/交互→Tableau state→IR/可执行interface和三维验收→核可执行性与binding/interaction的独立盲区。19949潜P `2+1+2=5`（尚不正式评分/入选）：纵向隐私context难定oracle→eventsource snapshotpointer labels→需核groundtruth/分布/检索error归因；v2 Jul23 03:42Z明确withdrawn、后v3/v4正常，待same sole按精确version/原因裁决，不取v3/v4倒灌、也不自动把v2当family行政撤回。

N不评分：19899实际RF+kNN intrusion classification与clinical validation，无LLM/tool agent机制，正文AB只把经典相关分类错误类比到agenticpipeline，非本项目新主线证据；保具体agreement failure已有研究但不能凭agent标签引入普通分类应用。19996 CLARK是KG/rule mining/LPMLN用于两医疗classification应用，未有本项目大模型/系统机制新增，Science应用不借KG节点回流。20005 AB是通用microservice IT-ops日志offlineCMDP/HITL triage，未涉及AI workload/model lifecycle或LLM执行机制，只能类比repair-agent风险，未形成对本项目的直接主线增量；不因agent词全收。

20219重新完整AB后最终N：不是Arabic或value/域范围排除，而是2,400expert数据与detection/span/verification/explanation四现有能力的标注/分榜扩展；不同任务/不同metric最优值及“无单模型全最优”本身未构成受控混杂或机制反证，未新增能改变现有评价前提/设计取舍的独立证据。保留其细粒度任务描述/代码，不把Books覆盖或分数工作量作N理由；若原件出现具体共同失败/控制反侧再局部重开，不以语言排全类。20270识别→endorsement前提的具体有方向错误路径仍有效，两个理由不可互换。此项日期未独核且无纠错撤回信号，不为N创建材料请求。

中间QA（非完成SAVE/FINAL）：2026-11-14约19:18实际V3通过、限定diffcheck0；旧16 row各原样且只一次，整个旧§4含标题23986B/SHA00ff658e9cbef3168867f669d283b933aef96eebf9b042e66782bc06eb423938仍连续一次；当前49=旧16+新33，README SHA1dbabb92d5abe39e9de23b8e3ec69038c3bed8987a87f12f9f2534adb871c8dd。不是day完成，作者仍普通工作。

## B21 低Submitted登记日线索第一11完整AB/日期原字段

作者逐个exact-v1完整AB/history/comments实际读，无candidate-DUP检出只B15范围。十一均潜在主线贡献：19358LISA（linear+sparse/index/head-KL）、19360lifted-state（exception/shattering控制）、19363AdaRoPE（head-specific rotation/scale）、19364statSAEsteer（quality-conditioned steering gap）、19359ProGraph（narrative traversal与compression residual分责）、19355L2D（source reliability/truth update控制）、19351OpenEvoShield（dual drift/continual defense）、19375EconEvals（能力/真实usage/time-save估计口径）、19395PrefixGRPO（环境replay validstate与historicaltoken loss）、19390orthogonal-read（trainability/escapehazard与storage分开）、19378HyenaND（nativeND convolution/kernel成本，不因部分Science workload排整通用operator）。没有因访问/Books覆盖或small结果降N；尚不评分/入候选，先资格。

原Submitted-v1依上序实际为May29 03:05:29Z、Jun02 01:24:33Z、Jun05 05:09:15Z、Jun05 19:27:31Z、Jun01 09:48:16Z、May22 12:13:16Z、May13 04:28:46Z、Jun26 22:26:40Z、Jul03 05:07:22Z、Jul02 18:54:23Z、Jul01 02:39:18Z，均早于本次Atom Submitted包络。不能只从7月ID/登记日跳到Jul23首次，须逐个精确DOI+真实字段检查跨日可能，处理实际更早正文/版本cue；仅题摘/metadata不冒标准Methods。19390 v2SubmittedJul23 12:47:31Z也不冒当天已公告；19360ICML PhilosophyWorkshop/19363ICML2026状态本身不替公开日，后v2/v3不回填。

## B22 恢复校准、两项实际SAVE与第二11题摘

压缩恢复重读当前AGENTS/适用合同/每日来源/Prompt/ROADMAP和当前路由，不重开旧16或actual33有效层。作者actual19719 IV–VII，V完整prop已局部恢复输出；19850 III–IV及Eq5/6原MathML/TeX完整核。已SAVE新增34 KoopmanDreamer标准Only、新增35 SOPD受影响深入/中心争议H，待same sole实际。后者不采用表收益/不自行修负号；普通未读和H分开。current官方说明作者另取：19719 v2只声称presentation改进/技术结果结论不变，不取v2正文；19850仅WRC SARA accepted，无纠错/撤回。same sole已补actual33 current说明，无新增受影响信号，19686v2既有行政撤回边界保留。

19899共同错误理由局部修复：重读完整AB及§4–6/8后撤销B20按RF/kNN非LLM排除的N。P5具体链为不同inductive bias不保独立错误→同pair routing/override/entropy gate及RF strength/SVM替换反侧→disagreement不能单独当安全升级门控；same sole准入已通过，日期/current/PAAMS早cue待有限独核。1.70%含perfect analyst处理6.79%，自动条件1.75%；RF strength同时feature37→30非单变量，90.6%指postoverride危险underpred，clinical只边界不采用，不把结果升级为LLM通用证书。

低Submitted第二11作者现已actual逐个exact-v1完整AB/history/comments：19396 CrackedPDFs（隐藏指令/paired confound与shortcut audit）、19399 offline-guided VLA-RL（训练效率/OOD取舍）、19405 CoTFormer reproduction（仅摘要称将测controlled OOD/未给actual反侧，决定准入仍有限补读）、19408 reward-aware ES（zscore+binary小N零advantage机制）、19424 JailMeter（拒答噪声/证据裁判）、19431 BRIM（双operandbit稀疏负载平衡）、19433 Chronos（当前AB主要既有memory threat/defense taxonomy，具体新反侧资格尚待定点）、19438 BaseRT（M5 tensor-prefill与memorydecode分路）、19449 guardrails-scapegoats（silent200/安全prompt引发错误拒答）、19450 REGEN（回收expert replay离线蒸馏）、19456 MoA decode（DNF导出熟知KV/GQA数学，是否新增取舍待有限准入）。后四争议准入不把主题关联自动变P，也不按日期未闭假装N。

Submitted-v1依上序Jul03 14:24:26Z、Jul06 05:24:25Z、Jul07 19:30:40Z、Jul08 00:19:03Z、Jul20 12:38:49Z、Jul20 20:18:34Z、Jul20 22:50:33Z、Jul21 06:42:18Z、Jul21 13:23:05Z、Jul21 13:36:23Z、Jul21 15:50:28Z。均早于本日Atom包络，下界与Jul23registered可能跨日；未评分/入确定候选，仍检查精确DOI及当前说明。19395后到current exactv2官方Withdrawn/NoPDF明确Table1部分Pass@8使用incomplete task sets，affected comparisons待修，与行政原因不同；v2排除/不评分，v1受影响Pass@8性能也不得采用。原exactv1只见旧history不能证明当前无撤回，日期资格另未闭，未为它扩完整Methods。

## B23 ARAT与三world实际SAVE

新增36 ARAT、37 KineBench、38 EA-Nav、39 OSVE已实际SAVE row+§4，均标准Only待sole实际；新39=37Only+1NC+1H。作者另actual精确19899 DOI registeredJul23 01:50:52Z/findable/arxiv.content同title；SubmittedJul22 08:35Z，R2组合当日闭。当前onlyv1/PAAMS pre-review，sole有限恢复官方Oct21–23及后2027书章无早正文cue，不无限假想。

作者实际KineBench§3–5完整；EA-Nav§3–5（长输出S4.1约177token截断已单独恢复，未采用未读段）；OSVE§3、4.1/4.2/4.4/4.5、5及必要A4计时/C1训练成本。已具边界不扩其余附件：KineBench保learned extractor/CAD/35probe/约10°误差与SPARC饱和，EA-Nav保future-depth只offline、actionquery不回写但risk更新context、19yawbins和非全胜/五trial，OSVE保U-Net-only/不同backbone/72h训练/globalanchor非streaming。作者actual current官方Comments/相关literal无新增撤回纠错；19876仅AcceptECCV。一次精确题搜索仅arxiv、官方ECCV accepted/后Springervolume、SOPD作者publication，无具名更早body；不按accepted搬日，也不授全渠道未早发。初稿三个英文标题曾误用解释性短称，作者另读exact-v1 h1后已在row/§4双处纠正为原题，未交错身份。

Auto-Fill venue具名早cue有限定位：官方PVLDB [vol19/p3160-he.pdf](https://www.vldb.org/pvldb/vol19/p3160-he.pdf)，DOI10.14778/3836663.3836680，19(11)3160–3173/2026；当前搜索Aug后收录不能定首日，必要metadata待核，不取后venuePDF替v1技术层。

## B24 ReRoll实际SAVE与低Submitted实际元数据

新增40 19919 ReRoll row+§4已SAVE标准Only待sole，作者actual§3–5及必要A.4/C.1/D.3完整。保联合训练/部署改变、真实calls/latency与relative gain、reset/seed/bestcheckpoint、全模拟边界。current官方Comments只有CoRL2026Spotlight/projectpage，无纠错撤回literal，不因v2号查全版。当前新40=38Only+1NC+1H，普通仍未清。

低Submitted22个exact DOI作者已全部actual取同题/findable/client arxiv.content。registered原值均Jul23 UTC，依B21第一11顺序：01:39:01/01:39:03/01:39:07/01:39:09/01:39:02/01:38:57/01:38:51/01:39:23/01:39:49/01:39:43/01:39:27.000Z；B22第二11顺序：01:39:50/01:39:54/01:40:02/01:40:06/01:40:28/01:40:37/01:40:40/01:40:47/01:41:02/01:41:04/01:41:11.000Z。精确Submitted同各原abs；各Available只2026-07，Updated-v1虽Jul23（依次00:00:15/17/20/22/16/11/07/32/55/50/35，以及00:00:56/59/01:06/01:10/01:25/01:31/01:33/01:38/01:53/01:54/02:00Z）也不改名公告。按官方时程/真实precision联合下界仍早跨多日；不能单独registered/Updated/ID宣布Jul23first。

作者另全部22当前官方Comments/withdrawal/erratum/correction轻量核。19395确technicalwithdrawn v2不采用，受影响Pass@8旧性能隔离；19396当前v2明确corrected paired-metric terminology/author/artifact信息，未采用其v2结果替v1，恢复时需保这条修订关系。其余未见新技术性撤回纠错说明，不把无Comments当全版本认证。19363 currentICML2026，19408 HiLD ICML2026，19449 KDDworkshop只是venue资格cue，未以accepted当first。有限精确检索代表19358/19395/19450只返原abs/后索引或repo当前，19363返官方ICML Downloads及作者June21CV但CV只title/accepted，无早正文日，未授窗外已审。arxiv advanced Announcement粒度year/month、合法month无日group的已核限制继续有效，未把可填通用datefrom解释为有效day announcement。

AutoFill追加实际Crossref [10.14778/3836663.3836680](https://api.crossref.org/works/10.14778/3836663.3836680)：published-print[[2026,7,1]]、published-online[[2026,9,4]]、createdSep04 13:42:12Z/deposited13:50:15Z，存在印刷名义日期与online事件区别；早body关系不能只凭Jul23arxiv组合跳过，已交same sole有限恢复。普通必要尚未读，此项未SAVE确定候选、未以metadata给fullbody资格。

低Submitted三项决定贡献事实的有限补读（非全Methods）：19405§3“Irreproducible claims”、4.2–4.3/5明确adaptive repeat权重抽取脚本错序与backend混杂、p-hop收益不等shifted-count泛化；有实际架构/评价反侧，保潜P，不因日期未闭改N。19433§5/8实际把DynamicsBlindness与三gap及表全部引自WoW[16]，结尾为MINJA/EchoLeak/AgentDoG/TEEs等既有防线synthesis，未新增这批受控反侧/机制条件；N理由是复述/命名与防御分类不足具体新设计增量，不是memory安全主题越界。19456§1.2/7/8实际自述四artifact均直接specialization原forward DNF/原StorageTheorem，KV append为plain concatenation、GQA为ψ selection/no新Omega derivation；数值对齐验证本身未新增可改变现代decode执行选择的布局/约束/资源权衡，不把既有KV共享收益借为新设计；N，不因无速度benchmark本身否定理论。两N保相关AB/原件理由，日期未核不再建不影响关闭的日请求；19405仅资格待核，不冒标准必要完成。

## B25 三模型评价实际SAVE与具体NC

新增41 20351 TTT标准Only、42 20372 NotesToSelf标准Only、43 20379 RECAP标准/具体NC已row+§4SAVE待sole actual。作者实际20351§3–6完整；20372§3–5/Limitations+A1/D1–2；20379§2–6/8（nativeSSL临时35失败后正常web原站精确v1已取，不涉及挑战/禁止会话），只用拟采用机制/对照/范围，不默认附录全队列。20351正文60超过61.8与min5.2宣传错按Table1隔离；20372blank模板/跨模型反侧、只有固定hyper与单epoch预算保；20379指定content/closed-vocab/privatecode-vgist和行为使用分开。

当前说明：三个nativecurrent请求都实际SSL35失败，空解析不记无标记；作者随后正常web official current三abs成功读history/Comments，20351onlyv1 preprint，20372v2/EMNLP Findings且无纠错撤回说明，20379v2无Comments/纠错撤回说明，不因此完整比所有版本。二者后body不用替exactv1。有限SSL失败不是永久外阻，普通工作继续合法原站恢复。

## B26 四个剩余具名发现题摘分流

作者已actual exact-v1完整AB/history/comments：19845SentenceSplitter、19848emb-diversity、19956 reliability-awareKD、20121OpenSkillRisk；normal native原站恢复成功，不把此前SSL作external终态。

19956潜P5(2+1+2)：蒸馏并非逐样本都有益→validation方向gradient gate及不兼容teacher几何信号→需重新核teacher覆盖/质量而非均匀KD；准入后标准必要核hurt proxy、数据选择和token/模型budget，不因Bangla语言题材N。20121潜P6(2+2+2)：真实third-party skill看似安全但执行越scope→沙盒诊断风险识别/干预/跟随指令三失效→风险推理与执行控制需分开；标准必要核263技能来源、真实actionoracle与framework/model条件，v2SubmittedJul23 09:17Z不冒本日修订采用。

19848N：完整AB主新增是统一existing embedding diversity指标tool/API与四种展示用途，没有给出使现有数据质量/采样选择改判的新混杂控制或测量边界；不是embedding主题越界，也不因工具低声望排。不评分，日期未独核不影响此关闭。19845AB只明确T5生成边界、symbolic-template监督→rawsplit→completionbootstrap流程/KGC与commonsense指标，是否有超出模块组合的新监督/边界事实尚不清；作者定点intro/conclusion决定贡献，不按题名收P或以未读普通方法伪阻。

## B27 余十一具名相关题摘分流

作者actual exact-v1完整AB/history/comments：19932ECoM、20082machineSelfReport、20129MGT-B、19913JANUS、19973GiantHippocampus、20083DynamicRubric、20090selectiveevidence、20062SolarOpen2、20064PRO-LONG、20092ENTRAP-VL、19962EvoThink。均从先前有界主题NAV具体cue恢复，不以248/1076变全类队列。日期/current/必要尚待，不把完整AB当Methods。

| 潜P v1 | 贡献一句链与拟评分/必要采用域 |
| --- | --- |
| 19932 | spoken math文本桥长→压缩文字兼作speechguidance+progressive curriculum→需核40%text非全部speechtoken/质量；2+1+2=5 |
| 20082 | 人类questionnaire未验证→同checkpoint base/post配对与双轴instrument→selfreport需分posttraining风格与真实内部体验；2+1+2=5，仅测量/行为不认证意识或福利 |
| 20129 | 静态tokenbudget漏长轨迹退化→uncertainty controller告警/rollbackKV/redecode→需分经验tail-factor与有效eprocess及chronology选择；2+2+2=6，AB明示earlier controller需精确事件delta核 |
| 19913 | prefix guard难见延迟风险→模拟未来/共同优化forecast与judge→需核forecast oracle误差/任务结束与保护utility代价；2+2+2=6 |
| 20083 | 近质量policy样本scoregap塌缩→response-set动态binaryrubric/evaluator-policy coevolve→需核scoregap理论与真实correctness/独立judge不互代；2+2+2=6 |
| 20090 | 全拒和全采都损有效检索→保useful/拒contaminant双义务的controlledset+DAPO对照→需核corrected325定义/无Holm显著与injection未改善；2+1+2=5，不因小负结果排 |
| 20062 | 固定trainbudget下扩MoE/longcontext→共骨架迁移+hybrid/数据mixture/多teacher consolidation→核fullpretrain非免费扩容、1M支持和各层cost；2+2+2=6，不凭250B型号抬7分 |
| 20064 | 压缩记忆丢信息/全保难检索→structured完整log+coding检索→核历史权限/动作轨迹与tokens/best@2成本分母；2+2+2=6 |
| 20092 | 文本only truth条件不能表达false-of-scene但possible-world→dual-modality item-conditioned干预协议→需核1500人工item/条件可比和未测任何模型的边界；2+1+2=5，只潜评价instrument新控制，不采用robustness结果 |
| 19962 | 缩短trace可能剪有益verification→自剪枝+failed-to-correct偏好合成→需核正确性filter/失败路径归因/训练预算；2+1+2=5，IJCAIaccepted只具体venue cue有限核 |

19973N：完整AB主论证来自脑结构类比/历史HardwareLottery/CNN经验，给HeterogeneousTopologicalNetwork模块化设计discipline但未具体实例化新执行/训练接口、可推演有效性条件或与现架构的受控新证据；仅命名/类比与规范性模块化主张不足改主线选择，不因脑研究或48页篇幅排。无纠错撤回cue，日期未独核且不影响N关闭。

## B28 多模态前五实际SAVE

新增44WearWow、45ImportanceOBS、46ReferTrack、47HeadCast、48PerceptDrive已row/§4SAVE待sole实际。作者必要实际：19923§3–5；20048§3–5并定点正标量λ在所列Hessian/OBS补偿的消去关系（未扩全proof/未核实现）；20061§3–5+A.3/B.2；20125§3–6与C/D/setup（初长返回setup约66token截断已单独恢复）；20175§3–5/6/12（初S3.3/3.4/setup缺段已全恢复，未借未读表外图像素）。五current官方abs作者另取精确h1/Comments，无撤回纠错说明，20048仅后acceptedNeurIPS2026/projectpage，不以版本号扩大正文比较。

五具体Only理由及关键反侧正文已保，不因题材泛N：WearWow固定canvas要动态scale/validmask，不把token利用率当净速或双reward认证物理/hack免疫；OBS非均匀M机制可保，λ整体标量趋势解释须额外实现项、暂不采用精确推荐配方；ReferTrack训练GTqueue/test自回归与2.6M数据、DTcollision反格/跨camera只是外部reference；HeadCast分类5×5proxy vs部署10×10cells、Global仍滑窗、steady-state排class费用/人偏fullattention/GPU型号ND；PerceptDrive dense3expert/NAVSIM非reactive/训练privilegedscorer目标/409.6GPUh与68ms分工。未核代码/复现/生产SLO，未强造Books gap。

R37前三实际已通过，新43=40Only+2NC+H1；后五SAVE后拟新48=45Only+2NC+H1，Books0/写位0，普通未完成。低22 R38同sole逐项metadata/current已独核：20潜日期资格仍跨日、19433/19456N理由待其受影响校准；不会给这些未确定当窗潜项扩完整Methods，19395技术撤回和19396paired术语纠正精确保留。B26 19845有限S1/5/6后发现contiguoussuffix相对randomspan的监督设计，作者窄潜P5请sole校准，不预先N或声称通用latentfactual真值。

## B29 后五多模态与PolySim实际SAVE

新增49SeededGrasp、50EVO、51DEED、52SmartVL、53SGF标准Only，54PolySim受影响深入Only已row/§4SAVE，等same sole actual。作者已actual20207§3–6；20293§3–5/A7，initial长输出表中间未采用段不冒全表，S4.1必要setup单独取（表中间截128token不涉及已读配置/代价，不作该缺cell主张）；20345II–IV，缺II-B critic/advantage/II-C监测已单独完整恢复；20357§3–5，3.2/3.3/setup缺段已完整恢复；20368§3–4/A3/A4/F，setup与96forward恢复必要独取；20358§2.4/3–5，4.1软件/代价缺段已单独完整恢复。其余附录/未采用图像素不扩默认队列。

六具名边界均正文实际保：Seeded2.56M含eval/heuristic+conditionalgrasp分母/Deltojoint手适配；EVO离线task搜索/20quick50formal经验非证明，8x主列近FLOPs比而真policy3.4x；DEED同task套装/32→42→22与reset4→1→1、latentdensity未证failure因果；SmartVL prefillFLOPs非墙时/softmask+inferprojection/反cell；SGF恢复KVwriter非fullBPTT，forwardfidelity非gradient等价/peak增加、stable减少/硬件ND；PolySim只sym不保PSD，错误sqrtA解释、S²硬件墙时与PTQ物理极限不采用，保一边bilinear代数路线但不认证作者实现。六current官方abs精确题/Comments作者另取无新撤回纠错literal，仅PRCV/Humanoids/ECCV/ICCAD等venue说明不替firstbody或取后v2。

R40已actual前48=45Only+2NC+H1，六SAVE后拟新54=51Only+2NC+H1。Books0/窄写位0；普通评价与B26/27新P必要仍可执行，不签DAY。

## B36 DAY后真实终存/全稿selfread与QA

same sole R53 DAY已actual通过（2026-11-14T20:21:22+08:00）；随后作者实际SAVE完成态/检查时间20:22:11的header及§1/5/6，未改已验技术层。作者从磁盘依次完整读1–100、101–200、201–300、301–400、401–500、501–600、601–700、701–810（已覆盖EOF），含旧连续原块只做保护/呈现自读、不重旧Methods。无漏读/截断，不用生成时记忆代磁盘selfread。

完成态V3首次真实指出§5缺明确“终态保留项”字面；作者与sole同时核到，未改validator，单改§5首段明29资格/4来源片为终态保留，不支持正面证据/Books/无遗漏，也非Evidence/Coverage通过，具体重开条件不变。修后作者实际回读该影响段、V3和限定diffcheck重跑通过。

报告最终SHA256 `12cf2c02672199d524583129a43511b4dfbfae9fafd3f80fd12a482f54abf6e3`。实际完成SAVE/全稿selfread及修后QA时间 `2026-11-14T20:23:50+08:00`；检查时间字段记录20:22:11，不冒精确论文发布时间。当前90=旧16+新74，新71Only+2具体NC+H1，普通研究/写位0，Books改0；29资格+4源片+中心H明确隔离。13本地refs/11unique无missing、90uniqueURL/90证据head对应、scoped diffcheck/cached空；baseline SHA85ed30...72ae9、旧16行各once、整个旧§4含title23986B/SHA00ff65...3938连续once、旧小时窗完整保留。

作者文件边界仅本日README、此作者材料与baseline档案；REVIEW由同一sole拥有，State/月索引root拥有，Books未改；不stage/commit/push。已请求same sole从磁盘actualFINAL，未由作者自签，也不接其他日。下一动作仅接最终受影响结论/必要局部修正或将真实FINAL的SHA/计数/时间交root。

## B35 本日来源/资格/准入收尾与DAY入口

已完成本窗四主题有界NAV相关标题/题摘分流与全部74确定新增必要/Books处分，未把248crossquery或1076metadata视全AB分母。README当前90=旧16+新74，新处分71Only+2NC+1H，Books改0/窄写位0；各普通研究/来源/Books项可执行层已闭，尚待same sole最后批actual/DAY及作者终存selfread/QA/actualFINAL，不借这条自签。

§1/2/5当前自包含scope/保留清单已SAVE。29资格保留=低Submitted20+跨Jul23/24的20594/20596+具名早正文关系7（19635/19806/20268/20286/19661/19893/19847）。对应原字段、有限恢复与Stop已保存，两方实际核；不评分/不当candidate/不扩未定窗全Methods。来源限制4片为Google独立Pubs、Meta独立Research/Pubs、MiniMax旧AgentTech、Hunyuan既有Stop；已读Blog片不替代。窗外19793Jul14/20062Jul22完整早正文移交root线索，不冒已审DUP，不改他日；SLPOJul21core与Jul23paper新增成本评价分责。

same sole分层抽核22身份=20有效N+20270/19899两错误理由重开P；确切20与未核范围现写§6，不外推全N，也不把22叫全篇。有技术性撤回/纠错/安全反证的排除或隔离项另外已具名处理，不漏19395/19396/19449；不因宽label排全部小模型/理论/多模态。

作者收尾机械核当前90rows，旧16完整行各一次、整个旧§4含标题连续原块23986B各一次/SHA00ff658e9cbef3168867f669d283b933aef96eebf9b042e66782bc06eb423938；V3通过、本地13refs无missing、scoped diffcheck通过、无cached/stage。19771只将row标准→深入使其与已完成Fig9/CUDA局部纠错实核一致，不改分/Only/其余Methods。最终SHA/时间将在真实完成SAVE后另记，现在未宣FINAL。

## B34 最后三项必要/SAVE与普通收尾

新增72JANUS19913、73SelectiveEvidence20090、74PRO-LONG20064标准Only row+§4已SAVE待same sole actual。作者actual19913 Sx2/3/4/7+A1implementation全；20090§3–5全/current仅v1，literal correction出自data/训练construction标签而非另arxiv version；20064§2–3全+A1 scoring/billedcost（首次A1空响应不记成功，另一次正常原站恢复实际完整取到）。三current精确title/Comments另actual无新纠错撤回说明。

JANUS75180模拟/NLI非futuretruth/两call及potentialunsafe不阻，Selective325纠233trustedbundle/pairedHolm/injection14→18/16未改善/3vs4GPU非单因素，PROlog是summary/action/board而非私有思考全归档、RHAE非binarypass及billed/retainedrun，均实际正文保。未运行危险代码、无真实外部有害动作；未复现实验。74新增拟71Only+2具体NC+1中心H，Books改0/实际写位0。其余普通source/准入/日期终态说明、N抽样说明与全日SAVE/SELFREAD/QA/sole DAY仍待整理，不把未整理当external；已完成必要不重Methods。

## B33 新增66–71实际SAVE

作者必要实际ECoM19932§3–5（初setup/main截1793token已S4.1/4.2恢复）、SelfReport20082Sx3/4+Limit/Ethics全、ENTRAP20092§3/4/5/6/7（初4.2/4.4/5缺2935token已单独恢复）完成，66–68标准Only已SAVE row/§4。三current精确原题/Comments无新撤回纠错说明已取。ECoM2.92/21.08pp与文字vs全模态费、SelfReportroute嵌套和绝对fit、ENTRAP1500protocol-only无模型结论，均实际保。

69MGT20129作者§3–8全；70DynamicRubric20083§3–5/Limit完整，不采用AppendixJ无条件保证故不展开该证明；71EvoThink19962§3–5全，均row/§4SAVE标准Only。三current精确title/Comments实际取，MGT无新纠错撤回，Dynamic获批onlineinfo不回填采用，EvoIJCAIaccepted只有限venue cue。MGT240审计不显著/467selection/非eprocess，Dynamic局部massidentity非GRPO收敛/variance要anchor/非全胜，Evo原§4.2混表行与反side均正文局部隔离，不扩大无关附件。新71拟68Only+2NC+H1，Books0，余JANUS/SelectiveEvidence/PRO-LONG标准必要普通继续。

19956same sole问配置锚点已作者回精确§5.5：full141k单seed、多seed成本不可负担，三seed仅20k42/7/13，与§4main三seed说法冲突；正文已明确采具体配置、不宣full多seed稳定。BS-F1未计算格及此冲突触发受影响深入，row已改，不改P5/Only或扩其它附件。

## B32 新增58–65作者实际必要与低组资格

新增58SafeGen/59Trace/60SkyAnchor、61MVBench/62SenWorld、63SentenceSplitter/64ReliabilityKD/65OpenSkillRisk已row/§4SAVE等sole actual。作者必要实际19701§3–4全；19790§3–7全；19857§3–4、§5setup/主表/直接ablation/设备timing（中614token外域表未采用不冒已读）；19910§3、§4–6必要（5.2/5.3中417token图类型小分层未采用）；19949§3–6全；19845§3–4+先前5/6有限贡献域，算法段7token未读不冒实现认证；19956§3–7全；20121§3–4全。八current标题/说明已actual读，19949current只history v2withdrawn、v3/v4正常，保持exactv1，不回填后版；Sen定义/计数具体冲突属受影响深入，row已精确改route非全代码审。

本批反侧均正文实际落：SafeGen ACC方向矛盾/QA非控制；Trace单trainrun与三decode、未mixture归因；Sky semantic append总cap缺/BF16vsFP16；MV103非1048/repair降Int；Sen4036/611与外部LLM不可seed；Splitter任意span与suffixconcat不相容/optionalvalidator未比较；KD未计算BSF1/label由s定义的r非独证/多语不显著；OpenSkillmock/evaluator/explicitwarn+overdef。仅报告是指定材料/协议的局部证据，未复现，不强造Books差额。

19375作者与same sole§4完整有限准入确认：whitebox stepwise时间账/三次median与固定rubric同857职业对比，能改变capability→workflow time-saving判断；只保测量设计/假设反侧潜资格，不把46.6/68.7当真实节时，不为未定窗扩全Methods。低22同sole全AB/current/精确DOI均已actual独核，20潜/两N分类有效。

低venue有限恢复：19363官方ICMLDownloads/June21authorCV仅title/accepted，无早body时钟；19449officialKDD exactPDF assets/papers/66_Guardrails_as_Scapegoats_Au.pdf对应path commit Aug08 16:47:16Z（非窗口证据），cameraJul15不等public-at。19408精确primary https://openreview.net/pdf/c3d40f9b7cd610b50811e2542be42decad5da787.pdf 首次正常web实际redirect /challenge?redirect=/pdf/...要求verification，same sole止该资源/session；作者不重试API/forum/另一PDF通道，不泛称OR全站禁止。三均仍精确资格缺口，不能据accepted/commit/privatecreate自授first或无遗漏。

## B31 实际57与Solar资格闭合

新增55 AdaptiveCapitulation、56 LENS、57 NavVerse标准Only已row/§4实际SAVE待sole actual；作者必要读分别method/metric/mainresults/MRSlimitations、§3–6及4.3/5.1、§3–5。三current官方Comments/撤回纠错literal已actual取，无新声明；h1精确原题已取。三turn一次API/900重复不等900情境，LENS VLM1.76秒排runtime，NavVerse17.33错认outdoor等直接反侧已正文保。前54已soleR42 actual，新57拟54Only+2NC+1H，Books0，普通仍有。

Solar两PDF最后NFKC/去页码/侧栏/断词后的英文/数字word-counter作者actual完成：Added仅1×‘1’，Removed KAIST/Yun/Taewon各1；全94文本span已读以排版噪声为主，未发现机制/实验数字delta。same sole已独取相同两hash并独立复现counter，官方Jul22 blog同日直接fullReport链接与初版core一致，判本窗同Jul22完整早报告再上传/无已确认新技术delta，不评分/不列candidate，不称窗外已审DUP。仅该家族真实Jul22归属cue交root，不跨日修改，不因此读全窗外Methods。

## B30 Solar具名Jul22完整报告资格恢复、MGT早controller增量

Solar20062作者一次精确官方检索actual得[Upstage Jul22 Blog](https://www.upstage.ai/blog/en/solar-open-2)，读完整官方核心，明确同日release/alongside publish TechnicalReport。原页已披1:3hybrid/NoPE、320+1/top8 MoE、SelectiveWeightTransfer proxy和完整report链接，不仅title；当前页无可用精确timezone时钟，不补时刻。report实际指HF Solar-Open2-250B/Solar_Open_2_Tech_Report.pdf，文件history只有初release和一次update；正常native原页与官方API actual初head8d1dda5ad2af58207c65348d825772d2f4d72481，dateJul22 08:17:46Z，后update93247590ba789c00454112b251f314bd5c594c35 Jul24 06:02:09Z。不是单独用repo创建/私commit定公开，而是有正式dated blog直接宣布并链接报告。

作者内存取pinned初PDF9827344B/SHAadb9173134a2564af9c294752ae6eb264ee59be3160a2ed5c0d45852c5329e62、arxiv exactv1 PDF9818954B/SHAd26d6bf6be99fafaec3dcb6b0b6f5a408cbba23ee6e3d404b3cb5f76ad40a150（同HF后update当前file）。bundledpypdf实际抽初34页17445words/后33页17454words；首次215span多hyphen/版式，NFKC/去页码/侧栏/断词后94span，已actual读差异输出：多数为段落/图注换页、空格/连字符和韩国语换行，具名实际变化有Figure??→1、删作者贡献段(KAIST),YunTaewon。尚不凭hash不同认技术新事件；必要规范化剩余差异/词项有限比对继续，不扩整份报告Methods。

20129作者actualv1S1有限早cue：earlier anonymized preprint没有精确publicURL，当前paper自述改变window features/positioncalibration/mixturebetting/rollbackcoupledstate/markerfree decoding，替换pilot为新MATH500 pairedchronologyaudit且不复用早实验。保该具体本窗增量而非全controller首创；不为匿名双盲citation自行猜同家族或无限请求，后续标准必要仍普通待办。19962一次officialIJCAI精确paper634已定位后正式venue，无具名早日body时钟；不按accepted自移日期，不取该后venue技术替v1。

Books比较先重读PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE，ROADMAP owner为WORLDVIEW-REPRESENTATION/Ch5。作者actualCh5 822–880完整邻接、1141–1161handoff/1191–1225收尾及Ch4开篇和593–621优化→表示、Ch6开篇架构接手；Ch5 832/834已写信息存在/独立可读/行为使用三层与privatecode，高reconstruction不保claim grounded，844明确externalgroundtruth decodability/freshprobe/drift/targetomission及intervention另验。拟保命题已实际覆盖，具体NC不用重写书。1495/1516旧samefamilytrace只查身份，不冒Jul23 Report已有效审阅；当前Jul22/23 README精确20351/72/79无candidate命中。只有本日作者提出NC，待本日same sole实核；当前Books0/held写位0，新43=40Only+2NC+1H，H是SOPD中心配方非Books占位。
