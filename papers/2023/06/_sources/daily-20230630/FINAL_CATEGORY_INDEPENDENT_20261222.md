# 2023-06-30 Daily：末轮 6 项定点独立复核

复核者：07-12 作者，非 06-30 作者。复核日期：2026-12-22（北京时间）。仅判断三项新研究、两项纠错修订及一个排除，未重做宽榜、既有回执、其他来源或 UnitSpeech/Voicebox，也未作日级终验。拟采用位置与报告/Books 最终处置由当日作者决定。

## 公告与身份

从 [CS 同期榜](https://web.archive.org/web/20230629004734id_/https://arxiv.org/list/cs/new) 逐点定位 New #293、Cross #312、Replace #416/#444/#488。从 [eess 同期榜 00:48:12Z](https://web.archive.org/web/20230629004812id_/https://arxiv.org/list/eess/new) 实取 HTML，SHA-256 `e711931f9680dfd082fa9122303c266d1100155c087dc9f7a93e8c26eb5c9853`，与作者材料一致；榜头 Thu, 29 Jun 23 对应 #9/#10 均为 New。#312 与 eess New #10 是同一个 `2306.15824v1`，只计一个家族。#293 也在 eess 榜（#66），不重复计。日期为本窗公告，不当作全网首次公开或精确刊发时刻。

## 三项新研究

| 精确版和定位 | 独立准入与边界 |
| --- | --- |
| CS Cross #312 / eess New #10 [Confidence-based Ensembles of End-to-End Speech Recognition Models v1](https://arxiv.org/pdf/2306.15824v1#page=2)，§§2–4、Tables 2–5 | **准入。** 专家各自对同一音频产生假设及置信度，少量数据拟合的逻辑回归选一个专家，不融合 token 或投票。Table 2 五语言 VoxPopuli WER 为 9.57 对 XLS-R LID 10.53；Table 3 同一长音频子集只取 3 秒时，路由准确率反为置信度 90.63、XLS-R 93.45，组合 96.00（不是 WER）。Table 5 的 CORAAL 与 LibriSpeech 阈值对照直接显示两个域的 WER 取舍。多专家执行成本近线性增加，还需几秒音频，不能写成通用低延迟路由或证明置信度等于正确率。 |
| CS New #293 [Cascaded encoders for fine-tuning ASR models on overlapped speech v1](https://arxiv.org/pdf/2306.16398v1#page=4)，§§2.3、4.1–5、Tables 1–2 | **准入。** 级联复用单说话人声学编码器，接多说话人 mask，联合保留单标签与多标签 RNN-T 目标；预训练声学编码器来自另一路 150k 小时非重叠语音，不是纯从头同预算对照，也不要表述为冻结。预训练级联 WER 单人/重叠 **16.5/21.3**；MT-Baseline **20.4/23.1**，从头级联 **17.9/22.6**，单人 150k 基线 **16.4/48.1**。重叠来自两条单人音频模拟；MT-SAD 条件解码行只给平均 WER 19.0，未分报两个人口的 WER 或实测端到端时延。 |
| eess New #9 [Scaling Laws for Discriminative Speech Recognition Rescoring Models v1](https://arxiv.org/pdf/2306.15815v1#page=2)，§§2–3.4、Figs. 2–3、Eq. 5 | **准入。** 固定一遍 RNN-T 的 n-best，二遍只重排；归一化 WER 是距该候选集 oracle 的剩余误差比例，非原始 WER/百分点。随机初始化在所测数据受限区间随数据变大而改善，未显示尺寸带来的明显收益；从预训练微调才显示此区间的尺寸收益。5M/17M/170M/700M 明确**不含 embedding**。Fig. 2 用小时，§2.3 文字另把 split 与 utterances 混写；避免把 95,300 写成确定的话语数，若引横轴按图标小时。系固定第一遍与内部英语数据的经验拟合，不推广为端到端 ASR、任意数据区间或成本定律。 |

## 两项重要纠错与一个排除

| 精确版和定位 | 独立处置 |
| --- | --- |
| CS Replace #416 [Auto-AVSR v2](https://arxiv.org/pdf/2303.14307v2#page=4) → [v3](https://arxiv.org/pdf/2303.14307v3#page=4)，**LRS3 Table 4** | **纠错准入，不重复评分。** 改的是外部 **AV-HuBERT [7]**（1,759 h）对比行的 WER：A **1.5→1.3**、A+V **1.3→1.4**。不要把它叫作 Table 1 的伪标签标注器对照；Table 1 没有该修改。作者同表自家 3,448 h A **1.0**、A+V **0.9** 均不变；这是两个外部基线差额的更正，不是新模型、新标注算法或重训收益。 |
| CS Replace #488 [3D-Speaker v1](https://arxiv.org/pdf/2306.15354v1#page=5) → [v2](https://arxiv.org/pdf/2306.15354v2#page=5)，Table 6（另查 Table 8） | **纠错准入，不重复评分。** Table 6 中 ECAPA-TDNN 的 `EER% / minDCF`：Cross-Distance **14.53/.913→12.26/.805**，Cross-Dialect **12.26/.805→14.53/.913**，恰是两轨成对交换；Cross-Device **8.87/.732** 不变。CAM++ Base、ERes2Net Base/Large 的部分 EER 也改变（如 Large 的 dialect **11.9→11.97**），不要写「只有 ECAPA 变动」或断言全是标准四舍五入。Table 8 对 RDINO 改报两位小数（20.41/21.92/25.53），minDCF 不变，增补了 minDCF 评价参数。核心是修正轨道基线，非发布新评测或证明模型改善。 |
| CS Replace #444 [Human-Aligned Calibration for AI-Assisted Decision Making v1](https://arxiv.org/pdf/2306.00074v1#page=3) → [v2](https://arxiv.org/pdf/2306.00074v2#page=3)，Fig. 1、Eqs. 2–3、Definition 4、§6/Table 1 | **排除本次修订。** 独立渲染两版第 3 页：Fig. 1 重绘、增加示例图标与置信度标签，变量和箭头均未改变。定点 PDF 对照确认 SCM 公式、human-alignment 定义、EAE/MAE 公式和 §6 实验口径、Table 1 数值不变；可见正文差异是浮动内容/脚注换页与一处标点。没有纠错或新实证，不重收旧方法。 |

上述结论仅签这六项的局部准入/排除与证据。两项修订只支持更正报告的版本事实，不形成 Books 机制增量；三项新研究的采用范围不超出上表。未改日报、Books、学习进度或其他日期。
