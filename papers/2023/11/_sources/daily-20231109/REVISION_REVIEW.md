# 2023-11-09 Daily：首批确版修订核

以 [同期原榜](DISCOVERY.md) Replace 榜位和原件确版为准。以下为作者初核，不签独立复核。

- #633 [LITE v1](https://arxiv.org/html/2310.18581v1) → [v2](https://arxiv.org/html/2310.18581v2)：v1 Fig 1 及结果已覆盖 7B，v2 Fig 1 新增对应 13B 子图，Appendix B.8 Table 4 新增四数据集 43.60%、45.62%、50.84%、45.35% FLOPs 降幅，均值 46.35%；§6.5 的 7B 平均 37.86% 是已有。v2 另增标准 IT 的 early-exit 质差案例与分类材料，B.3–B.5。供 11-09 作为精确新证据，不挪 11-01 新稿事件。早退以 token 层置信度和中间监督为旧机制；同 Llama-2 与 Alpaca、选定指令集和 Claude 裁判，FLOPs 不是受 KV 各层有效性、批处理和 kernel 影响的墙钟时延。待独立查原 B.8 与阈值选择是否可比。
- #638 [Atom v1](https://arxiv.org/html/2310.19102v1) → [v2](https://arxiv.org/html/2310.19102v2)：Table 1 13B W4A4 WikiText2 PPL 5.27→5.26；7B/13B 的 W3A3 分别 12.86→15.07 和 9.10→9.29，方向比初版不利。Table 2 的 7B W4A4 六任务平均 61.50→61.78，不过 BoolQ 72.05→69.79，不能写“重测一致提升”；同表 FP16 基准也有变，不能把所有点归因为量化方法变更。Tables 3–4 也修数；Fig 11 仍区分实测实线和显存限制下的虚线估值，未检出新 kernel 或端到端对照。是结果纠正，需独立锁定版本与证据，不另建新量化机制。
- #654 [AWEQ v1](https://arxiv.org/html/2311.01305v1) → [v2](https://arxiv.org/html/2311.01305v2)：§4 与 Figure 1 明确把 per-channel 等化思路归到 SmoothQuant，作者自己的重点是用通道范围对张量范围的比例确定系数；原版已具有同一系数及 bias correction。表格行结构化比较未见数值新增；v2 对动态统计和实验材料的说明重写，不误称新 W8A8 结果。保留 attribution 纠正，暂不另收，遇与旧 Books 冲突再核。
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

当前 §4 纳入 #470/#493/#534：#470 的[同题官方会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/b2a2bd5d5051ff6af52e1ef60aefd255-Paper-Conference.pdf)实见 p.8 3.86×、p.9 QQP 对照，当前 PDF 编制字段 11-30；#534 的[会稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/6a27ee6f66d13557f15f070274c51721-Paper-Conference.pdf) p.43 确有相同初始化及时间权重试验，当前 PDF 编制为 2024-01-15。两元数据只限制这两个文件，不证明从未提前公开；未获得具名更早的相同新内容。#493 的 v4 C.6 明改最终 judge 输入（v3 扩展后的 theory，v4 reasoning path），因此把数值作为协议修订而非同设置 rerun。

只读 Books 比较：#534 的最近 owner 是 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM/训练时刻权重](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标)。已明确普通噪声 MSE 不等变分界且换权重定义训练目标；这项有限增量只是在相同设定内，总 score-matching loss 接近仍可能掩盖不同时间误差分布及 ODE 的终点质量反侧，不能一概用 noise weight。证据只到有限 trial、未给可靠长期定量规则，先仅报告，不碰 ODE→SDE 现有段或共享书稿。

[Nash 的部分独立回执](REVISIONS-CALIBRATION.md)已到；上表按回执修正 #470 的训练墙钟分母和 #534 的 CIFAR-10 版差，等待回看。AWEQ、S-LoRA、#530/#531 和其它未入表修订不在这批独立回执范围。

#530 仓路径补查：[McGill-NLP 主支 10-15 至 11-08 网页筛](https://github.com/McGill-NLP/length-generalization/commits/main/?since=2023-10-15&until=2023-11-08)实取网页载荷 `commitGroups=[]`。[固定 README](https://raw.githubusercontent.com/McGill-NLP/length-generalization/ffae2f105fca54d0c1b727279576cae94473aa52/README.md)实有同一 30B token / 三种位置设置、指向 Appendix F，但项目历史注明 2024-02-18 才加入这些预训练模型。这个网页切片和后加制品既不提供窗前同实验的正日期，也不排除较早会议正文。剩余定点判断只要能把同 1.3B 表绑定到当时已公开的作者稿或官方会稿即可，不需要反复查空分支。
