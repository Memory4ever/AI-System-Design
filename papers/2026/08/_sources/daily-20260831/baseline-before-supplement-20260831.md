# Daily Research — 2026-08-31

**规范：** V3
**窗口：** 2026-08-30T09:00:00+08:00 ～ 2026-08-31T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-09-07T19:57:33+08:00

## 1. 结论

保留原滚动窗口、来源覆盖、37 个候选的原始标题、URL、公开时间、评分、审阅状态和 Books 处置。原结论、候选贡献描述、证据和复核正文仍保留在[日正文](../../31/README.md)；本档案不重复展开它们。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research/Index 与相邻公开记录按事件日期检查；本窗无新机制正文 | 已检查 | 无 |
| SRC-ANTHROPIC | Research 与 Alignment Science 日期列表检查至窗口末 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind Blog/Publications 与 Google Research publication 入口按日期检查 | 已检查 | 无 |
| SRC-META-AI | 官方 Research/Results 日期列表检查至窗口末 | 已检查 | 无 |
| SRC-QWEN | 官方文章、模型与论文列表按首次公开日期检查，并与 arXiv 家族去重 | 已检查 | 无 |
| SRC-DEEPSEEK | 官网研究入口和官方仓库发布面按日期检查 | 已检查 | 无 |
| SRC-MOONSHOT | Kimi Blog、Research 与官方仓库事件按首次公开日期检查 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | Research“全部”列表与官方仓库逐项检查至 Aug28 后的窗口水位 | 已检查 | 无 |
| SRC-ZAI | Research、发布说明与官方仓库按日期检查 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Research、Blog 与论文目录按日期检查，并与 arXiv 去重 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 官方技术博客与仓库发布入口按日期检查 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | 官方论文、博客与仓库按日期检查 | 已检查 | 无 |
| SRC-MINIMAX | Research/Blog 与官方仓库按日期检查 | 已检查 | 无 |
| SRC-ARXIV | 2026-08-31 官方 `new` 公告批次；457 个去重身份完成全标题巡检，含糊/高信号项完整题摘筛选；独立复筛将候选从 16 项校正为 37 项 | 已检查 | 无 |

本窗没有触发需要额外扫描的按需来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Accelerating LLM Inference via Vector Index Based Output Embeddings](https://arxiv.org/html/2608.27460v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Grounded Checklist Partial Credit for Agent Skill Trajectories](https://arxiv.org/html/2608.27487v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ROPE: Routed Origin Policy Enforcement](https://arxiv.org/html/2608.27496v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Quantization-Triggered Backdoors](https://arxiv.org/html/2608.27512v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [DAMP: Decay-Aware Mixed-Precision Recurrent-State Quantization](https://arxiv.org/html/2608.27513v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-GPU-MEMORY，[Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Trajectory-Level Speculative Decoding for Diffusion Language Models](https://arxiv.org/html/2608.27514v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Code as Worlds](https://arxiv.org/html/2608.27549v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [LongGuard](https://arxiv.org/html/2608.27580v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [If Agents Were Angels, No Governance Would Be Necessary](https://arxiv.org/html/2608.27646v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Memorization Is Not Extraction](https://arxiv.org/html/2608.27782v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [CEDAR: Automata as Verifiable Interfaces for Language-Guided Embodied Action](https://arxiv.org/html/2608.27797v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [ContextLeak](https://arxiv.org/html/2608.27800v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [CURA: Certified Runtime Alarms for Computer-Use Agents](https://arxiv.org/html/2608.27808v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MONITORING，[Ch67](../../../../../books/part-06-ai-infrastructure/67-monitoring.md) |
| [TerraceMoE](https://arxiv.org/html/2608.27874v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) |
| [Request and Token Energy Costs](https://arxiv.org/html/2608.28044v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-COST，[Ch70](../../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Speculative Probing](https://arxiv.org/html/2608.28099v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 整合：PLATFORM-MONITORING，[Ch67](../../../../../books/part-06-ai-infrastructure/67-monitoring.md) |
| [Cross-Session Decomposition Attacks](https://arxiv.org/html/2608.27945v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Not to Break, but to Attest](https://arxiv.org/html/2608.27954v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 整合：PLATFORM-MODEL-REGISTRY，[Ch59](../../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [AERA: Adaptive Evidence Residual Allocation](https://arxiv.org/html/2608.27964v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-SCHEDULING，[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Parser States Already Know](https://arxiv.org/html/2608.28276v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [VICT: Verifier-Instrumented Credit Tracing](https://arxiv.org/html/2608.28128v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../../books/part-04-training-system/33-grpo.md) |
| [HARTS](https://arxiv.org/html/2608.28158v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING，[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) |
| [Stay Within Your Bounds](https://arxiv.org/html/2608.28229v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 整合：MODEL-SAMPLING，[Ch20](../../../../../books/part-02-model/20-sampling.md) |
| [A Probabilistic Interpretation of KV Cache Eviction](https://arxiv.org/html/2608.28293v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Layered LLM Defenses as an Ensemble](https://arxiv.org/html/2608.28327v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [EvoUndo](https://arxiv.org/html/2608.28363v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-PLATFORM，[Ch84](../../../../../books/part-07-agent/84-agent-platform.md) |
| [When Linguistic and Internal Confidence Diverge](https://arxiv.org/html/2608.28382v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Program Learning via Symbolic Backpropagation](https://arxiv.org/html/2608.28421v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../../books/part-07-agent/81-workflow.md) |
| [Sliding-Window Attention Beats Linear Attention](https://arxiv.org/html/2608.28444v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../../books/part-02-model/22-long-context.md) |
| [Fidelity Is Not Enough](https://arxiv.org/html/2608.28439v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-TRACE，[Ch69](../../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [COVER: Coalition-Based Evaluation for Model Routing](https://arxiv.org/html/2608.28475v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Recognition Without Enforcement](https://arxiv.org/html/2608.28502v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Communication-Efficient MoE Layer Reconfiguration](https://arxiv.org/abs/2608.28511v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：MODEL-MOE / TRAIN-DISTRIBUTED-TRAINING，[Ch21](../../../../../books/part-02-model/21-moe.md)、[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) |
| [ContextPilot](https://arxiv.org/html/2608.28476v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：AGENT-CONTEXT，[Ch75](../../../../../books/part-07-agent/75-context.md) |
| [Offline-Verifiable Accountability for Cross-Organization Agent Messaging](https://arxiv.org/html/2608.28542v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../../books/part-07-agent/82-multi-agent.md) |
| [Logos: An Agent Harness on a Cross-Process Bus](https://arxiv.org/html/2608.28553v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-WORKFLOW / AGENT-PLATFORM，[Ch81](../../../../../books/part-07-agent/81-workflow.md)、[Ch84](../../../../../books/part-07-agent/84-agent-platform.md) |
| [A Formal Limitation on Learning Human Language from Text](https://arxiv.org/html/2608.28560v1) | 2026-08-31T08:00:00+08:00 ～ 2026-08-31T09:00:00+08:00 | 3 + 2 + 3 = 8 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION，[Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |

## 4. 证据与知识整合

见[原证据段](../../31/README.md#4-证据与知识整合)；该段不因补查而改写。

## 5. 缺口与下一步

原滚动窗：无。

## 6. 复核

原滚动窗复核记录保留在[日正文](../../31/README.md#6-复核)。
