# 08-20 · 后批九项证据复核

复核者：主协调者（非作者）。实际读回 §3/4 与下列固定原文；限新增的八项和一个重要修订，九项证据与仅报告处置通过。其中机制已有、比较人口不足或存在决定性反侧的部分不据此改 Books。保原日期，不代日级。

| 候选 | 原文与证据边界 |
| --- | --- |
| [Audio Flamingo Sound-CoT](https://arxiv.org/html/2508.11818v1#S5) | 配对 AQA 与相近标签分类不是同人群；AF2 表 6 64.47→53.95 一项是参考混合到单 CoT，不能以模型更换或混合数据变动推 CoT 单因果。 |
| [SFT Data Mixing](https://arxiv.org/html/2508.11953v1#S5) | 小配方拟合、目标配方选型及真正下游评估不同；Tulu3 Llama3.1-8B 表中 50.1→50.4 与 IFEval 54.5→48.2 并存。0.66% 属相对配比损失，不是任务质量。 |
| [Diffusion Inference-time Search](https://arxiv.org/html/2508.12361v1#S5) | 同 NFE 的 SDXL 表 2 GenEval 64.01→66.55、HPS 0.3132→0.3112 分向；预算不含奖励、粒子状态与完整延迟的等价保证。 |
| [Wireless HLM](https://arxiv.org/html/2508.12590v1#S4) | 同 k=7 的表 I 上传 0.96%→25.78%、BERT 84.9→87.0、吞吐 .52→.41；模拟上行、同机 3090，未上传位置本地提交。保近似分流，不等 exact 或任务正确。 |
| [ToolACE-MT](https://arxiv.org/html/2508.12685v1#S5) | 良性离线数据评价；固定 8,000 条验证通过训练数据，275k→188k 是同报告的 API 调用数口径，mini 另一组需更多。过程与成功终态不能互换，不采用工具操作。 |
| [DanceMoE](https://arxiv.org/html/2508.12851v1#S4) | 迁移实测 7.48→6.73 秒是一台四卡分三个逻辑节点的限速网络及指定切换负载，不是 4–256 GPU 模拟的同一实测。负载预估、权重搬运、选择时钟仍分别付费。 |
| [Compact Attention](https://arxiv.org/html/2508.12969v1#S5) | 单 H800 Wan2.1 的 Table 1，1092.168/1200.148/663.824 是原表 latency 列而非独立 kernel。保画质分项正反、mask 搜索未进表以及其他模型不可外推。 |
| [PC-Sampler](https://arxiv.org/html/2508.13021v1#S6) | Fig.3 MBPP 33.96→43.79/42.39 分别是两项单组件。同名步数不是同实际模型执行和墙时；位置偏置的跨任务反侧不足以立通用提交门。 |
| [Quantization Hurts Reasoning v2](https://arxiv.org/html/2504.04823v2#A2.SS1) | v1 无 Qwen3-8B，v2 Table 5 把 weight-only/仅 KV 的新增人口分开；平均相同的 4-bit KV 还有任务方向与样本间变化。解码上限不代真实成本，不重评分、不动已有日期。 |

另独读 [Rubric Anchors v1 固定 PDF](https://arxiv.org/pdf/2508.12790v1#page=18) 附录 C 及 §4 的评价设定：PDF 20 页，C 的风格评价要求和定性输出不能替相同底座、语料与训练预算下仅切换 rubric 的支持。语言输出示例显示可规定风格，并不足以新增超出既有 rubric 评分的系统决策，关闭这条候选提议。不是正文不可访问，也未据文章规模或同任务效果较小排除。
