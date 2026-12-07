# Daily Research — 2025-01-25

**规范：** V3
**窗口：** 2025-01-24 ～ 2025-01-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:09:41+08:00

## 1. 结论

本窗最清楚的取舍是：低比特产物必须与消费端一起验，GUI Agent 的任务成功、操作权限与实际生效也必须分别取证。MambaQuant 的窄命题已整合到 Ch49：Hadamard 重分布幅度，不保证相关通道的方差等化；对 SSM 还要观察 scan 中间量，而不只核接口张量或驻留状态。另有 iServe 的分配置估算、VideoReward 的带噪奖励反例、零样本自验的不稳定收益；这些研究都不能替代目标负载或执行权限的验收。

本窗 36 个材料家族：1 个机构发布、30 个 arXiv 首公开、5 个重要修订。26 个标准审阅与 10 个深入审阅均已完成；一处书稿整合通过写后复核，五项已有覆盖不重复写入。未复现实验。

## 2. 来源覆盖

以下是每日应查来源；查询、停止位置和原始证据见[发现记录](../_sources/daily-20250125/DISCOVERY.md)。未用旧 Weekly，也未扫描 Weekly 组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究](https://openai.com/research/)及 [Operator 产品文](https://openai.com/index/introducing-operator/)、[CUA](https://openai.com/index/computer-using-agent/)、[日签系统卡 PDF](https://cdn.openai.com/operator_system_card.pdf)；核实官方直播时间与初始产品范围 | 已检查 | 只认定产品发布会；各网页上架时分未披露，不将后加 API 内容回溯 |
| SRC-ANTHROPIC | [窗内 Research 快照](https://web.archive.org/web/20250124091118id_/https://www.anthropic.com/research)及研究原页：显见条目 Clio／Alignment Faking 为 2024-12，Constitutional Classifiers 为 2025-02；定点检查中未发现本窗新事件 | 已检查 | 快照只证明该页所列及定点查询边界 |
| SRC-GOOGLE-AI | [Google Research 2025-01](https://research.google/blog/2025/01/) 到月列表底，Chain of Agents 是 NeurIPS 2024 既有成果回顾；DeepMind Research 对窗边的 MONA、Imagen 3 定点查原件，未发现本窗新增；跳过用户排除家族 | 已检查 | 不外推到被排除家族或论文库未索引项 |
| SRC-META-AI | [窗内 Research 快照](https://web.archive.org/web/20250124134415id_/https://ai.meta.com/research/) 的 Research/Featured Projects、限窗检索 Meta/FAIR Blog；另回到 Meta Reality Labs 作者 v1 认定眼动研究 | 已检查 | Research 首页不是全部 FAIR/Reality Labs 论文集合 |
| SRC-QWEN | [官方博客分页](https://qwenlm.github.io/page/4/) 读到 01-14 页尾，日期顺序跨过 01-21 和 01-26，后者为 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)；1M 和 Max 分别更晚 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方新闻](https://www.deepseek.com/en/news/)、[R1](https://www.deepseek.com/en/news/deepseek-r1/)（01-20）和 arXiv 边界；状态站点命中并非本窗新技术报告 | 已检查 | 不将旧 R1 或发现时间重算为本窗贡献 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog) 与 [MoonshotAI 的 k1.5](https://github.com/MoonshotAI/Kimi-k1.5)／[原稿](https://arxiv.org/abs/2501.12599v1) 核身份和窗口，非本窗重复发布 | 已检查 | Blog 历史索引不齐，结论限本窗定点证据 |
| SRC-TENCENT-HUNYUAN | 用户排除整个来源；没有访问或以其他入口补做 | 不适用 | 用户限定范围，不推断无命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查；[GLM-4 发布记录](https://github.com/zai-org/GLM-4)及 [GLM-4-Voice 原稿](https://arxiv.org/abs/2412.02612)核旧技术和后续 04-14 发布，未见窗内相关机制披露 | 已检查 | 现代页面不保完整历史索引 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)／[Portfolio](https://seed.bytedance.com/en/seed_model_portfolio)和[Seed Edge 公告](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program)。Seed1.5 01-22、UI-TARS 01-21；Seed Edge 01-23 是计划／招聘，没有可审的新结果 | 已检查 | 不将后续项目产出回填到计划公告 |
| SRC-BAIDU-ERNIE | [官方研究](https://ernie.baidu.com/research)及[博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)；已见百度作者 EICopilot，按企业图谱应用排除 | 已检查 | 现代目录缺旧日全量快照，不宣称全站无遗漏 |
| SRC-XIAOMI-MIMO | [MiMo 官方目录](https://mimo.xiaomi.com/)和[小米 2025 中期公告](https://ir.mi.com/static-files/6b037e23-508f-4fc5-88ee-d26ad68cdff3)确认首个 MiMo 开源推理模型在 2025-04 | 不适用 | 指定 MiMo 研究发布源历史阶段尚未启动 |
| SRC-MINIMAX | [官方新闻](https://www.minimax.io/news/minimax-01-series-2)、[研究入口](https://www.minimax.io/blog)、[官方 MiniMax-01 原稿](https://arxiv.org/abs/2501.08313)；MiniMax-01 为早于本窗的 1 月事件，未见独立新版本 | 已检查 | 历史站点未索引部分不作零命中声明 |
| SRC-ARXIV | [2025-01-24 CS 官方公告快照](https://web.archive.org/web/20250124120339id_/https://arxiv.org/list/cs/new)新增、交叉和修订三节到尾；12 个相关分类按主题筛选，DataCite 补线索 | 已检查 | 覆盖窄主题切片，不是全 CS／全网召回 |
| SRC-OPENREVIEW | 按需核 ICLR 2025 三条已知早稿与一条 TMLR 身份；仅定点，不扫投稿，不访问用户排除家族 | 已检查 | 无 |
| 补检：[ACL Anthology](https://aclanthology.org/events/coling-2025/) | COLING 日程和 proceedings 导航，只核窗口交界；1 月 24 日是会议日程结束，不作为任何未见原稿的首公开凭据 | 已检查 | 逐篇网页只有月份不推断精确发布日，没有扩成会议全量队列 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Operator / Computer-Using Agent](https://openai.com/index/computer-using-agent/) | 2025-01-24 | 通用 GUI 的观察／动作模型与权限监督分层，2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#observation-interface-必须独立于-action-clock) |
| [iServe: An Intent-based Serving System for LLMs](https://arxiv.org/html/2501.13111v1) | 2025-01-24 | 从少层模型的实测外推配置画像，将服务资源放置与应用目标衔接，2 + 2 + 2 = 6 | 标准完成 | 仅报告：实测原型与成本边界 |
| [QRazor: Reliable and Effortless 4-bit LLM Quantization by Significant Data Razoring](https://arxiv.org/html/2501.13331v1) | 2025-01-24 | 将量化网格、显著位压缩和直接消费编码的乘加分开，2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [Do as We Do, Not as You Think: the Conformity of Large Language Models](https://arxiv.org/html/2501.13381v1) | 2025-01-24 | 用独立答题、正确同伴和错误同伴的配对协议识别多数意见对答案的改写，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控同伴消息的评价证据 |
| [ExLM: Rethinking the Impact of MASK Tokens in Masked Language Models](https://arxiv.org/html/2501.13397v1) | 2025-01-24 | 把单一掩位扩成多状态并对齐跨状态转移，区分观察歧义和特殊 token 本身，2 + 1 + 2 = 5 | 标准完成 | 仅报告：文本编码器的受限训练分支 |
| [MambaQuant: Quantizing the Mamba Family with Variance Aligned Rotation Methods](https://arxiv.org/html/2501.13484v1) | 2025-01-24 | 区分正交变换、校准协方差的通道方差和 SSM scan 中间异常值，2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [Improving Contextual Faithfulness of Large Language Models via Retrieval Heads-Induced Optimization](https://arxiv.org/html/2501.13573v1) | 2025-01-24 | 利用模型内生的不忠实反例训练同一模型的双条件响应，并加对照解码，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控检索集合与解码开销 |
| [QMamba: Post-Training Quantization for Vision State Space Models](https://arxiv.org/html/2501.13624v1) | 2025-01-24 | 分别量化离散化转移参数的偏斜分布和 hidden state 的时变分布，2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉 SSM 校准工作点 |
| [Sigma: Differential Rescaling of Query, Key and Value for Efficient Language Models](https://arxiv.org/html/2501.13629v1) | 2025-01-24 | 独立设置 K/V 分组并另行扩大 Q，增加低成本缓存与评分接口的选择轴，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#k-与-v-不必同步减少) |
| [LVPruning: An Effective yet Simple Language-Guided Vision Token Pruning Approach for Multi-modal Large Language Models](https://arxiv.org/html/2501.13652v1) | 2025-01-24 | 冻结底模并训练按语言条件选择视觉 tokens 的分层裁剪器，2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定 VLM 的质量／运算量对照 |
| [DI-BENCH: Benchmarking Large Language Models on Dependency Inference with Testable Repositories at Scale](https://arxiv.org/html/2501.13699v1) | 2025-01-24 | 在文本依赖匹配外，用仓库 CI 测试验证预测清单的可执行性，2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定仓库工作流的评价 |
| [Episodic Memories Generation and Evaluation Benchmark for Large Language Models](https://arxiv.org/html/2501.13121v1) | 2025-01-24 | 把事件键、跨事件检索与时间排序拆成可以分别失败的任务，2 + 2 + 2 = 6 | 标准完成 | 仅报告：事件记忆的限定负结果 |
| [Zero-Shot Verification-guided Chain of Thoughts](https://arxiv.org/html/2501.13122v1) | 2025-01-24 | 零样本逐步自判不能稳定替代同样本预算的多数票，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限推理预算的负结果 |
| [Preference Curriculum: LLMs Should Always Be Pretrained on Their Preferred Data](https://arxiv.org/html/2501.13126v1) | 2025-01-24 | 用强弱代理模型 PPL 差分把固定数据池组成分阶段的预训练混合，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限训练规模和代理选取 |
| [S-LoRA: Scalable Low-Rank Adaptation for Class Incremental Learning](https://arxiv.org/html/2501.13198v1) | 2025-01-24 | 先保留旧任务方向、重学幅度并扩新方向，再使用单一最终模型，2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像类增量的局部结果 |
| [Scaling for Fairness? Analyzing Model Size, Data Composition, and Multilinguality in Vision-Language Bias](https://arxiv.org/html/2501.13223v1) | 2025-01-24 | 跨图文模型、训练规模和语言的偏差表现不具单调关系，2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线审计，不给数据规模因果结论 |
| [State Combinatorial Generalization In Decision Making With Conditional Diffusion Models](https://arxiv.org/html/2501.13241v1) | 2025-01-24 | 对已知要素的新组合单独留出并以条件轨迹策略对比值估计路径，2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模拟策略和要素定义 |
| [RAG-Reward: Optimizing RAG with Reward Modeling and RLHF](https://arxiv.org/html/2501.13264v1) | 2025-01-24 | 把归因、幻觉、覆盖和冗余分标，并比较通用奖励模型的任务转移，2 + 1 + 2 = 5 | 标准完成 | 仅报告：受标注器和检索数据限制的 RM 审计 |
| [RAMQA: A Unified Framework for Retrieval-Augmented Multi-Modal Question Answering](https://arxiv.org/html/2501.13297v1) | 2025-01-24 | 候选 pointwise 召回后联合生成证据顺序和答案，另验候选顺序扰动，2 + 1 + 2 = 5 | 标准完成 | 仅报告：两套多模态 QA 的排序实现 |
| [SplitLLM: Hierarchical Split Learning for Large Language Model over Wireless Network](https://arxiv.org/html/2501.13318v1) | 2025-01-24 | 分割 LoRA 前向和反向，将端侧显存需求移动到云边链路及同步，2 + 1 + 2 = 5 | 标准完成 | 仅报告：无线条件下的模拟放置选择 |
| [MSF: Efficient Diffusion Model Via Multi-Scale Latent Factorize](https://arxiv.org/html/2501.13349v1) | 2025-01-24 | 把扩散目标分成低频基础与高分辨率残差，各尺度独立选择采样预算，2 + 2 + 2 = 6 | 标准完成 | 仅报告：256² 类条件图像的工作点 |
| [Softplus Attention with Re-weighting Boosts Length Extrapolation in Large Language Models](https://arxiv.org/html/2501.13428v1) | 2025-01-24 | 保留行 L1 归一并独立选择正值变换、按长度定标与选择性重权，2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 GPT-2 型训练与长度外推试验 |
| [Adaptive Testing for LLM-Based Applications: A Diversity-based Approach](https://arxiv.org/html/2501.13480v1) | 2025-01-24 | 用既有用例表现反馈选下一项，比较固定执行预算内的失败发现，2 + 1 + 2 = 5 | 标准完成 | 仅报告：受数据集、距离函数及预算限制 |
| [RECALL: Library-Like Behavior In Language Models is Enhanced by Self-Referencing Causal Cycles](https://arxiv.org/html/2501.13491v1) | 2025-01-24 | 不改因果掩码也能通过训练中可达的回环指针复述先前片段，2 + 2 + 2 = 6 | 标准完成 | 仅报告：约束序列下的机制反例 |
| [LLMs Can Plan Only If We Tell Them](https://arxiv.org/html/2501.13545v1) | 2025-01-24 | 用含回退轨迹的几个示例与重述状态提示引导模型搜索，2 + 2 + 2 = 6 | 标准完成 | 仅报告：形式任务和示例预算限制 |
| [How to Complete Domain Tuning while Keeping General Ability in LLM: Adaptive Layer-wise and Element-wise Regularization](https://arxiv.org/html/2501.13669v1) | 2025-01-24 | 用通用数据的逐参数重要性与逐层权重约束 LoRA 调整，2 + 1 + 2 = 5 | 标准完成 | 仅报告：受观测量与目标任务限度约束 |
| [EventVL: Understand Event Streams via Multimodal Large Language Model](https://arxiv.org/html/2501.13707v1) | 2025-01-24 | 用多个时空聚合窗从事件流构建表示并和 RGB／文本语义对齐，2 + 2 + 2 = 6 | 标准完成 | 仅报告：事件流语言描述的作者结果 |
| [RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation](https://arxiv.org/html/2501.13726v1) | 2025-01-24 | 将检索质量代理放入冲突证据的偏好优化，2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工构造的检索冲突对照 |
| [Eye Gaze as a Signal for Conveying User Attention in Contextual AI Systems](https://arxiv.org/html/2501.13878v1) | 2025-01-24 | 把视线到对象的定位误差与输入上下文帮助分开量测，2 + 1 + 2 = 5 | 标准完成 | 仅报告：近场模态传感的局部试验 |
| [Improving Video Generation with Human Feedback](https://arxiv.org/html/2501.13918v1) | 2025-01-24 | 终态人评不能直接提供带噪状态上的采样梯度，2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#metric-geometry-reward-只能提出几何改进方向) |
| [Temporal Preference Optimization for Long-Form Video Understanding](https://arxiv.org/html/2501.13919v1) | 2025-01-24 | 按短片段与全片时间依赖构造不同的证据降质偏好对，2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定视频模型的时间证据对照 |
| [URSA: Understanding and Verifying Chain-of-thought Reasoning in Multimodal Mathematics (v2)](https://arxiv.org/html/2501.04686v2) | 2025-01-24 | 重要修订：增加对照、模型／样本口径与公开产物信息；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) |
| [A Training-free Sub-quadratic Cost Transformer Model Serving Framework With Hierarchically Pruned Attention (HiP v3)](https://arxiv.org/html/2406.09827v3) | 2025-01-24 | 重要修订：增加对分层近似所依赖注意力偏移分布的检验；不重复评分 | 深入完成 | 仅报告：分布反例和受限开销 |
| [Catastrophic Failure of LLM Unlearning via Quantization (v2)](https://arxiv.org/html/2410.16454v2) | 2025-01-24 | 重要修订（安全）：拓展对其他方法的部署后复核范围；不重复评分 | 深入完成 | 仅报告：只留防御侧验收边界 |
| [Aligning Visual Contrastive learning models via Preference Optimization (v2)](https://arxiv.org/html/2411.08923v2) | 2025-01-24 | 重要修订：增加多个偏好目标的受控比较与正常能力回归；不重复评分 | 深入完成 | 仅报告：CLIP 参数与防御对照的条件性 |
| [Jasper and Stella: distillation of SOTA embedding models (v2)](https://arxiv.org/html/2412.19048v2) | 2025-01-24 | 重要修订：阐明多教师蒸馏与新增指令措辞敏感度试验；不重复评分 | 深入完成 | 仅报告：样本与任务有限，部署未量测 |

## 4. 证据与知识整合

### [OpenAI Operator / Computer-Using Agent](https://openai.com/index/computer-using-agent/)

[官方发布直播](https://www.youtube.com/watch?v=CSE77wAdDLg)标注 2025-01-23 10:00 PST、北京时间 01-24 02:00；这是研究预览的发布会归属，不断言三份网页的绝对上架时刻。[首发产品文](https://openai.com/index/introducing-operator/)与[系统卡 PDF 的初始内容](https://cdn.openai.com/operator_system_card.pdf)日签 Jan 23，仅取 PDF 的 §4 当期防御条款，March 11 API 增补不回算。发布范围是美国 Pro 的研究预览，不是 API 或全球可用。CUA 使用截图反馈、带动作历史的判断和鼠标／键盘动作；这降低站点专用 API 的接入要求，却把界面变化、权限以及动作落地确认留给运行时。

CUA 技术披露的原表将 OSWorld、WebArena、WebVoyager 分开报告；三者环境、任务与 evaluator 不同，步数预算也会改变 OSWorld 结果，不能合成一个成功率或推算工作流 SLA。系统卡的确认、用户接手、限制高风险动作、独立监控是防御层，厂商受控评估不保证未知网页或状态都能被拦下。Ch84 的观察／动作时序、control plane 风险 transition 与证据回执，以及[Ch72 安全边界](../../../../books/part-06-ai-infrastructure/72-security.md)已分别承担这套分责；不采用未知训练配方或普遍安全声明。

### [iServe: An Intent-based Serving System for LLMs](https://arxiv.org/html/2501.13111v1)

v1 §4–6、§8 和 Appendix A.2。指纹保留同一 decoder 架构的独特组件，但只实例化一到两个 hidden layers；在少量配置上取得内存、TTFT 与 TPOT，并按重复层及配置结构外推，再结合目标和当前 GPU/队列状态选择可部署配置。它不是用一个离线 latency 常数替代 placement，也不是把单层计时无条件乘以层数。作者在其推理引擎和 Azure 请求形态下分别测试 profile 成本和线上目标；模型、压缩和硬件实现换代仍需重校，不把其原型百分比外推异构硬件、质量等价或线上 SLO。官方 New 区修复了 v1 提交与登记跨日的归属问题。

### [QRazor: Reliable and Effortless 4-bit LLM Quantization by Significant Data Razoring](https://arxiv.org/html/2501.13331v1)

v1 §4、§5.1–5.3 表 1、4、5。先做较宽整数的静态 ABS 量化（权重每通道、激活每张量、KV 每头），再由组共享标记选择保留显著位；权重可离线压缩，激活和 KV 在线处理。专用算术单元先乘窄码、随后按标记校正乘积，而非先恢复两个宽操作数；标记并未免费消失。表 4 的 W4A4KV4 组大会更省标记，却显著恶化受测 LLaMA2-7B 的准确率；任务口径为长度 2048、batch 1，不是服务并发。面积变化来自作者 65 nm RTL 综合的 MAC 对照，不是实硅设备或通用 GPU 吞吐。Ch49 已区分有效位宽、metadata、可执行 kernel 以及真正的端到端成本；不新增一条品牌路径。

### [Do as We Do, Not as You Think: the Conformity of Large Language Models](https://arxiv.org/html/2501.13381v1)

v1 §2–5、表 1 和附录 D。对 BBH 切片保持题目，比较原始独答、预置正确或错误的同伴答案，以及加入历史互动的两个对应协议；一个指标统计原本答对后来变错，另一个衡量保持独立的行为。对多数规模和历史的反应随模型／任务改变，因此不能把一致意见当独立验证的票数，也不把显式放入上下文的同伴当真实团队或认知因果。角色提示与再次检查的防御会消耗上下文和调用，不能保证自由交互中的正确性。

### [ExLM: Rethinking the Impact of MASK Tokens in Masked Language Models](https://arxiv.org/html/2501.13397v1)

v1 §3、§4、§5.2、附录 L。先构造带输入冗余的 MLM 对照，区分语义观察被破坏和 `[MASK]` 的特殊符号问题；用多个 hidden states 展开每个掩位，显式学习状态间转移，以动态规划在 DAG 上做训练对齐。GLUE／SQuAD 2.0 报告五 seed 中位数；扩状态增加序列、对齐和训练成本，附录稀疏 DAG 的代价与质量也没有同时支配原版。受测结论限文本掩码编码，其中的分子任务不采用。

### [MambaQuant: Quantizing the Mamba Family with Variance Aligned Rotation Methods](https://arxiv.org/html/2501.13484v1)

v1 §4.1–4.3、附录 A.3–A.4 和表 1–4。固定 Hadamard 不能保证相关通道在旋转后方差一致；先对角化固定校准协方差、再用归一化 Hadamard 可等化该协方差的新对角，并非等化长尾。作者将 gate、output projection 与 scan/matmul 中间量分开诊断；在线 smoothing 须沿真实 SiLU 和 scan 依赖处理，不能跨非线性任意折叠。Vim-T† 表 1 W8A8 为 FP16 78.3、QuaRot 57.4、作者 77.8；表 2 Mamba-2.8B W4A8 与 QuaRot 同为 58.5、FP16 62.2。视觉使用测试集的校准抽样，语言为动态量化；任务准确率不证明 Mamba2/GDN、低位 state storage 或生产吞吐。

已在 [Ch49「量化前先诊断分布」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)原 WHT 变换资格段后补两个论证段：一个二通道反例和一个 SSM 消费路径的课题。写后由非写入者复核实际正文、前后衔接和 Review notes。Ch22 保留 scan 算法，Ch54 保留量化驻留状态的递归误差，不重复写入。

### [Improving Contextual Faithfulness of Large Language Models via Retrieval Heads-Induced Optimization](https://arxiv.org/html/2501.13573v1)

v1 §2.2、§3、§5–6／表 2 与限定。用 retrieval heads 的受控消融识别模型自身的非忠实生成，做有条件的双类训练与对照解码。GroundBench 由五套长问答材料整理，限定证据已足够回答，表 2 的质量与忠实度自动判据和另行的人评不是同一量尺；不能外推缺证据、混检索或事实裁决。条件解码多消耗候选计算；模型内识别出的 head 与检索证据使用相关，不签唯一因果或生产无幻觉。定点查 2024 ARR 投稿线索，未找到较早公开的同核正文；正式 [ACL 2025 原页](https://aclanthology.org/2025.acl-long.826/)更晚，投稿本身不是公开。

### [QMamba: Post-Training Quantization for Vision State Space Models](https://arxiv.org/html/2501.13624v1)

v1 §3.2–3.5、§4.1–4.3、图 3、表 1。消融先分别定位视觉 SSM 的离散转移参数和 hidden state 两条敏感通路，再用偏斜尾部的量化表和分时段定标分别处理。Vim／VMamba ImageNet 表 1 比较 W8A8、W6A6、W6A4 的 Top-1／Top-5，并未测语言生成或设备端服务时延。它不同于 MambaQuant 的协方差旋转；时序分组需要考虑标记、校准的时段代表性与消费者代价，不能拿视觉分类分数替 recurrent 误差或 runtime 稳定性验收。

### [Sigma: Differential Rescaling of Query, Key and Value for Efficient Language Models](https://arxiv.org/html/2501.13629v1)

v1 §2–3、表 8、图 6。Sigma-1.5B 的示例 K 有 4 个 head、V 有 16 个；Q 容量另作调整，评分与取回内容的映射不再共用一个 KV 分组数。若后端要求对称，补齐复制 K 会抵消该部分缓存节省；作者 FlexHeadFA 的方案为 K/V 分别取址。H100 80 GB 上表 8 是两个注意力子核的采样（生成 10 tokens、前缀 2k–32k）；图 6 的 CUDA event 累计三个相关部件，作者图中的较短配置慢于其假想对称 GQA 对照，较长配置反转。这不是完整同质 serving 工作负载，不能由此推出任意批量、精度或请求 SLO 下的收益。Ch15 已有「K 与 V 不必同步减少」承载 `H_k/H_v` 和缓存形状的分责，因此不再写第二遍。

### [LVPruning: An Effective yet Simple Language-Guided Vision Token Pruning Approach for Multi-modal Large Language Models](https://arxiv.org/html/2501.13652v1)

v1 §3–5、表 1–2、图 1/3/4。按文本与视觉的 cross-attention 打分，经过第 1、8、16 层时逐步保留 top-k 视觉 token；新增 decision modules 要训练，原 LLaVA-1.5-7B 参数冻结。九项 VQA／指令任务显示不同保留率的质量差异；作者 62.1% 的运算减少用单图与 30 文本 token 的 dummy input 计算，不是实测时延、通用吞吐或多图长对话的数据。任务需要后续再读取已丢视觉证据时，这一结果不代替完整视觉路径。

### [DI-BENCH: Benchmarking Large Language Models on Dependency Inference with Testable Repositories at Scale](https://arxiv.org/html/2501.13699v1)

v1 §4–6、表 3–6 和 Limitations。筛选验证过 CI 的 581 个 Python／C#／Rust／JavaScript 仓库，再隐藏所测依赖清单。预测名字的 precision/recall 和恢复依赖后测试的通过率分别记录；作者最好报告的执行通过率 42.9%，还用替换预测 metadata 的 oracle 对照解释部分差额，统计人口按语言、能输入的仓库规模与选定脚本变化。通过作者测试只认证所测 workflow 及环境，没有全依赖正确、安全安装或一般软件交付保证。本次未安装依赖、未运行任何仓库。

### [Episodic Memories Generation and Evaluation Benchmark for Large Language Models](https://arxiv.org/html/2501.13121v1)

v1 §3–6、表 2–4、附录 E.2。数据生成先固定事件的时间、位置、人物和内容，再编成较长的叙事；问题的多个匹配事件和顺序有独立已知标签。单个事件的高 F1 不延伸到共享线索的多事件集合；Kendall τ 只在完全找齐的子集计算，不能当整组时序成功率。直接长上下文、段落检索与微调的证据访问和预算不同；章级检索对照具有理想边界，不签通用 RAG 排序或合成集零污染。

### [Zero-Shot Verification-guided Chain of Thoughts](https://arxiv.org/html/2501.13122v1)

v1 §3–5、表 2–4。在同模型的推理步骤上用零样本打分，再比较重权、过滤、最大值等聚合与普通多数票。GSM8K/CommonsenseQA 的表 3 没有显示任何自验聚合稳定超越基线；不同打分提示改变真负／真阳权衡，另有 step-wise greedy 与采样对照。步骤标签来自受控构造，不是一般链的独立监督；完整实验还要支付每步判定调用，不能从局部分类准确率批准在线搜索更准或更省。

### [Preference Curriculum: LLMs Should Always Be Pretrained on Their Preferred Data](https://arxiv.org/html/2501.13126v1)

v1 §2.2–2.3、§3、表 1–3。用不同能力的参照模型的拟合差异将样本划桶，用阶段函数离线改变各桶占比；不是边训练边重新为所有样本打分。1.3B／100B SlimPajama tokens 与 3B／1T 双语 tokens 的随机基线分开；纯排序也不等同按阶段混合，作者观察纯排序低于其混合策略。代理差分、分类近似和调参产生前置成本，不支持任意规模、数据域或恒定最优的标题说法。

### [S-LoRA: Scalable Low-Rank Adaptation for Class Incremental Learning](https://arxiv.org/html/2501.13198v1)

v1 §4、§6，图 1–3／表 4。旧低秩方向冻结，当前任务学习其幅度与新增方向；测试使用当前合成权重而不是先猜任务再路由 adapter。ImageNet-R 五任务中，只冻结首个方向并调幅的准确率 78.17，完整分解为 79.15，仅学习单一可变方向与幅度为 73.24（五次均值）；可检验方向重用的效果，但只支持所测视觉基础模型的类增量，不外推 LLM。官榜题名为 SD-LoRA，现精确 v1 页显示 S-LoRA；按相同 ID 只计一次，不与同名服务系统混用。

### [Scaling for Fairness? Analyzing Model Size, Data Composition, and Multilinguality in Vision-Language Bias](https://arxiv.org/html/2501.13223v1)

v1 §3–4 和表 1–4。FairFace 与 PATA 的零样本群体／社会特质比较显示换语种／架构并不会让所有切片偏差同向变化；审计指标依提示、属性标签与资料分布，并不能从不同 checkpoint 隔离数据规模的唯一因果。官方公告中的同一 ID 历史题名为 Data Matters Most，后来的 TMLR 正式稿不替代 v1 评价口径。

### [State Combinatorial Generalization In Decision Making With Conditional Diffusion Models](https://arxiv.org/html/2501.13241v1)

v1 §3–7，图 1、5。把测试状态分为频率改变与支持集改变，条件扩散根据实际状态和要素表示输出状态／动作轨迹；新组合与新要素不是同一个检验。Maze、驾驶与多智能体模拟中的收益依赖可获得要素条件和专家示范，驾驶对照为成功的 PPO 轨迹训练与其他在线方法，不是等数据质量比较。不外推真实控制安全、VLA 或获得任意组合泛化。

### [RAG-Reward: Optimizing RAG with Reward Modeling and RLHF](https://arxiv.org/html/2501.13264v1)

v1 §3.1–3.3、§4 和表 3–6。GPT-4o 对同一对生成内容分别做四项比较再汇总，通用 RM 在这套 RAG 偏好口径上的成绩不能由聊天／安全分数推定。模型重判时能看到旧标签，不是独立一致性；小规模人工对照另列，held-out RM 的排序吻合也不等于资料确真或在真实检索条件中无幻觉。官方公告题名和现 v1 显示不同，按 ID 去重。

### [RAMQA: A Unified Framework for Retrieval-Augmented Multi-Modal Question Answering](https://arxiv.org/html/2501.13297v1)

v1 §3–4、算法 2、表 2–4。先基于 LLaVA 给候选单项打分；后段将图片转成文本，再让 LLaMA 预测候选 ID 排列和终答。WebQA 表 4 在相同任务／骨干下分开比较只生成答案、同时生成证据 ID 和额外候选排列训练，证据和答案两条评价不是同一个输出。置换同时放大了训练样本，不能单归因为顺序不变；第一段漏检、图转文丢失和额外训练与两段调用均有代价。

### [SplitLLM: Hierarchical Split Learning for Large Language Model over Wireless Network](https://arxiv.org/html/2501.13318v1)

v1 §II–IV 和图 1。云—边—用户切分冻结底模和 adapter，局部前向传激活、跨切分边界回传梯度，并按训练轮聚合 adapter。端侧峰值内存下降不等整条训练链内存或时间下降；带宽、切层、活跃用户数量和聚合依赖都需计价。原文是无线模型下的模拟对照，不证明实机吞吐或仅上传激活就有隐私保证。

### [MSF: Efficient Diffusion Model Via Multi-Scale Latent Factorize](https://arxiv.org/html/2501.13349v1)

v1 §3–4、表 1–5。先生成低尺度 latent，后级在已有基础上采样残差，而非用同一全分辨率 DiT 在每一步做全量计算。ImageNet 256²/50k 样本作者为两阶段分别用 100/50 个采样步骤、高尺度不做额外 CFG；消融说明两阶段对 guidance 和步数的敏感性不同。各网络、条件、VAE 和完整采样成本仍要算，不能把该工作点外推任意文本／视频、分辨率或相同墙钟预算。

### [Softplus Attention with Re-weighting Boosts Length Extrapolation in Large Language Models](https://arxiv.org/html/2501.13428v1)

v1 §2–4、表 1 及长窗消融。以 Softplus 变换代替指数，再对合法位置的权重归一、按长度与维数调分数；额外幂重权提升峰值可见度但改变分布。训练的 1024 窗与每头维数 64 下有外推差异，文章也注明更大配置需要调定标。未改变成对注意力访问数量，不能称为线性 attention、已消除位置外推问题或证实推理提速。

### [Adaptive Testing for LLM-Based Applications: A Diversity-based Approach](https://arxiv.org/html/2501.13480v1)

v1 §III–V、算法 1 与外部有效性讨论。根据已测样本与已知标签选择多样化测试，比较随机选点和测试集直径；46 个 BBH／P3 提示分别在测试模型上测发现失败和输出多样性。字符串距离不是行为覆盖，相同或不同错误未必对应相同／不同根因，分数也不授权真实应用可靠。标签、距离计算和重复调用均有额外成本。

### [RECALL: Library-Like Behavior In Language Models is Enhanced by Self-Referencing Causal Cycles](https://arxiv.org/html/2501.13491v1)

v1 §3–4、表 1–2 与附录 D。训练序列的重复锚点给前向生成模型一条先走回锚点再生成早期片段的路径；两层八头的合成模型可据此复述，不是解码时读取未来 token。多候选分叉、路径长度、噪声及跨样本组合会改变可达性与质量；模型输出受提示、采样和语料重复混杂，不能把几例文本当一般反向逻辑或因果结构证明。

### [LLMs Can Plan Only If We Tell Them](https://arxiv.org/html/2501.13545v1)

v1 §3–5、表 1–2。比较 CoT、自一致和搜索式示例，随机轨迹掺入通向目标的正确步仍有帮助；周期性重述的是模型上下文内的状态，不是可信外部环境回执。模型、例子、任务格式和 token 预算不能等同；局部 BlocksWorld 等任务的有效计划不证明开放世界代理能独立查证／执行，也不支持题名的普遍必要性。

### [How to Complete Domain Tuning while Keeping General Ability in LLM: Adaptive Layer-wise and Element-wise Regularization](https://arxiv.org/html/2501.13669v1)

v1 §3–5、图 6。用通用预备数据估计重要性、在后段对敏感方向施加正则，并按层使用强度；提高正则后 Pile PPL 下降但目标准确率会反退，说明保留与适配不能共用单一提升指标。估计时间和存储与后段实训分开。受测骨干和正则基线只支持有限取舍；不采用领域任务的结论，也不把保留某套测评当全体知识保留。

### [EventVL: Understand Event Streams via Multimodal Large Language Model](https://arxiv.org/html/2501.13707v1)

v1 §3–5 与表示／对齐消融。异步事件只报告强度变化，时间聚合可补运动上下文，但不携带所有颜色纹理信息；作者以配对数据和动态语义对齐连接图像／视频／语言，将多时间粒度事件输入生成式描述。生成标注和 RGB 教师依赖应和纯事件推理分开，caption／场景描述成功不批准单独从事件读回静态细节、传感器精度或实时服务。

### [RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation](https://arxiv.org/html/2501.13726v1)

v1 §3–5。把有／无上下文及相互冲突的回答放入偏好对，将估计检索相关性带进奖励目标以减少无条件相信或拒绝外部材料。作者的四个数据集不等开放系统真实证据分布；相关性是代理，并非来源真实性，训练阶段仍需构造对照及质量标签。无额外线上评分组件不等系统无需检索校准或核验外部声明。

### [Eye Gaze as a Signal for Conveying User Attention in Contextual AI Systems](https://arxiv.org/html/2501.13878v1)

Meta Reality Labs Research 作者 v1 §3–4 和图 1/3。用真实室内交互记录的对象视角大小和距离分析眼动信号在什么精度下能分出对象，再让 Llama 3.2 Vision 在图像加历史视线线索条件下约束输出一个当下可见对象。眼动、真实意图与动作授权是三件事，精度受物距、目标角大小、校准和固定场景限制；原文没有证明可泛化的意图探测、隐私保护或闭环 Agent 效果。

### [Improving Video Generation with Human Feedback](https://arxiv.org/html/2501.13918v1)

v1 §4.2–4.3、§5.2、图 7、表 7。对成片分别标注画质、运动和文本对齐；Flow-NRG 用同一噪声扰动一对视频，继承原偏好标签来训练消费带噪状态的时步条件 scorer。它假设排序可迁移，不证明高噪时仍有可辨信息。表 7 的 TA-Hard/MQ 受限对照，clean-only scorer 直接给带噪 latent 引导比无引导退步；图 7 中常量 β 在作者工作点优于理论时间加权。训练奖励、逐步梯度和终点评价都要单独计价与验收。Ch24 已用 StitchVM 段讲清原终点评价与 noisy latent 接口，二者不是同一种拟合目标；本日不重复改书。

### [Temporal Preference Optimization for Long-Form Video Understanding](https://arxiv.org/html/2501.13919v1)

v1 §3–4、表 1、5及图 2。局部任务比较证据片段被保留或干扰的输出，全片任务比较受限采样与较全帧集下的回答；再分别用这种质量差训练偏好。LongVA 与 LLaVA-Video 的三个基准、Video-MME 的字幕设置与可见帧数需分开；表 5 比较两个颗粒度的混合，不能归为时间轴上所有错误均被定位。自生成偏好仍是 proxy，额外教师与训练、帧预算都不是免费。

### [URSA: Understanding and Verifying Chain-of-thought Reasoning in Multimodal Mathematics (v2)](https://arxiv.org/html/2501.04686v2)

原 v1 见 [2025-01-10 已审记录](../10/README.md)；本窗官方公告将 v2 列为 Replacement。v2 §3.1、§3.3、§4–5、图 5/表 1–4 更新声明为 URSA/URSA-RM-8B，仍披露 Qwen2.5-Math-7B-Instruct 语言骨干，图像—语言对齐数据 860K，且增基准／对照和公开产物链接。不把 7B/8B 命名差直接当换语言骨干，不从同一家族两版推训练数据单因素提升。进入 verifier 的视觉解释错误与逻辑链错误仍分工；合成负例和终答只提供有限监督，不是答案或过程真值认证，采样筛选成本不省。Ch31 的有限过程证据与独立终局验证已覆盖，未运行公开产物。

### [A Training-free Sub-quadratic Cost Transformer Model Serving Framework With Hierarchically Pruned Attention (HiP v3)](https://arxiv.org/html/2406.09827v3)

官方 `Replacement` 事件。v3 的 Axiom 1／Lemma 1 与附录图 10–18补多模型、分层／分头分布拟合和相关性检查；Qwen2 首层有离群头，足以限制把近似正态、独立性和日志尺度当全部模型成立的假设。其分层结构跳读能减少候选，不签对原 dense attention 的精确等价。图 8 的 KV offload 改成明确区分布局与 latency／throughput 考察，不把 4090/A100 的有限测点当 serving SLO。没有逐层质量与真实执行联合证据时，保 dense 或经核分层预算。

### [Catastrophic Failure of LLM Unlearning via Quantization (v2)](https://arxiv.org/html/2410.16454v2)

官方 `Replacement` 的准确版本是 v2，不取后续 v3。本文额外讨论其他受测移除方法，支持一条防御性要求：任何部署产物发生数值格式、模型或后端改变时，须独立重复测安全边界与保留能力；不能继承源模型的审核结果。作者的模型、方法和任务集合有限，不声称任意模型均有该问题，也不记录复现、触发条件、目标具体材料或可操作方式。

### [Aligning Visual Contrastive learning models via Preference Optimization (v2)](https://arxiv.org/html/2411.08923v2)

官方 `Replacement`；v2 表 1–2 及附录 J/K 添加 DPO、IPO、KTO 的比较及扩展实验。正侧是偏好目标可调节对真实图文证据和误导信号的权重；干净数据和稳健切片必须成对，不能只看某一种条件的改善而批准整体模型变更。KTO 是作者有限模型/数据单元的工作点；改变数据、目标或插值仍需独立回归。只记录防御与测量，不提供测试用攻击样例或构造方法。

### [Jasper and Stella: distillation of SOTA embedding models (v2)](https://arxiv.org/html/2412.19048v2)

官方 `Replacement`；v2 §2–3、表 1–3。区分两个教师拼接产生的高维目标与可部署的低维表出；作者没有独立消融证明该具体拼接的净贡献。新增加的改写指令对照只支持 Jasper 在所测 MTEB 任务和改写人口下的稳定性，不证明任意查询格式或索引能互换。表 1 是原日期榜单，参数量不能代理实际编码吞吐与索引驻留。

## 5. 缺口与下一步

本窗没有仍可执行的证据任务。**本窗终态保留项：** §2 所列几个机构的历史全量索引缺口与用户排除项，不用于正面证据、Books 或无遗漏断言；仅在取得其中某个机构可验证的当窗官方条目或日期索引时对该范围定点重开。用户排除项不替代恢复。实际入口见[发现记录](../_sources/daily-20250125/DISCOVERY.md)。

窗外线索不阻塞：UGMathBench、Spurious Forgetting 与 StreamChat 的 OpenReview 原档均显示本窗之前已可见，未在本窗重复纳入；Kimi k1.5 与 DeepSeek-R1 的 v1 arXiv 公告在北京 01-23，MiniMax-01 在 01-15（官方产品发布与论文公告各自独立）。不移动已有日报材料。

## 6. 复核

复核者：独立复核（主智能体，非报告作者）；MambaQuant 书稿写后复核：独立日报作者，非书稿写入者。

结论：通过

分批核对 36 个家族的准入、证据与 Books 处置；实取原 CS 公告核日期及 355/51/276 三段停止点，35 个 arXiv 入选 ID 均在公告内，重要修订以实际版本而非现行最新版为准。抽核早稿、撤回标记、相邻模型首发、领域应用与评价边界；不据样本声称全学科无遗漏。核签前删去无法绑定统一运行条件的百分比，不把 Operator 的三个任务或 Sigma 的局部 CUDA 对照外推至部署。Ch49 的 MambaQuant 实写已核原公式、反例和适用条件。V3 校验通过；其结果不替代上述语义检查。
