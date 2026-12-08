# W06：首批准入校准与续跑位置

本文件保留作者初筛与在当前聊天收到的首批边界，不是最终 §6。主执行者确认 openpi 的实际物料/适配资格、SYNTHETIC-1 的任务/验证器与受控 harness、Ray 的取消/队列生命周期；vLLM 需要 PR 与精确 tag 的对照，随后已在正文落实。其余候选以实际证据核对，不按数量取舍。日期旁的“公告”只指 arXiv v1；日期证据见[定点复算](LEGACY_DATES.md)、[周级机构](WEEKLY_ORG.md)或[工程源](WEEKLY_PROJECTS.md)。

## 实际提请校准

| 拟入选身份 | 当前筛选理由与边界 |
| --- | --- |
| [vLLM v0.7.2](https://github.com/vllm-project/vllm/releases/tag/v0.7.2)，02-06；同族 [v0.7.1](https://github.com/vllm-project/vllm/releases/tag/v0.7.1)，02-02 | 批大时 GPU 生成不是全部 critical path，0.7.2 给 CPU logits processor 并行路径；缓存正确性加固只作防御边界，不采攻击方式。0.7.1 的 MLA/FP8 集成改变兼容路径，需拆分容量、内核效率与分布式配置，不能直接归因倍数。Ch44 的 CPU/GPU constraint 分工及 Ch50 的 prefix/adapter 身份已承载通用约束；待核是否仅报告具体版本。 |
| [VectorQ v1](https://arxiv.org/html/2502.03771v1)，02-07 公告 | 全局静态分数把容易混淆与较稳定的 cache entry 用同一门判断；每条缓存的阈值区间与先核后用使近似代答在质量/可用反馈/延迟之间多一个可选控制点。必须核适用标签、额外生成成本及漂移；后版 vCache 的保证不能倒推给 v1。Ch45 已讨论分项/全流误差、真实调用与近似回退；本版本是否还需要把每项阈值区间的失败模式写入，须用 v1 结果和现有正文定点复核。 |
| [Open Sourcing π₀](https://www.pi.website/blog/openpi)，02-04 作者公告 | 从论文中描述动作表示，到两个执行路径的公开代码、base/任务 checkpoint 与不同目标机体的适配选择。并非动作 tokenizer 新首发或普遍有效的跨机体证明。动作闭环适配归 `MULTIMODAL-EMBODIED-VLA`。 |
| [SYNTHETIC-1 初始发布](https://www.primeintellect.ai/blog/synthetic-1)，02-06 作者公告 | 任务、判定与已验证轨迹是独立制品；按可执行检查与软评估分开后才可选择题集和训练用途。不存在由 02-06 任务规模推出 02-20 轨迹量、最终训练质量或真实分布式系统性能。Ch27 当前已覆盖 task/verifier 绑定及开放域 judge 与独立锚条件。 |
| [Ray 2.42.0](https://github.com/ray-project/ray/releases/tag/ray-2.42.0)，02-05；[SGLang post2/post3](WEEKLY_PROJECTS.md#sglang-精确-wheel-对照)，02-05/02-08 | Ray 的取消正确性细化独立请求与共享执行单元的生命周期；SGLang 将多 LoRA kernel 选择与已运行 batch 的执行分开，另有 EAGLE/工具解析差额，最终只采用精确制品能证实的部分。非接口名即长期机制。 |
| [Gateway API Inference Extension v0.1.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.1.0)，02-07（RC 02-05） | 共享 vLLM 模型池不能只靠通用 Service 平分请求：首次 `v1alpha1` tag 把入口 `model`、模型路由、Pod 资格及 picker 引用分离。只支撑历史可评估契约，不能回填后版资格或当时生产能力。现有 Ch62 的 Gateway/EPP/engine 分工原则已覆盖。 |

代表排除或只复用：Transformers v4.48.3 不以整版新颖性入选，具名 device/kwargs 正确性另验；Le Chat 无披露可归因的运行机制；Gemini 2.0 API GA、Preference Leakage、Rollout Roulette 复用已验收 Daily 而不重列；RandLoRA 和 Satori 的既有早稿证据不随 arXiv 日期重新计；旧稿以对抗和攻击复现为中心的条目不采用，不保存细节。

## 并行初筛的旧稿差额

与上批一同供准入复核，但不视作证据审阅完成。对正式套件、项目或作者首发另有明确线索的，先排旧稿污染再决定是否需要候选行。

| 版本/事件 | 首轮判断 |
| --- | --- |
| [VideoJAM v1](https://arxiv.org/abs/2502.02492v1)、[Inverse Bridge Matching Distillation v1](https://arxiv.org/abs/2502.01362v1)、[Improved Latent Consistency v1](https://arxiv.org/abs/2502.01441v1) | 拟入：分别检验显式运动表征与推理引导、条件/无条件 bridge 一步蒸馏的教师约束、latent 离群下稳健目标与高噪声训练条件。归 Ch24，首轮不采用宣传速度或跨生成范式外推。 |
| [AlphaGeometry2 v1](https://arxiv.org/abs/2502.03544v1)、[PyCapsule v1](https://arxiv.org/abs/2502.02928v1) | 拟入受限命题：前者是多树知识共享及建模语言覆盖率作为系统瓶颈，需区分 2024 已公布成绩与 2025 精确版分析；后者不是因为两个 agent 而入，入选理由是多轮修复的归一化边际收益随重试减少，需排除重试样本难度与反馈噪声的混杂。不得由代码生成自动推演漏洞路径。 |
| [LongDPO v1](https://arxiv.org/abs/2502.02095v1)、[UltraIF v1](https://arxiv.org/abs/2502.04153v1)、[Direct Alignment v1](https://arxiv.org/abs/2502.01237v1) | 拟入：长输出偏好标签粒度由整段到步骤；可检查约束与指令同步生成而非单一生成后打分；同阶段设定与 pairwise/pointwise 对照重定机制归因。分别核训练和搜集预算、judge/真实约束以及对照公平；LongDPO 还须核作者单位与暂停范围。 |
| [AlignVLM v1](https://arxiv.org/abs/2502.01341v1)、[MAGA v1](https://arxiv.org/abs/2502.04235v1)、[HMA v1](https://arxiv.org/abs/2502.04296v1) | 拟入：用已有文本嵌入凸组合限制视觉连接器；改写数据供给与验证 loss 指示的生成退化分测；世界模型跨机体预训练与动作条件模拟。分别不采任意模态适用、数据倍增等于独立样本、视频逼真等于闭环状态可靠。 |
| [ZebraLogic v1](https://arxiv.org/abs/2502.01100v1)、[Sample, Scrutinize and Scale v1](https://arxiv.org/abs/2502.01839v1)、[ReasoningWeekly v1](https://arxiv.org/abs/2502.01584v1) | 拟入的不是多一个榜：可控 CSP 复杂度上模型/计算扩展仍出现失效、候选池扩大可能同时改变验证准确性、普通知识任务可暴露长推理停不下来等盲点。需分别核对题型、难度轴、验证与生成预算；不把三篇合成同一实验。 |
| [AStar v1](https://arxiv.org/abs/2502.02339v1)、[Activation-Informed Merging v1](https://arxiv.org/abs/2502.02421v1)、[SynCD v1](https://arxiv.org/abs/2502.01720v1)、[ACECODER v1](https://arxiv.org/abs/2502.01718v1) | 可能改变采用选择：离线发现结构后的在线搜索预算、激活校准保护基座能力、多视图监督与共享表示、测试用例作为可验证训练信号。最后两项包络跨北京时间自然日，须另取精确公告；不把任务正确性检查转作漏洞复现。 |
| [MakeAnything v1](https://arxiv.org/abs/2502.01572v1)、[LayerTracer v1](https://arxiv.org/abs/2502.01105v1)、[TwinMarket v1](https://arxiv.org/abs/2502.01506v1)、[CAD-Editor v1](https://arxiv.org/abs/2502.03997v1) | 代表性排除：改用单域的产物分解或示教（教程、分层 SVG、CAD edit），或以股票模拟应用观察社会经济现象，未给足可改变当前主线设计的独立机制/边界。MakeAnything 的非对称 LoRA/DiT 组合在所报任务中有效的说法不构成范式新增。 |
| [Éclair v1](https://arxiv.org/abs/2502.04223v1)、[COCONut-PanCap v1](https://arxiv.org/abs/2502.02589v1) | 第一项的结构化 OCR 输出可被文档检索消费，但题摘核心是下游提取器与评测，多域表现不够证明改变通用表示设计；第二项需局部核“区域 mask 约束 caption”的独立作用，不能仅按数据集规模或“多模态主题”入选。 |

## 后续调整

Preference Leakage、Rollout Roulette 回到 Daily 复用；Transformers 改为只审确版两处影响正确性的边界，不以整版标签入选；COCONut-PanCap 的同量 caption 替换与掩码身份对照足以继续审，未因是数据集一律排除。定点原榜补证 AceCoder/SynCD 以及日期错位的四个后窗条目。书稿差额与现有覆盖以 [正文](../README.md#4-证据与知识整合)最新判断为准，逐字建议单列。最终 §6 只由独立复核者签署，validator 不作语义签名。
