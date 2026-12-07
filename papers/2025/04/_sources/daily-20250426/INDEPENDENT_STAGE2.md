# 2025-04-26：独立第二阶段回执

复核者：Codex（非作者）。窗口北京时间 04-25。首八复用 [Mencius 准入](INDEPENDENT.md)，本次对读 [作者证据](EVIDENCE.md)、[日报实际 §3/4](../../26/README.md#3-候选与判断)、精确 v1 原件与相关章正文。范围签收不等于整日、对尚未写稿的预签或 Books PRE/POST。

## 首八正式证据

| 榜位 | 正式回读与 Books 判断 |
| --- | --- |
| #18 [Backslash v1](https://arxiv.org/html/2504.16968v1#S4.SS1) | **6 标准，证据通过，仅报告。** §4 的广义高斯形状影响训练中的幅值率代理；量化、频次映射和 Exp-Golomb 编码在训练后。Table 4 同固定 10-bit 的 BERT-110M，平均 EG 码长 7.31→2.64，正确率 93.63%→92.59%；Table 6 的 L2 也能更短却质量更弱。平均码长不计完整封装，更不是运行图的低位 kernel 或峰值缩小。[Ch28 L2066](../../../../../books/part-04-training-system/28-pretraining.md#L2066)已分压缩目标、训练预算与可执行粒度；保实际折衷，不新增部署承诺。 |
| #25 [Automated Hallucination Detection v1](https://arxiv.org/html/2504.17004v1#S2.SS1) | **6 标准，采用命题通过，须记原文形式错，仅报告。** Thm. 2.1 是正例枚举下对语言族的极限识别等价，随族／枚举才有收敛时刻；成员查询的是候选语言及固定生成集合，不是未知真语言。**§3.2 步骤中的 `1{w∈G}=y` 不能当 Thm. 2.3 的可执行规则**：若 `G⊊K`，枚举到 `w∈K\G` 就会把无幻觉错判有幻觉。紧随的反证段实际找的是 `w∈G,y=0`；只拒绝这个条件，用完整带真标签枚举即可支持极限包含命题，不认有限验真。请在作者证据注明印式与结论区分；日报当前未照录错误算法，可保。[Ch66 L459](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L459)不被形式 oracle 改写。 |
| #68 [Sailor v1](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS1) | **7 深入，证据通过，建议交 Ch36 窄 PRE。** H5 是同阶段 DP 限同地域、PP 可过地域；H6 合并同地域区只为缩搜索；TP 限节点是此方案，不是网络定律。§4.2.3 是暂按当前阶段为瓶颈划余款、后验验价并按真正瓶颈重算，不是全局最优。§5.1/Fig.6 的 4.5% 是三类异构卡上 OPT-350M 平均迭代预测误差；§5.2 的 128 A100+128 V100 只选 A100 是模拟规划例。Table 2 的 17.4 s 不是重配，§4.4 仍重建组／重分片且回 checkpoint。[Ch36 L1740](../../../../../books/part-04-training-system/36-distributed-training.md#L1740)已有通用 planner，[L2448](../../../../../books/part-04-training-system/36-distributed-training.md#L2448)讨论改变 local work 和聚合含义。可在 L2448 节同域加一段**不改变同步更新合同**的替代选择：绑定区域化通信、逐卡峰值、稳态与重配账；保 H6 实测校验及可退静态同区方案。尚无逐字提案，不签 PRE。 |
| #117 [MCAF v1](https://arxiv.org/html/2504.17213v1#S3.SS2) | **5 标准，证据通过，已有覆盖。** 初次无已积累文本，用聚类中心；后续才按文本粗选 clip、细找帧并分段扩张。置信 ≤2 再读、3 停，是同模型自评，不是正确性闸。Table I 印作 CLARF 的作者行为 73.4（EgoSchema），NExT-QA 平均仅 75.8 对 75.6；Table II 去 self-reflection 有 65.3 对 73.4，但并非保持调用预算的独立置信检验。[Ch23 L4751](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4751)已讲粗区域到密读、错首区漏证及非真值停点。 |
| #228 [HMI v1](https://arxiv.org/html/2504.17449v1#S3.SS1) | **6 标准，证据通过，仅报告。** 局部 n-gram 表承接领域低层近似激活，任务 adapter 位于共享的上层路径；查表和 adapter 交付不是完整模型按租户复制。Table 2 的万租户是有放回构造人口，按星号部分参数进主存；Table 3 全数据均值 0.7929/0.8034，ACL-ARC 0.6547/0.7266 保质量反侧。§7.1 的响应时延有固定每 20 秒每租户一请求的假设，不证线上 P99，也不能把 8B 层适配当实装服务。[Ch71 L89](../../../../../books/part-06-ai-infrastructure/71-multi-tenant.md#L89)已有 model/adapter 可复用与租户权限分责。 |
| #283 [L3 DIMM-PIM v1](https://arxiv.org/html/2504.17584v1#S6.SS2) | **6 标准，证据通过，已有覆盖。** decode MHA 和 KV 下沉，同步前后仍有 PCIe，K 分数与 V 汇聚布局不同；rankset 和交错只隐藏可重叠部分。每次 1,000 请求、分母为输出 token/总时长，DGX-A100 参数模拟不是实卡；6.1× 对 HBM-PIM，GPT-175B/OpenR1 单加 8× 容量或带宽仅 1.6×/1.1×。Fig.11 的固定 6K GPT-89B decode TBT 另假设 GPU 无限 HBM，不替 TTFT 或 GQA。[Ch54 L850](../../../../../books/part-05-inference-system/54-gpu-memory.md#L850)已有近数据状态与全链带宽、容量分账。 |
| #326 [Energy Considerations v1](https://arxiv.org/html/2504.17674v1#S3) | **7 深入，证据通过，已有覆盖。** 三次均值和 NVML 是 GPU，不是主机；Fig.3 batch 128 speculative 能量多 25.65%，与 Fig.6 单 batch 多卡 TP 的缩时、增总 GPU 能量是两个对照。§4 的二维长度分桶、满批插值及 >8K/>512 排除不能保到达、末批、同 SLO；Table 4 对理论基准的偏差不能相减当节省百分点，App. D 局部 online batching 另计。[Ch70 L170](../../../../../books/part-06-ai-infrastructure/70-cost.md#L170)已有实际负载及计量分母；不把设备能量反例升级成调度或功率策略。 |
| #367 [Sparse Frontier v1](https://arxiv.org/html/2504.17768v1#S4.SS1) | **7 深入，证据通过，建议交 Ch22 窄 PRE。** Fig.2 为 batch 1、九任务汇总、分 prefill Vertical-Slash 与逐 token decode Quest；32K 未见 7B/14B 的同阶段计算区间相交，128K 有交叉，不写成长度阈值。128K 7B Quest 20× 从 0.29→0.06；排近随机切片的单尾下降检验不授等价，Table 4 多跳外推有反例。App.D 要计索引选择、非注意力和 attention，少读 KV 不等少驻留，等 FLOPs 不是等服务成本。[Ch22 L260](../../../../../books/part-02-model/22-long-context.md#L260)已讲访问图、任务敏感及回退；可在该节任务反侧后仅补**分阶段固定总计算预算时，模型尺寸与留边不是两个独立旋钮**。保非注意力底价、任务反退和现实资源回归，不重写 KV 状态分责。尚无逐字提案，不签 PRE。 |

## 第二批：具名准入，不签正式证据

独立重算 [04-25 05:02:41Z CS 原榜](https://web.archive.org/web/20250425050241id_/https://arxiv.org/list/cs/new)已存原件 SHA-256 `22a1fb6dbd0f8bf55dad255f4f543fcccf43b178d61e75d2f27a94ec0ee98298`，依 New／Cross／Replacement 逐项匹配这十二个 ID。复核精确 v1 完整题摘与决定准入的局部；不重扫榜。

| 榜位 | 准入／正式审阅需要保的边界 |
| --- | --- |
| #57 [Ordered AR](https://arxiv.org/html/2504.17069v1#S5.SS3) | **6，准入。** 从任意顺序模型提取内容相关的 patch 次序，再让后续训练消费，是可与 raster、随机顺序比较的选择；§5.3 要拆提取和二阶段成本及空间位置约定，不能从样图认证物体的真正因果顺序。 |
| #85 [MIRAGE](https://arxiv.org/html/2504.17137v1#S4.SS1) | **6，准入。** 同问在无上下文、oracle 片段和混合上下文评估，可拆检索未找到、模型抗噪失败或错误使用。正式审阅绑 gold、真实检索池和有／无原本就答对的人口；不是攻击流程或唯一归因。ACL Findings 的月份不改榜日。 |
| #101 [NeuS-E](https://arxiv.org/html/2504.17180v1#S4.SS4) | **6，准入。** 时间逻辑把最弱子命题及定位片段交给修订端，不是整条视频无差别重生成。正式核同预算可控性、重编辑时长变化、VBench 反退和裁判与反馈同源；“不训练”不等不付编辑代价或真实场景已验。 |
| #163 [UCCL](https://arxiv.org/html/2504.17307v1#S6.SS1) | **7，准入。** 对已有 NIC 把可迭代的 transport control 放在 host 软件，保硬件数据快路径；同是集合通信，不同 NIC/消息大小可选不同协议。后续用这份 v1 的 EFA all-to-all 正侧与 CX 大消息 all-reduce 反侧，别把峰值改成任意 NCCL 负载加速。 |
| #193 [LiveLongBench](https://arxiv.org/html/2504.17366v1#S4.SS2) | **6，准入。** 有效增量是直播转写中的冗余、密度和三类任务分母揭示删内容与保位置降 KV 精度的不同代价，不是新增榜单本身。正式保检索与推理反向及同上下文协议，不能说任意低位或删冗余无损。 |
| #250 [Dynamic Generative Retrieval](https://arxiv.org/html/2504.17519v1#S4) | **6，准入。** 静态数值 ID 与可由文本组成的 ID 对新增未见文档的可达性不同；多 ID 是折衷而非无需更新候选约束。正式核新旧文档是否真隔离、约束索引／搜索／合并费和旧库反侧；“no additional retraining”只限已训练的多 ID 消费。 |
| #255 [Step Selection](https://arxiv.org/html/2504.17525v1#A2) | **不按新作打 5 分；改作具名重要修订入口，只采 SD 3 扩展。** 摘要主动指 [OpenReview 同核稿](https://openreview.net/pdf?id=HEi70bBquo)，可读的旧稿 §§3.2/4.1、结论已经验证集选单次 IterRef、早期弱及颜色宜较早、实体宜稍后。arXiv v1 §§1/3.1/4、App. A.2 将现有思路适配 Stable Diffusion 3 的 Flow Matching／attention 提取并验其选步，才是本窗可核差额，不以颜色／实体顺序当新机制。论坛返回验证页，仅用已公开 PDF 与 v1 直接对照，不重试论坛、不从搜索日期给早稿定北京时间、不搬已有归属。 |
| #319 [Grounded Reasoning](https://arxiv.org/html/2504.17665v1#S5.SS1) | **5，准入。** 可执行、最终对答与代码是否使用对应数学规则应分别验收；两个难度/数据集中的分类差和人工标注改变指标组合。保跨集合任务定义、抽样和自动/人标差额，不推模型内部证明或训练记忆。 |
| #409 [EnVAE](https://arxiv.org/html/2504.17622v1#S3.SS2) | **6，准入。** 重建改用样本 energy score 而非指定 decoder likelihood，latent KL 并未消失；单样本快速支依赖局部线性和窄后验，正式看代价与失配。不要沿用 §3.1 对包含 β=2 的全称“strictly proper”：平方距离端点约掉分布方差，只剩预测均值到观测的平方差，不唯一识别整分布；保受测 β、分母和样本多样性，不影响该入口。 |

## 三组原定 Replacement 入口

| 榜位、已实际对读 | 独立版本决定 |
| --- | --- |
| #447 AIME-NoB [v1](https://arxiv.org/html/2404.18896v1) → [v2 App. H–J](https://arxiv.org/html/2404.18896v2#A8) | **重要修订，不重评分。** v1 已有 EKB/DKB、在线交互与 surrogate reward；v1 App. F/Fig.7 已有用真 reward 替 VIPER 的三项 DMC 对照，不能称真 reward 分支本首次出现。v2 App. H 逐任务，App. I/Fig.14 是新 AIME-NoB 在 cartpole-swingup 下的真 reward 和调参对照，另外有 Dreamer（有真实 reward）比较；App. J 对 EKB/DKB 写新增上界，依有界奖励、策略表达性及推断 KL 等条件。报告这一版补强和反侧，不宣称真实机器人效果，也不以名称重算。 |
| #523 MAS [v3](https://arxiv.org/html/2501.06164v3) → [v4 App. A/Fig.7、A.4](https://arxiv.org/html/2501.06164v4#A1.SS4) | **重要修订，不重评分。** v3 Fig.7 是引用的 Transformer 示意图，不是 v4 Fig.7 的现象对照。v4 App. A.4 新说明取 1,000 个 latent、重抽 10 次、余弦 kernel 的 CKA 协议；v4 Fig.7 主标题比 MAS 和 RSA 并列 DAS/CKA，不把 CKA 分数当干预成功率。从小模型同设置的观测相似与因果干预分账得出修订价值，不重计 UniMAS。 |
| #583 NACD [v1 Tables 3/5](https://arxiv.org/html/2504.09818v1#S5) → [v2 Tables 3/5/6](https://arxiv.org/html/2504.09818v2#S5.SS1) | **重要修订，不重评分。** OPT-1.3B／All*／ARC-Easy／5% 的随机选数据对照原是 RAND 52.5、NACD 53.7，现三 seed 表印 52.7(0.2)、53.6(0.4)，用原表括号、不自行认 SD/SE 或显著性检验。新 Table 5 在 10% 和 0.02% 的 LESS 对照、新 Table 6 的 Dolly 单独数据与 prompt/β 对照不是全部原成本：调参及蒸馏成本须另列。只确认新评价证据，非新蒸馏算法。 |

就已分配材料，第一批八项已读实稿；第二批准入结果为八个新作、#255 只按跨平台实质修订、三个原定 Replacement 入口通过。尚未成稿的第二批没有证据／Books 签收；没有整日结论。

## 两份 Books 精确写前回读

- **Sailor Ch36：限定 PRE 通过。** [实际拟段](BOOKS_PRE.md#sailorch36同步语义不变的地域布置)（去引用前缀和换行，SHA-256 `6769585b395bd1a2dd4ef99e963efa16646afaf1c18ddd968185817ddc67383c`）与整章基线 `d8bc0a86ca1bc0426fa46f4d1a87084103054cc36e64e293146bd3637f94be2b` 均复算。插在 [Ch36 L2454](../../../../../books/part-04-training-system/36-distributed-training.md#L2454) 修改工作和更新权重的节尾后、L2456 角色切换标题前；当前 marker 缺席。精确 v1 [§§4.2.1–4.2.3](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS1)与 [§4.4](https://arxiv.org/html/2504.17096v1#S4.SS4)支持将节点内 TP、区内同级 DP、跨域可用 PP 当条件布置；逐卡峰值、最慢段、价格和暂停恢复分账，原文不声称一般同步数值等价。只签这段与 inline family marker 的 PRE，共享写位另行协调，未签实际 POST。
- **Sparse Frontier Ch22：位置与机制差额通过，当前逐字 PRE 暂不核准。** [实稿拟段](BOOKS_PRE.md) SHA-256 `7b15a3aeaeba55318cd9ea9d4c1d3806506fba841f3bf952c2e3c5eaeee4880e`，整章基线 `7694419cc5be01c832b49f78f21916094f8f287c36d82454d48987234fb4e38d`；两肩实读，前是关系任务与访问图反侧、尾标独立，后是块内独立时如何构造切块与蒸馏。仅要求两处收窄：“才可能胜过”改为“可能胜过”，不把 attention 占主导定为必要条件；“显示这个交点随 prefill/decode、长度和任务而变”改为“在分 prefill/decode 的汇总对照中显示长度改变是否出现交叉，各任务能容许的稀疏程度还需分别验”，因为 [Fig.2](https://arxiv.org/html/2504.17768v1#S4.F2)只给九任务汇总的交叉，[§4.2–4.3](https://arxiv.org/html/2504.17768v1#S4.SS2)才分任务质量反侧。其余文字、位置、marker 保持，待实际改稿重签；不把示例变每任务实测交点。

## 第二批八个新作：作者证据正式回读

逐项对读 [NEW_STAGE2](NEW_STAGE2.md) 和精确 v1，复用既有准入与日期，不预签本批未成稿的日报正文。以下分数不变；未列为必修的局部限定可直接用于投影。

| 榜位 | 独立证据与 Books 处置 |
| --- | --- |
| #57 [Ordered AR](https://arxiv.org/html/2504.17069v1#S4.SS7) | **6 标准，仅报告。** §4.4 按候选位置的 token 似然选下一 patch；§4.7 是用抽出的次序对**同一任意顺序模型继续微调**，不是另训一个模型。Table 1 的 4.07→3.02 两行都 random-trained，只改生成顺序；继续微调是另行 2.56。Table 2 绝对／相对位置 3.96／3.02，不能把所有对照归选序。请改“蒸馏给下一模型”；§4.5 的候选总前向工作与 KV 批处理不等线上速度。[Ch24 L75–84](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L75)已有顺序、位置与条件支持分账，不追加特定视觉任务结果。 |
| #85 [MIRAGE](https://arxiv.org/html/2504.17137v1#S4.SS1) | **6 标准，仅报告。** §4.1 的固定 Mixed 是**预设包含 oracle 块**的混合；Table 3 是给定五块的三条件对照，Table 1 则是换检索器及 Top-k 的链路对照，不能合称“真实混合”或认为实际 Top-1 总含 gold。47.63→18.21 是 Noise Vulnerability，35.33→64.75 是 Context Acceptability；另外两项定义只看 base/oracle，本来不读混合回应，所以其不变不是跨检索器鲁棒实验。请同步区分两个协议；[Ch76 L1097](../../../../../books/part-07-agent/76-rag.md#L1097)已分检索命中与使用。 |
| #101 [NeuS-E](https://arxiv.org/html/2504.17180v1#S4.SS4) | **6 标准，仅报告。** §§4.2–4.4 将单命题信心置满分作敏感性定位，再定受影响帧、截断并从锚帧重生成后缀／拼接；关键帧图像编辑**可选，Table 3 中不是默认**，不是只编辑原视频的一小段而不生成后缀。Table 2 的 0.811 对 0.612、VBench 0.772 对 0.784、长度 14.7 对 11.2 秒，以及 `0.789→0.784` 括号误印正差均确认。请按实际执行修措辞；同源 NeuS-V 回路、后缀生成和时延是额外成本，[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)不增模型闭环的一般保证。 |
| #163 [UCCL](https://arxiv.org/html/2504.17307v1#S3.SS1) | **7 深入；长期差额成立，待逐字 PRE。** §3.1 在 RNIC 快路径保持 GPU payload 直 DMA，以 CPU 消费的控制头做拥塞/选路；**UC/UD 可由 host 承接可靠性，RC 关闭硬件拥塞控制也仍保 NIC 可靠性**。EFA 的 UD 还有 MTU、GPU 重组和 CPU posting 成本，不把 §3.3 的 UC/RC 按块控制合并推广到 UD 或非 RDMA。§6.1 Fig.6 的 EFA 3.27× 对同测试 SRD、NVLink+SHM 均关闭，≥256 MB all-reduce 未获同向改善；Fig.5 的 CX UC >128 MB all-reduce 较 RC 退不足 4%。请收紧作者机制的全称再投影。具体章可写差额见下，不签写位。 |
| #193 [LiveLongBench](https://arxiv.org/html/2504.17366v1#S4.SS2) | **6 标准，仅报告。** Table 5 的 KIVI 4/2-bit 在 Policy 都是 **Score 80.0、EM 75.0**，不可写 80% exact accuracy；4→2-bit 的 Reasoning Avg Score 36.1→13.6。同表未压缩 Full OOM，不能说相对同表 full 质量下降；可用 KIVI 位宽与 Lingua 4× 的检索／推理不同取舍。MInference 减 attention 边、LLMLingua 删 token、KIVI 保位置但降 KV 精度，三者不同；[Ch22 L264/412](../../../../../books/part-02-model/22-long-context.md#L264)已分访问图、容量与质量，不重复。 |
| #250 [Dynamic Generative Retrieval](https://arxiv.org/html/2504.17519v1#S6.SS1) | **6 标准，仅报告。** 必须分背景文本 ID 强泛化与 **MDGR 实作仍是数字 PQ ID**：将文档切块取多个 ID、为新块只在初始库存的已知 ID 内匹配、再约束解码与合并候选。旧映射偏差不是生成器词表里没有数字；不重训不等无索引更新。Table 6 新文档 NQ D5 的 0.633 高于 NCI 0.323、低于 SEAL 0.725；Table 7 同 Top-10 的 241/619 ms 原数可保，不采正文 3.6× 与该比值。Ch76 保索引身份和生命周期，本稿不增默认索引迁移规则。 |
| #319 [Grounded Reasoning](https://arxiv.org/html/2504.17665v1#S5.SS1) | **5 标准，证据通过，仅报告。** 主文 Tables 1/2 按代码类别报执行宏准确率；App. C Table 3 的结构裁判 Disorganized recall 0.16，主文误差调查中 GPT-4o-mini 判成该类的 16 个里 14 个误分，是另一分母。不能由答案对或类别相关认定程序忠实、模型确曾推导或记住答案。[Ch66 L459](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L459)已有传感器、评审与独立真值分账。 |
| #409 [EnVAE](https://arxiv.org/html/2504.17622v1#S3.SS2) | **6 标准，数学纠错定点已核，仅报告。** §§3.1–3.3 的样本距离与分散项不去掉 latent KL；若有有限二阶矩，β=2 两项抵掉散度，只剩预测均值对观测的平方差。FEnVAE 单噪声抽样仍解码三份输出（Fig.1/Eqs.11–14），不等一次 decode 或对任意宽／高曲率后验精确。CIFAR-10 FIDgen 90.132→92.167 是 EnVAE 到 FEnVAE；EC-VAE 的 5.242→5.247/5.439 是另表重建 FID，不混同生成。Ch24 已有重建和生成目标分验，保局部数学边界及受测反退。 |

**#163 单一 owner 的窄差额。** [Ch36 L429–437](../../../../../books/part-04-training-system/36-distributed-training.md#L429)有可编程 NIC、交换机进度反馈，[L592–594](../../../../../books/part-04-training-system/36-distributed-training.md#L592)有 CPU proxy 驱动 RNIC 及故障迁移时按确认 frontier 重传，[L625–628](../../../../../books/part-04-training-system/36-distributed-training.md#L625)有谁发起与谁可见。仍未落的是 **GPU payload 不进 host，稳态拥塞／路径及在适用 primitives 下的 packet reliability owner 可从 NIC 硬化逻辑改为主机软件**，换 control coalescing 的粒度、CPU/NUMA 预算和队列成本。可在交换机反馈最后一段之后、MPI/NCCL/UCX/UCC 边界标题之前给完整单段，保 RC 硬件可靠性与固定快路径的反侧；不得重写代理进度、故障重连或 collective completion。该位置与 Sailor 的跨地域训练节不重叠；全章若另有改动需以实际两肩复核。请作者提逐字稿后再签；不是写权或 POST。

## 四个重要修订：正式证据和已投影命题

对读 [REV_STAGE2](REV_STAGE2.md) 与实稿 §3/4，不重复计原家族。四项修订采用范围均通过；下面保留作者修订的必要限制。

| 材料 | 正式独立回读 |
| --- | --- |
| #255 Step Selection | 复用此前已实读的 [OpenReview 早稿](https://openreview.net/pdf?id=HEi70bBquo)，不重试论坛验证。新 [v1 App. A.2](https://arxiv.org/html/2504.17525v1#A1.SS2)为 SD 3 Medium 的 joint attention 图文子矩阵、CLIP/T5 token 对齐与聚合，FlowMatchEulerDiscreteScheduler 28 步，1 次 IterRef 内 50 次 Adam 更新。前五步验证后，Table 6 每切片最优不同；Table 2 无 GSNg 时无色三实体 63.4→70.7，着色两实体 27.3→24.2。只报告跨模型适配与有界反侧；不称新选步机制，不把 SD 1.4 人评转给 SD 3。 |
| #447 AIME-NoB | [v1 App.F Fig.7](https://arxiv.org/html/2404.18896v1#A6.F7)旧有真 reward，v2 [App.I Fig.14/17–19](https://arxiv.org/html/2404.18896v2#A9.F14)新对照是 cartpole 画面外关键行为、联合调参/真 reward、Dreamer 和按计算时间重画；2.86× 是相对 AIME 的每梯度步耗时并保 2,000 预训步，不是同数据或同干预。独立复算 [App.J Eq.18](https://arxiv.org/html/2404.18896v2#A10.E18) 一步 KL 为 0.000200013335，式右侧 0.001131446287 小于回报差 0.02；[被引 Xu Theorem 1](https://proceedings.neurips.cc/paper_files/paper/2020/file/b5c01503041b70d41d80e3dbe31bbd8c-Paper.pdf#page=4)实有平方根，不擅改有限期常数。隔离 Eq.18，不抹 Eq.19/20 的有条件支持分解，更不推出真实机器人表现。仅报告。 |
| #523 MAS | 精确 [v3 §3.2/Fig.8](https://arxiv.org/html/2501.06164v3#A1.F8)已报 RSA/CKA；与 [v4 Fig.7](https://arxiv.org/html/2501.06164v4#A1.F7)对应的两份保存 SVG 均为 186,596 B，独立复算 SHA 相同（`5910cff9b263371fe723d24f62604f0fc659cc03b34731379768bbb4e3f6599c`）。App.A.3 由 300 latent 的样本相关描述改为 1,000 latent 的余弦距离／Spearman、重抽协议；A.4 增 CKA 取样、余弦 kernel、归一 HSIC。通过披露更新口径，不称新结果、新图或证明旧代码。Ch5 已有观测、读出到干预的证据等级，已有覆盖。 |
| #583 NACD | [v1](https://arxiv.org/html/2504.09818v1#S5.T3)→[v2 Tables 3/5/6/7](https://arxiv.org/html/2504.09818v2#S5.T3)：原 52.5/53.7 与三 seed 表 52.7(0.2)/53.6(0.4) 不是单 seed 提升；括号未定义 SD/SE。0.02% 的 LESS 51.1→加 NACD 51.6，未达全池 54.0；Dolly 的 prompt/β 与 Flan 旧 36h/28h/15min 费用是不同人口，原机制、费用声明和新实验不互换。仅报告。 |

## 代表抽检：两项排除改判，待作者投影

- **New #42 [Dynamic Superblock Pruning v1](https://arxiv.org/html/2504.17045v1#S3)：准入 2+2+2=6，标准，仅报告。** Ch76 的检索索引及 exact top-k 合同是项目主线，单线程检索不需另测 LLM 才构成增量。§3 在 flat block 前增加连续子块的 superblock 上界，跳父块可省子块过滤与文档打分；保 rank-safe 与放松竞争阈值的近似分支。§4 Table 1 在 SPLADE、MS MARCO、单 i7-1260P/AVX2、`k=10` 的 rank-safe 列，BMP 2.70 ms、SP 2.15 ms、MRR@10 均 38.1；输入索引未压缩最大约 37 GB／39 GB。按原表值，不沿用叙述“32% faster”的百分数。近似 recall budget 是相对 safe recall 不是 ID 重叠，概率论证依 superblock 内分数 IID；保阈值等号的 ties 合同。Ch76 [L1461](../../../../../books/part-07-agent/76-rag.md#L1461)已给确定性停止原则；局部布局与速度反侧保报告，不授权无条件近似或整 RAG 增益。
- **New #273 [DeepDistill v1](https://arxiv.org/html/2504.17565v1#S4.SS4.SSS2)：准入 2+2+2=6，标准，仅报告。** 原排除对 CV 难度选择的不可归因仍成立，但不能掩盖 [§4.4.2/Fig.4](https://arxiv.org/html/2504.17565v1#S4.F4)另有具名 72B 学习率对照：`8e-5→8e-6` 时 AIME2024 79.2→72.5、LiveCodeBench 63.8→60.2，说明这套基座长推理 SFT 的训练预算内不能直接借用更小 LR。仅用两点作者对照，不授普适最佳值、同预算外推或 CV 确定题难；32B Stage II 数据、packing、epochs 与 LR 都变且代码分退，不与 72B 消融合并。Ch28 的优化选择依模型与配方，不改通用章。04-25 New 即此 v1，不改变后续替换的归属。

## 2025-04-26 整日独立验收

复核者：Codex（本日非作者）

结论：通过

**实际投影。** 22/22：18 个新作、4 个重要修订（不重评）；14 标准、8 深入；3 整合、4 已有覆盖、15 仅报告。回读了作者对 #42/#273 的实际 §3/4 与 DISCOVERY 覆盖记录：#42 使用保序列的原时延和内存反侧，近似口径另列；#273 正确把 72B 的学习率评测、Fig. 4 的训练损失和 32B 的联合阶段变更分开。未改已定日期。其余 20 项按本文件分批证据与正式投影复用，旧发现草稿不覆盖正式修订回执。

**分层抽检。** 复用 Mencius 原榜的 #23/#141 并续核 #196；补核 #175/#239、Cross #378/#417、仅范围判断的安全 #237/#500，共 9 个保留排除。针对「不在整条 LLM 链路／单一小实验」与「无法拆开主配方」两类理由，重看有独立对照信号的近端项：#196 [v1 Table III](https://arxiv.org/html/2504.17376v1#S4) 是 5.10 对 2.80 tokens/s 的组合协同模拟（另有 WNLI 下降），不能拆归量化、分置或实板；#175 的检索树有协作案例，但无可隔离的事实可靠性结果；#239 [v1 App. G](https://arxiv.org/html/2504.17490v1#A7) 给默认配置、continual 小节空，未完成结果不能当作选择证据；Cross 两项仍限垂直任务，无新的通用机制证据。安全两项只读范围与防守边界，不展开操作。该抽检另改判 #42/#273，非 663 条逐篇复读。

**六个不新增候选的版本差分。** #462 两主表相同、随机 Table 3 少四行固定树对照，根节点计数和时耗删节不能作新收益；#430 v3 Fig. 6 与 v4 Fig. 5 均已有 50k 预训和冻结／可训对照，不把晚发仓库制品前移；#525 v2→v3 去 checklist，25 caption 和 11 数据表投影一致；#599 附录归一分母的 `k-1→K-1` 是记号修正，没有新增算法或对照；#582/#605 的段落、标题说明、表和公式投影复算一致，未做图像面板像素同一性断言。#447 Eq. (18) 不用于正面证据，独立反例与复核条件见四修订回执。

**来源与停止。** 原榜 Friday 页头与 377/42/244 重新复算；OpenAI 实际 RSS 为 1,436 条，没有落入 04-24 16:00Z 至 04-25 16:00Z（后端不含）的条目，只覆盖 RSS 和已见 Research 快照。实际 Seed 论文缓存 19 卡按北京日期重算为 04-24 ID93、04-25 ID270（ShadowKV 旧核）、05-02 ID267；博客 17 卡近窗为 04-23/05-12。Meta FAIR p8 确有 24 个发表卡；ReasonIR 卡日期不证明同版正文公开。MiniMax MCP 的 .13/.14 PyPI 上传确在窗前后。

- [Google Research Pubs 05-04 实档](https://web.archive.org/web/20250504055331id_/https://research.google/pubs/)原件 251,215 B，SHA-256 `6135f3e9e35312e0e6f4d3bc3fff12ab0044d6b9c9ec0096783e06f01cb74922`，取到 15 张真实文章卡，过滤结果容器无链接；无卡片级日粒度，不能代替 04-25 旧目录或推出零命中。不影响独立已读的 Research Blog 和 DeepMind 切片。
- [Hidden State Matching 官方论文集 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/2fb462e23667ad5e6471a4e9af8e4774-Paper-Conference.pdf)实取 15 页，题名、作者与 CKA 匹配不同宽度的主张一致；会议海报日和现有官文不能定同版首公开日期。唯一具名论坛遇验证停查；未重试。说明缺失的是定日，不是正文。
- Kimi-Audio 只为同核归属用相邻日的同期官方 PDF 实档，北京 04-26 00:45:01 给已可见上界，不消解两个官源日期。其余机构以实际归档、可读切片与具名记录收口，精确旧目录或新具名记录到手才定点重开；混元用户停查未访问、不重试。保留不算正面覆盖，不作无遗漏断言。

**实际写后。** 复用非写者 [Feynman 三项实际 POST](INDEPENDENT_BOOKS.md)，并重算三个专属段的 SHA-256，Ch36 L437（UCCL，`0625dbc2…`）、Ch36 L2458（Sailor，`6769585b…`）、Ch22 L279（Sparse Frontier，`5c4c27e7…`）均吻合；Books 中各 family marker 唯一。核准本报告验收，不做额外书稿写入。

作者请追加这两个已独立核到采用命题的候选及必要证据投影；若没有其它新处置，计数由 20 变 22（18 新作＋4 重要修订；14 标准＋8 深入；3 整合＋4 已有覆盖＋15 仅报告）。本回执没有替作者改判正文，也没有整日通过。
