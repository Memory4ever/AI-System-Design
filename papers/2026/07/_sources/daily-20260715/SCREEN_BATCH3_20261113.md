# Jul15 补漏：第三批主题查漏题摘分流

本文件仅记本日宽NAV中依据主线相关/含糊题名定点选择的138份exact-v1完整题摘；作者均实读，不代表2224全学科列表已逐篇筛查，也不设数量或保留率。潜在贡献不等经证据证实。原件为同目录`SUP_ABS_<id>v1_20261113.html`；同一DOI的DataCite登记/官方公告日界仍需独立核，早稿/重要修订信号另行定点处理。

下表每行是“旧约束→实际待核增量→改变的设计选择”的缩写。5/6分分别2+1+2、2+2+2，7分2+2+3；个别不同拆分单独注明。全部必要证据/Books尚待，不能从已抓原件预授完成。

| ID | 具体拟核增量及设计选择 | 评分 |
| --- | --- | --- |
| 11751 | 局部benign输出难见distributed backdoor→decoded representation的跨步可观察性→别用单步trace签全链安全 | 6 |
| 11736 | moral alignment英文学习可能移植规范→文化/母语grounded选择与self-distill→分语言与文化目标验 | 5 |
| 11706 | TTS迭代使spoof detector过时→temporal OOD/perturbation对照→按生成器epoch测检测迁移 | 5 |
| 11696 | induct/deduct自由回灌污染假设→隔离context仅交换symbolic(φ,T)→明确状态与验证交接 | 6 |
| 11683 | 大RAG reader费用→typed提取/合并证据供compact reader→将结构、格式与模型大小对照 | 5 |
| 11643 | 机器人示教限制通用能力→38B统一embodied generation任务/数据引擎→检验跨任务共享而非仅接actionhead | 6 |
| 11614 | 全层长窗费用→ARMT层选择/训练recipe与OOD检验→按层/训练支持选上下文 | 5 |
| 11598 | 内部reasoning无法读外部真实布局→工具grounded interaction对照→区分生成解释与取得新反馈 | 6 |
| 11594 | 单scene可play不证multi-scene transition→IR/portal/floodfill/真实执行检查→把跨scene一致性入验收 | 5 |
| 11586 | MoE hotexpert驻留压力→pressure-aware chiplet placement→按热点与带宽分配而非静态均分 | 6 |
| 11562 | 文档encoder文字语义丢像素细节→image/text+pixel reconstruction共享预训→验冻结encoder消费者 | 6 |
| 11493 | model edit顺序互扰→noncommuting edit bracket低费test→先筛冲突再付昂贵验证 | 6 |
| 11475 | safety方向随checkpoint变化→activation fingerprint条件hypernetwork→安全adapter绑定目标身份 | 6 |
| 11444 | domain MoE固定expert预算→saliency prune/regrow→同预算内重分配而非只扩容量 | 6 |
| 11399 | step路由忽略harness状态→state-conditioned router/environment label flywheel→按执行状态选模型 | 5 |
| 11388 | raw history无法共同更新progress→requirement/value/evidence三态+verifier驱动Verified/Invalidated转移→显式状态供plan/act/verify共同消费 | 6 |
| 11357 | memory retrieval忽略当前已取得症状→signal coupling/active覆盖率pattern与图传播逐轮刷新→按诊断state选择经验 | 6 |
| 11368 | 同checkpoint不同runtime损失难归因→matched FP16/中间tensor对照→分kernel/quantization/协调误差 | 6 |
| 11317 | degeneration观察指标缺概率身份→centered-logp/entropy eCUSUM→阈值先检经验vsmartingale保证 | 6 |
| 11307 | proof生成瓶颈不一→decomposition-directed test compute+双verifier→按可验证子问题付预算 | 6 |
| 11288 | agent能力扩展被session冻结→versioned capability hotload/freshness flags→明确新能力准入身份 | 6 |
| 11266 | 合法却无必要步骤躲过正确性判分→CAID/PACE干预→区分过程冗余与步骤正确 | 6 |
| 11262 | tile依赖导致延迟难估→依赖图sim与microkernel/end-to-end对照→不从算量直接推GPU时间 | 6 |
| 11226 | 多角色sandbox决策受约束与通信费→Disrupter/Validator/Broker、MCTS Scars签名约束补丁→分提案资格与communication credit | 6 |
| 11211 | AMD NPU decode内存/融合瓶颈→BF16 KVconcat/FLAT RoPE/MLP fusion→按token/decode路径及完整质量验加速 | 6 |
| 11185 | GUI训练环境造数/驻留瓶颈→verifiable tasks/Dockerpool/frontier sampling→按真实环境闭环扩训 | 6 |
| 11173 | 更精确depth输入未必有益→同depth信号图像vsordinal text反侧→按consumer表示接口验信息 | 6 |
| 11172 | citation奖励无法定位最早真实来源→first-exposure provenance分配advantage→按证据进入时点记credit | 6 |
| 11163 | speech多语言持续适配干扰旧语言→语言平衡reference-gradient projection+replay→分目标语言损失 | 5 |
| 11159 | RAG检索只语义不看结构→text/GNN adaptive graph matching→验对应query的结构消费 | 5 |
| 11138 | flat工具schema占context→manifest tree/LIFO逐步lazy exposure→按当前调用只取child schema | 5 |
| 11131 | 视觉drafter浪费无效候选→text-conditioned路由与accepted-prefix RL→按真实接受前缀训draft | 6 |
| 11116 | implicit depth可被identity no-op绕过→同accuracy跳18/19与gradient-starvation控制→分求解计算与虚假深度 | 7 |
| 11106 | 显式视觉tool调用离散且昂贵→learned latent tool slots/state gate+reward→核隐式工具的可用信息 | 6 |
| 11089 | 固定CoT预算浪费→accuracy-token utility stopping→把截断误差与token费共同选择 | 5 |
| 11081 | DiT motion/structure需求不同→专用head conditional feature injection→分两信号注入接口 | 6 |
| 11052 | mixture scaling忽略domain协同→observed synergy laws+optimal/antioptimal训练→按可检拟合配data | 6 |
| 11042 | backend代码pass test不等服务正确→spec-grounded oracle与HTTP端到端共同演化→独立验完整backend | 6 |
| 11012 | OPD方法迭代被实现耦合→tokenizer/loss/metadata/backend扩展分界→蒸馏语义与训练执行分别验 | 5 |
| 11008 | CLIP忽略同义word-grounding→synonym attention一致与distill→验相同图像的语言改写消费 | 6 |
| 10991 | reactive RL缺语义但每步VLM昂贵→proximity-triggered分层controller→按触发时机记调用 | 6 |
| 10987 | KV资源预测忽略分布式ops→hardware microbench成本模型→模型预测与实测runtime分账 | 6 |
| 10966 | verifier大模型调用昂贵→同模型binary verdict/rethink RL→核自评是附加信号非truth | 5 |
| 10942 | GPU/DLA异构瓶颈→frame dispatch+operator近似交换→以完整质量/throughput而非局部算子选路 | 6 |
| 10909 | adapter加深可能丢早层表征→ReSA保留跨adapter深度hidden/residual融合→冻结主干与深度消费分账 | 5 |
| 10855 | 量化bits减少不一定更脆→扰动下nonmonotonic reliability→同质量与攻击人口比较bitwidth | 6 |
| 10848 | sampled PPO ratio忽略fullpolicy偏离→predictive divergence mask及其估计→分精确量与低费近似 | 6 |
| 10846 | 访谈preprocessing影响模型测量→factorial交互/排名反转→聚合分数不能替局部处理选择 | 5 |
| 10836 | 多agent固定通信/深度浪费→GRADE共同gate与hot-swap校准→结构变化后重验策略 | 6 |
| 10814 | agent belief自报不可直接当因果→配对seed外部belief audit与holder反侧→分观察与干预效应 | 6 |
| 10805 | thinking训练可能collapse→高熵teacher梯度抑制诊断与conditional anchor→保探索/蒸馏人口 | 6 |
| 10781 | 轨迹guidance未被video支路消费→energy-guided plan/video分歧→分别验内部目标与生成结果 | 6 |
| 10768 | optimization解答忽略model-code-report一致→ORAC模块一致性测量→执行通过不代完整交付 | 5 |
| 10762 | 稀疏3D难复用ViT消费者→frustum sparse tokens/visibility lift与distill→几何与图像接口共同验 | 6 |
| 10750 | 过滤有害actions不一定保alignment→benign trajectory control仍见适配drift→过滤后独立安全回归 | 6 |
| 10738 | 单一abstention reward忽略query先验→prior-conditioned reward/AWA-RL→按覆盖/正确性选择拒答 | 6 |
| 10709 | 独立span删隐私损utility关联→graph span/privacy与pair utility保边→脱敏保留的上下文关系可测 | 6 |
| 10694 | 固定时点finetune浪费预算→performance/budget/relevance CMDP→以动态状态选适配时机 | 5 |
| 10677 | Attention扩散类比混淆前提→connection walk/edge transport与Laplacian条件→核非交换/metric约束 | 7 |
| 10661 | 自draft完整树昂贵→guided progressive pruning→按target接受资格分配tree预算 | 6 |
| 10626 | RAG home-bias混入answer差异→answer-paired crossjudge矩阵→判judge偏差要固定答案人口 | 6 |
| 10608 | 记忆污染首次采用后放大→entry/propagation/recovery分解→写入与后续消费分别测 | 6 |
| 10601 | agent offline DPO负样本太远→expert一步错误配对+policy-preserving schema augmentation→控偏好支持 | 6 |
| 10593 | AdaLN门控可能只是噪声/训练效应→Gumbel/random与stationary freeze对照→定位gate额外增量 | 5 |
| 10590 | 人口cues组合触发不是单cue相加→1–3组合阈值与coherence control→分群体标签信号及相关神经元 | 5 |
| 10582 | 区域KV寿命相同浪费→region-aware pin/unpin→验saccade/cache恢复与固定page预算 | 6 |
| 10578 | 概念区域几何解释缺精确条件→Laguerre-Voronoi构造→限定编码/metric再谈concept边界 | 7 |
| 10569 | coding harness与模型效应混合→bash-only/code-only交叉设计→按任务regime选tool surface | 6 |
| 10562 | multihop QA可走shortcut→counterfactual chain+multi-anchor traps→配对验证真的多跳 | 6 |
| 10557 | browsing造数缺text-to-image流→三流统一/探索度过滤→按信息流与有效探索训agent | 6 |
| 10555 | rerank每doc检索费用→非对称cost-aware工具策略+语言保留warmup→按证据不确定性付tool费 | 6 |
| 10534 | skill metadata不反映真实resources→progressive-loading层间contrastive consistency→分层筛第三方skill | 6 |
| 10511 | 文体质量伪装epistemic function→length/venue控制及matched function probes→judging不能只奖分析外形 | 5 |
| 10491 | RAG证据冲突被归一化掉→Dirichlet/DS冲突保留与route→不确定时分直接/冲突答/拒答 | 6 |
| 10480 | 显式CoT可能丢structured输出细节→implicit/explicit配对反侧→推理可见性不代draft质量 | 5 |
| 10411 | false-premise干扰code判断→prompt-framing×evidence-first控制→有限任务检输出是否真正依据代码 | 5 |
| 10463 | RAG默认粒度/检索种类固定→sentence search/paragraph扩展联合policy→按验证需要增context | 6 |
| 10455 | 直接拒绝不代持久恶意交互安全→自适应auditor多轮追踪→独立计自主越界与interaction预算 | 6 |
| 10389 | live world state锁GPU→bit-identical relocation/dirty-rate admission→搬运与verification联合调度 | 7 |
| 10387 | 长audio时点难ground→periodic time markers/频率与混合时长消融→把time接口与成本共同选 | 6 |
| 10386 | scratch context太长→try/outcome训练与删try→保压缩/性能损失而非无损摘要 | 6 |
| 10371 | multilingual head-language dominance→cluster-level balancing/domain sampling→以真实imbalance匹配适配 | 5 |
| 10369 | flow policy value-gradient不稳归咎迭代→逐步重建interpolation state→保iterative expressiveness并检梯度路径 | 6 |
| 10365 | uniform-head/identity-skip relevance失真→adaptive head/skip-aware传播→按真实路径算attribution | 5 |
| 10362 | data-avg预测误差不等planner质量→reachable plan-cost discrepancy与off-manifold分责→按consumer分布选world model | 7 |
| 10329 | reversible图像隐私扰动被VLM文本绕过→pixel/latent attention+invertible恢复→按跨prompt/model与可逆约束验 | 6 |
| 10316 | RAPTOR内部summaries费LLM→SVD extractive nodes同corpus/cluster/search对照→construction费与retrieval质量联合选 | 5 |
| 10296 | susceptibility混入prompt长度→length-controlled anchor/target steering→诊断先排input-scale混杂 | 6 |
| 10291 | 全行为spec昂贵→caller-sufficient partial contract+checker counterexample→证明边界以sound checker与有效contract为条件 | 6 |
| 10275 | passive知识测验不见主动查证→分轮request闭环与rationale/accuracy脱钩→检知识与information acquisition不同能力 | 5 |
| 10252 | opaque serving身份难核→多语言单token分布fingerprint→统计验证不冒充weights精确证明 | 6 |
| 10251 | 一次risk选择难代表稳定偏好→homogeneous/mixed与resource-pressure对照→按context条件报告行为profile | 5 |
| 10191 | audioquality proxy删语音内容→WavLM anchored preference与naive quality control→保持intelligibility独立目标 | 6 |
| 10190 | physical QA检索相似video不够→scene/event-graph/rule三层memory→检物理证据消费而非多塞context | 5 |
| 10172 | VLA低秩适配位置/内存口径不明→rank/allocation/freeze控制与activation排除→按真实塑性/peak费选LoRA | 6 |
| 10134 | 固定RoPE频率限制训练→逐频learnable scale+规模梯度→按模型训练而非手改base选位置机制 | 6 |
| 10120 | UHR无限放大/检索丢整体拓扑→compact互补证据集+相对空间接口→分信息选取和consumer约束 | 6 |
| 10114 | 母语reasoning未必提升文化任务→日语GRPO/英语对照与文化反退→语言控制与任务质量分验 | 5 |
| 10112 | English安全漏多语言失格→script/扰动类型分解与refusal subspace分析→按真实语言覆盖测拒绝 | 6 |
| 10109 | 静态bit/rank无视token→saliency mixedprecision/lowrank硬件分配→质量代价与全系统能耗一起验 | 6 |
| 10092 | speech域适配无原始数据→surrogate QA retention+CoBa任务重权→按旧能力/新任务双侧回归 | 5 |
| 10080 | multilingual judge defense未迁移→query/content injection跨语言及改防绕过→judge按语言/攻击面独立验 | 6 |
| 10067 | diffusion denoise目标与likelihood关系分散→GEXIT噪声路径积分/局部marginal→按memoryless等前提解释训练目标 | 7 |
| 10059 | task success掩盖不该act→paired act/abstain sandbox与posthoc abstention→提交前后与双侧能力分测 | 6 |
| 10044 | CPU trie限制generative retrieval beam→compact GPU trie/全device expansion/prune→index驻留和完整decode质量分账 | 6 |
| 10034 | MLP储事实最优率缺兼容构造→decoding-margin Hebbian MLP/geometry penalty→容量与可读出及Transformer接口共同验 | 7 |
| 10021 | learned execution终答掩盖state错误→op/register trace监督与matched fixedpoint replay→分执行错误及数值语义错配 | 6 |
| 10004 | 自生成visual证据可反害reasoning→early intent/fidelity gate取消→先检视觉步骤utility再付全部生成费 | 6 |
| 09902 | merge接受不等长期维护质量→182repo纵向postmerge corrective/security分析→保观察性混杂不授因果review阈值 | 6 |
| 09889 | token KV与固定SSM memory两极→distinct-item DP-means slot分配→按novelty/associative recall选容量 | 6 |

## 明确排除（完整题摘后，不评分）

11720：locally-linear UCB选择O2O finetuning策略为传统RL分支，未直接改变foundation模型/LLM系统约束；11703：生产/感知语言frame改变条件token分布但未展示超出条件提示变更的独特机制或可修正设计的证据；11508：SCM合成预训的causal-discovery专用系统，当前未与模型能力形成或主线基础机制建立直接增量；11503：声明skill的write/evaluate/improve循环和20topic使用，未有不同于既有流程的执行机制/失效条件；11423：ToFu whitebox harness发布与token节约主张，没有具体新设计或评价反例；11374：graph-to-table对齐用于graph foundation node任务，未建立本项目LLM/基础机制的直接新约束；11207：Python清理+SQL row/column选择的tableQA组合，未新增机制或改变既有适用边界；10878：LOGOS versioned治理包/人工promotion属于已有治理原则重述，未给新的execution机制或新反证；10825：stratified sampling+prompt的意见汇总领域应用，未改变主线选择；10811：device/edge/cloud容错架构与半形式规则，未明确新机制或可靠性反例；10565：BucketKD传统motion-planner teacher/student蒸馏，不因小模型而排，而是未涉及当前foundation/VLA/world-model知识链。

10474/10200：PDE solver RL与PINN DNTK是明确暂缓AI for Science，不借训练/理论owner引入；10411：code-smell evidence-first prompt应用，false-premise syco复现未提供不同机制/新的成立条件；10402：misinformation role-layer综述，新增taxonomy/建议不等新证据；10390：expert/editor提问修摘要的既有流程组合；10340：CPU RTL fuzz领域应用，coverage/bug-guided阶段没有不同于通用fuzz+LLM的新基础机制；10245：personality抽取+RAG/CoT组合的EI应用；10238：dense emotion dataset+SFT/GRPO任务扩展，无具体系统评价盲区或新机制；10233：melody skeleton抽取/re-ornamentation的专用音乐任务，未直接改变生成foundation模型主线；10159：LLM增强graph continual learning的特定结构任务，不是新LLM持续学习机制；10113：明确自称不作为新method的skill lifecycle taxonomy，未有新控制/反证足以改已有判断；09962：retail LLM/VLM规划+feedback replan组合；09954：传统MAID/no-regret安全控制推荐，无foundation模型关系；09932：临床summary的KG检索/NLI评价应用，未新增知识机制；09908：四传统推荐器加一个LLM reranker的固定candidate MovieLens选择/聚合负面，action-space结果限通用推荐任务，不扩为本项目Agent执行机制；09890：CorrNet CSLR分类器架构替换与motion-gate冗余，未涉及多模态foundation主线或基础组件新机制；09866：传统offline-to-online robot value-guided consistency/residual控制，未涉及当前VLA/WorldModel/foundation知识链。

## 只补决定准入的事实（普通待办，不伪装受阻）

11388 StructAgent：unified causal-verified state是否有超出已有checkpoint/targeted recovery流程的明确表示机制，定点读method，不能只按术语收；11357 OpsMem：dual short/long resonance是否有实质memory/incident消费耦合，定点读method，不能只按RAG改名收。

10187：当前v1明确“substantially reframed and extended”旧arXiv2603.07101，有具名早正文。先定点核新实验/本窗事件关系，不冒充新first-public、不把有早稿等同没有重要修订。11192的GDP.pdf/PDFParse前稿身份另在SUP原记录，不能遗失此信号。

## Sole 准入校准后的局部修正

两项定点method恢复已实际200并作者实读，11388 S3.1/11357 S3.2新增机制足以准入：前者显式requirement的Pending/Verified/Invalidated转换只由verifier决定并以支持证据写values；后者LLM query signals→thresholded max similarity→average-active×coverage activation→weighted graph propagation，每STM更新重取LTM。不是只依state/memory词汇准入，改各6分标准必要；方法收益/消融/真实支持尚未审，不预证sufficient state、cause或部署。第三批由此110明确拟候选/27N/10187具名旧稿事件待核；下述108+2待定是修正前的历史阶段。

107原拟候选的exact-v1完整题摘由同sole实际读，机制/具体潜贡献通过；11226/11211与10909原简记误混到硬件design/视觉speculation/实时stream，已按原件修成sandbox constraint/AMD NPU decode/跨adapter深度，评分不受宣传联想补高。10411原N“只是code-smell复现迎合”经sole重开：原文有false-premise framing×evidence-first的有限控制，可能改变judgment prompting选择，领域小本身不排；故原N撤回，新增5分标准必要，保误判链。当前108明确拟候选、27N、2准入事实待定、10187事件关系待定；非已证贡献或Source覆盖冻结。
