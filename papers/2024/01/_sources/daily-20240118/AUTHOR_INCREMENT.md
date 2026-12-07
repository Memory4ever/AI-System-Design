# 2024-01-18 Daily｜第二轮主题补查

只处理北京时间 2024-01-17。原档、首批和 3 条初判排除见 [DISCOVERY](DISCOVERY.md)；本文件保留具名筛选与受影响位置。实际 17 项准入见[非作者回执](INDEPENDENT_ADMISSION_SECOND.md)，完成的确版证据与 Books 判断见[正文](../../18/README.md#4-证据与知识整合)。

## 主题入口与已读边界

在相同 1,426 条 CS 样档上，按清单内 12 类（CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA）筛主题标题。用 serving、offload、kernel、页映射、碎片、分布式训练；上下文、RoPE、压缩 embedding、PEFT、蒸馏、MoE；视觉自回归、跨模态、动作/状态；检索、缓存复用、工具路由、数据污染分入口。第一轮宽标题信号分别为推理 9/1/1、模型训练 120/3/73、多模态 15/0/10、检索与 Agent 8/0/3（New/Cross/Replace，各组重叠且有异义词）。只看题摘能够影响项目设计的具名项，进一步限题而非将这些数字作为正文待办。具名 cs.SE N473 是代码评价触发，并不全扫 SE。与安全相关材料只作防御度量层面的判断，不采用攻击、复现或绕过过程。

## 新稿提案

| 榜号 / 原件 | 全题摘后拟核的增量及反证 |
| --- | --- |
| N577 [GMLake v1](https://arxiv.org/abs/2401.08156v1) | 拟深入：张量常规拆分式缓存分配器的碎片代价与物理显存量不同；虚拟地址连续映射多段离散物理块，允许复用剩余显存。区分 PG/PTE 粒度、映射成本、峰值、碎片率与重复 workload 稳态；以真正可比的 PyTorch/训练配置决定适用边界。 |
| N732 [AIM v1](https://arxiv.org/abs/2401.08541v1) | 拟标准：图像 patch 的自回归损失作视觉表征预训练，检查数据/容量扩展与冻结骨干下游指标是否同向；不能把分类分数当图像生成质量或通用 scaling law。[Apple 论文页](https://machinelearning.apple.com/research/autoregressive-image-models)标 2024 年 2 月，不替代本窗原榜。 |
| N104 [Entropy-ABF v1](https://arxiv.org/abs/2401.07004v1) | 拟标准：区别改 RoPE 基频与按注意力熵缩放 logits，核两者消融及少量长样本的长度/预算。和 N78 的位置跨度增广、N423 的输入信息压缩分别归因；不把 100 个样本当无长训练信号或任意长泛化。 |
| N18 [RL RAG v1](https://arxiv.org/abs/2401.06800v1) | 拟标准：固定 retriever/LLM，外挂策略在当前问题重新检索或复用先前 context 二选一；本窗只看 FAQ 多轮条件下的质量/成本控制，需核固定含/不含重检和相似度门的对照，旧 context 错用是反证。 |
| N61 [InRanker v1](https://arxiv.org/abs/2401.06910v1) | 拟标准：现有查询软标签与生成查询软标签分两段蒸馏，让可承担的 ranker 预算变化；核 zero-shot 域外数据与同尺寸对照，不能把参数倍数当检索链路墙钟。 |
| N63 [DocFinQA v1](https://arxiv.org/abs/2401.06915v1) | 拟标准：重用题目但将已裁剪证据恢复为整份文档，改变证据定位与完整性负担；只看检索式与直接长窗的失效边界和公平条件。不是新金融模型或投资结论。 |
| N75 [DETOXIGEN v1](https://arxiv.org/abs/2401.06947v1) | 拟标准，限定安全防御评价：将防御质量与生成质量、额外权重与推理代价分别量化；只报告合法防御协议和有限语料效果，不采有害内容生成流程。 |
| N354 [MAPLE v1](https://arxiv.org/abs/2401.07598v1) | 拟标准：同任务比较量化档与 LoRA rank 对低/高资源语言的方向差异，检验跨语言回归边界；不把合成指令数据变成通用多语配方。 |
| N634 [DAPT v1](https://arxiv.org/abs/2401.08295v1) | 拟标准：持续学习中新模块怎么承接旧模块与推理时如何选模块是两个决策，作者联动评估遗忘与知识迁移；核未见任务对照以及是否依赖外部已知任务切分。 |

具名代表性排除：N459 [Chronicles of RAG](https://arxiv.org/abs/2401.07883v1) 当前只见葡语单本书条件下采配方调参，需配平检索、chunk 和生成预算且能推翻明确已有选择才重开；N453 是上下文综述，相关不等于新实验；Cross #754/#828 是特定医学影像课题题域，不为匹配预训练名称扩入项目。Cross #835 [ViT attention significance](https://arxiv.org/abs/2401.08169v1) 已读题摘，统计显著性不能证明模型依赖对象；暂不因防御诊断词收整项，若实证发现可独立迁移到基础视觉模型的解释机制再定点核相关作者条件。原榜中的 N353 [E3x v1](https://arxiv.org/abs/2401.07595v1) 与 DeepMind 目录是同一等变软件，描述一般三维几何层的实现，不见此次发布改变当前模型主线的具体质效边界，题域排除不靠机构名。

## 替换稿：先看受影响位置

同日真实 Replace 榜与版本史配对；从两版抽取正文、节名、表行和图题差分以定位实际原件，只在受影响处做人读；文本一致不独立证明外部代码、图数据或图像对象逐字节相同。以下是待非作者校准的提案。

| 榜号 / 成对确版 | 差分及拟处置 |
| --- | --- |
| R1035 [DDLM v1](https://arxiv.org/html/2305.10818v1) → [v2 §4](https://arxiv.org/html/2305.10818v2#S4) | 实质修订：v1 已有 DDLM 耐心值早停；v2 扩到 DDLM/SSD/Plaid 的多判据与收敛对照。只核新增比较和局部质量/步数代价，不把 v1 扩散或早停机制重计。 |
| R1109 [QuIP v1](https://arxiv.org/html/2307.13304v1#S6) → [v2 表 1](https://arxiv.org/html/2307.13304v2#S6.T1) | 实质修订：增加 Llama 2 70B 的 OPTQ/QuIP 横向对照（2-bit Wiki/C4 PPL 123.908/70.541 对 6.326/8.937），对照 OPT 结果原已存在；补图展示不相干处理前后权重/Hessian 特征方向。只核新模型的量化质量边界，不写发明新算法或端到端提速。 |
| R1315 [Outlier activations v2](https://arxiv.org/html/2312.09211v2#S4.T1) → [v3 表 1](https://arxiv.org/html/2312.09211v3#S4.T1) | 重要修订：补 FP16 行（GLUE 与 SQuAD），INT8 Untreated Outliers 的 STSB 80.5→80.9、CoLA 47.0→43.5；QNLI 两版均 86.4。需核表注、指标与处理方法行不变。只能更正对照，不臆断重新训练或方法实现升级。 |
| R1399 [Lightning Attention-2 v1](https://arxiv.org/html/2401.04658v1#alg1) → [v2 Algorithms 1–2](https://arxiv.org/html/2401.04658v2#alg2) | 重要纠错：组合项 `λ^(B−1)Λ_old⁻¹=λ^BΛ_new⁻¹`，没有净变化；实际修改裸 Λ 的跨块输出、跨块 dQ、反向状态更新，且块内 dV 改为 `[(QKᵀ)⊙M]ᵀdO`。只认发布公式更正，不推实现、性能或重跑。 |
| R1353 [MosaicBERT v1](https://arxiv.org/html/2312.17482v1) → [v2 附录 A](https://arxiv.org/html/2312.17482v2#A1.T1) / [B](https://arxiv.org/html/2312.17482v2#A2.T2) | 已排除为重要修订：v1 Tables S2/S3 已有主要预训/微调超参，v2 Tables S1/S2 保主值，增加逐任务 1–5 个 seed 的披露；Pareto 图复用旧数据。不证明改过训练或 benchmark。只在取得新增的实质对照或配置变化原证后重开。 |
| R1037、R1382、R1383、R1402 | 具名排除初判：[ToolkenGPT v3→v4](https://arxiv.org/html/2305.11554v4)、[Visual Experts v1→v2](https://arxiv.org/html/2401.03105v2)、[3DMIT v1→v2](https://arxiv.org/html/2401.03201v2)、[Reasoning Step Length v1→v2](https://arxiv.org/html/2401.04925v2)的可抽取正文、表行、图题和节名成对相同；不重收已有贡献。R1382/R1383 不修改既有候选日期。若非作者发现内容或发布兼容性信号，只重开受影响部分。 |

其它 Replace 还在相关词族下定点筛选，不从这些差分推出 572 份正文已处理。

## 替换补查：来源偏置与代表性排除

- **R1238 已准入：** [Neural retrievers source bias v1](https://arxiv.org/html/2310.20501v1) → [v2 §5](https://arxiv.org/html/2310.20501v2#S5)。[版本史](https://arxiv.org/abs/2310.20501)所见 v2 提交 01-14 14:41:06Z，01-17 原榜 Replace #1238 给公开日。v1 已有来源偏置与重排；v2 追加同查询配对训练以及 ANCE/BERM 的 Fig. 10–11，来源相对差可跨零，不等无偏真值。已分清 TF-IDF 的 NQ320K NDCG@1：表 2 单一来源人写/合成分别 10.2→12.2、8.1→9.4；表 3 混合来源则 5.0→7.1、4.1→3.4，保留数值修订但不推改因。
- **具名排除拟核：** R952 Castling-ViT [v3→v4](https://arxiv.org/html/2211.10526v4) 和 R1069 ShiftAddViT [v3→v4](https://arxiv.org/html/2306.06446v4) 所取成对正文字段、表行和图题一致。R1274 [端侧个性化 v2→v3](https://arxiv.org/html/2311.12275v3) 唯一抽取差异是摘要前误植数字移除。R1330 [T-Eval v2→v3](https://arxiv.org/html/2312.14033v3#S3.SS1)只在原结果加说明：未注明时公开模型用 chat/instruct 版；这是评价身份披露，不改模型行、得分、最大 20 步或机制，若独立认为足以改比较身份，只重开这一条。R1358 [ToolEyes v1→v2](https://arxiv.org/html/2401.00741v2)所读对应表是同样统计值，改表注与分段；R1373 [LLaVA-Phi v1→v2](https://arxiv.org/html/2401.02330v2)所取字段一致。R1408 [TrustLLM v1→v2](https://arxiv.org/html/2401.05561v2)去引文编号后的表值/图题一致，355 个段落中只定位一段相关工作增句（20 词、无删改），无可见配置、检测分母或防御结果改变。

## Cross 主题边界补核

本轮只在 107 张 Cross 标题里按基础模型、分布式训练/内存、表示/评估和推理 / 检索等近义入口抓线索；较宽检索有 19 个信号，包含明确题域外的科学应用、综述、非模型 Agent 和图像方向。重点读 C763/C781/C816/C817/C835/C837 的题摘。C763 是给定 DAG 的社会科学因果估计而非训练 DAG；C781 汇总理论非本窗新证明；C816 遥感多传感检索未见脱离任务的实验边界；C837 是特定空口联邦相位噪声的聚合条件，无法借局部梯度传输结论泛化数据中心训练。其余题域明显且无纠错信号，不拉全文。

- **C817 拟标准：** [Optimal Data Splitting v1](https://arxiv.org/html/2401.07809v1) §1.2–3 与 §2/5，局部 Hessian 接近、目标光滑强凸及中央节点多承担内层迭代时，均分数据未必使全程时间最小；有限理论可以改变按通信/算力比选择中心与边缘样本份额的解释，不是 LLM 或通用 NCCL 实测。主类 math.OC；v1 01-15 16:30:12Z 提交；MLK 合并公告和 [arXiv 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.07809) 01-17 05:32:38Z 合在北京 01-17，实际 CS Cross #817 05:19:41Z。
- **C835 改判提案，须独立核窄边界：** [ViT attention significance v1](https://arxiv.org/html/2401.08169v1#S2) §2 的可迁移增量是对同一图像看过 attention 再选区域的选择偏差做条件检验；零假设仅是区域内外均值相同，假设高斯噪声且协方差已知或外部估计，近似网格需正则条件。建议只取这份统计解释边界与合成对照，不取医疗任务/诊断结论，不写成因果归因或校验了注意力决策。主类 stat.ML；v1 01-16 07:18:47Z 提交，[arXiv 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.08169) 01-17 05:41:12Z，实际 CS Cross #835。名义最早边界 01-17 01:00Z；归窗不是由临床使用或期刊发表倒推。

两条的图书候选定位分别为 Ch36 的异构执行分账与 Ch14 的 attention 解释边界，只是审阅路由，不预填正文或 Books 决定。

## 训练通信邻义与早稿

在同一原榜限定注册的 12 个 CS 分类，以 `model-parallel`、`GPU memory/allocator`、`pipeline parallel`、`distributed optimization`、`speculat*`、`LLM inference/efficiency`、`mixture-of-experts` 的邻义标题补查。重点重看 N422/N541 题摘；已处置的 N78/N443/N577/N665 和 C817 不重复评分。N541 是既有 LLM/多模态效率策略的综述，题摘没有新控制或反例。

- **N422，具名重复排除：** [01-17 原榜 #422、arXiv v1](https://arxiv.org/html/2401.07788v1)的阶段间激活和梯度压缩有实质意义，但[俄文期刊原件](https://sciencejournals.ru/view-article/?a=DANMIUp2360156Rudakov&j=danmiup&n=2&v=514&y=2023)已有正反向被压缩的联合对照、误差反馈与 GPT-2/Wikitext 表 5；对应 PPL 21.01/22.38/26.28/33.32/74.51/2990.16 同序同值。作者 [2023-11-23 同题会议演讲](https://www.youtube.com/watch?v=uWkV8k4A1TQ)和[共同作者履历](https://anbeznosikov.github.io/assets/files/CV.pdf#page=2)的俄文 2023 年 12 月发表记录是更早公开线索；[英译 Springer](https://link.springer.com/article/10.1134/S1064562423701314)的 2024-03-25 网络日是另一事件。当前可核的差分未见支撑本窗重要修订，不建立前窗日报或调整其它候选。
### C817 已独立校准并隔离

- **原榜事实：** [20240117051941 的 CS Cross #817 原榜](https://web.archive.org/web/20240117051941id_/https://arxiv.org/list/cs/new#item817)已明确挂 [俄文期刊文章入口](https://journals.rcsi.science/2686-9543/article/view/247131)，同四作者。该链接只是同源线索，不能凭此断定俄文正文何时可读。保留原榜 2024-01-17 的 arXiv 公告日期，不改成提交日或俄文卷期。
- **正文实际比较：** [俄文期刊全文，DOI 10.31857/S2686954323601665](https://sciencejournals.ru/view-article/?a=DANMIUp2360166Medyakov&j=danmiup&n=2&v=514&y=2023)与 [arXiv v1 §§1–3、5](https://arxiv.org/html/2401.07809v1#S5)的采用点相同。两版均在光滑强凸 ERM、局部 Hessian 差受限时建模；中心额外求每轮局部 argmin，要同通信轮数和同步最慢 worker 的耗时一起计入，均分不一定最快。两个 Hessian 相似度缩放及分段极值办法均已有。§5.1 都是 LIBSVM ridge 回归、单 CPU 模拟 21 节点、中心本地时间设 1、其余采 3–7；高通信近似接近数值搜索，低通信表达式只得较粗近似。§5.2 高通信噪声也是模拟，不是 NCCL 或 LLM 实测。不把版位、算法编号或语言变化当新对照。
- **日期权限与处置：** 俄文卷 514 期 2 署 2023；收稿 2023-09-02、接受 2023-10-15 均非公开日期。共同作者履历列 2023 年 12 月，不能补具体日；俄文 DOI 的 Crossref 查询 404。英译 [Springer 页](https://link.springer.com/article/10.1134/S1064562423701600)上线为 2024-03-25；英译 DOI 另有 2023-12 的月级印刷字段，两者均不是俄文正文公开日。主协调者按非作者身份实读俄文原件后确认同核心，未证本窗首公开。此项为本窗终态隔离，不纳正式候选、Books 或无遗漏判断，不影响其它项。仅在获得能判定首公开归属的原版日期凭据或能证明 01-17 重要增量的具名新段时定点重开。
