# 2023-02-15 Daily：实际报告独立复核

复核者：本对话协调者（非本日报告作者）。在[独立准入](ADMISSION_COORDINATOR.md)之后复核实际报告 §2–5。复用本窗的确版联合时间界和精确排除记录；没有移动日期，没有将无法恢复的 Tue 14 Feb 原榜或其他历史机构目录写成完整覆盖。

- [文字游戏表3](https://arxiv.org/html/2302.05507v1#S5.T3)：24.71% 与 33.34% 是跨游戏归一均值，内部聚合五 seed 和四个目标条件；各自最大列是 41.99%/52.09%，没有混用。仍依赖 Jericho 的模拟、oracle 有效动作及前缀数据。
- [CodeBERTScore 表1/3](https://arxiv.org/html/2302.05527v1#S4.T2)：确认人工偏好与功能正确性是两种数据和统计，CoNaLa 的 Kendall .470→.517 与 HumanEval 的 Spearman .395 不是同一比较；Java 反例及不代执行测试保留。[归因与流畅度 §4、§7.4](https://arxiv.org/html/2302.05578v1#S7.SS4)的 60/75/87 是特定人工标注的代理一致率，比较的是设定内对话历史/证据变动而非一个现役检索器。Ch76 已有实际证据交付责任。
- [CEIL 表6](https://arxiv.org/html/2302.05698v1#S4.T6)同表示下 SST5 改善、MRPC 反降，不能说近似 MAP 严格优；Ch74 的互补选择和单独验收已有所有者。[离散扩散 v1 表1/2、命题 4.1](https://arxiv.org/pdf/2302.05737v1#page=7)复点 10 步 IWSLT14 与 AR、QG 的 BLEU/ROUGE-L 反侧，非 wall clock、非随机轨迹等价；Ch24 的训练参数化/推断局部路由边界仍足。
- [VQ-WAE 表1](https://arxiv.org/html/2302.05917v1#S4.T1) CIFAR-10 的困惑度与较低 PSNR 并存，生成另训，不泛化自然语言编码；Ch23 已区分这些目标。[CMoA 表5](https://arxiv.org/html/2302.05936v1#S4.T5) EWC 与 CMoA 的遗忘均值 26.50/19.90、novel 均值 60.67/69.07，不代表每一步或所有未见域；保持仅报告。
- [Quark 表 I、IV-A 与表 II](https://arxiv.org/html/2302.05996v1#S4.SS1)分别确认量化精度、包含打包的模拟层级对比、物理实现估计，不混成实芯片时延或同精度保证；Ch49 的格式、代价与执行路径已覆盖。[多模态对比 Table 1](https://arxiv.org/html/2302.06232v1#S5.T1)确认不同扰动率的排序反转，保留线性/初始化局限，不改非线性对齐。
- [ReLUFormer 表2/6](https://arxiv.org/html/2302.06461v1#S4.T2)朴素 ReLU 不收敛、带尺度 ReLU 与语料/长度变化分别列明，Ch14 无需改动。[Model Grafting 表2、5](https://arxiv.org/html/2302.06600v1#S5.T5)的 TREC 64-shot 反例和继续学习 QNLI 的单任务差额均保留；不是不用原微调或自动得到对别的底座可移植的参数。
- [ControlNet v1 §4.3、Fig.27](https://arxiv.org/html/2302.05543v1#S4.SS3)及[窗前权重卡](https://huggingface.co/lllyasviel/ControlNet/raw/703a9194e2224a498d610a8384aa7edbb6dc24e3/README.md)复点同机制工件更早；窗内仅新增定性消融，未拿末半程关闭控制当普适比例，未采用后版或重报旧工件。

复点 [CR-CIM 跨界、具名排除以及旧索引反证](ADMISSION_COORDINATOR.md#确版)的隔离；没有将覆盖缺口、近邻目录和受限请求当零命中。§5 的外部保留项不支撑正文正面证据或 Books。未发现必须改书的缺口或仍可执行的验收步骤。

结论：通过。12 项实际证据、逐项 Books 处置、来源与影响性排除、终态恢复条件均已复核。
