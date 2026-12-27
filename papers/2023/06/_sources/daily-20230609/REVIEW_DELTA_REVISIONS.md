# 2023-06-09 Daily：新增深入项及六条 Replace 独立复核

复核者：当前独立复核会话，非 [日报](../../09/README.md)、[TOPICS](TOPICS.md#已读原件可交独核) 或 [REVISIONS](REVISIONS.md#有实质差额提请独核) 作者。仅复核 New #158/#285、对应的 Books 缺口及下列六条 Replace。不重审[原六项回执](INDEPENDENT_REVIEW.md)、不接 #552 图级修订，不签整日或其他来源覆盖。未运行代码或复现实验，未写 Books。

## 同期归属

回读北京 2023-06-08（UTC `[2023-06-07T16:00:00Z, 2023-06-08T16:00:00Z)`）两份 arXiv cs/new 公告：[2023-06-08 01:03:42Z](https://web.archive.org/web/20230608010342id_/https://arxiv.org/list/cs/new) 与 [15:25:13Z](https://web.archive.org/web/20230608152513id_/https://arxiv.org/list/cs/new)。两份页题均为 Thu 8 Jun 2023，New #1–333、Cross #334–372、Replace #373–598；八个原始 item 位置与家族 ID 一致。归属凭当期公告；下列投稿时间仅用于绑定确版，不作为公开日期，也不据此移动候选。PTQD v3 单独核到 [Fri 9 Jun UTC 原榜](https://web.archive.org/web/20230609003346id_/https://arxiv.org/list/cs/new) 的 Replace #574，本窗不用 v3。

## A. 两项 7 分

- **New #158，保留 2+2+3=7；表述修正后可用。** [2306.04272v1 版本史](https://arxiv.org/abs/2306.04272v1)为 06-07 09:13:56Z；同题同作者 [ICML 论文](https://proceedings.mlr.press/v202/zhang23an.html)所属 [PMLR 卷](https://proceedings.mlr.press/v202/)标 07-03 发布，不提前本窗。[§3.2](https://arxiv.org/html/2306.04272v1#S3.SS2) Thm 3.1 是指定谱目标与归一化图文共现矩阵的低秩非对称分解关系；[§4.1](https://arxiv.org/html/2306.04272v1#S4.SS1) Thm 4.1、Eqs. 13–14 才把共享文字条件诱导出的图像–图像正例质量写进等价单模态目标。其理论采样与 [§5.1–5.2、Table 2、附录 A.2](https://arxiv.org/html/2306.04272v1#S5) 的做法不同：实作在冻结 CLIP **图像特征**中找 batch 内近邻，与旧正对混合。表题并列 ViT-B/100 epoch，但方法段及 A.2 明列 CLIP 教师 ViT-B、ImageNet 上训练 100 epoch 的 SimCLR 学生为 ResNet-50；不能写成 ViT-B 学生。Table 2 线性探针对照 61.2→67.4（加新正对），仅移除疑似假正对是 61.8；不能把两种干预视为等价，也不能把收益净归为语言语义或扩到任意 InfoNCE、真实标签与所有消费者。
- **New #285，保留 2+2+3=7；限定到非专域设置。** [2306.04539v1 版本史](https://arxiv.org/abs/2306.04539v1)为 06-07 15:44:53Z，2024 版不代读。定点查到同题 ICLR 2024 成稿，未发现可把该确版提前的公开件。[§2.1](https://arxiv.org/html/2306.04539v1#S2) 从同一有限离散联合分布得到两份各带目标标签的单模态数据，以及一份有模态配对但无目标标签的数据；三份两两边际不足以唯一识别三元联合。§3.1 的两条下界分开：条件共享依赖，及基于最优单模态预测分歧、扣除独有信息的界；§3.2 的可算上界有松化。Table 2 的 agreement XOR 有协同但无分歧，`Y=X1` 例可有分歧而无协同，不能以实训分类器的原始分歧代签。§4.1 Table 1 ENRICO：共享/分歧下界分别 .01/−.55，上界 2.09，.34 是离散化后以完整联合估出的对照值，不是负协同或人口真值。§4.3 Table 4：UR-FUNNY 80.0±.7→80.7±.5，10 次、表中标 p<.05；Cartoon 38.6→39.3 未标显著。训练收益不证明区间能预测收益大小，也不授权无配对方案。

## B. Books 差额

[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 有两处不同的长期缺口；只建议以下两个短补充，不把深入层全部搬入书，不代替实际写前确认或写后回读。

- **#158 放在「对齐不是把向量拉近这么简单」的图文 InfoNCE 例后、配对文字条件 KL 段前。** 相邻段已经解释温度、负例人口、caption 粒度与配对可读性；后面的 caption 层级段把既有图像关系传向文字。未覆盖的反向机制是：另一模态不必成为学生的输入或输出目标，也能改变**同模态哪些样本被当成正例**。仅提共享文字在谱构造中诱导候选与冻结 CLIP 近邻近似的区别。应保纯图像增强为回退、分验近邻标签噪声与目标消费者，并计教师预训、编码及近邻搜索；不另搬矩阵推导或把 6.2 点写成语言的净贡献。
- **#285 放在融合部分 DMIL 的两段之后、「Full-duplex 输入让 Fusion 变成在线状态路由」之前。** 现有 DMIL 段已经说明模型支路、gate 与“只在联合时答对”不是协同真值；未交代**哪种观测合同只能辨识区间**。补“保留两份单模态标签来源和同人口的未标配对；分歧既可来自独有信息，协同也可在预测一致时存在；需要点估计或区间过宽时补有标签的配对和独立联合验收”。不搬求解器、专域应用或掩码训练配方；对齐人口、估计不确定性与新增配对标注都要结算。

## C. 六条 Replace

| 原榜、确版与投稿 UTC | 独立证据、反侧与判定 |
| --- | --- |
| #518 GeLaTo：[v2 §3–4](https://arxiv.org/pdf/2304.07438v2#page=6) → [v3 Algorithm 1、Table 2](https://arxiv.org/pdf/2304.07438v3#page=8)，06-07 08:23:55Z | **保留开销与读口差额，只报。** v2 已有 HMM 代理、动态规划与 beam，且它的 Table 2 是 Yelp/News 的 BLEU，并非计时。v3 第 5 页有采样 Algorithm 1，第 8 页 Table 2 是单 A100 40GB、每概念数随机 100 个 CommonGen dev 样本、单位秒/例。三个概念，无监督 A*esque 472.9 vs GeLaTo beam16 13.5±4.4；监督设定翻转为 8.5 vs 11.1±2.8，beam128 是 49.8±20.8。不是并发吞吐，代理条件化也不等于原 LM 精确条件分布。[Ch20](../../../../../books/part-02-model/20-sampling.md) 已把全局接受质量、HMM 代理与硬合法性分开，无新书差。 |
| #515 ImageReward：[v2 附录 Table 4/Fig. 15，第 13 页](https://arxiv.org/pdf/2304.05977v2#page=13) → [v3 §2.3、Table 1/Fig. 3，第 4–5 页](https://arxiv.org/pdf/2304.05977v3#page=4)，06-06 19:13:51Z | **缩为扩充/改测，不能写首次新增排序或分布图。** v2 已有五模型排序及逐模型归一化箱图，ImageReward/CLIP/FID 对人排 Spearman 1.00/.30/−.60；v3 加 CogView 2、重报六模型读数并单列 COCO ImageReward。真实用户提示 1.00/.60，COCO ImageReward .77、FID .09 均对用户提示人排；FID 中 DALL-E 2 取引文，不是只换指标的同人口因果对照。图按模型归一化后剔异常，不能读绝对分差；v3 Table 3 的 preference accuracy（466 prompts、6,399 比较）也不能与 Recall/Filter（另 371 prompts、每条 8 图）混用。只报；[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已分系统估计、单条正确性与目标人口重校准。 |
| #537 PTQD：[v1 Table 1，第 8 页](https://arxiv.org/pdf/2305.10657v1#page=8) → [v2 附录 A–C，第 13 页起](https://arxiv.org/pdf/2305.10657v2#page=13)，06-07 02:21:58Z | **保留实际补出的 DDIM 条件，只报。** v1 §3.1 已说可扩展；v2 A 的 Eqs. (E)–(F) 才给随机方差预算与截到零的条件：预算不足时截零不等补平误差，无随机方差时不能用这一路吸收残差。B/Fig. A 的 0.01 门槛下未拒绝不是所有步/模型都正态；C 是视觉补充。ImageNet LDM-4/250 步、η=1.0、scale=1.5 的 FID 9.97（Q-Diffusion MP）/6.44（PTQD MP）/5.05（FP32）两版都有，不是新增、也不是 deterministic DDIM 实测。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已要求跨步校准和全程质量/真实低比特执行分验；条件可以留在报告，不将无对照的求解器分支升为 Books。 |
| #415 Z-Code++：[v1 §2–3 与末附录](https://arxiv.org/pdf/2208.09770v1#page=7) → [v2 附录 A.4–A.5，Tables 12/13，第 13–15 页](https://arxiv.org/pdf/2208.09770v2#page=13)，06-07 17:13:29Z | **保留新增消融/GLUE 对照，只报；改 Appendix B 为 A.4–A.5。** v1 已有联合预训/FiE/摘要与人评。v2 Table 13 应按行标的用途读：联合微调并报 test 的 encoder-decoder T5LARGE 87.35 vs Z-Code++ 89.33，92.19 是 Z-Code++ dev；encoder-only dev 91.23 < DeBERTaV3LARGE 91.37。且同 test 的 MRPC 89.9→89.6，正文“所有任务”说法不能照抄。[Ch28](../../../../../books/part-04-training-system/28-pretraining.md) 的训练目标与下游读出分验无需再插该表。 |
| #450 PTP：[v1 Tables 2–3](https://arxiv.org/pdf/2212.09737v1#page=5) → [v2 Tables 2–3](https://arxiv.org/pdf/2212.09737v2#page=5)，06-07 06:28:18Z | **保留 camera-ready 指标校正，只报。** Table 2 微调检索，14M/220M PTP-BLIP 在 MSCOCO 5K test 的 image→text R@1 84.2→81.5（BLIP 80.6→80.6），text→image R@1 68.8→64.9（BLIP 63.1 不变）；不是 Flickr30K 或 zero-shot。第 6 页 Table 3 同一 14M 行的 COCO Karpathy test CIDEr 145.3→135.0，BLIP 129.7 不变；NoCaps Overall 106.3 则不变。不能据修表反推代码、数据或训练变化；位置提示及 grounding 机制是先行核心，[Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 不增书。 |
| #457 Time-Conditioned Object-Centric Video：[v2 Table 1/Fig. 5](https://arxiv.org/pdf/2301.08951v2#page=8) → [v3 Table 1/Fig. 6](https://arxiv.org/pdf/2301.08951v3#page=8)，06-07 15:54:03Z | **删除“新增 OCLOC/观察集遮挡表”，保留新增预测曲线的有限读口，只报。** 两版第 8 页 Table 1(a) 都有 SHOP-C Ours/OCLOC 94.9±.4/29.3±.5、CLEVR-S Ours/MulMON(cond) 95.9±.3/96.4±.1；(b) 原有观察集 IoU/OOA。甚至这些 ± 数值未变，v2 称五 seed standard error，v3 改称 std，不能从改标签认定重新估计过。v3 §3 是已有建模部件的显式归纳；实质可见增量是 v3 Fig. 6 对比 v2 Fig. 5，在 2–9 个已观测视角的单新视角预测曲线新增 IoU 面板（原有 ARI-O/MSE），区别于 Table 1(b) 的已观测遮挡分割。不推断重训、真实动力学或物理动作；[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 已分观测、补全和可执行状态，不增书。 |

精确 HTML 表锚：[#158 Table 2](https://arxiv.org/html/2306.04272v1#S4.T2)、[#158 Appendix A.2](https://arxiv.org/html/2306.04272v1#A1.SS2)；[#285 Table 1](https://arxiv.org/html/2306.04539v1#S4.T1)、[Table 2](https://arxiv.org/html/2306.04539v1#S4.T2)、[Table 4](https://arxiv.org/html/2306.04539v1#S4.T4)。

**本批非作者回执：** 两项 7 分保留、两处 Ch23 仅为限缩书差提案，六条 Replace 逐条完成确版对读并给出报告分流。作者回收上文口径差额即可；无本审阅者的写后或扩范围待办。这不是整日验收。
