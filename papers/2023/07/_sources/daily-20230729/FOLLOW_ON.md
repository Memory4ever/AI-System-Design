# 2023-07-29 Daily：后批确版证据与早源/修订处置

作者记录，承接[首批独立回执](FIRST_BATCH_INDEPENDENT.md)。本页四项拟入选和六组排除/早源分别只审影响处置的证据，不将原始宽榜扩成全文清单。新决定待非作者定点回读。

## 后批拟纳入

| CS 榜位、版本 | 必要证据与独立回读风险 |
| --- | --- |
| New #156 [RaPSG v1](https://arxiv.org/pdf/2307.14750v1#page=9) | **2+2+2=6。** §III 拆分局部描述提取、伪句整理和描述器训练，以 Visual Genome 为外部区域描述来源，并说明与 COCO 重叠的处理。Table VIII 为半监督 MSCOCO，先用 99% 无目标 caption 的图像训练，再用 1% 有标注图像微调，取三次不同标注抽样的均值。CIDEr 93.4（DIFNet+RaPSG）对 84.5（P3）是跨方法比较；同家族 DIFNet 的 81.3→93.4 仍是组合收益，不是检索的单因素作用。Table I 的 zero-shot 不能并入这组。Books 仅报告此设置。 |
| New #263 [Regularized Mask Tuning v1](https://arxiv.org/pdf/2307.15049v1#page=8) | **2+2+2=6。** §3 训练离散的参数选择及其梯度正则，主干权重不随常规全量微调同时改变。Table 4 十一数据集 16-shot 平均 R-AMT/R-PMT 都是 83.96，`Storage Space` 为 6.7M/19M（保留原表单位），单项不等，例如 DTD 58.47/60.30。[Appendix D](https://arxiv.org/pdf/2307.15049v1#page=14)说明 R-AMT 的二值 mask 每元素 1 bit、8 bits 打包成一字节。表列不等于可训练 mask 参数数，不能推出训练状态大小、推理时延或所有领域迁移收益。Books 仅报告冻结 CLIP 下的对照。 |
| New #251 [SuperCLUE v1](https://arxiv.org/pdf/2307.15020v1#page=7)，**限较早材料之外的评价增量** | **2+2+2=6。** 较早[官方根仓快照](https://github.com/CLUEbenchmark/SuperCLUE/blob/8a196093c262e7f8fa1c8dfea6170080132ef5ef/README.md)已列 07-25 榜；[Open 子仓 07-14 快照](https://github.com/CLUEbenchmark/SuperCLUE-Open/blob/fcb1a66b7264c883b3163430fe58ebb686a7449a/README.md)已有 OPEN/OPT/匿名对战及开放/封闭相关性区间。两份固定源未见论文 Fig. 3 的同题干变体与 Table 4 的 CArena 拟合比较：同一个开放题干制封闭题；最佳拟合 CLOSE+OPEN MULTIPLE 对 CArena 的 Pearson 为 0.9397、CLOSE 单独 0.7950，是在该模型群上拟合的相关，不是样本外准确率或 GPT-4 裁判普适通过。只拟纳入这个较早报告未见的对照，不重记榜/OPEN/CArena 首发。若取得更早同一试验正文正证，按该命题去重。Books 先仅报告。 |
| Replace #387 [In-Context RALM v1](https://arxiv.org/pdf/2302.00083v1) → [v2](https://arxiv.org/pdf/2302.00083v2#page=10) | **重要修订，已按命题深入回读，不重复评分。** v1 §3/Formulation、Fig. 5 已有前置给冻结 LM、stride/PPL；问答只在相关工作和讨论等出现，无 NQ/TriviaQA 试验。v2 §7/App. C 在 closed-book 原提示上插入 DPR 文档。Fig. 8 在开发集扫 0–4 个文档，部分情况一份已获大半增益；Table 4 是测试集零样本 EM，固定 open DPR top-2，LLaMA-7B closed/open NQ 10.3/28.0、TriviaQA 47.5/56.0。不能从文档数推广单调质量、更换检索器的结果或代价，不能拼同版另节 reranker/PPL 的数。Books 仅报告配置级新评测。 |

## 不另收的明确旧源或修订

- **CS New #62 [Attention of Robot Touch v1](https://arxiv.org/pdf/2307.14510v1#page=5)**：同作者、同题 [ViTac 工作坊](https://shanluo.github.io/ViTacWorkshops/vitac2023.html)原日程为 London 2023-06-02，作者复得同载[四页工作坊稿](https://shanluo.github.io/ViTacWorkshops/content/ViTac2023_Paper_09.pdf#page=3)。早稿已含模拟触觉噪声、两个控制器及 80 次真实边缘跟随，Table II 按物体列成功/失败/误差，正文也已有无扰动时增益很小的第一行反侧。七月 7 页稿补张图和篇幅，不将同设 80 次、同表反侧重收。这里只定 6 月场次与同技术内容，不倒推 PDF 具体上线时刻、不重开他日。
- **Replace #339 [Differentiable Subset Pruning v2](https://arxiv.org/pdf/2108.04657v2) → [v3](https://arxiv.org/pdf/2108.04657v3)**：两稿 §5 已有 physically remove masked heads 的墙钟比较和定量 head 配额；v3 重排 Fig./Table、展开导言及比较说明。相同方法和墙钟解读并非本窗新增，未见改变取舍的新配置或核心修正。若后续发现具体表格格值纠错才只重开该格。
- **Replace #374 [Long-Tail Knowledge v1](https://arxiv.org/pdf/2211.08411v1) → [v2](https://arxiv.org/pdf/2211.08411v2)**：v2 把增训轮次作为可能缓解写进讨论，不报告新的等 token 干预结果；v1 的附录已比较问题实体/答案实体单独出现与 `<5` 共现条件，v2 Fig. 13 重新组织这种对照，并非新增长尾结论。原有 counterfactual 扰动亦不重收。区分新增文字建议和实测。
- **Replace #429 [PlaSma v1](https://arxiv.org/pdf/2305.19472v1) → [v2](https://arxiv.org/pdf/2305.19472v2)**：新 related work 对比 Yuan 等的约束型计划，图表浮动及 footnote 移位；v2 删一行复述附表的 OOD 优于基线文字，所引 Table 12 仍保，同编解码约束、无新增对照。不能把新引用写成替换了推理算法。
- **Replace #460 [IR Strategy Report v1](https://arxiv.org/pdf/2307.09751v1) → [v2](https://arxiv.org/pdf/2307.09751v2)**：两版 PDF 可提取正文逐词对照只改页首版本和日期，仍是工作坊战略综述。原主题相近不是项目采纳证据。
- **分类/早源边界**：副榜 stat #18 是已收 CS #239，eess #42 是 CS New #114 的同一 [LLDiffusion](https://arxiv.org/abs/2307.14659v1)。后者读题摘后不采：为低照度增强把图像先验与退化表征作为生成条件，不从任务内画质推出新通用扩散调度、计算/质量边界。两副榜定点用于声学、视觉恢复与统计评估补线，不读疾病、医学成像和明确项目范围外题目的技术细节。TEDi 精确 v1 与 [2024 会议终稿](https://doi.org/10.1145/3641519.3657515)区分，不能用后稿补本窗证据。

优先独核 **#251 的早榜/早相关性对本窗新试验的覆盖边界、#387 旧机制与新 QA 表、#62 的同 80 次和同 Table II**；#156 的半监督表和外部标注、#263 的均值/类别反侧次之。§2 机构实际入口另见 [SOURCE_STOPS](SOURCE_STOPS.md)。
