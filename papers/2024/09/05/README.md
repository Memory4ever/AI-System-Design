# Daily Research — 2024-09-05

**规范：** V3
**窗口：** 2024-09-04 ～ 2024-09-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:17:23+08:00

## 1. 结论

恢复了北京时间 09-04 的 [arXiv 原公告](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new)。训练侧的 LuWu 将参数与优化器状态放到共享外置节点，使带宽与恢复责任从逐 worker 分片转到共享节点。DPPO 则给一次物理动作提案的内部去噪转移分配训练信用，实际环境仍只在提交动作后前进。两条机制分别整合进 Ch39 和 Ch26。OLMoE 的公开对照支持对 MoE 细粒度和共享专家设置做受限选择，FlashFlex 说明异构并行的性能仍受网络、设备和梯度重组约束。

本窗审阅 79 个材料家族，其中 45 项标准、32 项深入（含 21 项已有家族的重要修订）、2 项局部产品或兼容性关闭。Books 整合 2 项，已有覆盖 3 项。历史官方目录的外部保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [09-04 News 原档](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)与 RSS 跨 08-26 到 09-05 Ada，API 段 08-29 到 09-12。 | 已检查 | 覆盖当期精选、RSS 与公开 API 日志。 |
| SRC-ANTHROPIC | [同期 Enterprise 原档](https://web.archive.org/web/20240904153123id_/https://www.anthropic.com/news/claude-for-enterprise)、[退役登记](https://platform.claude.com/docs/en/about-claude/model-deprecations)。两项当窗边界已核。 | 已检查 | 现行 Enterprise 页面与原发布时间不同，现行替代型号表不用作当时证据。 |
| SRC-GOOGLE-AI | DeepMind Publications p4 08-21 至 09-07，Google Research 2024 主题筛，Gemini API 08-30 至 09-13。 | 受阻 | Google Research 旧窗缺日级论文目录，已停止的 Google/OpenReview 身份维持停止。 |
| SRC-META-AI | FAIR Research 与 Blog p10–13，Engineering 09 月原归档。09-04 可持续发展报告排除。 | 受阻 | 未取得可用的 FAIR 日级旧目录。 |
| SRC-QWEN | [官方目录 p6](https://qwenlm.github.io/page/6/)08-29 Qwen2-VL 至 09-19 Qwen2.5。核 72B 09-17 工件与 09-04 vLLM 支持请求。 | 已检查 | 无。 |
| SRC-DEEPSEEK | API 08-02 Context Caching→09-05 V2.5，V2/Coder V2 主分支目标日期定点为空，V2.5 工件 09-05。 | 已检查 | 无。 |
| SRC-MOONSHOT | 官方 Blog 09-02→2025-02，旧日志 08-28→09-30，Mooncake 主分支定点无。 | 受阻 | 当月 `$web_search` 条目没有具体日，既有同身份停点维持。 |
| SRC-TENCENT-HUNYUAN | 用户停止整个来源和同身份，没有访问。 | 受阻 | 仅用户明确恢复且原入口可读时定点重开。 |
| SRC-ZAI | Research p2 止于 2025-12-07，发布日志旧端 2025-04。09-04 GLM-4-9B-Chat LoRA demo 精确查毕，CogVideo 日期内无提交。 | 受阻 | 2024 历史 Research 日级目录未恢复。 |
| SRC-BYTEDANCE-SEED | 官方 2024 论文接口页标 0、20、40、60 返回 19+18+10+0，总数 52。Blog 页标 0、20 是 2+0，总数 31。 | 受阻 | 论文 5 项与 Blog 29 项的 API 计数差未恢复，缺当日历史索引。 |
| SRC-BAIDU-ERNIE | 官方 Blog 现可取段、固定 release/v1.5 分支日期范围及版本发布口。 | 受阻 | 已存在 ERNIE 的当日日级原作者记录未恢复。 |
| SRC-XIAOMI-MIMO | MiMo GitHub 初始化与技术报告 2025 年首次出现。 | 不适用 | 无。 |
| SRC-MINIMAX | 中英文 News p9/10 验证末页，最旧北京时间日期分别为 2024-10-23、2025-02-10。定点核 08-31 伙伴日。 | 受阻 | 缺 09-04 同期技术归档。 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new)947 New、153 Cross、580 Replacement，全榜 1680 条仅作日期定位和主题筛选。 | 已检查 | 题名、主题、精确版本与排除见[来源记录](../_sources/daily-20240905/DISCOVERY.md#arxiv)。 |
| SRC-LLAMA-CPP | TinyAgent §3.5 明确使用 llama.cpp 的 4 bit、group 32，定点核 [b3631 量化原代码](https://github.com/ggml-org/llama.cpp/blob/b3631/ggml/src/ggml-quants.c)的块路径及[作者工件](https://github.com/SqueezeAILab/TinyAgent)。 | 已检查 | b3631 是 08-26 正式 tag，用于核对既有 4-bit 分组格式。论文未指明该 tag 为试验版本，无独立发布主张。 |
| 表外：[Ai2 作者公告](https://allenai.org/blog/olmoe-an-open-small-and-state-of-the-art-mixture-of-experts-model-c258432d0514) | 只定点核 OLMoE 同一家族的博客日期、作者工件、模型目录与真实 arXiv New。 | 已检查 | [官方 release notes](https://docs.allenai.org/release_notes/olmo-release-notes/index.html)标产品 09-03，09-04 论文与公告角色分开。 |
| 表外：[01.AI DevRel 原文](https://web.archive.org/web/20240904152717id_/https://huggingface.co/blog/lorinma/yi-coder) | 定点恢复 09-04 15:27:17 UTC 技术正文，核公开版本、训练口径与评测。 | 已检查 | 原文支持同期技术披露，仓库与各渠道实际放开时点不从提交时间单独推定。 |

参见[来源与停止记录](../_sources/daily-20240905/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SORSA: Singular Values and Orthonormal Regularized Singular Vectors Adaptation of Large Language Models](https://arxiv.org/html/2409.00055v1) | 2024-09-04 | 把预训练矩阵的主要奇异值和奇异向量分到可训练支路，向量正交罚把一部分幅度变化留给奇异值。, 2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [Learning to Plan Long-Term for Language Modeling](https://arxiv.org/html/2409.00070v1) | 2024-09-04 | 用外部句级 planner 预测多条未来文本 latent，模型在同一当前位置比较多条续写条件。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Non-instructional Fine-tuning: Enabling Instruction-Following Capabilities in Pre-trained Language Models without Instruction-Following Data](https://arxiv.org/html/2409.00096v1) | 2024-09-04 | 用网页文本前半段与教师续写构成非显式指令样本，比较预训练模型出现指令追随的替代来源。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Zero-Shot Visual Reasoning by Vision-Language Models: Benchmarking and Analysis](https://arxiv.org/html/2409.00106v1) | 2024-09-04 | 用合成视觉关系题和可替代的场景文本读口区分感知失败、世界知识和多步逻辑。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [When All Options Are Wrong: Evaluating Large Language Model Robustness with Incorrect Multiple-Choice Options](https://arxiv.org/html/2409.00113v1) | 2024-09-04 | 把所有原选项都错误的题列为独立人群，以检测模型对选项有效性的假设。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [3-in-1: 2D Rotary Adaptation for Efficient Finetuning, Efficient Batching and Composability](https://arxiv.org/html/2409.00119v1) | 2024-09-04 | 将 PEFT 学到的变化实现在成对激活坐标上的二维旋转，同 batch 可逐样本按各自系数变换。, 2 + 2 + 3 = 7 | 深入完成 | 仅报告：组合结果和收益依赖实际输入/输出旋转及被调用组件；德语反例限制通用融合结论。 |
| [PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action](https://arxiv.org/html/2409.00138v1) | 2024-09-04 | 比较语言模型对隐私规范的口头判断与代理真正要输出的通信内容，区分识别规则和遵循规则。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dynamic Depth Decoding: Faster Speculative Decoding for LLMs](https://arxiv.org/html/2409.00142v1) | 2024-09-04 | 在 EAGLE-2 动态 draft tree 上按候选阈值决定展开到哪一层，省去低收益的提案深度。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pre-Training Multimodal Hallucination Detectors with Corrupted Grounding Data](https://arxiv.org/html/2409.00238v1) | 2024-09-04 | 用故意破坏图文 grounding 的数据预训练幻觉检测器，给真实错误标注不足提供一个有控制的替代。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Reframing Data Value for Large Language Models Through the Lens of Plausability](https://arxiv.org/html/2409.00284v1) | 2024-09-04 | 以数据相对模型分布的可生成性定义价值，避免为每条数据重新拟合模型。, 2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [Benchmarking the Performance of Large Language Models on the Cerebras Wafer Scale Engine](https://arxiv.org/html/2409.00287v1) | 2024-09-04 | 用 wafer-scale 片上内存与实测 roofline 拆开模型驻留、计算强度和可观察利用率。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On Expressive Power of Quantized Neural Networks under Fixed-Point Arithmetic](https://arxiv.org/html/2409.00297v1) | 2024-09-04 | 为有限精度、每步可舍入的网络补足通用逼近定理成立条件，避免用实数定理替代量化实现。, 2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [Does Alignment Tuning Really Break LLMs' Internal Confidence?](https://arxiv.org/html/2409.00352v1) | 2024-09-04 | 控制选项读出、长度归一化及指标，重新检验 instruction tuning 后置信度变化。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Accurate Compression of Text-to-Image Diffusion Models via Vector Quantization](https://arxiv.org/html/2409.00492v1) | 2024-09-04 | 把向量 PTQ 应用于 SDXL 的参数组，以约 3 bit 可比 4 bit 的局部质量重划位宽选择。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongRecipe: Recipe for Efficient Long Context Generalization in Large Languge Models](https://arxiv.org/html/2409.00509v1) | 2024-09-04 | 以稀疏原 token 选择与位置重映射训练远距位置，同时保持较短实际训练序列。, 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [章节](../../../../books/part-02-model/22-long-context.md)。位置扩展与真实训练长度及任务回归分别验收。 |
| [Learning to Ask: When LLMs Meet Unclear Instruction](https://arxiv.org/html/2409.00557v1) | 2024-09-04 | 把工具指令缺关键参数的情况单列成任务，并允许是否应澄清成为独立决策。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Sparse Mamba: Reinforcing Controllability In Structural State Space Models](https://arxiv.org/html/2409.00563v1) | 2024-09-04 | 把线性状态矩阵约束到少参数的稀疏可控构造，区分表示尺寸与可操纵状态。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Diffusion Policy Policy Optimization](https://arxiv.org/html/2409.00588v1) | 2024-09-04 | 把扩散去噪步骤显式嵌入环境 MDP，学习动作提案内部转移的策略概率。, 3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。Online RL 应通过受限 Action Interface 接入 VLA。 |
| [TinyAgent: Function Calling at the Edge](https://arxiv.org/html/2409.00608v1) | 2024-09-04 | 用工具多标签预测保留完成任务所需的间接工具，并量化这一端侧调用 planner。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Does Knowledge Localization Hold True? Surprising Differences Between Entity and Relation Perspectives in Language Models](https://arxiv.org/html/2409.00617v1) | 2024-09-04 | 以实体和关系两种编辑/探测粒度检验把事实存储归到某层的结论是否稳健。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Research on LLM Acceleration Using the High-Performance RISC-V Processor "Xiangshan" (Nanhu Version) Based on the Open-Source Matrix Instruction Set Extension (Vector Dot Product)](https://arxiv.org/pdf/2409.00661v1) | 2024-09-04 | 在香山 Nanhu 上用硬件及软件接口共同替换 GPT-2 的点积，给端侧 CPU 加速提供原型对照。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Polyrating: A Cost-Effective and Bias-Aware Rating System for LLM Evaluation](https://arxiv.org/html/2409.00696v1) | 2024-09-04 | 在比较偏好时同时拟合共享特征和任务修正，区分跨任务得分估计与可观测评判偏置。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MaskGCT: Zero-Shot Text-to-Speech with Masked Generative Codec Transformer](https://arxiv.org/html/2409.00750v1) | 2024-09-04 | 把先定文本到语义码，再条件生成分层声学码的任务拆开，各自并行 mask refinement。, 2 + 2 + 3 = 7 | 深入完成 | 仅报告：双码域为受测 TTS 实现；核验证据限良性语音重建与各阶段资源。 |
| [RTop-K: Ultra-Fast Row-Wise Top-K Algorithm and GPU Implementation for Neural Networks](https://arxiv.org/html/2409.00822v1) | 2024-09-04 | 在 GPU 行内用阈值二分做 top-k，将最大迭代次数的近似早停作为单独选择。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Report Cards: Qualitative Evaluation of Language Models Using Natural Language Summaries](https://arxiv.org/html/2409.00844v1) | 2024-09-04 | 用可阅读的自然语言报告压缩许多模型响应的行为类别，再检验报告能否预测新模型回答。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Beyond Parameter Count: Implicit Bias in Soft Mixture of Experts](https://arxiv.org/html/2409.00879v1) | 2024-09-04 | 给出单 Soft MoE expert 的表示瓶颈反例，另用受限视觉模型测试推断时专家子集选择。, 3 + 2 + 2 = 7 | 深入完成 | 仅报告：表示反例仅限单 Soft MoE 块、指定域及 Lipschitz 约束，测试不改变现有 MoE 路由设计。 |
| [MarsCode Agent: AI-native Automated Bug Fixing](https://arxiv.org/html/2409.00899v1) | 2024-09-04 | 以代码结构索引和计划、阅读、编辑、测试的责任拆分，限定一般仓库缺陷修复评价。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LuWu: An End-to-End In-Network Out-of-Core Optimizer for 100B-Scale Model-in-Network Data-Parallel Training on Distributed GPUs](https://arxiv.org/html/2409.00918v1) | 2024-09-04 | 以单独的外置优化器节点托管训练状态，硬件 collectives 与 CPU/NVMe 优化器使用不同资源和队列。, 3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-ZERO` [章节](../../../../books/part-04-training-system/39-zero.md)。Offload 把状态放到更慢层级。 |
| [ToolACE: Winning the Points of LLM Function Calling](https://arxiv.org/html/2409.00920v1) | 2024-09-04 | 用 schema 演化和多角色合成生成工具数据，再分别做规则和语义验证。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Statically Contextualizing Large Language Models with Typed Holes](https://arxiv.org/html/2409.00921v1) | 2024-09-04 | 用带类型的编辑器 hole 定位并静态检索上下文，把候选代码与检查条件一起交互。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SoCodec: A Semantic-Ordered Multi-Stream Speech Codec for Efficient Language Model Based Text-to-Speech Synthesis](https://arxiv.org/html/2409.00933v1) | 2024-09-04 | 将分层声学表示按语义重要度组织为每帧多个码流，再按流延迟让自回归读出配合。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DataSculpt: Crafting Data Landscapes for LLM Post-Training through Multi-objective Partitioning](https://arxiv.org/html/2409.00997v1) | 2024-09-04 | 把长上下文 post-training 的文档打包写成相关性、同质性与截断完整性的多目标分配。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unleashing the Power of Task-Specific Directions in Parameter Efficient Fine-tuning](https://arxiv.org/html/2409.01035v1) | 2024-09-04 | 把适配用的 task-specific 方向和预训练参数中最显著的方向分开，检查有限秩容量怎样分配。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoLLaMB: Long-context Video Understanding with Recurrent Memory Bridges](https://arxiv.org/html/2409.01071v1) | 2024-09-04 | 按语义片段推进 recurrent bridge 层，把短记忆递推与检索旧记忆并列。, 2 + 2 + 3 = 7 | 深入完成 | 仅报告：保留有限检索/递推视频实验，现有长期记忆论点不使用这组容量作完整保留保证。 |
| [Vortex: Efficient Sample-Free Dynamic Tensor Program Optimization via Hardware-aware Strategy Space Hierarchization](https://arxiv.org/html/2409.01075v1) | 2024-09-04 | 按设备资源限制分层枚举动态 Tensor 编译策略，缩小基于样本搜索的准备成本。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Duplex: A Device for Large Language Models with Mixture of Experts, Grouped Query Attention, and Continuous Batching](https://arxiv.org/html/2409.01141v1) | 2024-09-04 | 在低强度 MoE/GQA 路径给 Logic-PIM 分配工作，计算稠密及混合步留 xPU，联合 continuous batching。, 2 + 3 + 2 = 7 | 深入完成 | 仅报告：设计评估来自仿真和工艺综合；未获硅、在线请求和器件部署证据，不据此写生产选型。 |
| [FlashFlex: Accommodating Large Language Model Training over Heterogeneous Environment](https://arxiv.org/html/2409.01143v1) | 2024-09-04 | 把不等长 pipeline、不等宽 TP 与不同 batch 串进同一计划，按参数坐标拆对齐梯度。, 2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [章节](../../../../books/part-04-training-system/38-pipeline-parallel.md)。异构计划及不同 TP/DP 切分按参数坐标重组梯度的现有段落。 |
| [Understanding Multimodal Hallucination with Parameter-Free Representation Alignment](https://arxiv.org/html/2409.01151v1) | 2024-09-04 | 用无需拟合的跨模块表示相似度作为多模态幻觉风险探针。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Balancing Performance and Efficiency: A Multimodal Large Language Model Pruning Method based Image Text Interaction](https://arxiv.org/html/2409.01162v1) | 2024-09-04 | 先按视觉 CLS 相似度及衰减分布提议剪枝，再由图文关联过滤或保留视觉 token。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Recoverable Compression: A Multimodal Vision Token Recovery Mechanism Guided by Text Information](https://arxiv.org/html/2409.01179v1) | 2024-09-04 | 把视觉 token 先压缩再按文本条件恢复必要信息，保留近似表示恢复的费用与风险。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OD-VAE: An Omni-dimensional Video Compressor for Improving Latent Video Diffusion Model](https://arxiv.org/html/2409.01199v1) | 2024-09-04 | 针对视频 latent 的时间和空间维度设计轻量压缩与解码路径，重审 codec 的资源取舍。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Path-Consistency: Prefix Enhancement for Efficient Inference in LLM](https://arxiv.org/html/2409.01281v1) | 2024-09-04 | 通过路径一致性选择更可复用的推理前缀，在答案质量与采样成本之间提供备选。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Target-Driven Distillation: Consistency Distillation with Target Timestep Selection and Decoupled Guidance](https://arxiv.org/html/2409.01347v1) | 2024-09-04 | 一致性蒸馏显式选择目标去噪时刻，并把 guidance 的训练作用拆开。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CHESS: Optimizing LLM Inference via Channel-Wise Thresholding and Selective Sparsification](https://arxiv.org/html/2409.01366v1) | 2024-09-04 | 按通道分别设激活阈值，并只在形状合适的模块使用稀疏路径。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Revisiting SMoE Language Models by Evaluating Inefficiencies with Task Specific Expert Pruning](https://arxiv.org/html/2409.01483v1) | 2024-09-04 | 在相同服务任务下对预训练的 SMoE 做 task-specific expert pruning，另与从头训练小 expert 池比较。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AdaComp: Extractive Context Compression with Adaptive Predictor for Retrieval-Augmented Large Language Models](https://arxiv.org/html/2409.01579v1) | 2024-09-04 | 将最低可用检索文档数作为监督，结合查询复杂度和检索质量自适应裁剪 RAG 前缀。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [In Defense of RAG in the Era of Long-Context Language Models](https://arxiv.org/html/2409.01666v1) | 2024-09-04 | 按相似度筛选后复原文档原顺序，独立测试检索份数对长上下文质量的曲线。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [When Does Visual Prompting Outperform Linear Probing for Vision-Language Models? A Likelihood Perspective](https://arxiv.org/html/2409.01821v1) | 2024-09-04 | 用轻量的 log-likelihood ratio 诊断 VLM 的视觉提示适配和冻结特征线性 probe 何时相互占优。, 2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [What are the Essential Factors in Crafting Effective Long Context Multi-Hop Instruction Datasets? Insights and Best Practices](https://arxiv.org/html/2409.01893v1) | 2024-09-04 | 把多跳合成问题拆成单跳候选、合并与验证，在长上下文 SFT 中独立估计样本有效性。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [From Grounding to Planning: Benchmarking Bottlenecks in Web Agents](https://arxiv.org/html/2409.01927v1) | 2024-09-04 | 把 web agent 的 grounded element 定位与给定正确低层动作后的规划差错分解。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Efficient LLM Context Distillation](https://arxiv.org/html/2409.01930v1) | 2024-09-04 | 把多 exemplar 条件压进权重后，比较推理时再给 few shot 的附加贡献。, 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Foundations of Large Language Model Compression -- Part 1: Weight Quantization](https://arxiv.org/pdf/2409.02026v1) | 2024-09-04 | 用量化对输出误差的估计在层/权重组间分配给定平均位宽，将固定统一位宽换成成本约束。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OLMoE: Open Mixture-of-Experts Language Models](https://arxiv.org/html/2409.02060v1) | 2024-09-04 | 在活跃和总参数分别匹配的 MoE 研究中同发训练结构、路由对照、数据及日志。, 3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MODEL-MOE` [章节](../../../../books/part-02-model/21-moe.md)。分别锁 active 与 total 参数并独立验证专家组织和路由支持。 |
| [Spinning the Golden Thread: Benchmarking Long-Form Generation in Language Models](https://arxiv.org/html/2409.02076v1) | 2024-09-04 | 把长输入检索与长文本生成里的约束保持拆为两种评价，做指定事件和不同输出长度对照。, 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LinFusion: 1 GPU, 1 Minute, 16K Image](https://arxiv.org/html/2409.02097v1) | 2024-09-04 | 用有归一化的非因果线性 token mixing 取代特定扩散主干的全局注意力，保留分辨率迁移的比较。, 2 + 2 + 3 = 7 | 深入完成 | 仅报告：双向替换依特定视觉主干、归一和蒸馏，作者跨分辨率实验之外不增加通用机制。 |
| [Matryoshka Diffusion Models 重要修订 v2](https://arxiv.org/html/2310.15111v2) | 2024-09-04 | MDM 新披露同分辨率训练及推理条件，另分阶段训练成本。重要修订，前版 2310.15111v1，不重复评分。 | 深入完成 | 仅报告：同一作者原型的预算与比较口径。 |
| [FRDiff : Feature Reuse for Universal Training-free Acceleration of Diffusion Models 重要修订 v3](https://arxiv.org/html/2312.03517v3) | 2024-09-04 | 显式比较层复用选择和既有加速器并用时的质量、时延。重要修订，前版 2312.03517v2，不重复评分。 | 深入完成 | 仅报告：仅验证固定扩散配置及实现。 |
| [Pearl: A Production-ready Reinforcement Learning Agent 重要修订 v2](https://arxiv.org/html/2312.03814v2) | 2024-09-04 | 分清可变动作分配与回放的状态开销，记录 mask 被不同消费者读取的条件。重要修订，前版 2312.03814v1，不重复评分。 | 深入完成 | 仅报告：库级接口和有限模拟范围。 |
| [Second-Order Fine-Tuning without Pain for LLMs:A Hessian Informed Zeroth-Order Optimizer 重要修订 v2](https://arxiv.org/html/2402.15173v2) | 2024-09-04 | 扩展基座证据，分开计算收敛所需的前向次数及每步实际时间。重要修订，前版 2402.15173v1，不重复评分。 | 深入完成 | 仅报告：没有新增一般零阶优化保证。 |
| [An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models 重要修订 v3](https://arxiv.org/html/2403.06764v3) | 2024-09-04 | 在原视觉早裁方案上增加模型、任务及细粒度评价边界。重要修订，前版 2403.06764v2，不重复评分。 | 深入完成 | 仅报告：在特定剪枝和视觉任务配置下的扩域。 |
| [How Far Are We on the Decision-Making of LLMs? Evaluating LLMs' Gaming Ability in Multi-Agent Environments 重要修订 v3](https://arxiv.org/html/2403.11807v3) | 2024-09-04 | 将新增受测开放与封闭模型放入原有同一封闭游戏协议。重要修订，前版 2403.11807v2，不重复评分。 | 深入完成 | 仅报告：现有评估的模型扩域。 |
| [TurkingBench: A Challenge Benchmark for Web Agents 重要修订 v3](https://arxiv.org/html/2403.11905v3) | 2024-09-04 | 用人工复核区分响应字段的可解析性与评分一致。重要修订，前版 2403.11905v2，不重复评分。 | 深入完成 | 仅报告：只支持受测字段和评价设置。 |
| [Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone 重要修订 v4](https://arxiv.org/html/2404.14219v4) | 2024-09-04 | 新增 Phi-3.5-Vision 配方和多图/视频比较，扩写现有 Phi 技术报告。 重要修订，前版 2404.14219v3，不重复评分。 | 深入完成 | 仅报告 |
| [Dissociation of Faithful and Unfaithful Reasoning in LLMs 重要修订 v2](https://arxiv.org/html/2405.15092v2) | 2024-09-04 | 以重新分组的可恢复性和有限自然错误人标检查原受控纠错结果。重要修订，前版 2405.15092v1，不重复评分。 | 深入完成 | 仅报告：证据是局部评估扩充。 |
| [Low-Rank Quantization-Aware Training for LLMs 重要修订 v3](https://arxiv.org/html/2406.06385v3) | 2024-09-04 | 加上 INT2、更多基座的权重与激活联合对照及固定预算下的训练开销。重要修订，前版 2406.06385v2，不重复评分。 | 深入完成 | 仅报告：这是已有 QAT 机制的具体配置增证。 |
| [OccamLLM: Fast and Exact Language Model Arithmetic in a Single Step 重要修订 v4](https://arxiv.org/html/2406.06576v4) | 2024-09-04 | 检查数字专用 decoder 及 MGSM 的相对英语降幅。重要修订，前版 2406.06576v3，不重复评分。 | 深入完成 | 仅报告：只覆盖同一家族的验证任务。 |
| [A Fundamental Trade-off in Aligned Language Models and its Relation to Sampling Adaptors 重要修订 v2](https://arxiv.org/html/2406.10203v2) | 2024-09-04 | 加入局部归一和全序列重加权的直接比较、限制与反例。重要修订，前版 2406.10203v1，不重复评分。 | 深入完成 | 仅报告：保留受限公式和评测的版本差额。 |
| [LongRAG: Enhancing Retrieval-Augmented Generation with Long-context LLMs 重要修订 v3](https://arxiv.org/html/2406.15319v3) | 2024-09-04 | 把原长检索评估扩到两个非 Wikipedia 长文任务。重要修订，前版 2406.15319v2，不重复评分。 | 深入完成 | 仅报告：是既有检索/reader 分工的评测扩域。 |
| [AudioBench: A Universal Benchmark for Audio Large Language Models 重要修订 v3](https://arxiv.org/html/2406.16020v3) | 2024-09-04 | 在同一音频评测协议中加入 Qwen2-Audio 的分能力比较。重要修订，前版 2406.16020v2，不重复评分。 | 深入完成 | 仅报告：同协议的模型增补。 |
| [DocKylin: A Large Multimodal Model for Visual Document Understanding with Efficient Visual Slimming 重要修订 v2](https://arxiv.org/html/2406.19101v2) | 2024-09-04 | 新版增加视觉文档瘦身组件的反向选择与内容类型对照。重要修订，前版 2406.19101v1，不重复评分。 | 深入完成 | 仅报告：反例限文档域和现有模型。 |
| [InfiniBench: A Comprehensive Benchmark for Large Multimodal Models in Very Long Video Understanding 重要修订 v2](https://arxiv.org/html/2406.19875v2) | 2024-09-04 | 新增有限独立人评、两个模型的输入条件和统计口径变更。重要修订，前版 2406.19875v1，不重复评分。 | 深入完成 | 仅报告：数据集与输入配置限定的增证。 |
| [LLaVaOLMoBitnet1B: Ternary LLM goes Multimodal! 重要修订 v2](https://arxiv.org/pdf/2408.13402v2) | 2024-09-04 | 修订 Table 2 的第三个视觉评测，由 SQA-I 改为 TextVQA，变更可比证据口径。 重要修订，前版 2408.13402v1，不重复评分。 | 深入完成 | 仅报告 |
| [ReST-MCTS：树搜索墙钟成本新增对照](https://arxiv.org/html/2406.03816v2) | 2024-09-04 | 同 token 预算不等同墙钟，补树搜索单题实际耗时反例。重要修订，前版 2406.03816v1，不重复评分。 | 深入完成 | 仅报告：只支持该研究配置的成本反例。 |
| [DiscoPOP：损失权重公式与实现口径修订](https://arxiv.org/html/2406.08414v2) | 2024-09-04 | 识别偏好损失混合门的 β 以及同版 logistic 权重符号冲突。重要修订，前版 2406.08414v1，不重复评分。 | 深入完成 | 仅报告：只保留有定位的文稿纠错；实际运行实现未闭。 |
| [BRU：偏差分类的分级人工诊断](https://arxiv.org/html/2406.10999v2) | 2024-09-04 | 补偏差分类路由的受限人工诊断，区分完全命中及近义或父类。重要修订，前版 2406.10999v1，不重复评分。 | 深入完成 | 仅报告：仅验证部分中间评价节点。 |
| [PD-APE：双支空间门控的负面对照](https://arxiv.org/html/2407.14491v2) | 2024-09-04 | 同一双支结构扩大门控范围可能降低定位效果。重要修订，前版 2407.14491v1，不重复评分。 | 深入完成 | 仅报告：仅支持有限布局定位的负面配置证据。 |
| [Claude Enterprise 首次发布](https://web.archive.org/web/20240904153123id_/https://www.anthropic.com/news/claude-for-enterprise) | 2024-09-04 | 500K 企业入口、SSO/权限与 GitHub beta 划定一份明确的产品接入契约。1 + 1 + 1 = 3 | 已关闭 | 仅报告 |
| [Claude 1 / Claude Instant 退役通知](https://platform.claude.com/docs/en/about-claude/model-deprecations#2024-09-04-claude-1-and-instant-models) | 2024-09-04 | 七个 Claude 1 / Instant API 标识得到正式退役计划，调用者须按通知和生效日分别处理兼容。1 + 2 + 1 = 4 | 已关闭 | 仅报告 |
| [Yi-Coder 的代码继续预训练和长输入测试](https://web.archive.org/web/20240904152717id_/https://huggingface.co/blog/lorinma/yi-coder) | 2024-09-04 | 作者公开了 9B 的代码续训来源，并分开评估合成长输入中获取代码与生成解决方案的能力。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者发布与局部评测，缺单因素训练归因。 |

## 4. 证据与知识整合

### [SORSA: Singular Values and Orthonormal Regularized Singular Vectors Adaptation of Large Language Models](https://arxiv.org/html/2409.00055v1)

[当日原榜 #35](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item35)，采用 2409.00055v1。 §§3–5 的梯度分析及 PiSSA、LoRA 对照，以相同初始 SVD 分清冻结剩余和更新子空间。Llama-2-7B 的 MATH/GSM8K 结果使用作者微调配置，软正交惩罚会增加训练计算，不保证任意秩或学习率下稳定。

### [Learning to Plan Long-Term for Language Modeling](https://arxiv.org/html/2409.00070v1)

[当日原榜 #44](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item44)，采用 2409.00070v1。 §§3.1–3.3 的多步计划与 multi-path adapter、§4 的验证困惑度比较表明可在下一个 token 之前花额外计算处理更远期信息。计划来自外部句表示，增加额外网络与候选预算，困惑度不证明长任务解决率。

### [Non-instructional Fine-tuning: Enabling Instruction-Following Capabilities in Pre-trained Language Models without Instruction-Following Data](https://arxiv.org/html/2409.00096v1)

[当日原榜 #59](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item59)，采用 2409.00096v1。 §§2–4 对比 Llama/Mistral 的 base 与已对齐权重、非指令生成数据和已有指令数据。教师本身是指令模型，筛掉明显的指令形式无法剥离教师行为、分布及任务难度。只保留该设置下的观察。

### [Zero-Shot Visual Reasoning by Vision-Language Models: Benchmarking and Analysis](https://arxiv.org/html/2409.00106v1)

[当日原榜 #65](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item65)，采用 2409.00106v1。 v1 §§III–IV 比较 VLM 与 LLM+场景说明及 CoT 变形，实验控制题里发生了什么以及需要多少推理步。用正确文本侧读口时减少部分感知错误，这个 oracle 条件不能作为实际视觉系统能力。

### [When All Options Are Wrong: Evaluating Large Language Model Robustness with Incorrect Multiple-Choice Options](https://arxiv.org/html/2409.00113v1)

[当日原榜 #68](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item68)，采用 2409.00113v1。 精确 v1 方法和主结果用原选择题改成无正确选项的评估，并允许识别失效选项。须分别看普通题和无正确选项题，以及拒答与正确回答分母。题库重写改变题型和提示，作者证明的是设置内的失效切片。

### [3-in-1: 2D Rotary Adaptation for Efficient Finetuning, Efficient Batching and Composability](https://arxiv.org/html/2409.00119v1)

[当日原榜 #70](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item70)，采用 2409.00119v1。 §3.2 两维独立成对变换，§4.2 Figure 3 对混合 8 请求、2048 生成 token、LoRA rank 8 的静态吞吐。在单 adapter 情形比较合并权重和额外执行须分别看；§4.3 德语子空间实验失败，组合不具普遍性。

### [PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action](https://arxiv.org/html/2409.00138v1)

[当日原榜 #82](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item82)，采用 2409.00138v1。 v1 benchmark 构造与各任务实验将用信息作答和通过文本动作传播敏感信息分别评价。采用聚合行为证据。规范由标注情境给出，结果不能迁移到任意个人偏好或新的授权协议。

### [Dynamic Depth Decoding: Faster Speculative Decoding for LLMs](https://arxiv.org/html/2409.00142v1)

[当日原榜 #84](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item84)，采用 2409.00142v1。 §§2–3 比较固定深度与动态停止，Table 1 为单 A40、temperature=0、MT-Bench 和四个原目标模型。3.16× 是各自 AR 对照的平均倍数，正文 DDD 较 EAGLE-2 的平均差约 4%，摘要 44% 针对 EAGLE-2 相对 EAGLE 的增量。提前停止检查会打断 lazy evaluation，比较必须包含同步开销。作者未单独跑准确率或非零温度，保留原 target 验证与这些证据边界。

### [Pre-Training Multimodal Hallucination Detectors with Corrupted Grounding Data](https://arxiv.org/html/2409.00238v1)

[当日原榜 #115](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item115)，采用 2409.00238v1。 方法和结果比较不同噪声构造与检测模型，合成 corruption 的得分和实模型错误检测须分开，检测器不获得事实判定权限。跨生成器、不同错误类型的评估有限。

### [Reframing Data Value for Large Language Models Through the Lens of Plausability](https://arxiv.org/html/2409.00284v1)

[当日原榜 #137](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item137)，采用 2409.00284v1。 作者定义和性质证明针对 plausibility value，实验采用固定模型、既定任务和近似。难以自行生成可提示新颖性，也可能来自噪声或不合任务，不能据分数直接宣称训练效用。

### [Benchmarking the Performance of Large Language Models on the Cerebras Wafer Scale Engine](https://arxiv.org/html/2409.00287v1)

[当日原榜 #139](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item139)，采用 2409.00287v1。 §§III–IV 的 Cerebras 运行结果与 roofline 承担不同证据身份。BERT/GPT 模型、batch 和芯片代际固定；跨后端同时改变放置、编译和器件能力，理论峰值与实测不可混为同一对照。

### [On Expressive Power of Quantized Neural Networks under Fixed-Point Arithmetic](https://arxiv.org/html/2409.00297v1)

[当日原榜 #142](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item142)，采用 2409.00297v1。 v1 §§2–3 给出固定点取值集合与舍入的精确语义、必要与充分条件及若干激活的条件。结论是离散 target domain 的可表示性，不是固定深度、训练收敛或某种量化 LLM 和浮点网络等价。

### [Does Alignment Tuning Really Break LLMs' Internal Confidence?](https://arxiv.org/html/2409.00352v1)

[当日原榜 #178](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item178)，采用 2409.00352v1。 §2 比较 sum/min/choice，§3 Figure 2 和 Table 1 显示提取法与任务可改变排序。严格选择条件下对受测模型观察到退化，不能把任意 verbalized confidence 或完整实际出厂流程视为等价。

### [Accurate Compression of Text-to-Image Diffusion Models via Vector Quantization](https://arxiv.org/html/2409.00492v1)

[当日原榜 #233](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item233)，采用 2409.00492v1。 §3 层级校准和误差优化，§4 对 SDXL/SDXL-Turbo 的视觉指标和人评须分开。码本、索引、校准与微调计费；类似画质只对应选定模型及配置，权重量化不推出目标 GPU 的端到端速度。

### [LongRecipe: Recipe for Efficient Long Context Generalization in Large Languge Models](https://arxiv.org/html/2409.00509v1)

[当日原榜 #239](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item239)，采用 2409.00509v1。 §4.1–4.3 与 §6.3 Table 3 区分 impactful token、位置映射、重放和模型合并。RULER/LongBench 和基础能力分开。使用实际长度约目标 30% 的作者配置，仅说明该训练范式；位置索引拉长不保证完整长文内容或任意更高长度。 已有覆盖位置为 [MODEL-LONG-CONTEXT](../../../../books/part-02-model/22-long-context.md) 的位置扩展与真实训练长度及任务回归分别验收。

### [Learning to Ask: When LLMs Meet Unclear Instruction](https://arxiv.org/html/2409.00557v1)

[当日原榜 #260](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item260)，采用 2409.00557v1。 v1 的 Noisy ToolBench 噪声类型、AwN 和 ToolEvaluator 评估比较请求质量、交互机会与最终工具结果。来源为变换后的任务指令与模拟交互，改善覆盖范围局部。线上询问成本、权限边界和取得明确参数后才执行另行验收。

### [Sparse Mamba: Reinforcing Controllability In Structural State Space Models](https://arxiv.org/html/2409.00563v1)

[当日原榜 #263](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item263)，采用 2409.00563v1。 v1 §§3.3.1–3.3.2 与 §4 Tables 1–2。矩阵结构给出的可控性按线性系统条件解释，观察矩阵和实际输入仍限定可观察性。有限 SQuAD 和 IMDB 十轮性能不能证深层选择式动态语言模型稳定或端到端提速。

### [Diffusion Policy Policy Optimization](https://arxiv.org/html/2409.00588v1)

[当日原榜 #275](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item275)，采用 2409.00588v1。 §§4.1–4.3 Fig. 3、Eq. 4.1–4.8 区分环境执行步、内部随机转移、环境态 critic 与去噪折扣。§5 和 B.1 分开模拟控制参数化比较、剪最后步骤训练及 One-leg 真机二十次。只采用良性任务的更新与执行分责和实际费用。 整合位置为 [MULTIMODAL-EMBODIED-VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的Online RL 应通过受限 Action Interface 接入 VLA。

### [TinyAgent: Function Calling at the Edge](https://arxiv.org/html/2409.00608v1)

[当日原榜 #288](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item288)，采用 2409.00608v1。 §§3.4–3.5 Table 1–2 对比 16 工具的无检索、top-3 相似检索和多标签阈值。4 bit、group size 32 又有模拟量化微调。性能绑定作者 MacBook 与任务集，表中 planner 时延含 prompt+生成，实际工具执行、通用零遗漏与权限分别验。

### [Does Knowledge Localization Hold True? Surprising Differences Between Entity and Relation Perspectives in Language Models](https://arxiv.org/html/2409.00617v1)

[当日原榜 #292](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item292)，采用 2409.00617v1。 v1 的局部因果追踪和分对象实验显示实体属性与关系提示得出的定位不同。预训练模型与模板条件固定，流经某层不等该层独占事实，不宜以层归因直接批准模型编辑。

### [Research on LLM Acceleration Using the High-Performance RISC-V Processor "Xiangshan" (Nanhu Version) Based on the Open-Source Matrix Instruction Set Extension (Vector Dot Product)](https://arxiv.org/pdf/2409.00661v1)

[当日原榜 #313](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item313)，采用 2409.00661v1。 v1 PDF §§3–5 的向量点积执行单元、软件绑定、FPGA 测试给出作用边界。作者核级超过 4× 的测点与 GPT-2 回路约 30% 改善分开，绑定 Nanhu FPGA 与修改后的软件。缺大模型、整机能耗、生产时延和各精度负载的独立验证。

### [Polyrating: A Cost-Effective and Bias-Aware Rating System for LLM Evaluation](https://arxiv.org/html/2409.00696v1)

[当日原榜 #330](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item330)，采用 2409.00696v1。 §§3.2、4.1–4.3、6。正则项在共享人口中借信息，作者以公开 preference sets 做删样本与偏置对照。结果是给定特征、对手和评审条件的相对评分，非因果偏置证明或绝对能力标尺。

### [MaskGCT: Zero-Shot Text-to-Speech with Masked Generative Codec Transformer](https://arxiv.org/html/2409.00750v1)

[当日原榜 #364](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item364)，采用 2409.00750v1。 §§3.2–3.6 Figure 1、§4.2.2–4.3。需要时长预测与参考语音，语义相似、声学自然度和 speaker 相似分别评。去自回归改变的是两个码域的生成次序，重复 mask refinement 和 codec 本身仍计费。

### [RTop-K: Ultra-Fast Row-Wise Top-K Algorithm and GPU Implementation for Neural Networks](https://arxiv.org/html/2409.00822v1)

[当日原榜 #394](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item394)，采用 2409.00822v1。 算法 1、2 和 Tables 1–4 分开精度阈值、提前停止的 rank/value 误差和最终任务指标。受测 GPU 与各行长度/k 绑住，整体结果含 MaxK-GNN 训练，与 LLM MoE routing 的端到端正确性两回事。

### [Report Cards: Qualitative Evaluation of Language Models Using Natural Language Summaries](https://arxiv.org/html/2409.00844v1)

[当日原榜 #405](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item405)，采用 2409.00844v1。 v1 方法和用于预测的受控对照将自然语言总结与直接答案判断做比较。摘要器、标签样例和人口可能携带偏置，报告的可读性和可预测性应分别验，不能视为完整诊断。

### [Beyond Parameter Count: Implicit Bias in Soft Mixture of Experts](https://arxiv.org/html/2409.00879v1)

[当日原榜 #429](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item429)，采用 2409.00879v1。 v1 §3 Theorem 1 与 App. A 针对无 residual bypass、输入未归一、同一 Soft MoE 块和 Lipschitz expert/reader 的无界输入域，不能逼近给定范数。§4 Tables 1–3 的子集和六层随机输入计时证据独立。理论不提供多 expert 的正向保证或 LLM 的分布式运行收益。

### [MarsCode Agent: AI-native Automated Bug Fixing](https://arxiv.org/html/2409.00899v1)

[当日原榜 #441](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item441)，采用 2409.00899v1。 v1 §§3.1–3.2 Table 1 分别说明可读索引与行动能力。§4 作者报告 SWE-bench Lite 102/300，并有定位、补丁与测试阶段。只采用良性程序功能修复的聚合结果，补丁通过指定测试不概括任意仓库或部署权限。

### [LuWu: An End-to-End In-Network Out-of-Core Optimizer for 100B-Scale Model-in-Network Data-Parallel Training on Distributed GPUs](https://arxiv.org/html/2409.00918v1)

[当日原榜 #447](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item447)，采用 2409.00918v1。 §3.3 Fig. 9 前向请求参数，反向同时送聚合梯度并流水 SSD/CPU 更新。§4.1–4.8 实机 8×A100 40GB、FPGA U50、Wedge100BF、OPT 族、序列 1024，baseline 变动网络与放置。§4.7 减少 SSD 显著改变关键路径，64 worker 为作者规模推断，实测范围是 8 worker。 整合位置为 [TRAIN-ZERO](../../../../books/part-04-training-system/39-zero.md) 的Offload 把状态放到更慢层级。

### [ToolACE: Winning the Points of LLM Function Calling](https://arxiv.org/html/2409.00920v1)

[当日原榜 #449](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item449)，采用 2409.00920v1。 §§2.1–3 Figure 5、§5 验证通过率与评测集分别看，JSON/类型规则负责可解析调用，模型校验试图排除与指令不符的样本。作者验证和 benchmark 未覆盖全实体、线上授权或任意工具组合。

### [Statically Contextualizing Large Language Models with Typed Holes](https://arxiv.org/html/2409.00921v1)

[当日原榜 #450](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item450)，采用 2409.00921v1。 v1 §§2–4 的 Hazel 位点与检索/纠错路径，和多模型编程任务对照。语言服务可用类型、作用域及任务构成限定效果，型正确只是一道准入检查，执行语义仍须验。

### [SoCodec: A Semantic-Ordered Multi-Stream Speech Codec for Efficient Language Model Based Text-to-Speech Synthesis](https://arxiv.org/html/2409.00933v1)

[当日原榜 #455](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item455)，采用 2409.00933v1。 v1 §§3.1、4.2、5–6 Tables 1–2/Figs. 4–6 对 ordered product quantization、各帧移及重建/合成作对照。作者从 20ms 到较长帧移的结果与 stream 数、延迟解码和样本类型绑定，不能直接按 12× 推 walltime 或音质普遍保持。

### [DataSculpt: Crafting Data Landscapes for LLM Post-Training through Multi-objective Partitioning](https://arxiv.org/html/2409.00997v1)

[当日原榜 #485](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item485)，采用 2409.00997v1。 v1 §§3.1–3.3、4.4 Tables 4–6 用语义聚类与容量约束比较随机打包和 ICLM。一般理解、KV 检索和 RAG 按各自人口报告。聚类模型、分割与数据准备也有成本，近似分配与局部基线不能证明全局最优或任一目标独立因果。

### [Unleashing the Power of Task-Specific Directions in Parameter Efficient Fine-tuning](https://arxiv.org/html/2409.01035v1)

[当日原榜 #507](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item507)，采用 2409.01035v1。 精确 v1 的参数初始化、训练方向对照和下游评估绑定原模型、目标数据和 adapter rank。方向是训练坐标，在不同任务间具有可分性与可互换性应另验。

### [VideoLLaMB: Long-context Video Understanding with Recurrent Memory Bridges](https://arxiv.org/html/2409.01071v1)

[当日原榜 #523](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item523)，采用 2409.01071v1。 §§2.1–2.3 Figure 1、§3.5–3.6 Figure 7 Tables 5–6。作者报告单 A800 的长视频内存/长片推理及局部组件消融。针插为合成短片，结构有界保留不能认证所有细节或永久完整记忆。

### [Vortex: Efficient Sample-Free Dynamic Tensor Program Optimization via Hardware-aware Strategy Space Hierarchization](https://arxiv.org/html/2409.01075v1)

[当日原榜 #526](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item526)，采用 2409.01075v1。 精确 v1 §§2–5 将 shape 未定时的 schedule space 与实测 footprint 区分，作者对照明确 GPU 和动态 workload。硬件约束驱动的可行域并不证明新输入分布下最优，代码生成和编译成本应一起比较。

### [Duplex: A Device for Large Language Models with Mixture of Experts, Grouped Query Attention, and Continuous Batching](https://arxiv.org/html/2409.01141v1)

[当日原榜 #561](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item561)，采用 2409.01141v1。 §§III–V 的不同算术强度与共处理路径，§§VI–VII Ramulator cycle simulation、7nm 综合分别支持时间和面积模型。Mixtral/GLaM/Grok1/Llama3 等模型及长度、batch、QPS 是评价条件；规模变化有能效退化，未验硅、整机 SLO 或真实生产。

### [FlashFlex: Accommodating Large Language Model Training over Heterogeneous Environment](https://arxiv.org/html/2409.01143v1)

[当日原榜 #562](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item562)，采用 2409.01143v1。 §3.2 和 §§4–5 的两阶段 GPU 图、实验与估算 MFU。异构 3080Ti/3090/4090/A800 对比同构 A800，RDMA 对照仍有差距；同 Ethernet 或同构对照另看。保留不等样本归一、memory 和自动搜索的适用条件。 已有覆盖位置为 [TRAIN-PIPELINE-PARALLEL](../../../../books/part-04-training-system/38-pipeline-parallel.md) 的异构计划及不同 TP/DP 切分按参数坐标重组梯度的现有段落。

### [Understanding Multimodal Hallucination with Parameter-Free Representation Alignment](https://arxiv.org/html/2409.01151v1)

[当日原榜 #566](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item566)，采用 2409.01151v1。 §§3–4 的 Pfram 指标与对象幻觉相关性，作者模型、表示化和数据集约束比较。相关探针没有给出语义真值，亦未证明调整指标干预会降低幻觉。

### [Balancing Performance and Efficiency: A Multimodal Large Language Model Pruning Method based Image Text Interaction](https://arxiv.org/html/2409.01162v1)

[当日原榜 #572](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item572)，采用 2409.01162v1。 v1 方法的两级候选与实验各模型/任务依赖阈值、图文对齐和视觉特征。高分辨率物件与细节风险需要用实际任务核对，减少输入不自动等多个任务加速或同样答题。

### [Recoverable Compression: A Multimodal Vision Token Recovery Mechanism Guided by Text Information](https://arxiv.org/html/2409.01179v1)

[当日原榜 #580](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item580)，采用 2409.01179v1。 v1 方法与 token 消融比较压缩策略和恢复模块结果。对测试任务上的 token 预算、精度和指标有用，未证明被丢弃的视觉细节精确重建。

### [OD-VAE: An Omni-dimensional Video Compressor for Improving Latent Video Diffusion Model](https://arxiv.org/html/2409.01199v1)

[当日原榜 #586](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item586)，采用 2409.01199v1。 v1 逐维压缩 design 与表中重建/生成不同口径，作者在选定视频和长度上核验。latent 压缩率不能当作整网速度，传给视频生成器的误差依动作、帧率及数据域。

### [Path-Consistency: Prefix Enhancement for Efficient Inference in LLM](https://arxiv.org/html/2409.01281v1)

[当日原榜 #621](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item621)，采用 2409.01281v1。 v1 方法与推理实验把 prefix selection 和原始回答评价分开。选前缀可降低后段重复，但先备选及计算一致性需要额外求值，不能由采样改动宣布同 target 分布。

### [Target-Driven Distillation: Consistency Distillation with Target Timestep Selection and Decoupled Guidance](https://arxiv.org/html/2409.01347v1)

[当日原榜 #646](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item646)，采用 2409.01347v1。 §3 target timestep selection 与 decoupled guidance，§4 针对作者图像配置比较步数、FID/图文对齐。极少步的观察不给完整轨迹等价， teacher 样本、训练与 CFG 的成本仍在。

### [CHESS: Optimizing LLM Inference via Channel-Wise Thresholding and Selective Sparsification](https://arxiv.org/html/2409.01366v1)

[当日原榜 #655](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item655)，采用 2409.01366v1。 §3.1–3.2 与 §4 把静态阈值、稀疏质量和支持的加速 kernel 相联，FF/attention 数据分布不同。稀疏率不自动变成显存/时延收益，重新校准与回退须结合模型及生成负载。

### [Revisiting SMoE Language Models by Evaluating Inefficiencies with Task Specific Expert Pruning](https://arxiv.org/html/2409.01483v1)

[当日原榜 #695](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item695)，采用 2409.01483v1。 §§3–4 Fig. 2–3、Table 1。是否能剪取决于原池大小与任务，裁掉专家提高部署可行性但失去未见任务的容量，评测不能代表所有 token 或 EP 拓扑。

### [AdaComp: Extractive Context Compression with Adaptive Predictor for Retrieval-Augmented Large Language Models](https://arxiv.org/html/2409.01579v1)

[当日原榜 #741](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item741)，采用 2409.01579v1。 §3.1–3.4 与 §4 QA 结果比较固定 top-k。监督依赖生成器逐一尝试得到的成功，噪声/分布漂移下会欠选；省 token 需要扣掉训练标注和预测器推断费用。

### [In Defense of RAG in the Era of Long-Context Language Models](https://arxiv.org/html/2409.01666v1)

[当日原榜 #777](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item777)，采用 2409.01666v1。 §§3–4 Figures 2–4，∞Bench 的 QA 与 MC 中观察到不同阈值和倒 U 局部。保留同模型下 retrieval order 与上下文长度变化，不能据它判所有长 context 或 RAG 任务。

### [When Does Visual Prompting Outperform Linear Probing for Vision-Language Models? A Likelihood Perspective](https://arxiv.org/html/2409.01821v1)

[当日原榜 #837](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item837)，采用 2409.01821v1。 v1 方法和评估在特定 CLIP 模型、数据集与提示近似上降低比较训练开销。指标是经验选择线索，依赖 likelihood 构造、训练预算和目标分布，无确定排序保证。

### [What are the Essential Factors in Crafting Effective Long Context Multi-Hop Instruction Datasets? Insights and Best Practices](https://arxiv.org/html/2409.01893v1)

[当日原榜 #863](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item863)，采用 2409.01893v1。 §§2–3 对生成质量、训练结果和文档选择的消融。多跳率与高质量属于作者验证条件，synthetic 监督和目标测试分布可能同源，读取合并文档并不证明实际执行所有跳。

### [From Grounding to Planning: Benchmarking Bottlenecks in Web Agents](https://arxiv.org/html/2409.01927v1)

[当日原榜 #875](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item875)，采用 2409.01927v1。 v1 §§3–5 使用 Mind2Web 辅助组件与替代条件对照，定位与计划端的测量使用不同 oracle 支持。作者发现本设置计划更弱，不能宣称其他网站、实时状态、工具权限或整体结论由定位准确率确定。

### [Efficient LLM Context Distillation](https://arxiv.org/html/2409.01930v1)

[当日原榜 #877](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item877)，采用 2409.01930v1。 v1 §§2–4 的模型/GPT 生成、数据集和条件比较将训练内化与推理示例数分开。实际任务率只有有限基座、few-shot 和训练预算切片，条件内化需要额外训练，无法保证跨任务保留。

### [Foundations of Large Language Model Compression -- Part 1: Weight Quantization](https://arxiv.org/pdf/2409.02026v1)

[当日原榜 #914](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item914)，采用 2409.02026v1。 v1 PDF §§3.1–4 Algorithm 1、Tables 1–2；连续松弛后取整，校准与 format metadata 需要预算。OPT/Llama 2 的 C4 校准、WikiText-2 困惑度及 GSM8K 分开，位率和质量不是实测硬件时延。

### [OLMoE: Open Mixture-of-Experts Language Models](https://arxiv.org/html/2409.02060v1)

[当日原榜 #927](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item927)，采用 2409.02060v1。 v1 §§2、4.1 Figures 4–10、§5。模型 1B 活跃/7B 总量与 5T tokens，固定 active 的 dense 对比未匹配 total 和成本。细粒度和 shared-expert 的受控比较只在所列配置下，观察到专家选择偏好不等证明其因果职责。Ai2 后来的 release notes 记 09-03，作者博客、原榜确认 09-04 论文与公告。 已有覆盖位置为 [MODEL-MOE](../../../../books/part-02-model/21-moe.md) 的分别锁 active 与 total 参数并独立验证专家组织和路由支持。

### [Spinning the Golden Thread: Benchmarking Long-Form Generation in Language Models](https://arxiv.org/html/2409.02076v1)

[当日原榜 #932](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item932)，采用 2409.02076v1。 §§2–4 在四类场景、三种指令组织方式和 16K/32K 生成设置测受控作者任务。NIAH 的较高检索正确率不能给长输出局部事件合规，评价器、截断与模型实际输出预算须分开。

### [LinFusion: 1 GPU, 1 Minute, 16K Image](https://arxiv.org/html/2409.02097v1)

[当日原榜 #942](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item942)，采用 2409.02097v1。 §§3.3–3.5 与 §4.2 比较双向扫描、直接去 mask 的共享 gate、归一和蒸馏。512 结果中归一有轻微质量代价，未见的 1024 分辨率验证中有明显改进。16K 演示还使用低分辨率先行+SDEdit，不能从单点演示推出直接跨尺度或所有模型无损替换。

### [Matryoshka Diffusion Models 重要修订 v2](https://arxiv.org/html/2310.15111v2)

[当日原榜 #1209](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1209)，[前版 2310.15111v1](https://arxiv.org/html/2310.15111v1)。Appendix D 的 Table 2 是 ImageNet 256、8×A100 的比较，训练 batch 128、推理 batch 256。Table 3 和 D.2 的 4×8 A100 用于分阶段训练与总账。两项配置不可合并；FLOPs 和时间不能替代同配置质量。 Books 仅报告，同一作者原型的预算与比较口径。

### [FRDiff : Feature Reuse for Universal Training-free Acceleration of Diffusion Models 重要修订 v3](https://arxiv.org/html/2312.03517v3)

[当日原榜 #1231](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1231)，[前版 2312.03517v2](https://arxiv.org/html/2312.03517v2)。前版已有减 NFE、score mixing、缓存和 1.16 秒 inpainting，后版 S16/S19/S20 重编旧图。新增的是 §§12–13 的层复用选择及 SD1.4/MS-COCO 下与 DeepCache/Faster Diffusion 的 FID 与 latency 对照。§13 文中图编号与图题不同，取该节和图题。 Books 仅报告，仅验证固定扩散配置及实现。

### [Pearl: A Production-ready Reinforcement Learning Agent 重要修订 v2](https://arxiv.org/html/2312.03814v2)

[当日原榜 #1232](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1232)，[前版 2312.03814v1](https://arxiv.org/html/2312.03814v1)。旧版已有可变动作与经验回放。新 Appendix B.1 拆分当前和下一步动作集合的保存以及分配费用，C.3.1–2 明列 padded 集合与不可用动作各由哪个消费者读取。Figure 7 只验证人工提示下的 CartPole/Acrobot 动态离散 actor–critic。 Books 仅报告，库级接口和有限模拟范围。

### [Second-Order Fine-Tuning without Pain for LLMs:A Hessian Informed Zeroth-Order Optimizer 重要修订 v2](https://arxiv.org/html/2402.15173v2)

[当日原榜 #1292](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1292)，[前版 2402.15173v1](https://arxiv.org/html/2402.15173v1)。原 §5.3/Table 4 已含非可微 F1，Appendix F 已有 MultiRC 峰值显存。新 Table 3 的 Phi-2/Llama3、App E.2 Table 9 的 OPT30/66B 与 App G Table 11 的 wall clock 分开比较。受测计时配置可让模型装入单 A100、未用 NVLink，并非多机或部署测量。 Books 仅报告，没有新增一般零阶优化保证。

### [An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models 重要修订 v3](https://arxiv.org/html/2403.06764v3)

[当日原榜 #1303](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1303)，[前版 2403.06764v2](https://arxiv.org/html/2403.06764v2)。v2 Tables 2–4 已有时延、PCA/OCR-VQA 和 Video-LLaVA，相应证据在 v3 Tables 4–6。v3 Tables 2–3 的增量是 InstructBLIP 等模型及 SciQA-IMG、SeedBench、MMVet、MME 的任务条件。受测删减位置或比例变动时不能复用同一结果。 Books 仅报告，在特定剪枝和视觉任务配置下的扩域。

### [How Far Are We on the Decision-Making of LLMs? Evaluating LLMs' Gaming Ability in Multi-Agent Environments 重要修订 v3](https://arxiv.org/html/2403.11807v3)

[当日原榜 #1314](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1314)，[前版 2403.11807v2](https://arxiv.org/html/2403.11807v2)。v2 已有八游戏、合作/背叛/顺序类别及设置鲁棒性。v3 Tables 1–2 新增 Gemini1.5 Pro、Llama3.1 等对照。名次绑定规则、对手和输出定义，不外推至开放多 Agent 环境。 Books 仅报告，现有评估的模型扩域。

### [TurkingBench: A Challenge Benchmark for Web Agents 重要修订 v3](https://arxiv.org/html/2403.11905v3)

[当日原榜 #1315](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1315)，[前版 2403.11905v2](https://arxiv.org/html/2403.11905v2)。众包来源是旧证据。v3 §4.2 的一名作者复核 16 个任务、144 个字段，134 个可解析，其中 80/134 的模型与人类结果一致。v3 还增 InternVL2 等的字段对照。少量人工诊断可解释评价协议的盲点，不能归因到真实浏览或执行故障。 Books 仅报告，只支持受测字段和评价设置。

### [Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone 重要修订 v4](https://arxiv.org/html/2404.14219v4)

[当日原榜 #1353](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1353)，采用 2404.14219v4。 与[前版](https://arxiv.org/html/2404.14219v3)定位差额。 v4 §7 技术规格、SFT/DPO、Tables 5–7 与 §7.4。BLINK 和 VideoMME 的答案提取和评测流程与原公开协议不齐，比较只限该表。作者正式模型在 08 月已具名，09-04 是报告证据增量。

### [Dissociation of Faithful and Unfaithful Reasoning in LLMs 重要修订 v2](https://arxiv.org/html/2405.15092v2)

[当日原榜 #1396](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1396)，[前版 2405.15092v1](https://arxiv.org/html/2405.15092v1)。v1 Appendix C 已有敏感性。v2 §7 重新分组呈现，Appendix B 新看 GPT-4 自然错误。200 条人工标注筛出 74 个相关错误，其中 7 项为计算错误、6 项含跳步。保留原偏差与适用分布，不能称所有模型的错误可恢复率。 Books 仅报告，证据是局部评估扩充。

### [Low-Rank Quantization-Aware Training for LLMs 重要修订 v3](https://arxiv.org/html/2406.06385v3)

[当日原榜 #1418](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1418)，[前版 2406.06385v2](https://arxiv.org/html/2406.06385v2)。v2 已有 A100 和 Llama1 权重/激活。v3 Table 4 新 INT2，Table 5 扩充 Llama1/2 W+A，Tables 3/A8 定位单 A100 80GB 的受测训练时间与显存条件。没有对应设备的端到端推理服务测量。 Books 仅报告，这是已有 QAT 机制的具体配置增证。

### [OccamLLM: Fast and Exact Language Model Arithmetic in a Single Step 重要修订 v4](https://arxiv.org/html/2406.06576v4)

[当日原榜 #1420](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1420)，[前版 2406.06576v3](https://arxiv.org/html/2406.06576v3)。v4 Appendix C 新 numeric-only decoder，router 仍标准；作者量化 MGSM 相对英语的降幅。v3 Appendix C 的替代结构移到 v4 Appendix D。两项增量只说明训练目标和语言人口导致的边界，不能给一般算术或多语路由保证。 Books 仅报告，只覆盖同一家族的验证任务。

### [A Fundamental Trade-off in Aligned Language Models and its Relation to Sampling Adaptors 重要修订 v2](https://arxiv.org/html/2406.10203v2)

[当日原榜 #1423](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1423)，[前版 2406.10203v1](https://arxiv.org/html/2406.10203v1)。更紧 Chernoff 界在 v1 Appendix C 已有。v2 §§4、7 和 Appendix A 新给 local 与 global 对照。局部归一的条件不可从全局目标搬用；全局 IMH 的提议分布、参考支持、收敛和额外成本需分开核。 Books 仅报告，保留受限公式和评测的版本差额。

### [LongRAG: Enhancing Retrieval-Augmented Generation with Long-context LLMs 重要修订 v3](https://arxiv.org/html/2406.15319v3)

[当日原榜 #1437](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1437)，[前版 2406.15319v2](https://arxiv.org/html/2406.15319v2)。v3 §§3.4–3.5 的 Qasper/MultiFieldQA 采用 token-F1，不能与原 NQ/HotpotQA EM 横比。图 3–4、200 样本、检索粒度和 reader 对照在 v2 已公开。 Books 仅报告，是既有检索/reader 分工的评测扩域。

### [AudioBench: A Universal Benchmark for Audio Large Language Models 重要修订 v3](https://arxiv.org/html/2406.16020v3)

[当日原榜 #1440](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1440)，[前版 2406.16020v2](https://arxiv.org/html/2406.16020v2)。三集 judge Spearman 和鲁棒性在 v2 已公开。v3 Table 3 新的 Qwen2-Audio 结果仅限该模板、集合及能力定义。相关性不是人类真值，也不能证明跨数据分布的可靠性。 Books 仅报告，同协议的模型增补。

### [DocKylin: A Large Multimodal Model for Visual Document Understanding with Efficient Visual Slimming 重要修订 v2](https://arxiv.org/html/2406.19101v2)

[当日原榜 #1442](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1442)，[前版 2406.19101v1](https://arxiv.org/html/2406.19101v1)。v1 Table 7 已有 APS 跨模型。v2 Figure 5 和相应消融增加 APS/DTS mask 及反向 DTS，表格、跨行和其他输入受不同影响。从头训练与只删 token 的费用分开，不能推广至自然图像。 Books 仅报告，反例限文档域和现有模型。

### [InfiniBench: A Comprehensive Benchmark for Large Multimodal Models in Very Long Video Understanding 重要修订 v2](https://arxiv.org/html/2406.19875v2)

[当日原榜 #1443](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1443)，[前版 2406.19875v1](https://arxiv.org/html/2406.19875v1)。四类型原已公布。v2 Appendix A 增 9 人对部分生成问答的人工复核，补充 GPT-4o/Gemini Flash 相关输入与采样。平均时长从 76.34 改为 52.59，两版仍报 108.2K，原因未披露。不能用榜单代替人类核验。 Books 仅报告，数据集与输入配置限定的增证。

### [LLaVaOLMoBitnet1B: Ternary LLM goes Multimodal! 重要修订 v2](https://arxiv.org/pdf/2408.13402v2)

[当日原榜 #1549](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1549)，采用 2408.13402v2。 与[前版](https://arxiv.org/pdf/2408.13402v1)定位差额。 v1/v2 PDF §III–IV 和 Table 2。v1 该 1B 模型 SQA-I 34.2、v2 TextVQA 26.3，前后 POPE 66.92 和 VQAv2 68.41 保持。第三列衡量的任务与缺失对照均改变，不能跨列连成回归。混合 ternary 主干的整体端侧运行、完整训练复现仍需另证。

### [ReST-MCTS：树搜索墙钟成本新增对照](https://arxiv.org/html/2406.03816v2)

[当日原榜 #1411](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1411)，[前版 2406.03816v1](https://arxiv.org/html/2406.03816v1)。原 v1 已有固定 token budget。v2 Appendix E.3/Table 6 的首个任务四个比较组依次 41、43、73、108 秒，MATH 依次 37、33.5、34.5、41.5 秒。作者单题协议没有统一到同准确率或线上并发与 SLO。 Books 仅报告，只支持该研究配置的成本反例。

### [DiscoPOP：损失权重公式与实现口径修订](https://arxiv.org/html/2406.08414v2)

[当日原榜 #1422](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1422)，[前版 2406.08414v1](https://arxiv.org/html/2406.08414v1)。§6.1 Eq.4–5 与 Appendix E.6 所写 gate 由 ρ/τ 变 βρ/τ，Eq.4 的 logistic 权重却与 Eq.5 和正文等权叙述冲突，两式在 ρ=0 的损失相差 ln 2。Appendix E.6 的原生成代码两版都使用 sigmoid(logits) 与两非负权重，作者说明 IMDb 另用修正代码。附录的指数符号另有沿袭冲突，不从公式拼接实现。 Books 仅报告，只保留有定位的文稿纠错；实际运行实现未闭。

### [BRU：偏差分类的分级人工诊断](https://arxiv.org/html/2406.10999v2)

[当日原榜 #1426](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1426)，[前版 2406.10999v1](https://arxiv.org/html/2406.10999v1)。v1 已有弃权和两类偏差判断。v2 §§3.4、5.4/Table 8 以 205 题核 GPT-4o 路由，65% 子类匹配与另 15% 父类/同义匹配分开。无同样本的下游 answer accuracy 单因素对照。 Books 仅报告，仅验证部分中间评价节点。

### [PD-APE：双支空间门控的负面对照](https://arxiv.org/html/2407.14491v2)

[当日原榜 #1476](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item1476)，[前版 2407.14491v1](https://arxiv.org/html/2407.14491v1)。v2 Tables 5–6 在 ScanRefer 中比较只作用周围布局分支和施加到双支，Acc@0.5 分别 45.5 和 44.8。过滤目标点是作者解释，不单独确证因果；两支及几何位置输入是旧机制。 Books 仅报告，仅支持有限布局定位的负面配置证据。

### [Claude Enterprise 首次发布](https://web.archive.org/web/20240904153123id_/https://www.anthropic.com/news/claude-for-enterprise)

当期官方快照在 09-04 15:31:23 UTC 已到达，保留原作者技术声明。企业用户可用 500K，GitHub 同步是 early beta，审计与 SCIM 标为未来。用户治理条款和模型机制分别处理。

### [Claude 1 / Claude Instant 退役通知](https://platform.claude.com/docs/en/about-claude/model-deprecations#2024-09-04-claude-1-and-instant-models)

官方生命周期页 §2024-09-04 记录当日通知和 11-06 实际退役。七个历史标识可以确定。现页当前替代型号表会更新，无法据此宣称 2024 年推荐同型号。本次只采用退役兼容边界。

### [Yi-Coder 的代码继续预训练和长输入测试](https://web.archive.org/web/20240904152717id_/https://huggingface.co/blog/lorinma/yi-coder)

来自 01.AI DevRel 的同期原文在 09-04T15:27:17Z 已被捕获。作者说明 9B 从 Yi-9B 继续训练，新增 2.4T token，来源是仓库级代码和过滤的 CommonCrawl。1.5B/9B 各有 base 与 chat，但该训练数字只归 9B。LiveCodeBench 的作者数据时段及采样协议与 128K `Needle in the code` 的插入函数检测不同。合成定位成功不能代表任意跨文件语义或正确编辑，成绩也不能分别归到代码来源、续训 token 或上下文预算。其中代码验证限原论文公开的良性任务。作者原文公告与权重存储的对象时间分开，现行项目页以 09-05 记的交付渠道如有独立版本差额再定点核。

代表性排除、日期分责及精确版本对照见[原始筛选记录](../_sources/daily-20240905/SCREEN.md)。

## 5. 缺口与下一步

**本窗终态保留项。** 下列材料不用于正面证据、Books 或无遗漏断言。

- Google Research、Meta FAIR、智谱、ERNIE 和 MiniMax 的 09-04 官方历史日级索引未取得。字节 Seed 有目标年份接口，但返回数和总数不一致。现在只能保留各源的可见段与具名证据。需要可解析的同期官方目录、精确到日的官方作者稿／发布记录，或有日期的原始项目工件，按 §2 对应源定点重开。
- Kimi `$web_search` 只有月份，既有历史公开页面进入环境验证后停止。以精确日期的原公告或具名发布版本重开。
- 混元全源及同身份材料处于用户停止。只在用户明确恢复且原入口可读后重开。既知 Google/OpenReview 身份保持既有停止条件，仅用户明确允许恢复该具体身份且有合规原件时才按原停点恢复。

窗外日期线索另行移交。DeepSeek V2.5 为 09-05，Qwen2-VL-72B 权重工件为 09-17，Seed-Music 项目页为 09-18。ViewCrafter 精确 README 将单视角代码/权重发布标为 09-01，09-04 后到原榜和新增的在线链接见筛选记录。仅在真实目标日处理其独立角色。

## 6. 复核

复核者：`/root`（非原报告作者），`/root/week_acceptance`（替换版本和补入的 Yi-Coder）

结论：通过

校准和终审覆盖 55 个 New 的榜位、精确稿、必要方法和实证，及 Anthropic 两项产品的历史原文、退役生效和替代型号的版本边界。重新核对 DDD 的单 A40 实验和 44% 分母，按原验收收窄六个高分仅报告判断。非作者复核 21 个入选 Replacement 的前后版本，移出 ConFiner，修正 FRDiff、FastV、LongRAG 等已有证据的归属，补 ReST-MCTS、DiscoPOP、BRU 和 PD-APE。复核者独立恢复 01.AI 同日原稿，验实际发布时间边界与技术范围。

代表性排除按来源、主题和拒绝理由分层复查。样本包括三类正文未变/格式变化修订、官方撤回 N#188、早期公开 ViewCrafter、领域应用和对抗材料身份以及否定盲点的评测分母。宽原榜只按其记录的主题和纠错等信号检查。Ch26/Ch39 写前与实际写后各通过，和工作树快照比较各新增一段且索引保持。V3、Markdown 内链和工作区及暂存区 whitespace 校验通过。
