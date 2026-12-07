# 2025-03-29 Daily：非作者独立复核

## 首批六项准入

复核者：主协调 Codex（非作者）。从实际当天原榜复算 `d765b06c3a1d6cd422f372f542b09acc4fd6631095b5f2db97bdb3ed2051cc4d`、2,334,539 字节、436 New／44 Cross／309 Replacement、Friday 28 March。六个具名完整题摘和下列精确身份吻合；只签准入，不签正式证据、Books 或日级。

| 材料 | 准入、最低要求与误读边界 |
| --- | --- |
| #93 [Data Mixture Optimization v1](https://arxiv.org/abs/2503.21023v1) | 3+2+2=7 深入。下一轮配置把数据、规模、预算、评估共同放入 multi-fidelity 策略；模拟寻优收益必须区分生成观察的实际实验预算与后续策略在模拟器的评估。 |
| #145 [MoQa v1](https://arxiv.org/abs/2503.21135v1) | 2+2+2=6 标准。有限激活和跨专家相关性改变混合精度的评估对象；等位预算与实际 kernel/负载另验，不将专家低调用率当“不影响质量”证明。 |
| #380 [How do language models learn facts? v1](https://arxiv.org/abs/2503.21676v1) | 2+2+2=6 标准。受控事实资料的排序/频率下，回忆平台与真正更新需用干预和反侧核，合成事实不等日常概念泛化。 |
| #398 [As easy as PIE v1](https://arxiv.org/abs/2503.21714v1) | 2+2+2=6 标准。反复选中误差样本可替均值揭示稳定敏感组；检查定义时是否需多个剪枝种子、所用影响代理、对未见人群是否有独立检验，不能从样本分组推因果。 |
| #400 [Outlier dimensions favor frequent tokens v1](https://arxiv.org/abs/2503.21718v1) | 3+2+2=7 深入。检验末层 outlier 与词频之间可被其余分量补偿的作用，必须分开消融层、词频统计强弱、训练时点及未覆盖架构；不把激活大视作可剪除。 |
| #428 [Optimal Stepsize v1](https://arxiv.org/abs/2503.21774v1) | 3+2+2=7 深入。可把采样网格选择用给定反向过程的局部误差目标规划，不等最终画质全局最优或无限时间 grid；核固定 NFE 和相同求解器、参考轨迹成本与其它模型失配。 |

代表排除：#452 的 ENSO 围绕地球物理预测及实际气候场，#200 是科学发现特定评估人口，未给可迁移的泄漏控制或改变一般 Agent/RAG 的结果。不是按类别词片面排除，限完整题摘和当前项目范围；没有普扫或科学专业结论。

## 两项深入证据与 Books 写前核准

复核者：主会话（本日报、拟文及实际 Books 非作者）。单独核本节两项的原文、当前 owner 正文差额及[完整拟文](BOOKS_HANDOFF.md)，拟文写前 SHA-256 `a49e306f09471b9d04bb2a4c8b509f94b06c9630c969c87baa62b07d25433d83`。不签其余候选或整日。

- **#93 正式证据及 Ch27 PRE 通过。** [原稿 §§2–5](https://arxiv.org/html/2503.21023v1#S2)：真实小规模观察用于拟合；联合配比、模型大小和截取步数的采集决策，及固定目标尺度 Hyperband 的比较，是在预测器上的搜索模拟。§5 对 full-scale 曲线额外计了目标 FLOP，不是实际完成同等大部署或墙钟实测。拟文给目标点独立验证，不拿模拟最优冒充实训；仅准插在 [Ch27](../../../../../books/part-04-training-system/27-data.md#一个三域配比小例子) 原 L267 顶点采样与 L269 历史日志双残差之间，基线 SHA-256 `98bf23f741c5efef30da0f7bbd4219a5ccefdb3cf060b82706335086c00461eb`，新增唯一标记 `SF-2025-ARXIV-2503-21023`。原段讲在给定样本空间如何选配比或恢复历史关联，不覆盖主动购买哪个规模、哪段轨迹的下一次观察。
- **#400 正式证据及 Ch5 PRE 通过，仅作一处精度修正。** [原稿 §3、§4 Table 1 / Fig. 3](https://arxiv.org/html/2503.21718v1#S4)以 50k 样本的末层极端坐标对照同数量随机坐标。Pythia 的高频偏置与其余分量的总 logit 反侧可复查；OPT/Gemma 的弱影响是同一测试的**下一 token 准确率**，不是任意行为或分布均不变。请只把完整拟文中的「受测 OPT、Gemma 消融影响很小」改为「受测 OPT、Gemma 消融对下一 token 准确率的影响很小」；Stable 不具相同模式，公开语料词频的代理边界照写。仅准插在 [Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从每个神经元存一条知识开始) 原 L44 干预段与 L46 表示/消费者结语之间，基线 SHA-256 `fc3ef9e6fc98242c93291290cc29b15862ebdc374074d342e1470bf07a64e1d9`，唯一标记 `SF-2025-ARXIV-2503-21718`。不重复坐标重排基本论证，不推全局静态语义或量化方案。

只准两处局部写入，落笔前若摘要或邻接变更须定位重核，写后交非作者重读实际段；尚无 POST。

## Ch27 与 Ch5 实际写后复核

复核者：主会话（未写日报、拟文和两处实际书稿）。按批准稿逐字核，Ch5 仅替换获准的准确率限定；每个 source-family 标记唯一。两书实际左肩、右肩和 fallback 保留，分别去掉新增段、标记与随后的一个空行复算旧文件，精确返回 PRE 的基线；限定路径 `git diff --check` 通过。

- [Ch27 L269](../../../../../books/part-04-training-system/27-data.md#L269) **POST 通过**。实际 `6656d8f8a36a0831e0cf6a81d4a411b9c6ca12c8cdb93f61a6e7fe3ffcdaf24b`，去掉新段恢复 `98bf23f741c5efef30da0f7bbd4219a5ccefdb3cf060b82706335086c00461eb`。上承配比空间采样、下交历史混杂，目标模型独立复验与模拟预训练 FLOP 不混合。
- [Ch5 L46](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L46) **POST 通过**。实际 `9f4e690d83aca5256ad555b72dad78cdaa6e8d025702cc380c3fe60dc564a167`，恢复 `fc3ef9e6fc98242c93291290cc29b15862ebdc374074d342e1470bf07a64e1d9`。保留显示有高频坐标与其余输出可反超、OPT/Gemma/Stable 的有限反侧，衔接因果干预、表示和消费者，不是统一定位知识或删维保证。

只签这两处实际改动，可同步整合并释放写位，未签整日。

## 首批余四项正式证据

复核者：主会话（非 03-29 作者）。对读实际 [EVIDENCE](EVIDENCE.md)、[日报 §4](../../29/README.md#4-证据与知识整合)和精确 v1。沿用已通过的日期与准入。

- **MoQa（6，标准，仅报告）通过。** [§§3–5/Table 2–3](https://arxiv.org/html/2503.21135v1#S3)以 token 激活、分配和专家关系分别影响位宽决策。OLMoE 2.95 bit 对 GPTQ-3 是近似位宽且非完全独立控制，MoE-Girl 47.70% 对 47.87% 留反侧；质量实验不给完整驻留字节或 kernel/服务比较。实际 Ch21 已将访问负载与精度敏感性分责，不因该评分器就替换原验证合同。
- **How do language models learn facts（6，标准，仅报告）通过。** [§2.2/Fig. 3](https://arxiv.org/html/2503.21676v1#S2.SS2)实际将目标准备的参考 attention probabilities 放入重新训练，不是整个 checkpoint 接着训。500/1k 早期参考会比训练前更差；后平台干预不是唯一机制证明。[Fig. 5/§4](https://arxiv.org/html/2503.21676v1#S4)图注与正文的初跌措辞不一致，只保初跌未消、末端部分缓解。高频样本加快该平台、后段覆盖低频样本的代价和真实课程分开；本章既有训练可达边界不变。
- **As easy as PIE（6，标准，仅报告）通过。** [§2/Table 4/§4.2](https://arxiv.org/html/2503.21714v1#S4)单标签取各组众数，多标签任一严格多数归属改变即入组；输出不同不带 gold 正误。Table 4 以测试集为分母，EL2N 是训练集早期代理，不能把按分歧择出子集变成独立因果验证。现 Ch66 已分 flip、gold 和重复运行，不写生产剪枝阈值。
- **Optimal Stepsize（7，深入，仅报告）通过结论边界，建议正文补明不认证精确 DP 性质。** [Alg.1/Appendix A](https://arxiv.org/html/2503.21774v1#A1)按有限老师节点选近似路径；App. A Eq.14 只约束进入步的场差，(22)/(24) 及 (30)/(32) 都是近似，不能推出精确的跨步距离次序。一个数学示例：一维参考起终点和参考速度均为零，Euler 时间差 `-1`，学生场 `v(u)=u²/2`；进入状态 `1` 比 `2` 更接近参考，场差 `.5 < 2` 也满足 Eq.14，但一步后是 `.5` 与 `0`，次序反转。不是在否定实验；[Table 3/7](https://arxiv.org/html/2503.21774v1#S4)分别保 200 步 DDIM 参考产生网格、对 1000 步目标测 PSNR，以及固定 Flux.1-dev/GenEval 不同档位，整体 0.649→0.645 与 position 0.220→0.195 并存。仅报告近似搜索、离线实测与边界，不把近似推导转写为采样定理。

首批六项现均有正式证据和 Books 处置；后续批次或整日不在本回执内。

## 第二批十三项独立准入与证据

复核者：主会话（本日报非作者）。对读 [作者证据](EVIDENCE_2.md)、[实际 §3/4](../../29/README.md#3-候选与判断)和精确 v1 必要机制、对照和反侧；未遍历无关附件。接受下列原评分和仅报告，不改日期，不申请 Books。日期实物补核只用于当前争议：#440 在[当窗 stat.ML 主分类原榜](https://web.archive.org/web/20250328112421id_/https://arxiv.org/list/stat.ML/new) Friday 28 March 的 New submissions #1（当日栏 8 项；整个榜 41 条，124,658 bytes，SHA-256 `3b12b7406c4305559c9cdca8838af16a1c2a91ddde7303952b931eb14e23c041`），正是 `2503.20807v1`，与当日 CS Cross #440 同族。DataCite `arxiv.content` / `findable` 的 `registered=2025-03-28T01:55:12.000Z` 是交叉核验，不将三天前投稿当首次公开，也不靠登记上界单独缩成一个自然日。#35 同窗作者站及 #357 固定原榜身份仍依发现记录，#357 仓库回写不证明更早独立正文。

| 项目 | 逐项判据 |
| --- | --- |
| [#33 Dative Alternation v1](https://arxiv.org/html/2503.20850v1#S5) | 6 标准。§5.1 的验证 PPL 用 10,000 条经相应改形的句子，长先组 PPL 可更低却更弱短先倾向。依存重排、残存证据与一般语言迁移不同，现 Ch4 不多定训练课程。 |
| [#35 UniDisc v1](https://arxiv.org/html/2503.20853v1#S3) | 7 深入。联合离散条件、可见部分与 confidence 揭示分开；§4 指出 UniDisc 与 AR 的 modality dropout 不同，Fig.3 的 13.2× 是同拟合 overall loss 的计算量比较；不能拿任一 CFG 档当唯一机制因果或服务费率。联合与单模态检索方向可异，Ch24 已分给定和待生成接口。 |
| [#69 ScreenLLM v1](https://arxiv.org/html/2503.20978v1#S2.SS3) | 6 标准。二阶像素差、top-k 与 OCR 使用已见画面变化，低变化打字可漏；GPT-4o Photoshop 当前动作 Tools 0.243→0.338，不能拿输出格式失败当执行失败。Ch84 保离线输入和运行权限分界。 |
| [#89 Hierarchical AllReduce v1](https://arxiv.org/html/2503.21013v1#S4) | 6 标准。分层选树／排流用模拟轮数；Table 2 BCube 10.2／Ring 18.0，Jellyfish 62.2 输 PS 51.2，是不同拓扑。无真实 GPU 串行算子并发、重试或 step 加速证据，Ch36 不据此替换 collective。 |
| [#116 Shared Geometry v1](https://arxiv.org/html/2503.21073v1#S6) | 7 深入。共同 token 采样 10 万向量对拟合不同宽度的 unembedding，近邻 PCA 是不同观测。此线性映射在所测两家族的干预上有用，不反证共享词表边界，不签内部语义一致或安全认证；Ch5 几何和干预验证已有。 |
| [#121 Sora3R v1](https://arxiv.org/html/2503.21082v1#S3) | 6 标准。视频 latent 条件生成首帧坐标系的点图，仍有下游后处理，假设共享内参。Sintel ATE 0.271/MonST3R 0.155 不胜，另几个数据集尺度不可合并；Ch25 分几何和动作闭环。 |
| [#173 UGen v1](https://arxiv.org/html/2503.21193v1#S2) | 6 标准。视觉 ID 逐步纳入共享 AR 目标；同 1.1B 图生 42.5→52.1 但还低于专用 55.9，不能由训练目标改变签任何 tokenizer 或同计算。Ch23/28 的码域和训练合同不变。 |
| [#179 PilotANN v1](https://arxiv.org/html/2503.21206v1#S4.SS1) | 7 深入。缩维图提名、原向量子图残差距离与完整图 ANN 分成三段，正交性只保主/residual 合回的距离，不保投影 ANN 的近邻。Table 4 同 recall 0.90 2,103 对 11,285 QPS（5.37×），不是该表 3.2× 每美元；Table 5 逐项移除非独立贡献，GPU 够大的 CAGRA 界另留。Ch76 保相同召回、驻留与传输成本。 |
| [#190 LLaVA-CMoE v1](https://arxiv.org/html/2503.21227v1#S4) | 6 标准。probe 决定在哪些层加，另验任务分配、该层实际专家阈及数量。Table 3 Grounding 随机 20.98、本文 25.63、全层 31.68；GQA 同层数选择退于随机。Ch21 不立旧路由必然无退化的规则。 |
| [#256 CoLA v1](https://arxiv.org/html/2503.21383v1#S3) | 7 深入。离线 inverse encoder 可见训练目标，部署 policy 只见前缀；控制 code 不替代外部逐 token 生成。RL 的 42.4/38.2 与另付搜索的 68.2 不混；训练 merge/策略并见 MathQA 的初态反退。Ch31 保真实轨迹、任务和质量独立。 |
| [#305 BOLT v1](https://arxiv.org/html/2503.21483v1#S4) | 6 标准。按相关性分布跨帧抽样；App. B/Table 11 1.21s 特征提取和 1.32s 模型计入 2.53s，不只计 0.003s 选帧。已知 GT 片段不是部署项，相似度也不意味着证据可信；Ch75 分配视频预算，不授证据权。 |
| [#357 UI-R1 v1](https://arxiv.org/html/2503.21620v1#S3.SS2) | 6 标准。136 样本、离线 type/grounding 82.6 对基线 72.3、OS-Atlas 88.0；与 v1 Table 6 自有三类 ScreenSpot-V2 切片分开，不借后版图。Ch84 保实际执行、权限与回执单验。 |
| [#440 Safety–Capability Trade-offs v1](https://arxiv.org/html/2503.20807v1#S2) | 7 深入，仅防御验收。数据差、条件目标、参数附近代理损失各非同层；Assumption 1 印文是 log 概率上界，不给绝对有界或覆盖所有输出，Thm.3 有显式局部 Lipschitz 系数。没有可直接采用的模型上线阈值，不采用任何攻击方法。Ch72 的两个独立验收维度不改变。 |

只核这 13 项，不签另两批、修订或日级；主分类原榜仅定点判断 #440，不将统计其他项目扩进当天来源队列。

## 第三四批九项正式回读

复核者：主会话（本日报非作者）。沿用 03-28 New 各项目的原榜身份，对读[三批](EVIDENCE_3.md)、[四批](EVIDENCE_4.md)与[实际日报](../../29/README.md#4-证据与知识整合)。下列原评分、仅报告通过；没有新增书稿或普遍保证。

- **#332 [SyncSDE](https://arxiv.org/html/2503.21555v1#S3.SS2)，7 深入。** 耦合项消费联合状态，不是独立去噪器权重平均。Table 2 的 best 系数是另一个工作点：BG-LPIPS 0.222 < PTI 0.379，CLIP-S 0.313 < 0.322；固定 `1/λ=5` 是 0.266/0.311。不能不计调参、多条件各自去噪和一致性回归；Ch24 原有共享条件不承担物理状态认证。
- **#382 [JiraiBench](https://arxiv.org/html/2503.21679v1#S4)，6，防御的受影响范围加深。** §4 从测试语言、指令语言和标签人口分开看，基线拒绝是没返回分类，不是分类错误样本也不代表普遍无效。只核评价定义、分母与拒答边界，不读/转载样例。Ch72、Ch66 留普通效用、拒答及覆盖差别。
- **#417 [Unified Bridge](https://arxiv.org/html/2503.21756v1#S3)，7 深入。** Alg.1 端点耦合建路径，再拟 drift；Thm.3.1 是可表示及优化达成时的边际匹配。`σ=0` 对应条件 FM，非零的路径与参考扩散系数和 KL 最优资格另核，不能把有限小批/迭代或离散误差省掉。Ch24 不因理论统一改部署求解器。
- **#420 [MemInsight](https://arxiv.org/html/2503.21760v1#S5)，6 标准。** 属性生成、增强文本检索和最后生成是三条责任。LoCoMo Table 2 overall recall 26.5→60.5 属 Claude-3-Sonnet Priority；Llama v3 Priority 特定子集 28.7 < DPR 34.9，Table 1 又是回答 F1 切片。索引和自动属性不授用户事实权限，Ch77 已覆盖。
- **#435 [VideoMage](https://arxiv.org/html/2503.21781v1#S3)，6 标准。** 分主体与运动 LoRA、推理时联合指导，不是独立参数就保证独立行为。Table 1 ZeroScope、24 帧、50 DDIM 步的 CLIP-I 0.670/0.634 与 T. Cons. 0.983/0.987 分别写，计适配和采样；Ch24 原有一致性约束继续适用。
- **#436 [Mobile-VideoGPT](https://arxiv.org/html/2503.21782v1#S3)，6 标准。** 图像分支的读数选帧后才由视频分支接收，projector 另选 token。Table 3 MVBench 53.5 vs 不筛 54.0、MLP 54.9，且单 GPU 解码率不是设备端全链。Ch23/75 保信息和时间费用分开。
- **#228 [InternVL-X](https://arxiv.org/html/2503.21307v1#S3.SS2)，7 深入。** Table 4 同上采样 47.91、加真实 HR 旁路 49.78、固定 1024 为 49.93；另一通道联合才是 50.23。Table 2 的 ms/token 不是完整延迟，训练 13.5/18.7h 与 FlashAttention 选择不能省略。Ch23 已分先缩格与后续真实输入补路。
- **#418 [Fwd2Bot](https://arxiv.org/html/2503.21757v1#S3.SS2)，7 深入。** 首遍产生不依赖后续问题的连续摘要，非文字或原图 KV。Table 7 的 TextVQA 42.1/54.2、I2T 66.2/70.2 不混 Table 5 只判别损失的 I2T 73.2。没有真实摊销命中，Ch23/45 不立无损或快的验收。
- **#427 [LoCoRe](https://arxiv.org/html/2503.21772v1#S3.SS4)，6 标准。** 让指定候选的局部描述子同读并用有限重叠窗口，非全图库共同推理。Table 4 打乱训练移除后 68.0→65.1，Table 5 的 100 候选 tiny 18.5ms/3.2GB、base 140.1ms/8.9GB 只算受测工作点；Ch76 仍按候选池、重排费用与召回分账。

**#297 排除确认。** [v1 Table 10](https://arxiv.org/html/2503.21464v1#S6) 的路由 6.5251 s 即使相对作者取的均值更快，也不胜同 ROUGE-L 的固定 1.5B（6.5125 s）；已需生成、中间决策与重跑，验证不足以准入新通用机制。安全方向只确认防守评价资源/人口边界。本段不签八个重要修订或整日。

## 八项修订差分与整日独立验收

复核者：主会话（本日报及两处整合非作者）。逐项用 [实际日报](../../29/README.md#4-证据与知识整合)、[作者差分](REVISIONS.md)和下列精确原件判定。只算实际修订的新对照或纠错，旧家族不重评；八条仅报告、深入均通过。

- **#724** [v1](https://arxiv.org/html/2503.18869v1#S4) 与 [v2](https://arxiv.org/html/2503.18869v2#S4) 的 Table IV 两功率列下降约十倍，面积和单 lane 吞吐逐行未动；逻辑综合非 DRAMSim3 或整机实测，Ch54 不引用旧错表。**#518** [v2](https://arxiv.org/html/2403.19647v2#S4) Pythia 原已比裸 Shift/CBP 76.0/67.7，[v3](https://arxiv.org/html/2403.19647v3#S4)新增 Gemma 反向 50.0/86.7 和另付重训的 92.9；§3.2/App. B.2 的 SAE error nodes 和层位不同，不能把不测的全模型机制补给 Ch5。
- **#635** [v2 App. J/Table 6](https://arxiv.org/html/2412.16822v2#A10) 相对 [v1](https://arxiv.org/html/2412.16822v1) 增含保留三分之一完整时步的极端比例测试，27.80→29.21 不符合正文普称 `<1`，不写等质量；缓存对照也区分路由复拟。**#574** [v3](https://arxiv.org/html/2409.15272v3#S3.SS3) 消融和训练数据已在，[v4 §5.2](https://arxiv.org/html/2409.15272v4#S5.SS2) 新的是原 speech tokenizer 消费资格的受控 24.8/25.7/29.2；不能将 Qwen 联合列代缺的单模态列或沿用不同测试配置的旧基线。
- **#430** [作者早期原件](https://raw.githubusercontent.com/tulerfeng/Video-R1/main/previous_version/Video-R1-main-previous/README.md) 确认普通 GRPO 与准确/格式奖， [本期 §3.2/Table 2](https://arxiv.org/html/2503.21776v1#S3.SS2) 新增有序/扰序奖励及 16 帧 32.7→34.6，另一路去 image 不是同因果；原帧和额外 rollout 仍收费。**#608** [旧 v1](https://arxiv.org/html/2411.18620v1) 有阻断诊断，[v2 App. E/F](https://arxiv.org/html/2411.18620v2#A6) 另加高范数控制及真实末层删位的有限 20 层工作点。两试验配对对象不同，不能写成所有任务可剪或服务保证，Ch23/45 不动。
- **#644** [v1](https://arxiv.org/html/2501.04765v1) 原就有训练绕行， [v2 Table 6 与 Table 3](https://arxiv.org/html/2501.04765v2#S4.SS3)新增相对/绝对回注位置（18.81/7.38）与固定步数加 REPA、不是等训练费或推理解码改造，Ch24 不固化推荐层。**#387** 作者 03-03 演示及 03-24 固定 app 原件（16,610 B，实际有同管线、预训练权重和网格输出）早于本窗；[arXiv v1 §3.2/Table 2](https://arxiv.org/html/2503.21694v1#S3.SS2)首披露可具体读的逐步渲染教师与 K=1/2/4 受控结果；无 3D 真值不等无先验、教师或训练成本。两条只计本窗新证据。

**排除与来源。** 核 [当日来源范围](SOURCES.md#官档日期与机构停点)与原榜 436/44/309 三分、四组有界主题；不重扫其余 789 行。独立从 Anthropic 03-31 实档 `publishedOn` 读回 Tracing `09:16Z`、Economic Index `21:00Z`，后者在窗却是同批真实使用分类及人群统计（630 类），非任务成败或匹配成本；[QVQ-Max](https://qwenlm.github.io/blog/qvq-max-preview/) RSS 原字段为本日 00:00:04，官网 MathVision 是思考限额图，不足以归因新架构或替代旧配置。核 Seed 论文 15 条与 03-25/04-01 界，博客 17 条无当日；保 Google Research Pubs 只有轮换卡，不能由 DeepMind 档和晚公开的 QuestBench 正文替补。QuestBench 和 Collab 各挂具名旧论坛/直接证据，不绕过验证。未恢复目录和已停来源只列重开。

明确排除分层另核 #136 离线子图与端侧处理器状态（非生成运行时）、#302 概率期限与边缘设备能量（无 LLM 并发/状态证据）、#329 Intent 提示对照缺匹配的推理预算及执行合同、#101 [PMLR 同核先在](https://proceedings.mlr.press/v265/ferrao25a.html)、#699 [v1 Fig.1](https://arxiv.org/html/2503.11108v1) 已给物化的 `O(i²d)` 与快/省取舍，[v2 Thm.4.3](https://arxiv.org/html/2503.11108v2#S4.SS3)只将相同两种表达的计算明列，不签任意 kernel 下界；#297 及首批两个范围样本沿用独立核对。其它弱版本仅抽检具名的 #719 索引背景和 #736 的原近似目标，未将未复看原件称为逐项验毕；这些样本不触发共同理由的扩查。

**通过。** #428 实际修稿已补近似不认证精确最优性、唯一反例和仍有效的经验数据，并在 [EVIDENCE](EVIDENCE.md) 同步。整理后的 36 家族／36 个证据小节一一对应：16 标准、20 深入（含 8 个不重评修订），34 仅报告、2 真实整合。两处改书均沿有效 POST，§5 外部保留须以缺失的来源原件定点重开，不支持正面证据、Books 或无遗漏断言。此回执是本文日级语义通过，最终状态同步和机器校验由作者记录，不声明外部缺件的全覆盖。
