# 2025-03-25 Daily：首批准入交接

Harvey 作者记录，不是独立回执。只处理北京时间 2025-03-24（UTC `[2025-03-23T16:00:00Z, 2025-03-24T16:00:00Z)`）。03-24 日报不改。大原件在 `/private/tmp/codex-daily-20250325.SWJMR1/`，篇名/版本、出处和哈希留在当日报告目录；不在每个日报重复保存全榜。

## 1. 原榜和主题入口

[官方日程固定修订](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：美东 03-23 20:00 EDT = 北京 03-24 08:00。[实际 CS 新榜原样回放 20250324020316Z](https://web.archive.org/web/20250324020316id_/https://arxiv.org/list/cs/new)显示 **Monday, 24 March 2025**。逐组结构解析得 New 485、Cross 50、Replacement 322；实际 2,569,909 B，SHA-256 `9f26bce09fe8943d7701c1936208bc52f2b531259cdd8c676dff28cfa7d8ccda`；[本地现有同一原件](../daily-20250324/raw/arxiv-cs-20250324020316.html)只读复用，没有在本日另存。存档时刻北京 10:03:16，不当作每篇的精确公告时刻。

New/Cross 先按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 任一主题标签定位，原始 431 条；标题词切片 145 条，仅是待用的查漏入口。主题分组为 LLM 训练/蒸馏、GPU 执行/KV/并行与调度、多模态 token／生成／VLA、Agent 工具／评估／记忆。用同义词、相关标题和必要摘要补漏，准入按具体增量，不按关键词计候选。Replacement 只取具名修订、纠错、安全、反证信号，不把 322 条变成队列。结构化提取 `/private/tmp/codex-daily-20250325.SWJMR1/arxiv-structure.json` 只作导航，不是审阅结果。

## 2. 五项先交非作者

均为该榜 **New**，精确 v1；独立先读实际题摘、命题对应必要段和时钟。评分是作者暂定，未把其余候选预判为零或完成。

| 精确 v1 | 具体增量／拟分 | v1 核验位置与 SHA-256 |
| --- | --- | --- |
| [Token-Level Uncertainty-Aware Objective, 2503.16511v1](https://arxiv.org/html/2503.16511v1) | 从全 token SFT 改为按 token 级不确定性筛选监督；单独 masked MLE 的 OOD 过拟合与 self-distillation 正则必须一并看。2 + 2 + 2 = 6。 | §§3、4.2–4.3、5；`446c582c518bbcaccae866af9766cf1b060872f604c9d6288b714d2b7afc7019` |
| [2:4 Activation Sparsity, 2503.16672v1](https://arxiv.org/html/2503.16672v1) | 把 2:4 硬件约束放到 Squared-ReLU 激活而非权重；检验可行实现、正反向 FFN 的范围和质量对照。2 + 2 + 2 = 6。 | §§2–3、Appendix A；`bc78440953c53900af02724cfa76fb29089742242d5e25ae16c6e6d6a1ae49d0` |
| [Chain-of-Tools, 2503.16779v1](https://arxiv.org/html/2503.16779v1) | 冻结推理模型，分责是否调用、检索选择、调用生成；额外的可训练组件和未见工具评价需对照，不把“冻结”等同训练全免。2 + 2 + 2 = 6。 | §§3.1–3.3、4.1–4.3；`a19c46829bdd06918951b3a144d96f756765d1304fcf8730f1fc7047efdb7d04` |
| [Sparse Logit Sampling, 2503.16870v1](https://arxiv.org/html/2503.16870v1) | 将离线 teacher 稀疏压缩与目标梯度偏差分开；用 teacher 随机采样给出期望性质，同时保方差、资源预算与局部评价边界。3 + 2 + 2 = 7，拟按反证/证明深入。 | §§2.1–2.2、3.4、4.1–4.4；`b540ff2e69bd41b9f6750dc45b3a55fd9575c83573787557d9ae889e0dfe34f1` |
| [FastCuRL, 2503.17287v1](https://arxiv.org/html/2503.17287v1) | 不只提高 rollout 长度上限，同时按输入 prompt 长度分数据并绑定到阶段；独立核已有 DeepScaleR 长度课程与联合变化的归因界。2 + 2 + 1 = 5。 | §§2.1–2.2、3.2–3.5、4；`1b268b93833ffdff0a17aabf48784e8158e382a495526acaaa67838c8a0177d7` |

## 3. 代表性排除与发布方事实

- **旧正文再索引：** [New #1，2503.16431v1](https://arxiv.org/html/2503.16431v1) 与 OpenAI [2024-11-21 原公告](https://openai.com/index/advancing-red-teaming-with-people-and-ai/)直接链接的同名[四作者白皮书](https://cdn.openai.com/papers/openais-approach-to-external-red-teaming.pdf)同家族。仅核身份与版本增量，不重做红队方法，不把 2025-03-24 的 arXiv New 当首次公开。Google DeepMind [03-24 Gensors](https://deepmind.google/research/publications/124002/)与 [2501.15727v1](https://arxiv.org/abs/2501.15727v1)，Meta [03-24 Data Taggants](https://ai.meta.com/research/publications/data-taggants-dataset-ownership-verification-via-harmless-targeted-data-poisoning/)与 [2410.09101v1](https://arxiv.org/abs/2410.09101v1)分别是旧稿对应官卡；决定是否有重要修订只核版本/新增结论，不提取攻击过程。
- **不同事件不能共用日期：** [Seed 论文目录](https://seed.bytedance.com/en/public_papers)的 DORA ID 246 为 03-24，指向 [2412.17808](https://arxiv.org/abs/2412.17808) 旧家族。[v3 版史](https://arxiv.org/abs/2412.17808v3)标 03-24 16:41:50 UTC（北京 **03-25 00:41:50 提交**），本次 Replacement 不含该 ID；不能用稿卡为 v3 回填同窗公告。
- **标题足以断定范围：** [2503.16563v1](https://arxiv.org/abs/2503.16563v1) 是面向靶点的配体生成、[2503.16565v1](https://arxiv.org/abs/2503.16565v1) 是基因组模型。本次不进入暂停的 AI for Science，不展开序列、生成方法或流程。
- **Qwen 和 DeepSeek 都实际当窗，但独立门槛不同：** Qwen 正式 [32B 原页](https://qwenlm.github.io/blog/qwen2.5-vl-32b/)为 `2025-03-24T00:00:04+08:00`，比较旧代 72B 不隔离规模与 RL。DeepSeek [当窗日志](https://api-docs.deepseek.com/updates/#date-2025-03-24)和权重树确认版本事实，名为 Release 的卡片提交 `500c51d54664c2d53011337cb84b5b353855bced` 为 UTC 03-25 06:58:36（北京 14:58:36），不回填发表日；函数调用修复声明未给变化机制或可比对照。[两条完整事实与作者暂不准入理由](SOURCES.md#两个机构模型版本的证据拆分)可作为代表排除交独立反查，不因同机构或两个权重已下载就先评分。

非作者先核 §2 的五项及 §3 的旧正文再索引、现行版史与稿卡冲突、官方发布与资产时钟三个层次。两条机构模型不因旧日已核过日期获得评分优先，也不因没有论文自动排除。后续筛选、证据、Books 判断由作者继续；本文件不能作为整日签收。
