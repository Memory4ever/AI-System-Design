# 2023-06-29：16 家族已有稿的中段独立复核

复核者：本轮主协调（非本日作者）。复用[首批独立准入及原榜](FIRST_BATCH_INDEPENDENT.md)，与本日 §3/§4 的现文对读；不代作者剩余主题和终稿。日期为北京时间 2023-06-28。与首批重叠项只看新增证据条件及 Books 决定，不重做准入。

| 窄范围证据 | 复核结果 |
| --- | --- |
| [任务多样性 #39](https://arxiv.org/pdf/2306.15063v1#page=4)、[ORCA-ICL #46](https://arxiv.org/pdf/2306.15091v1#page=4) | 合成回归分布与训练任务库、有效迭代条件保留，不升为通用阈值；ICL 固定指导任务挑选，与验证对照、跨任务反侧和零样本限制分开。仅报告，联系 Ch8/27 的既有口径。 |
| [Shikra #88](https://arxiv.org/pdf/2306.15195v1)、[算术 #161](https://arxiv.org/pdf/2306.15400v1) | 暂不以少 token/少模块、直接作答及标注 CoT 的差值推系统收益。乘法长例训练已见且反复消费，不能称纯外推或更少算力；各只作有限对照。 |
| [PI #229](https://arxiv.org/pdf/2306.15595v1)、[SparseOptimizer #251](https://arxiv.org/pdf/2306.15656v1) | 可复用 Ch13 插值和长短回归、Ch49 的稀疏支持到实际执行；BERT CPU 的两个块形状不同，不能单归 AVX2。PI v2 旧模板行不构成重要新机制，不改日期。 |
| [WinoQueer #44](https://arxiv.org/pdf/2306.15087v1#page=8) | 入，5 分，仅报告。295 是问卷受访者、16 是 Table 6 的微调模型数，平均 8.07／12.60 是作者所报模型内差值，单模型可反退。作者将子组反侧写成 Figure 3 不妥：否定子组的来源是正文 p.8 讨论和 **Fig. 1**；只修图号，不改判断。 |
| [LeanDojo #241](https://arxiv.org/pdf/2306.15626v1#page=9) | 入，6 分，仅报告。Table 2 的两种切分和无检索对照所报数值可定位；可见前提由 Lean/mathlib 上下文而非检索时全库提供。不开相关安全范围以外的目标，不把固定形式库成功率当通用工具/事实可靠性。 |
| [SSD-LM #355 v2](https://arxiv.org/pdf/2210.17432v2#page=7)、[SpikeGPT #392 v4](https://arxiv.org/pdf/2302.13939v4#page=11) | 都是真实新对照，不申请旧家族再评分。SSD 的 v2 Table 2 切片和 GPT-Neo-1.3B PPL 查到，半自回归 block 和初始化不是变量控制；Spike 的 WikiText-2/103 PPL 方向相反，v4 Table 1 的 SynOps 非速度/功率，保受测有限结果。 |
| [LTRGR #97](https://arxiv.org/pdf/2306.15222v1#page=6)、[CoLeS #113](https://arxiv.org/pdf/2306.15268v1#page=5) | 均入，6/5 分，仅报告。检索联合损失的 Table 3 在另一 cutoff 反向，限制泛化。表 5 的 BERT 两组 0.59/0.70 与 23 个词、17 个同向集合的探索是不同对照，现稿有分开。 |
| [BigToM #178](https://arxiv.org/pdf/2306.15448v1#page=8)、[IDOL #115](https://arxiv.org/pdf/2306.15273v1#page=8) | 均入，5 分，仅报告。BigToM 表 2 把有/无初信念分开，人评只测部分条件，前向联合 .97/.90 不能替后向 .40/.40 或真实人际因果；IDOL 的 LCP 与普通 MLM 同表存在反侧，不把继续预训练的分类分数说成生成推理。 |
| [PoseDiffusion #258](https://arxiv.org/pdf/2306.15667v1#page=8)、[RO-ViT #423 v2](https://arxiv.org/pdf/2305.07011v2#page=5) | 前者入，6 分，仅报告，Table 1 的 CO3Dv2 20 帧四格以同架构比较几何项，非帧率、真实传感和后续控制。后者重要修订、仅报告，v2 加 LAION-2B、ViT-L/16 下罕见类 AP 32.4 与全类 AP 32.9 不按同方向外推，不再次采用 v1 机制。 |

待作者修 WinoQueer 图号并处理已点明的后续主题及边界；其余已核 16 项证据/Books 处置可复用，不因后续补查而重开。
