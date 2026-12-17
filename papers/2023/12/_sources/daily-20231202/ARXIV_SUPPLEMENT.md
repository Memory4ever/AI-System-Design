# 2023-12-02 Daily：主题查漏和替换差分

作者记录；来源日为 2023-12-01 BJT（`[2023-11-30T16:00Z, 2023-12-01T16:00Z)`），本轮 2026-12-09 23:20 +08:00 起。使用 [原榜](https://web.archive.org/web/20231201152911id_/https://arxiv.org/list/cs/new)和[首批停止记录](DISCOVERY.md)，不重新抓已确认的首批证据、全类或 Catchup。

## 主题查漏拟准入（非作者校准前不作最终入选）

对原榜三栏编号、主题分类、标题做反查，再读下列及排除例的完整榜载摘要。`CL/LG/AI` 检查广义模型学习、上下文、对齐和 Agent；`CV/RO` 检查生成条件、跨模态状态和任务接口；`DC/AR/PL/OS/PF` 交叉查编排、CPU/GPU 运行、资源和端到端费用；`IR/MA` 查检索路由与 Agent 任务，不扩为全推荐与博弈。标题同义词含 search/ANNS、latency/runtime/serving、acceleration/kernels、time context、conditioning/editing、feedback/calibration；在 #385/#453 结束 New/Cross 的宽标题补漏，#696 结束 Replace 身份扫描。编号是榜原行，不是独立投入或进展计数；下面是局部、可检查的下一批，不把 696 条当论文审阅队列。

| New 行、精确原件 | 具体准入命题及拟限制 |
| --- | --- |
| #7 [CompFuser](https://arxiv.org/abs/2311.17937v1) | 布局和对象关系失败 → 合成放置监督加逐对象编辑 → 看是否比整图一次生成更可靠，同时保留顺序、误差累计和多次生成的费用。 |
| #16 [DreamSync](https://arxiv.org/abs/2311.17946v1) | 只生成或只用评价器不能改善生产分布 → 用语义和美学两路反馈筛自己的生成并迭代低秩微调 → 核训练/评估同源及迭代成本。 |
| #19 [Zero-shot Retrieval](https://arxiv.org/abs/2311.17949v1) | 外部检索通常只做当次条件 → 按不确定性检索并更新视觉预测器 → 明确与只在输入端做 RAG 不同，核噪声和检索/更新费用。 |
| #21 [C3Net](https://arxiv.org/abs/2311.17951v1) | 一个条件一个控制分支或只线性混合 → 多输入对齐后共用可学习控制分支 → 核联合与单路的变量控制、分支和训练成本。 |
| #59 [Sampling Based Text Watermark](https://arxiv.org/abs/2311.18054v1) | 生成端信号须在文本质量、检测率和误报之间检验 → 与既有生成端采样标记作量化对照 → 仅审授权来源标记的检测口径和聚合质量，不取去除或规避方法。 |
| #66 [GELDA](https://arxiv.org/abs/2311.18064v1) | 人先固定属性清单会留下测量盲点 → 自动提出分层属性并选标注器 → 属于属性发现和真值确认分工，不能用自动发现替人审。 |
| #80 [Adaptive Early Exiting](https://arxiv.org/abs/2311.18098v1) | 选择本地早退或远端继续通常只用模型置信度 → 明确把链路状态作为门控输入 → 核有限图像分类和实际通信模型，不能推 LLM 直接可迁。 |
| #91 [FedMPQ](https://arxiv.org/abs/2311.18129v1) | 客户端固定统一精度 → 按客户端预算与上一轮信息调整各层位宽、服务端全精度聚合 → 核另一轮的控制成本、异质统计与设备约束，不作通用整数训练声明。 |
| #95 [RDMA GPU SpMM/SpGEMM](https://arxiv.org/abs/2311.18141v1) | 批同步让不均匀 sparse work 等在慢路径 → 比较单边异步和分散工作分配 → 只审 GPU 分布式稀疏 kernel 的结构条件，不替 MoE 通信实测。 |
| #111 [Packrat](https://arxiv.org/abs/2311.18174v1) | 最多 intra-op 线程不是最优延迟 → 同 CPU 上联合选副本、每副本线程及子 batch 并在线切换 → 核 workload、切换代价和尾时延。作者机构只标 2023-11，不能替准确日。 |
| #118 [ICL Invariance](https://arxiv.org/abs/2311.18194v1) | 读取 demonstrations 时位置编码破坏可置换对称性 → 在无序函数类比较 DeepSet 与共享位置编码 Transformer → 看具体 OOD，勿将所有按序任务也视作置换不变。 |
| #133 [LMRL Gym](https://arxiv.org/abs/2311.18232v1) | 单回合评测看不到延迟收益 → 用多步交互、部分可观测及轨迹拼接比较线上/线下方法 → 沿模拟者和最终评价同源、上界及分母限制。 |
| #158 [TrustMark](https://arxiv.org/abs/2311.18297v1) | 固定图像裁剪改变归属信号覆盖 → 核任意图幅的检测与图质对照，只保留归属验证和误报条件，不取删除、绕过或复现说明。 |
| #278 [Contrastive Denoising Score](https://arxiv.org/abs/2311.18608v1) | 仅靠去噪分数差无法稳定约束内容保持 → 使用模型中间特征约束对应结构 → 核内容改动与结构保持的独立对照，不泛化为 3D 几何证明。 |
| #326 [RPQ](https://arxiv.org/abs/2311.18724v1) | 只优化向量重构不直接优化图遍历 → 用图邻域与路由训练 PQ → 在同 recall、缓存/索引和重排预算下核 QPS，不把语义检索评价替换成 ANN 召回。 |
| #335 [AlignBench](https://arxiv.org/abs/2311.18743v1) | 训练 critic 的 [CritiqueLLM](https://arxiv.org/abs/2311.18702v1) 已入首批；这里只核 benchmark 端按问题选择的评分维度、参照/规则和人评协议，不重计 critic。原榜 #335 和 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2311.18743) `registered=12-01T02:48:37Z` 确此 arXiv 公告；作者仓 `created_at=11-23T10:06:10Z` 只是追查线索，须核早期具名正文/数据及其性质，不能将当前 [12-12 网站上线](https://github.com/THUDM/AlignBench/blob/master/README-en.md)日期替代。 |
| #343 [STAMINA](https://arxiv.org/abs/2311.18763v1) | 长序列持续定制在改善遗忘后仍会耗尽可用更新容量 → 用层/子空间稀疏可训练掩码保护已有更新，适配后可折叠 → 核无额外推理参数与训练/保留代价分开。 |
| #347 [Spacewalk-18](https://arxiv.org/abs/2311.18773v1) | 短片段和单模态可能走捷径 → 在同一长视频里认步骤和检索步骤片段 → 核模态/窗口消融，没消融就只保域外诊断而非长程推理归因。 |
| #348 [CoDi-2](https://arxiv.org/abs/2311.18775v1) | 已有 CoDi 公告只证组合扩散的前作 → CoDi-2 把交错输入、连续特征的自回归桥接和输出生成连到相同接口 → 核 modality 对齐、输出解码和 ICL 对照，不因名称近似抢计早作。 |
| #364 [Latent Preference Biases](https://arxiv.org/abs/2311.18812v1) | 文本拒答不等同于表示无偏 → 比较预定义 pair-wise probe 与词嵌入基线 → 只核群体偏差评估，不把探针方向当模型实际观点、输出或可用于操作性规避。 |
| #366 [IMMA](https://arxiv.org/abs/2311.18815v1) | 可分发权重的适配治理不等于只保护数据 → 审模型侧保护在有限适配器上的正常质量/保护代价 → 不提取测试攻击流程或规避条件，也不作通用保证。 |
| #367 [Implicit Bias/Grokking](https://arxiv.org/abs/2311.18817v1) | 同训练轨迹早期拟合与后期泛化可能使用不同近似 → 齐次网络中特定初始化/衰减下从核近似转向 min-norm 或 max-margin → 核定理尺度与有限实验，不推所有 LLM。 |
| #376 [MicroCinema](https://arxiv.org/abs/2311.18829v1) | 直接文本条件视频需同时学外观与运动 → 先合成关键外观、视频端分别注入外观条件与噪声先验 → 核相同图像、视觉质量与运动分工、两阶段推理费用。 |
| #383 [Curriculum Data Augmentation](https://arxiv.org/abs/2311.18838v1) | 数据蒸馏常只在小规模/低分辨率验证 → 合成阶段调整增强难度并复用大规模评测 → 核 ImageNet-1K/21K 的替代解释和恢复/训练预算，不把整套增强差额都归给 curriculum。 |

代表排除：#14 LALM 完整摘要只到现成动作/VLM 提取、已有 MMR 加自然语言预测；未显示新动作表示或受控跨模型时间机制。#169 Voice Jogger 是语音命令、目标与预设动作序列的接口展示，未给模型层控制机制。#270 FFT 合并事实/公平/毒性轴的摘要不足以判新设计，只有发现具体协议反证才复开；不等同 ROBBIE 的切换协议对照。#380 InstructSeq 完整摘要是统一自回归输出三种视觉任务，未见新增编解码契约或受控机制；#382 VIDiff 有长片 AR 线索，需定点看分块状态或约束是否不同于 ART·V，不先以任务重合排除；#414 MRI 临床诊断为范围外。未变化的首批代表排除及 #180 处理见 [DISCOVERY](DISCOVERY.md)。

Replace 主题触及上下文/ICL、Agent、视觉生成、检索、基础模型及稳健评价。当前已确定 #679 的安全措辞改动见 [初筛](DISCOVERY.md#第二批-ego-exo4d-去重结论)；以下续做精确版本，不把最新 v 自动套给 2023-12-01。

## 早稿截止与 Replace 优先项

- AlignBench [默认分支确切日窗](https://api.github.com/repos/THUDM/AlignBench/commits?until=2023-12-01T16:00:00Z&per_page=100) 返回 `[]`；[围绕双界的主线史](https://api.github.com/repos/THUDM/AlignBench/commits?since=2023-11-27T00:00:00Z&until=2023-12-15T00:00:00Z&per_page=100) 最早所见 Initial Commit `e50505494f` 为 12-05 `15:26:59Z`，后为 12-12 网站说明。HF 具名数据端点 401，不能冒作无前身；目前没有当窗之前的具名正文证据，保 #335 当日 arXiv 公告，作者仓创建不改变归属。
- 26 条有主题触发的 Replace 检过版史；同期原榜证明公告日，`11-29T19:00Z` 至 `11-30T19:00Z` 提交区段只用来定位比较对。已比较这 26 项的精确本版/前一版 HTML 的相关正文和表文本。它是定点差分而非审全榜或对图像内容逐像素验收。

| 原榜与确版 | 已证差分、处置/下一步 |
| --- | --- |
| #602 [PassUntil v2](https://arxiv.org/html/2310.03262v2#S4.SS1)（v2 提交 `11-30T08:58:50Z`） | [v1](https://arxiv.org/html/2310.03262v1) 的 Theorem 1 将 `r/E[K]` 当 `r/K` 无偏论证；v2 改为未截断条件下 `r/K` 的最大似然估计，去掉原无偏推论，并分开随机猜中底噪与解码协议。有限预算封顶不承接未截断性质。**重要纠错，拟新增修订项、不重复评分**；需复核最窄条件和 Ch66 现有覆盖，勿把它当新首发或性能保证。 |
| #614 [Context Utilization v2](https://arxiv.org/html/2310.10570v2)（`11-30T09:37:20Z`） | 除改名，结论由「模型 attend」改成生成端可测的复述侧表述，并有分位置证据扩展。**待定**：对 [v1](https://arxiv.org/html/2310.10570v1) 与 v2 的原始分位置图、无参考/参考评估，只有足以改变偏差解释的新增控制才纳入。 |
| #625 [Calibrated Robust VLM v3](https://arxiv.org/html/2311.01723v3)（`11-30T00:07:54Z`） | v2→v3 删除公式说明中教师嵌入函数的 tilde，区分教师 `psi`、学生 `theta` 的概率；同段另外调整数据依赖标签平滑表述。**待定**：对照方法定义与原代码（可得时），区分记号纠正与训练配置真变，不宣称有新结果。 |
| #654 [Reward Models Under Shift v3](https://arxiv.org/html/2311.14743v3#S4.SS1)（`11-30T18:48:24Z`） | 明确收窄此前扰动代表性，说明连现实自然分布偏移的子集都不声称代表，§5.2 另说明何时 logit-only 是较窄的选择、训练数据不可访问。初读未见新主图数字。只考虑评估外推修正，不把 Energy Score 的新引文算实证；对照图协议与 [v2](https://arxiv.org/html/2311.14743v2) 后决定是否作重要修订。 |
| #611 ICL/GD v3，#633 JARVIS-1 v3，#657 Backdoor Mitigation v2，#673 Falcon v2，#683 CLoMo v2，#639 DocPedia v3，#664 Diffusion-TTA v2，#693 SPiC-E v2，#696 Text-free representations v2 | 差分优先核中心段、图表题/可读数据、修订说明。#611 前言重述、GPT-J 图注语言与附录引述；#633 词句、同 60 分钟预算和指标；#657 仅致谢；#673 引文、图注范围措辞、附录号以及拼写，8 位等资源配置主证无新增；#683 仅致谢；#639/#693/#696 可读主体同文；#664 标题调整。不给旧机制新评分，#657 不提取任何攻击内容。 |
| #499 安全综述 v3，#517 Retrieval vs Diffusion v2，#525 SeViLA v2，#529 Editing LLM v3，#544 扩散失效 v5，#550 quantifier v3，#563 FoT v2，#581 MarkovGen v2，#588 Black-box VLM v3，#600 SELF v3，#655 CIRR/FashionIQ v2，#675 Ranni v2，#682 Federated transfer v2 | 已取精确父子版并做第一次电子差分。#550 是摘要小措辞；#655 差分仅表注排版，T1 可读条目数值未变；#675 摘要文字调整。其他先按具体方法参数或评估设置差额读一轮，不以版式相似/不同作关闭理由；#544 只核已有防御性总量和证据边界。 |

## Replace 后续定点差分

以下为作者读取同期原榜已定位的同一对父/子版，沿实际新增段和表回查前版后的准入提议；不改原公告日期，不重读或重评分原机制。[四个优先修订的独立回执](REVISION_REVIEW.md)继续有效，本段不重复定位它们。

| 原榜与确版 | 与前版相比的新增或更正；下一步 |
| --- | --- |
| #517 Retrieval vs Diffusion [v1 T1](https://arxiv.org/html/2304.10253v1#S4.T1) → [v2 §4.5 / Figs. 1B、5–6](https://arxiv.org/html/2304.10253v2#S4.SS5) | T1 的低数据主结果未变；新增完整 ImageNet、Caltech256、数量扩展和近重复筛查。完整 ImageNet 检索 79.0、最优所报合成支路 78.8；Caltech256 68.4 对 68.1/68.2，差异量级接近所报标准误，不能写成显著普胜。近重复筛查仅用感知哈希和人工复查，不能排净同义近邻/训练先验；原文的分母需单核，不采率。**提议重要修订**：只保低数据差额在完整数据时收窄及重叠检查，不重计低数据 T1。 |
| #525 SeViLA [v1](https://arxiv.org/html/2305.06988v1) → [v2 T10–11](https://arxiv.org/html/2305.06988v2#S4.T10)、[T20–23](https://arxiv.org/html/2305.06988v2#S8.T20) | 前版已有 Localizer/Answerer 和反向伪标签；新增帧预算、单帧／多帧和实测开销对照。T11 的 `16→4` 与 `32→4` 在 NExT-QA 平均 63.4→63.6、How2QA 72.4→72.3；T23 的 Answerer 直读 4 帧 vs `32→4` 是 1.79 vs 3.28 s/sample、7.56 vs 7.98 GB，输入处理链不同，不能算成已证免费选帧。**提议重要修订**：新增证据区分中间读出上限与前置定位费用；不重计伪标签。 |
| #529 Editing LLM [v2 §4.2](https://arxiv.org/html/2305.13172v2#S4.SS2) → [v3 §4.2](https://arxiv.org/html/2305.13172v3#S4.SS2) | OPT-13B 矩阵不可逆及最小二乘替代不佳已在 v2。v3 把「不能用于不同模型」收窄到依赖矩阵非退化及跨模型不一定可用；无更新的实验或另一求解方法。留更正，不重计。 |
| #563 FoT [v1](https://arxiv.org/html/2307.03170v1) → [v2 §4.3 / 附录 A.5 T6](https://arxiv.org/html/2307.03170v2#A1.SS5) | v1 已有 passkey 和多示例，不含 Qasper；v2 在 SCROLLS 的 Qasper 验证子集新增 zero-shot 读出，LongLLaMA 3B 在 2K/8K 为 18.7/26.6，LongChat 7B 同两点 19.4/28.8。不能把增加可见文本的效果当训练设计的独立消融，也不是 passkey 的百万级承诺；LongLLaMA 路径不应误写成小模型的 kNN 路径。**提议重要修订**：新增真实文档问答对现有证据的限制。 |
| #581 MarkovGen [v1 T1/T2](https://arxiv.org/html/2308.10997v1#S4.T1) → [v2 T1/T2](https://arxiv.org/html/2308.10997v2#S4.T1) | 原 SPEGTI 改名 MarkovGen。TPUv4 Muse 442.05/281.03 ms、256×256 COCO 早停/原版/加 MRF 的 FID 14.37/13.13/12.28 两版相同。前版已知的末轮 MRF 接替没有新的质量或成本工作点，不重计。 |
| #588 Black-box VLM [v2 §6](https://arxiv.org/html/2309.05950v2#S6) → [v3 §6 / T6](https://arxiv.org/html/2309.05950v3#S6.T6) | v2 仅把文生图列未来方向；v3 以生成图和目标交给多模态反馈者，再修改条件重试，T6 用两名人评、三次迭代的 1–5 分协议；文生图作者方法 2.62→3.56，人工 2.28→2.86，起点已不同。**提议重要修订**：从分类标量回馈扩到生成产物的可观察反馈，仅保有限人评与重采样成本；不证同初始条件的因果优势或恢复唯一原 prompt。 |
| #600 SELF [v2](https://arxiv.org/html/2310.00533v2) → [v3 §4.2.2 / T2](https://arxiv.org/html/2310.00533v3#S4.SS2.SSS2) | 旧版已有自释和筛选；新增首轮数据的 GSM8K 比较，SFT 24.49、该 RLHF 25.55、SELF 27.67。原文报对 SFT 错答的反馈识别率 24/72，不是全答准确率，标量排序与文本判错协议不是同一接口且不支持一般优劣。**提议重要修订**：只保新增的反馈资格对照，须独核两路监督、评估及训练开销是否足以采用；不用完整多轮 SELF 主表填首轮。 |
| #682 Federated transfer [v1 §3.1](https://arxiv.org/html/2311.17431v1#S3.SS1) → [v2 §3.1](https://arxiv.org/html/2311.17431v2#S3.SS1) | Setting 1 把「阶段 2 不必依赖阶段 2」纠正为「阶段 2 不必依赖阶段 1」；另外整理任务/隐私权衡和迁移分类措辞。只保文字更正，不作新协议、实测或隐私保证。 |

#499 [v2](https://arxiv.org/html/2302.09270v2) → [v3](https://arxiv.org/html/2302.09270v3) 已确认从对话安全综述改为广义生成模型风险/评价分类；当前只判断分类重组，不采为新受控防御验证。#544 [v4 §4](https://arxiv.org/html/2306.00974v4#S4) → [v5 §4、附录 B.1 / Table R-1](https://arxiv.org/html/2306.00974v5#A2.SS1) 的防御侧可采差额限协议透明性：旧版已经三名标注者与自动判别分验，新版说明七人池、每图三人、五分量表阈值，新增评分统计；自动判别器错判仍不能等同生成失败，未见新防护干预的误报/保真对照。留作独立抽核的代表排除，不计新防御机制；不提取攻击、规避或复现流程。#550、#655、#675 维持上一轮不重计。

### 五个差额的作者处置准备

只补旧表无法替代的对照及 Books 具体承载位置；非作者仍须确认准入，未预列或重评分。

- **#517**：v2 §3 拆分处把 126,861 定义为 10% 训练样本，并说以原 ILSVRC2012 验证集作为分类评价；§4.5 的重叠段又用相同分母称 test images。保检查发现近重复与需区分 split 的定性命题，不计算面向真实评估集的泄漏率。Full ImageNet 的检索是在稍后重新拉取，URL 可用性不同；不把距 low-data 的差额同等视作固定检索图的单变量规模效应。[Ch27 拆分边界](../../../../../books/part-04-training-system/27-data.md#采集授权与拆分边界)已要求来源、split key 与清单身份；[同章数据规模条件](../../../../../books/part-04-training-system/27-data.md#filter-threshold-必须绑定-compute-to-unique-data-regime)已限制对固定数据规模的排序外推。只留版本实证。
- **#525**：T11 中的箭头表示输入帧与输出 keyframes，不是模型迭代步；T23 是 Answerer 直接消费四帧对整条 `32→4` 链，性能对照不能与上一张表的不同帧组拼成固定预算净效用。T22 的 1/2/3 次结果还显示后续循环不单调。对照 [Ch66 视频评估](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) 已把用到的帧、排序、读出任务及真实费用分开；新增只给一个受限前置定位工作点。
- **#563**：新增的 Qasper 验证子集用 zero-shot Harness，附录 A.5 明说其实现拆开 yes/no 与开放题；引用 T6 只报表中分数，不推其它 Harness 版本或全测试集。附录 B 明确 LongLLaMA 与小模型不同，以全 dense attention 代 kNN，不能借 Qasper 归因给稀疏检索。[Ch22 读取合同](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已有名义长度、具体读取能力与成本分验。本窗只保真实论文问答及不同模型反侧。
- **#588**：v3 的两条任务分别以文字目标和图像参考评判，勿混作同一分母；T6 仅两名评审、不同初始均值和几轮重试。生成过程中还需图像和反馈模型调用；没有相同起点及总预算的因果对照。[Ch80 的视觉反馈](../../../../../books/part-07-agent/80-reflection.md#从可执行检查到视觉和文字比较)已区分修改 prompt 与修改产物，并要求以原目标和独立结果验收；不加重复段落。
- **#600**：v3 §4.1 的同一 SFT 初始化不等相同监督：标量 RM 从 meta-skill 对中假定修订后更优，SELF 使用文本反馈与随后筛选；24/72 只对 SFT 的已错答，既不是全量 FP/TP，也不能用它给两条政策差额做单因果解释。优先留首轮表，停止在缺统一反馈资格和费用的边界。[Ch33 测量接口](../../../../../books/part-04-training-system/33-grpo.md#measurement-也是-reward-interface-的一部分)与 [Ch66 反馈权限](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#开发反馈可以被使用但不能同时拥有发布证明权)已区分代理、独立评价和全费用，本次不动 Books。
