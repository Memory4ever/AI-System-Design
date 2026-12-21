# 2023-11-09 Daily：首批确版修订核

以 [同期原榜](DISCOVERY.md) Replace 榜位和原件确版为准。以下为作者初核，不签独立复核。

- #633 [LITE v1](https://arxiv.org/html/2310.18581v1) → [v2](https://arxiv.org/html/2310.18581v2)：v1 Fig 1 及结果已覆盖 7B，v2 Fig 1 新增对应 13B 子图，Appendix B.8 Table 4 新增四数据集 43.60%、45.62%、50.84%、45.35% FLOPs 降幅，均值 46.35%；§6.5 的 7B 平均 37.86% 是已有。v2 另增标准 IT 的 early-exit 质差案例与分类材料，B.3–B.5。供 11-09 作为精确新证据，不挪 11-01 新稿事件。早退以 token 层置信度和中间监督为旧机制；同 Llama-2 与 Alpaca、选定指令集和 Claude 裁判，FLOPs 不是受 KV 各层有效性、批处理和 kernel 影响的墙钟时延。待独立查原 B.8 与阈值选择是否可比。
- #638 [Atom v1](https://arxiv.org/html/2310.19102v1) → [v2](https://arxiv.org/html/2310.19102v2)：Table 1 13B W4A4 WikiText2 PPL 5.27→5.26；7B/13B 的 W3A3 分别 12.86→15.07 和 9.10→9.29，方向比初版不利。Table 2 的 7B W4A4 六任务平均 61.50→61.78，不过 BoolQ 72.05→69.79，不能写“重测一致提升”；同表 FP16 基准也有变，不能把所有点归因为量化方法变更。Tables 3–4 也修数；Fig 11 仍区分实测实线和显存限制下的虚线估值，未检出新 kernel 或端到端对照。是结果纠正，需独立锁定版本与证据，不另建新量化机制。
- #654 [AWEQ v1](https://arxiv.org/html/2311.01305v1) → [v2 PDF](https://arxiv.org/pdf/2311.01305v2#page=5)：Fig. 1、§3.1 Eq. (3) 明确将 per-channel 等化归于 SmoothQuant，§3.2 将范围归一化的启发归于 DFQ。v1 已有 Eq. (10) 的系数与 §3.3 通过校准激活期望扣除偏差；v2 明确写等化后的 range，不将这些澄清声称为新优化器或从简式反推普遍最优。前次表格行结构化比较未见数值新增；保留归属纠正，不重收 W8A8 结果。只读 Ch49 现有[代数等价与量化结果](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)，未把 AWEQ 当作等化原发；无对应改书差额。
- #674 [S-LoRA v1](https://arxiv.org/html/2311.03285v1) → [v2](https://arxiv.org/html/2311.03285v2)：§1 改清楚小中间量独立通信、大量通信与 base 融合；§6 既有低 rank 中间量 all-gather 和与 base 一并 all-reduce 的分责仍在，§7 三类 baseline 命名调整，实验表行无变化。可作为 Ch47/Ch37 的表述纠正线索，不重计 Unified Paging、异构 batch 或性能。只点核相邻日同一家族，不回改 11-08 日期。

## 第二批确版修订

- #530 [Position Encoding v1](https://arxiv.org/html/2305.19466v1) → [v2 Appendix F](https://arxiv.org/html/2305.19466v2#A6)。v1 的合成任务、NoPE 理论与 attention pattern 对照不是新增。v2 §6/Appendix F、Fig. F.2/Tables 3–4 新增三种位置设计同一 1.3B decoder、同 30B 代码混合、训练窗口 1024 的预训练比较；1,500 份验证代码文件、各窗口对同一最多 200 个尾 token 计算 PPL。1500–1750 长度桶，1024→1400 的 NoPE 2.187→2.121、ALiBi 2.226→2.307、Rotary 2.146→251.684；更长的桶中 NoPE 与 ALiBi 也恶化且相对排序会变。不把 PPL 当长距离推理能力或 RoPE 扩展变体的结论。确认为 arXiv 版差；[官方作者仓](https://github.com/mcgill-nlp/length-generalization)和 NeurIPS 确版的同一 1.3B 数据及最先公开日期待定点，拟 Ch22，仅报告或另核已有覆盖。
- #531 [Birth of a Transformer v1](https://arxiv.org/html/2306.00802v1) → [v2 Appendix D](https://arxiv.org/html/2306.00802v2#A4)。v1 已有两层合成 bigram 的 induction 及频率效应。v2 增加分解矩阵的近正交条件、norm 对梯度方向的投影，另有 Fig. 10（训练可学习 embedding、ReLU MLP、pre-norm，小模型探针结果方向）和 Fig. 11（两层四头，第 1 层 previous token 主要集中一头，第 2 层 induction 行为分散；不是同一个头承担两职）。仍是合成任务，不能据此声明大模型都会形成相同 head。确认为 arXiv 版差；有 [NeurIPS 同题正式稿](https://papers.neurips.cc/paper_files/paper/2023/hash/0561738a239a995c8cd2ef0e50cfa4fd-Abstract-Conference.html)，需具名早公开稿和时间对比上述定点差异，拟 Ch5，仅报告或另核已有覆盖。
- #559 [Think-on-Graph v3](https://arxiv.org/html/2307.07697v3) → [v4](https://arxiv.org/html/2307.07697v4)。结构化对两版 article 内段落、标题、表格行和图注，所见只有摘要的公开代码 URL 从 `GasolSun36/ToG` 到 `IDEA-FinAI/ToG`；搜索与结果对照不可重报，没核外链代码是否同 hash，不把链接名变化解释为算法升级。

恢复：请非作者定点对 #530/#531 的版差和可能的具名早公开、#559 旧机制不重算；#555/#586 仍只做非操作性的防御范围。Cross 先做适合 ROADMAP 的有界复查，不以全文榜条数代替主题覆盖。

## 后批父子与具名反证

均从 11-08 原榜 Replacement 定位；版号由原榜身份及 [arXiv 官网履历](https://arxiv.org/)在当周公告切点的相邻来稿锁定。历史来稿时钟不作公告时钟。已读增量可以先交非作者，会议确版时序仍需定点跟进。

| 榜位 / 版对 | 可复核的差额与处置 |
| --- | --- |
| #470 [LD4LG v1](https://arxiv.org/html/2212.09462v1) → [v2](https://arxiv.org/html/2212.09462v2#S5.T4) | v1 已做连续语言潜空间生成及 SST 类条件，不能重称初创。v2 §5.2、Table 3 的 ROCStories BART-Diffusion / LD4LG 对比以未压缩基线的峰值验证 MAUVE 为共同目标，3.86× 为基线与 LD4LG 各自达到该目标的训练墙钟比；非解码吞吐或单步速度。PPL 46.8/30.6、diversity 0.424/0.331、memorization 0.304/0.441 不同向。另增 QQP、XSum、WMT14 条件评测，QQP Table 6 的 Random、MBR-5/10、Oracle-5 是不同预算。重要修订；早期同内容定点核 NeurIPS 该具体对照，不把发表年份作日期。 |
| #493 [Explicit Planning v3](https://arxiv.org/html/2303.15714v3#A3.T8) → [v4](https://arxiv.org/html/2303.15714v4#A3.T8) | §§6/C 只采低风险逻辑测量。PrOntoQA Table 4 增 System B；COT 的深度 3 自 0.57→0.72，System A 自 0.55→0.81，不能仅归因给 System A。v4 Table 8 的 System A modified/original 在深度 3 为 0.81/0.79、深度 5 则 0.70/0.74；v3 同表已具 proof-score 对照且各深度取舍不同。已读 [同题 OpenReview PDF](https://openreview.net/pdf?id=Jk6LA0NGOU#page=19)，其 Table 8 是 v3 的三组数，不是 v4 新结果；下一步核协议而非只核新分数，尤其 System B 此前迁移与本评测训练/校准人口。 |
| #502 [SLAP v2](https://arxiv.org/html/2304.11235v2) → [v3](https://arxiv.org/html/2304.11235v3) | v3 Appendix C/D 增任务族合成数据量和不同测试场景、干扰物图片。原有四张实测表包括真实环境技能比较与相近时延的 fine-tuning/in-context 对照；未以新增场景照片作新增成功率、新硬件结果或实际安全认证。拟留可复现来源说明，不重计机制；看附录是否确有新评测条件再改判。 |
| #534 [ODE/SDE v1](https://arxiv.org/pdf/2306.02063v1#page=10) → [v2 Appendix I.3](https://arxiv.org/html/2306.02063v2#A9.SS3) | v1 已有脉冲误差时刻使比较翻转及 MNIST 的 data-driven/default/noise-driven 权重训练对照。此处只收新增 CIFAR-10 实证：在同 trial、同精度内固定初始化与其它超参，noise-driven 和 data-driven 总 score-matching loss 接近而 FID 可分开，noise-driven 也不总优于默认。不能跨精度或初值作单因素比较，FID 也不给 ODE/SDE 对真实分布的普适距离保证。重要修订；仍需比较官方会议较早确版是否已在本窗前公开这组 CIFAR-10 实验，仅作只读 Ch24 判断。 |
| #581 [Bayesian Data Selection v2](https://arxiv.org/html/2308.10544v2#S3.SS3) → [v3](https://arxiv.org/html/2308.10544v3#S3.SS3) | KFAC 第二个 `k × k` 因子在旧版称 `G`，碰撞前面整块广义 Gauss–Newton 同名；新版一致命名 `C`，该平均梯度外积、本式权重和全体图注/结果不变。保符号更正，不重复数据选择算法或量化收益。 |
| #600 [RMT v3](https://arxiv.org/html/2309.11523v3#S4.T7) → [v4](https://arxiv.org/html/2309.11523v4#S4.T7) | 232 个结构化表格/公式行仅一行变化，ADE20K Table 7 的 RMT-B + UperNet 同 83M/1051G，mIoU 51.5→52.0；同表 RMT-B + FPN 50.4 不变。正文、图注没有给出重跑或变更设置；作为窄结果纠正保留，不当作新注意力机制、普遍性能或新实验，未核显著性。 |
| #617 [MiniGPT-v2 v2](https://arxiv.org/html/2310.09478v2) → [v3](https://arxiv.org/html/2310.09478v3) | 去重后没有新增数值行，Table 4 引文改编号、Table 6 图注排印；未把分辨率、LoRA 或 hallucination 对照当成新增。图像文件是否视觉内容相同未判；若作者标新真实对照，只重开具名图表。 |
| #439 EasyScale、#553 Controlled Monte Carlo、#572 TPTU、#643 AdaSub、#668 Co-distillation | 分别核确版 v2→3、v4→5、v2→3、v1→2、v1→2；对应的节标题、主体段、表格/公式行与图注规范化一致。#572 只做非操作性审读；均未见新增采用证据，不把 HTML 结构相同推成所有 artifact 相同。 |
| #644 Multilingual Reasoning、#659 PPTC | #644 v2→v3 只见段落引文/组织差、84 表格/公式行及 16 图注相同；#659 v1→v2 的 Table 1 图注删「methods based on GPT-4」，20 表格行、66 段均相同。不把图注称作新评测；若发现哪个产生结果的真实 planner/调用预算被纠正，只重开该行。 |

早稿实取：#530 [NeurIPS 官方 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/4e85362c02172c0c6567ce593122d31c-Paper-Conference.pdf) 第 26/29 页已经是相同 1.3B、30B 与 2.187/251.684，PDF 编制字段 `20231027231343Z`；#531 [官方 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/0561738a239a995c8cd2ef0e50cfa4fd-Paper-Conference.pdf) 第 29 页也有 Fig. 10–11 及四头组织，PDF 编制 `20231103022531Z`。两者在 11-08 前已制稿并非已公开，且相应 [#530 论坛](https://openreview.net/forum?id=Drrl2gcjzl)与 [#531 论坛](https://openreview.net/forum?id=3X2EbBLNsk)要求浏览器验证，不绕过。已见仍可执行的路径：查 NeurIPS 具名论文公开日、原作者文件履历中实际绑定同分析的见证；未完成前不将 #530/#531 写为确定的新机制或终态受阻。

曾按两份 arXiv 版差纳入 #470/#493/#534。#470 的[同题官方会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/b2a2bd5d5051ff6af52e1ef60aefd255-Paper-Conference.pdf)实见 p.8 3.86×、p.9 QQP 对照，当前 PDF 编制字段 11-30；#534 的[会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/6a27ee6f66d13557f15f070274c51721-Paper-Conference.pdf) p.43 确有相同初始化及时间权重试验，当前 PDF 编制为 2024-01-15。两元数据只限制这两个文件，不证明从未提前公开；后续公开号位时钟见下。#493 的 v4 C.6 明改最终 judge 输入（v3 扩展后的 theory，v4 reasoning path），因此把数值作为协议修订而非同设置 rerun。

只读 Books 比较：#534 的最近 owner 是 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM/训练时刻权重](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标)。已明确普通噪声 MSE 不等变分界且换权重定义训练目标；这项有限增量只是在相同设定内，总 score-matching loss 接近仍可能掩盖不同时间误差分布及 ODE 的终点质量反侧，不能一概用 noise weight。证据只到有限 trial、未给可靠长期定量规则，先仅报告，不碰 ODE→SDE 现有段或共享书稿。

[Nash 的部分独立回执](REVISIONS-CALIBRATION.md)已到；上表按回执修正 #470 的训练墙钟分母和 #534 的 CIFAR-10 版差，等待回看。AWEQ、S-LoRA、#530/#531 和其它未入表修订不在这批独立回执范围。

#530 仓路径补查：[McGill-NLP 主支 10-15 至 11-08 网页筛](https://github.com/McGill-NLP/length-generalization/commits/main/?since=2023-10-15&until=2023-11-08)实取网页载荷 `commitGroups=[]`。[固定 README](https://raw.githubusercontent.com/McGill-NLP/length-generalization/ffae2f105fca54d0c1b727279576cae94473aa52/README.md)实有同一 30B token / 三种位置设置、指向 Appendix F，但项目历史注明 2024-02-18 才加入这些预训练模型。这个网页切片和后加制品既不提供窗前同实验的正日期，也不排除较早会议正文。剩余定点判断只要能把同 1.3B 表绑定到当时已公开的作者稿或官方会稿即可，不需要反复查空分支。

## 具名会议公开时钟复算

2026-12-19 用 OpenReview 官方 v2 题名查询（`content=title&limit=25`），响应均为 HTTP 200，从结果只取与作者、会期、精确 note ID 对应且 `readers=["everyone"]` 的记录，不拿同题 DBLP/CoRR 导入替代。按[官方字段定义](https://docs.openreview.net/reference/api-v2/entities/note/fields)，`odate` 是记录公开、`tmdate` 为最近实改、`pdate` 是录用。下表日期均为北京时间；ms 字段保留原样，不能自动把当前附件倒灌为初次公开附件。

| 原榜 / 官方题名查询 | note ID、原字段与当前附件 | 证据边界及定点重开 |
| --- | --- | --- |
| New #189 [Meta-Adapter](https://api2.openreview.net/notes/search?term=Meta-Adapter&content=title&limit=25) | `Ts0d8PvTeB`，`odate=1698949711716`（11-03 02:28:31.716），`tmdate=1698949711730`；附件 `3df0a7113be1830f012771979fea4f94b20c6981` | 公共 note 的摘要已描述轻量残差适配器和在线读少样本、不额外微调，但没给门控及其对照；[NeurIPS 固定稿 p.6](https://proceedings.neurips.cc/paper_files/paper/2023/file/ad48f017e6c3d474caf511208e600459-Paper-Conference.pdf#page=6)有同表但与会议附件尚未绑定。取得原附件或带日快照后只核同门控和 Table 2 的分母。 |
| Replace #530 [Position Encoding](https://api2.openreview.net/notes/search?term=The%20Impact%20of%20Positional%20Encoding%20on%20Length%20Generalization%20in%20Transformers&content=title&limit=25) | `Drrl2gcjzl`，`odate=1698949763588`（11-03 02:29:23.588），`tmdate=1698949763607`；附件 `bf71e8c19106401a7d3cb7f50b9e7524ff1d9b59` | 官方会稿已有 1.3B/30B 实验，但 note 摘要不能证明附件已包含 v2 Appendix F 的三种位置编码和分桶数据。取得原附件或同期可绑定的作者稿后只核 Appendix F；不重复五月的合成部分。 |
| Replace #531 [Birth of a Transformer](https://api2.openreview.net/notes/search?term=Birth%20of%20a%20Transformer&content=title&limit=25) | `3X2EbBLNsk`，`odate=1698949742625`（11-03 02:29:02.625），`tmdate=1698978395328`（11-03 10:26:35.328）；附件 `18f0a07370deb3c1db84a94f1c73ee9d3a2bd72c` | 两字段都早于来源窗。可见摘要仍是六月主线，[固定会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/0561738a239a995c8cd2ef0e50cfa4fd-Paper-Conference.pdf#page=29)含 Fig. 10–11；当前 [作者 README 首提交](https://github.com/abietti/transformer-birth/commit/bf45813ae2ce)晚于窗，不代当时附件。重开只查分解矩阵推导与两张新增图。 |
| New #133 [Linear Representation Hypothesis](https://api2.openreview.net/notes/search?term=Linear%20Representation%20Hypothesis&content=title&limit=25) | `T0PoOJg8cK`，`odate=1698426828332`（10-28 01:13:48.332），`tmdate=1701803227510`（12-06），附件 `ce89808f18cb76f8bee587ab84646c8cdac9c16a` | [组织者日程](https://crl-workshop.github.io/schedule-format/)和现有 note 确认为同项目，当前 note 摘要有因果内积但修改晚于窗；[作者仓 10-30 提交](https://github.com/KihoPark/linear_rep_geometry/commit/0ddc9bed6d8b)不等公开推送，同 UTC 小时 [GH Archive](https://data.gharchive.org/2023-10-30-20.json.gz)未找到该仓事件。取得窗前公开的 workshop PDF/公开编辑轨迹后，只核 v1 §3.1 Thm. 7、§4 Fig. 5 与附录 C 的定位图，决定是否仍有技术差额。 |

四项分别用论坛 PDF、note 直接附档及 `/notes/edits?note.id=...` 路径定点恢复，直接附档和编辑查询遇 HTTP 403 浏览器验证，未绕过。会议网页、仓履历和当前摘要不能代当时全文；未得附件时以上差额不作当窗正面证据、Books 或覆盖依据。此前已有独立修订回执不受本次定点更新影响。

#674 后续定点复算：[v1](https://arxiv.org/html/2311.03285v1#S6.SS1)、[v2](https://arxiv.org/html/2311.03285v2#S6.SS1) Fig. 4／§6.1 的两类投影、分片、低秩中间通信及和 base 汇合后的最终归约相同，§6.2 的附加通信量模型也相同。只有 §1 将“小中间量安排通信、大通信与 base 融合”写得更清楚，§7.1 将基线描述换为 Unified Paging 的命名，并未给匹配的新运行点。不由早期 vLLM 对照声称现有版本无 LoRA 支持；Ch37 不需要新通信规则、Ch47 也不因名称变化改变页对象的生命周期。本次只请求独立复核不重收的依据。

## 题摘补查与必要确版收尾

以下沿 11-08 同期原榜 Replace #411–677，将案号与 arXiv 版本履历配对。只对比拟改变的机制、图表、分母与用途，不把版式或引文当新证据。

| 榜位 | 确版和处置 |
| --- | --- |
| #502 SLAP | [v2](https://arxiv.org/html/2304.11235v2)已披露按 16 个模板族合成超 500K 样本及 §4 的实测。实读 [v3 App. C.1](https://arxiv.org/html/2304.11235v3#A3.SS1) 新交代每个族留 10%，组内共用动作模板并换语言和对象；App. D 多为场景说明。该分母是组内 hold-out，而非留整族测试；原实机性能对照不能变成新的跨家庭泛化实证。不重收机制或本窗跨任务收益。 |
| #604 Sparsity Roofline | [v1 §§3/5–6](https://arxiv.org/html/2310.00496v1#S3)已有同一 A100、ImageNet-100 的块稀疏与 N:M case；[v2 §§3–5/Fig. 6](https://arxiv.org/html/2310.00496v2#S5.F6)把 theoretical speedup 与实际实现并列，保稀疏索引与未压缩 feature 流量、block SpMM 对照。两版都有「图上仍多受内存限制」和 N:M 流水线假设；未核得支持新执行选择的独立工作点，不把 v2 重写、改图号或理论收益记成新稀疏内核。 |
| #613 SynTra | [v2](https://arxiv.org/html/2310.06827v2)和 [v3](https://arxiv.org/html/2310.06827v3)的非医疗 Table 2 中，Orca 原版 MS MARCO BLEU 10.5、ROUGE-1 `.294→29.4`，合成监督系统消息 BLEU 14.4、ROUGE-1 `.350→35.0`；QMSum 原始 `.343→34.3`。观察到的是 ROUGE 百分比显示统一；系统消息相对全量更新的定性反侧原已存在，不纳成重测或新稳健性证据。不深入专域任务。 |
| #623 Fine-Grained LLM Rankers | [v1](https://arxiv.org/html/2310.14122v1)与[本窗 v2](https://arxiv.org/html/2310.14122v2)的标题、正文段、表格/公式行、图注等 229 个结构字段逐项同值；BEIR 多级标签与匹配的 scoring 对照在父版已具。不把 2024 v3 正式版的变化倒灌。 |
| #646 Pre-trained LMs for Offline RL | [v1](https://arxiv.org/html/2310.20587v1)到[v2](https://arxiv.org/html/2310.20587v2)的模型迁移和实验表未见新工作点；可见差异为相关工作加一引文及相应条目。只排此修订，不作全文/代码语义等价证明。 |

四项早稿额外按上表附件哈希请求公开固定 PDF，#133/#189/#530/#531 各实得 HTTP 403 HTML 而非 PDF；同 ID 的 10-01 至 11-08 Wayback exact 查询均传输失败（不是空响应）。不绕过，也不重复用已知晚会议稿给早附件定日；获取日期绑定原件时仍只重开上表图、定理或表的必要差额。

原有作者证据只保作确版对照，#133/#189 的 arXiv 日期均仍为 `2023-11-08`。#133 [v1 §3.1/4](https://arxiv.org/html/2311.03658v1)：Theorem 7 是可分方向在所选内积中正交等条件下的对偶，不是训练自动识别因果坐标；Fig. 5 的 LLaMA-2 只看 27 个概念，欧氏也有部分结构，现有 Ch5 分验可读与干预。#189 [v1 §3/Table 2](https://arxiv.org/html/2311.03774v1)：预先训练残差适配器再按少样本读类别向量，测试不用每类梯度更新不等免离线成本；UCF101 的 novel 40.09→52.28，同组 base 85.17→82.44。这两组原始数值和命题仍可定点比较，不能用来签本窗贡献或入书。

## 三项修订独立证据的归属补查

保留 [Nash 针对 arXiv 版差的原收据](REVISIONS-CALIBRATION.md)及已确认的 `2023-11-08` arXiv 事件；本次只用可公开读取的官方标题搜索，不绕过历史附件验证。状态 `readers=[everyone]` 与 `odate` 绑定具体会议记录，不使用较晚的 CoRR／DBLP 导入。同题公共记录与附件字节、当时版本需要分验。

| 原榜 | 公开记录与恢复点 |
| --- | --- |
| #470 LD4LG | [题名查询](https://api2.openreview.net/notes/search?term=Latent+Diffusion+for+Language+Generation&content=title&limit=25) 200 命中 `NKdtztladR`，`odate=1698949748249`（北京时间 11-03 02:29:08.249），`tmdate` 为 11-30，现附件为 `f58fd4d087efef01e9aecf3c4b57dcaee49734f7`。只需核早确版 §5.2 的同目标训练时间 3.86×、PPL／多样性／记忆配对及 QQP 的候选与选择预算。现晚会稿有这些数不能给 11-03 附件定日。保留版差，但隔离当窗贡献与 Books。 |
| #534 ODE/SDE | [题名查询](https://api2.openreview.net/notes/search?term=Exploring+the+Optimal+Choice+for+Generative+Processes+in+Diffusion+Models%3A+Ordinary+vs+Stochastic+Differential+Equations&content=title&limit=25) 200 命中 `1mJQq6zYaE`，`odate=1698949731787`（北京时间 11-03 02:28:51.787），`tmdate` 为 2024-01-15，附件 `2a3299a3f4d7fa7c9c5bcff3b6e7486d526d2361`。只需核早期 Appendix I.3 同 trial、同训练精度的 CIFAR-10 noise-driven/data-driven/default，不重核 v1 MNIST。隔离当窗贡献与 Books。 |
| #493 Explicit Planning | [题名查询](https://api2.openreview.net/notes/search?term=Explicit+Planning+Helps+Language+Models+in+Logical+Reasoning&content=title&limit=25) 200 命中 `Jk6LA0NGOU`，`odate` 为 12-01 19:41:44.695Z（北京时间 12-02），非窗前同题公开；其索引 PDF 的旧表也不是 v4 新协议。保留本日已独审的 C.6 与数值对照，不以官方场次或 note 日期覆盖 arXiv 日。 |

#470/#534 各自固定哈希 PDF 返回 403 HTML，官方 `notes/edits` 返回 403 挑战，同 ID 的 11-01 至 11-08 `pdf?id=` exact CDX 均为 200 空。恢复条件是取到早期可见时点绑定的原文件或同期明确出现这些对照的作者／出版方材料；现有会稿和程序路径未能替代。未绕过挑战，不否定早稿可能已经包含同一新增证据。

## 新增两项报告级修订证据

- #510 [MindGames v1](https://arxiv.org/html/2305.03353v1)→[v2 §4.2–4.3](https://arxiv.org/html/2305.03353v2#S4.SS3)来稿 11-07 08:53:59Z、北京 11-08 原榜 Replace。官方数据仓 [06-29 固定卡](https://huggingface.co/datasets/sileod/mindgames/blob/a6055b7405998c75ab89f436be76c87012902d72/README.md)已列 difficulty 与 DeBERTa 字段，[11-08 BJT 固定树](https://huggingface.co/datasets/sileod/mindgames/commit/5ef7193e6adf87fda509ef70799201389015a74e)是脚本改名，不把数据变更或 §4.2 说明当机制首现。早卡未具 v2 的两名评者、每设置 50 题、94% 与 0.89；[公开题名 API](https://api2.openreview.net/notes/search?term=MindGames&content=title&limit=25)同题 `jcqBLHFcYA` 的 `odate=1701459716861` 为北京时间 12-02。只收 arXiv v2 的具名人评检查，不收原任务、旧扩规模结果或普通社会能力推断。
- #538 [ATST v1](https://arxiv.org/html/2306.04186v1)→[v2 §V-B/§V-D](https://arxiv.org/html/2306.04186v2#S5.SS4)，主类 eess.AS、交叉 cs.LG；履历 `11-07 09:59:10Z` 版本与北京 11-08 Replace 配对。v1 已有 DESED、错位和 Clip/Frame 蒸馏；v2 才有 Strongly-labeled AudioSet 四列 PSDS 及同模型的按类方差罚项反侧（Table XI）。Table VI 给作者固定 token 数下的不同时频组织与频率变换的交互；[IEEE 正式稿 DOI](https://doi.org/10.1109/TASLP.2024.3451983)是后续，v1 相关早稿不提供本表。只作 Ch23 报告级对照，非通用 encoder 或部署开销验证。

## 最后一组父子确版与反侧

来自同期总榜的 Replace 序位；用原作者履历选择子版和直接父版，日期依同期榜而非来稿。先对比结构化的段、表格、公式与图注，再核决定取舍的确版位置；不把数字行相同推作全部附件或图像像素相同。

| 榜位 | 已复算的差额及处置 |
| --- | --- |
| #423 [Geodesic Mixup v3](https://arxiv.org/html/2203.03897v3#S6)→[v4](https://arxiv.org/html/2203.03897v4#S6) | 117 个表/公式行、36 个图注不变；正文唯一差在结论末句标点。连“对齐和均匀性升得过多会损检索”的反侧也在父稿。不重新计难负例、校准或检索。 |
| #464 [Procedural Image Programs v1](https://arxiv.org/html/2211.16412v1)→[v2](https://arxiv.org/html/2211.16412v2) | 已核 68 个主体段、114 表/公式行、26 图注无差；[2022 正式稿](https://proceedings.neurips.cc/paper_files/paper/2022/file/2a25d9d873e9ae6d242c62e36f89ee3a-Paper-Conference.pdf)已有程序化图像预训练与差距缩小的量尺。未见本窗新训练数据、对照或技术改动。 |
| #486 [CALM v2 §§4–5](https://arxiv.org/pdf/2303.00333v2#page=7)→[v3 §§2.3/4.2/5](https://arxiv.org/pdf/2303.00333v3#page=9) | 来稿 11-07 02:33:27Z。v2 Fig. 5 是相对准确率热图和四轮探针；v3 Figure 5 分列准确率与按参考结构定义的预测重合，误差线为十轮极值，两个量尺不能互代。[具名公开记录](https://api2.openreview.net/notes/search?term=Competence-Based%20Analysis%20of%20Language%20Models&content=title&limit=20)命中有公开时钟的同题票据均为 2024；后续版本不倒灌。仅收 §4 已写报告的非操作性评价差额，不采扰动机制或安全能力。 |
| #490 [Attribute Context v1 §4 Tables 2/3/6](https://arxiv.org/pdf/2303.10093v1#page=8)→[v2 Table 4](https://arxiv.org/html/2303.10093v2#S5.T4) | 来稿 11-06 20:58:11Z。v1 已有 OVR-CNN 的属性负例、检测和文本到区域；完整 COCO 的 base/target/all `47.7/26.5/40.8` 在父版。v2 的 CLIP 对照才给同一负例策略在区域检索与 VGA 判别中的反排序。[作者仓履历](https://api.github.com/repos/krbuettner/attributes_and_vlms/commits?per_page=30) 16 条无下一页，最早 `feec139c` 12-21 06:16:03Z；[作者会议目录](https://krbuettner.github.io/publications/)及 [WACV 稿](https://openaccess.thecvf.com/content/WACV2024/papers/Buettner_Investigating_the_Role_of_Attribute_Context_in_Vision-Language_Models_for_WACV_2024_paper.pdf)是后续证据。只采确版新增 CLIP 比较，不主张当时仓/权重公开。 |
| #560 [文化视角 v2](https://arxiv.org/html/2307.07870v2)→[v3 §4.1/App. D Table 6](https://arxiv.org/html/2307.07870v3#A4.T6) | v3 增加三种稳定性与跨模型对照；[同题 ICLR note](https://api2.openreview.net/notes/search?term=Large%20Language%20Models%20as%20Superpositions%20of%20Cultural%20Perspectives&content=title&limit=20) `1FWDEIGm33` 已于北京 10-14 00:17:52.796 公开，现 note 晚至 2024-02-11 才最后修改，现 [同题 PDF](https://openreview.net/pdf?id=1FWDEIGm33#page=6)已写同一三分量方法。官方编辑轨迹 403，早期 PDF exact CDX 503。只在能钉窗前附件时复核 §4.1 及六模型 Table 6 是否是本窗独有；保 arXiv 榜事件日，未入 §3、正面证据或 Books。 |
| #567 [FedMEKT v1](https://arxiv.org/html/2307.13214v1#S4)→[v2](https://arxiv.org/html/2307.13214v2#S4) | §3.1 的三个优化目标与拼接/求平均重排为显式总式，但父版已给本地训练、服务端蒸馏和分类三阶段。66 条含至少三个小数的结果行一一一致，包括 proxy 大小 Tables V/VI→5/6 与混合客户端。通信收益不从表格改号重算，亦无新版独立证据支持隐私保证。不入表。 |
| #650 [ZEETAD v1 §3.2](https://arxiv.org/html/2311.00729v1#S3.SS2)→[v2](https://arxiv.org/html/2311.00729v2#S3.SS2) | 子版来稿 11-04 23:41:21Z，Replace 榜为 11-08；与[早先日报只读去重](../../04/README.md#zeetad-v1定位与开放类别读出)，不移动任何一版日期。Eq. (2) 矩形文本矩阵由逆改转置，共 39 行的六处公式排印差中这是影响形状的更正；图注与结果行同。只收数学读口勘误，不授实现修复或重新测量。 |
