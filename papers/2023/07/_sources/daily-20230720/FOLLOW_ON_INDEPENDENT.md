# 2023-07-20：后批独立证据复核与 GAtt 实际 POST

复核者：当前接力对话，非 07-20 报告作者、非 Ch29 写入者。对照 [作者当前稿](../../20/README.md#4-证据与知识整合)，只核 9 个具名 New、5 个具名 Replace 和 Ch29 的一段实际写后；全日来源与排除的独立验收待作者交接，不签日报 §6。

## 日期与归属

实际读 `/tmp/asd-0720-primary.mZyyvE` 原榜：CS `20230719003750`、`20230719021201` 两捕获的 549 个有序 ID 和位置一致（SHA-256 `55cefe083c42901199a4a015c3b089ac70fa770dcdd08c1332744c40d3dbeaca`），较早 `20230719000246` 的旧榜不含这 14 项。上列当窗均为北京时间 2023-07-19；公开归属使用 CS 原榜而非 v1/v2 的投稿秒。stat Cross #21/#25 分别与 CS New #65/#126 同家族，不增加计数。各项相应旧版由原版版本史与实际旧稿确认，只因差额需要才读旧稿。所知正式会议晚归档不改变原榜日；唯一新增的具名早稿挡项是 #20（下述同标题作者源及正式稿）。未重扫宽榜或复核机构来源。

## 九个 New

| CS 位 / 判定 | 最小证据与作者修订点 |
| --- | --- |
| #20 [UPSCALE v1](https://arxiv.org/pdf/2307.08771v1)；**机制成立，首次正文日期暂缓** | §3–4 和 Table 1 支持通过导出时重排减少多分支独立剪枝的复制，并不保证零复制；MobileNet V3 Large/L1 在 1% 的 1.80 对 1.77 ms 是原表反侧。实际取回 [Apple 06-12 10:02:43Z](https://web.archive.org/web/20230612100243id_/https://machinelearning.apple.com/research/unconstrained-channel-pruning) 与 [06-20 08:12:53Z](https://web.archive.org/web/20230620081253id_/https://machinelearning.apple.com/research/unconstrained-channel-pruning) 的原页面，均为同作者同题名、旧名 UCPE，已披露通道重排和相同 ImageNet 主要收益，页面无论文全文入口。另取 [PMLR 同稿](https://proceedings.mlr.press/v202/wan23a.html)、29 页正式 PDF 及 [07-03 出版源路径](https://github.com/mlresearch/v202/blob/2b93c4af27abbb7dd9406219ca3b815ecb3243c7/_posts/2023-07-03-wan23a.md)，正式 PDF 和 arXiv v1 同有上述实测对照，`citation_publication_date=2023/07/03`。正式页/CDX 前窗无保存，OpenReview API 403。机制早公开已证，现有材料仍不能把摘要或元日期当全文首发时钟；按 #97 同口径隔离正表，待可裁日期的公开全文或独立新增证据，不因会期较晚改判。 |
| #65 [Latent NAR v1](https://arxiv.org/pdf/2307.08874v1#page=8)；**可保留，5 分** | Bellman–Ford 是内部状态诊断，不能代 CLRS-30 外推。Table 2 在比训练图大 4 倍的测试、5 次运行中：软聚合 15/30、合用 11/30 是高于基线的任务数；基线的 11/30 是自己最好，分母相同但谓词不同，不能互换。[KLR workshop 名单](https://klr-icml2023.github.io/papers.html)有题名与作者、无能定位窗前全文的该条链接；[后续 PMLR 231](https://proceedings.mlr.press/v231/mirjanic24a.html)非此 v1。 |
| #126 [Online Multicalibration v1](https://arxiv.org/html/2307.08999v1#S1.SS1)；**可保留，7 分** | Theorems 1.1/1.2 和 Cor. 3.1/3.2、4.1/4.2 的效率相对在线回归 oracle、给定函数类和损失；有界线性类的多校准误差速率与 omniprediction 速率不能互换。Thm. 1.3 是期望意义下针对更强 swap 目标的障碍；1.4 的一般目标上界另限有限布尔比较器族及有界 bi-monotone 损失。存在算法、oracle 的调用数与校准/保障个体决策是三件事。 |
| #195 [TypeGen v1](https://arxiv.org/html/2307.09163v1#S3)；**可保留，5 分** | §§III–V 确是 TDG 切片、候选提示及由少量人工注解自动构造例提示；不是人工写全推理，也不是把生成当静态检查。表 IV 全集 Top-1 Exact Match 87.3，表 VII 是另一组 Top-5 自身消融 87.5/70.8/84.9（完整/去切片/去链式提示）；表 IV 的全集 Top-5 91.7 不能代替表 VII 的完整行。官方 [ASE 2023 条目](https://conf.researchr.org/details/ase-2023/ase-2023-papers/12/Generative-Type-Inference-for-Python)指向同预印本，不作窗前独立全文。 |
| #196 [TrustDD v1](https://arxiv.org/html/2307.09165v1#S5)；**可保留，6 分** | Table 3 是 DSA+IPC=10：CIFAR10/高斯噪声 FPR95 68.62/69.59/28.70（基线/实际 OOD/代理）；CIFAR100/Places365 89.02 对 87.28 是代理相对实际 OOD 反退。Table 4 才换 TESLA。只取正常 OOD 评价，不采真实开放域覆盖或净训练费用。 |
| #220 [SDS-CLIP v1](https://arxiv.org/html/2307.09233v1#S6)；**可保留，6 分** | Table 2 ViT-B/32 的 `Only COCO FT` 对 SDS：VG-Relation .50→.53、COCO-Order .37→.36；Winoground Table 1 是另一协议。可写生成教师改变若干关系绑定指标，不能泛化为通用词序推理或推理额外调用教师。 |
| #273 [MOCA v1](https://arxiv.org/html/2307.09361v1#S3)；**可保留，6 分，建议仅报告** | 表 1 固定 ViT-B/16、8 A100/总 batch 2048、decoder 深度 2：9.00→8.15 分钟/epoch、30.4→23.0 GB。表 3 的 71.8→74.4 是 partial 单/双 mask k-NN，其费升至 10.35 分钟与 39.5 GB，不能与表 1 拼成同一质量点。Ch23 已有训练期在线表与部署 codec 分责，本稿保规模受限的视觉训练对照即可；后续 [TMLR 原稿](https://openreview.net/pdf?id=OdDsCaacZ0)不替 v1。 |
| #305 [Conditional Slot Attention v1](https://arxiv.org/html/2307.09437v1#S4)；**可保留，6 分** | Table 1 的 COCO ARI：DINOSAUR 28.40、CoSA-cosine 35.55、CoSA-Euclidean 27.04，表内是同套 DINO ViT-S/16 特征口径。支持初始化几何选择改变读出，不支持词典键就是人类类别；成员分配和对象数量仍需评价。 |
| #311 [POE v1](https://arxiv.org/pdf/2307.09455v1#page=6)；**可保留，6 分** | Table 3 的 CLINC（表题印作 CLINIC）对照是固定 RoBERTa 下的远近两测试列。第一组 `MCL+Maha` FPR 11.24 小于 `POE+Maha` 12.33，另一组则 13.91 大于 12.08；不把训练代理写成自然漂移或生产拒判保证。与 #196 图像数据蒸馏不同家族。 |

## 五个 Replace

| CS 位 / 判定 | 确版增量与修订要求 |
| --- | --- |
| #387 [2207.02159v4](https://arxiv.org/pdf/2207.02159v4#page=8)；**不以 Fig. 4 收重要修订** | [v3 p.8](https://arxiv.org/pdf/2207.02159v3#page=8) 已有同号 Fig. 4、同图注、同四个零样本模型、单模态边栏和双模态比较；v3 p.9 与 v4 p.8 的 `MultiModal Perturbations` 甚至给同一 MSRVTT/FIT(ZS) `γr` 1.00、0.98、0.89。`γr` 是由 R@5 得到的相对保留口径，不是 R@5 百分点。v4 图的绘制/提取有变化，不能据此立新实验；真正新增可定位于附录 [Fig. 21](https://arxiv.org/pdf/2207.02159v4#page=30) 按食谱着色的定性 t-SNE，v3 已有其余嵌入图；未见新的受控结果改变拟采用的联合扰动结论。建议移出本日重要修订正表，仅在发现账保此差额，不重收历史 Fig. 4。 |
| #437 [2303.00046v2](https://arxiv.org/html/2303.00046v2#S8)；**修订可保留，限量** | [v1](https://arxiv.org/html/2303.00046v1) §§3–4 已命名并实现 1-LI、讨论 effective robustness，也已涵盖 CLIP/KITTI 与 ImageNet-R/C。v2 的主要增量是 Figure 1 更直接的同一模型比较呈现，以及附录 Fig. 10/13 按损坏类型拆开的对照。只保增补切片及原任务/新任务分责；改掉正文“新增有命名 1-LI”的暗示，不能把旧方法、旧默认平均当今次新发现。 |
| #477 [2305.12421v2](https://arxiv.org/html/2305.12421v2#S5)；**修订可保留** | v1 已有人工与自动裁判。v2 表 4 的图注左右顺序倒置，列标配合表 6 的词匹配 56.1/57.9 可交叉确认：NQ 人评 FiD 68.4 高于 ChatGPT-3.5 的 64.3，词匹配方向相反。v2 表 5 的 NQ-BingChat 69.5 是逐例裁判准确率，不是表 6 的生成器得分；表 7 新提示策略比较也是不同层的实证，不能与表 5 散取相同基线。 |
| #480 [2305.14279v2](https://arxiv.org/html/2305.14279v2#A1)；**修订可保留** | v1 §3、App. A.2/Fig. 5 对原四款 GPT-3 **明确报告未见明显线性关系**，不是省略相关性；v2 §3、App. A.4/Fig. 5 在更新模型和测点之后报告算术上的明显关联。Fig. 4 的 GPT-4/davinci-001 增补与算术关联是两项证据；建议正文写成受测范围内的改判，不推广到 GeoQuery、所有模型或对解码自一致性投票的证明。 |
| #491 [2306.06849v2](https://arxiv.org/pdf/2306.06849v2#page=13)；**修订可保留，但不签全域 LRSA 证明** | 核 v1/v2 主表 1–6 的数据行完全相同；v2 才收进 App. A–D、Table 7。App. A Eqs. (16)–(17) 是带正 `epsilon` 和有限可学习尺度的 LayerNorm 无穷范数导数界；App. B 式 (18) 分母同时含 `||Q||F` 和输入范数，式 (20) 后对 `x_k` 展开仅列分子和输入范数的项，**未交代随输入变化的 `Q` 范数项**，也未给零范数/统一正下界的处理。只能写新增推导及其前提和未闭点，不签任意输入或端到端 Lipschitz/校准保证。App. C 可选 GP 头说明与 App. D 的配置可保留，均不重收视觉实验。 |

## Ch29 GAtt 实际写后：通过

按 [独立 PRE](GATT_PRE_INDEPENDENT.md) 实际读回 [Ch29 第 1054 行](../../../../../books/part-04-training-system/29-sft.md#context-distillation把可逆-prompt-行为迁移进权重)及其两侧：前段仍是同已访问 prefix 的 soft 全词表目标，后段仍是特权示范的 KL 与相容性偏置；新增一段只作为 hard SFT 分支。`SF-2023-ARXIV-2307-09288` 标记唯一，确版链接正确。实际 SHA-256 `9d417c3f4ba41587e41d0fad4915306356ae47ae0af08c43708099dd46b78036`；剔除唯一新增段及其尾部空行后，整章还原为写前 `60c134d989ef40c2610b07e7568824072eaf5a190c94629d3c8d6baa7b66869c`，确认邻接与其余正文未改变。

新增段明确了“有重复指令的生成者、首轮保留的学生、保留历史但只给末轮直接硬监督”。“示范的真实 token”在上下文中是前句模型生成的已采样目标，不是人工事实标签。Table 30 的人设/爱好、至多 20 轮、总长小于 4048 tokens 与实际段落一致；没有将其拓展为中途换指令、权限保障或推理 kernel。达 PRE 边界，允许作者在日报记录该段整合；不签 07-20 日级完成。
