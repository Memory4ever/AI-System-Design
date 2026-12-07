# 2024-01-03 Daily：第 28–40 项独立证据

复核者：本对话 Codex，非本日报作者。复用[上一批](INDEPENDENT_EVIDENCE_10_27.md)已经重放校验的 01-02 原榜及窗口，逐项重对下表榜位、确版证据和报告应用边界。两项重要修订深入核受影响部分，十一项 5–6 分标准核核心机制、对照及限制。下列均在当窗、只报告，不改日期或 Books；来源与最终报告另验。

| 原序/榜位 | 对照与采用 |
| --- | --- |
| 28 / N304 | [CosMo v1 §§3、5/Table 4](https://arxiv.org/html/2401.00849v1#S5.T4)：在语言模型层之间接对比目标，保自回归输出；18M 子集的长度 128/192 每迭代 6.5/9.3 s，部分任务反退，文本和跨模态数据移除是其他实验。不要用迭代时间推等步、等 token、等端到端预算或泛化。 |
| 29 / R479 | [TCVE v1](https://arxiv.org/html/2308.09091v1)已有时空连接；[v2 §V-D/Table III](https://arxiv.org/html/2308.09091v2#Sx5) 才分别移除 temporal attention 和 3DConv。完整和两路的帧一致/文本对齐为 94.44/27.58、93.51/27.41、93.92/27.04；同测试群体皆退但侧重点不同。不宣称完全解耦或实测速率。 |
| 30 / R536 | [w2v-SELD v1](https://arxiv.org/html/2312.06907v1#S6.T2) 对 [v2 Table 2](https://arxiv.org/html/2312.06907v2#S6.T2) 的 w2v-SELD-FramePred、LS-960 行：ER .17→.14、F1 90.27→91.5、LE 5.90→4.8、SELD .09→.08，FR 91.66 不变。v1 的其他表已出现后组值，不许可把新数值叫第二次训练、可复现性证明或迁移对照。 |
| 31 / N15 | [OCR Scaling v1 §4/Tables 4–5](https://arxiv.org/html/2401.00028v1#S4.T4) 的 TrOCR 四规模固定 MJ/ST，与 PARSeq 的合成训练集规模不是同一变量。前者 benchmark 平均 81.93→90.94；后者 REBU-Syn 96.85→97.06，IC15 92.27→91.66。不是 iso-FLOP 或通用 VLM 缩放。 |
| 32 / N40 | [LLM-ASSIST v1/Table 2](https://arxiv.org/html/2401.00125v1#S3.T2)：既有规划器保持执行约束和在线反馈；普通仿真 reactive 综合分规则/较自由/参数受限为 91.79/90.32/92.20。独立方案子集不能补同口径实际道路验证，只保留建议与执行接口分责。 |
| 33 / N46 | [Causal Reasoning v1 §4.3/Table 4](https://arxiv.org/html/2401.00139v1#S4.T4)：分别移除数值数据与变量语义，GPT-4 Galton 的 1.00/1.00/.33 是此任务人口；复测的 pairwise discovery 是另一指标。换变量名也改变表述，不据干预测试证明模型内有或没有因果机制。 |
| 34 / N53 | [ReasoningLM v1 §3、Table 3](https://arxiv.org/html/2401.00158v1#S5.T3)：CWQ Hit@1 完整 69.0、无结构注意力 40.5、无图适配训练 55.2，WebQSP 则 78.5/68.5/67.5。结构输入已给定，并非模型从任意文本恢复结构，不外推到因果选择。 |
| 35 / N87 | [Speech Synthesis v1 §3.2/Table 1](https://arxiv.org/html/2401.00246v1#S4.T1)：只取常规语音分工和总体 WER。Strategy I 同列 4.39/9.61/3.91，分别为 baseline、直接适配和表示增强；候选多次选择的 Strategy II/III 不混测。不同适配预算与评价分母不能支撑语音能力普遍排名，不采用个人声音复现。 |
| 36 / N93 | [COMMA v1 §§3–4/Tables 2、4](https://arxiv.org/html/2401.00268v1#Sx4.T2)：冻住 CLIP，跨模态提示和基座表示约束分开消融，完整 79.04；跨数据集均分可升 66.30→66.84 而 Food101 86.20→85.87。只在约定的少样本条件下报告。 |
| 37 / N129 | [EMAGE v1 §4、Table 6–7](https://arxiv.org/html/2401.00374v1#S5.T6)：同 BEATX 累进消融中，最后加入部分 masked hints 使 FGD 6.833→5.423，但 LVD 8.715→9.015；增加部分身体标注的训练和条件接口是另一变量。不能从指标平均值换成物理同步或机器人迁移保证。 |
| 38 / N174 | [Local ViT representations v1 §4/App. Table 2](https://arxiv.org/html/2401.00463v1#A1.T2)：一套 MAE 的 Cityscapes patch 近邻 .058 与线性读出 .375；剔除高方差分量得到 MAE200，近邻 .295，但没有等价的 MAE200 线性行。保留表示度量和读出方法的分责，不推广删分量。 |
| 39 / N271 | [LogicAsker v1 §4.2](https://arxiv.org/html/2401.00757v1#S4.SS2)：第一次 2,080 条、六模型准确率 31%–93%；再为各模型最弱的十类各生成十题，6%–75%。复测分母经首轮选择，不能当全量或生产错误率。 |
| 40 / N272 | [FactChecker v1 §4/Table 4](https://arxiv.org/html/2401.00761v1#S4.T4)：用人工审判分器，sentence transformer / ChatGPT precision 78.2/100、recall 97.9/65.5。是对 grader 的局部校准而非答题者正确率，图事实、语言与知识库覆盖另计。 |

书稿相邻结论已掌握：Ch23 读出与表示需分层，Ch24 生成目标和读出口径，Ch66 独立验证、条件变化与 proxy。上述多为特定台架、旧模型或数据切片，未证能取代这些判断，也不构成新通用设计。不以本批签整日。
