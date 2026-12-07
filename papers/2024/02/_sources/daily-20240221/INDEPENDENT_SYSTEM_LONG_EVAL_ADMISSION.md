# 2024-02-21 Daily：系统、长窗、评估及 R1300 独立准入

复核者：非作者接力会话。只核交接 30 个中的下列 18 个具名项及 R1300。逐项读 [02-20 实际 New/Replace](https://web.archive.org/web/20240220051515id_/https://arxiv.org/list/cs/new) 对应身份及完整题摘，并与所列同版本的关键位置对照。结论是准入和证据范围，未审完论文、未授权 Books、不是当日覆盖或 §6 签收。剩余 12 个具名项未在本批判定，不记排除。

| 当窗原件 | 判定与审阅止点 |
| --- | --- |
| N236 [LoRETTA v1](https://arxiv.org/html/2402.11417v1#S4.T2) | 入，算子/参数化。张量化适配分支和权重重参数不是同法；Llama2-7B/1K 样本的 0.88M/0.51M 对 LoRA r8 的 4.19M 是可训练数，较小 rep 的 DROP 42.71 低于 LoRA 45.96。核实际执行和吞吐，不用参数比替峰值或服务成本。 |
| N243 [OptEx v1](https://arxiv.org/html/2402.11427v1#S6.F4) | 入，历史预测近似了原串行梯度依赖，不是普通数据并行。**收窄交接措辞**：Fig. 4 只有约 1.63M 的 Transformer、N=4、三次均值，横轴是串行迭代数 T，不是实测全墙钟；§5 的加速级别另依误差、目标与并行条件。除非另补真实计时，不授端到端训练提速。 |
| N367 [Softmax ICL v1](https://arxiv.org/html/2402.11639v1#S3) | 入，检验注意范围何时应改变，而非把近邻当普适。Thms. 3.4–3.5 约束输入任务类、噪声、上下文样本及 train/test 平滑性；Fig. 5 的 ICL 误差反侧与 §4 低秩投影另读，不计长文服务或模型总体 ICL 优势。 |
| N374 [Competition of Mechanisms v1](https://arxiv.org/html/2402.11655v1#S6) | 入，限解释性/防御证据：中间 logits 的并存信号不等最终选择，分贡献分解与检验；核 Figs. 3/6 的受控模板、模型及相似度分箱。不取干预操作或规避用途，不授现实冲突决策真值。 |
| N444 [ConflictingQA v1](https://arxiv.org/html/2402.11782v1#S4) | 入，限防御聚合。相关性代理与证据可信度/人评不能互换；§§3–4/Fig. 3 对照有无竞争证据可见时的读出。不得把资料变得更能说服模型当优化，不取医疗题目或可控说服实例。 |
| N450 [Attention Distillation v1](https://arxiv.org/html/2402.11794v1#S3.T1) | 入，retrieval/eval 效标。T1 NQ off-the-shelf/Step1/Step2 的 HR@5 0.030/0.391/0.645 同时变更训练条件，不能全归 token 位置；T2/Figs. 3–4 的 attention 相关分布不等证据消费因果。区分检索命中与独立 EM。 |
| N466 [Head-wise Shareable Attention v1](https://arxiv.org/html/2402.11819v1#S5.T3) | 入，参数共享与 KV 身份不同；§4 同选择器下直接共享与加相似约束后共享，T3 Llama2-7B/30% MMLU 26.53→33.36，原模型仍 46.69。把权重视图、训练代价、缓存及后端实际字节分别验。 |
| N526 [Symbolic Multi-Step Mechanisms v1](https://arxiv.org/html/2402.11917v1#S5) | 入，评价/机制诊断。§5 Tables 1–3 和 Figs. 5–6 区分 token/寄存位可读、受控模型实际消费和深度上限，探针不是因果；只用合成树任务内的说法，不转自然长推理保证。 |
| N549 [DB-LLM v1](https://arxiv.org/html/2402.11960v1#S4.T6) | 入，双二值表示与 DAD 分离，不能当 OneBit 重复。Table 6 LLaMA-1-7B 2-bit 对照是 **2.2G/37.3G FLOPs**，该法 **2.3G/29.8G FLOPs**；是计数与空间代价，不是实测时延、所有激活二值或部署吞吐。 |
| N553 [COMEDY v1](https://arxiv.org/html/2402.11975v1#S2) | 入，跨会话记忆选择。模型先产 session 记忆、再将多 session 压成一个可消费状态，而不是完整可回读的检索档；§§2–3/Tables 2–4 的拟合与人工会话判断不认证未编造、跨会话逐事实留存或删除。只准普通用途、汇总指标，计重压成本。 |
| N594 [NLG Criteria v1](https://arxiv.org/html/2402.12055v1#S5.F4) | 入，**纯防御聚合**。T1/Fig. 2 的异维度人机相关及 §5/Fig. 4 的维度串扰有别于总体人类相关；按标准定义、真实独立人审和标尺切分。只读聚合图表，不提取扰动生成、攻击或复现。 |
| N634 [BiXT v1](https://arxiv.org/html/2402.12138v1#S3.T1) | 入，双向更新 token/latent；固定 latent 数才有 §2 的线性输入长度条件，非普通 causal LLM 的长窗。Table 1 64 latents/120 epochs，双向与顺序 73.86/73.10，深度及独立调参不同；保工作点、不能授纯同参因果或服务净快。 |
| N639 [Meta Ranking v1](https://arxiv.org/html/2402.12146v1#S2.T1) | 入，单答判别由参考题答提供比较锚点；T1/2 分错误识别 micro precision、门控后任务效用、相对 API tokens。锚集和错误率随模型/域变，不把相对排序当校准正确率、局部 token 当总成本。 |
| N665 [Browse and Concentrate v1](https://arxiv.org/html/2402.12195v1#S4.T3) | 入，多图上下文交付。感知先各读后按全局反馈回读不是仅塞更长 context。T3 有零向量消融，T4/5 才谈训练与多轮预算；不可把表结果全归多图回读或当部署净速，保新视觉开销。 |
| N698 [LoRA Ensembles v1](https://arxiv.org/html/2402.12264v1#S7.F2) | 入，不确定性评估。§§5–7/Fig. 2 区分预测熵和 ensemble 分歧的互信息，Mistral-7B 单 token 多选，AUROC 是两个 validation 人口的分离，不是错误率校准、认知/数据不确定性的真实分解或生成免责声明。须计 ensemble。 |
| N706 [Explain then Rank v1](https://arxiv.org/html/2402.12276v1#S4.T2) | 入，解释特征辅助分值刻度而非只换排序。§4/Tables 2–3 的 TREC/NTCIR 按标签平衡的 CB-ECE、原 ECE 与 ranking 指标分开核；取从解释表征与监督独立标签学习的有限对照，不授解释忠实或通用线上点击校准。 |
| N741 [Critical Evaluation of AI Feedback v1](https://arxiv.org/html/2402.12366v1#S4.SS2) | 入，关键反证。§4.2/Figs. 3–4 的同强度 teacher/critic 分支和 10% 强教师 SFT 起点决定归因边界；主 judge 与 critic 同身份/模板，pair 有教师答和学生答，不等完全 on-policy，也不能得出“RL 无效”。 |
| N748 [FiT v1](https://arxiv.org/html/2402.12376v1#S4.T3) | 入，长视觉序列的像素/位置与预算。§3/Fig. 3 的不裁剪仍要 resize 到预算；T3/4 的 400K 与越界位置外推是受限台架，直接外推反退。不能将自由长宽比写成无限分辨率或等开销。 |

**R1300 RiC v2：准入为重要资源口径纠错。** 已直接比 [v1 p.2](https://arxiv.org/pdf/2402.10207v1#page=2) / [v2 p.2](https://arxiv.org/pdf/2402.10207v2#page=2)，逐页文本差异只有版戳与 Table 1 的 MODPO “训练 LLM 数” **1→M**；RiC 仍 1、MODPO margin loss 不变、没有新增实验。MODPO [原稿 §4 的 MODPO details](https://arxiv.org/html/2310.03708v1#S4)明示在所报方案对不同权重分别训练 policy，M 是偏好配置数而不是 reward model 数 N；不能换算具体训练时长或推定所有实现如此。v2 的 [提交记录](https://arxiv.org/abs/2402.10207v2)为 02-19 09:31:52Z，**02-20 实际 Replace #1300** 才是本窗归属；[02-16 原榜 New #363](https://web.archive.org/web/20240216054815id_/https://arxiv.org/list/cs/new)精确定位 v1，不搬日期。定点查 2024-02 报告/该日源记录，未找到有效母事件审阅/评分；作者仍须给家族最多一份证据审阅和评分，把 v2 差额单列、不得重评。Ch31 的多目标条件化与逐权重训练分责已存在，本纠错自身只改基线资源账，不建议单独写 Books。
