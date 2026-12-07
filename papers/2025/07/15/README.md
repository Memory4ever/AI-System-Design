# Daily Research — 2025-07-15

**规范：** V3
**窗口：** 2025-07-14 ～ 2025-07-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T22:53:34+08:00

## 1. 结论

官方 CS 日榜三栏已复取（New 336、Cross 38、Replacement 246），仅作有界主题发现；不把 620 条记录当候选。独立首批核证覆盖 4 个判断，修正 AblationBench 日期：07-11 旧稿只留日期疑点，未入选或采用；本日 New #24 直接定日，已完成作者标准审阅。CRMAgent 与 MiniMax 研讨会排除维持。

有界候选分母 49 个家族（43 个首次论文事件、6 个重要修订），全部完成证据审阅（深入 16、标准 33）。Books：30 个仅报告、15 个已有覆盖、4 个已实际整合且写后复核通过。独立复核覆盖全部候选、具名强信号排除和分层普通排除，见[验收记录](../_sources/daily-20250715/REVIEW_20261122.md)。混元停查、具名外部缺口和版本内冲突单独隔离，不支持无遗漏或正面采用。

## 2. 来源覆盖

调研入口、搜索边界和同日排除详见[来源记录](../_sources/daily-20250715/SOURCES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [research index](https://openai.com/news/research/)；站内域限 07-14 日期/模型关键词；[GPT-4.1 发布](https://openai.com/index/gpt-4-1/)与[归档退役表](https://developers.openai.com/api/docs/deprecations)对读。 | 已检查 | 官方日级表显示 07-14 API 退役、04-14 已公告，替换建议不是兼容等价；未见新的研究机制或当日新公告。技术索引首页非完整历史。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 News；窄查 07-10～07-17 的 Claude、Agent、可靠性，原页核 07-09/11 更新及[07-15 研究](https://www.anthropic.com/research/claude-4-cyber)发布日期。 | 已检查 | 窗外安全记录只核日期，不采用操作内容；在该主题/日期限定内未定当日机制。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/)、[ICML 当期议程](https://research.google/conferences-and-events/google-at-icml-2025/)；核 07-14 温哥华活动不是北京时间的首次公开；[Gemini 2.5 v2](https://arxiv.org/abs/2507.06261v2)按档案 #555 比较 v1/v2。 | 已检查 | Gemini v2 对照见 [D 批](../_sources/daily-20250715/REVIEWS.md#d--replacement-定点比较)；研究目录为现状页，会议的正式出版与预稿分开，无新刊期假定。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及[站内结果第 8 页](https://ai.meta.com/global_search/?page=8)到 07-01 附近；[第 7 页](https://ai.meta.com/global_search/?page=7)作者二次直开和主会话的标准工具复核均超时，已有站域窄检。 | 受阻 | 未读到覆盖 07-14 的历史目录片段。只在有正常可读、覆盖当日的官方历史索引或同窗档案时解封。不是确认零命中，不重复直开。 |
| SRC-QWEN | [Qwen Blog 第 2 页](https://qwenlm.github.io/blog/page/2/)按时间跨过 07-14（07-22 Qwen3-Coder、06-27 Qwen-TTS），并核官方站点日期搜索。 | 已检查 | 无本窗技术条目；仅 Blog 与该主题切片。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)和[官方更新记录](https://api-docs.deepseek.com/updates/)；更新记录按日期从 08-21 V3.1 读过窗到 05-28 R1。 | 已检查 | 未见 07-14 新技术事件；不以 changelog 证明论文全网穷尽。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[K2 项目](https://github.com/MoonshotAI/Kimi-K2)、[技术说明](https://moonshotai.github.io/Kimi-K2/)、[正式手稿 v1](https://arxiv.org/abs/2507.20534v1)；K2 commits 只查 07-13T16:00Z 至 07-14T15:59:59Z，响应无条目；[Playground](https://platform.kimi.com/blog/posts/kimi-playground)为 07-17。 | 已检查 | 仓库 created_at 是 07-03 12:28:22Z，不作上线日；07-28 的 arXiv 提交不在本日。未将旧模型或晚报告移入。 |
| SRC-TENCENT-HUNYUAN | 用户已有停查；本轮误发 Research、GitHub 组织和 T1、域限搜索及 T1 API 请求，[事实回执](../_sources/daily-20250715/SOURCES.md#混元停查事实回执)。即刻停止。 | 受阻 | 所得结果全部隔离，不用于筛选、正面证据、Books 或覆盖结论。停查覆盖所有原生/替代入口，不继续补查。 |
| SRC-ZAI | [官方 Research 首查](https://www.zhipuai.cn/zh/research)超时；看[发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-V 历史](https://github.com/zai-org/GLM-V)、[GLM-4.5](https://github.com/zai-org/GLM-4.5)。 | 受阻 | 研发目录 07-14 段未恢复。官方仓库 GLM-4.5 创建 07-20 UTC 仅证仓库日期，非模型首发。发布说明只见较新段；不可写无命中。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[论文目录](https://seed.bytedance.com/en/public_papers)的入口和原站限定 07-14 检索，读 [Seed ICML 同日稿](https://seed.bytedance.com/en/blog/meet-seed-at-icml-2025-25-papers-accepted)六件例子及项目指针。 | 已检查 | 纪要非新实验：五个主线预稿 ShadowKV、Phyworld、FlowAR、APT、DiTAR 在 2024-10/11/12、2025-01/02 已有正文。DPLM 领域暂缓；不扫其操作。另据会期触发 OpenReview。 |
| SRC-BAIDU-ERNIE | [中文 Blog](https://ernie.baidu.com/blog/zh/)、[研究目录](https://ernie.baidu.com/research/)到 06-30（上条技术工具消息为 08-14）、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)定点确认 4.5 家族。 | 已检查 | 未见当日新机制；技术报告封面 06-29 与博客 06-30 各自记录，不把版本正文迁入当天。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) Paper 尾部从 09-19 音频到 06-04 MiMo-VL、05-12 MiMo；[GitHub](https://github.com/XiaomiMiMo)点核旧模型身份。 | 已检查 | 该公开目录内没有 07-14 事件；仓库创建日期不是权重发布。 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)与同日域检；[07-14 M1 研讨会](https://www.minimax.io/news/minimax-m1-technical-seminar-2)对[六月 v1](https://arxiv.org/html/2506.13585v1)。 | 已检查 | 首批独核：FP32 输出头、CISPO、混合注意力已有，现场把对照概括为时间缩减不足以建立新墙钟证据。 |
| SRC-ARXIV | [官方日榜三栏](../_sources/daily-20250715/ARXIV_ARCHIVE.md)，[Advanced Search 六主题](../_sources/daily-20250715/ARXIV_DISCOVERY.md)，[精确 v1/DOI](../_sources/daily-20250715/ARXIV_DATES.md)。 | 已检查 | 有界主题 New、Cross 和具名强信号 Replacement 已处置；不逐项审 620 条，不使用 Catchup。独立复取核对 336/38/246 与主题停止位置。 |
| SRC-OPENREVIEW | ICML 2025 触发：[会议主办方](https://icml.cc/Conferences/2025)、[PMLR 267](https://proceedings.mlr.press/v267/)正式发布 10-06；只定点 ShadowKV（oa7MYAO6h6）和 R3 MOSS（v2H3nOJepW），与先前预稿、当日日榜去重。 | 受阻 | OpenReview group 加载无条目，API 403、R3 forum/PDF 遇验证停止。不绕平台限制；已得 arXiv v1 支持 R3 正文，未得官方 forum 历史首次公开字段，不能用搜索日期或会期取代。 |
| SRC-LLAMA-CPP | OnePlus 论文触发：只核 [v1 §3–5](https://arxiv.org/html/2507.08505v1)与[官方项目](https://github.com/ggml-org/llama.cpp)，确认这是实验 runtime，不是当日源码发布证据。 | 已检查 | 论文未给支持精确重建的 commit；不臆定版本、不扫描普通日更；不妨碍局部实验报告。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BlockFFN: Towards End-Side Acceleration-Friendly Mixture-of-Experts with Chunk-Level Activation Sparsity](https://arxiv.org/abs/2507.08771v1) | 2025-07-14 | 训练邻近路由与块稀疏，改变 verifier 的专家工作集；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)，实际 POST 通过 |
| [Compactor: Calibrated Query-Agnostic KV Cache Compression with Approximate Leverage Scores](https://arxiv.org/abs/2507.08143v1) | 2025-07-14 | 未知下游 query 时，按 context 校准 leverage 压缩的保留预算；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，实际 POST 通过 |
| [InferLog: Accelerating LLM Inference for Online Log Parsing via ICL-oriented Prefix Caching](https://arxiv.org/abs/2507.08523v1) | 2025-07-14 | 改写可替代示例并重排，使 ICL 实际 token 前缀可命中；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [KV Cache Steering for Inducing Reasoning in Small Language Models](https://arxiv.org/abs/2507.08799v1) | 2025-07-14 | 一次改写派生 K/V 以控制续写，替代每步激活干预；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限行为对照，不改变原 KV 身份 |
| [Efficient Deployment of Vision-Language Models on Mobile Devices: A Case Study on OnePlus 13R](https://arxiv.org/abs/2507.08505v1) | 2025-07-14 | 实测相同模型在端侧不同运行时的落点，揭示名义加速器不等实际使用；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Inference-Time Scaling of Diffusion Language Models with Particle Gibbs Sampling](https://arxiv.org/abs/2507.08390v1) | 2025-07-14 | 固定代理预算下对比粒子数、外循环细化和评分分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：奖励条件依赖，非普适调度 |
| [Vision Foundation Models as Effective Visual Tokenizers for Autoregressive Image Generation](https://arxiv.org/abs/2507.08441v1) | 2025-07-14 | 冻结视觉 encoder 后用语义区域量化改善 tokenizer–AR 的接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：类条件生成具体分支 |
| [Lumos-1: On Autoregressive Video Generation from a Unified Model Perspective](https://arxiv.org/abs/2507.08801v1) | 2025-07-14 | 对帧内双向、帧间因果结构约束训练与推理历史的可见性；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，小修后实际 POST 通过 |
| [Upsample What Matters: Region-Adaptive Latent Sampling for Accelerated Diffusion Transformers](https://arxiv.org/abs/2507.08422v1) | 2025-07-14 | 冻结生成器时将升采样的空间分配和去噪时钟一起调整；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定图像模型的采样分支 |
| [CLiFT: Compressive Light-Field Tokens for Compute-Efficient and Adaptive Neural Rendering](https://arxiv.org/abs/2507.08776v1) | 2025-07-14 | 分开存储和按目标视点读取 token 的预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：神经渲染范围 |
| [From One to More: Contextual Part Latents for 3D Generation](https://arxiv.org/abs/2507.08772v1) | 2025-07-14 | 部件 latent 联合生成，允许保留部分对象而重采其余部分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：部件级图形生成证据 |
| [NeuralOS: Towards Simulating Operating Systems via Neural Generative Models](https://arxiv.org/abs/2507.08800v1) | 2025-07-14 | 动作条件潜态与像素 renderer 分开，并直接呈现两者失效差异；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [From Curiosity to Competence: How World Models Interact with the Dynamics of Exploration](https://arxiv.org/abs/2507.08210v1) | 2025-07-14 | 训练和泛化条件分开比较，观测潜态探索在随机性下转向；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [BayesTTA: Continual-Temporal Test-Time Adaptation for Vision-Language Models via Gaussian Discriminant Analysis](https://arxiv.org/abs/2507.08607v1) | 2025-07-14 | 长期漂移下以累积类别统计量替代单样本熵监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 分类任务局部验证 |
| [Review, Remask, Refine (R3): Process-Guided Block Diffusion for Text Generation](https://arxiv.org/abs/2507.08018v1) | 2025-07-14 | 用 PRM 选择局部重掩码，使质量/评分预算分配有可比方案；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AblationBench: Evaluating Automated Planning of Ablations in Empirical AI Research](https://arxiv.org/abs/2507.08038v1) | 2025-07-14 | 区分作者消融和 reviewer 缺项并直接比较 LM 与 Agent scaffold；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Agent 评价与对照，不扩展到 AI for Science |
| [AgentsNet: Coordination and Collaborative Reasoning in Multi-Agent LLMs](https://arxiv.org/abs/2507.08616v1) | 2025-07-14 | 将局部可见的多轮通信与全局可判定正确性绑定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT`，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [One Token to Fool LLM-as-a-Judge（仅防御证据）](https://arxiv.org/abs/2507.08794v1) | 2025-07-14 | 发现验证器误放行会污染下游选择；比较分层负例防护；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Agent Safety Alignment via Reinforcement Learning](https://arxiv.org/abs/2507.08270v1) | 2025-07-14 | 用户和工具两通道防护与正常工具效用分开验证；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [KAT-V1: Kwai-AutoThink Technical Report](https://arxiv.org/abs/2507.08297v1) | 2025-07-14 | 把是否开启显式推理的反馈加入训练，而非只优化最终答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练阶段与选择机制尚未隔离 |
| [Quantile Reward Policy Optimization: Alignment with Pointwise Regression and Exact Partition Functions](https://arxiv.org/abs/2507.08068v1) | 2025-07-14 | 用参考响应的奖励分位数保留点奖励并处理归一量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离散与有限采样限制 |
| [Distillation versus Contrastive Learning: How to Train Your Rerankers](https://arxiv.org/abs/2507.08336v1) | 2025-07-14 | 小模型从强 teacher 获益，等容量蒸馏有 OOD 反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：匹配候选下的 reranker 实证 |
| [LLaPa: A Vision-Language Model Framework for Counterfactual-Aware Procedural Planning](https://arxiv.org/abs/2507.08496v1) | 2025-07-14 | 在反事实环境条件下分离区域筛选和活动检索，并给正常/反事实两侧对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真计划指标，未证实机闭环 |
| [PUMA: Layer-Pruned Language Model for Efficient Unified Multimodal Retrieval with Modality-Adaptive Learning](https://arxiv.org/abs/2507.08064v1) | 2025-07-14 | 同一多模态检索器比较裁层、蒸馏与模态自适应温度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：检索表示与效率局部路径 |
| [Squeeze the Soaked Sponge: Efficient Off-policy Reinforcement Finetuning for Large Language Model（v3 勘误）](https://arxiv.org/abs/2507.06892v3) | 2025-07-14 | 修正 MATH500 训练时长图标注，正文仍有冲突；v3 重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-PPO`，[Ch32](../../../../books/part-04-training-system/32-ppo.md) |
| [CRISP: Complex Reasoning with Interpretable Step-based Plans](https://arxiv.org/abs/2507.08037v1) | 2025-07-14 | 计划生成器与求解器分离，固定生成器比较高层规划监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两个领域的经验比较，非执行保证 |
| [CTRLS: Chain-of-Thought Reasoning via Latent State-Transition](https://arxiv.org/abs/2507.08182v1) | 2025-07-14 | 显式学习潜转移并比较探索覆盖；反例限制全设置改进声明；2 + 1 + 2 = 5 | 深入完成 | 仅报告：计算和实际选中正确候选未对齐 |
| [Simple Mechanistic Explanations for Out-Of-Context Reasoning](https://arxiv.org/abs/2507.08218v1) | 2025-07-14 | 用受限方向和 LoRA 对照重估所谓域外推理的解释；2 + 1 + 2 = 5 | 深入完成 | 仅报告：无害任务切片与层位置依赖 |
| [Making VLMs More Robot-Friendly: Self-Critical Distillation of Low-Level Procedural Reasoning](https://arxiv.org/abs/2507.08224v1) | 2025-07-14 | 区分反思训练产物、模型评审和下游动作轨迹；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [CL3R: 3D Reconstruction and Contrastive Learning for Enhanced Robotic Manipulation Representations](https://arxiv.org/abs/2507.08262v1) | 2025-07-14 | 统一机器人 frame 下做多视角融合并对比三维重建与语义监督；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [A Practical Two-Stage Recipe for Mathematical LLMs: Maximizing Accuracy with SFT and Efficiency with Reinforcement Learning](https://arxiv.org/abs/2507.08267v1) | 2025-07-14 | 以参数规模分层比较 SFT 轮次与目标长度、准确率之间的变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限蒸馏/数学数据配置 |
| [Pre-Training LLMs on a budget: A comparison of three optimizers](https://arxiv.org/abs/2507.08472v1) | 2025-07-14 | 用独立调参及等 token 比较三优化器的训练与下游目标冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预算和架构绑定的优化器比较 |
| [Leanabell-Prover-V2: Verifier-integrated Reasoning for Formal Theorem Proving via Reinforcement Learning](https://arxiv.org/abs/2507.08649v1) | 2025-07-14 | 区分 verifier 输入与被优化 token，独立评价反馈粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：形式化任务受预算的对照 |
| [L-CLIPScore: a Lightweight Embedding-based Captioning Metric for Evaluating and Training](https://arxiv.org/abs/2507.08710v1) | 2025-07-14 | 压缩评分器后对照其用作奖励时的退化；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Monitoring Risks in Test-Time Adaptation](https://arxiv.org/abs/2507.08721v1) | 2025-07-14 | 监测在线更新模型时，将代理误差、风险下界和序贯告警绑定；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-MONITORING` [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md)，小修后实际 POST 通过 |
| [Towards Evaluating Robustness of Prompt Adherence in Text to Image Models](https://arxiv.org/abs/2507.08039v1) | 2025-07-14 | 受控拆分图像形状与空间位置，发现两个约束的失败率差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：空间评估对照，不归因到特定层 |
| [TruthTorchLM: A Comprehensive Library for Predicting Truthfulness in LLM Outputs](https://arxiv.org/abs/2507.08203v1) | 2025-07-14 | 按内态访问、监督与证据路径限定 truthfulness 方法比较；1 + 2 + 2 = 5 | 标准完成 | 仅报告：工具接口与受限实证，不认证可信度 |
| [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427v1) | 2025-07-14 | 把图中可导出事实纳入编辑，同时评主目标与旁路反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单次可撤编辑切片 |
| [KGRAG-Ex: Explainable Retrieval-Augmented Generation with Knowledge Graph-based Perturbations](https://arxiv.org/abs/2507.08443v1) | 2025-07-14 | 区分图节点、边与路径对 RAG 输出的局部删减敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：敏感性不是语义因果 |
| [Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework](https://arxiv.org/abs/2507.08459v1) | 2025-07-14 | 区分判分、错误分类与反馈，并在任务切换时重测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部模型 judge 实证 |
| [ByDeWay: Boost Your multimodal LLM with DEpth prompting in a Training-Free Way](https://arxiv.org/abs/2507.08679v1) | 2025-07-14 | 冻结 VLM 后注入带深度的区域描述，与无描述分支比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：深度条件的独立效应未闭 |
| [SpecDec++: Boosting Speculative Decoding via Adaptive Candidate Lengths（v3）](https://arxiv.org/abs/2405.19715v3) | 2025-07-14 | 新模型对验证自适应长度并暴露弱收益，重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Invariant-based Robust Weights Watermark for Large Language Models（仅防御证据）](https://arxiv.org/abs/2507.08288v1) | 2025-07-14 | 权重来源标记与常规任务效用分别验证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限来源信号，不认证分发身份 |
| [M2-Reasoning: Empowering MLLMs with Unified General and Spatial Reasoning](https://arxiv.org/abs/2507.08306v1) | 2025-07-14 | 静态课程、在线信号加权和任务分组预算是独立开关；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Advancing Multimodal LLMs by Large-Scale 3D Visual Instruction Dataset Generation](https://arxiv.org/abs/2507.08513v1) | 2025-07-14 | 原渲染几何不保证合成结果保真，按人审和下游独立分层验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部几何保真与数据配比 |
| [One-Pass to Reason: Token Duplication and Block-Sparse Mask for Efficient Fine-Tuning on Multi-Turn Reasoning（v2）](https://arxiv.org/abs/2504.18246v2) | 2025-07-14 | 首次加入实测，浅轮与无 packing 对照限制单次前向收益；重要修订，不重复评分 | 深入完成 | 仅报告：现有 SFT 合同下的受限内核和轮数对照 |
| [Drowning in Documents: Consequences of Scaling Reranker Inference（v2）](https://arxiv.org/abs/2411.11767v2) | 2025-07-14 | 新增分层统计，区分小 K 有益与最大 K 反落；重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Sampling from Your Language Model One Byte at a Time（v2）](https://arxiv.org/abs/2506.14123v2) | 2025-07-14 | 明确前缀合法条件与逐步合法化的分布区别；重要修订，不重复评分 | 深入完成 | 仅报告：保留条件事件区别与 Eq. (5) 的公式冲突，不作完整分布保证 |
| [StarDojo: Benchmarking Open-Ended Behaviors of Agentic Multimodal LLMs in Production-Living Simulations with Stardew Valley（v2）](https://arxiv.org/abs/2507.07445v2) | 2025-07-14 | 修正两项模型身份与成本行的对应；重要修订（勘误），不重复评分 | 深入完成 | 仅报告：单轮工作负载的成本归因修正 |

## 4. 证据与知识整合

正文以下记录作者可采用的最小命题；分批保留完整的评价/对照限制以及书稿实际比较，见[证据笔记](../_sources/daily-20250715/REVIEWS.md)。未运行代码或复现实验；性能数字仅属于所引评价条件。

### [BlockFFN: Towards End-Side Acceleration-Friendly Mixture-of-Experts with Chunk-Level Activation Sparsity](https://arxiv.org/abs/2507.08771v1)

AL+CS 改变块级稀疏；翻译子集反例限制常态提速。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08771-blockffn)。

### [Compactor: Calibrated Query-Agnostic KV Cache Compression with Approximate Leverage Scores](https://arxiv.org/abs/2507.08143v1)

37% 是特定评价下的平均保留量，不是显存或无损保证。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08143-compactor)。

### [InferLog: Accelerating LLM Inference for Online Log Parsing via ICL-oriented Prefix Caching](https://arxiv.org/abs/2507.08523v1)

相近模板不够，执行层仍用精确前缀；本例另有调度收益。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08523-inferlog)。

### [KV Cache Steering for Inducing Reasoning in Small Language Models](https://arxiv.org/abs/2507.08799v1)

小模型并非全收益；不能把改过的状态当普通可共享前缀。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08799-kv-cache-steering)。

### [Efficient Deployment of Vision-Language Models on Mobile Devices: A Case Study on OnePlus 13R](https://arxiv.org/abs/2507.08505v1)

手机个案支持按算子实测，不能从可用 NPU 推出实际执行。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08505-oneplus-13r)。

### [Inference-Time Scaling of Diffusion Language Models with Particle Gibbs Sampling](https://arxiv.org/abs/2507.08390v1)

低预算与较高预算的优先轴不同；NFE 未替代实际总耗时。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08390-particle-gibbs)。

### [Vision Foundation Models as Effective Visual Tokenizers for Autoregressive Image Generation](https://arxiv.org/abs/2507.08441v1)

ImageNet 组合结果不等区域自适应独立有效；Tab. 4 在冻结 VFM 上加入区域自适应并缩短 token 数时，gFID 3.69→3.98，反而变差。不据此推出语义无损或通用推理倍率。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08441-vfmtok)。

### [Lumos-1: On Autoregressive Video Generation from a Unified Model Perspective](https://arxiv.org/abs/2507.08801v1)

跨帧复用空间掩码抑制依赖先前同位置的捷径；不证物理世界。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08801-lumos-1)。

### [Upsample What Matters: Region-Adaptive Latent Sampling for Accelerated Diffusion Transformers](https://arxiv.org/abs/2507.08422v1)

全文指标有反侧；同延迟短步基线必须保留。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08422-ralu)。

### [CLiFT: Compressive Light-Field Tokens for Compute-Efficient and Adaptive Neural Rendering](https://arxiv.org/abs/2507.08776v1)

多视角场景局部读口换 FPS 与 PSNR，不是闭环状态。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08776-clift)。

### [From One to More: Contextual Part Latents for 3D Generation](https://arxiv.org/abs/2507.08772v1)

part-aware 改善但 whole-aware 有反侧，不授物理可执行。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08772-copart)。

### [NeuralOS: Towards Simulating Operating Systems via Neural Generative Models](https://arxiv.org/abs/2507.08800v1)

逼真 GUI 不能授权真实状态；合成轨迹不能代替系统行为。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08800-neuralos)。

### [From Curiosity to Competence: How World Models Interact with the Dynamics of Exploration](https://arxiv.org/abs/2507.08210v1)

不可约随机性可能吸走探索预算；局部环境不构成通用 reward。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08210-curiosity-to-competence)。

### [BayesTTA: Continual-Temporal Test-Time Adaptation for Vision-Language Models via Gaussian Discriminant Analysis](https://arxiv.org/abs/2507.08607v1)

测试时状态需另管版本和隐私，准确率不证部署恢复。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08607-bayestta)。

### [Review, Remask, Refine (R3): Process-Guided Block Diffusion for Text Generation](https://arxiv.org/abs/2507.08018v1)

较少评分调用不等整体更快；BoN 在受测子集更准。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08018-r3)。

### [AblationBench: Evaluating Automated Planning of Ablations in Empirical AI Research](https://arxiv.org/abs/2507.08038v1)

按日榜 New #24 收入；固定参考集召回不等有效消融完备性。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08038-ablationbench)。

### [AgentsNet: Coordination and Collaborative Reasoning in Multi-Agent LLMs](https://arxiv.org/abs/2507.08616v1)

大图失效绑定同步、同构模型，不是对开放 Agent 网络断言。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08616-agentsnet)。

### [One Token to Fool LLM-as-a-Judge（仅防御证据）](https://arxiv.org/abs/2507.08794v1)

§4 的 Tab. 1–2 分开报告防护结果与正常效用；2,500 例测与 GPT-4o 一致性，不是独立真值；不收操作。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08794-judge-防御)。

### [Agent Safety Alignment via Reinforcement Learning](https://arxiv.org/abs/2507.08270v1)

保护效果与正常任务明显反退并存；不替执行时权限。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08270-agent-safety-alignment)。

### [KAT-V1: Kwai-AutoThink Technical Report](https://arxiv.org/abs/2507.08297v1)

较少输出 token 不证明相同墙钟收益或 gate 的单独归因。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08297-kat-v1)。

### [Quantile Reward Policy Optimization: Alignment with Pointwise Regression and Exact Partition Functions](https://arxiv.org/abs/2507.08068v1)

连续分布的解析式不能直接套在并列或二元奖励。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08068-qrpo)。

### [Distillation versus Contrastive Learning: How to Train Your Rerankers](https://arxiv.org/abs/2507.08336v1)

重排提升不推出 RAG 答案变好。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08336-reranker-蒸馏)。

### [LLaPa: A Vision-Language Model Framework for Counterfactual-Aware Procedural Planning](https://arxiv.org/abs/2507.08496v1)

去掉反事实检索时正常任务有反向切片，非越多越合适。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08496-llapa)。

### [PUMA: Layer-Pruned Language Model for Efficient Unified Multimodal Retrieval with Modality-Adaptive Learning](https://arxiv.org/abs/2507.08064v1)

Tab. 2 实测的是局部编码推理速度（samples/s），不是端到端检索延迟或 RAG 质量。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#08064-puma)。

### [Squeeze the Soaked Sponge: Efficient Off-policy Reinforcement Finetuning for Large Language Model（v3 勘误）](https://arxiv.org/abs/2507.06892v3)

图改 5×→3×但正文仍 5×；书稿采阶段交接，不采倍率。 [版本、方法、对照及 owner 比较](../_sources/daily-20250715/REVIEWS.md#06892-remix-v3-勘误)。

### [CRISP: Complex Reasoning with Interpretable Step-based Plans](https://arxiv.org/abs/2507.08037v1)

同求解器下训练 planner 更准，未控制全链调用费用。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08037-crisp)。

### [CTRLS: Chain-of-Thought Reasoning via Latent State-Transition](https://arxiv.org/abs/2507.08182v1)

20 路有一正确不等最终输出；MATH 切片有反退。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08182-ctrls)。

### [Simple Mechanistic Explanations for Out-Of-Context Reasoning](https://arxiv.org/abs/2507.08218v1)

部分迁移可由较简单的表征干预解释；不概括所有 LoRA，更不收攻击操作。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08218-oocr-机制反证)。

### [Making VLMs More Robot-Friendly: Self-Critical Distillation of Low-Level Procedural Reasoning](https://arxiv.org/abs/2507.08224v1)

文本与轨迹比较不代实机完成，额外调用占控制预算。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08224-selfrevision)。

### [CL3R: 3D Reconstruction and Contrastive Learning for Enhanced Robotic Manipulation Representations](https://arxiv.org/abs/2507.08262v1)

RLBench 的摘要和 Tab. I 写 82.0%，§IV 正文写 81.0%，保留冲突；对照只支持有限视角泛化，不授权新机器人或安全动作。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08262-cl3r)。

### [A Practical Two-Stage Recipe for Mathematical LLMs: Maximizing Accuracy with SFT and Efficiency with Reinforcement Learning](https://arxiv.org/abs/2507.08267v1)

较小模型收益弱，直接 RL 有准确率反退；不转成全模型训法。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08267-sftgrpo-训练顺序)。

### [Pre-Training LLMs on a budget: A comparison of three optimizers](https://arxiv.org/abs/2507.08472v1)

Lion 提早收敛不等终态能力最强；Sophia 的 loss 优势依赖 regime。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08472-三优化器比较)。

### [Leanabell-Prover-V2: Verifier-integrated Reasoning for Formal Theorem Proving via Reinforcement Learning](https://arxiv.org/abs/2507.08649v1)

程序能判固定 statement，不意味更细奖励更有效。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08649-leanabell-prover-v2)。

### [L-CLIPScore: a Lightweight Embedding-based Captioning Metric for Evaluating and Training](https://arxiv.org/abs/2507.08710v1)

同代理分上升时语言质量仍可退化，保留验证与训练权限分离。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08710-l-clipscore)。

### [Monitoring Risks in Test-Time Adaptation](https://arxiv.org/abs/2507.08721v1)

仅在校准误差条件下控误报；置信代理可能漏掉关闭点。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08721-tta-风险监控)。

### [Towards Evaluating Robustness of Prompt Adherence in Text to Image Models](https://arxiv.org/abs/2507.08039v1)

形状指标高不保障位置正确，描述者和 evaluator 的误差可能相关。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08039-prompt-adherence)。

### [TruthTorchLM: A Comprehensive Library for Predicting Truthfulness in LLM Outputs](https://arxiv.org/abs/2507.08203v1)

白箱与 API 方法选择不同；无阈值指标不是上线拒答校准。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08203-truthtorchlm)。

### [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427v1)

逻辑推广有增益但局部性有损，未验证累积更新。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08427-chainedit)。

### [KGRAG-Ex: Explainable Retrieval-Augmented Generation with Knowledge Graph-based Perturbations](https://arxiv.org/abs/2507.08443v1)

子路径影响较大可能因移除信息更多；不据此采用领域结论。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08443-kgrag-ex)。

### [Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework](https://arxiv.org/abs/2507.08459v1)

同域改进和 AlignBench 并非全胜；人工偏好不等错误因果。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08459-misattributionllm)。

### [ByDeWay: Boost Your multimodal LLM with DEpth prompting in a Training-Free Way](https://arxiv.org/abs/2507.08679v1)

不能把额外 caption、提示变化和深度效果混作单一增益。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08679-bydeway)。

### [SpecDec++: Boosting Speculative Decoding via Adaptive Candidate Lengths（v3）](https://arxiv.org/abs/2405.19715v3)

旧版已给自适应长度方法；当日 Replacement #403 的新内容是 Gemma 模型对。新增对照在三个任务上仍偏好自适应，但 Alpaca 相对最优定长仅约 1.4%，不能用代理 Pareto 改进保证任意硬件墙钟。 [原文版本差异与 owner 比较](../_sources/daily-20250715/REVIEWS.md#240519715v3-specdec)。

### [Invariant-based Robust Weights Watermark for Large Language Models（仅防御证据）](https://arxiv.org/abs/2507.08288v1)

权重来源提示、正常任务效用与发布授权是三类证据，作者切片只支持前两类的受限观察。 [防御限定与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08288-权重来源验证)。

### [M2-Reasoning: Empowering MLLMs with Unified General and Spatial Reasoning](https://arxiv.org/abs/2507.08306v1)

任务内评分与跨任务算力分配不应混用；未隔离静态课程、在线加权和 KL 的效果。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08306-m2-reasoning)。

### [Advancing Multimodal LLMs by Large-Scale 3D Visual Instruction Dataset Generation](https://arxiv.org/abs/2507.08513v1)

有真值的渲染输入不保证合成输出保留几何；源内对照、人工保真和独立数据集分别读。 [原文证据与 owner 比较](../_sources/daily-20250715/REVIEWS.md#08513-ultimate3d)。

### [One-Pass to Reason: Token Duplication and Block-Sparse Mask for Efficient Fine-Tuning on Multi-Turn Reasoning（v2）](https://arxiv.org/abs/2504.18246v2)

Replacement #490 新增训练实测；原方法已见 v1。较深对话在所测打包路径受益，浅轮切片反慢，实测 1-Pass 还多用约 33% GPU 峰值内存。数学 loss 等价不证明质量一致或端到端收益。 [原文版本差异与 owner 比较](../_sources/daily-20250715/REVIEWS.md#250418246v2-one-pass-to-reason)。

### [Drowning in Documents: Consequences of Scaling Reranker Inference（v2）](https://arxiv.org/abs/2411.11767v2)

新增表量化了从小候选池有益到最大池反落的实验比例；不同一阶段检索和 listwise 对照不是同一代价。 [版本、分母及 owner 比较](../_sources/daily-20250715/REVIEWS.md#241111767v2-drowning-in-documents)。

### [Sampling from Your Language Model One Byte at a Time（v2）](https://arxiv.org/abs/2506.14123v2)

前缀切分合法、逐步保证合法与整段一次性条件化并不等价。新增附录明确了边界，但同版 Eq. (5) 与正文冲突，不作长期采用。 [版本、公式冲突及 owner 比较](../_sources/daily-20250715/REVIEWS.md#250614123v2-sampling-one-byte-at-a-time)。

### [StarDojo: Benchmarking Open-Ended Behaviors of Agentic Multimodal LLMs in Production-Living Simulations with Stardew Valley（v2）](https://arxiv.org/abs/2507.07445v2)

附表澄清两个模型身份对应的单轮费用；不重计任务机制，也不按历史费用推实际生产成本。 [两版归因比较](../_sources/daily-20250715/REVIEWS.md#250707445v2-stardojo)。

## 5. 缺口与下一步

**本窗可执行项已处理。** 49 项候选、重要修订、分层排除、Books 决策及四处实际书稿通过独立复核。字节采样 Eq. (5) 与本版正文冲突，ReMix v3 MATH500 图文倍率冲突；各限于记录差异，不许作正面采用依据。仅有能定点解决这些冲突的作者勘误或原始实验记录才重开对应主张。

**本窗终态保留项：访问或外部材料限制。** 混元是用户停查，不是待恢复的外部材料；本轮误访问结果隔离，不再访问或重开任何该源入口。Meta 第 7 页经作者两次直开与主会话标准工具复核均超时，已有站域有界替代但未恢复该段。只在找到覆盖 07-14 的正常可访问官方历史索引或同窗官方档案时解封，不反复重试、不写零命中。Z.ai Research 官方目录超时，以允许访问的 07-14 带日期目录或相同范围官方历史快照重开来源覆盖。OpenReview ICML 的论坛公开日期原件遇 HTTP 403/验证，以正常可读的官方论坛历史记录或机构带日期同稿为准；不阻塞 R3 已可由精确 v1 支撑的标准审阅。上述缺口不支持正面证据、Books 或无遗漏断言，且不妨碍其他来源继续。

**窗外线索。** Anthropic 07-15 公布安全评价（本日仅核日期，不使用攻击内容）；2507.08944、2507.09019 的官方日程和登记将 arXiv 公告限于北京时间 07-15，另日处理，不影响 07-14 的候选分母，也不更改旧日期。

## 6. 复核

复核者：主会话非报告作者（首批、尾批及日级验收）；Avicenna（前 45 项、四处实际 Books 写后）
结论：通过

见[独立验收](../_sources/daily-20250715/REVIEW_20261122.md)：独立复取公告、核 14 个每日源和 2 个触发源的实际边界、49 个候选的证据及 Books、具名强信号排除和分层普通排除。未无差别重读 620 条。已修正 `08017` 的排除表述和字节采样的 Books 处置，外部限制及受限结果隔离。

机械校验：`validate_research.py --report`、本地链接、空白及 49 项候选和证据的一一对应均通过。机械检查不替代语义验收。
