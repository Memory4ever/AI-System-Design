# arXiv：模型、学习、训练与多模态（2026-12-04 Daily）

窗口：北京时间 **2026-12-03**。本文件仅负责 arXiv 模型、学习、训练与多模态架构/World Model/VLA 切片；68 个唯一材料家族通过本切片证据审阅（含 2 项重要修订）。本文件不签发日报或其他来源的完成。

## 原件与停点

2026-12-04 09:12–09:15 +08:00 读取 [官方 CS 公告](https://arxiv.org/list/cs/new)及 [cs.CL](https://arxiv.org/list/cs.CL/new)、[cs.LG](https://arxiv.org/list/cs.LG/new)、[cs.AI](https://arxiv.org/list/cs.AI/new)、[cs.CV](https://arxiv.org/list/cs.CV/new)、[cs.RO](https://arxiv.org/list/cs.RO/new)，全部显示 Thursday, 3 December 2026；按 [官方公告/邮件日程](https://info.arxiv.org/help/availability.html#announcement-schedule)，对应周三东部公告、北京时间周四。滚动入口不保证以后仍显示同日；各候选链接指向公告列出的精确 v1/vN。原始全板 HTML SHA-256 `b541a2a02b0636f039089c0554373f488ba42962ceddab8a7892261bbe3af678`。五分板 New/Cross/Replacement 分别显示 48/32/69、132/115/151、87/156/165、242/49/124、86/26/59，均到该板明示末条；宽 CS 883/64/525 只用于查漏，不把 1472 条变逐项队列，也不把分类相加计候选。无 Catchup。

主板按模型学习、表示/长记忆、数据与预训练、后训练、生成过程与模态接口、动作条件预测与 VLA 综合查找：使用架构同义（Transformer/attention/MoE/SSM/表示/分词/递归）、训练同义（pre/post-training、蒸馏、LoRA、RLVR、优化器、课程/数据）、模态/控制同义（VLM/VLA、Diffusion/Flow、World/Action model、视频生成、latent dynamics）命中官方题名，辅以近邻标题、完整题摘和特定实质修订/撤回注记；分类、New/Cross 以 arXiv ID 去重。服务、通用 Agent 与 Kernel 交其他切片；`2612.04321` 由主报告作者负责 PDF 精确恢复，`2612.02985/2612.02990/2612.03029` 为 systems 执行/状态路径。性能数字如无完整工作负载/硬件/并发/精度，限原文设置，不能作部署承诺。

## 候选判断

| 材料 | 公开日期 | 项目贡献与评分 | 审阅结果 | Books 决定 / 建议 |
| --- | --- | --- | --- | --- |
| [Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement](https://arxiv.org/html/2612.02459v1) | 2026-12-03 | 在不同于 softmax 的复数二次核中精确维护定长状态，量化模型质量和工程成本可独立变化；2+2+2=6 | 标准完成 | 仅报告，Ch22：已讲同核代数提升，这里是复数特例及窄实验 |
| [Linked flows - accelerating flow matching using instantaneous transformations](https://arxiv.org/html/2612.02460v1) | 2026-12-03 | 把积分求解成本搬到训练时的样本 OT 配对，单步采样及密度估计不是免费；2+1+2=5 | 标准完成 | 仅报告，Ch24：小维度条件，不为基础多模态生成承诺 |
| [Polysemanticity Persists Across Layers: Multi-Concept Feature Descriptions for Vision Models](https://arxiv.org/html/2612.02560v1) | 2026-12-03 | 一单元多概念需分簇并逐释义做生成激活筛验，不应用单标签替代表征验收；2+1+2=5 | 标准完成 | 仅报告，Ch5：受有限模型/生成评估器影响 |
| [Knowing When to Yield: An Anatomy of Runtime Failure Alarms for Chunked Diffusion Policies](https://arxiv.org/html/2612.02664v1) | 2026-12-03 | 提前结束泄漏使全轨迹报警 AUROC 虚高；只有固定时点仍在执行者可比较，预测与实际接管须分验；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 闭环监控](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#learned-controller-必须位于可验证的-runtime-assurance-之内) |
| [Hyperparameter Transfer For Reinforcement Learning Post-Training](https://arxiv.org/html/2612.02728v1) | 2026-12-03 | 分离 GRPO objective 的尺度依赖与参数化/特征更新，给宽度迁移可行条件；2+2+2=6 | 标准完成 | 仅报告，Ch33：不外推任意任务/模型/优化器 |
| [MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models](https://arxiv.org/html/2612.02737v1) | 2026-12-03 | 固定运动，仅改相机/ego-exo 视点与外观，分离对外观稳健和跨坐标运动判断；2+2+2=6 | 标准完成 | 仅报告，Ch23：有限数据及外部几何感知质量 |
| [What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers](https://arxiv.org/html/2612.02912v1) | 2026-12-03 | 新任务上的 KL 无法跨优化器预测旧域损失；旧域输入与输出梯度共同定更新敏感度；2+2+2=6 | 标准完成 | 仅报告，Ch30：有限 SFT/模型族；`ΔW` 子空间干预与普遍保留保证不同 |
| [Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning](https://arxiv.org/html/2612.02954v1) | 2026-12-03 | 固定权重/采样下 PPO clip 令数值偏差改变正负有效训练信号，回放 router 后仍有残差；3+2+2=7 | 深入完成 | Ch33 建议仅报告：作用于特定 clipped 损失，在线准确率未证因果/胜出 |
| [Linear Attention Has Superlinear Capacity](https://arxiv.org/html/2612.03155v1) | 2026-12-03 | 区分精确值重构、统一可排他的误差圈和最近标签识别，修正把 rank 直接当所有读出容量上限的口径；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 固定矩阵状态](../../../../../books/part-02-model/22-long-context.md#固定矩阵状态的-rank-是可寻址关联容量) |
| [Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction](https://arxiv.org/html/2612.03183v1) | 2026-12-03 | 同文档相关性导致每序列梯度噪声有下限，固定 token 数不能按比例互换 batch 与序列长度；3+2+2=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Batch 计量](../../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量) |
| [Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior](https://arxiv.org/html/2612.03353v1) | 2026-12-03 | 匹配训练与错误区域监督对照，直接证实定位读数改善不能替任务依赖；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 层与 Head 选择](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#层与-head-选择改变的是读出而非原证据) 明确要求独立行为证据 |
| [Fewer Tokens Are Not Enough: A Devanagari Tokenizer with Protected Letter Units, Tested at the Model Level](https://arxiv.org/html/2612.03368v1) | 2026-12-03 | 受保护字形提高 tokenizer 压缩，不保证匹配语料的 LM bits/byte 改善；2+2+2=6 | 标准完成 | 仅报告，Ch11：小模型和特定脚本的一项测量分离 |
| [Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning](https://arxiv.org/html/2612.03595v1) | 2026-12-03 | LoRA 和全量微调都需区分回缩方向上的旧域恢复与新任务损失，intruder 不是必要归因；2+2+2=6 | 标准完成 | 仅报告，Ch30：只支持有限后验回缩曲线，非普适遗忘 detector |
| [RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems](https://arxiv.org/html/2612.03956v1) | 2026-12-03 | 旧答案错误须按先验暴露和新题对照拆开，不能由一个错题集推断 RLVR 普遍放大记忆；2+2+2=6 | 标准完成 | 仅报告，Ch33：分离结果，原因未识别 |
| [fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding](https://arxiv.org/html/2612.02632v1) | 2026-12-03 | 额外跨步特征是独立于 denoised sample 的第二个状态通道；2+2+2=6 | 标准完成 | 仅报告，Ch24：配对特定骨干、步数质量与额外状态 |
| [Language as a First-Class Citizen in Multimodal Representation Learning](https://arxiv.org/html/2612.02712v1) | 2026-12-03 | 训练时隔离语言共享子空间和模态私有补集，允许用文本对齐新 reader 而非重训 encoder；2+2+2=6 | 标准完成 | 仅报告，Ch23：局部可移植构造；已有 frozen interface，不授任意模型 |
| [Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/html/2612.02720v1) | 2026-12-03 | 失败例的纠正教师更强不等更可蒸，需限制其依赖部署不可见信息；2+2+2=6 | 标准完成 | 仅报告，Ch29/26：离线和 pseudo-closed-loop，不作驾驶安全建议 |
| [CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning](https://arxiv.org/html/2612.02746v1) | 2026-12-03 | 内层去噪链可短缓冲复用，方差收益与旧策略迟滞对抗；2+2+2=6 | 标准完成 | 仅报告，Ch26/32：既有内层 MDP 的受限 replay 分支 |
| [Order-Marginalized Scoring for Any-Order Autoregressive Models](https://arxiv.org/html/2612.02848v1) | 2026-12-03 | 训练对次序对称不保证固定生成序列评分一致，跨 order 打分是不同估计目标；2+2+2=6 | 标准完成 | 仅报告，Ch24：算术平均 log-score 不是概率混合的 log |
| [A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes](https://arxiv.org/html/2612.02867v1) | 2026-12-03 | 短时隐藏注入可改变后续解码状态，必须和触发词、额外 token 预算分离；2+1+2=5 | 标准完成 | 仅报告，Ch5/8：Qwen3 思考模式有限因果，不读出唯一机制 |
| [Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions](https://arxiv.org/html/2612.02901v1) | 2026-12-03 | 多个冻结 Q 只需张成新目标的 Bellman 读数方向，而非识别全转移；2+2+2=6 | 标准完成 | 仅报告，Ch25：任务读出跨越转移可识别性的限定证据 |
| [Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets](https://arxiv.org/html/2612.02929v1) | 2026-12-03 | 少标签时，用在 pretrain 与留到下游的选择会随步数和后验调参权限反转；2+2+2=6 | 标准完成 | 仅报告，Ch28：小视觉模型/标注协议的条件性数据效率 |
| [Distilling Language Knowledge Across Generative Processes](https://arxiv.org/html/2612.03006v1) | 2026-12-03 | AR 左前缀 logits 无法代表 diffusion 双侧已知条件，改以序列评分和可见后缀估软目标；2+2+2=6 | 标准完成 | 仅报告，Ch24/29：匹配学生 rollout 的另一路监督 |
| [To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment](https://arxiv.org/html/2612.03011v1) | 2026-12-03 | 世界生成作为 actor 的隐式决策，需同时用真实后果约束其事实预测与 task value；2+2+2=6 | 标准完成 | 仅报告，Ch25/26：实证与现有预测/决策双验并存 |
| [RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos](https://arxiv.org/html/2612.03019v1) | 2026-12-03 | 把接触和视觉动作统一于相机几何，而不是按机器人关节编号训练历史预测；2+2+2=6 | 标准完成 | 仅报告，Ch25：跨本体预测/离线选择不等通用闭环控制 |
| [Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://arxiv.org/html/2612.03067v1) | 2026-12-03 | 递归权重共享时，训练 rollout 深度与部署复用深度不必相等；2+2+2=6 | 标准完成 | 仅报告，Ch28：浅层需有足够有信息的 reward |
| [Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration](https://arxiv.org/html/2612.03099v1) | 2026-12-03 | 世界视频、动作及深度持久状态需共用球面坐标，不能把几何仅作为输出；2+2+2=6 | 标准完成 | 仅报告，Ch25：ERP 有限替代分支，开放环视觉结果 |
| [BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision](https://arxiv.org/html/2612.03102v1) | 2026-12-03 | 位置倒序未必改变注意力可见性，需 prefix/suffix mask 真正打破双流程对称；2+1+2=5 | 标准完成 | 仅报告，Ch17/28：小视觉网络负结果和复用权衡 |
| [Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D](https://arxiv.org/html/2612.03175v1) | 2026-12-03 | 每个生成 chunk 可重锚外源观察而非只续生成历史，减少误差递归放大；2+2+2=6 | 标准完成 | 仅报告，Ch25：独立真观察接口受 warp 与相机覆盖约束 |
| [Target-Entropy Direct Preference Optimization](https://arxiv.org/html/2612.03195v1) | 2026-12-03 | DPO 排序与 preferred token entropy 是不同控制面，目标区间可避开单向推高/压低；2+2+2=6 | 标准完成 | 仅报告，Ch34：自动偏好评估和局部熵控制 |
| [AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/html/2612.03209v1) | 2026-12-03 | 连续动作离散桶的距离应该进入迟疑判断，token entropy 把远近同权会错分；2+2+2=6 | 标准完成 | 仅报告，Ch26：动作量化合约不同，固定门限与代价需重校 |
| [Not Where You Think: Which Steps Matter to Robot Policies](https://arxiv.org/html/2612.03212v1) | 2026-12-03 | 触点重要性需按实际闭环可恢复性解释；受控 push 最难补偿在闭合之前，不能只看关键帧；3+2+2=7 | 深入完成 | 仅报告，Ch26：阶段与损失的因果定位限指定控制器 |
| [Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model](https://arxiv.org/html/2612.03216v1) | 2026-12-03 | 复用原 VLM 感知和语言主干直接对 noisy pixels 工作，重构任务可能缓解理解/生成互扰；2+2+2=6 | 标准完成 | 仅报告，Ch24/23：不是零 generation head/代价 |
| [MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation](https://arxiv.org/html/2612.03290v1) | 2026-12-03 | 具有单位与姿态类型的中间状态允许逐字段替换，定位冻结模型到控制器所丢信息；2+2+2=6 | 标准完成 | 仅报告，Ch26：受限模拟/实机跨本体，不是视觉真值证书 |
| [CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation](https://arxiv.org/html/2612.03308v1) | 2026-12-03 | 空间遍历本身可为可压缩 cache 定义多尺度块，并非训练后随机淘汰；2+2+2=6 | 标准完成 | 仅报告，Ch24：遍历/块压缩的视觉专用分支 |
| [GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis](https://arxiv.org/html/2612.03356v1) | 2026-12-03 | 在同 geometry 先验下，传 feature 和传带洞渲染像素不是等价条件；2+2+2=6 | 标准完成 | 仅报告，Ch25：先验不完整时选择传输接口 |
| [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](https://arxiv.org/html/2612.03361v1) | 2026-12-03 | 离散专家跳变混入有限差分；冻结本步路由身份但重算连续系数可隔离偏差源；2+2+2=6 | 标准完成 | 仅报告，Ch28/21：一阶仍可行时不替代，非全部梯度 |
| [SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation](https://arxiv.org/html/2612.02556v1) | 2026-12-03 | 低频规划与触力高频纠偏分时钟，训练与部署共同保留 guidance；2+2+2=6 | 标准完成 | 仅报告，Ch26：原已有快慢控制，含力回路和时间延展的有限对照 |
| [Frequency-Steered VAEs: Restoring Fine Details in Low-Resolution Latents](https://arxiv.org/html/2612.02680v1) | 2026-12-03 | 同 latent shape 下频段衰减不均；高分辨率教师在特定频带监督补回部分解码信息；2+2+2=6 | 标准完成 | 仅报告，Ch23：重建和旧生成模型兼容需分验 |
| [Statistical Limits in Learning Multi-Head Attention Interactions](https://arxiv.org/html/2612.02751v1) | 2026-12-03 | head budget 的最优统计容量依激活光滑性、强度稀疏和数据量的三种区间变化；2+1+2=5 | 标准完成 | 仅报告，Ch15：交互恢复的受限逆问题，不给语言模型 head 配方 |
| [Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs](https://arxiv.org/html/2612.02876v1) | 2026-12-03 | 训练预测被去掉的整事件视觉 latent，可在同语言数据上增加 temporal supervision；2+2+2=6 | 标准完成 | 仅报告，Ch23/28：不是理解/生成必然互益 |
| [Seen, Forgotten, Regained: Label-Free Temporal Structure Recovery in MLLMs](https://arxiv.org/html/2612.03034v1) | 2026-12-03 | 视觉 encoder 可辨时序但 LLM 内表征未必保留；用时间反例和基座 KL 约束复验；2+2+2=6 | 标准完成 | 仅报告，Ch23：CKA 对齐不是独立行为证明 |
| [Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts](https://arxiv.org/html/2612.03136v1) | 2026-12-03 | 用带 target 的 hindsight 最优专才作为反事实诊断，不能和在线路由真实收益合并；2+2+2=6 | 标准完成 | 仅报告，Ch21：保专家潜在质量与可路由性差别 |
| [Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them](https://arxiv.org/html/2612.03224v1) | 2026-12-03 | 真正跟图的 verdict 可与文本偏好在四格反事实分解；读得出证据并不表示裁决使用它；3+2+2=7 | 深入完成 | 仅报告，Ch66/23：配对基准及局部同分布风险约束 |
| [Policy Forcing: Learning KV Cache Masking Policy for AR Video Generation](https://arxiv.org/html/2612.03240v1) | 2026-12-03 | 同帧历史在不同去噪步会有不同效用，按组合反事实比较支持可学遮罩；2+2+2=6 | 标准完成 | 仅报告，Ch24：逻辑 mask 不能当物理隐存回收 |
| [MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision](https://arxiv.org/html/2612.03426v1) | 2026-12-03 | 以训练专用 latent transition 保持压缩历史可辨，不要求推理再生成辅助动作；2+2+2=6 | 标准完成 | 仅报告，Ch25/26：压缩尺度与辅助目标联合而非等价 |
| [SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models](https://arxiv.org/html/2612.03522v1) | 2026-12-03 | 视觉 anchor 间保存已执行动作而非附加图像；动作可解码与历史任务消费独立验证；2+2+2=6 | 标准完成 | 仅报告，Ch26：有损动作摘要不等无损全轨迹 |
| [Meta-Learned Test-Time Adaptation of Latent World Models via Counterfactual Supervision](https://arxiv.org/html/2612.03543v1) | 2026-12-03 | 已执行样本让 TTA 预测变准，不保证没执行的候选动作在同 decision 上变准；2+2+2=6 | 标准完成 | 仅报告，Ch25：模拟器反事实训练，未证动力学迁移/实机 |
| [PaRDi: Learning to Preserve and Revise with Discrete Diffusion](https://arxiv.org/html/2612.03638v1) | 2026-12-03 | 从源画布开始，在同过程保留或可再改，而非把目标背景全重画；2+2+2=6 | 标准完成 | 仅报告，Ch24：重复修改自由度和保留在不同任务评估 |
| [Looked Up, Not Reconstructed: Vision–Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps](https://arxiv.org/html/2612.03683v1) | 2026-12-03 | 模型早期知道对象不等已经确定四条边；坐标读出时刻与视觉/语言位置分离；3+2+2=7 | 深入完成 | 仅报告，Ch23：多个模型的受限逐边干预，不当所有定位 API 的生成因果 |
| [Reward Fine-tuning of One-step Generators via Backward Drifting](https://arxiv.org/html/2612.03760v1) | 2026-12-03 | 一步 generator 无可用逐步轨迹时，可用隐式 transport 更新从黑盒奖励学；2+2+2=6 | 标准完成 | 仅报告，Ch24：理想 JKO 能量下降不等近似模型单调 |
| [Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection](https://arxiv.org/html/2612.03777v1) | 2026-12-03 | 通用控制器能安全到达的位姿与 VLA 能稳定接手的位姿集合不是同一集合；2+2+2=6 | 标准完成 | 仅报告，Ch26：模拟条件下对到达后的能力读出 |
| [MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models](https://arxiv.org/html/2612.03795v1) | 2026-12-03 | 静态可检索历史出现位置，不应当作运动对象未来的位置；先预测轨迹再复用外观；2+2+2=6 | 标准完成 | 仅报告，Ch25：动态派生状态不替代观察 |
| [DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models](https://arxiv.org/html/2612.03900v1) | 2026-12-03 | 少步生成能用在线产物排名的分布拉/推学习，不要求可评似然和可微 reward；2+2+2=6 | 标准完成 | 仅报告，Ch24：比较同初始化/步数，教师免除不等无前置模型 |
| [Recurloop Transformer: Superposition Across Depth and Tokens](https://arxiv.org/html/2612.03907v1) | 2026-12-03 | 跨层重用与跨 token 递推的单流会互扰，分出 token 身份旁路改变共享资源效果；2+2+2=6 | 标准完成 | 仅报告，Ch22：不同阶段语料和推理 schedule 不通用 |
| [When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct](https://arxiv.org/html/2612.03912v1) | 2026-12-03 | DPO 成绩不变可能是偏好目标未学成；用训练验收限制 null 的归因；2+1+2=5 | 标准完成 | 仅报告，Ch34：低预算 null 不是不存在推理信号 |
| [CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models](https://arxiv.org/html/2612.03945v1) | 2026-12-03 | 选择会偏向被低估失败风险的计划；可按相邻交界误差分布传播而非只拼点预测；2+2+2=6 | 标准完成 | 仅报告，Ch25：条件校准非普适安全证 |
| [Relation-Mediated Attention for Cross-Modal Information Transfer](https://arxiv.org/html/2612.04108v1) | 2026-12-03 | 显式跨时间关系可单独经过跨模态 attention，跨度与绝对时间需要明确不同信息；2+2+2=6 | 标准完成 | 仅报告，Ch23：关系 token 不代 native 路径 |
| [JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback](https://arxiv.org/html/2612.04116v1) | 2026-12-03 | 潜变量逐点误差不反映轨迹是否可用；将可渲染候选的几何/语义相对反馈分开训练和评价；2+2+2=6 | 标准完成 | 仅报告，Ch25：judge 只提供变化测量，不是独立事实来源 |
| [Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models](https://arxiv.org/html/2612.04158v1) | 2026-12-03 | 示范子目标与当前 low-level 真正落地状态不等价，讨论 offline support 外不可辨和故障归属；3+2+2=7 | 深入完成 | 仅报告，Ch25/26：支持落地接口诊断；不引入整套新规划器 |
| [Fast and Adaptive Visual Memory for Video and World Models](https://arxiv.org/html/2612.04174v1) | 2026-12-03 | 与其对每帧比相似度裁 token，不如补偿运动并编码重构预测失败的差分；2+2+2=6 | 标准完成 | 仅报告，Ch23/25：压缩 codec 及消费端训法有限对照 |
| [DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?](https://arxiv.org/html/2612.04225v1) | 2026-12-03 | 固定模拟引擎作末步动作干预，可以看到转向读数和场景外观在同一模型里退化不一致；2+1+2=5 | 标准完成 | 仅报告，Ch25：局部转向代理，不证明动力学迁移 |
| [Synchro: Learning a Unified Video World Model with View-Time Autoregression](https://arxiv.org/html/2612.04228v1) | 2026-12-03 | 共用 view-time 历史让单视角延伸与多观察者同步可组合，不能只以单流顺序度量；2+2+2=6 | 标准完成 | 仅报告，Ch25：已生成条件非外部真实观察 |
| [Native Autoregressive Few-step Video Diffusion Model](https://arxiv.org/html/2612.04334v1) | 2026-12-03 | 以因果 teacher 和独立 KV writer 避免将双向基座过一次 ODE 迁移，训练态写/读分叉；2+2+2=6 | 标准完成 | 仅报告，Ch24：选择 native 因果链，非取消所有 pretrained 组件 |
| [Beyond the Rollout Group: Training Language Agents with Credit from Past Decisions](https://arxiv.org/html/2612.03272v1) | 2026-12-03 | 历史同情境并不等同动作；对当前选择拟合的兼容性才让同池成败给不同符号；2+2+2=6 | 标准完成 | 仅报告，Ch33：经验信号不是环境的反事实因果 |
| [DexScale: A Disaggregated, Live-Editable Framework for Continual Robot Learning at Scale](https://arxiv.org/html/2612.04162v1) | 2026-12-03 | 连续运行的异步强化训练需要分别为奖励、旧轨迹、learner group 声明 edit boundary；2+2+2=6 | 标准完成 | 仅报告，Ch36/26：已知可重配形状和训练状态合同下的对照 |
| [ReSync: Re-Aligning the Two Clocks of Asynchronous World-Action Models](https://arxiv.org/html/2609.33944v2) | 2026-12-03 | 重要修订：同世界进度减少前向的轻量方案、新同实现时延与 action-window 侧证；不重复评分 | 深入完成 | 仅报告，Ch26：同一推理接口的算力/闭环校准更新 |
| [Append-Observational Geometry and Nonlinear Widths of Softmax Attention States](https://arxiv.org/html/2611.38381v2) | 2026-12-03 | 重要修订：orthogonal probes 的非消失阈值宽度、共同状态分摊和数值漂移/正权位宽；不重复评分 | 深入完成 | 仅报告，Ch45：正文已有历史 mass 合同；新增结论仅受限数学族 |

## 精确版本证据

### [2612.02459v1 — Born Attention](https://arxiv.org/html/2612.02459v1)

§§3–4 从复内积模平方写成 Hermitian rank-one 特征的迹内积，在线累加分子和归一化分母；定长针对固定 head dimension 的该核，不是对指数 softmax 精确降复杂度或使用量子设备。§6 real-stream 三 seed ablation 中未衰减长上下文明显落后 softmax；complex stream / PG-19 128k 中固定衰减带来收益，GLA 仍在成本/效果上有竞争力。A100 数据是局部 attention、不是完整服务。作者此前复数层与 Born 算子来源属于既有相关机制，12/03 公告显示新 exact 实现与实验论点；10/30 是 [提交字段](https://arxiv.org/abs/2612.02459v1)，无据当公开日。Ch22 已有 Power Attention 的“同核精确、不是 softmax 替身、特征阶数有成本”。

### [2612.02460v1 — Linked flows](https://arxiv.org/html/2612.02460v1)

§§3.1–3.4/Alg. 1：先给 latent 与数据样本算匹配，再监督前向映射学最优 transport 的有限样本近似；并非从任意已训练 ODE 无损折成一步；逆映射/密度要另校验。§§4–5 多数测试故意限到 \(D\le16\)，高维配对、预训练/拟合及逆向处理成本不能省略，不能搬用所报速度数量级到图像/视频。

### [2612.02560v1 — PRISM-V](https://arxiv.org/html/2612.02560v1)

§3 将单元高激活图像先聚类，再为每簇提文字释义，用由该释义生成的图像相对自然图像是否激活该单元作验证。§§4.2–4.5 表1/图3和 §6：ResNet18/50、ViT-B/16 多数受测层在合并近重复并剔除低分释义后仍有多个概念；最高分是一单元多候选的选择，不能与平均候选质量混淆。模糊、覆盖文字等非物体属性及生成器偏好仍是反侧，干预下游行为与单元释义分开。

### [2612.02664v1 — Knowing When to Yield](https://arxiv.org/html/2612.02664v1)

§§3–5 和图1/表1：按 replan 收集重叠动作块，保 frozen policy；同 rollout 不用等未来才能知道的长度做真正警报，而把它用作泄漏诊断。保留轨迹长度的置换零假设比 AUROC 0.5 更可比；真正的 fixed-landmark 分母只含当时仍运行的轨迹，观测切片选择不同会改变可辨性。Push-T/Square/Can 的离线排名、早期 landmark 预测和策略回退三层不同。naive resample 的 2,000 成对 rollout 只得 +0.25 pp，95% CI [-2.4,+2.9]；§6 限模拟、近静态、冻结 diffusion 及 training-free 分数，未证学得的 recovery 或物理安全。Ch26 原有触发/fallback 关系，缺少风险集/时点的评价合同。

### [2612.02728v1 — Hyperparameter Transfer for RL Post-Training](https://arxiv.org/html/2612.02728v1)

§§2–4 对 Llama 式块用 CompleteP 最大特征更新假设分析 token-平均 GRPO，称该 objective 无额外宽度/深度缩放；实验没有 reference KL（\(\beta=0\)）。§5–6：宽 512/1024/2048 固定层数的迁移比单一深度对应更清楚，标准参数化某些任务也能迁移；深度实验和最大测试值 3.6B 的范围不是跨架构定律，也没验证大模型总成本。

### [2612.02737v1 — MEANDER](https://arxiv.org/html/2612.02737v1)

§§3–4 构造同人体运动分离相机、视点、外观的控制题，图3 限作者设置下 19 个 VLM；相机/ego-exo 都改变任务难度，屏幕坐标和自我坐标的 motion 任务不能互换。§§5–6 用外部几何工具及 probe 提取不同坐标表给冻结 VLM，按题型比较效果，来自加入坐标信息而不是模型天然具备 3D 等变；使用合成/真实切片，代码/数据的计划释放不算已核 artifact。

### [2612.02912v1 — What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers](https://arxiv.org/html/2612.02912v1)

§§3–5：固定模型、数学任务和 LoRA 可写面，以 leave-one-optimizer-out 判别参数距离、新任务 KL 与旧域 general text 上的 K-FAC 近似敏感能量。用热向量/随机方向/低能方向消融保护主要输入子空间，有助相同任务准确率下保留旧域语言建模损失，不证明全部旧能力或对所有训练配方成立。§6：仅 1B/3B Llama-3.2，其中 3B 和 all-linear sweeps 单 seed；注意力投影适配的简化无梯度统计不能直接用于 MLP。

### [2612.02954v1 — Beyond Routing Flips](https://arxiv.org/html/2612.02954v1)

§§2–5 区分 fixed-weight/reference、比率乘权、PPO clip 门与在线漂移。BF16 teacher-forced trainer 对自回归 rollout 的误差，只有落在符号对应的 clip 半轴才使 reward 梯度归零；高熵正优势被更频繁压制，且单步 replay 后约三成残差，既不等全部是 routing flips，也不等 replay 无效。§6.3：多 MoE/GPU 是数值对照；15 条在线轨迹是 OLMoE/RLVR-GSM、冻结 experts、每臂三 seed，事前交互不显著。故 bitwise reference 是诊断反事实，不当作 MATH 提升、无训练偏差或生产 kernel 指标。

### [2612.03155v1 — Linear Attention Has Superlinear Capacity](https://arxiv.org/html/2612.03155v1)

定义 §§2–3：固定两组不同单位向量要求适用所有 value assignment；单层无归一 Hebbian state 写外积，读数学向量，并取 `exact`、统一半径内只有目标与 `nearest-of-candidates` 三个不同任务。§5 等维精确容量 \(d\)；§6/7/表4 构造识别 \(\Omega(d^{3/2})\)、固定正容差的可排他重构 \(\Omega(d^{5/4})\)，随机值构造另有 \(\Omega(d^{4/3}/(\log d)^{1/3})\)。Theorem 14 的线性读出上限是 \(O(d^2)\)，不是上下界同阶；仅“误差小”但不排错可容无限多几乎一致的候选，不是有效检索。Remark 37 的归一化/向量缩放变体不能反过来覆盖原 unnormalised exact 合同。若 Ch22 用 rank 约束独立精确读出，应把读向量和已知候选表查最近值明确分开；无真实语言质量、训练可达性、有限精度抗扰或任意 key/value 存取结论。

### [2612.03183v1 — Critical Sequence Length](https://arxiv.org/html/2612.03183v1)

§§3–5，式1、图5：按作者的文档随机效应/有限拟合窗分开 \(1/S\) 项与同文档方差底，再由 \(1/B\) 缩放；高于交叉尺度延长序列主要增加可见上下文，不应机械等比例缩小 batch。AdamW-frame 使用保存的二阶估计作**固定对角预条件**下的噪声诊断，省略一阶动量时序，不等真实每一步参数更新。§4.3 chopping 让 floor 一度降低，最短切块有 reset 诱发反弹；§6 loss 与能力并不同行，切碎文本显著伤下游，intra-document masking 的效果也绑定 packing。§7 regime-aware 规则是基于匹配该噪声估计的 conditional 配方，限 GPT 125M–1B、FineWeb-Edu/Gutenberg 及披露训练长度；不能用单个 \(S^*\) 作为硬阈值，更不以此缩掉任务需要的长上下文。

### [2612.03353v1 — Looking Is Not Grounding](https://arxiv.org/html/2612.03353v1)

§3–6、图2/表2、附录 E：同 LLaVA-1.5-7B 在相同 captioning/LoRA 设置下比较 CE-only 与真实 mask 的注意力附加项（含匹配 λ 的错误区域监督对照，不称 realized loss 相等）。三项定位指标明显变化，但各 grounding 行为的任务成绩未随之稳定提高；把注意力推向错误区域亦未改变整体表现。不能据此说 attention 不参与因果，也不能排除其他模型、输入干预或约束位置会变化。Ch23 已有判据“内部 sensor 不认证 grounding/原证据”，本试验给直接负例，不需附加论文式段落。

### [2612.03368v1 — Fewer Tokens Are Not Enough](https://arxiv.org/html/2612.03368v1)

§§3–5、表4–5：固定若干 byte-BPE 初始合并保护字母组合；59M LM、三个 seed、预先判定规则，分别报告相同 token 和 byte 口径。用同 tokenizer 训练语料的普通 BPE 后性能相近，FLORES+ 上若干优势消失，含 joiner 文本仍可退步；少 token 与模型 loss 及文本有效长度的收益分开，相同语料域而非字形保护很可能解释该设置的主要质量差。

### [2612.03595v1 — Over-Amplified Directions](https://arxiv.org/html/2612.03595v1)

§§3–5/Fig. 2/Table 2：在已微调权重附近小步向旧权重回缩，旧域损失可有一阶改善，新任务代价含显著二阶项；以方向能量作为只依赖两个 weights 的选择代理。与 global scaling 要按相同下游代价插值匹配，不能仅比原始恢复量。RoBERTa 主实验及两个 decoder 族是有限验证；全量更新亦可改善、不必存在所谓 intruder，不能据此断言范数一定定位所有因果方向。

### [2612.03956v1 — RLVR and old answers](https://arxiv.org/html/2612.03956v1)

§§2–5、图1/表1：固定修改题的历史答案，与 sibling answer 及在独立半份采样识别的常见错答比较；在一套自主 RLVR 另设远题与随机奖励对照。新撰写题上旧答案上升不复现，但风格/来源同时变化，不能独断预训练记忆因果。§8 六公开对共三类配方、部分共用基座，若把模型对当总体样本，旧答案比率区间跨 1；有限数据不是整体数学推理退步或一律没有泛化。

### [2612.02632v1 — fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding](https://arxiv.org/html/2612.02632v1)

§3/Fig.3 先投影前一步中晚层 hidden，作为下步输入附加量，训练用 stop-grad 双计算和 LoRA，部署才逐步转送。§4/Tables 1–2、5 以匹配 Euler 步数在 DiT/SiT/REPA 比较，Inception recall 有反退，适配强度和引导改变点位。额外状态、训练与实际延迟计费，不说通用免 CFG 或生成指标全部改善。

### [2612.02712v1 — Language as a First-Class Citizen in Multimodal Representation Learning](https://arxiv.org/html/2612.02712v1)

§§3–4/Table1 用单一冻结 Qwen3-14B 中间层作 ref，训练已配对图像/声音/视频时把语言共享方差作为目标，保独立私有部分；目标模型的 bridge 用共享纯文本。不需要 target 配对不等整个系统无需模态标注，ref 选层的 +9.7 至 +16.0pp 反例说明适配高度依赖 reader/深度。自身 groundedness rubric 不等独立因果、跨模态重建/所有后端都成立；不采医疗成分。

### [2612.02720v1 — Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/html/2612.02720v1)

§IV–V/Fig.2 从 base 轨迹失败产生有 GT 的文字评估；teacher 看失败轨迹和评价，学生只看普通部署输入，难例蒸馏、易例保 SFT；KL bottleneck 避免太依赖 privileged signal。与继续 SFT、标准蒸馏、去信息的 critiques/不同 privileged 控制比较；WOD scorer 和 NAVSIM pseudo loop 不能证明实车标定或安全。

### [2612.02746v1 — CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning](https://arxiv.org/html/2612.02746v1)

§3 用保留 log-prob 的历史链作行为策略，以新 critic 重算 baseline，KL 门停止。§5/Table3 同 environment interaction 预算，但旧链使训练墙钟多花约 24%（Transport）；低漂移 H=4 有用，高漂移 D3IL H=8 即使有门也崩，dense locomotion 非显著。预注册 fresh seed 复现三个稀缺格，理论的理想 IS 估计最优阶不是实现的通用 replay depth。

### [2612.02848v1 — Order-Marginalized Scoring for Any-Order Autoregressive Models](https://arxiv.org/html/2612.02848v1)

§§3–4 对同一候选改变揭示顺序，条件模型未被约束成完全一致联合分布。OMS 以 Monte Carlo 估各 order 的平均 logp，而非 log(mean p)；§5.1/.2/.4 的 PCFG、Sudoku fixed-pool/select、OpenWebText infilling 区分结构对称收益和普通 text infilling 无明确提升。多次打分与采样代价分开，不移植域外结果。

### [2612.02867v1 — A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes](https://arxiv.org/html/2612.02867v1)

§§3–5 短窗口通过预训练 Jacobian 透镜所拟合的向量写入局部层，之后撤掉干预，比较 forced-Okay 与预先验证子集、选择性失败救援及全样本。§7 有 14B 的匹配长度控制无法分辨两者；可读四方向在 8B 的结果不等所有层/模型同因果，输出自检词也不等推理可靠。

### [2612.02901v1 — Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions](https://arxiv.org/html/2612.02901v1)

§§2–4 用已知奖励/终止与同环境的 Q 值把 Bellman 残差变为对转移的线性读；若新 value 位于源测量加常数的近似 span，可控一步 backup，冗余 Q 会放大噪声。FourRooms 与多个小连续控制实验含预算/扰动控制，连续模型不是有限状态可识别性定理，环境或支持变化不保证规划。

### [2612.02929v1 — Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets](https://arxiv.org/html/2612.02929v1)

§§3–6/Table6–9 同训练步、同一 labeled/all-image 人口的 2×2：短程 SupCon 优势可长程逆转；全标签 linear probe 排名不能当 5k-label downstream 的表现，预留调参集也占有限标签。§8：小 ResNet、低分辨率、类均衡且 unlabeled domain 相近，固定步数不自动等任意 FLOP/墙钟。

### [2612.03006v1 — Distilling Language Knowledge Across Generative Processes](https://arxiv.org/html/2612.03006v1)

§§2–4/Table 1、6 将该 token 的候选对未知 suffix 做学生 sample 聚合，用冻结 AR 整段打分，以共享 teacher 计算减少候选成本，不说取到精确双向 posterior。Qwen3.5 4B/9B 按同初始、提示、优化/判分，on-policy 轨迹策略仍各自变化；约 0.1B 只数输出 rollout token，不是训练总费。

### [2612.03011v1 — To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment](https://arxiv.org/html/2612.03011v1)

§3/Fig.2 固定同 history/共享 actor 噪声执行不同 imagined candidates，用有混合成败且可靠排序的格估世界层 advantage，再调 actor；其他部分只保 grounding。§4/Table1 20 held-out scenes 各 task/同起始，同预算未说明全链可比，另扩大 50 scenes 看 actor-only；图片近似但行为不同不等视觉无关，on-policy 与真实执行额外收费。

### [2612.03019v1 — RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos](https://arxiv.org/html/2612.03019v1)

§3/Fig.2 在镜头系表示观测的表面法线运动和接触场，将后者从视频 token features 读出，不需历史 tactile token。§4.6/Table3 同骨干、训练配方比较 skeleton/3D tracks，渲染保真与跟动作、接触结果分别测；五平台是预测指标，不把仅人类视频后训练改称预训练无机器人暴露，也无在线跨本体控制保证。

### [2612.03067v1 — Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://arxiv.org/html/2612.03067v1)

§3.3 与 §4.1/Table 2–3 配对基础 checkpoint、prompt/reward/训练计算预算，浅训练的更廉价 rollout 换更多更新，部署统一按深 D；多模型和视觉/数学受测，浅层输出尚不能用 reward 区分质量时利益消失。不是同训练步效果、非循环模型或无限将浅梯度外推深度。

### [2612.03099v1 — Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration](https://arxiv.org/html/2612.03099v1)

§3 用 ERP 周期性坐标绑定三条 flow 的状态，用 causal mixture attention 读交接，带外部动作/动作缺失分别评估。§4.1/.6 Table6 匹配初始化/数据/分辨率/预算消融，几何来自合成 GT 及部分伪标签，并非同等可测真实尺度；外部轨迹、画面连续和闭环可达性不可互认。

### [2612.03102v1 — BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision](https://arxiv.org/html/2612.03102v1)

§3–4/Table1–2：如果同时翻转 token 与其位置身份而不改变可见域，纯置换的注意力不由此获得独立的信息流；前缀/后缀 mask 才改变同一权重在两趟各能看到什么。匹配调用/算力比较普通 loop 和两路状态读出；CIFAR-10 的同算力 ResNet 更准，支持参数利用不保证同精度或普遍较快。

### [2612.03175v1 — Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D](https://arxiv.org/html/2612.03175v1)

§4/Fig.2 第三人称视频提升为缓存点云，按目标姿态重渲染每块并注入历史路径；§5/Table 1/3 raw-exo、只首块、完全无 exo 及同 generator 对照支持反复锚定。重建约 3.7 分钟与缓存后时延分列，短窗 FVD/对象指标非全优，§6 快运动/遮挡造成稀疏 warp 与误差续传。

### [2612.03195v1 — Target-Entropy Direct Preference Optimization](https://arxiv.org/html/2612.03195v1)

§§3–4/Table 1/4 在 DPO 原目标外对 preferred response 平均 token entropy 目标做双边约束。两基座、多个随机 seed/自动 judge 比较；额外 token-floor 对照同时改聚合和惩罚形状且有单跑，不能归因聚合本身。目标需 dev 校准，也不是保证校准正确率、人类偏好或其它域。

### [2612.03209v1 — AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/html/2612.03209v1)

§§3–4/Table1：先直接预测动作并按 bins 距离给不确定性，再门控原有 CoT；对 fixed-interval、entropy 和总跑 CoT 基线，四 LIBERO 任务/特定模型评估。不是风险概率、非 token-flow VLA 不能直接套，实际时延也含触发额外读与推理。

### [2612.03212v1 — Not Where You Think: Which Steps Matter to Robot Policies](https://arxiv.org/html/2612.03212v1)

§§2–5 从相同 simulator snapshot 配对，只给手部短水平 push；另训练 action residual 在窄窗修正，不使两者成为同 estimand。抓取前剩余偏移与闭合时钟的模型解释 LIBERO-Long，八个 suite 仍有两格未分辨，修正控制不改 gripper，实机一个 policy 未复现全部操纵。

### [2612.03216v1 — Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model](https://arxiv.org/html/2612.03216v1)

§3/Fig.2 原视觉与语言主干同处理 noisy target 和条件，pixel head 加约 500M、关闭 DeepStack，配维度瓶颈与 mask reconstruction；§4.3/Table5 在固定步下 +mask 逆转 U+G 早期均分反退。分离理解、生成、编辑，训练阶段和数据复配不等单个掩码通用修复。

### [2612.03290v1 — MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation](https://arxiv.org/html/2612.03290v1)

§§3–4/Table1：冻结视觉骨干读 metric object state，机器人专用 dynamics 补不可见 controller 状态，再共享 8-step policy；保持 downstream policy 设置比较 learned latent queries，逐项放入 GT 定位 WidowX grasped pose。按各 suite 不同 teacher/人示教协议比，GT 只是诊断，不部署使用；实机比较亦有训练初始化差别。

### [2612.03308v1 — CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation](https://arxiv.org/html/2612.03308v1)

§§2–4/Table2–3 将 Hilbert 顺序的连续四幂块对应到局部方块，用学习 summary 替代完成块。定理给最坏空间 locality 指数，不等 learned summary 保语义；分离无压缩 order 与一层/递归压缩，在 class-conditional ImageNet 和特定模型测得吞吐/质量，不能外推任意图像尺寸、文本或 SLO。

### [2612.03356v1 — GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis](https://arxiv.org/html/2612.03356v1)

§3/Fig.3 依 4D Gaussians transport source features 并逐 DiT 层按覆盖可信度融合，而非先像素渲染再编码；§4/Table2/5 同 1.3B/数据/先验对照，弱几何先验收益更高。较大 14B/不同采样对照不要混作单因果；相机和时序条件成功不等未知环境物理真实性。

### [2612.03361v1 — Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](https://arxiv.org/html/2612.03361v1)

§4–5 未扰动 forward 同时给单边基线和 top-k 地址，扰动时重算概率权重但复用地址；每步刷新路径且冻结 router。固定路径估计不等原非光滑任务梯度；2 个稀疏模型、单 seed 和分类/QA 小样本验证，不保证训练性能，更不宣称免费加速。

### [2612.02556v1 — SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation](https://arxiv.org/html/2612.02556v1)

§§2–6.2.3/Fig.9，在固定慢端 checkpoint 和预测时域情况下改变反应时钟；慢端计划联合手臂/手，快端按 pose-wrench 改手臂，手按慢计划走。40Hz 相对更慢配置有益不等无限提高频率有效，接触集合/硬件/控制器固定，单模块 GPU 速度不能作安全/SLO。

### [2612.02680v1 — Frequency-Steered VAEs: Restoring Fine Details in Low-Resolution Latents](https://arxiv.org/html/2612.02680v1)

§3/Fig.2 做同图频带 swap，在冻结已训练 VAEs 的误差上定位中高频损失。§§4–5/Tables 1、3 启用同结构的频段 distillation 并见 4-channel artifact；post-tuning 改善质感、不是 latent 本就保留所有细节；按同潜空间分组比较分辨率场景，不能承诺全视频/生成评估无损。

### [2612.02751v1 — Statistical Limits in Learning Multi-Head Attention Interactions](https://arxiv.org/html/2612.02751v1)

§§2–3 用固定长度粒子交互和未知矩阵/标量 Hölder 激活、ℓq head-strength 预算，得到 saturation/balanced/dense regimes；dense 非参数项随 q 阈值改变 head count 依赖。上下界同阶要矩阵误差不支配并保分布假设；§5 为模拟，不外推真实可学习 head 数。

### [2612.02876v1 — Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs](https://arxiv.org/html/2612.02876v1)

§§3–4 以其他可见帧与目标事件描述预测移除片段特征，固定 encoder 并保语言目标；与同数据 SFT，在三个 Qwen3.5 size 配对，0.8B 进一步控 mask/目标及同类材料，分报时序 grounding 和理解。自监督仍有配对上下文和视觉目标，未确认理解反过来改善生成，结论不外推其它族。

### [2612.03034v1 — Seen, Forgotten, Regained: Label-Free Temporal Structure Recovery in MLLMs](https://arxiv.org/html/2612.03034v1)

§§3–5/Fig.4/Table1，将中层 CKA 对齐与时序样本的行为监督分开，并以基座 next-token KL 保持原读出。六个 model 中收益大小依初始错配与任务；不以 CKA 低推断信息绝对丢失，一致性和反转任务评测须与一般性能一起看。

### [2612.03136v1 — Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts](https://arxiv.org/html/2612.03136v1)

§§3–7 比较 K 个 experts 的实现后 next-token loss，只给最佳 M 个更新；oracle-NLL 和 benchmark hindsight 利用不可在线取得的正确标签。冻结专家再训 router 未兑现全部潜力，候选多次执行和后训练成本另计，不能登记可上线最优在线路由。

### [2612.03224v1 — Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them](https://arxiv.org/html/2612.03224v1)

§§3–5/Figs.2–4，用两图各只有一个真答的 2×2 比较，分观察偏好样式与图像信号；open judge 的 heldout readout、patching 和控制干预分开，六模型给 readout/原分数融合，放大路径等负控不稳。四格样本需要测试划分，范围依所测 judge；点式/排序定义和 ties 会影响幅度，拒答风险保证限定分布。

### [2612.03240v1 — Policy Forcing: Learning KV Cache Masking Policy for AR Video Generation](https://arxiv.org/html/2612.03240v1)

§4/Fig.2 每 chunk 在去噪步/帧 KV 上逐个 drop 到 STOP，同噪声/历史的反事实组将视频 reward 分到动作选择。§5.5 whole-mask GRPO/反事实 GRPO 对照易收敛为近固定策略；冻结 Self Forcing 练、再测迁移和多 prompt，摄像运动/提示不同的结果不是物理 KV 淘汰或通用内存/端到端节省。

### [2612.03426v1 — MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision](https://arxiv.org/html/2612.03426v1)

§§3–4/Table4 将近期细粒度、远期高压缩与仅训练的 past/future LT 分开；同视觉预算的尺度对照、LT 有无及 compositional 历史依赖分报。RTX4090D/固定 32 动作 5 步的速度是局部 pipeline，附加 compile 和速度 cache 要同开比较；不签真实广域任务无信息损失。

### [2612.03522v1 — SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models](https://arxiv.org/html/2612.03522v1)

§§3–4/Table1 生成 snapshot 隔段动作压缩 token，按重构学习并随图历史提供给 policy；去动作/去视觉分别退化，LIBERO-Mem 和另一历史任务对分工有证。可解码只在给定 token 和解码器协议，历史精确时钟、最大容量、所有布局和真实复杂任务未验证，不能只有两项 headline 资源比。

### [2612.03543v1 — Meta-Learned Test-Time Adaptation of Latent World Models via Counterfactual Supervision](https://arxiv.org/html/2612.03543v1)

§4/图3固定实际决策时点和候选序列，对照 updated/frozen，按动作差异与 horizon 分层；§§5–6/Table3 用模拟器分支监督每组更新系数，部署只见已执行 transition。DINO-WM 效果弱、动力学 shift 未辨改善，模型及分支开销不消失，不能把历史预测好转当候选安全保证。

### [2612.03638v1 — PaRDi: Learning to Preserve and Revise with Discrete Diffusion](https://arxiv.org/html/2612.03638v1)

§§3–4 令离散 token 经 MASK 可再放入修订候选，并用端点条件桥采训练状态，不变位置给常量路径。Table1 以同 LLaDA2.0-Uni 比真实背景 token 留存与编辑遵从；Table4 视觉推理收益不均。保留率不是所有像素不变、单步锁定、通用逻辑正确或速度保证。

### [2612.03683v1 — Looked Up, Not Reconstructed: Vision–Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps](https://arxiv.org/html/2612.03683v1)

§§3–7/Fig.6 在坐标生成窗口改变像素证据，分开平移视觉与语言 position ID；读边在该步而非只在 prefill，key 找候选、value 带位置的干预是局部证据。失败点可能落另一实例、边本身模糊；按嫌疑选择更细编码恢复部分而非全部质量，注意力命中不是位置真值。

### [2612.03760v1 — Reward Fine-tuning of One-step Generators via Backward Drifting](https://arxiv.org/html/2612.03760v1)

§§3–5/Figs.2–3 精确变分近端的后向 Wasserstein 步用 unbalanced OT 代理；2D toy 对步长压力支持与 forward 差异，图像在给定 reward/基座测 fidelity。采样、OT、模型参数拟合近似必须付费，能量不是人评质量，不能转授任意步数/每个梯度步保证。

### [2612.03777v1 — Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection](https://arxiv.org/html/2612.03777v1)

§§5–6/Tables1,3：固定 VLA 及上游规划器，受控已到达 pose 上測 grasp outcome 学 scorer，并与固定、Top-20% 随机、历史最佳点比较。一个基于抓取训练的排序并不必改善整任务所有阶段；十固定模拟场景及外测，不给所有位姿、不同控制器或安全保证。

### [2612.03795v1 — MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models](https://arxiv.org/html/2612.03795v1)

§3/Fig.2 首个 denoising step 共同预测 RGB 和 track，仅保 track 布置动态历史实例外观，然后剩余步生成 RGB。§4/Table2 消融无规划、track-only 和联合训练，不可归因单历史长度；遮挡、track/预测失败会放大错误，生成视频一致性不代表事实/闭环控制。

### [2612.03900v1 — DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models](https://arxiv.org/html/2612.03900v1)

§3 将在线 rollout 分为正负两分布并学习 generator 分布匹配；§4/Tables2–3 同四步初始化比 few-step 基线，multi-step 对照另行标注不同初始化和总 GPU 预算。少 NFE 与训练 critic/样本总账分别看，评测依 reward/评审器；多模态规模结果不是开放域质量保证。

### [2612.03907v1 — Recurloop Transformer: Superposition Across Depth and Tokens](https://arxiv.org/html/2612.03907v1)

§4 将 vertical 对重复权重的复用与 horizontal carry 拆分、用门控及未扰动 token 流并合。§5/Table1 113M–1.3B 同尺度配对 tokens 和 FLOPs，不同规模语料并不相同；推理两 pass Parallel KV 在 BF16 定义，收益不是任意模型相同 wallclock/质量、carry 也并非常量历史全部取代。

### [2612.03912v1 — When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct](https://arxiv.org/html/2612.03912v1)

§§3–5/表1–2 和 §7 只换 500 pairs 的偏好来源，Llama-3.2-3B 4-bit QLoRA、63 个更新、三 seed。greedy rescue/break 抵消；末损失及 reward accuracy 仍近随机，明确没证对已学好的偏好目标无转移，也不泛化其它任务/规模。

### [2612.03945v1 — CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models](https://arxiv.org/html/2612.03945v1)

§§4–5/Table4 用配对接口误差而非修改 frozen 模型，按分布传播后报风险/期望回报。对十个作者域少量样本与仿真对照，若专家内误差占优专门 per-expert 接近；log candidate regret 不是相关误差/超校准支持、事后选择或安全认证。

### [2612.04108v1 — Relation-Mediated Attention for Cross-Modal Information Transfer](https://arxiv.org/html/2612.04108v1)

§3/Fig.2 先在模态内构建关系，以 Δ-RoPE 表达时间窗尺度/位置，再允许 native 或 relation 问询读回。§4 五骨干的相同 relation update 换构造时由 +8.34 pp 到 -4.28 pp；宜保持预测、相位、模型与原 attention 接口一起对照，不能承诺所有时间关系都正确。

### [2612.04116v1 — JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback](https://arxiv.org/html/2612.04116v1)

§§4–5/Table4：flow decoder 从 latent 预测展开候选、让 MLLM 对渲染结果提供语义并与几何反馈合成相对 preference，回到 latent 预测。区分只训 decoder、联合模型和选择性入池；MazeR 消融支持受测组合，不把 judge 升级成任意未来事实真实性或实际执行保证。

### [2612.04158v1 — Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models](https://arxiv.org/html/2612.04158v1)

§§3–5/Proposition3 把高端控制变量映到“世界+自己 controller”的 landing，和惩罚不可达/换高层标签对照，按低层自预测归因是否改高层。比较两层族、多个模拟域；演示单训即使 100k 不一定有益，§6 明示低层毫无进展/底模太弱时失败，未测真实部署。

### [2612.04174v1 — Fast and Adaptive Visual Memory for Video and World Models](https://arxiv.org/html/2612.04174v1)

§§3–5/Table4 固定 backbone，以重建帧预测后帧，保存多尺度 residual tubelets，同时对 motion 和补捉未成功的位置估价；测试 retrieval/tracking/spatial consistency 消融。单 H100 的选择 FPS 与完整生成/读取性能、稠密 memory 差异分别报，不承诺省资源比例或语义无损。

### [2612.04225v1 — DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?](https://arxiv.org/html/2612.04225v1)

§§3–4/Table1 固定模拟引擎和控制接口，训练 4 张地图、外测 13 张；对同上下文翻转末步转向输入，以次帧水平移动的方向反转作为控制代理，另去掉 HUD 对画面测 PSNR/LPIPS。三骨干都呈现可控转向和外观损失不并行，少量 LoRA 主要修复外观。布局、光照等共同改变，不是逐因素识别；一拍转向反事实不等完整转移动力学、长期真实响应或物理控制泛化。

### [2612.04228v1 — Synchro: Learning a Unified Video World Model with View-Time Autoregression](https://arxiv.org/html/2612.04228v1)

§§2–4 从任意视点按 chunk 追加统一记忆，稀疏取 view/time 邻居，二视图教师做边际匹配而非全 joint 多视图。§4.5 分检数据、相机注入和变稀疏；60秒为单流经验长度外推，实时随视点、硬件及 recall/filter 开销变，不能授无限无漂移或准确几何。

### [2612.04334v1 — Native Autoregressive Few-step Video Diffusion Model](https://arxiv.org/html/2612.04334v1)

§§3–5/Fig.2 设置干净历史 writer 与噪声预测器，Decoupled Muon 把两梯度来源分离；用因果 score teacher 蒸少步学生，而非用双向 teacher。UCF-101 300M 的控制与 0.6/2B、64 H200 的主训练分别报，初始化仍用 Cosmos T2I/VAE，不是独立从无预训练起或通用净胜。

### [2612.03272v1 — CRISP](https://arxiv.org/html/2612.03272v1)

§§3.2–3.4, 4–5/Table 1–2：历史问题与决策条件只确定参考人口，动作兼容性则在当版固定 hidden 的 vocab 读头求 log-likelihood 梯度近似相似度；截负兼容度、按 drift 加权且以同参考集成败均值居中，全部早期例同结果时不给信号。WebShop/ALFWorld/Search QA 不把相似度近似称全网络梯度或同环境反事实，buffer/重评估费用不能由成功率抵消。

### [2612.04162v1 — DexScale](https://arxiv.org/html/2612.04162v1)

§III-D 和附录 A/Table I：新 reward 只用于之后环境步，buffer 旧样本不重标；learner 成员边界在 update 之间，已有成员保状态、新成员同步权重和 optimizer；重新起 learner 时也可由 checkpoint 恢复但开空 buffer。§V-A/B 的 4 L40S 和 Kuka–Allegro 单机/集群比较是达到指定 ADR 的 wall-clock 和变更后首次记账，不含申请节点，也不证明任意同样本配比、版本混合稳定或自治运维可靠。

### [2609.33944v2 — ReSync](https://arxiv.org/html/2609.33944v2)

官方 Replacement。定点比较 [v1 §4.4](https://arxiv.org/html/2609.33944v1) 与 v2 §§4.4/5.4、表4/附录 D：原守住指定 world target 但成本为 3.4× native forward；v2 支持用更大步少调用到附近同进度，四步 +2.60 pp、八步 +3.54 pp；优化后的四 H800/固定精度 P90 在 1.6 秒 chunk 时钟内，原研究实现在单 H800 同窗仍会等待。960-rollout 离线 replay 加实测 per-decision 时延不是现场无暂停、相同端到端费用或脱离 RoboCasa/工作点仍成立。

### [2611.38381v2 — Append-Observational Geometry](https://arxiv.org/html/2611.38381v2)

官方 Replacement 标识 Major revision，不是从旧稿重复计数。Thms. 15、18 增加正交方向 probe、`d_k ≥ L`、标量有界 value、规定查询域、key reference radius 随 `log(L−1)` 的显式构造。当前归一输出全同，但共同附加可露出缺失 mass，固定构造的阈值可不随长度消失；有限单位权重 suffix 的考察有线性 horizon，跨 session 共享/私有坐标不能用当前相同 output 全部合并。Cors. 23–24 的 dyadic drift 依赖每次正 surrogate uniform relative residual；`O(log log T)` 只描述保存正原子**权重**的位宽（kernel 紧域/动态范围和误差固定），不含 keys/values 或全部缓存 bytes。Ch45 已将 numerator/mass 与拼接分列；这份只证 bounded single-head/open-loop、连续表示的反侧，不是工程压缩策略、端到端语义或通用位数定理。

## 日期、版本及抽样排除

- 先前正文：`2612.04352` Praxis-1 已有较早的 [Runway 原始长技术报告](https://runway.com/research/praxis-1-video-pretraining-to-robot-control)（页面标 November 2026，§10.1 已有真未来/想象未来的同干预）及 [11/11 发布](https://runway.com/news/company-news/praxis-1-is-now-available)，不以 arXiv 首次收录重计。 `2612.02850` 的 Nemotron 3.5 模型家族先有 [NVIDIA 作者博客](https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval)（2026-10-21）；不重复登记已发布模型或现有 text index 兼容卖点。 `2612.03084` 当前官方 comments 已明确 Published at ICML 2026，不将当日 arXiv 当首次发表。
- 重要修订与非重要修订：`2612.01267v2` 的 hybrid joint Ruiz 定点比较 v1/v2 §§4.2、5.4/Table3；相同 112.0→30.6/22.6 MiB、同约束，主要重写阐释，未重复入选。`2611.24963v2` comments 明确 polish，且作者给出 2025-12-09 同结果、代码早公开。仅论文编号上涨、camera-ready 或新排版不入选。
- 范围或边界：`2612.02458` 数学形式化配对预测、`2612.02461` 自适应测验指标题、`2612.02464` 矿产勘探、`2612.02472` sepsis、`2612.02743` 聚变等离子模拟、`2612.02861` MRI 组织、`2612.03068` EEG 分类、`2612.04304` 生物序列均不把应用指标误记为项目主线进展；攻击性模型/工具条目仅按范围排除，不复述机制或测试路径。
- 贡献边界样本：`2612.02732` HAViST 按多个已有视觉/音频监督对齐，未见去解释原粒度边界的对照；`2612.02971` W2M 保已有文本/网格选择的窄分割接口，在相同读出约束下未提出可独立采用的模型/系统结论；`2612.03252` 保空间对应的 frozen readout 验证主要仍为特定视觉决策接收端；`2612.03427` recovery 是传统低维控制的 reachable-set 与已选不确定性表示，非新的 VLA/基础模型；`2612.03778` 只改变一个 OpenOrca 分类任务的成本工作点，送系统切片评价成本结论。

## 需隔离的早公开线索

- `2612.03961`：在 arXiv 本窗可取正文并找到 NeurIPS 同标题 [官方 poster 151512](https://neurips.cc/virtual/2026/poster/151512)、[OpenReview a64w6jVtnu](https://openreview.net/forum?id=a64w6jVtnu)；两入口分别不可读与 browser challenge，官方 API 403。能定位早评审和补回实验线索，不能核定最终公开正文本窗前后/是否为新加实质证据。重开只需要可读 OpenReview public note 的实际公开时戳及 PDF、或正式会议可核定日期的版本正文；不采用其专家调度结论，也不以 arXiv listing 时间覆盖更早线索。
- `2612.03299`：作者 [高校列表](https://casl.korea.ac.kr/publications/papers)支持 NeurIPS 已接受，且有早于当窗的同标题全文线索；这些并不定稿日期。隔离，待同版本的 proceedings/OpenReview 公开日期、正文及与 [arXiv v1](https://arxiv.org/abs/2612.03299v1) 差分；不按 v1 标记重归属或引用模型合并结果。
