# Daily Research — 2025-02-28

**规范：** V3
**窗口：** 2025-02-27 ～ 2025-02-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:45:10+08:00

## 1. 结论

本窗最有长期价值的三项结果，分别改变三个不能由单一数字推断的设计选择：GRPO 的参考惩罚值与反传方向不一定代表同一个 KL；多草稿的单位置最大接受率受候选**联合**采样律约束；从 dense 转 MoE 时保留 warm start 和让专家在长预算下分化，不必靠同一种初始化。Books 已将这三点分别写入 Ch33、Ch48 和 Ch21。

DeepSeek Day 4 新公开的是流水 reference wrapper、冗余专家放置程序和限定条件的 profiler 工件，不是同一 V3 原理再次首发。GPT‑4.5 与 o3-mini (high) 在不同测试上的相对排序翻转，能说明比较边界，不能从不同训练/推理预算倒因果。

已审阅 51 个唯一家族：4 个机构发布或工件、37 个 arXiv v1、10 个重要修订事件。Books 整合 3 项，已有覆盖 1 项，其余仅报告。榜单计数、主题切片与候选数分开；若干机构历史切片及 COMET 首正文日期等保留不支撑无遗漏。

## 2. 来源覆盖

查询、停止位置、日期计算与代表性排除见[当日原始记录](../_sources/daily-20250228/DISCOVERY.md)。首批准入及后续证据由独立复核者检查。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/)、[正式 release notes](https://help.openai.com/en/articles/9624314-model-release-notes) 定点查 02-27 GPT‑4.5 及同家族系统卡。 | 已检查 | 只采用官方日标，不补推时分；不采用风险测试的操作细节。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 检视 02-27 近窗 Claude、可靠性和 Agent；回查 [02-27 Research 快照定位](https://web.archive.org/web/20250227115137/https://www.anthropic.com/research)。 | 受阻 | 现站和索引未恢复覆盖全窗口的近窗连续技术切片。 |
| SRC-GOOGLE-AI | [DeepMind Blog 2 月块](https://deepmind.google/blog/page/8/)、[Publications 第 3 页 02-26～03-05](https://deepmind.google/research/publications/page/3/) 与 [Google Research Publications](https://research.google/pubs/)；定点核 02-27 HCI 文章。 | 受阻 | DeepMind 公开条目有结果；未恢复 Google Research 该日连续目录。指定单家族暂停，不访问、不镜像。 |
| SRC-META-AI | [Meta AI Blog 第 6 页](https://ai.meta.com/blog/?page=6) 近窗 02-28 Sevilla/Llama 与 [FAIR Research](https://ai.meta.com/research/) 技术切片，原始合著稿另从当窗 arXiv 核。 | 受阻 | Blog 是非连续精选，现站未到该日可核完整研究切片。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 模型/多模态块；日期跨北京 02-25 02:00:04 的 QwQ-Max 预览至 03-06 00:00:04 的 QwQ-32B。 | 已检查 | 点列公告区间，不把索引缺项外推到全网。 |
| SRC-DEEPSEEK | [官网 News](https://www.deepseek.com/en/news/) 与 [Day 4 固定树](https://github.com/deepseek-ai/open-infra-index/blob/bf880385d0a6aca2b68ee7d59862c9b5b1369ef0/README.md#day-4---optimized-parallelism-strategies)；核 DualPipe/EPLB/profiling 当日树和已有 V3 技术说明。 | 已检查 | 限制在 Day 4；开源工件增量不授原理首发或生产性能。 |
| SRC-MOONSHOT | [Kimi 技术 Blog](https://platform.kimi.com/blog) 02-19 MoBA 至 03-03 Muon；[MoonshotAI](https://github.com/MoonshotAI) 只以 Moonlight/MoBA 为近窗版本线索。 | 受阻 | 可定位官博相邻条目；未恢复 02-27 连续机构级研究工件目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停完整来源及明确相关或不可分离材料；未直接访问、搜索或镜像。 | 受阻 | 需用户恢复授权；不计覆盖。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released) 以模型、架构、Agent 定点向旧日期检查。 | 受阻 | 可见目录未到目标窗。 |
| SRC-BYTEDANCE-SEED | [官方论文 p60 与技术 Blog p20](../_sources/daily-20250228/DISCOVERY.md#seed-目录著录与正文归属) 跨 02-27；论文 ID194、120 两条著录，技术 Blog 该切片无当日项。 | 受阻 | SuperGPQA 有早公开；COMET arXiv 必在次日，尚缺当日 Seed/会议可读核心正文的发布原件。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 与 [研究页](https://ernie.baidu.com/zh/research/) 的技术切片，按文心模型、MoE 与训练/推理定点。 | 受阻 | 可见目录晚于本窗，没有该日连续历史记录。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 与 [第一代 MiMo 工件](https://github.com/XiaomiMiMo/MiMo)；目标日早于该来源的公开项目。 | 不适用 | 不代表小米其他研发。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术 Blog](https://agent.minimax.io/docs/techblog)，核近窗 [Image-01](https://www.minimax.io/news/image-01) 的 02-28 官方日期。 | 受阻 | Image-01 窗外；现存目录未恢复该窗历史切片。 |
| SRC-ARXIV | [官方 cs/new 历史快照](https://web.archive.org/web/20250228000325id_/https://arxiv.org/list/cs/new) 页标 02-27，末项 846；按 12 类主题比新稿、跨列及重要修订原件。 | 已检查 | 464/62/320 是宽榜段数，不是当日新论文或候选。使用同义与有界标题补漏。 |
| SRC-OPENREVIEW | COMET 触发定点核 [正式论文](https://openreview.net/pdf/ccd25e02b7cad74fad8a896270a71a7da60c6147.pdf)；不扫 OpenReview 会议全站或指定暂停家族。 | 受阻 | 正式稿支持材料身份，不支持目标窗根稿的公开日期；与 Seed 同一保留项。 |
| SRC-MLSYS | 仅据 COMET Seed 指向的 MLSys 2025 venue 定点核 [正式论文](https://openreview.net/pdf/ccd25e02b7cad74fad8a896270a71a7da60c6147.pdf)。 | 受阻 | 会后正式正文不能充目标当日根稿；同一缺口不重复请求。 |
| 表外：[Amazon Alexa+](https://www.aboutamazon.com/news/devices/new-alexa-tech-generative-artificial-intelligence) | 技术页 HTML 公开字段折合北京 02-27 00:46:17；只核相对较早直播的新增路由与工具接口证据。 | 已检查 | 未新增到可采的路由算法、调用状态契约或可比时延证据。 |
| 表外：[Physical Intelligence](https://www.pi.website/research/hirobot) | 按 arXiv Hi Robot 反查作者对应技术页和作者公告的 UTC 字段，合并同一材料家族。 | 已检查 | 表外定点证据，不扫每周入口。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing GPT‑4.5](https://openai.com/index/introducing-gpt-4-5/) | 2025-02-27 | 同一发布表展示非思考基础模型与 high-effort 模型随任务交换领先，不能以单一智能轴排序。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：该次发布的有界证据。 |
| [DualPipe](https://github.com/deepseek-ai/DualPipe/blob/ebe10fcefea58f8ca3efd0e549a6c1524ed8063c/README.md) | 2025-02-27 | 给双向流水重叠交付可读调度及自定义模块重叠接口，首次可审计的是实现而非算法。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：参考调度与框架接口，不是完整生产实现。 |
| [Expert Parallelism Load Balancer (EPLB)](https://github.com/deepseek-ai/EPLB/blob/636fdc0a3e0918b24d9379bb80cbf10e734b94ad/README.md) | 2025-02-27 | 把已有冗余专家思想落实成两种 placement 模式与可核映射，负载估计仍在 artifact 之外。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立的放置程序，不含生产负载预测或迁移。 |
| [Profiling Data in DeepSeek Infra](https://github.com/deepseek-ai/profile-data/blob/de0b460f9d5abee8ea5c88666e4b0a4f72ce0201/README.md) | 2025-02-27 | 给同一旧方案的 overlap 公开训练与 prefill 的狭义观察口径，显式排除被隐藏的阶段。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：理想均衡负载的局部测量工件。 |
| [MixLLM: Dynamic Routing in Mixed Large Language Models](https://arxiv.org/html/2502.18482v1) | 2025-02-27 | 用同一请求嵌入估各备选模型的质量与成本，再在延迟上限内决策并吸收反馈。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Deciphering Functions of Neurons in Vision-Language Models](https://arxiv.org/html/2502.18485v1) | 2025-02-27 | 将神经元跨模态激活分类与其解释能否预测视觉激活拆开检验。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [FCoT-VL:Advancing Text-oriented Large Vision-Language Models with Efficient Visual Token Compression](https://arxiv.org/html/2502.18512v1) | 2025-02-27 | 给视觉 token 压缩器做师生重对齐，再测细粒度文档任务的质量折损。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [What is the Alignment Objective of GRPO?](https://arxiv.org/html/2502.18548v1) | 2025-02-27 | 组内相对偏好与 frozen-sampling 的参考 KL 梯度共同决定响应级稳态。 2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#更新约束正则归约与-clipping-是不同设计轴) |
| [Scalable Best-of-N Selection for Large Language Models via Self-Certainty](https://arxiv.org/html/2502.18581v1) | 2025-02-27 | 以整个词表分布相对均匀分布的偏离做候选打分，区别字符串投票与所采 token 的似然。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Longitudinal Analysis of GPU Workloads on Perlmutter](https://arxiv.org/html/2502.18680v1) | 2025-02-27 | 以逐 GPU、逐时间的指标拆开作业内空间失衡、时间不均和突发性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [MPO: An Efficient Post-Processing Framework for Mixing Diverse Preference Alignment](https://arxiv.org/html/2502.18699v1) | 2025-02-27 | 固定单目标策略后以对数线性混合和 mirror descent 选择多目标权重。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Bridging Critical Gaps in Convergent Learning: How Representational Alignment Evolves Across Layers, Training, and Distribution Shifts](https://arxiv.org/html/2502.18710v1) | 2025-02-27 | 用不同不变性与训练中间点区分相似表示、训练终点和分布迁移。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [M-ANT: Efficient Low-bit Group Quantization for LLMs via Mathematically Adaptive Numerical Type](https://arxiv.org/html/2502.18755v1) | 2025-02-27 | 把数制选择细到量化组，并把动态 KV 组的数据类型编码带入 PE 解码计算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Reward Shaping to Mitigate Reward Hacking in RLHF](https://arxiv.org/html/2502.18770v1) | 2025-02-27 | 把奖励模型绝对分值换成同 prompt 参考分值差上的有界偏好。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [M2-omni: Advancing Omni-MLLM for Comprehensive Modality Support with Competitive Performance](https://arxiv.org/html/2502.18778v1) | 2025-02-27 | 以不同训练阶段分别处理模态样本量失衡与验证损失进度失衡。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Towards Optimal Multi-draft Speculative Decoding](https://arxiv.org/html/2502.18779v1) | 2025-02-27 | 固定前缀的多候选联合律决定目标保真下的接受上限，验证器再决定与上限的差。 2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-结构必须同时优化-coverage-与-verification-waste) |
| [ANPMI: Assessing the True Comprehension Capabilities of LLMs for Multiple Choice Questions](https://arxiv.org/html/2502.18798v1) | 2025-02-27 | 测无题干选项先验，再把相对提升与绝对选项似然分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Language Models Grow Less Humanlike beyond Phase Transition](https://arxiv.org/html/2502.18802v1) | 2025-02-27 | 拆开阅读时间拟合峰值、训练中 attention 结构突现与独立任务学习。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Sliding Window Attention Training for Efficient Large Language Models](https://arxiv.org/html/2502.18845v1) | 2025-02-27 | 训练时联合改变滑窗内门控与位置偏置，而非给已有全注意模型只换窗口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [A Theoretical Perspective: How to Prevent Model Collapse in Self-consuming Training Loops](https://arxiv.org/html/2502.18865v1) | 2025-02-27 | 将跨轮合成训练的误差拆成递推敏感度与每轮泛化项，保真数据占比条件化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Learning to Generate Structured Output with Schema Reinforcement Learning](https://arxiv.org/html/2502.18878v1) | 2025-02-27 | 细分 JSON 语法与 schema 规则，训练中以细粒度 validator 分开奖励。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [On Pruning State-Space LLMs](https://arxiv.org/html/2502.18886v1) | 2025-02-27 | 以多个 SSM 检验结构裁剪的迁移失败，区别状态/头与投影剪法。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [From Hours to Minutes: Lossless Acceleration of Ultra Long Sequence Generation up to 100K Tokens](https://arxiv.org/html/2502.18890v1) | 2025-02-27 | 在超长输出分开 self-draft 权重复用、草稿 KV 裁剪与抑制循环生成。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [VEM: Environment-Free Exploration for Training GUI Agent with Value Environment Model](https://arxiv.org/html/2502.18906v1) | 2025-02-27 | 离线预测长程 state/action value 给策略训练，而不把下一状态画面当模拟真值。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Sparse Alignment Enhanced Latent Diffusion Transformer for Zero-Shot Speech Synthesis](https://arxiv.org/html/2502.18924v1) | 2025-02-27 | 给 latent speech DiT 稀疏对齐边界，而不是完全隐式学习或锁死每个音素时长。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [(Mis)Fitting: A Survey of Scaling Laws](https://arxiv.org/html/2502.18969v1) | 2025-02-27 | 用重拟合展示训练范围、公式、损失和优化器可改变推导出的模型/数据比例。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [GenTool: Enhancing Tool Generalization in Language Models through Zero-to-One and Weak-to-Strong Simulation](https://arxiv.org/html/2502.18990v1) | 2025-02-27 | 把尚无合适工具、工具新增或变强与 query 未见分开监督和验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [The Sharpness Disparity Principle in Transformers for Accelerating Language Model Pre-Training](https://arxiv.org/html/2502.19002v1) | 2025-02-27 | 用分块 sharpness 解释统一 LR 的受限点，实际用固定模块倍率调整 AdamW。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Distilling Reinforcement Learning Algorithms for In-Context Model-Based Planning](https://arxiv.org/html/2502.19009v1) | 2025-02-27 | 不局限于模仿源算法的渐进决策，同时拟合环境动态并在上下文规划。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Voting or Consensus? Decision-Making in Multi-Agent Debate](https://arxiv.org/html/2502.19130v1) | 2025-02-27 | 尽量固定辩论配置、只变决策协议，考察轮数和投票/共识的任务依赖。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Isolating Language-Coding from Problem-Solving: Benchmarking LLMs with PseudoEval](https://arxiv.org/html/2502.19149v1) | 2025-02-27 | 以同题有无伪代码比较解题与目标语言实现两种失败。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases](https://arxiv.org/html/2502.19249v1) | 2025-02-27 | 在同架构中变预预训练语法与基线，区分学会结构和简单多练 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Can RLHF be More Efficient with Imperfect Reward Models? A Policy Coverage Perspective](https://arxiv.org/html/2502.19255v1) | 2025-02-27 | 把冻结候选奖励引出的 policy 当可选探索分布，校正源质量未知时的转移风险。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Drop-Upcycling: Training Sparse Mixture of Experts with Partial Re-initialization](https://arxiv.org/html/2502.19261v1) | 2025-02-27 | 密集 checkpoint 转 MoE 时按同一中间轴部分重置并保留补集，比较原样复制与部分重置在不同训练预算下的取舍。 2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#专家化模块化与更新边界) |
| [Efficient Federated Search for Retrieval-Augmented Generation](https://arxiv.org/html/2502.19280v1) | 2025-02-27 | 在多索引的 query fan-out 前估计各源相关性，分别核查通信与最终答案。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Rethinking LLM Unlearning Objectives: A Gradient Perspective and Go Beyond](https://arxiv.org/html/2502.19301v1) | 2025-02-27 | 从梯度影响分开核验目标删除与非目标保留，不让单一遗忘分数掩盖效用损失。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Agentic Reward Modeling: Integrating Human Preferences with Verifiable Correctness Signals for Reliable Reward Systems](https://arxiv.org/html/2502.19328v1) | 2025-02-27 | 从通用偏好分离事实和硬约束核验，检验是否选对验证器的边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [I Know What I Don't Know: Improving Model Cascades Through Confidence Tuning](https://arxiv.org/html/2502.19335v1) | 2025-02-27 | 直接训练小模型按错误概率分离已掌握与应转交样本，而不只上线调阈值。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [DataMan: Data Manager for Pre-training Large Language Models](https://arxiv.org/html/2502.19363v1) | 2025-02-27 | 将可解释的数据评分和领域分类引入长预算选料，并实测 PPL 与 ICL 不一致。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Can Language Models Falsify? Evaluating Algorithmic Reasoning with Counterexample Creation](https://arxiv.org/html/2502.19414v1) | 2025-02-27 | 同一编程题把合成解答和证伪近正确解答分开测，暴露验证未必更容易。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：被测对象和条件下的证据。 |
| [Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://arxiv.org/html/2502.19417v1) | 2025-02-27 | 让慢 VLM 消费人类中途修正并给短语言子任务，快 VLA 继续消费当前观测与动作。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#通用语言推理不是每次低层动作调用的必经接口) |
| [Linear Combination of Saved Checkpoints Makes Consistency and Diffusion Models Better](https://arxiv.org/html/2404.02241v3) | 2025-02-27 | 附加保存权重合并的强凸 SGD 理论与 LoRA、text-to-image 外推检查。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [Faster Diffusion via Temporal Attention Decomposition](https://arxiv.org/html/2404.02747v3) | 2025-02-27 | 加列已蒸馏少步模型收益有限，以及 FID 改善不保证提示词对齐。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [AiSAQ: All-in-Storage ANNS with Product Quantization for DRAM-free Information Retrieval](https://arxiv.org/html/2404.06004v2) | 2025-02-27 | 加入多 server 索引切换与 DRAM/SSD 复制成本对照。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [Threshold Filtering Packing for Supervised Fine-Tuning: Training Related Samples within Packs](https://arxiv.org/html/2408.09327v2) | 2025-02-27 | 新增 pack 内距离的诊断，区分完全随机、最近邻与有阈值邻居。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [Learning Harmonized Representations for Speculative Sampling](https://arxiv.org/html/2408.15766v3) | 2025-02-27 | 在原草稿对齐机制上新增训练步数与显存/速度的独立成本账。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [Subtle Errors Matter: Preference Learning via Error-injected Self-editing](https://arxiv.org/html/2410.06638v2) | 2025-02-27 | 增加逻辑与编程域外对照，界定局部数学错步偏好训练可能迁移的范围。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [Movie Gen: A Cast of Media Foundation Models](https://arxiv.org/html/2410.13720v2) | 2025-02-27 | 新增有无文本条件的音频训练/推理组合消融，拆开感知质量与影音提示对齐。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [Sparsing Law: Towards Large Language Models with Greater Activation Sparsity](https://arxiv.org/html/2411.02335v2) | 2025-02-27 | 以新增 2.4B 训练与专用稀疏执行检查规模、精度容差与可兑现稀疏的连接。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [On Many-Shot In-Context Learning for Long-Context Evaluation](https://arxiv.org/html/2411.07130v2) | 2025-02-27 | 新增 sample learning ratio 等控制，区分相似少数示例与全体归纳。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |
| [MoE-CAP: Benchmarking Cost, Accuracy and Performance of Sparse Mixture-of-Experts Systems](https://arxiv.org/html/2412.07067v2) | 2025-02-27 | 新增稀疏度、带宽/内存与目标 TPOT 的可行工作区对照，而非首次提出 S-MBU。 重要修订，不重复评分 | 深入完成 | 仅报告：仅采新增证据。 |

## 4. 证据与知识整合

### [Introducing GPT‑4.5](https://openai.com/index/introducing-gpt-4-5/)

官方 2025-02-27 research preview 的附录：GPT‑4.5 比 GPT‑4o 提高 MMMLU 与 AIME；对 o3-mini (high) 则 MMMLU 高、AIME ’24 明显低。任务与 effort 不同，论文未公开模型大小、预训练/后训练配额、可比输出 token、硬件、服务 SLO 或因果消融；不能把差异归给单一 scaling 变量。系统卡仅核同发布标记及作者评价范围，不保留风险测试的操作细节，也不附历史价格或订阅营销。

### [DualPipe](https://github.com/deepseek-ai/DualPipe/blob/ebe10fcefea58f8ca3efd0e549a6c1524ed8063c/README.md)

初日树 README 的 8 stages / 20 microbatches 示例和 bubble、参数、activation 开销表，明确示例使用者须为真实 module 实现 overlapped_forward_backward；不能把通用示例视为完整生产重现。V3 既有双向流程和重叠思路，本窗仅收该可实现外壳及新增接口证据。

### [Expert Parallelism Load Balancer (EPLB)](https://github.com/deepseek-ai/EPLB/blob/636fdc0a3e0918b24d9379bb80cbf10e734b94ad/README.md)

初日 README 的 hierarchical/global 分支与 rebalance_experts 接口：节点数能整除 expert groups 时先按组分节点，再复制/装箱到卡，否则全局复制装箱；逻辑/物理映射只支持按输入负载推导规划，未交付预测与动态迁移控制面。副本驻留、拓扑误配与负载漂移仍支付代价，无端到端公平性或尾延迟保证。

### [Profiling Data in DeepSeek Infra](https://github.com/deepseek-ai/profile-data/blob/de0b460f9d5abee8ea5c88666e4b0a4f72ce0201/README.md)

初日树给 PyTorch Profiler JSON 与图：训练 EP64/TP1、4K、每 chunk 4 个 MoE 层，无 PP 通信；Prefill EP32/TP1、4K、每卡 16K tokens、两微批。作者模拟完全平衡 MoE；该树 decode JSON 标未就绪，故只记说明，不采用其任何 trace 或生产性能结论。额外同步、路由偏斜、I/O 与其他并发均未覆盖。

### [MixLLM: Dynamic Routing in Mixed Large Language Models](https://arxiv.org/html/2502.18482v1)

§3.4–3.6 把质量/输出成本预测、受约束单模型选择、反馈再训练分开；§4.1–4.3 和 Fig. 4 比固定模型、OptLLM 与全询 oracle。作者的质量/价格点绑定其候选 API、质量评判与延时阈值；反馈漂移测试不等生产在线因果验证。

### [Deciphering Functions of Neurons in Vision-Language Models](https://arxiv.org/html/2502.18485v1)

§3.2–3.3 先在各神经元的高激活样本标记视觉/文本响应，再比较视觉解释与模拟图像响应；§4.4–4.7 还检验层分布、解释与裁剪。LLaVA 及附录另一 VLM 的观测只支持被测输入、top-N 与生成式解释者下的探针，未证神经元具有唯一普适语义。

### [FCoT-VL:Advancing Text-oriented Large Vision-Language Models with Efficient Visual Token Compression](https://arxiv.org/html/2502.18512v1)

§3.1、表 1/3 区分卷积压缩、同体系自蒸馏、后续数据/模型合并；InternVL2 2B/8B 下与 FastV 等对照，DocVQA、InfoVQA 仍有细节损失。50%/75% 视觉 token 压缩不等端到端同比节省，新的训练和模型合并不能不计。

### [What is the Alignment Objective of GRPO?](https://arxiv.org/html/2502.18548v1)

§1.3、§2.2 Eqs. 7–10：old=current 且不对已采分布反传时，点式惩罚期望值可等于当前对 reference 的 KL，但单纯形上的期望更新等价于反向 KL。§2.3 Eq.11–13 与 §3.3 是由策略自身组偏好所决定的固定点；非零奖励方差的大组极限把 β 乘上当前奖励标准差。忽略 clipping 的响应级分析不证明有限组、多次复用或逐 token 训练的收敛。

整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#更新约束正则归约与-clipping-是不同设计轴)；实际章节改动已由非写入者独立对读。

### [Scalable Best-of-N Selection for Large Language Models via Self-Certainty](https://arxiv.org/html/2502.18581v1)

§3.2–3.4 衡量均匀参考到模型分布的 KL 并跨位置聚合；§5–6 比按 token 似然、自洽、重排序与加权投票，也检查开放候选。读取词表分布需要 logits，N 次采样不消失；分值不能替代校准或外部正确性。

### [Longitudinal Analysis of GPU Workloads on Perlmutter](https://arxiv.org/html/2502.18680v1)

§3–4 用 LDMS/DCGM 与 Slurm 对齐、10 秒采样；§6–8 区分 GPU 有 kernel 活跃、SM active/stalled 等不同分母，比较机器学习与 HPC 作业的画像。样本是 2023 年 Perlmutter 单集群，分类与计数器是代理，不识别 LLM 具体算子或尾延迟。

### [MPO: An Efficient Post-Processing Framework for Mixing Diverse Preference Alignment](https://arxiv.org/html/2502.18699v1)

§3.1–3.4 先归一奖励后再构建 MaxMin / 多目标组合；§4 分别在情感/简洁和 helpful assistant 评价。节省从头对齐不等免去多个 policy 的推理驻留，新增偏好仍需重新择权；偏好胜率依赖作者使用的 ChatGPT 评判。

### [Bridging Critical Gaps in Convergent Learning: How Representational Alignment Evolves Across Layers, Training, and Distribution Shifts](https://arxiv.org/html/2502.18710v1)

方法比较线性回归、正交 Procrustes 与 permutation；Figures 2/5 对同架构异种子的 CIFAR100/ImageNet 网络及 17 个 OOD 集，早期相似性较快形成、后层 OOD 差异更多。参照是视觉网络和指标的不变性，不推出任意基础模型在跨模态收敛。

### [M-ANT: Efficient Low-bit Group Quantization for LLMs via Mathematically Adaptive Numerical Type](https://arxiv.org/html/2502.18755v1)

§III–V 先以组尺度展示组内分布异质，按组系数改变格点，并用校准方差为 KV 选择系数；§VI–VII 的 systolic PE 与实时量化单元联合评估。量化误差、离线校准、元数据、动态编码和专用硬件均有成本，作者加速/能效来自被测加速器方案，不是通用 GPU 吞吐。

### [Reward Shaping to Mitigate Reward Hacking in RLHF](https://arxiv.org/html/2502.18770v1)

§3–4 的 bounded、居中与饱和形状有对照；Gemma2-2B / Llama3-8B 在 UltraFeedback-Binarized、HH-RLHF 比变换基线，分别看代理奖励和 AlpacaEval 胜率曲线。只是被测训练期、参考池和 judge 的缓解证据，并未证明任意奖励不可投机。

### [M2-omni: Advancing Omni-MLLM for Comprehensive Modality Support with Competitive Performance](https://arxiv.org/html/2502.18778v1)

§3.1–3.3 和表 11/12 分开 pretrain 的 step/样本权重、instruction tuning 的验证 slope 自适应损失权重、以及文本能力回归；研究对象是具体统一序列模型与多阶段训练。调整数据/测试条件不同，不能把全部 omni 与竞品差直接归给动态权重或宣称线上流式延时。

### [Towards Optimal Multi-draft Speculative Decoding](https://arxiv.org/html/2502.18779v1)

§3.3 Eq.8 的运输对偶把固定前缀的下一个 token 化成最紧词表子集约束：所有候选都进子集的概率超出 target 对该子集的质量时，超额必须走候选外校正；§4 只对有结构的候选律给快速求界，§6 的近似验证对照依赖采样配置。区分 §2.3 要逐轮重归一的采样律与 §4.2 的可计算特殊构造；不把率界写成全树接受或服务 TPS。

整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-结构必须同时优化-coverage-与-verification-waste)；实际章节改动已由非写入者独立对读。

### [ANPMI: Assessing the True Comprehension Capabilities of LLMs for Multiple Choice Questions](https://arxiv.org/html/2502.18798v1)

§3/5/6 比无 prompt、PMI、NPMI、长度归一等口径，显示选择题可从选项本身获得线索；ANPMI 用 prior surprisal 归一相对增益。该度量对模板、断词、无提示分布敏感，不能视为真实语义理解的唯一测量。

### [Language Models Grow Less Humanlike beyond Phase Transition](https://arxiv.org/html/2502.18802v1)

§4 的 Pythia checkpoint 相关性与 §5 的局部 head 操作不能独自确认因果；§6 在小 GPT-2 上抑制训练中句法结构，部分读时拟合保留同时句法分数下降，复制抑制是混合结果；§9 报 MECO 反例。只说明心理测量与 LM 能力不可共用一个尺度。

### [Sliding Window Attention Training for Efficient Large Language Models](https://arxiv.org/html/2502.18845v1)

§3–4.4 组合 sigmoid、ALiBi/RoPE 与窗口；表 3 的 activation/位置消融说明只换 sigmoid 可能反退。长上下文任务证据依赖窗口、深度、斜率和训练模型；不作对 full attention 的普遍替代。

### [A Theoretical Perspective: How to Prevent Model Collapse in Self-consuming Training Loops](https://arxiv.org/html/2502.18865v1)

§4 的递推稳定框架依赖有界损失、学习器稳定性与合成分布；§5 对 ICL 中的特定问题设定再给界。固定比例条件不能移到任意 LLM 重训、质量筛选、教师变化或不满足稳定性的分布。

### [Learning to Generate Structured Output with Schema Reinforcement Learning](https://arxiv.org/html/2502.18878v1)

§3.4/§4/§5 区分格式、类型、pattern 和逃逸测试；SchemaBench 做 schema-only 与任务答案双重约束，比较 RL 与被测基线。学到更高有效率仍有错，不能替代运行时 validator、语义/权限守卫或 constrained decoder。

### [On Pruning State-Space LLMs](https://arxiv.org/html/2502.18886v1)

§3 处理 state、head、merging 与 WANDA；表 1/2 和 Fig.2 中 WANDA 在数个模型温和裁剪较稳，Mamba-2-2.7B 尤其对 OutProj 敏感，结构化方法退化更分散。只报告准确/困惑度，不把非结构零值当运行时提速。

### [From Hours to Minutes: Lossless Acceleration of Ultra Long Sequence Generation up to 100K Tokens](https://arxiv.org/html/2502.18890v1)

§2–3 与表 3/4 比 self-draft、缓存动态维持、重复 penalty 及基线；测串行的 20K–100K 输出、LLaMA/Qwen 指定规模，另比接受率与耗时。拒绝修正仍相对于论文实际 target/penalty 配置，不能从标题推广为未改解码律、并发线上 SLO 或无限上下文。

### [VEM: Environment-Free Exploration for Training GUI Agent with Value Environment Model](https://arxiv.org/html/2502.18906v1)

§3.2–3.4 冻结离线 value 模型给候选动作打分，理论依赖离线支持覆盖与 value 误差；§4 Android-in-the-Wild 的离线/在线评价比较不同训练信号。训练少交互不表示部署零环境、可执行动作不会失效或在未知 UI 安全。

### [Sparse Alignment Enhanced Latent Diffusion Transformer for Zero-Shot Speech Synthesis](https://arxiv.org/html/2502.18924v1)

§3.2 和 §4 的多项对照区分显式稀疏边界、piecewise flow 与多条件 CFG：只限制边界约束下的可行路径，用被测朗读语料检验 WER、SIM、主观自然度。额外对齐、codec 与声学/口音条件成本仍在，不由采样步数推真实系统时延。

### [(Mis)Fitting: A Survey of Scaling Laws](https://arxiv.org/html/2502.18969v1)

§3–7 用 Chinchilla 重构/Porian 数据和作者实验改变 fit 设置，给出细节披露协议；实证重拟合而非只汇集论文。只在相应曲线与尺度范围内修正比较节奏，未找到 universal exponent 或对任何大规模区间的外推。

### [GenTool: Enhancing Tool Generalization in Language Models through Zero-to-One and Weak-to-Strong Simulation](https://arxiv.org/html/2502.18990v1)

§2–4 用已知与未知工具/请求四象限构造替换，分阶段训练工具排名与选用；§6 表 1/2 有零样本基线和 ranking 消融。工具合成与判分来自论文的有限目录，比较并非相同训练费，不等真实 API 执行、幂等或权限正确。

### [The Sharpness Disparity Principle in Transformers for Accelerating Language Model Pre-Training](https://arxiv.org/html/2502.19002v1)

§3.2/§4 区分分块 Hessian 顶特征估计与全网络实际更新；§5/§6 试调模块倍率，在 GPT-2/LLaMA 0.12B–1.1B、OpenWebText/MiniPile 对照 AdamW 与 Adam-mini。曲线中的等 loss 步数改善不是 fleet 墙钟，Adam-mini 状态节省不归 LR 本身；大模型/其他配方须重校准。

### [Distilling Reinforcement Learning Algorithms for In-Context Model-Based Planning](https://arxiv.org/html/2502.19009v1)

§4 由 Transformer 同时预测 policy/dynamics，§5 表 1 与 Fig. 2 对照 Darkroom 系列及 Meta-World ML1，§6 比较去掉规划和不同 teacher。少环境步数依赖所测动态与搜索；训练数据、模型误差和测试期规划代价不会消失。

### [Voting or Consensus? Decision-Making in Multi-Agent Debate](https://arxiv.org/html/2502.19130v1)

§3–4 切换七种协议，分别比较知识与推理任务；StrategyQA 控定 agent 数再增加轮次时并非单调改善。模型、通信图和题型固定/有限；不能把小样本比较推广为可靠的多 Agent 真值聚合。

### [Isolating Language-Coding from Problem-Solving: Benchmarking LLMs with PseudoEval](https://arxiv.org/html/2502.19149v1)

§3–4 提供同题的已给解法条件，与直接从问题生成程序比较；Python 与 Rust 的阻塞相对位置不一样，但不同伪代码容量及抽样会影响效果，§8 报单一伪代码样本和部分质量不足。只采用测量拆分，不用它认证通用编程能力。

### [Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases](https://arxiv.org/html/2502.19249v1)

§3–6 用 k-Shuffle Dyck、自然语言及随机/局部统计保留的基线，并对 formal 阶段取得的 attention head 子网做受限干预。作者 1B/约 1.6B token 结果与句法迁移依赖任务、模型和训练阶段，不能外推成所有结构数据都省预训练预算。

### [Can RLHF be More Efficient with Imperfect Reward Models? A Policy Coverage Perspective](https://arxiv.org/html/2502.19255v1)

§3–4 对 KL 正则目标分析 policy coverage 与 suboptimality，在有界奖励及算法条件下混合探索与在线更新；§6 表 1 用摘要任务的 UCB 式近似版对照 iterative-DPO 及固定最好/最差奖励。不把理论 regret 保证授给实际 DPO 或跨任务模型。

### [Drop-Upcycling: Training Sparse Mixture of Experts with Partial Re-initialization](https://arxiv.org/html/2502.19261v1)

§3.2.1 Fig. 2 对每个专家选择中间维度，gate/up/down 三个矩阵用同一组索引，各矩阵按相应旧切片统计重抽并保留补集。§5.1–5.4 比从头、原样复制、噪声与分支再混合；早期迁移与长 token 预算后斜率取舍真实但依赖配方，专化证据也不证明普遍容量/在线 SLO。

整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#专家化模块化与更新边界)；实际章节改动已由非写入者独立对读。

### [Efficient Federated Search for Retrieval-Augmented Generation](https://arxiv.org/html/2502.19280v1)

§3.2 以轻量分类器筛索引源，§4.3–4.5 在 MIRAGE/MMLU 比全问索引、通信与 RAG 准确；top-10 与 top-32 的路由召回不同。被筛掉的来源可能含唯一证据，问得更少不保证相同证据覆盖、分布漂移或尾延迟。

### [Rethinking LLM Unlearning Objectives: A Gradient Perspective and Go Beyond](https://arxiv.org/html/2502.19301v1)

§3–5 / 表 1：作者把更新对样本/阶段/模型层的效果分开分析，在 TOFU 与保留正则下有些遗忘指标改善伴一般效用损伤；局部梯度和基准替代项不是删除证书。只保留防御审计区分，不采用生成/抽取样本、隐私攻击或规避步骤。

### [Agentic Reward Modeling: Integrating Human Preferences with Verifiable Correctness Signals for Reliable Reward Systems](https://arxiv.org/html/2502.19328v1)

§3–4 由 Router 选择事实/遵循性检查，judge 合成偏好与额外证据；表 2 用单评分步骤与 oracle 选证消融，§5 比 Best-of-N/DPO。核对者和检索不是全可验证真值，oracle 不能代表在线路由；多模型、工具和评判开销仍要计。

### [I Know What I Don't Know: Improving Model Cascades Through Confidence Tuning](https://arxiv.org/html/2502.19335v1)

§3 的 Gatekeeper loss 单独调节正确率与 deferral 信号；§4.2 在 Gemma 2B/7B 对照无调优、uncertainty prompt/Answer N，并对解码置信与阈值做比较。改变小模型可能牺牲裸分，固定转接成本及真实延迟另验。

### [DataMan: Data Manager for Pre-training Large Language Models](https://arxiv.org/html/2502.19363v1)

§3–5 比 pointwise 策略、来源与多准则，SlimPajama 衍生数据按标准选 30B token、训练 1.3B；表列手工/既有质量评分与均匀采样，PPL 变化不必对应 ICL。外部评分、抽样引入的数据分布与推断成本不会随更少预训 token 消失。

### [Can Language Models Falsify? Evaluating Algorithmic Reasoning with Counterexample Creation](https://arxiv.org/html/2502.19414v1)

§4 的 324 个竞赛程序样本有可验证反例；§5 表 1 将有无候选正确解和执行反馈作为特定实验条件，多种模型发现反例仍显著弱于解题能力估计。只采一般竞赛评价，不复现攻击、漏洞或针对真实系统的测试。

### [Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://arxiv.org/html/2502.19417v1)

§4.1–4.4 的层级策略、异频率与合成交互数据，§5 比 flat VLA、GPT-4o 高层和人工 oracle，区分 Instruction Accuracy 与 Task Progress；每任务/方法 20 次且人工盲评。无证据授予开放环境可用性或安全保证；Ch26 已有快慢分工与异常交接。

### [Linear Combination of Saved Checkpoints Makes Consistency and Diffusion Models Better](https://arxiv.org/html/2404.02241v3)

核 v2 §3/§5 与 v3 §3.1、§5.4–5.5；理论依赖强凸、步长和二阶有界等条件，不能外推深扩散损失。LoRA 与图像生成额外实验仍耗 checkpoint 读取、权重候选搜索和度量，不重新收旧搜索法。

### [Faster Diffusion via Temporal Attention Decomposition](https://arxiv.org/html/2404.02747v3)

v2 已有 §6 的 LCM、Adaptive Guidance、DeepCache，不当新增；v3 Limitations 与附录 H 明列高度少步时进一步 MAC 节省有限及对齐可能回落：同一采样加速要把文本约束与 FID 分测。该局部退化不证明所有任务必须禁用。

### [AiSAQ: All-in-Storage ANNS with Product Quantization for DRAM-free Information Retrieval](https://arxiv.org/html/2404.06004v2)

v2 §4.5 表 5 与正文新增 3 台 Lustre 存储机、6 查询容器、SIFT1B 对照及载入成本；把邻居 PQ 移到盘以减 DRAM，但盘上索引随度数复制，不等总资源、尾延迟或生产 RAG 净省。

### [Threshold Filtering Packing for Supervised Fine-Tuning: Training Related Samples within Packs](https://arxiv.org/html/2408.09327v2)

v1 已有公平与效率对照；v2 附 D.1–D.2 增按 embedding 的 pack 内距离和图表诊断，可检查布置是否确实介于相同/随机之间。代理反映选入样本非真实长上下文迁移，阈值与 packing 的训练/抽样效应仍需分账。

### [Learning Harmonized Representations for Speculative Sampling](https://arxiv.org/html/2408.15766v3)

v2 未含下列追加对照；v3 附 A.8 Figs.9–11 用单 H800、batch 2、四种 LLaMA target、按作者等同 EAGLE-2 开销的 Align-1 作参照，多对齐步数降低 batches/s、增加 GPU 内存。即使 decode 结构不变也不表示离线准备免费。

### [Subtle Errors Matter: Preference Learning via Error-injected Self-editing](https://arxiv.org/html/2410.06638v2)

v2 新 §3.5 表 4 在两种 7B–8B instruct base 上加 ZebraLogic、MBPP 与 HumanEval，按数据和评判口径与原模型、DPO 比。是特定域外测试而非普遍能力或反例生成证书；未把 v1 自编辑重计。

### [Movie Gen: A Cast of Media Foundation Models](https://arxiv.org/html/2410.13720v2)

v2 §6.4.2 表 37–38 为 Movie Gen Audio 增了 1B 有/无字幕训练并在推理有/无 prompt 的对照；部分对齐指标改善与主观质量走势不同。仅新切片，旧视频模型与架构不重收；含不确定性，不解释为普遍字幕收益。

### [Sparsing Law: Towards Large Language Models with Greater Activation Sparsity](https://arxiv.org/html/2411.02335v2)

v2 §4 按允许 PPL 上浮看可替换 neurons，§6 用设定宽深比、ReLU、约 800B 训练数据的 2.4B 作扩展例并比 PowerInfer 与 llama.cpp。稀疏率、训练成本、执行器不同；不能把倍率单归模型或推广到 GPU/部署。

### [On Many-Shot In-Context Learning for Long-Context Evaluation](https://arxiv.org/html/2411.07130v2)

v1 已区分检索和全上下文；v2 §5.1 给比例诊断并在 §6 扩失败切片，分类局部选择与全样本的 scaling 不能共用一条 many-shot 曲线，对真实文档检索的外推留待专测。

### [MoE-CAP: Benchmarking Cost, Accuracy and Performance of Sparse Mixture-of-Experts Systems](https://arxiv.org/html/2412.07067v2)

v1 已提出两种 sparsity-aware utilization；v2 §4.1 Figs.4–5、§5.2–5.3 给单卡 A100/A6000、batch 1、MATH 上把模型工作点落到目标 TPOT 条件。图形缩约不是测到所有专家分布或服务队列，不能替代运行时确认。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言；仅在对应原件或授权变化后定点重开。

- **本窗终态保留：COMET [Seed 条目](https://seed.bytedance.com/en/public_papers/comet-fine-grained-computation-communication-overlapping-for-mixture-of-experts)。** Seed p60 ID120 与详情页都标 02-27，详情核心只公开摘要、唯一正文链接指向 arXiv。已查 [arXiv v1](https://arxiv.org/abs/2502.19811v1)、[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2502.19811) 和 [MLSys 正式稿](https://openreview.net/pdf/ccd25e02b7cad74fad8a896270a71a7da60c6147.pdf)：按 arXiv 规则，v1 最早为 02-28T01:00:00Z，`arxiv.content` `findable` 的 `registered` 为 02-28T03:01:28Z，边界都在北京时间 02-28；不能判定另一 Seed/会议正文是否在本窗已经公开。只在取得本日可读同核心 PDF、机构档案或有公开权限/日期的会议根稿时重开本家族；不作本窗证据或 Books，不改次日归属。
- **本窗终态保留：机构历史目录。** Anthropic、Google Research、Meta FAIR、Moonshot、智谱、百度及 MiniMax 的当窗限定技术切片未能由当前目录/近窗原件完全恢复（边界见 §2）。接受该机构目标日官方快照、带公开日期的历史 feed，或具名同主题作者原件；只重开相应来源一行。不得用现站缺证断言当天没有材料。
- **用户暂停项。** 腾讯混元完整来源及明确相关/不可隔离材料、Google/OpenReview 的单个指定家族不访问、不镜像、不采用；只有恢复授权才定点重开指定切片。

窗外线索：[MiniMax Image-01](https://www.minimax.io/news/image-01) 官方标 2025-02-28；不是本日报正文，也不代写其归属日。 [SuperGPQA](https://arxiv.org/abs/2502.14739v1) 已见 02-21 官方公开列表，Seed 02-27 是重复著录，不重开本日。

## 6. 复核

复核者：主会话（非本日报作者）；Ch21、Ch33、Ch48 的实际正文由本日报作者（非写入者）独立对读。

结论：通过

核对 14 个日源及实际触发入口、公告的主题过滤与停止位置，逐项复核 51 个家族的当窗归属、版本、证据及去处，共 38 项标准、13 项深入。分层抽查通用云边调度、行业应用、发布重述、评价混杂、同名早稿及重要修订线索，未把快照条目全数当成已审材料。补入可核的 HASS v3 附录训练开销，回正 Day 4 工件为 6 分标准审阅，明确同一约束下可核的上线前边界；Hi Robot 合并作者发布和同窗论文，COMET 只保留精确日期缺口。检查 Ch26 的实际现有快慢层交接；三处实写段落已按精确 v1 对读机制、相邻论证和适用条件，无其他写回。V3、候选与证据映射、本地链接和空白检查通过；外部保留项不作无遗漏声明。
