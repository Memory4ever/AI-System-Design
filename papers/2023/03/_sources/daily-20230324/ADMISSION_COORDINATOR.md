# 2023-03-24 Daily：独立首发准入校准

复核者：本对话协调者（非作者）。独立重取 [03-23 原 CS 榜](https://web.archive.org/web/20230323010013id_/https://arxiv.org/list/cs/new)，HTTP 200，990246 bytes，SHA-256 `fd5cc9b532dbb9316a2857000395c3edde1292107d1944eb15806d09f52092ae`。New/Cross/Replace 全部为 Thu, 23 Mar 23，供北京 03-23 来源窗；逐项核下列原榜出版项/完整题摘和需要限缩的正文入口。504 行不作逐项处理分母。重要更版已有[独立差额](REVISION_INDEPENDENT.md)，不重读所有历史版。

| 原榜 | 准入结论与应核边界 |
| --- | --- |
| #16 [MV-MR](https://arxiv.org/html/2303.12130v1#S4) | 继续。距离相关允许比较不等长表示，训练沿多增强和非学习特征锚避免受测塌陷；自监督与 CLIP 蒸馏的数据、教师预算及评估不同，不能签充分避免塌陷的通用定理。 |
| #21 [EZSD](https://arxiv.org/abs/2303.12145v1) | 继续。原榜全文题摘确认 base 类偏候选、再归一化桥接分布及回归三轴；COCO/LVIS 的训练比需绑定实际 baseline 和硬件，不等端到端普遍节省。 |
| #25 [Text2Motion](https://arxiv.org/abs/2303.12153v1) | 继续，限一般实体操作。语言计划仍须组合低层技能及可行性估计；有限工位的成功率不授实际安全、任意机器人可达或真实环境通用性。 |
| #37 [MAGVLT](https://arxiv.org/abs/2303.12208v1) | 继续。统一模型的双向多模态条件与迭代并行预测，混合生成任务、额外数据、采样协议和速度须分账，不能说等价 AR 强制换为一次生成。 |
| #40 [Locally Conditioned Diffusion](https://arxiv.org/abs/2303.12218v1)；#46 [SALAD](https://arxiv.org/abs/2303.12236v1) | 分家族继续。空间框组合的场景条件与部件结构/形状潜变量的编辑不是同一接口；单驱场景/形状类别质量不证通用物理态或消除冲突。 |
| #88 [SUPMER](https://arxiv.org/abs/2303.12314v1) | 继续。与普通 prompt tuning 核便宜适配，但额外的自监督元任务与梯度变换需要自己的训练成本；不能从少样本结果推生产通用性。 |
| #103 [NUWA-XL](https://arxiv.org/abs/2303.12346v1) | 继续。递归区间与全局关键帧让部分位置能并行，但长视频训练、并行度、完整生成质量与串行 baseline 成本分账，不能用模型并行声明代 SLO。 |
| #116 [WeakSVR](https://arxiv.org/abs/2303.12370v1) | 继续。原榜完整题摘确认视频—段落和帧—句两个目标、后者用次序生成伪配对。重复/漏步骤的假设须审；配对和帧密度不等于逐步真值。 |
| #118 [Kernel Launcher](https://arxiv.org/html/2303.12374v1) | 继续，只审普通 CUDA 合同。输入、GPU 和精度变化使配置不能原样移植，捕获、调优、运行时编译/回退费用要分开；不进入其 CFD 领域内容，不将演示报成 LLM benchmark。 |
| #135 [EDGI](https://arxiv.org/abs/2303.12410v1) | 继续，只审普通规划。状态、物体顺序与时间等变的作用要绑定任务条件，场景条件可破坏对称；不能作为真实受控行动许可。 |
| #137 [CLIP²](https://arxiv.org/abs/2303.12417v1)；#139 [BiCro](https://arxiv.org/abs/2303.12419v1) | 分家族继续。前者需要核天然 caption 是否替代几何关联，后者检查双向相似是否降低错配、也有可能同错，二者都不是无真值。 |
| #173 [Is BERT Blind?](https://arxiv.org/abs/2303.12513v1)；#176 [MEGA](https://arxiv.org/abs/2303.12528v1) | 分家族继续，只核受控能力测量。前者限隐式视觉 probe 和适配配方，后者关注跨语与任务之间的分母和评价方式，不由单组结果或榜单数决定通过。 |
| #185 [Q-HyViT](https://arxiv.org/abs/2303.12557v1) | 继续。混合网络的桥接块重构和精确量化条件有独立设计差额；受测视觉模型精度不推出 LLM、实测加速或不同精度相同。 |
| #221 [CIM](https://arxiv.org/abs/2303.12670v1)；#226 [Pix2Video](https://arxiv.org/abs/2303.12688v1) | 分家族继续。前者是局部—全局相关目标及下游权衡，后者是冻结图像模型的时序锚定和编辑费用，不取视频素材。 |
| #239 [Sparks](https://arxiv.org/abs/2303.12712v1) | 只准入版本绑定的有限评价与可见反例，绝不作 AGI、因果机制或全人口基准。Microsoft 早题录不等同当时可读同核心报告；若没有可支持设计的版本对应或有具体早稿竞争，定点保留，不迁日。 |
| #266 [Zero-Shot Calibration](https://arxiv.org/html/2303.12748v1#S3)；#275 [ChatGPT 评价可靠性](https://arxiv.org/abs/2303.12767v1) | 分家族继续。CLIP 温度虽不消耗目标标签，仍在辅助 ImageNet-1k 拟合；均值 ECE 与同目标拟合、单工作点风险不同（Table 1）；ChatGPT 污染信号只是间接证据，冻结 version、提示与对照，不能认定具体训练集成员。 |
| #284 [FeatureNeRF](https://arxiv.org/abs/2303.12786v1)；#287 [Instruct-NeRF2NeRF](https://arxiv.org/abs/2303.12789v1) | 分家族继续。前者是教师特征作 3D 查询监督；后者是 2D 局部重写和 3D 状态优化的迭代，需检查视角不一致以及算力/输入标定。两者均不外推 world dynamics 或动作许可。 |

以上为准入，不是整日报告、跨日首发迁移或证据/Books 签署。发现记录中的机构原始档、修订代码相对论文是否独立发布、加权 ELBO 写后、实际表文和 §6 仍按其所在阶段处理。
