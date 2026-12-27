# 2023-07-25：首批非作者准入

复核者：主协调（非当日报告作者）。对照 [前榜](https://web.archive.org/web/20230724001741id_/https://arxiv.org/list/cs/new)、[当榜](https://web.archive.org/web/20230724004811id_/https://arxiv.org/list/cs/new)、[第二存档](https://web.archive.org/web/20230724135542id_/https://arxiv.org/list/cs/new) 实际恢复 678 / 433 / 433 条。五个拟入选 ID 只在后两份 07-24 三段中，位次 #31/#77/#79/#86/#107；按公告归属，不用提交时间。stat 的 #29 归并为 #86；只签这批，不代 §6。

| 材料与锚点 | 准入结果和证据限制 |
| --- | --- |
| [UP-DP v1 §3/Table 1](https://arxiv.org/pdf/2307.11227v1#page=8) | 6 分。先用固定 BLIP-2 搭配提示构成选池表示，再在不同的固定 CLIP 视觉骨干上线性 probe。选池、预算及下游监督是三个对象；零样本 BLIP-2 底行另测，且 Caltech101 有混合结果。Table 1 主对照不得用作者汇总均值代同一列，跨域 Table 2 也不代表等池划分。 |
| [Chrion v1 §§3、6/Table 6](https://arxiv.org/pdf/2307.11339v1#page=10) | 6 分。Eq.2 将 PCIe 传输时间与 DAG 前驱就绪连起来，§6.2 的 LSTM 12 layers、batch 8、io 64、seq 96 对比 GPU/CPU/时延优先/显存优先，§6.4 是另一有负载实验。Fig.10 中逐增 CPU 分配在过界后可违反时延，不按全局最优或跨硬件净收益签。更正首批方法/结果书签：主要运行数据在 §6，不把 §5 算作实测。 |
| [Moment Probing v1 §3/Table 4](https://arxiv.org/pdf/2307.11342v1#page=8) | 5 分。Table 4(a) 的 GCP 不胜 CLS，CLS+GAP 亦退；论文的二阶近似与 CLS 组合较有用，非所有二阶都提升。MP+ 同时动 PSRP 的分支，Table 2 不解释为 probe 单因，也不推复原完整分布。 |
| [Single Attention Layer v1 §§2–4](https://arxiv.org/pdf/2307.11353v1#page=4) | 6 分。单位范数 query/key、固定随机 Q/K、ReLU 加权平均、只训练 value 侧以及标量输出是精确范围。Thm.2 是目标函数类与有限 head/sample 条件下的上界；Thm.3 仅在相应假设下分析偏移分布。不能宣称普通 softmax 单层可学任意序列关系。 |
| [Subject-Diffusion v1 §§3–5](https://arxiv.org/pdf/2307.11410v1#page=10) | 6 分。分粗空间条件与细参考，减少逐件 test-time 微调但有自动标注与统一训练。单/双物体数据比例的反侧：增强双物体组合改善双体读数同时单体 DINO/CLIP-I 下降，不能把各对象、数据比例和测量合并成无代价泛化。仅一般物体条件机制，不采用身份冒用方法。 |

抽核排除：#194 工业缺陷摘要明示是具体标注与描述任务，未提供基础模型系统差额。#66 确实有同名 [ACL Anthology 正式稿](https://aclanthology.org/2023.findings-acl.624/) 的早源信号；不因当天原榜出现就作首发，限定本次只比较期次/公开身份与可安全采用的评价边界，不读取攻击方法。#326/#414/#429 留给作者按明确改动处理，不按一条替换记录另计家族。
