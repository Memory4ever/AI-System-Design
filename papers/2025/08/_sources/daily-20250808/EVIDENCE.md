# 2025-08-08 Daily 首批证据与 Books 对照

范围：2025-08-07 BJT；[非作者校准](CALIBRATION.md#主会话非作者独立首批准入回执)之后的六项作者证据。下列 Books 是具体对照和候选 PRE 文案，不是 PRE 已通过、落盘、POST 或日级复核；没有写 Books。五篇 PDF/HTML 只采用精确 v1，现版项目只作冲突或制品检查。

## CARD 2508.04462v1（7，深入）

原证：[HTML §2–4、Limitations、A.1–2](https://arxiv.org/html/2508.04462v1#S3)、[v1 PDF](https://arxiv.org/pdf/2508.04462v1)、[PEARL ICLR 原文 §3、附录 A/C/D/E](https://proceedings.iclr.cc/paper_files/paper/2025/file/03b1043052700b1a471996b0baf309d4-Paper-Conference.pdf)。CARD 把持续草稿与目标运行分开：draft 用树 mask 在正确祖先链上树扩展，记录父索引、路径概率并保留有限 top-K；target 查询候选中最高权重路径，只验这条，不把整棵树变 target 计算。已验路径由 target 反馈，draft 清掉不相容分支，愿意利用与正确前缀相容的既有候选。**提交是 target 的工作，不是 cache hit。** §2 的一般 speculative sampling 不自动证明 §3 对 top-ranked 路径的真实提议分布仍适用；v1 未闭 cache miss/迟到、候选有效期、非零温度拒绝残差及同采样器逐 token 等价的完整合同。没有自己补成并发一致性算法。作者 [CARD 仓库](https://github.com/hunzhizi/CARD)当前 README 列 Transformers 4.45.2 与不同示例模型；论文 4.31.0 有 Llama3 修改。只看过当前文件/查缓存路径，未绑定当窗运行版本或复现。

比较：PEARL 本来已用 pre-verify/post-verify 使一条 draft 链跨过执行等待，CARD 的增量不是第一次做异步。CARD §4.1/T1 的 3× A800 80GB/NVLink、修改 HF 4.31.0、每条最多 512 新 token；实验默认 greedy，表中另有 Llama2 70B/7B 温度 1，不能说全表 greedy。表 1 的 GSM8K Llama3 70B/1B 由 CARD 报 41.34 vs PEARL 25.76 tok/s；同表 Llama2 70B/7B 温度 1 为 20.30 vs 18.74；说明表内不只对 vanilla，但不能跨论文拿 PEARL 的 4.43× 比 CARD 的 4.83×。PEARL 原文 C.1–3 采用 A100、BF16、batch 1、不同模型/提示选择/输出帽；CARD 仅说以默认配置比较，未交代同优化/同 draft 资源、完整版本精度、并发 SLO、共同随机性或统计重复。Fig 5 的最高值对 vanilla；T2 的 8.75→30.23（查询、不纠偏）→41.34（加入反馈）同一受限工作点；Fig 6–7 显示扩 K 后候选收益变缓而速度可反降。Limitations 的额外缓存 GPU 是资源说明，不把「8 卡中一张」混成主实验。T3 是不同方案下的近似计算量模型，不是实际 target GPU cost 的等价证明。

**建议窄 PRE：** `INFER-SPECULATIVE-DECODING` [Ch48 的跨轮重叠](../../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前)，放在双侧检索/提交段之后、target 概率行身份段之前。现文已有检索、verified guidance、commit 三分，以及靠接受结果选未来分支的 Saguaro；不重复这些。差额是让同一持续生成的多分支候选缓存同时服务独立 target 的单路径查询和「已验前缀反馈后的剪除/续写」，与 PEARL 的单链预/后验证不同。拟句：“还可由 draft 持续积累按祖先串标识的多分支候选，目标只取当前前缀下的一条去验；已验路径回传后淘汰不相容分支，仍有效的候选才供下轮读取。缓存不授提交权，未命中或身份不齐仍回目标解码；扩候选会占用 draft 计算和设备驻留，所测速度不签随机采样等价或生产并发。” 不把拟句中的必要守门条件写作已核实线上行为。

## CRA 2508.04216v1（6，标准）

原证：[§Causal Analysis 式3–5、Methodology 式10–14、实验 T1/F5 和附带 T3](https://arxiv.org/html/2508.04216v1)。数学 beam 中，作者用 PRM 逐步激活训练层级 SAE；用“数学错误且原 PRM 高分”的标签对筛潜特征，按训练经验分箱替换特征坐标，解码再评分后加权；在固定 generator policy 的外部 beam 替换打分。不改原 policy / PRM 权重不等无训练或无额外计算：路径制备、层级 SAE、特征标注筛选、每箱 PRM 重评、搜索与独立正确性回归都需付费。

T1 给 beam=4、每扩展 8 个候选步骤、结束 8 条路径；SAE 语料 18k 轨迹/190k+ 步，8×V100 混精训练，不是线上耗时。以表内 Qwen PRM+Llama-3.2-3B 的 GSM8K 80.1→82.1 为局部结果；实验正文次级 policy 名列 Mistral，T1 此列为 Llama，绑定表身份，不混用。图 5 随机特征反侧仅支持所选信号有区别；对比标签同时由 validity 与原 score 构成，关联不能充分识别混杂。替坐标后的 PRM 输出也不自动等于真实条件期望；式5举平衡先验，方法用经验分布，任一均不自行识别缺失原因、分布外支持或可交换性。保留“评分接口能改同预算形状下的搜索排序”，不采“无偏因果真奖励”或计算预算完全匹配。

**建议窄 PRE：** `TRAIN-RLHF` [Ch31「从可见偏置到未知捷径的审计」](../../../../../books/part-04-training-system/31-rlhf.md#从可见偏置到未知捷径的审计)，在重新制备偏好标签/训练 RM 的分支附近。现文已经区分审计关联、真偏好和重训；差额是冻结生成方和原 PRM，在推理时加潜特征重评分 consumer，由搜索消费新排序而不重训策略。拟句：“发现某类高分错步后，也可保留原策略和计分模型，在搜索时对特征的数个受限替代状态重新评分，再用局部参考人口汇成替代排序。层级特征读取与多次重评不是零成本；由原分数参与定义的错步群只能提出嫌疑特征，搜索结果改善不识别真正的因果混杂。应留同 policy、相同候选预算、原评分和独立结果；信号失配时回原评分或确定性检查。” 该差额是评分权属，不把 Ch79 规划或 RL 更新迁到此处。

## Google 高保真标签选样（6，标准）

原证：[2025-08-07 官方稿 Curation process、Measurement、Experiments](https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/)及[历史件](https://web.archive.org/web/20250807213825id_/https://research.google/blog/achieving-10000x-training-data-reduction-with-high-fidelity-labels/)。先由初始零/少样本 LLM 在不平衡池上打临时类标，正负分开聚类，在重叠区域取相反伪标签的近邻对、预算不够时保空间覆盖，再交专家复标。专家标签随机分给训练和评价；多轮重选，按专家内部与模型—专家的 chance-adjusted Cohen Kappa 差距观察趋同/平台期。此处不把困难区的配对选择当线上人口或两个模型的分歧。初始所举正类 <1% 与众包训练池平均约 5%、专家选择池约 40% 正类是不同人口。

1.8B（Nano-1）低复杂条件 0.24→0.25、高复杂 0.13→0.13；3.25B（Nano-2）0.36→0.56 与 0.23→0.38。专家相互均值分别 0.81/0.78；作者经验性阈值 0.8 是主张，不能升级为必要充分条件，较难任务的均值 0.78 同时已有局部改善。正文简单任务 6 轮叙述约 400 训练/约 250 评价，后段又说 450 训练；难任务 5 轮约 250 训练/150 评价。保两个口径，不挑一个填表。约 100K 众包与数百专家例同时换了标签质量、筛选与类平衡；评价使用经挑选的人群，不估部署 precision/recall、类别基率或净标注成本。生产更大模型的万倍未披可比对照、计算和标注全费，不采。

**建议窄 PRE：** `TRAIN-DATA` [Ch27 在线选择与领域标注段](../../../../../books/part-04-training-system/27-data.md#L515)，放 teacher–student disagreement+coverage 反证段之后、REFINE 前。现有段依赖两个模型的预测差异再保覆盖；这里是同一个临时标注器的两个标签簇间找近邻边界对，再把人工资源交给边界例而不是把伪标签直接训进去。拟句：“同一初始标注器给出的相反伪标签，在表示空间也可能互为近邻；可先按伪标签分别聚类，从重叠区取跨标签近邻并兼顾覆盖，再交专家复标。训练与独立评价先分开，专家内部和模型—专家 Kappa 只回答相应标注人群的一致性。筛选重配类别且替换了标签源，少训练例不代表少全池打分、聚类、专家复标或更低生产成本；仍保随机/分层抽样与自然流量回归。” 不把 Kappa 阈值写成该机制的必要条件。

## Markov Chain Estimation with ICL 2508.03934v1（5，标准）

[v1 §3.2.1–2、式8–9、§4、Fig 1–2](https://arxiv.org/html/2508.03934v1)：比较知真转移矩阵的 oracle、按当前上下文转移计数加 Dirichlet 平滑的估计器及 frozen NTP 预测器。固定 30 状态、alpha=0.1，宽度 8–512 与 1–10k 训练矩阵网格下分见拟合不足、只在训练转移低损失、对未见转移接近统计基线三种；Fig 1 10k steps、五次均值，训练/验证损失与 attention 图不证明唯一内部算法。单矩阵逐序列换状态名使不变结构有不同表观，不能把 k! 重命名当 k! 独立采样的转移机制。正交编码对状态数/先验 shift 有较稳的所测折中，但其 4 层/2 heads/20k steps 对比普通 2 层/1 head/10k，不把全部收益归编码、更不能导出自然语言涌现阈值。约 1000 步上下文、末段交叉熵、造数/训练/长 context 与独立验证均计费。

日期：本窗 CS New；[GRETSI 官方议程](https://gretsi.fr/colloque2025/wp-content/uploads/2025/08/gretsi2025.pdf) ID1593、[会议官网](https://gretsi.fr/colloque2025/) 08-25–29、[同核心会议 PDF](https://gretsi.fr/data/colloque/pdf/2025_lepage1593.pdf) 原件现可读、HTTP Last-Modified 08-22 16:26:02Z。议程、文件改期和当前作者仓库不是窗前完整正文的公开证据。保当窗 arXiv 首发记录；若出现更早可核同核心原件只重开本项，不移旧日期。

**建议窄 PRE：** 改路由为 `WORLDVIEW-LLM-INTELLIGENCE` [Ch8「可表达的估计程序，还要能被训练选中」](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#可表达的估计程序还要能被训练选中)，Ch4 不重复。现文有训练任务人口/可表达算法/留出 shift 分离；差额是区分固定转移算子下的状态重命名与真正换算子。拟句：“固定一份状态转移机制，逐序列换状态名只能打散表面记忆线索；它不扩大真实动力学支持。要区分记住训练转移与按上下文估计，留出不同转移矩阵，同时报告知真矩阵 oracle 和同等上下文可算的转移计数基线；合成状态数、先验和训练容量的受限结果不作通用阈值。” 不在两个章节重复入库。

## ISEval 2508.04017v1（6，标准）

[v1 数据构造、SEDR/GEDR/MTPS、T1/T2、限制](https://arxiv.org/html/2508.04017v1)。以 MathVision/MathVista 造 7 种错误前提，300 每类×有/无显式核前提指令两个版本，共 4200 输入，由人工核合成题资格、o3 判响应；10 个 LMM，开闭源解码设置不统一。同一错误族的 GPT-4o 4.71% SEDR / 55.14% GEDR；报告是按分母的定向比较，并不意味两个机制测到同一自治能力或提示失败是因果缺陷。MTPS 从响应中分图、文、均不偏，不是 attention 的测量，偏信模态不代表该模态真实，也不是给 oracle 真前提。全为错误前提的条件率，不能推出自然输入误报或安全放行率。合成/人工复核、重复调用和独立 judge 校准都有费用。

**建议窄 PRE：** `PLATFORM-EVALUATION-SYSTEM` [Ch66 错误前提段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4519) 与直接下一段。现文拆“识别/仍承接”并有给已知前提的 oracle；差额是另设“只要求检查但不泄露哪一处错”的中间干预，对同题/同错误/同 judge 分无提示、有提示、给定真实前提三臂。拟句：“显式要求检查前提但不给真前提是中间臂，不能代自主发现或 oracle。冻结图片、题面错误和判分器，分别记三臂的识别及纠正后行为，并用有效问题另测误报；输出侧图/文倾向只作描述，不能替代来源真实性。” 只采测量设计，不采自动放行。

## FlexQ 2508.04405v1（6，标准）

[v1 §4.1–4.3 式4–6、§5 Fig 10–12、T2/T6](https://arxiv.org/html/2508.04405v1#S4)。权重 INT6，GLU 网络 down_proj 激活保 8 位，其他目标线性层 6 位；将整数量化值打包为位平面，以硬件 b1 BMMA 形成整数部分积，再按位权归约，分组尺度在计算路径融合。不是原生 INT6 MMA，Blackwell FP6 也不是 INT6。式5显式有位权，打印的分组式6却没显式保该因子（其文字又说位权）；不据此补逐 bit 数值配方、signed pack 或无损舍入。ABQ-LLM 已有任意位宽二进制分解，不能说 FlexQ 首创 b1 方法；该稿局部增量在 chunk 布局/执行流水与分组反量化的联合成本。

Fig 10 RTX 3090 Ti、CUDA 12.1，batch 1/4/8 的平均对 ABQ-LLM 为 1.24/1.24/1.27×；摘要 1.39× 是指特定 LLaMA-2-70B 线性层，不能拼成所有 kernel。A6000 48GB、FastTransformer 的 Fig 11 随序列与支持 batch 变化；Fig 12 是同 batch、seq 1024 的另一口径。T2 部分小幅 PPL 退步（如 WikiText2 LLaMA-2-7B FP16 5.47→5.52），不签无损。T6 去融合反量化项略快于保融合的一行（14.92/15.03 µs），不把每个机制都说成跨形状单调提速。分组权重/激活 packing、scale、中间部分积、额外归约、同步、显存与任务回归均付费；未把论文集成归成 TensorRT-LLM 原生实现。

**建议窄 PRE：** `INFER-TENSORRT-LLM` [Ch49「低位码必须交给匹配的算术消费者」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者) 中 CPU 三值/恢复高精度分支附近。已覆盖位宽不代表原生算术、CPU LUT 和恢复 FP16；差额是现售 GPU 可不先按元素恢复高精度，而先组合 b1 部分积，再按位权和组尺度恢复结果。拟句：“没有原生整数位宽时，可以打包权重和激活位平面，以硬件 b1 MMA 算部分积，在归约中接上位权及组尺度；敏感层保更高激活位宽会改变部分积和布局开销。这既不是 INT6 原生 MMA，也不等于只做一次低位点积；分开核实际指令、数值回归、同批量端到端与显存。支持不合时保成熟整数/浮点核。” 只采局部实现选择，不采有歧义的精确算式和摘要倍率。
