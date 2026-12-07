# Daily Research — 2026-12-04

**规范：** V3
**窗口：** 2026-12-03 ～ 2026-12-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T09:12:53+08:00

## 1. 结论

本窗共审阅 **109 个唯一材料家族**：arXiv 99 个首次公开稿（含从 Cross 定点核定首公开的一项）、7 个重要修订家族，以及 3 个机构发行家族。86 项标准、23 项深入；宽 CS 公告的 1,472 条是定位和查漏范围，不是本次的候选或逐项审阅数。Books 的 6 处实际整合和 3 项已有覆盖已复核。§5 保留的外部缺口不纳入正面证据或覆盖断言。星期五，无到期 Weekly。

六处更新围绕几类容易误用的边界：

- **记忆和表示（Ch22，两个改动）**：矩阵 rank 约束精确重构，但不直接约束所有识别口径；删掉旧输入后，后续写入也可能变，单次按状态差减掉旧值不等重放。
- **训练/控制（Ch28、Ch26）**：同文档样本的梯度相关性使固定 tokens 下的 batch 与序列长度不可直接互换；评估报警要比较决策时点仍在执行的轨迹，报警有效也不等接管能恢复。
- **推理（Ch45、Ch48）**：精确 softmax 对共同 K 偏移的不变性不能跨过量化舍入；同一批次草稿带来的步时成本由多个请求共担，需与各自提交进度分账。

Gemini Live 的首音、整个交互就绪与翻译词级滞后不应混算；Claude Code、Qwen Code 的本窗改变只支持各自发行所声明的授权或调度边界。原环境中的结果不作通用吞吐、正确性或安全保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)近端、[RSS](https://openai.com/news/rss.xml)前 18 条至 11-24、[Deployment Safety](https://deploymentsafety.openai.com/)至 12-02 Dots / 11-23 GPT-6.2。 | 已检查 | RSS 五条落窗；无新系统卡。对齐综述的回放方法和评估偏差证据均已公开，其余是客户或需求案例。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)最新栏目、[News](https://www.anthropic.com/news)到 12-02 PQC / 11-20、[Claude Code](https://github.com/anthropics/claude-code/releases.atom)相邻 v2.1.336～334。 | 已检查 | v2.1.335 入选；其余旧版与下一窗版不计。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)从 December 区段至 November；[Google Research Blog](https://research.google/blog/)12-03→11-25；[DeepMind Publications](https://deepmind.google/research/publications/)11-29→10-27 及 [Google Research Publications](https://research.google/pubs/)日期字段；[API Changelog](https://aistudio.google.com/docs/changelog)核 Dec 3/2 相邻变更。 | 受阻 | Live / Live Translate 公开已证；独立 Interactions 更新是次日，医疗领域稿排除。Google Research 论文目录缺可验证的当日切片，见 §5。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)近端卡 11-09→11-06；[旧博客](https://ai.meta.com/blog/)近期与[旧 FAIR 论文目录](https://ai.meta.com/research/publications/)。 | 受阻 | FAIR 当日可核切片未恢复，见 §5。 |
| SRC-QWEN | [原博客](https://qwenlm.github.io/)、[Research](https://qwen.ai/research)、[模型发布](https://docs.qwencloud.com/changelog/models)11-25 上沿，[Code 发行](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=30)检查相邻 v0.29.4～v0.29.2。 | 受阻 | Code 夜版／正式版／SDK 归一个家族；缺模型研究目录，见 §5。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)模型/Harness、[Research & News](https://deepseek.com/en/news/)新闻 09-10、研究 06-24→02-25，[API 更新](https://api-docs.deepseek.com/updates/)11-13→10-17。 | 受阻 | 可见条目未见新家族；缺当日完整研究发布切片，见 §5。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)旧池上沿、[研究博客](https://www.kimi.com/en/blog/)10-24→07-16；[Code 发行](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=30)前 30 项至上一窗口，旧 CLI Atom 至 1.52.0。 | 已检查 | 九个 Desktop canary 与两个同一代码谱系的稳定发行；定点查先前 canary 到稳定版的差分，未见新的长期执行契约。 |
| SRC-TENCENT-HUNYUAN | 沿既有暂停。不读动态目录或用他源替代。 | 受阻 | 不记零命中；须解除暂停后才可恢复，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)11-22→08-26，[发布说明](https://docs.z.ai/release-notes/new-released)上沿 08-26，定点查 [feedback #1712](https://github.com/zai-org/feedback/issues/1712)。 | 已检查 | 当窗问题帖是用户报告，缺原厂变更核验，不是新模型或策略公告。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及真实 API 首页（合法 locale，19 篇 11-14→09-28）；中英技术博客上沿均为 11-30；具名 VeOmni 发行至 11-26。 | 已检查 | 验证实际列表已越下沿，无需后页。未用空响应或仓库编辑日作判断。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)11-11→11-05、[ERNIE 发行](https://github.com/PaddlePaddle/ERNIE/releases.atom)仅旧 4.5。 | 已检查 | 可见技术发布未命中当窗。 |
| SRC-XIAOMI-MIMO | [官网 Paper/Blog](https://mimo.xiaomi.com/)近端具名卡到 09-27， [MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom)上沿 v0.1.18（11-27）。 | 已检查 | 未见具名当窗新技术稿或 release。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)博客首条 M4、[中文](https://www.minimaxi.com/blog)11-28→11-24、[Agent 技术博客](https://agent.minimax.io/docs/techblog)11-05→10-29，Code/OpenAgentCore 发行 11-17/07。 | 已检查 | M4 官稿原始时间 `12-04T12:00Z`，属下一窗，未计入。 |
| SRC-ARXIV | [模型学习切片](../_sources/daily-20261204/ARXIV_ML.md)、[系统切片](../_sources/daily-20261204/ARXIV_SYSTEMS.md)、[定点证据](../_sources/daily-20261204/INDEPENDENT.md)：官方 Thursday 3 December CS 公告，New 883 / Cross 64 / Replacement 525 至满页尾；12 类只查本窗约定主题，跨栏按 ID 去重。 | 已检查 | 宽目录不是逐项审阅队列；不使用 Catchup，不声称全学科召回。 |

[机构账本](../_sources/daily-20261204/DISCOVERY.md)保留日期时间原字段、排序/分页条件和排除依据。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Code v2.1.335](https://github.com/anthropics/claude-code/releases/tag/v2.1.335) | 2026-12-03 | 管理端撤销影响活跃本地 MCP 进程，已授审批要考虑闲置时限及对象后来变化；2+2+2=6，涉及授权和纠错。 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83 的连接与当前调用授权分责](../../../../books/part-07-agent/83-mcp.md#mcp-不等于-tool-authorization)，不泛化具体时限。 |
| [Gemini 4 Live / Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) | 2026-12-03 | 同一实时端点支持低延时或后台思考，但可听输出与会话空闲不同；同传首音和词级滞后各有权衡；2+2+2=6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的流式首段、稳定交付与后续滞后](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#声学任务把解码分布时间粒度与可听提交连在一起)。 |
| [Qwen Code v0.29.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.3) | 2026-12-03 | Managed Agent 以同一数据库钟写入并判定 Turn 租约与重试；等待运行时预热不暂停 pull claim 到期；2+2+2=6，涉及正确性。 | 深入完成 | 仅报告：Ch84 的局部版本与状态掌权约束；当前测试不能证混版、全路径和故障切换语义。 |
| [Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement](https://arxiv.org/html/2612.02459v1) | 2026-12-03 | 在不同于 softmax 的复数二次核中精确维护定长状态，量化模型质量和工程成本可独立变化；2+2+2=6 | 标准完成 | 仅报告：Ch22：已讲同核代数提升，这里是复数特例及窄实验 |
| [Linked flows - accelerating flow matching using instantaneous transformations](https://arxiv.org/html/2612.02460v1) | 2026-12-03 | 把积分求解成本搬到训练时的样本 OT 配对，单步采样及密度估计不是免费；2+1+2=5 | 标准完成 | 仅报告：Ch24：小维度条件，不为基础多模态生成承诺 |
| [Polysemanticity Persists Across Layers: Multi-Concept Feature Descriptions for Vision Models](https://arxiv.org/html/2612.02560v1) | 2026-12-03 | 一单元多概念需分簇并逐释义做生成激活筛验，不应用单标签替代表征验收；2+1+2=5 | 标准完成 | 仅报告：Ch5：受有限模型/生成评估器影响 |
| [Knowing When to Yield: An Anatomy of Runtime Failure Alarms for Chunked Diffusion Policies](https://arxiv.org/html/2612.02664v1) | 2026-12-03 | 提前结束泄漏使全轨迹报警 AUROC 虚高；只有固定时点仍在执行者可比较，预测与实际接管须分验；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 闭环监控](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#learned-controller-必须位于可验证的-runtime-assurance-之内) |
| [Hyperparameter Transfer For Reinforcement Learning Post-Training](https://arxiv.org/html/2612.02728v1) | 2026-12-03 | 分离 GRPO objective 的尺度依赖与参数化/特征更新，给宽度迁移可行条件；2+2+2=6 | 标准完成 | 仅报告：Ch33：不外推任意任务/模型/优化器 |
| [MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models](https://arxiv.org/html/2612.02737v1) | 2026-12-03 | 固定运动，仅改相机/ego-exo 视点与外观，分离对外观稳健和跨坐标运动判断；2+2+2=6 | 标准完成 | 仅报告：Ch23：有限数据及外部几何感知质量 |
| [What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers](https://arxiv.org/html/2612.02912v1) | 2026-12-03 | 新任务上的 KL 无法跨优化器预测旧域损失；旧域输入与输出梯度共同定更新敏感度；2+2+2=6 | 标准完成 | 仅报告：Ch30：有限 SFT/模型族；`ΔW` 子空间干预与普遍保留保证不同 |
| [Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning](https://arxiv.org/html/2612.02954v1) | 2026-12-03 | 固定权重/采样下 PPO clip 令数值偏差改变正负有效训练信号，回放 router 后仍有残差；3+2+2=7 | 深入完成 | 仅报告：Ch33，作用于特定 clipped 损失，在线准确率未证因果或优势。 |
| [Linear Attention Has Superlinear Capacity](https://arxiv.org/html/2612.03155v1) | 2026-12-03 | 区分精确值重构、统一可排他的误差圈和最近标签识别，修正把 rank 直接当所有读出容量上限的口径；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 固定矩阵状态](../../../../books/part-02-model/22-long-context.md#固定矩阵状态的-rank-是可寻址关联容量) |
| [Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction](https://arxiv.org/html/2612.03183v1) | 2026-12-03 | 同文档相关性导致每序列梯度噪声有下限，固定 token 数不能按比例互换 batch 与序列长度；3+2+2=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Batch 计量](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量) |
| [Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior](https://arxiv.org/html/2612.03353v1) | 2026-12-03 | 匹配训练与错误区域监督对照，直接证实定位读数改善不能替任务依赖；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 层与 Head 选择](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#层与-head-选择改变的是读出而非原证据) 明确要求独立行为证据 |
| [Fewer Tokens Are Not Enough: A Devanagari Tokenizer with Protected Letter Units, Tested at the Model Level](https://arxiv.org/html/2612.03368v1) | 2026-12-03 | 受保护字形提高 tokenizer 压缩，不保证匹配语料的 LM bits/byte 改善；2+2+2=6 | 标准完成 | 仅报告：Ch11：小模型和特定脚本的一项测量分离 |
| [Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning](https://arxiv.org/html/2612.03595v1) | 2026-12-03 | LoRA 和全量微调都需区分回缩方向上的旧域恢复与新任务损失，intruder 不是必要归因；2+2+2=6 | 标准完成 | 仅报告：Ch30：只支持有限后验回缩曲线，非普适遗忘 detector |
| [RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems](https://arxiv.org/html/2612.03956v1) | 2026-12-03 | 旧答案错误须按先验暴露和新题对照拆开，不能由一个错题集推断 RLVR 普遍放大记忆；2+2+2=6 | 标准完成 | 仅报告：Ch33：分离结果，原因未识别 |
| [fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding](https://arxiv.org/html/2612.02632v1) | 2026-12-03 | 额外跨步特征是独立于 denoised sample 的第二个状态通道；2+2+2=6 | 标准完成 | 仅报告：Ch24：配对特定骨干、步数质量与额外状态 |
| [Language as a First-Class Citizen in Multimodal Representation Learning](https://arxiv.org/html/2612.02712v1) | 2026-12-03 | 训练时隔离语言共享子空间和模态私有补集，允许用文本对齐新 reader 而非重训 encoder；2+2+2=6 | 标准完成 | 仅报告：Ch23：局部可移植构造；已有 frozen interface，不授任意模型 |
| [Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/html/2612.02720v1) | 2026-12-03 | 失败例的纠正教师更强不等更可蒸，需限制其依赖部署不可见信息；2+2+2=6 | 标准完成 | 仅报告：Ch29/26：离线和 pseudo-closed-loop，不作驾驶安全建议 |
| [CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning](https://arxiv.org/html/2612.02746v1) | 2026-12-03 | 内层去噪链可短缓冲复用，方差收益与旧策略迟滞对抗；2+2+2=6 | 标准完成 | 仅报告：Ch26/32：既有内层 MDP 的受限 replay 分支 |
| [Order-Marginalized Scoring for Any-Order Autoregressive Models](https://arxiv.org/html/2612.02848v1) | 2026-12-03 | 训练对次序对称不保证固定生成序列评分一致，跨 order 打分是不同估计目标；2+2+2=6 | 标准完成 | 仅报告：Ch24：算术平均 log-score 不是概率混合的 log |
| [A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes](https://arxiv.org/html/2612.02867v1) | 2026-12-03 | 短时隐藏注入可改变后续解码状态，必须和触发词、额外 token 预算分离；2+1+2=5 | 标准完成 | 仅报告：Ch5/8：Qwen3 思考模式有限因果，不读出唯一机制 |
| [Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions](https://arxiv.org/html/2612.02901v1) | 2026-12-03 | 多个冻结 Q 只需张成新目标的 Bellman 读数方向，而非识别全转移；2+2+2=6 | 标准完成 | 仅报告：Ch25：任务读出跨越转移可识别性的限定证据 |
| [Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets](https://arxiv.org/html/2612.02929v1) | 2026-12-03 | 少标签时，用在 pretrain 与留到下游的选择会随步数和后验调参权限反转；2+2+2=6 | 标准完成 | 仅报告：Ch28：小视觉模型/标注协议的条件性数据效率 |
| [Distilling Language Knowledge Across Generative Processes](https://arxiv.org/html/2612.03006v1) | 2026-12-03 | AR 左前缀 logits 无法代表 diffusion 双侧已知条件，改以序列评分和可见后缀估软目标；2+2+2=6 | 标准完成 | 仅报告：Ch24/29：匹配学生 rollout 的另一路监督 |
| [To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment](https://arxiv.org/html/2612.03011v1) | 2026-12-03 | 世界生成作为 actor 的隐式决策，需同时用真实后果约束其事实预测与 task value；2+2+2=6 | 标准完成 | 仅报告：Ch25/26：实证与现有预测/决策双验并存 |
| [RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos](https://arxiv.org/html/2612.03019v1) | 2026-12-03 | 把接触和视觉动作统一于相机几何，而不是按机器人关节编号训练历史预测；2+2+2=6 | 标准完成 | 仅报告：Ch25：跨本体预测/离线选择不等通用闭环控制 |
| [Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://arxiv.org/html/2612.03067v1) | 2026-12-03 | 递归权重共享时，训练 rollout 深度与部署复用深度不必相等；2+2+2=6 | 标准完成 | 仅报告：Ch28：浅层需有足够有信息的 reward |
| [Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration](https://arxiv.org/html/2612.03099v1) | 2026-12-03 | 世界视频、动作及深度持久状态需共用球面坐标，不能把几何仅作为输出；2+2+2=6 | 标准完成 | 仅报告：Ch25：ERP 有限替代分支，开放环视觉结果 |
| [BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision](https://arxiv.org/html/2612.03102v1) | 2026-12-03 | 位置倒序未必改变注意力可见性，需 prefix/suffix mask 真正打破双流程对称；2+1+2=5 | 标准完成 | 仅报告：Ch17/28：小视觉网络负结果和复用权衡 |
| [Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D](https://arxiv.org/html/2612.03175v1) | 2026-12-03 | 每个生成 chunk 可重锚外源观察而非只续生成历史，减少误差递归放大；2+2+2=6 | 标准完成 | 仅报告：Ch25：独立真观察接口受 warp 与相机覆盖约束 |
| [Target-Entropy Direct Preference Optimization](https://arxiv.org/html/2612.03195v1) | 2026-12-03 | DPO 排序与 preferred token entropy 是不同控制面，目标区间可避开单向推高/压低；2+2+2=6 | 标准完成 | 仅报告：Ch34：自动偏好评估和局部熵控制 |
| [AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/html/2612.03209v1) | 2026-12-03 | 连续动作离散桶的距离应该进入迟疑判断，token entropy 把远近同权会错分；2+2+2=6 | 标准完成 | 仅报告：Ch26：动作量化合约不同，固定门限与代价需重校 |
| [Not Where You Think: Which Steps Matter to Robot Policies](https://arxiv.org/html/2612.03212v1) | 2026-12-03 | 触点重要性需按实际闭环可恢复性解释；受控 push 最难补偿在闭合之前，不能只看关键帧；3+2+2=7 | 深入完成 | 仅报告：Ch26：阶段与损失的因果定位限指定控制器 |
| [Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model](https://arxiv.org/html/2612.03216v1) | 2026-12-03 | 复用原 VLM 感知和语言主干直接对 noisy pixels 工作，重构任务可能缓解理解/生成互扰；2+2+2=6 | 标准完成 | 仅报告：Ch24/23：不是零 generation head/代价 |
| [MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation](https://arxiv.org/html/2612.03290v1) | 2026-12-03 | 具有单位与姿态类型的中间状态允许逐字段替换，定位冻结模型到控制器所丢信息；2+2+2=6 | 标准完成 | 仅报告：Ch26：受限模拟/实机跨本体，不是视觉真值证书 |
| [CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation](https://arxiv.org/html/2612.03308v1) | 2026-12-03 | 空间遍历本身可为可压缩 cache 定义多尺度块，并非训练后随机淘汰；2+2+2=6 | 标准完成 | 仅报告：Ch24：遍历/块压缩的视觉专用分支 |
| [GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis](https://arxiv.org/html/2612.03356v1) | 2026-12-03 | 在同 geometry 先验下，传 feature 和传带洞渲染像素不是等价条件；2+2+2=6 | 标准完成 | 仅报告：Ch25：先验不完整时选择传输接口 |
| [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](https://arxiv.org/html/2612.03361v1) | 2026-12-03 | 离散专家跳变混入有限差分；冻结本步路由身份但重算连续系数可隔离偏差源；2+2+2=6 | 标准完成 | 仅报告：Ch28/21：一阶仍可行时不替代，非全部梯度 |
| [SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation](https://arxiv.org/html/2612.02556v1) | 2026-12-03 | 低频规划与触力高频纠偏分时钟，训练与部署共同保留 guidance；2+2+2=6 | 标准完成 | 仅报告：Ch26：原已有快慢控制，含力回路和时间延展的有限对照 |
| [Frequency-Steered VAEs: Restoring Fine Details in Low-Resolution Latents](https://arxiv.org/html/2612.02680v1) | 2026-12-03 | 同 latent shape 下频段衰减不均；高分辨率教师在特定频带监督补回部分解码信息；2+2+2=6 | 标准完成 | 仅报告：Ch23：重建和旧生成模型兼容需分验 |
| [Statistical Limits in Learning Multi-Head Attention Interactions](https://arxiv.org/html/2612.02751v1) | 2026-12-03 | head budget 的最优统计容量依激活光滑性、强度稀疏和数据量的三种区间变化；2+1+2=5 | 标准完成 | 仅报告：Ch15：交互恢复的受限逆问题，不给语言模型 head 配方 |
| [Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs](https://arxiv.org/html/2612.02876v1) | 2026-12-03 | 训练预测被去掉的整事件视觉 latent，可在同语言数据上增加 temporal supervision；2+2+2=6 | 标准完成 | 仅报告：Ch23/28：不是理解/生成必然互益 |
| [Seen, Forgotten, Regained: Label-Free Temporal Structure Recovery in MLLMs](https://arxiv.org/html/2612.03034v1) | 2026-12-03 | 视觉 encoder 可辨时序但 LLM 内表征未必保留；用时间反例和基座 KL 约束复验；2+2+2=6 | 标准完成 | 仅报告：Ch23：CKA 对齐不是独立行为证明 |
| [Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts](https://arxiv.org/html/2612.03136v1) | 2026-12-03 | 用带 target 的 hindsight 最优专才作为反事实诊断，不能和在线路由真实收益合并；2+2+2=6 | 标准完成 | 仅报告：Ch21：保专家潜在质量与可路由性差别 |
| [Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them](https://arxiv.org/html/2612.03224v1) | 2026-12-03 | 真正跟图的 verdict 可与文本偏好在四格反事实分解；读得出证据并不表示裁决使用它；3+2+2=7 | 深入完成 | 仅报告：Ch66/23：配对基准及局部同分布风险约束 |
| [Policy Forcing: Learning KV Cache Masking Policy for AR Video Generation](https://arxiv.org/html/2612.03240v1) | 2026-12-03 | 同帧历史在不同去噪步会有不同效用，按组合反事实比较支持可学遮罩；2+2+2=6 | 标准完成 | 仅报告：Ch24：逻辑 mask 不能当物理隐存回收 |
| [MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision](https://arxiv.org/html/2612.03426v1) | 2026-12-03 | 以训练专用 latent transition 保持压缩历史可辨，不要求推理再生成辅助动作；2+2+2=6 | 标准完成 | 仅报告：Ch25/26：压缩尺度与辅助目标联合而非等价 |
| [SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models](https://arxiv.org/html/2612.03522v1) | 2026-12-03 | 视觉 anchor 间保存已执行动作而非附加图像；动作可解码与历史任务消费独立验证；2+2+2=6 | 标准完成 | 仅报告：Ch26：有损动作摘要不等无损全轨迹 |
| [Meta-Learned Test-Time Adaptation of Latent World Models via Counterfactual Supervision](https://arxiv.org/html/2612.03543v1) | 2026-12-03 | 已执行样本让 TTA 预测变准，不保证没执行的候选动作在同 decision 上变准；2+2+2=6 | 标准完成 | 仅报告：Ch25：模拟器反事实训练，未证动力学迁移/实机 |
| [PaRDi: Learning to Preserve and Revise with Discrete Diffusion](https://arxiv.org/html/2612.03638v1) | 2026-12-03 | 从源画布开始，在同过程保留或可再改，而非把目标背景全重画；2+2+2=6 | 标准完成 | 仅报告：Ch24：重复修改自由度和保留在不同任务评估 |
| [Looked Up, Not Reconstructed: Vision–Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps](https://arxiv.org/html/2612.03683v1) | 2026-12-03 | 模型早期知道对象不等已经确定四条边；坐标读出时刻与视觉/语言位置分离；3+2+2=7 | 深入完成 | 仅报告：Ch23：多个模型的受限逐边干预，不当所有定位 API 的生成因果 |
| [Reward Fine-tuning of One-step Generators via Backward Drifting](https://arxiv.org/html/2612.03760v1) | 2026-12-03 | 一步 generator 无可用逐步轨迹时，可用隐式 transport 更新从黑盒奖励学；2+2+2=6 | 标准完成 | 仅报告：Ch24：理想 JKO 能量下降不等近似模型单调 |
| [Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection](https://arxiv.org/html/2612.03777v1) | 2026-12-03 | 通用控制器能安全到达的位姿与 VLA 能稳定接手的位姿集合不是同一集合；2+2+2=6 | 标准完成 | 仅报告：Ch26：模拟条件下对到达后的能力读出 |
| [MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models](https://arxiv.org/html/2612.03795v1) | 2026-12-03 | 静态可检索历史出现位置，不应当作运动对象未来的位置；先预测轨迹再复用外观；2+2+2=6 | 标准完成 | 仅报告：Ch25：动态派生状态不替代观察 |
| [DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models](https://arxiv.org/html/2612.03900v1) | 2026-12-03 | 少步生成能用在线产物排名的分布拉/推学习，不要求可评似然和可微 reward；2+2+2=6 | 标准完成 | 仅报告：Ch24：比较同初始化/步数，教师免除不等无前置模型 |
| [Recurloop Transformer: Superposition Across Depth and Tokens](https://arxiv.org/html/2612.03907v1) | 2026-12-03 | 跨层重用与跨 token 递推的单流会互扰，分出 token 身份旁路改变共享资源效果；2+2+2=6 | 标准完成 | 仅报告：Ch22：不同阶段语料和推理 schedule 不通用 |
| [When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct](https://arxiv.org/html/2612.03912v1) | 2026-12-03 | DPO 成绩不变可能是偏好目标未学成；用训练验收限制 null 的归因；2+1+2=5 | 标准完成 | 仅报告：Ch34：低预算 null 不是不存在推理信号 |
| [CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models](https://arxiv.org/html/2612.03945v1) | 2026-12-03 | 选择会偏向被低估失败风险的计划；可按相邻交界误差分布传播而非只拼点预测；2+2+2=6 | 标准完成 | 仅报告：Ch25：条件校准非普适安全证 |
| [Relation-Mediated Attention for Cross-Modal Information Transfer](https://arxiv.org/html/2612.04108v1) | 2026-12-03 | 显式跨时间关系可单独经过跨模态 attention，跨度与绝对时间需要明确不同信息；2+2+2=6 | 标准完成 | 仅报告：Ch23：关系 token 不代 native 路径 |
| [JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback](https://arxiv.org/html/2612.04116v1) | 2026-12-03 | 潜变量逐点误差不反映轨迹是否可用；将可渲染候选的几何/语义相对反馈分开训练和评价；2+2+2=6 | 标准完成 | 仅报告：Ch25：judge 只提供变化测量，不是独立事实来源 |
| [Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models](https://arxiv.org/html/2612.04158v1) | 2026-12-03 | 示范子目标与当前 low-level 真正落地状态不等价，讨论 offline support 外不可辨和故障归属；3+2+2=7 | 深入完成 | 仅报告：Ch25/26：支持落地接口诊断；不引入整套新规划器 |
| [Fast and Adaptive Visual Memory for Video and World Models](https://arxiv.org/html/2612.04174v1) | 2026-12-03 | 与其对每帧比相似度裁 token，不如补偿运动并编码重构预测失败的差分；2+2+2=6 | 标准完成 | 仅报告：Ch23/25：压缩 codec 及消费端训法有限对照 |
| [DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?](https://arxiv.org/html/2612.04225v1) | 2026-12-03 | 固定模拟引擎作末步动作干预，可以看到转向读数和场景外观在同一模型里退化不一致；2+1+2=5 | 标准完成 | 仅报告：Ch25：局部转向代理，不证明动力学迁移 |
| [Synchro: Learning a Unified Video World Model with View-Time Autoregression](https://arxiv.org/html/2612.04228v1) | 2026-12-03 | 共用 view-time 历史让单视角延伸与多观察者同步可组合，不能只以单流顺序度量；2+2+2=6 | 标准完成 | 仅报告：Ch25：已生成条件非外部真实观察 |
| [Native Autoregressive Few-step Video Diffusion Model](https://arxiv.org/html/2612.04334v1) | 2026-12-03 | 以因果 teacher 和独立 KV writer 避免将双向基座过一次 ODE 迁移，训练态写/读分叉；2+2+2=6 | 标准完成 | 仅报告：Ch24：选择 native 因果链，非取消所有 pretrained 组件 |
| [Beyond the Rollout Group: Training Language Agents with Credit from Past Decisions](https://arxiv.org/html/2612.03272v1) | 2026-12-03 | 历史同情境并不等同动作；对当前选择拟合的兼容性才让同池成败给不同符号；2+2+2=6 | 标准完成 | 仅报告：Ch33：经验信号不是环境的反事实因果 |
| [DexScale: A Disaggregated, Live-Editable Framework for Continual Robot Learning at Scale](https://arxiv.org/html/2612.04162v1) | 2026-12-03 | 连续运行的异步强化训练需要分别为奖励、旧轨迹、learner group 声明 edit boundary；2+2+2=6 | 标准完成 | 仅报告：Ch36/26：已知可重配形状和训练状态合同下的对照 |
| [ReSync: Re-Aligning the Two Clocks of Asynchronous World-Action Models](https://arxiv.org/html/2609.33944v2) | 2026-12-03 | 重要修订：同世界进度减少前向的轻量方案、新同实现时延与 action-window 侧证；不重复评分 | 深入完成 | 仅报告：Ch26：同一推理接口的算力/闭环校准更新 |
| [Append-Observational Geometry and Nonlinear Widths of Softmax Attention States](https://arxiv.org/html/2611.38381v2) | 2026-12-03 | 重要修订：orthogonal probes 的非消失阈值宽度、共同状态分摊和数值漂移/正权位宽；不重复评分 | 深入完成 | 仅报告：Ch45：正文已有历史 mass 合同；新增结论仅受限数学族 |
| [Write, Return, Reserve: KV Memory for Multi-User CPU LLM Servers under a Memory Budget](https://arxiv.org/html/2612.02487v1) | 2026-12-03 | 把地址保留、写时提交、完成返还和入口最坏量预留拆开；cgroup 余量扣 ready 基线和 margin；2+2+2=6 | 标准完成 | 仅报告：Ch54（物理驻留）；版本和适用限制见下文 |
| [SMART-Sharding: Scaling Per-tensor Sharding Search in LLM Training with Symbolic Dynamic Programming](https://arxiv.org/html/2612.02689v1) | 2026-12-03 | 固定通信轴角色会排除合法 per-tensor 布局；复用 symbolic roofline 表，DP 以 live tensor 的布局一致性为状态，分算 block 时间、weight all-gather 和内存并求可行 cost；2+2+2=6 | 标准完成 | 仅报告：Ch36；版本和适用限制见下文 |
| [MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference](https://arxiv.org/html/2612.02874v1) | 2026-12-03 | 按连续激活区域而非相同历史键复用，以谱坐标路由、局部 predictor 近似 frozen MLP，按覆盖、误差和存储预算选节点；miss 回原 MLP；2+2+2=6 | 标准完成 | 仅报告：Ch49；版本和适用限制见下文 |
| [PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching](https://arxiv.org/html/2612.02987v1) | 2026-12-03 | 即使预测“对”，预取仍可抢 HBM write 带宽、与 KV 抢空间或增加 flash page read；分别以闲余写入、KV 之外容量和 read-disturb 收支限预算，protect hinted entry 至消费；2+2+2=6 | 标准完成 | 仅报告：Ch54；版本和适用限制见下文 |
| [Is High-Bandwidth Flash Cost-Effective? A Cross-Layer Analysis of When and Where It Pays Off in LLM Serving](https://arxiv.org/html/2612.03685v1) | 2026-12-03 | 把 flash 每 bit 便宜转化为限 SLO 的有效吞吐、磨损先到期及剩余价值后，再比较资本支出/token；调度与设备反馈、摆放与堆叠选择均分开；2+2+2=6 | 标准完成 | 仅报告：Ch70；版本和适用限制见下文 |
| [Far, Not Just Long: What Limits Long-Context Speculative Decoding](https://arxiv.org/html/2612.03576v1) | 2026-12-03 | 固定总长移动必需文本位置，与固定相对位置增长上下文分别对照；目标必须能正确读取，才能把接受损失归给 drafter 的训练可见距离或实际窗口；2+2+2=6 | 标准完成 | 仅报告：Ch48；版本和适用限制见下文 |
| [Cadence: Regulating the Speculation Externality in LLM Serving](https://arxiv.org/html/2612.04294v1) | 2026-12-03 | 共享步把实测步时扣给所有活跃请求；各请求只按其实际提交 token×同 batch 大小的 profiled AR 步时获得抵扣，容许损失另计；2+2+3=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 从 Accepted Progress 到真实成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) |
| [Lightning Context Parallel](https://arxiv.org/html/2612.04363v1) | 2026-12-03 | 把 FA4 Blackwell CTA 的闲置 warp 用于 NVLink peer store；输入按消费者 layout 走，依就绪标志读入，必要时在同核合并 partial output；2+2+2=6 | 标准完成 | 仅报告：Ch49（执行计划，非 Ch36 训练）；版本和适用限制见下文 |
| [FlashRetrieve: Ultrafast and High-Throughput Sparse Retrieval using GPU Acceleration](https://arxiv.org/pdf/2612.04332v1) | 2026-12-03 | 并行 worker 共享全局 top-k threshold，block max 给剪枝上界，shared-memory 累积分数；按原稀疏分数 exact（tie/浮点例外），和 ANN 的近似召回指标不能混；2+2+2=6 | 标准完成 | 仅报告：Ch76；版本和适用限制见下文 |
| [TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels](https://arxiv.org/html/2612.03145v1) | 2026-12-03 | 验证先受静态 well-formedness 约束，建立同步/异步事件的保守 happens-before，并以 SMT 检查冲突访存；输入相关合法性条件要随 launch 检查；2+2+2=6 | 标准完成 | 仅报告：Ch49，防御性正确性；版本和适用限制见下文 |
| [Living-off-the-Agent: Enforcing MCP-to-Kernel Capability Boundaries](https://arxiv.org/html/2612.03557v1) | 2026-12-03 | 把工具事件与 OS 身份/因果轨迹归因，而非把普通工程行为本身当恶意；授权包络内的语义改变不由 syscall 裁决，仍需代码/diff 审查；2+2+2=6，安全约束 | 深入完成 | 仅报告：Ch72，保留可信 telemetry 与 action scope 的防御边界；版本和适用限制见下文 |
| [MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing](https://arxiv.org/html/2612.02506v1) | 2026-12-03 | 测试的有效性先由原 bug、已接受修复与备选修复对照；接下来独立记录 solved、repo checks + judge merge-ready、过程/报告可信；2+1+2=5 | 标准完成 | 仅报告：Ch66；版本和适用限制见下文 |
| [The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents](https://arxiv.org/html/2612.02507v1) | 2026-12-03 | 先用相同 100 个参考 seed 确定成对 null patch，再向两个 protocol 仅展示匹配目标分差的真实但不配对分数；分别报告错误归因、决定/弃权率，不能认为高 abstention 就懂得因果；2+1+2=5 | 标准完成 | 仅报告：Ch66；版本和适用限制见下文 |
| [LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models](https://arxiv.org/html/2612.02985v1) | 2026-12-03 | 继承四层的 drafter 从 target 已有 GDN state 继续并只读末 attention 层 KV，免另建 prompt KV 与 drafter prefill；pointer/successor read、sequential head 增强后位，仍由原 target 验证提交；2+2+2=6 | 标准完成 | 仅报告：Ch48；版本和适用限制见下文 |
| [DLA: Decomposed Latent Attention for Looped Language Models](https://arxiv.org/html/2612.02990v1) | 2026-12-03 | 循环复用同一组权重不等 KV 可复用；分开 full-dimensional loop mean 与 latent contrast codes，用 causal 两阶段路径让跨层 cache 写入可用，DLA-SW 近期留 raw 状态；2+2+2=6 | 标准完成 | 仅报告：Ch45；版本和适用限制见下文 |
| [Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error](https://arxiv.org/html/2612.03029v1) | 2026-12-03 | 对所有可比 logits 的共同 K 偏移在精确 softmax 可抵消，但共享范围将大常量转成随 position/邻居变化的 rounding error；3+1+3=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Quantization Objective](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) |
| [μSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines](https://arxiv.org/html/2612.02898v1) | 2026-12-03 | 把原本跨 runtime/library 的优化空间暴露为可重写的 CUDA kernel DAG，固定 checkpoint/deployment 后才搜索融合/重叠；kernel、real-checkpoint smoke、数值微测及 GSM8K 是不同门；2+2+2=6 | 标准完成 | 仅报告：Ch49；版本和适用限制见下文 |
| [WeaveLayer: A General-Purpose Inference Framework Designed to Be Built by Coding Agents](https://arxiv.org/html/2612.03253v1) | 2026-12-03 | 用自包含 Ops、行内 region markers 与同一次 forward 的初始化/数据流记录消费可审的模型代码，不要求为每个部署另建完整引擎；静态图不能自动容纳运行时 Op 分支；2+2+2=6 | 标准完成 | 仅报告：Ch49；版本和适用限制见下文 |
| [CUAnything: Turning Programmatic Workflows into Computer-Use Environments](https://arxiv.org/html/2612.02927v1) | 2026-12-03 | 把程序任务移到截图接口时，不止重刻 UI：各任务保持所需动作可达、状态转移一致、必要信息可见，并用源 grader 与回放核转换；2+2+2=6 | 标准完成 | 仅报告：Ch66；版本和适用限制见下文 |
| [LatentCommBench: Benchmarking and Diagnosing Latent Communication in Multi-Agent LLM Systems](https://arxiv.org/html/2612.03355v1) | 2026-12-03 | 单模型全输入 baseline 与同成员文本 baseline 分开，共享输入的 extra compute 不等私有互补证据；同报任务分、通信 bytes 与端到端时延，干预消息内容检验是否实际消费；2+2+2=6 | 标准完成 | 仅报告：Ch82；版本和适用限制见下文 |
| [ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?](https://arxiv.org/html/2612.03381v1) | 2026-12-03 | 用具名 stages 的 trace 和独立 frozen evaluator 重算提交产物，同时保资源预算、有效性及程序合规三类判断；不能用语言报告或分数接近代替执行证据；2+2+2=6 | 标准完成 | 仅报告：Ch66；版本和适用限制见下文 |
| [Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance](https://arxiv.org/html/2612.03493v1) | 2026-12-03 | 声明强制政策、行动授权、可让步规则和行动后义务，保留一个有权 gateway 的执行资格；编译到实际支持的控制面，无法观察的职责不由自然语言 agent 自证；2+2+2=6，安全约束 | 深入完成 | 仅报告：Ch72，防御性合同；版本和适用限制见下文 |
| [ENCORE: Private Retrieval Beyond Vector Similarity](https://arxiv.org/html/2612.03596v1) | 2026-12-03 | 第一阶段只生成高召回小候选，较低精度 embedding 与 client cross-encoder 分工；二维精度/候选预算不必追逐第一阶段 nearest-neighbor exact，PIR 在两段分别读取并依赖固定批形状与协议假设；2+2+2=6 | 标准完成 | 仅报告：Ch76（检索质量与费用）；版本和适用限制见下文 |
| [AutoCache: Agentic Search for LLM Prefix Cache Compression](https://arxiv.org/html/2612.03651v1) | 2026-12-03 | 压缩程序要符合 hybrid 的 KV/recurrent/sliding state 恢复合同，还要过解压带宽 gate 防止压缩品比 re-prefill 慢；按运行架构选 recipe，质量与存储倍率同时评价；2+2+2=6 | 标准完成 | 仅报告：Ch45；版本和适用限制见下文 |
| [MiniMesh: Breaking Interconnect, DVFS, and Routing Walls for Distributed LLM Inference on Commodity Apple Silicon Clusters](https://arxiv.org/html/2612.03838v1) | 2026-12-03 | 家庭集群要按实测一跳/多跳带宽及空闲 DVFS 决定 TP/PP，不能借用机房拓扑假设；分开状态快照、可回滚验证与 decode-only keep-warm，prefill expert 热度不等 decode；2+2+2=6 | 标准完成 | 仅报告：Ch54；版本和适用限制见下文 |
| [MergePipe: A Budget-Aware Data Management System for Scalable LLM Merging](https://arxiv.org/html/2612.04074v1) | 2026-12-03 | 目录记录 checkpoint identity/块布局与可重放 manifest；planning 先选可跳过的 expert 读，base read 与完整 artifact write 仍不可省；2+2+2=6 | 标准完成 | 仅报告：Ch59；版本和适用限制见下文 |
| [SoftmaxPIM: An HBM-Based PIM Architecture for Accelerating GeMV-Softmax Execution Pipeline](https://arxiv.org/html/2612.04175v1) | 2026-12-03 | 用近 bank 软最大近似替换整向量 max/sum 归约，GeMV→softmax 数据不需往返 host，代价是已学习常数及近似数值路径；有同 ConSmax CPU/GPU 分支区分改算子与新增 data path；2+2+2=6 | 标准完成 | 仅报告：Ch49；版本和适用限制见下文 |
| [Multi-Signal Internal-State Online Quality Monitoring for LLM Serving](https://arxiv.org/html/2612.03021v1) | 2026-12-03 | 共享采集单位是请求×层×步的 activation，不是 probe；每步改 gather 表并切预装 capture node，不重录 CUDA graph，以有界 ring 异步交 host，同一 observation 供多个 probe；2+2+2=6 | 标准完成 | 仅报告：Ch67；版本和适用限制见下文 |
| [ColPiPNN: Lifting Partition-Based Graph Construction for Scalable Multi-Vector Retrieval](https://arxiv.org/html/2612.02602v1) | 2026-12-03 | 建图先在重叠 token 叶聚合出文档候选再用完整 token Chamfer 剪边，避免每次插入都在图上做贵距离；查询用 pooled 低精度摘要先走图、尾部再以原 token code 重排；2+2+2=6 | 标准完成 | 仅报告：Ch76；版本和适用限制见下文 |
| [What Survives Preregistered Testing in Multi-Agent Handoffs?](https://arxiv.org/html/2612.04274v1) | 2026-12-03 | 局部投影合规不证组合 tuple 满足跨角色约束；比较 full/brief、结构化/叙述回传、合并 reread，当实际委派失败、summary 为空或输出截断时不能误归为 interface 效果；3+1+2=6 | 标准完成 | 仅报告：Ch82；版本和适用限制见下文 |
| [Screenshots Are Not State: Transactional Verification and Compilation for GUI Agents v2](https://arxiv.org/html/2611.39728v2) | 2026-12-03 | v2 为三臂统一页面可见正文与预算，撤销旧重复写入差异的因果采用；重要修订，不重复评分 | 深入完成 | 仅报告：Ch81/评价；版本和适用限制见下文 |
| [Forensic Paired Auditing of Multi-Hop Retrieval with Pair-ID v2](https://arxiv.org/html/2608.08944v2) | 2026-12-03 | v2 将选择取证动作与选择返回答案拆开，加入同动作上的 verifier 对照；重要修订，不重复评分 | 深入完成 | 仅报告：Ch76；版本和适用限制见下文 |
| [GateSight: Recurrent Memory Anticipates Attention Memory for Query-Agnostic KV Eviction in Hybrid LLMs v2](https://arxiv.org/html/2610.14754v2) | 2026-12-03 | v2 去掉显式位置/年龄特征后新增在线长推理和逐字查找反侧；重要修订，不重复评分 | 深入完成 | 仅报告：Ch45；版本和适用限制见下文 |
| [Millie 2: Streaming a 177-Billion-Parameter Language Model on Phones at Million-Token Context v2](https://arxiv.org/html/2611.41874v2) | 2026-12-03 | v2 固定 resident pool 的新对照分别记录 cold expert 与 cold KV admission；重要修订，不重复评分 | 深入完成 | 仅报告：Ch54；版本和适用限制见下文 |
| [InferScale: GPU-Native KV Injection for Personalized LLM Serving v3](https://arxiv.org/html/2607.27090v3) | 2026-12-03 | v3 加入同后端与同 host KV 的 CacheBlend 对照，未改变 causal-prefix 合同；重要修订，不重复评分 | 深入完成 | 仅报告：Ch45；版本和适用限制见下文 |
| [Unwrite: Deleting Records from Linear Attention Memory without Replay](https://arxiv.org/pdf/2612.04321v1) | 2026-12-03 | 证实只推送删段瞬间的旧态差异会漏掉后缀写入变化；将同输入反事实分支的维护提前；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 定向编辑](../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行)。 |
| [PreLat: Prefill States as Latent Messages Between Model Families](https://arxiv.org/html/2612.02983v1) | 2026-12-03 | 以固定共享编码面解耦接收侧训练；用错配、逐字反事实和整队吞吐拆开验收跨家族信息交接；2+2+2=6 | 标准完成 | 仅报告：Ch82 已有类型兼容、错配和显式消息退路；这里是特定条件问答的接口实现和实证。 |
| [Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization](https://arxiv.org/html/2612.03270v1) | 2026-12-03 | 低位宽可能破坏局部输出代理的可信度；选择混精度配置还需在同预算重验，而非只看全局排序；2+1+2=5 | 标准完成 | 仅报告：是有限视觉模型的权重量化对照，不是 LLM 或 KV 压缩的部署结论。 |

## 4. 证据与知识整合

### [Claude Code v2.1.335](https://github.com/anthropics/claude-code/releases/tag/v2.1.335)

[发行原记录](https://api.github.com/repos/anthropics/claude-code/releases/tags/v2.1.335)为 `2026-12-03T00:17:36Z`，不是前一窗口的 v2.1.334。此版把 Anthropic Enterprise Admin Console 禁止本地 MCP 的政策应用于正在运行的本地 server，只有管理端允许名单例外；计算机使用审批增加闲置和最长有效期，不再把一次同意当作无限期权限；Worktree 退出确认纠正了确认期间工作树落入新文件或提交、实际删除对象不同于确认所见的情况。三条分别涉及活跃能力、时间边界、确认对象，不能混成简单 UI 修复。厂商只描述 v2.1.335 行为；未披露撤销传播时限、并发进行中调用如何收尾或对所有本地进程的保证，未核运行。Ch83 已分开连接、host policy、调用授权与提交；[Ch78 的 side-effect class](../../../../books/part-07-agent/78-tool-calling.md#side-effect-class-决定控制)继续裁决真正的 effect。可作为现有边界的具体版本实例，不把某厂设置或审批期限写成跨客户端合同。

### [Gemini 4 Live / Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)

官方主公告 `datePublished=2026-12-02T17:00:00Z`，即北京时间 12-03。与 [Live 能力表](https://aistudio.google.com/docs/live-api/capabilities)和 [12-02 API 发行说明](https://aistudio.google.com/docs/changelog#12-02-2026)对读：`gemini-4-live` 默认最小思考，也可开启后台推理/异步工具；首轮语音已结束不等整个交互空闲，异步路径应看服务器的 `interaction_status`。同一事件也可携多种内容。该 API 还描述现场流会话的上下文更新，不是另一个 Interactions API 的文本会话预览。 [模型卡](https://deepmind.google/models/model-cards/gemini-4-audio/)给输入输出和基座依赖，没有披露这些运行合同背后的权重组织。

[Live 技术评价](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=2)是生产 checkpoint 的评价，方法总述为默认采样、pass@1，和公告另外列的高思考结果分读。公告所列 0.39 秒是首音，非工具任务完成或线上 P95；OmniInteract 使用生产 API 和原评价程序，对手分数来自原论文；ProactiveVideoQA 用合成音频与占 82.7% turn 的 WEB/EGO 子集，不是开放真实环境的误打断/安全证明。[Translate 评价](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=2)对 5 个系统、1,500 片段和 12 语言对分别算 AutoMQM、语音自然度/相似度/漂移、VAD 的首音偏移和 S2S ASR-StreamYAAL 的持续词级延迟；相对 Gemini 3.5 Live Translate 的近半首音改善只在测试口径内，不替其所有语言、持续延迟或译文稳定性背书。硬件/精度、batch/并发、完整处理和端到端 SLO 未披露；没有自行试调 API。Ch24 已将初始可听事件、首份确定译文和持续落后分账；第一句先播、任务仍在执行的发布实例不需要另立 owner。

### [Qwen Code v0.29.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.3)

[v0.29.2-nightly.20261202.6a8017e8](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2-nightly.20261202.6a8017e8) `12-02 23:00:07Z` 为本窗首个公开发行，正式版 `12-03 04:05:06Z`，SDK 0.1.44 只是打包正式 CLI。两条 PR 在前一北京时间日已公开合入，故本项记录作为发行的可用语义，不声称新代码首次公开。 [#18953](https://github.com/QwenLM/qwen-code/pull/18953)在 Turn 持有期/重试到期的写入、续租、扫描和读取转为数据库权威时钟；两个 API 实例快慢不同不该在同一目录上得出冲突判断。 [#18915](https://github.com/QwenLM/qwen-code/pull/18915)将本 Turn 的新增需求、开始预热时间、领取期限和真实 holder 分开：未被领取的 demand 到期时，控制面可正确结束对该 Turn 的等待，不取消共享预热；仍由取消或所有权丧失优先。它没有把这些直觉推广成所有 Session/外部 effect 的一致性。

#18953 公布 H2 的时钟偏差/变异对照，有一条 ingest 检查未被该变异回归钉住；PR 的合并记录同时列有 MySQL 相关测试失败，不能将失败直接归因于本改动，也不能宣称生产 MySQL/索引、混版、多节点或故障切换已验证。#18915 的作者单元对照包含被阻塞预热、预热中取得 holder、旧 demand 和取消的区分；共享 catalog 的租约权威时钟不代单实例的预热等待计时，二者不可换用。证据不能替线上负载、端到端延时、恰好一次或永久防重复接管。要依赖新时钟语义，应先结束混版、再按实际后端验收；未本地复现。Ch84 的 [Resume 状态转换](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint)已区分持久状态、当前操作资格与恢复；此处保留新版本的具体时钟/期限验证反例，未新增长期机制断言。

### [Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement](https://arxiv.org/html/2612.02459v1)

§§3–4 从复内积模平方写成 Hermitian rank-one 特征的迹内积，在线累加分子和归一化分母；定长针对固定 head dimension 的该核，不是对指数 softmax 精确降复杂度或使用量子设备。§6 real-stream 三 seed ablation 中未衰减长上下文明显落后 softmax；complex stream / PG-19 128k 中固定衰减带来收益，GLA 仍在成本/效果上有竞争力。A100 数据是局部 attention、不是完整服务。作者此前复数层与 Born 算子来源属于既有相关机制，12/03 公告显示新 exact 实现与实验论点；10/30 是 [提交字段](https://arxiv.org/abs/2612.02459v1)，无据当公开日。Ch22 已有 Power Attention 的“同核精确、不是 softmax 替身、特征阶数有成本”。

### [Linked flows - accelerating flow matching using instantaneous transformations](https://arxiv.org/html/2612.02460v1)

§§3.1–3.4/Alg. 1：先给 latent 与数据样本算匹配，再监督前向映射学最优 transport 的有限样本近似；并非从任意已训练 ODE 无损折成一步；逆映射/密度要另校验。§§4–5 多数测试故意限到 \(D\le16\)，高维配对、预训练/拟合及逆向处理成本不能省略，不能搬用所报速度数量级到图像/视频。

### [Polysemanticity Persists Across Layers: Multi-Concept Feature Descriptions for Vision Models](https://arxiv.org/html/2612.02560v1)

§3 将单元高激活图像先聚类，再为每簇提文字释义，用由该释义生成的图像相对自然图像是否激活该单元作验证。§§4.2–4.5 表1/图3和 §6：ResNet18/50、ViT-B/16 多数受测层在合并近重复并剔除低分释义后仍有多个概念；最高分是一单元多候选的选择，不能与平均候选质量混淆。模糊、覆盖文字等非物体属性及生成器偏好仍是反侧，干预下游行为与单元释义分开。

### [Knowing When to Yield: An Anatomy of Runtime Failure Alarms for Chunked Diffusion Policies](https://arxiv.org/html/2612.02664v1)

§§3–5 和图1/表1：按 replan 收集重叠动作块，保 frozen policy；同 rollout 不用等未来才能知道的长度做真正警报，而把它用作泄漏诊断。保留轨迹长度的置换零假设比 AUROC 0.5 更可比；真正的 fixed-landmark 分母只含当时仍运行的轨迹，观测切片选择不同会改变可辨性。Push-T/Square/Can 的离线排名、早期 landmark 预测和策略回退三层不同。naive resample 的 2,000 成对 rollout 只得 +0.25 pp，95% CI [-2.4,+2.9]；§6 限模拟、近静态、冻结 diffusion 及 training-free 分数，未证学得的 recovery 或物理安全。Ch26 原有触发/fallback 关系，缺少风险集/时点的评价合同。

### [Hyperparameter Transfer For Reinforcement Learning Post-Training](https://arxiv.org/html/2612.02728v1)

§§2–4 对 Llama 式块用 CompleteP 最大特征更新假设分析 token-平均 GRPO，称该 objective 无额外宽度/深度缩放；实验没有 reference KL（\(\beta=0\)）。§5–6：宽 512/1024/2048 固定层数的迁移比单一深度对应更清楚，标准参数化某些任务也能迁移；深度实验和最大测试值 3.6B 的范围不是跨架构定律，也没验证大模型总成本。

### [MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models](https://arxiv.org/html/2612.02737v1)

§§3–4 构造同人体运动分离相机、视点、外观的控制题，图3 限作者设置下 19 个 VLM；相机/ego-exo 都改变任务难度，屏幕坐标和自我坐标的 motion 任务不能互换。§§5–6 用外部几何工具及 probe 提取不同坐标表给冻结 VLM，按题型比较效果，来自加入坐标信息而不是模型天然具备 3D 等变；使用合成/真实切片，代码/数据的计划释放不算已核 artifact。

### [What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers](https://arxiv.org/html/2612.02912v1)

§§3–5：固定模型、数学任务和 LoRA 可写面，以 leave-one-optimizer-out 判别参数距离、新任务 KL 与旧域 general text 上的 K-FAC 近似敏感能量。用热向量/随机方向/低能方向消融保护主要输入子空间，有助相同任务准确率下保留旧域语言建模损失，不证明全部旧能力或对所有训练配方成立。§6：仅 1B/3B Llama-3.2，其中 3B 和 all-linear sweeps 单 seed；注意力投影适配的简化无梯度统计不能直接用于 MLP。

### [Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning](https://arxiv.org/html/2612.02954v1)

§§2–5 区分 fixed-weight/reference、比率乘权、PPO clip 门与在线漂移。BF16 teacher-forced trainer 对自回归 rollout 的误差，只有落在符号对应的 clip 半轴才使 reward 梯度归零；高熵正优势被更频繁压制，且单步 replay 后约三成残差，既不等全部是 routing flips，也不等 replay 无效。§6.3：多 MoE/GPU 是数值对照；15 条在线轨迹是 OLMoE/RLVR-GSM、冻结 experts、每臂三 seed，事前交互不显著。故 bitwise reference 是诊断反事实，不当作 MATH 提升、无训练偏差或生产 kernel 指标。

### [Linear Attention Has Superlinear Capacity](https://arxiv.org/html/2612.03155v1)

定义 §§2–3：固定两组不同单位向量要求适用所有 value assignment；单层无归一 Hebbian state 写外积，读数学向量，并取 `exact`、统一半径内只有目标与 `nearest-of-candidates` 三个不同任务。§5 等维精确容量 \(d\)；§6/7/表4 构造识别 \(\Omega(d^{3/2})\)、固定正容差的可排他重构 \(\Omega(d^{5/4})\)，随机值构造另有 \(\Omega(d^{4/3}/(\log d)^{1/3})\)。Theorem 14 的线性读出上限是 \(O(d^2)\)，不是上下界同阶；仅“误差小”但不排错可容无限多几乎一致的候选，不是有效检索。Remark 37 的归一化/向量缩放变体不能反过来覆盖原 unnormalised exact 合同。若 Ch22 用 rank 约束独立精确读出，应把读向量和已知候选表查最近值明确分开；无真实语言质量、训练可达性、有限精度抗扰或任意 key/value 存取结论。

### [Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction](https://arxiv.org/html/2612.03183v1)

§§3–5，式1、图5：按作者的文档随机效应/有限拟合窗分开 \(1/S\) 项与同文档方差底，再由 \(1/B\) 缩放；高于交叉尺度延长序列主要增加可见上下文，不应机械等比例缩小 batch。AdamW-frame 使用保存的二阶估计作**固定对角预条件**下的噪声诊断，省略一阶动量时序，不等真实每一步参数更新。§4.3 chopping 让 floor 一度降低，最短切块有 reset 诱发反弹；§6 loss 与能力并不同行，切碎文本显著伤下游，intra-document masking 的效果也绑定 packing。§7 regime-aware 规则是基于匹配该噪声估计的 conditional 配方，限 GPT 125M–1B、FineWeb-Edu/Gutenberg 及披露训练长度；不能用单个 \(S^*\) 作为硬阈值，更不以此缩掉任务需要的长上下文。

### [Looking Is Not Grounding: Better-Localized Attention Does Not Ensure Grounded VLM Behavior](https://arxiv.org/html/2612.03353v1)

§3–6、图2/表2、附录 E：同 LLaVA-1.5-7B 在相同 captioning/LoRA 设置下比较 CE-only 与真实 mask 的注意力附加项（含匹配 λ 的错误区域监督对照，不称 realized loss 相等）。三项定位指标明显变化，但各 grounding 行为的任务成绩未随之稳定提高；把注意力推向错误区域亦未改变整体表现。不能据此说 attention 不参与因果，也不能排除其他模型、输入干预或约束位置会变化。Ch23 已有判据“内部 sensor 不认证 grounding/原证据”，本试验给直接负例，不需附加论文式段落。

### [Fewer Tokens Are Not Enough: A Devanagari Tokenizer with Protected Letter Units, Tested at the Model Level](https://arxiv.org/html/2612.03368v1)

§§3–5、表4–5：固定若干 byte-BPE 初始合并保护字母组合；59M LM、三个 seed、预先判定规则，分别报告相同 token 和 byte 口径。用同 tokenizer 训练语料的普通 BPE 后性能相近，FLORES+ 上若干优势消失，含 joiner 文本仍可退步；少 token 与模型 loss 及文本有效长度的收益分开，相同语料域而非字形保护很可能解释该设置的主要质量差。

### [Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning](https://arxiv.org/html/2612.03595v1)

§§3–5/Fig. 2/Table 2：在已微调权重附近小步向旧权重回缩，旧域损失可有一阶改善，新任务代价含显著二阶项；以方向能量作为只依赖两个 weights 的选择代理。与 global scaling 要按相同下游代价插值匹配，不能仅比原始恢复量。RoBERTa 主实验及两个 decoder 族是有限验证；全量更新亦可改善、不必存在所谓 intruder，不能据此断言范数一定定位所有因果方向。

### [RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems](https://arxiv.org/html/2612.03956v1)

§§2–5、图1/表1：固定修改题的历史答案，与 sibling answer 及在独立半份采样识别的常见错答比较；在一套自主 RLVR 另设远题与随机奖励对照。新撰写题上旧答案上升不复现，但风格/来源同时变化，不能独断预训练记忆因果。§8 六公开对共三类配方、部分共用基座，若把模型对当总体样本，旧答案比率区间跨 1；有限数据不是整体数学推理退步或一律没有泛化。

### [fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding](https://arxiv.org/html/2612.02632v1)

§3/Fig.3 先投影前一步中晚层 hidden，作为下步输入附加量，训练用 stop-grad 双计算和 LoRA，部署才逐步转送。§4/Tables 1–2、5 以匹配 Euler 步数在 DiT/SiT/REPA 比较，Inception recall 有反退，适配强度和引导改变点位。额外状态、训练与实际延迟计费，不说通用免 CFG 或生成指标全部改善。

### [Language as a First-Class Citizen in Multimodal Representation Learning](https://arxiv.org/html/2612.02712v1)

§§3–4/Table1 用单一冻结 Qwen3-14B 中间层作 ref，训练已配对图像/声音/视频时把语言共享方差作为目标，保独立私有部分；目标模型的 bridge 用共享纯文本。不需要 target 配对不等整个系统无需模态标注，ref 选层的 +9.7 至 +16.0pp 反例说明适配高度依赖 reader/深度。自身 groundedness rubric 不等独立因果、跨模态重建/所有后端都成立；不采医疗成分。

### [Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/html/2612.02720v1)

§IV–V/Fig.2 从 base 轨迹失败产生有 GT 的文字评估；teacher 看失败轨迹和评价，学生只看普通部署输入，难例蒸馏、易例保 SFT；KL bottleneck 避免太依赖 privileged signal。与继续 SFT、标准蒸馏、去信息的 critiques/不同 privileged 控制比较；WOD scorer 和 NAVSIM pseudo loop 不能证明实车标定或安全。

### [CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning](https://arxiv.org/html/2612.02746v1)

§3 用保留 log-prob 的历史链作行为策略，以新 critic 重算 baseline，KL 门停止。§5/Table3 同 environment interaction 预算，但旧链使训练墙钟多花约 24%（Transport）；低漂移 H=4 有用，高漂移 D3IL H=8 即使有门也崩，dense locomotion 非显著。预注册 fresh seed 复现三个稀缺格，理论的理想 IS 估计最优阶不是实现的通用 replay depth。

### [Order-Marginalized Scoring for Any-Order Autoregressive Models](https://arxiv.org/html/2612.02848v1)

§§3–4 对同一候选改变揭示顺序，条件模型未被约束成完全一致联合分布。OMS 以 Monte Carlo 估各 order 的平均 logp，而非 log(mean p)；§5.1/.2/.4 的 PCFG、Sudoku fixed-pool/select、OpenWebText infilling 区分结构对称收益和普通 text infilling 无明确提升。多次打分与采样代价分开，不移植域外结果。

### [A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes](https://arxiv.org/html/2612.02867v1)

§§3–5 短窗口通过预训练 Jacobian 透镜所拟合的向量写入局部层，之后撤掉干预，比较 forced-Okay 与预先验证子集、选择性失败救援及全样本。§7 有 14B 的匹配长度控制无法分辨两者；可读四方向在 8B 的结果不等所有层/模型同因果，输出自检词也不等推理可靠。

### [Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions](https://arxiv.org/html/2612.02901v1)

§§2–4 用已知奖励/终止与同环境的 Q 值把 Bellman 残差变为对转移的线性读；若新 value 位于源测量加常数的近似 span，可控一步 backup，冗余 Q 会放大噪声。FourRooms 与多个小连续控制实验含预算/扰动控制，连续模型不是有限状态可识别性定理，环境或支持变化不保证规划。

### [Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets](https://arxiv.org/html/2612.02929v1)

§§3–6/Table6–9 同训练步、同一 labeled/all-image 人口的 2×2：短程 SupCon 优势可长程逆转；全标签 linear probe 排名不能当 5k-label downstream 的表现，预留调参集也占有限标签。§8：小 ResNet、低分辨率、类均衡且 unlabeled domain 相近，固定步数不自动等任意 FLOP/墙钟。

### [Distilling Language Knowledge Across Generative Processes](https://arxiv.org/html/2612.03006v1)

§§2–4/Table 1、6 将该 token 的候选对未知 suffix 做学生 sample 聚合，用冻结 AR 整段打分，以共享 teacher 计算减少候选成本，不说取到精确双向 posterior。Qwen3.5 4B/9B 按同初始、提示、优化/判分，on-policy 轨迹策略仍各自变化；约 0.1B 只数输出 rollout token，不是训练总费。

### [To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment](https://arxiv.org/html/2612.03011v1)

§3/Fig.2 固定同 history/共享 actor 噪声执行不同 imagined candidates，用有混合成败且可靠排序的格估世界层 advantage，再调 actor；其他部分只保 grounding。§4/Table1 20 held-out scenes 各 task/同起始，同预算未说明全链可比，另扩大 50 scenes 看 actor-only；图片近似但行为不同不等视觉无关，on-policy 与真实执行额外收费。

### [RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos](https://arxiv.org/html/2612.03019v1)

§3/Fig.2 在镜头系表示观测的表面法线运动和接触场，将后者从视频 token features 读出，不需历史 tactile token。§4.6/Table3 同骨干、训练配方比较 skeleton/3D tracks，渲染保真与跟动作、接触结果分别测；五平台是预测指标，不把仅人类视频后训练改称预训练无机器人暴露，也无在线跨本体控制保证。

### [Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://arxiv.org/html/2612.03067v1)

§3.3 与 §4.1/Table 2–3 配对基础 checkpoint、prompt/reward/训练计算预算，浅训练的更廉价 rollout 换更多更新，部署统一按深 D；多模型和视觉/数学受测，浅层输出尚不能用 reward 区分质量时利益消失。不是同训练步效果、非循环模型或无限将浅梯度外推深度。

### [Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration](https://arxiv.org/html/2612.03099v1)

§3 用 ERP 周期性坐标绑定三条 flow 的状态，用 causal mixture attention 读交接，带外部动作/动作缺失分别评估。§4.1/.6 Table6 匹配初始化/数据/分辨率/预算消融，几何来自合成 GT 及部分伪标签，并非同等可测真实尺度；外部轨迹、画面连续和闭环可达性不可互认。

### [BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision](https://arxiv.org/html/2612.03102v1)

§3–4/Table1–2：如果同时翻转 token 与其位置身份而不改变可见域，纯置换的注意力不由此获得独立的信息流；前缀/后缀 mask 才改变同一权重在两趟各能看到什么。匹配调用/算力比较普通 loop 和两路状态读出；CIFAR-10 的同算力 ResNet 更准，支持参数利用不保证同精度或普遍较快。

### [Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D](https://arxiv.org/html/2612.03175v1)

§4/Fig.2 第三人称视频提升为缓存点云，按目标姿态重渲染每块并注入历史路径；§5/Table 1/3 raw-exo、只首块、完全无 exo 及同 generator 对照支持反复锚定。重建约 3.7 分钟与缓存后时延分列，短窗 FVD/对象指标非全优，§6 快运动/遮挡造成稀疏 warp 与误差续传。

### [Target-Entropy Direct Preference Optimization](https://arxiv.org/html/2612.03195v1)

§§3–4/Table 1/4 在 DPO 原目标外对 preferred response 平均 token entropy 目标做双边约束。两基座、多个随机 seed/自动 judge 比较；额外 token-floor 对照同时改聚合和惩罚形状且有单跑，不能归因聚合本身。目标需 dev 校准，也不是保证校准正确率、人类偏好或其它域。

### [AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/html/2612.03209v1)

§§3–4/Table1：先直接预测动作并按 bins 距离给不确定性，再门控原有 CoT；对 fixed-interval、entropy 和总跑 CoT 基线，四 LIBERO 任务/特定模型评估。不是风险概率、非 token-flow VLA 不能直接套，实际时延也含触发额外读与推理。

### [Not Where You Think: Which Steps Matter to Robot Policies](https://arxiv.org/html/2612.03212v1)

§§2–5 从相同 simulator snapshot 配对，只给手部短水平 push；另训练 action residual 在窄窗修正，不使两者成为同 estimand。抓取前剩余偏移与闭合时钟的模型解释 LIBERO-Long，八个 suite 仍有两格未分辨，修正控制不改 gripper，实机一个 policy 未复现全部操纵。

### [Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model](https://arxiv.org/html/2612.03216v1)

§3/Fig.2 原视觉与语言主干同处理 noisy target 和条件，pixel head 加约 500M、关闭 DeepStack，配维度瓶颈与 mask reconstruction；§4.3/Table5 在固定步下 +mask 逆转 U+G 早期均分反退。分离理解、生成、编辑，训练阶段和数据复配不等单个掩码通用修复。

### [MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation](https://arxiv.org/html/2612.03290v1)

§§3–4/Table1：冻结视觉骨干读 metric object state，机器人专用 dynamics 补不可见 controller 状态，再共享 8-step policy；保持 downstream policy 设置比较 learned latent queries，逐项放入 GT 定位 WidowX grasped pose。按各 suite 不同 teacher/人示教协议比，GT 只是诊断，不部署使用；实机比较亦有训练初始化差别。

### [CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation](https://arxiv.org/html/2612.03308v1)

§§2–4/Table2–3 将 Hilbert 顺序的连续四幂块对应到局部方块，用学习 summary 替代完成块。定理给最坏空间 locality 指数，不等 learned summary 保语义；分离无压缩 order 与一层/递归压缩，在 class-conditional ImageNet 和特定模型测得吞吐/质量，不能外推任意图像尺寸、文本或 SLO。

### [GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis](https://arxiv.org/html/2612.03356v1)

§3/Fig.3 依 4D Gaussians transport source features 并逐 DiT 层按覆盖可信度融合，而非先像素渲染再编码；§4/Table2/5 同 1.3B/数据/先验对照，弱几何先验收益更高。较大 14B/不同采样对照不要混作单因果；相机和时序条件成功不等未知环境物理真实性。

### [Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay](https://arxiv.org/html/2612.03361v1)

§4–5 未扰动 forward 同时给单边基线和 top-k 地址，扰动时重算概率权重但复用地址；每步刷新路径且冻结 router。固定路径估计不等原非光滑任务梯度；2 个稀疏模型、单 seed 和分类/QA 小样本验证，不保证训练性能，更不宣称免费加速。

### [SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation](https://arxiv.org/html/2612.02556v1)

§§2–6.2.3/Fig.9，在固定慢端 checkpoint 和预测时域情况下改变反应时钟；慢端计划联合手臂/手，快端按 pose-wrench 改手臂，手按慢计划走。40Hz 相对更慢配置有益不等无限提高频率有效，接触集合/硬件/控制器固定，单模块 GPU 速度不能作安全/SLO。

### [Frequency-Steered VAEs: Restoring Fine Details in Low-Resolution Latents](https://arxiv.org/html/2612.02680v1)

§3/Fig.2 做同图频带 swap，在冻结已训练 VAEs 的误差上定位中高频损失。§§4–5/Tables 1、3 启用同结构的频段 distillation 并见 4-channel artifact；post-tuning 改善质感、不是 latent 本就保留所有细节；按同潜空间分组比较分辨率场景，不能承诺全视频/生成评估无损。

### [Statistical Limits in Learning Multi-Head Attention Interactions](https://arxiv.org/html/2612.02751v1)

§§2–3 用固定长度粒子交互和未知矩阵/标量 Hölder 激活、ℓq head-strength 预算，得到 saturation/balanced/dense regimes；dense 非参数项随 q 阈值改变 head count 依赖。上下界同阶要矩阵误差不支配并保分布假设；§5 为模拟，不外推真实可学习 head 数。

### [Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs](https://arxiv.org/html/2612.02876v1)

§§3–4 以其他可见帧与目标事件描述预测移除片段特征，固定 encoder 并保语言目标；与同数据 SFT，在三个 Qwen3.5 size 配对，0.8B 进一步控 mask/目标及同类材料，分报时序 grounding 和理解。自监督仍有配对上下文和视觉目标，未确认理解反过来改善生成，结论不外推其它族。

### [Seen, Forgotten, Regained: Label-Free Temporal Structure Recovery in MLLMs](https://arxiv.org/html/2612.03034v1)

§§3–5/Fig.4/Table1，将中层 CKA 对齐与时序样本的行为监督分开，并以基座 next-token KL 保持原读出。六个 model 中收益大小依初始错配与任务；不以 CKA 低推断信息绝对丢失，一致性和反转任务评测须与一般性能一起看。

### [Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts](https://arxiv.org/html/2612.03136v1)

§§3–7 比较 K 个 experts 的实现后 next-token loss，只给最佳 M 个更新；oracle-NLL 和 benchmark hindsight 利用不可在线取得的正确标签。冻结专家再训 router 未兑现全部潜力，候选多次执行和后训练成本另计，不能登记可上线最优在线路由。

### [Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them](https://arxiv.org/html/2612.03224v1)

§§3–5/Figs.2–4，用两图各只有一个真答的 2×2 比较，分观察偏好样式与图像信号；open judge 的 heldout readout、patching 和控制干预分开，六模型给 readout/原分数融合，放大路径等负控不稳。四格样本需要测试划分，范围依所测 judge；点式/排序定义和 ties 会影响幅度，拒答风险保证限定分布。

### [Policy Forcing: Learning KV Cache Masking Policy for AR Video Generation](https://arxiv.org/html/2612.03240v1)

§4/Fig.2 每 chunk 在去噪步/帧 KV 上逐个 drop 到 STOP，同噪声/历史的反事实组将视频 reward 分到动作选择。§5.5 whole-mask GRPO/反事实 GRPO 对照易收敛为近固定策略；冻结 Self Forcing 练、再测迁移和多 prompt，摄像运动/提示不同的结果不是物理 KV 淘汰或通用内存/端到端节省。

### [MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision](https://arxiv.org/html/2612.03426v1)

§§3–4/Table4 将近期细粒度、远期高压缩与仅训练的 past/future LT 分开；同视觉预算的尺度对照、LT 有无及 compositional 历史依赖分报。RTX4090D/固定 32 动作 5 步的速度是局部 pipeline，附加 compile 和速度 cache 要同开比较；不签真实广域任务无信息损失。

### [SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models](https://arxiv.org/html/2612.03522v1)

§§3–4/Table1 生成 snapshot 隔段动作压缩 token，按重构学习并随图历史提供给 policy；去动作/去视觉分别退化，LIBERO-Mem 和另一历史任务对分工有证。可解码只在给定 token 和解码器协议，历史精确时钟、最大容量、所有布局和真实复杂任务未验证，不能只有两项 headline 资源比。

### [Meta-Learned Test-Time Adaptation of Latent World Models via Counterfactual Supervision](https://arxiv.org/html/2612.03543v1)

§4/图3固定实际决策时点和候选序列，对照 updated/frozen，按动作差异与 horizon 分层；§§5–6/Table3 用模拟器分支监督每组更新系数，部署只见已执行 transition。DINO-WM 效果弱、动力学 shift 未辨改善，模型及分支开销不消失，不能把历史预测好转当候选安全保证。

### [PaRDi: Learning to Preserve and Revise with Discrete Diffusion](https://arxiv.org/html/2612.03638v1)

§§3–4 令离散 token 经 MASK 可再放入修订候选，并用端点条件桥采训练状态，不变位置给常量路径。Table1 以同 LLaDA2.0-Uni 比真实背景 token 留存与编辑遵从；Table4 视觉推理收益不均。保留率不是所有像素不变、单步锁定、通用逻辑正确或速度保证。

### [Looked Up, Not Reconstructed: Vision–Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps](https://arxiv.org/html/2612.03683v1)

§§3–7/Fig.6 在坐标生成窗口改变像素证据，分开平移视觉与语言 position ID；读边在该步而非只在 prefill，key 找候选、value 带位置的干预是局部证据。失败点可能落另一实例、边本身模糊；按嫌疑选择更细编码恢复部分而非全部质量，注意力命中不是位置真值。

### [Reward Fine-tuning of One-step Generators via Backward Drifting](https://arxiv.org/html/2612.03760v1)

§§3–5/Figs.2–3 精确变分近端的后向 Wasserstein 步用 unbalanced OT 代理；2D toy 对步长压力支持与 forward 差异，图像在给定 reward/基座测 fidelity。采样、OT、模型参数拟合近似必须付费，能量不是人评质量，不能转授任意步数/每个梯度步保证。

### [Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection](https://arxiv.org/html/2612.03777v1)

§§5–6/Tables1,3：固定 VLA 及上游规划器，受控已到达 pose 上測 grasp outcome 学 scorer，并与固定、Top-20% 随机、历史最佳点比较。一个基于抓取训练的排序并不必改善整任务所有阶段；十固定模拟场景及外测，不给所有位姿、不同控制器或安全保证。

### [MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models](https://arxiv.org/html/2612.03795v1)

§3/Fig.2 首个 denoising step 共同预测 RGB 和 track，仅保 track 布置动态历史实例外观，然后剩余步生成 RGB。§4/Table2 消融无规划、track-only 和联合训练，不可归因单历史长度；遮挡、track/预测失败会放大错误，生成视频一致性不代表事实/闭环控制。

### [DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models](https://arxiv.org/html/2612.03900v1)

§3 将在线 rollout 分为正负两分布并学习 generator 分布匹配；§4/Tables2–3 同四步初始化比 few-step 基线，multi-step 对照另行标注不同初始化和总 GPU 预算。少 NFE 与训练 critic/样本总账分别看，评测依 reward/评审器；多模态规模结果不是开放域质量保证。

### [Recurloop Transformer: Superposition Across Depth and Tokens](https://arxiv.org/html/2612.03907v1)

§4 将 vertical 对重复权重的复用与 horizontal carry 拆分、用门控及未扰动 token 流并合。§5/Table1 113M–1.3B 同尺度配对 tokens 和 FLOPs，不同规模语料并不相同；推理两 pass Parallel KV 在 BF16 定义，收益不是任意模型相同 wallclock/质量、carry 也并非常量历史全部取代。

### [When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct](https://arxiv.org/html/2612.03912v1)

§§3–5/表1–2 和 §7 只换 500 pairs 的偏好来源，Llama-3.2-3B 4-bit QLoRA、63 个更新、三 seed。greedy rescue/break 抵消；末损失及 reward accuracy 仍近随机，明确没证对已学好的偏好目标无转移，也不泛化其它任务/规模。

### [CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models](https://arxiv.org/html/2612.03945v1)

§§4–5/Table4 用配对接口误差而非修改 frozen 模型，按分布传播后报风险/期望回报。对十个作者域少量样本与仿真对照，若专家内误差占优专门 per-expert 接近；log candidate regret 不是相关误差/超校准支持、事后选择或安全认证。

### [Relation-Mediated Attention for Cross-Modal Information Transfer](https://arxiv.org/html/2612.04108v1)

§3/Fig.2 先在模态内构建关系，以 Δ-RoPE 表达时间窗尺度/位置，再允许 native 或 relation 问询读回。§4 五骨干的相同 relation update 换构造时由 +8.34 pp 到 -4.28 pp；宜保持预测、相位、模型与原 attention 接口一起对照，不能承诺所有时间关系都正确。

### [JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback](https://arxiv.org/html/2612.04116v1)

§§4–5/Table4：flow decoder 从 latent 预测展开候选、让 MLLM 对渲染结果提供语义并与几何反馈合成相对 preference，回到 latent 预测。区分只训 decoder、联合模型和选择性入池；MazeR 消融支持受测组合，不把 judge 升级成任意未来事实真实性或实际执行保证。

### [Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models](https://arxiv.org/html/2612.04158v1)

§§3–5/Proposition3 把高端控制变量映到“世界+自己 controller”的 landing，和惩罚不可达/换高层标签对照，按低层自预测归因是否改高层。比较两层族、多个模拟域；演示单训即使 100k 不一定有益，§6 明示低层毫无进展/底模太弱时失败，未测真实部署。

### [Fast and Adaptive Visual Memory for Video and World Models](https://arxiv.org/html/2612.04174v1)

§§3–5/Table4 固定 backbone，以重建帧预测后帧，保存多尺度 residual tubelets，同时对 motion 和补捉未成功的位置估价；测试 retrieval/tracking/spatial consistency 消融。单 H100 的选择 FPS 与完整生成/读取性能、稠密 memory 差异分别报，不承诺省资源比例或语义无损。

### [DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?](https://arxiv.org/html/2612.04225v1)

§§3–4/Table1 固定模拟引擎和控制接口，训练 4 张地图、外测 13 张；对同上下文翻转末步转向输入，以次帧水平移动的方向反转作为控制代理，另去掉 HUD 对画面测 PSNR/LPIPS。三骨干都呈现可控转向和外观损失不并行，少量 LoRA 主要修复外观。布局、光照等共同改变，不是逐因素识别；一拍转向反事实不等完整转移动力学、长期真实响应或物理控制泛化。

### [Synchro: Learning a Unified Video World Model with View-Time Autoregression](https://arxiv.org/html/2612.04228v1)

§§2–4 从任意视点按 chunk 追加统一记忆，稀疏取 view/time 邻居，二视图教师做边际匹配而非全 joint 多视图。§4.5 分检数据、相机注入和变稀疏；60秒为单流经验长度外推，实时随视点、硬件及 recall/filter 开销变，不能授无限无漂移或准确几何。

### [Native Autoregressive Few-step Video Diffusion Model](https://arxiv.org/html/2612.04334v1)

§§3–5/Fig.2 设置干净历史 writer 与噪声预测器，Decoupled Muon 把两梯度来源分离；用因果 score teacher 蒸少步学生，而非用双向 teacher。UCF-101 300M 的控制与 0.6/2B、64 H200 的主训练分别报，初始化仍用 Cosmos T2I/VAE，不是独立从无预训练起或通用净胜。

### [Beyond the Rollout Group: Training Language Agents with Credit from Past Decisions](https://arxiv.org/html/2612.03272v1)

§§3.2–3.4, 4–5/Table 1–2：历史问题与决策条件只确定参考人口，动作兼容性则在当版固定 hidden 的 vocab 读头求 log-likelihood 梯度近似相似度；截负兼容度、按 drift 加权且以同参考集成败均值居中，全部早期例同结果时不给信号。WebShop/ALFWorld/Search QA 不把相似度近似称全网络梯度或同环境反事实，buffer/重评估费用不能由成功率抵消。

### [DexScale: A Disaggregated, Live-Editable Framework for Continual Robot Learning at Scale](https://arxiv.org/html/2612.04162v1)

§III-D 和附录 A/Table I：新 reward 只用于之后环境步，buffer 旧样本不重标；learner 成员边界在 update 之间，已有成员保状态、新成员同步权重和 optimizer；重新起 learner 时也可由 checkpoint 恢复但开空 buffer。§V-A/B 的 4 L40S 和 Kuka–Allegro 单机/集群比较是达到指定 ADR 的 wall-clock 和变更后首次记账，不含申请节点，也不证明任意同样本配比、版本混合稳定或自治运维可靠。

### [ReSync: Re-Aligning the Two Clocks of Asynchronous World-Action Models](https://arxiv.org/html/2609.33944v2)

官方 Replacement。定点比较 [v1 §4.4](https://arxiv.org/html/2609.33944v1) 与 v2 §§4.4/5.4、表4/附录 D：原守住指定 world target 但成本为 3.4× native forward；v2 支持用更大步少调用到附近同进度，四步 +2.60 pp、八步 +3.54 pp；优化后的四 H800/固定精度 P90 在 1.6 秒 chunk 时钟内，原研究实现在单 H800 同窗仍会等待。960-rollout 离线 replay 加实测 per-decision 时延不是现场无暂停、相同端到端费用或脱离 RoboCasa/工作点仍成立。

### [Append-Observational Geometry and Nonlinear Widths of Softmax Attention States](https://arxiv.org/html/2611.38381v2)

官方 Replacement 标识 Major revision，不是从旧稿重复计数。Thms. 15、18 增加正交方向 probe、`d_k ≥ L`、标量有界 value、规定查询域、key reference radius 随 `log(L−1)` 的显式构造。当前归一输出全同，但共同附加可露出缺失 mass，固定构造的阈值可不随长度消失；有限单位权重 suffix 的考察有线性 horizon，跨 session 共享/私有坐标不能用当前相同 output 全部合并。Cors. 23–24 的 dyadic drift 依赖每次正 surrogate uniform relative residual；`O(log log T)` 只描述保存正原子**权重**的位宽（kernel 紧域/动态范围和误差固定），不含 keys/values 或全部缓存 bytes。Ch45 已将 numerator/mass 与拼接分列；这份只证 bounded single-head/open-loop、连续表示的反侧，不是工程压缩策略、端到端语义或通用位数定理。

### [Write, Return, Reserve: KV Memory for Multi-User CPU LLM Servers under a Memory Budget](https://arxiv.org/html/2612.02487v1)

精确版本，§§3–6.11、8。仅报告 Ch54（物理驻留）。把地址保留、写时提交、完成返还和入口最坏量预留拆开；cgroup 余量扣 ready 基线和 margin。Linux page fault / memory trace 定位 stock 启动清零；分开同工作量测试、内存 cap 下经调 stock/排队，以及 prompt 留存与返还。Qwen2.5-1.5B 16k/slot、关闭 prompt-cache 的 12.3× 是峰值用量比，不是 throughput；1.17–1.26× 只在 CPU 未饱和，输出 token 反可能更慢。Intel/ARM、1–14B 与 3 sessions 的有限样本；不推出 mmap 永不 OOM、通用 GPU 或普通生产 SLO。

### [SMART-Sharding: Scaling Per-tensor Sharding Search in LLM Training with Symbolic Dynamic Programming](https://arxiv.org/html/2612.02689v1)

精确版本，§§2.3–2.6、3.1–3.5、4–5。仅报告 Ch36。固定通信轴角色会排除合法 per-tensor 布局；复用 symbolic roofline 表，DP 以 live tensor 的布局一致性为状态，分算 block 时间、weight all-gather 和内存并求可行 cost。CPU 搜索真实计时，但 32,768 TPU、五个合成 GPT-OSS 风格 MoE、1.22–1.78× 每层对比都是 modeled；固定 mesh case 与优化各自 mesh 的收益分开。单层/规则 shape、预取重叠及通信模型不等实机完整训练步或最优生产拓扑。

### [MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference](https://arxiv.org/html/2612.02874v1)

精确版本，§§2–3.5、附录 F/N/O。仅报告 Ch49。按连续激活区域而非相同历史键复用，以谱坐标路由、局部 predictor 近似 frozen MLP，按覆盖、误差和存储预算选节点；miss 回原 MLP。Qwen3.5-9B 的 MME/MMStar 测固定失效 mask、预算/质量及跨负载，M5 Pro 统一内存与 A100 host 重建／GPU miss 两路径不并读。batch=1 的 A100 单 CUDA graph 对照只量 decode；大 batch 的权重读复用及 router/merge 代价会吃净收益，校准误差不保证新负载逐输出保真。

### [PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching](https://arxiv.org/html/2612.02987v1)

精确版本，§§3–7.5。仅报告 Ch54。即使预测“对”，预取仍可抢 HBM write 带宽、与 KV 抢空间或增加 flash page read；分别以闲余写入、KV 之外容量和 read-disturb 收支限预算，protect hinted entry 至消费。FLINT 对 HBM/GPU 实测校准、HBF 对 MQSim；五个 MoE（DeepSeek-V3/V4-Pro、Qwen3-235B-A22B、Llama-4 Maverick、Kimi K2）上固定缓存的 no-prefetch/MoE predictor 消融比整体 HBM min-fit 速度更能隔离机制。大 batch/128K 可因寿命保护放弃绝大部分 prefetch，不能作实芯耐久/吞吐保证。与同日 HBFCostSim 的成本模型不同家族。

### [Is High-Bandwidth Flash Cost-Effective? A Cross-Layer Analysis of When and Where It Pays Off in LLM Serving](https://arxiv.org/html/2612.03685v1)

精确版本，§§III-A–D、IV、V-A–E。仅报告 Ch70。把 flash 每 bit 便宜转化为限 SLO 的有效吞吐、磨损先到期及剩余价值后，再比较资本支出/token；调度与设备反馈、摆放与堆叠选择均分开。A800 实测只校准无 HBF 路径；HBF 的 5.10% 均误差相对于 in-house event model 不是实芯。DS-V4-Pro / Llama-3.1-405B、原权重精度+BF16 KV、1K/1K 与 32K/1K、batch limit 128 的到达和价格假设约束结论；不含完整 OPEX/CPU 成本，不给采购报价、通用 TCO 或寿命承诺。

### [Far, Not Just Long: What Limits Long-Context Speculative Decoding](https://arxiv.org/html/2612.03576v1)

精确版本，§§3.1–3.3、4、5.1–5.5、附录 I。仅报告 Ch48。固定总长移动必需文本位置，与固定相对位置增长上下文分别对照；目标必须能正确读取，才能把接受损失归给 drafter 的训练可见距离或实际窗口。FreeLong 按 target attention 选择句子，把选中证据与近期 token 在 draft 工作集重排，不改 target 的原位置和验证权。RULER、AgentLongBench 与数串/段落定位、十种 drafters 和 SGLang 构成受限证据；长输入本身也会影响接受，证据选错、额外选择开销、短/高并发场景仍需单验。Ch48 已有短窗训练的远位置失配和静态远距压缩；这里只再加控制实验与具体重排结果。

### [Cadence: Regulating the Speculation Externality in LLM Serving](https://arxiv.org/html/2612.04294v1)

精确版本，§§2–4.4、6、附录 A.3/D.9。整合 `INFER-SPECULATIVE-DECODING` [Ch48 从 Accepted Progress 到真实成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)。共享步把实测步时扣给所有活跃请求；各请求只按其实际提交 token×同 batch 大小的 profiled AR 步时获得抵扣，容许损失另计。用最紧余量过滤草稿深度及总 verify budget，而后才排名，始终保 AR。Qwen3-32B BF16/EAGLE-3 greedy、单 H200、SGLang、600s trace×10 seeds；高载段 1.30× AR、1.26× stock SD、31.4%→0.53% 相对回退，并非所有请求端到端改善。主 trace 的 TPOT 从 admission 起计，队列时延另测；profile overshoot 条件被 0.18% 步的 host stall 打破，条件结论允许一轮（overlap 两轮）overshoot，未验长上下文与 expert parallel。

### [Lightning Context Parallel](https://arxiv.org/html/2612.04363v1)

精确版本，§§2.2–2.5、3、4.1–4.6、5、7。仅报告 Ch49（执行计划，非 Ch36 训练）。把 FA4 Blackwell CTA 的闲置 warp 用于 NVLink peer store；输入按消费者 layout 走，依就绪标志读入，必要时在同核合并 partial output。排程不能等未启动 CTA，跨调用用受约束轮换缓冲；concurrent SM 与 copy engine 的对照依 tile 大小。单节点 B200 (2/4/8 GPU)、NVLink 5/NVSwitch、常配 BF16、13 个库按各 shape 最快为基线，核的 geometric mean 1.12/1.23/1.39×；vLLM-Omni、SGLang、FastFrames 的模型 forward 不等完整服务，更未核多节点、其他 GPU 或 backward。

### [FlashRetrieve: Ultrafast and High-Throughput Sparse Retrieval using GPU Acceleration](https://arxiv.org/pdf/2612.04332v1)

精确版本，§§3–5、Tables 2/4/5、Fig. 5。仅报告 Ch76。并行 worker 共享全局 top-k threshold，block max 给剪枝上界，shared-memory 累积分数；按原稀疏分数 exact（tie/浮点例外），和 ANN 的近似召回指标不能混。MS MARCO 8.8M，RTX4090 的 BM25 top-10，39μs 为 batch=1 均值、约 150k QPS 为 batch=32；PISA CPU/SPARe GPU 是独立同类基线。控制 corpus 后提高 host postings 比例带来 PCIe 代价，SPLADE 退得更多，双 4090 的 BM25 QPS 也可能下降。未计 query encoder/agent 回答端，不推 RAG 质量或生产 SLO。

### [TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels](https://arxiv.org/html/2612.03145v1)

精确版本，§§2–4、6.1–6.3、7.1–7.5、9。仅报告 Ch49，防御性正确性。验证先受静态 well-formedness 约束，建立同步/异步事件的保守 happens-before，并以 SMT 检查冲突访存；输入相关合法性条件要随 launch 检查。作者报告在 Hopper/Blackwell 四库 345 个 kernel，不能据此断言跨 block/cluster 同步、中间编译物与真实并发状态、数值等价或所有 kernel 安全。保守工具会误报/超时，拒绝不合格者不是验证通过；不收录缺陷重现流程。

### [Living-off-the-Agent: Enforcing MCP-to-Kernel Capability Boundaries](https://arxiv.org/html/2612.03557v1)

精确版本，§2.2、防御边界 §§3.1/3.3、§§6.9/7.5。仅报告 Ch72，保留可信 telemetry 与 action scope 的防御边界。把工具事件与 OS 身份/因果轨迹归因，而非把普通工程行为本身当恶意；授权包络内的语义改变不由 syscall 裁决，仍需代码/diff 审查。两个 OS 运行不能作双份独立任务，作者重放的 16/16 是其 OS 可观察子集，4 个语义类 0/4，另有有限 SWE-bench 误报对照；信任内核并依赖可收集信号，不覆盖远程服务内部或现场独立 red team。不保留攻击、规避或复现细节。

### [MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing](https://arxiv.org/html/2612.02506v1)

精确版本，§§3.3–3.5、4、5.2–5.4、6.4、7。仅报告 Ch66。测试的有效性先由原 bug、已接受修复与备选修复对照；接下来独立记录 solved、repo checks + judge merge-ready、过程/报告可信。900 轮 400 solved 的 172 merge-ready 是按 rubric 的落差，不是 PR 真被人合入；主要失分不是自动 code-check 失败。三个重复、repo 间异质与 Vue 七任务调 scaffold 的窄比较不可泛化；judge 误差、污染和小样本仍限制证据。

### [The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents](https://arxiv.org/html/2612.02507v1)

精确版本，§§2–5、7、附录 A.1/A.3–4。仅报告 Ch66。先用相同 100 个参考 seed 确定成对 null patch，再向两个 protocol 仅展示匹配目标分差的真实但不配对分数；分别报告错误归因、决定/弃权率，不能认为高 abstention 就懂得因果。优化目标和强迫 yes/no 同时变更、所展示 run 可不同；受限 tabular 任务与作者 judge 的样例控制，不识别两者各自效应，也不外推实际研究 Agent 的总体错误率。

### [LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models](https://arxiv.org/html/2612.02985v1)

精确版本，§§4.1–4.4、5–6、C.1/C.3、D.9。仅报告 Ch48。继承四层的 drafter 从 target 已有 GDN state 继续并只读末 attention 层 KV，免另建 prompt KV 与 drafter prefill；pointer/successor read、sequential head 增强后位，仍由原 target 验证提交。A100 80GB、SGLang 0.5.21、graph on/prefix off、batch 1 greedy 的 Qwen3.5-4B 多图/长文对照，另有 2B/9B 和缓存/批旁证；短文本 DSpark 等可能更快。免一份 KV 不等零状态、零 lookup 或任意 checkpoint/采样数值身份兼容。

### [DLA: Decomposed Latent Attention for Looped Language Models](https://arxiv.org/html/2612.02990v1)

精确版本，§§2.1–2.3、3–5。仅报告 Ch45。循环复用同一组权重不等 KV 可复用；分开 full-dimensional loop mean 与 latent contrast codes，用 causal 两阶段路径让跨层 cache 写入可用，DLA-SW 近期留 raw 状态。Ouro/Huginn 的 BF16 KV、给定 code width 或峰值驻留区间、MATH-500/MBPP+/QASPER 设对照；重建/二次 prefill 与 decode workspace 另计，质量会变且范围不覆盖任意 loop 数、请求混跑 或 SLO。

### [Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error](https://arxiv.org/html/2612.03029v1)

精确版本，§§2.1、3.1–3.3、4.1–4.3、5–7.4、9。整合 `INFER-KV-CACHE` [Ch45 Quantization Objective](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion)。对所有可比 logits 的共同 K 偏移在精确 softmax 可抵消，但共享范围将大常量转成随 position/邻居变化的 rounding error。旋转后的 projection bias 还可本就随位置变化，不属于共同偏移。先构造完整未去偏/去偏网格，再在 shift 坐标或邻居替换重建输出作归因；Qwen2.5 的 4-bit 恢复主要在 shift 坐标，2-bit 邻居变重要，StableLM 需追踪位置变化。八模型敏感度面板、PG19 与 held-out continuation，并拆分 K/V、布局、grid 原点和校准；局部重建误差/attention divergence 改善并不保证预测损失下降。packed storage 和通用运行时收益非同证；不作普遍 low-bit 或吞吐承诺。

### [μSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines](https://arxiv.org/html/2612.02898v1)

精确版本，§§3.1–3.3、4.1–4.3、5.1–5.5、7、附 A/D/E。仅报告 Ch49。把原本跨 runtime/library 的优化空间暴露为可重写的 CUDA kernel DAG，固定 checkpoint/deployment 后才搜索融合/重叠；kernel、real-checkpoint smoke、数值微测及 GSM8K 是不同门。6 个 open-weight MoE，GB300 AgentX 对外部 published frontiers，不是对方栈在同一镜像下重跑；区别 sim acceptance 的性能测试与真实验证的准确度，近 16× 的极端工作点不能签所有 shape，A100/H100 不当同卡或无移植费。不是通用编译器/所有 Agent 可运行保证。

### [WeaveLayer: A General-Purpose Inference Framework Designed to Be Built by Coding Agents](https://arxiv.org/html/2612.03253v1)

精确版本，§§3.1–3.6、4.6–4.8、5–6、附 C/F。仅报告 Ch49。用自包含 Ops、行内 region markers 与同一次 forward 的初始化/数据流记录消费可审的模型代码，不要求为每个部署另建完整引擎；静态图不能自动容纳运行时 Op 分支。AgentX 主要是 DeepSeek-V4.1-Flash/GB300、按规则 matched precision/对外部官方结果，aggregated/disaggregated 需分别比，另有 speech 性能反侧。单工程师/单项目观察不能把速度、可靠性或维护成本因果归于 Agent 分工。作者记录曾移除只在 simulated acceptance 生效的路径，引用的是修后对照。

### [CUAnything: Turning Programmatic Workflows into Computer-Use Environments](https://arxiv.org/html/2612.02927v1)

精确版本，§§3.1–3.6、4.1–4.3、补 S2/S4。仅报告 Ch66。把程序任务移到截图接口时，不止重刻 UI：各任务保持所需动作可达、状态转移一致、必要信息可见，并用源 grader 与回放核转换。DeepSeek-V4.1-Flash 的同 600 AutomationBench 任务下 API 56.17%、GUI 9.17%；回放只证明验过的到达/读取，不校平预算、动作粒度或使用速度，不能作为通用界面能力差。

### [LatentCommBench: Benchmarking and Diagnosing Latent Communication in Multi-Agent LLM Systems](https://arxiv.org/html/2612.03355v1)

精确版本，§§3、4、5.1–5.4、6.2。仅报告 Ch82。单模型全输入 baseline 与同成员文本 baseline 分开，共享输入的 extra compute 不等私有互补证据；同报任务分、通信 bytes 与端到端时延，干预消息内容检验是否实际消费。共输入试验中最强 learned 方案仍比同组文本少 11.81 点、约 12,700 倍 payload；七个受测接口的反例不能证明其他 tokenizer/编码/证据域下隐空间通信普遍不行。Ch82 已规定可见证据、receiver 干预和双向成本三项，保留这个面板的经验值不写新普遍规则。

### [ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?](https://arxiv.org/html/2612.03381v1)

精确版本，§§3.3–3.5、4.1–4.4、5、Limitations。仅报告 Ch66。用具名 stages 的 trace 和独立 frozen evaluator 重算提交产物，同时保资源预算、有效性及程序合规三类判断；不能用语言报告或分数接近代替执行证据。47 个入选任务会缩小超预算训练规模、九种模型–harness 配置不是随机样本。引言的“过四 stage”和 §§4、5 的 execution-success 汇总同列但缺明确对账，保留分账机制，不用不清楚的指标给排名。

### [Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance](https://arxiv.org/html/2612.03493v1)

精确版本，§§4.1、5.1–5.5、6.1–6.2、11.1/11.6/11.7、13。仅报告 Ch72，防御性合同。声明强制政策、行动授权、可让步规则和行动后义务，保留一个有权 gateway 的执行资格；编译到实际支持的控制面，无法观察的职责不由自然语言 agent 自证。Cedar oracle 与 TLA+ / Python 有界检查、4 进程 loopback 和留存日志 replay 权限不同；有限状态、受信 oracle 和受控部署不认证生产 side effect 确认或长期无授权漂移。

### [ENCORE: Private Retrieval Beyond Vector Similarity](https://arxiv.org/html/2612.03596v1)

精确版本，§§3.3–3.5、5.2–5.5、6.1–6.5、A.1/C.9。仅报告 Ch76（检索质量与费用）。第一阶段只生成高召回小候选，较低精度 embedding 与 client cross-encoder 分工；二维精度/候选预算不必追逐第一阶段 nearest-neighbor exact，PIR 在两段分别读取并依赖固定批形状与协议假设。用相同编码、同 reranker/PIR 比较不同 corpus，文本每次仍 197–527 MiB 通信估算/测量组合；query 隐私不等服务器可验证正确性，不把分部计时算端到端部署 SLA。

### [AutoCache: Agentic Search for LLM Prefix Cache Compression](https://arxiv.org/html/2612.03651v1)

精确版本，§§2.1–2.3、3.1–3.3、4.1–4.4、附 B。仅报告 Ch45。压缩程序要符合 hybrid 的 KV/recurrent/sliding state 恢复合同，还要过解压带宽 gate 防止压缩品比 re-prefill 慢；按运行架构选 recipe，质量与存储倍率同时评价。Qwen3.5-9B RULER 32K 的 291.1× 是全注意力 KV 比值，222.6× 是该作者对 codec 下总 cache 的另一分母。受限长检索 benchmark、候选 search 和有限复用路径，不推总 GPU 峰值、任意任务质量或线上 TTFT。

### [MiniMesh: Breaking Interconnect, DVFS, and Routing Walls for Distributed LLM Inference on Commodity Apple Silicon Clusters](https://arxiv.org/html/2612.03838v1)

精确版本，§§2.1–2.3、3.1–3.4、4.1–4.5、5.2。仅报告 Ch54。家庭集群要按实测一跳/多跳带宽及空闲 DVFS 决定 TP/PP，不能借用机房拓扑假设；分开状态快照、可回滚验证与 decode-only keep-warm，prefill expert 热度不等 decode。7×16GiB M4、q8 dense 27B / q4 35B-A3B、严格匹配 K=4 trace 与端到端 PP/EP 对照分开；热/能量只取 GPU 估计或对应传感口径，parity 只在相同拓扑，统计有限，不能证明跨机时钟驻留或全部电费。

### [MergePipe: A Budget-Aware Data Management System for Scalable LLM Merging](https://arxiv.org/html/2612.04074v1)

精确版本，§§III–VI、VII read/warm 对照。仅报告 Ch59。目录记录 checkpoint identity/块布局与可重放 manifest；planning 先选可跳过的 expert 读，base read 与完整 artifact write 仍不可省。Qwen/Llama、Xeon/GPFS 未清空全局缓存，full scan vs planned 同更新与 quality 层分开；6.86× 特定 TIES 且复用 preparation，不能计入首次。I/O budget 非训练收益、非任意 storage 与模型通用 quality。

### [SoftmaxPIM: An HBM-Based PIM Architecture for Accelerating GeMV-Softmax Execution Pipeline](https://arxiv.org/html/2612.04175v1)

精确版本，§§II-B、III-B、IV-A–D。仅报告 Ch49。用近 bank 软最大近似替换整向量 max/sum 归约，GeMV→softmax 数据不需往返 host，代价是已学习常数及近似数值路径；有同 ConSmax CPU/GPU 分支区分改算子与新增 data path。PIM 延迟、功耗和面积来自仿真或估算，规模与并发受设定；WikiText-103 nanoGPT 质量对照不是 Llama 实芯验证，也不能称无损 softmax。

### [Multi-Signal Internal-State Online Quality Monitoring for LLM Serving](https://arxiv.org/html/2612.03021v1)

精确版本，§§4.1–4.3、5.1–5.5、7。仅报告 Ch67。共享采集单位是请求×层×步的 activation，不是 probe；每步改 gather 表并切预装 capture node，不重录 CUDA graph，以有界 ring 异步交 host，同一 observation 供多个 probe。vLLM 0.17.1 / H100、Llama3.1-8B BF16、Qwen3-32B FP8、8K ShareGPT replay 和最多 256 sequences；默认 p50 TPOT 增 ≤0.4%，16-probe stress 1.4–3.8%。xMIx 只支持其中 9 项，非完整等功能；分开合成 PCIe 限流、优先级舍弃和 host 执行负载，不推生产质量、安全覆盖或对所有 activation 零开销。只采用防御性监测。

### [ColPiPNN: Lifting Partition-Based Graph Construction for Scalable Multi-Vector Retrieval](https://arxiv.org/html/2612.02602v1)

精确版本，§§3.1–3.4、4.1–4.3、5.1–5.4、附 A/B。仅报告 Ch76。建图先在重叠 token 叶聚合出文档候选再用完整 token Chamfer 剪边，避免每次插入都在图上做贵距离；查询用 pooled 低精度摘要先走图、尾部再以原 token code 重排。12 数据集、8 家族基线含 AMX 工程强化，统一测相对 Chamfer 的 90% recall 而非答案质量；双 Xeon Platinum 8481C 88 核/1.4TB，MS MARCO v2 7.95B token 的 TQ4 索引约 18.6min，7,500 QPS 与单线程 7.3ms 属不同测量。短文 1-bit 路由反侧是长文/图文 ViDoRe 的 RSQ8 更快；没有真实 RAG 或服务 SLO 结果。

### [What Survives Preregistered Testing in Multi-Agent Handoffs?](https://arxiv.org/html/2612.04274v1)

精确版本，§§4.1–4.2、6.1–6.4、7.2–7.6、12–14。仅报告 Ch82。局部投影合规不证组合 tuple 满足跨角色约束；比较 full/brief、结构化/叙述回传、合并 reread，当实际委派失败、summary 为空或输出截断时不能误归为 interface 效果。机械评分、不用 LLM judge，原任务 reread +5.6 点但独立新任务 +2.4 不显著；另五模型按 ±10 点界检验，Gemma 只对三项 interface 等效，GLM 的信号受截断影响。单 context 最便宜且在所测 Pareto 前沿仍可能损失某些题组质量；测试集、工作量和阈值不能外推普遍无差。

### [Screenshots Are Not State: Transactional Verification and Compilation for GUI Agents v2](https://arxiv.org/html/2611.39728v2)

精确版本，对照 [v1](https://arxiv.org/html/2611.39728v1)，v2 §4.4、Fig. 3 和 Table 5 “Erratum”。仅报告 Ch81/评价。v1 worker crash 对照的无 wrapper 臂缺页面正文；v2 的全部臂看相同可见页文、操作元素、具有相同 20+20 步预算。原 16 加 16 预先冻结复现实例，三臂 32/32 恰一次、0 重复，留存差异是 100 次 wrapper model 调用 vs 280 无 wrapper、462 retry-prompt。相对 v1 同时变六个因素，无法单因子归因；缺确认响应、不可见/延迟状态、多个 worker 仍未由这个重跑解决，作者明说 fault C 的另一个 duplicate gap 须同样补强。拒绝旧重复写入差异的因果采用，不把 wrapper 签成通用 exactly-once。

### [Forensic Paired Auditing of Multi-Hop Retrieval with Pair-ID v2](https://arxiv.org/html/2608.08944v2)

精确版本，§§2、4–5、7 vs [v1](https://arxiv.org/html/2608.08944v1)。仅报告 Ch76。既有证据编辑诊断之后再增 acquisition/return 试验：恢复完整输入，对同样五个动作作选择，并把所选动作与最终选择返回答案拆开。两英语 multihop QA、1,024 个 held-out 问题 × 3 seeds，targeted/intact 选法虽有 45.4% 分歧，直接 return 的 +0.33 pp 区间跨零；对已选同一 action，拟合 verifier 的 post-hoc 对照 −8.11 pp。不同规则不等价，窄协议的覆盖和权限取决于封闭 corpus、一个 acquisition reader/planner 及有限动作；不是 verifier 一般有害。

### [GateSight: Recurrent Memory Anticipates Attention Memory for Query-Agnostic KV Eviction in Hybrid LLMs v2](https://arxiv.org/html/2610.14754v2)

精确版本，§§4.1–4.3、5.1–5.4、Limitations vs [v1](https://arxiv.org/html/2610.14754v1)。仅报告 Ch45。v1 已有 dense/sparse、物理 cache compaction 及 prefill 评分；v2 删 position/age feature，以前序 GDN 描述符预测 continuation utility，增加在线 32K reasoning transfer 与同 cap 对照。AIME24/25 的 60 题、Qwen3.8-27B 在 2–4K per-head cap 下对比 FullKV/KVzap 等；两次 prefill 型 KVzip 不能每 128 步用。另有 125B sparse-MoE FP8 的 prefill 旁证，不能互作同一规模。语义任务与逐字查找不同，适度预算下 reconstruction 保持后者更好，纯 attention 不发 GDN 特征。

### [Millie 2: Streaming a 177-Billion-Parameter Language Model on Phones at Million-Token Context v2](https://arxiv.org/html/2611.41874v2)

精确版本，Appendix E vs [v1](https://arxiv.org/html/2611.41874v1)，[原日报](../02/README.md)。仅报告 Ch54。新对照固定 resident-pool 大小、lookahead 并调 bias，取四个共用 prompt/每个最多 256 输出 tokens，分别记录 cold expert 和 cold KV-block admission。以 102,400 输入 tokens/32 expert 池为例，平均 5.10→1.45 cold expert admission / token / layer。GPU 选择回放/需求计数不等手机实际 NAND transaction，也不保证等待下降：先看预取窗内完成比例。代码列为证据入口；[v0.2.0](https://github.com/llmsforall/millie-runtime/releases/tag/v0.2.0) 与 [Windows preview](https://github.com/llmsforall/millie-runtime/releases/tag/v0.2.0-windows-preview.1) 官方 GitHub 时间分别为 2026-12-01 22:25 UTC、2026-12-02 00:16 UTC，均是北京时间 12-02 而非本窗；不认作独立当窗 release。

### [InferScale: GPU-Native KV Injection for Personalized LLM Serving v3](https://arxiv.org/html/2607.27090v3)

精确版本，§§4.3、6.3–6.5、附 A.3 vs [v2](https://arxiv.org/html/2607.27090v2)。仅报告 Ch45。保“相同 causal prefix 才精确、重组离线编码事实非同 prefix”的语义区别，不重算原技术家族。v3 新增同 Jasper retrieval backend & 同 host KV 跨 LMCache 0.4.4 CacheBlend（15% 重计算）的对照，和 GPU resident overhead 分开；同 backend 不保证事实 ID/排序相同，LoCoMo、k=50、四模型下结果不是精度不变或开放 agent workload 的通用优势。

### [Unwrite: Deleting Records from Linear Attention Memory without Replay](https://arxiv.org/pdf/2612.04321v1)

官方当日 New 链和 [abs v1](https://arxiv.org/abs/2612.04321v1) 对应；官方 HTML 未找到可读正文，补取 PDF v1，作者 GitHub 元数据 `2026-12-02T19:04:55Z` 也只落北京时间当日，未作主公开证据。§§3.2、4.1–4.4、图2将主状态与跳过单个指定 span 的分支分别推进同一后缀；分支经过各层，因此保住后来输入本身相同但隐状态不同所造成的新写入。无截断、纯递推、单记录且固定后缀的状态等价是数学比较，不是移除原始文本或所有系统痕迹。§5 与附录 D 的状态检查和仿真/真实问答分别看，低秩会有偏差，混合层只屏蔽原 span 的 KV 会保留受影响的后缀条目；显式跟踪增加逐步计算成本。§7 的机制需要读入时就跟踪，独立差额不能覆盖多删交互。无本地复现，不采用作者删除时延为端到端收益。

### [PreLat: Prefill States as Latent Messages Between Model Families](https://arxiv.org/html/2612.02983v1)

在官方当日 New。v1 §§3.2–3.4 用带查询的发送方一次 prefill 产生固定槽，经模型专用 reader 送进冻结接收者的输入 embedding；不是直接搬原始 KV。训练时用精选文字消息的回答分布蒸馏，接新模型仍需训练其接入模块并依赖既有公共接口。§§4.1–4.3、5–6 中，仅发送者见证据的错配实验证实本设置的消息内容有用，但陌生组合可能落后专门训练的配对，原证据逐字替换时也不及文字传递。§4.5、附录 C.5：Llama/Gemma 在单卡、batch=1 的少解码步优势不等队列吞吐优势；不采用通用倍数、训练常数成本或隔离保证。Ch82 已把审计和显式退路作为通道条件。

### [Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization](https://arxiv.org/html/2612.03270v1)

在官方当日 New。v1 §3 对实际量化扰动计算 logit 方向的一阶响应，比较标量逐层加和、保留向量干涉项和逐层真实输出差；后两者也不能恢复所有高阶跨层耦合。§§5.3–5.6、6 比较多个分类模型和 DeiT-Tiny，INT4 拟合较好，可用的 INT3 子集仍有信号，INT2 明显退化；相同参数 bit 预算下全验证重跑显示全局相关性好的代理也未必选出更好的配置。没有 LLM token 生成或服务验证，与 Ch45 的 KV 量化不是同一对象，不写通用档位阈值。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- **本窗外部保留：Google / Meta。** [Google Research Publications](https://research.google/pubs/)缺 2026-12-03 当日新公开日期切片；DeepMind 可见 11-29→10-27 不代全机构。 [Meta FAIR 论文旧入口](https://ai.meta.com/research/publications/)未提供正文列表，新站的发布卡不足以替代。可接受官方可验证的当日标时目录、官方公开归档或具名精确正文；只重开 [§2 对应入口和账本](../_sources/daily-20261204/DISCOVERY.md)，不用于无遗漏断言。
- **本窗外部保留：Qwen / DeepSeek。** Qwen 官网动态研究目录需要实际列表或带可信公开日的具名稿；现有空返回不是无稿证据，Code 发行不因此作废。DeepSeek 的 [Research & News](https://deepseek.com/en/news/)可见目录不足以恢复当日切片；另有具名 [AI Systemic Risk Management Policy Summary](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf#page=1)，封面只有月份，直接 origin 未恢复。接受官方有日目录、带可信公开日的政策/开发者公告或同版本政策原件的确切日归属；仅重开相关入口和具名项，不将它计为本窗正面证据。
- **本窗外部保留：腾讯混元。** 用户暂停尚未解除，不从别的入口替代；用户解除后，从当日官方 Research「全部」和候选原件定点恢复。当前不记零、不采用正面证据。
- **后续窗口线索（不阻塞本窗）。** [Gemini API 的 Mid-conversation Instructions 预览](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/) `2026-12-03T18:00:00Z`、[MiniMax M4](https://www.minimax.io/blog/m4) `2026-12-04T12:00:00.000Z` 与 Claude Code v2.1.336 `12-03T20:16:11Z` 均属北京时间 2026-12-04；只做日期移交至后续默认 12-05 日报，不在本次做准入或证据结论。
- **arXiv 早公开保留。** [2612.03961](https://arxiv.org/abs/2612.03961)对应 [NeurIPS poster 151512](https://neurips.cc/virtual/2026/poster/151512)和 [OpenReview a64w6jVtnu](https://openreview.net/forum?id=a64w6jVtnu)，必要历史 note/API 未取到可读正文或公开日；[2612.03299](https://arxiv.org/abs/2612.03299)的 [作者高校列表](https://casl.korea.ac.kr/publications/papers)证实接收线索，但不能定同标题早稿的公开日或与 v1 的差分。可接受可核时间的官方 proceedings、OpenReview 公共 note 及对应正文，或同版本作者原件；只重开两项首公开和贡献差分，不计候选或 Books。
- **ReproBoundary 的数值保留项，不阻塞协议处置。** [精确 v1](https://arxiv.org/html/2612.03381v1)的引言“通过四阶段”和 §§4–5 的 execution-success 汇总分母相同但分子未对账。当前只采用流程/证据设计；取得作者给出的两类判定与同一 assignment 级对账或勘误版本，才恢复具体数值，不据不清楚的汇总作排名。

## 6. 复核

复核者：独立主协调智能体（非日报作者）；书稿由模型、系统两位非写入者分章做实际写后复核，独立定点证据另由日报作者回查原件。

结论：通过

- 核对 14 个每日来源的窗口、主题和停止条件；逐项对账 109 条候选、精确原件、评分或修订状态、证据说明和处置。106 个 arXiv ID/版本与该日官方公告匹配；其中 `2612.02751v1` 的 CS Cross 归属由 [stat.ML 同日 New #7](https://arxiv.org/list/stat.ML/new#item7)确认。Claude Code、Gemini Live 和 Qwen Code 分别核发行原字段、原公告及夜版/正式版归并。深入审阅中的 4 个六分项是两项发行正确性/授权变化和两项防御性安全约束，其余 86 个五至六分项均按标准审阅。未重读无关附件或复现实验。
- 独立分层抽查排除与误收：官方旧方法综述、可归并稳定发行、专域 EEG/形式化应用、有限单场景收益、既有 Runway 原件、仅格式变化的修订与 OpenReview 首公开缺口。定点补入 PreLat、混精度一阶代理、MISO、ColPiPNN 和 Agent 交接对照；在几何读出、视觉网络权重复用和仿真迁移样本中，将结论收窄到原对照。未逐条复审宽目录中明确无关的条目。CommitJIT 采用更正后的实验、拒绝旧归因；Pair-ID 的新增返回/读取对照不推翻 [原日报](../../08/12/README.md)与 Ch66 所采用的证据干预诊断。
- 逐一读回 Ch22 两处及 Ch26、Ch28、Ch45、Ch48 正文，确认实际落点、前提、交接与后续取舍；3 个已有覆盖项定位到具体章节，无仅凭标记或引用就视为已整合的项。外部保留项及窗外具名线索只按 §5 重开。
- V3 结构校验、42 项日期窗口测试、候选与证据一一对应、Markdown 与本地引用检查及 `git diff --check` 通过；这些检查不替代上述语义复核。
