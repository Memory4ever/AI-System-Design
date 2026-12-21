# 2023-10-10 Daily：非作者准入与必要证据

复核者：主对话，非本日候选作者。复用 [当窗归属](DISCOVERY.md#arxiv-入口及日期)，北京时间 2023-10-09；下列仅覆盖具名候选和代表排除，不签整日。LCM 与 RECOMP 的首批准入成立，后者已有较早空仓而非早期方法与表；金融情感分类的[确版题摘](https://arxiv.org/abs/2310.04027v1)只有领域知识库组合与领域分类增益，不改变本任务证据选择机制，维持排除。

- [LCM v1 §§4–5 Table 2](https://arxiv.org/html/2310.04378v1#S5)：在 latent 同一路径推进，显式调入 guidance，再对齐两个离散时标到同一端点。DPM 和 DDIM 是训练配对 solver 的不同选择，不与推理步数混用。表内 2 步 FID 16.32，1 步 34.22；8 步自身 14.97 仍不及 DPM 14.08。核窗前项目仅有概要、展示和空论文链接；对应官方题名 `duBCwjb68o` 的实际论坛公开为北京 10-14。候选只采 v1 具体配对及反侧。Ch24 的 SiD / Diff-Instruct 段后、sCM 所谓“离散相邻点”前，独立写前支持只补一种离散 guided 配对和跨度太小/太大两端代价；保 teacher 构造、视觉与语义指标、不同 budget 及原多步路径，不取净部署倍数。未见改书。
- [RECOMP v1 §3，§5 Tables 2/4](https://arxiv.org/html/2310.04408v1#S5)：NQ 660→36 是含证据的输入 token 指标（不计 ICL 示例），同列 EM 39.39→37.04；HotpotQA 原文/生成压缩 32.80/28.20 EM，需要 reader 和证据保真协同评价。以空串表示下游不受益，是给下游 reader 的输入，不是检索器事先挑出无用文档。Ch75/76 处置不改。
- [DSTI v1 §3–4](https://arxiv.org/html/2310.04361v1)：激活稀疏微调先于固定 expert 分组，再以实际输入选可变专家数；只保作者受测 BERT 分类的算量—质量，不外推墙时或实际 MoE 集群。已区分候选家族与 Ch21 范围。
- [Constrained RLHF v1 §§4–5、A.4–5](https://arxiv.org/html/2310.04373v1)：只保地方阈值及独立评价的分工，训练步数并非实际预算相同；附录报告单 A100 的常规 8～10 小时及 Nelder–Mead PPO 约 20 小时。可在日报补这个成本反侧，不引出通用阈值或整模型安全。Ch31 不写。
- [LATS v1 Table 2/5](https://arxiv.org/html/2310.04406v1#S5)：分支启发式 0.61→0.37 的 HotpotQA 结果仅消费读文章/回答的良性对照；限深和上限轨迹数不固定实际调用，相同表中的 CoT/RAP 为 .60。报告已正确只用对照，不移植具外部影响的行为，Ch79 不重复。
- [FIRE v1 §3 Eq.2–4、Table 10](https://arxiv.org/html/2310.04418v1#S3)：分母取 `ψ(max{L,i})` 只在受支持的因果位置成立，短行用共同阈值保持相对距离信息，长行用当前 query 的位置自定标。32,768 长度的 NarrativeQA 为预训后另在 8,192 的任务上微调，FIRE/Kerple 9.417/9.010 F1，亦有 GovReport 反侧；不由有界输入推有效上下文或低复杂度。[论坛](https://openreview.net/forum?id=rR03qFesqk)题名 `odate=1697213872796`（北京 10-14）。Ch13 独立写前支持将这一个逐 query 分母选择放入位置接口评估，接既有相对偏置与“归一后仍需验证远近证据”分工；不改 Ch22 或把它写成另一种 RoPE。
- [Why Do We Need Weight Decay v1 §4.2/Fig.7、App.C](https://arxiv.org/html/2310.04415v1#S4.SS2)：GPT-2 124M、OpenWebText、1024 context 的固定 LR=.001 无 decay，BF16 三种子后期发散而 FP32 稳定；降低 LR 可以稳定但训练 loss 较差，原 LR 加 decay 是此设定的另一选项。查同题 `RKh7DI23tz` 为北京 10-14；不是新题泛化规律，也未证明发散机制就是尾数位数。Ch28 当前已有学习率、归一化、稳定性与精度应联合验收，独立写前意见只补一个受控数值边界，不复制另一段“decay 一定稳定”；建议落在既有明确的 Weight Decay 稳定性段，不写到基础 AdamW 公式后形成第二位置。
- [Amortizing Intractable Inference v1 §3、§4.2 Table 2](https://arxiv.org/html/2310.04363v1#S4.SS2)：受限补写使用后缀条件，GPT-2 Large 的中间句 BERTScore 0.184±.004 对 SFT 0.094±.007；它不验证真实后验、事实或运行总成本。Ch20 的在线 logits 处理不是同一阶段，保留仅报告。

本段只记录首批停点。三处 Books 的实稿已核，见日报 §6；八条修订另见下方非作者复核。未把局部准入当作整日完成。

## 四项晚补的独立正文核对与八项修订的作者复查

Boyle：以下前四项由另一作者写入 [日报 §§3–4](../../10/README.md#4-证据与知识整合)，本段独立核其日期和必要选用命题；后八项的原版差判断及 §§3–4 曾由我写入，故是作者重新核对，不能代替非作者回执。未重开 Books、其它候选或总来源覆盖，不签整日。

### 四项晚补：独立正文证据成立

四个 [DataCite 原回包](DISCOVERY.md#五项定点核查)的提交方、状态及 UTC 登记上界均重读，版本页 v1 提交顺次为 10-05 18:55:30、21:57:36、23:00:27 和 10-06 17:55:23 UTC。相对 10-09 00:00Z 最早名义公告、各上界 00:56:37、00:58:34、00:58:54、01:10:12Z，四段均在北京 10-09 内，保留原日期。这限定 arXiv 事件，不声称全部早公开途径已排尽。

- [ALBERTA v1 §§IV.C–V、Figs. 11/13](https://arxiv.org/html/2310.03841v1#S4.SS3)：仅核非恶意瞬态算子故障的防护结果。31 次漏检的分母是 DeiT-base 已导致分类结果改变的 3,890 次模拟故障，不是真实请求总体或误报分母。三个模型平均约 26% 是额外内存开销口径，讨论另报预期数据传输口径；计算开销低于 0.2% 不能抵消访存，也不能转成实测延时或恢复保证。
- [Open-Fusion v1 §§III–IV、Table II、Fig. 3](https://arxiv.org/html/2310.03923v1#S4)：ScanNet 20 室内场景用标签词问语义；ConceptFusion → Open-Fusion 的含语义更新为 0.15→4.5 FPS、f-mIoU 0.58→0.59、mAcc 0.63→0.62。50 FPS 仅重建。另有 Kobuki 的两线程显示、10 ms 位姿同步筛选与无真值语义掩码的质性例，不是实时查询时延或闭环控制验收。
- [DiffMAViL v1 §3、§4.1–4.2 Tables 1–2](https://arxiv.org/html/2310.03937v1#S4)：确认加噪的被遮 patch 送入对应解码器。Table 2 以 R1 DiffMAViL 为分母，R2/R3/R4 的 FLOPs／平均 epoch 时间为 .81/.96、.68/.96、.68/.82；Table 1 的另一分母才是作者自实现、未蒸馏的 MAViL，93.7→93.1 ESC-50 与 35.9→35.8 AS-20K 是均值，不作保真或逐任务无损承诺。
- [Neural PG-RANK v1 §§4–6、Tables 2–4、App. A/Table 5](https://arxiv.org/html/2310.04407v1#S5)：SBERT warm start 在 MS MARCO dev 的 0.892→0.987 与全库 8.8M 的 0.434→0.416 均为 nDCG@10；SciFact 固定池另有 .597→.316 的反侧。§5 的关键限定应在下次同步日报时写出：1,000 项重排池由 gtr-t5-xl 结果**加标注相关文档**构成，模拟理想首段而非普通生产召回。现有分阶段结论成立，不用该数字估首段召回或最终问答。

### 八项重要修订：相邻确版必要差额，待非作者

从保存的 [CL 同日榜](https://web.archive.org/web/20231009144125id_/http://arxiv.org/list/cs.CL/new)及 [LG 同日榜](https://web.archive.org/web/20231009053540id_/http://arxiv.org/list/cs.LG/new)解开原响应核正文抬头和 Replacements：CL #37/#40/#54，LG #125/#128/#136/#169/#170/#171，其中 Wanda 两榜同一事件。八个 arXiv 履历与该日修订子版一致；日期不变、不重评分。

- **Wanda** [v1](https://arxiv.org/html/2306.11695v1) → [v2 §§4.3、5，Tables 5–6](https://arxiv.org/html/2306.11695v2#S4.SS3)。2:4 剪枝本身早已有；新增 A6000、batch 1 的 LLaMA-65B CUTLASS kernel 分析（1.54–1.63×）、独立的 LLaMA-7B 全链路 (312→251 ms)，以及 7B 剪后恢复对照 (48.53→56.19，dense 59.99)。不要把 kernel 分析写成 65B 全链路，也不把全参恢复当无费用。
- **PriDe，需修订归因。** [v2 Table 2、App. F/Table 6](https://arxiv.org/html/2309.03882v2) 已有 held-out 逐题改对/改错统计，Llama-7B 改答 15.3%，该子集 45.4% 改错、54.6% 改对；GPT-3.5/MMLU 去 ID 的 RStd 5.5→1.0、准确率 67.2→66.7 也是旧。实际新增是 [v3 §§2.4、4.3/Table 6](https://arxiv.org/html/2309.03882v3#S4.SS3) 的扩大模型/格式对照，以及在**相同留出集**并列表比较 PriDe 与循环置换。可留新版单跑的 27.2% 改答、其中 25.6% 改错/30.7% 改对，注明为扩展协议的新版工作点，不当首次加入逐题指标，也不把父子数差说成受控改进。
- **MaskDM，需修订归因。** [v2 App. D.1/Fig. 6](https://arxiv.org/html/2306.11363v2#A4) 已报告 90% 遮蔽时 batch 128→2048 仍发散、较保守 LR/batch 较慢，不能把 [v3 App. C/Fig. 7](https://arxiv.org/html/2306.11363v3#A3) 的重列作新增。实质差额是删除父版 §4.5 / App. D.3 的隐私主张及对应评价，以及 v3 §4.3 Tables 2–4/Fig. 5 扩展 64/128/256 分辨率上的生成/预算对照（原有 256，不把它一概认作新）；稳定性只作既有反侧。
- **DragDiffusion** [v3](https://arxiv.org/html/2306.14435v3) → [v4 §§3.4、4.2–4.6](https://arxiv.org/html/2306.14435v4#S4.SS2)。原有 LoRA 和 latent 拖动不重收；新增 Latent-MasaCtrl、DragBench 和量化对照。Fig. 6 的 10/20/30/40/50 步扫描中 IF 下降、MD 先降后升，30–40 只限该网格；IF 是 LPIPS 的变换量，MD 用 DIFT 估对应，二者都不是严格像素保持。
- **CARTIER** [v1](https://arxiv.org/html/2307.11865v1) → [v2 §§V–VII、Table I、Figs. 3–4](https://arxiv.org/html/2307.11865v2#S5)。保新增 NLMap 比较与单实机，原有仿真／地图不重报。GPT-4 conversational 的 ObjectDepth/NLMap 为 1.20/2.11 m（场景任务平均），不能代对象匹配；Fig. 3 的显式问句对象匹配反而 NLMap 可赢。遥操作录图与示例导航不是对未知空间的闭环保障。
- **Critical Initialization** [v3](https://arxiv.org/html/2111.12143v3) → [v4 App. B–C、Figs. 6–8](https://arxiv.org/html/2111.12143v4#A3)。partial Jacobian 非新增；新增 ResNet110-BN 的相图及运行对照、24 层/8 head/256 维 ViT 的 Pre/Post-LN 和 MLP 消融、纯 attention 对初始化敏感的反侧；不把这组架构/初态诊断外推为 decoder 训练保证。
- **SGD + decay low rank** [v4 §3 Lemmas 3.1–3.2](https://arxiv.org/html/2206.05794v4#S3) → [v5 §§2–3 Lemma 3.1/Thm. 3.3](https://arxiv.org/html/2206.05794v5#S3)。卷积 patch 数/全连接 rank-one 是旧例，新增把单样本梯度秩界一般化到 (m_l) 次指定矩阵–向量依赖。长期只是**归一后的权重**的秩受限近似，需正则化 mini-batch SGD、μλ<0.5、相邻权重范数比趋一；允许秩界随复用与 batch 增大，不承诺精确低秩或实际压缩。
- **NeuralMatrix** [v1 §4 Tables 3–4](https://arxiv.org/html/2305.14405v1#S4) → [v2 §§5–6 Table 3](https://arxiv.org/html/2305.14405v2#S5)。ALBERT/SST-2 INT8 89.76→85.28 是同一旧行。采用范围限新版缩减摘要数字主张、重表述为跨设备的效率散点及 GNN 的准确率；不借 v1 能效表给 v2 GNN 或同设备同请求收益。

## 八项修订的非作者复核

主对话（非该组初稿作者）重新打开上述两份当日分类榜、八组父子确版 PDF 和日报实际论点。修订仍用原 10-09 日期、不重评分。Wanda（Tables 5–6）把 65B kernel、7B 全链路和剪后微调分开；PriDe（v2 App. F、v3 §4.3 Table 6）只承认同一留出集的循环置换对照、模型及格式扩展，已纠正将逐题 gain/loss 当作新贡献的表述；新版表题与表体不一致时只采用表内分母。MaskDM（v2 App. D、v3 §4.3/App. C）只把删除旧隐私结论及新增分辨率对照作为差额，128→2048 不消除高遮蔽发散是旧反侧，102M 同参不推出预算相同。DragDiffusion（v4 Fig. 6）核了对应控制和反演深度反侧；CARTIER（v2 Table I）1.20/2.11 米并非动作正确率，实机先遥操作录图；Critical Initialization（v4 Figs. 6–8）只采 BN 和 24 层 ViT 初态条件；SGD+decay（v5 Lemma 3.1/Thm. 3.3）分别确认单样本秩界与长期范数条件；NeuralMatrix（相邻两版量化表）确认 SST-2 数值为旧。两项归因已在日报修改；其余维持原证据及 Books 处置，不增书段。本段通过的是八项修订，不代剩余来源和新增候选复核。

## 新增七项的非作者实稿复核

Boyle，非本组 §§3–4 作者。对照 [日报实际稿](../../10/README.md#4-证据与知识整合)、七份固定 v1 PDF、[来源记录](DISCOVERY.md#新增七项的日期与边界)与原日期字段。七项的 arXiv 日期及下述窄准入成立，维持「仅报告」；当前稿四处需同步（COPRA 样本、Hard-Attention 定理、Missing Modalities 和 FFM 的证据定位）。未重读旧 20 项、未验证实现或复现实验，不签整日。

**日期及早件。** 官方 v1 提交履历已按七个 ID 重取，均落在 10-05 18:00Z 至 10-06 18:00Z 的周末截线内。从 10-09 00:00Z 最早名义公告起，保存的 [DataCite 登记原回包](https://api.datacite.org/dois?query=prefix:10.48550%20AND%20registered:%5B2023-10-08T16:00:00Z%20TO%202023-10-09T15:59:59Z%5D&page%5Bsize%5D=1000)中七个精确 DOI 均为 `arxiv.content / findable`。按本段下列顺序，`registered` 上界 (UTC) 为 00:58:04 / 01:00:02 / 01:08:56 / 00:59:13 / 00:59:33 / 01:03:34 / 00:56:03，故各自区间全在北京时间 10-09；不把登记当精确公告时点。已保存的 [ICLR 官方记录](https://api2.openreview.net/notes?content.venueid=ICLR.cc%2F2024%2FConference%2FSubmission&limit=1000)中，OEDM8mzbsl、XTwwtlEfTF、XCMbagV0No、SBoRhRCzM3、gbrHZq07mq 的题名和论坛 ID 相符，均为 `readers=["everyone"]`、`odate=1697213872796`（北京 10-14 00:17:52.796），不早于本窗。CoNLI [byNSabn9cA](https://openreview.net/forum?id=byNSabn9cA) 与 FFM [KTfAtro6vP](https://openreview.net/forum?id=KTfAtro6vP) 均遇验证页，未用没有日级公开证明的现存稿或题录作早公开证据，未尝试绕过。CoNLI [初始仓 README](https://github.com/microsoft/CoNLI_hallucination/blob/1bf29d9613b6ba2d74537b691acb0522cf8320bc/README.md)是模板。若有带同期公开证据的固定附件，只重开对应稿及证据重合，不改已核实的 arXiv 事件日期。

- [LLM-Coordination v1 §5 Tables 1–2](https://arxiv.org/pdf/2310.03903v1#page=7)：Asymmetric Advantages 的 280 / 190.1 是 GPT-4 LLM-Co 自配与 PBT 自配；普通位 180 / 72.6、换位 140 / 178.8 是 LLM-Co/PPOBC 分别与行为克隆人类代理配对，不是这两者彼此匹配。固定提示和描述的重复轨迹零方差不是多种子或真人证据；只留伙伴与角色的受限对照，Ch82 不变。通过。
- [Missing Modalities v1 §§3.3、4.2–4.3/Table 1](https://arxiv.org/pdf/2310.03986v1#page=5)：Table 1 三列依次是全模态预训底座直接测（缺输入置零）、专用训练、冻结底座后按已知输入组合选训练好的 SSF；NYUDv2 仅 HHA 5.26/33.49/36.72、MFNet 仅 thermal 35.48/53.34/50.89。两行一胜一负，不支持未知坏通道检测、线上热切换或无条件替代专用训练，不改 Ch23。数字及处置通过；将 §4 引用定位到使用 SSF 的 §3.3 与 §4.2–4.3，避免将 §3.2 的方法对比读成 Table 1 按多种适配器测量。
- [COPRA v1 §3、§4 Tables 1–3](https://arxiv.org/pdf/2310.04353v1#page=7)：验证器返回的状态反馈不是模型自判。miniF2F 的 GPT-4 一次生成 26/244、COPRA 57/244（最多 60 次模型推理）、ReProver 54/244 均对；单次推理和成功证明耗时方向不同。**需明确 CompCert 76/118 对 98/118 的选择条件**：原 501 题中纳入 Proverbot 已解全部 98 题，另外只随机取 20 题，不是对原题集的结果。也不把 26→57 全归回退：Table 3 去回退→保留回退，miniF2F 56→57、CompCert 52→76。只留受控普通数学证明的状态/验证分工，不改 Ch79/80。
- [CoNLI v1 §§3–4 Tables 3–5](https://arxiv.org/pdf/2310.03951v1#page=7)：未判出不受来源支持的句子才触发实体补检。FactCC503 的 GPT-4 macro F1 0.858→0.876；QAGS-CNNDM 的 0.799 对 oracle 阈值 AlignScore-L 0.829。独立于检测表的改写表上，FactCC503 的 CoNLI-4 自评 88.27→96.22、ROUGE-L 28.84→28.36，原稿没有混作同一指标或独立事实验证；不改 Ch66。通过。
- [Thought Propagation v1 §4、Table 1/Fig. 5](https://arxiv.org/pdf/2310.03965v1#page=6)：只读 GPT-4 zero-shot 的 IO 与 TP，最优比例 .78/.88、可行比例同为 1.00。Fig. 5 该最短路径设置下二层比一层用 token 更多，边际增益较小；表中 TP 是作者报告的二层结果，不把它当单层成绩。生成的类比解是计划先验，不是预校验记忆或等预算证据，不改 Ch79。通过。
- [FFM v1 §5/Table 1、§6/Table 3/Figs. 3–5、App. G](https://arxiv.org/pdf/2310.04128v1#page=8)：完整/无衰减 0.399/0.333 正确，限 POPGym 平均；Fig. 3 计一个 PPO epoch 的前反向，作者对部分循环基线使用 Python loop 而非特化 CUDA kernel，不能当到同质量耗时或 LLM decode。固定 [旧仓树/README](https://github.com/proroklab/ffm/tree/b227e5be779e336cb4ab53d90d250960d31a743b)（提交时钟 2023-05-24）已有实现、消融入口和 benchmark 脚本，所见未找到对应结果表/图，不将这些旧入口当本窗新增。只留本窗 v1 的实测对照；Ch22 不变。将现稿的 §4/Table 1、§5/Figs. 3–5 分别改为 §5/Table 1、§6/Figs. 3–5/Table 3；建议一并保留 App. G 的基线执行边界。
- [Hard-Attention Encoder Languages v1 §2、Prop. 1/Thms. 1–2](https://arxiv.org/pdf/2310.03817v1#page=7)：首位向量的线性读出、固定 encoder、有限字母表；位置编码允许依赖位置和词长 `p(i,n)`。UHAT 平分时取最小索引的唯一赢家，AHAT 平均全部赢家。Prop. 1 排除文中构造的 approximate-majority 语言，不是所有 AC0。**需改 Theorem 1**：每个 FO(Mon) 句子定义的语言都能由某个 UHAT 接受；FO(Mon) 是这里给出的可接受 AC0 子类，不是只构造 FO(Mon) 的一个子集，也不是完整刻画 UHAT。Theorem 2 给出每个 LTL(C,+) 公式对应的 AHAT，不授任意计数上界或普通 causal softmax 结论。不改 Ch14。

**四处修订回读通过（Boyle，非本组作者）。** 实读 [日报 §4](../../10/README.md#4-证据与知识整合)：Missing Modalities 已指向 SSF 的 §3.3 与 §§4.2–4.3/Table 1；COPRA 已写明 CompCert 的 98 道已解题加 20 道随机题，以及 miniF2F 回退消融 56→57；Hard-Attention 已覆盖每个 FO(Mon) 句子定义的语言，未写成完整刻画；FFM 已改为 §5/Table 1、§6/Table 3/Figs. 3–5，并注明 App. G 的 Python loop 基线和单 PPO epoch 计时边界。本条仅关闭上述四处改稿核对，不签整日。

## 两条日源实稿与四个具名排除的终次局部回执

Boyle 复核 [日报新增两行与正文](../../10/README.md#4-证据与知识整合)及 [DISCOVERY 的末次具名切片](DISCOVERY.md#续查候选代表排除及最后可取的源)。我曾写前轮工程事件索引与 03971 初筛，不把这些旧笔记算作非作者产物；此处复核的是另一作者新写入的采用命题、HF 窄证及排除增量，重新核了原事件、实际源码和确版。

- **Qwen 通过。** [10-09 07Z 事件原件](https://data.gharchive.org/2023-10-09-7.json.gz)中 `32409167393` 是公开的 QwenLM/Qwen 主支 PushEvent，07:00:04Z，head 为 [cbfaada8](https://github.com/QwenLM/Qwen/commit/cbfaada8deed6377edc7ae45ca3b8cb69a6ee4d7)。提交实含词表文档、BPE 脚本和示例；默认新普通词 ID 151851，在 208 个保留控制 ID 后，不是强制适用所有扩词分支。HF 六仓原回包按 Qwen-7B、7B-Chat、14B、14B-Chat、VL、VL-Chat 排列为 30/36/30/34/33/(50+8)，合计 221；北京时间 10-09 窗内 Git 时钟 14 条，8 tokenizer、6 README，两个 VL 仓均无该时钟命中。7B-Chat 的 [4f49d062](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/4f49d06278b0c858e80a62833124730d25ba4953.diff) 确将起点从基础表长度改定到 151643 并检查附加词条/ID；[de5bfb78](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/de5bfb782c802c048f75dcbf8af171a2ccacae24) 改用纯字符串集合判断。HF Git 时钟、两个空 CDX 都不证明当时公开；只用 GitHub 公开示例定日。未实跑，不证明权重扩容、训练收益、全家族兼容或 CUDA allocator 清理等于请求 KV 协议，保「仅报告」。
- **PaddleNLP 通过。** GH Archive 原条目的 `public=true`、`closed/merged=true`、目标 `develop` 与固定合并件对应：[03Z](https://data.gharchive.org/2023-10-09-3.json.gz) `32406151659`（03:11:33Z，[#7138 合并件](https://github.com/PaddlePaddle/PaddleNLP/commit/16353f41724766fda020a65dda362eab53ef0311)）；[06Z](https://data.gharchive.org/2023-10-09-6.json.gz) `32408378518`（06:16:48Z，[#7109 合并件](https://github.com/PaddlePaddle/PaddleNLP/commit/0ba34f68f48f588c6a7919d236ebaa4f29e158ef)）；[11Z](https://data.gharchive.org/2023-10-09-11.json.gz) `32415437519`（11:05:44Z，[#7088 合并件](https://github.com/PaddlePaddle/PaddleNLP/commit/674587652f6305e576e79186756453a22a0a69b5)）。#7138 继续用原量化权重/scale，加未融合 LoRA 残差；非并行与列分片类拒绝 `llm.int8`，量化多片时关闭 `merge_tensor_parallel` 保存选项，行切分基座及 LoRA 低秩中间量各有跨片归并。#7109 是外载 ChatGLM 缓存的前缀 mask 与特定 offset 分支（有缓存且多 token 编码时源码设 128，并非任意前缀自适应）；#7088 是 GPT 各层 cache 回传及构造因果 mask 时计入过去长度。#7089 实合到 `refactor-training-loop`，#7168 仅启用 AutoEngine 开关。三项各是静态兼容性变化，不是框架稳定版、ERNIE 发布、跨模型 KV 互用、实跑回归或吞吐证明，保「仅报告」。
- **四个排除维持。** [03971 v1 Table IV](https://arxiv.org/pdf/2310.03971v1#page=7) 在同 Raspberry Pi 4B 的 MobileBERT 32→8 bit 确为 0.61→0.38 s/sample、.685→.684；不能混入 BERT-large 跨模型脚印，也不能拿标成 kW 的 Power 栏当累计能量。单任务的既有后端使用不构成新机制；DISCOVERY 的表链接可从 PDF 第 6 页直指第 7 页，数字和排除不需改。[04039 v1 §§2.2–3](https://arxiv.org/pdf/2310.04039v1#page=5) 是既有模型在改题下的诊断；简化变体连题面难度都变，五次回答的汇总不能隔离归因。[04395 v1](https://arxiv.org/pdf/2310.04395v1) 是给定模拟器的摊销贝叶斯推断，并非基础模型推理路径证据。[04047 v1 Table 2/§5.2](https://arxiv.org/pdf/2310.04047v1#page=8) 的普通 OpenMP 结果限 NAS/Rodinia 应用；NAS 的 GPT-4 平均列 3.4%，相邻叙述给 2.6%，不取其一迁移到模型 kernel 或 Serving。

本条仅关闭两条新增实际稿和四个具名排除复核，未重签旧证据、来源覆盖、Books 或整日。
