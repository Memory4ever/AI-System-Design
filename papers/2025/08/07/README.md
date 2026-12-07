# Daily Research — 2025-08-07

**规范：** V3
**窗口：** 2025-08-06 ～ 2025-08-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:07:00+08:00

## 1. 结论

本窗经独立复核的 122 个候选家族中，59 个复用既有结果（58 篇 arXiv 与 1 个 Qwen 家族），42 个来自日期恢复批，21 个来自官方公告查漏批。34 项实际 Books 整合均有独立写后回执（19 项既有，15 项本轮），35 项已有覆盖，43 项仅报告，10 项中心主张争议暂缓。来源及争议保留项不计为证实，也不支持无遗漏结论。

现有证据显示三种值得区分的设计选择：先划清条件或状态由哪个组件读取，再谈能力增益；用局部指标代理真实状态时保留独立终验；压缩最终输入或减少外存读写不等于整条运行路径免费。具体机制和限制见逐项证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史 Research Index](https://web.archive.org/web/20250807163948id_/https://openai.com/research/index/)首屏 9 条；gpt-oss 两条及 MFT 页面标美国 8 月 5 日，下邻 7 月 22 日 | 已检查 | 仅对索引主题流；gpt-oss 同期原件含本窗北京时间证据，与[已收录日报](../06/README.md#3-候选与判断)为同一家族；保旧归属，不在本窗重复评分 |
| SRC-ANTHROPIC | 原 Research 存档无日期列表；[Newsroom 历史片](https://web.archive.org/web/20250815062448id_/https://www.anthropic.com/news)覆盖 8 月 12→5 日，8 月 6 日两条是招聘与 Claude Code 安全审查，均未过贡献门槛 | 受阻 | 新闻流已查；缺研究目录目标日原历史片 |
| SRC-GOOGLE-AI | DeepMind 历史 Blog 上界 Genie 3（8 月 5 日）；Google Research 8 月博客有两条目标日领域应用，范围排除；Publications 为年份粒度 | 受阻 | 已查博客；未恢复目标日论文索引子流 |
| SRC-META-AI | Research 存档仅精选，[官方 Blog 历史片](https://web.archive.org/web/20250811055509id_/https://ai.meta.com/blog/)按 8 月 7→7 月 31 日夹住目标日；CQS 由 arXiv 原件入表 | 受阻 | 博客切片已查；Research 日期流未恢复，不重复计 CQS |
| SRC-QWEN | 官方 Qwen3 新闻和 Qwen3-4B-Instruct/Thinking 两张原模型卡；同一发布两个 artifact | 已检查 | 不把 8 月 8 日 1M 扩展或后续卡片事实归本窗 |
| SRC-DEEPSEEK | 官方 API 更新日志，目标日位于 5 月 28 日与 8 月 21 日间；官方主页检查 | 已检查 | 无该更新流当窗条目；不外推组织其他发布渠道 |
| SRC-MOONSHOT | 官方平台博客相邻 7 月 17 日、8 月 1／22 日，定点核 Kimi K2 仓库 | 已检查 | 无所核博客和仓库的当窗新事件；不声称组织全部历史 |
| SRC-TENCENT-HUNYUAN | 沿用当前访问停止；本轮未请求，也未使用备选渠道。早期点查只保原判断 | 受阻 | 明确解除停止后重开官方 Research 当窗切片 |
| SRC-ZAI | 官方目录首片 15 条及发布说明；历史索引只定位到 2026-06-28 快照 | 受阻 | 缺当日期研究目录或可定日原技术正文 |
| SRC-BYTEDANCE-SEED | [历史论文目录](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers) 1–20/131，8 月 13→4 日夹住窗口；[历史 News](https://web.archive.org/web/20250812191723id_/https://seed.bytedance.com/en/blog/)首片最新 8 月 1 日，同源 Blog 2025 列表又证实 VeOmni 8 月 14 日到 RoboCup 8 月 1 日的相邻切片；Seed Diffusion 发布原页为 7 月 31 日 | 已检查 | 仅限这两条官方发布流与具名材料，不外推机构所有研究 |
| SRC-BAIDU-ERNIE | 旧 Blog 的 8 月 12 日存档确见 6 月 30 日 ERNIE 4.5；旧论文栏定点核 ERNIE 4.5 稿面 6 月 29 日及 PaddleOCR-VL 十月原件，官方仓库新闻沿用原检查 | 受阻 | 论文索引子流缺本窗原日期；不把官网跳转当当天无事件 |
| SRC-XIAOMI-MIMO | 现官方目录与仓库定点；历史索引最近只到 2025-12-17；5 月 30 日是窗外线索 | 受阻 | 缺本窗 Paper/Blog 切片 |
| SRC-MINIMAX | 官方 Blog 的历史索引最近为 2026-06-01；Speech 2.5 的 API 8 月 6 日、News 8 月 7 日，公开核心未过贡献门槛 | 受阻 | 缺历史研究 Blog 子流，不为已拒材料追时刻 |
| SRC-ARXIV | [当日官方 CS 公告存档](https://web.archive.org/web/20250806125844id_/https://arxiv.org/list/cs/new)及必要时原类别；New 539 / Cross 63 / Replacement 341 是目录原始量，不是审阅队列。主题限域、API/DataCite 与停止点见[查询](../_sources/daily-20250807/RESEARCH_20261115.md#2-发现入口与停止范围)、[日期补证](../_sources/daily-20250807/RESEARCH_20261115.md#14-恢复arxiv-公告日期补证2026-11-22)和[公告补检](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置) | 已检查 | 已处理作者侧有界发现及筛选；独立复核另列 §6。没用 Catchup，不以空响应、提交日或周末替公开日 |
| SRC-OPENREVIEW | 仅定点核 CauKer 的 [ICML 2025 FMSD 原稿](https://openreview.net/pdf?id=PG8fLaWZoY)及主办方目录；无本窗批次 (未扩会) | 已检查 | 只作已知早稿的 dedup，不计入新增候选 |
| 补检：[DataCite](https://api.datacite.org/dois) | 原 90 和 617 两域发现与精确 DOI 登记原件；同家族去重，并与官方日期规则或直接公告配合 | 已检查 | 不是公开日检索，不把原命中数称为候选数 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Automated Validation of LLM-based Evaluators for Software Engineering Artifacts](https://arxiv.org/abs/2508.02827v1) | 2025-08-06 | judge总体一致掩细质量差 → 可控降质层级/预期排序测量 → judge选择粒度；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Elucidating the Role of Feature Normalization in IJEPA](https://arxiv.org/abs/2508.02829v1) | 2025-08-06 | teacher LN抹token能量 → DynTanh target保能量 → 自监督target的归一化选择；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [On the Theory and Practice of GRPO: A Trajectory-Corrected Approach with Fast Convergence](https://arxiv.org/abs/2508.02833v1) | 2025-08-06 | token比率未必给当前轨迹分布的梯度 → 全轨迹重要性比率及理论/去IS实验 → old/current policy与偏差/方差边界；2+1+3=6 | 争议 | 暂缓 |
| [Defending Against Knowledge Poisoning Attacks During Retrieval-Augmented Generation](https://arxiv.org/abs/2508.02835v1) | 2025-08-06 | 污染知识与正常检索混入 → 文本属性检测/过滤 → 防御的可比攻击与干净质量取舍；2+1+2=5 | 标准完成 | 仅报告 |
| [SecoustiCodec: Cross-Modal Aligned Streaming Single-Codecbook Speech Codec](https://arxiv.org/abs/2508.02849v1) | 2025-08-06 | 单码本语义/副语言互扰且难stream → 语义FSQ与旁语义补偿/帧级对齐 → codec码率/重建边界；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Modeling Annotator Disagreement with Demographic-Aware Experts and Synthetic Perspectives](https://arxiv.org/abs/2508.02853v1) | 2025-08-06 | 平均标签消除群体分歧 → demographic路由及合成补标混合 → 人类/合成偏好population；2+1+2=5 | 标准完成 | 仅报告 |
| [PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows](https://arxiv.org/abs/2508.02866v1) | 2025-08-06 | workflow lineage缺agent决策边 → W3C PROV扩展与MCP捕获 → prompts/决策/下游影响的谱系查询；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-TRACE` [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [Highlight & Summarize: RAG without the jailbreaks](https://arxiv.org/abs/2508.02872v1) | 2025-08-06 | 用户问句直接进generator可注入 → highlighter仅抽片段+summarizer不见问题 → 威胁通道隔离而非prompt硬化；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Neural Networks with Orthogonal Jacobian](https://arxiv.org/abs/2508.02882v1) | 2025-08-06 | 初始梯度尺度不能保证深网训练 → 持续/部分Jacobian等距架构 → trainability假设；2+1+3=6 | 争议 | 暂缓 |
| [Seemingly Simple Planning Problems are Computationally Challenging: The Countdown Game](https://arxiv.org/abs/2508.02900v1) | 2025-08-06 | 简单24Game不能量长期规划→NP-complete边界及可控生成→benchmark难度/泛化人口；2+1+3=6 | 争议 | 暂缓 |
| [Following Route Instructions using Large Vision-Language Models: A Comparison between Low-level and Panoramic Action Spaces](https://arxiv.org/abs/2508.02917v1) | 2025-08-06 | action space改变规划接口 → 同现成Qwen2.5VL3B比较低层/全景 → foundation model导航能力边界；2+1+2=5 | 标准完成 | 仅报告 |
| [PentestJudge: Judging Agent Behavior Against Operational Requirements](https://arxiv.org/abs/2508.02921v1) | 2025-08-06 | 最终任务成功忽略操作过程要求 → 树形可操作rubric+轨迹tool judge和分层人类一致性 → 过程评价不可由总体F1代替；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [PLoRA: Efficient LoRA Hyperparameter Tuning for Large Models](https://arxiv.org/abs/2508.02932v1) | 2025-08-06 | LoRA逐job训练资源低效 → 并发编排与专用kernel → training而非serving的共享/调度；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Polymath: A Self-Optimizing Agent with Dynamic Hierarchical Workflow](https://arxiv.org/abs/2508.02959v1) | 2025-08-06 | 工作流优化依标签 → 无标签reflection进化与多粒度图优化 → 动态工作流的搜索/验收；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Injecting Measurement Information Yields a Fast and Noise-Robust Diffusion-Based Inverse Problem Solver](https://arxiv.org/abs/2508.02964v1) | 2025-08-06 | Tweedie无测量信息后加guide → 条件posterior均值MLE与噪声停止 → inverse sampling的测量/先验分责；2+1+2=5 | 争议 | 暂缓 |
| [Diffusion Models with Adaptive Negative Sampling Without External Resources](https://arxiv.org/abs/2508.02973v1) | 2025-08-06 | 显式负prompt不完整 → CFG内部正负条件推导 → 无外部负prompt的采样取舍；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Mamba-X: An End-to-End Vision Mamba Accelerator for Edge Computing Devices](https://arxiv.org/abs/2508.02977v1) | 2025-08-06 | scan依赖阻碍硬件执行 → systolic scan与混合量化 → SSM软硬协同而非只看线性复杂度；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Separating Shared and Domain-Specific LoRAs for Multi-Domain Learning](https://arxiv.org/abs/2508.02978v1) | 2025-08-06 | shared/private adapter未必真分离 → column/null子空间约束 → 多域adapter参数分配；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [CoCoTen: Detecting Adversarial Inputs to Large Language Models through Latent Space Features of Contextual Co-occurrence Tensors](https://arxiv.org/abs/2508.02997v1) | 2025-08-06 | 少标注jailbreak检测成本高 → 上下文共现tensor latent → 小标注sensor的代价/盲区；2+1+2=5 | 标准完成 | 仅报告 |
| [MRG-Bench: Evaluating and Exploring the Requirements of Context for Repository-Level Code Generation](https://arxiv.org/abs/2508.02998v1) | 2025-08-06 | 只测Python/不运行不能定位code错误→三语言项目测试与错误归因实验→context选择按语言条件化；1+2+2=5 | 标准完成 | 仅报告 |
| [Where and How to Enhance: Discovering Bit-Width Contribution for Mixed Precision Quantization](https://arxiv.org/abs/2508.03002v1) | 2025-08-06 | architecture量级不等bitwidth贡献 → Shapley/MC归因 → 混精度搜索后的实际bit选择；2+1+2=5 | 争议 | 暂缓 |
| [Seeing It Before It Happens: In-Generation NSFW Detection for Diffusion-Based Text-to-Image Models](https://arxiv.org/abs/2508.03006v1) | 2025-08-06 | 只在生成前后检测 → denoising预测噪声作中途sensor → 可在何时作生成安全判断；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Enhancing Long Video Question Answering with Scene-Localized Frame Grouping](https://arxiv.org/abs/2508.03009v1) | 2025-08-06 | 逐frame召回漏scene内部关系→场景定位/动态拼图→长视频token预算与空间细节；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Tool-integrated Reinforcement Learning for Repo Deep Search](https://arxiv.org/abs/2508.03012v1) | 2025-08-06 | repo定位无法只靠一次召回 → rejection-SFT+工具RL与下游resolve联验 → 训练检索动作而非只扩大索引；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [KBest: Efficient Vector Search on Kunpeng CPU](https://arxiv.org/abs/2508.03016v1) | 2025-08-06 | x86向量实现不适配ARM→距离SIMD/预取/索引与量化联合→检索质量和硬件平台选择；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Beyond Policy Optimization: A Data Curation Flywheel for Sparse-Reward Long-Horizon Planning](https://arxiv.org/abs/2508.03018v1) | 2025-08-06 | 稀疏长程反馈难RL → planning quaternion/长短CoT/课程与reward-gated筛轨迹 → 数据flywheel替代直接policy优化；2+1+2=5 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) |
| [MoCA: Identity-Preserving Text-to-Video Generation via Mixture of Cross Attention](https://arxiv.org/abs/2508.03034v1) | 2025-08-06 | 视频身份跨帧漂移 → 分层时间pool与cross-attention experts → ID条件的时序注入；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [VideoForest: Person-Anchored Hierarchical Reasoning for Cross-Video Question Answering](https://arxiv.org/abs/2508.03039v1) | 2025-08-06 | 跨视频无实体桥 → 人物ReID轨迹树与遍历 → 多视频索引的实体/时间身份；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Beyond Surface-Level Detection: Towards Cognitive-Driven Defense Against Jailbreak Attacks via Meta-Operations Reasoning](https://arxiv.org/abs/2508.03054v1) | 2025-08-06 | 表层jailbreak模板不迁移 → meta-operation推理链+熵导向RL → 防御训练的表达与未见攻击评价；2+1+2=5 | 深入完成 | 仅报告 |
| [VRPO: Rethinking Value Modeling for Robust RL Training under Noisy Supervision](https://arxiv.org/abs/2508.03058v1) | 2025-08-06 | noisy reward使优势不稳 → value auxiliary/信息瓶颈 → critic保留的条件；2+1+2=5 | 标准完成 | 仅报告 |
| [Exploring Fairness across Fine-Grained Attributes in Large Vision-Language Models](https://arxiv.org/abs/2508.03079v1) | 2025-08-06 | demographic slice不足 → 开放属性库/反事实VQA → 模型decision-boundary切片；1+2+2=5 | 标准完成 | 仅报告 |
| [EoH-S: Evolution of Heuristic Set using LLMs for Automated Heuristic Design](https://arxiv.org/abs/2508.03082v1) | 2025-08-06 | 单启发式不能覆盖分布→互补集合目标与population/search→oracle覆盖和真实选择分责；2+1+2=5 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md) |
| [Privacy-Aware Decoding: Mitigating Privacy Leakage of Large Language Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2508.03098v1) | 2025-08-06 | 敏感检索上下文可经生成外泄 → 风险token高斯logit扰动/RDP累计 → 解码扰动的可支持隐私边界；2+2+2=6 | 争议 | 暂缓 |
| [Point2Act: Efficient 3D Distillation of Multimodal LLMs for Zero-Shot Context-Aware Grasping](https://arxiv.org/abs/2508.03099v1) | 2025-08-06 | 2D语义位置模糊 → 多视角点级3D相关场 → grounding精度/查询重建成本边界；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [AVATAR: Reinforcement Learning to See, Hear, and Reason Over Video](https://arxiv.org/abs/2508.03100v1) | 2025-08-06 | group同奖无优势且on-policy样本贵 → replay与时序优势整形 → off-policy收益是否依赖预算和信用分配；2+1+2=5 | 标准完成 | 仅报告 |
| [Accelerating SGDM via Learning Rate and Batch Size Schedules: A Lyapunov-Based Analysis](https://arxiv.org/abs/2508.03105v1) | 2025-08-06 | 固定batch/lr理论不能解释联合schedule → 简化Lyapunov分析三种路径 → 收敛条件与样本成本；2+1+2=5 | 标准完成 | 仅报告 |
| [Token-Level Precise Attack on RAG: Searching for the Best Alternatives to Mislead Generation](https://arxiv.org/abs/2508.03110v1) | 2025-08-06 | 只优化retrieval不等下游误导 → 联合可检索/生成目标 → RAG攻击评价的两阶段分母；2+1+2=5 | 深入完成 | 仅报告 |
| [RegMean++: Enhancing Effectiveness and Generalization of Regression Mean for Model Merging](https://arxiv.org/abs/2508.03121v1) | 2025-08-06 | 每层独立merge忽略传播误差 → intra/cross-layer回归目标 → 合并目标的依赖边界；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Attack the Messages, Not the Agents: A Multi-round Adaptive Stealthy Tampering Framework for LLM-MAS](https://arxiv.org/abs/2508.03125v1) | 2025-08-06 | 内部agent无害仍可被通信污染 → 多轮自适应消息篡改/语义相似约束 → 消息边界防护；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [RCP-Merging: Merging Long Chain-of-Thought Models with Domain-Specific Models by Considering Reasoning Capability as Prior](https://arxiv.org/abs/2508.03140v1) | 2025-08-06 | 普通merge损长CoT → reasoning-prior权重选择 → 合并时保护何种能力；2+1+2=5 | 争议 | 暂缓 |
| [UniEdit-I: Training-free Image Editing for Unified VLM via Iterative Understanding, Editing and Verifying](https://arxiv.org/abs/2508.03142v1) | 2025-08-06 | 统一VLM只生成不编辑→time-adaptive offset及理解/编辑/验证循环→原图编辑与反馈的条件；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [LORE: Latent Optimization for Precise Semantic Control in Rectified Flow-based Image Editing](https://arxiv.org/abs/2508.03144v1) | 2025-08-06 | flow反演噪声残留source语义 → 直接latent优化纠target attention → 编辑位置的条件偏置；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Frontier: Simulating the Next Generation of LLM Inference Systems](https://arxiv.org/abs/2508.03148v1) | 2025-08-06 | dense/co-located模拟漏MoE/disagg → 原生EP/PD/AF统一仿真 → 配置预测/真实测量资格；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Rethinking Selectivity in State Space Models: A Minimal Predictive Sufficiency Approach](https://arxiv.org/abs/2508.03158v1) | 2025-08-06 | heuristic selectivity无预测充分性目标 → 信息瓶颈状态目标 → 压历史与预测保留的条件；2+1+2=5 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [ChartCap: Mitigating Hallucination of Dense Chart Captioning](https://arxiv.org/abs/2508.03164v1) | 2025-08-06 | 外部caption信息污染图表评价→可见性约束造数/重绘一致性分→监督与评价proxy的权限；1+2+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Geoint-R1: Formalizing Multimodal Geometric Reasoning with Dynamic Auxiliary Constructions](https://arxiv.org/abs/2508.03173v1) | 2025-08-06 | 多模态几何缺可验证构造 → 辅助元素与Lean4验证接口 → 解题分与形式核验分责；1+2+2=5 | 标准完成 | 仅报告 |
| [Adaptive Sparse Softmax: An Effective and Efficient Softmax Variant](https://arxiv.org/abs/2508.03175v1) | 2025-08-06 | 易样本持续追逐概率1 → 类别mask/零损与自适应梯度累积 → 分类训练目标/成本；2+1+2=5 | 标准完成 | 仅报告 |
| [SAVER: Mitigating Hallucinations in Large Vision-Language Models via Style-Aware Visual Early Revision](https://arxiv.org/abs/2508.03177v1) | 2025-08-06 | 摄影图评价未覆盖风格迁移 → 成对风格图和早层视觉attention反馈修订 → 多模态幻觉评价与解码干预条件；2+1+2=5 | 标准完成 | 仅报告 |
| [Light-IF: Endowing LLMs with Generalizable Reasoning via Preview and Self-Checking for Complex Instruction Following](https://arxiv.org/abs/2508.03178v1) | 2025-08-06 | 指令约束在reasoning中被忽略 → preview/self-check+entropy-SFT/token entropy RL → 约束训练信号位置；2+1+2=5 | 标准完成 | 仅报告 |
| [Beyond Content: How Grammatical Gender Shapes Visual Representation in Text-to-Image Models](https://arxiv.org/abs/2508.03199v1) | 2025-08-06 | 只控内容忽略语言形态 → gendered语言与中英控制配对 → T2I偏向评价混杂；2+1+2=5 | 标准完成 | 仅报告 |
| [Convergence of Deterministic and Stochastic Diffusion-Model Samplers: A Simple Analysis in Wasserstein Distance](https://arxiv.org/abs/2508.03210v1) | 2025-08-06 | 不同离散器不能只看步数 → Wasserstein误差分解/Heun界 → score正则与初始化条件；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [ActionSink: Toward Precise Robot Manipulation with Dynamic Integration of Action Flow](https://arxiv.org/abs/2508.03218v1) | 2025-08-06 | 语言高层能力不等控制精度 → action-flow检索/denoise与工作记忆融合 → 动作估计的历史状态；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [BadBlocks: Low-Cost and Stealthy Backdoor Attacks Tailored for Text-to-Image Diffusion Models](https://arxiv.org/abs/2508.03221v1) | 2025-08-06 | attention检测/全网后门假设 → 仅UNet部分block污染仍绕过检测 → 层级完整性与检测覆盖边界；2+1+2=5 | 深入完成 | 仅报告 |
| [Revisiting Deep Information Propagation: Fractal Frontier and Finite-size Effects](https://arxiv.org/abs/2508.03222v1) | 2025-08-06 | infinite-width解释不能直接搬有限网络 → ordered/chaotic边界分形观察 → 有限宽/深传播条件；2+1+2=5 | 标准完成 | 仅报告 |
| [CookBench: A Long-Horizon Embodied Planning Benchmark for Complex Cooking Scenarios](https://arxiv.org/abs/2508.03232v1) | 2025-08-06 | 粗动作掩盖长程失败 → intent与细粒度interaction分开 → benchmark粒度/失败定位；1+2+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [V.I.P. : Iterative Online Preference Distillation for Efficient Video Diffusion Models](https://arxiv.org/abs/2508.03254v1) | 2025-08-06 | 剪枝student直接SFT匹配teacher退化 → 目标属性DPO+SFT/在线偏好数据 → 压缩后恢复目标；2+1+2=5 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [SmartLLMs Scheduler: A Framework for Cost-Effective LLMs Utilization](https://arxiv.org/abs/2508.03258v1) | 2025-08-06 | 静态路由跟不上负载 → cache/性能成本预测与反馈更新 → model routing的适应成本；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [ToolVQA: A Dataset for Multi-step Reasoning VQA with External Tools](https://arxiv.org/abs/2508.03284v1) | 2025-08-06 | 简化tool数据缺多步隐式推理 → DFS+动态in-context例匹配的轨迹生成 → 训练数据构造与OOD迁移条件；1+2+2=5 | 标准完成 | 仅报告 |
| [Qwen3-4B-2507：Instruct 与 Thinking](https://github.com/QwenLM/Qwen3#news) | 2025-08-06 | 同一发布把 Thinking/Instruct 固定为两个 artifact，改变模板、输出预算及路由选择；2+1+2=5 | 标准完成 | 仅报告 |
| [Efficient Agents · arXiv:2508.02694v1](https://arxiv.org/abs/2508.02694v1) | 2025-08-06 | 仔细分 GAIA 的难度再决定是否增加规划、检索和候选，按质量与全费判断；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [MoKA · arXiv:2508.03527v1](https://arxiv.org/abs/2508.03527v1) | 2025-08-06 | 用固定系数的多结构 Kronecker 增量改变适配器的表示容量，参数量不直接等同部署成本；2+1+2=5 | 深入完成 | 仅报告 |
| [KILO · arXiv:2508.03571v1](https://arxiv.org/abs/2508.03571v1) | 2025-08-06 | 将历史域图条件接入顺序适配并与 replay/蒸馏组合，对照旧域保留；2+1+2=5 | 标准完成 | 仅报告 |
| [FPBench · arXiv:2508.03622v1](https://arxiv.org/abs/2508.03622v1) | 2025-08-06 | 同原题/坏题/提示后坏题分开测识别错误前提，避免只看代码执行成功；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Double-Bench · arXiv:2508.03644v1](https://arxiv.org/abs/2508.03644v1) | 2025-08-06 | 将每跳的替代证据与所有跳支持分开定义，测量检索召回与答案质量的错位；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MaLV-OS · arXiv:2508.03676v1](https://arxiv.org/abs/2508.03676v1) | 2025-08-06 | GPU 直通在实际对照中不能消除 CPU 预处理瓶颈，拟议 OS 不作为已实现；2+1+2=5 | 标准完成 | 仅报告 |
| [LiDARCrafter · arXiv:2508.03692v1](https://arxiv.org/abs/2508.03692v1) | 2025-08-06 | 以场景图和首帧/近帧 warp 条件生成 LiDAR，几何一致与闭环控制分开验；2+2+2=6 | 标准完成 | 仅报告 |
| [Adaptive AI Agent Placement and Migration in Edge Intelligence Systems](https://arxiv.org/abs/2508.03345v1) | 2025-08-06 | 将容量、代理依赖和迁移成本一起用于放置决策；多边缘节点也可能增加迁移时间；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint) |
| [LLMs Have a Heart of Stone: Demystifying the Soft Thinking Ability of Large Reasoning Models](https://arxiv.org/abs/2508.03440v1) | 2025-08-06 | 直接比较聚合 embedding 与独立候选的续写分布，显示连续表示不等于探索多条历史；3+1+2=6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#多个-token-draw-也可以只推进一个连续-state) |
| [Understanding the Landscape of Ampere GPU Memory Errors](https://arxiv.org/abs/2508.03513v1) | 2025-08-06 | 每卡 ECC 频次与集群事件间隔的排序实测可反转，不能把两者互换为作业中断频率；2+2+2=6 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#保存频率是故障成本权衡)，参数口径差额已通过写后复核 |
| [Beyond the Surface: Enhancing LLM-as-a-Judge Alignment with Human via Internal Representations](https://arxiv.org/abs/2508.03550v1) | 2025-08-06 | 统一评分量表后比较末层读出和白盒跨层聚合，平均提高仍可伴随切片反退；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从标签或数字读出概率时先固定完整候选事件)，评价接口差额已通过写后复核 |
| [Agent Lightning: Train ANY AI Agents with Reinforcement Learning](https://arxiv.org/abs/2508.03680v1) | 2025-08-06 | 为每次模型调用单独保存实际输入并生成训练样本，不把多轮拼接当作唯一表示；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L2033)，实际调用输入与终局信用分开；实际独立写后通过。 |
| [BH-PEFT · arXiv:2508.02711v1](https://arxiv.org/pdf/2508.02711v1) | 2025-08-06 | 冻结底座后跨轮传适配器分布而非只传参数点；2+1+2=5 | 争议 | 暂缓：式 27 与初始化口径不一致；仅保同域观察，不采用后验更新配方 |
| [AgentSight · arXiv:2508.02736v1](https://arxiv.org/html/2508.02736v1) | 2025-08-06 | 防御追踪分别观察模型调用与主机效果，归并时保留未对齐状态；2+2+2=6 | 深入完成 | 整合：`PLATFORM-TRACE` [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md#L78)，两路观测需可核绑定，独立写后通过 |
| [SmallKV · arXiv:2508.02751v1](https://arxiv.org/html/2508.02751v1) | 2025-08-06 | 小模型提议重取历史状态，区分找回原 KV 和用近似状态读出；2+1+2=5；式 4/6 争议保留 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#未来-query-近似怎样改变保留预算)，辅助提名、真 KV、代理读权重分责，独立写后通过 |
| [CAMP · arXiv:2508.02762v1](https://arxiv.org/pdf/2508.02762v1) | 2025-08-06 | 固定总表示维数时以隔离分支保留多个子语义；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4948)，固定宽度的分支投影拼接，独立写后通过 |
| [工业 MoA · arXiv:2508.03329v1](https://arxiv.org/html/2508.03329v1) | 2025-08-06 | 生成集成与外部搜索预算变动会改变不同底座的代理得分/成本次序；2+2+2=6 | 标准完成 | 仅报告：私有片段且未实测代码速度，不据代理得分修改架构取舍 |
| [LieQ · arXiv:2508.03332v1](https://arxiv.org/html/2508.03332v1) | 2025-08-06 | 按层敏感性分配量化位宽，但代理打分在等质量及真实执行上仍需复核；2+2+2=6 | 标准完成 | 仅报告：层诊断是局部校准配方，投影微测不改变部署取舍 |
| [CTTS · arXiv:2508.03333v1](https://arxiv.org/html/2508.03333v1) | 2025-08-06 | 给不同问题选择排序器，区别搜索扩量与判分可靠性；2+2+2=6 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#L326)，按相似校准题选评委再引导搜索；实际独立写后通过。 |
| [Macro-from-Micro · arXiv:2508.03334v1](https://arxiv.org/html/2508.03334v1) | 2025-08-06 | 分离串行锚帧依赖和跨段并行补帧，边界仍有交接成本；2+2+3=7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5344)，稀疏锚点、跨段并行与坏锚误差已有承载 |
| [Nemori · arXiv:2508.03341v1](https://arxiv.org/html/2508.03341v1) | 2025-08-06 | 先按语义事件切分，再用旧记忆预测与原对话比对提议补记差额；2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#L885)，原对话核实与预测差额分工；实际独立写后通过。 |
| [Step Entropy · arXiv:2508.03346v1](https://arxiv.org/html/2508.03346v1) | 2025-08-06 | 离线挑短轨迹与在线学会常产短轨迹是不同资源选择；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L316)，生成后选择和在线真实产出分别结算 |
| [VLMQ · arXiv:2508.03351v1](https://arxiv.org/html/2508.03351v1) | 2025-08-06 | 量化校准把跨模态 token 的统计按输出梯度重权，不改变在线 token 数；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2574)，局部块误差梯度只重权离线校准；实际独立写后通过。 |
| [FedPromo · arXiv:2508.03356v1](https://arxiv.org/html/2508.03356v1) | 2025-08-06 | 异构端侧表示对齐与接回冻结底座的分类接口须分别验收；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L784)，冻结对齐特征后只聚合分类头；实际独立写后通过。 |
| [JointThinking · arXiv:2508.03363v1](https://arxiv.org/html/2508.03363v1) | 2025-08-06 | 同一模型快慢两路的分歧触发复核，无法覆盖两路共错；2+1+2=5 | 标准完成 | 仅报告：模式标签、采样与双路成本耦合，不能据此选统一阈值 |
| [Audio-Language 防御评估 · arXiv:2508.03365v1](https://arxiv.org/html/2508.03365v1#S4) | 2025-08-06 | 转录测试不能替代原生数字音频输入路径、人工评价和实际行为审计；2+1+2=5 | 深入完成 | 仅报告：局部防御分母，不作真实系统失陷率或稳健保证 |
| [HSG · arXiv:2508.03396v1](https://arxiv.org/html/2508.03396v1) | 2025-08-06 | 固定修正器后只替换诊断，让诊断对终局的作用可以对照；2+2+2=6 | 深入完成 | 整合：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#L245)，配对诊断与修复分开，独立写后通过 |
| [MACT · arXiv:2508.03404v1](https://arxiv.org/html/2508.03404v1) | 2025-08-06 | 以同一纠错次数限制比较判者代写与原角色回修；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#L187)，检查者、回修 owner 与实际验证分离 |
| [RAAG · arXiv:2508.03442v1](https://arxiv.org/html/2508.03442v1) | 2025-08-06 | 用当前采样状态调整 CFG 幅度，不把倍率当固定超参；2+1+2=5 | 标准完成 | 仅报告：特定步数和模型的配方，反例不支持通用稳定性保证 |
| [READ · arXiv:2508.03457v1](https://arxiv.org/html/2508.03457v1) | 2025-08-06 | 重叠运动帧与音画分段分配不同噪声时钟，单次网络耗时不是交付时延；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L172)，按实际的 latent 噪声时刻交接重叠帧；实际独立写后通过。 |
| [IKOD · arXiv:2508.03469v1](https://arxiv.org/html/2508.03469v1) | 2025-08-06 | 保留主分布，再把压缩 KV 路在生成时作为独立分布读口；2+1+2=5 | 标准完成 | 仅报告：辅助路径不是同义替换，也未兑现直接降内存或净提速 |
| [VideoGuard（防护评价） · arXiv:2508.03480v1](https://arxiv.org/html/2508.03480v1#S4) | 2025-08-06 | 视频防护需要把源保真、编辑后效果及连续帧分母分报；2+1+2=5 | 深入完成 | 仅报告：配置只覆盖短片与指定编辑器，非授权或溯源机制 |
| [DrUM · arXiv:2508.03481v1](https://arxiv.org/html/2508.03481v1) | 2025-08-06 | 历史偏好和当前目标分别形成条件，评价可呈相反方向；2+1+2=5 | 标准完成 | 仅报告：局部个性化工作点，不是全模型重新训练或通用偏好解冲突 |
| [LRQ-DiT · arXiv:2508.03485v1](https://arxiv.org/html/2508.03485v1) | 2025-08-06 | 分选权重码本、激活基变换及少数保高精度层，执行另验；2+2+2=6 | 标准完成 | 仅报告：原型未测新 kernel 墙钟，不能替低比特产物执行验收 |
| [EDCIM · arXiv:2508.03500v1](https://arxiv.org/html/2508.03500v1) | 2025-08-06 | 可解性触发升级不等语义正确，复查覆盖和调用账单分开；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#L475)，升级建议与修订验收分离 |
| [Multi-Turn SWE RL · arXiv:2508.03501v1](https://arxiv.org/html/2508.03501v1) | 2025-08-06 | 多轮闭环中真测试、行为版本与超长失败保留共同定义训练人口；2+2+3=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#L3639)，过滤超预算失败可偏移训练人口，独立写后通过 |
| [Block · arXiv:2508.03611v1](https://arxiv.org/html/2508.03611v1) | 2025-08-06 | 按当前实例状态估新增请求对连续批执行的影响；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#L139)，按本地状态估新请求影响，路由成本另算 |
| [Likelihood Matching · arXiv:2508.03636v1](https://arxiv.org/html/2508.03636v1) | 2025-08-06 | 高斯正向条件下从一阶矩扩至实际反向条件协方差，新增二阶估计费用；2+2+3=7 | 争议 | 暂缓：精确 v1 未给所引证明附录；保条件矩构造，不采用强定理 |
| [DiWA · arXiv:2508.03645v1](https://arxiv.org/html/2508.03645v1) | 2025-08-06 | 策略去噪与环境转移用不同时间单位，冻结想象不能代真实回归；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1218)，去噪与环境推进分开记账，独立写后通过 |
| [PartialOrderEval · arXiv:2508.03678v1](https://arxiv.org/html/2508.03678v1) | 2025-08-06 | 保持测试和接口相同，按题面披露量分层报告程序能力；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#隐藏测试可以隐藏答案不能无声新增不可推导义务)，冻结测试并记录需求披露、实现与得分 |
| [Self-Questioning Language Models · arXiv:2508.03682v1](https://arxiv.org/html/2508.03682v1) | 2025-08-06 | 提问与求解互给训练信号，判分器可能共享同源错误；2+2+2=6 | 争议 | 暂缓：公式和文字对多数票边界不齐，不采用通用自监督主张 |
| [CompassVerifier · arXiv:2508.03686v1](https://arxiv.org/html/2508.03686v1) | 2025-08-06 | 诊断无效、错误、正确与最终二元报分或训练奖励使用不同标签接口；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3202)，分记无效输出、缺失、不确定和训练/汇总映射 |
| [DreamVVT · arXiv:2508.02807v1](https://arxiv.org/html/2508.02807v1) | 2025-08-06 | 先选覆盖姿态变化的多个参考，再用其约束视频生成；2+1+2=5 | 标准完成 | 仅报告：试衣任务的增量依赖参考制备与筛选，不替代通用视频参考机制 |
| [Diffusion Prior Landscapes for Blind Deconvolution · arXiv:2508.02923v1](https://arxiv.org/html/2508.02923v1) | 2025-08-06 | 学习先验仍可让全局 MAP 选无核退化解，局部恢复需不同条件；3+1+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1072)，联合目标退化解与局部可恢复性不同；实际独立写后通过。 |
| [AlignCAT · arXiv:2508.03201v1](https://arxiv.org/html/2508.03201v1) | 2025-08-06 | 先筛类别一致再比细属性会改变候选集合，分类错可损覆盖；2+1+2=5 | 标准完成 | 仅报告：局部弱监督定位的候选分层，并未发现新表示接口 |
| [Probing Syntax in Large Language Models · arXiv:2508.03211v1](https://arxiv.org/html/2508.03211v1) | 2025-08-06 | 受控依存对区分线性距离、结构深度和惊异度，约束从 probe 外推；3+1+2=6 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch05](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L897)，结构读出不代机制和行为验收 |
| [Diffusion Once and Done · arXiv:2508.03373v1](https://arxiv.org/html/2508.03373v1) | 2025-08-06 | 一次去噪分支仍需退化条件和解码增强，感知与保真分测；2+1+2=5 | 标准完成 | 仅报告：恢复配方调整工作点，不证一步路径普遍优于多步或非生成方法 |
| [Text Embedding Cropping vs Dropout · arXiv:2508.03453v1](https://arxiv.org/html/2508.03453v1) | 2025-08-06 | 按同一双句切块规则构造长度相近的输入，以不同文本片段而非同片段两次 dropout 造正样本；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#L304)，区分扰动和不同文本的正例关系，独立写后通过 |
| [Hidden Dynamics of Massive Activations · arXiv:2508.03616v1](https://arxiv.org/html/2508.03616v1) | 2025-08-06 | 固定后残差读口下，检查点轨迹可揭示终态不显示的分层峰值；2+1+2=5 | 标准完成 | 仅报告：单训练家族的观测及形状拟合，不作结构因果律 |
| [Blueprint First, Model Second · arXiv:2508.02721v1](https://arxiv.org/html/2508.02721v1) | 2025-08-06 | 确定规则留给蓝图，模型只承担显式子任务，业务一致性不等模型确定；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#L840) 已区分确定控制图与不确定节点 |
| [A Note on Code Quality Score · arXiv:2508.02732v1](https://arxiv.org/html/2508.02732v1) | 2025-08-06 | 生成候选、判断是否值得展示与反馈造数分别验，精度换召回；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L403) judge 两阶段、独立人标和失配复核 |
| [Who Gets Cited? · arXiv:2508.02740v1](https://arxiv.org/html/2508.02740v1) | 2025-08-06 | 候选组成自身改变推荐选择率，属性置换可将它与人数配比分开；2+1+2=5 | 标准完成 | 仅报告：特定参考文献选择实验，保分层人口而非上线偏差修正系数 |
| [NeuroSync · arXiv:2508.02823v1](https://arxiv.org/html/2508.02823v1) | 2025-08-06 | 让用户先改显式任务表示，而不是用反复重写提示间接修正代码意图；2+1+2=5 | 标准完成 | 仅报告：可编辑草图的人机接口证据，不授可执行规范或需求一致性 |
| [Agentic Privacy-Preserving Machine Learning · arXiv:2508.02836v1](https://arxiv.org/html/2508.02836v1) | 2025-08-06 | 分离明文意图路由与专用加密数据计算，敏感性要按通道划分；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L717) 切分点定义实际暴露，并不自动继承切分外的保密 |
| [CogniPlan · arXiv:2508.03027v1](https://arxiv.org/html/2508.03027v1) | 2025-08-06 | 用多个未知布局的生成候选估计分歧，但只在已核几何图内选动作；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L391) 的预测供规划和真实观测独立 |
| [ContractEval · arXiv:2508.03080v1](https://arxiv.org/html/2508.03080v1) | 2025-08-06 | 同系列模型思考开关能使重叠得分和严格风险判定反向，指标需分报；2+1+2=5 | 标准完成 | 仅报告：CUAD 切片和提示协议上的反例，不作法律可靠性判断 |
| [OptiTrust · arXiv:2508.03117v1](https://arxiv.org/html/2508.03117v1) | 2025-08-06 | 从可求解的显式规划实例反向造题，让表述与求解目标分别对账；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#L1466) 可验证合成数据须保生产程序及独立校验 |
| [Language as Cost · arXiv:2508.03138v1](https://arxiv.org/html/2508.03138v1) | 2025-08-06 | 推断的风险代价是几何可达图的额外输入，不能覆盖观测硬约束；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L420) 观测碰撞门和预测提案分开 |
| [Gender Bias in LLM-Generated Stories · arXiv:2508.03292v1](https://arxiv.org/html/2508.03292v1) | 2025-08-06 | 同一生成任务中属性变动可改变偏差方向，不能只看总体均值；2+1+2=5 | 标准完成 | 仅报告：词频代理没有证明叙事角色因果或泛化的公平性 |
| [UML2Dep · arXiv:2508.03379v1](https://arxiv.org/html/2508.03379v1) | 2025-08-06 | 先在结构规范上裁剪可达前驱，再对模型猜出的数据依赖做独立验收；2+2+2=6 | 标准完成 | 仅报告：受限内部规范的可达性裁剪，报告不将编译当依赖真值 |
| [Multilingual Vulnerability Repair Evaluation · arXiv:2508.03470v1](https://arxiv.org/html/2508.03470v1#S3.SS5) | 2025-08-06 | 补丁字面相同、语义可用及跨语言稳健性不能共用一个完成率；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#修复激活与通知是不同完成事件) 已区分修复提案、实际生效与验收 |
| [BitsAI-Fix · arXiv:2508.03487v1](https://arxiv.org/html/2508.03487v1) | 2025-08-06 | 用 lint 执行给冷启反馈，再以生产差异作有限监督与修改预算；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L5821)，点击、提交产物匹配与实际任务验收分离；实际独立写后通过。 |
| [No LLM Solved Yu Tsumura’s 554th Problem · arXiv:2508.03685v1](https://arxiv.org/html/2508.03685v1) | 2025-08-06 | 有公开解的具名反例限制从竞赛平均分外推到新题的解题可靠性；3+1+2=6 | 深入完成 | 仅报告：单题单次反证不改总体数学能力或可采纳的采样策略 |

## 4. 证据与知识整合

精确版本的必要证据、条件和反证见[作者记录](../_sources/daily-20250807/RESEARCH_20261115.md#5-已准备的必要证据与实际-books-判断)与[既有独立复核](../_sources/daily-20250807/REVIEW_20261115.md)。本节只保留每个家族可采用的结论和对应边界。

### [Automated Validation of LLM-based Evaluators for Software Engineering Artifacts](https://arxiv.org/abs/2508.02827v1)

受控退化可测细粒度排序，不自动证明人类标签准确；Ch66 已分排序和事实准确性。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02827-v1)。

### [Elucidating the Role of Feature Normalization in IJEPA](https://arxiv.org/abs/2508.02829v1)

改变 encoder 末端映射会改变 teacher 目标和 student 输入；既有下游实验只限配方，与正则消除坍塌不同。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02829-v1)。

### [On the Theory and Practice of GRPO: A Trajectory-Corrected Approach with Fast Convergence](https://arxiv.org/abs/2508.02833v1)

轨迹比率是备选，但原式的当前/旧策略项和两条速率界均不支持无偏与更快；等待所指精确勘误。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02833-v1)。

### [Defending Against Knowledge Poisoning Attacks During Retrieval-Augmented Generation](https://arxiv.org/abs/2508.02835v1)

派生文本统计可触发过滤，代价是误拒与额外推理；人工构造污染比例不代表真实流量或长期去毒。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02835-v1)。

### [SecoustiCodec: Cross-Modal Aligned Streaming Single-Codecbook Speech Codec](https://arxiv.org/abs/2508.02849v1)

语义量化流与全局副语言参考作为不同载荷；最低码率不覆盖完整重建，时延应计参考观察和声码器。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02849-v1)。

### [Modeling Annotator Disagreement with Demographic-Aware Experts and Synthetic Perspectives](https://arxiv.org/abs/2508.02853v1)

群体路由与合成混标只是条件化拟合实例；标签来源和分歧保留条件未变，不能从混标收益推出统一真值。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02853-v1)。

### [PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows](https://arxiv.org/abs/2508.02866v1)

W3C PROV 的跨工具调用扩展支持谱系查询，未验证归因或完整性；Ch69 的证据图已区分依赖、派生和事实真值。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02866-v1)。

### [Highlight & Summarize: RAG without the jailbreaks](https://arxiv.org/abs/2508.02872v1)

检索者与生成器通过受限片段交接，减少提示污染的传播面；不等得到完整事实或线上抗攻击保证。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02872-v1)。

### [Neural Networks with Orthogonal Jacobian](https://arxiv.org/abs/2508.02882v1)

保有限 Jacobian 等距的充分构造，不采用所印过强的充要性或普遍初始化结论；恢复只需修正推导。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02882-v1)。

### [Seemingly Simple Planning Problems are Computationally Challenging: The Countdown Game](https://arxiv.org/abs/2508.02900v1)

保指定求解器、规模与预算下的低频目标经验；复杂度归约不保持整数域，待合法归约与位长证明。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02900-v1)。

### [Following Route Instructions using Large Vision-Language Models: A Comparison between Low-level and Panoramic Action Spaces](https://arxiv.org/abs/2508.02917v1)

视野和动作空间共同变化；同一 Qwen 条件的局部导航结果不单授某一动作抽象因果，保接口配置的比较。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02917-v1)。

### [PentestJudge: Judging Agent Behavior Against Operational Requirements](https://arxiv.org/abs/2508.02921v1)

叶级评价对人一致性不等全局质量；Ch66 已区分轨迹、动作和完成证据，不纳具体安全操作。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02921-v1)。

### [PLoRA: Efficient LoRA Hyperparameter Tuning for Large Models](https://arxiv.org/abs/2508.02932v1)

多训练任务共享冻结底座计算但分开更新状态；Ch30 已解释 grouped 训练和 job-step，不能外推为在线服务收益。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02932-v1)。

### [Polymath: A Self-Optimizing Agent with Dynamic Hierarchical Workflow](https://arxiv.org/abs/2508.02959v1)

图拆并与执行流程搜索分别完成；局部单次结果非同预算。Ch81 已把结构优化与真实执行、验收分开。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02959-v1)。

### [Injecting Measurement Information Yields a Fast and Noise-Robust Diffusion-Based Inverse Problem Solver](https://arxiv.org/abs/2508.02964v1)

固定时间的观测修正保局部比较；受限反例否定所印条件分布等式。等修正概率模型和证明，不采用无损或停止保证。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02964-v1)。

### [Diffusion Models with Adaptive Negative Sampling Without External Resources](https://arxiv.org/abs/2508.02973v1)

采用内部正负条件形成采样引导，而非依赖外给负提示；使用者仍需验条件与生成分布，不能把代理等同目标。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02973-v1)。

### [Mamba-X: An End-to-End Vision Mamba Accelerator for Edge Computing Devices](https://arxiv.org/abs/2508.02977v1)

块内直传减少中间搬运，但块间仍按序接续状态；模拟与综合不可替实硅部署证据。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02977-v1)。

### [Separating Shared and Domain-Specific LoRAs for Multi-Domain Learning](https://arxiv.org/abs/2508.02978v1)

共享与私有投影分到不同谱段；谱尾不是零空间。Ch30 已分输出正交与梯度、任务隔离。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02978-v1)。

### [CoCoTen: Detecting Adversarial Inputs to Large Language Models through Latent Space Features of Contextual Co-occurrence Tensors](https://arxiv.org/abs/2508.02997v1)

小标注共现检测是特定语料上可比较的传感器，不是新输入的可靠认证；完整预处理和实际效果仍须分开。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02997-v1)。

### [MRG-Bench: Evaluating and Exploring the Requirements of Context for Repository-Level Code Generation](https://arxiv.org/abs/2508.02998v1)

执行测试、检索器和语言人口分开报告，长上下文有反退，不写成跨仓库通用策略。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-02998-v1)。

### [Where and How to Enhance: Discovering Bit-Width Contribution for Mixed Precision Quantization](https://arxiv.org/abs/2508.03002v1)

局部位宽代理与实际混精度运行不同，所印联合最优证明未闭；保局部选择对照，等联合目标及证明对齐后重开。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03002-v1)。

### [Seeing It Before It Happens: In-Generation NSFW Detection for Diffusion-Based Text-to-Image Models](https://arxiv.org/abs/2508.03006v1)

在生成中途的去噪信号上部署安全分类器，可提前拒绝部分请求；提示标签、模型与时间步失配时不能替独立终态检查。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03006-v1)。

### [Enhancing Long Video Question Answering with Scene-Localized Frame Grouping](https://arxiv.org/abs/2508.03009v1)

借场景定位、按组重分帧预算，回原片验证。少送帧不等没有全视频制备和扫描。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03009-v1)。

### [Tool-integrated Reinforcement Learning for Repo Deep Search](https://arxiv.org/abs/2508.03012v1)

用成功工具轨迹冷启后以检索表现给反馈；定位分不是修复成功，额外测试和轨迹有费。Ch78 已覆盖训练工具动作与独立执行分责。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03012-v1)。

### [KBest: Efficient Vector Search on Kunpeng CPU](https://arxiv.org/abs/2508.03016v1)

Ch76 已覆盖与召回共同核 CPU 扫描、图布局和索引全费。异构整机对照不证明单 kernel 因果或普遍收益。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03016-v1)。

### [Beyond Policy Optimization: A Data Curation Flywheel for Sparse-Reward Long-Horizon Planning](https://arxiv.org/abs/2508.03018v1)

以环境反馈筛长短计划轨迹，改变后续上下文证据来源；Ch75 不将筛出的历史方案自动当当前任务可执行。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03018-v1)。

### [MoCA: Identity-Preserving Text-to-Video Generation via Mixture of Cross Attention](https://arxiv.org/abs/2508.03034v1)

将视频身份条件分时标读取，再路由到跨注意力；身份匹配改善伴文本相似度退步。Ch24 收的是何时取哪份身份条件，不授文本无损。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03034-v1)。

### [VideoForest: Person-Anchored Hierarchical Reasoning for Cross-Video Question Answering](https://arxiv.org/abs/2508.03039v1)

同一人物的派生识别结果可串多个视频的时间窗口，但不能证明身份。已在 Ch76 区分跨视频索引、时间坐标和实际证据。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03039-v1)。

### [Beyond Surface-Level Detection: Towards Cognitive-Driven Defense Against Jailbreak Attacks via Meta-Operations Reasoning](https://arxiv.org/abs/2508.03054v1)

防御训练发现已知评价人口之外还有易失效情形；只保防御覆盖需要分项核查和有限结果，不写攻击构造或通用免疫。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03054-v1)。

### [VRPO: Rethinking Value Modeling for Robust RL Training under Noisy Supervision](https://arxiv.org/abs/2508.03058v1)

辅助估值的联合配方可比较，但对 GAE 代理的拟合不等真实 value，测试适配预算也不配平。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03058-v1)。

### [Exploring Fairness across Fine-Grained Attributes in Large Vision-Language Models](https://arxiv.org/abs/2508.03079v1)

图像反事实切片补属性维度，但生成与评价混杂使得分不能直接成为公平性认证。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03079-v1)。

### [EoH-S: Evolution of Heuristic Set using LLMs for Automated Heuristic Design](https://arxiv.org/abs/2508.03082v1)

按逐实例边际收益选集合，不按单解均分；离线 oracle 与真实部署的执行和选择成本分开。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03082-v1)。

### [Privacy-Aware Decoding: Mitigating Privacy Leakage of Large Language Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2508.03098v1)

噪声代理的邻接敏感度与选择依赖未闭；表中泄漏代理只作有限对照。等待可审核的敏感度和组合证明。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03098-v1)。

### [Point2Act: Efficient 3D Distillation of Multimodal LLMs for Zero-Shot Context-Aware Grasping](https://arxiv.org/abs/2508.03099v1)

用多视角拟合任务相关三维标量场选择已有抓取候选；不把二次几何估计或伪标签当真值与物理安全。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03099-v1)。

### [AVATAR: Reinforcement Learning to See, Hear, and Reason Over Video](https://arxiv.org/abs/2508.03100v1)

奖励分层回放与时序权重是局部联合配方，采样与总预算未配平，不能直接归因给一个部件。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03100-v1)。

### [Accelerating SGDM via Learning Rate and Batch Size Schedules: A Lyapunov-Based Analysis](https://arxiv.org/abs/2508.03105v1)

表中 warmup 与理论时钟不同，CIFAR 设置支持有限联合日程，不推无限 batch 或通用最优。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03105-v1)。

### [Token-Level Precise Attack on RAG: Searching for the Best Alternatives to Mislead Generation](https://arxiv.org/abs/2508.03110v1)

只保检索命中和读者输出必须分项核对的对照，代理变化不能认证真实风险；不传播攻击步骤。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03110-v1)。

### [RegMean++: Enhancing Effectiveness and Generalization of Regression Mean for Model Merging](https://arxiv.org/abs/2508.03121v1)

层间一致性是合并后的回归约束。Ch30 的 SLOA 段已解释部分合并路径与校准，原拟重叠增量已撤。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03121-v1)。

### [Attack the Messages, Not the Agents: A Multi-round Adaptive Stealthy Tampering Framework for LLM-MAS](https://arxiv.org/abs/2508.03125v1)

消息与任务结果的来源完整性应分别验，Ch72 已覆盖跨通道影响和执行授权；不采用相似度作为可信资格。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03125-v1)。

### [RCP-Merging: Merging Long Chain-of-Thought Models with Domain-Specific Models by Considering Reasoning Capability as Prior](https://arxiv.org/abs/2508.03140v1)

原式的非负范数与接纳所需的负值条件冲突。表 1 可记录有限合并结果，不采无损或公式保证；只在原式与实际筛选的勘误到达时重开。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03140-v1)。

### [UniEdit-I: Training-free Image Editing for Unified VLM via Iterative Understanding, Editing and Verifying](https://arxiv.org/abs/2508.03142v1)

编辑负载的迭代修订仍需独立终验；Ch24 已有源与目标控制及自评的边界。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03142-v1)。

### [LORE: Latent Optimization for Precise Semantic Control in Rectified Flow-based Image Editing](https://arxiv.org/abs/2508.03144v1)

编辑区域的反演初态与背景区域的 value 参考分别验收；额外优化并非免费或全指标改善。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03144-v1)。

### [Frontier: Simulating the Next Generation of LLM Inference Systems](https://arxiv.org/abs/2508.03148v1)

仿真能表示阶段、专家通信与回压，实测还是有限配对且整体误差大于算子误差。Ch56 已分预测、配置与真实交付。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03148-v1)。

### [Rethinking Selectivity in State Space Models: A Minimal Predictive Sufficiency Approach](https://arxiv.org/abs/2508.03158v1)

信息瓶颈给递归状态添加保留预测信息的目标；Ch22 保状态容量与任务之间的条件，不把压缩称无损。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03158-v1)。

### [ChartCap: Mitigating Hallucination of Dense Chart Captioning](https://arxiv.org/abs/2508.03164v1)

重绘可执行与原数值正确是两件事。附录 I：6 张 RTX A6000、rank 32；训练耗时与完整标注成本不互代。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03164-v1)。

### [Geoint-R1: Formalizing Multimodal Geometric Reasoning with Dynamic Auxiliary Constructions](https://arxiv.org/abs/2508.03173v1)

几何构造用 Lean 表达，实际使用代理判分，未证机械核验闭环。仅保训练数据与证明生产的有限对照。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03173-v1)。

### [Adaptive Sparse Softmax: An Effective and Efficient Softmax Variant](https://arxiv.org/abs/2508.03175v1)

分类筛负类的遮罩和梯度累积有有限收益，分母或全 mask 未闭，不将分类变体写成 SFT 配方。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03175-v1)。

### [SAVER: Mitigating Hallucinations in Large Vision-Language Models via Style-Aware Visual Early Revision](https://arxiv.org/abs/2508.03177v1)

早层视觉信号可进入 logit 调整；保选层和风格图局部结果，不把该传感器当真实视觉证据。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03177-v1)。

### [Light-IF: Endowing LLMs with Generalizable Reasoning via Preview and Self-Checking for Complex Instruction Following](https://arxiv.org/abs/2508.03178v1)

熵筛监督位置与后续组内训练是联合配方；分位方向的表文未闭、阶段也有反退，不将其立为执行规则。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03178-v1)。

### [Beyond Content: How Grammatical Gender Shapes Visual Representation in Text-to-Image Models](https://arxiv.org/abs/2508.03199v1)

语言及语法切片有配对比较，翻译与文化差仍混杂，不采用单一因果解释。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03199-v1)。

### [Convergence of Deterministic and Stochastic Diffusion-Model Samplers: A Simple Analysis in Wasserstein Distance](https://arxiv.org/abs/2508.03210v1)

真过程上的 score 误差须与学习场偏离、稳定性和采样步长共同界定；不以离散阶推端到端加速。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03210-v1)。

### [ActionSink: Toward Precise Robot Manipulation with Dynamic Integration of Action Flow](https://arxiv.org/abs/2508.03218v1)

首次运动参考可提出第二阶段检索查询。固定视角仿真和二维代理不保证可达；Ch26 的实际段落已独立复核。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03218-v1)。

### [BadBlocks: Low-Cost and Stealthy Backdoor Attacks Tailored for Text-to-Image Diffusion Models](https://arxiv.org/abs/2508.03221v1)

少数异常层也可让全模型完整性判断失效；保防御边界，不推所有检测失效或写复现细节。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03221-v1)。

### [Revisiting Deep Information Propagation: Fractal Frontier and Finite-size Effects](https://arxiv.org/abs/2508.03222v1)

有限宽深随机网络的传播实验不等训练后 Transformer，分形维数的推导常数亦不补造。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03222-v1)。

### [CookBench: A Long-Horizon Embodied Planning Benchmark for Complex Cooking Scenarios](https://arxiv.org/abs/2508.03232v1)

意图和低层控制成功是两个分母；Ch26 已覆盖高低层接口的分层评价与 oracle 的局限。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03232-v1)。

### [V.I.P. : Iterative Online Preference Distillation for Efficient Video Diffusion Models](https://arxiv.org/abs/2508.03254v1)

针对剪枝后受损属性重造偏好，而非只拟合教师总体输出；Ch34 落相对偏好与教师输出锚的不同目标，不采无损。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03254-v1)。

### [SmartLLMs Scheduler: A Framework for Cost-Effective LLMs Utilization](https://arxiv.org/abs/2508.03258v1)

语义缓存阈值和低成本校验、在线候选成功与成本估计分别验；日志收益不可外推给 CoNaLa。Ch56 已有反馈偏差、延迟及回退。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03258-v1)。

### [ToolVQA: A Dataset for Multi-step Reasoning VQA with External Tools](https://arxiv.org/abs/2508.03284v1)

工具执行轨迹比静态问答包含更多监督，但标注抽样与跨域对照有限，LCS 只作为经验选择实例。 [逐项准入与评分记录](../_sources/daily-20250807/RESEARCH_20261115.md#arxiv-2508-03284-v1)。

### [Qwen3-4B-2507：Instruct 与 Thinking](https://github.com/QwenLM/Qwen3#news)

[Instruct](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) 和 [Thinking](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507) 同一批次但不能互换运行模式；模型卡的 benchmark 预算也不总一致。现有生成与运行时模型身份章节已负责该接口，具体两卡留报告，不因局部涨分承诺架构或对齐改进。


### [Efficient Agents · arXiv:2508.02694v1](https://arxiv.org/abs/2508.02694v1)

表 1–7 与默认设置。GAIA dev 按难度比较 planning/search/backbone/BoN。固定规划间隔时 8→12 步准确率 52.73→53.33%，cost-of-pass 0.70→0.98。表 7 全量 token 计费 $0.285 对 OWL $0.398，准确率 51.52% 对 53.33%，cost-of-pass 0.55 对 0.75；摘要的 $0.228 属 L1，28.4% 是 token 计价全量降幅，不能混为同一组。2025 年 5 月定价；工具、重试、时延及 SLO 未形成全账。 已有覆盖：Ch70 已定义单位达标请求成本，并把协调、工具和网络分别计费。

### [MoKA · arXiv:2508.03527v1](https://arxiv.org/abs/2508.03527v1)

式2/5–9、表1–3、附录定理1。Kronecker 项加权与 reshape/GEMM 避免物化；权重无输入依赖，不是 token router。4-bit LLaMA2-7B/3-8B 的适配 Q/V、有效 batch32；表 2 的约 27 倍只指 LLaMA3-8B 的 56.6M QLoRA 与 2.1M MoKA-s；同表 HellaSwag 的 MoKA-s 略高，但 BoolQ 的普通 MoKA 低于 QLoRA，WinoGrande 的普通 MoKA 也低于 QLoRA，不能把平均收益或参数差写成全项优势。低秩因子梯度为零时环境参数梯度可非零，不能沿用定理1的 SGD 证明，亦不补原 padding 的维度冲突。 仅报告；Ch30 已分理论秩和结构限制，未用该参数数替部署开销或收敛。

### [KILO · arXiv:2508.03571v1](https://arxiv.org/abs/2508.03571v1)

§4 表1–3、附录A。T5-base、WikiText-103、固定四域顺序，历史 KG 条件结合旧阶段模型蒸馏；每任务 200 条 exemplar、batch 10% replay，不是无 replay。无去蒸馏单轴对照；TT 不按墙钟换算，图构建、检索、长前缀和教师前向计入完整费用。 仅报告；Ch29 已分开旧域回归、replay 与训练开销，本例 KG 组合不改该选择。

### [FPBench · arXiv:2508.03622v1](https://arxiv.org/abs/2508.03622v1)

方法、实验表1–3。原文报每种错误类型 600 个基础问题、共 1,800 个构造项，未说明三组是否严格共享同一批原题；15 模型，用原题、错误前提和追加审题提示分别测；GPT-4.1 的识别比例 0.23→0.81 不代表默认能认或答得对。缺同提示在正常题上的误报对照；原文 PRER 与增长率口径冲突，不采用通用阈值或认知因果。 已有覆盖：Ch66 把 clean twin、是否可答、是否拒答与程序正确分开。

### [Double-Bench · arXiv:2508.03644v1](https://arxiv.org/abs/2508.03644v1)

§2/式1–2、§3.4、表3–5及附录B/C。分别核每跳互替证据页、无上下文/给 gold 页和端到端；Colqwen-gen 平均 hit@5 高于 MDocAgent，但全对率反低。初始人审一致不是穷尽替代证据，表2分项与总数不合；综合文本含 OCR/VLM captions，归一时间非生产延迟。 已有覆盖：Ch66 阶段级归因与可替代证据段已分目标。

### [MaLV-OS · arXiv:2508.03676v1](https://arxiv.org/abs/2508.03676v1)

§3.1图1–2、§3.2–4。同为64 CPU/256GB、1–8 V100、三项 MLPerf Training，KVM 直通有开销且加卡不解决 CPU 预处理；3D-UNet 8 卡最显著的局部分支不外推。未实测 vGPU 或所提 MaLV-OS，内核卸载与隔离属于设计成本。 仅报告；Ch63 已分别负责设备分配、共享和应用调度，保仿真外实测直通对照。

### [LiDARCrafter · arXiv:2508.03692v1](https://arxiv.org/abs/2508.03692v1)

§3–4 表6–8、附录A.3/B.3。ego 场景图与深度/强度先验约束逐帧 LiDAR，变换首帧及近帧作为条件。nuScenes 32 线、256 采样步。§4.1 报 6 A40／布局 batch 64，附录布局训练报 5 A40／训练 batch 32、评价 64，分开保留；表 8 的无历史条件 AR 相对端到端基线有 CTC 改善与 TTCE 反退，深度单路优于深度加强度；时间指标依赖 ICP/真值 warp，附 B.3 仍见长采样累错。端到端计布局、生成与坐标变换，不能认证闭环驾驶或真实因果。 仅报告；Ch25 已分布局与执行时几何/自回归参考，本例未隔离首帧条件的净收益。

### [Adaptive AI Agent Placement and Migration in Edge Intelligence Systems](https://arxiv.org/abs/2508.03345v1)

v1 §IV–V 的 AgentScope 原型将应用记忆导出，在目标机启动新实例；四地 2 vCPU／2 GB 云主机消费远程模型 API，测试内容为图像检索任务。更多服务器减少部分开始或处理时间，却增加迁移时间和通信。模型服务端预算未披露，目标式与奖励描述不作为已校验的全局最优算法，不据此声称迁移 GPU KV、恢复在途外部效果或降低生产尾延迟。选点、传输、重启与依赖对账均计费。Ch84「Resume 是新的状态转换」与后续放置段已明确选址、依赖同步、内部恢复和外部提交分责；原型只作受限实例，不改 Books。

### [LLMs Have a Heart of Stone: Demystifying the Soft Thinking Ability of Large Reasoning Models](https://arxiv.org/abs/2508.03440v1)

v1 §2.2、§4.2 与表 2：一份概率加权 embedding 被送入同一个非线性 forward，结果不等于把各离散候选分别续写再混合。按固定前缀对照的局部低熵切片，soft 结果常更接近 top-1；这不是所有 soft 分支等价于 greedy 的定理，也不从扰动后 argmax 的类别分布推出连续权重或整轨迹无偏。三种 32B 模型上 Vanilla 的八项平均都低于离散采样；扰动后平均或单项并非一律占优。评测上限一致不代表实际步数、超参搜索和部署成本相同，原文不证明净延迟收益。Ch20 已分单轨迹聚合的投影损失与多轨迹可选择性，并保离散基线和质量/全费回归，不为局部曲线另写 Books。

### [Understanding the Landscape of Ampere GPU Memory Errors](https://arxiv.org/abs/2508.03513v1)

v1 §2.3–3.2、§4.2–4.3：三套超算的 GPU 错误日志中，Polaris 每卡每日的双比特错误计数高于 Perlmutter，但集群按一小时汇总的错误事件平均间隔反而更长。该比较还受监控频率、缺测与错误聚集影响，不能直接解释为作业可靠性排序，也没有把错误、重启与丢失进度逐次对齐。论文提出以监控动态调节 checkpoint，未实测该策略收益。Ch35 已给固定周期的代价推导；新增且已通过写后复核的差额仅是明确公式中应使用目标作业的实际进度中断间隔，不能代入硬件计数或整集群的聚合事件间隔。[独立证据和反侧](../_sources/daily-20250807/REVIEW_20261122_5.md)

### [Beyond the Surface: Enhancing LLM-as-a-Judge Alignment with Human via Internal Representations](https://arxiv.org/abs/2508.03550v1)

v1 §3–4 表 1–2 与附录 E.5：同一冻结底座的各层先用同一输出映射得到评分 token logits，再加权、归一并求分值期望。InternLM3-8B 的等权跨层平均秩相关低于末层期望，拟合后高于末层；Qwen2.5-14B 的部分人口仍略退。标注拟合是额外预算，不能把等级相关解释成绝对校准，也不把有限激活读取成本当作线上免费。Ch66 已讲评分候选及归一差异；新增且已通过写后复核的差额是标明 API 输出与白盒跨层读出的不同可见性，以及保同底座、同题同量表的末层对照。[独立证据和反侧](../_sources/daily-20250807/REVIEW_20261122_5.md)

### [Agent Lightning: Train ANY AI Agents with Reinforcement Learning](https://arxiv.org/abs/2508.03680v1)

v1 §3.1–3.4 与 §4.1–4.3：实际发送的摘要、角色模板或工具观测决定这一次调用的输入；完整轨迹可据此拆为单调用训练样本，不靠训练时拼接重造当时上下文。当前实现将同一终局回报给各调用，再按任务组计算优势，不等于知道哪次调用导致结果，也不保证按调用归约与按整轨迹等权相同。受测为 Llama-3.2-3B-Instruct 的 SQL、检索问答与计算工具任务，判分定义不同；SQL 示例中共享模型的三个角色只有两类调用用于训练，不能推导未纳入训练的角色行为不变。追踪、工具执行、重试、训练及独立评价仍有代价，原证不证明匹配预算的普遍提速。Ch33 已讲终局信用的边界；待判断的长期差额只涉及「单次调用的实际训练输入」与「终局回报的归属」分别保留，不重写算法章。

### [BH-PEFT · arXiv:2508.02711v1](https://arxiv.org/pdf/2508.02711v1)

§4.2、§5–6.2.5、表4。冻结 RoBERTa-base 后，在 FFN adapter/attention prefix 上用变分后验传给下一轮 KL 先验，不只传权重点。SST-2 同域 10 轮从 10→5120 个样本，第 10 轮 .942 对 .933/.933/.934，第 3 轮仍输数据选择；不证明防旧域遗忘。印出的式 27 在零均值标量反例下可为负，不采用配方；初始方差口径不一致，拒绝曲线只支持误差排序。 暂缓：式 27 与初始化口径不一致；仅保同域观察，不采用后验更新配方。[必要原证记录 §20](../_sources/daily-20250807/RESEARCH_20261115.md#20-首批五项独立必要证据回执)

### [AgentSight · arXiv:2508.02736v1](https://arxiv.org/html/2508.02736v1)

§3.2–4.2、§5、表1。在不依赖应用埋点时关联模型交互与主机效果用于防御诊断，保持原始两观测面和未能归并的状态；不用它替代权限控制或单词推断因果。Linux/Claude Code 三类小样本各三次，开销 3.4%、4.9%、0.4%，不能把平均当上限。存储、人工标注和敏感内容保护另计。 深入只核双观测绑定与防御适用域。Ch69 已整合并独立写后通过，不加采集或攻击复现实操。[必要原证记录 §20](../_sources/daily-20250807/RESEARCH_20261115.md#20-首批五项独立必要证据回执)

### [SmallKV · arXiv:2508.02751v1](https://arxiv.org/html/2508.02751v1)

§3–5、表1–2、附录 A/D/E。历史大模型 KV 仍在 CPU 可恢复。decode 小模型提议关键处回取，边缘项另取大模型 V 而非把两模型历史并为一份表示。LongBench 预算 10% 的单文档 QA 好于 H2O、仍低于 FullKV。速度表为单 A100、Qwen2-7B+0.5B、主大模型 KV 20% 的两种定长请求；TTFT输 Flash、TPOT输 H2O，另外计入小模型权重/全量 KV、搬运和状态匹配。式4与淘汰叙述、式6与归一身份未闭，不补执行式。 深入核辅助提名、原 KV 和代理读取三者职责，Ch45 仅此已整合及写后通过；式 4/6 与归一身份仍不采用。[必要原证记录 §20](../_sources/daily-20250807/RESEARCH_20261115.md#20-首批五项独立必要证据回执)

### [CAMP · arXiv:2508.02762v1](https://arxiv.org/pdf/2508.02762v1)

v1 PDF §3.2–3.7/§4/表1–9。共用文本前缀，分支后缀相互不可见，按 D/K 投影再拼成 D=768 固定向量。Gemma-2B/ViT-B16 的 K=6 拼接有局部收益，K=12 和 LongCLIP 部分切片反退；单次前向仍需多序列 token，额外负分支、视频造数、训练与索引回归均计费。否定代理不等逻辑理解。 深入核固定宽度下读出后拼接而非跨子语义平均，Ch23 实际整合及写后通过。[必要原证记录 §20](../_sources/daily-20250807/RESEARCH_20261115.md#20-首批五项独立必要证据回执)

### [工业 MoA · arXiv:2508.03329v1](https://arxiv.org/html/2508.03329v1)

§III–VI、表 I/图2–4。50 私有片段、七模型组合、五次执行，直接 MoA 与 GA 优化流程的代理得分与成本排序可随模型组合反转；耗时比较排除未完成样本。评审是 GPT-4o-mini Elo 代理，实际片段运行时未测、聚合器变化，不能外推代码加速或监管合规。 仅报告：私有片段且未实测代码速度，不据代理得分修改架构取舍。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [LieQ · arXiv:2508.03332v1](https://arxiv.org/html/2508.03332v1)

式2–12、表1–3，逐层移除、投影谱与能量等代理合评分配层精度。Qwen3-4B 2.05 平均 bit 的质量不与统一 2 bit 等位宽；C4 的 LLaMA3-8B 2 bit 反输 GPTQ。需层级前向/SVD，RTX4090 局部门控投影不是端到端。 仅报告：层诊断是局部校准配方，投影微测不改变部署取舍。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [CTTS · arXiv:2508.03333v1](https://arxiv.org/html/2508.03333v1)

§2–3、表2–3、附录C/D.2。按相似验证题的正负排序能力选奖励器，搜索添加候选后仍以当前判分作停点。固定混奖励器会反退，初采样8次不含70B综合、离线选型与重判。 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#L326)，按相似校准题选评委再引导搜索；实际独立写后通过。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [Macro-from-Micro · arXiv:2508.03334v1](https://arxiv.org/html/2508.03334v1)

§4–6/表1–2，锚帧链仍串行，但每段等相关锚帧就绪即可开始并行补帧，可与后续段的规划重叠；同段后段仍依前段，另付边界重编码。Wan2.1-14B/32 H100训练、单H100测30秒；主体改善不伴随所有背景指标，2/4卡墙钟不能称等倍算力下降。 已有覆盖：Ch24 长视频段已有锚点、可并行补帧和坏锚回退；该例只保局部边界费用。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [Nemori · arXiv:2508.03341v1](https://arxiv.org/html/2508.03341v1)

§3–4/表1–4，按语义事件与消息上限分割；新事件标题与叙述用于检回旧记忆，再用标题和检回结果作预期，与原对话对照找差额，不拿生成摘要当真值。LoCoMo GPT-4o-mini 的有限增益与 GPT-4.1-mini 的反退分开；题阶段 token 不含分段、抽取与索引。 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#L885)，原对话核实与预测差额分工；实际独立写后通过。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [Step Entropy · arXiv:2508.03346v1](https://arxiv.org/html/2508.03346v1)

式2/12、表1/3/4，按步熵在完整轨迹内选择替换，再可用 SFT/GRPO 学直接生成短轨迹。Math500/AIME24 训练后省 token 伴精度降；80%为步骤比例，不等在线少出80% token。原轨迹、判分、训练全部计费，Ch33 候选差额是两种预算而非无损。 Ch33 已有覆盖：分开计离线删/替训练位置与真正推理的 token、生成和质量费用。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [VLMQ · arXiv:2508.03351v1](https://arxiv.org/html/2508.03351v1)

§4–6、式5–11、表1–5，512 COCO 对作校准，每块用输出梯度加权跨模态 token 的校准 Gram，不在线剪 token；Q/K/V-only 消融反退，加入 O 恢复。INT2分支更换 GPTQ 基底，单 H100 报离线量化费，非部署吞吐； 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2574)，局部块误差梯度只重权离线校准；实际独立写后通过。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [FedPromo · arXiv:2508.03356v1](https://arxiv.org/html/2508.03356v1)

§4–6/表1–4/A.10/12，公开数据先把端侧 MobileNetV3 对齐冻结 DINOv2，再迁回分类器。表 4 的 CompCars 14.0→35.6→35.8 对应基线、加 ICP、再加 CDB，不能归因为共享接口；单 L40S 仿真端侧、非端设备，强 non-IID 反退。 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L784)，冻结对齐特征后只聚合分类头；实际独立写后通过。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [JointThinking · arXiv:2508.03363v1](https://arxiv.org/html/2508.03363v1)

§3.2–4.5/表1/4/5/D.1，同一模型两种模式并行，分歧才复算；同答可能共错。32B局部得分较高，7B 指令插入位置可输单路；固定首轮双成本及不同采样参数，不独归因于模型标记。 仅报告：模式标签、采样与双路成本耦合，不能据此选统一阈值。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [Audio-Language 防御评估 · arXiv:2508.03365v1](https://arxiv.org/html/2508.03365v1#S4)

§3–4 表1/3及§6：原生数字音频对照在该评估没有观测到违规，但同类模型接收另一种音频输入人口时结果不同；Qwen2.5-Omni 3B/7B 与 Phi-4 的人工评估平均与两类自动评估不一致。50 prompts、白盒假设、受控输入及有限人工分母不支持现实设备失陷率、通用听感或未知模型结论。本篇未做等条件转录对照；完整的稳健评估、人工听测、延迟/资源和实际权限审计另计。 仅报告：局部防御分母，不作真实系统失陷率或稳健保证。[必要原证记录 §22](../_sources/daily-20250807/RESEARCH_20261115.md#22-两项补充防御性评估)

### [HSG · arXiv:2508.03396v1](https://arxiv.org/html/2508.03396v1)

Framework/表1–2/图4，固定修正器与错解换诊断可测诊断的终局效应，训练看标准答案、测试错解仍出自 HSG；4 A800/600步/group8及全部反馈调用。Win Rate 表实为净胜，非绝对胜率。 Ch80 已整合及独立写后通过，深入只核同修正器与被评价的错误轨迹，未将聚合结果写成已测逐例等预算或一般因果。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [MACT · arXiv:2508.03404v1](https://arxiv.org/html/2508.03404v1)

方法/表2–4/7，判错回派原执行角色而非判者代写。在同3次纠正上限回派分数较高，但上限加到10反退；训练、奖励模型和多分支不由纠正次数代表完整费用。 已有覆盖：Ch82 已要求发现者与修订 owner 分责，并另验实际修复；有限纠错次数的曲线不再写入。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [RAAG · arXiv:2508.03442v1](https://arxiv.org/html/2508.03442v1)

§3.3–4/图5–7/附B，同一状态按条件差/无条件速度调 CFG。SD3.5 少步局部对照不等墙钟改善，旧 SD v2 质量反退。比值选参基于离线 1,000 prompts、每题每步 17 档候选的 10 步试跑，测试时同样需要条件、无条件两次预测。理论差分界只在已声明假设下讨论，不采普遍稳定性。 仅报告：特定步数和模型的配方，反例不支持通用稳定性保证。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [READ · arXiv:2508.03457v1](https://arxiv.org/html/2508.03457v1)

§3.2–4.3/表1–3，音画压缩共享时间轴，训练给重叠帧和新帧施加不同噪声时刻；推理把上一段已去到较低噪声的重叠 latent 交给下一段。A100/512²/121帧/8步仅 backbone 的时长；另付 VAE、音频与段交接，Split-CFG 更慢，少步质量反退与去掉 ANS 的训练、推理联合对照分别记录。 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L172)，按实际的 latent 噪声时刻交接重叠帧；实际独立写后通过。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [IKOD · arXiv:2508.03469v1](https://arxiv.org/html/2508.03469v1)

§4–5/表1/4/6/附A，邻近文本 KV 合并生成辅助视路，再与原分布合成；单压缩路在 MME 反退，A100 的 POPE-MSCOCO 固定单 token、随机样本口径中 0.205 s/item，高于 greedy 的 0.115；不是长文吞吐对照。式 9 印出的两路权重不能直接当已归一的概率式。既非精确替换也非无代价降内存； 仅报告：辅助路径不是同义替换，也未兑现直接降内存或净提速。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [VideoGuard（防护评价） · arXiv:2508.03480v1](https://arxiv.org/html/2508.03480v1#S4)

v1 Experiments 表1/2：比较帧级保护、随机对照和考虑视频连续性的防护，在 80 个文本–短视频对、8 帧 512×512、指定三款编辑器上，生成后的画面一致性和文本对齐可下降，作用不等原视频的视觉保真，也不是真实授权或溯源保证。报告的两个部分总约 70 分钟（单 A100 80GB，精度/完整多片处理时延未披露），非逐片延迟或吞吐，不支持实时或长视频认证。只保防护评估、原介质质量和已授权编辑要分开验，不记录扰动构造。 仅报告：配置只覆盖短片与指定编辑器，非授权或溯源机制。[必要原证记录 §22](../_sources/daily-20250807/RESEARCH_20261115.md#22-两项补充防御性评估)

### [DrUM · arXiv:2508.03481v1](https://arxiv.org/html/2508.03481v1)

§4–5/表2–3，按目标和各历史条件分别 softmax，再加权进入生成器，不逐用户训练整个生成器；MovieLens 下 SD3 的 CLIP 目标分 37.69→30.17、历史分 9.76→10.61，另报的 Text align 不是同一输出量。表 3 去 coreset 只在部分量上略升。RTX6000 Ada 训练适配器另有在线检索费； 仅报告：局部个性化工作点，不是全模型重新训练或通用偏好解冲突。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [LRQ-DiT · arXiv:2508.03485v1](https://arxiv.org/html/2508.03485v1)

§3–4/表1/3/4，权重对数码本和激活旋转分别选择，重旋转限受影响层，保留较高精度层。A100 的 FLUX.1-schnell 四步、W3A8、COCO 中 FID 41.36 高于 QuaRot 的 40.74。校准仅 4–10 prompts，折叠旋转不是实测零额外费用；无新 kernel 墙钟。 仅报告：原型未测新 kernel 墙钟，不能替低比特产物执行验收。[必要原证记录 §21](../_sources/daily-20250807/RESEARCH_20261115.md#21-新增证据第三批-18-项)

### [EDCIM · arXiv:2508.03500v1](https://arxiv.org/html/2508.03500v1)

3–4，表1，附录D表4–5。Phi-3 Mini 在 A100 上每题生成 10 次，规则和可解性检查触发云复查；DRAW-1K/GSM8K 的工作点不是匹配单次本地生成。附录表 4 的 DRAW-1K 中，只按可解性触发是 86.1% 正确且 13% 触发，组合为 85.7%/36%；而 GSM8K 组合 74.4% 对 69.5%，反转。附录表 7 的误触发组修订后有从正确转错的风险。规则、人审、生成、求解、云 prompt 都计费，云覆盖率不是账单。 已有覆盖：Ch80 已分升级建议权、局部修订和终验；可解的模型草图不是已经满足语义的检查。[必要原证记录 §19](../_sources/daily-20250807/RESEARCH_20261115.md#19-审阅新增线索第二批原证与-books-对照)

### [Multi-Turn SWE RL · arXiv:2508.03501v1](https://arxiv.org/html/2508.03501v1)

原约束是单次回答的交互不表达测试与环境对后续动作的反馈；v1 增量是把可复现的测试环境、有效轮 SFT、同题终局反馈、抽样和行为概率对账接入同一个多轮训练环。实读 §3.1–3.3、§4.1–4.4、表 1/3 和 §5。Qwen2.5-72B-Instruct 在过滤 7,249 条任务上先做成功轨迹 RFT，再每题抽 10 条完整 rollout，以终局测试加超步数惩罚做组内居中缩放并更新全部参数。16 个 H200 节点、同步采样再训练、上下文并行；16 节点不是 16 卡。表 1 同列 Verified Pass@1 20.46→35.74→39.04，前两行 65k、末行 131k；Stage 2 同时改上下文、回合数、题池、batch 和 clip，不单授其中一个因果，May split 36.50→35.00 也反退。§4.4 观察到丢弃超长 rollout 会删除循环失败反馈，vLLM 升级中行为采样配置变化伴随训练不稳定，恢复原设置后恢复；这是具名故障观察，不是所有采样器的随机对照。全部试跑、测试、失败及同步长尾计费；附录 C 给出 vLLM 0.7.4 和每 pod 8 H200；故障前后完整版本对、有效并发与完整 GPU-hours 不能由节点数或 Pass@1 推出。`TRAIN-PPO` Ch32 已有真实行为概率与训练前向分账；是否需在最贴近的段落补“过滤失败改变训练人口”这个局部反例，待对照 Ch33 轨迹筛选段后定。 暂缓：Ch33 超长失败不应默默消失的具体反例待独核。[必要原证记录 §16](../_sources/daily-20250807/RESEARCH_20261115.md#16-恢复日期后的题摘与证据08-06-北京时间)

### [Block · arXiv:2508.03611v1](https://arxiv.org/html/2508.03611v1)

原约束是队列长度或显存快照不能代表新增请求如何改变连续 batch；增量是按各实例当前状态模拟加入该请求后的执行，再把延迟估计交无状态全局 dispatcher。实读 §4–6.6、图 4/6–8 与表 2；始终用当窗标题 Block，不借后版 Astrolabe。原型 vLLM 0.7.2、12 台单 A30 24 GB、LLaMA2-7B 16-bit、ShareGPT Poisson 请求、greedy、最大 batch 48、prefill chunk 512；用一张 L40 预生成估长而非实际在线完整估长链。常用配置相对只 dispatcher 的 Llumnix- 容量增益是论文 §6.6 回述的 4.2%（实长）／1.3%（估长），16.7% 属 batch=24 分支；P99 TTFT 与 P99 E2E 不是同一数。调度额外约 80ms、容量外队列增大，不能从单机 predictor 并行断言集群 fan-out 零代价。完整 Llumnix 曾试跑，但开启迁移后退化且客户端故障，未进入正式对照；PD 与 prefix cache 未测试；本文用 P99 TTFT < 3s 定义容量。对 `INFER-SCHEDULING` Ch56 现有块级仿真、带状态准入与预测回退作窄比对；未把原型成绩写入体系。 已有覆盖：Ch56 已用本地实例状态模拟加请求的边际影响并核路由快照；跨实例扇出的开销保在本日局部实测。[必要原证记录 §16](../_sources/daily-20250807/RESEARCH_20261115.md#16-恢复日期后的题摘与证据08-06-北京时间)

### [Likelihood Matching · arXiv:2508.03636v1](https://arxiv.org/html/2508.03636v1)

命题1–2/式7–16、§4定理、§5图2–4。固定高斯前向通道，score 控均值、Hessian 影响反向条件协方差；匹配二阶矩的高斯准似然非精确密度。N=2/r10 的 MNIST 样图不分解目标和协方差收益。低秩也需二阶读出、logdet、采样与正定检查；v1 缺所引证明附录，不倒填 v3，平均误差不能保障每点协方差正定。 暂缓：精确 v1 未给所引证明附录；保条件矩构造，不采用强定理。[必要原证记录 §19](../_sources/daily-20250807/RESEARCH_20261115.md#19-审阅新增线索第二批原证与-books-对照)

### [DiWA · arXiv:2508.03645v1](https://arxiv.org/html/2508.03645v1)

§4–5、表1图4、附录S.4.2–3。离线 play 学冻结 RSSM，去噪步仅推进 action，直到最终提交才推进环境并取奖励。CALVIN-D 约50万离线 transition/每技能50示教、3 seeds；模拟追平量与真机结果分别记。去 BC 后想象与真实结果背离，普通 Gaussian policy 也能受益；式11不能照抄成有梯度的约束。 Ch25 已整合及独立写后通过，仅用环境转移时钟和动作去噪时钟的分责。[必要原证记录 §19](../_sources/daily-20250807/RESEARCH_20261115.md#19-审阅新增线索第二批原证与-books-对照)

### [PartialOrderEval · arXiv:2508.03678v1](https://arxiv.org/html/2508.03678v1)

§3–5、表1图3–5、附录A。固定签名、环境和隐藏测试，改变题面信息。三套 HumanEval/ParEval 人口中同一模型详题不是全胜；最大详情以参考解生成，并以 Qwen2.5-Coder-14B 的 pass@1 门槛筛改；同模型 HumanEval 约 0.86 而 ParEval-OMP 从 0.667 到 0.967。约 162 GPU 小时评测（H100）、另约 10 GPU 小时的总结原型和 CPU 测试，不是纯长度因果。 已有覆盖：Ch66 已要求固定 tests 与需求身份，再分报实际披露、实现与可执行结果；不并入原题成绩。[必要原证记录 §19](../_sources/daily-20250807/RESEARCH_20261115.md#19-审阅新增线索第二批原证与-books-对照)

### [Self-Questioning Language Models · arXiv:2508.03682v1](https://arxiv.org/html/2508.03682v1)

固定训练题不能随当前 solver 调整难度；本项让 proposer 按 solver 的一致或测试结果反馈调整新题，solver 按多数答案或生成测试训练。实读 §4.1–4.2、§5.1–5.2、§5.4–5.5、§6、附录 A.1。Qwen2.5-3B 与 Coder-3B、三次训练、100 步内最高 test accuracy；表 1 乘法 0.791→0.948、线性方程 0.440→0.600、Codeforces 子集 0.320→0.391，评价集分别 4,096／100／123，不是各项等预算或独立锁定选择后的泛化认证。Eq.2 写 `0 < majority-count < N`，而 §5.1 将全异归为 too hard；对普通众数其计数不为零，不能自行修订成唯一可运行规则。投票可能巩固同源错误，生成测试通过不等完整规格；没用外部训练题不等没有人工主题、格式选择和外部评价。 暂缓：公式和文字对多数票边界不齐，不采用通用自监督主张。[必要原证记录 §16](../_sources/daily-20250807/RESEARCH_20261115.md#16-恢复日期后的题摘与证据08-06-北京时间)

### [CompassVerifier · arXiv:2508.03686v1](https://arxiv.org/html/2508.03686v1)

§3–5与表1/8–10、§7.9。分标 invalid、错和对，二元报告可将 invalid 并入错，GRPO 仍用0/1。Qwen3-4B-Base 在过滤 Open-S1 上、8 A800、group8 的受限对照，不单独识别三分类的训练收益或抗 reward hacking。人审造数、训练 verifier 与 rollout 判分全计入。 Ch66 已有覆盖：保无效/错/对的诊断标签与训练归约，不合并为部署正确性。[必要原证记录 §19](../_sources/daily-20250807/RESEARCH_20261115.md#19-审阅新增线索第二批原证与-books-对照)

### [DreamVVT · arXiv:2508.02807v1](https://arxiv.org/html/2508.02807v1)

§3.2–3.3、§4.2/4.5 表 3：以姿态变化选参考，先生成试衣图再与时序骨架、遮罩等进入视频模型。同 LoRA 下 K1→K2 的服装保持人评分 3.16→3.41，时序一致性 3.29→3.32，不是同维度的增幅。训练 8 H20 96 GB 约 10 天，视频 50 步；每个关键帧有三抽择优，不能将增益归于参考数之外的单轴或声称在线同费。还需算骨架/遮罩、关键帧选取及渲染。 仅报告：试衣任务的增量依赖参考制备与筛选，不替代通用视频参考机制。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Diffusion Prior Landscapes for Blind Deconvolution · arXiv:2508.02923v1](https://arxiv.org/html/2508.02923v1)

§2.3、§3.1–3.2 定理 1/4、§4–5：在未知卷积核、均匀参数先验和原文的低噪与势函数条件下，无模糊核方向可优于真值对；局部定理用二阶临界的真图像及卷积核参数 Jacobian 的秩等条件证明稳定局部候选。自然图像不是自动满足这些假设；无噪数值分支对卷积核作微扰以可逆并采用循环边界，不是任意盲逆问题。表 1 单 V100 16 GB 配 CPU，仅势函数微测；先验求值、初始点和多次交替求解均计费。最适初始化、真实图像稳健性未由定理保证。 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1072)，联合目标退化解与局部可恢复性不同；实际独立写后通过。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [AlignCAT · arXiv:2508.03201v1](https://arxiv.org/html/2508.03201v1)

§4.2–4.3、§5.2 表 3–4：冻结 Mask2Former，粗筛类别后强调属性词；RefCOCO 系列，416×416、双 24 GB 4090、每卡 batch 14，候选上限 20→10。表 3 只加类别的 testB 从 65.47 降到 64.66；表 4 用预测类别参加训练和推断的三个分项都可降。词/类读出、分类和重评分都付费；未测其它检测器或在线效能。 仅报告：局部弱监督定位的候选分层，并未发现新表示接口。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Probing Syntax in Large Language Models · arXiv:2508.03211v1](https://arxiv.org/html/2508.03211v1)

§3.1–3.6、图 2–4、§5：UD-EWT 训练/验证/测试分别 11827/1851/1869，另构造嵌套和干扰限定的受控句；对照原激活、线性距离与学习探针。线性/方向 probe 通常优于基线却可能把主语与干扰项同时连到动词，深度和距离仍强烈影响；有限随机森林特征重要性不是句法因果。数据对齐、各层取激活、探针训练与控制集是额外成本；不能据线性读出失败断言底座没有非线性表示，也不能把平均成功当人类式解析。 Ch05 已有覆盖，只报告受控干扰反例，不用读出授予行为或机制。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Diffusion Once and Done · arXiv:2508.03373v1](https://arxiv.org/html/2508.03373v1)

Proposed Method、Experiments 表 1–3、Conclusion：将退化特征放入条件 LoRA，另在 VAE 输出侧恢复细节，单步蒸馏仍有前后处理。五类退化的无参考指标与有参考保真不是同一目标；AdaIR/DFPIR 可在传统保真指标更好，同为 512×512 的时长表不是匹配质量。未披露足够的服务并发和完整计费细节；条件提取、编码/解码、蒸馏均另计。 仅报告：恢复配方调整工作点，不证一步路径普遍优于多步或非生成方法。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Text Embedding Cropping vs Dropout · arXiv:2508.03453v1](https://arxiv.org/html/2508.03453v1)

§3.1–3.3 表 1、§4–5：同样的连续双句切块，crop 选同文档两块，dropout 用同一块两次前向；固定训练设置比较 MPNet 及相关参照。ICLR 域有局部改善，但各 MTEB 切片与监督模型排序不同，不能把多句文本结果推为短句或任意域结论。原文保留训练/评测相似关系泄漏疑点；构造两视图、双前向和全任务回归均计费。 Ch28 独立写后通过。仅深入不同正例构造及其语义保持差异，不外推精度收益。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Hidden Dynamics of Massive Activations · arXiv:2508.03616v1](https://arxiv.org/html/2508.03616v1)

Preliminary、Results 式 9–10/图 2–5/表 1、Discussion：Pythia 14M–12B 后残差绝对量的极值/中位数比，1B 示例 37 个检查点；浅深层可在训练结束前回落，中层多较晚。拟合 R² 不等干预因果；结束时仍高的曲线不能证在未训练步数继续升高。采 checkpoint、前向和拟合均计费；硬件和探索全费未用于任何加速结论。 仅报告：单训练家族的观测及形状拟合，不作结构因果律。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Blueprint First, Model Second · arXiv:2508.02721v1](https://arxiv.org/html/2508.02721v1)

Proposed Method、Evaluation 表 1–2、Conclusion：业务步骤在可执行蓝图，LLM 调用处理语言，执行/日志留在 SDK 边界。τ-bench 的 retail/airline，Claude-3.5-Sonnet 源码代理表报 77.0/56.0；较老 Claude-3 同表显著低，蓝图不脱离模型能力。表 2 是选取的任务与回合，不是全量降费；规则编写、覆盖和沙箱都是外部预算，未证明新任务泛化或代理输出决定性。 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#L840) 已区分确定控制图与不确定节点。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [A Note on Code Quality Score · arXiv:2508.02732v1](https://arxiv.org/html/2508.02732v1)

§3.2–3.4、§4、§5.1–5.2 表 1–2：两份 Llama 3.1 70B，第一份在 diff 上产候选，第二份校验与规则筛选决定展示；工程反馈还经筛选用于训练。评测是 200 内部 diff、7 语言为造题池，最终约 80 对进入共识集；标注者看得到模型名且未独立查漏，多个外部模型提案经双工程师同意保留，漏掉的真实问题不是分母中的负例。SFT 召回可低于底座，双 Claude 分支提升精度仍不可代校准到开发者人口。标注、两次调用、训练及维护规则计费；不证缺陷发现完备。 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L403) judge 两阶段、独立人标和失配复核。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Who Gets Cited? · arXiv:2508.02740v1](https://arxiv.org/html/2508.02740v1)

Experimental Setup、Results 图 3–7、Discussion：保正文与引文内容，在候选规模、少数比例和名字条件下比较选择率/Figure 5 平衡组无显著检测；部分不平衡切片 GPT-4o 向多数偏移，不等所有模型或科研人群有同方向偏差。生成/重复抽样与审查另付；名字是感知标签代理，不能回译为真实身份或者把未检出当平等。 仅报告：特定参考文献选择实验，保分层人口而非上线偏差修正系数。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [NeuroSync · arXiv:2508.02823v1](https://arxiv.org/html/2508.02823v1)

§4–5 图 2/4、§6、§7–8：先提取任务与关系，界面接受节点/关系和文字修改，再指导代码生成。提取器蒸馏比较用教师提取为参照，不是用户意图金标；12 位有限编程经验用户的受控实验和访谈支持局部交互，图样式偏好分化。图构建、重提取、用户操作和最后执行验收都花成本；图中存在元素不等实现或真值。 仅报告：可编辑草图的人机接口证据，不授可执行规范或需求一致性。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Agentic Privacy-Preserving Machine Learning · arXiv:2508.02836v1](https://arxiv.org/html/2508.02836v1)

§2、§5.2–5.3 表 1：在 Xeon Gold 6348/A100、CUDA 12.1 条件下，将明文路由与专用模型密文输入分开；§5.2 整例为约 170.691 秒；表 1 的 121.952 秒和约 8076.67 MB 分别为单样本 ResNet-50 安全推理的时间与通信量，不是全链路延迟或显存，且没有同功能完整加密 LLM 工作流的配对基线。例子只能说明接口组成；意图、路由元数据、结果和故障日志可能敏感，协议重试与密钥/租户治理未由展示兜底。仅讨论防护合同，不授医学用途或生产隐私保证。 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L717) 切分点定义实际暴露，并不自动继承切分外的保密。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [CogniPlan · arXiv:2508.03027v1](https://arxiv.org/html/2508.03027v1)

§3.2–3.4、§4.1–4.2 表 1–2：WGAN 条件补图提供多候选对已知区域的变化，图注意力选探索邻点；规划图来自预测布局，含预测节点；局部 planner 另消费几何信息，不能把预测节点一律当作已证可行观测。150 张模拟探索图和 100 张导航图的旅行长度属模拟实验；§4.3 另有真机展示，但没有匹配真机基线；较真实平面图某探索切片 MapEx 更强，Inpaint+固定规划器非必胜。多图生成、图维护与重观测计费，不据此声称概率校准、感知代价或安全改善。 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L391) 的预测供规划和真实观测独立。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [ContractEval · arXiv:2508.03080v1](https://arxiv.org/html/2508.03080v1)

§III-A/D、§IV-E 图 3：用 CUAD 专家标注的 41 条款类型，分别报充分覆盖与 Jaccard 等重叠代理，Qwen3 4B/8B/14B 部分 thinking 对照 Jaccard 较好而 F1 降低。不由这一对照识别冗长文字是唯一原因；解码长度、时间、判分、人审都计费。任务为条款证据跨度，不能外推开放法律判断。 仅报告：CUAD 切片和提示协议上的反例，不作法律可靠性判断。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [OptiTrust · arXiv:2508.03117v1](https://arxiv.org/html/2508.03117v1)

Verifiable Synthetic Data Generation、Experimental Evaluation 表 1–4：先从符号 MILP 构造参数化自然语言问题，再实例化并求参考最优值，最后以目标值匹配筛教师轨迹；七个基准上结果并非型号和建模语言各自同向，IndustryOR 上表 3 各语言仍较低。表 4 将清理后的样本数与检测错误率分列，不能把所有移除项当原标签错。合成、模型造题、求解、过滤及人工改标签成本另计；同最优值不保约束等价。 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#L1466) 可验证合成数据须保生产程序及独立校验。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Language as Cost · arXiv:2508.03138v1](https://arxiv.org/html/2508.03138v1)

§III A–C、§IV–V：VLM 描述经分割和风险权重形成软地图，与深度/SLAM 的几何状态分开。两图取最大值保留高代价；是否拒走仍由实际 planner 对该值的解释决定。三种 Gazebo 场景加真实数据离线制图不是实机闭环，错识、遮挡、过时障碍与风险量尺未受完整控制。视觉模型调用、投影、地图维护均计费，不以局部走位或零样本宣告风险校准与通行保证。 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L420) 观测碰撞门和预测提案分开。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Gender Bias in LLM-Generated Stories · arXiv:2508.03292v1](https://arxiv.org/html/2508.03292v1)

§3.1–3.5 表 2–3、§4–5：约 15 万儿童故事、5 模型，比较无/单/双/多属性；R1-7B 的 Gap 从无属性 -0.057 变为单属性 0.175，变化不是单调累积。14,255 词条统计的是带性别指代，不等出场主体或角色权力；多次生成和人评另付。未测试跨题材、跨语言、各数量切片等价或新安全属性。 仅报告：词频代理没有证明叙事角色因果或泛化的公平性。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [UML2Dep · arXiv:2508.03379v1](https://arxiv.org/html/2508.03379v1)

§II-A–C、§III-A、§IV–V 表 I–III：11 份业务时序图共 224 个经员工核的依赖，比较 DeepSeek-R1/V3 与有无形式化提示；可达性裁剪只压候选，不建立数据依赖事实。图 4 是六例固定提示下切换裁剪，表 IV 另测有无依赖输入的下游生成，后者有一例全套单测 71%→60%，不是裁剪消融。编译、单测与依赖评价各有分母，内部数据和组合式上线结果不能推为同预算的独立裁剪效应。图构件、模型推断、静态校验和执行均付费。 仅报告：受限内部规范的可达性裁剪，报告不将编译当依赖真值。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [Multilingual Vulnerability Repair Evaluation · arXiv:2508.03470v1](https://arxiv.org/html/2508.03470v1#S3.SS5)

仅保防御性证据：v1 §3.5、§4.2 表 4、§5 表 13、§6，7 种语言、统计匹配补丁并用有限人工复评；跨模型比较限 beam=1 的相同候选数，较多样本的评测不可互抄。EM、BLEU、ROUGE 都不等实际修复，人工复评仅有限子样本；编译、回归和验证修复后边界另计。未取攻防样例、可复现链路或利用方式，不将纸面 EM 声称为可上线修复率。 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#修复激活与通知是不同完成事件) 已区分修复提案、实际生效与验收。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [BitsAI-Fix · arXiv:2508.03487v1](https://arxiv.org/html/2508.03487v1)

§III-B/C、§IV-A–E 表 I–II：训练 2 万（约 1.6 万冷启、0.4 万用户反馈），Qwen2.5-Coder-32B GRPO。作者固定离线测试 2271 项，base/SFT/RL 的 Fix Accuracy 53.76/65.48/84.68%，定义是编译与原 lint 规则通过，不是任意行为回归。真实提交与生成 patch 匹配补上按钮漏计但不证明因果采纳；多阶段配方、不同训练亦不能拆成单独执行奖励的收益。训练、执行、匹配、人工核与上线回归分别计费。 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L5821)，点击、提交产物匹配与实际任务验收分离；实际独立写后通过。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

### [No LLM Solved Yu Tsumura’s 554th Problem · arXiv:2508.03685v1](https://arxiv.org/html/2508.03685v1)

§2 表 1 与 §3–4：16 个当时可访问的推理模型各给一次机会，作者未用 RAG，并给 o3-Pro 加不查解提示，非所有界面统一禁用工具，表列日期、接口与失败类型。至少在该协议下不能从榜分保证此题通过；并非所有模型同推理预算，也无题目总体、重复采样、pass@k 或预训练见过解的证据。生成/人工查证明和更大采样预算都需成本，不借‘公开可见’推训练数据污染或长期不能解。 仅报告：单题单次反证不改总体数学能力或可采纳的采样策略。[公告补检证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)

## 5. 缺口与下一步

- **新增材料对账。** 15 项新增整合均有独立写后回执，另 3 项独立比对后为已有覆盖。gpt-oss 保既有归属、不重复；`02931` 定点标准审阅后仍排除，保图文冲突。[逐项、源和排除回执](../_sources/daily-20250807/RESEARCH_20261115.md#30-来源和排除复核的纠正2026-11-22)不作为全网覆盖声明。
- **本窗终态保留项：来源子流。** [机构历史原件表](../_sources/daily-20250807/RESEARCH_20261115.md#25-机构历史原件与保留边界)分开 DeepMind/Google 论文日期流、Anthropic/Meta/Z.ai 的历史研究目录、ERNIE 论文索引、MiMo/MiniMax 历史目录与混元明确停止。未恢复内容不用于正面证据、Books 或无遗漏断言。仅在表列官方原件或具名首公开恢复时定点重开；混元须用户明确解除停止。
- **本窗终态保留项：中心主张。** 既有七项只在以下材料到达时定点重开：TIC-GRPO 的式 9 与速率勘误，Orthogonal Jacobian 必要性证明的反例修正，Countdown 保整数域、位长和等价性的归约，DCS 修正的概率定义与证明，SMPQ 的联合最优证明，PAD 敏感度与组合审计，RCP 的正负号和实际掩码一致原件。各自已闭合的局部边界不补作强结论。新增 BH-PEFT `2508.02711v1` 只保同域适配观察；要取得可核验的式 27 修正及一致的初始化才能采用配方。SmallKV `2508.02751v1` 式 4/6 和归一身份需同版本代码/更正对账；§24 的分责拟稿不能偷渡配方。Likelihood Matching `2508.03636v1` 要取得精确 v1 所引证明附录，或能够明确区分后续实质修订的证据，才重开强定理。Self-Questioning `2508.03682v1` 需式 2 与多样／全不同例的原作者规则或可核实现一致，才讨论该处训练机制；局部得分不补这个断点。
- **非本窗新增。** 四个具名 arXiv v1 由后续公告定日，不改变已有候选日期。[日期证据](../_sources/daily-20250807/RESEARCH_20261115.md#14-恢复arxiv-公告日期补证2026-11-22)另记 03320 早公开；[追加证据](../_sources/daily-20250807/RESEARCH_20261115.md#23-公告补检批的定点证据与处置)另记 CauKer 早期 workshop 与 BoostTransformer 同核心重叠。VFLAIR 有早出版同正文；撤回和重复资格排除不是访问失败。

## 6. 复核

复核者：Epicurus（非作者整稿回读及修正后定点复核）；既有独立复核与本轮分项见下

结论：通过

先前 59 家族的分项证据和 11 项写后回执见[原独立复核](../_sources/daily-20250807/REVIEW_20261115.md#r40-用户明确暂停精确恢复停点2026-11-15-0916-bjt)。[恢复后 6 项写后](../_sources/daily-20250807/RESEARCH_20261115.md#16-恢复日期后的题摘与证据08-06-北京时间)和[Ampere、LAGER 实际写后](../_sources/daily-20250807/REVIEW_20261122_5.md#两个局部差额的实际写后复核)均为既有分项结果。前序分层抽检了 24 项普通排除，不是全量独核；已独核的日期层不替代新增家族的准入、证据与 Books 验收。作者自检不构成独立签署。 Epicurus 写后通过 02736、02751、02762、03396；Gibbs 写后通过 03501、03645、03453；Gibbs 另核修正与落盘的 03341、03333、03457、03351、03680、03487，并在修正后通过 02923 和新增 03356。主会话另签非作者实核的[分项六条](../_sources/daily-20250807/RESEARCH_20261115.md#27-第二批分项独立回读2026-11-22)，不签整日。 另见[后续分项](../_sources/daily-20250807/RESEARCH_20261115.md#28-后续独立分项回读2026-11-22)。 [尾批分项](../_sources/daily-20250807/RESEARCH_20261115.md#29-尾批逐项独立回读2026-11-22)及[来源和排除复核](../_sources/daily-20250807/RESEARCH_20261115.md#30-来源和排除复核的纠正2026-11-22)记录实际回读与纠正。

独立验收对上 119 篇 CS New、2 篇原分类同日 New 和 1 个 Qwen 家族；34 处正文通过 11＋6＋2＋15 的实际写后对账。普通排除为既有 24 项分层样本、本轮具名 arXiv 五项和机构样本，另核强信号排除，不宣称全量。整稿回读纠正五组章节链接及一处等长措辞，二次定点核实际落盘。[整稿回执](../_sources/daily-20250807/RESEARCH_20261115.md#31-独立整稿验收2026-11-22)

作者机械验收：V3 校验通过；候选表与 §4 小标题均为 122，身份不重复；本日报与新增证据局部链接／锚点通过；本轮工作区 diff 空白检查通过。预存 index 中的原始快照尾空白未修改。
