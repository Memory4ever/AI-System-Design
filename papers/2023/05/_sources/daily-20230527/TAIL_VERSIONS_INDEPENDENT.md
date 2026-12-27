# 2023-05-27：当窗 Cross 与七组 Replace 独立核对

非日报作者主协调。定点处理 DISCOVERY 中 #426、#494、#534、#536、#540、#541、#577、#582，不替代其它候选的逐项核查。

| 对象 | 原件读回及处置建议 |
| --- | --- |
| #426 RAND [v1](https://arxiv.org/pdf/2305.15536v1) | [唯一 v1](https://arxiv.org/abs/2305.15536v1) 提交 05-24T19:45:56Z，过同期 14:00 ET 周三截止，最早 05-26T00:00Z；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.15536) 的 `arxiv.content`、findable、`registered=2023-05-26T01:00:15.000Z` 给上界，两者均为北京 05-26。Cross 是佐证，不单独作首次公开。§§3–5/Appendix §7.1 Table 8：用权重的通道范数同时定义量化尺度和训练约束，减少 outlier 与步长脱节；WMT14 EN→FR、约 65M Transformer base、对称 per-channel INT4 权重，STE 不加范数为 39.9 BLEU，加范数 40.1，全精 40.5；PQN 不是每行都更好。主要证据为语音与窄翻译，不能推出 LLM kernel 加速或新 serving 机制，2+2+2，标准完成、仅报告。 |
| #494 DSKD [v1](https://arxiv.org/pdf/2202.07846v1)→[v2](https://arxiv.org/pdf/2202.07846v2) | v1 已有浅层蒸馏和主要 ablation，v2 汇入 TinyImageNet、额外图像分类器对照与浅层辅助头细分。该差额验证原有应用配方在另一常规视觉分类数据集，不测基础/语言模型或改变大模型软监督解释；不再计原机制或展开普通视觉应用。 |
| #534 QDT [v3](https://arxiv.org/pdf/2209.03993v3)→[v4](https://arxiv.org/pdf/2209.03993v4) | 原有动态规划重标回报及 Algorithm 2，新增 Table 15 才直接反验一致性重标：普通简单环境 42.2±6.3 对移除时 29.7±13.8，而 walker2d-medium 71.3±2.4 对 80.2±10.8，复杂环境仅三 seeds；新增 Table 5 也区分折扣与任务视野。可收重要修订，仅报告轨迹训练的受限反侧，不声称等同 LLM preference/reward pipeline。 |
| #536 Code as Policies [v3](https://arxiv.org/pdf/2209.07753v3)→[v4](https://arxiv.org/pdf/2209.07753v4) | 核对已有闭环与良性 HumanEval Table II；同一分解和候选设置未补实质算法或新可比结果。v4 篇末删减/排印不当新机制；不采用物理操作细节。 |
| #540 Temporal Video Grounding [v1](https://arxiv.org/pdf/2209.13359v1)→[v2](https://arxiv.org/pdf/2209.13359v2) | v1 已给 BERT、adapters 与全调，v2 新 RoBERTa/DeBERTa 与实际 Table 7 训练/评估时间。后者普通 DORi 三套数据的各自读数方向不同，例如 DORi+Adapter 对全调的 ActivityNet 训练值 6704 与 7415 秒、对应评估 1040 与 1405.75 秒；源表仍跨独立训练配置，保持训练和推理结果分开。收重要修订，仅报告受测定位负载与参数数不能代表运行时间，不扩泛。 |
| #541 Log-precision logic [v3](https://arxiv.org/pdf/2210.02671v3)→[v4](https://arxiv.org/pdf/2210.02671v4) | v3 已给 uniform circuit 到 FO(M) 的主构造；v4 §3.2 Proposition 1 增加所定义 float 及最近表示下均匀概率向量的精度阈值，§4 Theorem 2 固定参数和常深度条件另核。新的是表示数值边界，不是所有有限精度实际 kernel 的观测或实测长度上限；收理论重要修订，仅报告并保参数/浮点表示条件。不涉及密码学用途。 |
| #577 Hierarchy-CLIP [v1](https://arxiv.org/pdf/2212.01758v1)→[v2](https://arxiv.org/pdf/2212.01758v2) | v1 Table 2 已有 ImageNet 68.48→68.86 和层级编辑，不重复。v2 Table 4 将同 ensemble 对照扩至多个域，ImageNet-R full 60.21→60.62，Sketch full 48.52→48.26，v2 full 62.02→62.00；不是普遍增益。新实证主动限制迁移，收重要修订仅报告。 |
| #582 RVT [v2](https://arxiv.org/pdf/2212.05598v2)→[v3](https://arxiv.org/pdf/2212.05598v3) | Table 6 与 Supplement 的加载、反传窗口和算量对照在 v2 已有。v3 不形成新的状态组织或可比实验，不重计。 |

日期采用当窗官方原榜和各自精确版本记录。结论：以上逐项通过有界复核；新增 1 个 v1、4 个重要修订（作者采纳且正文无变化时可复用本回执），其余不重计。
