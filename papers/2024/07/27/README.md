# Daily Research — 2024-07-27

**规范：** V3
**窗口：** 2024-07-26 ～ 2024-07-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:20:11+08:00

## 1. 结论

本窗两条已落书的设计选择：按 head 错相分片时，位置联合覆盖并不保证单头密集读取，是否能少驻留取决于未来回读；固定存储字节时，增加样本数和降低单样本保真度可以交换，但这不是固定算力划分。Elastic Cache 的邻桶均值、LoRA-Pro 的一阶更新、视觉类比的分阶段失效均只采纳原版限定结论。

本窗 51 个独立家族通过贡献筛选并完成原版或必要修订差额审阅：34 个标准、17 个深入，后者含 12 个重要修订。2 个落入 Books，其余按受限证据仅报告。原榜共 342 New、35 Cross、234 Replacement，是未按项目范围筛选的列表条数，不是候选数。旧日缺件与授权暂停项已隔离，不支撑全覆盖断言；本日报已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [新闻 RSS](https://openai.com/news/rss.xml) 的 7 月段；按原 GMT 字段换算。最近邻 SearchGPT 是 07-25 08:00 北京时间，RBR 亦窗外。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与[官网 Newsroom 历史索引](https://www.anthropic.com/news?subjects=alignment) 定点核模型、安全证据与 Agent；07-17 至 08-01 的现有邻项未见本窗具名发布。 | 受阻 | Research 历史旧切片未恢复；Newsroom 邻项不能替代。
| SRC-GOOGLE-AI | [Research 7 月索引](https://research.google/blog/2024/07/) 和 [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)，对 AlphaProof 与 Alchemist 查原公告；后者 07-26 博文重述旧正文。 | 已检查 | 无 |
| SRC-META-AI | [Meta AI Publications](https://ai.meta.com/research/) 与官网原事件；Llama 3.1 07-23、[SAM 2 官方新闻](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/) `2024-07-29T22:45:28Z` → 北京时间 07-30，均窗外。X-CLR 的日期边界见 §4。 | 已检查 | 无 |
| SRC-QWEN | [原博客](https://qwenlm.github.io/blog/)的 RSS、[作者论文列表](https://qwenlm.github.io/publication/)与 7 月模型目标；Qwen2 正文已先发，Qwen2-Math 官方 08-08。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方变更表](https://api-docs.deepseek.com/updates/)定位 07-24、07-25、08-02；[V2 作者仓库](https://github.com/deepseek-ai/DeepSeek-V2)核阶段。07-25 API 更新不是本窗新机制。 | 已检查 | 无 |
| SRC-MOONSHOT | [官方平台更新日志](https://platform.kimi.com/blog/posts/changelog)历史段及[官方组织最早仓库](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=8)；2024-04-19 至 07-30 的目录间隔无 07-26 新模型仓。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户暂停：未访问该来源，不采用不可分割材料；不计入覆盖判断。 | 受阻 | 只有用户恢复授权才重开本窗切片。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，辅以 [GLM-4 官方更新](https://github.com/zai-org/GLM-4#project-updates)、开发者发布目录；历史仓库的 06-05/18 不是本窗。 | 受阻 | 未恢复 07-26 Research 的当日目录或等价作者档。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers) 2024 日期页至 `0→20→40`，及 Blog 中英文目录历史段；定位 07-29 ByteCheckpoint 窗外。 | 受阻 | 英文原响应 47/52；中文通道无有效日期切片，博客也没有覆盖当日。 |
| SRC-BAIDU-ERNIE | [正式技术博客](https://ernie.baidu.com/blog/zh/)及[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)，转查[千帆官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024-07 段；所见不是历史技术正文全档。 | 受阻 | 未恢复历史技术发布切片；平台日志不替代博客。 |
| SRC-XIAOMI-MIMO | [MiMo 正式仓库](https://github.com/XiaomiMiMo/MiMo) 对应 [GitHub 元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 的创建时间 2025-04-26，为历史窗后出现的来源。 | 不适用 | 无 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术目录与 [08-31 官方历史发布](https://www.minimax.io/news/3-billion-interactions)；按 2024-07 主题定点核查，所见无具名当窗事件。 | 受阻 | 未恢复当日中英文技术归档，不作零命中。 |
| SRC-ARXIV | [当日 CS 原榜与筛选记录](../_sources/daily-20240727/DISCOVERY.md)，New/Cross/Replacement 三段；主线分类有界主题检索、相关题名补检、按 ID/事件归并，CCoE 已跳过撤回 `v2` 并比较有效 `v1/v3`。 | 已检查 | 无 |
| SRC-OPENREVIEW | ICML 会期触发，仅核[已发布正式批次](https://proceedings.mlr.press/v235/)与 Apple 日程的相关工作坊旧稿身份；用户暂停的条目和替代路径未访问。 | 受阻 | 仅授权暂停条目隔离，不影响会期和已查条目的日期判断。 |
| SRC-USENIX | ServerlessLLM 修订触发，[OSDI ’24 正文已经于 07-10 起公开](https://www.usenix.org/conference/osdi24/technical-sessions)；对照的是同一篇，不作全届扫描。 | 已检查 | 无 |
| 表外：[Apple Machine Learning Research](https://machinelearning.apple.com/updates/apple-at-icml-2024) | 7 月 26 日会期定点核对相关作者全文；日程不是新论文发布。 | 已检查 | 无 |
| 表外：[AMEX 作者资料](https://huggingface.co/datasets/Yuxiang007/AMEX) | 核 06-22 样例、07-26 部分数据及 07-28 起续传；不将仓库创建日/初始样例或部分分卷作当日整包 release。 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Efficient LLM Training and Serving with Heterogeneous Context Sharding among Attention Heads](https://arxiv.org/html/2407.17678v1) | 2024-07-26 | 远距全读成本高 → head 按固定错相远区分片且限未来读集 → 分开验访问覆盖、状态驻留和 kernel；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择) |
| [Efficient Inference of Vision Instruction-Following Models with Elastic Cache](https://arxiv.org/html/2407.18121v1) | 2024-07-26 | 逐出未保邻近内容 → Prefill 锚桶均值、Decode 固定点剔除 → 与同预算 eviction 比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 VLM 对照不提升现有压缩/分相原则 |
| [LoRA-Pro: Are Low-Rank Adapters Properly Optimized?](https://arxiv.org/html/2407.18242v1) | 2024-07-26 | 固定 rank 不固定有效步 → 使当前一阶投影接近 dense 梯度 → 分开评价 rank 和优化几何；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch30 已讲有限步双线性项、因子与投影，v1 工程细节不采用 |
| [KiVA: Kid-inspired Visual Analogies for Testing Large Multimodal Models](https://arxiv.org/html/2407.17773v1) | 2024-07-26 | 合分掩盖错误环节 → 将类别/精确变化/迁移分阶段 → 评审视觉类比时分别读分母；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体小样本诊断；不外推通用认知成因 |
| [Scaling Training Data with Lossy Image Compression](https://arxiv.org/html/2407.17954v1) | 2024-07-26 | 容量约束不只看算力 → 固定字节时联合选样本数和保真度 → 不把默认无损当唯一基线；3 + 2 + 2 = 7 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#从论文曲线到工程容量规划) |
| [Transformers on Markov Data: Constant Depth Suffices](https://arxiv.org/html/2407.17686v1) | 2024-07-26 | 把 k 当深度下界过强 → FFN 支持单头三层表示 k-gram → 不把 attention-only 下界套给完整 Transformer；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 k 阶源表示构造 |
| [AMEX: Android Multi-annotation Expo Dataset for Mobile GUI Agents](https://arxiv.org/html/2407.17490v1) | 2024-07-26 | 把 GUI 动作失败分成屏幕功能、可操作元素和多步监督缺口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [ReDiFine: Reusable Diffusion Finetuning for Mitigating Degradation in the Chain of Diffusion](https://arxiv.org/html/2407.17493v1) | 2024-07-26 | 把单轮图质和后续自消费失真分开；condition drop 与采样 CFG 随步调整；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [SFPrompt: Communication-Efficient Split Federated Fine-Tuning for Large Pre-Trained Models over Resource-Limited Devices](https://arxiv.org/html/2407.17533v1) | 2024-07-26 | 在客户端前后段间先做本地损失更新，再对选中样本执行会通信的中段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Exploring Domain Robust Lightweight Reward Models based on Router Mechanism](https://arxiv.org/html/2407.17546v1) | 2024-07-26 | 比较 reward 专家放在同模型、多个独立模型或共享基座的路由适配器三种状态边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Coupling Speech Encoders with Downstream Text Models](https://arxiv.org/html/2407.17605v1) | 2024-07-26 | 让可微语音 exporter 先对齐 1-best 文本 embedding，再连接未适配的翻译模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Unsqueeze CLS Bottleneck to Learn Rich Representations](https://arxiv.org/html/2407.17671v1) | 2024-07-26 | 对单全局 CLS 聚簇的语义压缩，增加局部软目标与多级蒸馏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Enhancing Agent Learning through World Dynamics Modeling](https://arxiv.org/html/2407.17695v1) | 2024-07-26 | 把 demo 抽取的候选行动约束交给观察验证，再允许在线修订局部策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Advancing Multi-Modal Sensing Through Expandable Modality Alignment](https://arxiv.org/html/2407.17777v1) | 2024-07-26 | 缺完整多传感器配对时，以逐个匹配的模态塔和保留旧对齐训练代替全齐数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Very Large-Scale Multi-Agent Simulation in AgentScope](https://arxiv.org/html/2407.17789v1) | 2024-07-26 | 把远程 actor 的依赖和等待抽象成 placeholder，集中编排却允许互不依赖的任务先运行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Demystifying Verbatim Memorization in Large Language Models](https://arxiv.org/html/2407.17817v1) | 2024-07-26 | 用可控续训隔离样本重复、checkpoint 与可测记忆，推翻‘容易定位单一记忆权重’的默认解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Unified Lexical Representation for Interpretable Visual-Language Alignment](https://arxiv.org/html/2407.17827v1) | 2024-07-26 | 改用公开词表上的稀疏坐标对齐图文，分开惩罚高频无义坐标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [DragText: Rethinking Text Embedding in Point-based Image Editing](https://arxiv.org/html/2407.17843v1) | 2024-07-26 | 在图像 latent 已移动后继续绑定固定文本会拖停；联合更新文本条件并约束偏移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Scaling A Simple Approach to Zero-Shot Speech Recognition](https://arxiv.org/html/2407.17852v1) | 2024-07-26 | 以罗马化声学输出加目标词典替代为每种零样本语言重新训练声学标签；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [HG-PIPE: Vision Transformer Acceleration with Hybrid-Grained Pipeline](https://arxiv.org/html/2407.17879v1) | 2024-07-26 | 若串行 token 流瓶颈不同，将注意力与其余 ViT stage 放入不同粒度的 FPGA pipeline；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Amortized Posterior Sampling with Diffusion Prior Distillation](https://arxiv.org/html/2407.17907v1) | 2024-07-26 | 将同一类观测反复做逆问题采样的费用，换成条件 flow 的预先训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Guided Latent Slot Diffusion for Object-Centric Learning](https://arxiv.org/html/2407.17929v1) | 2024-07-26 | 用 caption 引导的生成图及对应语义 mask 缓解 slot 落在局部部件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Relating the Seemingly Unrelated: Principled Understanding of Generalization for Generative Models in Arithmetic Reasoning Tasks](https://arxiv.org/html/2407.17963v1) | 2024-07-26 | 把长度外推边界由模型位置编码移到任务结构与进制相容性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [How to Train the Teacher Model for Effective Knowledge Distillation](https://arxiv.org/html/2407.18041v1) | 2024-07-26 | 教师的目标从 top-1 提升重新对齐到概率估计误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [X-Sample Contrastive Loss: Improving Contrastive Learning with Sample Similarity Graphs](https://arxiv.org/html/2407.18134v1) | 2024-07-26 | 用样本间软相似图替代只把增强对或同类当正例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Unlocking Tokens as Data Points for Generalization Bounds on Larger Language Models](https://arxiv.org/html/2407.18158v1) | 2024-07-26 | 不用假装 token IID；以 martingale 条件风险替代文档数界中的有效样本口径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [PianoMime: Learning a Generalist, Dexterous Piano Player from Internet Demonstrations](https://arxiv.org/html/2407.18178v1) | 2024-07-26 | 把只有视频的手指轨迹经 retarget、仿真专家再蒸馏为分层控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Exploring Scaling Trends in LLM Robustness](https://arxiv.org/html/2407.18213v1) | 2024-07-26 | 拆开尺寸收益和显式防御收益；未防护模型放大并不自行获得可靠性；2 + 2 + 2 = 6 | 深入完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://arxiv.org/html/2407.18219v1) | 2024-07-26 | 靠 prompt 重试不稳定 → 收集模型自己失败所到状态并训练修订 → 比单轮同样本预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [RegionDrag: Fast Region-Based Image Editing with Diffusion Models](https://arxiv.org/html/2407.18247v1) | 2024-07-26 | 以点拖拽反推区域开销大；显式源/目标区域可直接搬运每步 latent；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Self-Training with Direct Preference Optimization Improves Chain-of-Thought Reasoning](https://arxiv.org/html/2407.18248v1) | 2024-07-26 | 伪标签教师本身制约自训练；先做正确/错误轨迹的偏好训练再生成下一轮标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照支持限定工作点，不改写通用机制 |
| [Robust Adaptation of Foundation Models with Black-Box Visual Prompting](https://arxiv.org/html/2407.17491v1) | 2024-07-26 | 重要修订，不重复评分：对 2023 黑盒提示需额外 encoder 前向的问题，以 PCA 低成本编码替代 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [ReCorD: Reasoning and Correcting Diffusion for HOI Generation](https://arxiv.org/html/2407.17911v1) | 2024-07-26 | 2 + 2 + 2 = 6；将人—物交互姿态和位置纠错显式拆开，于去噪期修正重叠区域 | 标准完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [BetterDepth: Plug-and-Play Diffusion Refiner for Zero-Shot Monocular Depth Estimation](https://arxiv.org/html/2407.17952v1) | 2024-07-26 | 2 + 2 + 2 = 6；用已有全局深度和扩散局部细化分责；训练时先全局对齐再屏蔽局部错误的监督面积 | 标准完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [The Geometry of Queries: Query-Based Innovations in Retrieval-Augmented Generation](https://arxiv.org/html/2407.18044v1) | 2024-07-26 | 2 + 2 + 2 = 6；检索侧提前索引问句，收益需按‘像索引问法’与故意偏离分开测 | 标准完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [HVM-1: Large-scale video models pretrained with nearly 5000 hours of human-like video data](https://arxiv.org/html/2407.18067v1) | 2024-07-26 | 2 + 2 + 2 = 6；同来源视频上分开时空预测与图片重建；别把所有改善都归给第一人称数据 | 标准完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [PEFT-U: Parameter-Efficient Fine-Tuning for User Personalization](https://arxiv.org/html/2407.18078v1) | 2024-07-26 | 2 + 2 + 2 = 6；同输入允许不同用户标注；比较个体适配需用按用户宏平均与等参数小对照 | 标准完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [FreeInit: Bridging Initialization Gap in Video Diffusion Models](https://arxiv.org/html/2312.07537v2) | 2024-07-26 | 重要修订，不重复评分：对旧版只靠时间相似性可能偏爱过度平滑，增设运动分布和迭代成本反证 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [3D Diffuser Actor: Policy Diffusion with 3D Scene Representations](https://arxiv.org/html/2402.10885v3) | 2024-07-26 | 重要修订，不重复评分：在原 3D action diffusion 上新增输入深度噪声的失效区间 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [InternVideo2: Scaling Foundation Models for Multimodal Video Understanding](https://arxiv.org/html/2403.15377v2) | 2024-07-26 | 重要修订，不重复评分：修订突出 unmasked token 重建，并新增问题条件进入 Stage-3 QFormer 对域外任务不利的控制 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [The Larger the Better? Improved LLM Code-Generation via Budget Reallocation](https://arxiv.org/html/2404.00725v2) | 2024-07-26 | 重要修订，不重复评分：基本模型容量与重复采样权衡不变，但新增 Llama-3 与可用 verifier 情形检验可迁移性 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [AgentKit: Structured LLM Reasoning with Dynamic Graphs](https://arxiv.org/html/2404.11483v2) | 2024-07-26 | 重要修订，不重复评分：把既有动态 DAG 的允许写入域明确为不能追改已经执行的依赖顺序 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [Vision language models are blind](https://arxiv.org/html/2407.06581v4) | 2024-07-26 | 重要修订，不重复评分：已有低层视觉反例外，追加线宽/位置与单任务微调对照，缩小可泛化结论 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [Regurgitative Training: The Value of Real Data in Training Large Language Models](https://arxiv.org/html/2407.12835v2) | 2024-07-26 | 重要修订，不重复评分：新增固定比例对照，检查相同绝对 synthetic 数量对不同规模基线有不同稀释比例 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [Data Mixture Inference: What do BPE Tokenizers Reveal about their Training Data?](https://arxiv.org/html/2407.16607v2) | 2024-07-26 | 重要修订，不重复评分：新增训练分布偏移验证，发现加大参考数据量不一定改善审计误差 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [Harmonic LLMs are Trustworthy](https://arxiv.org/html/2404.19708v2) | 2024-07-26 | 重要修订，不重复评分：新增模型/标注后检验黑盒输出局部稳定性是否还能区分真实质量 | 深入完成 | 仅报告：受限对照与版本差额，不替代现有机制 |
| [Revisiting Machine Unlearning with Dimensional Alignment](https://arxiv.org/html/2407.17710v1) | 2024-07-26 | 输出层指标可能误判遗忘；改用持出可分性与保留/遗忘子空间的对照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：验证防御/模型设计的局部边界 |
| [Banyan: Improved Representation Learning with Explicit Structure](https://arxiv.org/html/2407.17771v1) | 2024-07-26 | 用跨句共享树替代每句独立归纳，配合对角消息传递并隔离对比损失的伪负例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：验证防御/模型设计的局部边界 |
| [Lightweight Language-driven Grasp Detection using Conditional Consistency Model](https://arxiv.org/html/2407.17967v1) | 2024-07-26 | 将条件迭代姿态生成改为条件一致性路径，在同一抓取评价同时看延迟与匹配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：验证防御/模型设计的局部边界 |
| [Understanding and Mitigating the Threat of Vec2Text to Dense Retrieval Systems](https://arxiv.org/html/2402.12784v2) | 2024-07-26 | 重要修订，不重复评分：纠正原复现实验仅处理输出层的不足，新增独立数据划分审计 | 深入完成 | 仅报告：验证防御/模型设计的局部边界 |
| [Dr. Jekyll and Mr. Hyde: Two Faces of LLMs](https://arxiv.org/html/2312.03853v4#S4) | 2024-07-26 | 重要修订，不重复评分：对早期防御展示增模型和误拒绝边界，输出拒绝不等于安全 | 深入完成 | 仅报告：验证防御/模型设计的局部边界 |

## 4. 证据与知识整合

### [Efficient LLM Training and Serving with Heterogeneous Context Sharding among Attention Heads](https://arxiv.org/html/2407.17678v1)

[原版审阅](../_sources/daily-20240727/EVIDENCE.md#s²-attention联合可见性不等于全连接)。联合覆盖不是 dense 等价，底部两层仍 dense。写入的只有访问图与未来不再读取才可物理减驻留，未采用性能普遍值。

### [Efficient Inference of Vision Instruction-Following Models with Elastic Cache](https://arxiv.org/html/2407.18121v1)

[原版审阅](../_sources/daily-20240727/EVIDENCE.md#elastic-cache原始提示和追加解码使用不同策略)。邻桶平均不是 softmax 等价；单 A100 的给定 batch/长度结果不替代并发或尾延迟。

### [LoRA-Pro: Are Low-Rank Adapters Properly Optimized?](https://arxiv.org/html/2407.18242v1)

[原版审阅](../_sources/daily-20240727/EVIDENCE.md#lora-pro当前一阶更新和有限步训练轨迹分开)。v1 定理和紧邻正文的 Sylvester 谱条件符号不一致；后续 v3 修订不回填，这也是本项从标准加深到只核该点的原因。

### [KiVA: Kid-inspired Visual Analogies for Testing Large Multimodal Models](https://arxiv.org/html/2407.17773v1)

[原版审阅](../_sources/daily-20240727/EVIDENCE.md#kiva诊断看出变化和迁移规则之间的断点)。跨域类别命中才进入后续问法，分项分母和随机水平不能互换；人和模型协议不完全相同。

### [Scaling Training Data with Lossy Image Compression](https://arxiv.org/html/2407.17954v1)

[原版审阅](../_sources/daily-20240727/EVIDENCE.md#存储缩放控制总字节不控制训练-flops)。采纳字节可行域和任务/codec 扫描，不采用固定压缩率或把固定字节说成相同 FLOPs。

### [Transformers on Markov Data: Constant Depth Suffices](https://arxiv.org/html/2407.17686v1)

[原版审阅](../_sources/daily-20240727/EVIDENCE.md#markov-transformers固定层数是表示构造不是训练或全历史上界)。分开存在性、受限训练复现和自然文本；维度/精度开销不因为深度常数而消失。

### [AMEX: Android Multi-annotation Expo Dataset for Mobile GUI Agents](https://arxiv.org/html/2407.17490v1)

§3–5 Figs.2–3/Tables 4–5 同时标记坐标、功能描述和动作链；SPHINX-GUI 加 AMEX 在 AitW 部分切片提升，而仅用 AitW 训练转测 AMEX 明显掉分。这支持分离定位和规划故障，不是实时任意 App 完成率；有 GPT 生成描述和 App/设备人口限制。六月官方仓库公开的是同家族样例，见来源记录；本次审的是全文而不是整包 release。

### [ReDiFine: Reusable Diffusion Finetuning for Mitigating Degradation in the Chain of Diffusion](https://arxiv.org/html/2407.17493v1)

§3–5 Fig. 2/4–6 测 pretrained T2I 逐轮生成再微调；首轮 FID 与第 K 轮相对退化是两个指标。扫十类候选因素，CFG 会改变退化轨迹；ReDiFine 同时更新 conditional/unconditional 路径并调 CFG。在 Pokémon、CelebA-1k 等短链有不同作用，不能证明无限递归不坍塌。

### [SFPrompt: Communication-Efficient Split Federated Fine-Tuning for Large Pre-Trained Models over Resource-Limited Devices](https://arxiv.org/html/2407.17533v1)

§3–4 Tables 2–3 服务器持中段，客户端先绕开中段本地训练，再裁样本和执行 split，减少穿切点来回的次数。CIFAR 与传统联邦、split 联邦对照支持局部资源比较；激活可见、客户端采样偏差和异构真实网并未获得隐私证明或通用端到端节费保证。

### [Exploring Domain Robust Lightweight Reward Models based on Router Mechanism](https://arxiv.org/html/2407.17546v1)

§3–5 Tables 2–3，DeBERTaV3 多域 preference 分类五个 seed。独立模型路由的部分域更好、共享 adapter/内部专家节模型参数；域间奖励标尺、错路由、未知域和 RL 后策略质量不能由标注对准确率或参数量推出。

### [Coupling Speech Encoders with Downstream Text Models](https://arxiv.org/html/2407.17605v1)

§2–3 Tables 2–5，在共享 source SentencePiece 的条件下，用 L2 对齐离散 1-best 对应 embedding，训练时可反传语音侧。MuST-C En-De 对照中冻结/未域适配 MT 有收益，而 MT 已增量适配时优势消失；‘不差’是所测初始化/对照，不能从 L2 拟合单独推出任意输入下的准确率保证。

### [Unsqueeze CLS Bottleneck to Learn Rich Representations](https://arxiv.org/html/2407.17671v1)

§3–5 通过同图子区域分层抽样、共享 projector 和额外 CLS 目标保留较细粒度事物；ViT-S/16 与 SSL 基线的 ImageNet 线性/少样本和检测分割结果不总同向。只支持小规模 ViT 设置下对细粒度任务分开评价，不授更大模型或域外视觉不变性。

### [Enhancing Agent Learning through World Dynamics Modeling](https://arxiv.org/html/2407.17695v1)

§3–4 Figures 3–4/Tables 1–2 对 Crafter 比同 GPT-4o/五 seed 下 SPRING、人工规则和组件消融；记录规则精确率与任务回报。文字规则是观测不足条件下的工作假设，不是可任意 rollout 的真实环境状态，也未证明跨游戏泛化。

### [Advancing Multi-Modal Sensing Through Expandable Modality Alignment](https://arxiv.org/html/2407.17777v1)

§3–7 组织旧模态塔、成对对齐、增量新模态与旧 alignment 的目标。六类传感器、八组活动识别数据上比单模态/多模态方法，支持有限传感器组合；新塔和对支持要重新检查，pairwise 对齐不自动完成全局传递，更非 open-world 通用感知。

### [Very Large-Scale Multi-Agent Simulation in AgentScope](https://arxiv.org/html/2407.17789v1)

§3–4 带依赖的占位符表示尚未完成的远端回复，等真正消费再解析；设备数/agent规模的受控模拟说明有界扩展。消息可等待不等副作用幂等、持久 exactly-once 或跨机网络故障恢复；大规模模拟不是同时大模型推理或真实 Agent 可靠性。

### [Demystifying Verbatim Memorization in Large Language Models](https://arxiv.org/html/2407.17817v1)

§3–5 Figures 2–6/表 1–2，Pythia 多 checkpoint 注入后比较重复、打乱和普通语言能力对照；晚 checkpoint 更容易逐字记忆，部分换入未见目标的模型状态仍重现短后继。有限干预不证明不存在局部机制；原有测试通过也不等于遗忘完成。这里只保留隐私评估结论，不记录数据提取或复现流程。

### [Unified Lexical Representation for Interpretable Visual-Language Alignment](https://arxiv.org/html/2407.17827v1)

§3–4 Figs.2/5,T1–2 冻结 DINOv2、适配 Llama2，局部 patch 与文本进入共同 lexical 轴；Flickr30k/COCO 检索和 PatchDis 比较支持受限可检索表示。共享词轴可检查不是因果可解释；对比训练集/规模不同，不能仅把收益归给 sparse 或 overuse penalty。

### [DragText: Rethinking Text Embedding in Point-based Image Editing](https://arxiv.org/html/2407.17843v1)

§3–5 Fig. 4/6、DragBench T1，给 DragDiffusion 等基线增加正则化 text latent 更新。正则强时保语义却可能拖不动，弱时反之；只支持受测局部编辑，不能保证背景/物体身份或与换 prompt 等效。

### [Scaling A Simple Approach to Zero-Shot Speech Recognition](https://arxiv.org/html/2407.17852v1)

§2–3 将 wav2vec 2.0 声学单位映射到罗马化字符串，未见语言用词典搜索，能选用额外 LM。覆盖比较需同语言人口和词典支持；同形映射、语言资源、OOV 与译写歧义限制质量，不能称完全无该语言资源。

### [HG-PIPE: Vision Transformer Acceleration with Hybrid-Grained Pipeline](https://arxiv.org/html/2407.17879v1)

§3–4 将不同算子的可用并行粒度和负载分开分配，避免用同一 pipeline 粒度掩盖瓶颈。作者对专用 FPGA/ViT 与实现基线比较，编译/资源配置和模型精度须固定；不移植为 GPU LLM 的 kernel 倍率。

### [Amortized Posterior Sampling with Diffusion Prior Distillation](https://arxiv.org/html/2407.17907v1)

§3–4 以冻结扩散先验隐式定义 posterior，再使 conditional flow fitting 分布，受测观测族中一次网络评估产生样本。样本近似程度/测量模型可迁移性要另验；NFE 不含训练、条件制作与完整墙钟，保留原后验处理作为观测漂移时的基线。

### [Guided Latent Slot Diffusion for Object-Centric Learning](https://arxiv.org/html/2407.17929v1)

§3–4 复用预训练扩散 decoder 的生成/语义信号，把槽训练在生成视图中。VOC/COCO 目标分解、条件生成和属性对照支持特定生成先验下更偏对象的表示；caption 漏见对象、合成偏差及真实实例身份问题仍在，不是持久世界状态。

### [Relating the Seemingly Unrelated: Principled Understanding of Generalization for Generative Models in Arithmetic Reasoning Tasks](https://arxiv.org/html/2407.17963v1)

§3–4 比较加法、乘法与模运算：可写为位置共享局部规则时相对位置更适配；十进制模 100 不同于模 101。合成算式、GPT 式模型与手工协议支持有限结构假说，不给所有乘法/更长序列一个不可学定理。

### [How to Train the Teacher Model for Effective Knowledge Distillation](https://arxiv.org/html/2407.18041v1)

§4–5 与相应 CE teacher 比对 MSE teacher；CIFAR-100 五次、ImageNet 多种 KD。理论目标成立于估计 Bayes conditional probability 的给定误差和界，并非 MSE teacher 总是更准；迁移到文字 token 序列或语言推理未证。

### [X-Sample Contrastive Loss: Improving Contrastive Learning with Sample Similarity Graphs](https://arxiv.org/html/2407.18134v1)

§3–5 把相似边权用于 contrastive target，使用 ImageNet/CC3M/CC12M，低数据下与 SimCLR/CLIP 对照较强，满规模差额更小。外部 caption/label/教师提供的信息与额外图开销是收益的一部分；质量下降的相似图会传递偏差。[Meta 当前目录](https://ai.meta.com/research/publications/x-sample-contrastive-loss-improving-contrastive-learning-with-sample-similarity-graphs/)标 07-24 且现在指向独立下载，但未发现证明该日已有可公开获取同版本全文的历史快照或有日期的发布原件；工作坊展示也不决定首发。这里按 07-26 可验证的 arXiv 原榜事件入窗；若恢复更早正文，只重开日期归属。

### [Unlocking Tokens as Data Points for Generalization Bounds on Larger Language Models](https://arxiv.org/html/2407.18158v1)

§4–6、App.A，压缩码长与按历史的条件 next-token log-loss 界一起给非空洞结果（GPT2 与部分压缩量化 LLaMA2）。它约束相应上下文/文档重置协议的条件预测风险，不是独立新文档、下游能力或原未压缩 artifact 的证书。

### [PianoMime: Learning a Generalist, Dexterous Piano Player from Internet Demonstrations](https://arxiv.org/html/2407.18178v1)

§3–4 Fig. 2/5/T1，比专家残差 RL 和分层行为克隆，12 段未见曲目的键击 F1 仍有明显缺口。视频能提供视觉监督，不能提供力、触觉或真实闭环安全；结果是仿真固定环境，不外推成任意歌曲、真实机械臂或 VLA 通用策略。

### [Exploring Scaling Trends in LLM Robustness](https://arxiv.org/html/2407.18213v1)

§4–5 比同族 Pythia 不同规模有无防御训练；受控任务上规模的主要收益在显式防御分支，未防护组没有相同趋势。只记防御质量和有/无对照，不记攻击制作、提示或复现。较窄的威胁模型、模型家族和评价条件，不给部署安全保证。

### [Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://arxiv.org/html/2407.18219v1)

§4–6 T1 和 Fig. 6，用多轮离线加权 SFT，把先前回答/可选反馈作为状态；GSM8K/MATH，比较基于提示的修订和单轮自一致。带 oracle 早停与无 oracle 多轮投票分别报告；增加历史 token、teacher 初始化及反复采样均计费，等候选数不等墙钟。

### [RegionDrag: Fast Region-Based Image Editing with Diffusion Models](https://arxiv.org/html/2407.18247v1)

§3–4 Fig.3/T1 用一次反演–去噪轨迹、在多个 timestep 复制 latent 区域并复用自注意力 K/V。DragBench 区域指令有更多先验，速度不能全归 kernel，也不是一次 denoise step；保留目标对齐和非目标区域回归。

### [Self-Training with Direct Preference Optimization Improves Chain-of-Thought Reasoning](https://arxiv.org/html/2407.18248v1)

§3–4 T2–3 以 GSM8K 训练的 Flan-T5-Base/Large 比普通 ST，并评 MultiArith/ASDiv/SVAMP。计算器是另外的条件，不能与模型本身推理相加；按最终答案选中轨迹也不证明每步推理正确或不需可靠外部标签。

### [Robust Adaptation of Foundation Models with Black-Box Visual Prompting](https://arxiv.org/html/2407.17491v1)

§III-A2、§IV Tables II, IV–V，BlackVIP-SE 用 PCA/轻量 decoder 保留输入依赖性，对 CLIP ViT-B/16 做 16-shot 和 3 次重复，测 prompt 前向及训练更新。[2023 CVPR 原机制](https://openaccess.thecvf.com/content/CVPR2023/html/Oh_BlackVIP_Black-Box_Visual_Prompting_for_Robust_Transfer_Learning_CVPR_2023_paper.html)不重算；速度和准确率随 branch/任务变化，外部 API 的真实网络延迟与请求费不能由本地 batch 时长推出。

### [ReCorD: Reasoning and Correcting Diffusion for HOI Generation](https://arxiv.org/html/2407.17911v1)

§3–4 Figure 3–5，粗候选先提姿态，再定位物体并控制扩散 attention 的空间重叠，对 HICO-DET/VCOCO 与 T2I-CompBench 对比。固定数据关系分类器、FID 和文本 proxy 支持局部对齐，不认定物理可交互；VLM 提案、多个粗候选及所有去噪费用都需计。

### [BetterDepth: Plug-and-Play Diffusion Refiner for Zero-Shot Monocular Depth Estimation](https://arxiv.org/html/2407.17952v1)

§3–4 Figure 2、表 2–3，用 synthetic 数据的粗预测与真实深度做 affine alignment，局部 mask 限制误导性的训练样本；在作者所测单目数据上给 MiDaS/DPT 等未重训 refiner 的对照。细节自然不保证真深度或度量尺度，不用于物理状态闭环。

### [The Geometry of Queries: Query-Based Innovations in Retrieval-Augmented Generation](https://arxiv.org/html/2407.18044v1)

§3–5 Tables 2–5 用同 Gemini-Pro/embedding、同返回 k 与 vanilla RAG/HyDE 等比较，Rephrase 明显有利于预写问句，OOD 文件命中的优势较小。只采用对检索表示和评价分布的警示，不采用领域医学结论。句库制作、更新和较大索引仍计费；合成 OOD 也不是自然世界覆盖。

### [HVM-1: Large-scale video models pretrained with nearly 5000 hours of human-like video data](https://arxiv.org/html/2407.18067v1)

§2–3 Figures 2/5，时空 masked autoencoding 与同视频来源的图像 MAE 有对象识别/OOD 差异；与 Kinetics 的短片对照同时换了内容、训练小时和分辨率，只读为分开设计 matched 与不同训练域对照。不采用发展心理学推断。

### [PEFT-U: Parameter-Efficient Fine-Tuning for User Personalization](https://arxiv.org/html/2407.18078v1)

§2–5 Tables 2–3，Flan-T5 与适配器/LoRA/提示对照，另外在 TweetEval 匹配可训参数，有些排名变化不能由参数量单独解释。合成或有限真实人口、历史标签量和切分身份限制通用化，不作为生产用户建模主张。

### [FreeInit: Bridging Initialization Gap in Video Diffusion Models](https://arxiv.org/html/2312.07537v2)

v2 §5.2–5.6 Tables 1–2 在原低频重初始化上补 UCF-101 等 prompt 的 FVD（2048 个生成样本）与运动统计，有限 base model 上一致性改善不全由静止画面解释；FVD 仍是分布 proxy，不能逐片证明物理运动。更多迭代付出完整采样，机制不重记。

### [3D Diffuser Actor: Policy Diffusion with 3D Scene Representations](https://arxiv.org/html/2402.10885v3)

v3 Appendix A.1 T6，RLBench 前视单视角 10 任务、3 seeds、每任务 25 episodes，注入像素反投影后 3D 位置的高斯扰动与 clean 对照。更强扰动下取舍变化是传感器可靠性证据，而不是对真实遮挡、误标定、长时间漂移的保证。

### [InternVideo2: Scaling Foundation Models for Multimodal Video Understanding](https://arxiv.org/html/2403.15377v2)

v1 Stage-1 标题容易暗示目标是被遮住的 token，正文已写恢复可见区域，v2 §3.1 对齐了标题；不是新 objective。真正新增的 §5.4.4 T19 发现给 QFormer 注入问题只在训练已含 NExT-QA 一项更好而域外变差；区分输入融合位置、训练集重叠与能力泛化。

### [The Larger the Better? Improved LLM Code-Generation via Budget Reallocation](https://arxiv.org/html/2404.00725v2)

v2 §2–5、附录 A 增 Llama-3 8B/70B 在 HumanEval/MBPP，区分估算 FLOPs、实测吞吐推得的预算及 pass@k 能力与额外 verifier 的可交付结果。FLOPs 使用固定输入长度估计，批处理作特定假设；比较不是线上 p95，测试用例成功也不自动意味着可靠安全代码。

### [AgentKit: Structured LLM Reasoning with Dynamic Graphs](https://arxiv.org/html/2404.11483v2)

v2 Appendix A 提出检查运行中加边/节点不引入环，也不重解释已执行顺序；§7 同时补了查询与人工设计成本。它改动执行接口的安全约束说明，但不证明持久运行、幂等副作用或并发锁语义，不采用图中任务配方。

### [Vision language models are blind](https://arxiv.org/html/2407.06581v4)

v3 已含单色路径任务；v4 保持旧任务口径而增加附录对两个圆、线宽、距离与姿势等控制及 Bunny 的窄微调测试。局部有训练可修，并非所有视觉关系或底座都可修；不要把同模板提升、预期人类满分和跨所有 VLM 的能力排序混同。

### [Regurgitative Training: The Value of Real Data in Training Large Language Models](https://arxiv.org/html/2407.12835v2)

v2 附录 A 明确比较相同固定比例，附录 D 看 QA 中按模型回答熵排序的质量代理，§3/5 给语料量、源模型及强弱基线背景。这里只采用‘要控制 synthetic 百分比且分质量/多样性’的评价差额，不把熵低视为真实或将有限翻译/QA 结论等同无限递归。

### [Data Mixture Inference: What do BPE Tokenizers Reveal about their Training Data?](https://arxiv.org/html/2407.16607v2)

v2 Appendix A.4 中参考频率分布与 tokenizer 训练人口不齐时出现非单调误差；只保留审计结论：压缩表示披露风险要用独立、匹配的人口检验，不能从拟合给出可信 mix 比例。非公开训练混合没有 gold，无法认证供应方数据事实；不记录推断程序和攻击参数。

### [Harmonic LLMs are Trustworthy](https://arxiv.org/html/2404.19708v2)

v2 的评注、各域结果与局限展示，在所测稳定区间质量代理有相关性，但答得稳定可以稳定地错；新增模型/代码 rubric 不是同口径跨版排名，更不是安全保证。必须保答案核验和独立领域切片。

### [Revisiting Machine Unlearning with Dimensional Alignment](https://arxiv.org/html/2407.17710v1)

§3–5 Tables 1–3 对比原模型、从头排除样本重训与只变化最后分类层的阴性对照。CIFAR/Tiny-ImageNet 上后一组也能通过旧指标但保留表示可分性，因此单一成员测试或忘集准确率不认证删除。子空间/线性 probe 同样不是形式化隐私证明；不整理规避检查操作。

### [Banyan: Improved Representation Learning with Explicit Structure](https://arxiv.org/html/2407.17771v1)

§3–6 Fig. 1/Tables 1–4 分别切换树的共享方式、消息传递和损失；固定小规模语料的多随机初始化中，显式全局归并在多个语义切片优于每句树。结果有文本树构造开销，也不证明少量非 embedding 参数等于总训练成本或替代通用 Transformer。

### [Lightweight Language-driven Grasp Detection using Conditional Consistency Model](https://arxiv.org/html/2407.17967v1)

§III–IV T1–2 把 RGB+文本进入融合条件并训练相应 consistency path；GraspAnything 同检测口径比较不同步数及 LGD。指标是抓取框的 IoU、角度成功率，不是真实闭环成功；语言条件不可靠仍会选错对象，作者局部出处不足以给机器人安全/全系统实时保证。

### [Understanding and Mitigating the Threat of Vec2Text to Dense Retrieval Systems](https://arxiv.org/html/2402.12784v2)

v1 已指出 GTR-base 误取表示层。v2 §3/Table 1 新揭示所用 NQ validation 有约一半与 train 重叠，并把过滤 holdout 与作者 checkpoint 单列；原评估高值不能当新文档泄露率。应把 embedding 当敏感派生数据，限制导出，独立验资源与隐私；不采用恢复技术或 attack settings，也不从受测配置签发保密保证。

### [Dr. Jekyll and Mr. Hyde: Two Faces of LLMs](https://arxiv.org/html/2312.03853v4#S4)

只审 v4 §4/§5.2 的防御和过度防御边界。相对 v3 的个例展示，v4 以加入防护的新模型/API 对照和合法请求误拒绝补约束；所测服务版本、无完整真实流量与安全人口限制。防护评价同时看拒绝有害输出和合法任务完成，不能由示例保证覆盖；不采纳绕过方式、角色构造、攻击实例或复现。

## 5. 缺口与下一步

- 用户暂停项：混元来源及与其不可分割材料、指定 OpenReview 条目及替代路径没有访问或采用。只有用户重新授权，才恢复被暂停的条目或本窗切片；不通过替代渠道绕开。本报告不据此声明覆盖通过或安全保证。
- 历史来源终态保留项：Anthropic Research、Z.ai Research、Seed 中英文论文/博客、ERNIE 技术博客、MiniMax 中英文技术目录的 2024-07-26 旧切片未恢复，现行目录与邻接发布只证明所见。可接受材料为当日官方目录/网页存档、可核验披露日期的同题作者页/项目 release 或在 `07-26` 有正文的历史官方镜像；Seed 可补原接口缺失记录/有效的旧中英文分页。仅重开 [相应来源](../_sources/daily-20240727/DISCOVERY.md#机构原始依据与停止点)，不重跑 arXiv 或扩扫别日。这些缺件不计入候选，不用于正面证据、Books 或无遗漏断言。
- 已识别的窗外日期不在本日新增：DeepMind AlphaProof 07-25、Seed ByteCheckpoint 作者目录 07-29，原依据在[机构记录](../_sources/daily-20240727/DISCOVERY.md#机构原始依据与停止点)；日期另属真实窗口，不在此派生其他日报。

## 6. 复核

复核者：Codex 主线程（`/root`，独立于本日报作者 `jul27`）。

结论：通过

复核按合同覆盖 51/51 个拟入选的家族、原榜公开日期、证据限定与 Books 处置，核 12 项修订的实际差额及 Ch7/Ch22 实际写入、相邻论证和退路。首批准入校准有 6 个正例及 4 个边界排除（LAMBDA、RestoreAgent、KV Cache 综述、Alchemist 博文）；最终定点复查具名旧稿、CCoE `v2` 撤回及有效 `v1/v3`、X-CLR 目录与全文时间边界、领域应用/无差额关闭和五项历史切片。其余明确排除分层抽检，不把原榜 611 条当作全量语义复核。纠正了机构旧目录等级、SAM 2 第一次新闻日期时区和 CCoE 处置。未核代码实现、未复现实验、不采纳操作型攻击内容；用户暂停及外部档件的恢复条件见 §5。

机器检查：`python3 -B scripts/validate_research.py --report papers/2024/07/27/README.md` 通过；本地引用、Markdown 与 `git diff --check` 通过。机器检查不代替上述独立判断。
