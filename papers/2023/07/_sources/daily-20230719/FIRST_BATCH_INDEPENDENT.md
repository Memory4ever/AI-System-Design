# 2023-07-19：首批准入、确版与原榜复核

复核者：本轮主协调（非本日作者）。以北京时间 07-18 为唯一窗口，实际另取[同期 CS 保存体](https://web.archive.org/web/20230718011816id_/https://arxiv.org/list/cs/new)，复算 928 个事件、ID 顺序摘要 `c112cce9bc3d6872c5bb4f9cf8fef05a8b52893ba7ee31d9e7611c1c3cfe6940`，与作者记录一致。具名排除同样核原榜，不用提交头日期裁窗。此回执不是来源总覆盖、Books 或整日验收。

| 当窗原件 | 独立准入与必要边界 |
| --- | --- |
| [#86 Think-on-Graph v1](https://arxiv.org/html/2307.07697v1#S3) | 入，`2+2+2=6`。§§2.1–2.2 将搜图动作分到关系和实体，控制搜索宽/深；§3.3 从 1,000 剔除 5 个无法完成 SPARQL 或缺名字事实的样本，报告 995 个，Freebase、gpt-3.5-turbo、宽/深各 3。Table 1 的路径检索条件和直接 IO/CoT 不同；EM 不认证留存路径忠实性，更不是访问权限。 |
| [#90 CPET v1](https://arxiv.org/pdf/2307.07705v1#page=6) | 入，`2+2+2=6`。先在未压缩模型取得训练好的 task adapter，再在压缩底座比较是否另需恢复模块和蒸馏。Table 2 的 20M/120M 是训练参数；Table 3 混合压缩里 SQuAD EM 上升但 F1 90.6→90.5，Table 4 的 UP 消融在加入蒸馏后 88.1→87.6，不报所有组件/任务单调有效。体积表和阶段收敛不等同完整训练壁钟、线上时延和吞吐。 |
| [#257 Quantized Abilities v1](https://arxiv.org/pdf/2307.08072v1#page=4) | 入，`2+1+2=5`。同底座不只比较 WikiText PPL，还看有无示例、CoT、AutoEval，在不同任务里 4-bit 并非等价无损；Table 1 中 65B 的 16/8-bit 缺值，不替补比较。AutoEval 是 GPT-3.5 当裁判、分母随可用条目变化；模型位数、设备内存和表列 tokens/s 分列，不做通用 4-bit 结论。 |
| [#501 RetNet v1](https://arxiv.org/html/2307.08621v1#S2.SS1) | 入，`3+2+3=8`。同一衰减 retention 的全序列、递推外积状态和块内/块间分解成立于状态定义，不等低精度下逐位相同或通用 softmax。保持头数和状态矩阵维度才是单 token 的序列长度常数；训练 Table 4 是 8×A100-80GB、8K、chunk 512、较大尺寸含 TP，Fig. 6 用 6.7B 同设备评推理，不混作者以 MI200 训练的语言模型对照，不以有界状态保证记忆召回。 |
| [#530 FlashAttention-2 v1](https://arxiv.org/html/2307.08691v1#S3) | 入，`3+2+3=8`。支持精确语义保持下对 softmax 非矩阵工作、序列并行 thread blocks 与 warp 间共享内存分账。§4.1 的 head dim 64/128、16K batch token 与 §4.2 的 8×A100-80GB GPT 1.3B/2.7B 的 2K/8K 不能合并；Table 1 225 对 175 是 2.7B 8K 与 FA1，正文误将该参照再写作 FA2，按表正列。H100 的同实现无 TMA，只是另测内核，不能签 decode 或净 SLO。[作者原发](https://crfm.stanford.edu/2023/07/17/flash2.html)与 CS 同机制，分发日期链只给当窗约束，不拆新家族。 |
| [#899 Speech-LLaMA v2](https://arxiv.org/pdf/2307.03917v2#page=4) 对 [v1](https://arxiv.org/pdf/2307.03917v1#page=4) | 收重要修订、不重新评分。两版训练描述 12→14，v2 新列 EN/AR 并明确 CTC 预训练 14；各 PDF 第 5 页 Table 1 主比较未增语言，E5 26.0、B1/B2/D1 20.7/21.4/20.3 不变。修正训练/评估条件即可，不大修机制或宣称新数据收益。 |

分层抽样和带信号排除：#6 仅牙颅应用；[#221 通用推理综述](https://arxiv.org/pdf/2307.07982v1) 取摘要和引言、分类结构，当前没有可证明新通用设计边界的同案对照，不逐读整份综述。#245 [SEED 项目原页](https://ailab-cvc.github.io/seed/index.html)有 07-16 初版、给出技术机制并链接代码与模型；不因 07-18 列表记录再收同一制品，但项目日期也不能单独证明报告 PDF 在 07-16 可取；若确版有实质新增，另按事件比较。#901 [官方 v2](https://arxiv.org/abs/2307.04251v2)已标撤回且无 PDF，不评分或拿 v1 补技术主张。未代作者研究剩余主题、机构停点或 Books。
