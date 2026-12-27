# 2023-04-29 首批非作者准入

复核者：主协调（非本日报作者）。此回执仅对指定材料，不签日报 §6。

- [04-28 03:02:19Z 原榜](https://web.archive.org/web/20230428030219id_/https://arxiv.org/list/cs/new) 991549 bytes，SHA-256 `a881b7b32b885b3e576d5cd423ec0a3864d417d3b2763b1144c8b16196d6db0b`，517 个唯一原位，三栏同日。下表及排除代表均与完整确版题摘核对，未把全部榜单当逐篇审阅任务。

| 原件与序号 | 非作者准入结论 |
| --- | --- |
| [DataComp](https://arxiv.org/abs/2304.14108v1) #152 | 通过。共同训练 harness、分档计算预算和同源池筛选明确提供数据本身的取舍；不能从跨组织不同模型/硬件的最大比值作同条件因果。 |
| [TorchBench](https://arxiv.org/abs/2304.14226v1) #196 | 通过。模型级负载能发现独立算子测不到的 regression，需核真正定位及 CI 的对照；工具已有与论文工程实证新公开分开。 |
| [Noise Is Not the Main Factor](https://arxiv.org/abs/2304.13960v1) #87 | 通过。全批约束可检验抽样噪声是否必要；只核作者模型、步数和调参，不能以结论否认早期任何优化噪声问题。 |
| [q2d](https://arxiv.org/abs/2304.14318v1) #232 | 通过。答案合成与检索发起监督是不同 training signal；对照人写训练、域迁移、检索调用完整预算。 |
| [AmbiEnt](https://arxiv.org/abs/2304.14399v1) #276 | 通过。用多种合理解释及相关 entailment 改变单标答案的诊断，需核人标、输出评判、样本分布与漂移。 |
| [LameR](https://arxiv.org/abs/2304.14233v1) #199 | 通过。生成 query expansion 前先看检索候选，核初检质量、调用次数和长文本预算，与无候选生成方案不混，生成的扩展本身不作事实引用。 |

- mPLUG-Owl #178 确认同核心正文早出：源对象实际 15897912 字节，Git blob `21cb99ccf651f53332cfba047a9469376c0abcb9` 与 04-27 公共树同；当天 [+08:00 原 patch](https://github.com/X-PLUG/mPLUG-Owl/commit/0fc7f0942f23866346b76fec7d81bbc62ceae566.patch)直接换论文链接。复核原 PDF 中两阶段设计与 OwlEval 关键试验和 v1 归属，不以当窗 arXiv New 或 HTML 回放时间重计。
- 代表排除：LaMini-LM #279 的统一教师和学生组合未证明同等预训练/预算下的结构性差额；不因大数据量、模型更小额外准入。Google Atom 的单条领域应用仍是有据范围排除。ChatGLM demo 历史截断的具名修复不改模型容量或 KV 接口，由作者在排除上写保留范围。
- [GrIPS v1](https://arxiv.org/html/2203.07281v1)→[v2](https://arxiv.org/html/2203.07281v2#S5.SS3) #355 确有匹配梯度可得的替代比较及更宽模型实验，准入版本差额。新表的编号按原版分别核，表 4 不同名的旧相关表不是同一比较。[Pixelated Sheep v2](https://arxiv.org/html/2301.12050v2#A3) #438 真增加 Fig.8 的 ground-truth AWM oracle，对照人工标注知识可达性与实际预测，不是开放世界的因果证明。两个重要修订不重复评分。理论修订限记录适用条件有改，不在本回执签收一般数学论证；DIN-SQL/Dater 没有独立复测增量可供采用则保本窗排除。
