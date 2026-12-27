# 2023-03-07：首批第一段独立准入

复核者：总协调（非日报作者）。校准实际旧榜、首批 #11–117、涉及日期的 #33、三个排除样本；不签其余候选、必要证据或日报终验。

- 实际 [03-06 01:52:25Z 旧榜原件](https://web.archive.org/web/20230306015225id_/https://arxiv.org/list/cs/new)为 `announced Mon, 6 Mar 23`，共 481 条，使用 BJT 03-06 的目标窗。只抽这几项在 New 分段内的原榜序号、当窗完整题摘与历史 v1 身份；CDX 和登记是互补线索，没有扩成整榜工作。
- 继续 #11 ViT grouping：不能以 attention map 与人的注意对象图等同，作者比较的是受控相似性/单例刺激下的 feature aggregation；保留分组与视觉注意这两个评价。#16 Counterfactual Edits 为同输入的概念编辑得到评价归因，核编辑器、属性分类器与人评；不要仅从可控编辑样例得出解释忠实。#30 Mixture of Soft Prompts 的组成与标签/语料合成分开，须核模型/筛例的 label fidelity；非单一 prompt 工具案例。
- #62 RePreM 确有轨迹遮盖预测状态与动作的表示增量，但 [AAAI-23 当时官方 02-12 海报表第 11 页、论文 10329](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Sunday-February-12-Poster-Session-Schedule-1.pdf#page=11)早于 arXiv，题目和作者精确一致。[作者大学出版记录](https://researchers.mq.edu.au/en/publications/reprem-representation-pre-training-with-masked-model-for-reinforc/)列出会议发生 `02-07～02-14`、正式 Proceedings 为 `06-27`，后者不能证明前者无机制披露。现早证具体到海报场次，不等当时已公开同核心的完整 PDF/海报。停止：只恢复具名同期海报、开放的会议原件或作者同时间的项目/PDF，或确立 v1 相对会期实质新增受控证据；在此之前不把 03-06 的 arXiv 确切事件当全球首发，不借 06-27 推定 3 月首发。其余项继续。
- 继续 #66 Ada-Grouper：约束是网络争用下的微批通信，方案的 kFkB 改等待与峰值显存，必须与固定并行层级的静态 k 作条件比较。#85 NovPhy 只核受测 OOD 扰动组合及恢复时间，不能按真实动作可靠性；#106 多变量 Langevin 用可保持底层分布的辅助扩散路径，数值和 score 预算不能与单变量 sampler 混用；#117 FedML Parrot 把模拟时序与共享/私有训练状态放置分开，不从执行策略导出隐私或更新一致性保证。
- #33 Alexa Arena 的 [作者技术公告 03-20](https://www.amazon.science/blog/amazon-releases-code-datasets-for-developing-embodied-ai-agents)晚于本窗，非早稿证据，只确认该份模拟研究的核心。准入时应采作虚拟任务的数据交互与评价状态，不采物理控制。#2 量化 Survey 未见实质可改部署决定，不以题录分类补成新精度证据；#7 Factify 2 的具体竞赛组合无跨任务比较；#17 BenchDirect 的原榜已给 `substantial text overlap with arXiv:2208.06555`，在没有当前面向真实模型 kernel 的新效力之前关闭这个风险边界，不追无关程序实现。
