# 独立复核：Daily 2025-03-18

## 首批准入校准

复核者：独立复核 Codex（非本日作者）。范围：北京时间 2025-03-17，仅 [DISCOVERY](DISCOVERY.md) 的四条拟入和两条代表排除。首三项准入及原分档通过，两条代表排除通过；#12 不按本窗首发计入。未复核机构来源、正式证据、Books 或整日覆盖。

独立解析 `/private/tmp/aisd-author-20250318-cs.html` 的六个指定榜位、原题摘和链接。[arXiv CS 原榜快照](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)标 Monday, 17 March 2025，抓取时间 10:00:06Z，490 New / 40 Cross / 283 Replacement；此处不是全榜筛选。按 [2025 年适用的官方规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，美东 03-16 周日 20:00 EDT 对应北京 03-17 08:00。下列 DataCite 原记录均为 `arxiv.content`、`findable`；表内注册时间仅作为当窗公开上界佐证，提交时间不是公告时间。

| New 榜位 / 精确 v1 | 提交 / DOI 注册（UTC，2025 年） | 独立结论 |
| --- | --- | --- |
| #250 [Limits of KV Cache Compression](https://arxiv.org/html/2503.11108v1) | [03-14 06:01:42Z / 03-17 02:07:28Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11108) | **2+2+3=7，深入。** §3.4 定义在成对历史索引上归一化的 tensor attention，区分保存四个因子历史与预计算成对乘积后保存两个矩阵；§4–5 随维数与序列长度的关系切换理论边界。此处有长期价值的是流式状态表示与压缩的条件，不是标准 attention、MLA、淘汰或实机内存的新结论。正式审读须按对应定理核输入条件、近似、随机性与空间单位。 |
| #264 [X-EcoMLA](https://arxiv.org/html/2503.11132v1) | [03-14 06:49:37Z / 03-17 02:08:02Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11132) | **2+2+2=6，标准。** §4 的 SVD 初始化和蒸馏服务于把预训练模型部分或全部改为 MLA，最小差额是混合与全量替换的离线改造路径及质量、缓存权衡；[MHA2MLA 更早 v1](https://arxiv.org/abs/2502.14837v1)已报告用联合 KV SVD 等方法转换，不能写成首次把预训练 attention 改为 MLA。标准审读要区分 teacher、替换比例、质量分布、KV 字节和改造成本；不把容量与平均分直接换算为在线收益。 |
| #192 [Residual Policy Gradient](https://arxiv.org/html/2503.11019v1) | [03-14 02:30:13Z / 03-17 02:05:21Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11019) | **2+2+2=6，标准。** §2.2、§3.1–3.3 将 value-based Residual Q-Learning 的策略定制拓展到 soft/residual policy gradients，给出有条件的逐步奖励解释。新增命题不是通用的 KL 等价或 LLM 效果保证。标准审读核先验支持、折扣与系数的设定，区分 §4 MuJoCo 实验与附录 B 的 LLM 示例。 |
| #12 [RouterEval](https://arxiv.org/html/2503.10657v1) | [03-08 04:07:07Z / 03-17 01:56:45Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10657) | **本窗确有 v1 公告；同核心基准窗外已公开，本批不作为首次或新差额计分。** 见下方早公开证据。 |
| #195 [Beyond A Single AI Cluster](https://arxiv.org/abs/2503.11023v1) | [03-14 02:43:29Z / 03-17 02:05:27Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11023) | **贡献门排除通过。** 社区式/机构式训练的分类、调查与案例与本项目相关，但本次原题摘未给出可判定的新同步机制、收敛边界或端到端代价结论。不据此排除整个去中心化训练方向。 |
| #8 [Energy Stated Preference Surveys](https://arxiv.org/abs/2503.10652v1) | [03-07 10:37:31Z / 03-17 01:56:38Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10652) | **范围门排除通过。** 原题摘比较已有本地/云模型、提示方法与调查对照，负结果改变的是特定能源偏好调查中代理使用的判断，未提出通用训练、推理、部署或模型评价机制。 |

### #12 的窗外公开与重开条件

- [GH Archive 当小时事件档](https://data.gharchive.org/2025-03-11-3.json.gz)（通过 [ClickHouse 的 GH Archive 镜像](https://clickhouse.com/demos/explore-github-with-clickhouse-powered-real-time-analytics)定点查询）记录 `MilkThink-Lab/RouterEval` 的 `PublicEvent`：2025-03-11 03:33:06Z，即北京 03-11 11:33:06；同日 08:49:31Z 还有外部 `WatchEvent`。不是拿提交或数据集建档代替公开事件。
- 早于转公开事件的[作者官仓固定 README](https://github.com/MilkThink-Lab/RouterEval/blob/407bb9abee874bf86912be1002f9fe7eff17d60b/README.md)时间为 03-11 02:32:15Z，已给同题名的得分数据与下载、训练/测试入口、三类候选分组、实际路由器与 oracle/随机对照、基线结果图。定点核 [03-17 01:06:22Z 官仓变更](https://github.com/MilkThink-Lab/RouterEval/commit/82c417310728537b363215528c2dfdd4d943ccb1)，只有 README 增加正确的 arXiv 徽标和链接。旧 README 内的第三方论文链接没有取得可定日的全文，不以这个链接或 README 自报日确定论文首发。
- 早公开结论只针对基准的同核心贡献。v1 §3–4 写明 oracle 与均匀随机的混合、候选集合规模对照及已训练路由器的比较；oracle 使用已知得分，只是回顾性上界，不是可在线执行策略。保留当窗论文作同家族对照。若作者在 §3 的规模曲线或 §4 的比较中查到窗外资料没有、且能改变系统判断的独立证据，只重开该具体差额，不重复计整个基准。

## 首三项正式证据与 Books 处置复核

复核者：独立复核 Codex（非本日作者）。范围：[日报 §4](../../18/README.md#4-证据与知识整合) 首三项，回读精确 v1 和实际 owner 正文。三项正式证据及「仅报告」处置均通过；不重复首批准入，不签整日、Books 写后或来源覆盖，未做代码/实验复现。

### Tensor Attention：因子流、展开流和误差口径

- [精确 v1](https://arxiv.org/html/2503.11108v1) §3.4、§4.1/§4.3、C.1/C.3：C.1 将 `n × d` 个独立 bit 放入第一组 V，第二组 K/V 取全 1，近正交第一组 K 与放大的 query 让目标第一因子的整组配对获得高权重。这个构造确属四矩阵合法输入；在 `d ≥ C_u log n`、允许该 query 的有限内存流式模型中，精确输出成功率至少 0.9 时，作者给最坏情形 `Ω(nd)` **bits**。C.3 用 `(1+η)δ < (1−η)Δ` 维持逐坐标乘性近似下的可区分性，仍是 `Ω(nd)`，不是固定 query norm 下的结论。C.1 展开的 Eq. 9 把 logit 界写成等式，不宜逐项照录；组权重可按目标组 logit 下界、非目标组上界（包括追加的零项）直接夹住，足以支撑日报取用的分离逻辑。
- C.2 精确两矩阵陈述写的是 Kronecker 展开，证明却把 `n² × d` 个独立 bit 直接当展开值输入。固定一个 feature，把其 `n²` 值排成 `n × n`，合法因子流要求它是两个长度 `n` 的列向量的外积，秩至多 1；任意 bit 表不满足，例如 `2 × 2` 单位矩阵。因此不能把该 `Ω(n²d)` 归约移给合法因子流。两矩阵**近似**另有一处原稿冲突：§4.4 定理写 `Ω(n²d)`，C.4 正式定理写 `Ω(nd)`；两条分别保留，不从标题或证明短句替作者统一，也不因此认可受约束流的二次下界。§5.1 Eq. 2 是向量二范数误差，右端按 softmax 权重与展开 V 的范数缩放；§6.3 另有低维、K 范数和有界 query 条件，不能与 C.3 的逐坐标乘性保证配成同一最优性结论。
- **仅报告通过。** 实读 [Ch22 `MODEL-LONG-CONTEXT`](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) 的有限精度、状态容量与最坏情形回读取舍，以及 [Ch45 `INFER-KV-CACHE`](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本) 对表示、展开回写、实际 reader 和质量预算的分账。本文独有的高阶输入及归约限制适合留日报，没有修正这些标准 Attention / 运行时论点；不转成普通 KV 的字节下界、低比特禁令或部署结论。

### X-EcoMLA：改造路径和 Table 2 的精确配置

- [精确 v1](https://arxiv.org/html/2503.11132v1#S4) §4.1 Eq. 8–14/Algorithm 1 分别处理 Q 与拼接 K/V；固定 rank 跨 block 不变，动态 rank 在**离线初始化**时逐层取达到平方奇异值能量阈值的最小 rank，不是按请求换 rank。§4.2 用冻结 teacher 做端到端蒸馏，DPO reference 是蒸馏后的 student。Table 1 在 self-distillation 下分别对照固定 rank 随机初始化、固定 rank SVD 和动态 SVD，另分 50%/100% 替换；动态与固定的逻辑 KV 占用也不同，不能宣称动态方案普遍优胜。Table 3 的纯 CE 反侧仅限全 MLA、95% 动态 SVD、20% 数据且同 teacher 的蒸馏实验；不外推到 Table 2 的具体 8B 行。
- Table 2 所核行是 **100% MLA、`r_kv=128`、`r_q=1344`、`d_qk=32`，逻辑 KV 为原模型的 15.6%**。表标 `Llama3.2-8B-Inst`，§5.1 写 `Llama3.1-8B-Instruct`，不替作者确认具体 checkpoint。按表内同组，蒸馏 3.4B tokens 是 51.20 均分、38.25 MMLU，+DPO 3.6B tokens 是 52.94、39.47；原 `Llama3.2-1B-Inst` 是 52.77、46.05。均分与 MMLU 反侧须并存。MI300 是训练硬件；Table 5 计时属 512 rank 配置，不把它绑定 128 rank 行，也无匹配在线 precision、长度、batch、并发或 SLO 可签吞吐/延迟。
- **仅报告通过。** [较早 MHA2MLA v1 §3–4](https://arxiv.org/html/2502.14837v1#S3)已有 partial RoPE、联合 KV SVD 与适配训练。[Ch15 `MODEL-MULTI-HEAD-ATTENTION`](../../../../../books/part-02-model/15-multi-head-attention.md#从共享-kv-到可执行的压缩状态)已区分 KV head/latent 状态与可分片轴，也不允许 runtime 无损换投影；[Ch19 `MODEL-KV-CACHE`](../../../../../books/part-02-model/19-kv-cache.md#kv-的逻辑最小状态可以由训练结构重新定义)已说明既有 GQA 转低秩 latent 需配套读出、恢复训练和独立质量/成本验收。新稿的固定/动态、教师及偏好优化结果是局部反侧和工作点，不增补通用设计规则。

### Residual Policy Gradient：等权 KL 与连续控制反侧

- [精确 v1](https://arxiv.org/html/2503.11019v1#S3) §3.2 Eq. 15–16：新增奖励加冻结 prior 的 `ω′ log π_prior`、减当前策略的 `α̂ log πθ` 后供 value/advantage，保留原 rollout ratio 的 clipping。当 `ω′=α̂=β`，在可定义 log-ratio 的采样支持上，合为 `−β log(πθ/π_prior)`；取当前策略期望才是相应条件 KL 惩罚，不等于每个样本上的非负 KL。§3.3 Eq. 18–19 将目标再解释为同动力学下未显式观测的基础 reward 加新增 reward，另要求原 prior 是同熵系数的最大熵策略、基础项权重 `ω=1` 等条件；不能仅由代数同权得到。
- §4.2 Table 2 是五 seed 的最佳 checkpoint、500 episodes，表报均值 ± **标准差**。Hopper total：Residual `4401.4 ± 505.3` 高于 KL PPO `3864.4 ± 50.10`，低于 prior `5133.7 ± 33.2`，且更分散；Ant total：Residual `5568.3` 高于 prior `4875.2`，但 basic `1340.8` 远低于 prior `4581.1`，说明总分上涨不等于保住基础能力。附录 B 是按 Boltzmann/近似最优先验作的 LLM 用例解释，不是 LLM 对照；没有稳定性、保留能力或采样效率保证。
- **仅报告通过。** [Ch31 `TRAIN-RLHF`](../../../../../books/part-04-training-system/31-rlhf.md#从-reward-到-policy-objective)已有冻结 reference 的分布软惩罚而非硬信赖域；[Ch32 `TRAIN-PPO`](../../../../../books/part-04-training-system/32-ppo.md#kl-penalty-与-ppo-clipping-不是同一约束)已明确 `pi_ref`、rollout `pi_old` 和当前策略的不同职责，并把采样 log-ratio shaping 与 clipping 分开。这里独立调权的效果限于受测连续控制，不改写 LLM owner 的现有论点。

## 原榜第二轮独立准入校准

复核者：独立复核 Codex（非本日作者）。限 [DISCOVERY 原榜第二轮](DISCOVERY.md#原榜第二轮从标题线索到可验证增量) 的九项拟入（8 New、1 Cross）、两个代表排除和三个既有 Cross 待定的停点。仅准入：九项在下列限定下维持原分档；两条抽检排除成立。未重做首批三项、正式证据或 Books，不签整日、不将关键词结果当覆盖。

从 `/private/tmp/aisd-author-20250318-cs.html` 独立读取指定榜位、相邻完整题摘及固定 HTML v1 链接；[03-17 原榜](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)标 Monday, 17 March 2025，490 New / 40 Cross / 283 Replacement。本轮九项 DataCite 逐项实读为 `arxiv.content`、`findable`，注册时间见下，均只佐证北京时间 03-17 的原榜公开日，不代实际时刻、全球首公开或投稿日。#514 的主类是 `stat.ML`，CS Cross 是同一 `2503.11272v1`，只计一个家族。

| 原榜位 / 精确材料 | DOI 注册（03-17 UTC） | 校准与后续证据边界 |
| --- | --- | --- |
| New #31 [GuideDiffuSeq](https://arxiv.org/html/2503.10683v1) | [01:57:22Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10683) | **2+1+2=5。** §4.1 是在每个去噪步以随机选 token 替代硬投影，不是随机选择投影发生在哪个步；§4.1.3 才比较先 clamp 后 CFG 与反序。与单一 CFG 强度相比，这是可独立选择的离散化/生成多样性工作点。§4.1.1 的正距离 `argmax` 与文字最近邻相反，后续只对该符号及实际取样规则作纠错核查；QQP 的质量/多样性与额外前向不足以泛化成语言解码规则。 |
| New #52 [AR Video Diffusion Error Analysis](https://arxiv.org/html/2503.10704v1) | [01:57:51Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10704) | **2+2+3=7。** 留存可见历史的信息不足，与多步反复生成传播的噪声初始化/score/离散化误差是不同问题；下文限定 Thm. 4.4/4.5、参考帧及实验解释。 |
| New #57 [ZeroMerge](https://arxiv.org/html/2503.10714v1) | [01:58:05Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10714) | **2+2+2=6。** v1 §3.2–3.5 把 head 容量分配、被逐内容的 residual 归并及按归并计数修正 logits 分责；不同于只剪 KV。归并/补偿不直接等价保留原 attention，正式审核容量、质量和运行预算。原榜标题为 ZeroMerge；现页 ZSMerge 的 v2/v3 名称、54K 宣传不回填本窗。 |
| New #60 [AttentionRAG](https://arxiv.org/html/2503.10720v1) | [01:58:14Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10720) | **2+2+2=6。** §3.1–3.4 是先制备答案提示前缀、每个已检索 chunk 生成一个 focal next token；`none` 即跳过该块，否则用汇总 attention 选 token 所在句再拼接，改变检索后的压缩对象。不是少数固定全局 anchors，也不是从头检索文档。后续核错 hint/误删、多跳证据、实际预算及提示生成/分块前向全费。 |
| New #136 [AdaLLaVA](https://arxiv.org/html/2503.10905v1) | [02:02:40Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10905) | **2+2+2=6。** §1 脚注明确“latency budget”用 FLOPs 表示；§3 用图像、问题、预算学出共享模型内的操作开关，限允许激活的 switch 数，再按所选计划解码。外部争用是动机；Table 3 等约束结果不是实测争用时钟或线上 deadline/SLO。按计算代理和任务级准确率比较，后续若引用时延需独立 wall-clock/profile。 |
| New #173 [Condorcet / Nash](https://arxiv.org/html/2503.10990v1) | [02:04:39Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10990) | **2+2+3=7。** 有循环不能严格表示所有多数胜负，与何时有纯均衡是两个命题；Example 3.3 给出循环之外仍有全局赢家的反例。保留定义/无平局限定，见下。 |
| New #177 [JuICE](https://arxiv.org/html/2503.10996v1) | [02:04:47Z](https://api.datacite.org/dois/10.48550/arXiv.2503.10996) | **2+2+3=7。** §3、§4.4/Fig. 4 和 App. E：同一 head 可影响上下文与参数记忆两侧，同时干预的效果还可互相抵消。JuICE 首趟保存未干预激活，再在第二趟加按系数缩放的保存量；JuNe 用同一 head 识别但只在单趟直接缩放。最小增量是分离 steering 信号来源与被干预执行、并用单趟反侧验证，不采普遍 head 列表、内部真值或真实上下文可信度；另计选头/校准、首趟和激活驻留。 |
| New #213 [FlowMo](https://arxiv.org/html/2503.11056v1) | [02:06:14Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11056) | **2+2+2=6。** §3.2–3.5 先训练离散 bottleneck 的重建分布，再冻结 encoder，仅让 decoder 在 flow loss 外消费沿采样链反传的感知目标，倾向原图相近的重建模式；采样器与下游 latent 生成另算。不是单纯换 diffusion，也不把 tokenizer 的等码率重建优势写成生成优势；核 BPP、tokens/码本、采样和反传费及感知权重过高的反侧。 |
| Cross #514 [Dynamic Sparse Token Regression](https://arxiv.org/html/2503.11272v1) | [02:11:23Z](https://api.datacite.org/dois/10.48550/arXiv.2503.11272) | **2+2+3=7。** 样本复杂度分离有价值，但不是标题意义的架构普遍排序，更不是部署最低 heads。见下的近似下界与不同学习器限定。 |

### 三处需要保留的理论边界

- **#514：** §2 的 `qSTR` 由输入给出每个位置需读取的 `q` 个索引，另有 link function；`simple-qSTR` 所有位置共用索引及输出。§3.1 Prop. 3 对特定非线性构造只给大 `d/q` 下 `H=Ω(q)` 的近似障碍；App. A.2 Prop. 21 的精确 `H≥q` 要另加 Q/K 约束，线性 sparse averaging 单头是反侧。§3.2 Thm. 4 用 `H=q`、矩/可逼近性与位置编码等假设和有界类 ERM，在 `N` 上仅对数依赖；§4 Thm. 6 的 FFN 下界限指定正则驻点/min-norm 学习器，§5 Thm. 9 的双向 RNN 下界限特定任务、状态/读出/范数及 min-norm 近似 ERM；simple 版双向 RNN 可低样本。保这个条件性统计分离，不说 SGD 一定达到上界、不把未来位置可索引的任务搬成任意 causal 服务。
- **#173：** §2 的可采命题限**固定 prompt、有限候选、要严格保持所有多数边的标量排序**；在无平局的完整多数图中，无环可拓扑排序，但与拟合完整 BTL/胜率数值不是同一事。Def. 2.3 字面只有 `r(a)>r(b) ⇒ P(a>b)>1/2`，若允许等分，会有常数 `r` 的空真，App. C.2 又使用反向条件；Prop. 2.7 的无三环等价也依赖不缺多数边。正式审阅须核定义和 tie 边界，不采字面无条件 iff。§3 Thm. 3.1 明示 no-tie，对其成对比较的对称零和设定，“无全胜者才无纯均衡”，不能从“有局部循环”直接推出混合，更不认证每个少数群体权利或真实人群的循环概率；IC 下概率命题与实际标签另验。
- **#52：** §4 Thm. 4.4/Eq. 4.2–4.4 把真实数据分布下、以当前噪声输入及参考帧为条件仍遗失的历史信息 `I(Output; Past | Input)`，与生成误差跨步传播分开。长视频 Eq. 4.1 印为等式，但 App. L.1 Eq. L.3 先把成片 KL **上界**到含额外状态的联合 KL 再分解；校准只采用上界的分工，不认领精确等式。充分历史摘要使该 CMI 为零，Thm. 4.5 的 inf–sup 是受限分布族的最坏情形（须进一步查其量词），不将其解释段改成每个视频的下界，也不说一定要保存全部原始帧。继续读 §5–6 的增加/压缩历史、短片与长程 DMLab/Minecraft 分账及反侧；不以有限实验批准动作动力学或所有模型的 Pareto 律。

### Cross 抽检与有界停点

- **Cross #501 [Mamba-ProbTSF v1](https://arxiv.org/html/2503.10873v1)：维持贡献门排除。** 原题摘确有两网分别读点预测和方差、以及电力/交通区间校准结果；未给改变大模型 SSM 状态、长程读写或推理资源的机制/边界，不据此排除其它不确定性反证。
- **Cross #520 [FG-DFPN v1](https://arxiv.org/html/2503.11343v1)：维持范围门排除。** 原题摘有光流引导变形采样的真实局部机制，但所给对照只在 MPEG 帧外推，未显示可迁移的生成模型历史/场景状态条件或独立闭环作用，不因有新模块或 PSNR 提升就入本池。
- 仅从原榜完整题摘回读 **#496** `2503.10834`（明确的子集干预下抽象可辨识，待核可获得的干预/配对与本项目 world-model 状态问题的直接联系）、**#506** `2503.11026`（语音/面部双条件，待核是否有隔离内容与身份的反事实证据）、**#512** `2503.11231`（底图＋逐步无损残差，待核解码端同可见信息的精确码率/计算对照能否改变本项目 codec 选择）。三项仍是已有具名待定，不加分、不凭 Cross 或应用名称关闭；未复核其余 Cross 停止项或 Replacement。

## 第二轮九项正式证据回读

复核身份：本日非作者。实际回读 [日报 §3/§4](../../18/README.md) 九项 exact-v1 与 [EVIDENCE](EVIDENCE.md) 九个对应段落，另核下列必要原件。日报链接与证据段一一对应；正文目前仍是待审阅投影。这里给逐项证据结论及作者需更正的口径，不重做准入、不签整日，不签新一批修订。

### 四个理论或纠错项

- **New #31 [GuideDiffuSeq v1](https://arxiv.org/html/2503.10683v1)：证据通过，保留纠错，仅报告。** §4.1.1 把正欧氏距离同时写进 argmax 和采样 logits，与近邻语义不相容；实际读取[作者固定提交 L34–56](https://github.com/zzbuzzard/GuideDiffuSeq/blob/d31cf6b0f9d21e8a23a93dbd1cff0482f906f2cb/utils.py#L34-L56) 得 hard clamp 对 `cdist` 取 `argmin`、`vocab_logits` 返回其负值。代码只支持局部符号纠错，不反证历史图表所跑的版本。5 步 QQP Table 1 硬 clamp 对无 clamp：BLEU-4 30.75→34.24，self-BLEU-4 59.54→81.76；不能换成随机轨迹改进的证据。§§4.1.3–4 单列 CFG 的额外条件/无条件求值、先分别 clamp 再做 CFG 的两次投影和非单调日程取舍；不写成在线加速或通用文本采样建议。
- **New #52 [AR Video Diffusion v1](https://arxiv.org/html/2503.10704v1)：通过有限命题，补一处显式更正，Ch25 可提 PRE。** 实际日报 §4 已写“上界”；EVIDENCE 仍直接锚 Eq. 4.1，需明记该处印等号，而 App. L.1 Eq. (L.3) 先以数据处理把最终干净视频 KL 上界到扩展轨迹联合 KL，只有后者才按链式法则分解。短 clip 的边缘累积另有 Eq. 4.4，App. L.2 明示只展开无 reference 的证明。Theorem 4.5 用两份成对边缘样本；App. M (M.1–M.4) 的两种二值联合共享这两份边缘，支持最坏情形不可辨识，不支持对任意给定 P 的失败概率。Prop. 4.6/App. N.1 只是链式法则：加同一旧历史的确定统计量后，未由输入解释的条件互信息不增，不授有限模型单调改进。§5 Tables 1–2：DMLab 远距 Prepend-112 的 0.23 对 Prepend-48 与 CrossAttn-112 的 0；48 帧的 Prepend/joint-32 在 16–48 区间 0.28 对不压缩 0.32，且远距仍为 0。Minecraft 远距 SSIM 0.55 对 0.35，近距 0.72 对 0.74；不作画质、长距一致或物理真值互证。
- **New #173 [Condorcet/Nash v1](https://arxiv.org/html/2503.10990v1)：证据通过，明确实证未测真实成环，Ch31 已有覆盖。** Definition 2.3 印出的 `r(a)>r(b) => p(a>b)>1/2` 单向式可被常数评分空满足；App. C.2 实际合约是每条严格多数边都必须让分数沿同一方向，有限图由拓扑排序等价于无环，仍不保证 BT 的概率强度。§3 Assumption 3.1/Thm. 3.1 在固定有限候选、完整无平票、对称常和且未正则化的博弈中，存在击败其他所有答复者才有唯一纯均衡；Example 3.3 的三个败者成环而第四个全胜，故不能以局部环决定是否求混合。§4.4 实际用同一 Llama-3-8B scalar RM 派生 BTL 训练比较，并用其标量给来自同一提示源的 512 个持出题判胜；论文所述对基线 60.55% 只证此代理，该评估器固定 prompt 后不能产生严格多数环。不可当非传递人评、群体公平或无 reward hacking 的实测。Ch31 §「标量读出与胜率识别」已分排序、胜率强度与环流，约 998 行已写成环仅是“未必”存在全胜者并接 Nash 分支；第四者反例及印式纠错放历史对照，不为之另扩 Ch31/Ch66。
- **Cross #514 [动态稀疏检索 v1](https://arxiv.org/html/2503.11272v1)：通过有限统计命题，退回目标函数用词，Ch15 可提 PRE。** §2–3 的输入显式给每个位置的 q 份地址；对满足矩条件及两层网络可近似链接的任务，Thm. 4 的 H=q 单层构造及范数受限 ERM 给出对 N 的对数级样本依赖，不是训练算量或 SGD 保证。EVIDENCE 的“高维内积任务”必须改成“被选输入的中心化平方范数之和”：Prop. 3 在前半高斯/后半零值的合成人口给下界 `1-(q+d)H/(qd)`，在 `d≫q` 时是数量级边界；App. A.2 Prop. 21 实际列出 `d=1` 的构造，还令内容与地址的两个 QK 交叉块为零，给 `1-H/q`，不可引为通用少一头必败。Prop. 3 后的稀疏平均一头可近似；§§4–5 的 FFN/RNN 比较有各自范数型规则与状态/读出条件，共用地址的 simple-qSTR 不能代表每位置换地址。保留合成设置，不推出 GQA 头数、自然文本、算力或服务结论。

### 其余五项

- **New #57 [ZeroMerge v1](https://arxiv.org/html/2503.10714v1)：通过，仅报告。** §§3.2–3.5/Eqs. (9–10) 的 `alpha log w` 在均值 K、`alpha<=1`、同 query 和未合并项 logits 不变时，用 Jensen 证明未合并项分母权重不降，不能外推 V 或后续步等价。§4.3 Table 1 的 A800 80GB、Llama2-7B FP32、greedy、文档 QA、4096+4096/batch 4 中，5% 与 FullKV 为 77.0/62.4 tokens/s、212.7/262.1 s；batch 16 的表 178.36 s 与正文 116.2 s 冲突，均不采用。XSum Table 2 另账：同一 5% 的 Llama2 ROUGE-L 25.72/25.50，Falcon 12.73/22.39，无等质 SLA 或通用无损证据；保 Ch45 既有合并失真／净费边界。
- **New #60 [AttentionRAG v1](https://arxiv.org/html/2503.10720v1)：通过，仅报告。** §§3.1–3.4 是逐 chunk 产生 focal token 或 `none`，汇总注意力，取 top-k 命中 token 所在整句，不是删已经写进引擎的 KV。hint 生成及逐块前向须先付，答题 judge 与证据召回不同。Table 2 的 4K BABILong、Llama-3.1-8B-Instruct EM 为 0.53/5.6× 对原文 0.71/1×、LLMLingua2-large 0.49/3.3×，预算不同。Table 5 固定 300 chunk、k 5→15 的 TriviaQA 对照为 EM 0.80→0.87、压缩 3.2×→1.9×；最终仍有丢证风险，无同条件服务净加速，不另扩 Ch75/76。
- **New #136 [AdaLLaVA v1](https://arxiv.org/html/2503.10905v1)：通过，仅报告。** §§3.2–3.5 是相对预算随输入进入模型，在后半层选 block 或 head/MLP 路径；将 EVIDENCE “profile 预计预算”明确为“FLOPs 代理预算”，不主张测过实机时延。Table 1 MME 样本的 prefill 8.6→5.1 TFLOPs 与 TextVQA 58.2→47.7、ScienceQA image 66.8→66.9 各按列记。Table 3 VQAv2 7B、0.95 预算下 probabilistic/deterministic 的 100.0%/96.1% 是代理守约；§5 的 serving 是未来工作，不给 Ch56 排队/准入或尾延迟结论。
- **New #177 [JuICE v1](https://arxiv.org/html/2503.10996v1)：通过有限对照，Ch15 可提 PRE。** §§3.1–3.2/Fig. 3 先在各受测冲突类型上用符号一致的单头干预效用筛选，再用同输入的无干预前向存 activation、另一次前向在对应位置加缩放的缓存值；固定的是注入的参考，不是第二趟的下游激活或残差。Table 2 Top3 0.24 对 Top10 0.14（目标概率）；Table 3 Gemma Type 3 平均 JuNe 52.7→JuICE 73.4，Type 1 公司创办者却低于原模型（45.4/47.0）；Table 4 Gemma proverb translation 67.1→66.8。不要写成“消除干预冲突”、任意上下文的 head 身份或外部事实校正。
- **New #213 [FlowMo v1](https://arxiv.org/html/2503.11056v1)：通过，仅报告。** §3.3 Eq. (12) 以固定 encoder 的量化码为条件继续训练 decoder，保留 flow loss，并对 8 步采样输出的感知损失反传、用 gradient checkpointing；不采 Table 5 段落“only sample loss”的宽读。Table 5 FlowMo-Lo 前后 rFID 1.10→0.95、PSNR 21.38→22.07；Table 4 较小配置 FSQ 使 PSNR 20.71→21.31、LPIPS 0.15→0.14，却使 rFID 2.87→3.14。“pairwise”在这里是成对重构指标，不是人类偏好。重构用 25 步，未变码不证明无额外代价、MAP 或单步等效；独立 latent 生成另账。Ch23 已有离散码接口／真实码费，Ch24 有生成与感知代理边界，本日保留固定码的具体实证，不新增平行 owner。

### Books PRE 窄案建议

以下仅供协调及审查作者拟稿，不是 PRE 放行、写权限或 POST。三个邻接均对过实际正文。

- **#52 · `MULTIMODAL-WORLD-MODELS` [Ch25 §从全历史条件到有界 History Bank 与 Self-rollout Distillation](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从全历史条件到有界-history-bank-与-self-rollout-distillation)。** 在总述「短 horizon 或安全关键状态仍应保留较完整历史」段后、MagicWorld 特例前。已有取回历史与 self-rollout 两轴，新增的是如何诊断：固定推进器和未来目标，先在可信历史上对照当前窗口、历史摘要及完整历史，测远处信息在固定输入后是否仍可改变预测；再固定历史接口，比较真值回灌与自产回灌的误差累积。补摘要是另一路条件，不保证补齐所有缺失；加训练/减步不能识别输入中根本没有的旧状态。分别计条件提取、保留和展开预算；长距不成立时退到较完整历史/短 rollout/真实重观测。不搬印式等号、最坏情形常数或实景控制结论。
- **#514 · `MODEL-MULTI-HEAD-ATTENTION` [Ch15 §独立归一化与多矩阵读出](../../../../../books/part-02-model/15-multi-head-attention.md#独立归一化与多矩阵读出)。** 放在现有 interaction-rank 段后、下一节「固定输出混合与扩大匹配空间」前。已有固定路由的算子 span 和归一化下界；差额是先问任务要求的统计量：显式地址集合只要求线性平均时可先合一份读出；若目标是每个被寻址值经非线性后再聚合，先平均可能不可逆，需保留足以形成该统计量的信息。只用 qSTR 作受限反例，留合成地址、宽度/分布与 QK 限制，样本界与优化、执行、跨长度分别验收；条件未验保现有读出，不从理论给部署定 H。
- **#177 · `MODEL-MULTI-HEAD-ATTENTION` [Ch15 §先选择干预对象，再区分恢复与局部编辑](../../../../../books/part-02-model/15-multi-head-attention.md#先选择干预对象再区分恢复与局部编辑)。** 放在该节 Scalpel 段后、轨迹触发小节前；与 #514 不在同一邻接。已有「上游会改 residual 和后续 head」警告与候选筛选；只提新增控制：比较干预轨迹在线取方向与固定同输入、无干预前向的方向，两者仍作用于变化的第二趟残差。保同组/同强度对照，分别测联合效果和原任务反侧，另计校准、一次前向和保存状态。它不是选择方向正确性的保证，更不是冻结模型状态；回归或预算不合则回退单趟或不干预。

本批证据回执到此。待作者同步明确的口径修正和 Books 处置；未授整日签名、未做写后复核，后续新增「定点修订差额」不在此回执范围。

## 三处完整 Books 拟文 PRE

本日非作者回读 [BOOKS_HANDOFF 完整拟文](BOOKS_HANDOFF.md) 三段、ROADMAP owner、实际左右相邻正文及 exact-v1 必要原件。以下只对指定段落和邻接签 PRE，不涉及实际写入或整日验收。

1. **#52 · Ch25 `MULTIMODAL-WORLD-MODELS`：按下列一句替换后 PRE 通过。** 实际 [Ch25 左肩](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从全历史条件到有界-history-bank-与-self-rollout-distillation) 是“短 horizon 或安全关键状态仍应保留较完整历史”所在段，右肩是 MagicWorld 的相机与历史读取段，两侧原句保留。两组诊断、成本与回退可用；[v1 §4/Theorem 4.5、App. M](https://arxiv.org/html/2503.10704v1#S4) 只支持成对边缘观测下的最坏情形，不是“输入缺失关系就必然无法学习任意分布”。把链接后的「说明，若过去和未来的关系没有留在可见输入中，多做几次去噪也不能从这些局部训练数据辨认它；」换成「说明，只观测『过去—当前输入』和『当前输入—未来』两份成对样本时，不同联合分布可能诱导完全相同的观测分布；在这种最坏情形下，多做去噪也不能辨认缺失的关系。」保留随后的摘要边界（Prop. 4.6）；近距不保证更好有 §5 Table 2 的 Prepend 对照，前两组是书稿诊断建议，不是该论文逐项实测。
2. **#514 · Ch15 `MODEL-MULTI-HEAD-ATTENTION`：按下列分句替换后 PRE 通过。** 实际 [Ch15 左肩](../../../../../books/part-02-model/15-multi-head-attention.md#独立归一化与多矩阵读出) 是固定位置系数 SSM 的 interaction-rank 段，右肩是“固定输出混合与扩大匹配空间”标题。两数例子正确，非线性特征可先于汇总的反侧保留。把「较少头的逼近下界依赖目标和投影约束，简单平均则可由单头完成」换成「少头逼近的反例用的是被选输入的中心化平方范数之和；将下界收紧为 `H>=q` 的构造另限制 QK 的内容与位置交叉项，而简单稀疏平均在适当的位置编码下可由单头近似」。[v1 §3](https://arxiv.org/html/2503.11272v1#S3) Prop. 3 允许任意 QK，要求足够大维度才给有用的数量级边界；App. A.2 Prop. 21 才是附加约束，Thm. 4 是显式地址下的范数约束 ERM 样本保证，不给实际算量、SGD 或自然序列头数。
3. **#177 · Ch15 `MODEL-MULTI-HEAD-ATTENTION`：拟文 PRE 通过，无必改字句。** 实际 [Ch15 左肩](../../../../../books/part-02-model/15-multi-head-attention.md#先选择干预对象再区分恢复与局部编辑) 是 Scalpel 的 component 局部修正，右肩是“轨迹感知的干预还要区分触发条件与正确性”。[v1 §§3.2、4.4、App. E](https://arxiv.org/html/2503.10996v1#S4) 支持两趟同输入及同组选择：第一趟存选中 head 输出，第二趟把校准倍率乘保存值加到同一位置仍在变化的当前输出；JuNe 则用当前值。Fig. 4 是受限联合干预对照，Table 2 支持更多 head 不必更好，Table 4 有任务反退。拟文把参照、第二趟状态、独立真值验收与各项费用分开，不把实验读成普遍因果或固定 head 身份。

两处替换按本回执写入、其余拟文及两肩不变即可进入本日报作者的写入步骤；未修改 Books 或拟稿。actual POST 等作者实际落盘后逐处复核，本条不预签。

## 三处实际写后复核

复核者：本日非作者独立复核。结论：下列三处实际 Books POST 通过。实读当下正文、每处完整左段和右侧标题或段落、工作树 diff，并与 [本日证据](EVIDENCE.md) 和上节 PRE 逐项核对。三处各为一段插入，source-family 标记各出现一次，毗邻正文未被替换；Ch25 另有不相邻的 S5 正文及 Review notes 改动，不列入本次签收。

1. **#514 · `MODEL-MULTI-HEAD-ATTENTION` · [Ch15 §独立归一化与多矩阵读出](../../../../../books/part-02-model/15-multi-head-attention.md#独立归一化与多矩阵读出)，实际 241 行，POST 通过。** 左为固定位置系数 SSM 的 interaction-rank 整段（239），右为「固定输出混合与扩大匹配空间」标题及首段（243 起）。[v1 §3 Prop. 3/Thm. 4 与 App. A.2 Prop. 21](https://arxiv.org/html/2503.11272v1#S3) 对照后，实写正确区分被选输入的中心化平方范数反例、另有限制内容/位置 QK 交叉项的 `H>=q` 构造、适当位置编码下单头近似稀疏平均。`q` 是每位置显式给出的读取地址数，`H` 是 head 数；对数级只指该合成设置与范数约束 ERM 样本上界对长度的依赖。两数例子和先构造非线性特征的可替代路径均保留，无通用头数、算量或 SGD 保证。
2. **#177 · `MODEL-MULTI-HEAD-ATTENTION` · [Ch15 §先选择干预对象，再区分恢复与局部编辑](../../../../../books/part-02-model/15-multi-head-attention.md#先选择干预对象再区分恢复与局部编辑)，实际 446 行，POST 通过。** 新段与批准稿一致；左为 Scalpel 的 component 局部修正整段（444），右为「轨迹感知的干预还要区分触发条件与正确性」标题及导段（448 起）。[v1 §4.4/Fig. 4、Tables 2/4、App. E](https://arxiv.org/html/2503.10996v1#S4) 对照后，首趟保存的输出只固定第二趟的注入参照，未冻结第二趟残差或后级状态；保留单趟对照、较多 head 与任务反退、校准/额外前向/激活驻留和独立真值验收。
3. **#52 · `MULTIMODAL-WORLD-MODELS` · [Ch25 §从全历史条件到有界 History Bank 与 Self-rollout Distillation](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从全历史条件到有界-history-bank-与-self-rollout-distillation)，实际 1974 行，POST 通过。** 左为保留较完整历史、限制视觉/FPS 证据的整段（1969 起），右为 MagicWorld 的相机与历史读取整段（1976）。[v1 Thm. 4.5/Prop. 4.6、Apps. M/N.1 和 §5 Table 2](https://arxiv.org/html/2503.10704v1#S4) 对照后，落盘已把不可辨识限定为两份配对观测同分布而联合分布仍可不同的最坏情形，不承诺摘要充分或历史越长近距越好。输入充分性与真实/自产回灌的两组诊断分开，没有引用误印的 KL 等号，也不以论文替代物理闭环验收。

可据此同步三项具体 Books 处置；本条不是整日签名，不覆盖其他候选、修订或来源终态。

## 同日三个 Replacement 的定点差额

实际从本日原榜 HTML 核对 2025-03-17 日期标题、#678/#712/#760 顺位与各自 exact-v2 HTML 链接；只审三处，不以提交时间或后来 v3 改写当窗归属。

- **#678 Hallucinogen：同意保留实质修订资格，须替换入选理由。** [v1 §§4.3–4.4/Tables 2–3](https://arxiv.org/html/2412.20622v1#S4) 已有常见对象的 CoT 以及去视觉信息（噪声输入）对照。实际同值：LLaVA-1.5 LOC 82.20→79.51、mPLUG-OWL2 65.50→62.12，v2 Table 4 重列这两项、无新增；v2 Table 5 也保留 v1 Table 3 部分任务行，不能作为新控制。可采用的新增是 [v2 §§4.3–4.4/Table 1 与 Table 2](https://arxiv.org/html/2412.20622v2#S4) 的分层比较与防御提醒消融。常见对象 Table 2 同一 LOC 列，LLaVA-1.5 82.20→83.12、mPLUG-OWL2 65.50→64.32，各自只是 w/o PP 和 w/ PP 的准确率百分比；同一提示层防御并非统一改善，不串 CoT、噪声输入、医疗或部署结论。保留旧 CoT/噪声作为历史对照，不展开诱导模板；本条不签 Books 或整日。
- **#712 EPO：同意重要公式公开变化，归一化更正仍未闭合，不能采为新算法或训练配方。** [v1 §3.2 Eq. (4) 后](https://arxiv.org/html/2502.12486v1#S3) 的 loss 印 `R_t`，正文称 max-absolute；[v2 §3.2 Eq. (4) 后](https://arxiv.org/html/2502.12486v2#S3) 改用 `R̃_t`，定义分母却印 `max(R_{1:T})`，仍与 “maximum absolute” 并存。v2 Eq. (5) 紧前的过程奖励明示 critical=1、否则 0，故带负奖励的符号翻转只是假设有符号回报时的代数区别，不是本文实验错误；按论文给出的过程奖励与非负折扣，正最大值时两种分母相同，若一条轨迹全零则都未定义，正文该处未给 guard 或数据筛掉此例的证明。报告可留未闭口径，不能推已知实际实现。自博弈迭代重采与在预收集轨迹训练是不同数据路径；固定的是执行者权重，不是说实际使用的策略梯度无偏或不需要任何初始化。
- **#760 ReMA：留一处具体待核，尚不签非实质排除。** 实际取 [v1](https://arxiv.org/html/2503.09501v1) 和 [v2](https://arxiv.org/html/2503.09501v2) HTML 后结构化比较：31 个 HTML table 元素中仅一个表的序列化内容有差异，162 个 MathML 对象、15 个 figure caption、二至四级标题的归一化集合均一致。差异表由 `Llama3.1-8B-Instruct / RewardBench970 / JudgeBench / Average` 的行唯一定位；已见两版 RewardBench970、JudgeBench 下主要候选数值相同，但打印的差分摘要在表尾之前截断，后续逐行获取 v2 超时，未确认变化单元格。重开只需要这张表的两版行或 exact PDF 对应页，区分值、列身份与纯排版；不把 05-27 v3 的改动回填。

## 三条 Cross 与三条 Replacement 独立校准

以本日留存的 [2025-03-17 官方 CS 原榜](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)重新解析六个顺位；#496/#506/#512 为 Cross exact-v1，#678/#712/#760 为 Replacement exact-v2。确认的是当窗 arXiv 事件，不以标题上的提交日期替代公开日，也不将同家族会议出版或后续版本另计一项。以下只复核六条具名线索。

### Cross 新稿

- **#496 [On the Identifiability of Causal Abstractions v1](https://arxiv.org/html/2503.10834v1#S3)：技术准入 2+2+3=7；首公开归属暂缓，暂不进 Books。** §2.1 读的是同一因果系统的成对干预前后观测，干预目标未知，但不是从任意被动轨迹配对；目标干预后改用独立于干预前噪声的新噪声。§3.2 Thm. 3.1/Eqs. (14–15) 假定忠实图、绝对连续的噪声/潜变量生成条件和可微机制、微分同胚混合；以各干预目标集的非后代集合生成的划分，把在所有集合中成员关系相同的变量合成一块，识别到相应无环商图抽象，不是组内逐变量、唯一内部边或真实任务出因果。Thm. 3.2 对同非后代集的干预目标交集若为单元素且该潜变量一维可再谈解缠，不恢复组内图。§4/App. D 是线性高斯加旋转混合的玩具似然例，不是可扩展恢复或物理验证。相同题摘/作者的 [AISTATS/PMLR 正文记录](https://proceedings.mlr.press/v258/li25g.html)是同家族；发现确切 [OpenReview 条目](https://openreview.net/forum?id=RKiOGRrABL)，页面提示浏览器验证，未取得早期公开字段或公开正文。官会的 [03-10 camera-ready 截止](https://aistats.org/aistats2025/camera.html) 不等公开；若补到同 ID 的带日期公开正文或正式公开记录，只重开本条首公开和 v1 差额。当前可在报告保留理论和待定原因，不作本窗首发计数或 Ch25 采用依据。
- **#506 [MAVFlow v1](https://arxiv.org/html/2503.11026v1)：当窗新 v1，2+1+2=5，标准证据通过，仅报告。** §§3.1、4.1–4.2 的离散内容单位先翻译并恢复时长，语音 x-vector 与逐帧面部情绪 embedding 是渲染条件而非另一份翻译标签。§5 / Table 3 的 MAVFlow 与 AV2AV 使用同一 unit 翻译器，四个 X→En 的 ASR-BLEU 在这两个直接系统之间均小幅上升，例如 Es 26.57→26.97、Pt 24.51→24.97；不是四列有升有降，也不胜过所有级联基线，不能证明逐句内容保持。Table 7 必须分语料：无条件→单视觉的 CREMA-D 情绪准确率 28.66→26.83；仅音频→双条件时同列 35.85→36.46，但 **CREMA-D** SS 0.391→0.388，**MuAViC** SS 则 0.487→0.504，不采正文跨语料统称的普升。均为分类/相似度代理，不认证身份或真实情感。另见同家族 [ICCV 出版正文](https://openaccess.thecvf.com/content/ICCV2025/papers/Cho_MAVFlow_Preserving_Paralinguistic_Elements_with_Conditional_Flow_Matching_for_Zero-Shot_ICCV_2025_paper.pdf)，不回填数字；Ch23 已区分内容单位与旁路副语言信号，不另写成通用视觉引导结论。
- **#512 [Masked Lossless Image Compression v1](https://arxiv.org/html/2503.11231v1#S3)：当窗新 v1，2+1+2=5，标准证据通过，附纠错，仅报告。** §§3.2–3.6/Algs. 1–2 的 ELIC 底图与真残差分账：概率模型和带随机种子的 mask 决定哪批位置和分布先处理，算术编解码器传送/恢复真符号，后续只把两端已经可重建的位置当条件，不由网络抽样替代真残差。§3.6 的批级流水与组间依赖可使编码搭接、解码更串行；§4 Table 3、Kodak、cosine schedule、同温度，`T=12→32` 只计 residual，8.11→8.04 bpp、decode 3.246→8.758 s（RTX 2080 Ti 等披露环境），全码率另看 Table 1。定点反证：§3.3 Eqs. (1–2) 把偏置残差按 4 个低位切开，故 16 就已产生非零高位；邻文却称整个 `[0,63]` 可使高位全零。不能照抄省略高位的阈值，也未验证实现有何修正、有限精度 CDF 和随机序列能否跨环境一致、或逐位回环。Ch23 已有共享重建状态/真实码费边界，不推新 codec 配方或生成质量。

### Replacement 差额

- **#678 Hallucinogen：实质防御评估修订，仅报告。** 沿用已独立核对的 [v1 §4](https://arxiv.org/html/2412.20622v1#S4) 与 [v2 §4](https://arxiv.org/html/2412.20622v2#S4) 对照：v2 新增的分层比较和防御提醒消融提供实际差额；同一提醒对不同模型有正有负，不是可靠的视觉证据补偿。CoT 与视觉证据退化的常见对象对照是 v1 已有的数据，v2 的重列不计新增；注意力观察不作因果。这里只采防御侧定性评价，不转录材料，不推临床或线上有效性，不改 Books。
- **#712 EPO：同家族重要公式修订，纠错未闭，仅作报告保留。** [v1/v2 §3.2 Eq. (4–5)](https://arxiv.org/html/2502.12486v2#S3) 的实际差额是归一化量写入 loss，不是新策略梯度、也不是归一化已经修好。文字 max-absolute 与式中普通 max 并存；在论文 0/1 过程奖励下，非零最大值时没有负分母翻符号的实验问题，全零轨迹才是文面未交代的边界。找到 [ACL 同家族正文](https://aclanthology.org/2025.acl-long.747/)列出的作者仓及官数卡指向的 [DAMO-ConvAI/EPO](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/EPO)，公开 GitHub API 返回 403 rate limit，未证窗内不可变代码或 guard，停止当前取证，不由后来公开仓反推 v2 实验。若需重开只核该归一化/过滤的可归属提交。
- **#760 ReMA：上节未决已解决，归同家族既有；保留修表说明，不入实质候选。** 实际逐行重取并对照 [exact v1](https://arxiv.org/html/2503.09501v1#S4)、[exact v2](https://arxiv.org/html/2503.09501v2#S4)：Table 1(b) 的 Llama3.1-8B-Instruct 去掉第二条 Average `61.51 / 66.65 / 65.53 / 70.00`；该行连增量标注均与两版附录 B Table 2 的 **loose 切分**完全一致，仍在附录原位置。主表保留各自 RewardBench970/JudgeBench 行及与这两行相符的 Average `60.39 / 67.41 / 67.02 / 68.31`（误差不超显示位舍入），Qwen2.5 行没变。这不是重新跑实验或重算主表成绩，而是移除误放的另一切分汇总；结合上节的公式/标题/图注比较，不再把它挂起为未知实质修订。不读取或回填 v3。

本批仅为六项定点回执；未签本日日级覆盖、来源终态或其他候选，未改日报、Books 或 State。

## New #322、#328、#330 独立准入与原件回执

本日非作者重新解析 [2025-03-17 CS 原榜](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)的三个顺位，原榜 HTML 各自直接指向相应 exact v1；只处理这三项，不复核已投影第三批四项或同榜余项。以下签准入及独立核实的原件事实；本次回读时三项尚未落本日正式候选证据，作者落盘后另核实际稿。

- **New #322 [LLMPerf v1](https://arxiv.org/html/2503.11244v1)：2+1+2=5，准入通过；建议仅报告。** §§II–III 的输入限 1D OpenCL、目标设备/编译与运行环境固定；估计器使用源码和可见 launch 参数，不知道所有真实数组内容。简单生成路径使数组长度、部分标量和 global work size 同变；§IV-A 的实验设备是 V100S PCIe 32GB / OpenCL 2.2。Table III 的 2B-400K 生成集验证 MAPE 24.25%，且训练/验证按 kernel 分开。§IV-C/Table IV 的 46.11% 是同一模型在未进训练的 SHOC/Rodinia 12 个适配 1D kernel 的平均，标签为每输入重复实测（一般 100 次）均值；二者不是等分布重测。外部 NN 20.93%，而固定 global size 改真实数据量的 Scan-bottom_scan 为 63.0%，表中 Scan-reduce 为 65.85%；CSR scalar 的变化方向也没被正确捕获。写表中的逐项数，不采用段落互换 BFS 与 CSR scalar 的数；不要把这组支持变动写成隔离单因素因果、绝对延迟精度或替代 profiling。Ch54 已按真实负载和设备区分模型估算与实测，这组窄域反侧留日报。
- **New #328 [Step-Video-TI2V v1](https://arxiv.org/html/2503.11251v1)：2+1+2=5，准入通过；建议仅报告。** [作者仓 News](https://github.com/stepfun-ai/Step-Video-TI2V#-news)实读分别把推理代码/权重、测试集与指向本 ID 的技术报告标为 03-17；同家族记一次，不据此认证本地加载或精确发布小时。§2.2 静态图像 latent 仅在首位，时间余位零填充，与视频 latent 通道拼接使 patch embedding 输入由 c 到 2c；§2.3 将训练光流幅值统计通过 MLP 与 timestep embedding 合入 AdaLN-Single，推理改的是标量强度，不是指定轨迹、动作或镜头方向。§4.2.2/Table 3 同模型 motion 5→10，Dynamic Degree 36.58→48.78，但 I2V 95.50→95.11、图像主体一致 97.85→97.44，Camera Motion 49.22→48.15；外部 OSTopA 的 Dynamic Degree 53.41，不能把调高强度写成所有质量领先。§4.1 超过 80% 为动漫训练素材，Table 2 实景指令依从弱于部分对照、部分基线拒图，不能合成普遍画质或物理能力。Ch24 邻近已保留首帧约束及光流代理不能签真实运动的边界，不由此扩 Ch25 动作控制。
- **New #330 [Line of Duty v1](https://arxiv.org/html/2503.11256v1)：2+2+2=6，准入通过；建议仅报告，定点修摘要解读。** §§3.1–3.2 / Eqs. (1–3)：同一模型先按题型生成 450 可行＋450 不可行，人工剔畸后选 400＋400，再在尝试阶段给标签或回答。A 的分母是该组全体题，分子是可行/可行与不可行且理由同类；F 按生成端不可行子集，I 按复判端不可行子集，错理由不是一致。Table 2 的 0.80 是 GPT-4o Challenge+QAP 与 Mistral Large Vanilla 各自的 A，GPT-4o 跨协议汇总是 0.78；不能把协议内约 20% 的分歧写成摘要字面的“超过 80% 不确定”，亦无现实场景失败率。人工清理不等独立能力/权限金标；直接回答只在该协议里记作可行，并没有验证回答正确、外部动作成功或应当允许。Ch66 已分自报、实际行为和独立真值/授权；本项保留协议反例，不作新评判标准。

## Google 与 Meta 的历史覆盖边界

- **Google：已读有界切片；Publications 逐日历史缺口仍在。** 独立取回 [03-16 13:17:28Z 原档](https://web.archive.org/web/20250316131728id_/https://research.google/pubs/) 和 [03-18 09:37:40Z 原档](https://web.archive.org/web/20250318093740id_/https://research.google/pubs/)，这次解包 260,793 / 260,080 字节；按实际标题链接解析，各 15 张 publication 卡、仅 4 张重合，列表不提供可用于 03-17 首公开判定的逐条日级字段。后档新出现的 [Google Ads moderation 官卡](https://research.google/pubs/zero-shot-image-moderation-in-google-ads-with-llm-assisted-textual-descriptions-and-cross-modal-co-embeddings/)只印 2025，作者题摘是人工校订政策描述与图文相似度筛查；它链接的 ACM DOI [Crossref 正式出版字段](https://api.crossref.org/works/10.1145/3701551.3706127)三项 `published / published-online / published-print` 均为 03-10，2 月的 `created` 不是发表。该具名线索窗外并已处理，无需因 ACM 正文页面取不到再尝试访问。另一变化卡 PreFix 的 [CGO 官方同题同作者摘要及排期](https://2025.cgo.org/details/cgo-2025-papers/47/PreFix-Optimizing-the-Performance-of-Heap-Intensive-Applications)为 03-04 的报告，不把后档上架当新。另读 [Research 3 月 Blog](https://research.google/blog/2025/03/) 的 03-06/03-18 相邻档及 [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 的 03-11/03-24 两侧具名卡；这些只签各自目录切片，不能代取 Google Research 当日论文全集。
- **Meta：已核 Blog 和 Research 原页；旧 Publications 当窗目录不可恢复。** [Research 原档](https://web.archive.org/web/20250318083925id_/https://ai.meta.com/research/)实读 251,028 字节，为介绍/策展页而非逐日论文清单；[Blog 原档](https://web.archive.org/web/20250318083854id_/https://ai.meta.com/blog/)实读 188,210 字节，实际卡包括 03-12 Smartly、03-06 DINOv2 病理研究介绍、03-05 Sofya；[SXSW 正文](https://ai.meta.com/blog/sxsw-meta-llama-open-source-innovation/)为 03-18 活动回顾。仅查 [旧 Publications 的公开可用性元数据](https://archive.org/wayback/available?url=https%3A%2F%2Fai.meta.com%2Fresearch%2Fpublications%2F&timestamp=20250318160000)，本次实返最近快照 `20261006102826`，未尝试访问受限旧目录。reWordBench 只定点对同 ID：本日 CS 原榜无 `2503.11751`，紧邻次日原榜为 #58，[DataCite 原注册](https://api.datacite.org/dois/10.48550/arXiv.2503.11751)为 03-18 03:28:47Z / findable，非发表时刻。作者已读机构页的 03-17 标签未带可定位公开的时区或当时可读正文，不升级为本窗正面候选；没有用次日报告替本次证据。

只确认以上来源切片和排除。两处目录历史缺口供作者隔离为保留项，不用于正面证据、Books 或无遗漏断言；只在补得本日逐日可定位的历史目录，或某具名材料的当窗公开正文/可核重大修订时定点重开。未签整日覆盖，未改日报、Books 或 State。

## 三项正式投影及两处来源保留复核

本日非作者实际回读 [日报 §3/§4/§5](../../18/README.md)，与上两节已读原件回执逐项比对；此次不重读全部论文，不复查其他线索。三项候选的日期均为北京时间 03-17，表与正文使用相同 exact-v1，Books 均为仅报告。

- **#322 LLMPerf：正式证据及仅报告通过。** 实际 §4 将固定 V100S/OpenCL 2.2 和 1D 适用域、按 kernel 留出生成集的 24.25% 与 12 个外部 benchmark kernel 的 46.11% 分开；Scan 各数字、重复实测标签及端到端/跨架构不可外推均保留，未采用正文与表不一致的 BFS/CSR 数值。Ch54 实测约束不变。
- **#328 Step-Video-TI2V：正式证据及仅报告通过。** 实际 §4 分开首帧图像和光流幅值条件；同模型 5→10 的 Dynamic Degree、I2V 和图像主体一致性分别按 Table 3 实列，没有把强度写成方向/轨迹。保真实域、动漫训练偏重、部分对照拒图及同家族账，不推出动作执行或物理一致。
- **#330 Line of Duty：正式 §4 证据及仅报告通过，§3 有一处措辞待同步。** 实际保人工清理后 400+400、A/F/I 分母、GPT-4o Challenge+QAP 的 0.80 与跨协议 0.78 的区分，也未把模型回答当正确、执行成功或获授权。§3「摘要与正文分母差异定点核」改为「摘要所称不确定比例与正文一致率冲突；以式 (1)／Table 2 的协议分母为准」。没有证据证明摘要另用了一个分母。此处不改评分/处置，不需重读原文。
- **Google / Meta 来源保留的实际投影通过。** §2 以 `SRC-GOOGLE-AI`、`SRC-META-AI` 分行标受阻并锚上节，分别留下 Ads moderation 03-10 与 reWordBench arXiv 属下窗的具名排除。§5 将两处历史目录缺口与可执行的余项分列，排除正面证据、Books 和无遗漏断言，并给逐日可定位目录或具名当窗正文的定点重开条件。这里签保留口径，不签两机构全窗覆盖。

作者可同步 §1、§6 中三项实际稿待复核的状态及 #330 表述；其余线索仍由作者推进，本回执不签整日。

## 五项追加候选及一项排除的独立复核

本日非作者回读实际 [§3–4](../../18/README.md#3-候选与判断)、[DISCOVERY 定点补读](DISCOVERY.md)、同一 [CS 原榜快照](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)及六个精确 v1。实读原档 2,435,253 字节，页头 Monday, 17 March 2025，六个紧邻题摘均在 490 条 New 内，编号、ID、题名逐一相符。归属北京时间 03-17 的 arXiv 公告（当期 EDT 周日 20:00 对应 03-17 08:00 BJT）；03-13/14 UTC 是版本提交，不计公开。五项未取得改变归属的更早同核心公开原件；这不是全球首发或整榜无遗漏断言。五项分别维持 2+2+2=6、标准审阅，不签实现、复现或日级覆盖。

### 五项准入、证据和 Books

- **#79 [KVTP](https://arxiv.org/html/2503.10742v1)：准入通过；§4 数据人口须改后投影。** §§3、4.1–4.2、5.1–5.3：微调 SigLIP 相关性预测，加局部/全局帧 context；问题相关性分配逐帧 token 配额，具体取哪些 token 仍交原剪枝器。**SparseKV-QA 全集从七套来源筛出；VideoMME、EgoSchema、NeXT-QA 三套是主评测子集，余下人口用于预测器微调。** Table 2 的 7B PruMerge 加 KVTP，VideoMME 59.77→63.29，但相对原模型 FLOPs 28%→36%，且 NextQA 76.76 仍低于原模型 78.51；Table 3 的 72B 是另一组，Table 4 是配额器对照。§5.1 用 THOP 同为 128 帧计 FLOPs，不是首 token/墙钟；Fig. 7 的 0 温度硬保留高分 20% 帧在该组退步，不推出任意软化更好或每帧皆不可删。**已有覆盖**：[Ch23「固定预算要先分配信息责任，再选择具体 Token」之查询粒度与事件覆盖](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离线菜单任务路由与动态选择)，`MULTIMODAL-REPRESENTATION`，实际正文已区分 query 决定证据配额、局部细节与跨事件读回，覆盖不足保均匀/原帧；本篇逐帧软配额保作历史实现对照，不另写 SigLIP 配方。
- **#228 [LaRMA](https://arxiv.org/html/2503.11074v1)：准入、正式证据通过。** §§2–3、4.2–4.6，Table 4 同一 Claude3.5-sonnet 从 Act-think 切到 Act-only，RW 94.55→83.64，WS 70.91→87.27；WS 的 DeepSeek-R1 78.18→70.91 也是反侧。开关改变外显 ReAct 文本/动作协议，不等关闭内部推理。Table 6 是 Plan Design、Table 7 是 Tool Usage；例如 Claude3.5 actor 配 Claude3.7 reflector 在 Table 6 Execution 98.18，但 Table 7 Selection 76.36，低于配 Claude3.5 reflector 的 78.18。组合表非等费用对照；§4.2 的 token/执行时间也不是权限或硬件可比性。**已有覆盖**：Ch80 `AGENT-REFLECTION`「继续反思是否值得：信息增益与干预净值」及其紧邻的同步/异步 actor 与诊断者分工，实际正文要求将行动、反思、独立成功判定及额外调用分别结算；保本篇模式对照，不新增按型号分工规则。
- **#279 [MSP](https://arxiv.org/html/2503.11164v1)：准入、正式机制通过；§4 比较条件宜明确。** §§3.1–3.3、4.1、4.4–4.5，Fisher trace 是 Hessian 敏感度代理，用来初始化逐层 N 的进化搜索；实际剪枝仍由原方法完成。Table 4 按 §4.1 的 WikiText 口径：LLaMA-13B／总目标 75%，SparseGPT **各层均匀 6:8** 的 PPL 92.35，对固定 **M=8、各层 N 混配**的 SparseGPT+MSP 31.95；dense 为 5.09。2×A100 是实验设置，§4.4 迭代比较是收敛代数/质量而非墙钟，§6 明示额外搜索计算，不能读成完整请求或等质量 kernel 结果。**已有覆盖**：Ch49 `INFER-TENSORRT-LLM`「两种稀疏性必须共享地址合同，却不必共享 Kernel」已区分二阶敏感度/冻结 pattern 与真实稀疏 kernel；同节逐层配置还要求用 shape/ratio LUT 和整模实测分别验收，不以算术数替延迟。本文是同总率质量损失的历史对照，不扩运行时正文。
- **#292 [FastVID](https://arxiv.org/html/2503.11187v1)：准入、正式证据通过。** §§3.2–3.3、4.1–4.3：相邻全局帧特征相似度切连续段；段内固定**间隔**采锚帧，再作密度选锚和保坐标合并，另用视觉 `[CLS]` attention 选显著 token。这里不消费当前问句，也不改 LLM prefill/decode 算法。Table 1 同 R=10%，OneVision 为 32×196 视频 token 基数、58.1/59.3=98.0% 相对质量；Video 为 64×169、60.2/63.6=94.7%。Tables 2–4 比较分段、两支份额和合并策略，不是墙钟；§4.2 的 7.8 是相对基线的质量差，不是 7.8× 速度。**仅报告**：Ch23 `MULTIMODAL-REPRESENTATION`「固定预算要先分配信息责任，再选择具体 Token」「选择原 Token、合并内容与学习查询」已有选择／聚合／位置合同，另有问题未到先选的实际正文；本篇连续段+密度锚是受测实现变体，保精确对照，不写成通用可复用或实效保证。
- **#300 [LLaVA-MLB](https://arxiv.org/html/2503.11205v1)：准入、正式机制通过；§3 宜将“早段”改“浅层网格选择”。** §§3.2–3.5、4.2–4.4：每个时间段均先跑浅层，用最后一个 query token 的 attention 在每帧局部格内取一项；VSTail 从这批压缩表示另池化并附到最终视觉输入尾部，不是仅对早期视频段做网格。Table 5 改层数；Table 6 固定 F 但同时改 g 和采帧数，20→40 帧、ANet-QA 56.3→54.6，不能作为只增加帧数的因果，Table 4 固定 g 增 F 时有相反方向。Tables 1/7 默认 tail 2880+240 token，VCGBench 3.06→3.11 而 ANet-QA 56.3→55.6；Table 9 Head/Tail 为位置直接对照，VCGBench 3.07/3.11，是 judge 分数，不是百分率。Table 1 定义到首个输出 token：7B GAPool-only 0.5473/0.7352 s，有 tail 为 0.5701/0.7579 s，依次为阶段一 4×A100 并行／1×A100 顺序（附录 A）；不得把 57% 的并行比较转为单卡加速或生产 SLO。**仅报告**：Ch23 `MULTIMODAL-REPRESENTATION`「先定义选择信号及其可得时点」已有局部空间下限、早层取分与总费用；尾放利用该 Image LLM 偏置是实质局部差别，但单协议、评分方向不一，留在日报而不扩通用正文。

### 一项排除

**#183 [VA-AR](https://arxiv.org/html/2503.11004v1)：排除通过。** 实读 Overall Architecture、Velocity-Aware Transformer、Datasets、Tables 1–3：骨架图空间模块和按关节速度调混合时间窗服务动作分类，验证是 NTU-60/120、P2A、Olympic Badminton、FineGym 的分类准确率/速度分组；没有通用视觉语言模型的 token 接口、动作控制或服务实测差额。另有 [AAAI 2025 官方海报排程 #10258](https://aaai.org/wp-content/uploads/2025/02/AAAI-25-Main-Track-Poster-Schedule-2.21.pdf#page=51)列同题同作者于 03-01，证明较早的计划展示，不把排程日期当全文首次公开或实际到场；正式 article 路由本次拒访，未重试。项目范围排除不依赖这一日期判断，也不评价该动作识别工作的领域价值。

只签以上六项。作者可按回执作窄更正及处置投影；未回读既有十九项，未查其他来源、写 Books 或签整日。

## 最后两项具名证据、日期冲突与抽检

复核者：Codex（本日非作者）。只核北京时间 2025-03-17 的 [CS 原榜](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new) 七个具名 New 榜位。独立实解 2,435,253 字节缓存的 Monday, 17 March、490 New／40 Cross／283 Replacement，逐项对到下列 ID 和完整榜面摘要；候选另核精确 v1 正文。公告属 03-17，arXiv 的 03-08／03-14 等提交字段不作公开日。没有重扫宽榜。

### #15 Jensen–Shannon Score Distillation：6 分，定点深入完成，仅报告

- [精确 v1 PDF](https://arxiv.org/pdf/2503.10660v1) §4.1 Eq. (6) 是把 SDS 的 reverse-KL 方向换成有界的 JSD 目标动机。§4.2–4.3 Eqs. (7–12) 实际用 GAN 类比、假设最优的 prompt log-odds、近似互补概率和一个经反演／扰动的额外样本构造 score 差传回渲染资产。不能把非饱和生成代理、prompt odds 或这套额外采样自动等同精确 JSD 梯度、无偏或全局 mode coverage；GAN 最优判别器结论不是这几环近似的证明。
- **明确纠错：§4.1 的 JSD 本身满足三角不等式的句子错误。** 等权混合、自然对数下取 `P=(1,0)`、`Q=(1/2,1/2)`、`R=(0,1)`，直接算得 `JSD(P,R)=ln(2)≈0.693147`，`JSD(P,Q)+JSD(Q,R)=(3/2)ln(4/3)≈0.431523`。适当的度量是 `sqrt(JSD)`（[Endres–Schindelin 定理 1](https://doi.org/10.1109/TIT.2003.813506)采用等比例定义）。标准 JSD 的对称和有界性仍成立；不替论文把 Eq. (6) 悄悄换成平方根，不由这一错误抹去局部实验。
- §5.1/Figs. 4–5 是 toy diffusion 的 score/代理相关与轨迹，不是实际 3D 几何或方差普适证明。§5.2/Table 1 为 T3Bench 300 个 prompt，ImageReward 质量与 BLIP 多视角描述→GPT-4 的对齐评分分开；单物体质量 58.7、对齐 53.6，后者低于 DreamMesh 53.8；作者表列自身 70 min，ModeDreamer 40 min、DreamMesh 30 min，不当等预算或普遍提速。Table 2 对 DiverseDream 的 IV 更高（5.678 对 2.625），但标为越低越好的 cosine similarity 反更高（0.668 对 0.644）。额外反演/score 求值及每资产优化要计费，§5.2/§6 保留 Janus 和凹凸几何未解；两个代理均非几何真值或闭环现实证据。
- #15 的本窗可用原件是精确 v1；核 [3DV 2026 官方 Poster 5-05](https://3dvconf.github.io/2026/accepted-papers/) 的同题作者，会议材料不回填本窗。被索引的 OpenReview 记录未取得可读的带日期页面（页面要求验证，未绕），不作早发证据。**Books 仅报告**：实际 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24「把生成先验交给显式资产时，更新必须可被资产表达」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#把生成先验交给显式资产时更新必须可被资产表达) 已把近似 score→renderer→3D 参数、反复求值和独立几何验收分开。保此项数学更正和两面结果在日报，不把近似目标升级为新通用书稿规则。

### #212 LUSD：5 分，标准完成，仅报告

- [精确 v1 §§3.1–3.4](https://arxiv.org/html/2503.11054v1#S3) 的 frozen diffusion/SBP 路径优化输入图 latent；从 self/cross attention 得编辑支持，归一和滑动平均后对 score 梯度做空间软加权，背景由原 latent 的保持正则更强地牵引，不是硬 mask 或把像素直接锁住。另在固定扩散时点重采噪声，拒低空间标准差的候选更新、拒后降阈值；接受后归一并退火。这两件事不等全局提学习率，也不等稀疏执行/不再计算非编辑区。
- [§4.1／4.4–4.5](https://arxiv.org/html/2503.11054v1#S4.SS5) 300 次 SGD 更新不等 300 次去噪求值。MagicBrush Table 4 full CLIP-T/AUC 为 0.287/0.074、w/o spatial 0.277/0.049，背景 L1* 0.015 对 0.057；w/o filtering 的 CLIP-I* 0.195 反高于 full 0.192，w/o normalize 的背景 L1* 0.013 也略低于 full，不能宣称所有指标单调改善。去 spatial 同时改保持项和 mask，不拆成单独 mask 效应。§4.5 重采可能拖慢难提示，现有视觉线索可能诱发错误插入位置；保逐图优化、额外前向和独立输出检查，不给固定时延或背景无损保证。[ICCV 官方后稿](https://openaccess.thecvf.com/content/ICCV2025/html/Chinchuthakun_LUSD_Localized_Update_Score_Distillation_for_Text-Guided_Image_Editing_ICCV_2025_paper.html)不是当窗原件，具名定点未证更早同核正文。
- **Books 仅报告**：实读 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24「局部编辑先确定对应，再确定允许更新的状态」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)，已有位置提案、软支持或保持投影、全局去噪/codec 传播和独立编辑/背景验收的分责。仅留此例的低梯度重采和有限实测，不搬入书稿作默认方法。

### CSD 日期冲突与四项代表排除

- **#364 CSD：日期有界保留，不按贡献排除。** [完整精确 v1 题摘及 §§3–4](https://arxiv.org/html/2503.11339v1#S3) 确有把无限 ensemble 的预测方差改作核相似度回归的近似路线，不是综述；当窗 arXiv 公告成立。独立检查[第一作者 News](https://anyboby.github.io/news/)的现有缓存 HTML，`Sep 10, 2024` 同一行确写 “Contextual Similarity Distillation is on Arxiv!”；该单元格没有 a 标签、ID、版本或文件。旧条与已证的 [精确 v1 版本史](https://arxiv.org/abs/2503.11339v1)不能互证，未见可定日的旧同核正文或作者纠错。这不证明 2024 首发，也不能无视矛盾将 03-17 直接签成首次公开。只在作者给出能定日的同核早稿或确认该条误记时定点重开本家族，不计正面、Books 或无遗漏。
- **#10 [RAG 命题抽取](https://arxiv.org/abs/2503.10654v1)：代表排除通过。** 63 条巴西电信新闻查询是查询改写的具体实验；top-rank embedding cosine 和例子的核心词出现次数不等独立 relevance/答案正确，无证该干预改变何种通用检索选择。不因是 RAG 改写皆排。
- **#28 [Knowledge-Oriented RAG Survey](https://arxiv.org/abs/2503.10677v1)：代表排除通过。** 完整摘要是检索/生成/整合的 taxonomy、既有 benchmark/用途与展望，不给本稿新增机制、可区分的控制或反证。
- **#324 [Cost-effective Deep Learning Infrastructure](https://arxiv.org/html/2503.11246v1)：代表排除通过。** 直接以官方原榜完整题摘读到 4×GTX 1650、主/计算节点、Slurm 和 NFS；证明有具体实验室建置，不提供新 collective、调度机制或可比较的完整成本证据，未读全文。
- **#395 [驾驶能力框架](https://arxiv.org/abs/2503.11400v1)：代表排除通过。** 完整题摘是语义、空间、时间、物理四轴及两例解释，不给模型推理或部署策略的受控失效／反证；不把驾驶情境框架当实际验证。

仅签上面两项、一个日期保留与四个代表样本；不签来源全覆盖或整日。未改日报、Books、State 或候选日期。

## 03/18 整日非作者终验

复核者：Codex（本日非作者）

结论：通过

- **窗口与投影。** 限北京时间 2025-03-17（UTC `[03-16 16:00, 03-17 16:00)`）。实际 §3／§4 的 26 项题名与精确版本 URL 一一对应，逐项有本文件前序独立回执：15 项标准完成、10 项深入完成、1 项争议暂缓。25 项正面处置为 3 项整合、4 项已有覆盖、18 项仅报告；复用 Ch15（#514、#177）与 Ch25（#52）三处实际 POST。末批 #15 已将 JSD 本身不满足三角不等式与平方根度量分开，toy 与 T3Bench 不串账；#212 保留软更新支持、重采开销与反向指标，两项均不改书。#678 限 exact v1→v2 新增的分层防御对照和提示消融，效果方向不一；v1 已有比较不再计入，不按以后版本升级。
- **来源末界。** 以 [03-17 官方 CS 原榜](https://web.archive.org/web/20250317100006id_/https://arxiv.org/list/cs/new)及分层发现／具名抽检为界，不把宽榜变成逐篇验收。OpenAI RSS 实际解析 1,434 个 `pubDate`，相邻为 03-14 09:00Z、03-18 00:00Z，本窗无条；Research 原档只用于可见卡片。Anthropic 合读 Research、News 的有界实档及 Engineering 首批三项 `publishedOn`，不计资源更新时间。另实际解包 [DeepSeek 同期官方主页](https://web.archive.org/web/20250318055023id_/https://www.deepseek.com/) 94,436 B：当期 Research 栏只有 R1、V3、Coder V2、VL、V2、Coder、Math、LLM 八个模型官仓固定链接，非带日期资讯流；合并 API 日志和七个具名项目的 Releases 切片，只签这些已读范围。Seed 两段官方数组分别 15／17 项：唯一当日论文卡是 FlexWorld，卡连次日 arXiv，未取得当日可定日的同核正文；技术两侧为 03-12、04-14。`verl`、`veScale` 两份本地缓存各 9 B、正文均为 `Not Found`，未保留响应头，不独立确认 DISCOVERY／§2 的 `Forbidden` 字样。作者同步时宜改为“未获得可读 Releases”；维持受阻与重开条件，不重试，不影响结论。
- **终态保留项。** EPO 仍仅隔离为争议／暂缓：前序公共 GitHub API 实录 403，本次未再请求；只待能归属于 exact v2 的代码或附录明确全零行为。OpenReview 是具名必要源受阻：Causal Abstractions 待公开可定日正文裁决日期归属；#15 的 OpenReview 不提供早发证明，已核后出的 3DV 记录也不回填当窗。#364 CSD 的 2024 作者条无旧稿链接，不据此判早发，也不把当窗 v1 直接判全球首发；等作者公开澄清或可定日的同核旧稿。Google／Meta 历史目录、Seed 两仓与 FlexWorld、智谱／百度／MiniMax 和混元继续按 §5 及来源记录的重开边界，待同期公开原件或授权才定点重开。以上不用于正面证据、Books 或无遗漏断言。reWordBench、FlexWorld 的次窗公告不重复计入；代表排除复用 #10／#28／#324／#395、早发同核及修订无实质差额样本，不声称覆盖整榜。
- **验收范围。** 无剩余普通审阅待办。`python3 -B scripts/validate_research.py --report papers/2025/03/18/README.md` 通过。由本日作者同步状态及 §1／§5／§6；本次只追加本回执，未改日报、Books、State 或候选日期。
