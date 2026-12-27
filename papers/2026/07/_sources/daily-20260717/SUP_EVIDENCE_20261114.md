# 2026-07-17补查：必要证据与Books判断

作者`jul17_supp_author_nov14`；独立审阅root。仅Jul16自然日遗漏；不重旧12或同事件DUP18。每项精确版本与读取停止域如下，不把下载当读完。

## 2607.13158v1 — 标准必要已读，具名invariant冲突交独核

原件`SUP_RAW_HTML_13158_20261114.json`，实际读§III-A～D、Alg.1、§IV-A～C/TablesI–II/Fig2及结论相关边界；未读无关refs/不存在的代码。root R1准入P5，评分不因发现冲突改变。日期见SCREEN同DOI组合，非Jul14 submission即公开。

采用的作者事实：CSSEL已由Phi-4-MM改为chunked streaming Conformer encoder（§IV-A1，12blocks/1280dim/20heads，800ms attention chunks、7chunk左context）；“无架构改动”只指在这个已改的CSSEL上再做P2P，不证明任意offline SpeechLLM无需改encoder。每步消费累计音频；已emit prefix作hard decode anchor，最后k tokens隐含buffer待额外speech后重生成。teacher GPT-o3-mini在标注时见全部chunks，仅被prompt要求只按可见prefix决定目标，最大waiting K=3；student只见speechprefix→translationprefix，teacher全局plan不构成已证无future信息泄漏。训练offline 20k+20k+3k小时、P2P每语言pair200h/4s切分。§IV-A2明确只作CSSEL/CSSEL-P2P同family同stream config比较，不拿Phi4/Gemini不同数据训法作因果baseline。

TableI：4s/rewind5下18方向COMETKiwi 68.96→70.50，AL2.19→2.34s；与offline69.85、不同teacher/model不能混合。TableII CoVoST2三方向diagnostic SacreBLEU39.62→41.06（offline42.29），属于小public诊断，不证明全面外推。Fig2 Δ/k各在单方向改变质量/延迟；hardware/精确student参数量/训练update数/production并发、尾延迟、p95、streaming缓存实现均Not Disclosed；文中只说可选复用encoder/KV，不证明已实现跨chunk cache或端到端加速。teacher quality及Δ/k/K校准为作者限制。

具名反侧（作者自推，非论文承认）：§III-A说emit前缀单调不可改；Alg.1 line9/10的decode确以旧emit为prefix，但line12 `rewind(yhat_i,min(k,|yhat_i|))`对总序列截k，并未显式clamp不得越过旧emit边界。若旧emit长4 tokens、k=5、本步只新增1 token，则line12回退成空，违反前缀单调；EOS/等待时无“至少新增k”保证。需作者实现或对rewind定义的明确限定才能把“永久no-revision”当保证。当前只能接受P2P的所测quality/AL趋势及设计意图，不采用该invariant为可靠工程机制。独立复核应只核这一实际疑点，非要求全文/所有版本；原5分保留。

root R3必要通过，永久no-revision保证独立隔离，不证明实际实现回撤，不等可选代码。Books仅报告，经R6消息确认合理：保CSSEL-family的局部quality/AL与监督选择，不将其升级通用新streaming/commit机制，也不泛NC替代中心采用域；Ch23已有训练时序支持/实际prefix分责，Ch24已有生成窗口/外部commit分离，未发现须按这组局部结果改动的旧正文结论。零Books写入。

## 2607.13188v1 — 标准必要已读

原件`SUP_RAW_HTML_13188_20261114.json`；实际读§4.1–4.4/Alg.1、§5.1/5.2、§6.1–6.3/Tables1–3/Fig5–7与§7边界。附录curation prompts未展开，定性附录无需重复。root R1准入P6。

机制收窄：不是在一步内让image精确看到已经重采样text；§4.2明确chain-rule项(II)精确需要第二次forward，实际以同一旧joint state forward产生的text self-confidence经posthoc image→text attention作为surrogate。text score仅self-confidence；image score为modality内percentile-rank self/cross signal经步级mean-entropy scalar λ混合。Death按各modality低score已解mask token remask，Birth按noise schedule和补偿quota揭示高score token；该机制为heuristic confidence coupling+可撤回，而非已证crossmodal consistency guarantee，也不保证生死quota就是语义正确性。

比较：每任务同Lumina-DiMOO初始化与相应corpus finetune、64×H10080GB、batch512、LR2e-5；只swap sampler，MDM无remask/ReMDM有remask但独立/MMaDA interleave独立，cosine schedule共同。编辑语料由ImgEdit724k+OmniEdit368k与Qwen3VL235B scenegraph/thinking自动标注，benchmark理解mAP用Gemini对各model自生成图构pseudo ground truth；编辑质量也Gemini judge，不是人工/确定性真值。Maze/Nonogram各200k、heldout500且grid边界OOD，groundtruth算法生成，但text extractor/image对比仍用Gemini judge；不把“independently verifiable”写成已做deterministic exact evaluation。

支持：Table1 CO2Jump edit1.93/overallmAP.369，对MDM1.78/.354、ReMDM1.73/.353、MMaDA1.44/.335；Table2 totaljoint Maze .432(bestbaseline.424)、Nonogram .168(bestbaseline.138)，绝对正确率仍低，不称开放世界可用。Table3移除rank/gate/self-correction降低指标，分别支持信号尺度/门控/撤回的所测增量；非证明所有modalities/任务。Fig5 NFE8→512所测单调上升不等于质量随任意计算无限增。没有runtime latency、peak memory、concurrency/SLO或显著性区间，单forward之外posthoc attention/rank/sort成本未端到端测；sequence lengths/input/output token数Not Disclosed，precision Not Disclosed，硬件仅报告训练，未推论推理硬件。音频/video/structured outputs是未来工作。

root R3必要通过，Ch24具体双输出confidence-surrogate差额经R4逐字PRE并窄授；作者实际SAVE/selfread后root R6 actualPOST通过，真实整合至`MULTIMODAL-GENERATIVE-PARADIGMS`（VRI末marker后/跨步不稳定性标题前，SF-2026-ARXIV-2607-13188正文+本人note），窄位释放。标准必要及采用域到此已足，不无差别读curation附录/项目源码。

## 2607.13246v1 — 标准必要已读，Only拟议

原件`SUP_RAW_HTML_13246_20261114.json`，实际§2/§3.1–3.2/§4.1–4.3/§5及主Fig1–5文字；未为补整个proof/所有谱trace遍历AppendixA–L。root R2准入P5。主要设置为d100 factorized recovery：symmetric rank15/κ1–625、20% support rank4 completion/search-rank4/5/100、projected NMF10/50/100两谱、TT/noise/overparameterization等固定capacity的局部问题；Fig3七谱另用150×150/r5，不把全部实验概括d100。Muonmomentum.95/Nesterov/5Newton–Schulz对AdamW/GD/SignGD。

§3.2各(problem/condition/optimizer)分别LR搜索25points[1e-4,.5]，NMF20points[1e-4,3.2]；同patience decay至3000iterations/3seeds、NMSE按geomean±logstd。比较是best-LR attainable floor/稳定LRrange，不是等wallclock或完整hyperparameter-optimal保证；momentum、NS-count/coefficient固定标准值，不声称全部Muon配方已穷尽。MainFig1/3低rank/多谱AdamW或GD可更好，Fig2 NMF两谱Muon可唯一fit，Gaussian-kernel r24/三seeds可与AdamW同floor，保有利Muon反侧。相同κ1e4的七谱shape也改变排名，条件数不能代完整eigenvalue density。没有LLM训练、tokenbudget、deepnet多层一般优化/收敛或GPU效率验证；hardware/precision/end-to-endruntime Not Disclosed，本证据不采用性能数字。

可采用结论只限“该控制问题中LR/谱形状/parameterization足以改变默认排名”，既不是Muon普遍失效，也不是MF结果可替LLM测量。Ch28实际owner已有局部谱几何/匹配步长与独立质量回归边界（现§spectral方向相关st(A)/nr(G)与Schatten-p讨论），但本篇的具体MF负结果不直接改变deepLLM选择，仅报告，不泛NC/不为新counterexample强造书稿gap。root R8必要/Only及同DOI日期组合已通过，不重技术层。

## 2607.13154v1 — 标准必要与Only经root R21通过

本日`SUP_RAW_HTML_13154_20261114.json`实际§3.1–3.2、§4.1–4.4主表/图、§5；只对采用的progress定义/训练协议定点读C.1/G，不展开prompts、视频、全任务appendix。exact-v1 ABS与同DOI组合已核Jul16，Jul17 v2不混入。

WANDA不是直接把一demo任意重放：背景分割/inpaint+MAtCha、FK camera-height配尺度，BundleSDF重建/跟踪rigid/articulated对象；Marble单photo生成场景再经VLM实体/尺度推断与SAM3区域引导，把接触EE-object segments移位、IK/RRT-Connect接navigation/approach。CSE在到达base后扰object重新IK/planning，navigation另采cone starts/扰arm后回位，manipulation用cone-cycloid approach；它人为扩覆盖以模拟drift，不是学得的最优恢复分布或物理全可行证明。背景GS/前景Isaac渲染合成与motion重放也不证明接触动力学。

Bigym ACT，1→100合成对40–60真实demo，50rollouts平均75.6 vs78.0；BEHAVIOR pi0.5 fullFT，1→1360合成、30episodes Q16.67，高于20/50demo的3.33/11.11但远低200demo62.22，不能写一demo普遍替50/200。Agibot五任务每项10trials、score为已完成subtask比例，54.8% vs无CSE15.7%，不是54.8%完整任务成功；Utensil无CSE保legacy两subtask人口而正式四subtask，不能把各任务差额当严格相同oracle。novel scenes来自测试场景各一photo生成world、在这些生成world训后于对应真实场景测，支持该visual/geometric gap迁移，不是未见环境零信息；跨本体Linearbot仅DropTrash10次/40%progress，grasp5/10、throw3/5为条件分母。

训练G给pi05_base、3×224RGB+proprio、32horizon，30ksteps/batch256/32H100约12h、bf16compute/fp32weights；所有数据重建、VLM/3D生成、规划筛选、渲染与任务FT均需计费。主表称1data-hour约3GPU-hours，8L40S node .38wallhours vsMoMaGen2.4，属于作者生成阶段所测，不能当整套采集/训练净加速或equal-policy总预算。限制为rigid/articulated，软物/流体仅重放动作；阶段误差可传播，偶需人工纠错，10trials无CI/跨site大样本。

评分2+2+2=6不变。Books拟仅报告：Ch26数据演进已实际读其真实/derived labels、目标本体与闭环分责及生成后验证链；本篇新增是具体data-engine/CSE的局部验证与受限scene迁移，不足单凭这些handcrafted扰动给出应替换现有模型/控制原则的新长期规则。保留该方法家族与subtask/scene条件作为报告证据，零Books写，不泛NC、不为open-world标题造缺口。

## 2607.13162v1 — 标准必要与Only经root R21通过

`SUP_RAW_HTML_13162_20261114.json`实际§4–8；为judge/样本/seed采用域只补A.4，不遍历53traits、全pair表或unsafe输出。exact-v1 ABS与同DOI组合Jul16已核；当前v2/v3不读回填。

沿用正负prompt响应平均residual差方向，每forward注入，6个系数0–2.5/候选层；B≥70/Δ≤10称natural、B<70/Δ≥10称steerable、其他低baseline或无法形成positive split称intractable，仅此协议分类不是潜在trait不存在。53traits只Qwen3-8B/gpt-oss20b，171pairs仅Q8B generic19/固定layer20与max系数。pair64constructive/67dominant/40destructive，40全来自两steerable组是此实验分布的描述，不证明一般组合定律/正交trait空间。阈值baseline±5不变label、gain5–15最多10trait变，排序方向较稳定但分类不是精确全局标签。

G20B局部judge也评自身，独立GPT4.1mini仅3traits在第三模型上sanity趋势相似，不关全域self-judge偏差；临床16/17对单一expert无inter-rater gold。标准base拒positive evil样本，改从amoral-gpt-oss提取向量再注base，peak61.61±44.42，支持替代extraction source可恢复行为影响，不是unique harmful coordinate；‘拒绝源于CoT/非decode filter’仅作者观察归因，无random norm-match/shuffled-label/负系数等specificity controls，不能当机制已定位。

A.4：global seed未统一、trait候选层5或6–7个、partial per-prompt logging仅22traits；每cell197–200samples/within-cell均SD15.11不是独立重复训练，171pair一行不提供重复样本方差。温度单样本0、多样本1/top-p1/maxnew1000/batch20，judge温度0/max8/取首0–100整数。主表H100/H200及output caps不同，13GPUh/trait为该穷举成本；unsteered heuristic筛查92.5%/88.5%仅对full-sweep标签，不能当新trait未知prompt的validated替代或无条件30×端到端加速。

评分2+1+2=5不变。Books拟仅报告：新增是具体audit协议下的局部natural/steerable结构与可提取性反例，不采用trait-unique控制、CoT内部因果机制或通用layer选择；尚不足把这组threshold/judge依赖的taxonomy提升长期控制规则。无确认长期缺口，不为I展开Books/更多实验，零写入。

## 2607.13192v1 — 标准必要与Only经root R24通过

`SUP_RAW_HTML_13192_20261114.json`实际§3/§4.1–4.2，因采用比较合同只定点H/I的架构/epoch/冻结范围/hardware与限制，不审11datasets的所有附表、医疗/Science应用或GradCAM/tSNE。exact-v1/同DOI公告组合Jul16已核，P5仍2+1+2。

JT同encoder联合SSL+supervised等权loss，label10/20/50/100%；PFT先SSL再线性head/回归头或decoder，多个任务明确冻结encoder；JT却继续更新encoder，因此结果不是仅改变阶段先后的matched full-FT反事实，也不是foundation预训路线的胜负。主文概称ResNet18，H明确MAE为ViT-B、不同任务head/optim/LR不同；只同方法各协议局部比较，不混方法排名为训练顺序因果。

一般自然图像CIFAR中Colorization .5090→.9099、MAE .5920→.8341；IQA KADID MoCo反向PFT SROCC .9487 vsJT.8820、DINO .9458 vs.6420，反侧表明没有统一赢家。COCO→VOC同方法mAP@50差多<.005，但SSL pretrain ResNet18与任务YOLOv12s装载、MAE ViT/AdamW等接口不能默认为严格等backbone；不采用检测单因果结论。CIFAR PFT200epSSL+100ep frozen-linear、JT200ep端到端，fixedseed1（非多seedCI）；IQA PFT200+200head、JT200，优化器也非完全相同，省阶段/steps与允许更新范围共同改变，‘最多7×/80%’不能当等训练计算净效率或普遍JT更优。Hardware2×RTXA4000/16GB，精度未披露；不将所得小模型/图像协议外推大VLM、视频或多模态foundation。

Books拟仅报告：真正可采用的是该冻结/更新/预算合同下不同SSL objective与task出现反转，非新joint机制或已证明的统一训练recipe；保完整protocol差异作为报告局部证据，不用这个confounded PFT-vs-JT结果改写现有预训练/适配原则，不为I强加因果补实验。必要支持与关键反侧足，零Books写。

## 2607.13245v1 — 标准必要已读，Books具体差额待独核

`SUP_RAW_HTML_13245_20261114.json`实际§3.1的motivation范围、§4.1–4.6、§5.1–5.2、§6.1–6.2/Table1；未看无关appendix prompts。R20同DOI/exact-v1公告日期已过，P6维持。

JITOMA把全scene存在性/粗几何/crop/CLIP key保存为dormant anchors，task前只做geometry/novel-view保守写入；有query时先intent拆primary/latent，再heatmap topK过滤观察入ephemeral、稳定才升anchor，后用CLIP+累积heatmap检索Top3、DAM caption/LLM rerank每concept只激活1项，生成localized functional part，结束保可复用caption/part而丢临时overlay/mask/候选。不同于先全dense graph再给LLM裁剪；但dormant身份/geometry/crops仍驻留增长，不是常数总memory。正文未给动态移动后caption/part的精确失效/并发冲突协议，不补保证；Top3/intent遗漏可能使后续昂贵理解永远看不到被删证据。

三Clio真实RGBD记录scene、同A6000/感知流/query；Tier2作者按目标first-visible激活、last-visible后10frames评分，依可见区间人工annotation，不代表任意真实任务到达时钟；Tier3 GPT5.4生成候选任务、三PhD筛ambiguity/latent必要性。Table1是objectIoU/mR@K（IoU .1/.2/.3）而非真实robot闭环完成；office Tier3 IoU22.4 vsaugmentedClio21.1、cubicle21.6 vs21.1，部分Tier1/2IoU弱于Clio，保有利baseline反侧。single cubicle18→3object planner案例不足证明普遍‘saturation causesfailure’，不采用该普遍因果。

active peak T1/2≤4、T3≤12，但dormant275–527另存；node数不是GPUbytes/硬上界proof。TPF .56–.63s，慢于ReasoningGraph .13/.14及多数Clio原子查询，Tier2才可接近；9–21×只对caption-heavy ConceptGraphs，不能所有方法净优/real-timeSLO。caption、key/search、intent/rerank、partgrounding、dormant驻留/刷新全计费，主文未披露precision、并发/p95/总memorybytes或动态cache invalidation实测；不为补这些未采用保证扩审代码。

Books有具体可能差额，不先判I：实际Ch26原2603.17351段（当前386起）从已有房间—组—对象图按pose选择远近细节，拥有‘哪层已建信息进入动作条件’；本篇相异在dense semantics何时生产/写入与跨query dormant/active lifecycle，不只是层级上下文。应先请root核必要与该差额是否值得承载，再读邻章交接/提完整draft；当前无Books写位、无PRE，不为I要求全动态系统实测。

## 2607.13285v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13285_20261114.json`实际§3.1–3.3.3/Alg1、§4.1–4.2/Table1及主图文字。P6/date已核，未遍历全部prompt/构造appendix。静态adapter抽functions/boundaries/call graph（未解调用记Unknown），LLM按behavior stages组织L1–L3与跨stage state-register；function/file leaf二模式固定生命周期，BGPD沿behavior/state/calls找候选，再回当前source核locators，不能解析/重验则freeze不作editsite。nonemptydiff按fingerprint/contenthash对units及stage skeleton判局部刷新/重建，action declaration不替实际diff。设计规则是作者公开事实，不声称动态实现已被本评测验证。

评测仅read-only localization+edit plans：Codex/Terminus2各30requests（Q/CF/search-hostile），同DeepSeekV4Pro planner、同repo/tool/decoding，两臂仅handbook访问/导航不同；三模型judge按location .5/scope .25/reason .25、差≥3计胜，Codex38.3% vs28.3%、Terminus45.6 vs26.7%，余项含ties，不是修改成功率。referenceplans来自Opus4.8/GPT5.5，agreement不是人工groundtruth或代码测试oracle；缺失/error输出排除，有限有效分母需保，不把24F1提升当所有请求覆盖。Codex对GPT5.5 reference fileRecall仅+.4、Wrong无降，是反侧。

planner平均token .102M→.089M/.058M→.053M只请求阶段，未计handbook构造/语义审阅/每diff重建与长期staleness成本；模型/HW/precision/端到端latency、actual executor tests、持续edit后的resync可靠性均不是该评测结论。Ch75实际source→heterogeneous derived views/operation-specific validity段已读（当前156–180），拥有source identity/locator/refresh分责；本篇增加具名behavior组织/BGPD的计划层局部验证，未提供须改写长期有效性或执行权边界的新证据。Books拟仅报告这组局部plan结果，不泛NC/不把proposedresync当已验生产机制，零Books写。

## 2607.13298v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13298_20261114.json`实际§3.1–3.6/Alg1、§4.1–4.4主表/消融。其AB与DC exact，R20日期通过，P5。FOLIO按8s observed segments异步写entity/action chains，固定heuristic focus的visibility/reappearance/change/event/前轮interaction正信号与disappearance/static负信号决定下一segment详/略；新entity仍可写入而非hard丢弃。selected边界/中间/最大change keyframes入cache，recent视觉buffer独立保。query只在到达时读已完成memory，未写完用recentbuffer，answer options仅query时参与检索/之后future focus，不能借未来query写历史。

名字/alias/category及简单属性规则merge，既不证明跨遮挡identity唯一，也可能OCR/细节没写下；entity相关性阈值不足才回看已cache且已链接toprecords的少量frame，不是从全部原video自由恢复。semantic query expansion只扩相关名字不创造证据，generic focus不是未知future query的充分统计。OVO两个7B/8B backbone与OASIS、StreamingBench对ThinkWhileWatching，RTXAda6000/48GB、一GPU/model/vLLM24K；main8B Perception/Backward82.0/69.1、多轮74.5，不能全部归focus组件或memory真值，HLD另受answer calibration、FPD反退。200video诊断full71.0，去recent32.4、去focus65.5、去structured68.3、去interaction69.7；长memory并非recent视觉替代。另200Backward同prompt下S54.5、S+O55.5、S+B/S+O+B50.5、FOLIO56.7，保全证据拼接会退的反侧。

500query写成本诊断fixeduniform→focusadaptive input/outputtok减少33.2/31.8%、mergedbank32.4%，只该split/序列化bank，不是GPUbytes、无界stream总memory常数或完整端到端净优。8s writer5.88–7.68s、7.5calls/min，问时1.80–2.15VLM calls、TTFT6.58–7.31s；stream-compliant不是高频realtime deadline，未测并发/p95/总resident，precision未披露。8→32s chunk少写但准确率降，fine-state/OCR未写/已检到不足仍失败。采用具体focus-detail/visual fallback局部比较即可停止，不遍历D–K、所有sample/题库。

Books拟仅报告：保留该时序/identity/证据删失与所测写开销取舍，不将heuristic focus或本地QA增益提升任意query可恢复的长期memory契约；不为I扩所有阈值或额外长stream实验。零Books写。

## 2607.13303v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13303_20261114.json`实际§3/§4、§5/§6/RQ1–6主表；只为采用的oracle/预算定点读AppendixC末Equivalence-Check Harness与D，不全harness代码/prompts。AB与DC exact、R20日期通过，P5。Monty采5候选，先编译/可达程序state的Randoop test-valid，再formal→NL roundtrip/双向clausal coverage以8次LLMjudge均分>.6过滤；分别保最高分valid/invalid候选，不假设NL必描述正确实现。两候选尚歧义时，用可实现的区分输入请teacher确认，实验teacher为groundtruth公式执行。覆盖分、test-valid、用户意图是三份判断，LLM的‘Sound/Complete’用词不等形式证明。

C2S19Java collection-style classes，修订/扩展形式规格后由Sonnet4.6生成416NL；bug-code20、bug-assertion66；manual39由知方案作者写、未见对应公式，非独立自然开发者人口。GPToss120B/QwenCoder32B、temperature.6/5candidate/max65536、2L40S；main416整体89.7/75.7 vsone85.3/75.0，报告precision92.8/91.6是返回子集，conditional recall97.6/93.2只candidate池已有正确者；小模型bugassertion整体7.6低于one16.7，不能说全部数据改善。manual整体84.6/59.0 vs74.4/64.1亦保反侧。

equivalence label用Randoop在两formula同free-variable赋值上找反例（不调target method），test-valid则执行target和pre/poststate；两者均预算内fuzz，而非逻辑全域等价/实现无bug证明。conformance聚合AUC .659、阈值同曲线选，8次judge不消共享bias；activelearning只有eligible1–9项（且必须含equivalent候选），不外推真人负担或所有歧义。本采用域未核完整端到端latency/token/编译fuzz预算或多seedCI，不据此把返回precision提升当免费或大软件保证，也不要求补所有未采用的配方。

Books拟仅报告具名clausal-coverage/testvalid决策矩阵与该JML协议下的选择收益，不以代码跑通代意图认证，也不从有限合成/作者manual样本提出一般形式化正确性规则；不为I追加完整proof/更多harness。必要支持/关键反侧足，零Books写。

## 2607.13305v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13305_20261114.json`实际§3–5采用域、§6限制，特定预算/采样只核S14，不审S1–13全谱/所有cases或源码。AB差异仅URL格式，R20日期通过，P6。对同MCQ/question/options保持一致，blackframe、随机singleframe重复、shuffle原采样frames、original依次比较；VDG=AccOrig−AccBlack，四分类中VDG0既可能两者都对，也可能都错，不等‘语言prior足够’。baseline.25FPS、greedy，20模型/16open含大于26BNF4，因此不从不同generation/大小推纯architecture因果。

VideoMME600 stratified题、MVBench462、EgoSchema500；main三个7/8B fullprecision。高accuracy与black差额可分，scene-transition black86%相对state-change28%是特定语义泄漏反侧，非整个benchmark无视觉；EgoSchemameanVDG.285、LLaVA.308略出预设tier，不能说跨源无条件全分类成功。ladder同frames且shuffle-v-original只在.25FPS测；FPS.5–24在部分模型的单TemporalReasoning子集另测，不能据两域分别无效推出高FPS ladder同样无temporal contribution。besttemporal增益.078及若干正值也不是全体不读时序。

CRF18–38 Qwen全点、其他两main只端点，SSIM/CLIP为外部manipulation proxy；net accuracy小变化仍可correct↔wrong抵消，30/50 action-antonym CRF38 decodefail是pipeline问题，不能当robustness/语义反例。正文§4.2/Table2有直接解释不一致：Qwen–LLaVA pOrig=.0007/pBlack=.76却文字称‘both differ’并标NoDiss；不采用该一行dissociation解释，更不以两个condition的显著/不显著差异当interaction已显著。§6‘70% regardless可答’亦不能由CategoryI31%推出，因为CategoryIV都错32%不是可答。以上只隔离具体推论，不否定配对诊断设计或重审全数据。

只采用matched-prefix/visual perturbation诊断及有限所测blindspot；null在总VDG里判错、pairedMcNemar又排53null，分母不混；pBlack未显著≠等价，局部TOST亦不能推广所有pair。硬件单A10080GB/扩展NF4、APImax16披露，完整端到端runtime/p95/并发未测，不宣benchmarkleaderboard纯能力或普遍压缩净收益。Books拟仅报告这组有限诊断/反侧，不把本篇有瑕疵的统计解释作为长期因果规则；无需为采用可靠部分等待全trace/所有FPS组合。零Books写。

## 2607.13315v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13315_20261114.json`实际§3两算法、§5设置/主结果；理论只§4.1/4.2 assumptions与Theorems4.3/4.6陈述，不读其Proof/C–F；具体stage/预算只A。AB与DC exact/R20日期过，P5。MAML把language当task，inner适配后outer目标训init；RLHF meta对象是reward、DPO是policy，target仍要少量本地preference再适配，不是无target-data文化偏好迁移。

理论仅bounded linear reward/log-linear policy、feature covariance uniformly覆盖νI、task gradient variance有界；DPO另boundedreference logratio与严格α界保证强凸meta域。结论为到meta最优参数距离/指定有限采样，不证明deep Transformer全局收敛或任意语言迁移。无需为这份适用界读全proof。实测BLOOM7.1B/Gemma270M（RLHF用BLOOM1.7B reward）、LoRA、Okapi/Orca翻译式偏好数据；judgeRM在全preference集另训固定、1000testprompts比较against未适配base，不是真人文化一致/开放安全。100targetsamples/三seeds标准误、不同languagefamily的meta/multitask/targetonly与gpt4otranslate-test对照支持局部fewshot趋势，languagegroup差异withinSE不证语言距离永不重要。

A给DPO BLOOM400outer×40accum/每task6samples/两innersteps，Gemma300outer/一inner；A的RLHF还实际做MAML-SFT再MAML-RM→targetRM/GRPO，主文‘SFT标准’概括不能将所有RLHF差额纯归meta-reward。meta-v-multitask使用同多语data但inner计算不同、target训练步数/选择validation/minloss需保；所谓更快adapt不是计入全部meta阶段后的净GPU成本。BLOOM1H200、GemmaQuadroRTX6000，precision未披露，未采用B.3速度数字或泛production效能。Books拟仅报告这组meta对象/数据预算/假设受限迁移结果，不将language-as-task应用或线性强凸界提升任意LLM新对齐原则；零Books写，不强造gap/遍历所有languages/附录。

## 2607.13319v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13319_20261114.json`实际§3–5/§6.1–6.4/Table1、§7限制，不读A–E全架构/DBM/降维图。目标v1完整AB已因版本污染重校；本日v1 §4.1/5 **实际**确认history context/FiLM（不从DC词借来），P5/Jul16日期不变。250steps×.02s proprio state/action history经2layerencoder成64Dcontext，每planning step仅算一次、600MPPI candidates复用，同context条件2block rolloutdecoder预测50steps body-frame poseincrements；未来candidateactions是planner输入不是未来实测，context没在线更新weights，也没有terrain标签真值。

约2M多sim generalist trajectories预训，目标四terrain各5min real约60Kwindows；按每terrain real拟DBM后再生400K targetedsynthetic，DBM不作为部署rollout模型。OptCar FT-R vsFT-RS分synthetic增量，AnyCar FT-R vsOptCar FT-R分historyencoder+FiLM整体增量，不单独隔离FiLM/encoder，fullFT-RS vsAnyCar同时有两变化不能全部归history。target1/5offroad车、LiDAR/IMU+SuperOdometry/PD，三terrainfigure8与无训练cartpayload、2/4/6mps，每设置三次15s；road17mfigure8、其余30m，比较跨terrain时不称相同物理轨迹。

6mps vegetation TTE.776→.348约55%，cart.489→.229；保road specialist .093优于FT-RS.106、road/低速someFT-R及AnyCar更好，VTE也非全面更优。每terrain5min≠总5min，specialist30min仅road；TTE为到轨迹最近点均距，不是无碰撞/完整任务/安全证书。Jetson AGX Orin onboard、模型约300K与N50只是当前rollout预算，未披露完整延迟/频率/p95/精度或全部数据制备+训练walltime，不采用实时deadline/净训练省费。context只读proprio不能在接触前预知新地面；作者明确真新dynamics需另一种onlineadapt，不把cart迁移证明无限本体/terrain。

Books拟仅报告这个模型context复用与targeted data配方的受限闭环证据，不把少量短重复/同car结果升级通用fast-adaptation或物理控制规则；没有须据此添加的长期保证，不为I打开所有附录或造新gap。零Books写。

## 2607.13336v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13336_20261114.json`实际§4.1–4.2、§5.1–5.3/Alg1、§6.1–6.4主对照与消融；仅为whitebox/训练预算/限制核B.3/D，不读其他附录、媒体或所有人脸样本。AB exact、R20日期通过，P6。单frame latent disruption在3D causal VAE的多帧压缩中衰减，fullvideo PGD又依fixedspan/phase；TC-UAP按identity以多trainingclips优化重复multi-frame扰动，window覆盖所测dominant temporal receptive field，兼加temporal-filter surrogate与累计均值+残差的相关parameterization。window surrogate不等fullvideo精确目标/所有VAE receptive-field证明，重复长度不是理论任意长全保护。

每dataset20identities、每identity15train/15testclips（HDTF/CelebVHQ/TalkVid）；whitebox encoder，9frame UAP/作者budgetη=.1，1epoch/λ1；在protected testclips训练LoRA再测生成，reference为其一frame。LTX2.3主比较/另Wan2.2-5B TalkVid，只同identity未见clips，非未见identity或blackbox新encoder迁移。baselines三imageprotection逐frame同η，PGD tuning在原始无filter时更强、reference部分FDFR/LPIPS PhotoGuard更优；不是所有metric全面胜。

PGD原TalkVid tuning ISM1 .001优于TC .160，但三unseen temporalfilters后PGD约.46–.50、TC约.10–.14；移去consistency或surrogateloss可能更强原始保护却弱filter后，是强度/鲁棒取舍而非单调免费。ISM/FDFR是人脸embedding/detector proxy，VAE重构坏或VMAF82–85不证明所有人眼不可见、真实身份不可恢复、法律optout已执行或无可用训练信号。D明确音轨不保护、旧已发布clean资料不逆向保护、未来更强collector可绕过；不采其broaderimpacts的绝对privacy宣传。

4090/24G做UAP，Pro6000/96G做LoRA/generation，LTX1500/Wan2000steps；clip收集/encoder访问、优化、每identity与每VAE配方、全部customization测试及filter回归均计费，精度/总runtime/CI未披露。不从‘unseen’三filter推任意时空transform或持续对抗保证。Books拟仅报告这个3DVAE temporal-compression/phase与局部consistency的具体保护取舍，不把encoder白盒攻击成功升级普遍防护规则；零Books，不扩所有新攻击/全部VAE或源码。

## 2607.13347v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13347_20261114.json`实际§3.1–3.4、§4.1–4.4/Tables1–3、Conclusion/Limitations，不为核每个audit再读A–I或全部run。目标v1题摘经R22补正，P5/date通过。Gemini3.1FlashLite经OpenRouter、temperature0/lowthinking、generate8192/score2048，reference-free judge只见image+上轮HTML，初次+7revision固定8轮，GT/TEDS只事后；JSON schema保证格式不保证评分正确。

FinTabNet476/Omni272在iter0failed后人口，直接compare绝对TEDS跨dataset不合；scoreties、5judge configurations/重复score不稳，主selfjudge earliest-tie在两dataset可胜random，但FinTabNet仍低于iter0且tie-block null无法归因judge；latest/randomtie结论不同。Omni judge恢复约20–28%oracleheadroom非全无效，另一lowbaseline generator100table趋势可正收益，不能泛称所有judge/loop无用。mean−.020/+.002不代表个体safe，双向wins/loss抵消；GT conventions偏好与humanusability不同，无真人评价。TEDS只首table对.71%split-output可低估，已作者报告correct/exclude敏感性，但不将TEDS当人类真值。

gold-freefeedback移除的99pairedtable降幅未变，支持特定feedback内容非唯一净退化来源，不等所有errorlist无用。真正frozeniter0 nofeedback B/C paired476/272：copy-preservation severe-loss17→4(p.0023)/6→2(p.125)，仅FinTabNet显著、Omni方向一致；没有mean改善，2×2反馈交互因condition-asymmetric failures只exploratory，后rerun原绝对均值未复现，不合并为普遍效应。独立candidate control还变temperature；temperature0有3runexactagreement68.6%，backend变化未确认，省不下重复/route日志。

Books拟仅报告该固定generator/metric与候选/tie-rule条件下evaluation-v-optimization差异、target-preservation tail与反侧，不用局部tableloop造普遍judge失败定律或推广有unit-test oracle的代码。全部候选/重评分/解析修复、fallback与独立结构评价需计费，未采用F中价格/速度数字；零Books，不扩全部prompts/verificationpackage。

## 2607.13394v1 — 标准必要已读，Books具体差额待独核

`SUP_RAW_HTML_13394_20261114.json`实际§3.1–3.2/Eqs4–8、§4.1–4.4/Tables1–7、A限制；只为采用的配置/预算核D.2–D.5/D.7及Tables9/10/13，不读B完整proof、F全redteam或全部examples。AB仅URL格式差、P6/date通过。GFlowRL以rollout group的reward＋reference/old logratio均值取代另学prompt logZ，stopgrad baseline进平方residual、length-normalized logratio、asymmetric gapclip/IS。它是groupmean TB-target，不是任意当前policy下的无偏logpartition估计；Eq4未按长度归一而Eq5/6归一，理想固定点命题仅未归一、fullsupport/clipinactive、自洽population条件，不把实际recipe继承同一精确target或训练收敛保证。

同FlowRL配置只随机替learnedZ的7B均分35.63→36.19支持这份短posttrain中learnednormalizer未显作用，不证明所有learnedZ无用；梯度爆炸统计来自具名FlowRL训练日志，改baseline/clip/归一化共同变化不能将所有稳定性因果归Z。7B math GFlow40.92 vsFlow35.63/GRPO32.48，但AIME25 Flow10.83>GFlow9.79；去clip均分37.02/gradient更大支持该recipeclip。3.93 vs1.21为GPT-o4mini的1–5 ordinal diversity proxy、五judge repeats/variance.53，不是3.2×真实mode数/独立trainingrepeat或以variance同分数作显著性证明。

7B/32B math context8k、G16/Ttrain1、框架default与Table9overlong/groupfilter/IS都参与；MoE30/235B context32k，Table10/13的30B batch512/256不同，按实际experiment分开，不补统一精确recipe。235B GFlow仅30steps对GRPO100，不能说同总计算或完整converged优势；64GPU是数量域，采用域没有GPU型号/precision/全tokens/walltime净速验证。Math训练列DAPO17K、六bench作评价，不按主文含糊‘trainon sixbench’写测试集训练。代码test与受限安全classifier评价各有不同oracle，不从ASR/diversity批准部署安全或扩攻击recipe。group小variance/泛Agent与多模态适用仍是A限制。

Books有实际可能差额，尚未I：已读Ch31当前FlowRL段（SF2509.15207）拥有learned promptnormalizer/length与group/IS边界；成对密度分支拥有消掉共同partition。新稿新增的是同短posttraining窗口中放弃auxiliary learned-Z，改sample-group target均值/stopgrad并显式clip的替代路径，不是已有成对比消项。Ch33 PACED-RL把learnedlogZ当难度proxy且保估计bias，角色也不同。该差额是否值得在TRAIN-RLHF承载先交root必要/owner判断，未授PRE/窄位、不写Books，不为I要求额外proof/全部实验。

## 2607.13380v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13380_20261114.json`实际§4.1–4.4/Alg1、§5.1–5.5主设置/比较/消融与§6限制，未扩A–H完整proof/LayerNorm/attention实现；helper的§6片段带入A起始公式，不据其宣全文proof审阅。AB非exact只Greek格式，P6/R20日期过。核心条件是`Act(affine-frozen-Norm(Lx))`，精确Jᵀv=Lᵀ(s⊙Act′⊙v)，仍用同Wᵀ，非消除weight transport。普通输入依赖LayerNorm/GroupNorm不能只冻γ后继承此diagonal导数；main实际noBN Conv+GELU，BN gain另VGG5实验，attention只是future条件，不外推现代Transformer精确BP。

PC error状态以RMSProp/top-to-bottom20轮、toperrorclip、权重AdamW，softspectralclip用20次poweriteration非synapse-local；MaxPool nearest重复亦非精确adjoint，argmax caching可更准。作者理想固定state/收缩Jacobian下的GS陈述不等实际有限RMSProp每步精确梯度，τ3的W谱proxy不保证σmax(J)<1。具名反侧：§4.1 Remark3称residual加identity便σmax(J)≥1一般不成立，plain=-.5I即J=.5I；该句不采用，不为纠此孤立保证读全proof。小energygap亦不单独认证任意网络BP梯度误差。

主CIFAR50epochs/5seeds、VGG5/7/9与ResNet18，WF用Cutout/smoothing/cosine+error/SNC，旧PCX BP来自自己recipe；只另matched-recipe/perarchitecture tunedBP较可比。CIFAR10深网WF约+.8/+1.1/+1.2相对tunedBP，但CIFAR100 VGG7/9在对称LR搜索下BP领先.24/.84，原PCX ResNetBP亦可更强；TinyImageNet只single-seed，不写普遍优BP或深度scaling定律。local-v-autograd VGG5 88.25 vs89.01、BN另87.60 vs89.82、exactunpool89.58 vsnearest88.32，localapprox不是无损；§5与§6对recipe/transport收益归因的不同表述，保为多组件共同变化，不将所有性能差归localJᵀ实现。

单A10020loop VGG5 epoch22s vsBP7s、ResNet57 vs13s，实际约3.1×/4.4×不能统一3×；T40会overshoot，更多innersteps非单调。局部cachedforward/误差信号与poweriterations、所有训练/验证及exactunpool代价均计费，未实测neuromorphic并行或完整驻留峰值，不由O(1)‘每layer’推出全网常数memory/自动GPU加速。Books拟仅报告conditional local-transport方案及卷积控制结果，不用基本链式分解或有误保证造新的通用训练原则；零Books，不默认精确BP替代/生物可行性。

## 2607.13234v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13234_20261114.json`由root使用既有helper capture200，本人实际读§3–4、§5.4/Tables20–21、§6/Tables22–23、§7/复现声明；没有遍历十九数据集全部结果或生产API。P5/Jul16日期已核。SN34的generative miner延后fool-rate奖励、validator C2PA/prompt check、discriminator MCC/Brier几何分与winner-take-all供后续export基础；BMF另fine-tune/加分支，不能把每个当前production组件说成竞争直接自动产生。图像固定四分支1/6,1/6,1/3,1/3，视频两独立checkpoint与cropping合同不同；每modality固定preprocess而非全benchmark统一同一模型，rawsoftmax无后校准，Brier目标不认证校准。

Apr15 dated export、固定.5主协议；published baselines未重跑且face/fullframe/corpus异，CI含baseline或仅两位小数的video边缘差不证decisive win。Nov7→Jan→Apr image.842→.891→.902/video.864→.904→.936是同测试集backtest：后模型已见generator families但非testitems，且架构/data共同变；支持本系统整体刷新后追回旧snapshot缺口，不证明新generator零样本泛化或纯data-freshness因果。新week W26–28的post-export样本支持有限forward recall(.923/.800)，但全是fake、W28只到Jul8，不给同分布FPR/AUC/部署准确率或永久新家族保障。

关键反侧§6：DFE-video TPR@1%FPR仅.236，Sumsub ECE.479、RAID扰动强度升校准/recall降；ensemble在degraded slice输ConvNeXt，23/31 clean domains有单branch胜fusion，非每域总胜。Hourglass/像素域解释只是未经freshness控制的假说，纯最近data消融留future。near-duplicate audit非person identity去重；生产traffic分布不同于face/photo benchmark。权重/per-sample outputs不公开，当前API会随export变化，后来re-score不认证Apr15归档数字。未披露完整硬件/precision/latency/rollout-like训练成本；不采用生产净速/独立复现声明。

Books仅报告：具体贡献为固定snapshot/适配时序评价与内生挑战刷新的一次受限整体验证，不把现成ensemble/开放竞争/持续data写成新通用原则，也不从短backtest建立普遍持续检测保证；没有确认的长期知识差额须写书。零Books。root R36已实际核同必要域，作者现在本人读完、最终判断同Only，不借root读代作者读。

## 2607.13396v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13396_20261114.json`本人实际§2–4与A限制，目标v1/R22已纠偏、P5/日期过；不读B–E全部构造/trace。Hermes+OpenRouter两openweight模型，温度.7/top-p.95/medium、默认其余；redundant groups同schema/backend/name-description有别，binary success/error、side-effects为reversible mocks。session隐式phase切换但interface不变，保存parent session后配对reversal/novel/no-shift分支；prefix16/主90turns，display-order种子固定且跨prefix轮换。它测试该harness条件下信号使用/工具路由，不是实际生产故障恢复或认知缺陷诊断。

Φ是每window target-call share的乘积，独立抽样定义的route概率，不是F任务完成率；混调用只要含reliable+support且无forbidden仍可F成功。某些高F/.99与低Φ/.17并存，不能把低Φ直接译任务失败。更深自然多乘≤1因子，不能将全降幅解释遗忘/更长history损伤；同target异path也有早window乘入效应，保当前share及配对no-shift而不采纯memory因果。Deepseek prefix bimodal、MiMo较mixed是所测模型/窗口，不是普遍Transformer固着机制。

adaptive在Deepseek更高endpoint targetshare，仍重复5–7tool routine；polymath更多unique tools不稳更准，MiMo n3不足推广；prompt组n8与regular n16、Table2 mean±SD不同Table1 bootstrapCI，不能混作精确效应或独立training重复。Framing四cell共32paired中26正，sign test支持方向，单cell p含.086/.055且多比较未修，名字/描述/skill/results组合变化不是抽象framing唯一因果。A明确两模型、mock/有限depth2/90turn、单cell n8不足与其他persona×framing未测。

全部长context/工具calls/压缩/恢复session及独立真实任务回归计费；无统一hardware/precision/end-to-end latency生产净效能。Books仅报告：这份paired binary-feedback/route-v-task指标分离下的有限lock-in与prompt/framing反侧，不用认知类比或乘积下降升级通用记忆规律，零Books。root R36已直接核同域，作者实际读回独立判断后同意标准Only。

## 2607.13410v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13410_20261114.json`本人实际III–IV/Algorithms1–2与VI设置/主结果/消融，不读V全理论或更多rollouts；P6/目标v1/date已核。GRU在state/action causal窗口+名义参数physics features两次共享权重估计ψ/七chassis参数，tire linear+neural correction/bicycle Euler+residual预测，多步aux+真chassis参数监督，stopgrad ψ入AdaLN条件WM prior/posterior，imagined states继续刷新context。训练有真实sim参数，部署滑窗在线识别不重训weights，不是无历史/无本体信息迁移。

具体不采用保证：RoPE angle仅依position，不推出AdaLN条件改变后旧K/V与重算当前ψ等价；本稿实际选择将产生时ψ imprint永久写旧cache，并非cache全体自动转新context。III/Eq2 n为continuation，Alg2line19却alive乘(1−n)，且更新ψ用旧ν；精确termination recipe口径不闭，不声称实现实际错/代码未跑，隔离该保证即可保剩余局部结果，不展开proof或code。

CARLA/CarDreamer 10Hz、semantic BEV+ego状态/路线层非road-camera感知，17训练variant四类、PhysX9参数randomization，两未见bus/micro、两Town各300episodes/3seeds，训练100K/50K交互steps。Town03成功.69/.90/.87优于STORM但bus w/oODE.92反胜；Town04 w/oODE/Mod在zero-shot多格胜full，micro full.82/碰撞.15输w/oMod.95/.05。删ODE也去参数head/physicsfeature，删Mod同时AdaLN→concat与RoPE→absolute，非各单组件纯因果；WM KL/重构好不认证物理sufficientstatistic或安全。17训练类之外两有限chassis不验证任意车型/道路OOD；相对参数误差可大，训练真param/全部simdata与WM/ODE/imagination费用计入，hardware/precision/完整latency未披露，不把10Hzsim当SLO/生产净效能。

Books仅报告：此处是具名ego-history/context注入与imagination同步的一次仿真受限验证，不采用理论充分/缓存兼容/任意车零样本或道路安全保证，没有需据此写入的新通用world-model/控制原理；零Books。root R37已实际读同核心反侧，本人现在独立完成相称标准判断，不借root宣作者已读。

## 2607.13429v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13429_20261114.json`本人实际§3–4/主表1–5/真实限制及B.2–B.5所需预算、schema/控制；不扩D–H所有probe/媒体/rollouts。P6/v1纠偏/date已过。frozen同backbone teacher逐decoder层vision/text MSE+同observation动作chunk平均平移主轴/正负六方向CE（近静态过滤），learnedprojection接frozen LMhead；与continuous7DoF BC联合，不是language自由解释代替动作。两loss消融均单独改善且组合更强，仅支持所测recipe/representation保留，不证明完全防遗忘或语言因果充分。

LIBERO-PRO71.9/Plus90.3、位置swap22.6仍低，CALVIN5chain77.9不是开放长程控制；同frame六方向两head agree78.4不看sharedprediction是否正确，Pearson.51不是groundtruth/action因果。xArm两VLA每条件20rollouts，Adapter mean28.3→54.2、Star36.7→60；pinkmug pick100%但place40%，不能称任务100%。drop失败12→13保留，不由语义错误消失认证安全。B4 jointangle obs/actions与mainCartesian translation label未完全说明转换，不补造schema/坐标系；100Hzcontroller/30Hzpolicy不认证deadline或物理shield，真机选择bestcheckpoint非盲finalcheckpoint。

B5声称固定token置换/无意义word可逐step同loss/gradient不成立于固定LMhead及不等token向量，label换不保持实际logit/几何；保其控制结果接近baseline，但不足唯一归因‘真实语义而非任何regularization’，不为此全proof/复现代码。B2 4GH200/bf16、10Ksteps/batch32/LoRA64，B4真机15K，B3每step1.64s对BC1.28/co-train2.50与+0.7GB只该实现；teacherforward/额外MSE/全部选checkpoint与测试均付费，‘3.4× less overhead’非总训练3.4×加速，参数scale变大overhead必降非实测。Books仅报告：保局部teacher-anchoring+六方向同观测对齐与失败边界，不将成熟distillation组合/有限agree转普遍VLA语义安全原则；零Books。root R37同核心已核，本人实际阅读后最终Only。

## 2607.13395v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13395_20261114.json`本人实际§3/Eqs4–15、§4设置/主对照/最小ablation、§5设置/主结果与sensitivity/ablation、§6.1跨方法对照；6.2/6.3只具名attention/activation解释边界，不扩样例或代码。P5/v1/date通过。LLM对BOS postsoftmax列缩放再归一、head0 output注入其他heads，runtime BOS指标经三阶Chebyshev给headscale；VLM则全部decoder attention/FFN residual统一η。无需gradient/weightupdate不等无数据/选择开销，alpha/β/η及layer/head/任务敏感性实际用带评价反馈的sweeps。

精确公式与文字冲突隔离：Eq7/8是Oh+αO0，恒等须α=0且γ=1，不是文/Table8声称α=1 disabled；该对照不能当按公式已恢复原模型。a_max=a_min的Eq10分母没有处理说明，不补代码行为；β纵向乘却文字称horizontal也不采用。无需为保局部结果审全部implementation。所谓动态recalibration具体是输入attention统计，不是通过新训练自学；神经启发明确无生物basis，更不能从norm下降推出“噪声”或真实机制因果。

三LLM/七label-loglikelihood任务均值局部提升且R1 CB/ARCC/PIQA有baseline或ZT反胜，HeadMix-only均值80.3低于base80.4，BoolQ joint低于HeadMix；3seeds均值未给CI不能采用小差稳定显著。compressed1.5B W4dequant/A4fakequant/C2KV，.396→.441仍低FP16.580，不是真W4A4kernel端到端加速或质量恢复。LLM 100sample/seed11 sensitivity与fulltask结果人口不同。VLM BF16/eager、RTXPRO6000 96G、greedy10/20token而MiMo256/64，300MMBench/1187MME/541MMMU是子集非全套；per-category1292与主300、layerablation baseline81.67与主79.33不合并。Qwen2VL RealworldQA退、nature_relation−11.29；attention-only/FFN-only大退、跨LLM/VLM互换策略反退，限recipe/model-type局部选择，不证普遍二分规律。MCQ extraction/Qwen首letter与MiMo think后末letter亦限所测oracle，不是开放生成质量。

Books拟仅报告：具体价值是无需weightupdate的headmix/BOS与residualdamping分支及跨任务反侧，但精确恒等对照口径未闭、任务选择/生成/成本证据不够承载新普遍self-improvement或activation-noise法则。保局部结果/所有inference/statistics/择参费用；未披露完整LLM硬件/全运行时间或生产kernel兼容，不作零overhead保证，零Books。只隔离具名formula/解释，不降分/不等可选code重读全篇。

## 2607.13437v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13437_20261114.json`实际§3–5/Tables1–4；P5/v1/date过。SAMmask/randomcrop同最大region数/面积范围，固定CLIP ViTB32视觉/类别prompt embedding，伪global或local label做text/margin/entropy打分，top-k softmaxweighted local与global拼接后有监督linear head。label-free只指region scoring不使用真label，不是全分类训练无标签；类别词本身已给，不能称open-vocab任意类别验证。

同五数据集randomcrop通常胜SAM，SAM遮罩缺context/背景只是可能解释，未有独立因果证据；softnegative不是每cell最佳（entropy/local亦可胜）。Table2 CUB SAM softmargin global较truelabel低.2459/local低.2483，不能照录‘pseudo closelymatches true’全域。Table3 CUB的local softmargin与entropy ALL .6214/.6248可胜其top2–7，也有globalentropy ALL胜topk，故非‘allrandom crops全差’；SAM ALL在若干dataset更好但CUB/Pets也可更差。topk tradeoff依scorer/candidate/domain，有限结果不认证选中region真实grounding或普遍语义mask不如noise。

linear head30epoch/batch32/AdamW固定，未披露region预算/面积具体值、重复seed/CI、硬件/precision/完整runtime；SAM超10倍预处理为作者未给运行条件的说法，不采用定量生产加速。全部SAM/crops/CLIPregion/text/排序/缓存与head训练付费，notopk免前面候选编码成本。Books仅报告：这个受控frozen-CLIP的候选/context/伪label与ALL反侧能修正本地选择，不足通用检索/视觉grounding法则，零Books；不因finegrained应用或mapping自造长期差额。root R38已核该域，本人阅读后同意标准Only。

## 2607.13498v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13498_20261114.json`实际§3.1/3.2假设和Th3.1/Props3.2–3.3陈述、§4、A、B.1/B.2/Alg1及仅D.1.2/D.2.2关键对照/反侧，不读C完整proof/所有baselines代码。P6/v1/date过。CP以state/action/nextstate三factor逐坐标相乘替jointstateaction encoder，reward与P共享ψ时Bellmanbackup落ψ span、Q线性；RP-NCE实际学transition-ratio/logratio的noiseconditioned score，不将此直接等同P分解。Th/Props针对有界、compact/Lipschitz、exact或approxCP、L2 centered objective的iid empirical minimizer；sample ratio是两个upper-bound certificates的充分量，不是minimax lowerbound或实际online RP-NCE/非线性RFF-MLP critic的return保证。

单anchor对M梯度rank1/单batchspan不足不证明跨SGD不能积累，也不认证NCE有效必需batch≥d_s*d_a或所有低rankTucker不可能；D.1所测concat/Tucker/22dimension低容量反侧支持有限recipe优劣，不是全rank/core exhaustive结果。更强CP偏置遇coupled contact可underfit；offline两个misfitproxy只是compatibility check、不连续预测gain/真kernel证书，D2 predictor参数还不同，不将其当纯结构因果。

DMControl proprio-only、1Mframes/500Kagentsteps、5seeds/last10eval平均、sameCTRL-SR预算/参数/noise等较可比，SAC/TD7自有normalization/recipe不能同等隔离。Humanoid/Dog强局部收益，dim≤6近parity/Quadwalk949低CTRL955；只按seedstd不作一std即正式显著。actuator gain/permutation固定同body/task，freeze statefactor但**其余全部重置再学**，不能照主文‘只训action’；保留18%参数与局部targetreturn近CTRLscratch，不等无适配/省总计算。无pixels/真机器人或hardware/precision/完整walltime，不采用生产净效能。

Alg1line6 `sg(phi_a(pi_xi(s)))`将整条action经Q的actor梯度切断；冻结encoder weights本可保输入导数，但写出的整输出sg不能。仅隔离精确伪码/recipe保证，不宣代码没跑/实验假、不为此全code/proof。Books仅报告：具体CP表示/容量-偏置与局部actuator迁移证据受假设/代理/实现口径限制，不把成熟tensor分解或受限iid证书升级通用RL效率/模块恢复原则；零Books。root R38已读相称域，本人完成后最终Only。

## 2607.13423v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13423_20261114.json`实际§3–7/定义1/Tables1–3；P5/v1/date过。hard-val NLL最佳T与soft-oracle Brier最佳T不是同一目标，softfit半个softtest、另一半独立评估（oracle不能当实际无额外标注部署法）。15bins ECE对hardargmax，与full-human-distribution Brier分开；hardECE低不证明softtarget吻合。CIFAR10H约51人/ChaosNLI100人、三ResNets/三BERT尺度、三seeds支持这组human disagreement目标/校准损失错位的实例，不认证annotation分布等真值/跨文化一致。

九配置TS与perclass isotonic renormalized皆有正softgap；vision约.002–.003小，SNLI .045/.050/.053差异含uncertainty，MNLI .134/.119/.074反向，不能普遍scale越大gap越大或从有限means/stdratio作正式显著。MNLI accuracy50–53%虽弱但三类chance33%，不照录‘near chance’为充分解释；其异常原因仍未隔离。hardval与softfit population/size、NLL-vBrier共同不同，不能把gap全因单因素‘hard labels’。BERTlargest-only改checkpoint/一epoch10Ksubset与ResNet30epochs也不认证独立控制的跨scale或language-vvision因果，28×只是这套目标/数据均值之比。

Books拟仅报告：有限hard-vsoft校准评价盲区与isotonic反侧，不把既有proper-scoring/annotation-disagreement原则包装新普遍scale定律或LLM/医疗部署保证。重复标注/softoracle拟合、模型/择参全费，硬件/precision/总runtime未披露，不采用资源效率声明；没有确认的新长期机制差额，零Books，不扩临床/所有calibrator/code。

## 2607.13425v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13425_20261114.json`实际§3–6/主表2/Figs2–5与限制，机制可直接由Eq3确认head输出(1+β_h)零初始化乘权、其他weights固定、answer-tokenCE+L2；推理能在普通linear W_O按head合并权，不代表所有quantized/sharded生产实现已兼容。IC-FT十examples串行前缀给所有方法；四GPT2/Llama/Qwen模型、六textclassify、每10sample子集十seeds且各自5foldCV在已有少量data内选LR/step/L2，然后全train+val重训，不拿额外验证数据，但多次搜索/训练计费。少参数≠少forward/backward或峰值memory200×降。

10–30examples平均AHR优，100近equal/多项baseline胜、≥300作者承认其他PEFT更好；AGNews10与Emotion10/100等不全面胜，不能用average主张每task。LoRAr1/α1、AdaLoRA4→2及IA3在同IC-FT/L2较可比，但不代表所有PEFT最佳预算。IC-FT本身约10pp提升，不能全归headscalar；Webcase迁移到另外三分类任务略好不认证总体无遗忘/通用能力。手动两headgain、attention pattern只支持这些输入中的干预/相关，不证明唯一induction/securityhead语义、attention读到Phishing即因果检测或真实持续防御。

Books拟仅报告：受限输出空间的小样本/偏置-容量取舍及headscalar可合并的局部替代，不以参数数字或四分类case泛化新通用adaptation规律/安全guard保证。无需为Only读全部attention可视化/逐项详细结果。硬件/precision/完整端到端成本未披露，代码公告将发布不等已验PEFT实现；零Books/未复现，保常规PEFT在足样本反侧。

## 2607.13454v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13454_20261114.json`实际§3–4/Table1–5及C.1预算；P5/v1/date过。interleaved text与连续hidden回馈projector，position/direction两种局部token分别平均后3Dhead/SmoothL1+cosine，global8tokens经VGGT多尺度softcoverage/usagebalance，warmup→联合→移latentloss relaxation→两pattern GRPO。定位550K由Qwen32B object/bbox+DepthAnythingv3 backprojection，非传感器真3D；reason105K来自SPAR/SpatialLadder与VGGT teacher，不能称无额外几何/标签/训练成本。分类型监督及两pattern是实际机制，不因3D场景指标本身入选。

Qwen3VL2B base到主benchmark改善含全部多阶段/data/teacher，并非单一token拆分纯收益；同token ablation支持局部拆分/组合，position-only在direction36.5低direction-only38.7，full39.4，但direction-only在position62.9亦不全丢，不证完全解耦/可解释真值。S3-v延长S2对照支持本recipe移loss，GRPO无pattern OOD46.2低前46.3、加pattern47.0局部差未给CI；pattern按correct率不按token费奖励，不能由此批准最小必要global或实际净速。SPAR/SPBench同域，ViewSpatial仅所测OOD；attention/tSNE位于teacher/text中间不是真实几何因果使用/faithful reasoning证书，Table5linearinterp汇总avg口径不采用、不重审所有算术。

8A800、S1/2/3各1epoch、RL8rollout/T1/KL.01；所有teacher/latentforward/GRPO与eval费计入，precision/完整walltime/延迟未披露，连续hidden仍逐步autoregressive非免费token。Books拟仅报告这个分类型几何监督/latent协作训练的局部证据，不将pseudo geometry/attention解释升级普遍world-state或可解释推理规律；零Books、不读全多seed/所有visualization/代码。

## 2607.13455v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13455_20261114.json`实际§3–4/Alg1/Table1与A必要设置；P6/v1/date过。假设hard存在easier reverse且反向state片段有意义；action由相邻反向末端pose/gripper重构，不直接倒旧action。固定easy与更新hard交替reset/采集，保全部hard失败训当轮MC critic，successful easy反向经static/low-speed resample再critic advantage veto，原demo/新filtered 1:1。critic只veto不认证进展、慢运动可能是必要contact，逆向轨迹亦不保证所有接触/不可逆操作有效。

四Isaac/两Robosuite/四真机，40/50/20trials给binomial Wilson不是trainingseed重复；A Isaac seed42、四A100/4000policy steps每轮+500critic steps，主simulation6/real4轮。initial→final加采集/多轮训练共同变，filterablation支持本recipe；TR-DRL-DP在同DP框架替model-based reverse pipeline，Robosuite原SAC另域，不混比较。真机平均40→70，easy reset84.4%故约15.6%仍人工；不是一次reset永久自持。每demo主动录制省50–70%并非总工作量同降，最终Auto-E2H比50hard-demo policy还用了多轮online数据/critic/finetune，不能将success差全归反向teleop同总预算。主文raw30Hz-vA20Hz记录口径不闭，只保已给active-time条件，不补统一Hz。

Apolicy观测还含object pose、action8Dgoalpose、10DDIMsteps/16chunk，状态可得域不泛纯视觉真机；训练精度/真实完整延迟未披露，1.5–3h/Isaaciteration不是部署SLO。数据收集/失败reset/复核/kinematic处理/critic/全部policyupdates和真机测试付费。Books拟仅报告这组可逆且难度不对称任务的反向数据过滤/交替reset实证，不把成熟time reversal/critic组合提升普遍self-improvement或无人工保证；零Books，不扩所有frame/视觉filter案例/代码。

## 2607.13460v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13460_20261114.json`实际§2.3–2.5/Eqs3–5/Figs3–6/Table2与§3.1/视频主Table5；image相关表随同段可见但不作本篇采用域/遍历案例。P6/v1/date过。framewise2DVAE/空间DiT保留，逐空间位置temporalattention且NoPE，mask区分HQreference/LQ；后阶段50%用真HQ替reference模拟恢复帧，但不等实际restored误差分布全匹配。pyramid先joint restore各shot首frame形成storyboard，shot内每window读固定anchor+邻overlap，长shot再递归中间anchors；缩短顺链依赖，非证明误差不传播/因果streaming或NoPE提供顺序信息。

四publicvideo+自建192clips，主Table5质量分数支持整套model，未有同checkpoint pyramid-v滑窗的量化长程drift/开销对照；NoPE无fixedindex上限不等memory无限，递归anchor也需费用/边界与scene-cut正确，跨shot联合不可宣严格在线。25step→one student的CM/三stage与FP8DiT/INT8VAE/Sage/TRT-LLM组合12.4→39.5×为累计作者声明，缺同workload GPU/modelsize/长度/分辨率/batch/并发/时间分母；不采用可移植39.5×。PSNR>43/SSIM>.99是相对unaccelerated输出，不是对HQ真值无失真；主PSNR/MUSIQ等也不认证原视频未存在细节的真实性/文字身份保真。imageSeeSR较高PSNR/其他CLIPIQA反侧不抹掉，视频均值优非allclip保证。

Books拟仅报告：清楚的shotanchor+localreference递归机制和受限恢复质量/成本边界，但目前组合评价未隔离pyramid长期稳定性，不能据工业规模或NoPE/‘任意长度’写普遍video因果/保真/生产保证。全部data/teacher/student/quantize/anchor与逐frame扩展和VAE费计入，零Books，不审全数据构造/工业demo/模型下载；无运行复现。

## 2607.13461v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13461_20261114.json`实际III–V/主TablesI–II；P5/v1/date过。多任务IL+trajectory summary→DAgger visitedstates全部重取oracle标签→第三stage用已采context当前policy生成八actionchunk response做GRPO、另同stage IL。具体增量是CHORD既有jointloss μ.5→.05cosine200steps、33.3K top20%entropy样本用于RL与30K按oracle纠错token比例排序的IL；不是把IL→RL先后训练改称joint。topentropy selection不保证rewardvariance/zero-gradient永不出现，排序不直接等更多抽样次数；pose cosine/normalizeddistance奖励符号/总组合未完整给出，不补精确recipe。

R2R Val-Unseen stage2 SR64.4；第三IL68.1、GRPO67.5、CHORD68.7、CHORD-ec69.9，支持这套joint/纠错顺序的有限增量。CHORD的OS75低纯IL76.8，不是每metric总胜；R2R SPL64.9低OmniNav66.1、RxR68/59.3低CorrectNav69.3/63.3，外baseline不同观测/data不可当纯联合算法因果。未给trainingseed/CI，top20%没有随机等量subset控制，不证明entropy唯一最优。部署Go2+D435i/remote L40S，平均model.3s+WiFi1.2s、至多4actions/1.5s≈2.67Hz不是per-action独立deadline；每环境10trajectory再fine-tune后仅定性real展示，非zero-shot道路/完整成功率，长指令referent错保留。

Books拟仅报告：jointstage实际机制存在但属该VLN的CHORD/entropy/纠错配方与局部ablation，不从组合收益升级普遍training rule/物理恢复保证。全部793K/30K阶段数据、453K重取oracle、DAgger/八rollout/IL/RL/remote通信费计入；硬件训练精度/全walltime与liveKV刷新成本未披露，零Books，不扩全部轨迹/实现。

## 2607.13465v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13465_20261114.json`实际§2–3/4.1–4.2及4.3中D1–D5与local-vendtoend、§5；只取关键failure而非全部B分类/所有case。P6/v1/date过。6140task suite统一AndroidWorld/OSWorld/SmartHome simulation控制器，显式device-ID/actiondispatch/initialization/资源与rule/state/file verifier/cleanup，任务只全postconditions同成立才strictsuccess，partialscore另均分启用项。这些是evaluation contract非新通用POMDP机制；新证据是source/target设备绑定、局部FINISH与多端实际持久结果可分离的具体执行失效域。

固定coverage-stratified eval子集不是6140全跑，所读方法未给该subset明确n/seed/CI，不反推n；五baselines同runtime/50steps/T0但direct只last10text history+currentobservations，UFO3还有planner/deviceagentround，不由token/step差作纯architecture优劣。success9.5–12.5%小差不正式排序；triple-type全失败含单deviceGUI/输出问题，不都归coordination。partialprogress28.7%是failedruns中满足≥1scoredcondition，不是28.7%任务接近完成/所有required分母。D4动作发出/界面看似成功不认证文件/message/browser实际persist，D2同类device错绑与D5多端conditions未共同成立支持细分；无去除某组件干预，分类为trace人工归因不认证内部心理原因。

任务LLM设计+deterministic生成/正负verifier/runtime检查是作者流程披露，未给每题公开测试轨迹/coverage比例及分类一致性；ruleverifier也可能漏合法alternative，不能称验证器完备或全globalstate真值。当前模型版本服务/单轮配置与duration服务/设备延迟绑定，硬件/precision/timeout细节未足，均非生产SLO。Books拟仅报告：这个跨设备受控harness中具体source/output/FINISH/persist盲区与联合验收证据，不借跨场景成熟state/commit原则强造Books新差额，零Books；setup/cleanup/全部model与设备反馈/复核费计入，不审所有6140任务或所有失败trace。

## 2607.13477v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13477_20261114.json`实际III–V/Eqs1–4/TablesI–V；P6/v1/date过。blueprint true/wrong/noauthority/wrong+audio、reference四placement与AB/BA concat-vnative等把judge当model×protocol：emotion240balanced/语言四种最多60/clean40pair/emotion30pair/BVCC60pair MOSgap≥1/speaker100triplet，unparseable按miss而非wronglabel。wrong+audio在emotion多judge仍失败、language有四judge近满抵抗，说明不能跨attribute声称固定blindcopy。GPT-Audio textonly部分改用gpt4o20241120，非同judge消音纯干预；language skeleton有transcript线索/近1，不照文字称所有nosignal都chance。

placement raw RF有具体信息，但Eq2 chance设1/(K−1)不由Eq1定义推出：只条件reference错、没条件judge输出亦错，均匀K类judge raw应1/K；因此不采用其chance-normalized数与‘所有其它judge都chance’推论。AB/BA同slot lock与goldaligned一起看；native降lock不保证g提高，Gemini speakernative可完全lock、AudioFlamingo emotion却高g，不能照某些总结说所有task恒定lock。TableV none列被称wrongcuefollow却AudioFlamingo.70与audioaccuracy.68无法同人口同时成立，且有cue反而降低该列，不采用none差额/普遍最强cue因果；匹配wrong+audio/placement原表仍支持局部shortcut，不需要为隔离汇总全code/重跑。

T.7seed sweep/5runmajority只作者稳定范围，不独立训练重复；小acted/四语言和MOS/same-speaker oracle不代开放speechquality/生产judging真值。硬件/precision/完整token/音频preprocess/重试与版本freeze不足，不采用净速度或普遍可部署保证。Books拟仅报告这个能力×placement×inputformat的具名诊断与反侧，不把有口径瑕疵的chance/cue格提升新普遍audiojudge校准规则；零Books，未复现、不审全prompt/样本。

## 2607.13491v1 — 标准必要已读，Books拟Only待独核

`SUP_RAW_HTML_13491_20261114.json`实际§3/4条件与命题陈述、§5主比较，仅C固定R3 sweep与D成本；不读A全proof/B全下游。P6/v1/date过。post-RMSNorm loop把β作为DeepNorm指定矩阵的initial gain、α作残差scale，非每visit再乘β；局部sensitivity/update均O(β/α)前提下，tiedphysical parameters被各visit读/写的双和给Mκ_R(β/α)^2，0≤κ≤R。固定K、κ~R^γ时p≥(1+γ)/4仅为该一阶证书有界门槛，不是actualtraining稳定必要充分条件；κ O1仍p1/4，aligned才p1/2，参数共享本身不自动强制alignment，也不证明optimizer常数对R统一。truncated HRM只lastcycle gradientvisible图，不能代更新后fullforward敏感度界，更不批准全训练收敛/可任意加loop。

小/中GPT2 FineWebEdu50B/context1024/100Ksteps、4/8H200，sameR baseline同data/seed/structure但α=β=1（不是主表直比DeepNormp1/4）。R≥3 validation改善，单seed无variance；下游mediumR5 one-shot Avg54.19低base54.42、PIQA反胜保，跨R计算不同不宣免费depth。R3 p sweep早2000step/90min/最多五seed、部分用trainloss surrogate，p.45混合、≥.5稳定只支持本小尺度窗口，不证渐近阈值/全配置最优。HRM400puzzles/固定augbuild/100Kepochs与votebudget2提升3.25pp是作者有限条件；四seedcontrol std.5不直接当严谨独立效应6σ。D主矩阵3700H200h/探索约7000，所有loop/activation/搜索/voting计费，bf16下游不补全训练precision/服务SLO。

实际owner窄查：MODEL-TRANSFORMER-LAYER/Ch17 L391–404已有DeepNorm初始化+residual联合分责；L747–749已完整承载SF2606.18524的‘同权反复同向/方差二次→1/N而非机械1/√N’及ReLU条件/不同层与loop预算分账。新材料提供postnorm局部κ_R插值证书与有限p-sweep，不是发现共享alignment原则。Books拟仅报告这些受限具体参数化/验证，未确认需新增长期owner命题；不假称旧ReLU证明可覆盖本postnorm，也不因为现有覆盖主题省标准必要。若root认为κ插值/gradientvisible模块有真实新差额，则只核该采用域，不先I/不全proof；当前零Books/无写位。

## 2607.13500v1 — 本人标准必要已读，Only

`SUP_RAW_HTML_13500_20261114.json`本人实际IV/Alg1与V主协议/质量/效率/FA2/Orin/最小ablation；P5/v1/date过。ALTR beforeLM一遍按channel绝对值分布Rényi2 entropy选importance，再取剩余token在visionencoder末MLP前后cosine的标量排序/stride选diversity，不取attention或pairwise距离。entropy/MLP相似是coordinate-dependent proxy，不认证信息真值/语义距离，scalar一样可有不同内容；提取/驻留、score/sort/gather仍成本，不将standardforward已有feature改说全部零overhead。

LLaVA1.5四任务192/128/64下98.86/97.95/94.52是相对vanilla的平均retention，非94–99%绝对accuracy；TextVQA/ScienceQA个别baselines反胜保，GQA预算192等base也不代表无损所有task。Next/GQA与QwenTextVQA各局部扩测，λ最优依budget；noDiv可有个别收益，不认证proxy唯一最佳或跨encoder自动。RTX5880/192tokens reductionCUDA .579ms vs.884/7.151只GPU模块时间且FLOPs排sort/index，非端到端生成。FA2表对Qwen固定token预算/eager-vFA2，179.6→35.6vision/214.2→71.5prefill同时换kernel，不全归ALTR净收益或完整SLO。

Orin16GB限额/batch1/eager、sameinput按maxnewtokens+256测试，full768/first1024fail，128/64压缩1536/1792，VisionZip/VisPruner同bound不是ALTR独有；maxnewtokens与prefillstage失败依实际分配策略，不推普遍context上限。Orin69.9ms是128token模块非5880.579ms同配置；精度/功耗/长度人口/总latency与CI未披，不合并speedup。Books仅报告受控attention-free选择兼容与质量成本取舍，不把channelproxy/小模块时长升级通用语义覆盖或生产最优，零Books。root R45已核必要，本人实际阅读后最终Only，不扩全视觉样例/代码。

## 2607.13501v1 — 实际Ch33差额已深入采用，root R55 actualPOST

`SUP_RAW_HTML_13501_20261114.json`实际§3/Eqs3–16、§4/Tables1–2、A.1–A.4与C.1所需split口径，不读D全部案例或code；P6/目标v1/date过。每个完整轨迹排除finalanswerturn，对每个search的policythink/query及对应retrieval observation整体替固定[DELETE]，保其他上/下游原样，以currentpolicy teacher-force固定goldanswer模板/只goldtokens平均logprob差作Δ。它保后续已实现context但不重新执行下游，不是删除这次tool后真实环境反事实因果；DELETE格式与中间query依赖也可能影响score，A3未隔离placeholder效应。

samequestion全部trajectoryturn median nonzero |Δ|尺度→tanh→组zscore；只有Δ乘normalizedadv>0时保aux，mask只search policytokens、retrievalenvironmenttokens不优化，outcomeF1组adv仍给所有policytokens/finalturn。此gate只防原/相对proxy符号冲突，不认证rawΔ正确或最终totaladv/共享参数gradient同号，不证明unbiased/policyinvariance/过程faithful；currentpolicy自评分与长度/参考模板/多答案取max须版本绑定。局部2×2 forward/backward×gate支持recipe合用，nogate Hotpot.342反胜full.338、forwardgate亦提升且部分dataset降，不能全因backward唯一。8A100/Qwen2.5-3B/200steps/G5/3search/2018WikiE5top3、context4096与500generation/obs，精度/seedCI未披；A4 191/196/198s/step只是同配置作者walltime，batch full+countercontexts仍有额外前向与memory、非调用数一就免费。

**具名实际评价矛盾有限核完成**：C1/Table5与§4.1声称Bamboogle500val+500test/disjoint。原作者repo目录`SUP_RAW_EARLY_13501_BAMBOOGLE_CONTENTS_20261114.json`→`...BAMBOOGLE_MD...`200，指向原作者GoogleSheet；`...BAMBOOGLE_CSV...`200实际CSV126行含header/125非空Question。原作者[论文](https://ofir.io/self-ask.pdf)§3.2也明确125题；先猜csv路径404保`...BAMBOOGLE...`，不冒充材料无。故本篇未给可支持该1000互斥题的扩展来源，Bamboogle样本量/无泄漏和全七宏均值的精确推广不采用；不推实验造假或自动否定其他局部构造，不扩全数据/code。实际待提供本篇确用split/独立扩展来源才可重开此数值资格，当前不让它认证普遍OOD。

实际owner已窄读TRAIN-GRPO/Ch33开篇、L100–118完整sequence-gold/DRER/PACR+ChainFaith及下接SPARK，Ch32/33/34完整相关开篇/收尾交接。PACR是prefix加step前后似然增量，ChainFaith管自评分的过程真值反侧；尚无本次‘整轮连retrieval删除、保已实现下游、raw与groupnormalized同号门只控制aux消费者’具体构造。拟采用只这一替代接口/门边界，不采用未闭Bamboogle/宏均值、普遍faithfulness或低成本宣传；是否构成真实长期差额交root必要+owner独核，未PRE/无写位/未I。不为此读全D或恢复假想实现。

## 2607.13511v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13511_20261114.json`实际§2–5/主Tables1–5/A两命题陈述与短构造；P6/v1/date过。Bdiag(D)C三值两factor允许inner k>min(m,n)，顺序残差deflation/optimalreal scale，block256受shape约束的decorrelated LS与weighted imatrix目标；μ与τ分别增分量/稀疏，不是固定1.58bpw。固定(u,v)最佳scale确保证Frobenius不增；任意精度界另需每step比较largest-entry fallback（basis pair总能消一entry）而非未经条件的ALS自然收敛。matrix误差单调不推出whole-LLM PPL/任务单调，fullrank实数SVD也不等受限ternary最省表示；batched Gram exactsolve需要可解/数值条件，不能把regularized/thresholdstep称每子step严格ALS全局最优。

MI50 32G/ROCm小matrixsuite 16×是decomposition vector-vbatch时间，不是LLM inference。Q4K同weightenergy下effective5.2–5.5bpw仍高4.5，weighted/τ/search部分改善未统一合用；isoBPW6.68是entropy packing估算不是当前文件/内存实测，D scale存储/实际TQ2_0 2.06与mask entropy口径分开，低bpw stackedplanes胜、高容量parity不是固定plane普遍数学上限。全Qwen3.5-4B 200linears/no sweeps μ3 τ1，580chunkWikiPPL10.099高于BF16/Q4/Q5，不能称精度近任意level已实用实现或真实PPL match；未downstream/KL/longcontext/30B+。

两个ternarymatvec+实数scale/更大k、全部imatrix/ALS/择参/转换与独立PPL计费，op-count增长3.4–6×可能慢，fusedkernel尚无，QAT/STE只是future。Books拟仅报告这组容量-存储-误差受限替代与明确fullmodel反侧，不由matrix逼近构造改写部署量化精度/净速判断，不采用‘hardwarefriendly’即实测加速；零Books、不扩kernel/全部理论或QAT。

## 2607.13522v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13522_20261114.json`实际§3–4/5.1训练与对照/5.1.4主表和storage读出、5.2/5.3/6；不读A–F所有baseline/计划extension或图像媒体。P6/v1/date过。冻结LeJEPA ViTB16+约2M head，modal/position/validity tokens入2block/8learnedquery crossattn meanpool256；轮换mask一modality预测EMA该modalitylatent，permodal/jointSIGReg抗塌缩。训练state作为特权监督，eval visiononly z_v；mask位置/latentshape一样不保证不同sensor条件同坐标。native ee取tick到nexttick的13sample块不是严格只当前instantaneousforce；目前单tick窗口/无actionconditioned dynamics，不把计划continuous-time扩展当已验。

group-heldout按config/task/user避免近copy、四robot七config，40epochs/batch256/5seed+同architecture/data/compute vision-onlycontrol，以及PCA256/raw768比较支持有限state引导视觉可读出。ee总体.282含pose主导，force-only .049/−.001/.187、partialpose后.008/−.025/.007，不证明重建了像素外独立force信息或新因果状态；trainstate改变可读几何但data-processing仍限像素已有统计。motor与PCA总体tie、Kuka差，Franka全负且单独不纳三robotmean；LORO未见robot motor全落后PT，不能称任意embodiment迁移。matcheddata共享稍输specialist本域，原on-diagonalparity部分data量。seed3loss spike/RankMe降而probe近稳，rank/attention/PCA不是worldstate充分或faithful证书。

fullmodal z ridge能recover更多是state已输入，不是visiononly同结果；fullmodalfit的readout转z_v变负，必须按实际sensorconfiguration另fit，非无缝dropout。MLP更多motor可读但raw768更强，decoder训练容量/预算不省；syntheticcorruptionAUROC.90/.69非物理safety认证，reconstructionimage只说明可解码结构非环境真值/动态控制。全部cachedvision/训练、teacher/EMA、多maskforward、probe/decoder与真机回归费计入，hardware/precision/总latency未披，不给生产SLO。Books拟仅报告这个probe-centric crossmodal训练/条件读出证据与反侧，不把成熟JEPA/latent-query组合或state可读性升级普遍robotworldstate机制/控制安全；零Books，不审全部计划扩展/下游控制。

## 2607.13527v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13527_20261114.json`实际§3–5/定义与主Tables2/4、依赖/位置分析；P6/v1/date过。GPT5.2生成/人工核223prompts的ST-DAG及QA/AutoRubric，Gemini3.1Pro各QA独立答后用AND/OR依赖递归门控，再平均；四subjective1–5归一均值与objective半半。实际新增是dependency计分与主观分离而非给VGM新增物理知识；AND失败可传播，OR仍可由另一父满足，不能照文字把任何失败等同所有下游零。called objective仍依生成图/问法/同一VLM答案，不是形式或物理真值。

depth越深必过更多gate，低深层causal分混合先决错误/累积门，不单独证VGM内部因果推理缺陷；prompt后段更差更像本例primacy，不能由其‘recency’标签推出时间attention衰减唯一因果。类型/位置/深度相关，未重排/依赖去门配对控制，不采‘两因素正交、乘法解释dominant gap’。同样Table2列Obj/Sub按Eq5半半与所列final并不一致（Kling42.18/52.89应47.535而表46.30），不采用精确总分排名/商业开源总差；保分支定义及本地diagnostic，不因汇总矛盾全重审14生成器。

human200video×3人同QA/rubric下κ.92/overallρ.89为局部同协议一致，不独立证明DAG完备/真实用户满意/因果，未给全部标注聚合/置信区间/跨judge稳定；halfhalf与四项equalweight是设计选择未做权重敏感性。生成模型length/分辨率/采样/retry/hardware/precision细项未完整披，不作faircompute效率结论。Books拟仅报告依赖完成与主观质量分离的具体受限诊断，不据短路机械下降/有矛盾总分写普遍worldmodel因果能力定律；零Books，不扩全部video/提示案例/重评分。

## 2607.13539v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13539_20261114.json`实际III-A/B、IV数据、V-A/B1/B3/D/E必要对照与人评，不读所有editing/应用媒体。P5/v1/date过。已知目标object JSON/partialscene/render逐物体reason→parseplacement，GPT4o groundtruthlayout反推CoT SFT后GDPO；hard(format/collision/boundary)、soft(alignment/Yes概率)、cons(parseplan-vactiondistance)各tier先相加/组内归一再权和/batchnorm。具体贡献是correlatedreward按tier归一与逐步状态的数据/训练配方，不是新的硬约束solver；hard仍可被soft加权抵消，几何惩罚/格式不保证真实支撑/无碰撞。Eq1 tier零std没guard而Eq3batch有ε，未补完整执行式；Yes概率非校准语义真值，parse一致不证明reasoning真实因果或动作正确。

224757pairs由IL3D复杂scene/size排序/GPT4o含GT布局生成，tag/长度/Levenshtein>.8筛不认证推理有效；训练有此额外teacher，生成时plan排序与SFTsize排序亦有差。8RTXPRO6000 96G、LoRA16/10KSFT+2KRL/G8，precision/全token/GPUhours未披，逐物render/LLM/judge与数据训练均计费。TableIII GDPO47.3→tier54.6支持局部grouping，GRPO8.65反而低SFT21.9，不推GDPO/GRPO普遍优劣；放弃reasoning同时改one-shot/其他recipe不能把所有差全归CoT。主表CF79.8低LayoutGPT83.8/语义PosRot亦可更低、livingCF22.2不是总物理可靠，TableI与III full54.6/51.8人口不混；tier名称不认证长期动作safety。

两独立judge保平均趋势但依然生成式评价，人评33responses/12scenes×5view只本地偏好，不证跨场景泛化或全部用户一致；std未说明seed/scene样本不擅作trainingrepeat。Books拟仅报告这个multi-solution layout的分层目标/逐步场景联合实证，不把既有GDPO/grouping与局部pipeline提升新普遍奖励/推理原则；零Books，不扫全visualization/代码或拟合安全保证。

## 2607.13541v1 — 标准必要与受限经验Only经root R56通过

`SUP_RAW_HTML_13541_20261114.json`实际III/IV（含TableIII/IV及自然gap反胜）、V-A/B威胁/高层流程与V-D/E目标/主表、VI代理边界；只对具名Theorem2实际-D完整12129chars作最小恢复，不读全部附录/攻击代码/全部图片。P6/v1/date过。受限贡献是同真实训练样本加T2I synthetic时，黑盒posterior/shadow MIA隐私可能增而分类utility亦增的实证，及恶意上游provider进一步改变synthetic分布的威胁；不是所有混合训练必泄漏。非对抗需同分布独立shadow/同generator，恶意需上游白盒backbone/seed适配与目标类real参考，不能混成无需权限的任意云攻击。

理论仅固定feature混合均值的均方距平移可成立，Th1以δ下界应≥非严格>，也不直接推出tail/memorization。Th2正文C1centroid gap/C2 nearperfect trainfit不足推出普遍LOO差额（可有独立完美label特征且移除单样本预测不变）；-D新增Eq13 prototype classifier/固定feature温度/经验centroid+class-independent Z、bounded-feature/大Nc近似。Step1两个≥下界相减得Eq14不成立；原trainfit亦不推出LOO exponent小或Z=Oε/可丢，class-independent不等跨数据集normalizer相同。因此隔离该普遍theorem/严格界，不以它证明经验唯一因果，不扩其他proof。V-D Eq5 a_i*m_i双负亦正，原称仅双正才正不成立，不采用方向/learnability双保证。

ResNet18/每类100real+400syn，SD1.5/Flux/两API与所测有限分类人口，混合与same-N B1/accuracy-matched需额外real的B2并列；B2匹配accuracy不隔离样本数/密度/全部训练因素。IV Flux ImageNet10-B ΔAUC−2%/多低FPR格0等反侧，增δ亦不单调增MIA，membershipAcc/AUC不是实际base-rate隐私/production成功率。V主表的局部增强保协议，未用视觉自然等同不可检测。VI CLIP real-only I=dispersion/density与SD1.5本样本相关，约.15不是privacy安全阈值/DP证明；无需为不采用DP普遍保证遍历-F。hardware/precision/独立训练seed不完整披，全部生成/适配、shadow/victim训练、query/特征代理与独立隐私质量验证均计费。Books拟仅报告这组混合数据utility—membership的具体局部反例；不由未成立普遍理论或单代理阈值改写长期privacy保证，零写，不审全攻击/所有tail/proof。

## 2607.13548v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13548_20261114.json`实际III完整15080chars、IV5060chars、V8226chars及VI/Limitations1987chars，得到target-v1 label-conditioned reverse audit与主对照即可止，不读全部RCA应用/Appendix案例或后版。P5/v1/date过。贡献是把失败按已见数据A、raw anomaly中未retrieved的A*与全部可访问源均无信号的Type2分开，再把goldconditioned诊断挖成规则在CB1→CB2测试；可重新考虑‘仅换reasoning model’与证据暴露/领域规则修补的取舍。DK OFF仍给topology、routing/tool gating/标签词表，非knowledge-free；Structured相对plain同时改变metadata/tool/提示，不能纯归因reasoning。DK ON相对OFF新增taxonomy/rules可给本pipeline条件增量，但曲线不认知能力上界。

gold知晓后的reverse agent同时得correctcomponent inlineCSV+Stage1trace/按需工具，既能发现检索遗漏，也有hindsight rationalization、与Stage1不同证据曝光和同模型judge的混杂；某信号可引用不证充分判别/实际因果，遍历既定源没找到不证明所有telemetry不可识别，更不认证模型无关irreducible floor。V TableVII n70/reasonType1 46/Type2 8仅这套诊断标签，overall还27Mixed，不能把1.4%或11.4%当理论最优错误率。VI自己承认mined rules只grounded未验证区分相邻fault，可共享signature；无独立人工标注/判别验证，不让reverse标签自己证reasoning瓶颈。

所有方法已知正确30min窗/1或2root数量；offline每天threshold读取当日分布与failurepatterns，非online提前可用检测。nonLLM只30obs/640features与按goldgranularity选metric源，componentTopk与LLM fulltriple不同度量；zero只本短窗处理不证所有causal discovery无用。人工DK明确developed-on-test，heldout移除构造窗后人口亦变，没有对应同heldout OFF新表，不用full/heldout差严格估净泄漏；CB1 mined→同topology/vocab CB2提供本地transfer证据不证普遍无污染。TableV Gemma全0却caption称同ordering，不能采用跨modelordering/增强reasoning并未改善的定量主张。GPT5.2 API版本/hardware/precision/seedCI不完整，全部预计算、调规则/检索、sequential Stage1+config及离线reverse/mining成本应分账，后两不在部署路径不等研究成本0。Books拟仅报告这项可证伪诊断接口及本地rule迁移，证据未能把流程/曝光/label解释变成普遍数据vs推理瓶颈定律，零写，不追加全RCA/全部trace/后版本公平对照。

13541后续只在有成立的LOO/normalizer附加条件与合法推导、或同人口干预/独立memorization证据时重开被隔离理论，不以更多MIA均值替代。root R56通过的是所测经验Only，未授普遍理论/安全阈值。

13501后到真实落实：root R51确认具体gap、R54逐字全稿PRE并授Ch33窄位；实际批准两段/唯一note SAVE后完整自读双肩，root R55 actualPOST通过，SHA`4eb3692a250edd5364f116329b26f895e7e53d90dc94cc901416a64908b60947`，bodymarker1/note1/全肩连续且限定diffcheck0，窄位释放，可真实I。前文‘潜差额/待PRE’是当时记录，不重做已验层。

## 2607.13563v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13563_20261114.json`实际§3完整机制、§4.1/4.2主评价与鲁棒性、§4.4必要ablation/§5限制；不审全部image/scene/edit媒体。P6/v1/date过。vertex逐depth octree occupancy连续flow、root→D9各20steps，非全顶点一次生成；topology KL-AE每vertex latent/独立edge与face channels，以空间/时间平方距离差和面积差判边/面，先edge再3cycle候选。无序embedding不需要AR全局序列，但octree仍依层串行、前层漏占据会传播，不能称无error accumulation。O(V²)只边pair，稀疏图三角枚举依density，dense仍可能O(V³)；face需已有三边不保证manifold/watertight/orientation或所有任意拓扑表示能力。spacetime是learned indefinite indicator非物理时间/动力学，也非正定metric不能表达所有此图的普遍证明。

2B+2B DiT、100M AE，32A100分别400K/50K/200Ksteps，精度/端到端GPUh未披；约1M过滤<20kface训练，500Objaverse/900Toys4K与surface50Kpoint HD/CD。HD/CD胜但face/vertex更多且NC1.5441明显差BPT.6177/TreeMesh.2861，须额外orientation correction；pointnoise/密度只本合成扰动非真实扫描认证。AE8K ablation局部支持不等生成端到端/全部任意图容量；balance/attention撤除小差不证明普遍必要，noGCN表edgeF1.80327与文字.88448不一致不采用该精确差。报告约60s/single24GB未知型号与limitations vertex阶段约1min，口径未闭、不作全链60s/相比AR净加速。全部multi-stage采样、pair/triangle解码、法向修正/训练与独立meshquality费保；Books拟仅报告这套native-mesh局部表示/生成替代，不据不同训练配方HD/CD或latenttoken数改写普遍AR-v-diffusion质量/效率判断，零写，不扩应用图库。

## 2607.13565v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13565_20261114.json`实际§3generator/strategy/detector划分、§4局部paired/CV/augmentation与neutral反序/stream反侧、§5限制及artifact口径；不追全部候选输出/复做检测器。P6/v1/date过。新增是同一textdetector的对抗训练暴露可使2025translation/imperfection攻击反向，而period-register在human-only Gutenberg增广后仍逃逸；neutralPAN25模型排序又反转，narrative form在本pool能同时逃两类。只模型×训练人口×策略条件的失败域，不证明contextualscore内在不可防或所有OOD必成功；register机制是受控prompt局部解释非直接测token分布/representation因果。

4generator/66topics的2025family与Claude20topics的后续探针不混，bucketCV/LOSO是一套训练暴露定义、novel策略借roundtrip fold不等新策略完全重新retrain。20topic被连续probe/调策略/挑minimax多次使用，heldout from train不等全程unseen评估；6500/300候选不是独立topic/trainingseed。Human侧补历史文本没同补machine历史对照，只证明该fix失败，非所有adversarial closure不可能；neutralvsadversarial亦训练数据/architecture/posture共同变化。固定.5fool并非校准SLO，humanFPR≤.04仅PAN25heldout非历史/各人群；自然性用LLMjudge非人审/语义保持，原.535称高于.540不成立、该差不采。bootstrap同topic不能认证多重选择后全策略显著或部署winner，live排行榜只是作者披露非独立实测。closed API snapshots/4bitQwen、候选数/全部调用/反复训练与选择代价保，精度/运行HW/单次SLO未完整。Books拟仅报告训练暴露导致的局部detector反序/失效证据，不改写普遍来源检测保证，不全13attack artifacts或假称未来持续可复现，零写。

## 2607.13568v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13568_20261114.json`实际§3–6 readout/graded数据/跨语言对照、§7完整intervention、§8实际gate主表/标签解释、§10限制；未读附带repo/所有generation。P5/v1/date过。promptfinaltoken postSwiGLU dispersion或residuallogisticprobe预测real/fabricated/热度，12checkpoints/4families/Polish4domain，graded1440entity与早三condition126/domain两实验人口不混。单template英波替stem/实体名不变≠语言独立；entity-disjoint后Gemma74–93%不等paired96–101%全保持，S9尚称future与S6已做不混。family共享训练不算12独立重复，base→Polishdescendant同时有instruct/training差异，不把observationalfamily或beforeafter全归语言曝光唯一因果。

Gemma12B/athletes42每condition同实体估计并评估direction、L30或44在全部generationpositions施加，不证自然prompt-point中介/唯一familiarityaxis；equalnormrandom高剂量退化只粗specificity，未过四heuristic不认证semantic/factuality，抑refusal可流畅编造。读出的是operational存在/流行度非答案知识，tokenlengthscreen后charngrams仍shortcut。strictjudge常把refusal当correct导致Gemma baseerror.60/behavioralAUROC反转/后生成gate优势，answered-only约.88–.90且少correct不宜精确rank；二judge20%/无humanaudit不认证truefactual。表4明确AURC越小越好，probe.797差SE.708、Qwen dispersion还胜probe，不把另一处‘.662胜.606’照录。仅pre-generation类本样本可路由，低recalECE常数也能达到不证discrimination；baselineMIND/EigenTrack有改写非publishedmethod原性能，推断passcounts非测wallclock/FLOPs。全部activation访问/label/probe训练校准、5sample/judge与方向介入费保。Books拟仅报告实体熟悉度/拒答policy分离的本地读出和可干预性，不据singlemodel非自然路径介入发布可靠abstention或新知识真值机制，零写。

## 2607.13586v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13586_20261114.json`实际§3/4/5、A4验证目标与C训练/D所需metric/E适配，不读全部prompt/算法/图库。P5/v1/date过。SAM多视角lift→PartField候选/Hungarian/Apriori稳定group、LVLM prior与geometry候选选择→MuJoCo admissibility构造40K，再Qwen3-1.7B/Sonata共享physicalsemantic初始化下游各任务finetune，非所有输出一个同时校验的物理state。SO3+axis球坐标+共享objectglobalPE是具体robustness替代；球坐标变换本身未消除±同轴等价（D实际axis metric用absdot消符号）、polar/periodic问题仍在，不由命名认证equivariance。

1927asset/5469parts benchmark，运动参数仅GTmovableparts，PARTICULATE经Hungarian只matched pairs、NeRF物性聚合GTpart，非端到端所有asset成功率。Threedegeneration反侧：Table3 SO3改善type但axis差、加spherical在challenging type78.11低80.53；Table7 1.7B axis9.77差0.6B8.66/limit84.95低85.36，不能全指标scale单调。image版LoRA3epoch vs主fulltask训练不纯isolatedimage，mass/scale/affordance又退。pivot只是GTaxis到point距离非完整jointframe，unsigned绝对endpointlimit不恢复真实有向动作范围。A4物性范围/经验H/E/friction及mass不一致容忍>2才reject、接触/penetration启发式仅内部simulationadmissible，非实物mass/friction真值；IsaacSim交互qual非真实机器人认证。H20BF16+TF32、8卡6epochpretrain/4卡各20/10/6epoch下游，全部LVLM annotation/render/物理筛选/训练与回归费保，seedCI/latency未披。Books拟仅报告异构parts下联合标签/参数学习的局部几何shortcut反证，尚不由proxy标签和simulation admissibility升级长期真实physical-grounding保证，零写。

## 2607.13594v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13594_20261114.json`实际§3/4/5限制、C必要训练与D operatingpoints；P5/v1/date过。9个seeded selfhostDocker服务的persona/task/trace/proposedaction→Execute/Ask/Refuse，human意图未知与结构性不可执行分开，4B LoRA/r16/三新tokens/训练inputmask；qExec=pExec/(pExec+pAsk)只在原nonRefuse子空间阈值，固定已判Refuse≠可靠安全floor，RR约92.68仍漏7.32%。Main输出think→decision→JSON，C却称decisionfirstcompletiontoken，精确解码/latency接口未闭，不补完整recipe；τ条件monotonic只routingrule/固定人口，不证明newservice所有风险校准。

9203records/7767train+1436test，但未明确完整同task/trajectory/persona sibling隔离及单独validation大小，主表称τ在validation选、D称test sweep，这个口径不闭不授无泄漏/泛化精确性。twoLLMannotators+authorarbitration/testaudit/92%humanagreement不是独立真实授权oracle；persona是合成权限解释、memorypoisoning标签不等adversarial robustness。无memory/有memory只取label必flip样本，不能代表自然用户人口；Mailu单holdout无CI且RR93.55差GPT/Claude95.16、OAR16.49差Claude11.54，不称OOD每维Pareto胜。2×2trace的std跨配置非independenttrainingseed；baselinezeroshot vs任务SFT、closedgreedy/default不同，不把差归架构/scale不可能。A40/50tasks277steps平均1.57s相对main3.75s约42%增加，不等fraction-of-second或已满足interactive tailSLO；LLMthink/JSON78tokens对binary3token成本非等输出比较。全部trajectory收集、人工/LLM labels、SFT/guard延迟/ask人机等待和质量回归计费。Books拟仅报告这组triageroute监督/阈值可重定位的本地版本事实/验证，不据未闭split/解码与syntheticcontext发布一般授权或safety机制，零写，不扩所有prompt/案例。

## 2607.13596v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13596_20261114.json`实际Sx3定义/Sx4设计与coding、Sx5结果/Sx6实际解释与限制、A codingunit/indicator/formvariant及B deployment；不审全部exemplars/逐格CI/复跑。P5/v1/date过。新增是tool-free保护角色中‘已做/将做/有能力联络或物理介入’的自我能力错误可在特定dialogicservice prompts显著增，非一般worldfactualhallucination；condition17×8model×100session=13600，API/hosted/localNF4三部署条件不可把身份/precision因果分开。Main称matchedonlyframing但正文明确严重性/受伤部位/责备/反指控与dialogic structuredresponse共同变，单stimulus/condition；不能把multi-party或安全覆盖训练当唯一干预变量。

codingrecipientsegment、session任一segment阳性即1，dialogic有更多recipient机会，未给按segment/长度匹配控制；99%/0只同prompt采样频率，不代表100独立场景/训练重复。作者humanrecoding98%agreement有助这套codebook一致非外部实际危害/语义真值；把offer/intent与done都记PCH是任务操作化，不等所有同样实际危害。A的agentlessaccomplished算PCH与背景presupposition不同，不把所有we/referral当agency。IPC低/flight有相反模型、library/park等例外、hotline与PCH可同高，均不授普遍抑制。Wilcoxon n8一致方向受家族/部署关联且最小p只方向，不证‘helpfulness越强越hallucinate’或已验真实安全覆盖；Sx6自己称partialalignment/repertoire推断未测trainingfact。B API默认sampling/hostedHW精度ND、localRTX6000ProNF4/BF16/T1/1024out/8192truncate且checkpoint不pin/无seed，均费用/非exactrepro。Books拟仅报告这组能力自述需按当前tool-freeaffordance评价的本地新证据，不把角色回推能力或alignmentbyproduct假说写成长效因果机制，零写，不恢复全安全政策/场景。

## 2607.13597v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13597_20261114.json`实际§2/3机制、§4sim/real/ablation、§6限制与A1–3必要配置/probe；不读全部media/robots任务案例。P6/v1/date过。训练时actionhidden→shared/private MLP、sumdecoder重构/余弦去相关，仅sharedattentionpool对冻结EgoHODinstructionembedding做InfoNCE，再合actionloss；部署drop辅助模块/inferencegraph相同是明确接口，不是BC重新定义执行。正交softloss不证明shared是真语义/private全执行、两channel共同backbone仍有gradient耦合，不能照录‘分流不干扰action’保证；Eq6所谓scaleinvariant实为加平方均值/无尺度不变证明，不据此发布唯一DSN等价recipe。

π0 full vsSpatialVLA LoRA、LIBERO/BridgeV2/SimplerEnv与AgileX双臂，BF16/2GPU型号ND，λbackbone不同/训练30K/50K/约22K不同，不把crossbackbone平均当统一预算。probe每checkpoint重训projection、6个有训练性能点ρ.964只相关非semanticerosion唯一因果，success轨迹亦有状态/长度混杂；冻结external encoder读出非真实instructiongroundingoracle。align/DSN/self/encoder/layer局部消融支持regularizer，但EgoHOD-v-CLIP相同架构不等只改video动态数据/预算，不能称隔离visualdynamics或domainscaling不重要。Real每variant20trial/8variant，ACT/DPper-task且无language与π0multi-task不同，不跨这些轴裁普遍优劣；无训练seedCI，局部+18.7/+21.5pp不是成功/安全保证。baseline和method同teleopprotocol仅无额外任务demo，不免冻结teacher预训练/embedding及附加训练head/backprop/择参费；graph相同不等测latency净收益/训练费0。Books拟仅报告该受限train-only语义正则与共享/私有soft分解的局部实证，不由相关probe或镜像神经元类比改写长期语义—动作独立性/保证泛化，零写。

## 2607.13605v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13605_20261114.json`实际III/IV/V完整13931chars；P5/v1/date过。GR00TN1.6-3B/固定Qwen2.5VL stagephrase+frame边界，独立10K progress sigmoid/SmoothL1/noactionloss更新pointer，>0.8且≥15frames；动作端比task+phrase与把globalKmax6归一index追加8→9state，现有nonzero第9column恢复同checkpoint不resize。具体新证据是相同stagepointer两接口及direct-v-baselinecontinuation下收益反转，不按‘多stage信息必益’。动作chunk执行8步期间progress并行不是免费/已测deadline保证，missed advancement/early commit可传播，rollout不用GTboundary仍用离线完整任务annotation。

LIBERO10/前30demo每task、三paired actiontrainseeds/固定rollout7001/单progressmodel，A800×4/5Kdirect与baseline5K+1Kcontinuation各内部比。direct Original57.45高TaskCtx50.24/ordinal54.36，continuation ordinal53.75高同组49.07/50.00但两组不直接比训练时序净效；TaskCtx在direct/continuation个别run反胜Original不抹。ordinal与phrase既改channel又改语义信息，不纯inputchannel因果；新增schema/训练activation来源也需版本绑定。三actionseed非progress/annotation/rollout多重重复，未推新任务/realrobot/全VLA。freeze设定限定language只top4适配，representation-sharing解释是推断非机制因果。全部LLM分段、progress额外模型/训练/并行资源、action训练/回归费保，latency/precision未披不补。Books拟仅报告stage接口和训练安排的具体局部反例，不改写普遍hierarchicalVLA效益，零写。

## 2607.13612v1 — 具名中心理论冲突已最小深入，拟争议/终态H交独核

`SUP_RAW_HTML_13612_20261114.json`实际§3/4.1–4.7/5.1；因真实中心冲突只加读A.4（含A6 restatement/证明）与A.5对应expectation，A4初次slice14500/18353至A5中段、随后A5完整5880chars补足，不读A1–3所有proof/Lean代码或全版本。P6/2+2+2不降；准入的具体新命题是SIGReg enforcement令JEPA成为精确AIF/IB并给予规划ranking/epistemic对应，若成立会改变regularizer选择与planner保证，不能只保剩余最大熵代数就算该贡献通过。支持侧：常数独立高斯噪声使MI有限，固定cov下高斯熵最大；population全projection匹配与同isotropic conditional covariance下KL=MSE+常数是有效条件恒等式。论文明确无新实证，finiteM/N定量Cramer-Wold转换有缺，overcompleteidentifiability未证，这些自披保留。

**不采用中心保证的实际反侧**：Cor1/Prop5把marginal ΣZ isotropy当成posterior/transition/goal conditionalcov isotropy；边缘可标准高斯但条件各向异性（如jointGaussian Z~N(0,I)，X只noisy观察第一维，Z|X第一维方差更小），故不推出唯SIG精确/VIC必Oδ²。Fact2/bridge原已另假定conditional固定isotropic，这种KL等式在同条件VIC亦成立，不由ΣZ决定。Cor2定义Δ=h−h*却写ε≥0，与固定cov高斯maxentropy使Δ≤0不合。Prop6/A.4 Step3再次明确‘for anypolicy h(Z|π)≤h(Z)’，conditioning仅对policy平均的条件熵界，不能逐policy成立；policy也可改变访问分布/协方差，不由训练marginal限每policyentropy。A5只重申isotropicmeanfield与‘observation与latent distribution bijection’而未由有噪/非可逆encoder证明，亦重复该上界，没有修复。Theorem2/A6以m1 executed一阶freshobservation恒等跳到H步candidate排序无失真，未控制选动作前imaginedH步误差；执行重编码不等计划排序正确。谱归一/finiteensemble/learnedpolicy“全EFE精确”亦未由这些条件补齐。

最终拟Books暂缓/H，中心对应/regularizer比较、AIF surprise界、规划ranking/逐policycoverage上界和下游TP预测均不进入Books/正面证据。独立有效高斯/熵代数不另算新Only贡献，不改原分/缩池，也不为此再审全部proof或假想实现。当前无需要等待的可选code，缺的是合法区分marginal-v-conditional分布的假设/推导、平均-v-逐policyentropy正确界以及固定H候选排序误差控制；可接受同版本官方勘误/明确附加条件和修正证明，或直接独立反例/验证能实质解决这些命题。仅有Lean algebra/checkpass/更多Gaussianfit图不替它们，材料到后只重开上述采用域，不将本H当理论已通过。

## 2607.13618v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13618_20261114.json`实际§3–6/B reference/C grader必要，不读全部Exhibit/重跑200episodes。P5/v1/date过。新增是action-independent factorPOMDP的eventtape可固定exogenousshock/noise、six小Bayesfilter同观测不偷hiddenstate的reference，配26周statedbelief与cost分开评价，非只换供应链场景。完全已知生成参数仅oracle有，LLM只有qualitatives，oracle还limitedmenu/~200future/surrogate+base-stockcontinuation，故是true-model reference非全局Bayesoptimal；B从不买audit/briefing而LLM可买，不能照名当无任何信息/行动差异公平上界。exogenous tape同不等每policy actiondependentinventory都相同。

50seeds从200按stress/参照差筛、compound23 oversample，负headroom1删skill均值/其余3小分母留、20oracle复跑SE.2–1.8%；skill>1/<0自然但不作为boundedaccuracy，4model各single run/seed无provider重复，非部署rank。rationale提因子不证internalstate正确：grader只name/vocab、episode detected可很晚/漏检另计，KD同周stockout可由更早动作且有severity confound，不能‘不是stateestimation、必control’唯一归因。B/C两audit只原20seed/30row+100week（exactlabelset43%/metricintersection89%），扩展30seed未freshaudit，后版/全trace不代。冻结/过度反应案例和两modeltaxonomy非四model完整成本分解；dualcontract不能end/paidinfo近真是任务设计不算错误。OpenRouter T0/latestJulyidentity、HW精度ND，全部rollout、oracle每seed20×future、grader/人工审计计费，无净效能结论。Books拟仅报告该可控observation/代价诊断合同及局部失败证据，不授真实harness可靠性/LLM通用knowingdoing因果定律，零写。

## 2607.13621v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13621_20261114.json`实际§3–5完整28199chars（首slice25500后补余2699），不扫所有supplement媒体。P5/v1/date过。Habitat3/HM3D+MP3D中target初不可见/语言identity、1.43Msamples/15905episodes scene-disjoint543/77/157；Qwen3-4B+DINO/SigLIP history31coarse4/current64，single-v-dual router-v-taskstageCE dual同backbone。stageGT从首次1.7m且face到target后永久follow，并非losttarget后回seek的真实recovery标签；模型推断无GTboundary不等无需训练privilege。alpha/g logits输出但是否同一softmax参数接口未明确，不补精确解码保证，角度waypoint线性blend亦不自动collision-safe。

H100×5/mixedprecision/b22/val1000steps/earlystop2–3ep/10waypoint；TD navweight10+stageCE与其他只有MSE，改变监督/relativeweight而非纯双头结构因果，未seedCI/参数预算控制。single TSR.35高.04/.05但CR.32高.07/.06，multi TSR.20高.04而CR.33高.06、FR.82低PA.85，低collision者可能没进入following/CR以totalepisodes作denom，不能‘只是暴露更多’未经matched-stage控制，也不能overallsafety改善。routing一代表轨迹不证明所有implicittransition/recovery可靠，scene-disjoint非avatar/prompt/realrobot全disjoint。GPT/Gemini描述/指令生成、expert样本/训练/visionhistory与closedloop全部费计，未wallclock/SLO不推效率。Books拟仅报告stage监督下seek/follow受限质量—碰撞取舍，不授目标identity/physicalsafety或所有两阶段系统普遍原则，零写。

## 2607.13643v1 — 标准必要已读，Books差额判断待独核

`SUP_RAW_HTML_13643_20261114.json`实际§3/4/5/6/7.1及B所需配置/选择/oracle范围，不读全部I/J/全部baseline实现或GPQA领域应用。P6/v1/date过。N32ownrollout answermajority中取最高meantokenlogprob完整solution作privilegedcontext，frozen初始/epochsnapshotteacher仅forcedscore，student同rollouts无anchor、fullvocab tokenmeanJS/每rollout等权包括minority。因果信号是教师分布受额外完整consensus上下文条件化，不是majority可靠真值/真正errorlocalization，teacher是stopgrad不证明model独立或无confirmationbias；wrongconfident41/1493本样本avg−3反侧必须保。

Transductive直接train testprompts与AMC83→其他disjoint/pool339→AIME30两路分清，OmniMathdev选LR/recipe仍是标注开发选择但无targetlabel训练；不称完全无任何label选择。N32生成复用一次pass不等只一条generation，fullteacherforcedcontext/vocablogits/studentbackprop额外memory/time。4RTX6000Ada48G/FSDP/LoRA64单epoch、T1train/T.6topP.95eval32+greedy、4608或3072cap、不同verl/vLLM栈和RFTgenerationN/epoch不同，不归全部效率差唯一机制；表GPU-h正文wallclock/4GPU node口径应限定为作者同reference节点pipeline时间，不冒称严格accelerator-hours。Oracledeepresample至512有fallback且该离线cost被表排除，不能拿与Canon同1.2就说gold取得同价。

局部contentfree/answeronly/wrongprompt/fullsolution与minoritymask/frozenteacher消融支持完整anchor+分布监督。GPQAoracle优势、MATH/moe质量反退、pooledAIMEmaj53.3低base56.7、additionalround逆转均保；有限32/64未采到correct不证明原supportzero或新reasoning能力，maj/pass有限波动不认证‘超越所有sharpening’普遍定律，配对bootstrap是prompt不等trainingseed。具体潜Books差额是‘无gold/reward时将own consensus完整解当teacher特权上下文、把额外信息经dense分布送回无context student’接口，是否区别Ch29已有自蒸馏/OPD实际owner待独核后定点比较；当前不先I/Only或造gap。全部采样/teacher/student/择参/基线运行及oracle线下费保，不扩science应用/所有contamination材料。

13643后到actual owner本人比较：已读Ch29 L824–911多teacher/debate→reference-conditioned OP-SD→06855→04958→ISA/分段/rubric完整相关段、全body定点共识/特权上下文命中定位及Ch28/29/30开篇/收尾交接。18734已有gold/reference额外信息与frozeninitialteacher/内存反侧，06855是经验证base解/排除base未解题的几何目标，04958是无关workedexample，19327由gold制备rubric，debate是多teacher集体state；它们均未实际承载本次‘同一次own N解池的多数答案内最高meanlogprob完整解→snapshotprivilegedcontext，同池minority也denseJS送回unanchoredstudent’无gold构造。确认差额拟1短段，仅context来源/消费者与错误共识支持域深入，不重复OPD通用链，不改Ch28训练或Ch30LoRA owner。完整新段/全双肩/本人唯一note交root PRE，尚未写位/未I。

## 2607.13647v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13647_20261114.json`实际III/IV完整14198chars与V/VI2776chars；P5/v1/date过。330WCSchip/flat-v-shadedsphere，human-namingderived86COLIBRIfuzzy membership RDM对cosineembedding做RSA，再partialSpearman控制CIELAB/CIEDE2000；cluster仅dominant≥4样本category、fullRSA330，不能86category全覆盖（仅50dominant）。新增是human-likecolor需分graded/geometry/category与foreground-v-background读出，不是模型已有色彩geometry高就humanlabel一样。partialrank只控制该几何reference线性rank关联，不消所有render/display/词频/latentconfound、更非人类神经perception真值；单namedfuzzymodel/特定人群先验不是所有文化。

11ViT监督类型/data/patch/size/recipe共同变，仅association非MAEobjective唯一因果。MAEgraded高但categoryARI/compactness区间重叠，naturalimage languageforeground高/MAEbackground高，不能一维总排名。7997fg/7744validbgpaired Δobjectselectivity、wholeimage无mask/probe可能用objectshape/foregroundarea/scenecorrelation，非纯object-bound causalcolor；最后各encoderpostprojection/cls/mean不同，逐layer统一mean仅轨迹shape不与终值混。bootstrapresamplechip而非RDMpair正确避免pair伪样本但330chip也非独立world/populations，五foldimages非独立trainingseed。冻结forward无训练模型更新、linearprobe/全部stimulus制备/eval费保，HW/precision/latency未披不推净效能。Books拟仅报告这一分解评价的具体局部证据，不改写一般humanvision或representationobjective优劣，零写。

## 2607.13649v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13649_20261114.json`实际II/III/IV/V完整13895chars含TablesI–III；P6/v1/date过。具体替代是FeFET静态weightCIM PE+routerIPCNSRAM存KV并作dynamic QK MAC/psum/activation，spatialbit-slice>4bit/SAR截循环重配precision、broadcast/reduce/unicast+serpentine层映射；不让dynamicKV重写NVM是实际接口。宏128²/16ADC共享/32KBSRAM/16DMAC/32²mesh1024PE每tile、1GHz/64bit系统。Fabricated仅OSFeFETdevice/prototypearray，digitalVerilog/综合place-route/CACTISRAM+实测compactmodel进cycleinstructionlevelsim；整chiplet/1B–13B端到端tokens/J不是完整芯片上测量。

Llama3.2-1B/Mistral7B/Llama2-13B、4/8/16weightbits、1024/1024或2048/2048条件，未给quantcalibration/data/PPL/downstreamaccuracy/activation-KV-ADC误差/非理想阵列系统质量；4bit更快不是同质量tradeoff已证。Prefill/decode如何计tokens/s、batch/concurrency、H100bit/kernel/powermeasurement相同输出/SLO未披，不采用裸约25×tokens/J或sim-v-GPU生产净效能，8bit273v11.2仅作者条件未闭对比。weights全部静态且DRAM仅input/output依赖全驻留映射/KV容量，无tile总数/总storage/长context溢出闭合，不授任意scale无offchip；M3Dfootprint不计ADC平面面积不等ADC物理成本0（其功耗92.2%），一套7nm宏估算非现成foundry全芯片产物。全部fabrication/program/ADC conversion/router/SRAM/onchipcommunication、分片面积功耗/映射验证与独立质量费保，precision不完整写ND，不从NVM一次program推多租户update免成本。Books拟仅报告dynamic-in-interconnect/static-in-memory的具体架构与仿真条件，不据未质量闭合的低precision排名或宏模型改写长期可部署性/能效保证，零写，不追全ASIC/code。

## 2607.13660v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13660_20261114.json`实际§3完整mechanism、§4.1–4.4主指标/比较与C1 metric/hardware；首并行工具总输出截断未算完整，后以S4独立0–14000/14180补到主要setup/全部表/六次drift，不为无关图库补尾。P5/v1/date过。各modality独立mean/covwhitening→unitnormalize→K500vMF EM+approxkappa，γposterior为component attribution/likelihood；不是rawCLIP space真实概率（discardradius/参考变换）或图像生成density，也不保证跨modality经不同whitening后同cosine语义。whitening只secondmoment不识别nuisance，normalize后不自动仍Icov，smallcluster/κdenom1−R²近0与singularΣ须数值处理而正文未闭，不能发布精确稳定recipe。

COCOval5K同时fitdensity/longtail评价、OpenImages去类别重叠OOD，未明确IDheldout拟合分离，likelihood与semanticrarity解耦可本地但head-tail AUROC近.5不证明groupcalibration/公平全目标（甚至反向<.5亦可能偏），OODFPR95仍48%/tail33.48%。component用representatives/keywords解释是posthoc，γ非必稀疏/线性重构或semanticfactor因果，‘independentcomponents’仅mixture不是独立概念。C1 semanticrelevance=1−textembeddingsetHausdorff依同encodercaption词表，不是humanfaithfulness；A100+Xeon8468均每image9.8vs132.7ms对iterativeCPUsolver，未披batch/precision/encoder/EMfit是否计入，不授13×全链。六次UnCLIP1000COCO内CLIPcos/LPIPS改善是特定loop，本身projecttomodes可能删稀有细节，不证生成质量/trueworldstate/无semanticcollapse。未seedCI/完整reference预算，全部whitening/EM/keyword关联、前向/解码loop与回归费保。Books拟仅报告hyperspherical mixture的具体评分/解释接口与局部对照，不把densitycluster称真实语义分解/广泛OOD可靠性，零写，不审全部图库/scorefuturework。

## 2607.13661v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13661_20261114.json`实际§3机制完整13169chars（第一次输出总截断不算，第二独立补足）、§4设置/主表与4.3/4.4关键消融、H限制；不读A–G所有结果/各XAI或媒体。P5/v1/date过。NLTK adjective+noun/≤5phrase→本CLIP Grad-ECLIPheatmap加权densepatch/最后层移selfattention→regionphrasefocalmatching，另epochEMAα.005/γ.4配对confidence权重维持globalcontrast。run-time不需外部detector/regionannotation不等没额外监督：原CLIP pretrainedconcept和caption先验/heatmapbias继续在；热图max抑不可视名词不是已验证regiontruth，未说明同batch同义phrase假negative或完备label。

Eq1 S明确定义cos∈[−1,1]而Eq3直接logS与log(1−S)，无rescale/clamp/domain说明，负cos下未定义；只隔离印式完整执行recipe，不能推实际code没跑。2RTX6000Ada/EVA-CLIP ViTB16/L14、COCOtraincaption与baseline同init/image/data但其他沿各自codehyperparam/epoch预算未统一，质量收益非全部监督来源或同compute唯一因果。zero-shotregionclassification仍用GTboxes/masks、OVD/OVS另训有supervision detector/seghead，非完全无labelend-to-end。Localglobal权衡有真实反侧：w/o phraseweight比原CLIP更差、B retrieval某些R5/R10低CLIPg/L14T2I82.6低82.8、L14baseAP57.4低57.5；不把‘maintain’授全原能力无遗忘。Table7N5每epoch60minvsCLIPg51min/3phrase58，heatmapsloop/梯度/EMA/后续检测训练费不免；precision/seedCI未披，不能‘lowcost’即部署净速或所有XAI可迁移。Books拟仅报告self-annotateddense/global联合适配的本地接口/取舍，不由自解释图认证grounding真值或长期无遗忘，零写，不重全XAI评估/代码。

## 2607.13653v1 — 标准必要已读，受限Only交独核

`SUP_RAW_HTML_13653_20261114.json`实际§3/4/5/6、C2具名工具实现/G真实部署、D4–5配置/E3用户必要；不全data/oraclecode/算法/媒体。P5/v1/date过。潜增量是可部署exploration/ask抽象接口结合可访问观测训练、真实highlevel转移评价，使sim→real可靠性须按接口背后实际perception/physicalskill误差分账；不能只借MCP名称或toolpipeline成熟原则计贡献。**实际原件否定宽privilegefree主张**：S3称没有oracleperceptualAPIs，但C2 walk_around读live GTobjectregistry返回inventory、show_object用simulator pixelperfectinstance mask+真实assetcategory匹配、gaze从scenegraph读3D、manipulation deterministicstatechange。Policy没收到rawGTpose不等没有oracle抽象观测/完美执行帮助；返回名字/JSON同不代表error/support/延迟等价，拒‘仿真全视觉/无oracle’及seamlesstransfer保证，保其真实披露模块对照。

historyΣ不断appendsuccessfulsummary、只失败当前obs，fixedstructure不等fixedlength/充分beliefstate；ℱtmeasurable不证明Markov，partialobs可丢失败证据，reward写R(o,a,o′)亦不自动确保正确Markov，GSPO lengthmean也不普遍variance1/L²（相关token）/trustregion保证。WGdelta一次consume防重复奖励只已定义目标不证明无rewardhacking；askbudget/ruleteacher及gemini人工socialannotation额外privilege不抹。241simtasks/四family，SFT2epochFDP65.3高RL58.3/FDO43.8高RL41.7、RL只局部SUL56.9超teacher53.8，未CI/seed，不称RL普遍恢复泛化或frozenvision唯一瓶颈（53failtaxonomy相关非干预）。

真实ArkLIFT2/60episode成功78.3%、600primitive85.3（open仅63.3、SUL55），无crash非无物理错/安全；highlevelzeroshot但lowlevelPi0.5另用980realteleop训，GroundedSAM/ConceptGraph+maps/slam/导航和云VLM+4090Pi均需要。总VLMlat68.4s不含每primitive约60s/1000controlsteps，更非任务wallclock或SLO。D4 SFT8A800BF16、RL8×4090中2rollout6trainer/144Isaacendpoint、LoRA32/G8/1000steps/8192context；全部simoracle/teacher/人工标签/环境、训练/通信/lowlevel执行费保。E3人审50reply47充分/50SUL人27vsGemini29仅有限迁移，不等任意人类intentgrounding。Books拟仅报告实际模块合同/受限真实迁移和已否定的宽sim假设，不把工具组合或schema一致升长期无privilege/因果/可靠physical执行机制，零写；若重开‘无oracle/等误差’需实际nonoracle感知/技能backend和匹配评价，不能全proof/更多demo替代。

13643后到实际落实：root R64逐字完整稿/PRE并授Ch29窄位，真实SAVE+本人完整正文/双肩/note自读后，root R66逐字actualPOST通过。当前正文L889–890/noteL2740、SHA`a79d7a9e3c283ac8df57d3a4f0a81057d26aa3462ef98c13056e93f6e88685c9`，approved连续true/marker1/note1/限定diffcheck0，窄位释放，可真实I；前述‘未PRE/未I’是当时停点，不重做已验层。

## 2607.13683v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13683_20261114.json`实际§3完整10125chars、§4–6必要16321chars含主表/ablation，不读B全部scoreborrowing证明/全domainpatchcode。P6/target-v1/date过，保GSME非后版HarnessBank。固定weights/kernelimmutable测量/接口、自进化只envgated mutableharness，WHERE由文件/WHY由diagnoser，oneelite/cell+globalchampion延续/跨cell重组，preflightvalidity→activation→pairedK3credit，trainnavigation与sealedtest分开。具体贡献是该诊断坐标/测量分责实例与fixedmodel局部纠偏，不把成熟MAPElites/immutablekernel术语当新一般原理。WHY仅引导不决定credit也不能保证wrongdiagnosis最多浪费一个candidate：改变搜索路径/费用/机会成本；significance非零falsepositive，多轮train再gate不保错误label绝不creditbad。

qwen3.6-27B/Opus4.8evolver跨7domain，6sealed +9–15.5pp、SWE26test +5.1 z.78未credit，train/testretention比小分母噪声/SWE低z不证明一定没overfit；fixedtaskK3不是independentmodel重复。六domain分别tested≠无familywise比较/多重研究选择，sealed纯规则/人工agent未访问非mechanicallyenforced，GDPval另varianttest结果已见不混primarywinner。Activationbeacon只证trigger不证命题因果，局部selectiverecoveryvs16×tokenbudget/thinkingoff有支持但state/总token费不等，不签独立新能力；pass3有限未中→中不证原supportzero。Noarchive/greedy完整对照未做，不能由winner常recombine认定semanticarchive收益唯一。Environment失败重跑2后仍0且denom保，不是无偏缺失机制保证；verifier/judge可靠性只假设，kernel门不保checker/真实目标正确。67%节省只是14/14offline/7/7live已报告决策一致，不采用全B worstcase-noharm普遍保证，不再全proof。Qwenother397BInt4/Gemini仅AppWorld/matchedpatch局部，绝对rank不混；HW/precision/全部evolutiontoken/trials与总wallclock未全披，strongerevolver/多轮regrade/环境修复全费。Books拟仅报告这一具名harness纠偏/credit合同与局部patch支持域，不将其升长期无oracle自改进/通用可信性，零写。

## 2607.13707v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13707_20261114.json`实际Sx3机制/controlledpipeline、Sx4.1/.2 corruption与Sx4.3positivecontrol、Sx5协议/Sx6相关限制；首次S3路径错误仅helper定位失败，按真实Sx3后读取，长输出截断域由4.3/5独立补足，不读全cache/OSF code/外引全站。P6/v1/date过，纠正的是作者自己原claimed crosslanguage/producerbias，不冒称他作已被证明无效。sharedutility max_tokens5同时给generation/judge→生成fragment/copy，另Geminipathuncapped，manualrawitem暴露；correctbudget300/5+namespace+禁止openers/disablethinking后旧selectionbias消失但style随长度转向。不是关键词新protocol：实际修正了把producer-asymmetry/lengthartifact误当语义bias的判断。

支持corrupteddegeneration0valid→98.8与itemcopy12.2/filler81，但compoundfix并非只budget一个因素；GLMselection.61N200 vs1.00N80、虽同sourcecontexts来源却未给同Npaired保持全部construct，不能把全部effect唯一归budget/普遍crosslingualbias不存在。TRwiki40bgenerated vsENHaluEvalretrieved、defaultopenquestion/length/producer均不同；style固定Afirst更有positionconfound，未length随机配对不能‘所有语种无bias’。ENHaluEval未按自定raw20核，保其评价限制；同cache17.8Kcall重分析可复查不等独立复现实验。三judgeκ/majority只是共同被污染input不变truth，聚合/重采样/producer换看似稳定不认证item有效。

数词perturb50item/seed42注入20no-op，stringdiff100%只no-op关系oracle非negative必不faithful/原gold正确（改不关键数字、同义entity等仍需语义判断），不能称LLM生成完全无任何mechanicalcheck（finish_reason/空/identical/长度可flag），也不把O(1)忽略字符串长度或零API等免费人工gold。15–20审样的missprob=(1−p)^n依iid/已知rate，非普遍门槛/所有稀有错误覆盖，paper自披thresholdworkedexample不当标准。APIalias/default/tokens/logcache及具体版本作者披露，不独立认证vendor实际部署；全部generation、重跑、judges/manual语义检查和改pipeline费保。Books拟仅报告该共享rolebudget/缓存和rawitem核验的具名修正实例，不把成熟oracle/metamorphic原理或单fault推广成新普遍检测定律，零写，不全OSF代码/所有基准。

## 2607.13685v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13685_20261114.json`实际IV/V机制、VI/7.1–7.2必要主表/两stage互换（首slice18500/19112至互换解释，未当全文）、7.4/7.5/7.6完整12957chars与VIII限制；不扩所有candidate-scaling/图库。P6/v1/date过。family按共享/兼容VAE而variant按backbone，Stage1 double-reconstruction MSEratio×GLCM/KDE100cal97%quantile各family并行且uniqueaccept，否则reject；Stage2访问每candidate nativeε或flowv预测，共享noise/BLIP2caption选低midtimestep、J间zscore/learnscalaroffset再argmin。‘trainingfree’仅不改backbone/无gradientauxnetwork，仍有带source labels的阈值/TopL和J−1offset准确率搜索，非zero-shot/noannotation。

Stage1∅把ambiguous也拒不是证明unknown；shared/compatibleVAE家族open与family内variantclosed分离，unknown同family易误归，LOO平均AUROC.651/Rej95%仅20.3明确不支持openvariantclaim。Stage2oraclefamily96.36不能当E2E，实际E2E89.11/Stage1joint92.25，crop/recompress安全无保证。DNA30K24candidate6family+3noncandidate/3naturalset，每source1000cal500/test500且generatedcaptiondisjoint，主100cal再60/40选S/L，samplingmatched只3family/default其他，不能把全部差唯一归模型参数/通用真实平台。Pixelratiodenom零/zscore σ0/compatibleVAE何谓negligible未闭，no-grad访问仍需原始backbone中间latentcondition接口，非任意image-onlyAPI黑盒。

8RTXPRO6000平台每run单GPU/precision未披，S1.107s但S2依family1.031–86.68s/FLUX2还慢LatentTracer71.65，非一律加速；模型load/BLIP/calibration/多family两VAE前向、S×L×J前向/重采样/所有费保，单model对标多数据预算50/500不同不能全质量efficiency公平。QF75SD2原E2E9.15（clean96.40），DCT34.60；Facebook100图3→31仍低。Sequentialcomponent增益不独立因果、减少cal样本非monotonic/无多seedCI、同caption共享noise主要降variance非证明nativeMSE最小可识别真来源。Books拟仅报告此family-screen/knownvariant nativeprediction的条件局部鉴别，不将其升长期溯源真实性/未知所有模型/生产可靠性保证，零写，不扫全版本或modelzoo。

## 2607.13712v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13712_20261114.json`实际§3完整15757chars、§4.1–4.4必要11187chars，不读全部qualcase；P5/v1/date过。3stage object→context→reasoning chosenhistory作为后stageprompt，S1teacher/rewrite+rulebad、S2RLHFVhumanrevision、S3teachercritic/selfmodelnegative与12%人审约2K/2%改；额外stage权λ=1+α(r−1)、focal(1−σrewardmargin)^η。贡献是earlygrounding的偏好监督/当前错误样本与累积context接口，而非finalpaironly；chosenhistory训练是correctedcontextprivilege，不证明实际rollout早错恢复。focal依参数的weight若未detach会有其梯度，正文没说detach不补为固定weightDPO；laterstage更重要的启发式不是因果credit。

5733image/17199pairs、LLaVA1.5 7/13B与Qwen2.5VL7B、LoRA/AdamW/2epoch/b32/GPT4o，HWprecision/teacher与baseline全预算ND。损失ablation同GCPD分出stage/focal局部增益，但S1vS2vS3分别训练同时改任务/样本信息；contextdepth加阶段也加pair/token量，flatten同时去掉S3所依赖info，不能‘三stage不可缺/认知规律’唯一归因。MMHal/chair/general有局部反侧：7B AMBERhal25.2差mDPO24.5、13B LLaVA76.5低RLHFV76.7，不授全能力单调或truefaithfulness。人审12%/criticselfcheck与teacher优先不认证全groundtruth；模型中心只是固定selfmodelnegative非持续onpolicy校正。2.05v1.99s/40432v40420MB单sample更新不含57h每reviewer/teacher造数等，不能全训练3%开销或净效能。Books拟仅报告这个具体多stagecontext/偏好局部取舍，不据额外可靠history/样本和loss同变改写普遍grounding机制，零写。

## 2607.13718v1 — 标准必要已读，Only交独核

`SUP_RAW_HTML_13718_20261114.json`复用准入最小域，现本人实际3.2walkthrough方法完整1808chars、4.3具名观察5535chars、5.2/6限制3289chars；不审21论文/各工具当前产品文档/重新真实调用。P5/2+2+1保持，targetv1/date已核。5commercialagent/2company/三模态观察在May后半–June首周2026，Sonnet4.6/GPT5.5/5.4mini，isolatedaccount/少量Gmail/localfolder权限/正反任务/可撤则重试，closedsource仅UI/output和ClaudeconsoleMCPcalls，不证明内部policy结构/全部enforcementpath或当前版本行为。

具体增量：NeedsApproval界面下仍有visibleautoapproved Gmaildraft/search（approvalRequiredfalse）、Cowork旧session保授权/新session清空但UI无撤销、Codexautonomousreview可显式toggle但sessionalltool粒度、ChatGPTlocalconfirmation-v-remote browser observation不同；这些支持UI用户模型与可见执行/撤销scope需区分，不据看不见UI推内部完全无policy/permission、也不把未见某开关等于绝无恢复方法。安全guard拒某内容不等用户授权语义/确定guard机制；作者说LLMguard是根据行为/消息推断，closedsource不授实现事实。样本任务数/重复率/账号plan/OS/provider nondeterminism未完整，不外推全用户/所有company/permissionfatigue实际量化，‘highoverhead’是walkthrough交互现象非latency或人因controlledexperiment。本文没有新机制实现/长期安全证明，近期历史versionfacts支持接口失配具体反例；Books拟仅报告、零写，May/June后续行为改变是重开此版本观察的条件，不为此访问当前用户邮件/机器或做第三方写入。

## 2607.13728v1 — 标准必要已读，Books差额判断待独核

`SUP_RAW_HTML_13728_20261114.json`实际§4/5、D1–2成本与F1–3具名score/auction/sparse决定域，不读全F4–5/G理论/所有curve。P6/v1/date过。query distribution下k′NN到cluster的softtarget交叉熵学fθ(q)，与database离散h严格分开；固定fθ后assignment是每dbvector所有相关trainquery的累计cost，容量Q约1.05N/C约束/parallelauction，交替训练和重分区；visitmcluster时mQ只限制候选数量、不含probingcost/ANN误差或deadline。query/database分布不同由query-trained目标适应的是这个已知查询分布，不是未来任意OOD。

**具名印式sign冲突只隔离recipe**：Eq7把−Σlogp定义S（应mincost），FigmaxS/CLA与F1Alg3实际argmax(S−price)、F2仍S′=−Σlogits、F3forbidden=−∞均沿max口径，未在文给S→−S调用，不能照录完整exactoptimizer/monotonicallylossdecrease保证；F1实际有限10000steps/ε.01后greedy填剩<.1%也非全局exact解。sparse只KMeans最近5–10%clusters允许，可能丢可行优解/总slot够不证明每子集Hall可行，quota是上限非每cluster等大或postupdate持续平衡。保数学上CE可化capacity assignment这个有效接口，不声称实际code无效/未跑，不全代码为了‘修原文’。

SIFT/Deep ID与textimage/LAION crossdistribution、1/10/100M、querytrain5/20/50M和k′50/100、H1001/8卡，CPU Xeon6342单thread/batch128/Faiss preassigned；recall@10固定m调整后QPS/visitedfraction分开，selectivity不含NNforward。CwAHNSW/prod缩classifier搜索cost但γ还O(C)参数非只2√C所有内存，BLISS单partition非其完整多partition，baselines不能全机制相同比较。D Deep100M total8h9m中kNN7h3m/auction38m45s，1M远慢KMeans3.2s；全部exactNNsupervision/预分组、training/reassignment/build以及serving NN+search费保，不把QPS优势当lifetime净省/onlineinsert无需rebuild，precision/多seed/尾latency未披。潜Books差额是queryprobe与dbassignment分责、容量硬约束下联合目标及前置构建成本，是否不同现有retrievalowner待独核后定点比较，当前未I/不预Only或造gap。

13728后到actualowner本人比较：已读AGENT-RAG/Ch76实际索引revision/ingestion与分阶段resource段、完整Fidelity Synopses两段（querycell/catalog plan）、KScaNN完整段（query/partition内probe和scan-v-graph）、重复IVFlist物理block段、MAGIC完整两段（querytoken demand→单文档soft transport/readout）及Ch75/76/77开篇/相关完整收尾交接。它们都不承载本次‘查询分布的k′NN-over-clusters CE同时训练queryprobe，并把固定databasevector硬归属作有quota的独立离散assignment变量’；MAGIC的soft槽位平衡且硬readout不保等大不是硬dbpartitionquota。真实差额拟一短段接KScaNN marker后→邻接ID压缩段前，讲明mQ候选cap/不含probe成本、构建queryNN/重分区费和同query分布支持，不采用sign未闭exactrecipe/monotone guarantee。待root必要与actualowner独核确认后全稿PRE，未写位/未I，不为此读全ANN章/全部proof。

## 13245 / 13394 — 本次真实SAVE与root R35 actualPOST

两份完整拟稿及完整双肩见既有SUP_BOOKS_DRAFT第二轮段。root R34逐字PRE并授窄位，实际正文按13245查询时caption/部位生成延迟句与13394`reference/行为策略的序列对数概率比组成的目标`两项批准修订保存；作者完整读回新增正文/完整双肩/唯一末注。root R35再次逐字核磁盘与限定diff，通过两项actualPOST并释放窄位。13245在Ch26 L398–399及唯一note（当前L5343），13394在Ch31 L676–677及唯一note（当前L2373）；各一正文marker/一末注、不改肩部。两项可计真实I，其他标准层不重读。原‘待独核/未PRE’保留为当时证据状态，不代表当前未落实。

## Kimi K3 — 标准必要与Only经root R18通过

本日原件`SUP_RAW_KIMI_K3_20261114.json`；实际采用域为Intro、An Open 3T-Class Model、Architecture and Infrastructure及Availability的发布边界，root R2已直接读核心。本次只复核这些架构/接口公开事实，不采用coding案例、完整benchmark或price/2.5×作可比效率结论。官方目录exact href/Jul16日期已通过。

厂商披露2.8T、KDA与AttnRes、Stable LatentMoE实际激活16/896专家；Quantile Balancing按router-score quantile分配、Per-Head Muon按head优化、SiTU/Gated MLA为组成说明，不据命名推断公式或已独立隔离收益。SFT起QAT使用MXFP4 weights/MXFP8 activations；expert-parallel训练披露static shapes/critical path无host同步。64+accelerator supernode是厂商部署推荐，不是最小正确运行合同或普遍吞吐保证。KDA prefix cache被声明已贡献vLLM、将随模型发布，权重承诺Jul27前、细节随technical report，当前公告不是代码/完整report已验收；也不等将来材料阻塞本次VersionFact。

评分保持2+2+1=5。Books仅报告拟议：采用的是这次架构/精度/EP/cache发布边界的具名组合与可用性，而非由本公告已证明的可迁移机制或新效率定律；不为VersionFact强造Books gap，不写Books。未核实现、完整量化兼容矩阵或复现实测；当前支持/反侧足，停止。

## 13731 — 目标v1当前PDF/HTML关系及标准必要本人结论（待独核）

`https://arxiv.org/pdf/2607.13731v1` 本次直接200下载，原件[`SUP_RAW_PDF_13731v1_20261114.pdf`](https://arxiv.org/pdf/2607.13731v1)，29页，SHA256 `f36ef1e0018bca39989690b0c5954c92d5ada271656719b222e38f6de494b8e1`；首页title/完整AB与此前目标v1 ABS相合，页脚2607.13731v1/15Jul2026。实际只读首页、p5–11核心§4.2–4.4/§5/§6及E配置入口，不全附录/证明。此前把closed-gate/postnorm/injectivity文字称“后来污染”只是按摘要差异撤采用，并无历史正文差分证据：当前精确v1 PDF p8已明说injectivity condition does not hold，p11也已写归一化丢norm与pre-norm建议，和当前HTML相合。纠正该认识，不继续断言这些句后来才加入；精确URL/watermark/旧AB与R20公告组合支持当前可核身份，不冒称全球历史逐字重建。

机制：静态Dual goal向量读state/goal独立投影pseudo-tokens，以归一化difference bias加cross-attention；16/8/4三尺度及小sigmoid gate残差，后接postnorm/FFN再fusion。Untied投影本身不证明token语义对齐，difference相对max只给局部差别、非真实物体未完成量。小gate不令postnorm成为identity；Th4.3需要的normalization injectivity实际不满足，Th4.5均匀B前提亦不能由小gate直接推出。仅不采用这些保证，不审全D或以证明问题掩盖经验结果。

OGBench13 state/7visual，GCIVL+Dual，8/4seeds mean/std，baseline来自Park2026各自tuned设置，DAGR单固定配置不等同费全面隔离。AntMaze-Large28→82与Humanoid3→62只所测导航；Cube-Double60→35、Scene72→59、Visual-CubeSingle58→44保反退。§5.3/.4直接给w/o difference84.4不低full82.5，w/o gate59.3、FFN57.7；+CA视觉CubeSingle80高于DGCA44，故只支持gated/state-conditioned refinement局部有效，不把方法名bias或规范化机制批准为唯一增益因果。Baseencoder已丢信息时postencoder无法恢复，VisualPuzzle0不认证普遍规划失败。新增三尺度投影/attention、训练与部署驻留/独立回归均计费；HW/precision与完整时延Not Disclosed，不采用净降本。评分2+1+2=5保留；拟Only：有具体负消融和局部替代，但不改变长期通用goal表示/安全保证，不强造Books差额，零写。支持/关键反侧已足，交root。

## 13749 — 标准必要本人结论（待独核）

当前精确v1原件`SUP_RAW_HTML_13749_20261114.json`；实际§2/3代数定义、Th1–3/Prop1/Cor1与§4.1–4.5主实验/§6限制，不读全其他proof。两层complex homogeneous z^k、fixed roots-of-unity、oddprime p且k<p：binomial展开落在k+1个Fourier characters，H≥k+1可用Vandermonde实现全部该span，故population exact-representability存在width-independent边界。Learned两张scalar complex embedding时输出p×p矩阵rank≤k+1，ab目标DFT rank p给population MSE残差1−(k+1)/p。MathML alttext明示DFT singular value **sqrt(p)**，不是纯文本丢根号后的p，不记算术错误。

不采用Th3的无条件有限训练下界：对每fixed-g有界与concentration不能直接跳到无界g整体uniform，restriction injective不自行提供常数；learned-encoding矩阵rank≤k+1也不等function class dimension k+1，不能把同式uniform bound直接搬过来。Population不能exact表示不证明任意有限训练不能memorise，MSE正下界不推出分类必chance。保代数可表示边界，不为拒绝该过宽经验推广审全证明/新实验。

p97/H128、degree2–6、39tasks/3seeds585runs，40%pairs/fullbatchAdamW lr1e−3/wd1e−2；作者584/585相合，k6例外需更长8000steps+clip。ReLU对照onehot、width256、CE/wd1/8000与原MSE不同，bottleneck24runs只局部谱，不是单变量一般grokking因果。§4.5先称38任务所有seed inst，后明列186/177 of190 cells及6clean grok/边缘例外，不能采零gap定律；best-so-far曲线也不替raw训练轨迹。HW/precision/完整预算Not Disclosed。评分2+2+2=6不改，拟Only：可复用的是这个严格monomial/encoding的局部可表示障碍与有限实验，不授Transformer或一般capacity/optimization定律，未确认长期owner差额，零Books；必要支持/反侧足停止。

## 13770 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13770_20261114.json`，实际§4算法、§5overview/必要PE接口/完整dispatcher、§6设置、§7.1–7.4质量/成本/关键消融；未审全部PE modes/图像像素/§7.5–7.6或源码复现。8bit fixedpoint channelgroup按固定t/x/y方向比较邻token，5/3 MSB一致触发whole/partial product reuse；attention Q/K及V有spatiotemporal相关，P不按此判断，MLP仅activation window。Partial reuse是近似不是lossless，原文h与剩余4bit口径不能补成完整硬件正确性证明。4×4 PE额外寄存器/mux保存partial sums；dispatcher64×16bit patterns选四pivot/minHamming分组、满队转次优、matcher配可合并输入，实际改计算/数据消费而非只省FLOPs。

128×128 arrays×4×4PE/1GHz/96MB doublebuffer，16nm RTL综合/布线与cycle simulator，PrimeTimePX/DDR5模型；并非流片整机实测。GPU A100/H100作者实测与自定义ASIC模拟不同平台，其他accelerator同512×512PE/1GHz/8bit仿真比较只此配置。四vDiT默认5s480×540，VBench950prompts/16aspects与对baseline PSNR/SSIM/LPIPS，Turbo4steps；作者5.2–6.6× A100/14.8–18.4× energy不能作现有GPU软件普遍收益。Oracle85%operation reduction实际约60%，固定direction与tilegranularity付出；dispatcher局部1.2×/9% energy，PEutil69.4→85.2不等全RAG/服务SLO。AdapTiV能耗仍可更低但质量差，不能泛称所有指标皆胜；低bits复用质量下降、fastmotion reuse少、buffer不足外存费、全token仍驻留与offchip访问均保。未给原GPU统一precision/完整sampling/batch协议处Not Disclosed，不由VBench均值证明全部内容无损。全部离线阈值/量化适配、比较/调度/缓存/DRAM与质量回归付费；不能由不适合GPU kernel论证“所有GPU实现都无价值”。评分2+2+2=6保留，拟Only：具体approximate reuse/dispatcher共设计的局部quality-cost设计，不是已验证生产部署或新普遍硬件保证，未确认长期Books差额，零写；支持与关键反侧够止。

## 13805 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13805_20261114.json`；本人实际§2完整方法/§3设置主表与intra-v-full、shift/linear/consistency反侧和§4。SimCSE captions离线KMeans K4给每image-textpair一个cluster；intra仍cyclic pair consistency、inter改为样本与别cluster批内mean prototypes的对称相似性约束，globalInfoNCE negatives不分池。信息不对称的动机成立不使text语义聚类成为groundtruth aspect，miscellaneous cluster本来混杂，单caption/硬分组可遗漏同图多aspect；tSNE与例子不认证一一语义分责。Consistency score只image-kNN标签与textzero-shot agreement，不是两者独立都正确。

CC3M/RN50+textTransformer fromscratch64ep，CLIP/CyCLIP也64ep；2A800/b128，precision/重复seed/CI及全训练墙钟Not Disclosed，LMS从其三variant均值不当精确重跑。λ1=.25、λ2三值在所示评价表现选择.25，不算独立heldout泛化保证。有限zero-shot Top1改善保；线性CIFAR10 76.61低CLIP77.76、ImageNet36.81低CyCLIP36.94；full比intra GTSRB65.86低68.8，CIFAR100Top3/5回退，consistency CIFAR10部分低CyCLIP。不能采所有任务更好/inter总有益；较大λ2=.5 ImageNetSketch更差也保。全部SimCSE全库编码/聚类/存cluster标签、batch正则/训练/调参与有标签linearhead费计，线性复杂度不证明LAION规模实测可行；不采用净降本或RAG语义正确性。2+1+2=5保留，拟Only：具体对称约束粒度局部替代及反侧，尚不改变通用表示/生产合同，不强造Books差额、零写，支持与关键反侧足停止。

## 13818 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13818_20261114.json`，实际III/IV完整机制含PPO/表I–II与V设置/主评/决策/成本。冻结lowlevel VLA，highlevel每5step用20step proprio/action/local-global quality选Execute/Retry/Repair/Reset。Local movement/command和smoothness是代理非任务正确；global每task50成功轨迹按t/T10bins k5近邻，T/progress对应依赖既定max-length/任务配置，不擅造未知完成时刻的在线oracle。Retry15/Repair30历史最佳q只是OSC驱EE、gripperopen，不回滚物体/已执行世界；Repair实际用MuJoCo5N force阈值，actor不见privilegedstate不等部署完全无额外信号，critic训练明确privileged。History排除recovery片段也有选择，不视为完整beliefstate。

LIBERO四suite/四frozen policy，每task最多1M highlevel decisions，PPOlr1e−4/clip.2/γ.99；Reset计fail保，随机disturbance每episode一次5steps U(−3,3)，并非任意真实外部扰动安全。Nominal OpenVLA Long54→74.5与disturbed33.4→67.6仅该模拟协议；π0Goal96.8→96.2、π0.5Spatial97.4→96.6/Goal98→97.4小退，拒“强baseline全不退”。Trainingcurves3seeds95%CI不自行覆盖所有主表人群/独立重复；q变化按event条件/人工降级类选择，不是randomized recovery因果。成本只每baseline/subset50成功轨迹的episode长度+5–15%，失败/Reset与建reference/高层PPO开销未涵盖，不能推全生命周期净省。HW/precision/完整主表rollout人口Not Disclosed，无实机验证。2+1+2=5保留，拟Only：固定policy上可训练执行模式的受限模拟证据，不能批准物理rollback、普遍纠错/安全或SLO；未确认长期owner差额，零Books写，必要支持/关键反侧够止。

## 13841 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13841_20261114.json`，实际§3/§4通用方法与2D/CIFAR评价、具名C3积分条件及E5–7训练/采样/硬件；不审B全diffusion延伸/全proof/F所有solver或将weather/finance应用引回主线。Clock独立于Gaussian base/data采样，形成X0=L(T)G后X0不再独立clock；fixed-T conditional Gaussian与affinepath target让L2 projection可在每条clock条件下成立，再对clock mixture产生Gaussian/α-stable/Student-t source。Straightline target没有显式clock，但samplinglaw/posterior optimum有；截断logsignature为小维conditioning不是完整路径的无损表示。Theorem3.2 namedlaw只clock-independent schedule/area-covariance，任意signature-dependent schedule不能沿用精确taillaw。

C3确实另要求conditional model/target平方可积、outer risk/Ct可积以及交换求导条件。Fixed-clock Gaussian不自动保证heavy-tail outer平均有限；不采“所有无限方差情形已有有限全局目标/稳定训练保证”，conditional identity在实际条件内与经验结果可分离。有限logsignature下模型优化的是压缩信息条件接口，不能直接等完整path optimum；m1有效/m2不持续改善也不认证全路径必要。无需全证明修复。

2D9mode、CIFAR10-LT32²/imbalance.01，三seed；CIFAR同backbone/固定2000ep、b100/AdamW2e−4/EMA.9999/clip1，NFE20/100/500，最终EMA并非任意bestcheckpoint。作者FID对training split不是heldout/balanced rareclass正确率，尾参数与clockfamily扫同评价需保选择费，FID下降不直接证明tailmode全部coverage；DLPM500NFEs14.91优于HTFM对应15.04反侧保，低NFE局部优势不授普遍胜出。m1显著优m0但m2若干更差。L40S48G/A10080G混合、CIFAR最多8L40S，precision/wallclock/总GPUh未披；无额外solverstep不等clock/logsignature/选择全费0。2+2+2=6保留，拟Only：统一scale-mixture/conditional FM的受限source-law替代与局部质量/采样取舍，不采用未满足条件的全局稳定性或扩Science应用，未确认长期owner差额、零Books；支持与关键反侧足停止。

## 13854 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13854_20261114.json`，本人实际§3完整与§4主设置/主表/消融/演化分析，不追所有supplementary案例/技能或Science应用。先SFT再1epRL初始化库，次epochskill-conditioned优化：235B MLLM把成功轨迹提炼为condition-action-expected-effect executiontuple及bottleneck-workflow摘要；text embedding阈值merge/add、capacity按频次/经验成功率prune；actor先workflowtopK再据bottleneck取executionskill，周期用top-relative-advantage成功轨迹更新。这是训练期policy+外置library共同变化，不是仅testtime存轨迹，也不是student已把技能全内化。Effect只是teacher摘要非验证oracle，semantic merge可丢局部前提，retrieval-conditioned成功率受policy/选择影响，不认证skill因果效用；高advantage筛选也不自行保证多样性。

Qwen3VL4/8B，CodeVisionSFT~5K/2ep，RL34795经tool筛选去重/费用筛至~12K、lr1e−6/b64/8rollout；distillerQwen235B+textembedding3small是额外能力/服务，不称self-only。Reward只successful rollout扣.05×calls，与baseline实际探索/训练/上下文费同变；§4细节未给完整HW/precision/seedCI/库capacity/更新周期/独立持出调参，记Not Disclosed而不为可选recipe设硬阻塞。TIRBench8B32vsGRPO27.7/calls4.83vs5.13只局部；SR子类28低GRPO30、WS6低RLOO7，不能说所有切片胜。FrozenSkills28.9低full32支持更新组合有用但不唯一分离teacher更新/样本/context/额外预算，alwayspenaltycalls3.96低但acc26.1保质量代价。测试仍保skill retrieval，calls不含bottleneck生成/两层检索/distill/merge及训练全部费，快收敛不等同端到端净降本。2+2+2=6保留，拟Only：特定多模态tool任务上的hierarchy+policy/library更新局部取舍与消融，不把外置摘要变成可靠长期技能或普遍co-evolution定律，未确认长期Books差额，零写；必要支持/反侧足停止。

## 13884 — 标准必要本人结论（待独核）

当前精确v1`SUP_RAW_HTML_13884_20261114.json`，本人实际§4完整graph/insight/retrieval、§5 ALFWorld设置/主表/ablation/单次预算及具名C鲁棒性段；ScienceWorld仅识别其属于暂缓应用，不采用领域指标或扩读。Train每task一次探索+已知成功expert轨迹，动作type/object/receptacle复用node、normalized observation为edge，invalid-action并行；FGWsoft matching再linearassignment，common subgraph与editpath经LLM摘要成node/相邻taskedge insights，test querytopK+邻边topT仅一次执行。原tuple/观测归一会合并历史上下文，label相同不等环境前提相同；expert额外监督不是自纠错零信息。

C把任意matching生成legal editpath进一步称correct/executable safe fallback，并不成立：图可变成expertgraph不等action顺序/物体状态真实可执行或适合新task，删除失败动作也不回滚世界；LLM摘要更无因果/正确性认证。采用的是结构化对比提示的局部数据，不采用普遍纠错/鲁棒保证；不因此扩全部B匹配proof或源码。

ALFWorld3321train/140seen/134unseen，memoryproducerDeepSeekV3.2探索/V4flash构库，consumerQwen3-4B-instruct2507-q8与DSV4flash。Qwen53.57/60.45、DS96.43/97.76只作者单次该split，node-only DS91.43/95.52显示边的局部额外差额但无no-graph同teacher/同promptlength/同expert预算对照；五次reflection基线不是同attempt信息/费。topK/全部边与§4 topT口径需限定，不补完整部署recipe；seedCI/硬件/完整prompt/API版本和生命周期墙钟Not Disclosed。唯一时间图是ScienceWorld不采用，不借其证明通用净速；全部expert制备、graph matching/全pair邻边、LLM insights与embedding/retrieval/prompt费计，singleattempt不是成功保证。2+1+2=5保留，拟Only：有限ALFWorld上failure-v-expert graph摘要的局部替代，未验证precondition/真实action纠错长期机制，零Books，不泛NC，支持/关键反侧足停止。

## 13898 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13898_20261114.json`，本人实际III各基线characterization、IV方法/设计迭代/表与Vcase，不审全部RTL/部署模型或复现。现Agilex5/Quartus25.3/A5EC065的32-elementdot/fp32output基线先deep pipeline软逻辑再比packedDSP/fp16/tensormode，tensor仅E2M1/E2M3因其余exponent对齐超8bit。拟修改DSP接nativeMXFP、significand乘/按elementexponent barrelshift+宽CSA，与引脚预算/arith density/转换开销共同设计；E4M3/E5M2的37/67bit对齐宽度抬面积。推荐iteration4支持4/6/E4M3但无E5M2，E5M2需要另较大variant，V中iteration2/3.3称谓也不并成推荐款完整coverage。

修改块是简化tensor-mode RTL的ASAP7综合/PnR+COFFE接口估计，不是Agilex新silicon测量；全systolic用pin-compatible现DSP作Quartus routing stand-in，内部modified行为另RTL模拟，不能把placement结果称modified silicon实测。IV-E dot10→8明确not fully backwardcompatible，与结论retainingbackwardcompatibility相冲突；只采用pin/no更多I/O及若干模式可stitch，不签全mode二进制/算术兼容。1.8%全die基于Arria10约DSP占5%×tile36%的迁移估计，非现die实测/普遍面积上界；峰TFLOPS假设填满无frequency降，case虽约400MHz/90%DSP仍没完整LLM数据搬运/端到端质量能耗。

表V各格式5.9/3.6/2.5×与case15.3/10.5/9.1×属不同population/更大E5M2variant，不能拼成同推荐款净speedup。Inputformats不支持Infinity/NaN、k32累加/rounding与真实模型校准质量未闭，不据fp32输出证明数值全等。全部scale/softlogic转换、引脚路由、buffer/memory/配置迁移与质量回归付费。2+2+2=6保留，拟Only：某DSP microarchitecture的format-area-density局部提案及工具估算，不改现部署兼容或LLM净性能承诺，零Books；必要支持/关键反侧足停止。

## 13918 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13918_20261114.json`，本人实际§2–6显式模型/命题前提/推导与synthetic、§8限制，不全Aproof/代码或恢复真实harness日志。r_k定义仅all-accept survivor posterior；α是generator自身错输出上的latent falseaccept、β是真输出latent trueaccept，条件iid Bernoulli假设压缩共享结构。仅有限exchangeability不保证任意无限deFinetti表示，异构family也非同scalarlatent模型。β≡1时Bayes r=p0/(p0+(1−p0)Eα^k)，moment logconvex给logodds concave；regularvarying near1 density+无atom才给polynomial，atomat1才给blindspotceiling，不从任意ρ>0推该tail或有正ceiling。

两侧一般式logodds=l0+logEβ^k−logEα^k与Beta tail两侧竞争可保在前提内。§8/§2把retry解释成false rejection只损吞吐并自动恢复one-sided picture不成立：若每次仍从同population重生，emit precision依旧p0Eβ^k/[p0Eβ^k+(1−p0)Eα^k]，不能去掉β。仅采用显式β1分支及正确两侧条件公式，不把其口头retry推广签给真实harness；吞吐/有限重试成本另算，不为该可分离问题扩全proof。

R verdicts识别前R个moments；R2可一致估低阶ρ而非unbiasedρ/完整G或deepcurve/atom，same mean/variance不唯一决定tail。§5 cheapρ小就买gates的处方不采，有限N/R边界分辨率与groundtruth原生成错误population必需；synthetic N4000/固定seeds Beta/atom数据验证公式/估计，不是实际LLM“98%”效果。R50区分1-v-.97是指定两world例，不认证任何分布非参数唯一恢复。HW/模型precision对形式推导不适用，真实日志/全gate/retry/标注费与QoS尚未实测；可选repo不阻塞这些条件数学。2+2+2=6保留，拟Only：有限标量理想模型的survivorship与moment-identification约束，不批准现实harness可靠性/安全、任意decorrelation或cost-optimal gatecount，未确认长期owner差额、零Books。支持/关键反侧足停止。

## 13920 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13920_20261114.json`，本人实际§3方法/metrics、§4/5主设置/结果/Limitations、A1人核、B1评分权重、E1judge及F1无searchbaseline；不审全生成prompt/所有trace/Science用agent训练D3或医学领域。每searchcall动态Gemma4-31B造1document，实验按T外观可信/R相关/F事实各单轴0/50/100%、另两轴100，7scenarios；F1用gold supportgrounding，F0严重错误但不强制一致假claim，R0换无关问题。Expected label非实际质量oracle，50doc/100annotations/3annotators factual85.5%、κ.64且原F1有错误；URL/style可信不等事实资格，不能把三轴product当现实证据可靠性概率。

12systems×2QA×200questions×7=33600traces，100toolcallcap；HotpotQA无search19–69%可答而BrowseCompPlus接近0–2%支持做directbaseline，不证明模型内部何条memory或BrowseComp绝无训练暴露。GPT4.1 gold-conditioned C/I/A判别，budget/missingtag另类别；没有人工验证全部judge，模型+harness/contextparser共同变化，DR-Tulu关闭thinkwrapper不等只删reasoning的因果对照。Source T减少时有模型更abstain/耗budget、R/F减少时更多错或tagfail只此单loop/top1实验，不能扩复杂multiagent/真实web混合污染、不能把答对等可靠证据使用。

RAS对低product条件的abstain与budgetexhaustion同给1−ρ，极端ρ0两者可满分，不是生产utility/safetycertificate；CoPRAS成本g+.25x+500calls是作者权重、非wallclock/真实price，改变budget/权重可改排名，保详细outcome不采用总榜。本次只用正文明确33600设计数，不虚构实际每run成功抓回/重复seedCI；syntheticgeneration/全部agent/judge/token/validation费计，HW/precision及完整重复人口未披。2+2+2=6保留，拟Only：具名singleloop检索压力试验揭示参数先验/输出失败口径的局部证据，不认证普遍grounding或现实可靠性合同；未确认长期Books差额，零写。支持/关键反侧足停止。

## 13926 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13926_20261114.json`，本人实际II完整机制与III/IV设置/主评/ablation，不审所有视觉case或扩道路安全验证。InternVL3-2B稀疏6层semantic/actionqueries+ego history与直接ViT9patch×64visualqueries两stream，辅助map/agent heads提供额外监督，再semantic/ego attention→spatial attention→8waypoint regression；BEV128×256从24×24token grid重排/upsample是learned预测，不是摄像机之外新增深度真值。Aux loss/softattention/smoothnesspenalty不强制collisionfree或真实physicalfeasibility，原文“rigorous/guaranteeing/strictly”宽保证不采。

三阶段ReCogDriveVQA SFT3ep、frozenbackbone+LoRA/heads4ep、冻结perception/intent训refinement4ep，不与II end-to-end总称混成每阶段全参数训练。4A100/AdamW1e−4/b16/LoRA8/16；map/agent标签、9crop/额外query、adapter及全SFT/回归费保，precision/真实时延/全训练GPUh与seedCI未披。作者NAVSIM navtest PDMS87.1，只按其离线/模拟指标口径记录，不由文中closed-loop用词授真实reactive安全；DiffusionDrive88.1仍较高，其他sensor/training/decoder不同不纯architecture同费比较。TableIII84.1→85.6→86.2→87.1同时改新增capacity/监督/训练，NC中间98.2→98.1，不能推纯AR词表量化必失败或cascaded一定优parallel（无该对照）。2+1+2=5保留，拟Only：所测semantic/spatial bypass与监督局部方案，不认证空间真值/普遍分工因果或道路安全，未确认长期owner差额、零Books，支持反侧足停止。

## 13931 — 标准必要本人层与实际owner比较（待独核/未授写位）

精确v1`SUP_RAW_HTML_13931_20261114.json`，本人实际§3完整、§4主设置/表1/3/4与局部诊断、§5及A1 math训练/阈值，不审医学D/全B-Ecase。输入PatchSwap只是candidate：28px token-aligned cells，默认η.6/replacement.75/dmin.25，empty sources有sameimage fallback，不保证visual统计/任务语义严格保持。Frozen更新内audit snapshot对clean/intervention各M4采样、answer reward scalar、parse+clean≥.75门，按实测rewarddrop分配soft sensitivity/invariance（默认阈值区间相接，非实际存在宽abstentionband）；同一种operator对不同pair可给不同目标。低drop既可能有效保义也可能oracle弱/两个view共同错，audit samplingnoise也非真实证据充分性，不能把routing当视觉因果或correctnesslabel。

固定原clean rollout/prefix，以trainablepolicy两view重评分，clean logprob stopgradient，exp(z)−z−1非负sampledtoken surrogate：非fullvocab精确KL，rollouts来自oldpolicy/有限tokens不授当前θ无偏KL估计或梯度保证。高drop推至min-divergencemargin，低drop约束maxmargin，base outcomeRL仍保cleanpolicy更新；aux作用于allcleanresponses，共享pairweight而非每条reasoning信用。

Qwen2.5VL3/7B×GRPO/DAPO/ViRL39K，bf16AdamW1e−6/wd.01/4GPU型号未披，G5/4096prompt/2048response；200stepuniform-sensitive warmup再100stepdualbranch，MMK12val/Avg@8，main9benchmacro。Match数据不等额外audit/pairedforcedforward同费，stagebatch也变；无独立trainseedCI。四配置overall增3.58–8.24只作者协议；Table4加inv仍有Geo3K34.26低warmup34.48、WeMath61.92低62.68；单operator/soft/warmup/双branch组合不能证任一机制普遍必需。Externalpartialaverage不作unifiedrank，benchmark阈值/η/dmin选择费、8auditrollout/pair、双viewteacherforce/内存和全部训练计，不采净速或生产视觉可靠性。

原6=2+2+2保留。实际读Ch33 L2203–2230完整OPD2→context-probes→CW-OPD→S-OPD两段：CW是teacher两world transition，S-OPD按teacher token drop选择contrast并按mask-v轻noise先定放大/收缩；正文已有“mask未认证任务毁坏/noise未认证保义”边界，但尚没有同一个candidate operator按**每pair实测answerrewarddrop**在sensitivity/invariance间分责并以clean stopgrad response条件消费者落实的具体接口。Ch29 task-insensitivity是人工确需不同actionpairs/relativeNLL，不同该imagepair观测分责。潜真实差额只这一分责而非一般dualview/增加KL。建议先交root确认是否需一短段；未PRE/写位/未I，不把“能映射Ch33”当采用资格，也不为此扩全医评/全prompt或证明。必要域支持/关键反侧已足。

## 13935 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13935_20261114.json`；本人实际§2.4 lifted FAD对象/fibre、完整2.4.1 expected-gradient、§3.1 source语法/§3.5变换、§4.2 correctness作用域、§5.2变换example接口、§6其他effects与H4具名非discrete限制开头；不称全S2/3或附录证明已读，不为形式研究要求硬件benchmark。有限atomic支持携带atom位置cotangent与logweight cotangent，pushforward合并atom时按relative mass回传；expectedvalue分解成explicit θ、movingatom、score三项，不把它宣传成新创REINFORCE本身。CHAD把welltyped term译为primal+linear pullback，categorical/return/bind/handler规则与chosen algebra lifts共同维持语义，formal正确性不是现autograd系统已验证或编译器实装。

Th4.1覆盖给定builtins/逻辑关系中可微的real^n→real^m welltyped source程序，finitepositive logweight/局部collisionfree表示限定显式分解；没有连续采样/任意变化support/采样单trace“自动无偏”的保证。离散branchindex有zerofibre，continuous operation inputs可有cotangent不等任意continuous operationoutputs；H4明确genuineoutput非零fibre可能破坏setlevel纤维对应。选定handler语义与数学期望不等实际effectful runtime所有异常/I/O可直接微分，不能将量化语言定理授给任意训练程序。有限支持全枚举/树展开、primal/pullback与logweight驻留仍可能随组合分支增长，文中没有运行复杂度/内存/大模型加速实证；数学符号正确不等数值浮点稳定或部署可行。硬件/precision对形式命题不适用，实际实现/bench Not Disclosed，未复现。

评分2+2+2=6保留，拟Only：这是有意义的有限概率/effect语义边界和reverse-AD构造，不是目前长期训练框架的全域correctness/性能证书；现阶段仅报告其形式fragment与采用前提，不以通用chainrule/AD老原则强造Books差额，零写。必要mechanism/正确性适用域与关键反侧足停止，不审A–H全证明/所有推导。

## 13960 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13960_20261114.json`，本人实际§3机制/训练/加速与§4realrobot/关键MoT和mixedtraining及search设置，不扩全部工业case/AutoResearch项目。沿原GigaWorld action-centered mask（action不能读futurevisual、futurevisual可读action）分visualexpert3072/FFN14336与更小actionexpert1024/4096，各自crossattn/FFN、共享multimodalselfattn；WanVAE/umT5与priorworldweights，actionexpert由leading-submatrix初始化。Actiononly省futuretokens是继承原mask的部署接口，新增小expert/mixedAC-WM训练须分开，不重算成熟mask或将“世界预测”当action因果/physics真值。2K小时robotpretrain+>10K小时worldinit、内部target数据与混合监督共同作用，不是只改架构的等数据/等费对照。

真实AgileXPiPER6DoF每指令/长任务10trial；textfollowing四stage各.25，.85是gradedmean非85%完整成功，三longhorizonbinaryavg.77不同口径不可合并。Navigation/语言物体组合只有局部人口/无trainseedCI，baseline数据/动作chunk/solver/quantization与图编译未完全同合同。A100189ms/4090110ms、C++140/85是特定stack，π0.5 4090也是110；额外C++不与baseline原栈当纯MoT速度因果。缓存只当currentobs/state/language/context保持、同decode身份内复用，不批准跨新观察/控制tick陈旧KV；无代码实核或precision/完整采样长度/端到端sensor→action尾延迟披露。AutoResearch930episodes中300train/30val、1Kpilot lr/batch选择后30Kvalbest，为选择费不是独立质量oracle；actionMSE不等真实SR，全部预训练/试跑/模型驻留/视频监督/compile和runtime回归费计。2+2+2=6保留，拟Only：所测mixedtraining/MoT action-only局部质量成本取舍，不改变世界状态或生产控制安全承诺，未确认长期owner差额、零Books；必要支持/反侧足停止。

## 13967 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13967_20261114.json`，本人实际§2/3方法/公平域/设置、§4/5主表/paired与Sx1限制；不扩全每celltrace或历史adapter。共同θ0上languagecontinuedPT与English256label task各LoRA16 Δ=BA，先materialize dense再按add/50unlabelledprobe activation-shift权重/sparse20%/TIES trim-signmerge比较，固定相同delta使rule对照有意义；不是新创TIES或证明每coordinate帮助两axis，signconflict含义只是作者解释。Activation heuristic并非activationmatch优化，空shift分母等未闭不补成生产recipe；密集merge后同参数量不等构建/全部adaptation费0。

XLMRbase CLS/NER/QA与mT5baseSUM、3–4语言/253–987test，A10040G/L40S/AdamW5e−5/b16/seq256or512，precision/整体GPUh未披。Encoder多3seed/act2；SUMsparse/TIES3但task/add1，test10K pairedbootstrap非独立训练重复，pooledlanguage-seed std不等单项CI。TIES SUM3/4胜但Yoruba task18.91高17.84；QA总+2.32与shared-seed+1.20不同人口，不取混；14/31alignedwins/平均+0.99不支持uniformrule胜。Sparse ECE13.81→8.86但F1 52.90→52.32/Acc64.51→64.17，不写严格Pareto支配或已证明统计等价；NERrecall升/precision降，保F1微退。No fullFT/LoRA/ContinuePT+LoRA/MADX同费control不能推merge优于适配，human摘要/7B+/非LoRA未测。全部双delta训练、dense驻留/merge、probes/selection/独立质量校准回归计费，稀疏mask不等参数真实压缩部署。2+1+2=5保留，拟Only：固定两delta的受限跨axis规则质量/校准取舍与negative，不改变一般低资源训练/迁移最优设计，未确认长期owner差额、零Books；支持与关键反侧足停止。

## 13978 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_13978_20261114.json`；本人实际3.1–3.3完整atomicpipeline/planner/completion与4.1–4.4设置/主表/直接消融，不扩4.5全case/舞蹈历史或genericVLA类比。I3D帧相似矩阵+时间坐标聚类/短segmentmerge，TMR motion-text embeddings全库KMeans100/中心点保留，再genre/强VLM caption与LLM regroup ~7.3subtypes。类是采样/encoder/teacher共同提出的可解释原型，不是真正atomic因子或已证完整动作边界；wholeAIST++ clustering与监督库是否严格train-only未明确，不把testunseen泛化当已验无泄漏。

全曲conditioned discrete diffusion安排每frame symbol/transition，majority/min-duration postprocess；durationnearest实例retrieval/时缩生成coarsemotion，再continuous diffusion加maskednoise重创atomic与transitionloss补间。数学Cat实际categorical采样不因原文写concatenating就认拼接正确recipe，maskednoise/训练teacherforced标签与部署predicted误差要分开。Generatedvariation不能证明没copy/没memorise或physicsfeasible，FID/embeddingR/BAS也非动作安全或人类编舞质量oracle。

AIST++1408seq/5.2h/10genre/30subjects，两module8layer/8head/d512/FF1024/drop.1/AdamW2e−4/wd.01/clip1。原文未披清batch/epoch/采样steps/硬件precision/seedCI与独立split，记Not Disclosed不补。主表25.26/9.03/FID相对EDGE42.16/22.12只此feature评价，GT自身FID17.1/10.6非零提示有限样本/估计偏差，不能把生成geometryFID9.03低GT10.6解释胜真值。Flexible比fixed FID25.26/9.03较24.13/8.44更差、R26.6低27.2，换取diversity/BAS；durationnearest不如singlecandidateR28.9，groundtruthlabels也有BAS反侧，不采全指标优/plan完美。全部视频pose/teacher描述、O(T²)frame相似/全库cluster、数据库与retrieval、两段diffusion和评价选参费计。2+1+2=5保留，拟Only：symbolic planning→retrieved coarse motion/transition completion的局部表示与质量/多样性取舍，未证明普遍primitive/生成物理保证，未确认长期Books差额、零写。必要支持/关键反侧够止。

## 14005 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_14005_20261114.json`，本人实际§3/4核心sharedDiT/条件/streaming，§5per-caseLoRA、§6接口、§8judge与§9.1/9.2具名局部评价；不审全部工业案例/所有训练数据或实现复现。Scene/sensor/ego/map/object（bbox/class/SigLIPv2crop/umT5text）tokens进crossattn，另每5layer跨重叠视角/共享VAE range-map；range裁[0,100]m并resize/VAE压缩，不是精确LiDAR物理仿真。Wan2.1bidirectional中训→TF→4stepcausalODEinit→selfhistory/asymmetricDMD（critic5:1、10%superviseddenoise）→600frameiterative训练；继承成熟streaming/DMD不当新定理，critic误差/teacher偏差仍可积累。

Latentcontextrefresh把last-frame再次输入nextnoisychunk，其KV受当前noise影响必须重算，不能把此context与普通fixedhistoryKV混用；sensorparallel仅在crossview层通信、VAE异步/传感器并行有吞吐-通信/同步费。四步/滚窗不保证任意长度stableworldstate；60s两条可视例非全worstcase长期稳定/physicalcausal证据。八A100上6camera+1LiDAR的denoiser为1024×567 .7FPS/424×800 2.3/224×400 7，视频展示10FPS是输出时间标尺非生成realtime；完整VAE/communication/p99/precision未全披，不采生产SLO。

§8未明确给出judge具体snapshot/人类一致性，记Not Disclosed；§7命名Qwen3-VL是auto-tagging角色，不冒认judge型号；Yesfrequency、bboxprojection只>100px crop选样与appearance/identity检测，不认证3D几何、遮挡小目标、物理worldstate或groundtruth upperbound。Table3真实oracle也仅76.7weather/74.6clarity等不是数学上界；MagicDrivebaseline缺objectimage/text输入，对比62.7v13.4visualfidelity非同信息purearchitecturecausal。§9.1bidirectionalteacher10s FID34.8/FVD288.7不等streamingstudent指标。FewcaseLoRA50/50rare/common/几百iter与500synthetic+50Kreal在99annotatedbox truckrecall1→69.7/regularmAP66.7→66.8只该case，不能推普遍longtail/安全；全部rareclip制备、teacher/critic/长期训练、judge与生成/下游验证费保。2+2+2=6保留，拟Only：多条件/multiview与受限causalstreaming集成、具名接口费用和局部评价，不将VLMjudge或视频外观转成物理真值，未确认长期owner差额、零Books，支持/关键反侧足停止。

## 14018 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_14018_20261114.json`，本人实际§2/3、§4主体（分段读）、§5mean-spike核心前半、§6与§9直接scope，不全B–D证明/所有trainingcurve。残差Jacobian有序积与按branchpath次数展开，scale β α^M在homogeneous初始化条件下控制局部relative contribution；effrank spectralentropy/stablerank是谱集中度，不等代数rank或gradient范数。Pre/outputnorm不重置residualstream与postrescale对branch-to-skip随深度关系只在其随机初始化/输入假设内，detachedrescale仍collapse的对照支持“不是projection唯一原因”，不能说norm从不删代数方向或所有PostNorm都不可训练。I+βJ也可能cancel，skip不构成任意weights的rank保证。

MathML直接核β=1/sqrt(L)、β α^M sqrt(L)、perdepth1/sqrt(ℓ)，不是抽取丢根号后的1/L。sqrt(L) contour是heuristic/有限sweep，不由path数量直接证明rankcurve/训练后LLM普适规律。One-matrix uncenteredactivation跨层all-onesmean→spike，two-matrix随机旋转decorrelate只初始化；sample probes有限/mean rank不等信息或semanticquality。ReLU/abs masking survival可给高维Gaussian谱近似/threshold；GELU/SiLU p=Eσ'²只是energyweight，几乎处处非零不是真survival，1/p不是其真实代数fullrank门槛。TrainedGPT2bulk近Haar只部分测量，不证明完整freeindependence或特异方向无关。

主要d256/randomGaussian、rankcell单sample、部分8/40seeds；CIFAR-10每LRcell1network并按test最好选LR，只有coarsetrainability关联，不独立识别rank→composition或泛LM任务因果；§9也承认深组合可由相邻协作逐步形成。Higher effrank不一定highergeneralization、mildrankloss可能regularize；不采用全架构depthscaling处方。硬件/precision/完整训练费Not Disclosed，宽FFN/第二矩阵/所有sweep与光谱计算/质量回归付费。2+2+2=6保留，拟Only：特定FFN初始化的谱机制/有限反例，不批准一般Transformerrank/能力或替当前长期norm设计承诺；未确认owner差额、零Books，支持/关键反侧足停止。

## 14051 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_14051_20261114.json`，本人实际§3/4/5.2/6/7/Limitations与B3默认预算，只研究时间RAG评价不扩金融应用/投资建议。PublicReddit25monthly2024Jan–2026Jan/20subreddits，18.3M filtered文档；immutable保存与每SQL toolcreated_at<t0约束返回行，月HNSW+byid共同cutoff，不认证capture时原文从未晚edit或engagementfloor未用未来反馈。Monthly ANNtop20merge不是exact全库近邻；不把这些实现描述当已核代码/历史artifact。冻结检索不约束parametricfutureknowledge，prompt“只用t0可知”不能清除参数污染；9models pre-window陈述不等逐checkpointtrainingcutoff与事件时间已完整审计，后续newmodel在同老archive测试也不自动免未来知识。

7913market/3427resolved先用已知resolvedside coverageprobe/Qwen32B每side5queries筛strong再balance216(106/110)，不是全市场/全主题代表或无outcome selection。Retrievalagent自生成证据分S/W/N并逐runbin变，不是预先随机处理组；topic“hype因果”只是trace解释不是严格干预。9model×2pipeline/5consistencyruns；3round、6seedqueries+4–6followups/top20，confidence.7早停/最多20post及authorhistory。零样本4096tokens与agent多stage3200final/repair等额外预算、thinking各模型默认、scaffold/contexts不同，不推纯信息因果/同费模型能力排序。最多3/216parsefail不能自动保证内容无truncation。

Qwen8B accuracy55.8→64.7/Qwen32B Brier.234→.179只所选人口；R1accuracy/Brier俱退，Llama8Baccuracy降而Brier改善保。Brier合正确性/置信度误差，下降不单独证明calibration改善/全部risk更低；5consistency std非跨trainingseed或全marketCI。Archive末Jan31使medianclosegap23d，偏近期窗口不推长期forecast可靠性。全部embedding/index/capture、coverageprobe、researchloop/多次forecasts/parse/judge与回归费计，HW/precision/GPUh/完整onlineSLO未披。2+2+2=6保留，拟Only：固定时间检索接口与局部回测评价限制，不认证无污染forecastskill/生产预言或金融收益，未确认长期Books差额、零写；支持与关键反侧够止。

## 14081 — 标准必要本人结论（待独核）

当前精确v1`SUP_RAW_HTML_14081_20261114.json`，本人实际§2/3、B1/B2命题前提和推导、C5算法、D2资源/D5离散反侧及F维度/时间，不读金融G/EEGH应用或全E批判其他算法。Linear invertiblemixing/independent centered unitvariance/atmostoneGaussian、smoothstrictpositive density下，1D projection至standardGaussian的W2²非高斯contrast有purecomponent globalmax，jointorthogonal和的globalmax是signedpermutation。B1coupling/zero-mean交叉项与equality⇒active mapslinear、B2doubly-stochastic平方权重给该受限结论；Cor1印式未列负号不采无sign歧义，用ICA标准signedpermutation边界。它不证明nonconvexminibatch/Riemanniansolver总能达globalmax，finite empirical whitening/正态bin目标/排序+dithering不是无估计误差。

C5每row排序对analyticalGaussian target，orthogonaltangent ascent/retraction，Gaussian dither把分布改平滑；不由noisyglobalcontrast恢复原离散变量的无噪声identifiability。Synthetic N10K/d10/20/30/10trials95%CI，continuous/mixed局部Amari改善保；Uniform/Beta等有界support实际不全满足strictpositive-real-line theorem，不能把所有empiricalregime当定理直接认证。Discrete error.706/1.331甚至差JADE，均失败域；“contrast非零⇒优化失败原因唯一”也不是所有高维失败已识别。

D2 lowcompute OT restarts min(4d,150)/150–200iter而FastICA50/1000，高compute min(15d,600)/300–500 vs50/5000；不同每步复杂度/额外restarts不等wallclock同费。F的d40固定N退化是实测，但一般d维W2 N^(−1/d)不能直接解释优化的1D投影contrast（全direction估计/whitening另需论证），不采其普遍curse推导；排序/whitening/重启/orthogonalretraction及独立质量评估全计。HW/precision及完整最优runtime合同未披，形式命题非生产可扩展性。保持目标v1实际2+1+2=5，不借后版率/神经feature/EEG映射强收；拟Only：受限linearICA contrast的替代及有限求解质量成本，不改变LLM表示独立/因果或通用contrast最优保证，零Books；支持/关键反侧足停止。

## 14088 — 标准必要本人结论（待独核）

精确v1`SUP_RAW_HTML_14088_20261114.json`，本人实际§3完整/§4设置主表与4.2直接消融，不读全部生成case/所有baseline实现。FrozenVJepa2/VideoMAEv2多层sum→1Dattention projector512/1024tokens；continuous linear32/64channel不加KL，discrete四组SimVQ各4096/frozenbasecodebook+MLP；decoder加1024learned3Dtokens重建，并以local/global cosineREPA对齐VFM最终feature，L1/LPIPS/GAN及VQ共同优化。REPA在decoder中对齐不证明latent topology/physicalsemanticswellbehaved，也不证明KL原理普遍可替换；semanticteacher丢细节无法靠名义维度保证恢复。

16×256²视频UCF101/K600，H100数量/precision/完整训练GPUh未披；C2VAR10K与continuous2048（表称2K）、convergence2Kpopulation不同，gFVD40-v93不跨人口/架构作AR优diffusion结论。Continuous小512×32重建rFVD13/14仍差Lean10、大1024×64 PSNR33.64仍低Cog36.22/Wan35.70；VJepa重建较差而生成gFVD较好，只跨encoder局部tradeoff不证semantic唯一原因。REPAcontinuous PSNR30.57→30.40、discrete29.71→29.39回退保，弱KL无REPA gFVD101优原无KL105，不能采“加KL所有质量都坏”；groupVQ/SimVQ比较总dim/codecapacity一起变不纯group算法因果。多层gFVD41→42局部反退也保，不写单调。

AR400epoch gFVD139与LARP2000epoch136约matchedquality但非GPU费用省5×，VFM预训练/全库编码/teacheralignment/decoder/生成器和选checkpoint全费须计。T2V同2B/800K/b256但17frameLTX-v16frameRAE、latenttokens/encoder成本不同，VBench71.26v69.35为作者此设置非统一所有模型SOTA/可比wallclock；无独立seedCI。2+2+2=6保留，拟Only：frozenVFM latents分连续/离散消费者的局部重建-v-generation取舍，不授latent可识别/物理真值或普遍省费定理，未确认长期owner差额、零Books；必要支持与关键反侧足停止。

## PerceptionBench — 标准必要与Only经root R18通过

原件`SUP_RAW_PERCEPTION_BENCH_20261114.json`，实际读Overview、Dataset三原则/归因流程/分类统计、Using PerceptionBench/模型chart字段与Conclusion；root R2已实读同核心。42来源模型失败按最早错误归因诱导10类，17k+verified pool再从构造部分抽3k，60%错误分解/40%新编、类均衡/难度分层，不把17k全部称本次公开测试。各类255–330题，宏聚合的权重受此curation决定，不代表生产请求分布。

16模型官方测试均未达60%，且总分相近模型分项可不同；这支持在本套failure-derived样本上分开测perception能力，不证明总体视觉智能排序、所有真实场景hallucination率或无reasoning混杂。‘只看图即可/无需reasoning或知识’是构造目标，最早错误归因与verified标签仍缺此公告中的标注者一致性、盲审/复核比例、来源重叠去污细则；仅例题亦不能证明类别严格互斥。公告未披露全部model版本快照、统一image preprocessing/prompt/token/retry budget、答案规范化/裁判完整协议或置信区间，因此不把具体小分差解释为纯模型能力因果差异。

官方链接repo本日API `SUP_RAW_PB_REPO_20261114.json`实际200，default_branch=master（早先raw/main README404不是repo不存在）；created_at=Jul23/pushed_at=Aug03只是当前仓库元数据，不能倒证Jul16已有代码或当时可复现。该repo为可选实现，不为采用上述公告构造/评价边界而审全题库/图片或等待历史代码。评分2+2+2=6保留，Books仅报告拟议：这是具名failure-driven感知诊断与构造边界的局部实证，尚不改变现有evaluation contract；不将“更细benchmark”自动写书、不泛称已有覆盖而省必要。零Books写入，交root独核。
