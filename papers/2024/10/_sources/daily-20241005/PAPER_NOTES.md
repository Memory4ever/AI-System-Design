# 2024-10-05 论文来源与筛选

目标日北京时间 2024-10-04。原 [Friday 公告](https://web.archive.org/web/20241004080234id_/https://arxiv.org/list/cs/new) 的编号与精确 arXiv 版本为证据身份。题摘文与 exact 正文已用于该日，原始路径见[来源侧记](SOURCE_NOTES.md)。

## 可复算的候选定位

| 原位 | 精确版本 | 技术判断 |
| --- | --- | --- |
| New #33 | [2410.01866v1](https://arxiv.org/html/2410.01866v1) | 对 gated FFN 中间态的来源逐行处理，可以分开激活位置和造成偏置的权重。 |
| New #35 | [2410.01870v1](https://arxiv.org/html/2410.01870v1) | 冻结预训练权重后，可用对权重本身的非线性映射代替固定秩的两矩阵更新。 |
| New #44 | [2410.01912v1](https://arxiv.org/html/2410.01912v1) | 图像的多个残差码可在空间 token 与同位置深度两级分别自回归。 |
| New #48 | [2410.01920v1](https://arxiv.org/html/2410.01920v1) | 逐步重分配样本与只在完整答案后排序相比，可测有限生成预算及估计偏差。 |
| New #51 | [2410.01926v1](https://arxiv.org/html/2410.01926v1) | 在普通家庭模拟中分别验观察逐步到达、因果判断和人类参照。 |
| New #58 | [2410.01943v1](https://arxiv.org/html/2410.01943v1) | SQL 候选质量与选中正确候选的能力可以在同任务下分开诊断。 |
| New #66 | [2410.01952v1](https://arxiv.org/html/2410.01952v1) | 按推理方式生成候选并学习选择，受测题型暴露四类样本的互补。 |
| New #70 | [2410.01957v1](https://arxiv.org/html/2410.01957v1) | 可将训练对中标签、任务标准、人际主观性拆开，并核去噪扰动的误判。 |
| New #102 | [2410.02027v1](https://arxiv.org/html/2410.02027v1) | 人译和机译可保持句义，却不一定覆盖目标语言的人更常写的观测概念。 |
| New #132 | [2410.02080v1](https://arxiv.org/html/2410.02080v1) | 对齐不是每张图固定一次，用户问题进入轻量前置融合会改变视觉通道选择。 |
| New #137 | [2410.02086v1](https://arxiv.org/html/2410.02086v1) | 固定锚点的同一域对齐可能丢其他模态关系，中心构造可有条件提供互补样本。 |
| New #139 | [2410.02089v1](https://arxiv.org/html/2410.02089v1) | 纠错学习与增大样本集合可以在固定样本数和相同底座下分别比较。 |
| New #146 | [2410.02098v1](https://arxiv.org/html/2410.02098v1) | 对非自回归扩散的已知全序列，固定 expert capacity 可将不同数量的专家计算分给各 token。 |
| New #157 | [2410.02115v1](https://arxiv.org/html/2410.02115v1) | 相近答题效果掩盖所用证据支持范围，既验正确性也分别验引用。 |
| New #170 | [2410.02140v1](https://arxiv.org/html/2410.02140v1) | 可写出受限模型表示的函数，与训练长度能决定未来函数是两个问题。 |
| New #182 | [2410.02155v1](https://arxiv.org/html/2410.02155v1) | 在已量化视觉格上用逐频选对形成变长单元，在同一有效长度预算里可以保留局部结构。 |
| New #191 | [2410.02167v1](https://arxiv.org/html/2410.02167v1) | 分开模型如何从训练任务学到中间状态，及新任务的示例有何可辨性。 |
| New #196 | [2410.02173v1](https://arxiv.org/html/2410.02173v1) | 按输出置信选择回答、转交或拒答，使误答率应与 coverage、调度费用分开。 |
| New #200 | [2410.02184v1](https://arxiv.org/html/2410.02184v1) | 无测试时可以用解释化分类做诊断，必须对照执行定义才能证语义可靠。 |
| New #201 | [2410.02185v1](https://arxiv.org/html/2410.02185v1) | 改 prompt 的影响可按同 output 的归一 likelihood 测，而非归为下游总体质量。 |
| New #206 | [2410.02197v1](https://arxiv.org/html/2410.02197v1) | 成对偏好可以由每个回答的向量和双线性比较表示，减少重复编码。 |
| New #214 | [2410.02205v1](https://arxiv.org/html/2410.02205v1) | 成对分数高不等跨请求的 preference graph 完整一致，需分别测三种不变量。 |
| New #226 | [2410.02229v1](https://arxiv.org/html/2410.02229v1) | 先获得合成偏好预训练，再用任务偏好监督后训练，考查训练量与准确率的独立影响。 |
| New #277 | [2410.02321v1](https://arxiv.org/html/2410.02321v1) | 有限状态下的反向过程误差与离散求解可按不同项审计。 |
| New #292 | [2410.02355v1](https://arxiv.org/html/2410.02355v1) | 将更新约束到保留键子空间的正交补，分辨局部输出保持与完整模型行为。 |
| New #297 | [2410.02367v1](https://arxiv.org/html/2410.02367v1) | 整组 K 减同一向量只给每个 query 行加公共偏移，可降低低精度投影之前的动态范围。 |
| New #316 | [2410.02416v1](https://arxiv.org/html/2410.02416v1) | 过饱和可能由平行分量放大，正交分量与 guidance 更新的额外费须单验。 |
| New #369 | [2410.02525v1](https://arxiv.org/html/2410.02525v1) | 将相关语料中的混淆项用于 contrastive batch，另外把背景表示写到编码输入。 |
| New #422 | [2410.02642v1](https://arxiv.org/html/2410.02642v1) | 固定候选集合时可降低额外生成次数，但需校准位置和本底分数。 |
| New #433 | [2410.02660v1](https://arxiv.org/html/2410.02660v1) | 同一底座在若干长任务上区分数据混合、训练长度及评价程序，比只验 NIAH/PPL 更有区分力。 |
| New #436 | [2410.02667v1](https://arxiv.org/html/2410.02667v1) | 相同标量 clock 不是唯一扩散日程，按维度 SNR 改变条件和恢复顺序。 |
| New #442 | [2410.02678v1](https://arxiv.org/html/2410.02678v1) | 同一语音助手上区分响应分布蒸馏与输入对齐，各比只开一个目标的失败。 |
| New #450 | [2410.02694v1](https://arxiv.org/html/2410.02694v1) | 单 needle 成功和若干现实任务尺度不同，任务顺序也影响长度选择。 |
| New #453 | [2410.02703v1](https://arxiv.org/html/2410.02703v1) | 在完整 causal history 内，给历史位置的持续扣分可作为全量 softmax 之前的选择路径。 |
| New #455 | [2410.02707v1](https://arxiv.org/html/2410.02707v1) | 分开 exact answer 位置上的可读表示、实际输出行为和迁移到不同错误型。 |
| New #459 | [2410.02713v1](https://arxiv.org/html/2410.02713v1) | 在固定 OneVision 底座和视频表示下，新增数据混合的逐项比较，以及控制问答和字幕数量的两组数据比较。 |
| New #461 | [2410.02719v1](https://arxiv.org/html/2410.02719v1) | 局部条件似然的 SNR 匹配是文档块相似度代理，训练数据与部署使用可分开。 |
| New #464 | [2410.02725v1](https://arxiv.org/html/2410.02725v1) | 将完整答复排序与部分生成中判断重启价值拆开，可调度不同采样费用。 |
| New #465 | [2410.02729v1](https://arxiv.org/html/2410.02729v1) | 合并多个图文 passage 的 document representation 后，仍可单独定位证据段。 |
| New #471 | [2410.02740v1](https://arxiv.org/html/2410.02740v1) | 短／密合成字幕和原 AltText 在不同模型消费者中作用不一致。 |
| New #476 | [2410.02745v1](https://arxiv.org/html/2410.02745v1) | 压图像 token 的决定可依指令和图，较粗有效不意味着所有细节可舍。 |
| New #479 | [2410.02749v1](https://arxiv.org/html/2410.02749v1) | 同一最终程序可经不同分步 diff 输入监督，区别一次生成和受控编辑。 |
| New #484 | [2410.02757v1](https://arxiv.org/html/2410.02757v1) | 分钟级输出的错误累计可分训练对齐与 inference video token 修正，需分报。 |
| New #488 | [2410.02762v1](https://arxiv.org/html/2410.02762v1) | 解码词表投影给图像已有对象线索，却不意味着通用语义真实性。 |
| New #489 | [2410.02763v1](https://arxiv.org/html/2410.02763v1) | 配对内容尽量相同但时间顺序／变化反转，以查能否区分而不是识别静帧。 |
| Replacement #568 | [2305.18952v4](https://arxiv.org/html/2305.18952v4) | 在增量语料中区分真实更新能力与查询／文档共用时间词的捷径。 |
| Replacement #641 | [2402.17512v3](https://arxiv.org/html/2402.17512v3) | Latent 状态与局部标准注意力可由同一个归一门组合并独立付费。 |
| Replacement #668 | [2404.05662v4](https://arxiv.org/html/2404.05662v4) | 保同模型比较可区分两端、中央或全层加额外精度的实际影响。 |
| Replacement #703 | [2405.16283v3](https://arxiv.org/html/2405.16283v3) | 在相同运行时中可局部验证可执行任务排序失去多少空间。 |
| Replacement #714 | [2406.02069v3](https://arxiv.org/html/2406.02069v3) | 把层级 cache 分配、token selection 和实际生成负担分项衡量。 |
| Replacement #718 | [2406.03520v2](https://arxiv.org/html/2406.03520v2) | 在已有 benchmark 中验证加入新基线后，语义遵从与物理一致仍有差距。 |
| Replacement #728 | [2406.11016v2](https://arxiv.org/html/2406.11016v2) | 在显存更小的 RTX 2080 Ti 另测 exact 与 sigmoid profiling 的准确性／时间。 |
| Replacement #765 | [2407.00023v2](https://arxiv.org/html/2407.00023v2) | 早版的 prefix-aware 机制增加实际 backend 版本限定，减少用旧内核作代理的歧义。 |
| Replacement #767 | [2407.00617v3](https://arxiv.org/html/2407.00617v3) | 用另一个 8B 指令 checkpoint 对照已有 SFT 起点中的偏好学习差异。 |
| Replacement #779 | [2407.07071v2](https://arxiv.org/html/2407.07071v2) | 把跨层读出效果与原有 attention-weight ratio 预测分开。 |
| Replacement #819 | [2409.00055v4](https://arxiv.org/html/2409.00055v4) | 较快表达式与正交正则的数学性质需要各自验收。 |

## 归并、排除和复核抽样

- 原榜先以 New/Cross 分类分层，将同一 ID 的 Cross 与 New 或既有版本去重。题摘命中范围有 196 New、14 Cross、184 Replacement，其余只留原榜身份。择 88 组高相关 Replacement 查版本历程，阅读全文可取的 v−1/v，只有新实验、假设、硬件/接口或明确纠错才纳入。旧投稿时钟与公告日分开。
- N442 DiVA 早工作已由 07-26/08-01 两份作者精确页面和 [HF v0 作者历史](https://huggingface.co/api/models/WillHeld/DiVA-llama-3-v0-8b/commits/main)验证。§5.2 的双盲使用者对照和 §6 的损失消融为 10-04 原榜可核报告的新证据。08-29 的 [loss-only 权重](https://huggingface.co/api/models/WillHeld/DiVA-llama-3-distill-only-8b/commits/main)早于可读比较，上传日期非对照首证。不同公告的 v2 不混入 v1。
- N297 SageAttention [作者 commits](https://github.com/thu-ml/SageAttention/commits/main/?since=2024-09-30&until=2024-10-05)有 10-03BJT 对象时钟，不能据此认定此前代码已公共可见；本窗只保精确论文的方法/控制。N433 ProLong 与 N450 HELMET 共用评价工具，前者消融 CPT/SFT 与长任务，后者控制评价选择和任务难度。N484 Loong v1 的原项目 URL 现为 404；[作者现项目](https://yuqingwang1029.github.io/Loong-video/)实获 200，仅旁证同族，未证前公开。GitHub API 403 rate limit 后停。保 v1 当日论文的证据。
- R821 LongLLaVA v2 的 1173 图、100K 对照、V*／Video-MME 帧数和 Video-NIAH 在 v1 及 [09-06](../../../09/06/README.md) 已有；v2 应用增篇不足以重收。R823 DPO reward generalization v2 的 Table 2/6–8 及迭代早在 v1，延用 [09-07](../../../09/07/README.md)。R836 Qwen2-VL v2 既有多分辨率和表值不重收。R852 Lotus v2 的随机种子、去噪路径和更快推理在 v1 及 [09-28](../../../09/28/README.md)，附录展开不重算。R750 v4 已有联合层删减、MAP-Neo 中间 checkpoint 和 Llama-3；v5 重组织，不足以独立归因新结论。R844 Archon v5 加复现条件和版式，未证明核心搜索或受测效果实质改变。
- 标准排除只保身份和理由。N1 标准白皮书索内无当期训练／推理机制。N63、N188、N328、N424、N426、R812 依范围或风险限制停于身份必要元信息，未采其研究细节。常规视觉应用、综述或特定场景结果仅在可复用机制及控制存在时取正文。

- R682 [2404.15206v3](https://arxiv.org/abs/2404.15206v3)的官方历程明确为作者撤回（10-03T13:23:59Z 本次版本登记，Friday 原榜列 Replacement），精确 v3 PDF 返回 404 与该状态一致。v2 可读并不支持当日新正证，纠错为撤回状态，保身份、排除待采。R745 [2406.13663v2 PDF](https://arxiv.org/pdf/2406.13663v2) 3,641,395 B 和 [v3 PDF](https://arxiv.org/pdf/2406.13663v3) 3,303,262 B 实取，SHA 起始 3a685aefdae5…／3e11db28bc15…。MIRAGE v3 Fig3 新画 CTI/CCI 两步，增加与 ContextCite 等方法的文字对照和适用性讨论；v2 已有两步、XOR-AttriQA T2 和无标定分位图（F3→F4），ELI5 T3 与录得模型对照已在 v2。未把作图和叙述差额当新方法／测量。

- N459 跨日原件。[10-03 作者稿](https://github.com/LLaVA-VL/blog/blob/c7baa86c149dd3858129388de89ee033987c42fe/2024-09-30-llava-video/index.html)的 GH Archive 公开 PushEvent 记录 02:38:45Z、main SHA c7baa86c…，原 blob 37,876 B、SHA256 a7d419eb33fa58fb350e728b5ce41e8c1cf4da93d8957fa2ecdc7f1ae8391fdd；同一日 03:28:05Z 有后续 main SHA 83256008…。[10-04 日报](../../04/README.md)组织既有机制。此窗只收 T3/T4 的受控增量，10-07 arXiv v2 的 T2 外基线改列不改 T3/T4。

- N440 [FAN exact v1](https://arxiv.org/html/2410.02675v1) 见原 Friday New，Seed 年筛同身份目录字段为北京时间 10-03。另见同题同核心 ICLR 投稿的身份信号；[原论坛](https://openreview.net/forum?id=l4jBHP4FPy)返回验证页后停止。未厘清其公开时点和差额，只留 New 公告及同主题关系，待可读同期版本和时间回执定点重开。
