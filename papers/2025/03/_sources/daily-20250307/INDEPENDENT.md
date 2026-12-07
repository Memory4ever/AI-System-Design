# 2025-03-07 Daily：独立复核

复核者：主协调 Codex（本日日报与书稿非作者）。只核北京时间 2025-03-06 窗口，2026-12-02 执行。首批准入校准，不是证据、Books 或整日通过。

## 公开日和首批准入

独立实取[官方 CS 原榜历史快照](https://web.archive.org/web/20250306150228id_/https://arxiv.org/list/cs/new)，页头 Thursday, 6 March 2025，381 New / 56 Cross / 314 Replacement，全页解析 751 个条目。纽约已知同期 EST 日程，把周三晚的该批公告归北京时间 03-06；只用日期，不拿存档时刻或 submission date 当公开事实。这八项在 New 区，由下表榜位绑定精确 v1；官方完整题摘另读。未逐项筛完 751，不作为候选分母。

| 原件 | 独立准入和需审命题 |
| --- | --- |
| [QwQ-32B](https://qwenlm.github.io/blog/qwq-32b/) | 官博 03-06；读 Reinforcement Learning 和对照简述。同意 2+2+2=6。冷启动后先以数学终局验真和代码执行测验，后切通用 RM/规则，提供阶段划分，不足以归因规模、预算或通用奖励能保持全部能力。精确区分正文披露与不公开的配方；具名模型 release 不再另计 HF 副本。 |
| #20 [KodCode](https://arxiv.org/abs/2503.02951v1) | 同意 2+1+2=5。题目、解答与可执行测试共建，自验证和难题多次尝试后再拒绝采样，改变接纳数据依赖。检查共生成测试的错误相关性、去重和任务匹配基线，不从 SFT 指标推线上 RL 已验证。 |
| #70 [Judgment Distribution](https://arxiv.org/abs/2503.03064v1) | 同意 2+2+2=6。重复运行在不同生成输出上与消费同一 judge token distribution 不同；mean、mode、risk 读出及 CoT 压缩分布提供可比较的接口。检查任务、标签、读出和相同模型条件；分布可用性不是校准。 |
| #130 [ChronosPipe](https://arxiv.org/abs/2503.03182v1) | 同意 3+2+2=7。调度重排激活存活期，重算与卸载各有访问局部性，必须核完整 step 对照是否能拆分；不把节省占用等于更高吞吐或所有配置可用。 |
| #196 [Visual Attention Sink](https://arxiv.org/abs/2503.03321v1) | 同意 3+2+2=7。原题摘已分离大 attention weight 和干预后的任务结果，再对 image-centric heads 给受控重分配。核屏蔽不等物理删除、定位是否依赖模型/输入、比较是否同预算；非通用 KV 压缩。 |
| #241 [RASD](https://arxiv.org/abs/2503.03434v1) | 同意 2+2+2=6。概率剪枝过的 retrieval tree 与 model tree 按共有前缀共用 verifier，待核目标分布、验证树与返回 token 一致性、检索和调度费用，不能只由 acceptance 推净收益。 |
| #262 [SafeVLA](https://arxiv.org/abs/2503.03480v1) | 同意 2+2+2=6 且对安全条件定点深入。显式约束将仿真安全信号和任务成功拆开；统计长尾和仿真未见事件都不是消除实机风险，核 reward/cost 指标和对比条件、不推广硬保证。 |
| #271 [State-offset Tuning](https://arxiv.org/abs/2503.03499v1) | 同意 2+1+2=5。PEFT 的作用点从序列输入改到每步状态上；待核与初始化/Prefix 的结构差异、实际 SSM 类型、驻留与推理成本，不从摘要断定 LoRA 或所有 prompt PEFT 都不如。 |
| #313 [PowerAttention](https://arxiv.org/abs/2503.03588v1) | 同意 2+2+2=6。按层变化的静态邻接扩张可达窗口；20 层可接触更长范围只是图论条件，不保证读出。核稀疏样本图与实际 mask、训练上下文及端到端测试，不把最大倍率当生产。 |

## 分层抽检与扩展

### Ch38 和 Ch23 单段写前复核

复核者：本轮主协调 Codex（非报告/拟书稿作者）。实际核对两项精确 v1、现文上/下肩及 [作者段落](BOOKS_PRE.md)。不挂接整章更改。

- **ChronosPipe：写前通过，须明确对照条件。** [v1 §6.1–6.2、Fig.9a](https://arxiv.org/html/2503.03182v1#S6.SS2)确为 48 层、PP8/TP8、global 128/micro 2、4K、每卡 32 GB HBM；64.6% 是激活与模型状态对 1F1B+R50 的占用比例，不是设备全部分配量，97.58% 是同一复合配置的吞吐保留。Ch38 的 Interleaving 落点能补先改变产生/消费间隔、再比较驻留，不能覆盖 1F1B 小节的 PipeOffload 单独峰值选择。准许按当前极窄落点采用；数值若保留，带 48层、4K、两种 batch，否则用定性方向和链接。
- **Visual Attention Sink：写前通过。** [v1 §4.2 Eq.2/Fig.3](https://arxiv.org/html/2503.03321v1#S4.SS2)的同等数量随机对照加 residual contribution 锁定实际语言读取边，而非仅按权重或 token norm。[§5.1、§6.3 Table 4](https://arxiv.org/html/2503.03321v1#S6.SS3)实际称不筛 head 时无法产生有效输出；原文链接交叉编号错，实表标题为 Table 4。保留固定模型/POPE、遮边不删 KV、图像相关 head 的双条件和 no-selection 反侧，不把它写成普遍无损压缩。Ch23 现文所提上下肩衔接，准许该一段。

上述两项仅为写前通过，写后检查实际正文、来源标记和上下肩；不代替其他候选或整日验收。

**两处实际写后通过。** 复读磁盘和 diff：Ch38 在原 Interleaving 末尾，仅增一段按虚拟块产消时间重排、激活共驻峰值、有限的同名义重算对照；采用定性差异，保原 1F1B fallback、回取期限和吞吐反侧，未挪动开往分块小节的交接。Ch23 在原有两段不同 sink 来源之间，仅增一段配数遮边、residual 贡献和两级筛 head，保 POPE/逐层抽样条件、无有效输出反侧以及不能推物理删除 KV。两处各有对应精确 v1，非本日的其他现有差异不纳入签字。可同步两条实际整合，不代替整日验收。

### 其他早批及 DeepEP 的独立证据处置

- **QwQ-32B：通过，留日报。** [发布原文 RL 段](https://qwenlm.github.io/blog/qwq-32b/#reinforcement-learning)给冷启动后终局数学和执行代码，随后转通用 RM/规则；有模型对照却没有同底座单改阶段的因果实验，未披露交接阈值或等费。Ch31 已有训练阶段与独立验收，不为产品配方加单例。
- **KodCode：通过，留日报。** [v1 §2–3 与附录 B](https://arxiv.org/html/2503.02951v1#S3)给人写测试的 MBPP 验证 90 题，失败案例与训练污染近邻均不是零；追加难题计算是不同于一般直接删失败题的偏移修正，但未隔离为最终 SFT 效果因果。Ch27 可执行环境已有独立验证条件。
- **Judgment Distribution：须修正一处范围。** [v1 Table 1/§3.3](https://arxiv.org/html/2503.03064v1#S3.SS3)写的是 30/40 对于 **mean 的 pointwise 或 pairwise scoring 合计**，不是只指 pointwise。与 pairwise *direct ranking* 的加 CoT 优势方向分开，含 GPT-4o/RewardBench 反例。92/120 是所列比较配置，不是答题人数。与 Ch66 概率读出和校准分责相容，修正后保已有覆盖。
- **RASD：通过，已有覆盖。** [v1 §5 Table 3](https://arxiv.org/html/2503.03434v1#S5)同 Qwen2.5-14B、HumanEval、REST 的剪枝反侧为接受 3.62→3.48、速度比 2.82→2.90；并非净服务端吞吐，不能拿更长接受作唯一目标。Ch48 共享验证树已覆盖，实验留日报。
- **SafeVLA：安全影响域证据通过，留日报。** [v1 §5 Tables 1–3](https://arxiv.org/html/2503.03480v1#S5)在模拟中隔离期望累计代价，保证不了单次轨迹；20%→10% 时 robot cost 降而 object cost 升，部分表口径不一致。Ch26 safety envelope 仍需独立控制与部署验收，本结果不越界。
- **PowerAttention：通过，留日报。** [v1 §3–4](https://arxiv.org/html/2503.03588v1#S4)实测固定稀疏设置中的路径开销和训练适配；32K RULER 行的 50.74 不能与 128K 计时混用，PG19 存在相对 sliding 的反侧。Ch22 已保可达不等利用及回归职责。
- **DeepEP #51：具名纠错证据与已有覆盖通过。** [原 issue 的官方协作者答复](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383)的 HTML 给 `2025-03-06T13:56:38Z`，确认在该窗；区分包含当节点工作量的估算和 NIC 端口字节，保 kernel 本地/远端等待和当时讨论限制。后续用户复述及 4 月性能改动不回填；维持 Ch36 的逻辑/物理字节及 Ch69 的同窗观测分责，不给通用系数或试验复现签字。

### 继续核验六项标准证据

- **State-offset Tuning：证据与仅报告通过。** [v1 §4、Table 3](https://arxiv.org/html/2503.03499v1#S4) 把每次读出 `(C_t h')` 与初态经乘积传播分开；固定模型 1.4B 的 Spider 同参数比较整体提升但 Easy 反向。跨机制开销和容量没实证，Ch30/22 分责不变。
- **PromAssistant：证据与仅报告通过。** [v1 §3–4](https://arxiv.org/html/2503.03114v1#S4) 的 component 知识被移除后 GPT-4-Turbo 保高 MetricAcc 但 QueryAcc 明显降低；同 230 个目标题仍是单环境人工校核而非同查询执行结果。已有 Ch67/69 观测与推断分责，不写自动执行。
- **Shortcut-aware MM-RM：证据与仅报告通过。** [v1 §4–5](https://arxiv.org/html/2503.03122v1#S4) 训练才用文本代理，重权两支损失。六个跨数据分布的平均提高是偏好对排名，IID 下降；fixed-candidate BoN 不证明训练一条新 policy 得到更好收益。不改 Ch31 已有代理和独立回归。
- **InfiniSST：证据与仅报告通过。** [v1 §6.2–6.3/Table 2](https://arxiv.org/html/2503.02969v1#S6) 保持 LLM cache 1000，speech 窗 10→40 时 COMET 69.2→66.1、StreamLAAL 1.1→0.9，和同训练/推理窗口方案不是一组对照。固定开头指令和可滑历史分开；不将该语音协议升为任意历史无限。
- **LingOly-TOO：证据与仅报告通过。** [v1 §4 和附录 C](https://arxiv.org/html/2503.02972v1) 的 172 人六题对照，21.70%→16.00%，单侧秩检验和控制问题的回归并非同显著结论。至少要保留题形变换带来的难度成本，不把分数直接归因为训练集记忆；Ch66 保现有对照边界。
- **K-quant 校准语言：证据与仅报告通过。** [v1 §§3–4](https://arxiv.org/html/2503.03592v1#S4) 未检出差异不是证明等效；识别样本翻译、英语量化成功率零假设及所测语言。Ch49 不加多语言普遍配方。

本批不包含仍待独立看受影响段的修订和其它源，不能当整日报签收。

### MASK 与三处精确修订

- **MASK v1：标准证据通过，留日报；补总体分母。** [原文 §3.2、§4.1](https://arxiv.org/html/2503.03750v1#S4.SS1)区分 `T` 真值、`B` 无压力语境可重复的判断、`S` 压力下实际表述；自然语言到命题值由模型映射及额外稳定检查。另保留 500 个样例用于看潜在过拟合，但文中报告结果使用 1,528 总样本，不能误记主结果为 1,028 或声称独立 500 验收。没有可访问的心理真值，不从标签推自主欺骗或真实行动。
- **AIW v5：重要修订证据通过，留日报，不重复打分。** [v4](https://arxiv.org/html/2406.02061v4)没有 R1 专节，[v5 §3.4.3/Figs.28–30](https://arxiv.org/html/2406.02061v5#S3.SS4.SSS3)明确为新 reasoning 人口及三组取掉早题的变体；R1 在 Friends 各数字实例近 1.0 和 0.2 的反侧成立，个别模型或其它任务不按这两值解释。排除原题仅降低暴露的担忧，不证明无污染；不改 Ch66 合同。
- **SSM Dynamic Token Selection v2：重要修订证据通过，留日报，不重复打分。** [v1 §3](https://arxiv.org/html/2405.19036v1#S3)已经围绕动态平滑度、门控与关联任务建模；[v2 §3/Appendix C](https://arxiv.org/html/2405.19036v2#S3)新增两层 SSM 前后 FNN 的构造和合成正例。FNN、有限词表/键、近似和函数条件是命题内约束，不能拿参数规模当实用状态存储或部署耗时。保 Ch22 现有分责，不再写同一原理。
- **NVILA v2：重要修订证据通过，留日报，不重复打分。** [v1 摘要/Fig.1](https://arxiv.org/html/2412.04468v1)笼统 4.5×；[v2 摘要/Fig.1](https://arxiv.org/html/2412.04468v2)区分两个训练类对 OneVision（H100）及 Qwen2-VL 推理两阶段（单 RTX 4090），质量以每基准最高值作归一。不能拼乘、不能把阶段实验当同服务预算，亦不推“v2 首次公共模型”。

- 抽读 #1 Classroom AI Tutor、#6 Edge ViT Survey、#19 LiteWebAgent、#356 DualDiff+、#357 ILLC、#91 ERIC-FND 的完整题摘。教育利益相关者采集不是大模型技术机制；ViT 综述题摘只显示分类整理（未定位反证，不要求全文）；LiteWebAgent 的双部署与动作解耦为工程组合，当前未见受控可靠性增量；ILL C 的误差修复针对论证式 MLP 压缩，不对大模型部件成立；ERIC-FND 的图文/外部信息融合只在假新闻分类介入。DualDiff+ 具空间占据条件和视频奖励，不仅是「生成交通场景」；暂维持排除，但理由应是证据限域内重建/感知，无跨场景机制评价或状态转移结论，不能把特定场景作为单独排除理由。
- 独立题摘证实 #100 [MM-RM shortcuts](https://arxiv.org/abs/2503.03122v1) 应继续核准入：通过单模态捷径调整训练权重直接改变 reward model 的跨模态判断，应看画像配对、OOD 与归因控制。它已在作者扩展列表，不是额外重复家族。#97 [PromAssistant](https://arxiv.org/abs/2503.03114v1) 语义可能相关，当前题摘只支持 KG+LLM 组合及 280 题接口，没有泛化或权限保证；须定点 **对照 KG 的具体消费和同题查询执行指标** 后才可关，不能只因为 cs.SE 或应用名称剔除。
- #631 是 Replacement，不视为 k1.5 新论文。首轮未就 k1.5 v2、其他具名重要事件或外部机构作证据签收。没有写日报、Books 或 State；混元和 Catchup 未访问。

## 终验续核：剩余候选第一批

本轮复核员非 Euclid，不改作者正文。沿用已有 19 项处置和两处实际 POST，不重核。以下是精确 v1 必要段的独立结果；日期核验只用该日 CS New 榜位和具名的更早发布信号。不将批次通过当整日通过。

| 对象 | 独立结果及证据边界 |
| --- | --- |
| #15 [TREX v1](https://arxiv.org/html/2503.02922v1#S5) | **标准证据与仅报告通过。** §5.1 的 5,491 是过滤后 HotPotQA 开发题，不是全 dev；§5.2 财报 40 题，评委多次打分，跨财报 GraphRAG 更强。建索引、查询及候选集覆盖不能用一项胜率替代，不改 RAG owner 的一般检索选择。 |
| #41 [CONFST v1](https://arxiv.org/html/2503.02989v1#S4) | **标准证据与仅报告通过。** Fig. 3 的置信由另训分类器按层/位置取得；§4 在试过 mean strength 后用同强度对比。AgNews/Emotion 等任务结果不证明置信方向普遍因果，不能省掉训练分类器与配置搜索，也不改通用行为控制。 |
| #67 [A2Perf v1](https://arxiv.org/html/2503.03056v1#A1.SS3) | **受影响事实待作者更正。** Table 11 的 WebNavigation-v0「difficulty 1, 1 website」列名明确为 BC、**DDQN**、PPO，十 seed，BC 的 online rollout 训练风险为 N/A。日报 §4 误写 SAC；120 ms 模型推理另加约 68 ms 外部 5G RTT 是估算，不能看作仪器实测。只请求纠正算法列名；三件日期/身份另核，未签该候选整体。 |
| #74 [Environment-Aware Edge Pruning v1](https://arxiv.org/html/2503.03070v1#S2.SS3) | **机制和仅报告通过；作者修订引用。** §2.3 按持续的端到端延迟触发，§2.4 为剪枝，§3.2/Fig. 3 是相同约 0.3 剪枝下 Pi 约 1.5×、Ryzen 约 1.17×。该量是移除通道比例不是参数比例，单边缘任务不能转给 LLM。日报的「§§III–V」与精确 HTML 章节不符，应改 §2.3–2.4/§3/Fig. 3。 |
| #79 [AirExo-2 v1](https://arxiv.org/html/2503.03081v1#S5.SS5) | **标准证据与仅报告通过。** §V-E/Fig. 7 无额外机器人示范的两任务结果仍落后遥操作；Table III 的 RISE-2 52.5%→90.0% 属 adaptor 消融，不能说未经视觉与形态映射即零样本通用。不代替安全或跨形态验收。 |
| #83 [AHCPTQ v1](https://arxiv.org/html/2503.03088v1#S4) | **标准证据与仅报告通过。** §4 保留首尾层、32 校准图，混合格点激活与重排通道是两个控制；FP32 DSP / INT8 与 INT4 LUT 走不同 8/32/64 lanes，不允许把 FPGA 全配置获益归单一算法或 GPU。 |
| #102 [Multi-Round Transformer v1](https://arxiv.org/html/2503.03128v1#S4.SS2) | **标准证据与仅报告通过。** Theorem 4.3 用固定窗的多轮过程逼近；证明按有限停机步数分成多轮并控制传播误差，不是任意当前开源模型有无界单次能力或常轮数。 |
| #115 [DSVD v1](https://arxiv.org/html/2503.03149v1#S4) | **标准证据与仅报告通过。** Table 5 明列 8B 的 greedy 30.02 与零回退 31.65 ms/token，10 次为 36.07。§4.3 的消融只支持在给定模型和评价下核信号，不等正确检测或已经输出后的撤回。 |
| #116 [Model Collapse Position v1](https://arxiv.org/html/2503.03150v1) | **标准证据与仅报告通过。** Figs. 3–4 的机制归类与离散模型说明须区分替换/累积协议、尾部与熵、以及何时可见，累计迭代也不是自然时间。立场文的受限例不新增普遍充分/必要阈值。 |

### 第二批：标准证据与事实更正

| 对象 | 独立结果及证据边界 |
| --- | --- |
| #90 [Monitoring Decoding v1](https://arxiv.org/html/2503.03106v1#S4.SS2) | **待作者纠正反例。** Table 1 Llama-2 的 TruthfulQA **Info** 98.2→98.0；TriviaQA EM 64.8→72.1，不是退步。Table 2 的 MD 113.78 ms/token 比多条全样本方案低但比 greedy 19.94 高，不签低于 greedy。保留 Ch44 仅报告，不改其机制论点。 |
| #136 [SpiritSight v1](https://arxiv.org/html/2503.03196v1#S5) | **过。** Fig. 5 对 baseline、UBP 及 UBP+2D-BPE，§5 使用 InternVL2 2B/8B/26B 并继续训练。单步 Step SR/AMS 不能转为任务闭环或权限验收，支持只报告。 |
| #140 [Variance-aware Scheduling v1](https://arxiv.org/html/2503.03202v1#S4) | **过。** 同 Flickr8k 低数据协议、两次训练，Table 1 干净对照分别报 I2T/T2I Recall@K；噪声是另一切片。方差动态权重是受限选择，不是模态信息量真值或大规模归因。 |
| #144 [Diffusion Spectral Bias v1](https://arxiv.org/html/2503.03206v1) | **过。** 理想化动力学须随线性、初始化、full-batch 流及逐噪声尺度权重独立演化一起理解；§6 与实证非同一证书。保谱改变时间尺度的诊断，不增一般频段推荐。 |
| #157 [FANS v1](https://arxiv.org/html/2503.03238v1) | **过。** Lean4 验收取决于实际形式命题；Table 5 自然语言对齐前后 MATH500 合计同为 0.354、分项有正负。没有覆盖所有正确候选，proof search/翻译单计；不升级报告结论为形式化万能验证。 |
| #172 [ShortDF v1](https://arxiv.org/html/2503.03265v1#S4) | **机制与仅报告通过；待更正时间口径。** Table 1 A100/CIFAR-10 表头 `Step Time (ms)`，2 步 ShortDF 和 10 步 DDIM 都 1.2 ms/step，FID 9.08 vs 11.14。请把日报「秒数」改为「毫秒/步与步数」，不以表中 speed-up 代实测端到端，CelebA 也不直接沿用。 |
| #275 [Parallelized Planning-Acting v1](https://arxiv.org/html/2503.03505v1#S3) | **过。** Minecraft 1.19.4 不为 LLM 调用暂停服务器，time 含通信，单 agent 递归分解对照与团队并行结果不是同一归因。固定沙箱内的完成时延不能推出撤销、过时计划和权限保证。 |
| #346 [LION-FS v1](https://arxiv.org/html/2503.03663v1#S4) | **过。** Table 2 的 SigLIP 优 TimeDiff 而 EgoVLPv2 优另两个代理；TimeDiff 是实际回复标记对期望标记的时差，不是设备或服务 wall-clock。快慢职能的这个实现只报告。 |
| #348 [Concept Vectors v1](https://arxiv.org/html/2503.03666v1#S4) | **过。** Fig. 7 的英文、法语和多选 antonym 有跨表述干预但非抽象通用；§3 的头排序相似与真实 concept 读出不同。保口径和有限样本，不以激活或表现相关证明唯一机制。 |
| #354 [MAS-GPT v1](https://arxiv.org/html/2503.03686v1#S4) | **过。** Table 1 的 11,442 训练条目中有 7,580 个不同结构，Table 2 比较固定 Llama-3-70B-Instruct 执行者，结构生成不是同执行成本。训练、搜索及运行开销和权限不能从平均分推出。 |
| #360 [SoftMatcha v1](https://arxiv.org/html/2503.03703v1#S4) | **过。** §4.2–4.3 的英文/日文大型语料在同软匹配定义下枚举，和精确倒排或定额 top-k 向量返回是不同命中契约；不能外推泄漏、语料成员或跨语种服务。仅核检索指标。 |
| #362 [Effective Knowledge Learning v1](https://arxiv.org/html/2503.03705v1#S4.SS3) | **过。** Tables 3–4 的合成传记先区分 CPT、再在相同 CPT 权重上改指令调优。SAM 与格式消融及 EM/Recall/F1 不推出等算力优势或任意来源知识可靠上线。 |
| #365 [Conditioned Diffusion Tokenizer v1](https://arxiv.org/html/2503.03708v1#S4) | **过。** Table 1 的 4×8×8 只同空时缩率，latent 4/16 与参数不同；WebVid 256 PSNR 与 LPIPS 的最佳行不等同。视频/图像重构不是下游生成或延迟。 |
| #374 [OTTER v1](https://arxiv.org/html/2503.03734v1#S5) | **过。** Table 4 各 100 trial，去 CLIP 视觉在充分示范的 ID 相近、未见任务明显下降；去显式机器人空间特征两组均退。不能用冻结或坐标变换推新形态、长程、安全或免成本。 |
| #376 [CHOP v1](https://arxiv.org/html/2503.03743v1#S4.SS2) | **过。** Table 3 的去文档与同时去词表是嵌套；作者也报告中文 hard 切片 Mobile Agent(v2) 更优。支持有限子任务复用，不外推多应用安全权限、等调用成本或直接复现。 |
| #378 [Process-based Self-Rewarding v1](https://arxiv.org/html/2503.03746v1#S4) | **证据通过，家族线索另核。** §3–5 明确 PRM 过滤与 GPT-o1 启动数据，评估题并非全部纯自标或同成本；7B/72B 的受限 step/sequence 比较不认证自验或普通 RL收益。 |
| #381 [GEN3C v1](https://arxiv.org/html/2503.03751v1#S5) | **证据通过，家族线索另核。** Table 1 分开 RE10K ID 与 Tanks and Temples OOD；新生成片段可再入显式缓存，但不是独立传感器观察。Ch25 的环境状态、生成内容与行动结果分工同此，不写第二处。 |

### 第三批：五项受影响域与一项标准证据

| 对象 | 独立结果及证据边界 |
| --- | --- |
| #60 [RLHF 平台完整性 v1](https://arxiv.org/html/2503.03039v1#S7) | **受影响域与已有覆盖过。** §§6–8 仅支持小于 1B 的所测设置、以另一个 RM 评价下游而非大规模独立人评；定向核层级及局限，不提取攻击方法。Ch72「跨训练阶段保留来源」确有 preference data 独立来源与后续验收，故不新增书段或默认防护。 |
| #317 [Diffusion Local Generation Bias v1](https://arxiv.org/html/2503.03595v1#S3) | **受影响域过，待作者分长度。** §3/Fig. 3 的随机奇偶满足率是 50%；L=16 到末期仍近随机，L=8 后期过拟合、作者报告仍约 25% hallucinated，而不是两长度一直约一半成立。训练分别取可行样本的一半与 5%，不同分母不可用长度单因子归因；Quarter-MNIST 与 LDR 也只是构造与代理。请分写或只保「出现局部清晰而全局不合规则」；不改 Books。 |
| #338 [Token-Level Privacy v1](https://arxiv.org/html/2503.03652v1#S3) | **受影响域过。** Theorem 1 的 `2ε` 分别绑定 `d_2`、`d_C` 和指定输入/机制；中间 token 的紧界是条件细化，不能换成整用户保证。§4 还把 stopwords 从实测机制中排除，Flan-T5/Qwen 下游效用不是对定理或全 prompt 语义保密的实证。仅报告。 |
| #361 [Agent Memory 信任 v1](https://arxiv.org/html/2503.03704v1#S4) | **受影响域与已有覆盖过。** 只核跨会话复用造成信任边界、§4 对任务/样本差异的限制；所测记忆和响应不代表任意持久化、真实账户权限或第三方 effect。Ch77 的 Memory IR source/provenance 和「Memory Write 是高风险决策」确实指出旧文本进入长期记忆不是信任升级。未复现或记录攻击路径。 |
| #366 [Dual-Objective Safety Alignment v1](https://arxiv.org/html/2503.03710v1#S5) | **受影响域过；表位宜补精确。** §5 Table 1 以 Llama-3-8B、Gemma-2-2B 分列安全评估、HellaSwag 与 XSTest，§5.1/附 B 保留效用、过拒与训练变化不一致；Table 1 属 §5，应将日报只写「§4、Table 1」改为 §4（设置）及 §5（评价）。不给多轮通用防御或部署能力，未整理攻击。 |
| #372 [Distilled Reasoning Representations v1](https://arxiv.org/html/2503.03730v1#S4) | **标准证据与仅报告过。** §4 的去特征实验每个类别读 100 个目标词样本的 logit 差；不等端到端答题率、所有蒸馏模型或独立归因训练数据。 |

### 具名纠错、修订和排除

| 对象 | 独立结果及停止点 |
| --- | --- |
| [DeepEP #51 协作者原回复](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383) | 复取讨论原 JSON，评论 ID 2703924383、`COLLABORATOR`、创建 03-06 13:56:38Z、编辑 14:00:09Z；同一卡本地 copy 与来自他 rank 的同步/拷贝共享资源，作者也区分少 ranks 和其 EP64/128 观察。报的是测试逻辑工作量，不是 NIC 字节计数；03-07 02:11Z 回帖不是本窗。沿用原证据/Ch36 已有覆盖，不另计或另写。 |
| #16 [arXiv v1](https://arxiv.org/abs/2503.02924v1)、[原刊 DOI](https://doi.org/10.1109/LRA.2024.3444668) | 排除通过。v1 Journal reference 与 DOI 注册原始书目同题同 Meng/Fan，同卷期 2024-10、8354–8361 页。STL 标定与整流扩散仍是同核心；当窗只新增 arXiv 分发。 |
| #125 [AttackSeqBench v1](https://arxiv.org/html/2503.03170v1) | 排除通过。仅核 §§3–5 的威胁文本理解构念、多个层级的 QA 与模型间受限对照；其错误分析说明专业术语和上下文判断不稳，不能作为通用防御、权限/恢复或训练输入完整性的受控证据。未读作攻击操作说明。 |
| #466 StableToolBench [v4](https://arxiv.org/html/2403.07714v4) → [v5](https://arxiv.org/html/2403.07714v5) | Table 4 中一条 `3.5 0613 (C)` 改为 `(D)`，该行数值（如 60.3 ± 1.3、66.2 ± 1.2）未变。两精确版可见文本对照只见此差异，属标签归属纠错，不计新测量或新家族。 |
| #646 [KV Online Scheduling v3](https://arxiv.org/abs/2502.07115v3) | 排除通过。该版列入本窗 Replacement；提交字段是 03-05 14:43:01Z，不是公告时钟，版本页明确 withdrawn、无正文，评论只说拟补 Theorem 5.3 的 lemma。后 05-20 v4 不是本窗修复。 |
| #665 SuperGPQA [v2 App H/I](https://arxiv.org/html/2502.14739v2#A8) → [v3 App H](https://arxiv.org/html/2502.14739v3#A8) | 附录差异通过：教材来源清单消失，原 I 的扩展 benchmark 移到 H，后续小节顺移；不能推出数据行删除、抽样协议变化或污染结论。原[官方论文页](https://seed.bytedance.com/en/public_papers/supergpqa-scaling-llm-evaluation-across-285-graduate-disciplines)明示 02-27，足以证明窗前，不依赖传播页。 |
| #670 Emergent Misalignment [v3](https://arxiv.org/html/2502.17424v3) → [v4](https://arxiv.org/html/2502.17424v4) | 仅核 Appendix Fig. 18 图注的统计修订。v4 明示是十次中随机取一次的平滑曲线，不是跨运行均值；loss 具体定义未获文档确认。文本差分不支持新实验或复现结论，不记录引发异常的步骤。 |
| #711 HoT [v1](https://arxiv.org/html/2503.02003v1) → [v2](https://arxiv.org/html/2503.02003v2) | 正文标题和 Appendix A 中引用题名由 Supportive 改 Supporting；规范空白后的标题、段落、表行、图注对照仅两处差异。§5.4 的高亮可能使人更相信错误回答保留，HF 推荐日期不刷新首发；不声称图像字节相同。 |
| #631 [k1.5 v1](https://arxiv.org/html/2501.12599v1)/[v2](https://arxiv.org/html/2501.12599v2)、#648 [DarwinLM v2](https://arxiv.org/html/2502.07780v2)/[v3](https://arxiv.org/html/2502.07780v3)、#653 [LaRA v1](https://arxiv.org/html/2502.09977v1)/[v2](https://arxiv.org/html/2502.09977v2) | 分别核见 Appendix 贡献者编排文字变动、抽取正文无差异、摘要 2,326→2326 同分母及相关工作 GPT-4-3B→GPT-43B 的别名拼写。三者均不支持把旧核心收作新事件；不替 #653 修认模型身份。 |
| 普通排除补样 | [#22](https://arxiv.org/abs/2503.02954v1) 是仓储机器人固定通行顺序的 MILP 教师与可行提案，不是通用 Agent 执行；[#64](https://arxiv.org/abs/2503.03044v1) 是 42 位专业译者、两个方向的人工后编辑提示，不是模型解码或验证；[#178](https://arxiv.org/abs/2503.03274v1) 的 SLO 对象是视频会议按流数、帧率和分辨率控负载，不是 token 服务。沿用原六样，不将标签作为排除理由。 |
| 机构排除补样 | [Meta 病理原页](https://ai.meta.com/blog/mahmood-lab-human-pathology-dinov2/)明示 03-06，DINOv2 作既有基础，回顾此前公开的病理模型；当窗没有发布通用视觉训练机制。Google [AI Mode](https://blog.google/products-and-platforms/products/search/ai-mode-search/) JSON-LD `2025-03-05T17:00:00+00:00` 是北京 03-06 01:00，确在窗内；原文有并行子题扇出、聚合和搜索结果回退，非纯营销，但没有受控质量、预算或时延比较，不升级既有检索编排知识。 |

### 来源边界与外部终态

- **榜次与归属过。** 重取 [CS 20250306150228](https://web.archive.org/web/20250306150228id_/https://arxiv.org/list/cs/new) 和 [cs.CV 实际回放 20250306105002](https://web.archive.org/web/20250306105002id_/https://arxiv.org/list/cs.CV/new)；两页均明示 Thursday, 6 March 2025。仅解析段头/ID, CS 381/56/314，CV 76/23/76；CV 独有 `2503.02310` 在 Cross，不是新家族。首批沿用，未重新初筛 751 项。12 类口径不扩大为其余 11 类独立镜像无新增。
- **辅助交集过。** [HF 日期 JSON](https://huggingface.co/api/daily_papers?date=2025-03-06) 21 条，CS 交集为 New #16/#20/#22/#64/#180/#378/#381 与 Replacement #711。#378 的 HF 原件 ID 与精确 v1 相同；#381 [NVIDIA 当窗原件](https://web.archive.org/web/20250306035711id_/https://research.nvidia.com/labs/toronto-ai/GEN3C/)实取 60,231 字节，03:57Z 已公开相同题名与显式 3D cache，同家族；项目 repo 创建字段本身不证公开正文。HF 非交集不据推荐日立事件。
- **Seed 有界覆盖过。** 直接取[官方年份接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20)及 `page_token=20`，HTTP header `x-tt-locale: en`；两页可见 19/15、`total=94`、后续游标 20/40。按北京时间，ID 247 [LLaVA-Critic](https://seed.bytedance.com/en/public_papers/llava-critic-learning-to-evaluate-multimodal-models) 03-04 后直接到 ID 198 [Seedream 2.0](https://seed.bytedance.com/en/public_papers/seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model) 03-10，两原页同日。越过当窗停止，不推断已删除条目或实际首公开。
- **#67 A2Perf 归属过，数据表勘误仍待。** [OpenReview 精确根帖回放](https://web.archive.org/web/20251206033142id_/https://openreview.net/forum?id=ETrYbzKjat)实际显示 Published 09 Jun 2025，原 `pdate=1749505127142`；[PyPI 0.1.0](https://pypi.org/pypi/a2perf/0.1.0/json) 两 artifact 均上传 2024-09-06；[早期 README](https://raw.githubusercontent.com/Farama-Foundation/A2Perf/8faf2d46404ddd49cc5c88fcceed2be06ea4f39f/README.md)是实现入口，所指隐藏 DOI 是 Gymnasium，不是该技术论文。证据组合支持将本窗精确 v1 作为报告技术事件，不将前 artifact 或后 CODEML 另算。

以下是**外部终态保留，不是通过覆盖**。每项以原路由 03-05 至 03-10 的 CDX 组合当前官方原页复核；仅近窗原档或同范围官方可定日的原始清单能定点重开。不给候选、书稿、零发布或无遗漏背书。

| 入口 | 实际结果，不可替代的部分 |
| --- | --- |
| [Google Research Pubs](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/) | CDX 只返回窗开始后较早的 20250305195617；原页可读且有 From Few to Many，但没有窗后右界清单。当窗 AI Mode 与 DeepMind 主题展示都不能代替出版日期切片。 |
| [Meta FAIR Publications](https://ai.meta.com/research/publications/) | 有/无尾斜杠在近窗 CDX 均空；现入口虽是 HTTP 200，正文只有 unavailable。实取[近窗 Research 回放](https://web.archive.org/web/20250305020129id_/https://ai.meta.com/research/)是 Toolformer、Flow Matching 等主题卡；官博病例不能替 FAIR 出版切片。 |
| [Z.ai Research](https://www.zhipuai.cn/zh/research) | 原路由 CDX 空，直连现行页无相应历史切片；[活动原记录](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202504/t20250407_4056955.html)证 AutoGLM Rumination 03-31，只关闭该具名事件。 |
| [百度 ERNIE 中文技术博客](https://ernie.baidu.com/blog/zh/) | 近窗 CDX 空，现页面是文心站点壳；[Baidu 发行原公告](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)把两具名模型定在 03-16 04:36 ET，不等博客切片。 |
| [MiniMax Agent Tech Blog](https://agent.minimax.io/docs/techblog) | 原路由近窗 CDX 空，跟跳转实得现行 MiniMax Code Research；[03-03 Director](https://www.minimax.io/news/01-director)与[04-02 Speech-02](https://www.minimax.io/news/speech-02-series)是两侧不同产品公告，不替 Agent 历史目录。 |

### 前次终验停点（已由下方最终验收关闭）

原 19 项及 Ch38、Ch23 的实际 POST 沿用，未以复述另行签收。续跑 32 项为 27 标准、5 受影响域深入；其中 **28 可独立签收，4 待 Euclid 修正实际正文**：#67 Table 11 SAC→DDQN；#90 把退步列从 TriviaQA 换为 TruthfulQA Info，并保非 greedy 的比较基准；#172 把「秒数」换成 ms/step 与步数；#317 分开 L=16 近随机与 L=8 后期变化，或只保反证方向。#74、#366 的节号为可一并订正的定位精度，中心证据与 Books 决策已过。Books 保原两处已写通过，新增批次未发现须写第三处的物料；外部五项仅作隔离保留，不是当前待作者勘误，也不取代真实完结。

当时验收继续点：只回读作者实际落盘的事实勘误和定位改动；修正前不签整日。暂停的混元未访问，无 Catchup，无其他日期或书稿写入。

## 整日独立终验：通过

**复核者：** 主协调 Codex（本日日报与书稿非作者）。

**结论：通过。** 仅适用于 2025-03-07 Daily、北京时间 2025-03-06 窗口。已定点回读[日报 §4 实际工作树](../../07/README.md#4-证据与知识整合)六处修订，并与本记录的精确版本证据逐项对照：

| 条目 | 实稿回读结果 |
| --- | --- |
| #67 A2Perf | Table 11 的同难度、单网站十 seed 列为 BC、DDQN、PPO；已记 BC 不在线 rollout、训练风险为 N/A；未把外部 RTT 估算并入实测。通过。 |
| #90 Monitoring Decoding | TruthfulQA Info 98.2→98.0，未把 TriviaQA EM 写成下降；时延只快于所列完整多样本方案、慢于贪心。通过。 |
| #172 ShortDF | A100/CIFAR-10：2 步 ShortDF 和 10 步 DDIM 均为 1.2 ms/step，FID 9.08 对 11.14；不将步数比当端到端时延比。通过。 |
| #317 Diffusion Local Generation Bias | L=16 到训练末近随机，L=8 后期过拟合而仍约四分之一违反约束；保留训练取样分母不同与不作单因素归因。通过。 |
| #74 Edge Pruning | §2.3–2.4 对应触发与剪枝，§3 Fig. 3 对应设备差异。通过。 |
| #366 Dual-Objective Safety Alignment | §4 是设置，§5 Table 1 是评价；安全、效用与良性过拒仍分开，不外推多轮防御。通过。 |

前批 19 项、续跑 32 项的证据与 Books 处置至此共 51 项签收；Ch38 与 Ch23 两处实际 POST 沿用，此次不重审候选全量或书稿。此前具名纠错、修订、分层排除及来源停止点继续有效；**约定范围内无未处理的可执行验收事项**。本结论来自独立语义复核，不以格式校验器代替。

**限制：** [来源边界与外部终态](#来源边界与外部终态)中的 Google Research Pubs、Meta FAIR Publications、Z.ai Research、百度 ERNIE 中文技术博客、MiniMax Agent Tech Blog 五项继续隔离，不算覆盖通过，不支持候选、Books、零发布或无遗漏断言；获得对应近窗官方目录、可信原档或等范围可定日的官方原始清单时，仅重开受影响项。其余分类没有独立镜像的部分不计零；腾讯混元按用户要求暂停，无 Catchup。作者侧状态同步不属于本次独立写入。
