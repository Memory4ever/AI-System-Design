# 2023-06-29 Daily：独立首批准入

复核者：主协调，非日报作者。用当期 [00:48:03Z 的官方榜快照](https://web.archive.org/web/20230628004803id_/https://arxiv.org/list/cs/new)核六个 New 的位置与精确版本；前一期和本期不混用。解析的范围和已打开题摘见[发现记录](DISCOVERY.md#首批独立校准请求)，不称 505 条逐项已审。

- #39 [任务多样性 v1](https://arxiv.org/html/2306.15063v1)通过。§3.2–3.3/Figs.5–6 对离散经验 Bayes、ridge 和模型轨迹，中间边界随显式 weight decay 变，增 embedding size 还有同步改变 head 数的条件。只采固定合成回归族和相应阈值，不称所有 ICL 必发生同一相变。
- #46 [Supportive Pretraining Data v1](https://arxiv.org/html/2306.15091v1)通过。§2–3 用目标任务的 few-shot 与对照信号选继续预训练子集，随机同量子集是关键基线；稀有词和长程难度是这次筛出的属性，不是操纵这些变量已证明因果。先核选择/评估人口与总计算，不能由摘要倍率认为放之四海。
- #88 [Shikra v1](https://arxiv.org/html/2306.15195v1#S5.SS2)通过。§5.2–5.3 为归一化小数文本（通常三位）和输入输出两侧，区别另一工作引入特殊坐标 token；投影和多任务标注为成本。定位解析、问答内容与可执行性分验，不能写成无需训练、无监督定位或真实空间权限。
- #161 [Arithmetic Transformers v1](https://arxiv.org/html/2306.15400v1)通过。§3 与 §5.2/5.3 Figs.4–5 区分加法相对位置和对乘法实际提供长样本；只覆盖偶数长度不等推广到奇数，训练有该长度不等完全未见该尺度。作为合成算术长度反例，不外推通用推理。
- #229 [Position Interpolation v1](https://arxiv.org/html/2306.15595v1)通过。§2/3/Table 3：原 RoPE 坐标区的线性插值、长域适配和短任务回归是三件事。LLaMA-7B 零步 16k 的 PG19 困惑度 112.13，1000 步为 6.83；不能把窗口 API 或一次 passkey 认作免适配或一般任务支持。v2 日窗另由替换榜判断，不从提交时钟倒填。
- #251 [SparseOptimizer v1](https://arxiv.org/html/2306.15656v1)通过。§3、§4.2 把优化时的结构稀疏与 TVM 对应 BSR 路径联立，block 形状和消费算子是实际选择；仅存零不提供耗时保证。性能、质量、硬件和 precision 各用原对照，不能把有限 BERT/ALBERT 说成任意 LLM。

排除抽样：[FM × FL v1](https://arxiv.org/abs/2306.15546v1)完整题摘只提出动机、挑战和方向，未给新可证设计；[LM4HPC v1](https://arxiv.org/abs/2306.14979v1)是 HPC 任务的模型接口与运行应用，没有当前待采纳的训练、推理或调度机制差额。按上述限制保排除。可以推进标准/深入证据、Books 和其余主题；本回执不签候选表冻结、所有来源或日报通过。
