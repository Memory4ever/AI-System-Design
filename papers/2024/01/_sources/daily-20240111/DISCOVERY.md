# 2024-01-11 Daily 首批发现

北京时间来源日 2024-01-10，UTC `[2024-01-09T16:00Z, 2024-01-10T16:00Z)`。作者在 2026-12-03 13:39–13:41 +08:00 核查。待非作者校准；没有用 Catchup、访问混元。

实读 [05:08:06Z arXiv CS 原榜](https://web.archive.org/web/20240110050806id_/https://arxiv.org/list/cs/new) 共享原件，858080 bytes、SHA-256 `3bb831508e7b223825b9131641e042023a137d596d7579cff97a3a1ccf28ff86`，H1 Computer Science，三栏 Wed, 10 Jan 24，New 221、Cross 33、Replace 192，446 唯一。12 注册分类及交叉身份的关键词遍至每栏末项，聚焦 attention/训练预算、模态 codec/量化、Agent/真实执行反馈、隐私评估与模型编辑；相关首批及下面具名排除读题摘，不将榜 446 条变成逐篇审核。

| 首批线索 | 约束 → 新增 → 待核判断 |
| --- | --- |
| [Chain of LoRA](https://arxiv.org/abs/2401.04151v1) | 固定秩限制整个训练的可达更新 → 交替合并旧增量和新低秩方向 → 查同 token/优化预算和 optimizer 重置，不能把瞬时 rank 当最终总秩。 |
| [RePLan](https://arxiv.org/abs/2401.04157v1) | 高层计划语法正确但环境假设失效 → 用感知确认失败和物体状态后重规划 → 核四环境七任务及何时要停止、人工接管，只看合法受控任务。 |
| [MARG](https://arxiv.org/abs/2401.04259v1) | 单请求窗口导致长文档反馈泛化 → 分文段分享及任务专门化 → 核人评样本、额外调用预算和总评论数，不以科学领域发表质量作证。 |
| [Transformer Oversmoothing](https://arxiv.org/abs/2401.04301v1) | 一般低通叙述混淆注意与完整更新 → 按更新谱条件区分过平滑分支 → 比较假设、谱界和实际层状态，不自动迁移任意 Transformer。 |
| [Quantized Diffusion Personalization](https://arxiv.org/abs/2401.04339v1) | 同一适配参数跨全部噪声步不一定兼顾主体和 prompt → 按步段开关或分配适配参数 → 比单步段权重选择和附加运行开销。 |
| [DP-ZO](https://arxiv.org/abs/2401.04343v1) | 标准逐例梯度隐私微调存储重 → 在零阶更新只保护数据相关标量 → 核邻接、采样、accountant 和真实效用，不宣称全生命周期保密。 |
| [Chain-of-Table](https://arxiv.org/abs/2401.04398v1) | 文本思路不能可靠保存中间表状态 → 连续受限表运算形成可检中间状态 → 独立验操作可执行、结果正确与下一步约束。 |
| [Agency through Negotiations](https://arxiv.org/abs/2401.04536v1) | 单 turn 质量榜无法量动态交互 → 区分 self-play、cross-play、合作和胜率 → 检查规则统一、预算/对手配对，禁止外推实战操控。 |
| [MAGNeT](https://arxiv.org/abs/2401.04577v1) | 音频多码本 AR 串行开销大 → 一阶段 masked Transformer、迭代重评分和可选 AR 开头 → 核纯非 AR 与混合的质量、额外 scorer 和首块延时。 |
| [EDA-DM](https://arxiv.org/abs/2401.04585v1) | 扩散 PTQ 校准样本与时间步激活分布不匹配 → 密度/多样性选样与细粒度块重建 → 量化模拟、客观画质及真实加速分开。 |
| [DebugBench](https://arxiv.org/abs/2401.04621v1) | 代码生成不能替代真实调试 → 按普通程序缺陷类型分层、对比运行反馈 → 只核非安全漏洞任务的聚合，无攻击步骤或漏洞复现。 |
| [Lightning Attention-2](https://arxiv.org/abs/2401.04658v1) | causal 线性 attention 的前缀累加会受 GPU IO/并行限制 → 块内与跨块分别内核化 → 核 tokens/s 和总执行时间、固定状态与训练实际内存，不能把 unlimited 当保证。 |
| [RoSA](https://arxiv.org/abs/2401.04679v1) | 低秩方向不足以等价全量微调 → 固定预训练权重、稀疏与低秩并训 → 区分参数配平与该稀疏 kernel 是否达到实际内存/吞吐。 |
| [Editing Can Hurt General Abilities](https://arxiv.org/abs/2401.04700v1) | 知识编辑局部成功和非目标泛化可能冲突 → 同两模型多编辑方法评普通任务 → 核编辑数量/尺度及能力类别反退；不采用危险内容。 |
| [GPT Store 发布](https://openai.com/index/introducing-the-gpt-store/) | 配置可分享不等公开分发可审计 → 新增公开可见性、builder 身份、上架审核和滥用报告边界，并区分私有工作区 → 核官方可见发布规则，非内部审查流程或实际安全保证。 |

OpenAI [News RSS](https://openai.com/news/rss.xml) 同窗列 GPT Store 与 ChatGPT Team 两条（UTC 08:00 → BJT 16:00），原文均署 01-10。[Team 发布](https://openai.com/index/introducing-chatgpt-team/) 说明专有工作区、管理员与 no-training 政策，作为 Store 的同日环境证据，不另当模型、运行时或新隐私技术。历史上 Store 的首批发布与页面所说的未来 Enterprise 管理功能分开，不拿 2025 改名回写。

代表性初排：`2401.04472` 摘要以计算/通信分类归纳联邦训练，尚无新的测量、限制或反证；`2401.04334` 机器人综述若无可归责新增机制不拟入选；`2401.04136`、`2401.04349` 的攻击不审阅方法或复现；`2401.04155` 不用生物信息应用填范围。Cross `2401.04511` 的表达/说话人分解需核真实音频范围是否形成稳定增量。Replace 保留 `2212.04458`、`2304.10819`、`2305.05973` 等版本信号，按精确时点筛实质差分。其余机构与触发入口仍待补，榜证据不代候选证据或完整覆盖。

## 非作者首批准入校准队列

本日续跑由当前会话负责作者侧；请另一同模型非作者校准本节，不是整日报或 Books 写前验收。对共享原件重新按 `dt` 的 abs ID 复算：三个栏头都是 **Wed, 10 Jan 24**，221/33/192，唯一 446，末项 `2401.03988`，无下一页。北京时间来源日和原处置不移动。下表是按方向分层挑出的首批九项；N/C/R 用全页绝对位置。实读同作者精确 v1 的关键方法和至少一个对照，分数仍是作者暂判，其余具名线索接下轮，不设置收录配额。

| 榜位及确版 | 初判 | 给非作者的最小判题 |
| --- | --- | --- |
| N28 [COLA v1](https://arxiv.org/html/2401.04151v1) | 2+2+2=6，标准 | §3.2 将每轮低秩增量并入基座，再重置适配器和 optimizer；表 2 Llama2-7B RTE 82.09→85.70，SST-2 95.82 不变。不是固定总秩对照；问收益能否与 reset、训练日程、重复合并分开。 |
| N31 [RePLan v1](https://arxiv.org/html/2401.04157v1) | 2+2+2=6，标准 | §3/表 1 七项各十次，完整 88.6%，去 verifier 74.3%、去 perceiver 42.9%、不 replan 34.3%。任务 6 去 verifier 反而 100% 对完整 90%；只核受控桌面任务反馈是否改变计划，不据此认可物理安全、普遍停止或操作守则。 |
| N50 [MARG v1](https://arxiv.org/html/2401.04259v1) | 2+2+2=6，标准 | §§4、6–7 章节分发和评论专门化不是同一个增量；表 5 的作者好评评论数 3.7/1.7（MARG-S/SARG-B），表 4 输入约 124 万/1.55 万 token 每篇，预算远不匹配。只能验证长材料评价分工与代价，不能由好评数证科学结论。 |
| N61 [Transformer Oversmoothing v1](https://arxiv.org/html/2401.04301v1) | 2+2+3=7，深入 | §3 固定 attention/值投影下分析带残差的更新，不能把 attention 矩阵的低通性质当整个残差更新的定理。表 1 的 ImageNet ViT 主导谱成分不只一种；表 5 的 NanoGPT 对照强制频谱分支反而更差。只认原假设下的反证。 |
| N83 [DP-ZO v1](https://arxiv.org/html/2401.04343v1) | 3+2+2=7，深入 | 原件把逐例反传换为两个正负扰动前向、保护数据相关的一维量。表 2 同 OPT-13B LoRA/SQuAD 下 DP-ZO/DP-SGD 81.35/82.14；大模型中缺 DP-SGD 的格不能算性能胜。要核邻接、accountant、统计误差及前向次数；不作训练服务的整体保密承诺。 |
| N108 [Chain-of-Table v1](https://arxiv.org/html/2401.04398v1) | 2+2+2=6，标准 | §§3–4 操作受限，执行结果变成下一步模型可见的表；表 2 大表 44.87 对 Dater 34.62 仍有大量错误。应分开验操作有效、库或表格身份、最后答案及额外轮次；不是文本 CoT 自证执行。 |
| N167 [MAGNeT v1](https://arxiv.org/html/2401.04577v1) | 2+2+2=6，标准 | §§3–5 单主干不等一次生成，外部评分和混合 AR 前缀分账。表 3 small 去/加 rescoring 是 2.5/4.0 s、FAD 3.7/3.3；large 加评分后 CLAP 0.295→0.292。计时与完整输出质量不代首段流式 SLO。 |
| N195 [Lightning Attention-2 v1](https://arxiv.org/html/2401.04658v1) | 3+2+2=7，深入 | §3 把因果块内与跨块递归状态分开。表 1 0.4B、1,024 token 时 LA2 38,615 仍低于 LA1 41,789，长序列趋势反转；1B 在 94,208 仍 OOM。近似恒 tokens/s 或固定递归状态不能写成恒总耗时/显存或无限可用。 |
| N203 [RoSA v1](https://arxiv.org/html/2401.04679v1) | 2+2+2=6，标准 | §§3–5 固定基座并训练稀疏及低秩两路；表 1 约 41M 可训参数时 GSM8K 单 epoch 24.3→29.3，但 LoRA 20.8 GB 对该 RoSA 22.2 GB。记录稀疏支持选择、kernel 和总训练预算，不把可训参数当实测显存/时延。 |

代表排除交同一校准者：N78 [机器人综述 v1](https://arxiv.org/html/2401.04334v1#S3) 实有初帧→GPT-4V 计划样例，不能写成没有实验；缺执行闭环或组件对照，因此不把展示当新 VLA 机制。N132 [联邦训练综述 v1](https://arxiv.org/html/2401.04472v1) 归纳计算/通信开销，未定位独立新测量或改变设计的反证；不因标题贴合而收。C227（`2401.04155`）是领域应用综述，范围外；安全侧 N19/Cy（`2401.04136` 的模型防御边界）和 N86/Cy（`2401.04349`）只按身份/目的做范围排除，不提取攻击流程、信号参数、代码或复现。若实际有当窗可用的单独防御聚合证据，才按该命题定点重开，不能由排除成套攻击断言其防御主题已穷尽。保留 C244 与具名 Replace 另走精确差分，不拿首次出现的列表行代版本判断。

## 继续筛选：确版新稿和平台事件

仍为作者侧准入判断，控制与反例供第二批复核，不代独立通过。原榜所见日是北京时间 01-10；abs 的接收时刻不替代原榜公开日期。以下 Books 落点只是用 ROADMAP 定位问题，没有取得写权、没有作 Books 最终判定。

| 材料与作者暂判 | 定点证据及不采用的外推 |
| --- | --- |
| N81 [Quantized Diffusion Personalization v1](https://arxiv.org/html/2401.04339v1)，2+2+2=6 | §3.3 S1 只在中段训练量化 scale，推理却全程使用同一组；S2 是粗、中、清理三个区间独立学习并在采样切换。T1 4-bit 的 baseline/S1/S2 local CLIP-I 为 .817/.807/.827、CLIP-T 为 .281/.288/.283，不能说 S1 两指标都赢；模型文件大小不等于 runtime 峰值。暂指 Ch24 采样阶段对适配参数的约束，不把它归为校准算法。 |
| N147 [ReCo v1](https://arxiv.org/html/2401.04514v1)，2+2+2=6 | §§4–6 不仅扩查询，也离线改写语料用于匹配，保留原查询和原代码。T3 同 UniXcoder 的 CoNaLa MRR 77.2→85.1，删原文退到 83.1；T1 另比 GAR。可以支持双侧表示和保留原项，不证明生成代码正确、功能等价或在线代价可忽略。落点 Ch76 索引表示。 |
| N153 [MERA v1](https://arxiv.org/html/2401.04531v1)，早期公开差额隔离 | 原表 1–2 分开 train/dev/test、题型和评测协议；如 MathLogicQA 用 5-shot log-likelihood，PARus 用 0-shot。但同组织的 [2023-11-22 公告](https://a-ai.ru/?page_id=2216) 已介绍固定评估任务、标准 prompt/参数与 leaderboard，[项目历史](https://mera.a-ai.ru/en/text/about#faq) 明载首版在 2023-11 展示。这足以阻止把 MERA 基准当 01-10 首发，不证明旧稿含 v1 的每个结果；只有取得同期任务/脚本/榜单或作者明确版本差额才比较 T1–2。v1 结果不进入日报候选或 Books，后续修订不倒填。 |
| N155 [Agency through Negotiations v1](https://arxiv.org/html/2401.04536v1)，1+2+2=5 | §§3.2–4、T1–4 的受控文本模拟分开 soft/hard completion、总效用和完成后效用；cross-play 只包含通过先行能力门槛的模型，不能跨模型当随机总体，按“已完成”取样又会改变效用分母。只收评估设计，不提供真实目标操作或模型操控手段。 |
| N169 [EDA-DM v1](https://arxiv.org/html/2401.04585v1)，2+2+2=6 | §3 区分时间步样本分布与输出重建；固定同一重建设置的 T3 中，1,024/5,120 个样本下 TDAC FID 为 4.42/4.40，对 TSC 4.55/4.93，NDTC 5.31/6.48，T4 再单独拆层/块重建。画质回升不等于量化内核实际加速。Ch49 校准输入和重建目标。 |
| N181 [DebugBench v1](https://arxiv.org/html/2401.04621v1)，1+2+2=5 | §§2–3 的 4,253 条是作者数据规模，不等于 4,253 个生产事件。只采用普通语法、引用、逻辑题的聚合结果：图 5 的运行反馈对不同缺陷类别方向不一，不能用执行反馈的平均分保证普通逻辑修正，更不复现任何漏洞。暂指 Ch66 能力分层。 |
| N210 [Editing Can Hurt General Abilities v1](https://arxiv.org/html/2401.04700v1)，2+2+2=6 | §§4–6 在 GPT2-XL/LLaMA 1-7B 上分单步/顺序、单实例/批量；图 5 同 MEND/GPT2-XL 比编辑数量增加下的普通任务表现，配图 3–6 读条件。编辑成功/局部性并不蕴含一般能力受控；不将个别方法结果推广到所有编辑或把任务表现当安全保证。Ch66 现有回归维度待比。 |
| N211 [HiRace v1](https://arxiv.org/html/2401.04701v1)，2+2+2=6 | §III 固定记录用于动态诊断。§V 的 3,480 次 Indigo 比较与 5,105 次大图执行不同；前者总结的 2,076 个注入竞态、漏 215 个与原称 93% 口径不合，只保计数，不能以无误报推零漏检。大图平均/中位 slowdown 为 7.5×/1.08×。仅防御性计数与开销，不报告覆盖率或触发方式。 |
| C244 [ZEST v1](https://arxiv.org/html/2401.04511v1)，1+2+2=5 | §§3–4、T1/图 3 看内容、说话者、音高、表达分开测。未见源说话者的 CER 14.8，对 Polyak 14.6，不是普遍提升。不提取模仿人物操作；只记录公开评测中内容保真和表达控制并非同一量，Ch23 表示边界。 |
| [GPT Store](https://openai.com/index/introducing-the-gpt-store/)，1+2+2=5 | 官方同日发布公开可见性、builder 身份核验、审核/举报；Team 的工作区私有分发是旁证，不另列候选。区分当日可用功能和仍计划中的 Enterprise 管理/收益条款，不证明内部隔离、审核正确率或新训练机制。Ch72 仅作历史产品证据。 |

补检排除：N144 [TechGPT 2 v1](https://arxiv.org/html/2401.04507v1) 确有 Ascend/Mindformer 训练及指令格式收敛观察，不应写成摘要型模型发布；§§3–4 没有分离模板、数据变更和后端的可用成组对照，领域 NER/RTE 也不是独立系统机制，不作通用 Ascend/长文本结论。T1 参数配方不是这种对照。N80 [G-Meta arXiv v1](https://arxiv.org/html/2401.04338v1) 的 GPU 上 DLRM 并行、IO 与通信优化及横向扩展证据有系统价值，但 [ACM SIGWEB 正式目录](https://www.sigweb.hosting.acm.org/toc/cikm23.html) 与 [出版方登记](https://api.crossref.org/works/10.1145/3583780.3615208) 已载同题、同八作者、同一机制摘要，发布在 2023-10-21。不计 01-10 首公开；会议确版正文若可合法获取，只比较 arXiv 图 4 的 IO/网络消融或其他确切增量，当前不采用未证实的再发表差额。

首批对照补强：DP-ZO v1 T2 的 81.35/82.14 是 1000 SQuAD 训练样本、OPT-13B LoRA、相同 `(1, 10^-5)` 隐私预算下的 F1；§§2–3 的逐例邻接、Poisson 采样、裁剪方向标量和分步组合都是保证的一部分。Lightning v1 T1 是 2× A100 80GB 的训练 tokens/GPU/s，0.4B 同骨干 LA1/LA2 在序列长度 65,536 token 时分别为 8,247/38,278 tokens/GPU/s；不与图 4 不同模型骨干/训练配置的质量实验混读。

## 继续筛选：当窗 Replace 的父子差分

原榜 Replace 的公开日与 [abs 版本历史](https://arxiv.org/) 合用确定事件版本；不把提交时间、论文发表标签或当前最新版当本窗发布。下列重要修订只采用新增或纠正证据，不作“首发”，不重复评分。

| 榜位、精确身份 | 作者处置与可反驳的依据 |
| --- | --- |
| R305 [论文 v2](https://arxiv.org/html/2304.10819v2) → [论文 v3](https://arxiv.org/html/2304.10819v3#S1.T3) | **新增实验**：父版已有审计框架；论文 v3 T3 才用自然图像的 ImageNet v1 与 ImageNet v2 两套评测集交叉比较真实/合成训练与高斯噪声。ResNet50 在无外加噪声时，真实/仅合成 top-1 在 ImageNet v1 为 74.9/54.8、在 ImageNet v2 为 63.1/45.6。干净 i.i.d. 结果不可代换域/扰动控制；不引用生物部分，不作通用合成数据结论。 |
| R387 [v1](https://arxiv.org/html/2311.18248v1) → [v2](https://arxiv.org/html/2311.18248v2#S5.T6) | **拟收重要更正**：T1 captioning 训练样本 346,864→343,546，测试仍 1,133；T3 PaperOwl 第一组 diagram-captioning CIDEr 32.12→25.50。T6 相同 224 分辨率、不裁剪的 captioning CIDEr，是否训练 Vision Abstractor 的 r1/r2 从 21.47/27.61 变为 23.73/22.18，原先的方向不能沿用。图表数节同时改，不据版本间对读推断是某一数据更正单独导致。 |
| R282 [v1](https://arxiv.org/html/2212.04458v1) → [v2](https://arxiv.org/html/2212.04458v2) | **排除重复**：父版已有随机任务、平台期、Adam 小 epsilon 干预与梯度/Adam 诊断（图 12–13），子版图 17–18 不能算新增机制；相同 VSML 对照的改表不算新效果。 |
| R312 [v1](https://arxiv.org/html/2305.05973v1) → [v2](https://arxiv.org/html/2305.05973v2) | **排除换表**：父版 T1 已有三档预算及直接/合成训练对照，附录 T5/T6 已有 recall；新布局不是额外实验。只核聚合效用与防御边界，不使用隐私攻击方法。 |
| R356 [v2](https://arxiv.org/html/2309.07254v2) → [v3](https://arxiv.org/html/2309.07254v3) | **排除非实质防御修订**：只对读生成重复缓解的聚合结果；36 表行中只变两个列名/注脚行，8 个图表标题不变。无新的独立对照支持重复率与画质风险改变；不读出训练数据提取配方。 |
| R368 [v1](https://arxiv.org/html/2310.07132v1) → [v2](https://arxiv.org/html/2310.07132v2#A1) | **拟收评估实质增量**：随机占优与风险组合是旧机制；v2 附录 A 新增 Mix-Instruct 同批样本的开销与同序性。组合后做占优约 32.01±4.51 s，逐指标占优后做秩聚合约 254.99±16.76 s（5K 样本、5 次 bootstrap 配置），R-SSD 排序 Kendall τ=0.848，不等价也不证明更接近人工评价；模型裁判的离散分数映射另列，不将其称为真人标签。 |
| R373 [v1](https://arxiv.org/html/2310.12803v1) → [v2](https://arxiv.org/html/2310.12803v2)、R378 [v1](https://arxiv.org/html/2310.19991v1) → [v2](https://arxiv.org/html/2310.19991v2) | **排除通用机制重计**：R373 的非医疗 CeBAB T2 不变，图 4 只补噪声强度方向说明、加一张因果假设示意；三新增表行为特定任务的对照，未见通用 OOD 结论变动。R378 的 58 表行不变，频率/能耗曲线重排合并、改名；父版已有不同 batch/频率、约束搜索与共置 SLO 结果，未找到改变工程读法的新增对照。 |
| R328 [v3](https://arxiv.org/html/2306.11980v3) → [v4](https://arxiv.org/html/2306.11980v4) | **排除措辞更新**：23 个表行、11 个图表标题同；远程情景和小样本局限的文字变化不产生新对照或代表性。 |
| R382 [v1](https://arxiv.org/html/2311.08516v1) → [v2](https://arxiv.org/html/2311.08516v2)、R412 [v1](https://arxiv.org/html/2312.15224v1) → [v2](https://arxiv.org/html/2312.15224v2) | **排除机制重复**：R382 变动集中于相关工作对外部反馈的限定，实验表/图标题对读无新受控比较；R412 的 201 主文段、82 表行、67 图表标题规范空白后相同，不凭发表状态重计。 |
| R402 [v1](https://arxiv.org/html/2312.07476v1) → [v2](https://arxiv.org/html/2312.07476v2)、R419 [v1](https://arxiv.org/html/2401.01275v1) → [v2](https://arxiv.org/html/2401.01275v2) | **排除重复，保留命名勘误**：R402 40 段、30 表行、8 图表标题一致。R419 的测试资料量值和表中评分不变；对照名 BC-Character-Turbo → BC-NPC-Turbo，校正标签，不据此当作换模型或新 benchmark 事件。 |
| R420 [v2](https://arxiv.org/html/2401.01286v2) → [v3](https://arxiv.org/html/2401.01286v3)、R422 [v1](https://arxiv.org/html/2401.01854v1) → [v2](https://arxiv.org/html/2401.01854v2) | **排除非实质变动**：R420 添加/改写相关叙述，承载知识编辑比较的 T3–6 行一致；R422 对读 44 主文段、23 表行、8 图表标题一致。 |
| R431 [v1](https://arxiv.org/html/2401.02994v1) → [v2](https://arxiv.org/html/2401.02994v2)、R443 [v1](https://arxiv.org/html/2401.03868v1) → [v2](https://arxiv.org/html/2401.03868v2) | **排除非实质变动**：R431 新句说明既有评估表的比例，未新增结果；R443（FlightLLM）可读 HTML 的 68 主文段、52 表行、15 图表标题一致，不凭 FPGA 关注度把原机制重计。这里不声称比较过图像像素。 |

## 机构入口与恢复点

以下 checks 均限定 UTC `[2024-01-09 16:00, 2024-01-10 16:00)`，以及入口的项目主题。现行页面、默认分支、搜索摘要属于不同证据层；账户、付费墙或访问控制不绕过。列出的保留项不支持“当日没有发布”。同日新线索只在找到同机构的可公开正文及可归属日期时重开，不扩池、不要求整站历史。

| 来源 | 已达到的停止点 | 结论与定点恢复条件 |
| --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 以 XML 读取 1,441 条，在本窗只命中 Store 和 Team，公开记录各 08:00Z；两篇产品原文实读并检查发布日期。 | 该有日期的官方切片已检查；Store 单收发布边界，Team 是同日旁证，无独立机制入选。 |
| SRC-ANTHROPIC | 先核 [现行 Research](https://www.anthropic.com/research) 和只给月份的 [Alignment 索引](https://alignment.anthropic.com/)，再实读 [01-19 23:41:01Z Research 回放](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 的 32 个唯一带日期链接（无下一页，末条 2021-12-01），最近两条标 01-14/12-07；另核 [01-17 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 的 62 个带日期链接（最晚 12-19）。 | 关闭同期 Research 的可见主题切片，01-10 无可列研究稿；News 只作日期覆盖边界，不用索引月份或攻击内容作证。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 7 页](https://deepmind.google/research/publications/page/7/) 覆盖到 01-10 两侧；当天普通神经科学记录不在范围。[Google Research Blog 2024-01](https://www.research.google/blog/2024/01/) 到 01-08/01-11 夹界；[Google Publications](https://research.google/pubs/) 初始 HTML 与 [01-18 回放](https://web.archive.org/web/20240118124302id_/https://research.google/pubs/) 均有筛选项、无可用的带日期结果。 | 前两切片已检查；Google Research 广义论文目录需覆盖目标日的结果页或同期目录原件。未把站点缺行当作全部 Google 零命中。 |
| SRC-META-AI | [当前 Research](https://ai.meta.com/research/) 展示 Muse；[01-02 Research](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/) 仅精选旧稿，[01-04 博客](https://web.archive.org/web/20240104110027id_/https://ai.meta.com/blog/) 早于日窗且有下一页；[01-13 Publications](https://web.archive.org/web/20240113132033id_/https://research.facebook.com/publications/) 返回年份导航，其 `/publications/year/2024/` 无同期可用回放。MAGNeT 仍以官榜与作者 v1 支持这一个候选，不能替代 Meta 全源。 | 早期 FAIR 年份结果隔离；恢复需带日期且有停止点的同期结果页，或确题官方公开日期。 |
| SRC-QWEN | [01-30 03:21:47Z 博客回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/) 五条、无下一页，2024 最早 01-23，另三项是 2022；[Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2024-01-09T16%3A00%3A00Z&until=2024-01-10T15%3A59%3A59Z) 与 [Qwen-VL](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2024-01-09T16%3A00%3A00Z&until=2024-01-10T15%3A59%3A59Z) 默认分支查询各 `[]`。 | 关闭同期博客与两个默认分支切片，不作其他项目或公开 push 的负证。 |
| SRC-DEEPSEEK | [DeepSeek LLM 默认分支](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2024-01-09T16%3A00%3A00Z&until=2024-01-10T15%3A59%3A59Z) 为 `[]`；[DeepSeekMoE repo](https://api.github.com/repos/deepseek-ai/DeepSeek-MoE) 创建元数据 01-02 03:32:22Z，但所取 01-01～01-13 主分支最早 committer 为 `1c8e7915f5f9`，01-11 02:35:17Z，[论文](https://arxiv.org/abs/2401.06066) 的 v1 提交也在 01-11 UTC。 | Repo 创建不是公开，窗外论文不挪进来；官网同期目录若恢复则看全日，若只有本线索，须带公开 push、release 或可访问正文且时标落窗才重开。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 可见日期从 2025 年起；[公开组织仓库首屏](https://api.github.com/orgs/MoonshotAI/repos?per_page=100) 只提供现行列表和创建信息。 | 早期官网/官方博客条目需同期页、日期或公开原文，不将创建字段当发布时间。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停，未访问。 | 保留暂停，不作负面覆盖判断，不本次恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 是近期内容，[ChatGLM3 默认分支](https://api.github.com/repos/THUDM/ChatGLM3/commits?since=2024-01-09T16%3A00%3A00Z&until=2024-01-10T15%3A59%3A59Z) 为 `[]`。 | 仅分支已查；要恢复研究/发布切片需同期智谱官方目录或同机构的正文可归属日期。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 的当代公开接口 `/api/get_article_list_v2` 共享缓存 `/private/tmp/relay0102-seed-{US,CN}-{1,2}-{0,20,40}.json`，按 `ArticleMeta.ArticleID` 去重、按 `PublishDate` 的 Unix 毫秒还原。US type 1 游标 0/20/40 共 47 个可读实体、宣告 52，尾页 `has_more=false`，最早 01-18 16:00Z；US 和 CN type 2 各实得 2（宣告 31/43），最早都在 10 月，CN type 1 没有返回实体。[火山方舟 2024 公告](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) 是独立的平台切片，不能替代 Seed 研究发布。 | 可读实体未命中本窗；服务字段与实得数不合，历史覆盖未闭。恢复需要官方 01-10 列表/可验证服务分页补齐缺实体或确定材料身份后直达官方正文，不能从当前空列表宣称零命中。 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/) 现行入口返回 2026 动态；[ERNIE 默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2024-01-09T16%3A00%3A00Z&until=2024-01-10T15%3A59%3A59Z) 为 `[]`。 | 分支切片已查；有日期和截止点的 2024-01 技术博客或确题正式原文才恢复早期研究覆盖。 |
| SRC-XIAOMI-MIMO | [MiMo 官方公开项目仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 创建于 2025-04-26 09:31:17Z；此处范围是清单里的 MiMo 项目。 | 该项目公开入口在本窗不适用，不推广至 2024 所有小米研究。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog) 页实读到现行列表；HTML 有日期但无 2024-01 的可确认起止。 | 早期列表或确切、具时间的官方模型/系统原文才能恢复，现行博客不作当日零命中。 |
| SRC-ARXIV | 01-10 原榜已经读到 New/Cross/Replace 末项；按清单 12 个 CS 分类的主题和同义表达越三栏，补扫相关标题；Methods/Results 稳定证据以及重要变更只定点读具名确版。 | 榜检查与单篇处置分开；不推广到所有 arXiv 分类/发布路径。 |

实际触发的外部定点来源是早期 ACM G-Meta、AI Alliance MERA 与下述两条 ICLR 回放，不作会议/机构整库扫描。候选的确版全文、abs 父子链和 OpenAI 同日原文见上。公开论文有附带代码不触发仓库普扫。

### 首批的新增归属冲突：OpenReview

[Chain-of-Table](https://web.archive.org/web/20240330113726id_/https://openreview.net/forum?id=4L0xnS4GQM) 和 [MAGNeT](https://web.archive.org/web/20240422213416id_/https://openreview.net/forum?id=Ny8NiVfi95) 的 forum 原件既有同题和同作者，也有 `__NEXT_DATA__.props.pageProps.forumNote`：`readers=["everyone"]`，两个 `odate` 均为 `1697213872796`（UTC 2023-10-13T16:17:52.796Z，北京 10-14）；两条 `pdate` 则是 2024-01-16T13:13:59.032Z、13:14:17.116Z。[字段定义](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)与 [2024 Author Guide](https://iclr.cc/Conferences/2024/AuthorGuide) 支持在线日与接收日分开。公开 API 返回验证要求；两个 `/revisions?id=` 的回放虽外层 HTTP 200，实际 payload 为 404，不能证明任何匿名版内容；未试绕过限制。

**本窗终态保留，不重试受限入口。** 01-10 arXiv 公开事件与下列 v1 技术证据仅作历史记录，不计候选、不进入正式 §4 或 Books，不能据原榜声称首发。只有取得可归属的匿名公开 PDF 或可信确版差分，且证实 v1 有独立实质增量时，才重开受影响项；不可把当前会议稿倒投到 10 月或移动公告日期。

#### Chain-of-Table v1 技术历史

[精确 v1 §§3–4](https://arxiv.org/html/2401.04398v1#S4.T2) 选择受支持的表操作、绑定参数并执行，将新表作为下一次选择的实际输入，不是让模型在文字中声称已处理。T2 WikiTQ 大表（>4,000 token）44.87 对 Dater 34.62，小表 68.13 对 62.50；随尺寸退步明显，T3 的操作链长度分布说明调用不是固定单轮。操作可执行、原表和列版本正确、变换语义正确、最终答案正确要分开验；附加调用、序列化新表和执行都计入成本，准确率不能代等费用或吞吐。[Ch78 Tool Contract](../../../../../books/part-07-agent/78-tool-calling.md#tool-contract)及[只读数据接口](../../../../../books/part-07-agent/78-tool-calling.md#只读数据接口也有语义布局)已载输入/输出身份、映射和结果语义的责任；此处不认定本窗 Books 贡献。

#### MAGNeT v1 技术历史

[精确 v1 §§3–5](https://arxiv.org/html/2401.04577v1#S5.T3) 的单阶段指一个音频生成主干，不是一次模型调用；多码本仍按掩码日程迭代，外部 rescoring 和混合 AR 开头是独立预算选项。T3 小模型不加/加 rescoring 的 FAD 3.7/3.3、完整样本计时 2.5/4.0 s，大模型 CLAP .295→.292。图 2 的另一个计时切片是在 40 GB A100 上生成 10 s 音频，较大 batch 下 AR 比较方吞吐并不落后；不能拼成 T3 的未给条件或当作首包/尾延迟。仅存常规音频合成的聚合质量和计算证据，不涉及个体声音用途。[Ch24 声学解码与可听提交](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#声学任务把解码分布时间粒度与可听提交连在一起)及章首多级 RVQ 已分建模、反复细化和完整输出费用；此处不认定本窗 Books 贡献。

## 主题停止核对

回对官榜三栏末项和范围筛选，只对剩余具名修订信号作定点父子比较，不将其余宽列表变成逐篇待审。三个定点均有原榜 01-10 Replace 记录，与各 abs 版本历史一致。

- R268 [E2S2 v2](https://arxiv.org/html/2205.14912v2)→[v3](https://arxiv.org/html/2205.14912v3#S4.T9) **确有实质增量**：父版无从零训练对照，子版新增 BART-base 从随机初始化五个 epoch 的表 IX，Vanilla/DeNo 的 GLUE dev 综合分 76.0/77.6，但 SST 同 88.5、MNLI-mm 下降。正文称不采用 JoBa 而表列该行，不采用其值和归因。已入本日报 §3–4、仅报告；这是本次尾扫唯一需要新增独立复核的命题，不是新首发。
- R388 [Verilog v1](https://arxiv.org/html/2312.01022v1)→[v2](https://arxiv.org/html/2312.01022v2) **关闭**：改标题，17 个节头、37 个主文段、39 个表行与 7 个图表标题规范空白后相同，未找到能改写代码综合或成本结论的增量。
- R432 [Fair Sampling v1](https://arxiv.org/html/2401.03140v1)→[v2](https://arxiv.org/html/2401.03140v2) **关闭**：只补了引出证明处缺失的定理 2 编号；85 个主文段中其余 84 段、66 个表行和 58 个图表标题不变，没有新的聚合公平结论。

按既定主题和实际停止位置，除了新增 R268 的独立证据复核，没有可独立继续的具名主题线索。仍隔离的个案是有较早公开证据的 Chain-of-Table、MAGNeT、G-Meta、MERA 的精确增量，以及来源表所列缺失历史目录；它们有重开条件，不支持新增或覆盖断言，也不构成重搜受限入口的任务。

续跑停点：原独立准入见 [INDEPENDENT_FIRST.md](INDEPENDENT_FIRST.md)，七项独立证据和三处窄 PRE 见 [INDEPENDENT_EVIDENCE_FIRST.md](INDEPENDENT_EVIDENCE_FIRST.md)。[第二批独立回执](INDEPENDENT_EVIDENCE_SECOND.md)覆盖 9 个新事件及 3 个重要修订，两项勘误已落实。待非作者核新增 R268、Ch14/Ch72/Ch30 的实际 POST，以及来源/排除和日级。未签 §6。
