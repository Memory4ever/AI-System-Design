# 2024-01-04 Daily 首批发现

北京时间来源窗 2024-01-03；对应 UTC `[2024-01-02T16:00Z, 2024-01-03T16:00Z)`，2026-12-03 13:20–13:21 +08:00 执行。作者记录，须非作者校准。未访问暂停的混元或使用 Catchup。

## arXiv 原榜与止点

复核共享原件 `asd240101-archive-jan03`，与 [05:03:41Z](https://web.archive.org/web/20240103050341id_/https://arxiv.org/list/cs/new)、[05:18:34Z](https://web.archive.org/web/20240103051834id_/https://arxiv.org/list/cs/new) 等同一 [CDX 内容摘要](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20240103&to=20240103&output=json&filter=statuscode:200)匹配：725279 bytes，SHA-1 Base32 `VZXYXR5MHQJ4XKQT4KQBLCIUWK3B4U74`，SHA-256 `5eadda5ac82179809f50a7f511ebbaec4d6e0b35b5512fa7547bff3cca329365`。实际 h3 为 Wed, 3 Jan 24，New 208/Cross 25/Replace 131，364 唯一身份。没有按快照时刻给论文标实际发布时间。

按每栏的 12 个注册分类/交叉分类过滤，主题扫描至末项，覆盖架构、context、pretrain/feedback、模态生成、attention 加速、Agent/embodied 反馈、评测、检索与数据。相关首批和以下初排均读榜载完整摘要；未以全榜作逐篇证据审阅；未完成余项和版本/外部首公开核验。

## 首批准入校准

| 精确版本线索 | 已见约束 → 实际增量 → 待核设计选择 |
| --- | --- |
| [FlashVideo](https://arxiv.org/abs/2401.00869v1) | 视频序列自回归 attention 成本随长序列增长 → retention 和帧插入分别改计算 → 核吞吐、视频质量和成本能否分开归因。 |
| [TrailBlazer](https://arxiv.org/abs/2401.00896v1) | 每帧控制图难获得 → 稀疏 bbox 与文本关键帧改写时空 attention → 核局部位移和场景一致性能否分开验，不等物理约束。 |
| [LaFFi](https://arxiv.org/abs/2401.00907v1) | 仅最终答案的小数据 SFT 缺少反馈形式 → 预测批注再用自然语言反馈 → 核是否是监督形态而非增加预算带来收益。 |
| [DocLLM](https://arxiv.org/abs/2401.00908v1) | 图像 encoder 代价高且部分文档任务的结构由文本和坐标决定 → 解耦空间与文本交互并做 span infill → 何时 bbox 可以代替像素分支，何时不行。 |
| [GenH2R](https://arxiv.org/abs/2401.00929v1) | 从固定几何和轨迹采样难泛化 → 程序化仿真演示与预测目标共同约束接手策略 → 核模拟规模和真机可比基线，不采用真实暴力任务。 |
| [Diffusion attention-map reuse](https://arxiv.org/abs/2401.01008v1) | 改 sampler 步数或蒸馏都改变其他执行条件 → 保 time grid，只改变某些 attention 图更新频率 → 核是否重用映射而非完整输出、何时信息漂移超过预算。 |
| [Auffusion](https://arxiv.org/abs/2401.01044v1) | 信号语义不只取决于生成骨干 → 迁移 T2I 到音频并比较不同文本编码器 → 查对齐指标与来源、训练预算的限制。 |
| [DiffuseSG](https://arxiv.org/abs/2401.01130v1) | 一般空间生成需要外部图结构 → 扩散联合生成邻接及异构节点/边属性 → 核离散关系支持和几何布局，不能以布局指标代关系一致性。 |
| [ZOE](https://arxiv.org/abs/2401.01218v1) | 下游微调模型容易偏爱答案位置 → 教师产生的无标注训练响应加对齐筛选 → 比较去偏后正常样本反退及泛化。 |
| [VideoDrafter](https://arxiv.org/abs/2401.01256v1) | 每个场景独立条件难保持同一实体 → 跨场景实体绑定同一参考图 → 核身份保存与镜头风格正确分别成立，不等连续物理状态。 |
| [CharacterEval](https://arxiv.org/abs/2401.01275v1) | 单轮角色口吻不等多轮一致 → 中文人物档案、多人审校和多维评分 → 验评价能否隔离角色一致指标而非泛化排行榜。 |
| [KnowEdit](https://arxiv.org/abs/2401.01286v1) | 修改模型知识和保留非目标行为存在冲突 → 提供统一实证协议并区分外部知识、参数合并与内部编辑 → 核局部性/泛化是否因编辑方法变化而改变。 |
| [Self-Extend](https://arxiv.org/abs/2401.01325v1) | 远位置超出训练支持 → 远段分组、邻域保留完整位置差 → 把位置覆盖与远端细粒度可辨性、真实运行成本分开。 |
| [SPIN](https://arxiv.org/abs/2401.01335v1) | 继续监督微调缺新标签 → 对比原人工回答与历史自身生成 → 需区分不新增人工标签、仍复用原标签和额外生成/优化成本。 |
| [Group Masked Language Modeling](https://arxiv.org/abs/2401.01099v1)（Cross） | 多码本音频并行仍需迭代采样 → 训练和推理用组间依赖、组内同时恢复 → 先核主分类首发日期，再比分组、迭代数与 codec 质量。 |

排除/待核：`2401.00897` 完整摘要为跨域掩码策略综述，目前未见独立反证或新评价口径；`2401.00893` 为社交数据中的人物检测应用，未见可分辨的 LLM/系统新机制；`2401.01312` 的 persona 辩谈组合未说明不同权限、状态或通信规则的机制收益；`2401.01280` 的语义等价过滤针对分析查询工作负载，无直接大模型 compiler/serving 证据；`2401.01089` 材料科学助手在暂缓范围。`2401.01301` 初步视为待核边界：应用域法律，但按可证结构化元数据测用户错误前提的独立诊断潜可能相关；取得具体实验协议才能判定不是领域结果复述，不提供法律判断。`2401.01269` 不展开漏洞发现和利用方法。

Replace 待判：[Chiplet Cloud](https://arxiv.org/abs/2307.02666)、[SayCanPay](https://arxiv.org/abs/2308.12682)、[Memory Gym](https://arxiv.org/abs/2309.17207)、[Jina Embeddings 2](https://arxiv.org/abs/2310.19923)、[Fine-grained multimodal fusion](https://arxiv.org/abs/2312.10144)、[Structured Packing](https://arxiv.org/abs/2312.17296) 的榜中声明须与实际版本核对。当前记录尚不表明窗内重要性或零遗漏结论。
