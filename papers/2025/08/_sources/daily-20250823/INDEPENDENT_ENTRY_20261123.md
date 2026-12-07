# 08-23 · 非作者首批准入

主会话，仅 2025-08-22 BJT，只核[作者的首批](CALIBRATION.md)。实从 [CS 官方历史页](https://web.archive.org/web/20250822115302id_/https://arxiv.org/list/cs/new)的已取原件复算页签 Friday, 22 August 2025、2,231,235 bytes、SHA-256 `a824da94ce9794f6c9f98b6173238b959e72bd23fc7960d54eca296f149af80c`，395 New、55 Cross、275 Replacement，725 个唯一 ID。只读以下八个和三例排除的原榜完整题摘，不把宽榜当完成。未用 Catchup，未查混元，不改变既有候选日期。

| 原榜／精确版本 | 判定与接续的必要证据 |
| --- | --- |
| #64 [Reward-Shifted Speculative Sampling v1](https://arxiv.org/abs/2508.15044v1) | **通过 6。** 这里的设计对象是新目标分布而非保真于未改目标；核假设、支持及近似导致的偏差，对照只取良性质量/费用，不采用削弱保护的例子或操作。现有 Ch48 的 exact 和 approximate 边界应保持。 |
| #137 [SparK v1](https://arxiv.org/abs/2508.15212v1) | **通过 6。** 通道级读集/恢复与 token 整行淘汰不同。必须核原始状态、恢复依赖或额外存储的真实分账、稀疏支持、量化和负侧，不把理论 sparsity 乘出显存或实测加速。 |
| #164 [DeepConf v1](https://arxiv.org/abs/2508.15260v1) | **通过 6。** 停止生成和离线重排是两个时间位置；必须核近似置信的正确/错误反侧、固定消费预算与宽度已经泄漏时的评价，不能拼 AIME、多个模型和不同样本数。 [Meta 的 08-22 原始项目页](https://ai.meta.com/research/publications/deep-think-with-confidence/)是本窗同核发布，不计第二家族。 |
| #219 [Confidence-Modulated Speculative Decoding v1](https://arxiv.org/abs/2508.15371v1) | **通过 5，精确结论限定。** [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11254640)归档日期为 2025-12-02，会期 08-21～23 不提供更早可读同核正文。按本窗 arXiv 首列处理。后续核草稿长度与松验证两个开关分别影响什么；BLEU、ROUGE 近似不等复现目标分布。 |
| #241 [When Audio and Text Disagree v1](https://arxiv.org/abs/2508.15407v1) | **通过 5，仅防御性评价。** 有对照的音文冲突发现的是输入依赖，不等因果完全归于文本、也不证明有通用修复。只核受测任务、人口、同输入对照和置信反侧，不写利用方式、冲突模板或操作序列。 |
| #321 [TurboMind v1](https://arxiv.org/abs/2508.15601v1) | **通过 6，只核论文中可区分的披露。** 精度布局、离线打包和在线注意力读取改变选型，但论文不是运行时首发；需把固定旧 LMDeploy 实现，与 v1 首次可核的路径分工、评价边界分开。停留于无可区分增量时不按新 release 计。 |
| #364 [SparseLoCo v1](https://arxiv.org/abs/2508.15706v1) | **通过 6。** 低频外层通信与缩小每次消息是不同操作。须核实际稀疏聚合和 metadata，误差回流对优化、传输及收敛的反侧，报告同训练质量的总账，而不把特定位数当网络省费。 |
| #368 [StreamMem v1](https://arxiv.org/abs/2508.15717v1) | **通过 6。** 未来问题未见时用通用查询提供热状态选择，改变可预留的信息；与按真实未来提示压缩不同。固定视觉前向、缓存预算、query-aware 或离线分母和错误示例，不能提升为流式端到端净收益或实际任务可达。 |

#46 的 MCU 文献分类与取舍不等新算子；#56 是旅游任务的代理模板及特定评价，不能推出通用权限/可靠性；#213 的 283 个基准综述提供检索入口而不提供改变验收判据的独立实证。三个都是实际看过题摘的排除样本，不签整个 New 或其它栏。Dream 等另行核当日差额；本回执不代 Evidence、Books 或 DAY。
