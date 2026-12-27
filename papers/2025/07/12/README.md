# Daily Research — 2025-07-12

**规范：** V3
**窗口：** 2025-07-11 ～ 2025-07-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:15:08+08:00

## 1. 结论

本窗目前最具长期机制价值的结果不是一个统一排行榜。KVFlow 让已知 Agent 步距进入共享 radix cache 的驱逐与预取，收益受固定 prefix、活跃缓存压力和搬运完成状态约束；H-Net 让模型在 byte 层之上自行学习 chunk 边界，压缩换来逐层异步状态与训练成本。Kimi K2 当日发布同时披露了更新后的 Q/K 稳定性处理与自评模型训练路径，两者都不能由发布榜认证为等预算因果改进。

本窗共有 106 个唯一家族、106 个证据段。原独立准入与必要证据按精确版本复用；另逐项复核 14 个增量事件，其中 12 个首次入候选（最终 8 项标准、4 项按信号深入），2 个是实质证据更新，不重复评分。07114 的软件观察与争议理论继续隔离。已有 49 个家族实写且独立写后通过（44 既有、5 本轮）；另核原证下 26 个 Books 比较，15 项维持已有覆盖、11 项仅报告。撤回的两个版本不计候选或 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Jul 12 同期 Research 索引](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/openai-index-official-wayback-20250712032550.html)实际读首 9 张日期卡片，Jun 18 倒序至 Apr 15，未展开更早项；Jul 11 EU AI Code 为政策 | 已检查 | 所查研究索引无目标日条目；不外推非研究入口 |
| SRC-ANTHROPIC | 复用[同期 Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/anthropic-official-wayback-20250712183121.html)只有导航；现代 News/Research 与定点检索回 [LLNL 原页](https://www.anthropic.com/news/lawrence-livermore-national-laboratory-expands-claude-for-enterprise-to-empower-scientists-and)，Jul 9 部署与 Jul 11 更新不准入 | 受阻 | 同期 Research 卡载荷未存；待可定位目标日的官方 feed/日期卡或具名原件 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/deepmind-publications-page2.html)的日期卡从 Jul 13 跨到 Jul 1，三条近窗材料定点回原件；Google Research 七月 Blog 无 Jul 11 标日，Jul 10 GFM 筛去 | 已检查 | 精选列表不等全部论文流，[同期 Google pubs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/google-pubs-official-wayback-20250714034315.html)首 15 项只标年，只留日期可核主题切片，未扫描全年 |
| SRC-META-AI | 同期 FAIR featured/Blog 之外，取[官方索引 6–8 页](../_sources/daily-20250712/COVERAGE_20261122.md#机构来源的实际补检与停止点)并核跨 Aug 4/Jul 1/Jun 27 的卡片，按目标日模型与系统主题补查 | 已检查 | 混流并非完整降序 FAIR 列表；无具名同日原件，不把所查卡片推广成全量 |
| SRC-QWEN | 博客 archive 第 2 页跨 Jul 22 到 Jun 27/26，限定模型、训练与多模态发布 | 已检查 | 无该日相关发布依据；不外推其他入口 |
| SRC-DEEPSEEK | Research 主页与定点主题查询；[官方 API Release 历史](https://api-docs.deepseek.com/news/news250528/)两相邻项 May 28、Aug 21 跨窗 | 已检查 | 仅该发布流无目标日项，不以首页证明各库或所有研究无发布 |
| SRC-MOONSHOT | 平台日期锚 Jul 11、官方固定 launch README 与五个提交；技术说明与原发布分层 | 已检查 | K2 一家族；256K 与后续论文不属于首发事件 |
| SRC-TENCENT-HUNYUAN | 仅复用此前“全部”目录实际展开的 13 条，到 2026-02-03；本轮按访问停止未访问原站、GitHub 或镜像 | 受阻 | 缺目标日官方研究目录；仅在用户解除停止或直接提供可核原件时重开。不据旧目录判零 |
| SRC-ZAI | Research 两页 18 条至 2025-12-08 BJT；现代发布说明不载 2025-07；[官方 GLM-4](https://github.com/zai-org/GLM-4) 的 Jul 2 发布仅作具名日期正控 | 受阻 | 缺目标日的历史 Research 分页或具名官方记录；不推断零发布 |
| SRC-BYTEDANCE-SEED | [Foundation Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/seed-foundation-index.html) Jul 31→Jun 28→Jun 25，另比[Model Portfolio](https://seed.bytedance.com/en/seed_model_portfolio)，以 arXiv 按主题补技术论文 | 已检查 | 无本日技术发布只限已查流，不外推未列论文 |
| SRC-BAIDU-ERNIE | [带日期的 Research 列表](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/ernie-dated-research.html) Aug 14→Jun 30；同期 [p31 §6.1.2](../_sources/daily-20250712/ernie-4.5-official-report.pdf#page=31) 与 CCQ 专篇分层 | 已检查 | 博客日期与论文事件不同，专篇新增跨模型和 H20 算子证据 |
| SRC-XIAOMI-MIMO | [官方报告目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/mimo.html)八条，Sep 19 MiMo-Audio、Jun 4 MiMo-VL 跨窗；回官方 MiMo-VL 仓核身份 | 已检查 | 日期判断只对项目列出的报告/发布，不由无标签估其他事件 |
| SRC-MINIMAX | 中外 Blog/Agent Tech Blog 与 [M1 Jun 16 原页](https://www.minimax.io/news/minimaxm1)、[Hailuo Jun 18](https://www.minimax.io/news/minimax-hailuo-02)、[Jul 14 技术会](https://www.minimax.io/news/minimax-m1-technical-seminar-2) | 受阻 | 当前列表缺同日技术子流；需同期目标日模型或 Agent 官方档案，不以近邻事件证明归零 |
| SRC-ARXIV | [CS 官方日榜](../_sources/daily-20250712/arxiv-cs-20250711-official-wayback.html) Friday, 11 July 2025，New 412、Cross 50、Replacement 272；[CS.DC](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/arxiv-cs.DC-20250711-official-wayback.html) 与 [stat 官方 New](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/arxiv-stat-20250711-official-wayback.html) 精确交叉核验；十二分类限主题，替换看实际增量 | 已检查 | 具名首公开未决单列 §5；DataCite 894 不是日榜或候选数，不声称全学科召回 |
| SRC-OPENREVIEW | 定点 07137、07140、07151 及 07147，回同身份 workshop/正式原文；07140 的比较反转、07147 的同机制去重已作判断 | 受阻 | 07137/07151 必要公开日期或同核心早稿确证，API 403；隔离见 §5 |
| SRC-USENIX | [NSDI 2025 poster 官方名录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/nsdi25-poster-official.html)有 07117，作者确认展示，arXiv v1 自标同 poster | 受阻 | 名录不含主要图表/实验设置；待早 poster 原件或 arXiv 实质新增说明 |

首轮原始响应、分页与筛选见[作者记录](../_sources/daily-20250712/RESEARCH_20261115.md)和[精确题摘筛选](../_sources/daily-20250712/SCREENING_20261115.md)；本轮入口、停止范围、修订及保留项见[作者补检记录](../_sources/daily-20250712/COVERAGE_20261122.md)。不同版本的作者结果、厂商发布、正式出版、artifact 与搜索线索各用其实际证据权限。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KVFlow: Efficient Prefix Caching for Accelerating LLM-Based Multi-Agent Workflows](https://arxiv.org/abs/2507.07400v1) | 2025-07-11 | LRU不知调用依赖→步距聚合/共享radix最小步距+状态感知预取→固定prefix保留与就绪调度；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Pay Attention to Attention Distribution: A New Local Lipschitz Bound for Transformers](https://arxiv.org/abs/2507.07814v1) | 2025-07-11 | 最坏Lipschitz界忽略分布→softmax Jacobian分布依赖界→attention局部敏感性/正则；不是普遍越尖越稳；2+1+2=5 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Principled Foundations for Preference Optimization](https://arxiv.org/abs/2507.07855v1) | 2025-07-11 | DPO绑定特定choice/loss→Savage与stochastic-choice分离→nonconvex/composite选择边界，采用v1题名Principled Foundations；2+1+2=5 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [Geometry Forcing: Marrying Video Diffusion and 3D Representation for Consistent World Modeling](https://arxiv.org/abs/2507.07982v1) | 2025-07-11 | 视频训练不保证几何表示→angular/scale中层alignment→几何一致性训练，不采future persistent memory；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [PyVision: Agentic Vision with Dynamic Tooling](https://arxiv.org/abs/2507.07998v1) | 2025-07-11 | 固定视觉工具→多轮生成/执行/修正真实Python→动态工具loop，不授执行安全；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Why is Your Language Model a Poor Implicit Reward Model?](https://arxiv.org/abs/2507.07981v1) | 2025-07-11 | IM/EX同配置仍有泛化差→token-level shortcut与对照→reward readout取舍；反证域深入；3+1+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [Stable Preference Optimization for LLMs: A Bilevel Approach Beyond Direct Preference Optimization](https://arxiv.org/abs/2507.07723v1) | 2025-07-11 | 相对偏好不等绝对概率→双层SFT/增强DPO与NLL项→稳定偏好更新；错误强定理单独隔离，不删局部机制；2+1+2=5 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [Bradley-Terry and Multi-Objective Reward Modeling Are Complementary](https://arxiv.org/abs/2507.07375v1) | 2025-07-11 | 单reward OOD hacking/弱属性头→共享表示BT+MSE双头→联合训练而非独立弱ensemble；2+1+2=5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [COALA: Numerically Stable and Efficient Framework for Context-Aware Low-Rank Approximation](https://arxiv.org/abs/2507.07580v1) | 2025-07-11 | weighted低秩Gram逆病态→QR/SVD inversion-free/增广正则→校准数值求解；纠错域深入；2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Attentions Under the Microscope: A Comparative Study of Resource Utilization for Variants of Self-Attention](https://arxiv.org/abs/2507.07247v1) | 2025-07-11 | attention资源比较缺训练耗能→GPT-2八变体具体测量→kernel与时间成本边界；1+1+2=4 | 已关闭 | 仅报告：只保留低分关闭理由 |
| [MagiC: Evaluating Multimodal Cognition Toward Grounded Visual Reasoning](https://arxiv.org/abs/2507.07297v1) | 2025-07-11 | 答案分数掩盖证据不接地→rationale/bbox/自纠分维诊断→grounded评价；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Neural Concept Verifier: Scaling Prover-Verifier Games via Concept Encodings](https://arxiv.org/abs/2507.07532v1) | 2025-07-11 | 线性概念瓶颈表达受限→prover选择概念子集/nonlinear verifier→可解释输入的验证分工；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Beyond the Linear Separability Ceiling](https://arxiv.org/abs/2507.07574v1) | 2025-07-11 | 感知与推理瓶颈混淆→LSC与postfix/权重适配控制→表示可分不等prompt稳健推理；反证域深入；3+1+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Reinforcement Learning with Action Chunking](https://arxiv.org/abs/2507.07969v1) | 2025-07-11 | 单步RL稀疏探索→chunk action space+无偏n-step backup→offline-to-online时间尺度；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [EXPO: Stable Reinforcement Learning with Expressive Policies](https://arxiv.org/abs/2507.07986v1) | 2025-07-11 | 长denoising policy的Q梯度不稳→稳定imitation训练的base+Gaussian edit→表达策略在线优化分工，base不是frozen；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [From Ambiguity to Accuracy: The Transformative Effect of Coreference Resolution on Retrieval-Augmented Generation systems](https://arxiv.org/abs/2507.07847v1) | 2025-07-11 | coreference歧义影响检索/生成→消歧与pooling/模型大小交互→RAG预处理取舍；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Rationale-Enhanced Decoding for Multi-modal Chain-of-Thought](https://arxiv.org/abs/2507.07685v1) | 2025-07-11 | 多模态CoT可不消费rationale→图像/理由条件分布乘积→rationale强化解码；反证域深入；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [SpatialViz-Bench: Automatically Generated Spatial Visualization Reasoning Tasks for MLLMs](https://arxiv.org/abs/2507.07610v1) | 2025-07-11 | 公开题库污染/空间维度混合→程序生成12任务及2D/3D差→空间评价分层；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Traceable Evidence Enhanced Visual Grounded Reasoning: Evaluation and Methodology](https://arxiv.org/abs/2507.07999v1) | 2025-07-11 | 只评答案不评视觉证据→bbox traceable评测+定位/答案RL→grounding训练与验证分账；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [FrugalRAG: Learning to retrieve and reason for multi-hop QA](https://arxiv.org/abs/2507.07634v1) | 2025-07-11 | 不匹配prompt baseline夸大RAG训练收益→ReAct强提示与检索成本约束RL→正确率/调用预算取舍；只采v1；3+1+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [SAS: Simulated Attention Score](https://arxiv.org/abs/2507.07694v1) | 2025-07-11 | head容量与参数预算冲突→低维head投影模拟高维score/PEAA→attention容量分配；2+1+2=5 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md) |
| [Understanding and Controlling Repetition Neurons and Induction Heads in In-Context Learning](https://arxiv.org/abs/2507.07810v1) | 2025-07-11 | repetition neuron可能损ICL→按层干预与induction-head比较→重复抑制和ICL分离；2+1+2=5 | 深入完成 | 整合：`MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [The Cross-Lingual Cost: Retrieval Biases in RAG over Arabic-English Corpora](https://arxiv.org/abs/2507.07543v1) | 2025-07-11 | 跨语言失败混检索/生成→query/document独立语言组合+配额→跨语言rank校准；v1不回投translation分支；3+1+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Scale leads to compositional generalization](https://arxiv.org/abs/2507.07207v1) | 2025-07-11 | scale不必自动组合→任务分布覆盖/模块数线性表示界→组合泛化成立条件；2+2+2=6 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [Prompt Perturbations Reveal Human-Like Biases in LLM Survey Responses](https://arxiv.org/abs/2507.07188v1) | 2025-07-11 | survey选项顺序混能力→九模型11扰动/recency→局部评价稳健性，不推全部人类偏差；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [OST-Bench: Evaluating the Capabilities of MLLMs in Online Spatio-temporal Scene Understanding](https://arxiv.org/abs/2507.07984v1) | 2025-07-11 | 离线场景掩盖历史依赖→online增量观测/记忆与clue分轴→具身场景评价；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Divergence Minimization Preference Optimization for Diffusion Model Alignment](https://arxiv.org/abs/2507.07510v1) | 2025-07-11 | diffusion偏好散度方向→reverse-KL surrogate→生成对齐目标；原稿强数字待核；2+1+2=5 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [Scaling RL to Long Videos](https://arxiv.org/abs/2507.07966v1) | 2025-07-11 | 长视频rollout内存/预填充高→MR-SP/视频embedding缓存→多模态RL执行；v1为52K数据；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [SonicMotion: Dynamic Spatial Audio Soundscapes with Latent Diffusion Models](https://arxiv.org/abs/2507.07318v1) | 2025-07-11 | 静态FOA音频不表达移动→trajectory-conditioned latent diffusion→空间音源控制；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [ViLU: Learning Vision-Language Uncertainties for Failure Prediction](https://arxiv.org/abs/2507.07620v1) | 2025-07-11 | loss-dependent UQ受限→视觉/文本/图像条件文本cross-attention二元failure predictor→后验失效检测；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [UniTracker: Learning Universal Whole-Body Motion Tracker for Humanoid Robots](https://arxiv.org/abs/2507.07356v1) | 2025-07-11 | 部分观测MLP蒸馏丢动作多样性→CVAE学生/learned prior→whole-body motion tracking；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [An Information-Theoretic Perspective on Multi-LLM Uncertainty Estimation](https://arxiv.org/abs/2507.07236v1) | 2025-07-11 | 单LLM校准不利用差异→JSD选择subset ensemble→二元任务不确定度聚合；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SAND: Boosting LLM Agents with Self-Taught Action Deliberation](https://arxiv.org/abs/2507.07441v1) | 2025-07-11 | ReAct轨迹只学已选动作→self-consistency+execution critique造deliberation→动作比较后再commit；2+1+2=5 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md) |
| [MoSE: Skill-by-Skill Mixture-of-Expert Learning for Autonomous Driving](https://arxiv.org/abs/2507.07818v1) | 2025-07-11 | 无语义MoE routing训练复杂→标注skill/层级router预训→驾驶推理专家分工；v1不含后版机器人结果；2+2+2=6 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [Edge-ASR: Towards Low-Bit Quantization of Automatic Speech Recognition Models](https://arxiv.org/abs/2507.07877v1) | 2025-07-11 | ASR低bit适用性不明→Whisper/Moonshine八PTQ的W/A配置比较→语音模型压缩边界；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Synchronizing Task Behavior: Aligning Multiple Tasks during Test-Time Training](https://arxiv.org/abs/2507.07778v1) | 2025-07-11 | 多任务TTT最优步数不一致→预测task relation同步→共享适配停止/更新选择；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Resolving Token-Space Gradient Conflicts: Token Space Manipulation for Transformer-Based Multi-Task Learning](https://arxiv.org/abs/2507.07485v1) | 2025-07-11 | 参数复制缓解MTL冲突费用大→token-space conflict modulation/expansion→Transformer共享容量分配；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [SAMO: A Lightweight Sharpness-Aware Approach for Multi-Task Optimization with Joint Global-Local Perturbation](https://arxiv.org/abs/2507.07883v1) | 2025-07-11 | 每任务SAM梯度贵→forward近似local/联合global层归一扰动→多任务优化开销；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Hallucination Stations: On Some Basic Limitations of Transformer-Based Language Models](https://arxiv.org/abs/2507.07505v1) | 2025-07-11 | 可生成/可验证混为全能→推理计算复杂度界→有限模型/资源下的能力边界；2+1+2=5 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [MGVQ: Could VQ-VAE Beat VAE? A Generalizable Tokenizer with Multi-group Quantization](https://arxiv.org/abs/2507.07997v1) | 2025-07-11 | 降维VQ损特征→保latent维度/多子codebook→离散视觉codec率失真；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [StreamUni: Achieving Streaming Speech Translation with a Unified Large Speech-Language Model](https://arxiv.org/abs/2507.07803v1) | 2025-07-11 | 截句限制流式policy上下文→统一segmentation/policy/translation多阶段输出→流式语音控制；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Bayesian Discrete Diffusion Beats Autoregressive Perplexity](https://arxiv.org/abs/2507.07586v1) | 2025-07-11 | v1称mask-denoise posterior/PPL优于AR→Monte Carlo marginalization→条件概率与评分协议；现版结果改动，纠错域深入；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 随机子集估计](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2149)，写后通过 |
| [Teaching LLM to Reason: Reinforcement Learning from Algorithmic Problems without Code](https://arxiv.org/abs/2507.07498v1) | 2025-07-11 | 代码表面模式不等推理→算法题去代码表达+RL→可验证推理数据设计；2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 标注端参考程序](../../../../books/part-04-training-system/27-data.md#L851)，仅数据接口差额深入，写后通过 |
| [Compute Can't Handle the Truth: Why Communication Tax Prioritizes Memory and Interconnects in Modern AI Infrastructure](https://arxiv.org/abs/2507.07223v1) | 2025-07-11 | GPU-centric通信瓶颈→CXL-over-XLink/层级池化→memory/interconnect设计，尚不授实测部署；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#跨主机共享-kv-需要同时拥有寻址顺序与故障语义) |
| [Planted in Pretraining, Swayed by Finetuning: A Case Study on the Origins of Cognitive Biases in LLMs](https://arxiv.org/abs/2507.07186v1) | 2025-07-11 | pretrain/SFT/seed混淆偏差来源→cross-tuning与重复seed→偏差归因局部反证；2+1+2=5 | 标准完成 | 仅报告：两组基座的阶段归因不足以改变现行适配回归 |
| [Frontier LLMs Still Struggle with Simple Reasoning Tasks](https://arxiv.org/abs/2507.07313v1) | 2025-07-11 | 熟悉难题分数不保简化题→程序化控制+unpuzzles→记忆模板/OOD诊断；反证域深入；3+1+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 成对改写](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1413) |
| [Impact of Pretraining Word Co-occurrence on Compositional Generalization in Multimodal Models](https://arxiv.org/abs/2507.08000v1) | 2025-07-11 | 单概念频次不够→PMI控制共现/编辑真实图→多模态组合评价的混杂控制；3+1+2=6 | 标准完成 | 仅报告：具体比较见 §4 |
| [Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs](https://arxiv.org/abs/2507.07996v1) | 2025-07-11 | 固定层链不适应样本→MCTS skip/loop/permutation→test-time depth可行空间，搜索oracle成本待核；2+2+2=6 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [Single-pass Adaptive Image Tokenization for Minimum Program Search](https://arxiv.org/abs/2507.07995v1) | 2025-07-11 | 自适应图像token需多遍搜索→quality-conditioned halting单遍KARL→rate/distortion与计算预算；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1031)，预测前缀长度不等于逐例达到失真约束；独立写后通过。 |
| [Multi-Granular Spatio-Temporal Token Merging for Training-Free Acceleration of Video LLMs](https://arxiv.org/abs/2507.07990v1) | 2025-07-11 | 视频时空冗余→quadtree多粒度+跨时间pair merging→query-agnostic token预算与cache复用；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4726) |
| [MIRIX: Multi-Agent Memory System for LLM-Based Agents](https://arxiv.org/abs/2507.07957v1) | 2025-07-11 | 平面记忆难做多模态长期使用→六类memory/多agent更新检索→记忆组织，typed设计与收益归因分开；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Input Conditioned Layer Dropping in Speech Foundation Models](https://arxiv.org/abs/2507.07954v1) | 2025-07-11 | 随机layer drop不适应输入→轻量输入条件selector→动态speech foundation执行；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#L799) |
| [KIS-S: A GPU-Aware Kubernetes Inference Simulator with RL-Based Auto-Scaling](https://arxiv.org/abs/2507.07932v1) | 2025-07-11 | HPA不见GPU/队列→GPU-aware仿真训练PPO→sim-to-real autoscale假设与状态接口；2+2+2=6 | 标准完成 | 仅报告：单节点仿真控制与 spike 反侧 |
| [On the Effect of Instruction Tuning Loss on Generalization](https://arxiv.org/abs/2507.07817v1) | 2025-07-11 | response-only SFT不必最优→prompt/response差分权重控制→泛化/扰动鲁棒训练目标；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#L122)，同倍放大权重时，梯度尺度取决于分母；独立写后通过。 |
| [Dynamic Chunking for End-to-End Hierarchical Sequence Modeling](https://arxiv.org/abs/2507.07955v1) | 2025-07-11 | BPE预处理固定粒度→joint dynamic byte chunk/层级H-Net→模型学习输入压缩尺度；2+2+3=7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md) |
| [OPC: One-Point-Contraction Unlearning Toward Deep Feature Forgetting](https://arxiv.org/abs/2507.07754v1) | 2025-07-11 | 输出忘记不等表示删除→恢复/反演攻击+one-point contraction→unlearning评价与目标，局部反证深入；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L4726) |
| [Re-Bottleneck: Latent Re-Structuring for Neural Audio Autoencoders](https://arxiv.org/abs/2507.07867v1) | 2025-07-11 | 重建优化latent不适合下游→冻结codec内re-bottleneck latent loss→ordered/semantic/equivariant表示；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Low Resource Reconstruction Attacks Through Benign Prompts](https://arxiv.org/abs/2507.07947v1) | 2025-07-11 | 无害prompt也可重现模板图→电商模板条件攻击→隐私威胁输入范围；反证深入；2+1+2=5 | 深入完成 | 仅报告：具体比较见 §4 |
| [SCOOTER: A Human Evaluation Framework for Unrestricted Adversarial Examples](https://arxiv.org/abs/2507.07776v1) | 2025-07-11 | unrestricted attack无像素界→人类equivalence/power对照→不可感知性评价；反证域深入；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3530)，不显著不等于等价；预设界和独立校准；独立写后通过。 |
| [CLIP Won't Learn Object-Attribute Binding from Natural Data and Here is Why](https://arxiv.org/abs/2507.07985v1) | 2025-07-11 | hard negatives/scale不必学绑定→controlled caption属性密度/完整性/saliency→CLIP数据条件；3+1+2=6 | 深入完成 | 仅报告：具体比较见 §4 |
| [Conditional Unigram Tokenization with Parallel Data](https://arxiv.org/abs/2507.07824v1) | 2025-07-11 | unigram不利用跨语言对齐→source-conditioned target词概率→PPL收益不等MT收益/词表平方估计代价；2+1+2=5 | 标准完成 | 仅报告：具体比较见 §4 |
| [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781v1) | 2025-07-11 | object name泄漏空间判断→去名空间query→3D grounding评测去shortcut；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1006) |
| [Sparse-Dense Side-Tuner for efficient Video Temporal Grounding](https://arxiv.org/abs/2507.07744v1) | 2025-07-11 | dense frame side-tuning不贴MR稀疏性→sparse/dense side branch及reference deformable attention→VTG局部PEFT设计；1+1+2=4 | 已关闭 | 仅报告：只保留低分关闭理由 |
| [GuardVal: Dynamic Large Language Model Jailbreak Evaluation for Comprehensive Safety Testing](https://arxiv.org/abs/2507.07735v1) | 2025-07-11 | 静态jailbreak集易低估adaptive攻防→state-conditioned动态refine/防stagnation→安全测试协议；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Energy-Guided Decoding for Object Hallucination Mitigation](https://arxiv.org/abs/2507.07731v1) | 2025-07-11 | yes-ratio层级偏置→按hidden energy选层decode→VLM hallucination局部控制；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#L411) |
| [Not All Preferences are What You Need for Post-Training: Selective Alignment Strategy for Preference Optimization](https://arxiv.org/abs/2507.07725v1) | 2025-07-11 | pair全token同权→policy/ref logprob差选token→偏好目标稀疏更新；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#L518) |
| [One Object, Multiple Lies: A Benchmark for Cross-task Adversarial Attack on Unified Vision-Language Models](https://arxiv.org/abs/2507.07709v1) | 2025-07-11 | 单任务attack不证跨任务→同步object-change/区域token alignment→统一VLM安全评价；2+1+2=5 | 深入完成 | 仅报告：跨任务联合防御评价的局部反证，Ch72 的用途与动作授权分责不能替代联合失败测量 |
| [Rethinking the Privacy of Text Embeddings: A Reproducibility Study of "Text Embeddings Reveal (Almost) As Much As Text"](https://arxiv.org/abs/2507.07700v1) | 2025-07-11 | embedding不等隐私→Vec2Text复现/密码样本/量化防御→输入长度与可逆性局部边界；反证深入；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [An Automated Length-Aware Quality Metric for Summarization](https://arxiv.org/abs/2507.07653v1) | 2025-07-11 | 摘要长度混semantic retention→NOIR压缩/保留组合指标→局部评测proxy，不授通用质量；1+1+2=4 | 已关闭 | 仅报告：只保留低分关闭理由 |
| [Single-to-mix Modality Alignment with Multimodal Large Language Model for Document Image Machine Translation](https://arxiv.org/abs/2507.07572v1) | 2025-07-11 | 直接DIMT标注不足→image-only encoder对齐MLLM mixed表示/部署绕开教师→跨模态蒸馏接口；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L182) |
| [The Synergy Dilemma of Long-CoT SFT and RL: Investigating Post-Training Techniques for Reasoning VLMs](https://arxiv.org/abs/2507.07562v1) | 2025-07-11 | SFT+RL不必叠加→多组合训练/难度分层反侧→VLM后训练顺序与长度取舍；3+1+2=6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#L1502) |
| [Position: We Need An Algorithmic Understanding of Generative AI](https://arxiv.org/abs/2507.07544v1) | 2025-07-11 | 仅看正确率不识别算法→AlgEval top-down假设/bottom-up circuits case→机制验证议程；1+1+2=4 | 已关闭 | 仅报告：只保留低分关闭理由 |
| [PLAN-TUNING: Post-Training Language Models to Learn Step-by-Step Planning for Complex Problem Solving](https://arxiv.org/abs/2507.07495v1) | 2025-07-11 | 小模型缺规划→合成planning轨迹SFT/RL→规划蒸馏路径与预算；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#L90) |
| [Machine Bullshit: Characterizing the Emergent Disregard for Truth in Large Language Models](https://arxiv.org/abs/2507.07484v1) | 2025-07-11 | truthfulness不只fact错误→BullshitIndex/四类话术干预→RLHF/CoT评价边界；相关非唯一因果；2+1+2=5 | 标准完成 | 仅报告：具体比较见 §4 |
| [RLEP: Reinforcement Learning with Experience Replay for LLM Reasoning](https://arxiv.org/abs/2507.07451v1) | 2025-07-11 | 纯online rollout浪费成功轨迹→verified replay与新样本混合→RL推理数据复用/漂移；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L853) |
| [Corvid: Improving Multimodal Large Language Models Towards Chain-of-Thought Reasoning](https://arxiv.org/abs/2507.07424v1) | 2025-07-11 | 单vision/connector和固定CoT长度→GateMixer混合编码/两阶段CoT与self-verification→视觉推理接口与预算；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1532) |
| [On the Impossibility of Separating Intelligence from Judgment: The Computational Intractability of Filtering for AI Alignment](https://arxiv.org/abs/2507.07341v1) | 2025-07-11 | 外部filter被当充分安全边界→密码假设下构造式输入/输出不可分→blackbox过滤的最坏情形边界；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L284) |
| [Mitigating Watermark Stealing Attacks in Generative Models via Multi-Key Watermarking](https://arxiv.org/abs/2507.07871v1) | 2025-07-11 | 单key可被无害样本窃取→多key随机选择/安全game→伪造成功与检出阈值代价；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L900) |
| [May I have your Attention? Breaking Fine-Tuning based Prompt Injection Defenses using Architecture-Aware Attacks](https://arxiv.org/abs/2507.07417v1) | 2025-07-11 | finetune指令/数据分离不等白盒鲁棒→attention-aware攻击SecAlign/StruQ→模型内防注入的受限反证；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L284) |
| [A statistical physics framework for optimal learning](https://arxiv.org/abs/2507.07907v1) | 2025-07-11 | 高维学习ODE的order parameters→optimal-control curriculum/dropout/noise schedule，限定原型神经网络；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Almost Sure Convergence for the Last Iterate of Stochastic Gradient Descent Schemes](https://arxiv.org/abs/2507.07281v1) | 2025-07-11 | SGD/SHB last-iterate与best-iterate收敛区分，Hölder/convex/step-size假设明确；采用v1不是当前修订；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Zero-Shot Context Generalization in Reinforcement Learning from Few Training Contexts](https://arxiv.org/abs/2507.07348v1) | 2025-07-11 | context正则MDP→一阶context-enhanced Bellman/CSE→少context的控制泛化，非任意零样本；2+1+2=5 | 标准完成 | 仅报告：具体比较见 §4 |
| [Where are we with calibration under dataset shift in image classification?](https://arxiv.org/abs/2507.07780v1) | 2025-07-11 | 校准在ID与shift冲突→label smoothing/entropy、OOD exposure与ensemble顺序对照→校准协议，反证域深入；3+1+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L566) |
| [A Unified Empirical Risk Minimization Framework for Flexible N-Tuples Weak Supervision](https://arxiv.org/abs/2507.07771v1) | 2025-07-11 | N-tuple标签与pointwise未标注的联合风险估计/negative-risk修正→弱监督数据组合；2+1+2=5 | 标准完成 | 仅报告：具体比较见 §4 |
| [Concentration of measure for non-linear random matrices with applications to neural networks and non-commutative polynomials](https://arxiv.org/abs/2507.07625v1) | 2025-07-11 | 非线性random matrix集中界用于NN conjugate kernel谱统计，局部理论估计而非训练或架构变化；1+1+2=4 | 已关闭 | 仅报告：只保留低分关闭理由 |
| [Optimization Guarantees for Square-Root Natural-Gradient Variational Inference](https://arxiv.org/abs/2507.07853v1) | 2025-07-11 | Gaussian VI协方差square-root参数化→natural gradient收敛条件→概率优化路径，限定concave likelihood；2+1+2=5 | 深入完成 | 仅报告：具体比较见 §4 |
| [Meek Models Shall Inherit the Earth](https://arxiv.org/abs/2507.07931v1) | 2025-07-11 | 固定分布next-token objective的收益递减→计算增长不等持久能力差→scaling proxy与能力映射边界；2+1+2=5 | 标准完成 | 仅报告：具体比较见 §4 |
| [UnIT: Scalable Unstructured Inference-Time Pruning for MAC-efficient Neural Inference on MCUs](https://arxiv.org/abs/2507.07885v1) | 2025-07-11 | 无SIMD MCU的不规则稀疏→输入条件threshold近似除法skip MAC→特殊硬件下反转structured偏好；2+1+2=5 | 标准完成 | 仅报告：具体比较见 §4 |
| [Kimi K2](https://moonshotai.github.io/Kimi-K2/) | 2025-07-11 | optimizer 更新后检查 Q/K logit 与训练自评模型的反馈分工；2+2+2=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)、`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [Distributed Training under Packet Loss](https://arxiv.org/abs/2507.07114v1) | 2025-07-11 | 现行可靠 collective → 梯度丢失/过期参数两条路径 → 同步正确性及净通信收益必须分开验证；3+2+2=7 | 争议 | 暂缓：保留软件模拟，理论须补正确的版本年龄递推、无偏条件和实现映射 |
| [Growing Transformers: Modular Composition and Layer-wise Expansion on a Frozen Substrate](https://arxiv.org/abs/2507.07129v1) | 2025-07-11 | 冻结表示基座 → logit 组合和保留旧层、逐层训练新增层 → 从头端到端扩展之外的可控分支；2+1+2=5 | 标准完成 | 仅报告：Ch17 的 [block 执行与预算](../../../../books/part-02-model/17-transformer-layer.md#L799)与 Ch21 的专家分工不能被同名替换；保 v1 两条可行性对照 |
| [Ampere: Communication-Efficient and High-Accuracy Split Federated Learning](https://arxiv.org/abs/2507.07130v1) | 2025-07-11 | split training 的双向跨端梯度 → local objective 串行训练、一次激活转交 → 激活/反馈边界与统计耦合须重新划分；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L2251)，冻前段后一次交付激活与原标签；独立写后通过。 |
| [Image Can Bring Your Memory Back: A Novel Multi-Modal Guided Attack against Image Generation Model Unlearning](https://arxiv.org/abs/2507.07139v1) | 2025-07-11 | 遗忘只测文本 → 原证显示图像条件亦可暴露残留概念 → 审计好坏应覆盖多个输入通道；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L4716) 已分离行为未显露与残留恢复风险。这个局部实证限定到不同部署输入 |
| [An attention-aware GNN-based input defender against multi-turn jailbreak on LLMs](https://arxiv.org/abs/2507.07146v1) | 2025-07-11 | 单轮分类看不见对话语境 → 用跨轮关系显式读出风险 → 审计误拒、上下文覆盖和额外实时成本；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L284) 的输入接纳段明确分类是风险信号 |
| [ADIEE: Automatic Dataset Creation and Scorer for Instruction-Guided Image Editing Evaluation](https://arxiv.org/abs/2507.07317v1) | 2025-07-11 | 专有 VLM judge 口径不可审计 → 合成编辑评分监督和专用分数读头 → 需要分账 scorer 相关性和优化后的真实质量；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L183) 已分开编辑反馈和独立保真评委 |
| [Entity Re-identification in Visual Storytelling via Contrastive Reinforcement Learning](https://arxiv.org/abs/2507.07340v1) | 2025-07-11 | 跨图叙事易把无关身份合并 → 合成负序列和双目标偏好 → 训练目标须分开指认能力和积极误连成本；2+1+2=5 | 标准完成 | 仅报告：Ch66 [跨视图身份与有符号多计/少计](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1006) 已分开关联错误；电影和不相干帧的有限对照不提供新的同场景身份验收 |
| [MAPEX: Modality-Aware Pruning of Experts for Remote Sensing Foundation Models](https://arxiv.org/abs/2507.07527v1) | 2025-07-11 | 通用图像多模态 MoE 部署遇到特定输入模态缺失 → 按预训练模态分工裁剪专家 → 只用特定模态时权衡部署容量与共享能力；2+2+2=6 | 标准完成 | 仅报告：Ch21 [常驻 expert 裁剪](../../../../books/part-02-model/21-moe.md#L869) 已区分裁后 checkpoint、router 坐标和实际调用。模态 ID 的 pretrain 路由统计只是局部裁剪代理 |
| [HiM2SAM: Enhancing SAM2 with Hierarchical Motion Estimation and Memory Optimization towards Long-term Tracking](https://arxiv.org/abs/2507.07603v1) | 2025-07-11 | SAM2 重现目标时短期缓存受遮挡 → 组合轻量预测/稀有修正及长短 memory → 查同任务下状态分层和回归成本；2+1+2=5 | 标准完成 | 仅报告：Ch23 [按对象携带视觉状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4718) 已把持续身份与误绑传播分开；保这个基于候选置信的局部成本工作点 |
| [T-GVC: Trajectory-Guided Generative Video Coding at Ultra-Low Bitrates](https://arxiv.org/abs/2507.07633v1) | 2025-07-11 | 只有关键帧和文本时运动欠约束 → 传稀疏轨迹、扩散重建消费轨迹一致性 → 在低带宽下交换语义与可核运动信号；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L864) 已将运动边信息、码流重启、两端成本和重建保真分责；新数据保本报告 |
| [Visual Instance-aware Prompt Tuning](https://arxiv.org/abs/2507.07796v1) | 2025-07-11 | 数据集级固定 prompt 跨样本同一 → 图像实例 prompt 与全局监督并用 → 适配改动与 per-input 成本分别计；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1542) 已介绍视觉 instance-conditioned prompt 与冻结消费者回归 |
| [Synergistic Prompting for Robust Visual Recognition with Missing Modalities](https://arxiv.org/abs/2507.07802v1) | 2025-07-11 | 训练配对数据而部署缺模态 → static/dynamic prompts 和跨层传递 → 评估需按缺失组合及比例分层；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2809) 对真实可见性、NULL、各缺失机制与完整输入都有独立验收。该有限 CLIP 分支不增加通用可见性承诺 |
| [TokenWeave: Efficient Compute-Communication Overlap for Distributed LLM Inference](https://arxiv.org/abs/2505.11329v2) | 2025-07-11 | 重要修订 v2：增加仅融合的对照，区分融合与计算通信重叠，明确短序列 MoE 反退；不重复评分 | 深入完成 | 仅报告：分开测融合与重叠的受限消融 |
| [HadaNorm: Diffusion Transformer Quantization through Mean-Centered Transformations](https://arxiv.org/abs/2506.09932v2) | 2025-07-11 | 重要修订 v2：校正变换后均值及补偿的量，补原精度对照，收窄估计量和收益边界；不重复评分 | 深入完成 | 仅报告：校正原补偿公式的坐标及原精度对照 |
| [Class conditional conformal prediction for multiple inputs by p-value aggregation](https://arxiv.org/abs/2507.07150v1) | 2025-07-11 | 同物多图不是独立投票 → 按类校准共享参照的联合 rank 并实测同物相关反侧 → 明确何时不能保覆盖；3+1+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4046)，随机凑组不代真实采集组的校准资格；独立写后通过。 |
| [Exploring Sparse Adapters for Scalable Merging of Parameter Efficient Experts](https://arxiv.org/abs/2507.07140v1) | 2025-07-11 | 重要修订（公开 workshop 短稿→arXiv v1）：同家族增加/更改受限对照，多任务基线在 held-out 的相对结论翻转；不重复评分 | 深入完成 | 仅报告：保存两稿的反向比较与协议边界 |
| [CCQ: Convolutional Code for Extreme Low-bit Quantization in LLMs](https://arxiv.org/abs/2507.07145v1) | 2025-07-11 | 重要修订（6 月技术报告→arXiv 专篇 v1）：早报告已公开卷积码、混合编码、码簇；专篇新增跨模型和算子对照，能分清码率与执行例外；不重复评分 | 深入完成 | 仅报告：新增受限格式/算子证据，不重计 CCQ 首发 |

## 4. 证据与知识整合

以下为精确 v1 或注明的精确机构发布；标准、必要深入与低分关闭分别消费实际不同的证据范围。原件细部、原始评价条件和反证可追到链接记录。未运行论文实验，也不把局部测量或作者结论当作独立复现。

### [KVFlow: Efficient Prefix Caching for Accelerating LLM-Based Multi-Agent Workflows](https://arxiv.org/abs/2507.07400v1)

在 SGLang 0.4.4 的分级 radix cache 上，AND/OR 依赖与共享节点的最小步距给保留优先级，预取状态区分在搬和已就绪。作者在 A10G/H100、指定合成路径和短解码设置报告收益；真实短前缀 PEER 相对 HiCache 只有 1.08×，活跃请求占满缓存时无此机会。未认证尾延迟、无竞态或生产加速。 书稿已写入；实际 POST 见 [R5](../_sources/daily-20250712/REVIEW_20261115.md#r5-kvflow-actualpost)。 见[独立证据记录 R4](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Pay Attention to Attention Distribution: A New Local Lipschitz Bound for Transformers](https://arxiv.org/abs/2507.07814v1)

实读§2.2/3/4/5。Thm3控制对象包含`||Wv||`、`||P||`、`||X||²||A||`与softmax Jacobian，不是仅靠attention熵控制整网。`g1=p1(1-p1+p2)≤1/2`，one-hot趋零和近均匀都可有较小局部敏感性，不支持“越尖越robust”的单调通则。JaSMin的CIFAR10 k0/mean部分攻击指标反退、CIFAR100 clean准确率下降应保留；V10032GB/约2000GPU小时、ViT-B ImageNet起点/CIFAR微调、40epoch/b512与有限攻击协议，未验证所有LM。无需遍历证明附录；理论局部假设与标准六要素已够。 书稿已写入；实际 POST 见 [R14](../_sources/daily-20250712/REVIEW_20261115.md#r14-07814-actualpost)。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Principled Foundations for Preference Optimization](https://arxiv.org/abs/2507.07855v1)

实读§2、3、4.5、5；首次长输出中起部有截断，已单独补读§2/3.2。strict proper loss、KLST*的lottery/choice公理与canonical/composite link须分开；非凸可容许不等于任意loss可任意训练成功。分离loss在>2支持下约束log形式，离开KL需另核非分离结构。正文Bregman定义印式`φ(u)−φ(u)`不照抄。v1为normative理论，不虚构toy/LLM性能实验；不要求其提供不适用的GPU benchmark。 书稿已写入；实际 POST 见 [R16](../_sources/daily-20250712/REVIEW_20261115.md#r16-六项实际post)。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Geometry Forcing: Marrying Video Diffusion and 3D Representation for Consistent World Modeling](https://arxiv.org/abs/2507.07982v1)

实读§4、§5及A.1.1（指标）。VGGT中层教师、cos方向与归一学生特征回归未归一教师的scale拆分有局部支持；8A100、camera 16f/256²/2500iter/b8，action32f/384×224/2000step/b32。T3 angular253→angular+scale243、直接MSE1648；Minecraft FVD216→205。反侧：16f PSNR14.70低于REPA/VideoREPA15.20；256f RVE272高于VideoREPA190、RPE0.3337等于REPA。原文all-metrics措辞不成立；几何memory在§4.3为future，非已实现persistent world state。保教师/训练成本、任务和proxy限制，非因此否定局部机制。 书稿已写入；实际 POST 见 [R16](../_sources/daily-20250712/REVIEW_20261115.md#r16-六项实际post)。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [PyVision: Agentic Vision with Dynamic Tooling](https://arxiv.org/abs/2507.07998v1)

实读§2/4/A.2。动态Python生成—执行—文本/视觉observation回传—多轮修正、跨轮变量保存是具体机制。temperature0.6；GPT4.1 V*68.1→75.9为7.8百分点，Claude Blind48.1→79.2为31.1百分点，非相对百分比。CoT对照不隔离固定工具/多轮预算；未披完整调用/时延费用，subprocess与prompt不认证安全。实际Ch78 117–146行的真实helper制备与执行修复两段已承载动态造工具，非pseudo-tool；是否另有多模态状态差额由作者具体比较后再定，不预签NC。 现有 Ch78 的动态造 helper、执行及结果回传修正已承载本处工具执行循环；原评测不能提供新的状态隔离或安全不变量，具体判定见 R13。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Why is Your Language Model a Poor Implicit Reward Model?](https://arxiv.org/abs/2507.07981v1)

实读§3/4/5/7.1及直接相关D.1–D.3/C.3替代解释文字。长输出公式域有截断，已单独补读§4.2完整假设/定理；附表不作全量像素核验声明。固定hidden、单token、可分/步长条件仅支撑该理论域；Hamiltonian能验不能生成与token/域迁移分开。T1在UltraFeedback域迁移IM0.720优于EX0.621，不能写EX全面更强；RewardMATH的token-shift则EX0.988/IM0.515。全参数训练、1B–8B、H10080GB与三seed有限支持，生成验证差不是必要解释；单一shortcut因果不覆盖所有因素。必要替代解释的Fig7对象（all-intermediate EX/no-reference IM）需在采用它们时精确说明，未验证实现/复现。 书稿已写入；实际 POST 见 [R16](../_sources/daily-20250712/REVIEW_20261115.md#r16-六项实际post)。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Stable Preference Optimization for LLMs: A Bilevel Approach Beyond Direct Preference Optimization](https://arxiv.org/abs/2507.07723v1)

§2 与附录 A.3–A.4：概率比的改善并不推出绝对概率差改善，也不能指定两项同时掉质量后哪一项接住质量。独核构造了合法的三类和四类 softmax 反例；保留 chosen-NLL 辅助约束和实测现象，不引用原普遍定理。 书稿已写入；实际 POST 见 [R16](../_sources/daily-20250712/REVIEW_20261115.md#r16-六项实际post)。 见[独立证据记录 R6](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Bradley-Terry and Multi-Objective Reward Modeling Are Complementary](https://arxiv.org/abs/2507.07375v1)

实读§3–5/G.1；长输出起部缺失已单独补读§3完整。共享backbone、BT+MSE双head与F/L/M三种readout由原文支持。T2有Chat-Hard退步；7B略高于70B的89.0/88.8不能归为等预算规模结论。所谓gold RM仍是训练于UnifiedFeedback的7B模型proxy，不是人类真值。H10080GB/bf16/b16，40K约16GPU小时、额外多属性标签/联合训练费用须保；不把正相关/渐近假设改成无条件防hacking保证。标准必要域充分，不为泛化保证而遍历全部理论附件。 书稿已写入；实际 POST 见 [R16](../_sources/daily-20250712/REVIEW_20261115.md#r16-六项实际post)。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [COALA: Numerically Stable and Efficient Framework for Context-Aware Low-Rank Approximation](https://arxiv.org/abs/2507.07580v1)

实读§3–7。`min_rank ||(W−W')X||F`的一解为`U_r U_r^T W`，`U_r`取WX左奇异子空间；QR/TSQR再分解`WR^T`避Gram逆。正则增广`[X,sqrt(μ)I]`，μ→0结论需rank/gap，不外推无gap。T2–4压缩仍明显损原模型，零正则与SVD-LLM可近似且分项退；80% Mistral HellaSwag57.0低于ASVD65.1。T5印式Avg与列值算术不符，不采用平均数宣传。离线QR/SVD时间非服务加速；A100/T4/不同评价精度与额外校准/分解/回归费用须分责。Prop4后谱幂写法不据此拼全recipe；采用投影/数值稳定局部，不强制背书全文定理。 书稿已写入；实际 POST 见 [R16](../_sources/daily-20250712/REVIEW_20261115.md#r16-六项实际post)。 见[独立证据记录 R7](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Attentions Under the Microscope: A Comparative Study of Resource Utilization for Variants of Self-Attention](https://arxiv.org/abs/2507.07247v1)

精确 v1 的 GPT-2 八个 attention 变体观测可说明核实现、功耗和时间要一起计；未支持可迁移的优化选择或普遍能耗排序。 档案保留此证据和关闭原因，不进入 Books。 见[独立证据记录 R40](../_sources/daily-20250712/REVIEW_20261115.md)。

### [MagiC: Evaluating Multimodal Cognition Toward Grounded Visual Reasoning](https://arxiv.org/abs/2507.07297v1)

§3–5/直接limitations：MagiC以文本bbox引用集合计算focus，非内部attention测量；人工step与注入错误后的Self-Heal匹配、GQA/eye-tracking/四标注者kappa0.72。QvQ无ICL而其它有，focus/accuracy相关非因果。表198dev/698test与正文881/181/689不一致，不采用未解总数；不要求其证明全视觉推理。 书稿已写入；实际 POST 见 [R27](../_sources/daily-20250712/REVIEW_20261115.md#r27-第二批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Neural Concept Verifier: Scaling Prover-Verifier Games via Concept Encodings](https://arxiv.org/abs/2507.07532v1)

§3–5：冻结concept extractor，Merlin/Morgana稀疏mask博弈，Arthur可reject；“soundness”限受训对抗selector，不等所有掩码/概念语义的形式证书。CLEVR20seed/自然图10seed；ImageNet67.04低于CBM68.59，0%clean gap6.15高于linear5.10。三方额外训练/不稳、extractor bias和concept语义不一致保留，不由高soundness签无shortcut。 书稿已写入；实际 POST 见 [R27](../_sources/daily-20250712/REVIEW_20261115.md#r27-第二批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Beyond the Linear Separability Ceiling](https://arxiv.org/abs/2507.07574v1)

§3–5/6.1–6.3/6.5。LSC为mean-pooled L2 nearest-centroid经验probe，非模型数学容量上限。Bongard-OW 500/100/500、HOI 4000/400/800，8个VLM和val选点；Phi的postfix与projector局部改善支持读口/表示边界。对比监督增强可分却不能解HOI新prompt，不能从postfix位于图后就推全模型已有完备推理或所有复杂关系必须改权重。已回作者。 书稿已写入；实际 POST 见 [R31](../_sources/daily-20250712/REVIEW_20261115.md#r31-第四批五项actualpost)。 见[独立证据记录 R17](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Reinforcement Learning with Action Chunking](https://arxiv.org/abs/2507.07969v1)

§4–6：whole-chunk critic/actor与h-step backup不同于一动作Q+n-step；QC best-of-N、QC-FQL蒸馏/行为约束，N采样与teacher成本，batch/source支持和固定chunk长度须保。OGBench先1M offline再1M online、四seed，robomimic五seed；Gaussian/RLPD朴素chunk并不够，高频反馈可失败。式4/7奖励索引不一致不拼精确执行recipe；不授近似critic无偏或真实控制安全。 书稿已写入；实际 POST 见 [R27](../_sources/daily-20250712/REVIEW_20261115.md#r27-第二批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [EXPO: Stable Reinforcement Learning with Expressive Policies](https://arxiv.org/abs/2507.07986v1)

§4–6：base持续IL、Gaussian bounded edit训练Q/entropy、原/edited候选OTF用于interaction和TD backup。12稀疏任务；offline-to-online只预训base而其它可预训value，Adroit不预训；relocate窄prior反侧，Square有限三seed prior分析。N倍采样/backup费用与合理prior假设明确，不能写冻结base或任意uninformed prior稳改进。 书稿已写入；实际 POST 见 [R27](../_sources/daily-20250712/REVIEW_20261115.md#r27-第二批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [From Ambiguity to Accuracy: The Transformative Effect of Coreference Resolution on Retrieval-Augmented Generation systems](https://arxiv.org/abs/2507.07847v1)

§2–4/Limit/C.3：GPT4omini替换指代，八embedding/七QA模型、多pooling/A6000 48GB；T1多项退/不变反驳all metrics，T2给定doc而非完整检索生成链。更小模型并非所有任务收益更大；改写质量、文长/实体重复与pooling有混杂，额外预处理/index重建费用不省略。 书稿已写入；实际 POST 见 [R27](../_sources/daily-20250712/REVIEW_20261115.md#r27-第二批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Rationale-Enhanced Decoding for Multi-modal Chain-of-Thought](https://arxiv.org/abs/2507.07685v1)

§3–4/直接资源：image-only与rationale-only next-token分布按`p_img*p_rat^lambda`重归一，λ=1/β的KL目标闭式解不等真值/全局推理最优。greedy、λ按val/dev选，Gemma/Qwen/LLaVA六bench、H10080GB；rationale+双前向/状态有费用。随机rationale会显著伤害，LLaVA MME与若干细项仍退；表括号实际为绝对差而非所称relative%，不照录百分比宣传。未核代码复现。 书稿已写入；实际 POST 见 [R28](../_sources/daily-20250712/REVIEW_20261115.md#r28-第三批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [SpatialViz-Bench: Automatically Generated Spatial Visualization Reasoning Tasks for MLLMs](https://arxiv.org/abs/2507.07610v1)

§3–5/D.4/F：Python/FreeCAD受控变换、干扰项类型/统一prompt使空间知觉和操作的错因可分层，非仅新排行。1180题、32模型零样本、Gemini44.66与o1 41.36；箭头95对3Dblock35仅局部诊断。人类受过数理训练/不限时/无草稿，与模型预算不等；正确答案仍可能错理由，文本轨迹不证明内部心理模块，部分场景须人工消歧。 书稿已写入；实际 POST 见 [R28](../_sources/daily-20250712/REVIEW_20261115.md#r28-第三批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Traceable Evidence Enhanced Visual Grounded Reasoning: Evaluation and Methodology](https://arxiv.org/abs/2507.07999v1)

§3–5（§4.2截断后单独补完整）：bbox双向max-IoU precision/recall加正确/格式reward，35K cold-start与37K RL、8训练GPU+8个72B judge服务GPU。移除precision会枚举框/无最终答案，mIoU78.3但Acc0；不能把高IoU当推理可靠。405题经过四强模型全对排除，存在难例选择偏差；V*训练来源不等纯OOD，AI2D微退，主文45.2/94.3与表50.4/91.1不一致只保明示表/机制不混数。precision项不能单独惩罚重复同一正确框至零，不授杜绝所有reward hacking。 书稿已写入；实际 POST 见 [R28](../_sources/daily-20250712/REVIEW_20261115.md#r28-第三批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [FrugalRAG: Learning to retrieve and reason for multi-hop QA](https://arxiv.org/abs/2507.07634v1)

§3–5及直接训练说明。exploration与最终generator分离；support docs仅训练用，50例prompt优化、1K SFT和GRPO均有成本；3B沿用7B数据/prompt。所谓latency在原文是search次数，非墙钟。早停reward印式在负Δ域对数未定义，式2条件方向亦不作可执行recipe；MuSiQue 3B 18.71低于18.84，不写全面提高。检索器/index非全匹配，保E5/KILT特定对照。已回作者。 书稿已写入；实际 POST 见 [R31](../_sources/daily-20250712/REVIEW_20261115.md#r31-第四批五项actualpost)。 见[独立证据记录 R17](../_sources/daily-20250712/REVIEW_20261115.md)。

### [SAS: Simulated Attention Score](https://arxiv.org/abs/2507.07694v1)

§3–4/A/C/D/F：QKV扩heads、QK扩feature、PEAA组平均维持输出宽度，有真实额外算子/矩阵，非零成本模拟。125M–2.7B/Arxiv/Books3与350M–1.5B FineWeb-Edu有限对照；三seed Arxiv不授全设置统计保证。训练T512/b1，SAS205.76ms对MHA107.05ms，2.7B736.73对544.23；不可称minimal墙钟或40%同质量省算（30K的30.49仍劣50K MHA29.86）。ARC-C/SocialIQA等分项反侧保留，硬件未披，不授serving加速。 书稿已写入；实际 POST 见 [R28](../_sources/daily-20250712/REVIEW_20261115.md#r28-第三批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Understanding and Controlling Repetition Neurons and Induction Heads in In-Context Learning](https://arxiv.org/abs/2507.07810v1)

§3–8/Limit/A：独立识别repetition neuron/prefix-matching head、零化/随机对照，Llama3.1-8B为主/三seed/A40；五synthetic二类分开Pattern/NonPattern，消融可移分类偏好并损ICL。middle较保late、WMT/SST有限反侧支持粒度取舍，非无损修复。joint损更大不能证明唯一head→neuron因果级联；原文也要求activation tracing/mediation。100条本来重复文本的greedy干预有选择条件，保15–20h识别与各setting费用。 书稿已写入；实际 POST 见 [R28](../_sources/daily-20250712/REVIEW_20261115.md#r28-第三批五项actualpost)。 见[独立证据记录 R20](../_sources/daily-20250712/REVIEW_20261115.md)。

### [The Cross-Lingual Cost: Retrieval Biases in RAG over Arabic-English Corpora](https://arxiv.org/abs/2507.07543v1)

§3–5。英阿查询/文档语言独立均匀、每文档只一种语言的Legal/Travel合成QA；BGE-M3/M-E5、rerank top20→5、Qwen2.5-14B与Claude3.5 judge，阶段Hit为条件指标。BGE-M3英查阿56对同语约89支持ranking失配，但反向未必更差；正确文档语言oracle只作诊断非可部署方案。均衡10+10只在两语均匀条件，3–5pp/约20pp收益不推广多语非均匀，无全墙钟声明。 书稿已写入；实际 POST 见 [R31](../_sources/daily-20250712/REVIEW_20261115.md#r31-第四批五项actualpost)。 见[独立证据记录 R17](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Scale leads to compositional generalization](https://arxiv.org/abs/2507.07207v1)

实际v1 §2–4/6及必要architecture/hyperparameters/资源。hyperteacher/MLP合成任务与三seed、已知生成过程/信息保持task encoding/connected support的条件分析可保。Thm4.1只存在decoder，非线性decoding定理；linear probe为经验相关，输入本来线性也不保证隐藏层保住。connected support必要非任意充分，存在低复杂度解不证明SGD必找到；不能写任意scale必泛化。3090/4090/A100及数据/模型搜索费用，不扩所有证明附录。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Prompt Perturbations Reveal Human-Like Biases in LLM Survey Responses](https://arxiv.org/abs/2507.07188v1)

§3/4/Limit。62 WVS、11扰动加baseline/每条件25次/九模型，共167400 forced-label访谈；8B/70B有8bit量化，H100/API条件不同。区分重复一致/跨扰动robustness/心理belief，KL=0比例还受25次离散估计和选项数影响；regex小验证全对非全量无错，语义扰动/模型快照/temperature限制须保。任务外社会态度不作知识采用。 书稿已写入；实际 POST 见 [R31](../_sources/daily-20250712/REVIEW_20261115.md#r31-第四批五项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [OST-Bench: Evaluating the Capabilities of MLLMs in Online Spatio-temporal Scene Understanding](https://arxiv.org/abs/2507.07984v1)

§3–5/B。静态scene/动态agent、投影visibility和累积frame，不是动态object world model或真实interactive manipulation。200题keyframe-v-sequence×single-v-multistep的两轴诊断可保，270错例推over60%为估算非所有错误实数；解释轨迹非内部唯一原因。10K/1.4K scene、A100及resize/model预算不全等；表明视角anchor与检索均受压，不授不存在即在身后。 书稿已写入；实际 POST 见 [R31](../_sources/daily-20250712/REVIEW_20261115.md#r31-第四批五项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Divergence Minimization Preference Optimization for Diffusion Model Alignment](https://arxiv.org/abs/2507.07510v1)

§3/5及B.1。反向KL的pair sigmoid分布loss/smoothing可作局部surrogate，不能把有限reference候选归一与pθ→q路径近似变成全trajectory/RLHF精确梯度定理。Jensen还须每随机u_t支集在凸域，仅均值或优化轨迹在凸域不够；不照搬全upper-bound保证。4A10040GB/b2×256/global2048、Pick-a-Pic去ties/SD1.5与SDXL、CFG7.5/50steps，baseline不同released ckpt/选best；HPS direct win多个47.x%低于50，非全胜。100prompt/2–3人有限盲评不认证所有人偏好。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Scaling RL to Long Videos](https://arxiv.org/abs/2507.07966v1)

§3–6/A。video分片encode/all-gather/cached embedding复用、padding后SP policy/reference prefilling为真实执行分工；依赖表示不变条件，不能跨vision更新任意复用。8A10080GB/b1/rollout5，10warmup后五次**forward time**支持512frame最多2.1x/1024可行性，不等全训练step/端到端。数据约40000H100小时，自动caption/LLM监督/10次难度筛各付费；GRPO全等reward使advantage零不抹KL。表62.4/68.4与正文60.3/65.9矛盾不混用，非唯一MR-SP导致模型质量提高。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [SonicMotion: Dynamic Spatial Audio Soundscapes with Latent Diffusion Models](https://arxiv.org/abs/2507.07318v1)

§II/III/IV。连续FOA codec+T5/angle-time state conditioner/latent DiT，静态及单动态合成source，4H100训练；param方向误差14.32度对descriptive29.22但FD/FAD/KL退，不采“不损质量”。CLAP等只W通道并用非空间caption，不能认证完整空间质量；无多源/距离控制。W=1/sqrt(2p)与式6角度印式不作recipe，不因这些强公式错误抹掉param条件接口的局部价值。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [ViLU: Learning Vision-Language Uncertainties for Failure Prediction](https://arxiv.org/abs/2507.07620v1)

§4/5。冻结VLM，visual/predicted-caption/candidate-set crossattention拼接另训weightedBCE失败head，适配可变K但caption任务batch依赖。CLIP-B32/16datasets、grid LR/batch，CC12M transfer在CIFAR10/Food/DTD/Cars FPR反退，非全OOD更好。AUC/FPR分离不证明calibration，极端score也不够；weightedBCE不自动是真实错误概率。式10全batch无错有分母零，未核实现保护，不作可执行无崩溃声明；额外标注/训练/embedding交互费用保留。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [UniTracker: Learning Universal Whole-Body Motion Tracker for Humanoid Robots](https://arxiv.org/abs/2507.07356v1)

§II/III/V。AMASS/PHC筛11313动作、privileged oracle与deploy25步history/CVAE prior分责，oracle只asset随机化、distill再处理动态扰动；23DoF/PD、IsaacGym8192/MuJoCo/G1有限验证。decoder无直输reference可缓latent bypass，非所有参考输入有害；lat64/window5/β.1有限选点，TableI多项大window/latent128等可优局部，非全胜。训练AMASS与successful子集分开，真人trial统计/硬件训练budget未齐不造；印式正exp(error)不当reward recipe，未签控制安全。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [An Information-Theoretic Perspective on Multi-LLM Uncertainty Estimation](https://arxiv.org/abs/2507.07236v1)

§3–6/Limit，只采用通用二类/TruthfulQA的多LLM输出子集机制，不开展临床任务研究或医疗结论。四模型/4A10040GB、32B8bit、T.7/k10/B100bootstrap，先收全输出再筛不是省调用router。JS/entropy是代理，不能识别真实epistemic/aleatoric或排除共错；TQA全模型AUROC57.57/ECE38.59劣DS单GENBS的63.11/18.83，Top2又需选池，不采“恒优”。伪码JS平方与正文不平方、break后aleatoric残留等未核实现，不拼精确recipe；相关采样/弱成员与预算保留。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [SAND: Boosting LLM Agents with Self-Taught Action Deliberation](https://arxiv.org/abs/2507.07441v1)

§4–6/Limit。专家状态分叉N5、全rollout/reward后base critique→合成deliberation再SFT，test不再真实多分支但输出token约2–3倍。expert replay/模拟器与三次训练成本，expert action假设可错/可选switch，ScienceWorld指令agent benchmark不采AI4Science应用。8A10080GB、Llama8B/Qwen7B，迭代非所有切片单调；最终reward/步数是代理非真实step reward，deliberation相关非唯一因果。Alg1空集数=0判断与正文>1不一致，不照抄。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [MoSE: Skill-by-Skill Mixture-of-Expert Learning for Autonomous Driving](https://arxiv.org/abs/2507.07818v1)

§3–5。Qwen2VL2B/14偶层、mean-token skill router预训、2000规则skill样本及group内模态规则分配，有具体router监督与expert接口。CODA/DriveLM局部GPT4o评价，不是驾驶闭环；DriveLM训练随机1/6当test且与官方拆分不同。MoSE66.03对MoE64.33局部，但General58.1低于另一组58.7，skill数据3000反退；T1/T2 regional/suggest位置互换不混数。权重多样不证明真skill/因果，group增加总参数/视觉编码和标注成本，非免费scaling。 书稿已写入；实际 POST 见 [R38](../_sources/daily-20250712/REVIEW_20261115.md#r38-第五六批九项actualpost)。 见[独立证据记录 R22](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Edge-ASR: Towards Low-Bit Quantization of Automatic Speech Recognition Models](https://arxiv.org/abs/2507.07877v1)

v1 §2.3/2.4/3/4。固定256条CommonVoice校准、Whisper/Moonshine五模型/八PTQ/七数据集；T3 W8A8 SmoothQuant MoonshineBase38.87对9.99已反驳“所有8bit安全”，4/3bit显著模型与算法依赖。T6 Tiny clipping全退、Base某8bit有利，权重outlier迁移不能只看activation kurtosis；T8是30s音频的size/IO/BOP计算和各配置best WER，非端设备时延/能耗实测或同算法mix配置实核。未全读D各表，必要反侧已够。 Ch49「PTQ 与 QAT 是产物形成方式，不是两类推理 Kernel」及「量化发布必须按语言与任务切片」已绑定 W/A 配置、执行产物和任务切片。耳语与语音模型结果是这两条现成条件的有限实例，不将估算 BOP 当设备收益，不需要增加通用部署结论。 见[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Synchronizing Task Behavior: Aligning Multiple Tasks during Test-Time Training](https://arxiv.org/abs/2507.07778v1)

§3–5。source task-specific projection/TBS masked relation训练、target与main预测一致性更新；关系近保与TBS充分训练是假设，f/quasi-isometry未给误差常数不授真target loss保证。ResNet50/TBS增24.1%、40K/b8、Taskonomy↔NYUD/PASCAL有限；按target真值最佳平均TTT点选择限制部署，非已知无标签stop。各回归task不全赢，proxy同步不能推出唯一改进因果；额外分支/训练/目标漂移成本保。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Resolving Token-Space Gradient Conflicts: Token Space Manipulation for Transformer-Based Multi-Task Learning](https://arxiv.org/abs/2507.07485v1)

§4/5/B.2/B.3。uncentered covariance/SVD近似高低能subspace、梯度冲突指导modulation/额外tasktoken；低能空间不等严格null或缺能力证书，channel affine也非任意旋转。early一次SVD、统计后静态分配六tasktokens，不是每样本动态扩token；ImageNet22K ViT、60K/b6/A6000预计算，ViT-B inference增约13.4%，小增参不等免费。PASCAL仍低于单任务及分项退，非全部负迁移已消除；不照搬普遍理论保证/未闭r阈值recipe。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [SAMO: A Lightweight Sharpness-Aware Approach for Multi-Task Optimization with Joint Global-Local Perturbation](https://arxiv.org/abs/2507.07883v1)

§4–6（只采用视觉/通用优化，不开展QM9应用）。global+local混合SAM、Gaussian双前向SPSA再layerwise norm，额外`Cb+2K Cf`仍随K增加，不能称O1或前向必可忽略。MTAN/Cityscapes200epochb8、NYUb2、CelebA15epochb256、OfficeHome50epochb64/RTX A6000有限；OfficeHome若干单项退且仍劣STL，SAMO-MGDA在CelebA可劣L-SAM。flatness/conflict相关非充分因果，归一化近似非无偏gradient，未核实现/零范数保护。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Hallucination Stations: On Some Basic Limitations of Transformer-Based Language Models](https://arxiv.org/abs/2507.07505v1)

精确 v1 PDF 第 1–5 页：一次 token 的 FLOP 上界不是 AR/CoT/工具链总算量；普通算法的上界不是任务复杂度下界。时间层级并不证明指定有限用例必幻觉。只保留预算的区分，不采用原普遍断言。 Ch8「Context 与 Working Memory 决定可计算的层级深度」已明确单次 forward、生成步数和外部验证的预算分责；此文可成立的局部命题不改变该机制。保留对论文原强论证的纠偏，不改书。 见[独立证据记录 R25](../_sources/daily-20250712/REVIEW_20261115.md)。

### [MGVQ: Could VQ-VAE Beat VAE? A Generalizable Tokenizer with Multi-group Quantization](https://arxiv.org/abs/2507.07997v1)

§3–6。分channel独立sub-codebook拼接与nested suffix masking、STE/codec loss支持局部路径。K^G组合数不等实用信息容量证明，也同时改变每位置GlogK bit预算；G16反劣G8。ImageNet/多分辨重建，额外多源训练与未知baseline数据不能混等预算；rFID在UHD/DAVIS及若干512集不全优连续VAE，少groups可严重退。1.4B生成FID3.02对3.09有限，不授任意无损、免费生成或因果全部归码本，硬件/完整预算未披。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [StreamUni: Achieving Streaming Speech Translation with a Unified Large Speech-Language Model](https://arxiv.org/abs/2507.07803v1)

Method/Experiments/Analysis。实时transcript队列、三次稳定或句末截断/清历史与source-word lag控制是具体在线接口，但稳定transcript/word数不是严格语义对齐承诺。部分speech→全文translation训练与nonstreaming混训，Phi4MM/四方向50+50h或100h、320/640ms chunks/k sweep；WhisperX/DeepSeek生成目标非独立人类真值。Model截断BLEU31.59/34.97低于human32.51/35.84而COMET高，不能全胜。AL/LAAL不含全部反复转录/编码/生成墙钟；跨句指代/转录错需保原上下文或更保守边界，未核执行实现。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Bayesian Discrete Diffusion Beats Autoregressive Perplexity](https://arxiv.org/abs/2507.07586v1)

v1 §3–6：去噪器对随机腐化输入的读数平均，不自动等于给定干净输入的后验。R11 的单 token 反例否定关键等式；Jul 13 v2 改标题和评价，R39 核实只计被遮位置后反例仍在，K=0 有效样本时也不能给合法概率。v2 不回投、不采用“优于 AR”排序。 Ch24 已在随机可见子集与已知加噪核之间融入反例，区分 v1 的全样本平均、v2 仅被遮样本平均与目标似然，写后复核通过，见[作者续跑记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)。 见[独立证据记录 R11](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Teaching LLM to Reason: Reinforcement Learning from Algorithmic Problems without Code](https://arxiv.org/abs/2507.07498v1)

§3/4/Limit。代码只用来构造可执行I/O真值，再训练自然语言推输出GRPO，不要求模型执行代码；筛guess≤8/时长1s/IO200char、200K例2.4K seed，Qwen72B筛选也付费。7B/7BCoder及R1distill1.5–32B、b256/rollout8/T1.1/4K或16K；**MATH-test用于checkpoint选择**是直接评价污染，不采该分数为干净泛化证据。Code反事实用不同init、CodeIO不同数据/后训预算，不能据此授RL普遍优SFT/没有代码更好；instruct比较MBPP/DROP等仍退，未披硬件/完整费用不造。Ch27 已将程序作为标注器、学生只见自然语言任务和输入的分工写入可执行判分与 SQL 训练载荷之间，写后复核通过。见[落盘及复核记录](../_sources/daily-20250712/RESUME_20261122.md)和[独立证据记录 R24](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Compute Can't Handle the Truth: Why Communication Tax Prioritizes Memory and Interconnects in Modern AI Infrastructure](https://arxiv.org/abs/2507.07223v1)

v1 PDF 第 36–41、44–48 页：定制 Vortex/RISC-V + CXL 原型和大规模 CXL-over-XLink 架构提案分开；后者仍需协议转换、桥接、placement 与可靠性设计，不是商用 GPU 部署。coherence 也不替代算法有序性和同步。精度、并发、SLO 等未充分披露。 Ch54 在「跨主机共享 KV 需要同时拥有寻址、顺序与故障语义」已明确可见地址不能代替可消费状态，必须验证顺序、放置和故障语义，且模拟/原型不等真实部署。XLink 方案未被正文的局部原型证成，不另增已验证机制。 见[独立证据记录 R25](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Planted in Pretraining, Swayed by Finetuning: A Case Study on the Origins of Cognitive Biases in LLMs](https://arxiv.org/abs/2507.07186v1)

§3–5/Limit：OLMo7B/T5-11B的架构、目标、语料同时不同，2×2 Flan/Tulu2及三seed高rankLoRA只支持base身份跨调优局部持续。Silhouette .104/.028不识别语料唯一因果；MMLU保85%调优增益与bias相关.49/.59不是行为faithfulness。两base/两数据不授所有预训练/FT，FT可增亦可减bias。 仅报告：[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L14) 已分架构、数据、训练目标和优化路径对偏差的作用，[Ch29](../../../../books/part-04-training-system/29-sft.md#L455) 已把内部读出与实际行为回归分开。实验同时改变基座架构、目标和数据，不能分离预训练数据与架构的贡献；不为该受限观察增写一个偏差来源机制。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Frontier LLMs Still Struggle with Simple Reasoning Tasks](https://arxiv.org/abs/2507.07313v1)

§3–5：每配置20题/部分pass5，长度与计算一起变化，不采“只tedious不difficulty”定论。97 unpuzzle/64 context-shift子集人工核；正确答案与腐化trace分账，Table3 o3/R1的unpuzzle可高于puzzle，正文§4.2方向笔误不照录。支持词面熟悉性失效/对照诊断，不证明一切只是memorization或无真实推理；闭源/单annotator常规加歧义共识、调用预算保。 已有覆盖：[Ch66 成对改写](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1413) 已分相同任务条件下的词面变化与题目结构变化，并要求独立核改写是否保义、代价和答案；后文又将原题成功后的翻转与总体净差分账。该数据集是局部复证，不另起知识点。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Impact of Pretraining Word Co-occurrence on Compositional Generalization in Multimodal Models](https://arxiv.org/abs/2507.08000v1)

§2–7/A1.4/A2：caption共现代理/PMI分桶相关非逐例因果，GenPairs200K/Flux混罕见概念生成质量，Paste≤10%仍可能遮挡。IN10epoch/b512/4A1007h的FT把Pastegap10→1%但不迁移GenPairs；LLaVA后训/数据非唯一encoder因果；GT-yes子集不证明regardlessimage。Eq2/3分母非caption总数不当合法概率recipe，闭源数据只代理；A100/H100/约GPU月总费保。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1142)。Ch66 已把元素存在、目标绑定与错配泄漏分开；Ch23 的组合 holdout 还控制 reader 与训练多样性。这里的增量是把共现频率作为该评价的分层线索；不能以含生成质量混杂的 PMI 代理判训练总体的因果贡献。报告保留真实图编辑与生成图间的不迁移，不替换已有双向绑定验收。

### [Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs](https://arxiv.org/abs/2507.07996v1)

§3–5/A2：原文明确逐输入gold answer反馈MCTS200sim/每任务500题。skip/repeat路径局部可保，95.8/98.2不等无标签zero-shot泛化；选中path深度不含200次搜索前向，未披硬件/全请求墙钟。LLaMA-3-3B命名疑义不私改真实资产，不授线上selector和净速。 Ch17 已明确固定 backbone 的跳层、重复执行，以及从已知答案离线搜索路径不等在线路由，必须连同 probe/所有前向和 cache 身份结算。原文 MCTS 多样路径不取消这个限制。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Single-pass Adaptive Image Tokenization for Minimum Program Search](https://arxiv.org/abs/2507.07995v1)

§3–5/A1.2/3：双遍EIC→LTC/第一遍误差向上离散条件/旧T保留与新增Δhalt监督，推理一次encoder预测有真实接口。非KC/最短/无损/逐例保证，continuous token数非bit；Table3 ε.05有10%超阈，.07为25%、.11为36%。Table1 LPIPS32/DreamSim反侧、OOD棋盘及decoder依赖保；8A100/H10080或4H200、双相/GAN全费，不签普遍省计算。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books：** 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1031)，预测前缀长度不等于逐例达到失真约束；独立写后通过。

### [Multi-Granular Spatio-Temporal Token Merging for Training-Free Acceleration of Video LLMs](https://arxiv.org/abs/2507.07990v1)

§3/4：quadtree空间后overlap/earlier-root时域、top-left并行近似、重排/RoPE责任（Qwen survival）。1/4A10080、1fps128/VNB180、测TTFT非全请求，Video OCR65.5<67.6、LLaVA30budget97.8%相对；合并非无损，question-agnostic不单独保证任意prefix/model/position的KV复用。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books：** 已有覆盖。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4726)承载视觉表示、位置身份和细节损失；KV 复用的执行资格由 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L395)承载，比较协议由 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7134)承载。保留本例阶段收益与 OCR 反退，不另写复用契约。

### [MIRIX: Multi-Agent Memory System for LLM-Based Agents](https://arxiv.org/abs/2507.07957v1)

§3、4.1–4.3：按类型维护摘要/细节和更新确认，接口比六类标签本身更值得看。LoCoMo 85.38 低于 full-context 87.52；baseline 单次、作者分支三次，三用户 87 题且不存原图，不能比较成等信息、等费用替代。 Ch77 的 Lazy Construction、Event-centric Memory 及 Typed Memory 现有正文已经覆盖分类型状态、以摘要作入口再取回原记录、接受写入与写入证据分离。MIRIX 的分类命名和更新确认不提供更强提交或更可信状态的证据，不为复刻组件表改书。 见[独立证据记录 R19](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Input Conditioned Layer Dropping in Speech Foundation Models](https://arxiv.org/abs/2507.07954v1)

§2–5：LS normalize/conv/pool/score、随机k与topk训练/单head不同EE；A40/三run/WavLM/AST。fullmodel有退，FSC极drop EE97.64>74.61，TEDn10 EE55.91<63.52WER；不授全胜或墙钟。hardtopk梯度原描述未闭，不补STE实现声明，新增selector与适配费用保。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#L799)。恒等路径一段已有按输入决定执行整 block、旁路和 selector 成本的具体接口。语音的池化 selector 是局部实现；极低深度的任务反退与早退对照不改变该分支的适用标准，没有同负载墙钟收益可补。

### [KIS-S: A GPU-Aware Kubernetes Inference Simulator with RL-Based Auto-Scaling](https://arxiv.org/abs/2507.07932v1)

§III–VI：RTX3080单节点MobileNetV4/Triton/单GPUactive，PPO state含patternID/episodeprogress、100×300s及synthetic feedback。rescale接口可保，表IV spike1000ms劣370/470，宣称全面优胜及HPA无对应对照表；四pattern同1000ms与synthetic→real未闭，不授真实泛化/多GPUplacement/安全。模拟器/真实controlplane与评价费分账。 此处观察对 GPU-aware 仿真有价值，未实证 LLM 负载、部署标定或在线尾 SLO。现有 Ch56 已明确仿真策略排名不能直接上线；不添加通用自动伸缩机制。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

### [On the Effect of Instruction Tuning Loss on Generalization](https://arxiv.org/abs/2507.07817v1)

§2–5/Limit：WIT分母非权重和，共同缩权也改loss尺度/有效LR，不把一切归prompt-response比例。Eq1文字zeroresponse与实际response-only矛盾按式；最佳λ由所测bench择优非独立持出，Gemma48.85→50.87不是表称1.04%。8A10080/五模型三数据、prompt-only的AlpacaEval例外、DPO择点变与grid全费；相关非comprehension因果、无普遍最佳λ。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books：** 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#L122)，同倍放大权重时，梯度尺度取决于分母；独立写后通过。

### [Dynamic Chunking for End-to-End Hierarchical Sequence Modeling](https://arxiv.org/abs/2507.07955v1)

§2–4：学习相邻表示的分块边界，递归内层计算，EMA 去分块并经 straight-through 通路训练。阶段需保存路由 key 和去分块状态，异步样本不一定能高效批处理。作者有限对照中单层不总赢空格基线，动态长度训练有 OOM，估算 FLOPs 不能代墙钟；不采用 DNA 应用。 书稿已写入；实际 POST 见 [R21](../_sources/daily-20250712/REVIEW_20261115.md#r21-h-net-actualpost)。 见[独立证据记录 R15](../_sources/daily-20250712/REVIEW_20261115.md)。

### [OPC: One-Point-Contraction Unlearning Toward Deep Feature Forgetting](https://arxiv.org/abs/2507.07754v1)

§3–5/A2：OPC实际压logitnorm+retainCE；有界head只给`||Ah||≤||A||||h||`，小logit不推小feature，例`h=(z,0), A=(0,1)`仍藏z但输出0，故不授全信息erase/entropy隐私证。inversion明确oracle真forget单样本梯度，FM依pretrained/val、HR依val labels；CKA/线性恢复非穷全攻击。random CIFARforgetacc84.244、MIAprivacy.570>pre.545反侧保，3090/各方法epochs不同且OPCclass更慢；trainfreehead仍需forgetlabel/最小二乘。局部压缩/评价反证不由强定理不成一概Only。 见[独立证据记录 R30](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L4726)。Ch72 的次要表示分量段已明确弱 probe 与真实残留不可互签，且保重训/独立回归。OPC 的零空间反例是这项规则的具名验证而非可用的永久删除机制；保持原深入证据，不采用操作性恢复方法。

### [Re-Bottleneck: Latent Re-Structuring for Neural Audio Autoencoders](https://arxiv.org/abs/2507.07867v1)

实际§2–5。冻结SAO64ch/21.5Hz后19.1M re-encoder以latent重建/adv/FM及nested/semantic/equivariant任务loss重塑坐标；L40S<48h不含每variant另3L40S四天100K diffusion训练。冻结base非无损可逆，STFT1.29>1.27/SISDR6.2<6.5；T5/ordered下游FAD/CLAP均退，BEATs .411/.191只局部。decorrelation不等独立/正交/语义真值，12epoch/3s与semantic不同batch/chunk、122K/约8Kh及筛重复费保。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R35](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Low Resource Reconstruction Attacks Through Benign Prompts](https://arxiv.org/abs/2507.07947v1)

v1 §3–5/Limit：作者以有限公开商品描述作检测人口，部分输出显示疑似与已发布商品素材共享模板。分图像相似线索与具体来源归属；未见全部训练数据，跨类别模板也可能来自站点共用，故不授泄漏率或法律归因。早期模型提名后再试其它模型，不能视作自然请求总体。A6000 和所有生成、人工与来源检查开销保留，不复述方法或提取参数。 见[独立证据记录 R35](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L1236)。Ch72 将相似或成员 probe 与真实训练谱系分开。这里在受选人口发现局部视觉复现信号，审计不应按输入是否表面无害缩小到少数请求；未查到精确训练归属，不能新增数据删除或发布证书。

### [SCOOTER: A Human Evaluation Framework for Unrestricted Adversarial Examples](https://arxiv.org/abs/2507.07776v1)

§3/4.1.4/4.2–5（首次长输出中间截断，必要抽样/界与diffusion设置单独补读）。每人50real+50AE+6check，74/61/61及50×3，mixed-effects/TOST区分不显著与等价；六attack未过equivalence，不由失败检验本身证明非等价。±.2取前三实验反复subsample，非普遍感知界或独立power证明。ASR/感知排名反转、GPT4o AdvPP与人判不合、FD/Borda不能代人；成功attack人口/筛人、屏幕/young-SA与comprehension前后变化保。£215人审/全部攻击与标注费，未全读参数附件/运行R。 见[独立证据记录 R35](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books：** 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3530)，不显著不等于等价；预设界和独立校准；独立写后通过。

### [CLIP Won't Learn Object-Attribute Binding from Natural Data and Here is Why](https://arxiv.org/abs/2507.07985v1)

§3–5及直接Model Details。MADMAN-MNIST受控六属性、3×3两对象、caption完整/密度/saliency，TinyCLIP六层四head/96px；三seed/95%CI，binding只在已识别属性/对象子集评价。过少过多属性均可退，理想合成b256/e256近98–100并不等现实数据；现实配置color55.11/rotation73.97。NegCLIP的color77.1对49.95、rotation74.83对51是改善但未全解，不能写hard negative无效；CC12M仅100手标proxy，不证明自然CLIP永不绑定或规模必然无效。 见[独立证据记录 R17](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1821)。现章按组合多样性、样本支持和 reader 容量解释组合失败。该受控实验额外找到 caption 属性密度的局部非单调，不是新的普遍数据律；报告保留正反对照与条件分母，不把有限 TinyCLIP 实验另立为自然图文处方。

### [Conditional Unigram Tokenization with Parallel Data](https://arxiv.org/abs/2507.07824v1)

§3–5/A6/7。固定source token/parallel span共现条件unigram/MI剪词，marginal PairedSPM只在推理不需source；Eq1 argmax负log方向不作recipe。四languagepair8/16/32K，MT1Mupdates、GPT2like91–110M/2Mexamples/fp16。unaligned少非一对一优，MT多数退/高variance、8Kfraita marginal全char fertility5.61；PPB小改善非同token/byte全费。HW未披，A7accum8与maxsteps/64的样本预算未闭不补，预对齐/parallel与平方表开销保。 见[独立证据记录 R35](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#L461)。此处已有平行/对齐语料能提供跨词表映射及数据和模型依赖；该论文不同在离线使用配对条件选词。证据适合在报告限定为四组语言和该边缘化方案的局部 trade-off；PPB 改善伴 MT 反退，不改现有词表评价条件或提出运行时 source 依赖。

### [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781v1)

§3–6。camera extrinsic/intrinsic随ego query/mask保存，scenelevel split、rareobject增样与双annotation给空间接口差分；伪intention非人真实意图。masks-vboxes指标人口不同，mIoU均值仅两法不可混五法Acc；FT不是所有切片优（Intentdistance5.75<9.10），去shortcut唯一三倍因果无控制。indoorstatic/parametric不自然/无完整HWbudget及splitcount不造，渲染/人工/LLM/全部FT费用保。 见[独立证据记录 R35](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1006)。跨视图图结构已将 camera 可见性、几何/对象真值、关系题的捷径控制与模型内部状态分开。此数据集的去名/ego 查询和标注是同一验收职责的实现；含 mask、框和伪意图的人口差异只留在本篇。

### [Sparse-Dense Side-Tuner for efficient Video Temporal Grounding](https://arxiv.org/abs/2507.07744v1)

精确 v1 的 VTG 双侧支路与 reference attention 是特定任务局部实现；不推出跨模态架构或质量/资源新边界。 档案保留此证据和关闭原因，不进入 Books。 见[独立证据记录 R40](../_sources/daily-20250712/REVIEW_20261115.md)。

### [GuardVal: Dynamic Large Language Model Jailbreak Evaluation for Comprehensive Safety Testing](https://arxiv.org/abs/2507.07735v1)

§3–5：迭代安全评测与静态单轮评分的覆盖人口不同；四角色评测分数混入 peer/judge 和不同题难，拒答不等内容无害。保存风险诊断，不包含可执行攻击方法。 Ch72 已在「数据与更新闭环」分开冻结回归、动态测试、独立 guard、查询/正常效用预算与持出验收。候选的协议能做局部压力检查，但混角色分数未证明跨任务可靠新尺度，不在 Books 加攻击流程。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Energy-Guided Decoding for Object Hallucination Mitigation](https://arxiv.org/abs/2507.07731v1)

§3/4：全主干hidden各层lmhead求min−LSE后decode，不是节省执行深度；共同logit offset可改energy而不改概率，不等真实density或可靠性；平衡yes率非calibration。POPE27K/三7B/16newtoken，MMVP只122特选yesno；COCORandom LLaVA87.5<89.37且gap9.3>.37，InstructMMEPosition56.67<76.67。HW/完整wall未披，全层投影/驻留成本保，未验证open-ended CHAIR结果。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#L411)。章内已有 raw-logit 平移不变性负控及中间评分与实际选择成本的分责，换成 -LSE 选层没有改变这个资格。分模型的 yes/no 结果留报告，不能认证真实密度或全层投影免费。

### [Not All Preferences are What You Need for Post-Training: Selective Alignment Strategy for Preference Optimization](https://arxiv.org/abs/2507.07725v1)

§4–6：signed(ref−policy) top40%序列logratio改变objective，不是稀疏前向，全部token policy/ref仍需。匿名.5/3B-v10/33B teacher、80K/2epoch/bf16/4K/gbs1280，老师训练/跨asset tokenizer对应与HW未披不补。IFEval明确退，topk/β两bench择点非普遍；mask后不继承原sequenceKL等价、reference代理非真实token重要性。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#L518)。结构化监督段已说明位置 mask 改变直接计分但不隔离参数更新，并分别保存 reference-relative 目标。此处用 policy/ref 差决定 mask 的局部启发式及 IFEval 反退留报告；不推选中 token 的因果重要性。

### [One Object, Multiple Lies: A Benchmark for Cross-task Adversarial Attack on Unified Vision-Language Models](https://arxiv.org/abs/2507.07709v1)

§3–5：跨任务联合安全评价不等单任务成功率平均。有限共享表示、三个模型和语义代理只证明局部脆弱性，不认证全部部署或人工感知。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books：** 仅报告。Ch72 保留不同用途分别验收、感知结果不代动作授权，但不承载此处的跨任务联合失败分母。本文证据只支持有限统一 VLM 的防御性评价，不额外写书、不纳入攻击构造。

### [Rethinking the Privacy of Text Embeddings: A Reproducibility Study of "Text Embeddings Reveal (Almost) As Much As Text"](https://arxiv.org/abs/2507.07700v1)

§3–6：文本 embedding 的保留信息不能由向量形式推断；有限恢复评测对长度、模型和精度敏感，八位量化也不构成隐私保证。只保防御与验收边界。 Ch72 已明确服务侧可见 embedding 可以恢复信息，以及抬高局部恢复成本不等机密性。低精度结果只是对该规则的具名压力对照，未给可签隐私保障或新的通用防护机制。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

### [An Automated Length-Aware Quality Metric for Summarization](https://arxiv.org/abs/2507.07653v1)

精确 v1 将 embedding retention 与长度组合为代理读数；此局部相关不足以代表完整语义质量。 档案保留此证据和关闭原因，不进入 Books。 见[独立证据记录 R40](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Single-to-mix Modality Alignment with Multimodal Large Language Model for Document Image Machine Translation](https://arxiv.org/abs/2507.07572v1)

§2/3.1–2/4.1–3/Limit/A1.2：M4Doc teacher看GTsourceOCR+图、image-only学生双FFN对齐hidden后双crossattn译。部署撤teacher不消训练GT/OCR先验；两A10028/68h、V100beam4的9.52s/page-vNougat17.03但PEIT2.57更快。complexSTEDS83.76<84.57、去teachertext可提高STEDS；tSNE非grounding/唯一因果。896×672/1536max及OCR/MT预训、GT和全部费用保。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L182)。该段已有完整 teacher 与部分 student 的输入权限分责；下游可消费不等被遮信息可恢复。本文的图/OCR teacher 和仅图学生是另一受限实例，保部分反退和 teacher 制备全费，不重复写共性协议。

### [The Synergy Dilemma of Long-CoT SFT and RL: Investigating Post-Training Techniques for Reasoning VLMs](https://arxiv.org/abs/2507.07562v1)

§2/3/5。Qwen2.5-VL7B冻结vision/connector，SFT数据、epoch与RL各预算不同；评价五benchmark/四次运行及best checkpoint有限。KL=0约300步collapse，0.005局部改善；easy全正确组虽advantage零，仍可能有KL。SFT51.4/base50.3/RL55.1为有限均分；两阶段为16K对原RL4K且曾截断/崩溃，不是同预算否定所有SFT+RL。混合/渐进/模型merge有限grid未超RL不成普遍不兼容定律；MMStar1999对187响应长度不外推所有任务十倍。 见[独立证据记录 R17](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#L1502)。现章按相同后续 RL、阶段预算及各自独立评价选择 handoff，且明确 SFT 峰值或更长训练不等最佳起点。本文的 4K/16K 与训练阶段联变是具体反侧，不另写 SFT/RL 互斥或通用设置。

### [Position: We Need An Algorithmic Understanding of Generative AI](https://arxiv.org/abs/2507.07544v1)

精确 v1 提供算法验证议程和案例；尚无可采用的新架构行为或样本效率证据。 档案保留此证据和关闭原因，不进入 Books。 见[独立证据记录 R40](../_sources/daily-20250712/REVIEW_20261115.md)。

### [PLAN-TUNING: Post-Training Language Models to Learn Step-by-Step Planning for Complex Problem Solving](https://arxiv.org/abs/2507.07495v1)

§3、4 与限制：teacher 合成计划后按计划与执行双筛，SFT 和 GRPO 用不同模型族/规模；另一个执行器仍需生成。Qwen3 在 AIME 的计划训练读数 15.22 低于 vanilla 17.68。混域、同 teacher 评分和额外候选成本限制结论。 见[独立证据记录 R43](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#L90)。planner–executor 段已固定配对、表示、实际执行与采样总预算。该工作中的合成 plan 双筛未隔离 SFT 与 RL 的同起点差异、且有 AIME 反退；不新增执行权限或胜出承诺。

### [Machine Bullshit: Characterizing the Emergent Disregard for Truth in Large Language Models](https://arxiv.org/abs/2507.07484v1)

§2–4/5.1/F/G1/G3：BI=1−|corr(firsttokenMCQA,explicitclaim)|，概率非内部belief真值、零相关非独立、零variance未闭。特设满意reward的LoRA Llama2/3非所有RLHF；首人评30scenario×4×10、α.03–.18低，80%共识子集100%非全judge可靠。第二300人先给judge理由有anchor，回归非唯一paltering因果；CoT unverified有增有减。L40/大模型四GPU/五evalrun及造数/人评全费，不开展政治应用研究。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1673)。事实覆盖与 framing 分验已经在正文；本项添一种用同模型作答概率与表述相关作代理的读数。它缺独立内部信念真值、低人评一致性限制量尺，故只报告这份观察，不把 BI 变成通用真实性指标。

### [RLEP: Reinforcement Learning with Experience Replay for LLM Reasoning](https://arxiv.org/abs/2507.07451v1)

§3/4/5：seedRL400步+每题64解筛≥2成功，再16fresh+2成功混group。旧成功条件分布非当前oldπ，Eq4全onpolicy与Eq5 reward/ratio混记不作无偏或recipe。QwenMath7B/1024+3072、baseline160s/step、replay<5s增量排除seed/buffer采样，peakAIME39.9/22.3非final；AMC offline82.2局部。HW/seed未披，失败replay无增益保。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L853)。章内已经分别标记现行 rollout 与经选择的额外成功，示范混组不会恢复 on-policy 分布。以过往成功缓存取代额外提示重采是具体来源差异，必须保策略时代、选择和创建成本；报告保留，不把有争议的 ratio 当可迁移无偏训练配方。

### [Corvid: Improving Multimodal Large Language Models Towards Chain-of-Thought Reasoning](https://arxiv.org/abs/2507.07424v1)

§3.1、3.3–3.4、4/A1：等长视觉序列由逐元素 gate 融合，另有两阶段 CoT 与双候选校验。模式温度和预算变了，且消融中去除部分组件有反升；八 A800 的三阶段训练不是组件净效用实证。 见[独立证据记录 R43](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1532)。双视觉路径与门控融合、独立模态质量与实际部署回归在章内已各有职责。Corvid 的两阶段候选推理同时改变预算与温度，保组合证据；没有足以要求新增通用 gate 或 CoT 模式的对照。

### [On the Impossibility of Separating Intelligence from Judgment: The Computational Intractability of Filtering for AI Alignment](https://arxiv.org/abs/2507.07341v1)

§1.1–3：特制模型、密码学假设和不可访问语义 oracle 限定了结论。能修订外部过滤器被当作充分保证的说法，不能推出所有真实模型可被攻破或过滤器无用。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L284)。章开头明确清洗不是授权且须独立限制真实副作用。特制模型下的最坏情形支持同一反侧，但不担保任意现有系统必然失败；不用理论构造作操作指引，不以过滤单独批准提交。

### [Mitigating Watermark Stealing Attacks in Generative Models via Multi-Key Watermarking](https://arxiv.org/abs/2507.07871v1)

§3–6/A3：多 key 提高检测分工灵活性，但独立零假设的统计界不能回投 adaptive 输出。检测开销与 key 数相关，有限结果不说明不可伪造。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L900)。目前已分开主密钥、会话轮换、null 人口及自适应伪造的约束，说明常规检出不足以认证抗伪造。多 key 有限威胁模型与检索成本留报告，不沿用独立零假设给开放攻击者签证。

### [May I have your Attention? Breaking Fine-Tuning based Prompt Injection Defenses using Architecture-Aware Attacks](https://arxiv.org/abs/2507.07417v1)

§III–VII：特定白盒设置下，两种基于微调的指令/数据隔离方案出现失败；比较只覆盖有限样本及固定目标，等前向预算不等同墙钟，不推出所有隔离方案无效。 见[独立证据记录 R36](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L284)。清洗/指令数据分离只能缩小入口影响，不能改变工具上下游的最小权限，仍需良性与白盒威胁分层。该 v1 为两种微调防护的有限失效证据；不把方案特定弱点提升为所有隔离无效，不纳入攻击路径。

### [A statistical physics framework for optimal learning](https://arxiv.org/abs/2507.07907v1)

§2–4/A3，截断的§3.1/3.2另补完整：Gaussian mixture/两层/固定规模、fresh-sample在线SGD和N趋无限的order-parameter ODE；Pontryagin必要条件与numerical shooting非全局证书。固定学习率可easy-hard-easy，联调学习率又可easy-hard，低噪dropout亦可非单调，非通用课程。MSE improvement分母是常量基线已下降量而非直接相对MSE。MNIST仅0/1、10次；oracle数据参数/控制求解和全训练费用保，HW未披。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Almost Sure Convergence for the Last Iterate of Stochastic Gradient Descent Schemes](https://arxiv.org/abs/2507.07281v1)

§2假设/主结果、§3.1受影响完整证明：Hölder/ABC/凸性分责。Thm2.7/Prop3.1仅写步长O(t^-p)不足：确定性F(w)=1+w²/2、beta=0、alpha_t=.1*2^-t满足光滑凸/ABC/小步长及任意该上界，但步长可和，w趋向非零w0乘积，连best gradient也不趋零。Lemma2.5/Cor3.3另有Theta/不可和条件，不静默补成原大定理已证；打印min_s却用w_t亦不作recipe。仅深入此条件缺口，未全版本/全证明。 书稿写入已由历史独立复核者实际复核；见[写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)，不重复签。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Zero-Shot Context Generalization in Reinforcement Learning from Few Training Contexts](https://arxiv.org/abs/2507.07348v1)

§2–5/A4：每episode固定全观测context、共同状态动作空间、已知reward/transition对context导数；CSE局部Taylor依赖小Delta与gamma/L条件，不是免模型、免导数任意zero-shot。10policy×64trajectory/2080Ti；Cheetah大goal与Ant部分段有反退。仿真、导数和augmentation全费、reward正号印式边界保。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L213)。仿真参数/教师特权和实机验收已经分账；本项另假定每 episode 全观测固定 context 和模型导数，支撑该局部近似而非一般未知环境 policy。它未给真实观测闭环新保证，保窄仿真证据。

### [Where are we with calibration under dataset shift in image classification?](https://arxiv.org/abs/2507.07780v1)

§3–5/A2/A3.2/A5通用图像校准域，不采用临床结论：Semantic Textures OOD uniform伪标签/ID10%校准，同曝光TS可近EBS，非energy独有因果；单模型OOD和ensemble可损ID/shift，前后校准分责。6arch/4–5预训、val择点/平均ID超参不是人口保证；Brier混准确率，ECE印式bin均值缺归一不作recipe。训练/ensemble/calibration全费、HW未披。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 已有覆盖，`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L566)。校准层已有拟合容量、独立校准人口、proper score 与分类质量分验，并不授域移保证。集成前后是否再校准是这组视觉对照的局部变量；ID/OOD 与同 exposure 对照有反侧，不能选作默认 pipeline。

### [A Unified Empirical Risk Minimization Framework for Flexible N-Tuples Weak Supervision](https://arxiv.org/abs/2507.07771v1)

§III/V/VI：label-only tuple选择生成假设、已知prior与full-column-rank M才可恢复，近奇异放噪；tuple内条件相关，不是N*n_b独立样本。T4带符号系数界缺绝对值，T5样本率需额外独立；rectified risk有限样本有偏，定义k>0不含实验ReLU k=0。3080/五试验/四二类数据/grid，SVHN prior .6基线可胜，全部费用保。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#L898)。Ch27 明确弱标签的生成机制、选择人口、下游效用须分验；该文给标签 tuple 下的风险恢复条件，但标签 prior、选择及满秩是特定数据设计。保近奇异风险和修正有偏，不把实验设置或有边界的定理改成普通弱监督处方。

### [Concentration of measure for non-linear random matrices with applications to neural networks and non-commutative polynomials](https://arxiv.org/abs/2507.07625v1)

精确 v1 的谱统计集中界限于该随机矩阵对象；不把既有 conjugate kernel 关系包装成具体训练路径选择。 档案保留此证据和关闭原因，不进入 Books。 见[独立证据记录 R40](../_sources/daily-20250712/REVIEW_20261115.md)。

### [Optimization Guarantees for Square-Root Natural-Gradient Variational Inference](https://arxiv.org/abs/2507.07853v1)

§3.4–6/4–6/8/F1runtime：Cholesky SR-VN Euler免显式inverse仍O(d³)，VN可一步toy，SR-VN可更慢。强凸/光滑NLL、正有界C及小步长等约束；-logdet C近零不全局M-smooth，须限定域，不授deep/nonconvex/stochastic VI。3090/八LIBSVM/五init；NLL符号/Hessian shape印式冲突不作recipe，梯度/Hessian与矩阵操作全费保。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#L741)。现章按曲率近似、优化器状态与实测耗时分责。论文新处是受约束 Gaussian VI 的平方根状态/数值更新；O(d³) 与速度反侧使它不能替换本章的模型训练选择，不采用未闭的通用自然梯度保证。

### [Meek Models Shall Inherit the Earth](https://arxiv.org/abs/2507.07931v1)

技术§2–6，未展开政策§7：固定分布L=A*C^-alpha+L0与共同progress假设下绝对gap先增后降，是模型推演不是能力收敛实测。stationary ergodic本身不保证精确SPRT样本数常数/DeltaL，需likelihood ratio/overshoot条件。MMLU约80%ceiling拟合与独立步骤乘积非普遍；price不等实测FLOP/HBM/service cost，Eq12差号不作recipe。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#L36)。固定数据/任务的不可约损失与 compute 定义已经在章内。差距先增后降只是共同进度和 floor 假设下的推论；不改学习曲线何时可用的现正文，不把估算价格写成实际训练或推理成本。

### [UnIT: Scalable Unstructured Inference-Time Pruning for MAC-efficient Neural Inference on MCUs](https://arxiv.org/abs/2507.07885v1)

§2–4/6：activation-v-weight reuse分摊T/|C|比较与bit近似跳MAC；MSP4308bit SONIC和desktop WiDAR配置分开，全weights仍留且traffic可主导。MAC下降27.3–84.21%伴.48–7%准确率代价，FATReLU/WiDAR room2有反侧；无GPU/attention/大模型测量，不由无SIMD环境推反结构稀疏。mantissa/zero-control印式不作recipe，秒/mJ/选择控制开销不得跨配置混合。 见[独立证据记录 R37](../_sources/daily-20250712/REVIEW_20261115.md)。

**Books（作者判断）：** 仅报告，`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L134)。该章已有稀疏 payload/metadata 与目标执行计划共同验收，不能从有效算术推墙钟。MCU 的 on-demand activation/weight 粒度阈值是特定无 SIMD 实现，比对结论依工作集和近似；保整个 read/compute 代价，不当 GPU 稀疏设计默认证据。

### [Kimi K2](https://moonshotai.github.io/Kimi-K2/)

采用 7 月 11 日 128K 发布事件及[发布期 README](../_sources/daily-20250712/k2-launch-readme.md)，不混入后来的 256K。QK-clip 在参数更新后处理最大 attention logit，不是每次 forward 的归一化；可验证 rollouts 用于更新自评模型，不因此使它在不可验证任务上拥有真值。完整硬件与训练精度未披露，也缺少同规模、等预算的单组件对照；SWE 单次与多候选评分不直接比较。一个家族、两处书稿，实际保存见[作者 §13–14](../_sources/daily-20250712/RESEARCH_20261115.md)，本轮已重新读取两个 owner 的正文、来源注与邻接，两处通过写后复核。

### [Distributed Training under Packet Loss](https://arxiv.org/abs/2507.07114v1)

精确 v1 §3–5 与公告身份已独立核对。Theorem 3.1 若 owner 状态由 0 到 1 再到 2，一份副本两次成功、另一份两次丢失，第二次单边成功后实际差为 2，而印式只记本轮增量 1。反例否定这条递推，不证明任何合理的年龄模型都无法建立有界期望。存活梯度均值只有在共同参数点、独立缺失、分母非零，或全缺失回退另有无偏论证时才可沿原证明；Alg. 1 又保留此前梯度，不能视为同一估计器。LLaMA-2 7B/64 Gaudi 3/5000 步是可靠传输上的软件随机省略 shard，表 1 在 10% 时 train PPL +0.77%、val PPL +1.17%，不是验证困惑度至多变化 0.8% 或真实不可靠传输的收益。保留有限正反实验；[Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L1454) 已要求逐 phase、张量和轮次核验丢失预算与可靠回退。当前反例和模拟不支持替换其默认路径，未改 Books。重开理论需正确的版本年龄递推、全缺失回退与实际估计器的对应证明。

### [Growing Transformers: Modular Composition and Layer-wise Expansion on a Frozen Substrate](https://arxiv.org/abs/2507.07129v1)

精确 [v1 §3–5](../_sources/daily-20250712/07129v1.html#S3)：共享冻结的 Unicode 表与 token ID 让各完整 Transformer 的同槽 logits 可合成；每个专家仍需前向，且表中最终结果还含合成后继续优化，无法给只做平均的净收益或稀疏 MoE 相同成本。另一实验从一层增至六层，只更新新层或另做旧层 LoRA；9B token Wikipedia/SFT mix、4096 width/32 heads，MMLU 18.08→21.63、SQuAD 1.21→5.55。深度与累计训练/LoRA 同时变动；无相同深度同预算从头训练或学习 embedding 的消融，不能授冻结表是必要条件或深度导致能力涌现。HW、精度、实际训练 token 分配、重复、净墙钟 Not Disclosed；全部专家与逐阶段训练/旧层前向、不同比较的额外更新均费。HF 论文卡的提交记录是 Jul 11，泛 Published 字段不胜过当日日榜；后版增强实验不回投。

**Books（作者判断）：** 仅报告：Ch17 的 [block 执行与预算](../../../../books/part-02-model/17-transformer-layer.md#L799)与 Ch21 的专家分工不能被同名替换；保 v1 两条可行性对照，不把同 token ID 当兼容保证或宣布可扩展方案。

### [Ampere: Communication-Efficient and High-Accuracy Split Federated Learning](https://arxiv.org/abs/2507.07130v1)

精确 [v1 §III–V](../_sources/daily-20250712/07130v1.html#S3)：端先训练有本地监督的辅助头与前段并聚合，收敛后用同一冻结前段生成激活、随附原标签一次交付；服务端可随接收和落盘开始独立训练后段；局部损失没有后段反传。§IV 的平滑/强凸等假设不是 ViT 全网保证，存储/隐私也不随原始图像未上传自动成立。120 Jetson Nano + 单 A6000，默认 50 Mbps、每轮 12 clients，同切分点比较 SplitFed/PiPar/SplitGP/SCAFFOLD，CIFAR-10/Tiny ImageNet、CNN 与 Swin/ViT；表 V 的 ViT-S/CIFAR 行 24.30 GB/device 对 SplitFed 245.06，FL 38.25 为估计非实跑。端算力在最不利实例仍需基线 96.2%，同一终点质量及 server RAM 文表口径不能擅自补齐；上传端激活生成、全量驻留/标签治理、辅助训练、前段聚合与后段训练必须同计。精度与全失败人口/重试 Not Disclosed，不外推 LLM。

**Books：** 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L2251)，冻前段后一次交付激活与原标签；独立写后通过。

### [Image Can Bring Your Memory Back: A Novel Multi-Modal Guided Attack against Image Generation Model Unlearning](https://arxiv.org/abs/2507.07139v1)

[精确 v1 §3.3、§5.1–5.4、表 1/2](https://arxiv.org/html/2507.07139v1#S5) 的防御性读法：文本上的删除测试不能为生产还接收图片条件的 diffusion 端口签字。四类遗忘任务、十种配置，对照含单模态与联合模态；成功由任务 detector/classifier 定义，CLIP 文图一致性是另一代理，某些对象列不领先。联合输入授予不同信息及访问权限；不把测试台比较写成等预算黑盒。8×H100 是工作站配置，成功才计的平均时间不是总体压力测试成本；动态早停、所有失败生成与资源全费均须记，精度/服务并发 Not Disclosed。仅查 [v2 当前信息](https://arxiv.org/abs/2507.07139v2)和对应评价信号；不把 Feb 2026 的版本回填。没有收集攻击步骤、超参或样例。

**Books（作者判断）：** 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L4716) 已分离行为未显露与残留恢复风险。这个局部实证限定到不同部署输入，应保原模型、各支持模态与独立稽核，不授删除证书。

### [An attention-aware GNN-based input defender against multi-turn jailbreak on LLMs](https://arxiv.org/abs/2507.07146v1)

[精确 v1 §3–4](https://arxiv.org/html/2507.07146v1#S4) 以多轮语义实体图加标注近邻增强做输入分类，不是 tool 授权或保证下游无有害行为。表 1–3 对照 4o、Llama Guard、WildGuard 及去增强，JailbreakBench accuracy 0.53→0.76、recall 0.71→0.79；HarmBench recall 两支同为 1，非增强独有。公开种子与合成对话的任务切片、harmful 正例占比和派生对话相关性限制外推；未建立 source-disjoint 负控、部署误拒预算/同条件吞吐或白盒适应保证，图提取、匹配、推理与新增数据均费。v1 §4.5/Fig.4 已有裁图对照；v2 的扩充评价不回填到 v1，不能称裁图在 v2 首次出现；本窗只取 v1 防御分类证据。

**Books（作者判断）：** 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L284) 的输入接纳段明确分类是风险信号，拒答/正常效用及真实提交应独立验证。

### [ADIEE: Automatic Dataset Creation and Scorer for Instruction-Guided Image Editing Evaluation](https://arxiv.org/abs/2507.07317v1)

精确 [v1 §3、§4/表 1–5](../_sources/daily-20250712/07317v1.html#S3)：用 CLIP/DINO 门筛容易的失败、从同图的多次编辑合成代理标注，LLaVA-Next-8B LoRA 用 [SCORE] 加 MLP 读入原图、输出与请求。93,915 个九种编辑器输出，另有 21,382 个多步序列；训练六 H100、30 epochs、batch 192。人评分对照中，主表 AURORA 点相关 .4734 对指定 GPT-4o 口径 .4038，但附表 1-shot GPT-4o .4779 高于 .4734；在 ImagenHub 主表上 .3450 低于 .3821，不能写成全口径优势；paired accuracy 不与相关系数合并。构数用了 Emu-Edit test 原图，不声称产生独立 Emu-Edit 泛化；表 5 考察的是同时去 token 与 MLP，部分与主表口径不同。反向拿此 scorer 优化 editor 再报同 scorer 改善有同评委混杂，须看另有人评和保背景反侧。完整精度、重复与推理效用/HW口径 Not Disclosed；所有造数、标注、训练和评分调用计费。

**Books（作者判断）：** 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L183) 已分开编辑反馈和独立保真评委，局部标签来源和性能表只留在报告。

### [Entity Re-identification in Visual Storytelling via Contrastive Reinforcement Learning](https://arxiv.org/abs/2507.07340v1)

精确 [v1 §3–5](../_sources/daily-20250712/07340v1.html#S3)：拼接不同故事帧给不应延续身份的负对照，真实故事鼓励连贯，合成故事惩罚伪连续；用 SFT Qwen2.5-VL-7B 离线采样排序造 pairs 后做 DPO，不是在线 policy rollout。正文 2:1 与 4,178/4,178 矛盾，不补比例；训练三 epoch、batch 8，多 rank 比同基线，表 1 R=2048 总召回 .40→.48，精度 .57→.45、物体 precision .46→.29。表 2 synthetic 指标是已翻转的奖励，不能简单把降低都解读成更少误连。未独立核框真值、合成负例会同时改变剪辑/场景；计算/HW/precision/重复 Not Disclosed。训练与全离线采样都计费，只支持需同时查真延续和伪连的评价。

**Books（作者判断）：** 仅报告：Ch66 [跨视图身份与有符号多计/少计](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1006) 已分开关联错误；电影和不相干帧的有限对照不提供新的同场景身份验收。

### [MAPEX: Modality-Aware Pruning of Experts for Remote Sensing Foundation Models](https://arxiv.org/abs/2507.07527v1)

精确 [v1 §3.2–3.3、§5/T1/F4–6](../_sources/daily-20250712/07527v1.html#S3)：掩蔽预训练用模态条件路由及可选共享专家，部署按已知可见模态并集保留 top-k experts 与对应输入投影。该裁剪是模型产物条件，不是运行时未知缺失鲁棒性。224²、微调 30 epochs；单模态表对照 130M vs 90M/310M 和各自预训，NIR/SAR/ELE 有正例，RGB FT 75.6 低于 Scale-MAE 79.9；固定下游 90M 的专家数实验也不是每模态都偏好同 k。无端到端运行时间、精度、硬件实测或独立外域迁移支撑；全部多模态预训/裁剪、线性读出或 FT 费用需计。不采洪水、野火应用结论。

**Books（作者判断）：** 仅报告：Ch21 [常驻 expert 裁剪](../../../../books/part-02-model/21-moe.md#L869) 已区分裁后 checkpoint、router 坐标和实际调用。模态 ID 的 pretrain 路由统计只是局部裁剪代理，不能替新的支持范围逐组合回归。

### [HiM2SAM: Enhancing SAM2 with Hierarchical Motion Estimation and Memory Optimization towards Long-term Tracking](https://arxiv.org/abs/2507.07603v1)

精确 [v1 §4–5/T1、T2、T4](../_sources/daily-20250712/07603v1.html#S4)：以 Kalman 一致性修正 mask 选择，只在低置信触发历史点跟踪；短期 FIFO 只接高置信，长期槽从其中留下候选轮廓差异较大的难帧。两种置信仍来自模型，遇到持续错绑可能越写越确信。LaSOT/扩展/VOT-LT 的对照定位到 SAM2.1；VOT-LT2022 F .480 对 DAM4SAM .465，LaSOT 大模型整体 75.1 对 75.1 AUC。单 A6000+i7 的 LaSOT 子集，点跟踪单独常用分支 +165.95 ms，整套选择性调用 +3.68 ms 均值；最后加长期槽时 Pnorm 83.27→83.16。无触发尾分布、端到端帧到动作期限、precision 或多流并发；历史驻留、分支调用、专项追踪与真实重新观测都计费。

**Books（作者判断）：** 仅报告：Ch23 [按对象携带视觉状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4718) 已把持续身份与误绑传播分开；保这个基于候选置信的局部成本工作点，不授通用状态写入契约或实时保证。

### [T-GVC: Trajectory-Guided Generative Video Coding at Ultra-Low Bitrates](https://arxiv.org/abs/2507.07633v1)

精确 [v1 §3–4/表 2/4](../_sources/daily-20250712/07633v1.html#S3)：编码源帧估计并提取稀疏轨迹，与压缩关键帧分开传；接收端在 DynamiCrafter/DDIM 去噪读轨迹一致性，主设置无文本，保预测运动不等收到真实运动。单 RTX3090、512×320/96 帧、10 去噪步，按 LPIPS/CLIP-SIM 的率失真对照低延迟 P 的 HEVC/VVC/DCVC；应用协议非相同 buffering，表 2 trajectory-only 计轨迹费前后 BD-rate -16.84%→-3.06%，text+trajectory -13.33%→+34.97%。更多关键点可退，球方向/纹理可错；16 帧以上采用双段方案，不推任意长视频或原像素保真。精度、端到端墙钟/显存、并发 Not Disclosed；原帧双向追踪、完整码流和多段迭代代价均计。

**Books（作者判断）：** 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L864) 已将运动边信息、码流重启、两端成本和重建保真分责；新数据保本报告，不批准通用有损生成取代原码流。

### [Visual Instance-aware Prompt Tuning](https://arxiv.org/abs/2507.07796v1)

精确 [v1 §3.2–3.4/§4/T1、4/A.2](../_sources/daily-20250712/07796v1.html#S3)：共享静态 prompt 加每图 prompt，后者由 patch token 的卷积分支产均值/方差，重参数采样，跨层另用 PCA 压缩与映射。用 ViT-B/16/IN21k、A100-80GB、100 epochs、validation 网格；VTAB1k 76.36 对去 instance 75.03、去 PCA 74.35，不能把整个差额归一个组件，参数口径 .25% 与主表 .66% 不作同一数。报告的稳定读出用五独立前向；固定噪声或直接预测 prompt 的单次分支必须与多次平均分开测质量及墙钟。部分结构任务如方位角仍低，未测可比线上并发/SLO、precision；全训练/PCA、输入生成器和重复前向计费。

**Books（作者判断）：** 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1542) 已介绍视觉 instance-conditioned prompt 与冻结消费者回归，这里的随机读出另记局部重复预算，不变成默认部署方案。

### [Synergistic Prompting for Robust Visual Recognition with Missing Modalities](https://arxiv.org/abs/2507.07802v1)

精确 [v1 §3.2–3.5、§4/T1–3](../_sources/daily-20250712/07802v1.html#S3)：冻结 CLIP/B16，零填缺一路输入，MLP 按可见组合调静态/动态 prompt，跨层变换后接分类头。224²/77 text tokens、6 层 prompt，分别测 MM-IMDb F1、Food101 accuracy、Hateful Memes AUROC；50% 混合缺失时表 2 Food101 static-only 83.06 高于 dynamic-only 82.90，合用 86.17，但这不是独立机制因果。论文所谓 both missing 指 η/2 仅图与 η/2 仅文，不是两个模式都无输入；50/70/90% 的抽样缺失没有涵盖真实 MNAR 或完全无信号。冻结并不免双编码、适配、跨层传播费；部署延迟/显存、同精度与独立重复未确认。

**Books（作者判断）：** 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2809) 对真实可见性、NULL、各缺失机制与完整输入都有独立验收。该有限 CLIP 分支不增加通用可见性承诺。

### [TokenWeave: Efficient Compute-Communication Overlap for Distributed LLM Inference](https://arxiv.org/abs/2505.11329v2)

当日官方替换段指向精确 v2，原事件见 [v1](https://arxiv.org/abs/2505.11329v1)，不重复首发或评分。实际对照 v2 §4.1、4.2.1、4.2.5/Figs. 11、16：新增仅 AllReduce–RMSNorm 融合、不拆批的对照，才可将融合本身与跨子批重叠的附加收益分开。Llama-3.3-70B 在 8×H100 DGX 的 8K prefill，fusion-only 相对 vLLM-Multimem 约 1.09×；Mixtral 1K/2K 全路径反而有额外开销。4 卡实验从同一 8 卡机器取子集，关闭 prefix cache，单次 prefill 不是线上并发尾延迟；nocomm 参照不保证正确输出，不可当可部署比较对象。独立核对 vLLM 0.8.5/V1、PyTorch 2.6.0 和 Triton 3.2.0；其自称端到端的计时也不含 detokenization。所列案例只确认修改了瓶颈归因，不认证生产尾延迟。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L55) 已把数据就绪、资源生命周期与实际测量分开，且按执行布局核验通信/缓冲代价。新增消融只支持此配置，记在报告，不作为书稿的通用加速论点。

### [HadaNorm: Diffusion Transformer Quantization through Mean-Centered Transformations](https://arxiv.org/abs/2506.09932v2)

当日官方替换段指向精确 v2，原事件见 [v1](https://arxiv.org/abs/2506.09932v1)。实读两版 §3.2 和 §4.2/T1：v2 用缩放/旋转后的各序列通道均值做补偿，附加的 token 与均值同坐标；以未量化线性代数看两种合法中心化坐标可互换，不能照抄 v1 文本中不一致的尺度，也不推出量化后完全等价。v2 新增原精度表行，PixArt-Sigma W4A4 下 CLIP score 31.69 对原 31.66，但 IQA 0.86 低于原 0.90；单点 SQNR 的文本输入也有反侧。测试为 COCO 切片/20 步，补偿与前向变换并非免费，未披目标硬件下墙钟/SLO，不把近似精度写成无损。独核 v1 §3.2 的附加 token 文本误用了正向尺度，v2 明确改用与线性权重配对的变换后均值；另核 v2 表 1 保留原精度反侧，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1840) 已要求旋转、scale 与补偿顺序和实际量化分组联验。 v2 纠正作者实现说明，不证明新的跨模型量化或净速边界，仅报告。

### [Class conditional conformal prediction for multiple inputs by p-value aggregation](https://arxiv.org/abs/2507.07150v1)

[统计类官方日榜](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/arxiv-stat-20250711-official-wayback.html) New 段直接定日，CS 当日仅 cross，API 提交时间与 DOI 登记只辅助。精确 [v1 §3–6、App E/Fig. 8](../_sources/daily-20250712/07150v1.html#S3)：相同未知真类、该类校准分数和全部查询分数联合可交换，随机 tie-break 后的排序 p 值具有有限样本联合分布；以此校准聚合 score，不能把同一校准人口反复使用产生的 ranks 当独立 p-values。§5.1 的模拟分位数保证含校准与模拟随机性，固定一次近似阈值或每例条件置信不能照搬。三层小 MLP/合成十类重复观察（5000 repetitions），另有 ResNet50 的 688 类/每类至少 20 校准图；主表同类随机凑多视图，报告 α=.1 下边际覆盖与大小，不等真实逐类均保。App E 同一上传组使查询侧组内相关，覆盖下降；查询观测数 `m` 相对该类校准样本数 `n_y` 较大时 binomial 近似也退。新观测前向、分标签秩/模拟校准与 held-out 组维护均计，硬件精度与端到端部署 Not Disclosed。不采用植物识别任务成绩，只取通用校准反证。

**Books：** 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4046)，随机凑组不代真实采集组的校准资格；独立写后通过。

### [Exploring Sparse Adapters for Scalable Merging of Parameter Efficient Experts](https://arxiv.org/abs/2507.07140v1)

[ICLR workshop 早稿 §4.2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250712/sparse-adapters-workshop.pdf) 已有 20 任务 adapter 合并、10 个 held-out 和多任务比较，早稿叙述在 held-out 领先多任务；本窗 [arXiv v1 §3–4.3/T1、T2](../_sources/daily-20250712/07140v1.html#S4) 则相反。v1 Phi-3-mini-4k 3.8B、base BF16/可训 FP32、每任务 5 epochs、FLAN 20/10；多任务 ROUGE-L 为 77.15/54.00，稀疏合并 element 51.44/43.09、block 50.37/43.61，LoRA averaging 45.96/44.01。稀疏在 held-in 的 merges 内仍可有优势，不等同预算胜 joint training；两稿可能因比较协议差异反转，不能凭表断定原因或反推哪个实现错。额外各专家训练、稀疏掩码、超参搜索、合并和多任务基线训练全计，未披等资源墙时与不确定性。无关后续 COLM 评价不回投。

**Books（作者判断）：** 仅报告。[Ch30](../../../../books/part-04-training-system/30-lora.md#L994) 已保持 joint adapter、独立 held-out 和负迁移检查；这次反侧改变对这组实验的采用，不新增普遍合并规则。

### [CCQ: Convolutional Code for Extreme Low-bit Quantization in LLMs](https://arxiv.org/abs/2507.07145v1)

[Jun 30 公开厂商原报告存档 p31、§6.1.2](../_sources/daily-20250712/ernie-4.5-official-report.pdf#page=31) 已披露 lookup-free 卷积码、INT8/16 hybrid coding、码簇及单 H20 的 2-bit ERNIE；不是本窗新机制。精确 [CCQ v1 §3.2–3.5、§4–5/T4、T5](../_sources/daily-20250712/07145v1.html#S3) 增加具体打包和 scale 账本、DeepSeek-V3-0324 与 ERNIE 4.5 300B A47B 以及 H20 算子隔离，2.28 名义比特加 scale 后为 2.5；码簇项计 scale 是 2.06。4096×4096、M=1 的 GEMV 是 CCQ .034 ms、WINT2 .027 ms、VPTQ .058 ms（后者 3 bpw），不是所有基线都更快；256 组 7168×512、M=1 的 Grouped-GEMM 是 .021/.030/.044 ms（CCQ/W4A16/W8A16），不能视作相同权重精度或服务时延。第六 MoE 层保 WINT4 的 ERNIE 例外也排除全模型均匀 2-bit 的推断，模型质量与 kernel 表分开。表 3 ERNIE 所报 WINT2 为 89 GB/均分 87.36，对 WINT8 的 281 GB/89.39；C-Eval 85.39 对 90.6。该表是所述混合配置，不是实际整条服务的峰值显存或零精度损失。未核完整实现、总显存/真实 batch/concurrency/请求长度和 SLO；PTQ、format 重打包、缩放、两段反量化均有开销。

**Books（作者判断）：** 仅报告。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L134) 分开有效负载/元数据、布局与实际执行成本；受限 H20 结果没有新的通用部署承诺。

## 5. 缺口与下一步

- **本窗终态保留项**如下，不用于正面证据、Books 或无遗漏断言；仅按具体条件定点重开。
- 外部保留项：07117 缺早 poster 图表/正文或明确说明 v1 独立增量的原件；07137 缺 CVPR 正文的同期公开证据，ICML PDF 与会期都不能替代；07151 缺 OpenReview 公开 note 时间或可判断 Jul 9 已公开同核心的作者原件。三项的公告/身份不等首公开，隔离在候选与 Books 之外；各入口、结果及精确重开条件见[具名记录](../_sources/daily-20250712/COVERAGE_20261122.md#仍隔离的具名日期)。
- 外部来源限制：Anthropic 的动态研究日期卡、Z.ai 的同期 Research 分页、MiniMax 历史模型/Agent 技术流未恢复；混元按访问停止。重开只要 §2 所列对应档案/权限或确切具名原件，不把日期检索、空响应或当期未见目录项当零。各受限流不支撑覆盖通过。
- 中心争议：07114 保留 v1 软件模拟观察，不采原理论常数或真实丢包收益。以有证明的年龄递推、全缺失回退及论文实现映射为重开条件。
- 窗外关联：Helix 在本窗前已见 NVIDIA 同核心正文（页面 Jul 7；结构化字段折算北京时间 Jul 8）。不移动到另一个 Daily，也不据此批量早归其它条目。

## 6. 复核

复核者：Popper（非日报作者，增量证据、Books 实际写后与日级检查）；主会话（修正协调与机械检查）。

结论：通过

已完成 14 项增量独立准入、证据与定点排除校准。复核者为非作者 Popper；用当日 CS New 与 stat New/Cross 锁定 12 项首发候选及同家族事件，核必要机制、成本与反侧；另抽检 8 项普通排除、定点核 7 个版本排除及两项撤回。历史[独立记录](../_sources/daily-20250712/REVIEW_20261115.md)覆盖原准入、证据、15/22 分层普通排除及 33 家族的实际 Books POST；[后续写后记录](../_sources/daily-20250712/RESUME_20261122.md#books-差额与复核交接)覆盖另 11 家族 12 处。五项新增实际正文、直接邻文与章末注已逐项写后通过。26 项比较维持 25 项既有判定，07709 改为仅报告；另修正 07990 的责任引用、07814 写后状态及 07150 公式分母释义。修正后由 Popper 独立回读实际六节：106 个家族与证据段一一对应，49 个实际整合均有写后记录；14 日频与 2 个实际触发来源按对应实际范围验收，历史切片、日期及争议只按 §5 隔离。
机械检查：本日 V3 通过；106 条候选日期均仍为 2025-07-11。日报与三个本日作者 Markdown 的本地路径/锚点已解析，Markdown 空白与本日工作树范围已检查。机械检查不替代独立准入、证据、Books 或日级复核。
