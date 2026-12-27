# 2023-07-28：四项新增材料独立证据复核

复核者：非 07-28 报告作者。只核这四项的原榜、准入和必要证据，不签日级覆盖、Books 或 §6。

实际读 [CS 00:47:25Z](https://web.archive.org/web/20230727004725id_/https://arxiv.org/list/cs/new)及[复对 15:34:34Z](https://web.archive.org/web/20230727153434id_/https://arxiv.org/list/cs/new)、[eess 01:19:01Z](https://web.archive.org/web/20230727011901id_/https://arxiv.org/list/eess/new)、[stat 01:31:07Z](https://web.archive.org/web/20230727013107id_/https://arxiv.org/list/stat/new)原始 HTML，均为 Thu 27 Jul。北京 07-27 窗的 UTC 范围为 `[2023-07-26T16:00:00Z, 2023-07-27T16:00:00Z)`。四个 ID 各有一个 New 主榜事件，Cross-list 不重计。不使用当前默认版本补写 v1 的结果。

| 原榜与精确证据 | 独立判断与必要反证 |
| --- | --- |
| CS New #261 / eess Cross #44，[WavJourney v1 §§3–5](https://arxiv.org/pdf/2307.14335v1#page=6) | **2+2+2=6，标准证据通过。** 可采用的是中间结构对轨道和先后/叠加关系的约束；脚本符合结构、组件能合成与最终时间关系正确是三件事。§4.2 是从 AudioCaps 挑复杂字幕的少量案例，与 AudioLDM/Tango 比的是该示例中的事件和次序，不是全部 46,000 对、盲听量化或拆解机制的单因果。v1 §5 明说音乐节拍/和声不一定协调，多组件生成增加时间；不继承后来版本的故事基准或主观评测。限一般音频编排，不采用执行流程、网络权限或身份模仿。 |
| CS New #186 / eess Cross #37，[CIF-Transducer v1 §§2–4、Tables 2/4–6](https://arxiv.org/pdf/2307.14132v1#page=3) | **2+2+2=6，标准证据通过。** CIF-T 保留 encoder、predictor、joint 的分工，用连续累积发放把音频压到目标符号长度，再用于监督；这是替换对齐路径与 RNN-T 损失，不是移除整个 transducer 或所有辅助损失。AISHELL-1 同 35M 行为 4.6/5.3 对 4.7/5.3，基线已有 CTC/LM 辅助；130M CIF-T(L) 的 4.1/4.3 混合了尺寸和模块改动。Table 4 的同参数单卡训练是 CIF-T 在 batch 72 可跑、96 不可，Torchaudio RNN-T 在 16 可跑、32 不可；这是所测内存边界，不是速度或线上延迟。Table 5 才逐项增 UGBP、Funnel-CIF、Context Blocks，不能把完整质量增量都给换损失。 |
| stat New #9 / CS Cross #280，[Score MCMC v1 §§3–5、Table 1](https://arxiv.org/pdf/2307.14012v1#page=8) | **2+2+2=6，标准证据通过。** 固定噪声时间的路径积分近似供接受量使用，需考虑内部 score 求值；复用已算位置也不证明全流程无成本。二维乘积实验的 score U-HMC 为 3.39±0.77、HMC-5-line 为 2.68±1.20，HMC-10-line 回到 2.87±0.89；是含训练和采样的十次运行均值±标准差，不签统计显著。组合是乘积而非混合；学习到的 score 可能不是保守场，路径/离散误差不支持精确接受率或任意高维正确性。 |
| stat New #7 / CS Cross #273，[MEB v1 §§2.1–2.5、Cor.2.1/2.2](https://arxiv.org/pdf/2307.13916v1#page=9)、[App.C Thm.C.1](https://arxiv.org/pdf/2307.13916v1#page=21) | **2+1+3=6，标准证据通过；正文须补全定理口径。** 二动作线性模型中只能看到带加性误差的上下文；按动作直接减测量协方差仍有选择偏差，因动作依赖带噪观测。理论要求误差零均值且独立于既往历史、相应有界条件及设计矩阵最小特征值下界。已知协方差时，固定最低探索率的裁剪基准上是 `O(√(T(d+log T)))`（另有探索率及特征值因子）；对不裁剪的贪心基准，App.C 另用递减探索，界含 `T^(2/3)√(d+log T)`，不应把裸幂次当完整界。两个基准均以带噪上下文作选择，不是看见潜在真上下文的 oracle。估计协方差要再加误差累积项，不保证任意估计器维持同率。 |

四项均限报告证据。不代表其余 Replacement、机构停点或本日全部排除已经复核。
