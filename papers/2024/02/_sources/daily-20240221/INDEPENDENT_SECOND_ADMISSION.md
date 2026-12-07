# 2024-02-21 Daily：第二批准入与重要修订

复核者：本对话主协调者，非日报作者。复用[首批原榜回执](INDEPENDENT_FIRST.md)的源窗、三栏和精确原件；下列按[交接榜位](DISCOVERY.md#原榜补检重要修订与第二批交接)核确版方法与至少一个比较。不代作者 §4 或最终 §6。本次先下发具名研究项，不推其他 New 或工程触发的许可。

| 项 | 独立准入与后续必要边界 |
| --- | --- |
| N340 Extensible Embedding | [v1 §§2、3/Tables 2–3](https://arxiv.org/html/2402.11577v1#S3.T2)。确版将段投成不同密度的连续向量，旧段可用压缩向量、当前段仍用原 token；不是 N337 的句检索及回读原文。LLaMA2 4K 的多文档均值 22.60→26.92，但 MultiFieldQA 36.80→33.90；单 A800 32K 100 次前向的 21.59/15.79 GB 与 1.57/.12s 区分在线/离线预制，不是同端到端。**2+2+3=7**，深入核信息交付和适配预算。 |
| C812 Language-Codec | [精确 v1 PDF §§3.3、4.4–4.5](https://arxiv.org/pdf/2402.12208v1)把首级过载和残差级的表示资格分开；下游并非码本越多越好，超过四通道预测精度反而降。只取普通音频重建和通用效用聚合，如 Table 2 的两组 WER 差小；重建、可预测性、训练 budget 与主观音质分责。不采用身份仿真、个体样例或用途复现。**2+2+2=6**，标准；本地 PDF 是 Cross 当日 v1。 |
| C813 Bayesian PEFT | [精确 v1 §III、Table I](https://arxiv.org/pdf/2402.12220v1)以估计的旧任务曲率惩罚合成的权重更新而非只惩罚单个 LoRA 因子；L2、对角以及 KFAC 不是等成本。OPT-350M 的 MNLI 目标准确率 83.33→84.21，原预训切片 PPL 523.7→17.24 是“无正则→KFAC”两个受测解，不约等原模型 PPL 15.40。旧语料估计用 20K、另留 2K，不能声称不需旧数据、任意知识保真或不同 λ 下收敛同一。这条只取语言模型训练。**2+2+3=7**，深入。 |
| N747 Sequoia | [v1 §§3–4/Table 3](https://arxiv.org/html/2402.12374v1#S3.T3)的树预算及硬件 wall time 给出的反侧清楚：A100、Vicuna-33B/SL1.3B，硬件选型 2.37×/4.41 token 每步，对固定 256 节点 1.72×/5.30；步进量高不等快。核 proposal、条件接受及剩余质量，不能把拟合接受模型讲成定理无前提。后续纠错的 L40 不作为本版有效复现。**3+2+3=8**，深入；现代 Ch48 可能已覆盖，先比较不预改。 |
| R1240 ScreenAI | [v1](https://arxiv.org/html/2402.04615v1#S4.T4)→[v2 §4.2/Table 4](https://arxiv.org/html/2402.04615v2#S4.T4)的同名 ScreenAI 74.1→81.9 / 64.3→42.4 来自评测资产有变化的两列，不作为同输入质量因果；App. I 至多支持具名可见资产，不代全部公开。**重要修订**，先核短/复杂两份评测人口和开源状态，不重评分母事件。 |
| R1248 RoCo | [v1](https://arxiv.org/html/2402.06262v1)已有 block eviction， [v2 App. B/Table 9](https://arxiv.org/html/2402.06262v2#A1.T9)另测 Zephyr-7B；块 1/8/16 的 BLEU 26.5/26.9/26.4，ROUGE-2 35.4/35.8/35.4。缓存限制下的 16× 编码阶段量，不等端到端、decode 或请求 SLO。**重要修订**；复用旧母事件，不重评分。 |
| R1049 OWL | [v1](https://arxiv.org/html/2310.05175v1)已有 layerwise outlier 稀疏比率，[v2 Appendix B/Tables 10–12](https://arxiv.org/html/2310.05175v2#A2.T10)增 N:M、结构化及混合精度实验、各有反侧。如 LLaMA-7B WikiText 4:8 的 PPL 8.57/8.55 接近，3:8 42.56/21.49 仍非同基线质量；混合 3/4 bit 9.09 不等固定 4-bit 6.29 质量或实测时延。**重要修订**，不同 layout 和执行器必须另验。 |
| R1167 INTERS | [v1](https://arxiv.org/html/2401.06532v1)已有跨任务同 200K 比较；[v2 Appendix C/Table 6](https://arxiv.org/html/2401.06532v2#A2.T6)才直接对比同一批新任务的 pointwise/pairwise/listwise，Touché-2020 INTERS-LLaMA MRR@10 .2037/.3173/.2186 但 NFCorpus .3766/.2787/.3038，结论会随任务和指标改变。独立于旧训练池差额；**重要修订**。不引用专业域的内容正确性，也不作等查询调用保证。 |
| R1208 MoE-LLaVA | [v2 Table 5](https://arxiv.org/html/2401.15947v2#S4.T5)有前三行；[v3 Table 5](https://arxiv.org/html/2401.15947v3#S4.T5)新增 (d) 的无 MoE 分阶段控制，(b)/(d) 同 Hb→LV 时 GQA 61.5/60.9、LLaVA-W 88.7/90.1；训练阶段与 expert 容量都需说明，不由平均分认证全面胜或推理开销。**重要修订**，不重复算结构首发。 |
| R1207 CRAG | [v1 Table 3](https://arxiv.org/html/2401.15884v1#S5.T3)与 [v2](https://arxiv.org/html/2401.15884v2#S5.T3)的 Self-CRAG 去 selection 第一列 57.9→24.9，第二列仍 57.9；不改原 CRAG 去项或旧三状态路由机制。核评分把输出格式失败计到哪里，不写未核归一为概率、单位确切改变原因或规则通用最优。**重要修订**。 |
| R1165 EASYTOOL | [v2 §5.1/Table 5](https://arxiv.org/html/2401.06201v2#S5.T5)所加不同候选 retriever 及 NDCG@1/@5，不是 [v1](https://arxiv.org/html/2401.06201v1)的工具说明压缩或全链 evaluator；平均 NDCG@1 BERT / BERT+EASYTOOL 75.0/76.7，I3-Instruction 单项 81.7/80.1 反退。不能给工具自动执行权限，或将 GPT Ada 的独立输入池差异归模板压缩。**重要修订**。 |

R1206 的 [v1](https://arxiv.org/html/2401.15847v1)/[v2](https://arxiv.org/html/2401.15847v2)只增分辨率条件披露，原表不变，排除该修订作为新实验；测量条件可留排除依据。R1124、R1140 等专门勘误排除与下一批 New 仍需按后续回执，不能用本批签 §2/§6。
