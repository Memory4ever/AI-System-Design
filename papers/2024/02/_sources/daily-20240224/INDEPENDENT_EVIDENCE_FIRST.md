# 2024-02-24 Daily：首批独立证据及 Books 判断

复核者：主对话，非 02-24 作者，2026-12-03 北京时间。沿用[首批准入](INDEPENDENT_FIRST.md)，逐项对读[报告 §3–4](../../24/README.md#3-候选与判断)的五条和下面的确版位置。本批证据、Books 处置通过，不代表其余来源完成或整日通过。

- **RSD，已有覆盖。** [v1 §§3、5/App. C](https://arxiv.org/html/2402.14160v1#S5)区分固定草稿深度与假定同数验证 token，二者均不等实际 A100 时延；XSum/70B 在 6/10/14 档 RSD-C 的 block efficiency 低于普通 SD，不能将两树机制混称都获益。严格递归验证随实际提议顺序条件化，非输出逐 token 重放。[Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md)已明确无放回兄弟节点、按 draw order 恢复分布、接受与正部残余；这次不重复。
- **T-Stitch，已有覆盖。** [v1 Tables 7、8、10](https://arxiv.org/html/2402.14167v1)的 9.9/10.0 s 搭配 FID-5K 10.06/27.61 是 DiT-S/XL 顺序对照；3166/3296 MB 与 16.5/9.4 s 是另一个驻留台架，2 步 LCM 21.98→23.96 再单独读。相容模型在同一噪声轨迹交换职责，不保同分布，阶段代价必须与驻留一起计。[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的 FlowBlending 段已写按阶段换容量并验 latent/time/condition 与净费用；本例的无需再训练与受限次序反侧只留日报。
- **Tug-of-War，仅报告。** [v1 Table 4](https://arxiv.org/html/2402.14409v1)的 51.38→50.34 EM、56.61→58.07 recall 是同一 TriviaQA-Inco/LLaMA2-7B 切片，不适用于全方法或生产；报告没有把重复内容当独立来源，也没有提取可操作的诱导、干预或复现。保重新推理费用和闭源可用性未证。
- **My Answer is C，已有覆盖。** [v1 §§3–4/App. A](https://arxiv.org/html/2402.14499v1#S4)确认 85%/32.1% 为同模型不同提示例下读出的 C 标签比例，不能标正确率。抽取器 2,070 人标与测试准确率不代第六模型或任务得分；低约束下 Mixtral 熵反侧也保留。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已要求首 token、自由回答、抽取失败和人判分账，不添重复名词。
- **OmniPred，仅报告。** [v1 §5/Table 4/Fig. 7](https://arxiv.org/html/2402.14547v1#S5)相同全量 AutoML 切片的 0.15/0.43 只读参数名/值在该数据的价值，1,000 个较新研究的 0.68/0.21 是零适配与本地适配的差别，不是相同适配开销或生产控制。同机构页另证指向相同 arXiv，没有第二个具名发布。只保普通软件回归实验，不采专域应用或“普适回归”结论。

首批不需要 Books 写入，不重跑受限的论文或机构入口；其余主题、修订和独立覆盖须分开完成，不能据此提前签 §6。
