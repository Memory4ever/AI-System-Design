# Daily Research — 2025-02-22

**规范：** V3
**窗口：** 2025-02-21 ～ 2025-02-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:04:43+08:00

## 1. 结论

长上下文压力不只来自「存不下」。RocketKV 分开永久淘汰与本步稀疏读取；LServe 进一步将评分粒度与物理搬运粒度分开，并把不同稀疏路径交给预填充和解码；MHA2MLA 则付出权重转换与恢复训练费用以改变每 token 的状态形态。这三条路径不是同一「压缩率」，不能把各自最佳数字拼成服务收益。SageServe 展示另一个量级的控制：单次请求快路由、可延期工作排队、GPU/模型放置慢调整，生产轨迹支持仿真输入而非生产部署承诺。

训练与验收侧最有价值的是分开容易混淆的量：LoRA 学到新事实不意味着无遗忘，VLA 的图文理解与动作控制须分别回归，程序可执行不等于数值正确或 kernel 高效，RAG 给到正确证据不意味着生成器真正消费它。vLLM 与 SVDQuant 只采用本窗版本/支持变更；不将早期 PR 或论文重新记作首发。

门槛校准后保留 34 个唯一家族：29 项公开论文事件、3 项重要论文修订、2 项官方工程发布／支持事件；27 家族完成标准审阅、7 家族完成深入审阅。5 项长期命题已有 Books 正文承载，29 项仅留在日报，未改书。原始批次量不等于审核数；日期疑点、用户暂停项与正面证据隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research/官方按日补检；[SWE-Lancer](https://openai.com/index/swe-lancer/) 02-18、[Deep Research](https://openai.com/index/introducing-deep-research/) 02-25 更新、GPT-4.5 02-27 均非本窗 | 已检查 | 当前目录不是历史快照；无本窗机制命中于有界检索 |
| SRC-ANTHROPIC | Research 名录与官方定点；[Constitutional Classifiers](https://www.anthropic.com/news/constitutional-classifiers) 02-03、[Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet) 02-24，不前移 | 已检查 | 当前目录非历史快照 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/page/3/) 的历史页、Blog 第 8 页、Google Research Pubs 的模型/系统日期补检；[Delta Variances](https://deepmind.google/research/publications/112791/) 原页 02-20，Gemini 2.0、模型 cards 定点核日期 | 已检查 | 本源未冻结；另按授权隔离单一 OpenReview 家族 |
| SRC-META-AI | FAIR Research/Blog＋本窗 arXiv 作者归属交叉；[02-07 FAIR 发布](https://ai.meta.com/blog/machine-intelligence-research-new-models) 窗外，PLDM、MLGym 及 SpinQuant v4 与 arXiv 各家族合并 | 已检查 | 不把当前博客页当完整历史镜像 |
| SRC-QWEN | 官方博客与日期窗口补检；区分论文尝试使用 Qwen 基座和 Qwen 团队发布 | 已检查 | 无可核本窗新增机制，历史范围见原始记录 |
| SRC-DEEPSEEK | 官网与作者 [OpenSourceWeek Day 0](https://www.linkedin.com/posts/deepseek-ai_opensourceweek-activity-7298555208266043393-bYNT)；仅预告后续五库，不计技术披露 | 已检查 | 版本集成以 vLLM 官方 release 单计 |
| SRC-MOONSHOT | Kimi Platform Blog 与 MoonshotAI 官方仓历史边界；日期补检长上下文/Agent 研究 | 受阻 | 当前动态 Blog 未提供可读的 2025-02 历史枚举，已覆盖可确认的仓/论文线索 |
| SRC-TENCENT-HUNYUAN | 按用户暂停整源、明确关联和不可隔离材料；不检索恢复镜像 | 受阻 | 用户暂停；仅用户解除时定点恢复 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research) 首查，补官方 release 与 GitHub；不把今日 GLM 更新回推旧日 | 受阻 | 当前目录历史边界与原始日期不全 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 官方 2025 API 论文页 60/80 的相邻日期为 02-25/02-17，Blog 页 20 为 02-25/02-12；查至夹定窗口 | 已检查 | 目录未列本窗，实际条目标注及查询见原始记录 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE) 与当窗日期补检；后来的 4.5 不回填 | 受阻 | 当前技术博客未涵盖完整历史 |
| SRC-XIAOMI-MIMO | MiMo 官方项目及 GitHub 与初始发布文字；MiMo 项目发布在目标期之后 | 不适用 | 不回推今日项目档案 |
| SRC-MINIMAX | 官方中英 Blog、发布目录与日期补检；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15，[Image-01](https://www.minimax.io/news/image-01) 02-28 | 已检查 | 没有把应用入口更新等作研究披露；历史目录限界见原始记录 |
| SRC-ARXIV | [官方 02-21 公告缓存](https://web.archive.org/web/20250222000517id_/https://arxiv.org/list/cs/new)，按 12 主题分类、New/Cross/Replacement 终点与身份合并检查；[检索与筛选记录](../_sources/daily-20250222/DISCOVERY.md) | 已检查 | 已知疑似早稿的身份/日期隔离见 §5；宽榜不作全学科完备声明 |
| SRC-OPENREVIEW | 仅由 Yin/Steinhardt 论文的可见早稿触发，核 `KadOFOsUpQ` 的公开日期，未扫会议；另一个用户暂停单家族不读取 | 受阻 | 早稿可见线索不能证明其首次可匿名读取的日期，见 §5 |
| SRC-VLLM | 具体 release 线索，仅定点 [v0.7.3](https://github.com/vllm-project/vllm/releases/tag/v0.7.3)、官方 API、#10235/#12755，未扫每周组 | 已检查 | 不把新旧 engine 或未测组合并成发布承诺 |
| 表外：[MIT HAN Lab](https://hanlab.mit.edu/blog/svdquant-nvfp4) | SVDQuant NVFP4 技术公开支持事件；官方文章与同项目实现定点 | 已检查 | 版本历史与评估条件的限界见 §4 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RocketKV: Accelerating Long-Context LLM Inference via Two-Stage KV Cache Compression](https://arxiv.org/html/2502.14051v1) | 2025-02-21 | 拆解不可逆粗淘汰与幸存 KV 的动态近似选读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界容量与读预算的实现实例 |
| [Retrieving Versus Understanding Extractive Evidence in Few-Shot Learning](https://arxiv.org/html/2502.14095v1) | 2025-02-21 | 用人工已标证据注入/遮蔽分解取不到和解释错；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限人工标注和 API 模型的诊断对照 |
| [STeCa: Step-level Trajectory Calibration for LLM Agent Learning](https://arxiv.org/html/2502.14276v1) | 2025-02-21 | 从偏离动作处分支，反馈到离线校准样本和策略训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对可重分支模拟任务的校准训练 |
| [EpMAN: Episodic Memory AttentioN for Generalizing to Longer Contexts](https://arxiv.org/html/2502.14280v1) | 2025-02-21 | 将 chunk 召回作为 token attention 的 relevance 信号而非等同硬检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界检索/训练配置的记忆读出 |
| [ParallelComp: Parallel Long-Context Compressor for Length Extrapolation](https://arxiv.org/html/2502.14317v1) | 2025-02-21 | 独立预填充的 chunks 合并面临位置偏差，比较按层校准和淘汰；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定位置偏差与并行 prefill 对照 |
| [FlowAgent: Achieving Compliance and Flexibility for Workflow Agents](https://arxiv.org/html/2502.14345v1) | 2025-02-21 | 将决策前引导、动作后控制与流程外来话分评；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留流程外会话协议实例 |
| [Self-Improvement Towards Pareto Optimality: Mitigating Preference Conflicts in Multi-Objective Alignment](https://arxiv.org/html/2502.14354v1) | 2025-02-21 | 将多维偏好冲突视为 pair 选择问题，重造高质量的双目标样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖评分器和候选空间的经验前沿 |
| [Full-Step-DPO: Self-Supervised Preference Optimization with Step-wise Rewards for Mathematical Reasoning](https://arxiv.org/html/2502.14356v1) | 2025-02-21 | 从第一个错误扩到整条推理轨迹中的逐步 proxy rewards；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数学任务与 PRM 代理 |
| [RelaCtrl: Relevance-Guided Efficient Control for Diffusion Transformers](https://arxiv.org/html/2502.14377v1) | 2025-02-21 | 用跳过层的受控损伤为条件分支选位置和容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：PixArt 的控制路径与局部效率对照 |
| [S*: Test Time Scaling for Code Generation](https://arxiv.org/html/2502.14382v1) | 2025-02-21 | 从候选采样与迭代修正推进到区分候选的实际执行证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通代码题、有限推理预算与选择协议 |
| [ChatVLA: Unified Multimodal Understanding and Robot Control with Vision-Language-Action Model](https://arxiv.org/html/2502.14420v1) | 2025-02-21 | 分离阶段性恢复图文能力与分专门 FFN 缓解训练干扰；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段、训练数据与网络配置的有界证据 |
| [MLGym: A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/html/2502.14499v1) | 2025-02-21 | 在同 agent harness 下区分最好中间实验与真正提交，限定只测 baseline improvement；2 + 2 + 2 = 6 | 标准完成 | 仅报告：统一 scaffold 下的实测协议 |
| [How Much Knowledge Can You Pack into a LoRA Adapter without Harming LLM?](https://arxiv.org/html/2502.14502v1) | 2025-02-21 | 新事实命中、既有知识迁移及外部回归不同步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单基座及事实样本构成的退化证据 |
| [PLPHP: Per-Layer Per-Head Vision Token Pruning for Efficient Large Vision-Language Models](https://arxiv.org/html/2502.14504v1) | 2025-02-21 | 视觉回看在不同层/头不均一，为缓存选择分配两级预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只验证受测 LVLM 的缓存裁剪 |
| [Multiscale Byte Language Models — A Hierarchical Architecture for Causal Million-Length Sequence Modeling](https://arxiv.org/html/2502.14553v1) | 2025-02-21 | 将因果字节 patch 切片与异构全局/局部计算组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限字节任务与专用五百万配置 |
| [Less is More: Improving LLM Alignment via Preference Data Selection](https://arxiv.org/html/2502.14560v1) | 2025-02-21 | 在 DPO 前用外部加模型隐式 margin 选数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对依赖 reward 的数据筛选实例 |
| [Serving Models, Fast and Slow: Optimizing Heterogeneous LLM Inferencing Workloads at Scale](https://arxiv.org/html/2502.14617v1) | 2025-02-21 | 将混合 SLA 的队列/跨地区路由与较慢放置、扩缩编为不同控制环；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) |
| [LIFT: Improving Long Context Understanding of Large Language Models through Long Input Fine-Tuning](https://arxiv.org/html/2502.14644v1) | 2025-02-21 | 以输入相关 adapter 记忆替代完整窗口，分开回忆与 ICL 退步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：每输入样本适配，未闭合部署成本 |
| [WavRAG: Audio-Integrated Retrieval Augmented Generation for Spoken Dialogue Models](https://arxiv.org/html/2502.14727v1) | 2025-02-21 | 语音向量直接跨文本/音频索引检索，区分检索与生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限音频/文本检索及生成指标 |
| [TritonBench: Benchmarking Large Language Model Capabilities for Generating Triton Operators](https://arxiv.org/html/2502.14752v1) | 2025-02-21 | 拆开函数调用、数值正确与硬件性能来验收生成 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 reference、shape 与 GPU 的验收对照 |
| [On the Influence of Context Size and Model Choice in Retrieval-Augmented Generation Systems](https://arxiv.org/html/2502.14759v1) | 2025-02-21 | 区分 gold/闭库/开放检索，检验长答的上下文预算边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：检索设置受限，不给通用 snippet 阈值 |
| [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models](https://arxiv.org/html/2502.14802v1) | 2025-02-21 | 在图中补 passage 节点并以整 query 检索/筛选 triples；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索图结构与双 gate 的有界评估 |
| [Optimizing Model Selection for Compound AI Systems](https://arxiv.org/html/2502.14815v1) | 2025-02-21 | 对固定调用图按模块分配模型，并显式限定局部质量代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定小图和局部质量假设下的模型选择 |
| [Learning from Reward-Free Offline Data: A Case for Planning with Latent Dynamics Models](https://arxiv.org/html/2502.14819v1) | 2025-02-21 | 控制轨迹覆盖/长短/环境变化，比较学 policy 和学 transition 后在线规划的强弱；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限二维导航与离线轨迹分布 |
| [Measuring Faithfulness of Chains of Thought by Unlearning Reasoning Steps](https://arxiv.org/html/2502.14829v1) | 2025-02-21 | 对比输入改写试验和参数干预，测语言解释与预测的另一种关联；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参数干预测量并非唯一真实推理链 |
| [LongWriter-V: Enabling Ultra-Long and High-Fidelity Generation in Vision-Language Models](https://arxiv.org/html/2502.14834v1) | 2025-02-21 | 把长输出来自监督分布与大输入窗口区分，并测试逐段偏好扩展；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 VLM/数据方案的长生成对照 |
| [Towards Economical Inference: Enabling DeepSeek's Multi-Head Latent Attention in Any Transformer-based LLMs](https://arxiv.org/html/2502.14837v1) | 2025-02-21 | 从已有 MHA/GQA 迁移到 MLA，分开旋转位置与联合低秩 K/V；2 + 2 + 2 = 6 | 标准完成 | 仅报告：转换训练及有限基座不是普适兼容 |
| [Benchmarking Multimodal RAG through a Chart-based Document Question-Answering Generation Framework](https://arxiv.org/html/2502.14864v1) | 2025-02-21 | 将检到真实图表证据和消费图表关键信息分开验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定数据和评分器的消费诊断 |
| [LServe: Efficient Long-sequence LLM Serving with Unified Sparse Attention](https://arxiv.org/html/2502.14866v1) | 2025-02-21 | 共享分块执行接口；静态分头与动态细评粗读跨两个推理阶段；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#dense-to-sparse-转换要保留-head-level-exact-owner) |
| [SpinQuant: LLM Quantization with Learned Rotations](https://arxiv.org/html/2405.16406v4) | 2025-02-21 | 重要修订：v4 新增拟合成本、权重量化与 RTN/GPTQ 分支对照；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [Learning Dynamics of LLM Finetuning](https://arxiv.org/html/2407.10490v3) | 2025-02-21 | 重要修订：v3 添加相对稳定 eNTK 假设的独立观测和反侧；不重复评分 | 深入完成 | 仅报告：有限步长、代理与模型的新增验证 |
| [More Tokens, Lower Precision: Towards the Optimal Token-Precision Trade-off in KV Cache Compression](https://arxiv.org/html/2412.12706v2) | 2025-02-21 | 重要修订：v2 新增模型/容量和分层精度–token 分配的反例；不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维) |
| [vLLM v0.7.3](https://github.com/vllm-project/vllm/releases/tag/v0.7.3) | 2025-02-21 | 发布让 V0 并行部分预填充和 DeepSeek 专用 k=1 MTP 可部署，需分别核路径；2 + 2 + 1 = 5 | 深入完成 | 仅报告：V0／DeepSeek 专用版可用性边界 |
| [SVDQuant Meets NVFP4: 4× Smaller and 3× Faster FLUX with 16-bit Quality on NVIDIA Blackwell GPUs](https://hanlab.mit.edu/blog/svdquant-nvfp4) | 2025-02-21 | 既有 SVDQuant 家族的 NVFP4 上板支持事件：低秩修正、低位残差、硬件原生 path 的组合；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#通用-module-replacement-与专用-structural-fusion) |

## 4. 证据与知识整合

### [RocketKV: Accelerating Long-Context LLM Inference via Two-Stage KV Cache Compression](https://arxiv.org/html/2502.14051v1)

v1 [§3.2–3.5、表 1](https://arxiv.org/html/2502.14051v1#S3) 两个预算不能互换：SnapKV++ 先删一部分历史 KV，含 GQA 共享头口径与池化；随 token 改变的近似 top-k 只在幸存集上提出可读 KV，临时不读不产生容量归还，永久删掉也不会被第二阶段找回。§4.1/图 4 把 top-k 的辅助读取折进近似访问预算，对照 Full-KV、SnapKV、Quest、SparQ 等并测 LongBench/NIAH/RULER；不宜用一个平均得分忽略具体预算和任务。图 5 是 Llama3.1-8B-Instruct、FP16、H100、batch 1、gpt-fast 的 decode 对照（不等在线并发/SLO）；分阶段索引、保留集偏差与 metadata 成本仍在。仅保留在日报作为分账实例。

### [Retrieving Versus Understanding Extractive Evidence in Few-Shot Learning](https://arxiv.org/html/2502.14095v1)

v1 [§4、§5.4–5.5/表 3–5](https://arxiv.org/html/2502.14095v1#S5) 在五份文档级数据与两个 API 模型上，先核模型引文同人工标注的重合，再对相同条目单独显式提供、遮蔽标注证据。错误率与证据召回关联不能单独判因果；只有部分错误在 gold evidence 条件下翻转，其余可能来自理解、标注和提示分布变化。仅报分离诊断的设计，不把加一段 gold 当普遍能修好的根因证明。

### [STeCa: Step-level Trajectory Calibration for LLM Agent Learning](https://arxiv.org/html/2502.14276v1)

v1 [§3.2–3.3、§4–5](https://arxiv.org/html/2502.14276v1#S3) 从已探测的偏离位置比较估算的 step reward，再由模型反思接回轨迹，混合成功与校准样本作训练；不是把成功 episode 整段标为高质量，也不让在线反思控制器承担正确性。表 1/3 对照 ALFWorld、VirtualHome、去掉环节的变体；环境 rollout、人工/模拟终局信号与反思调用付费，对训练未见任务变体的分数不是任意长程机器人或桌面自治。只报样本生成/信用绑定的受限条件。

### [EpMAN: Episodic Memory AttentioN for Generalizing to Longer Contexts](https://arxiv.org/html/2502.14280v1)

v1 [§3.2/3.4/3.5、§4、表 1–4](https://arxiv.org/html/2502.14280v1#S3) 从冻结 Dragon 获得 chunk 相似度，受训 Mistral-7B-Instruct-v0.2 decoder 再用该信号重权重缓存的 token attention；BroadAttn 向邻近 chunks 扩张，训练注噪支持对低质量检索有限容忍。16k–256k 对照集中单跳 recall 与 QA，部分任务用模型评委；上下文语义排名需要另付索引和模型训练，不证明跨任务或任意长度、也不是 KV 容量的通用释放方法。仅报告。

### [ParallelComp: Parallel Long-Context Compressor for Length Extrapolation](https://arxiv.org/html/2502.14317v1)

v1 [§3、§5.2–5.4、表 4–5](https://arxiv.org/html/2502.14317v1#S5) 独立局部预填充再拼 global attention，因此每段重复的 sink、邻近偏差和缺少跨段前序不同于完整因果 attention；实测不同层/任务容忍淘汰的位置不同。Llama2-7B-chat-hf 用 InfiniteBench 比较校准，NarrativeQA 的 chunk 吞吐另测；消融不能让可选的层策略泛化到任意模型，chunk 并行与端到端请求性能不是一个分母。HKU 等和 Tencent AI Lab 的此原件无明确混元同行或依赖，独立于暂停源，未使用混元证据。仅报告配置边界。

### [FlowAgent: Achieving Compliance and Flexibility for Workflow Agents](https://arxiv.org/html/2502.14345v1)

v1 [§4.1–4.2、§5.1–5.2/表 3–4](https://arxiv.org/html/2502.14345v1#S4) PDL 定节点依赖和可解释文字，pre-controller 只给模型软反馈，post-controller 检查所提动作，作者对场景中意图切换、跳步和无关应答另计分。对照程序合规和会话承接支持分开评价；脚本下的控制路径不能代签真实副作用、权限、幂等或任意流程安全。原件为 Tencent YouTu Lab／复旦独立工作，不依赖暂停家族。Ch81 的确定主干已有权责，本篇仅报道 OOW 对照，不加一个平行框架章。

### [Self-Improvement Towards Pareto Optimality: Mitigating Preference Conflicts in Multi-Objective Alignment](https://arxiv.org/html/2502.14354v1)

v1 [§2/图 2–4 与 §3–4](https://arxiv.org/html/2502.14354v1#S4) 先用冲突比例干预观察不同 preference pair 的更新方向，再从当前模型采候选，按多个 reward 筛后进行 DPO。HelpSteer、BeaverTails 的 Pareto 前沿只是在对应 evaluator、候选规模和样本下的比较；后者的改善主要落在部分目标上，不能当全空间最优或真实用户安全。奖励模型、挑选和在线生成须计费，仅报告数据层干预。

### [Full-Step-DPO: Self-Supervised Preference Optimization with Step-wise Rewards for Mathematical Reasoning](https://arxiv.org/html/2502.14356v1)

v1 [§3.2–3.4、§4/表 1–2、图 3–4](https://arxiv.org/html/2502.14356v1#S3) PRM 给完整轨迹各步骤估分，形成加权偏好训练，区别 solution-only 和只以首错定边界的 Step-DPO。四个开源 backbone 比较 MATH、GSM8K 及其他数学评测；greedy 表与额外 verifier/BoN 不属于同预算，PRM 造数、重复模拟与验证需明算。正确末答案派生的分数不是每步人类真值，只报告信用分配备选。

### [RelaCtrl: Relevance-Guided Efficient Control for Diffusion Transformers](https://arxiv.org/html/2502.14377v1)

v1 [§2.1–2.4、§3.3–3.4/表 2–4](https://arxiv.org/html/2502.14377v1#S3) 通过逐位置暂时跳过控制来估 FID/HDD 受损，优先给敏感位置并调整条件支路容量，轻量 mixer 对结果也有影响。PixArt 的等配置实验中 11 个选中控制块接近 13 个复制块，减至 10 则有反退；A100、BF16、512、batch 1 的局部开销实验不含 CLIP/T5 encoder 显存，主干仍支配不少时延。只报实例，不把少控制参数当全生成速度。

### [S*: Test Time Scaling for Code Generation](https://arxiv.org/html/2502.14382v1)

v1 [§3.1、§4、§5.4/表 3、§7](https://arxiv.org/html/2502.14382v1#S5.SS4) 将多样候选的覆盖和选择质量分开：在普通程序题的公开测试与回馈修正之外，以实际运行结果帮助在剩余候选之间定夺，无需把模型给出的参考输出当真值。表 3 同 N=8、temperature=0.7 的 LiveCodeBench v4 选择政策对照，与 §4 的 v2 主表不可混用；增加更多生成测试反而未稳定超过公开测试基线。实验不量化净调用/执行代价，不推 SWE 工程或安全正确性；只评价封闭题目的功能结果。

### [ChatVLA: Unified Multimodal Understanding and Robot Control with Vision-Language-Action Model](https://arxiv.org/html/2502.14420v1)

v1 [§3.2–3.3/图 2–4、§4/表 5](https://arxiv.org/html/2502.14420v1#S3) 区分机器人单独训练、加辅助推理、机器人与图文共训；方案先训练带推理的控制目标，再混机器人与图文，并共享 attention 而用独立 experts 面向两种输入路线。图文问答、理解和有限真机操纵须分别看；结果依赖共训数据、基座及容量，不能证明只由专家独立导致增益、无遗忘、跨本体或执行安全。只报告该配比/阶段方案与对照。

### [MLGym: A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/html/2502.14499v1)

本窗论文新增的是 formal protocol 与实测，不把窗前的 [repo base README](https://github.com/facebookresearch/MLGym/blob/aa16a477fcb01f21a08150e0f5cc23130a9a4c3b/README.md)（已有 harness/任务配置）再列一次代码首发。v1 [§5.2、§6.1–6.2、§7/表 4–6、§8](https://arxiv.org/html/2502.14499v1#S6) 在统一 SWE-Agent scaffold、每任务特定训练超时、每次至多 50 个环境交互、四次独立运行下，分 Best Attempt 和真正 Best Submission；给定任务的标度差异以 performance profile/AUP 规整，失败并不等缺失后直接抛弃。强模型能以部分配置改进已有 baseline，不能由最佳一次中间分数证明能稳定提交、脱离样板或发明新算法。保留机器学习通用工作流的验收边界，不采用科学发现应用、预测评分或通用自治说法。仅报告。

### [How Much Knowledge Can You Pack into a LoRA Adapter without Harming LLM?](https://arxiv.org/html/2502.14502v1)

v1 [§3–5、表 2–3、图 3–4](https://arxiv.org/html/2502.14502v1#S5) 用 DBpedia 问答与模型旧答状态定义新旧事实，Llama-3.1-8B-Instruct 的 LoRA 在不同规模的未知事实旁添加 paraphrases 或已知样本。更强的同池命中和已知事实的正/负迁移并不一致；外部 MMLU、TruthfulQA 仍显示退步/依配置变化。匹配答案或 alias 是操作性指标，重复样本、训练量与旧知识状态是条件，不说明知识以固定容量写进 LoRA，更不保证旧能力完好。仅报告。

### [PLPHP: Per-Layer Per-Head Vision Token Pruning for Efficient Large Vision-Language Models](https://arxiv.org/html/2502.14504v1)

v1 [§3.2、§4.1–4.4/表 1 和 4–5](https://arxiv.org/html/2502.14504v1#S4) 先按回看视觉信息的层分配保留额度，再按 attention head 的需求选视觉 KV，不把视觉输入先整体等比削减。主要 LLaVA-OneVision-7B；单/多图任务与 DetailCaps4870 长生成效率是不同结果口径。额外 prefill/selection 成本、未来视觉 query 与校准不一致以及 aggressive retention 导致失真应另计，不用节省的 KV 比例代签全链时延。仅报告。

### [Multiscale Byte Language Models — A Hierarchical Architecture for Causal Million-Length Sequence Modeling](https://arxiv.org/html/2502.14553v1)

v1 [§3.1–3.2、§4.1/表 1–3 和图 4–6、§5](https://arxiv.org/html/2502.14553v1#S4.SS1) 用跨 stage offset/start token 守住 patch 的因果边界；global Mamba 与局部 Transformer 的混搭不等同 MegaByte 的两级全 Transformer。正文 350M、A100 80GB、PG19、标准自动混合精度的例子才支持 500 万 bytes 训练可行（摘要称 full model precision，不采用）；5M 特配也不同于表 1 的同 backbone 批量对照。局部短 patch 的 Mamba backward 可能更慢，序列适配在本来能装入显存时也有负侧；生成每字节时间是独立测量，CLEVR 不能证明开放世界多模态。仅报告。

### [Less is More: Improving LLM Alignment via Preference Data Selection](https://arxiv.org/html/2502.14560v1)

v1 [§3.1、§4.2–4.5/表 1–4](https://arxiv.org/html/2502.14560v1#S4) 将外部 reward margin 与小批训练得到的隐式 margin 融合到常规 DPO 前；同规模子集与全体分别对照，主表区分 AlpacaEval 2.0 的 raw 和 length-controlled win rate，在线迭代另测。构造弱对齐模型、打分器和数据过滤不免费；不同 reward、策略或数据分布不继承高 margin 的标签正确性，不从胜率外推出样本数或成本通则。仅报告。

### [Serving Models, Fast and Slow: Optimizing Heterogeneous LLM Inferencing Workloads at Scale](https://arxiv.org/html/2502.14617v1)

v1 [§3.3–3.5、§5–7、图 11–17](https://arxiv.org/html/2502.14617v1#S7) 的快路径在区域/endpoint/实例间派发交互请求，队列侧按余量推出可延迟工作；慢路径每小时以每区域/模型 TPS 预测加缓冲为输入做整数规划，再决定 spot/on-demand VM 与权重再部署。reactive、分池与统一/带紧急启用的变体对照说明可延迟工作共享余量并减少频繁重启，但放置变化并不会立即获得可服务容量。四模型三地域的生产请求轨迹进入用 A100-80GB 测量校准的仿真；仿真中的 p95、实例小时和突发是各自口径，实际线上估计/抢占、跨域治理、失败时排队或回退均需重验，不采月度美元外推。

Ch56 [Routing、Placement 与 Autoscaling](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 已区分三类时标和提交权限，并在 shared GPU 段区分短时救援、慢时重平衡、实际就绪后切流；本材料是独立实例，未改书。

### [LIFT: Improving Long Context Understanding of Large Language Models through Long Input Fine-Tuning](https://arxiv.org/html/2502.14644v1)

v1 [§3.1–3.4、§4.2–4.4/表 2–5、图 4](https://arxiv.org/html/2502.14644v1#S4) 为输入分段训练局部参数记忆，保留原注意力路径，再用 gating 在上下文读出与参数记忆之间折衷。LooGLE、LongBench、NIAH，开源短上下文与可微调 API 的比较有限；LooGLE 内/外证据切片显示普通适配仍会伤 ICL，新增 gated adapter 可缓解但非消除。每文档训练/QA 数据和缓存/版本隔离都要计费，不能把拟合线和不同窗长外推成通用服务净成本。本例仅报告。

### [WavRAG: Audio-Integrated Retrieval Augmented Generation for Spoken Dialogue Models](https://arxiv.org/html/2502.14727v1)

v1 [§3.2–3.3、§4/表 1–3](https://arxiv.org/html/2502.14727v1#S4) 用冻结的 Qwen2-Audio 音频编码器、适配后的投影和语言骨干，通过对比训练让音频/文本共享检索坐标，不经过 ASR 的 query-to-index 路线仍保留文本基线。表 1 的不同源/目标模态检索平均时间不等表 2 的 GPT-4o/QwenAudio 生成 EM/F1，也不等真实在线首字延迟；音频合成/样本分布影响结论，不能说全部声学细节可恢复或所有生成更准。仅报告。

### [TritonBench: Benchmarking Large Language Model Capabilities for Generating Triton Operators](https://arxiv.org/html/2502.14752v1)

v1 [§3.4–3.5、§4.3、§5](https://arxiv.org/html/2502.14752v1#S5) 区分从真实实现抽取的 G 和按 Torch 接口对齐的 T；通过 wrapper 检查可调用、随机张量测试核对输出，再在固定 GPU 对照核上测 speedup。某些能调起的程序并未输出正确，正确产物也不自动高效；随机 shape、参考实现、编译和运行配置决定覆盖与性能，不能给一般 GPU kernel 签正确性/净收益。仅报告三种门。

### [On the Influence of Context Size and Model Choice in Retrieval-Augmented Generation Systems](https://arxiv.org/html/2502.14759v1)

v1 [§4.2–4.4、§5/表 1–5](https://arxiv.org/html/2502.14759v1#S5) 同模型且检索条件固定时，长答案的 snippet 预算曲线并非无限单调；例如 QuoteSum 公开 Wikipedia BM25 在 20～30 snippets 上有指标小幅回落、也有指标继续增加，幅度小且不是统计显著性保证。gold、封闭小库与开放大库不合池；对可用证据、模型大小、lexical/semantic 检索及 ROUGE-L/BERTScore/entailment 分验，不采用 15 snippets 为最优，也不采领域应用结论。仅报告预算须实际校准。

### [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models](https://arxiv.org/html/2502.14802v1)

v1 [§3.2–3.5、§4–5/表 2–5](https://arxiv.org/html/2502.14802v1#S3) 保持 Personalized PageRank 的原图分支，同时在图纳入 passage、由整段 query 链接到 triples，再由 LLM 过滤初始链接。固定 reader 看 passage recall@5 与答案 F1，使关联召回和事实题得分不必混成一个「记忆容量」；补充图 schema、抽取和在线筛选费，少跳多跳效果不同，不推持续自主学习或线上延迟。仅报告此版本的召回/索引变形。

### [Optimizing Model Selection for Compound AI Systems](https://arxiv.org/html/2502.14815v1)

v1 [§4.2–4.3、§5.1–5.2/表 2](https://arxiv.org/html/2502.14815v1#S5) 在有限静态模块图中，以局部质量估计贪心替换模块的基座，分别对照全图同模型和 DSPy prompt 优化。单模块被估更好并非每个输入端到端单调，其效率界依赖假设，且模型评价调用、搜索与实际 serving budget 没从准确率指标消失。只保留异构模块分配是独立杠杆与需要端到端验收，不推动态路由或系统全局最优。

### [Learning from Reward-Free Offline Data: A Case for Planning with Latent Dynamics Models](https://arxiv.org/html/2502.14819v1)

v1 [§3.2–3.3、§4.2–4.7 与表 1](https://arxiv.org/html/2502.14819v1#S4) 用 action-conditioned JEPA 在 latent 上拟合 transition，goal-reaching 在测试时另规划；两个顶视导航环境、23 个数据设置中，用大规模高质量匹配轨迹时模型无关 HIQL/HILP 有明显优势，定量改变 episode 长度的轨迹拼接、随机策略及未见 maze layout 是不同压力测试。短历史支持时 planner 的相对泛化收益不等错误 rollout 自愈；规划侧搜索开销、真实接触与本体迁移未验证。仅报告训练数据支持如何改变两条设计路线的选择。

### [Measuring Faithfulness of Chains of Thought by Unlearning Reasoning Steps](https://arxiv.org/html/2502.14829v1)

v1 [§4.2–4.3、§5–6/表 1–3](https://arxiv.org/html/2502.14829v1#S6) 在普通多选问答上改变被提名 step 的参数表征而非只改输入文本，并检查删除效果、非目标特异性和最终预测变化，与 Add-mistake 对照。模型能改变答案并非唯一真实推理链的鉴定；样本间知识重叠损伤 specificity，评委与选入人群也有限。只采用对不同诊断接口的认识，不从解释可读性得到模型内部或运行安全保证。

### [LongWriter-V: Enabling Ultra-Long and High-Fidelity Generation in Vision-Language Models](https://arxiv.org/html/2502.14834v1)

v1 [§3.1–3.2、§4.4/表 2、图 3](https://arxiv.org/html/2502.14834v1#S4.SS4) 在 Qwen2.5-VL SFT 以等量长度切片改变目标输出，后用逐段修订扩充 DPO pair；长度与忠实度评分分别报告。扩充 pair 在部分设置拉高质量但未同向提高长度，SFT 删多图数据也损害多模态评估；训练数据混合、图片缩放与自动/人类评价不可忽略。仅报告，不用长窗或篇幅替质量。

### [Towards Economical Inference: Enabling DeepSeek's Multi-Head Latent Attention in Any Transformer-based LLMs](https://arxiv.org/html/2502.14837v1)

v1 [§3.1–3.2/图 2–4、§4/表 1–3、附录 C](https://arxiv.org/html/2502.14837v1#S4) 部分保留 RoPE 子维度，其余按 joint K/V SVD 产生压缩 latent，再用有限数据全参数恢复训练；对照 MHA/GQA 初始模型和测试配置中的低位 KV。Llama2-7B 与 SmolLM 的结果说明可形成另一份 cache artifact，不说明转换无损、旧 KV 可直接复用、所有 Transformer/量化/硬件具备速度或质量收益。仅报告参数迁移路，而不是重写 MLA 或 cache identity 原理。

### [Benchmarking Multimodal RAG through a Chart-based Document Question-Answering Generation Framework](https://arxiv.org/html/2502.14864v1)

v1 [§3.2、§5.1–5.4/表 3–4](https://arxiv.org/html/2502.14864v1#S5) 检索分别看 recall，受控生成固定 SigLIP + E5-large，并另给 gold evidence；即使提供正确图文证据，gold 测试的 keypoint Correctness/Coverage 仍有明显剩余错误。这里要检的是图片证据有没有被用，不拿指标之间差额作真实用户准确率，也不借 benchmark 证明 text bias 的唯一内部因果。只采用把检索与消费分立的验收命题。

### [LServe: Efficient Long-sequence LLM Serving with Unified Sparse Attention](https://arxiv.org/html/2502.14866v1)

v1 [§3.2–3.6/图 5–8、表 1](https://arxiv.org/html/2502.14866v1#S3)、[§4–5/表 2–5](https://arxiv.org/html/2502.14866v1#S5) 把 heads 分成固定流式与可读全历史的分池，prefill 用融合的块粒度计算，decode 中后者按 query 对页筛选。逻辑子页 min/max 给细粒度重要性估计，再汇成父页分数，物理读取仍按连续的大页；query 近似复用减小 selector 开销，但近邻查询变化时会违背假设。对照 A100/L40S、相应 Llama 长序列、LongBench/NIAH/RULER 时，应分别看页粒度导致的质量与带宽退化，以及短长上下文收益交叉。系统对照含具体精度/实现和基线差别，常数读预算只属于已测设置；不能由平均任务或每步选读变小推出任意长度准确率、驻留页数恒定或服务 SLO。

Ch45 [Dense-to-Sparse 转换要保留 Head-level Exact Owner](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#dense-to-sparse-转换要保留-head-level-exact-owner) 已明确分头保全历史、本步选择不等释放容量；[把稀疏读集变成可摊销的物理 I/O](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#把稀疏读集变成可摊销的物理-io) 已将逻辑选择与物理布局、索引和回退分开。两层打分是受测实现支路，未改书。

### [SpinQuant: LLM Quantization with Learned Rotations](https://arxiv.org/html/2405.16406v4)

本窗 [v4 附录 A.7–A.10、表 15–18](https://arxiv.org/html/2405.16406v4#A1.SS7) 对照 [v3](https://arxiv.org/html/2405.16406v3) 多出旋转优化时间、同 W4A4KV16 接 RTN 或 GPTQ、及 W4 权重单独量化和指令模型 few-shot。学习坐标在该组模型/任务的主要提升不能全归 GPTQ 校准；反过来目标布局、激活位宽、校准训练和推理时在线旋转仍付费，表 15 的离线时间不证明任意端到端提速。Ch49 [量化前先诊断分布](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) 明确坐标变换在理想数学上相消、低位误差不是相消对象；上线还需旋转可吸收/在线执行与 artifact/质量门。新增对照是有限实例，未改书。

### [Learning Dynamics of LLM Finetuning](https://arxiv.org/html/2407.10490v3)

本窗 [v3 Appendix C.1–C.2](https://arxiv.org/html/2407.10490v3#A3) 对照 [v2](https://arxiv.org/html/2407.10490v2) 新增相对稳定性检查。固定更新样本，对多个观察样本的 eNTK 影响相对强弱/方向作追踪：MNIST 直接计算，语言模型因矩阵维度大，用有限步长一阶分解下的下界代理与更新符号变化，省略高阶项。它支持特定训练的诊断口径，不证明完整 kernel 固定、线性化无条件成立或确定性预测遗忘；仅报告新增检验和适用边界。

### [More Tokens, Lower Precision: Towards the Optimal Token-Precision Trade-off in KV Cache Compression](https://arxiv.org/html/2412.12706v2)

本窗 [v2 §6.1–6.4、图 2/3/5、附录 C](https://arxiv.org/html/2412.12706v2#S6) 对照 [v1](https://arxiv.org/html/2412.12706v1) 新增 KV 精度/条目分配随模型、上下文与层的检查。低位保更多 tokens 的分支在受测同容量内多有收益，但 4bit 对 8bit 的差值随模型变化，层替换还出现任务敏感性；比较混用 Llama3/3.2（非同一家族全尺度），低精度 metadata 与真实 paged allocation 也不能用同一个容量口号掩盖。Ch45 [压缩预算从单轴推进到 Token × Feature 二维](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维) 已承载这两个预算对象及不能用静态比例替代真实读出、容量和质量的命题，未改书。

### [vLLM v0.7.3](https://github.com/vllm-project/vllm/releases/tag/v0.7.3)

[官方 API](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.7.3) 的 `published_at=2025-02-20T17:08:41Z` 转为北京 02-21。版本发布是本次事件，不是两个早先合并 PR 的首次公开。[#10235](https://github.com/vllm-project/vllm/pull/10235) 是 V0 scheduler 并行推进多个 partial prefills、限制长输入占据的份额，默认仍为单一 partial prefill；总 token budget 仍约束调度。提交配图是合成 mix 的 TTFT 与吞吐对照，不等生产租户结果。[#12755](https://github.com/vllm-project/vllm/pull/12755) 是 DeepSeek V3/R1 内带 MTP 对 k=1 的专用 speculative path，收益随工作负载而变，不能和 V1 在同一 release 的初始 n-gram 路径等同、也不能保证长 prompt 调度与 MTP 可任意组合。仅报告可用性与版本边界。

### [SVDQuant Meets NVFP4: 4× Smaller and 3× Faster FLUX with 16-bit Quality on NVIDIA Blackwell GPUs](https://hanlab.mit.edu/blog/svdquant-nvfp4)

作者 02-21 博客的新增公开事实是 SVDQuant 对 RTX 5090 上 NVFP4 的支持，原 [2024 年 SVDQuant](https://arxiv.org/abs/2411.05007) 不是本窗新论文。正文 `Image Quality` 用 MJHQ prompts 对照 BF16、INT4/NVFP4、有无高精度低秩修正；质量不是全部指标等价，保留 16-bit attention，也不是全网算术都四位。`Performance` 的 4090 INT4 对 5090 NVFP4 混有硬件变化，博客的部分 setup 未披露，不用 headline 倍率判定同机精度因果或服务容量。支持事实只按该公开组合，今仓不是可回溯发布版本或本次复现。

Ch49 [通用 Module Replacement 与专用 Structural Fusion](../../../../books/part-05-inference-system/49-tensorrt-llm.md#通用-module-replacement-与专用-structural-fusion) 已具体承载高精度 outlier branch、4-bit residual 与融合避免额外读写，以及硬件支持不能代替量化 artifact/执行核/验证。未改书。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；按各自原件及授权条件定点重开。

- [Which Attention Heads Matter for In-Context Learning?](https://arxiv.org/abs/2502.14010) 正常列于本窗 arXiv New，v1 §4/图 4 的排除重叠消融与 §5/图 6 的训练时间线可读；但同题 ICLR 早稿 [KadOFOsUpQ](https://openreview.net/forum?id=KadOFOsUpQ) 的 PDF 可检索、论坛/API 访问墙使首次匿名正文日期无法直接确认。不能把会议投稿日期当公开，也不能只以新的 arXiv ID 当全球首发；本窗隔离，不用作正面证据或 Books。取得官方可公开日期/有可靠时点的早稿，或历史稿与当窗原件之间明确新增机制的差异后，只重开该家族。
- 用户暂停边界：腾讯混元整源与明确不可隔离关联、Google/OpenReview 指定单一材料家族不在本次证据池；不要求恢复镜像、不把授权排除写作零命中或整个 Google 不适用。仅授权变化才重新处理。
- [Kimi Platform Blog](https://platform.kimi.com/blog) 动态入口未给出目标期记录；官方 GitHub 核到 MoBA/Moonlight 窗前后路径，不替历史博客。恢复只接受官方可按日列帖的 2025-02 目录、可验证同时代捕获或有日界的作者原件，重开 §2 SRC-MOONSHOT。
- [智谱 Research](https://www.zhipuai.cn/zh/research) 和 [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 的现目录未覆盖必要历史片段，补官网/官方仓也不能证明当日零公开。各只接受覆盖 02-21 的可读历史官方列表，或具名当日作者披露与当时版本，定点重开 §2 SRC-ZAI/SRC-BAIDU-ERNIE；现保留项不支撑正面证据或 Books。
- 其他已检查来源的目录限界不是全网无遗漏。本窗不采无法隔离的攻防实验，受影响 revision 的处理见 [原始记录](../_sources/daily-20250222/DISCOVERY.md)。AI for Science 不在本窗范围。

## 6. 复核

复核者：主会话（非本日报作者）。

结论：通过

对照 14 个日源、实际触发与官方公告，逐批复核 34 个家族的准入、日期、精确版本与处置，抽查领域外、仅任务应用、旧修订及安全信号。独立区分了 MLGym 的早期仓库线索和本窗论文的新可执行评估、vLLM 早期合并与发布日、SVDQuant 旧原理与本窗新支持。检查三个修订的新增对照和已有覆盖的具体段落，不把已覆盖或版本事实作为改书理由。V3 校验通过，§5 保留未获早期原件及历史目录限制。
