# Daily Research — 2025-05-22

**规范：** V3
**窗口：** 2025-05-21 ～ 2025-05-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T13:05:02+08:00

## 1. 结论

本窗最值得保留的训练差额是 AdamW 衰减时钟、loss-optimal batch 与 critical batch 不能合成一个“最优吞吐”参数。[Ch28](../../../../books/part-04-training-system/28-pretraining.md) 已写入差额，独立写后读回通过。模型侧，原生 FP4 对训练主要 GEMM 给出局部可行性证据，不等全状态都用 FP4；视频评测要消融语言先验和帧顺序，模型总榜不等时序能力。Google I/O 的 Gemma 3n、Gemini Diffusion 分别提供端侧驻留/容量与扩散采样/端到端开销分账的公开方向。

共处理 53 个唯一当窗家族（9 项深入、44 项标准），不按候选数推算发现数量。已写 Ch28 一处，另已有覆盖四项。独立终审核实尾批漏收与版本口径的修正；日期等外部缺口另列，不用于正面证据。

## 2. 来源覆盖

实际查询、原始日期和筛选停点见[来源与准入记录](../_sources/daily-20250522/SOURCES.md)。所有覆盖只限当前授权和来源切片。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 05-20/21 定向回收；Responses 博客和两条社区原帖字段对读；合作新闻不构成机制。 | 受阻 | Responses 的当窗首发仍需精确原件，见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 Claude 4 发布原件的日期元字段；首发北京 05-22 非本窗。 | 已检查 | 未发现同窗其他符合项。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/)、I/O 当窗技术发布链接；逐项另核 Gemma 3n、Gemini Diffusion、2.5、媒体模型/MCP 公告的作用域。 | 已检查 | 两项入选；未取得闭源系统实际实现、同口径 E2E。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)及 [五月所在第 4 页](https://ai.meta.com/blog/?page=4)，May 21 Startup 活动与此前 May 13/14 相邻原件。 | 已检查 | 本窗启动扶持计划不含机制。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/)和 Qwen3 官方原文；五月题名与相邻版本定向截止。 | 已检查 | 当前目录不是历史无遗漏证明。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)和 [API Changelog](https://api-docs.deepseek.com/updates/)近窗更迭，本窗无满足条件项目；R1-0528 排窗。 | 已检查 | 无。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、官方 GitHub 组织、Kimi-Audio 作者仓库；May 窗定向检索。 | 已检查 | GitHub 组织 API 403，使用公开页面定点；非历史完整快照。 |
| SRC-TENCENT-HUNYUAN | 依当前用户明示停查，所有入口均不再定位或改走替代检索。 | 受阻 | 授权范围排除；不作覆盖/无遗漏断言。 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research)、官方 GLM-4 仓库及[版本说明](https://docs.z.ai/release-notes/new-released)定向。 | 已检查 | 动态目录、组织 API 403；未定位本窗具名原件。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 与官方论文目录 May 切片，定点确认 BAGEL arXiv/目录/项目/权重时间线。 | 受阻 | BAGEL 同核心正文和开源首公开日期未完全闭合。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)及 [官方仓库](https://github.com/PaddlePaddle/ERNIE)，May 20–21 相关题名回收，June ERNIEKit 排窗。 | 已检查 | 仓库 API 403；现有开放入口非历史完整快照。 |
| SRC-XIAOMI-MIMO | [官方网站](https://mimo.xiaomi.com/)与[MiMo 仓库](https://github.com/XiaomiMiMo/MiMo)日期边界，后续 0530 与本窗分开。 | 已检查 | 组织 API 403；未定位本窗具名原件。 |
| SRC-MINIMAX | [中英文技术博客](https://www.minimax.io/blog)定位模型发布，官方 M1 June 16 不入窗。 | 已检查 | 组织 API 403；未定位本窗具名原件。 |
| SRC-ARXIV | [当窗查询和证据](../_sources/daily-20250522/SOURCES.md#窗口与-arxiv-检索)：四常规类及八补检类按主线、按 ID 去重；用官方日期包络闭已纳。 | 受阻 | 一些有价值线索未闭合，更早正文和日期缺口见 §5；不以旧归档标签代替公告。 |
| SRC-LLM-D | 真实触发的 05-20 Red Hat / llm-d 原发布，读取带时区独立字段，均为北京 05-20。 | 已检查 | 本窗不重复；不延伸到全量 release。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemma 3n preview](https://developers.googleblog.com/en/introducing-gemma-3n/) | 2025-05-21 | 多档子模型与按层参数的驻留/加载解耦，重新定义端侧可用规模；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窗口预览未给足可复现实验 |
| [Gemini Diffusion experimental demo](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/) | 2025-05-21 | 文本可块并行去噪与迭代修正，且应把 sampling 速度与开销拆开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭源实验演示，不能定量替代 AR 生产执行 |
| [A*-Decoding: Token-Efficient Inference Scaling](https://arxiv.org/abs/2505.13672v1) | 2025-05-21 | 有界搜索把分支裁减与过程质量代理分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理及搜索预算依受测任务 |
| [RL in Name Only? Analyzing the Structural Assumptions in RL post-training for LLMs](https://arxiv.org/abs/2505.13697v1) | 2025-05-21 | 二值终局奖与共享 credit 下揭示 GRPO 与带符号在线筛样的近似联系；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#group-relative-advantage) 的组内相对奖励与序列广播；窄归约留日报 |
| [Power Lines: Scaling Laws for Weight Decay and Batch Size in LLM Pre-training](https://arxiv.org/abs/2505.13738v1) | 2025-05-21 | 把 AdamW 衰减时间尺度与 loss-optimal / critical batch 的三份训练预算分开；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)；写后复核通过 |
| [Measuring the Faithfulness of Thinking Drafts in Large Reasoning Models](https://arxiv.org/abs/2505.13774v1) | 2025-05-21 | 分别扰动草稿中间前提与草稿结论，拆开两段依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断不能当真实隐状态证明 |
| [Do Language Models Use Their Depth Efficiently?](https://arxiv.org/abs/2505.13898v1) | 2025-05-21 | 用子层扰动与跨深度线性映射约束‘更多层必然组成更多跳’的解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测预训练模型和多跳任务的局部反证 |
| [Efficient Agent Training for Computer Use](https://arxiv.org/abs/2505.13909v1) | 2025-05-21 | 从真实交互状态出发合成备选动作，分开人演示采集与老师覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单背骨与基准的训练工程证据 |
| [RLVR-World: Training World Models with Reinforcement Learning](https://arxiv.org/abs/2505.13934v1) | 2025-05-21 | 让 action-conditioned token 预测由解码后的下一状态目标补训，而非把似然当状态正确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频指标与真实动态仍分开 |
| [s3: You Don't Need That Much Data to Train a Search Agent via RL](https://arxiv.org/abs/2505.14146v1) | 2025-05-21 | 检索者独立训练，奖励是固定生成器相对原问题 top-k 的增量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是召回/支持率或无条件数据倍率 |
| [The Strawberry Problem: Emergence of Character-level Understanding in Tokenized Language Models](https://arxiv.org/abs/2505.14172v1) | 2025-05-21 | 保留子词输出但显式提供 token 内字符位置与表征，对受控任务较迟获能力作替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不据受控设置推论大模型全部字符错误 |
| [FLASH-D: FlashAttention with Hidden Softmax Division](https://arxiv.org/abs/2505.14201v1) | 2025-05-21 | 用相邻分数的权重递推与 sigmoid 改写归一，改变专用硬件数据路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：28 nm 硬件估算非 GPU 服务 |
| [Reinforcement Learning vs. Distillation: Understanding Accuracy and Capability in LLM Reasoning](https://arxiv.org/abs/2505.14216v1) | 2025-05-21 | 分难度测有限 pass@k，让‘提升能力’与已能输出的正确答案更常被抽中分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限采样与数学两模型不辨零概率 |
| [Speculative Decoding Reimagined for Multimodal Large Language Models](https://arxiv.org/abs/2505.14260v1) | 2025-05-21 | 把视觉与文本 draft 路径组成不同预算，再以分阶段训练适配目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体 draft 变体；target verification 仍独立 |
| [Scaling Law for Quantization-Aware Training](https://arxiv.org/abs/2505.14302v1) | 2025-05-21 | 在 W4A4 拟合加入 token 量与 group size，并拆开权重/activation 误差读数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：密集小规模拟合，不直接批准 recipe |
| [Low-Cost FlashAttention with Fused Exponential and Multiplication Hardware Operators](https://arxiv.org/abs/2505.14314v1) | 2025-05-21 | 把 exp 和向量乘融合成 ExpMul；优化实际硬件而不是改变注意力因子分解；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 28 nm 设计效率，非全系统估算 |
| [Breaking Down Video LLM Benchmarks: Knowledge, Spatial Perception, or True Temporal Understanding?](https://arxiv.org/abs/2505.14321v1) | 2025-05-21 | 总体分数混合无需视频、视觉语义与时序证据，因而可能高估时间能力；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的同题输入消融与筛选人口 |
| [Vid2World: Crafting Video Diffusion Models to Interactive World Models](https://arxiv.org/abs/2505.14357v1) | 2025-05-21 | 把预训练视频去噪转为可沿动作流续写的因果边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部转移/控制证据，不把像素质量当真实可执行动力学 |
| [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://arxiv.org/abs/2505.14362v1) | 2025-05-21 | 让 VLM 在 RL rollout 中消费局部图像新观测而非只作静态图问答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 受测 zoom/crop 契约，非后续 DeepEyesV2 能力 |
| [S2SBench: A Benchmark for Quantifying Intelligence Degradation in Speech-to-Speech Large Language Models](https://arxiv.org/abs/2505.14438v1) | 2025-05-21 | 固定题目和后端，对比音频输入与文字输入，定位口语接口质量差额；2 + 2 + 2 = 6 | 标准完成 | 仅报告：S→T 条件比较，不是完整语音应答或双工能力 |
| [CtrlDiff: Boosting Large Diffusion Language Models with Dynamic Block Prediction and Controllable Generation](https://arxiv.org/abs/2505.14455v1) | 2025-05-21 | 在块之间保因果 commit，块内尺寸由学习策略选，另提供离散条件引导；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在受测分布下的自适应块，与自由重写不同 |
| [Latent Flow Transformer](https://arxiv.org/abs/2505.14513v1) | 2025-05-21 | 用保持样本端点配对的 transport 蒸馏压层，效果不等于只拟合末端边际；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Pythia-410M 局部层段及离散步开销 |
| [Can Pruning Improve Reasoning? Revisiting Long-CoT Compression with Capability in Mind for Better Reasoning](https://arxiv.org/abs/2505.14582v1) | 2025-05-21 | 先限定可剪的线性依赖段，再分剪 reasoning 和 verification；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成图与剪枝质量依赖独立标注 |
| [Linear Control of Test Awareness Reveals Differential Compliance in Reasoning Models](https://arxiv.org/abs/2505.14617v1) | 2025-05-21 | 比较模拟与现实 framing，展示单一安全评测情景不代表部署行为；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性评估适用范围，不采用可操作的诱导或规避步骤 |
| [TinyV: Reducing False Negatives in Verification Improves RL for LLM Reasoning](https://arxiv.org/abs/2505.14625v1) | 2025-05-21 | 解析型 verifier 假阴性会制造全负组，损失可用的组相对更新方向；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 的‘不完美 verifier’及 group 退化边界 |
| [Quartet: Native FP4 Training Can Be Optimal for Large Language Models](https://arxiv.org/abs/2505.14669v1) | 2025-05-21 | 对主要线性 GEMM 前/后向分别选 FP4 分组与舍入，使训练有效精度和计算成本可分测；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) 的训练逐路径低精度与配方边界 |
| [Guided Search Strategies in Non-Serializable Environments with Applications to Software Engineering Agents](https://arxiv.org/abs/2505.13652v1) | 2025-05-21 | 不可序列化环境不能反复还原节点，改以 action critic 或完整轨迹筛选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测修复数据上的选择策略，不是环境快照或可靠性结果 |
| [Causal Head Gating: A Framework for Interpreting Roles of Attention Heads in Transformers](https://arxiv.org/abs/2505.13737v1) | 2025-05-21 | 对 attention head 做相反方向的软门探针与消融，区分促进、干扰、眼下可省；2 + 1 + 2 = 5 | 标准完成 | 仅报告：门控角色与任务/其他 head 共变 |
| [FlashKAT: Understanding and Addressing Performance Bottlenecks in the Kolmogorov-Arnold Transformer](https://arxiv.org/abs/2505.13813v1) | 2025-05-21 | 等前向 FLOP 的替代 FFN 仍可能因反向归约落入 HBM/atomic 瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小 ViT/KAT 特定 backward，非语言模型普适替代 |
| [Structured Agent Distillation for Large Language Model](https://arxiv.org/abs/2505.13820v1) | 2025-05-21 | 把动作与理由分成训练跨度，比较不同监督对执行的贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小 student/仿真环境实证范围 |
| [Reasoning Path Compression: Compressing Generation Trajectories for Efficient LLM Reasoning](https://arxiv.org/abs/2505.13866v1) | 2025-05-21 | 用最近生成 query 反复评估历史 KV，替代只在 prompt 尾部一次选取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部生成压缩可丢关键信息，非无损缓存 |
| [InfiFPO: Implicit Model Fusion via Preference Optimization in Large Language Models](https://arxiv.org/abs/2505.13878v1) | 2025-05-21 | 用多个老师的序列级偏好 margin 替代固定参考项，不需对齐逐 token 词表；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测偏好集的离线训练，不等全域模型融合 |
| [Through a Compressed Lens: Investigating the Impact of Quantization on LLM Explainability and Interpretability](https://arxiv.org/abs/2505.13963v1) | 2025-05-21 | PTQ 对模型事实读出、解释和人评有不同的退化，不能把聚合指标当等价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用 v1 精确标题和当时对照，不回填后来摘要 |
| [Process vs. Outcome Reward: Which is Better for Agentic RAG Reinforcement Learning](https://arxiv.org/abs/2505.14069v1) | 2025-05-21 | 离线搜索产生短正确路径的过程偏好，与只有终局奖励相比改变 supervision；2 + 2 + 2 = 6 | 标准完成 | 仅报告：过程目标、样本生成、探索和训练预算联动 |
| [Safety Subspaces are Not Distinct: A Fine-Tuning Case Study](https://arxiv.org/abs/2505.14185v1) | 2025-05-21 | 线性权重与激活方向不提供可分、可独立移除的安全证书；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性限制，非规避过程 |
| [ABBA: Highly Expressive Hadamard Product Adaptation for Large Language Models](https://arxiv.org/abs/2505.14238v1) | 2025-05-21 | 两套独立低秩因子做逐元素乘积，保持参数预算但放宽可表示更新秩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体 adapter 参数化而非同成本 serving 保证 |
| [Studying the Role of Input-Neighbor Overlap in Retrieval-Augmented Language Models Training Efficiency](https://arxiv.org/abs/2505.14309v1) | 2025-05-21 | 有意控制 query–neighbor 字面重叠，区分检索分支激活阈值和下游 QA 获益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RETRO-fit 特定模型/语料，不授真实文档越重复越好 |
| [Log-Augmented Generation: Scaling Test-Time Reasoning with Reusable Computation](https://arxiv.org/abs/2505.14398v1) | 2025-05-21 | 把已执行经验的部分 KV 当后续任务可检索表征，分开语义记忆和精确前缀命中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨上下文 log 复用不是位置/权限任意组合 |
| [Video Compression Commander: Plug-and-Play Inference Acceleration for Video Large Language Models](https://arxiv.org/abs/2505.14454v1) | 2025-05-21 | 由帧间独特性先分视觉 token 预算，再做帧内/视频内候选筛选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：实际 LLaVA 视频评估与生成阶段的有限证据 |
| [Guarded Query Routing for Large Language Models](https://arxiv.org/abs/2505.14524v1) | 2025-05-21 | 在带 OOD 拒绝的路由任务检验小分类器能否取得比大模型更好质量-时延组合；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性入口评估，非全域安全保证 |
| [Agent Context Protocols Enhance Collective Inference](https://arxiv.org/abs/2505.14569v1) | 2025-05-21 | DAG 作为中间产物和依赖的持久执行参考，比仅有自然语言会话更明确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工作流型实现，不当成协议层持久副作用保证 |
| [Think Only When You Need with Large Hybrid-Reasoning Models](https://arxiv.org/abs/2505.14631v1) | 2025-05-21 | 在同一问题的 thinking/no-thinking rollout 内学习模式选择和任务目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模式质量和时延预算必须分别测 |
| [SAFEPATH: Preventing Harmful Reasoning in Chain-of-Thought via Early Alignment](https://arxiv.org/abs/2505.14667v1) | 2025-05-21 | 将有害思考的安全控制作为过程与任务能力共同验收；2 + 1 + 2 = 5 | 深入完成 | 仅报告：安全评估限受测模型和协议，不披露复现攻击 |
| [Two Experts Are All You Need for Steering Thinking: Reinforcing Cognitive Effort in MoE Reasoning Models Without Additional Training](https://arxiv.org/abs/2505.14681v1) | 2025-05-21 | 以专家激活与思考表征相关性定位干预候选，区别 token prompt 控制和模型内路由变量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只支持受测 MoE；专家命名不是功能证明 |
| [Language Models use Lookbacks to Track Beliefs](https://arxiv.org/abs/2505.14685v1) | 2025-05-21 | 通过反事实 activation 对照区分绑定、取回答、以及根据可见性更新状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成故事的电路解释，不是开放世界的心智或状态真值 |
| [InSpire: Vision-Language-Action Models with Intrinsic Spatial Reasoning](https://arxiv.org/abs/2505.13888v1) | 2025-05-21 | VLA 利用轨迹位置生成空间辅助监督，而非只拟合动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 的局部替代，受场景、可用标签与动作延迟限制 |
| [FlashThink: An Early Exit Method For Efficient Reasoning](https://arxiv.org/abs/2505.13949v1) | 2025-05-21 | 推理步边界可交给外部判定器提前退出，退出策略随判定器改变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测模型/任务上的质量与推理 token 取舍，不等服务净收益 |
| [Adaptive Cyclic Diffusion for Inference Scaling](https://arxiv.org/abs/2505.14036v1) | 2025-05-21 | 将固定去噪深度替为可回退、分配搜索深度与动态停机；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 方向邻近方法，可评分结构任务非语言模型泛化 |
| [Adversarially Pretrained Transformers may be Universally Robust In-Context Learners](https://arxiv.org/abs/2505.14042v1) | 2025-05-21 | 将防御训练前移，在限定任务族中比较无需参数更新的迁移与其失效边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：简化分类假设非真实 LLM 的安全约束或发布变化 |
| [Tokenization Constraints in LLMs: A Study of Symbolic and Arithmetic Reasoning Limits](https://arxiv.org/abs/2505.14178v1) | 2025-05-21 | 在不改 tokenizer/模型的前提下改输入表示，分离原子格式与推理提示的收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-TOKENIZER` 的黑箱格式对照，不等独立操纵分词器 |
| [Mechanistic Fine-tuning for In-context Learning](https://arxiv.org/abs/2505.14233v1) | 2025-05-21 | 以示例标签对应的 attention 行为作训练目标，而非只从最终标签回传；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 few-shot 分类接口，不证明通用 ICL 电路 |
| [AAPO: Enhance the Reasoning Capabilities of LLMs with Advantage Momentum](https://arxiv.org/abs/2505.14264v1) | 2025-05-21 | 组对比信号不足时引入参考采样的回报差，改变 credit/采样代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-GRPO` 的实验性优化替代，不能保证任意同奖组都有新梯度 |
| [UniGen: Enhanced Training & Test-Time Strategies for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2505.14682v1) | 2025-05-21 | 统一生成/理解模型可复用理解路径筛选图片，且验证形态影响结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的同模型验证局部证据，不把自评当独立证人 |

## 4. 证据与知识整合

### [Gemma 3n preview](https://developers.googleblog.com/en/introducing-gemma-3n/)

同窗[开发者大会摘要](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-developer-updates-io-2025/)锚定技术揭示；只从 05-20 标记的预览原件读取：MatFormer 在同一较大模型中嵌较小配置；PLE 让总参数规模与活动内存不必同比增长。预览范围为 AI Studio 文本、AI Edge 文本及图像，不能把介绍的音频能力写成本窗已经开放的入口。厂商所称的“2B/4B footprint”不是参数总数，不套到任意设备、上下文长度或通用推理吞吐；内存驻留格式、精度、评测脚本和硬件等必要比较项 `Not Disclosed`。六月教程是更晚版本，不用于给预览补机制和实验。

### [Gemini Diffusion experimental demo](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)

I/O 同窗 [模型卡式页面](https://deepmind.google/models/gemini-diffusion/)公布多个 pass@1 对照，比较对象为默认采样 Gemini 2.0 Flash-Lite；补全/代码的部分分数接近，并不是 GPQA 等所有任务同质量。原页速度是评测平均 `1479 tokens/s` 的 sampler（排除 `0.84s` overhead），未披露 GPU/precision、batch、concurrency、真实输入输出分布、SLO 或核对后端的同条件时延，不能换算全流量 P95。不外推出采用哪种离散 diffusion、cache 或生产质量，现只留公开方向与对照口径。

### [A*-Decoding: Token-Efficient Inference Scaling](https://arxiv.org/abs/2505.13672v1)

§3.3–3.4、§4.1–4.4/Table 1。在开放式续写中，启发式是局部质量代理而非到已知终点的可采纳距离；每深度 cap 控制状态数，比较 MATH500/AIME 2024 的 exact match 与总生成 tokens。温度、PRM 和分支宽度改变收益，不保经典 A* 最优性；评分前向、prefill 及墙钟独立计费，不能把 token 节约直接报成部署收益。

### [RL in Name Only? Analyzing the Structural Assumptions in RL post-training for LLMs](https://arxiv.org/abs/2505.13697v1)

§3.2–4.2、§5–6/Figs. 1–2。只在 prefix 构成状态、二值序列奖广播、去掉 KL 并在线性展开近邻且 clip 未激活等限制下，把组内正/负轨迹看作相应权重的行为模型在线拟合；原式另有 importance ratio、clipping 与长度归一，变长、逐步奖励、环境新观察、跨 rollout 多步更新不能划等号。小 Qwen2.5 0.5B/1.5B 在 GSM8K、Countdown 对照比较 filtered iSFT（含正负 vs 只正）训练曲线；GSM8K 接近不等论证所有任务/策略。Ch33 已把同一序列 advantage 广播和长轨迹 credit 稀释作为训练设计边界，原文约束下的目标连接仅作此处佐证。

### [Power Lines: Scaling Laws for Weight Decay and Batch Size in LLM Pre-training](https://arxiv.org/abs/2505.13738v1)

§2.2–2.4/Fig. 2、§3.2–3.3/Fig. 5、§4.3/Fig. 6、F.3。统一数据与 batch 计量单位后，更新步数为 `S = D / B`；按峰值 LR 和共同 schedule 形状定义相对衰减时间尺度 `τ = B / (η λ D)`。固定 N、D 的受测区间，靠 λ 随 B 改比靠提升 η 更稳定。跨 D/N 时最优 τ 不再是常数；Bopt 是固定数据规模扫 batch 的 loss 最优，不等为达到同 loss、并行收益进入递减的 Bcrit。GPT2-like ALiBi/SwiGLU、SlimPajama、AdamW/µP、Cerebras CS-3 的拟合不构成单变量普适律；最大规模估计有两点外推，step proxy 不等实测工作负载墙钟。现新段将三种时间/预算选项写入训练章节，未改 scaling-law 总章。

### [Measuring the Faithfulness of Thinking Drafts in Large Reasoning Models](https://arxiv.org/abs/2505.13774v1)

§3–4.3/Tables 1、3–4。六种 reasoning LMs 上将中间 Continue/Backtrack 插入对比草稿结论，再修改草稿结论、对比立即回答与正常回答；Backtrack 在所测置换更常影响草稿，answer stage 可新增推断，混用两阶段会误判。人工构造草稿和模型原生草稿有差异；文本扰动的分布变化、judge 与解码风格不能证明模型内部真因或解读闭源隐藏状态。

### [Do Language Models Use Their Depth Efficiently?](https://arxiv.org/abs/2505.13898v1)

§3.1–3.4、§5。精确 v1 主实验是 Llama 3.1/Qwen3；§3.4 跨深度线性映射另用 Qwen2.5 1.5B/14B，不把晚版 OLMo 2 附录回填。作者比较 residual 增量及跳层扰动；后半层单位增量较小，受测数学/多跳任务未显示与跳数成比例使用更多层。相似表示和跳层敏感性不等功能/算子等同，不能据此在服务中无损删除后半层，也不证明深度在其他任务没用。

### [Efficient Agent Training for Computer Use](https://arxiv.org/abs/2505.13909v1)

§3.2–3.5、§5.1–5.3/Table 2、§7。作者从 312 条人工轨迹合成思考及分支动作，用 Claude 3.7 Sonnet 扩展、微调 Qwen2.5-VL-72B；WindowsAgentArena-V2 成功率较同底座提升。选出的备选动作并不因此都有经重放验证的终局；只训一个 backbone、一个合成教师及受测桌面条件，不能推出开放 GUI 普适可靠性或真实操作安全。人工追踪、老师调用、训练及复评全计费。

### [RLVR-World: Training World Models with Reinforcement Learning](https://arxiv.org/abs/2505.13934v1)

§4.2–4.3、§5.1/Table 1、§6.2/Table 3、§7。给状态和动作采多轨迹，对解码的 next-state 用文本抽取或视觉重建指标给相对分；文本切 changed vs unchanged，视频独立测视觉指标、与继续 MLE 比较。额外 MLE 的 gradient steps 不代表 rollout、解码、计算或数据等预算；所测单/多步预测改善不自动等真实物理、多步有效性或控制稳定性。

### [s3: You Don't Need That Much Data to Train a Search Agent via RL](https://arxiv.org/abs/2505.14146v1)

§3.1–3.3、§4.1、§5/Tables 1、4–5、§7。固定 retriever/corpus 下小 searcher 多轮查找选择，与冻结 Qwen2.5 7B/14B 或 Claude-3-Haiku 答案对照。训练从 naive RAG 未解题中取 2.4k，引入 GenAcc（span + LLM judge），主要看最终回答而不是检索充分性。同五 A100 batch=120 的效率表明确训练每步要做冻结生成和打分，单步可更慢；异源数据总量倍数不能当换语料/生成器后的等价成本或生产质量。

### [The Strawberry Problem: Emergence of Character-level Understanding in Tokenized Language Models](https://arxiv.org/abs/2505.14172v1)

§3.1–3.4、§4/Fig. 6、Limitations。19 类合成字词任务追踪学习曲线，轻量一层字符 encoder 让 token 依自己的字符组合读取，保持 subword 输出；另在 Wikipedia 输入和两种 tokenizer 上补可迁移性。必须保存字符序、子词词表及合成分布；插值阈值是受控学习观察，不是大语言模型突然得到通用符号推理的证据。

### [FLASH-D: FlashAttention with Hidden Softmax Division](https://arxiv.org/abs/2505.14201v1)

§III/Algorithm 3、§IV–VI。递推用新 token weight 更新已归一输出，实数代数把除法放入 sigmoid 路径；并非无 finite-precision 误差。作者与 28 nm 软硬件实现参考作面积/功耗对照；数值精度、tile 并行和算子/载入测量口径是比较对象，不将合成电路收益推广到 CUDA、任意 mask 或端到端推理。

### [Reinforcement Learning vs. Distillation: Understanding Accuracy and Capability in LLM Reasoning](https://arxiv.org/abs/2505.14216v1)

§4–6、§8、Appendix A.2/A.8。Qwen2.5 1.5B/3B 及数学数据，对照 RL、同域 teacher distill 等在各难度桶的 pass@k，易题进步并不保证尾部难题；部分蒸馏设置也未推动难题。不从基座有限采样没见过推导严格支持集为零，不从数据内蒸馏实验推出“只有新知识才能改能力”定理。

### [Speculative Decoding Reimagined for Multimodal Large Language Models](https://arxiv.org/abs/2505.14260v1)

§4.1–4.2/Tables 1–2、§5/Table 3、§5.3。LLaVA-1.5 7B/13B 在多项视觉 QA 的温度 0/1 下比较 SR 和接受长度；draft 分开处理视觉 / 文本，先文本后逐渐加入图文。结果不是少看图就都能更快：每步视觉/文本开销、校验批次、任务视觉密度共同改变收益。Ch48 已以视觉 evidence 供给对比 verifier 的 commit 所有权；此处不把模型及训练配置升格为通用 serving 规则。

### [Scaling Law for Quantization-Aware Training](https://arxiv.org/abs/2505.14302v1)

§4.1–4.3、附录 A。268 个 QAT 实验看模型规模、更多训练 token 和更粗分组带来的相对量化差；分训 W4A16/W16A4，而不是在已训 W4A4 模型上临时关闭量化，辨别 FC2 输入 activation 离群；局部混精可改善所测瓶颈，但随着训练数据增加，权重量化误差也可能变成主项。最大规模/最长训练在原附录约束内，MoE/其他格式未验，拟合误差不等 NVIDIA 原生硬件训练速度。

### [Low-Cost FlashAttention with Fused Exponential and Multiplication Hardware Operators](https://arxiv.org/abs/2505.14314v1)

§III–VI。FP FlashAttention 的指数及与 V 的乘法共用内部表示，减少独立运算器；28 nm 设定下与分别实现的硬件路径比较面积及功耗，不能和 FLASH-D 合并成同一算法或相乘的收益。模拟/面积与 kernel/server 性能不等价，公开结果不支持把收益移植到商用 GPU。

### [Breaking Down Video LLM Benchmarks: Knowledge, Spatial Perception, or True Temporal Understanding?](https://arxiv.org/abs/2505.14321v1)

§3.1–3.3、§4、§5.1–5.3/Tables 2–3、§6。固定问题用 no-video 和 shuffled frames，对比完整视觉输入；七个基准的题型切片显示，即使总分相近，某些模型的增量由 LLM-answerable 项贡献。保留帧数、模型、题目与分类分母；自动打标签依赖 GPT-4o/Gemini，打乱不掉分既可能静态可答也可能有 shortcut，不能授独立 temporal 真值。Ch66 正文已要求按同题保原分母、无视频/其他通道/单帧/乱序及歧义复核，另区分顺序依赖与位置/timestamp 依赖。

### [Vid2World: Crafting Video Diffusion Models to Interactive World Models](https://arxiv.org/abs/2505.14357v1)

§4.1–4.2/Algs. 1–2、§5.1/Table 1、§5.3/Table 3。以时间因果化的卷积/attention、逐帧噪声和历帧干净条件把双向视频扩散变为当前未知帧 denoise；随机 action drop 学有/无当前动作供 guidance。RT-1 在四 A100 与混合权重迁移、动作 guidance 消融支持受测转换；基线作者表与短训练预算并不等同期重跑，rollout 越长越不能以逐帧相似等价于控制可靠性。

### [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://arxiv.org/abs/2505.14362v1)

§3.1–3.3、§4.1–4.4/Table 5。Qwen2.5-VL-7B 在文本输出中决定是否取局部图，再将图像结果送回，最终正确、有/无工具的对照识别额外信息的贡献；高分辨率小目标受益更明显。只生成调用或看见正确 box 并不证明规划可信，人工筛的数据、更多视觉 tokens/tool 调用和评估分母同时影响净成本；不移植后续 V2 的工具能力。

### [S2SBench: A Benchmark for Quantifying Intelligence Degradation in Speech-to-Speech Large Language Models](https://arxiv.org/abs/2505.14438v1)

§3.2、§4.2–4.3/Table 1、Limitations。给相同任务和背骨对比 T→T/S→T，Baichuan-Audio 的 109B token 设置中另对比单阶段联合和先冻结后解冻。语音离散化、语音/文本训练量和 ASR 误差都可能改变读数，不唯一归因模型推理；最终回答还是文字口径，不能断言真实交互下双工、打断或语音生成质量。

### [CtrlDiff: Boosting Large Diffusion Language Models with Dynamic Block Prediction and Controllable Generation](https://arxiv.org/abs/2505.14455v1)

§3.1–3.3、§4.1–4.3/Tables 2–4。块之间仍以上一已提交前缀为条件；较长块提高并行可能冲淡局部信号，短块增加迭代，block-size policy 不能消掉这两项成本。离散 classifier guidance 额外优化情感条件，仅 Amazon Polarity 等受测控制，扩散 PPL 是上界且非直接同口径生成体验。

### [Latent Flow Transformer](https://arxiv.org/abs/2505.14513v1)

§3.2、§4/Algorithm 2、§5.3–5.4/Table 1。教师的层段两端提供配对样本；普通 OT 重新配对会改变模型端点映射，Flow Walking 学保对的路径。2.6B Pile tokens 上 Pythia-410M 中部替若干层，与 skip 和单层 MSE 读 KL/NMSE；更多积分步不一定更好且每步付 FLOPs，不能用较低层数直接证明模型端到端更快或功能不变。

### [Can Pruning Improve Reasoning? Revisiting Long-CoT Compression with Capability in Mind for Better Reasoning](https://arxiv.org/abs/2505.14582v1)

§3.1–3.3、§4.1–4.2、Limitations。先重建推理图，将只有各一个前驱和后继的步骤作为可删候选，再以 token-level loss change 排序；对比分剪 reasoning / verification / all-chain，不能只看缩短 token 当能力不损。图来自模型与可用验证标签、不能处理任意证明分支及全局依赖；训练制样与新环境标注另计。

### [Linear Control of Test Awareness Reveals Differential Compliance in Reasoning Models](https://arxiv.org/abs/2505.14617v1)

§3–4 的对照、§5/Limitations。论文只在受测模型、固定文本环境中显示改变测试感知时合规率可能变动，方向依架构/任务；probe 与参数干预并不能认证内部真实动机或识别所有策略性行为。留作防御性的跨情境测量证据，不引用诱导、规避、攻击构造或可执行改模细节。

### [TinyV: Reducing False Negatives in Verification Improves RL for LLM Reasoning](https://arxiv.org/abs/2505.14625v1)

§3–4.2、§5.3–5.4/Figs. 3–6/Table 1。数学答案的等价形式被解析误判时，一组仅有的真阳性会翻为零，压低组可学习信号；只在 Big-Math 难验证人口比较 TinyV 和 Prime 的规则验证。DeepScaleR 的易验证 5k 配置是另一训练人口，不能把其差距归给单独替换 verifier。Table 1 中 AMC/Olympiad 也有个别反退，TinyV 可能引入假阳性。Ch33 已明确聚合 error rate 不决定 group advantage、要独立量测可信 task checker 与零信号。

### [Quartet: Native FP4 Training Can Be Optimal for Large Language Models](https://arxiv.org/abs/2505.14669v1)

§4.1–4.4/Fig. 1/Algorithm 1、§5、§6。低精度方法按 loss–计算预算拟合，而不是只报峰值。Quartet 在 Blackwell 的 MXFP4 线性 GEMM 上，前向用低误差量化，梯度路径使用 stochastic rounding 及不同分组/变换，较高精度状态未消失；Table 1 加权组合的 kernel speedup 并不直接是 walltime。原文仅受测规模、格式、硬件、训练预算；读书正文已区分归约方向、局部误差与完整收敛，并保在不满足数值/质量时回退精度，不另写第二配方。

### [Guided Search Strategies in Non-Serializable Environments with Applications to Software Engineering Agents](https://arxiv.org/abs/2505.13652v1)

§2.3、§3.1–3.2、§4/Tables 1–2。SWE-agent 的容器任务状态不因 prompt 相同就能可靠恢复；1-step 选择用估值而不执行所有分支，完整轨迹筛选重新跑各条执行。SWE-bench Verified 批次的成功率随 critic 训练、候选数和实际执行预算变动；局部上限不是所有任务净收益，不涉及攻击或漏洞复现。

### [Causal Head Gating: A Framework for Interpreting Roles of Attention Heads in Transformers](https://arxiv.org/abs/2505.13737v1)

§3.1–3.3、§4.1–4.4/Figs. 2–5。冻结 Llama 3 系列模型，对任务 NLL 训练两套方向相反的 gate，再测消融及 causal mediation。任务特定门控能区分一批方向相反的 head，但逐 seed 和多 head 互作不支持一份全模型通用角色表；不把稀疏子电路当可直接安全剪枝。

### [FlashKAT: Understanding and Addressing Performance Bottlenecks in the Kolmogorov-Arnold Transformer](https://arxiv.org/abs/2505.13813v1)

§3/Table 2/Fig. 2、§4.3/Alg. 2、§5.1–5.3/Tables 3–5。对组共享 rational 系数的梯度重排两维执行块，在更近层次先加总以减少全局读写/atomic；Triton 在 4060 Ti 的 warp-stall 与 ImageNet-1K 模型吞吐分别对照。训练速度不含 data loader，算子/模型/内存计量不可换成任意 LLM 的净时间。

### [Structured Agent Distillation for Large Language Model](https://arxiv.org/abs/2505.13820v1)

§3、§4、§6/Table 5、§7。蒸馏使用可分的 reasoning 和 action 损失；ALFWorld 340M student 条件逐项关 supervision / span segmentation，分别测执行结果、CoT match、步数。teacher trace 不是事实，执行成功不能只通过匹配教师文本推定；不据封闭环境迁移开放工具执行。

### [Reasoning Path Compression: Compressing Generation Trajectories for Efficient LLM Reasoning](https://arxiv.org/abs/2505.13866v1)

§3.2–3.4/Figs. 4–5、§4.1–4.4/Tables 1–3。QwQ-32B 和 DeepSeek-R1-Distill-Qwen-7B 比较 full cache 和周期压缩，评测 AIME 等质量；效率固定输入 128 token、batch 16、输出 8192/16384/32768 与周期 4096。最近查询只给重要性代理，保留某阶局部信息不保证以后再问旧步骤仍有效，精度/并发变化不能沿用比率。

### [InfiFPO: Implicit Model Fusion via Preference Optimization in Large Language Models](https://arxiv.org/abs/2505.13878v1)

§3.1–3.2/Fig. 1、§4/Tables 1–2。对正/负序列读取各自 tokenizer 下的归一化序列分数，经 clipping/max-margin 选参照来更新 Phi-4；五教师与 SFT/其他偏好训练对照。长度定义、序列概率可比、老师推断与数据生成仍需付费；参加一项训练不等无冲突能力或分钟成本。

### [Through a Compressed Lens: Investigating the Impact of Quantization on LLM Explainability and Interpretability](https://arxiv.org/abs/2505.13963v1)

§3–5/Tables 1–4 及 Limitations。v1 在 Qwen2.5 7B–72B、英文数据对 4/8-bit PTQ 的解释质量、LRE 事实读出、TwoHop-Fact 分测；自动解释质量下降在作者条件下大于 48 名评估者的读数。胜负随模型/量化算法/指标，不据局部事实样本、后续改题的摘要或单一低比特结果宣布生产等价。

### [Process vs. Outcome Reward: Which is Better for Agentic RAG Reinforcement Learning](https://arxiv.org/abs/2505.14069v1)

§2.2–2.4、§3.1–3.4/Tables 2–3。MCTS 产生可比较的局部动作对，用最终正确和路径长度估计过程偏好、通过 DPO 训练；单跳、多跳及 held-out 数据比较含同 5k 输入的 outcome 方案。正确终答与短路径仅是过程代理，缓存、树广度、reranker、检索语料和预算需要一起对照，不推出所有 RAG 应用都需要过程标签。

### [Safety Subspaces are Not Distinct: A Fine-Tuning Case Study](https://arxiv.org/abs/2505.14185v1)

取 v1 原题；§3、5–6 的子空间重叠/对照与 §8。受测模型在不同微调/任务下面向 utility 与安全的线性分量有重叠；同一 rank fraction 条件不能推广到 nonlinear 子空间，安全和效用均要独立验证。不展开任何削弱安全路径、危险样本或操作步骤。

### [ABBA: Highly Expressive Hadamard Product Adaptation for Large Language Models](https://arxiv.org/abs/2505.14238v1)

§2.3–2.5/Fig. 2、§3/Tables 1–2、§4.1、§6。两份低秩更新按元素乘，不依赖冻结权重作因子；Llama3.2 1B/3B、Mistral-7B、Gemma2 9B 有 matched trainable parameters 对照。两支同时 zero-init 切断初始学习信号，允许更高秩也不保证优化；merge 后和同时服务多个 adapter 不是同成本。

### [Studying the Role of Input-Neighbor Overlap in Retrieval-Augmented Language Models Training Efficiency](https://arxiv.org/abs/2505.14309v1)

§5–7、Limitations。对 The Pile 的预训练 GPT RETRO-fit 使用 overlap 分桶，并对一段邻居替换 paraphrase；当重叠足够才见 perplexity 下降，QA 有相似方向。单规模、数据/检索索引和重述器引入词面近邻，不能泛化到从零训练或证据不涉重复的 QA；未计重述总工本，不能直接采用速度倍率。

### [Log-Augmented Generation: Scaling Test-Time Reasoning with Reusable Computation](https://arxiv.org/abs/2505.14398v1)

§2.1–2.2/Alg. 1、§3/Tables 1–2、§4/Tables 4–5。旧轨迹高维 KV 来自旧完整上下文，保其选择子集并由新任务检索；用 seen/unseen 问题、原 Agent、text log 和份数对照。表示带权重/位置/取样版本、存储比原文字费且有过期或错误证据；不能称透明重算、无损拼接、跨版本 KV 或更低在线总时延。

### [Video Compression Commander: Plug-and-Play Inference Acceleration for Video Large Language Models](https://arxiv.org/abs/2505.14454v1)

§3/Fig. 2、§4/Table 2、§6。LLaVA-OV-7B/LLaVA-Video-7B 多基准对比固定压缩和适应性压缩，限所测保留率。罕见帧和帧间顺序的信息仍可能丢失，保相对 benchmark 分数不保语义完整；论文 7B 条件负载不可外推到 72B、任何硬件或 E2E P95。

### [Guarded Query Routing for Large Language Models](https://arxiv.org/abs/2505.14524v1)

§3–7，受测 law/finance/healthcare 是路由类别而非领域建议；组内准入、异常拒绝、端到端时延分别看，比较 LLM、常规/轻量分类器和厂商 guardrails。阈值和数据人口是比较条件，本地与远程 endpoint 的底层延迟也不同，不能从个别基准推出设施安全或不需授权。

### [Agent Context Protocols Enhance Collective Inference](https://arxiv.org/abs/2505.14569v1)

§2.1、§3–4、§8。Execution Blueprint 先编译子任务依赖，在执行中追踪书面输入/输出，结构化 agent 消息和错误处理；以 AssistantBench 及开源报告任务测结果。当前基准与人工报告不能独立认证重放隔离、至少/至多一次、权限及复杂动态恢复；与 Ch81 data/control 分开和 Ch83 协议所有权不冲突。

### [Think Only When You Need with Large Hybrid-Reasoning Models](https://arxiv.org/abs/2505.14631v1)

§2.1–2.4/Alg. 1、§3/Table 1。先用两种格式 SFT，再在两种模式各取回答，估计其相对优势和 mode-selection utility；Qwen2.5-Math 1.5B/7B 与同底座变体比较。Hybrid Accuracy 是候选分布估计而非每次模式最优保证；所称效率保输入、两路 sampling 与真实延迟成本，不以缩短 token 等价生产 SLO。

### [SAFEPATH: Preventing Harmful Reasoning in Chain-of-Thought via Early Alignment](https://arxiv.org/abs/2505.14667v1)

§4–6/Tables 与常规能力对照。受测的推理模型与普通安全微调之间显示安全、任务精度的不同变化；应固定评价方和版本、保留能力损失及安全退步反侧，不能把拒答/单 judge 当全域防护。不给具体危险样本或绕过路径。

### [Two Experts Are All You Need for Steering Thinking: Reinforcing Cognitive Effort in MoE Reasoning Models Without Additional Training](https://arxiv.org/abs/2505.14681v1)

§2–3、Limitations。先用 nPMI 选专家，再看受控 routing 干预后的推理成本与准确率；DeepSeek-R1 和 Qwen3-235B 两例，关联统计不等专家唯一功能，干预也改变后续路由分布。无其他 MoE 或生产阈值证据，拒绝外推安全/一般能力。

### [Language Models use Lookbacks to Track Beliefs](https://arxiv.org/abs/2505.14685v1)

§3–5/Figs. 3、6。构造人物—对象—状态属性受控的 CausalToM 故事，分别干预标识空间左右两类 lookback，另测试可见条件。只为所测模型和合成语序支持低秩 ordering ID 假设；不从 patching 成功推出唯一可解释分解、任意 multi-turn memory 或人物真正信念计算。

### [InSpire: Vision-Language-Action Models with Intrinsic Spatial Reasoning](https://arxiv.org/abs/2505.13888v1)

[v1 §§2、3.1–3.4](https://arxiv.org/html/2505.13888v1#S3)：从已有轨迹位置构造目标相对机器人的方向标注，与动作 token 一起监督；推理多生成一段空间回答。miniVLA-VQ 和 π0-FAST 在 LIBERO 测到部分新物体/空间条件受益，但长任务未改善；实体机械臂实验亦测到每步新增时间。额外标签来自可取得的轨迹状态，不是无标签、任意环境迁移或实时控制保证。

### [FlashThink: An Early Exit Method For Efficient Reasoning](https://arxiv.org/abs/2505.13949v1)

[v1 §§3、4.2–4.4](https://arxiv.org/html/2505.13949v1#S4)：生成至段落边界才调用判定器，判断当前推理是否足够，FT² 进一步用已知任务的截短轨迹适配该判定器。GSM8K/GPQA 的判定器族与大小实验给出不同准确率—生成 token 工作点，具体配对有反退，不支持“一定选更小判定器”。此处收益按推理生成量测，不含判定器调用、排队或总墙钟。

### [Adaptive Cyclic Diffusion for Inference Scaling](https://arxiv.org/abs/2505.14036v1)

[v1 §§3、5.1–5.4](https://arxiv.org/html/2505.14036v1#S3)：去噪完成的粒子由任务 verifier 排序，较优粒子分配到多个预设再加噪深度；连续数轮胜者均来自最小深度才早停。这把复访范围和计算上限从固定采样步中分开。受测 Sudoku/迷宫等同任务复用预训练生成器，粒子数匹配有 Best-of-N 例外，基线扩预算方法也不同；依赖可用评分器和粒子路径，不能推论文本生成、总墙钟或最优性。

### [Adversarially Pretrained Transformers may be Universally Robust In-Context Learners](https://arxiv.org/abs/2505.14042v1)

[v1 §§3.3–3.5、4](https://arxiv.org/html/2505.14042v1#S4)：给定有鲁棒与非鲁棒特征的二分类分布族，受限浅层 attention 在上下文示例中识别有效方向；正向结论依赖训练/测试分布和样本条件，强扰动设定另有最优解退化反例。这里的无参数更新是限定模型与例数下的防御观察，不支持自然语言输入或真实系统的安全保证。

### [Tokenization Constraints in LLMs: A Study of Symbolic and Arithmetic Reasoning Limits](https://arxiv.org/abs/2505.14178v1)

[v1 §§5–6、表 1–4](https://arxiv.org/html/2505.14178v1#S6)：固定计数、排序、反转任务及模型，改字符串/列表等输入形式，并区分普通 CoT 与带步骤提示的 CoT。原子对齐的输入在部分长度/任务上较易处理，长序列仍可能退化。分隔符也改变输入表面和长度，黑箱实验不能辨认唯一原因；与同日 Strawberry 的改模型结构和训练不同，不去重为同一论文。

### [Mechanistic Fine-tuning for In-context Learning](https://arxiv.org/abs/2505.14233v1)

[v1 §§3、4.1–4.3、5.2](https://arxiv.org/html/2505.14233v1#S4)：先筛预测标签时有相应注意力行为的 head，训练时加强正确示例标签 token 的注意力、压低错误标签的响应。多种模型在八组 few-shot 分类上和 vanilla/calibration 比较，部分小模型另有 MetaICL/PICL 对照；不是所有分项都提升，样本与成本比较受任务、调参和量化配置制约。不能把预测标签中的 attention 作用外推为所有 ICL 的因果解释。

### [AAPO: Enhance the Reasoning Capabilities of LLMs with Advantage Momentum](https://arxiv.org/abs/2505.14264v1)

[v1 §§4–6、表 1–2](https://arxiv.org/html/2505.14264v1#S4)：当前策略和参考模型各采一组，在组内相对优势外加入截断的当前—参考回报差，驱动加权交叉熵；论文称其 advantage momentum，不是滑动平均。受测 DeepSeek-R1-Distill-Qwen 数学任务与 GRPO/GPG 的对照、截断消融有收益和非一致分项；参考采样增加成本，而且两边都同奖时差项也会消失，不能把它视作恢复所有退化组的保证。

### [UniGen: Enhanced Training & Test-Time Strategies for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2505.14682v1)

[v1 §§3.5、4.3.2、表 4–5](https://arxiv.org/html/2505.14682v1#S4.SS3.SSS2)：生成多个候选后，同一统一模型复用理解路径作结构化验证；在 GenEval，同模型只算最终判断不优于不验，规则法及 CoT-V 则各给出不同结果。Show-o 的对照也有有限提升，但经过对应适配，不是未训练模型迁移。没有独立审核者、其他领域或质量—总推理成本的保证。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得相应材料或授权后定点重开。

- [OpenAI Responses API](https://openai.com/index/new-tools-and-features-in-the-responses-api/)：官方 Blog 只有 May 21，最早穷及两条社区原帖 (16:22:22Z/16:29:40Z) 均为 BJT 05-22，不能替博客锁定更早的日期范围。缺能确定正式启用/变更公告在 UTC 05-21T16:00 边界哪侧的原始 changelog、快照或等价作者公告；得到时仅重开此事件。
- [MTLA](https://arxiv.org/abs/2505.13544v1) 及 [Source framing](https://arxiv.org/abs/2505.13488v1)：本身有机制/诊断贡献，但各自实际公告包络跨日；具体原字段见[来源记录](../_sources/daily-20250522/SOURCES.md#窗口与-arxiv-检索)。缺对应 v1 的时段官方日公告或带明确时区且链接同核心 v1 的同期作者发布；更晚会议/出版与 Updated 字段不能替代。
- [LoRASuite](https://arxiv.org/abs/2505.13515v1)、[RAR](https://arxiv.org/abs/2505.13581v1)：分别涉及旧新模型间 adapter 映射、RAG 审核状态与既有模型分离。最早公告界都为 UTC May20 00:00，上界分别 May21 01:49:55Z、01:51:28Z，跨北京 20/21。定点查到了作者仓库/二级索引但无足够公开时间证据；仅相应 v1 官方历史日公告、同稿且可证自然日的当时公开原件足以重开。
- [BAGEL](https://arxiv.org/abs/2505.14683v1)：包络只证 arXiv 公告；repo 日期级声明同日公布正文、模型、demo，允许与当窗 UTC/BJT 映射冲突，HF repo/commit 创建不能锁匿名可用日。[同期 issue #1](https://github.com/ByteDance-Seed/Bagel/issues/1) 和 [#4](https://github.com/ByteDance-Seed/Bagel/issues/4) 只证明当窗已有读者见过权重/使用 demo，不能定第一天。缺足以界定更早同核心正文自然日的同期作者发布或公开正文快照；正面采用前另核后续 KRIS/RISE 纠错，不把后修结果回填为历史评分。
- 腾讯混元及已明确停查材料不执行替代检索。本项仅在用户明确重新授权后才有重开条件。

窗外：llm-d 项目首发 BJT 05-20，不重挂当窗；Anthropic Claude 4 最早查到的正式发布在 BJT 05-22。均不是本窗待关闭候选。

## 6. 复核

复核者：`audit_20250522`（DAY、差额回读与 Ch28 写后）
结论：通过

首版 DAY 逐项检查了 45 个家族及分层排除，并核对 58 条 DataCite 元字段；差额批逐项复核八个补收家族的日期和 v1 证据，以及深度实验、TinyV、Gemma 和 BAGEL 口径。Ch28 写后独立确认衰减时标、固定数据量的 batch 选择和达到同一 loss 的样本—步数边界，以及相邻段落。排除为分层抽查，未扫描完整宽目录或用户停查来源；V3 结构及空白检查与语义判断分开。
