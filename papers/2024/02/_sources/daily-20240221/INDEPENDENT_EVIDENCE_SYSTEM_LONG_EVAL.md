# 2024-02-21 Daily：系统、长上下文与评估的十八项独立复核

复核者：本对话主协调者，非报告作者。沿用[当窗独立准入及原榜](INDEPENDENT_SYSTEM_LONG_EVAL_ADMISSION.md)，以各项精确 v1 的实际机制、被采用的对照与边界核对 §3/4。不将匹配一处指标当作全论文或独立实验复现。

| 对象 | 证据核对与 Books 结论 |
| --- | --- |
| N236 [LoRETTA](https://arxiv.org/html/2402.11417v1) | Tables 2/5 的 trainable 规模、任务分与 memcpy/FLOPs 分开，.88M/.51M 不同版本有不同任务表现；张量压缩不保证不物化或端到端省。仅报告。 |
| N243 [OptEx](https://arxiv.org/html/2402.11427v1#S6) | 历史代理外推是真梯度前的近似阶段，SGD 的条件结论不能当任意优化器或同串行轨迹。Fig. 4 以并行度 4、三次独立试验和外层迭代衡量；未证实际墙钟或硬件匹配。仅报告。 |
| N367 [Softmax ICL](https://arxiv.org/html/2402.11639v1#S3) | Thms. 3.4–3.5 的函数类、球面数据和噪声尺度先于结论；Fig. 5 的匹配/失配与 Fig. 6 的子空间另有设定，不替通用 softmax 或长窗机制。 |
| N374 [Competition of Mechanisms](https://arxiv.org/html/2402.11655v1#S6) | Fig. 3 是 logit difference 的分解；Fig. 6 是词项分箱，不能按相关性给予因果、唯一中介或事实判定资格。仅取防御诊断聚合。 |
| N444 [ConflictingQA](https://arxiv.org/html/2402.11782v1#S4) | Fig. 3 的竞争赢率、孤立阅读 1–5 评估与 95% CI 是分开读数；外部可信度既不能从赢率读出，也不能由孤立自评替代。仅留防御聚合，不采实例或说服优化。 |
| N450 [Attention Distillation](https://arxiv.org/html/2402.11794v1#S3.T1) | Table 1 的 HR@5 与 EM 逐列匹配，Step1 改 reader 而非改同一检索器权重；Table 2 的相关位置代理不是因果。含实际训练费用，普通对照仅报告。 |
| N466 [Head-wise Shareable Attention](https://arxiv.org/html/2402.11819v1#S5.T3) | Table 3 同 30% 共享档 26.53→33.36 MMLU，基线 46.69；PostShare 要付适配成本，权重共址不等 cache-state identity。 |
| N526 [Symbolic Multi-Step Mechanisms](https://arxiv.org/html/2402.11917v1#S5) | 可读探针、短路径替换实验和较长路径的联合寄存状态区分。Figs. 5/6 的恢复比例及 logit difference 在原任务成立，不是自然任务预算或性能。 |
| N549 [DB-LLM](https://arxiv.org/html/2402.11960v1#S4.T6) | Table 3 的累积消融 PPL 与 Table 6 的存储/FLOPs 不是同一读数；双分量的零权重与实际 kernel 稀疏资格不是一回事。Ch49 已有表示与执行分责。 |
| N553 [COMEDY](https://arxiv.org/html/2402.11975v1#S2) | 记忆摘要取代原历史读口，Table 3 的平均 0.88/0.99 与连贯性 1.22/1.19 方向不同；作者的人工作答评价不保证逐事实可恢复。仅报告。 |
| N594 [NLG Criteria](https://arxiv.org/html/2402.12055v1#S5.F4) | Table 1 逐维人评相关不等维度无串扰；Fig. 4 是声明文本人口和特定两类评估试验。只采防御聚合，保独立人评。 |
| N634 [BiXT](https://arxiv.org/html/2402.12138v1#S3.T1) | Table 1 的 d11、d12 比较有深度/参数/FLOPs 差；两个方向各自归一化，固定 latent 数才使该部分随输入线性，非整网络或自回归长窗。 |
| N639 [Meta Ranking](https://arxiv.org/html/2402.12146v1#S2.T1) | Table 1 micro precision 与 Table 2 任务宏均、相对 API token 不是一个人口或完整成本；锚与来源换域后需另验。仅报告。 |
| N665 [Browse and Concentrate](https://arxiv.org/html/2402.12195v1#S4.T3) | Table 3 的 XL 平均及两个 Ours-None 分支匹配；是测试时把条件向量归零，不等取消训练分支。后续 Table 4/5 对照另计。 |
| N698 [LoRA Ensembles](https://arxiv.org/html/2402.12264v1#S7.F2) | Fig. 2 在多选验证集比较不同训练域，Fig. 1 校准与准确率另计；不以互信息/AUROC 为单答不确定性校准或全生成承诺。 |
| N706 [Explain then Rank](https://arxiv.org/html/2402.12276v1#S4.T2) | Tables 2/3 的 Platt 与条件 MC 明确分 nDCG、ECE、CB-ECE；标签选解释的上界不是同部署。实际解释输入提高部分刻度不等解释忠实。 |
| N741 [Critical Evaluation of AI Feedback](https://arxiv.org/html/2402.12366v1#S4.SS2) | Figs. 3/4 的固定 prompt 和教师强度反例成立，10% 强教师分支的教师/学生配对及同身份 evaluator 不可当完全在线或独立人评；Ch31 已写监督来源与独立效标，现有反例留报告。 |
| N748 [FiT](https://arxiv.org/html/2402.12376v1#S4.T3) | Table 3 的 400K、无 CFG 把训练改为 flexible 时 224×448 FID 109.1→52.55；Table 4 是位置外推，不能从去裁剪推免费、无限画幅。仅报告。 |

§4 纯微调编辑已把 GPT-J CounterFact 补旧事实的对照改至 [v1 §3/Table 2](https://arxiv.org/html/2402.11078v1#S3.T2)，和 §5 生成副作用分析分开，完成 A 组第四项定点回查。另将 [LMPC 首公开原件](../daily-20240219/DISCOVERY.md#lmpc-日期重开公开-push-绑定精确正文)绑定的作者 PDF 与 [本窗 arXiv v1](https://arxiv.org/pdf/2402.11450v1)以同一 PDF 提取器逐页比较；两个文件各 26 页，归一页首版本戳和空白后仅第 11 页致谢/贡献者文字不同，支持本窗不重复收入（未对图逐像素比较）。
