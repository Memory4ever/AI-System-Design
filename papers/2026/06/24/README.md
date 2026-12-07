# Daily Research — 2026-06-24

**规范：** V3
**窗口：** 2026-06-23T09:00:00+08:00 ～ 2026-06-24T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-10-30T21:25:03+08:00
**窗口说明：** 用户授权保留已有候选日期、评分、原小时窗和有效证据，只补遗漏，不搬移旧材料归属。
**补充窗口：** 2026-06-23 ～ 2026-06-23
**冻结候选日期：** [补查前原件（ff41ca453eaa43755db85f74441f4f790a5f187c）](../_sources/daily-20260624/baseline-before-supplement-20261030.md)

## 1. 结论

本窗恢复 507 个 canonical arXiv identity，逐项以完整题摘按当前“大模型与大模型基础设施”贡献门槛重审，冻结 29 个候选。旧 V2.1 的 45 个候选只作 provenance，16 项因垂直任务、领域 benchmark、局部表示/方法或仅能映射 ROADMAP 而在候选前关闭；没有以 Books trace 反向证明准入。

候选均复用可核实的 exact-v1 Method / Evaluation / Limitations 定位。Books 结果为 1 项整合、28 项已有覆盖；本次同步没有修改 Books、LEARNING_STATE 或跨日索引。

2026-09-14 按当前来源清单重放 13 个机构每日源并复用仍匹配的 arXiv / exact-v1 / Evidence / Books 证据。机构源补查只恢复 Seed2.1 发布事实；公开页没有披露可复用机制，已在候选前关闭；冻结分母仍为 29。详细过程见 [当前合同再认证](../_sources/daily-20260624/CURRENT_CONTRACT_RECERTIFICATION_20260914.md)。/root 非作者独立复核已通过。

以上三段为旧小时窗历史结论，不代本轮验收。2026-10-30仅补Jun23自然日，旧29日期/评分/小时窗及有效证据保留。有界主线补检实际读76份精确v1完整题摘及1份Qwen官方核心说明：70项确定Jun23公告日候选，3项候选前排除，4项日期保留不先计候选；不是当日全学科论文数。新增70项已逐项安全处置：36处实际采用写入均POST通过（34新整合、22570/22600两旧同ID窄纠），18项具体已有覆盖，14项仅报告（13项4分关闭、1项5分标准完成），DEAR/22249两项中心争议隔离。与旧29合计99候选家族，普通扫描/证据/Books待办为0；R51唯一独立日级DAY通过，现保存完成态，实际最终保存核验以[唯一独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)后到FINAL为准。完成不授日期/归档/中心争议保留项Evidence或Coverage通过，不声称无遗漏。[作者证据](../_sources/daily-20260624/SUPPLEMENT_20261030.md)保实际层。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方RSS](https://openai.com/news/rss.xml)共1337条，Oct29～2015；按原pubDate转BJT筛Jun23，仅shared standards与Omio。Research直连403、RSS带Mozilla UA可恢复；无UA重试403不作全源失败。 | 已检查 | 两标题分别政策标准/应用案例，范围外；GPT5免疫学原17Z实落Jun24且AIforScience，不入本窗。RSS不证明未发布研究或互联网全召回。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当前199链接及Jun23具名定点；[Diffuse AI Control](https://alignment.anthropic.com/2026/diffuse-ai-control/)实际正文→2606.08892早v1/v2事件，R1分流。 | 受阻 | 当前目录未恢复完整June历史分页；已读同家族不计新，剩余归档缺段不支持零/无遗漏，需官方同期列表或原始发布。 |
| SRC-GOOGLE-AI | [Research June档](https://research.google/blog/2026/06)12条Jun30→Jun3、Jun24/16夹窗；[DeepMind p2](https://deepmind.google/blog/page/2/)/p3实际Jul→Jun→May、11个June卡，7相关原页日期无Jun23。另实际[pubs](https://research.google/pubs/)15/11644条、2026 year计435，筛选仅Year/Team/Area、排序Title/Year，无日级字段。 | 受阻 | Blog/DM发布导航切片已核，不等pubs全部完成；pubs本窗日级目录未恢复，不把435年目录逐项送Methods或用blog零覆盖它。需pubs同期日级记录或具名原始发布日期，只重开该缺段。 |
| SRC-META-AI | 本日root实际IAB Research主页/完整资源/footer已读，沿真实Publications到[results](https://ai.meta.com/results/)，再点publication及已知合法year2026入口；实际只见Publications/Filter by/Clear allfilters与footer，加载后仍无年份控件、结果卡或分页。 | 受阻 | 隔离Publication历史结果层及同期Blog发现缺段，不是curl shell/June零/全站故障；需可读本窗官方列表/日feed或具名原始发布，root R49实际独核，不借别日报卡片授本日范围。 |
| SRC-QWEN | [Research](https://qwen.ai/research)真实IAB，初载后恢复卡片，全部5卡实际loadmore→10卡，Jul21→Jun23AgentWorld→Jun16RobotSuite，停前邻接；[原始摘录](../_sources/daily-20260624/SUP_QWEN_AGENTWORLD_VISIBLE_20261030.md)。 | 受阻 | AgentWorld24597 headerJun23，但同页article:published_time与modified_time=2026-06-22T16:08:30+08:00，R44实核相冲突。精确dateP不计71；需官方日期解释/同版同期原件，不倒灌后日paper。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)与updates实际相邻Jul31/Apr24，模型/研究导航和Jun23定点无具体新事件。 | 已检查 | 范围只官方公开研究/发布导航，不把普通仓库PR扩为逐项Methods；未发现本窗相关发布线索。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)26条当前Nov7/2025→May/2024，无2026段；[MoonshotAI](https://github.com/MoonshotAI)org-created Jun23官方API total0/incomplete=false及主线日期补检。 | 受阻 | created查询只覆盖新仓建立，不证明既有repo无release；历史2026博客/既有release段未恢复，不签全源零，需官方同期研究/发布入口。 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)真实浏览器全部列表11卡，Jul6与May21形成本窗相邻，按主线标题浏览至前邻接。 | 已检查 | 仅该Research全部展示范围；无Jun23卡，不将不同topic/GitHub普通变更无限扩队列。 |
| SRC-ZAI | [官方Research](https://www.zhipuai.cn/zh/research)14条，实际Aug26/Aug14后Jun16/May20，按题名与日期浏览至本窗前邻接。 | 已检查 | 该研究目录未发现Jun23事件；不以机构名自动引入非主线应用。 |
| SRC-BYTEDANCE-SEED | [官方list API](https://seed.bytedance.com/api/get_article_list_v2)type1 Publication/2026/count20/token0+US locale，18可见subitems、next20/total87，未置顶Jul1→Jun19夹窗；type2 Blog同参无US，12可见items/20slots，Jun23 Seed2.1后Apr23。真实next/has_more保§22，不按length猜offset。 | 已检查 | Seed2.1 ID1949/PublishDate1782172962000=Jun23BJT08:02:42，核心RL GUI/nonGUI概述已读但新增机制/归因不足，R1前N；不称完全没技术披露。只处理目录本窗段，不审其余领域论文。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)实际p1共10条，最新May9/Apr30；p2更早2025，当前列表无June段。 | 已检查 | 当前官方技术博客有界范围无Jun23；不把发布日期缺失的任意repo文件当首公开。 |
| SRC-XIAOMI-MIMO | [官方Paper/Blog](https://mimo.xiaomi.com/)Paper8条，Jun29→Mar13夹窗；Blog15题名无明确日期，主线Jun23有界补检无具名新原件。 | 受阻 | Paper导航已核；Blog历史发布日期段未恢复，不能签全源零，需官方dated archive/同期原始发布；不作候选/Books依据。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)/[CN](https://www.minimaxi.com/blog)14/15条，Jul31→Jun9/Jun1夹窗；[Agent Tech](https://agent.minimax.io/docs/techblog)8条当前Sep19～Oct29，无June条。 | 已检查 | 限实际三个目录与主线标题/日期边界；没有用空响应证明June零。 |
| SRC-ARXIV | 本次[§1/§5原始记录](../_sources/daily-20260624/SUPPLEMENT_20261030.md)：12分类主线主题、ID20600～23742有界标题补检（ID非日证），CL/LG/AI/CV skip0/2000，余8类skip0；LG/AI skip4000补界内无项。76精确v1完整题摘及DOI/holiday日期组合。 | 已检查 | 76≠retained/Methods，70确定Jun23、3前N、3dateP；只覆盖所列主题/有界导航，不宣称当日全学科。 |

## 3. 候选与判断

评分依次为 Design Delta + System Reach + Durability。旧29分数逐字保留；以下原评分解释仅属于旧小时窗历史层，本次新增70评分绑定其实际增量，重要机制/局部实现与跨边界reach分别判断，不按数量/保留率或Books决定改分。已读必要证据保留，评分只决定最低审阅投入，不倒推宣传或删除反证。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Tapered Language Models](https://arxiv.org/html/2606.23670v1) | 2026-06-23 | 固定总宽度预算下将FFN容量按深度重分配，修正“同参数即同结构预算”；2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-FFN，[Ch16“参数量与 FLOPs”](../../../../books/part-02-model/16-feed-forward-mlp.md#参数量与-flops)，总预算深度分配段 |
| [Scheduling Thoughts: Learning the Order of Thought in Diffusion Language Models](https://arxiv.org/html/2606.23567v1) | 2026-06-23 | 以gold-path likelihood训练独立位置policy，分离冻结内容模型与随后denoiser微调；2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置)，DPRM后路径目标段 |
| [Understanding Parallel Samplers in Masked Diffusion via Random Walks on Graphs](https://arxiv.org/html/2606.22976v1) | 2026-06-23 | 条件结构反例与有限阶separator使块内顺序、块间并行有不同精确性条件；2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置)，entropy-sum理论后separator段 |
| [HyperQuant: A Rate-Distortion-Optimal Quantization Pipeline for Large Language and Diffusion Models](https://arxiv.org/html/2606.23406v1) | 2026-06-23 | Hadamard/晶格/熵编码与KV内积无偏校正结合，需重新比较表示bits与可执行Tensor-Core路径。 1 + 2 + 2 = 5 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49规则码流](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [SpotAttention: Plug-In Block-Sparse Routing for Pretrained Long-Context Transformers](https://arxiv.org/html/2606.22874v1) | 2026-06-23 | 冻结主干的蒸馏selector输出分布，改变稀疏候选选择及自适应预算接口。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22 selector分布与读取预算](../../../../books/part-02-model/22-long-context.md) |
| [Asymptotic Signal Subspace Recovery in Softmax Attention Models](https://arxiv.org/html/2606.22406v1) | 2026-06-23 | 在可核的一维signal/nuisance模型中，把随机query学习与确定ODE连接，并给高维/step-size下几乎处处signal-subspace收敛条件；它改变attention能否从噪声学出信号的条件性解释，不需先证明真实Transformer全适用。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-SELF-ATTENTION，[Ch14 15923之后](../../../../books/part-02-model/14-self-attention.md) |
| [Understanding Knowledge Distillation in Post-Training: When It Helps and When It Fails](https://arxiv.org/html/2606.22942v1) | 2026-06-23 | 数据量与teacher强度交互使KD相对SFT收益反转，改变是否蒸馏及teacher选择。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29 Distillation不是Teacher越强越好首完整段](../../../../books/part-04-training-system/29-sft.md) |
| [Self-Compacting Language Model Agents](https://arxiv.org/html/2606.23525v1) | 2026-06-23 | 周期rubric提出closed-unit压缩时点，由工具真正转换view；工具可用不保证恰当调用，判词本身不执行。 2 + 1 + 2 = 5 | 深入完成 | 整合：AGENT-CONTEXT，[Ch75 AdaCoM之后](../../../../books/part-07-agent/75-context.md)；Ch77旧泛trace转接 |
| [ReNIO: Reweighting Negative Trajectory Importance for LLM On-Policy Distillation](https://arxiv.org/html/2606.23104v1) | 2026-06-23 | 错误SGO与正确SGO监督不对称，prefix概率比加权改变OPD预算和样本选择。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-RLHF，[Ch31 Prefix OPD之后](../../../../books/part-04-training-system/31-rlhf.md) |
| [Learning at the Right Pace: Adaptive Data Scheduling Improves LLM Reinforcement Learning](https://arxiv.org/html/2606.22305v1) | 2026-06-23 | 新增是cluster级与cluster内边界采样两个已有控制量的局部组合，实现上替换uniform采样；本次只记录该具体data-scheduler配方，不把组合或均值提升再计成新的课程学习原则。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是cluster级与cluster内边界采样两个已有控制量的局部组合，实现上替换uniform采样；本次只记录该具体data-scheduler配方，不把组合或均值提升再计成新的课程学习原则。 |
| [What are Key Factors for Updates in RL for LLM Reasoning?](https://arxiv.org/html/2606.22570v1) | 2026-06-23 | 每rollout梯度步数经importance-ratio/clipping改变token更新归属，需按off-policy程度比较clip规则。 2 + 1 + 2 = 5 | 深入完成 | 整合：原同ID正文窄纠（不重复新I）；TRAIN-GRPO，[Ch33原绑定](../../../../books/part-04-training-system/33-grpo.md) |
| [PolicyTrim: Boosting Intrinsic Policy Efficiency of Vision-Language-Action Models](https://arxiv.org/html/2606.22540v1) | 2026-06-23 | 把VLA效率拆成可靠action-chunk长度与物理steps，而不只降单forward延迟。 2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26 Action Chunk时间契约](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Compression and Retrieval: Implicit Memory Retrieval for Video World Models](https://arxiv.org/html/2606.23105v1) | 2026-06-23 | 新增是viewpoint位置条件与context-compression网络构成的具体attention-memory实现；本次保留这一局部表示/检索配方，不采用为新的persistent-state或scene记忆有效性解释。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是viewpoint位置条件与context-compression网络构成的具体attention-memory实现；本次保留这一局部表示/检索配方，不采用为新的persistent-state或scene记忆有效性解释。 |
| [RECALL: Recovery Experience Collection for Active Lifelong Learning in Vision-Language-Action Models](https://arxiv.org/html/2606.23617v1) | 2026-06-23 | 主动uncertainty recovery采样提高适配但仅新数据会遗忘，需保plasticity/retention分账。 2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26恢复数据](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40/R42实际POST。 |
| [SPAR: Semantic-Pixel Self-Alignment and Adaptive Routing for Unified Multimodal Models](https://arxiv.org/html/2606.23041v1) | 2026-06-23 | semantic/pixel两流tokenizer与内部teacher分责，改变统一理解/生成表示的监督来源。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23 ST-STORM双目标/重建两段](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R43通过。 |
| [On the Expressive Power of Weight Quantization in Large Language Models](https://arxiv.org/html/2606.22249v1) | 2026-06-23 | 1.58bit表达阈值与降质理论如成立将改写量化精度选择；须限定数学模型而非宣传硬下界。 2 + 1 + 2 = 5 | 争议 | 暂缓：整数闭包与任意compact连续逼近中心定理冲突，待定义/scale/primitive勘误与对应证明，R35通过，见§5。 |
| [Curriculum Reinforcement Learning Can Incentivize Reasoning Capacity in LLMs Beyond the Base Model](https://arxiv.org/html/2606.22317v1) | 2026-06-23 | teacher在base能力边界注入轨迹后再RL，与RL只重分配现有轨迹的容量判断不同。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29 mixed-SFT三门](../../../../books/part-04-training-system/29-sft.md)，衔接Ch33短SFT支持与Ch31 finite-pass；R40通过。 |
| [Hypothesis-Driven Skill Optimization for LLM Agents](https://arxiv.org/html/2606.22330v1) | 2026-06-23 | frozen curator/executor之间用可证伪skill hypothesis与paired control/treatment运行决定批准，并检验反馈噪声/跨executor失配；会改变反思文字直接变永久skill的采用条件。 1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77 prospective admission/receipt-pending三段](../../../../books/part-07-agent/77-memory.md)；R43通过。 |
| [ORBIT: Training-Free Multi-Attribute Behavioral Steering via Orthogonal Subspace Rotation](https://arxiv.org/html/2606.22357v1) | 2026-06-23 | 多属性向量直接相加会失衡/抵消，改由共享SVD子空间的一次norm-preserving旋转，再分开per-token gate与additive boost；新增的是控制对象与干扰处理接口，而非安全保证。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER，[Ch17粗空间failure后](../../../../books/part-02-model/17-transformer-layer.md)；R37/R38真实POST通过。 |
| [First-Token Broadcasters: Mechanistic Origins of Language Identity and Distributed Robustness in Transformers](https://arxiv.org/html/2606.22361v1) | 2026-06-23 | head ablation与Base/Instruct对照使language-identity定位随训练改变，限制单一固定语言电路的解释。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MODEL-MULTI-HEAD-ATTENTION，[Ch15可视化/分化/冗余具体段](../../../../books/part-02-model/15-multi-head-attention.md)；R37通过。 |
| [Code Isn't Memory: A Structural Codebase Index Inside a Coding Agent](https://arxiv.org/html/2606.22417v1) | 2026-06-23 | 固定harness/model三arm配对对照区分结构index与agentic grep，改写仅看retrieval成本的部署选择。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-CONTEXT，[Ch75多view/validity与SPADE具体链](../../../../books/part-07-agent/75-context.md)；R43通过。 |
| [Interleaved Speech Language Models Latently Work In Text](https://arxiv.org/html/2606.22473v1) | 2026-06-23 | 不同speech-text模型中text token在中间层可读出并经历next-text预测，再回speech空间，且比较interleaving/init；诊断即可改变跨模态计算解释，未因果只限制采用强度。 2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION，[Ch23 TTS段之后](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Breaking the Likelihood Trap: Variance-Calibrated Modulation for Large Language Model Decoding](https://arxiv.org/html/2606.22511v1) | 2026-06-23 | 新增是PMI项与按logit标准差缩放的重复惩罚放在truncation前的局部打分规则；记录该采样实现替代，但不进一步采用为新的校准理论或一般多样性机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是PMI项与按logit标准差缩放的重复惩罚放在truncation前的局部打分规则；记录该采样实现替代，但不进一步采用为新的校准理论或一般多样性机制。 |
| [On the Position Bias of On-Policy Distillation](https://arxiv.org/html/2606.22600v1) | 2026-06-23 | student/teacher前缀偏离使后位token监督退化，改变uniform-token OPD目标。 2 + 1 + 2 = 5 | 深入完成 | 整合：原同ID正文窄纠（不重复新I）；TRAIN-RLHF，[Ch31原22600绑定](../../../../books/part-04-training-system/31-rlhf.md) |
| [Orthogonal Representation Editing: Decoupling Semantic Entanglement in Batch Knowledge Editing of LLMs](https://arxiv.org/html/2606.22627v1) | 2026-06-23 | 新增是共同semantic子空间的orthogonal编辑向量和gated head组合；本次仅保局部batch-edit实现，不以接口描述建立重要的新事实存储/擦除或干扰边界。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是共同semantic子空间的orthogonal编辑向量和gated head组合；本次仅保局部batch-edit实现，不以接口描述建立重要的新事实存储/擦除或干扰边界。 |
| [Does the Same Token Mean the Same State? MoE Routing as Signal for Reasoning Control](https://arxiv.org/html/2606.22798v1) | 2026-06-23 | 同token的MoE routing state仍携带轨迹差异，可替代answer-string投票接口而非充当verifier。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-MOE，[Ch21 routing诊断后](../../../../books/part-02-model/21-moe.md)；R47/R48实际POST。 |
| [Finding the Evidence: Discovering Decision-Supporting Tokens for On-Policy Reasoning Distillation](https://arxiv.org/html/2606.22830v1) | 2026-06-23 | 区分uncertain decision与confident-wrong evidence token，改变只按熵分配distillation监督的选择。 2 + 1 + 2 = 5 | 争议 | 暂缓：中心训练目标Eq2与文字/AppendixE矛盾，待勘误或可绑定实际loss实现，见§5 |
| [RLM-Cascade: Response-Level Speculative Decoding for Cost-Efficient LLM API Serving](https://arxiv.org/html/2606.22840v1) | 2026-06-23 | 把draft/verify提升到API response级并按复杂度bypass、对schema-critical工具调用回原模型；该消费接口不继承token-exact分布，但可改变不共享词表时的质量/费用选择。 2 + 1 + 2 = 5 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING，[Ch48近似cascade总结后/自检前](../../../../books/part-05-inference-system/48-speculative-decoding.md)；R48/R50实际POST。 |
| [RaMem: Contextual Reinstatement for Long-term Agentic Memory](https://arxiv.org/html/2606.22844v1) | 2026-06-23 | 新增是episodic字段、query recall条件与context-preserved synthesis的pipeline实现；本次只记录该局部检索条件化配方，时间/provenance有效性本身是已成熟原则，不重复计重要机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是episodic字段、query recall条件与context-preserved synthesis的pipeline实现；本次只记录该局部检索条件化配方，时间/provenance有效性本身是已成熟原则，不重复计重要机制。 |
| [When Agents Commit Too Soon: Diagnosing Premature Commitment in LLM Agents](https://arxiv.org/html/2606.22936v1) | 2026-06-23 | hidden commitment预测跨run一致性但不区分正确/错误，明确诊断传感器与正确性gate边界。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限hidden-CV诊断被filler反侧/困难router对照收窄，不产生可采用的正确性阈值或省费机制；R39通过。 |
| [Plans Don't Persist: Why Context Management Is Load Bearing for LLM Agents](https://arxiv.org/html/2606.22953v1) | 2026-06-23 | plan replay pairing识别reasoning-trace残留混杂，context eviction实际降成功且probe重现无救，修正计划已内化假设。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：AGENT-CONTEXT，[Ch75 Trace-as-State/旧thought消费](../../../../books/part-07-agent/75-context.md)；R39通过。 |
| [ScalingAttention: Discovering Intrinsic Sparse Attention Topology for Video Diffusion Transformers](https://arxiv.org/html/2606.23019v1) | 2026-06-23 | 离线权重稀疏topology与在线fidelity预算/硬件kernel分开，改变动态搜索开销选择。 2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49 细粒度attention之后](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [EvoRubrics: Dynamic Rubrics as Rewards via Adversarial Co-Evolution for LLM Reinforcement Learning](https://arxiv.org/html/2606.23038v1) | 2026-06-23 | policy与rubric生成器在每训练步adversarial共演化，改变static scorer饱和/外部judge依赖。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-RLHF，[Ch31动态评价prompt后](../../../../books/part-04-training-system/31-rlhf.md)；R43/R45实际POST。 |
| [Attention-Spectrum Regularization for Replay-Free Continual Multimodal LLMs](https://arxiv.org/html/2606.23063v1) | 2026-06-23 | 保存skill条件attention谱prototype、以phase-invariant谱漂移正则约束新任务更新，替代保旧teacher/replay；新增的是需保存的retention状态及其sufficiency条件，不需普遍不遗忘。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-SFT，[Ch29顺序适配之后](../../../../books/part-04-training-system/29-sft.md) |
| [DART: Draft-Agreement Routing for Training-Free Adaptive Thinking Budgets in Hybrid Reasoning Models](https://arxiv.org/html/2606.23181v1) | 2026-06-23 | 新增是两份draft agreement触发模式与entropy分预算的局部router规则；本次仅保不用标签训练的具体实现分支，不将同源多样本agreement成熟思路或预算曲线计作新机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是两份draft agreement触发模式与entropy分预算的局部router规则；本次仅保不用标签训练的具体实现分支，不将同源多样本agreement成熟思路或预算曲线计作新机制。 |
| [Exposing the Illusion of Erasure in Knowledge Editing for LLMs](https://arxiv.org/html/2606.23276v1) | 2026-06-23 | 参数编辑后旧知识可被adversarial elicitation恢复，修正输出压制等于知识擦除的采用边界。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29 ETW/noun-dependency/EMDU](../../../../books/part-04-training-system/29-sft.md)；R37通过。 |
| [IOI: Decoupling Kinematics and Physics for Interactive World Models](https://arxiv.org/html/2606.23296v1) | 2026-06-23 | 解析kinematics提供确定轨迹、生成器负责交互外观，改变纯data-driven世界模型的控制接口。 2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25 Kinema4D后](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [GRINQH: Graded Input-based Quantization Hierarchy for Efficient LLM Generation](https://arxiv.org/html/2606.23419v1) | 2026-06-23 | decode按activation动态分precision并用nested layout/kernel消费，改变静态bits与phase执行的绑定。 2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49 动态channel之后](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [The Energy Consumption of Transformer Fine-Tuning: A Roofline-Inspired Scaling Model](https://arxiv.org/html/2606.23546v1) | 2026-06-23 | 用实际并行speedup修正compute/memory proxy到设备能耗的映射；会改变以参数/GPU-hours直推energy的规划模型，需审校准/外推和预测误差而不是把roofline名称计增量。 1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-COST，[Ch70利用率/测量/归因/idle具体链](../../../../books/part-06-ai-infrastructure/70-cost.md)；R40通过。 |
| [SVD-Surgeon: Optimal Singular-Value Surgery for Large Language Model Compression](https://arxiv.org/html/2606.23568v1) | 2026-06-23 | 把被截singular值造成的二阶loss扰动分配给保留singular值补偿，并据此给prune saliency；新增的是固定factorization下仍可改系数的operator，不等通用最优也可入选。 2 + 1 + 2 = 5 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49 BSI之后](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Kamera: Unified Position-Invariant Multimodal KV Cache for Training-Free Reuse](https://arxiv.org/html/2606.23581v1) | 2026-06-23 | RoPE relocation之外还需跨chunk conditioning patch，single-hop命中不足以验收multihop KV复用。 2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45 因果repair之后](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Scaling Linear Mode Connectivity and Merging to Billion Parameter Pretrained Transformers](https://arxiv.org/html/2606.23607v1) | 2026-06-23 | 对称变换与双端点联合对齐分开函数等价与Euclidean插值路径，改变直接weight merge可行条件。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-CHECKPOINT，[Ch35转换重验之后](../../../../books/part-04-training-system/35-checkpoint.md) |
| [dVLA-RL: Reinforcement Learning over Denoising Trajectories for Discrete Diffusion Vision-Language-Action Models](https://arxiv.org/html/2606.23623v1) | 2026-06-23 | 最终action marginal难算时改用denoising path surrogate，必须核参数相关selector项及终态策略资格。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26隐变量条件density](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，交接Ch24 masked-selector理论；R47通过。 |
| [Flatness Preserves Instruction Following in Vision-Language-Action Models](https://arxiv.org/html/2606.23641v1) | 2026-06-23 | 新增是同robot数据下采用SAM/选择性sharpness的局部训练recipe与instruction-following证据；本次记录该VLA适配选择，不将成熟flatness优化方法本身再计新学习机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是同robot数据下采用SAM/选择性sharpness的局部训练recipe与instruction-following证据；本次记录该VLA适配选择，不将成熟flatness优化方法本身再计新学习机制。 |
| [What Shapes Emergent Misalignment? Insights from Training Dynamics, Model Priors, and Data](https://arxiv.org/html/2606.20814v1) | 2026-06-23 | 相近或更低fine-tuning loss未找到更好broad alignment，pretrain/instruct priors预测后续差异，限制loss代理解释。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29语境捷径/trait-prompt与风险probe具体段](../../../../books/part-04-training-system/29-sft.md)；R46实际NC。 |
| [FOCA: Future-Oriented Conditioning for Data-Efficient Vision-Language-Action Adaptation](https://arxiv.org/html/2606.20867v1) | 2026-06-23 | future latent交互预测与goal observation对齐支持action-free co-training，改变few-shot VLA额外监督接口。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26 WAM/future/occupancy具体段](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40通过。 |
| [Comparing Transformers and Hybrid Models at the Token Level](https://arxiv.org/html/2606.20936v1) | 2026-06-23 | matched token对照使hybrid状态语义收益与attention复制/闭括号优势分离，不以平均loss判普遍替代。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22 Hybrid首两段及Olmo预算两段](../../../../books/part-02-model/22-long-context.md) |
| [Grouped Query Experts: Mixture-of-Experts on GQA Self-Attention](https://arxiv.org/html/2606.20945v1) | 2026-06-23 | GQA保持dense KV、仅稀疏激活query-head experts，区分query compute与KV-cache预算。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-MULTI-HEAD-ATTENTION，[Ch15 SQA之后](../../../../books/part-02-model/15-multi-head-attention.md) |
| [Right Knowledge, Wrong Answer: Test-Time Steering for Temporal Fact Conflicts in Open-Weight Language Models](https://arxiv.org/html/2606.20959v1) | 2026-06-23 | 新增是temporal-conflict检测、层定位和newer-fact方向steering的局部流程；本次记录该activation-control实现，不额外采用为新事实来源或通用知识更新机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是temporal-conflict检测、层定位和newer-fact方向steering的局部流程；本次记录该activation-control实现，不额外采用为新事实来源或通用知识更新机制。 |
| [UNITY: Attention Flow Networks for Adaptive Conditioning in Diffusion](https://arxiv.org/html/2606.20971v1) | 2026-06-23 | 新增是universal→specialized两阶段adapter与spatial/channel flow fusion的局部结构；本次记录该复合conditioning实现，不把shared/specialized训练的成熟原则重新计重要机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是universal→specialized两阶段adapter与spatial/channel flow fusion的局部结构；本次记录该复合conditioning实现，不把shared/specialized训练的成熟原则重新计重要机制。 |
| [AdaMem: Learning What to Remember for Personalized Long-Horizon LLM Agents](https://arxiv.org/html/2606.21144v1) | 2026-06-23 | 新增是role-specific自然语言memory policy随周级QA作patch/rollback的局部写入控制器；本次只记录这套personalization实现，不将已有write-control/反馈rollback原则计新长期机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是role-specific自然语言memory policy随周级QA作patch/rollback的局部写入控制器；本次只记录这套personalization实现，不将已有write-control/反馈rollback原则计新长期机制。 |
| [An Empirical Study of OpenPangu Quantization on Ascend NPUs](https://arxiv.org/html/2606.21257v1) | 2026-06-23 | 统一Ascend/OpenPangu校准下model-size与位宽质量反转/W4A4非有限结果，限制GPU量化经验的直接迁移。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49粒度/HiFloat/aggregate与Recovery](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；R39通过。 |
| [ARCO: Adaptive Rubric with Co-Evolution for Multi-Step LLM-Based Agents](https://arxiv.org/html/2606.21262v1) | 2026-06-23 | 同backbone rubric/score双head与step-sum到terminal约束改变step reward构造及共演化训练责任。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-RLHF，[Ch31生成式RM后](../../../../books/part-04-training-system/31-rlhf.md)；R43/R45实际POST。 |
| [Factual Retrieval in LLMs Is a Redundant, Distributed and Non-Contiguous Process](https://arxiv.org/html/2606.21345v1) | 2026-06-23 | iterative patching得到多个不连续可替代fact path，限制单层定位等于唯一知识存取位置的解释。 2 + 1 + 2 = 5 | 深入完成 | 整合：WORLDVIEW-LLM-INTELLIGENCE，[Ch8 probe后](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)；R37/R38真实POST通过。 |
| [NAC: Neural Action Codec for Vision-Language-Action Models](https://arxiv.org/html/2606.21372v1) | 2026-06-23 | action codec借音频架构但替换mel loss，区分kinematic fidelity与audio perceptual目标，改变tokenizer/decoder接口。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26 codec/ActionCodec具体链](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40通过。 |
| [Does Mixture-of-Experts Actually Help Inference on Consumer and Edge Hardware? An Empirical Study](https://arxiv.org/html/2606.21428v1) | 2026-06-23 | 同active参数MoE在两个设备实测更慢/更耗能，按total footprint、dispatch与KV压力而非仅FLOPs选模型。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-MOE，[Ch21 通信/推理成本完整段](../../../../books/part-02-model/21-moe.md) |
| [Fast-TurboQuant: A Multiplier-Free Online Vector Quantization Approach](https://arxiv.org/html/2606.21448v1) | 2026-06-23 | 新增是用成熟FJLT/Rademacher/FWHT替换dense随机投影以及padding的局部实现取舍；本次保具体算术/维度变化，不把成熟变换的复杂度本身计新量化机制或LLM KV实测证据。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是用成熟FJLT/Rademacher/FWHT替换dense随机投影以及padding的局部实现取舍；本次保具体算术/维度变化，不把成熟变换的复杂度本身计新量化机制或LLM KV实测证据。 |
| [Breaking chains with trees: Deep learning with $\mathcal{O}(\log N)$ parallel time complexity](https://arxiv.org/html/2606.21497v1) | 2026-06-23 | 层树状local objectives替代完整backprop依赖，需区分理想parallel depth与真实训练/通信成本。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28局部学习](../../../../books/part-04-training-system/28-pretraining.md)；R39/R41真实POST通过。 |
| [A Stitch in Time Saves Nine: Preserving Policy Compatibility Under Perception Updates in End-to-End Autonomous Driving](https://arxiv.org/html/2606.21509v1) | 2026-06-23 | perception更新后保持policy冻结，用轻量latent stitcher恢复consumer兼容；sensor/domain/initialization变化与重训成本对照可能修正必须全policy重训的判断，非普遍保证也应审。 1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26 consumer contract/encoder-action瓶颈](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40通过。 |
| [Compressing Observation History into Agent Memory: Distilling Transformers into Recurrent Transformers](https://arxiv.org/html/2606.21562v1) | 2026-06-23 | 教师显式fixed bottleneck监督recurrent memory，改变全历史teacher到固定状态student的压缩责任。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22固定state首段后](../../../../books/part-02-model/22-long-context.md)；R48/R50实际POST。 |
| [EvoEmbedding: Evolvable Representations for Long-Context Retrieval and Agentic Memory](https://arxiv.org/html/2606.21649v1) | 2026-06-23 | recurrent latent memory改变context-conditioned embedding与query目标，检索表示不再只是静态片段编码。 2 + 1 + 2 = 5 | 深入完成 | 整合：AGENT-RAG，[Ch76 contextual encoding后](../../../../books/part-07-agent/76-rag.md)；R47/R48实际POST。 |
| [When Compression Helps and When It Hurts: Condition-Aware Analysis of Chain-of-Thought Distillation](https://arxiv.org/html/2606.21704v1) | 2026-06-23 | 解耦pruning granularity/rewrite/压缩预算发现领域反转及训练短不等推理短，改变CoT压缩费用假设。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-SFT，[Ch29 CATS与reasoning×thinking协议](../../../../books/part-04-training-system/29-sft.md)；R32具体NC通过。 |
| [Beyond the Next Step: Variable-Length Latent World Models for Long-Horizon Planning](https://arxiv.org/html/2606.21775v1) | 2026-06-23 | 用可变长度action sequence直接预测终点latent，替代单步递归rollout并显式长程训练/规划合同。 2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25 latent限制后](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；R32/R33真实POST通过。 |
| [When to Plan, When to Polish: Noise Level as a Granularity Axis for Diffusion Language Models](https://arxiv.org/html/2606.21802v1) | 2026-06-23 | noise level控制训练corruption与commit granularity，而非添加显式planner；需分别验训练/部署路径。 2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24 locality后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R47/R48实际POST。 |
| [Test-Time Training with Next-Token Prediction](https://arxiv.org/html/2606.21803v1) | 2026-06-23 | 用下一位置contextual hidden state监督fast-weight write，改变local proxy与NTP因果目标之间的匹配。 2 + 1 + 2 = 5 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22写入目标](../../../../books/part-02-model/22-long-context.md)；R39/R41真实POST通过。 |
| [UniRank: Unified Rank Allocation for Low-Rank LLM Compression](https://arxiv.org/html/2606.21847v1) | 2026-06-23 | 新增是local singular energy与global module cosine组合的rank打分及分解权重上的LoRA实现；本次保局部allocation/update配方，不将全局rank预算或避免二次截断成熟约束再计重要机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是local singular energy与global module cosine组合的rank打分及分解权重上的LoRA实现；本次保局部allocation/update配方，不将全局rank预算或避免二次截断成熟约束再计重要机制。 |
| [Keyless Attention: Value-Space Routing and Value-Only Caching for Efficient Transformers](https://arxiv.org/html/2606.21848v1) | 2026-06-23 | 去掉K projection、value-space routing耦合寻址与取值，改变cache表示而非仅压KV bits。 2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-SELF-ATTENTION，[Ch14 Q/K/V坐标之后](../../../../books/part-02-model/14-self-attention.md) |
| [CoRDE: Concept-Prior Routed Diffusion Experts for Structural Generalization in Robot Manipulation](https://arxiv.org/html/2606.21935v1) | 2026-06-23 | 新增是concept→responsibility软映射/entropy控制与shared LoRA experts的局部diffusion-policy组合；本次保该router实现，不将semantic prior、变分分解或低秩专家成熟原则再计重要机制。 1 + 1 + 2 = 4 | 已关闭 | 仅报告：新增是concept→responsibility软映射/entropy控制与shared LoRA experts的局部diffusion-policy组合；本次保该router实现，不将semantic prior、变分分解或低秩专家成熟原则再计重要机制。 |
| [CoDMD: Copula-aware Distribution Matching Distillation for Fast Video Generation](https://arxiv.org/html/2606.21982v1) | 2026-06-23 | 原DMD已有joint score下新增pooling关系矩阵的显式batch/frame代理约束，比较同NFE语义/运动取舍。 2 + 1 + 2 = 5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24 logdet后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R47/R48实际POST。 |
| [Prefix-Guided On-Policy Distillation: Mining Golden Trajectories from Rollouts](https://arxiv.org/html/2606.21994v1) | 2026-06-23 | 固定prefix probe的teacher/student overlap决定是否续长rollout，改变OPD每候选等预算规则。 2 + 1 + 2 = 5 | 深入完成 | 整合：TRAIN-RLHF，[Ch31 ReNIO后](../../../../books/part-04-training-system/31-rlhf.md)；R32/R33真实POST通过。 |
| [Sol Video Inference Engine: Agent-Native Full-Stack Acceleration Framework for Efficient Video Generation](https://arxiv.org/html/2606.23743v1) | 2026-06-24T08:00:00+08:00 | INFER-TENSORRT-LLM；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[目标章](../../../../books/part-05-inference-system/49-tensorrt-llm.md)“从局部结果到可执行的系统边界”下“video inference optimization 应把 graph transformation、kernel/execution plan、memory schedule 与 serving config 绑定同一可重建 artifact”段落 |
| [ESAA-Conversational: An Event-Sourced Memory Layer for Continuity, Handoff, and Curation Across Heterogeneous LLM Coding Agents](https://arxiv.org/html/2606.23752v1) | 2026-06-24T08:00:00+08:00 | AGENT-MEMORY；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-MEMORY，[目标章](../../../../books/part-07-agent/77-memory.md)“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery” |
| [Cryptographic certificates of validity for trustworthy AI](https://arxiv.org/html/2606.23768v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [From Task-Guided Conversational Graphs to Goal-Oriented Dialogue Runtimes](https://arxiv.org/html/2606.23797v1) | 2026-06-24T08:00:00+08:00 | AGENT-WORKFLOW；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[目标章](../../../../books/part-07-agent/81-workflow.md)“Template、Realized Graph 与 Trace 不是同一个对象” |
| [Do LLM Attribution Metrics Transfer? Auditing Retrieval-Augmented Generation Evaluation Across Datasets and Constructs](https://arxiv.org/html/2606.23915v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-EVALUATION-SYSTEM；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[目标章](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)“Evaluation Identity 必须包含 Harness 与 Environment” |
| [RIFT-Bench: Dynamic Red-teaming For Agentic AI Systems](https://arxiv.org/html/2606.23927v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [When Retrieval Metrics Mislead: Measuring Policy Signal in Long-Horizon Tool-Use Agents](https://arxiv.org/html/2606.23937v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-EVALUATION-SYSTEM；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[目标章](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)“Evaluation Identity 必须包含 Harness 与 Environment” |
| [Forget Without Compromise: Nexus Sampling for Streaming KV-Cache Eviction Under Fixed Budgets](https://arxiv.org/html/2606.23961v1) | 2026-06-24T08:00:00+08:00 | INFER-KV-CACHE；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[目标章](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)“从不可逆 Eviction 到可恢复的分层 Recall” |
| [The Serialized Bridge: Understanding and Recovering LLM Serving Performance under Blackwell GPU Confidential Computing](https://arxiv.org/html/2606.23969v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [Maestro Order: A Model-Agnostic Orchestration Harness](https://arxiv.org/html/2606.23983v1) | 2026-06-24T08:00:00+08:00 | AGENT-PLATFORM；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[目标章](../../../../books/part-07-agent/84-agent-platform.md)“Agent Runtime State Machine；Harness、Protocol 与 Credit 都是 Platform-owned Artifact” |
| [You Don't Need to Run Every Eval](https://arxiv.org/html/2606.24020v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-EVALUATION-SYSTEM；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[目标章](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)“Evaluation Identity 必须包含 Harness 与 Environment” |
| [RoPE-Aware Bit Allocation for KV-Cache Quantization](https://arxiv.org/html/2606.24033v1) | 2026-06-24T08:00:00+08:00 | INFER-KV-CACHE；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[目标章](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)“从不可逆 Eviction 到可恢复的分层 Recall” |
| [When Top-1 Fails: Calibrating LoRA Monitors for Masked Diffusion LMs](https://arxiv.org/html/2606.24119v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-MONITORING；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-MONITORING，[目标章](../../../../books/part-06-ai-infrastructure/67-monitoring.md)“calibration-bound sensor、direct profile fallback 与 monitor 不拥有 truth/commit” |
| [Holistic Data Scheduler for LLM Pre-training via Multi-Objective Reinforcement Learning](https://arxiv.org/html/2606.24133v1) | 2026-06-24T08:00:00+08:00 | TRAIN-DATA；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：TRAIN-DATA，[目标章](../../../../books/part-04-training-system/27-data.md)“Data Mixture 应先被当作交互实验，而不是比例预测” |
| [AsyncOPD: How Stale Can On-Policy Distillation Be?](https://arxiv.org/html/2606.24143v1) | 2026-06-24T08:00:00+08:00 | TRAIN-DISTRIBUTED-TRAINING；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING，[目标章](../../../../books/part-04-training-system/36-distributed-training.md)“异步训练必须分开 Throughput、Freshness 与 Objective Ownership” |
| [Metis: Bridging Text and Code Memory for Self-Evolving Agents](https://arxiv.org/html/2606.24151v1) | 2026-06-24T08:00:00+08:00 | AGENT-MEMORY；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-MEMORY，[目标章](../../../../books/part-07-agent/77-memory.md)“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery” |
| [AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming](https://arxiv.org/html/2606.24245v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [LemonHarness Technical Report](https://arxiv.org/html/2606.24311v1) | 2026-06-24T08:00:00+08:00 | AGENT-PLATFORM；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[目标章](../../../../books/part-07-agent/84-agent-platform.md)“Agent Runtime State Machine；Harness、Protocol 与 Credit 都是 Platform-owned Artifact” |
| [Securing LLM-Agent Long-Term Memory Against Poisoning: Non-Malleable, Origin-Bound Authority with Machine-Checked Guarantees](https://arxiv.org/html/2606.24322v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [Poisoned Playbooks: Demystifying Knowledge Poisoning Effects on AI Security Agents](https://arxiv.org/html/2606.24402v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [Natural Identifiers for Privacy and Data Audits in Large Language Models](https://arxiv.org/html/2606.24408v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-SECURITY；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md)“Canonical Action 与 Effect-time Authorization” |
| [Escaping the Self-Confirmation Trap: An Execute-Distill-Verify Paradigm for Agentic Experience Learning](https://arxiv.org/html/2606.24428v1) | 2026-06-24T08:00:00+08:00 | AGENT-MEMORY；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-MEMORY，[目标章](../../../../books/part-07-agent/77-memory.md)“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery” |
| [CompressKV: Semantic-Retrieval-Guided KV-Cache Compression for Resource-Efficient Long-Context LLM Inference](https://arxiv.org/html/2606.24467v1) | 2026-06-24T08:00:00+08:00 | INFER-KV-CACHE；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[目标章](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)“从不可逆 Eviction 到可恢复的分层 Recall” |
| [CrossPool: Efficient Multi-LLM Serving for Cold MoE Models through KV-Cache and Weight Disaggregation](https://arxiv.org/html/2606.24506v1) | 2026-06-24T08:00:00+08:00 | INFER-GPU-MEMORY；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY，[目标章](../../../../books/part-05-inference-system/54-gpu-memory.md)“GPU memory lifecycle、precision/materialization 与条件化共存” |
| [Governed Shared Memory for Multi-Agent LLM Systems](https://arxiv.org/html/2606.24535v1) | 2026-06-24T08:00:00+08:00 | AGENT-MEMORY；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-MEMORY，[目标章](../../../../books/part-07-agent/77-memory.md)“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery” |
| [GUI vs. CLI: Execution Bottlenecks in Screen-Only and Skill-Mediated Computer-Use Agents](https://arxiv.org/html/2606.24551v1) | 2026-06-24T08:00:00+08:00 | AGENT-TOOL-CALLING；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[目标章](../../../../books/part-07-agent/78-tool-calling.md)“模型输出只是 Proposal；Tool Result 之后还需要独立的 Outcome Contract” |
| [Toward Self-Evolution-Ready Workflow Harnesses: A Reversible Migration Path and Convertibility Taxonomy for Expert LLM Pipelines](https://arxiv.org/html/2606.24598v1) | 2026-06-24T08:00:00+08:00 | AGENT-WORKFLOW；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[目标章](../../../../books/part-07-agent/81-workflow.md)“Template、Realized Graph 与 Trace 不是同一个对象” |
| [SAFARI: Scaling Long Horizon Agentic Fault Attribution via Active Investigation](https://arxiv.org/html/2606.24626v1) | 2026-06-24T08:00:00+08:00 | PLATFORM-TRACE；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-TRACE，[目标章](../../../../books/part-06-ai-infrastructure/69-trace.md)“provenance/evidence 不等于 truth” |
| [Are We Ready For An Agent-Native Memory System?](https://arxiv.org/html/2606.24775v1) | 2026-06-24T08:00:00+08:00 | AGENT-MEMORY；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-MEMORY，[目标章](../../../../books/part-07-agent/77-memory.md)“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery” |

## 4. 证据与知识整合

### [Tapered Language Models](https://arxiv.org/html/2606.23670v1)

本次补窗新增，`2026-06-23`；`2 + 1 + 2 = 5`，因实际知识差额深入审阅完成。精确v1 §2.3/3.1–3.3/6支持固定总宽度预算下将MLP容量前移，不证明更优于所有scale/recipe或墙钟免费；440M选参后迁至760M/1.3B，未披露具体accelerator型号。机制、关键对照、限制及日期原字段见[Source §4](../_sources/daily-20260624/SUPPLEMENT_20261030.md#260623670v1--tapered-language-models)。整合至`MODEL-FFN`：[Ch16“参数量与 FLOPs”](../../../../books/part-02-model/16-feed-forward-mlp.md#参数量与-flops)，在单层成本后明确跨深度预算分配与执行形状/训练成本。root R1–R3独立准入、必要证据、PRE及真实POST通过；未核代码或复现。

### [Scheduling Thoughts: Learning the Order of Thought in Diffusion Language Models](https://arxiv.org/html/2606.23567v1)

本次补窗新增，`2026-06-23`；`2 + 1 + 2 = 5`，实际差额深入完成。精确v1 §3–4/6/Limitations将冻结denoiser下gold-path likelihood的policy训练，与随后固定已学policy再训练denoiser分开；联合KL界依赖理想条件，不保证任意frozen模型、部署轨迹或答案正确。二阶段Sudoku97.5%不能全归给位置policy；额外训练/forward与teacher-forcing偏移保留。Source见[§4](../_sources/daily-20260624/SUPPLEMENT_20261030.md#260623567v1--scheduling-thoughts)。整合至`MULTIMODAL-GENERATIVE-PARADIGMS`：[Ch24“Masked generation”](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置)，DPRM后、Gt-Margin前。root实际POST通过；未核代码或复现。

### [Understanding Parallel Samplers in Masked Diffusion via Random Walks on Graphs](https://arxiv.org/html/2606.22976v1)

本次补窗新增，`2026-06-23`；`2 + 1 + 2 = 5`，因具体理论差额深入完成。精确v1 §3–4/6–7给出熵优先/随机并行随图结构互换优势的反例，并在访问条件精确、已揭示长至少k的separator下使order-k各interval条件独立；块内逐坐标重新condition，块间才并行，深度`O(k*(1+log(L/k)))`。语言仅OWT启发迁移，AR主要质量仍强，不借Oct7 v2 reasoning实验或把NFE当墙钟。Source见[§4](../_sources/daily-20260624/SUPPLEMENT_20261030.md#260622976v1--understanding-parallel-samplers)。整合至同一Ch24 owner，在entropy-sum理论后/pivot前。root实际POST通过；未核实现或复现。

### [HyperQuant: A Rate-Distortion-Optimal Quantization Pipeline for Large Language and Diffusion Models](https://arxiv.org/html/2606.23406v1)

Hadamard/晶格/熵编码与KV内积无偏校正结合，需重新比较表示bits与可执行Tensor-Core路径。 1 + 2 + 2 = 5，深入完成。必要机制、对照、反侧及具体owner比较见[本次Source §6](../_sources/daily-20260624/SUPPLEMENT_20261030.md#6-第二批五项必要-source-与具体-books-提案)。整合：INFER-TENSORRT-LLM，[Ch49规则码流](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；root R6必要证据/PRE、R8实际POST通过（22942为R6具体已有覆盖，无需保存）。不授未披露配置、代码核验或复现。

### [SpotAttention: Plug-In Block-Sparse Routing for Pretrained Long-Context Transformers](https://arxiv.org/html/2606.22874v1)

冻结主干的蒸馏selector输出分布，改变稀疏候选选择及自适应预算接口。 2 + 1 + 2 = 5，深入完成。必要机制、对照、反侧及具体owner比较见[本次Source §6](../_sources/daily-20260624/SUPPLEMENT_20261030.md#6-第二批五项必要-source-与具体-books-提案)。整合：MODEL-LONG-CONTEXT，[Ch22 selector分布与读取预算](../../../../books/part-02-model/22-long-context.md)；root R6必要证据/PRE、R8实际POST通过（22942为R6具体已有覆盖，无需保存）。不授未披露配置、代码核验或复现。

### [Understanding Knowledge Distillation in Post-Training: When It Helps and When It Fails](https://arxiv.org/html/2606.22942v1)

数据量与teacher强度交互使KD相对SFT收益反转，改变是否蒸馏及teacher选择。 2 + 1 + 2 = 5，标准完成。必要机制、对照、反侧及具体owner比较见[本次Source §6](../_sources/daily-20260624/SUPPLEMENT_20261030.md#6-第二批五项必要-source-与具体-books-提案)。已有覆盖：TRAIN-SFT，[Ch29 Distillation不是Teacher越强越好首完整段](../../../../books/part-04-training-system/29-sft.md)；root R6必要证据/PRE、R8实际POST通过（22942为R6具体已有覆盖，无需保存）。不授未披露配置、代码核验或复现。

### [ReNIO: Reweighting Negative Trajectory Importance for LLM On-Policy Distillation](https://arxiv.org/html/2606.23104v1)

错误SGO与正确SGO监督不对称，prefix概率比加权改变OPD预算和样本选择。 2 + 1 + 2 = 5，深入完成。必要机制、对照、反侧及具体owner比较见[本次Source §6](../_sources/daily-20260624/SUPPLEMENT_20261030.md#6-第二批五项必要-source-与具体-books-提案)。整合：TRAIN-RLHF，[Ch31 Prefix OPD之后](../../../../books/part-04-training-system/31-rlhf.md)；root R6必要证据/PRE、R8实际POST通过（22942为R6具体已有覆盖，无需保存）。不授未披露配置、代码核验或复现。

### [Learning at the Right Pace: Adaptive Data Scheduling Improves LLM Reinforcement Learning](https://arxiv.org/html/2606.22305v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是cluster级与cluster内边界采样两个已有控制量的局部组合，实现上替换uniform采样；本次只记录该具体data-scheduler配方，不把组合或均值提升再计成新的课程学习原则。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [What are Key Factors for Updates in RL for LLM Reasoning?](https://arxiv.org/html/2606.22570v1)

每rollout梯度步数经importance-ratio/clipping改变token更新归属，需按off-policy程度比较clip规则。 2 + 1 + 2 = 5，深入完成。必要机制、对照、反侧及具体owner比较见[本次Source §6](../_sources/daily-20260624/SUPPLEMENT_20261030.md#6-第二批五项必要-source-与具体-books-提案)。整合（原同ID正文窄纠，不重复新I）：TRAIN-GRPO，[Ch33原绑定](../../../../books/part-04-training-system/33-grpo.md)；root R6必要证据/PRE、R8实际POST通过（22942为R6具体已有覆盖，无需保存）。不授未披露配置、代码核验或复现。

### [Compression and Retrieval: Implicit Memory Retrieval for Video World Models](https://arxiv.org/html/2606.23105v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是viewpoint位置条件与context-compression网络构成的具体attention-memory实现；本次保留这一局部表示/检索配方，不采用为新的persistent-state或scene记忆有效性解释。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [Breaking the Likelihood Trap: Variance-Calibrated Modulation for Large Language Model Decoding](https://arxiv.org/html/2606.22511v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是PMI项与按logit标准差缩放的重复惩罚放在truncation前的局部打分规则；记录该采样实现替代，但不进一步采用为新的校准理论或一般多样性机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [Orthogonal Representation Editing: Decoupling Semantic Entanglement in Batch Knowledge Editing of LLMs](https://arxiv.org/html/2606.22627v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是共同semantic子空间的orthogonal编辑向量和gated head组合；本次仅保局部batch-edit实现，不以接口描述建立重要的新事实存储/擦除或干扰边界。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [RaMem: Contextual Reinstatement for Long-term Agentic Memory](https://arxiv.org/html/2606.22844v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是episodic字段、query recall条件与context-preserved synthesis的pipeline实现；本次只记录该局部检索条件化配方，时间/provenance有效性本身是已成熟原则，不重复计重要机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [DART: Draft-Agreement Routing for Training-Free Adaptive Thinking Budgets in Hybrid Reasoning Models](https://arxiv.org/html/2606.23181v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是两份draft agreement触发模式与entropy分预算的局部router规则；本次仅保不用标签训练的具体实现分支，不将同源多样本agreement成熟思路或预算曲线计作新机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [Flatness Preserves Instruction Following in Vision-Language-Action Models](https://arxiv.org/html/2606.23641v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是同robot数据下采用SAM/选择性sharpness的局部训练recipe与instruction-following证据；本次记录该VLA适配选择，不将成熟flatness优化方法本身再计新学习机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [Right Knowledge, Wrong Answer: Test-Time Steering for Temporal Fact Conflicts in Open-Weight Language Models](https://arxiv.org/html/2606.20959v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是temporal-conflict检测、层定位和newer-fact方向steering的局部流程；本次记录该activation-control实现，不额外采用为新事实来源或通用知识更新机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [UNITY: Attention Flow Networks for Adaptive Conditioning in Diffusion](https://arxiv.org/html/2606.20971v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是universal→specialized两阶段adapter与spatial/channel flow fusion的局部结构；本次记录该复合conditioning实现，不把shared/specialized训练的成熟原则重新计重要机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [AdaMem: Learning What to Remember for Personalized Long-Horizon LLM Agents](https://arxiv.org/html/2606.21144v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是role-specific自然语言memory policy随周级QA作patch/rollback的局部写入控制器；本次只记录这套personalization实现，不将已有write-control/反馈rollback原则计新长期机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [Fast-TurboQuant: A Multiplier-Free Online Vector Quantization Approach](https://arxiv.org/html/2606.21448v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是用成熟FJLT/Rademacher/FWHT替换dense随机投影以及padding的局部实现取舍；本次保具体算术/维度变化，不把成熟变换的复杂度本身计新量化机制或LLM KV实测证据。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [UniRank: Unified Rank Allocation for Low-Rank LLM Compression](https://arxiv.org/html/2606.21847v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是local singular energy与global module cosine组合的rank打分及分解权重上的LoRA实现；本次保局部allocation/update配方，不将全局rank预算或避免二次截断成熟约束再计重要机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [CoRDE: Concept-Prior Routed Diffusion Experts for Structural Generalization in Robot Manipulation](https://arxiv.org/html/2606.21935v1)

已核精确v1身份、完整题摘/history、同事件去重及holiday最早界＋精确DOI registered最晚界全落Jun23BJT。新增是concept→responsibility软映射/entropy控制与shared LoRA experts的局部diffusion-policy组合；本次保该router实现，不将semantic prior、变分分解或低秩专家成熟原则再计重要机制。 1+1+2=4，已关闭/仅报告；root R7独立实际批准该最小判断。不称Methods完成，不采用未审数字或一般机制宣传。

### [Does Mixture-of-Experts Actually Help Inference on Consumer and Edge Hardware? An Empirical Study](https://arxiv.org/html/2606.21428v1)

2026-06-23；2+2+2=6，标准完成。单模型端侧对照不签架构因果，表3排序冲突、驻留≠每tokentraffic、插桩扰动和仅Jetson能耗保留。 必要Source/具体owner比较见[补查 §7](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。已有覆盖：MODEL-MOE，[Ch21 通信/推理成本完整段](../../../../books/part-02-model/21-moe.md)；root R10必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [Keyless Attention: Value-Space Routing and Value-Only Caching for Efficient Transformers](https://arxiv.org/html/2606.21848v1)

2026-06-23；2+2+2=6，深入完成。value-routing受训替代，保Value投影满秩/多head子空间、位置接口未闭和小语料任务反退。 必要Source/具体owner比较见[补查 §10](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：MODEL-SELF-ATTENTION，[Ch14 Q/K/V坐标之后](../../../../books/part-02-model/14-self-attention.md)；root R13/R15必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [PolicyTrim: Boosting Intrinsic Policy Efficiency of Vision-Language-Action Models](https://arxiv.org/html/2606.22540v1)

2026-06-23；2+2+2=6，深入完成。可靠chunk尾部与physicalstep目标分责，保成功门控、固定H/重预训和调用数不等墙钟。 必要Source/具体owner比较见[补查 §7](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：MULTIMODAL-EMBODIED-VLA，[Ch26 Action Chunk时间契约](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；root R10/R12必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [ScalingAttention: Discovering Intrinsic Sparse Attention Topology for Video Diffusion Transformers](https://arxiv.org/html/2606.23019v1)

2026-06-23；2+2+2=6，深入完成。calibration union支持与离线layer/timestep计划，非直接weights证明或onlineoracle，保粗tile反退与offline全费。 必要Source/具体owner比较见[补查 §10](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：INFER-TENSORRT-LLM，[Ch49 细粒度attention之后](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；root R13/R15必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [IOI: Decoupling Kinematics and Physics for Interactive World Models](https://arxiv.org/html/2606.23296v1)

2026-06-23；2+2+2=6，深入完成。canonical三视图把显式extrinsics转learned mapping，保GToracle/非lossless与接触/真实evaluator限制。 必要Source/具体owner比较见[补查 §8](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：MULTIMODAL-WORLD-MODELS，[Ch25 Kinema4D后](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；root R11/R14必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [GRINQH: Graded Input-based Quantization Hierarchy for Efficient LLM Generation](https://arxiv.org/html/2606.23419v1)

2026-06-23；2+2+2=6，深入完成。activation分档/bitplanes，保bmax驻留、reference-v-kernel、Prefill-v-Decode及部分档反慢。 必要Source/具体owner比较见[补查 §8](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：INFER-TENSORRT-LLM，[Ch49 动态channel之后](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；root R11/R14必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [Kamera: Unified Position-Invariant Multimodal KV Cache for Training-Free Reuse](https://arxiv.org/html/2606.23581v1)

2026-06-23；2+2+2=6，深入完成。feature低rank conditioning Δ与RoPE分责，保forming forward/SVD、新antecedent重形成和stale有害。 必要Source/具体owner比较见[补查 §9](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：INFER-KV-CACHE，[Ch45 因果repair之后](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；root R11/R14必要证据/具体判断及actualPOST通过（21428为NC，无Book保存）。未核代码或复现，不授生产SLO。

### [Comparing Transformers and Hybrid Models at the Token Level](https://arxiv.org/html/2606.20936v1)

2026-06-23；2+1+2=5，标准完成。matched pair逐token描述与synthetic反向支持分state-query/显式copy评价，不把平均NLL或tag proxy当普遍架构因果。 具体Source/owner见[本次 §15](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。已有覆盖：MODEL-LONG-CONTEXT，[Ch22 Hybrid首两段及Olmo预算两段](../../../../books/part-02-model/22-long-context.md)；root R21/R23独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Grouped Query Experts: Mixture-of-Experts on GQA Self-Attention](https://arxiv.org/html/2606.20945v1)

2026-06-23；2+1+2=5，深入完成。参与的heads由token选择，kG数量固定；9/16实际计算、KV不变和joint消融边界保留。 具体Source/owner见[本次 §12](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：MODEL-MULTI-HEAD-ATTENTION，[Ch15 SQA之后](../../../../books/part-02-model/15-multi-head-attention.md)；root R16/R19独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Asymptotic Signal Subspace Recovery in Softmax Attention Models](https://arxiv.org/html/2606.22406v1)

2026-06-23；2+1+2=5，深入完成。球面query/fresh Gaussian方向学习与总读取mass分责；不签完整SGA定理，Cor1索引反置不抄。 具体Source/owner见[本次 §15](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：MODEL-SELF-ATTENTION，[Ch14 15923之后](../../../../books/part-02-model/14-self-attention.md)；root R25/R27独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Interleaved Speech Language Models Latently Work In Text](https://arxiv.org/html/2606.22473v1)

2026-06-23；2+1+2=5，深入完成。speech latent可读文本是max span/layer/topK诊断，非必经先转写因果；高interleave与知识相关反侧保留。 具体Source/owner见[本次 §12](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：MULTIMODAL-REPRESENTATION，[Ch23 TTS段之后](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；root R16/R19独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [On the Position Bias of On-Policy Distillation](https://arxiv.org/html/2606.22600v1)

2026-06-23；2+1+2=5，深入完成。unsigned/norm/blend权重是proxy，不是无偏densityratio；删除旧段误混23740的DPO LR/rows归因，保零差分支与规模冲突。 具体Source/owner见[本次 §14](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合（原同ID正文窄纠，不重复新I）：TRAIN-RLHF，[Ch31原22600绑定](../../../../books/part-04-training-system/31-rlhf.md)；root R17/R22/R23独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Finding the Evidence: Discovering Decision-Supporting Tokens for On-Policy Reasoning Distillation](https://arxiv.org/html/2606.22830v1)

2026-06-23；2+1+2=5，中心主张争议/暂缓。精确v1 HTML与PDF同double-A，未clip局部−A²ρ令负A亦增概率；selector可读不授权带冲突objective的收益归因。 具体Source/owner见[本次 §14](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。暂缓：中心训练目标Eq2与文字/AppendixE矛盾，待勘误或可绑定实际loss实现，见§5；root R17/R22独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Attention-Spectrum Regularization for Replay-Free Continual Multimodal LLMs](https://arxiv.org/html/2606.23063v1)

2026-06-23；2+1+2=5，深入完成。skill频谱prototype是不同retention状态；phase缺失和旧skill谱sufficiency条件不授语义/行为无忘。 具体Source/owner见[本次 §15](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：TRAIN-SFT，[Ch29顺序适配之后](../../../../books/part-04-training-system/29-sft.md)；root R25/R27独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Self-Compacting Language Model Agents](https://arxiv.org/html/2606.23525v1)

2026-06-23；2+1+2=5，深入完成。周期rubric提议closed-unit时点、工具才执行压缩，给工具不保证恰当调用，判词不执行；training-free的probe/summary与重prefill仍计费。 具体Source/owner见[本次 §14](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：AGENT-CONTEXT，[Ch75 AdaCoM之后](../../../../books/part-07-agent/75-context.md)；Ch77旧泛trace转接；root R17/R22/R23独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [SVD-Surgeon: Optimal Singular-Value Surgery for Large Language Model Compression](https://arxiv.org/html/2606.23568v1)

2026-06-23；2+1+2=5，深入完成。固定U/V后调整保留σ补偿截断，Fisher/二阶/damping均近似，构造曲率不得从图时消失。 具体Source/owner见[本次 §15](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：INFER-TENSORRT-LLM，[Ch49 BSI之后](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；root R25/R27独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Scaling Linear Mode Connectivity and Merging to Billion Parameter Pretrained Transformers](https://arxiv.org/html/2606.23607v1)

2026-06-23；2+1+2=5，深入完成。dual端点坐标对齐与插值路径验收；Norm/RoPE资格、离散λ及OLMo高barrier限制保留。 具体Source/owner见[本次 §15](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。整合：TRAIN-CHECKPOINT，[Ch35转换重验之后](../../../../books/part-04-training-system/35-checkpoint.md)；root R25/R27独立必要证据/处置与真实POST通过（20936为NC，22830争议未入书，二者无保存）。未核代码/复现。

### [Sol Video Inference Engine: Agent-Native Full-Stack Acceleration Framework for Efficient Video Generation](https://arxiv.org/html/2606.23743v1)

**机制与贡献。** Modern video diffusion models achieve higher generation quality through scaling, but this also increases inference cost. Although many acceleration methods have been proposed, a central challenge is that the most effective acceleration strategy is highly instance-specific: a recipe that works well for one combination of model, hardware, and inference configuration often does not transfer to another.

**证据边界。** exact-v1 Method：arXiv:2606.23743v1 §3 Sol Architecture; §4 Agent-Native Optimization；Evaluation：arXiv:2606.23743v1 §5 Experiments；Limitations / counterevidence：arXiv:2606.23743v1 §6 Limitations and Future Work。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `INFER-TENSORRT-LLM`。已在 [books/part-05-inference-system/49-tensorrt-llm.md](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 顶层 Review notes 前反查机制正文；`SF-2026-ARXIV-2606-23743` 在正文出现 1 次、后置 trace 出现 1 次。
### [ESAA-Conversational: An Event-Sourced Memory Layer for Continuity, Handoff, and Curation Across Heterogeneous LLM Coding Agents](https://arxiv.org/html/2606.23752v1)

**机制与贡献。** Software developers increasingly work with multiple LLM coding agents, switching among tools such as Codex, Grok, Claude Code, and other assistants as context windows fill, sessions end, or a particular agent becomes better suited to a subtask. Each agent, however, persists its conversation in a private and vendor-specific log.

**证据边界。** exact-v1 Method：arXiv:2606.23752v1 — §ESAA-Conversational: An Event-Sourced Memory Layer for Continuity, Handoff, and Curation Across Heterogeneous LLM Coding Agents; §2.2 Agent Memory; §4 Architecture；Evaluation：arXiv:2606.23752v1 — §8 Self-Referential Case Study；Limitations / counterevidence：arXiv:2606.23752v1 — §9 Discussion; §Validation Scope; §10 Future Work。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-MEMORY`。[books/part-07-agent/77-memory.md](../../../../books/part-07-agent/77-memory.md) 顶层 Review notes 前的“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery”已覆盖通用命题，不重复追加。
### [Cryptographic certificates of validity for trustworthy AI](https://arxiv.org/html/2606.23768v1)

**机制与贡献。** We propose cryptographic certificates of validity for agentic AI systems. The core idea is to formally specify a correctness or policy condition as a logical predicate, compile this predicate to a witness-checking problem over polynomial constraints, and use a succinct cryptographic proof system (and optionally zero-knowledge) to certify that the condition holds.

**证据边界。** exact-v1 Method：arXiv:2606.23768v1 — §2 A compact slice of maths; §4 How to apply this mathematics to AI agents；Evaluation：arXiv:2606.23768v1 — §3 Examples; §3.2 A recursive example；Limitations / counterevidence：arXiv:2606.23768v1 — §5 Related work; §6 Conclusions。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [From Task-Guided Conversational Graphs to Goal-Oriented Dialogue Runtimes](https://arxiv.org/html/2606.23797v1)

**机制与贡献。** Graph and multi-agent orchestration frameworks make production large language model (LLM) workflows practical, but they do not by themselves solve conversational continuity when users maintain several interdependent objectives. This conceptual systems paper focuses on the high-complexity end of that design space, where goals can be suspended, resumed, revised, and invalidated by actions in other goals.

**证据边界。** exact-v1 Method：arXiv:2606.23797v1 — §9.5 Turn-Level Algorithm; §10 Design Principles; §11 Evaluation Protocol；Evaluation：arXiv:2606.23797v1 — §11 Evaluation Protocol；Limitations / counterevidence：arXiv:2606.23797v1 — §15 Contributions, Scope, and Validity; §16 Conclusion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-WORKFLOW`。[books/part-07-agent/81-workflow.md](../../../../books/part-07-agent/81-workflow.md) 顶层 Review notes 前的“Template、Realized Graph 与 Trace 不是同一个对象”已覆盖通用命题，不重复追加。
### [Do LLM Attribution Metrics Transfer? Auditing Retrieval-Augmented Generation Evaluation Across Datasets and Constructs](https://arxiv.org/html/2606.23915v1)

**机制与贡献。** Practice often treats automatic metrics for attribution in LLM retrieval-augmented generation as interchangeable. We audit eight automatic scorers -- lexical, embedding, and BERTScore baselines alongside entailment/grounding-trained models (clean and FEVER NLI, the checker MiniCheck) -- across three evaluation constructs (provenance/topicality, generated-answer attribution, and fact-check entailment), asking whether any scorer transfers: stays within the 95% confidence interval of the best audited scorer on every dataset of a multi-dataset construct.

**证据边界。** exact-v1 Method：arXiv:2606.23915v1 — §3 A Sentence-Unit Provenance-Ranking Score; §3.1 Provenance/topicality；Evaluation：arXiv:2606.23915v1 — §4 The Cross-Dataset Audit; §5 ERCR as a Boundary Probe; §F Independent Replication and Robustness；Limitations / counterevidence：arXiv:2606.23915v1 — §An external boundary: long-form alone does not predict the NLI failure.; §7 Limitations。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-EVALUATION-SYSTEM`。[books/part-06-ai-infrastructure/66-evaluation-system.md](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 顶层 Review notes 前的“Evaluation Identity 必须包含 Harness 与 Environment”已覆盖通用命题，不重复追加。
### [RIFT-Bench: Dynamic Red-teaming For Agentic AI Systems](https://arxiv.org/html/2606.23927v1)

**机制与贡献。** Agentic AI systems powered by large language models (LLMs) are rapidly evolving into autonomous decision-making systems, exposing attack vectors beyond those of traditional LLM vulnerabilities. Existing security evaluations are often tied to specific implementations or domains, limiting unified comparison across heterogeneous systems.

**证据边界。** exact-v1 Method：arXiv:2606.23927v1 — §4 NodeSpec: System Representation; §6 RIFT-Bench Framework; §F.2 Framework and Architecture Matrix；Evaluation：arXiv:2606.23927v1 — §7.1 Structure Identifier Evaluation; §Appendix A Additional Comparison to Agentic Security Evaluation; §E.3 Evaluation Metrics；Limitations / counterevidence：arXiv:2606.23927v1 — §8 Discussion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [When Retrieval Metrics Mislead: Measuring Policy Signal in Long-Horizon Tool-Use Agents](https://arxiv.org/html/2606.23937v1)

**机制与贡献。** Exact-match retrieval recall is often used as a proxy for whether a retriever supplies useful policy context to a downstream decision model. We test this proxy for pre-action policy classification in tau-bench using Qwen2.5-3B/7B classifiers.

**证据边界。** exact-v1 Method：arXiv:2606.23937v1 — §Sensitivity to domain and query construction.；Evaluation：arXiv:2606.23937v1 — §Decision models and evaluation.; §Analysis of informative nonmatching clauses.; §B.1 Primary 3B result；Limitations / counterevidence：arXiv:2606.23937v1 — §Contribution and scope.; §Construct scope.; §7 Conclusion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-EVALUATION-SYSTEM`。[books/part-06-ai-infrastructure/66-evaluation-system.md](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 顶层 Review notes 前的“Evaluation Identity 必须包含 Harness 与 Environment”已覆盖通用命题，不重复追加。
### [Forget Without Compromise: Nexus Sampling for Streaming KV-Cache Eviction Under Fixed Budgets](https://arxiv.org/html/2606.23961v1)

**机制与贡献。** Long-context and agentic LLM workloads push the KV cache past any fixed memory budget, forcing the inference stack to permanently evict tokens at every step of a continuous-inference stream. Existing methods all share the same template, a per-step direct-attention score followed by deterministic top-$K$ selection, which converts a single below-cutoff step into an irreversible verdict and permanently erases any subtly important token that direct attention cannot single out from noise.

**证据边界。** exact-v1 Method：arXiv:2606.23961v1 — §2 Nexus Sampling; §2.2 Nexus Scoring; §2.3 Weighted Reservoir Block Selection；Evaluation：arXiv:2606.23961v1 — §5 Experiments; §5.1 Setup; §5.2–§5.6 Results and Ablations；Limitations / counterevidence：arXiv:2606.23961v1 — §7 Conclusion; §A.5 Eviction Quality Under Approximate Future Utility。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `INFER-KV-CACHE`。[books/part-05-inference-system/45-why-kv-cache-speeds-up.md](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 顶层 Review notes 前的“从不可逆 Eviction 到可恢复的分层 Recall”已覆盖通用命题，不重复追加。
### [The Serialized Bridge: Understanding and Recovering LLM Serving Performance under Blackwell GPU Confidential Computing](https://arxiv.org/html/2606.23969v1)

**机制与贡献。** GPU Confidential Computing (GPU-CC) now preserves GPU-local performance: on NVIDIA B300, BF16 matmul runs at 0.998x of non-confidential performance. Yet LLM serving under Intel TDX plus GPU-CC still loses 13-27% of throughput, and KV-cache restore latency can more than double.

**证据边界。** exact-v1 Method：arXiv:2606.23969v1 — §3 Platforms and Method; §4.1 Compute and GPU-Local Memory Are at Parity; §5.6 Runtime Design Rule；Evaluation：arXiv:2606.23969v1 — §3.3 Experiment Families; §5 Case Study: Policy Inversion in the Serving Runtime; §6 Case Study: Movement Engineering for Loading and KV State；Limitations / counterevidence：arXiv:2606.23969v1 — §3.4 Comparability and Claim Scope; §11 Conclusion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [Maestro Order: A Model-Agnostic Orchestration Harness](https://arxiv.org/html/2606.23983v1)

**机制与贡献。** A single forward pass of a capable model is a fast, fluent, and unreliable problem-solver: it is right often enough to be useful and wrong often enough to be dangerous; in language models, such confident errors are known as hallucinations. We present Maestro Order, a model-agnostic orchestration harness that turns unreliable solvers into reliable problem-solving systems by composing them according to four structural primitives (decompose, ensemble, verify, and recurse) and a budget-aware controller that decides where to spend compute.

**证据边界。** exact-v1 Method：arXiv:2606.23983v1 — §3. From Algebra to Architecture; §4. Harness Architecture; §5. Design Rationale and System Invariants；Evaluation：arXiv:2606.23983v1 — §12. Evaluation Methodology; §Simulation study (this paper).；Limitations / counterevidence：arXiv:2606.23983v1 — §15. Discussion: Failure Modes and Guidance; §16. Limitations and Threats to Validity; §17. Conclusion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-PLATFORM`。[books/part-07-agent/84-agent-platform.md](../../../../books/part-07-agent/84-agent-platform.md) 顶层 Review notes 前的“Agent Runtime State Machine；Harness、Protocol 与 Credit 都是 Platform-owned Artifact”已覆盖通用命题，不重复追加。
### [You Don't Need to Run Every Eval](https://arxiv.org/html/2606.24020v1)

**机制与贡献。** A modern model release reports scores on 40+ benchmarks and the same evaluations were run many more times before it: to track training progress, compare design choices, and select the checkpoint for the release. But do we need to run every eval?

**证据边界。** exact-v1 Method：arXiv:2606.24020v1 — §You Don’t Need to Run Every Eval Yuchen Zeng & Dimitris Papailiopoulos; §1 Introduction [You Don't Need to Run Every Eval exact-v1 method boundary]；Evaluation：arXiv:2606.24020v1 — §4 BenchPress : A Low-rank Benchmark Score Predictor; §4.3 BenchPress vs. LLMs as Benchmark Score Predictors; §5 What BenchPress Enables for Model Evaluation；Limitations / counterevidence：arXiv:2606.24020v1 — §7 Discussion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-EVALUATION-SYSTEM`。[books/part-06-ai-infrastructure/66-evaluation-system.md](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 顶层 Review notes 前的“Evaluation Identity 必须包含 Harness 与 Environment”已覆盖通用命题，不重复追加。
### [RoPE-Aware Bit Allocation for KV-Cache Quantization](https://arxiv.org/html/2606.24033v1)

**机制与贡献。** Existing low-bit KV-cache quantizers often treat each cached key as a flat vector. Under RoPE, however, a key's contribution to a future attention logit decomposes into a position-dependent sum over two-dimensional frequency blocks.

**证据边界。** exact-v1 Method：arXiv:2606.24033v1 — §RoPE-Aware Bit Allocation for KV-Cache Quantization; §1 Introduction [RoPE-Aware Bit Allocation for KV-Cache Quantization exact-v1 method boundary]；Evaluation：arXiv:2606.24033v1 — §6.3 Downstream Evaluation；Limitations / counterevidence：arXiv:2606.24033v1 — §7 Conclusion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `INFER-KV-CACHE`。[books/part-05-inference-system/45-why-kv-cache-speeds-up.md](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 顶层 Review notes 前的“从不可逆 Eviction 到可恢复的分层 Recall”已覆盖通用命题，不重复追加。
### [When Top-1 Fails: Calibrating LoRA Monitors for Masked Diffusion LMs](https://arxiv.org/html/2606.24119v1)

**机制与贡献。** Discrete diffusion language model (DLM) fine-tuning inherits inexpensive diagnostics from denoising-time confidence monitors, but their PEFT-training meaning is untested. We test top-1 argmax concentration as a collapse warning.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24119v1 — §3 Methodology; 3.2 Experimental Setup；Evaluation：https://arxiv.org/html/2606.24119v1 — §4 Experiments and Results; 4.1 Calibrated Triage；Limitations / counterevidence：https://arxiv.org/html/2606.24119v1 — §D Mechanism and Boundary Audit; Definitions and non-portability。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-MONITORING`。[books/part-06-ai-infrastructure/67-monitoring.md](../../../../books/part-06-ai-infrastructure/67-monitoring.md) 顶层 Review notes 前的“calibration-bound sensor、direct profile fallback 与 monitor 不拥有 truth/commit”已覆盖通用命题，不重复追加。
### [Holistic Data Scheduler for LLM Pre-training via Multi-Objective Reinforcement Learning](https://arxiv.org/html/2606.24133v1)

**机制与贡献。** The composition of training data, governed by the diversity of sources and their mixing strategy, is a cornerstone of Large Language Model (LLM) pre-training. Online Data Mixing (ODM), the technique of adaptively adjusting data mixtures during training, has emerged as a promising direction to improve efficiency.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24133v1 — §2 Methodology: The Holistic Data Scheduler; 2.2 Online Data Mixing；Evaluation：https://arxiv.org/html/2606.24133v1 — §3 Experiments and Analysis; 3.1 Experimental Setup；Limitations / counterevidence：https://arxiv.org/html/2606.24133v1 — §B Sensitivity Analysis of Reward Weights; C Hyperparameter Sensitivity。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `TRAIN-DATA`。[books/part-04-training-system/27-data.md](../../../../books/part-04-training-system/27-data.md) 顶层 Review notes 前的“Data Mixture 应先被当作交互实验，而不是比例预测”已覆盖通用命题，不重复追加。
### [AsyncOPD: How Stale Can On-Policy Distillation Be?](https://arxiv.org/html/2606.24143v1)

**机制与贡献。** On-policy distillation (OPD) trains a student on its own rollouts guided by teacher feedback and is becoming increasingly important for large language model (LLM) post-training. Like reinforcement learning (RL), however, OPD faces an on-policy systems bottleneck, as rollouts can dominate training time for reasoning workloads.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24143v1 — §4 Forward- and Reverse-KL OPD Under Staleness; 7 AsyncOPD；Evaluation：https://arxiv.org/html/2606.24143v1 — §7 AsyncOPD Experimental Results; G Scheduler Details；Limitations / counterevidence：https://arxiv.org/html/2606.24143v1 — §8 Limitations and Future Work。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `TRAIN-DISTRIBUTED-TRAINING`。[books/part-04-training-system/36-distributed-training.md](../../../../books/part-04-training-system/36-distributed-training.md) 顶层 Review notes 前的“异步训练必须分开 Throughput、Freshness 与 Objective Ownership”已覆盖通用命题，不重复追加。
### [Metis: Bridging Text and Code Memory for Self-Evolving Agents](https://arxiv.org/html/2606.24151v1)

**机制与贡献。** Self-evolving agents improve over time by distilling experience from past executions and reusing it in future tasks. Existing systems represent such experience either as natural-language text injected into the agent context or as code exposed as callable tools.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24151v1 — §3 The Metis System; 3.2 Text Reflection; 3.3 Code Generation; 3.4 Memory Manager；Evaluation：https://arxiv.org/html/2606.24151v1 — §4 Experiments; A.1 Profiling Experiments；Limitations / counterevidence：https://arxiv.org/html/2606.24151v1 — §A.1 Per-Axis Analysis and reported construction/transfer trade-offs。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-MEMORY`。[books/part-07-agent/77-memory.md](../../../../books/part-07-agent/77-memory.md) 顶层 Review notes 前的“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery”已覆盖通用命题，不重复追加。
### [AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming](https://arxiv.org/html/2606.24245v1)

**机制与贡献。** Large language model (LLM) agents increasingly automate complex tasks by integrating language models with external tools and environments. However, their autonomy poses significant safety risks: agents may execute destructive commands, leak sensitive data, or violate domain constraints.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24245v1 — §3 Overview; 4 Approach; ILP-Guided Predicate Learning；Evaluation：https://arxiv.org/html/2606.24245v1 — §5 Experimental Setup; 6 Evaluation；Limitations / counterevidence：https://arxiv.org/html/2606.24245v1 — §7 Discussion and Threats to Validity。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [LemonHarness Technical Report](https://arxiv.org/html/2606.24311v1)

**机制与贡献。** As large language model (LLM) agents are applied to longer tasks, they increasingly modify workspace state across multiple rounds of iteration. However, agents typically observe only tool outputs and log fragments, while the actual state changes occur in the file system.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24311v1 — §3 Method; 3.2 Integrated Execution Framework; 3.5 Structured Tool Boundary；Evaluation：https://arxiv.org/html/2606.24311v1 — §4 Experiments; Terminal-Bench 2.0/2.1；Limitations / counterevidence：https://arxiv.org/html/2606.24311v1 — §5 Limitations and Future Work。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-PLATFORM`。[books/part-07-agent/84-agent-platform.md](../../../../books/part-07-agent/84-agent-platform.md) 顶层 Review notes 前的“Agent Runtime State Machine；Harness、Protocol 与 Credit 都是 Platform-owned Artifact”已覆盖通用命题，不重复追加。
### [Securing LLM-Agent Long-Term Memory Against Poisoning: Non-Malleable, Origin-Bound Authority with Machine-Checked Guarantees](https://arxiv.org/html/2606.24322v1)

**机制与贡献。** LLM agents increasingly rely on persistent long-term memory, which creates a critical vulnerability that we study here: memory poisoning. An adversary can store untrusted content in one session that later steers a consequential action, such as a payment, a setting change, or data exfiltration, in a future session.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24322v1 — §II Threat Model; III TMA-NM; IV Formal Model；Evaluation：https://arxiv.org/html/2606.24322v1 — §V MEM-INV-Bench; VI Evaluation；Limitations / counterevidence：https://arxiv.org/html/2606.24322v1 — §IX Limitations。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [Poisoned Playbooks: Demystifying Knowledge Poisoning Effects on AI Security Agents](https://arxiv.org/html/2606.24402v1)

**机制与贡献。** AI security agents increasingly rely on Retrieval-Augmented Generation (RAG) to use external security knowledge for vulnerability analysis and exploit reasoning. This creates a new risk: poisoned write-ups can be operationalized into incorrect exploit behavior.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24402v1 — §3 Problem Setting and Study Design; 5 Verification Boundary；Evaluation：https://arxiv.org/html/2606.24402v1 — §4 Poisoning Outcomes; 6 Generalization; 7 Mitigations；Limitations / counterevidence：https://arxiv.org/html/2606.24402v1 — §8 Discussions and Limitations。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [Natural Identifiers for Privacy and Data Audits in Large Language Models](https://arxiv.org/html/2606.24408v1)

**机制与贡献。** Assessing the privacy of large language models (LLMs) presents significant challenges. In particular, most existing methods for auditing differential privacy require the insertion of specially crafted canary data during training, making them impractical for auditing already-trained models without costly retraining.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24408v1 — §3 Natural Identifiers; 4 DP Auditing; 5 Dataset Inference；Evaluation：https://arxiv.org/html/2606.24408v1 — §H DP-SGD Auditing; I/J/K Additional Evaluation；Limitations / counterevidence：https://arxiv.org/html/2606.24408v1 — §M Limitations。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-SECURITY`。[books/part-06-ai-infrastructure/72-security.md](../../../../books/part-06-ai-infrastructure/72-security.md) 顶层 Review notes 前的“Canonical Action 与 Effect-time Authorization”已覆盖通用命题，不重复追加。
### [Escaping the Self-Confirmation Trap: An Execute-Distill-Verify Paradigm for Agentic Experience Learning](https://arxiv.org/html/2606.24428v1)

**机制与贡献。** Experience-driven self-evolution is critical for large language model (LLM) agents to improve through open-world interaction. However, existing experience learning methods mostly rely on single-agent loops, where the same agent executes tasks, summarizes outcomes, and determines memory content.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24428v1 — §3 Self-Confirmation Trap; 4 Execute-Distill-Verify；Evaluation：https://arxiv.org/html/2606.24428v1 — §5 Experiments; Memory Quality and Contamination；Limitations / counterevidence：https://arxiv.org/html/2606.24428v1 — §G Limitations。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-MEMORY`。[books/part-07-agent/77-memory.md](../../../../books/part-07-agent/77-memory.md) 顶层 Review notes 前的“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery”已覆盖通用命题，不重复追加。
### [CompressKV: Semantic-Retrieval-Guided KV-Cache Compression for Resource-Efficient Long-Context LLM Inference](https://arxiv.org/html/2606.24467v1)

**机制与贡献。** Long-context large language model (LLM) inference is increasingly constrained by the memory footprint and decoding cost of key-value (KV) caches, limiting sustainable deployment on resource-constrained hardware. Existing KV cache eviction methods typically apply heuristic token scoring over all heads in GQA-based LLMs.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24467v1 — §3 CompressKV; Retrieval Head Identification; Layer-Adaptive Allocation；Evaluation：https://arxiv.org/html/2606.24467v1 — §4 Experiments; LongBench/NIAH; Memory and Latency；Limitations / counterevidence：https://arxiv.org/html/2606.24467v1 — §4.5 Ablations; 4.6 Orthogonality tests。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `INFER-KV-CACHE`。[books/part-05-inference-system/45-why-kv-cache-speeds-up.md](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 顶层 Review notes 前的“从不可逆 Eviction 到可恢复的分层 Recall”已覆盖通用命题，不重复追加。
### [CrossPool: Efficient Multi-LLM Serving for Cold MoE Models through KV-Cache and Weight Disaggregation](https://arxiv.org/html/2606.24506v1)

**机制与贡献。** Emerging LLM services increasingly host many sparse MoE models, yet most models receive sparse requests and remain cold. This creates a GPU memory problem: model weights are stable and model-determined, while KV-cache is transient and demand-determined.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24506v1 — §3 CrossPool Design; KV Planner; Layer-wise Scheduler; Control Lowering；Evaluation：https://arxiv.org/html/2606.24506v1 — §5 Experiments; Context Scalability; Overall Performance；Limitations / counterevidence：https://arxiv.org/html/2606.24506v1 — §6 Discussion。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `INFER-GPU-MEMORY`。[books/part-05-inference-system/54-gpu-memory.md](../../../../books/part-05-inference-system/54-gpu-memory.md) 顶层 Review notes 前的“GPU memory lifecycle、precision/materialization 与条件化共存”已覆盖通用命题，不重复追加。
### [Governed Shared Memory for Multi-Agent LLM Systems](https://arxiv.org/html/2606.24535v1)

**机制与贡献。** Multi-agent LLM environments require robust mechanisms for shared knowledge management. This paper formalizes the fleet-memory problem and identifies four foundational failure modes: unauthorized leakage, stale propagation, contradiction persistence, and provenance collapse.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24535v1 — §3 Fleet-Memory Problem; 5 Governed Shared Memory Architecture；Evaluation：https://arxiv.org/html/2606.24535v1 — §7 Evaluation Methodology; 8 Results；Limitations / counterevidence：https://arxiv.org/html/2606.24535v1 — §10 Limitations。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-MEMORY`。[books/part-07-agent/77-memory.md](../../../../books/part-07-agent/77-memory.md) 顶层 Review notes 前的“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery”已覆盖通用命题，不重复追加。
### [GUI vs. CLI: Execution Bottlenecks in Screen-Only and Skill-Mediated Computer-Use Agents](https://arxiv.org/html/2606.24551v1)

**机制与贡献。** Computer-use agents can execute software tasks through either graphical interfaces or programmatic command interfaces, but existing evaluations confound interaction modality with differences in tasks, initial states, verifiers, and permitted actions. We introduce a matched execution-layer benchmark of 440 desktop tasks across 18 applications and 12 workflow categories, where screen-only GUI agents and skill-mediated CLI agents receive identical goals, states, and final-state verifiers while being restricted to modality-native actions.

**证据边界。** exact-v1 Method：arXiv:2606.24551v1 — §3.2 Benchmark Construction; §A.3 Visual Design Example；Evaluation：arXiv:2606.24551v1 — §3 Benchmark; §3.1 Benchmark Scope and Composition; §3.2 Benchmark Construction；Limitations / counterevidence：arXiv:2606.24551v1 — §3.1 Benchmark Scope and Composition; §UI Navigation and Control Discovery Failure.; §Workflow Execution Failure.。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-TOOL-CALLING`。[books/part-07-agent/78-tool-calling.md](../../../../books/part-07-agent/78-tool-calling.md) 顶层 Review notes 前的“模型输出只是 Proposal；Tool Result 之后还需要独立的 Outcome Contract”已覆盖通用命题，不重复追加。
### [Toward Self-Evolution-Ready Workflow Harnesses: A Reversible Migration Path and Convertibility Taxonomy for Expert LLM Pipelines](https://arxiv.org/html/2606.24598v1)

**机制与贡献。** While expert-validated "LLM + script" workflows deliver significant value, they remain static: they encode hard-won domain knowledge yet fail to adapt execution based on feedback. Existing agent research predominantly targets greenfield agents and synthetic benchmarks, leaving the migration of active legacy workflows unresolved.

**证据边界。** exact-v1 Method：arXiv:2606.24598v1 §3 Migration Method; §4 Architecture; §7 Convertibility Taxonomy；Evaluation：arXiv:2606.24598v1 §5 WeChat Case Study; §6 Evaluation；Limitations / counterevidence：arXiv:2606.24598v1 §9 Discussion and Threats to Validity; abstract explicitly limits evidence to one case and readiness, not validated self-learning。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-WORKFLOW`。[books/part-07-agent/81-workflow.md](../../../../books/part-07-agent/81-workflow.md) 顶层 Review notes 前的“Template、Realized Graph 与 Trace 不是同一个对象”已覆盖通用命题，不重复追加。
### [SAFARI: Scaling Long Horizon Agentic Fault Attribution via Active Investigation](https://arxiv.org/html/2606.24626v1)

**机制与贡献。** As autonomous agents tackle increasingly complex multi-step, multi-agent tasks, their execution trajectories have scaled beyond the constraints of even the largest context windows. Current methods for effectively diagnosing agent failures load the full trajectory into an LLM's context window, which suffers from attention dilution and fails when agentic traces inevitably exceed context limits.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24626v1 — §2 Methodology: SAFARI；Evaluation：https://arxiv.org/html/2606.24626v1 — §3 Experimental Setup; 4 Results; A/B/C appendices；Limitations / counterevidence：https://arxiv.org/html/2606.24626v1 — §D Future Work。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `PLATFORM-TRACE`。[books/part-06-ai-infrastructure/69-trace.md](../../../../books/part-06-ai-infrastructure/69-trace.md) 顶层 Review notes 前的“provenance/evidence 不等于 truth”已覆盖通用命题，不重复追加。
### [Are We Ready For An Agent-Native Memory System?](https://arxiv.org/html/2606.24775v1)

**机制与贡献。** Memory for large language model (LLM) agents has rapidly evolved from simple retrieval-augmented mechanisms into a data management system that supports persistent information storage, retrieval, update, consolidation, and dynamic lifecycle governance throughout agent execution. Despite this evolution, existing evaluations still benchmark agent memory mainly through end-to-end task success metrics (e.g., F1, BLEU), while treating the underlying system as a monolithic black box.

**证据边界。** exact-v1 Method：https://arxiv.org/html/2606.24775v1 — §3 Method Overview; Representation, Extraction, Retrieval, Maintenance；Evaluation：https://arxiv.org/html/2606.24775v1 — §4 End-to-End Assessment; 5 Component Comparison；Limitations / counterevidence：https://arxiv.org/html/2606.24775v1 — §4.3 Evolution Robustness; 4.4 Long-Horizon Stability; 4.5 Cost。定位只支持作者披露的模型、workload 与设置，不外推到未测规模、生产尾部或普遍保证。

**Books。** 当前唯一 owner 为 `AGENT-MEMORY`。[books/part-07-agent/77-memory.md](../../../../books/part-07-agent/77-memory.md) 顶层 Review notes 前的“Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery”已覆盖通用命题，不重复追加。

### [FOCA: Future-Oriented Conditioning for Data-Efficient Vision-Language-Action Adaptation](https://arxiv.org/html/2606.20867v1)

Jun23公告组合日证；标准完成。future/box训练可见与部署无未来分责，mask不阻共享梯度间接耦合，action-free不免真实demo及world-model训练。 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26 WAM/future/occupancy具体段](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [An Empirical Study of OpenPangu Quantization on Ascend NPUs](https://arxiv.org/html/2606.21257v1)

Jun23公告组合日证；标准完成。fakequant accuracy map非packed kernel测速；SQNR主消融与有限task验证分开，不由NPU名或W8近似保持签生产收益。 已有覆盖：INFER-TENSORRT-LLM，[Ch49粒度/HiFloat/aggregate与Recovery](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；R39通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [Factual Retrieval in LLMs Is a Redundant, Distributed and Non-Contiguous Process](https://arxiv.org/html/2606.21345v1)

Jun23公告组合日证；深入完成。locking/patch的多恢复路径和单点不足，不是全局最短或唯一原生路径；正确单token事实人口及反事实噪声保留。 整合：WORLDVIEW-LLM-INTELLIGENCE，[Ch8 probe后](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)；R37/R38真实POST通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [NAC: Neural Action Codec for Vision-Language-Action Models](https://arxiv.org/html/2606.21372v1)

Jun23公告组合日证；标准完成。RVQ/ISTFT局部codec与闭环policy两验；H32执行16、4090仅重建且慢FAST，token少不授完整实时。 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26 codec/ActionCodec具体链](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [Breaking chains with trees: Deep learning with $\mathcal{O}(\log N)$ parallel time complexity](https://arxiv.org/html/2606.21497v1)

Jun23公告组合日证；深入完成。Markov后验树层级与条件分布可得分责；Gaussian/Taylor近似、WikiText PPL反退、MNIST未融合cell计时不外推LLM。 整合：TRAIN-PRETRAINING，[Ch28局部学习](../../../../books/part-04-training-system/28-pretraining.md)；R39/R41真实POST通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [A Stitch in Time Saves Nine: Preserving Policy Compatibility Under Perception Updates in End-to-End Autonomous Driving](https://arxiv.org/html/2606.21509v1)

Jun23公告组合日证；标准完成。paired anchors affine/stitch是有限consumer校准，不同shape/低重构不保证兼容；Case5费用不拼Case6收益，CARLA非真路。 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26 consumer contract/encoder-action瓶颈](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [Test-Time Training with Next-Token Prediction](https://arxiv.org/html/2606.21803v1)

Jun23公告组合日证；深入完成。已见下一hidden目标/exclusive chunk与推理ridge分责；有限suffix fit、原KV不重算/答后reset，短窗/通用任务反退与全费用保留。 整合：MODEL-LONG-CONTEXT，[Ch22写入目标](../../../../books/part-02-model/22-long-context.md)；R39/R41真实POST通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [On the Expressive Power of Weight Quantization in Large Language Models](https://arxiv.org/html/2606.22249v1)

Jun23公告组合日证；争议。Eq1–3整数权重/bias+ReLU使零输入有限层输出整数，不能uniform误差<1/2逼近常数1/2；A/B未解除，QAT豁免/预算不验证定理。 暂缓：整数闭包与任意compact连续逼近中心定理冲突，待定义/scale/primitive勘误与对应证明，R35通过，见§5。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [Curriculum Reinforcement Learning Can Incentivize Reasoning Capacity in LLMs Beyond the Base Model](https://arxiv.org/html/2606.22317v1)

Jun23公告组合日证；标准完成。有限k未成功不证support零；teacher SFT桥再RL不是纯RL创造，部分vanilla反退、all-equal reward非全部梯度零。 已有覆盖：TRAIN-SFT，[Ch29 mixed-SFT三门](../../../../books/part-04-training-system/29-sft.md)，衔接Ch33短SFT支持与Ch31 finite-pass；R40通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [ORBIT: Training-Free Multi-Attribute Behavioral Steering via Orthogonal Subspace Rotation](https://arxiv.org/html/2606.22357v1)

Jun23公告组合日证；深入完成。纯token旋转与可选boost分责；符号乘积正/平均属性改善不授全部同时改善，保coherence反退及全校准费。 整合：MODEL-TRANSFORMER-LAYER，[Ch17粗空间failure后](../../../../books/part-02-model/17-transformer-layer.md)；R37/R38真实POST通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [First-Token Broadcasters: Mechanistic Origins of Language Identity and Distributed Robustness in Transformers](https://arxiv.org/html/2606.22361v1)

Jun23公告组合日证；标准完成。o_proj输出切片非精确head隔离、switch非正确、Base/Instruct非单一训练因果；有限language诊断留Report。 已有覆盖：MODEL-MULTI-HEAD-ATTENTION，[Ch15可视化/分化/冗余具体段](../../../../books/part-02-model/15-multi-head-attention.md)；R37通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [When Agents Commit Too Soon: Diagnosing Premature Commitment in LLM Agents](https://arxiv.org/html/2606.22936v1)

Jun23公告组合日证；标准完成。cosine可升而CV恶化、困难集不胜output baseline，统计mediation不识别唯一因果。 仅报告：有限hidden-CV诊断被filler反侧/困难router对照收窄，不产生可采用的正确性阈值或省费机制；R39通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [Plans Don't Persist: Why Context Management Is Load Bearing for LLM Agents](https://arxiv.org/html/2606.22953v1)

Jun23公告组合日证；标准完成。B强制A路径、strictstrip另删think、recent4另丢observation；pin/probe不恢复，不唯一归因计划离窗。 已有覆盖：AGENT-CONTEXT，[Ch75 Trace-as-State/旧thought消费](../../../../books/part-07-agent/75-context.md)；R39通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [Exposing the Illusion of Erasure in Knowledge Editing for LLMs](https://arxiv.org/html/2606.23276v1)

Jun23公告组合日证；标准完成。白盒有限恢复反证行为编辑非不可提取；blind仍知triplet、10000prefix聚合，nullspace引理不证所有事实可恢复。 已有覆盖：TRAIN-SFT，[Ch29 ETW/noun-dependency/EMDU](../../../../books/part-04-training-system/29-sft.md)；R37通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。

### [The Energy Consumption of Transformer Fine-Tuning: A Roofline-Inspired Scaling Model](https://arxiv.org/html/2606.23546v1)

Jun23公告组合日证；标准完成。BERT主动训练积分/局部拟合不等整机物理分解，epoch非独立train，LLM/TPU是估算而非实测验证。 已有覆盖：PLATFORM-COST，[Ch70利用率/测量/归因/idle具体链](../../../../books/part-06-ai-infrastructure/70-cost.md)；R40通过。 必要Source与实际owner差额见[作者§17–19](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日R24–41](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，不重题摘代Methods；未核代码或复现。


### [What Shapes Emergent Misalignment? Insights from Training Dynamics, Model Priors, and Data](https://arxiv.org/html/2606.20814v1)

Jun23公告组合日证；标准完成。窄适配loss不代额外行为安全；有限schedule没找到不证不存在安全minima，Lasso/PCA/steering不是唯一风险神经元或安全oracle。 已有覆盖：TRAIN-SFT，[Ch29语境捷径/trait-prompt与风险probe具体段](../../../../books/part-04-training-system/29-sft.md)；R46实际NC。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [ARCO: Adaptive Rubric with Co-Evolution for Multi-Step LLM-Based Agents](https://arxiv.org/html/2606.21262v1)

Jun23公告组合日证；深入完成。sum-step MSE只定和，不唯一识别每步credit；score/text共享梯度不授离散rubric忠实，warmup/dual训练与F1反退保留。 整合：TRAIN-RLHF，[Ch31生成式RM后](../../../../books/part-04-training-system/31-rlhf.md)；R43/R45实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [EvoEmbedding: Evolvable Representations for Long-Context Retrieval and Agentic Memory](https://arxiv.org/html/2606.21649v1)

Jun23公告组合日证；深入完成。旧memory→segment向量→memory更新→最终query时序，FIFO不界祖先回流；零generator tokens不零编码费，顺序/index版本与原文分责。 整合：AGENT-RAG，[Ch76 contextual encoding后](../../../../books/part-07-agent/76-rag.md)；R47/R48实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [When to Plan, When to Polish: Noise Level as a Granularity Axis for Diffusion Language Models](https://arxiv.org/html/2606.21802v1)

Jun23公告组合日证；深入完成。单token mask边际相同不等joint目标相同；连续组reveal不是真semantic planner，已揭示固定、contiguity/early parser和完整费保留。 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24 locality后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R47/R48实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [CoDMD: Copula-aware Distribution Matching Distillation for Fast Video Generation](https://arxiv.org/html/2606.21982v1)

Jun23公告组合日证；深入完成。原DMD已有joint score；新增pooling关系代理不识别完整copula，Jacobian重权非无条件共线，同4NFE对照及frame-only语义反退/全allgather费保留。 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24 logdet后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；R47/R48实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [Hypothesis-Driven Skill Optimization for LLM Agents](https://arxiv.org/html/2606.22330v1)

Jun23公告组合日证；标准完成。hypothesis/paired confirmation是有限接纳实施；p非硬门、repository/delivery同时变、跨executor和20%噪声资格不能普遍化。 已有覆盖：AGENT-MEMORY，[Ch77 prospective admission/receipt-pending三段](../../../../books/part-07-agent/77-memory.md)；R43通过。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [Code Isn't Memory: A Structural Codebase Index Inside a Coding Agent](https://arxiv.org/html/2606.22417v1)

Jun23公告组合日证；标准完成。两tools/schema共同干预，ViewB候选不等agent到达/resolve；paired/seedmean与provider-only费不同人口，维护/冷启动仍费。 已有覆盖：AGENT-CONTEXT，[Ch75多view/validity与SPADE具体链](../../../../books/part-07-agent/75-context.md)；R43通过。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [Does the Same Token Mean the Same State? MoE Routing as Signal for Reasoning Control](https://arxiv.org/html/2606.22798v1)

Jun23公告组合日证；深入完成。完成pool routing-density选择不授truth；含答案开头的anchor不是无答案，错误共识可输random、CI含零、全pool/路由采集付费。 整合：MODEL-MOE，[Ch21 routing诊断后](../../../../books/part-02-model/21-moe.md)；R47/R48实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [EvoRubrics: Dynamic Rubrics as Rewards via Adversarial Co-Evolution for LLM Reinforcement Learning](https://arxiv.org/html/2606.23038v1)

Jun23公告组合日证；深入完成。双移动rubric/answer资产与M×N人口/anchor权限；分差、多样性不是真质量，gold/self两目标及撤gold/能力反退、全judge费保留。 整合：TRAIN-RLHF，[Ch31动态评价prompt后](../../../../books/part-04-training-system/31-rlhf.md)；R43/R45实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [SPAR: Semantic-Pixel Self-Alignment and Adaptive Routing for Unified Multimodal Models](https://arxiv.org/html/2606.23041v1)

Jun23公告组合日证；标准完成。shared encoder双stream非独立源/信息恢复保证；DTR非省FLOPs，内部teacher仍有预训/额外训练费，理解/生成/重建分验。 已有覆盖：MULTIMODAL-REPRESENTATION，[Ch23 ST-STORM双目标/重建两段](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；R43通过。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [RECALL: Recovery Experience Collection for Active Lifelong Learning in Vision-Language-Action Models](https://arxiv.org/html/2606.23617v1)

Jun23公告组合日证；深入完成。policy困难state→sim reset采集与旧新支持分验，非真机online；normalization混杂、uncertainty误报漏报和全示教/训练费保留。 整合：MULTIMODAL-EMBODIED-VLA，[Ch26恢复数据](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；R40/R42实际POST。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [dVLA-RL: Reinforcement Learning over Denoising Trajectories for Discrete Diffusion Vision-Language-Action Models](https://arxiv.org/html/2606.23623v1)

Jun23公告组合日证；标准完成。丢参数相关selector概率项只能作surrogate，不签exact joint/final-action PPO；best-taskwise/Hybrid初SFT选步与chunk费用上涨保留。 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26隐变量条件density](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，交接Ch24 masked-selector理论；R47通过。 精确必要Source与具体owner证据见[作者§19–23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)及[同日实际独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)。保有限实验，不授代码核验、复现或生产保证。

### [Compressing Observation History into Agent Memory: Distilling Transformers into Recurrent Transformers](https://arxiv.org/html/2606.21562v1)

Jun23公告组合日证；2+1+2=5，深入完成。完整observed-prefix bottleneck teacher→同shape recurrent memory逐prefix监督；teacher无未来但重看全部旧history，固定shape不授任意query充分/无限容量。整合MODEL-LONG-CONTEXT Ch22固定state首段后，R48/R50实际POST通过。 关键方法/评价/反侧与owner比较见[作者§16/§23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)和[本日唯一独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，未核代码或复现。

### [When Compression Helps and When It Hurts: Condition-Aware Analysis of Chain-of-Thought Distillation](https://arxiv.org/html/2606.21704v1)

Jun23公告组合日证；2+1+2=5，标准完成。训练target/realized/deploy长度与domain/rewrite分验；不同short/long语料不证纯长度因果，C entropy/NLL符号不私修。已有覆盖TRAIN-SFT Ch29 CATS两段及reasoning×thinking协议段，R32具体NC通过。 关键方法/评价/反侧与owner比较见[作者§16/§23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)和[本日唯一独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，未核代码或复现。

### [Beyond the Next Step: Variable-Length Latent World Models for Long-Horizon Planning](https://arxiv.org/html/2606.21775v1)

Jun23公告组合日证；2+1+2=5，深入完成。整段候选action→指定horizon终点latent，不等中间接触/物理可行；best planner oracle、部分固定/随机与curriculum反退保留。整合MULTIMODAL-WORLD-MODELS Ch25 latent限制后，R32/R33实际POST通过。 关键方法/评价/反侧与owner比较见[作者§16/§23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)和[本日唯一独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，未核代码或复现。

### [Prefix-Guided On-Policy Distillation: Mining Golden Trajectories from Rollouts](https://arxiv.org/html/2606.21994v1)

Jun23公告组合日证；2+1+2=5，深入完成。所有公共prefix仍训练，仅按teacher/student TopK overlap筛continuation，变化访问人口/分母而非fullrollout无偏；probe/teacher与全部尾费保留。整合TRAIN-RLHF Ch31 ReNIO后，R32/R33实际POST通过。 关键方法/评价/反侧与owner比较见[作者§16/§23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)和[本日唯一独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，未核代码或复现。

### [RLM-Cascade: Response-Level Speculative Decoding for Cost-Efficient LLM API Serving](https://arxiv.org/html/2606.22840v1)

Jun23公告组合日证；2+1+2=5，深入完成。仅采用响应级近似三route/语义verify-rewrite/fail-open权限接口；1392/9350约14.9%与原2%冲突，相关阈值/倍率及代理风险界不采用。不同人口/全部provider与失败费分账。整合INFER-SPECULATIVE-DECODING Ch48近似cascade总结后/自检前，R48/R50实际POST通过。 关键方法/评价/反侧与owner比较见[作者§16/§23](../_sources/daily-20260624/SUPPLEMENT_20261030.md)和[本日唯一独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)，未核代码或复现。


## 5. 缺口与下一步

本窗无尚可执行的普通扫描、筛选、证据或Books待办。R51独立DAY通过，完成态已保存；以下为本窗终态保留项，不用于正面证据、Books整合或无遗漏断言，也不支持覆盖零，材料到达只按所列条件定点重开：

已隔离的本窗外部保留项（不作正面证据/Books/覆盖零）：

- [Qwen-AgentWorld官方说明](https://qwen.ai/blog?id=qwen-agentworld)/2606.24597：真实IAB headerJun23与同页published/modified=2026-06-22T16:08:30+08:00冲突；R44实际核字段，不能由后日arxiv公告消除。当前不计第71项/不评分、不采用后日paper。需官方日期解释或同版同期原件，只重开该事件；[必要原始摘录](../_sources/daily-20260624/SUP_QWEN_AGENTWORLD_VISIBLE_20261030.md)。
- 来源归档层：SRC-ANTHROPIC完整June分页、SRC-GOOGLE-AI的pubs日级目录（已核Blog/DM不替代）、SRC-META-AI Publication结果层/同期Blog、SRC-MOONSHOT 2026博客/既有repo发布、SRC-XIAOMI-MIMO undated Blog同期日期未恢复。各实际入口、停止与为何不能授零已在§2和[作者§22](../_sources/daily-20260624/SUPPLEMENT_20261030.md)，R49明确有限隔离；需相应官方同期列表、日feed或具名原始发布，定点重开缺段，不重跑全年目录。

- [22249量化表达能力](https://arxiv.org/html/2606.22249v1)：全整数模型与中心任意compact逼近定理有零输入闭包反例，A/B未给分数scale/额外primitive解除，不能私补定义。待有效勘误/明确新函数类及证明，定点重开Eq1–3/Thm3/A/B；R35实际独核通过，见作者§18，不入Books正面证据。

- [20698 SafeDojo](https://arxiv.org/abs/2606.20698v1)、[20754 Perturbation Uncertainty](https://arxiv.org/abs/2606.20754v1)、[23740 Weight-Space Geometry](https://arxiv.org/abs/2606.23740v1)：可核公告联合区间各自跨日，OAI成功但无announcement；23740另有更早作者HF commit信号但不独证当时public，OpenReview发布字段受403/verification限制。各精确字段/实际尝试/重开条件见[Source §13](../_sources/daily-20260624/SUPPLEMENT_20261030.md)，root R20已实核有限隔离，不截区间、不把后版或search/crawl日期充首公开。
- [22830 DEAR](https://arxiv.org/html/2606.22830v1)：精确v1印刷目标与文字矛盾，HTML/PDF同式非转写，不能代作者删外A。待勘误或可绑定版本/配置的实际loss实现及对应实验，定点重开Eq2/收益归因；selector可读不授权采用冲突训练合同。root R17/R22批准中心争议隔离，见[Source §14](../_sources/daily-20260624/SUPPLEMENT_20261030.md)。

旧小时窗历史闭合账目：raw=507；旧候选 provenance=45；V3 候选=29；旧候选降级=16。以下旧FP/FN与owner复核说明只属于当时记录，不覆盖本次新增或替代本次独立验收：FP 全量重裁与 24 项 FN 分层抽检均未发现待处理问题；全部 Integrate 已反查当前 owner 的顶层 Review notes 前正文；全部 Existing Coverage 已绑定正文命题锚点。

## 6. 复核

本次复核者：`/root`，非本日作者。结论：通过（R51唯一日级DAY）。R1–R50已分批实际核76完整题摘准入、必要日证/精确Source、18项具体NC、13低分关闭、1标准仅报告和36处实际Book POST；23668由决定性定理改前N，4dateP与DEAR/22249中心争议明确隔离。R49实际恢复Meta结果层并限定机构/Googlepubs覆盖权限。R51实际验99候选/证据一对一、处置算术、旧29全行/小时窗/证据连续块、全部普通待办0及格式检查后，授权完成态保存。作者于上述检查时刻保存并全稿自读QA；实际保存后FINAL以[canonical独核](../_sources/daily-20260624/SUP_REVIEW_20261030.md)后到条为准，不由本行预签。以下旧小时窗历史复核只保原范围。

机器检查：`python3 scripts/validate_research.py --report papers/2026/06/24/README.md`通过；99候选行/99唯一ID与99对应证据小节，新增70普通待办0。29旧行逐字/原小时窗保留，旧29证据正文连续块仍在；本Report本地链接缺0。作者已实际自读各新段与直接完整邻接/来源注，全部36 actualPOST由非writer root完成，相关Books及本Report/作者_sources限定`git diff --check`退出0。R51复核者另实际working/cached diffcheck退出0；格式检查不代语义DAY/FINAL。无stage/unstage/commit/push。

复核者：V3 恢复语义复核（独立于旧 V2.1 报告作者；2026-09-10）

结论：通过

独立复核覆盖 canonical owner 日期、撤回排除、旧候选 FP 全量重裁、24 项 FN 分层抽样、closure taxonomy、exact-v1 定位、每个 Integrate 的顶层 Review notes 前正文，以及每个 Existing Coverage 的正文命题锚点。审计明确区分“题摘准入”与“Books trace”，并排除 AI for Science、纯领域 benchmark、局部模型/表示改进和仅凭 ROADMAP 映射的材料。机器校验只证明结构一致性。
