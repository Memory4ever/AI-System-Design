# W24 具名论文及版本对账

北京时间 2025-06-08～14，复用 [七份 Daily](./DAILY_REUSE.md)，另对照 [Git 原稿](./LEGACY_2040758.txt)与 [W23 交接](../../2025-W23/_sources/PAPER_DELTA.md)。原 blob 05bc6d84cebf8e5acc00a88988f42faa702ffda4 保留旧窗口 06-09～15。归属和结论按当下规则、精确版本及实际证据。

[十批原精确 DOI](./EXACT_DATACITE.json.gz)、[实际请求记录](./SOURCE_REQUESTS.json.gz)。各项按正式公告最早可能界与精确 arXiv DataCite 登记晚界复算。登记时间只作上界。具体证据以及原件或日期的终态限制见 [§4](../README.md#4-证据与知识整合) 与 [§5](../README.md#5-缺口与下一步)。

| 精确 v1 原件 | 公告自然日或可能范围（BJT） | 实际处置 |
| --- | --- | --- |
| [2501.01005v1](https://arxiv.org/abs/2501.01005v1) FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving | 2025-01-03 | 早发 FlashInfer 正文，题摘同引擎核心，不能用 6 月仓库或会议再入选。 |
| [2506.06006v1](https://arxiv.org/abs/2506.06006v1) Bootstrapping World Models from Dynamics Models in Multimodal Foundation Models | 2025-06-09 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.06105v1](https://arxiv.org/abs/2506.06105v1) Text-to-LoRA | 2025-06-09 | [精确 DOI](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/weekly/2025-W24/_sources/TEXT_TO_LORA_DATACITE.json.gz) findable/arxiv.content，06-06T14:11:27Z 唯一 v1 提交 → 最早 06-09T00:00Z → 06-09T01:51:44Z 登记；06-12 [作者页](https://sakana.ai/text-to-lora/)与本地 demo 为同一技术家族。 |
| [2506.06266v1](https://arxiv.org/abs/2506.06266v1) Cartridges: Lightweight and general-purpose long context representations via self-study | 2025-06-09 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.06444v1](https://arxiv.org/abs/2506.06444v1) Saffron-1: Towards an Inference Scaling Paradigm for LLM Safety Assurance | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.07309v1](https://arxiv.org/abs/2506.07309v1) ConfQA: Answer Only If You Are Confident | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.07483v1](https://arxiv.org/abs/2506.07483v1) A Hybrid GA LLM Framework for Structured Task Optimization | 2025-06-10 | LLM 加遗传算法解决固有结构化任务，所示收益依赖选任务和已有搜索，不给跨负载停止及归因规则。 |
| [2506.07564v1](https://arxiv.org/abs/2506.07564v1) SAFEFLOW: A Principled Protocol for Trustworthy and Transactional Autonomous Agent Systems | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.07575v1](https://arxiv.org/abs/2506.07575v1) Uncertainty-o: One Model-agnostic Framework for Unveiling Uncertainty in Large Multimodal Models | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.07795v1](https://arxiv.org/abs/2506.07795v1) LLM Unlearning Should Be Form-Independent | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.07963v1](https://arxiv.org/abs/2506.07963v1) Reinforcing Multimodal Understanding and Generation with Dual Self-rewards | 2025-06-10 | 同一模型给生成和理解自打分，原题摘评价未区分独立裁判和训练奖励变化，不能反推跨模态事实自证。 |
| [2506.07971v1](https://arxiv.org/abs/2506.07971v1) CyberV: Cybernetics for Test-time Scaling in Video Understanding | 2025-06-10 | 视频打分后再检反馈是已有迭代安排，少模型结果仍取决于视频、选观察与基础模型规模，未提供可迁移的新停止器。 |
| [2506.07976v1](https://arxiv.org/abs/2506.07976v1) Thinking vs. Doing: Agents that Reason by Scaling Test-Time Interaction | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08001v1](https://arxiv.org/abs/2506.08001v1) Reparameterized LLM Training via Orthogonal Equivalence Transformation | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08002v1](https://arxiv.org/abs/2506.08002v1) Aligning Text, Images, and 3D Structure Token-by-Token | 2025-06-10 | 将已有文字/图像和几何特定代码组织于可学习共同词表。局部布局／标注收益依赖 scene 数据与离散化，未建立通用位置度量或承诺协议。 |
| [2506.08006v1](https://arxiv.org/abs/2506.08006v1) Dreamland: Controllable World Creation with Simulator and Generative Models | 2025-06-10 | 模拟器、分层 mask、视频补写用于可控视觉创作，题摘未把合成视图和闭环状态转移放入足以改变本窗认知的对照。 |
| [2506.08009v1](https://arxiv.org/abs/2506.08009v1) Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion | 2025-06-10 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08012v1](https://arxiv.org/abs/2506.08012v1) GUI-Reflection: Empowering Multimodal GUI Models with Self-Reflection Behavior | 2025-06-10 | 带坏轨迹再训练反思用于 GUI 有参考价值；主要同时改变数据分布、监督量和任务设定，未支持独立恢复策略改变或可外推安全；和 GUI-Actor 不同，未以同主题排除。 |
| [2506.08060v1](https://arxiv.org/abs/2506.08060v1) Eliciting Fine-Tuned Transformer Capabilities via Inference-Time Techniques | 2025-06-10～2025-06-11 | 同一 arXiv 日界 06-10/11 不定。基于已有推理技巧移植到窄 fine-tuned 模型，题摘未给可单独归因的稳定增量；不为排除追加日期追查。 |
| [2506.08140v1](https://arxiv.org/abs/2506.08140v1) AutoSDT: Scaling Data-Driven Discovery Tasks Toward Open Co-Scientists | 2025-06-11 | 自迭代科研发现任务与工具，AI for Science 暂缓，不读科学用途实现。 |
| [2506.08234v1](https://arxiv.org/abs/2506.08234v1) Compound AI Systems Optimization: A Survey of Methods, Challenges, and Future Directions | 2025-06-11 | 优化 survey 的既有方法索引和展望，不从名词归类制造新对照。 |
| [2506.08300v1](https://arxiv.org/abs/2506.08300v1) Institutional Books 1.0: A 242B token dataset from Harvard Library's collections, refined for accuracy and usability | 2025-06-11 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08364v1](https://arxiv.org/abs/2506.08364v1) CC-RAG: Structured Multi-Hop Reasoning via Theme-Based Causal Graphs | 2025-06-11 | 图扩展 RAG 加主题路径，题摘展示既有多跳检索组合；图构造、文本、reranker 同时变化，不能支持独立必要性。 |
| [2506.08403v1](https://arxiv.org/abs/2506.08403v1) TACTIC: Translation Agents with Cognitive-Theoretic Interactive Collaboration | 2025-06-11 | 翻译 agents 的局部工作流和语言任务评价，没有新的通用调用与验证边界。 |
| [2506.08477v1](https://arxiv.org/abs/2506.08477v1) Detecting Harmful Memes with Decoupled Understanding and Guided CoT Reasoning | 2025-06-11 | 按防御题摘／§4定点检查，现有有害 meme 检测组合的组件和小组实验，未建立独立有效性或跨风险类别保证；不迁移攻击内容。 |
| [2506.08551v1](https://arxiv.org/abs/2506.08551v1) DeepForm: Reasoning Large Language Model for Communication System Formulation | 2025-06-11 | 通信系统数学建模领域模型，训练数据和局部验证属该领域，不作为新语言系统机制。 |
| [2506.08570v1](https://arxiv.org/abs/2506.08570v1) Auto-Regressive vs Flow-Matching: a Comparative Study of Modeling Paradigms for Text-to-Music Generation | 2025-06-11 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08592v1](https://arxiv.org/abs/2506.08592v1) Dense Retrievers Can Fail on Simple Queries: Revealing The Granularity Dilemma of Embeddings | 2025-06-11 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08672v1](https://arxiv.org/abs/2506.08672v1) RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling | 2025-06-11 | 规则题样本按领域和成功率重采样，数据/奖励/难度同变，题摘不足证明一般规则泛化与可靠性改变；不从示例验证推任意工具权限。 |
| [2506.08686v1](https://arxiv.org/abs/2506.08686v1) Brevity is the soul of sustainability: Characterizing LLM response lengths | 2025-06-11 | 响应长度分布／能耗动机，长度压缩研究关键证据仍没有绑定同质量/并发/硬件成本的变化，不能从 token 比例直接替代延迟及效果。 |
| [2506.08862v1](https://arxiv.org/abs/2506.08862v1) StreamSplat: Towards Online Dynamic 3D Reconstruction from Uncalibrated Video Streams | 2025-06-11 | 受控动态重建的具体场景适配，未提供能改变现有 world model 表示身份或控制消费者边界的证据。 |
| [2506.08900v1](https://arxiv.org/abs/2506.08900v1) MIRAGE: Multimodal foundation model and benchmark for comprehensive retinal OCT image analysis | 2025-06-11 | 视网膜 OCT 医学专项，不重开科学/医疗评测。 |
| [2506.08915v1](https://arxiv.org/abs/2506.08915v1) Inherently Faithful Attention Maps for Vision Transformers | 2025-06-11 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.08989v1](https://arxiv.org/abs/2506.08989v1) SwS: Self-aware Weakness-driven Problem Synthesis in Reinforcement Learning for LLM Reasoning | 2025-06-11 | RL 自举新数学题，弱点过滤和 verifier 联动，但题摘与公开实验无证独立 holdout 可打散同源标签和课程混杂；保留线索，不补写通用 curriculum。 |
| [2506.09040v1](https://arxiv.org/abs/2506.09040v1) Autoregressive Semantic Visual Reconstruction Helps VLMs Understand Better | 2025-06-11 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09049v1](https://arxiv.org/abs/2506.09049v1) VIKI-R: Coordinating Embodied Multi-Agent Cooperation via Reinforcement Learning | 2025-06-11 | 复用 06-12 原始回执附录 E。模拟多层次 SFT/GRPO 改预算、数据和奖励，训练沿生成验证器缺独立执行证据，非跨任务协调判据。 |
| [2506.09092v1](https://arxiv.org/abs/2506.09092v1) CUDA-LLM: LLMs Can Write Efficient CUDA Kernels | 2025-06-11～2025-06-12 | CUDA-LLM 的 kernel 有直接项目关系；06-11～12 的公开日仍不精确且未找到同一发布环境配平。保留具名日期＋原件回执，不能从 kernel 数字当吞吐。 |
| [2506.09250v1](https://arxiv.org/abs/2506.09250v1) Comment on The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09289v1](https://arxiv.org/abs/2506.09289v1) UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09309v1](https://arxiv.org/abs/2506.09309v1) A discontinuous Galerkin plane wave neural network method for Helmholtz equation and Maxwell's equations | 2025-06-12 | Helmholtz 数值求解，AI for Science 范围外。 |
| [2506.09342v1](https://arxiv.org/abs/2506.09342v1) Latent Multi-Head Attention for Small Language Models | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09344v1](https://arxiv.org/abs/2506.09344v1) Ming-Omni: A Unified Multimodal Model for Perception and Generation | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09366v1](https://arxiv.org/abs/2506.09366v1) SkillBlender: Towards Versatile Humanoid Whole-Body Loco-Manipulation via Skill Blending | 2025-06-12 | 预训步行/操作技能混合仅有受控仿真及有限机器人范围，额外技能、策略和训练同时变化，未提供不同模块权限及净成本的独立增量。 |
| [2506.09427v1](https://arxiv.org/abs/2506.09427v1) A High-Quality Dataset and Reliable Evaluation for Interleaved Image-Text Generation | 2025-06-12 | 交织图文的训练素材扩充与自动评价，分数主要依赖模型和标注配方，未给对通用交替表示或独立读出验收的新证。 |
| [2506.09513v1](https://arxiv.org/abs/2506.09513v1) ReasonMed: A 370K Multi-Agent Generated Dataset for Advancing Medical Reasoning | 2025-06-12 | 医学推理通用系统主线外，未沿下游应用扩大审阅。 |
| [2506.09600v1](https://arxiv.org/abs/2506.09600v1) Effective Red-Teaming of Policy-Adherent Agents | 2025-06-12 | 按防御目的核查政策遵循、拒答和人工回核的实验说明；特定合成对话的对手和另一评判者均随设定改变，保留测试风险、不复述生成/演示过程。未见可独立移植的判定/上线条件。 |
| [2506.09669v1](https://arxiv.org/abs/2506.09669v1) Query-Level Uncertainty in Large Language Models | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09672v1](https://arxiv.org/abs/2506.09672v1) Is Fine-Tuning an Effective Solution? Reassessing Knowledge Editing for Unstructured Data | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09849v1](https://arxiv.org/abs/2506.09849v1) IntPhys 2: Benchmarking Intuitive Physics Understanding In Complex Synthetic Environments | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09902v1](https://arxiv.org/abs/2506.09902v1) PersonaLens: A Benchmark for Personalization Evaluation in Conversational AI Assistants | 2025-06-12 | 价值在会话个性化数据包，未证明偏好检索可在真实执行和当前授权变化下保持可比。 |
| [2506.09916v1](https://arxiv.org/abs/2506.09916v1) Only-Style: Stylistic Consistency in Image Generation without Content Leakage | 2025-06-12 | 画风保持和内容泄漏为给定参考图的专项合成，所测组合没有独立成立的通用模式、时钟和 exposition 结论。 |
| [2506.09943v1](https://arxiv.org/abs/2506.09943v1) CausalVQA: A Physically Grounded Causal Reasoning Benchmark for Video Models | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09952v1](https://arxiv.org/abs/2506.09952v1) UniPre3D: Unified Pre-training of 3D Point Cloud Models with Cross-Modal Gaussian Splatting | 2025-06-12 | 3D 点云预训针对几何尺度，由合成渲染和数据规模设计共同变化，题摘没给可移植交接边界。 |
| [2506.09967v1](https://arxiv.org/abs/2506.09967v1) Resa: Transparent Reasoning Models via SAEs | 2025-06-12 | Resa 是 SAE-Tuning，不是 W23 ReSA 稀疏 attention。1.5B 的稀疏特征迁移和拟议解释效果依赖训练信号和新语料，当前无拆开因果可解释与额外蒸馏预算的对照。 |
| [2506.09980v1](https://arxiv.org/abs/2506.09980v1) Efficient Part-level 3D Object Generation via Dual Volume Packing | 2025-06-12 | 部件几何 packing 有局部 3D 建模收益，shape、材质与 mesh 的范围不支持替代项目通用生成机制。 |
| [2506.09987v1](https://arxiv.org/abs/2506.09987v1) A Shortcut-aware Video-QA Benchmark for Physical Understanding via Minimal Video Pairs | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09990v1](https://arxiv.org/abs/2506.09990v1) Chain-of-Action: Trajectory Autoregressive Modeling for Robotic Manipulation | 2025-06-12 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.09993v1](https://arxiv.org/abs/2506.09993v1) Text-Aware Image Restoration with Diffusion Models | 2025-06-12 | 图中文字恢复专题，局部可读率不外推图文基础模型或通用实时修复。 |
| [2506.10036v1](https://arxiv.org/abs/2506.10036v1) Token Perturbation Guidance for Diffusion Models | 2025-06-12～2025-06-13 | Token Perturbation Guidance 在 06-12/13 之间。用现有 sampler 扰动对照换高画面局部效果，不查未改变贡献判断的日期。 |
| [2506.10055v1](https://arxiv.org/abs/2506.10055v1) TaskCraft: Automated Generation of Agentic Tasks | 2025-06-12～2025-06-13 | TaskCraft 生成 Agent 任务的主题值得查，缺 06-12/13 当期正文／公告；该设定质量评估若恢复，必须核环境复用、held-out 和 judge 所见。 |
| [2506.10056v1](https://arxiv.org/abs/2506.10056v1) Reward Models Enable Scalable Code Verification by Trading Accuracy for Throughput | 2025-06-13 | 官方 [cs.SE recent](https://web.archive.org/web/20250614184120id_/https://www.arxiv.org/list/cs.SE/recent) 的 06-13 组、29/29 的 #21，主类同 v1，没有 cross-list 标记。精确公告覆盖 DOI 的跨日区间，§4 已处理。 |
| [2506.10082v1](https://arxiv.org/abs/2506.10082v1) LoRA-Edit: Controllable First-Frame-Guided Video Editing via Mask-Aware LoRA Fine-Tuning | 2025-06-13 | 首帧视频编辑的领域 LoRA 应用，作者指标不单独支持新的训练身份或通用动作控制机制。 |
| [2506.10178v1](https://arxiv.org/abs/2506.10178v1) Attention, Please! Revisiting Attentive Probing for Masked Image Modeling | 2025-06-13 | attention probing 对 patch 分布有价值，比较依赖探针结构与预训数据变动，所查原件还不足将结果广泛归于某一种表示质量。 |
| [2506.10274v1](https://arxiv.org/abs/2506.10274v1) Discrete Audio Tokens: More Than a Survey! | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10326v1](https://arxiv.org/abs/2506.10326v1) A Benchmark for Generalizing Across Diverse Team Strategies in Competitive Pok\'emon | 2025-06-13 | 竞技 Pokémon 任务样本，不能从外部策略胜率归因通用多智能体协调，没有新的验证职责。 |
| [2506.10341v1](https://arxiv.org/abs/2506.10341v1) Provably Learning from Language Feedback | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10357v1](https://arxiv.org/abs/2506.10357v1) Optimus-3: Towards Generalist Multimodal Minecraft Agents with Scalable Task Experts | 2025-06-13 | Optimus-3 的 Minecraft 多专家案例，作者路由主要与游戏专用数据同步变化，旧稿混用 2026 v2 正文；不据当前后版认为 W24 证据足以跨环境增量。 |
| [2506.10389v1](https://arxiv.org/abs/2506.10389v1) EQA-RM: A Generative Embodied Reward Model with Test-time Scaling | 2025-06-13 | 具身 QA reward 压力所述只测语料、模型和生成评分，未隔离奖励对真实动作／策略安全的独立效应。 |
| [2506.10521v1](https://arxiv.org/abs/2506.10521v1) Scientists' First Exam: Probing Cognitive Abilities of MLLM via Perception, Understanding, and Reasoning | 2025-06-13 | 科学领域图文题库和平均分，暂缓科学应用，未扩读潜在双用材料。 |
| [2506.10540v1](https://arxiv.org/abs/2506.10540v1) AniMaker: Automated Multi-Agent Animated Storytelling with MCTS-Driven Clip Generation | 2025-06-13 | 多 Agent workflow 动画、模型、任务接口一起变化；MCTS 用于窄故事质量，未建立独立通用约束。 |
| [2506.10568v1](https://arxiv.org/abs/2506.10568v1) DreamActor-H1: High-Fidelity Human-Product Demonstration Video Generation via Motion-designed Diffusion Transformers | 2025-06-13 | 人和商品演示生成局部任务，运动条件和渲染指标不足推通用控制。 |
| [2506.10600v1](https://arxiv.org/abs/2506.10600v1) EmbodiedGen: Towards a Generative 3D World Engine for Embodied Intelligence | 2025-06-13 | 3D 仿真资产供给，与闭环策略实际执行不同；项目多模块和专有资产条件未验证独立跨本体效用。 |
| [2506.10674v1](https://arxiv.org/abs/2506.10674v1) TeleMath: A Benchmark for Large Language Models in Telecom Mathematical Problem Solving | 2025-06-13 | 电信数学专项题，范围外。 |
| [2506.10728v1](https://arxiv.org/abs/2506.10728v1) Beyond True or False: Retrieval-Augmented Hierarchical Analysis of Nuanced Claims | 2025-06-13 | 把陈述切为可评级面向联检索，题摘及全文显示依赖该语言/裁判，证据不足保证跨域粒度和来源独立，不重列普通层级事实核查。 |
| [2506.10737v1](https://arxiv.org/abs/2506.10737v1) TaxoAdapt: Aligning LLM-Based Multidimensional Taxonomy Construction to Evolving Research Corpora | 2025-06-13 | 研究语料 taxonomy 派生，主题内术语与近邻聚类应服务研究分类，不是 LLM/训练-推理机制。 |
| [2506.10741v1](https://arxiv.org/abs/2506.10741v1) PosterCraft: Rethinking High-Quality Aesthetic Poster Generation in a Unified Framework | 2025-06-13 | 海报制作局部风格和 OCR 对照，未提出可跨消费者的长期机制。 |
| [2506.10764v1](https://arxiv.org/abs/2506.10764v1) OPT-BENCH: Evaluating LLM Agent on Large-Scale Search Spaces Optimization Problems | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10772v1](https://arxiv.org/abs/2506.10772v1) Skillful joint probabilistic weather forecasting from marginals | 2025-06-13 | 天气预测，AI for Science 暂缓。 |
| [2506.10857v1](https://arxiv.org/abs/2506.10857v1) VRBench: A Benchmark for Multi-Step Reasoning in Long Narrative Videos | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10887v1](https://arxiv.org/abs/2506.10887v1) Generalization or Hallucination? Understanding Out-of-Context Reasoning in Transformers | 2025-06-13 | 概念已有解释的验证价值，所测事实注入和推理相关实例发生在构造人口，难以将幻觉于泛化相关归因同一个独立机制；保反例线索。 |
| [2506.10890v1](https://arxiv.org/abs/2506.10890v1) CreatiPoster: Towards Editable and Controllable Multi-Layer Graphic Design Generation | 2025-06-13 | 海报分层编辑资产工作流，标签和外部视觉指标不认证一般控制。 |
| [2506.10892v1](https://arxiv.org/abs/2506.10892v1) The Diffusion Duality | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10910v1](https://arxiv.org/abs/2506.10910v1) Magistral | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10911v1](https://arxiv.org/abs/2506.10911v1) NoLoCo: No-all-reduce Low Communication Training Method for Large Models | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10920v1](https://arxiv.org/abs/2506.10920v1) Decomposing MLP Activations into Interpretable Features via Semi-Nonnegative Matrix Factorization | 2025-06-13 | NMF 与 SAE 特征比较，定点原件显示 transformer 层方向和人定义概念互有偏差；未给足以改变既有可解释机制的跨模型因果确认。 |
| [2506.10952v1](https://arxiv.org/abs/2506.10952v1) Domain2Vec: Vectorizing Datasets to Find the Optimal Data Mixture without Training | 2025-06-13 | 补检入选，精确 v1 及设计边界在正本 §4。 |
| [2506.10953v1](https://arxiv.org/abs/2506.10953v1) Build the web for agents, not agents for the web | 2025-06-13 | 网页为 Agent 提供合适接口的倡议性说明，未验证新的协议可靠性或权限边界。 |
| [2506.10960v1](https://arxiv.org/abs/2506.10960v1) ChineseHarm-Bench: A Chinese Harmful Content Detection Benchmark | 2025-06-13 | 按防御范围定点核中文检测数据和原始评价；文本覆盖与聚合分数不能认证安全，不作为新策略或拓展可执行攻击。 |
| [2506.10963v1](https://arxiv.org/abs/2506.10963v1) MMMG: A Massive, Multidisciplinary, Multi-Tier Generation Benchmark for Text-to-Image Reasoning | 2025-06-13 | 知识图像生成专项评价，数据与测试范围单域，未证几何或逻辑结构可被独立验证；不延伸科学知识应用。 |
| [2506.10974v1](https://arxiv.org/abs/2506.10974v1) AutoMind: Adaptive Knowledgeable Agent for Automated Data Science | 2025-06-13 | 同域数据科学 Agent 感知/规划/工具组合，还没有受控隔开执行可靠、资源预算和改进归因，不用其提高宣称通用自治。 |
| [2506.11116v1](https://arxiv.org/abs/2506.11116v1) Infinity Instruct: Scaling Instruction Selection and Synthesis to Enhance Language Models | 2025-06-10～2025-06-16 | Infinity Instruct 区间 06-10～16 跨周，具名材料需要原始公告定日；不得把提交置入 W24。 |
| [2506.11130v1](https://arxiv.org/abs/2506.11130v1) A Self-Refining Framework for Enhancing ASR Using TTS-Synthesized Data | 2025-06-11～2025-06-16 | 语音合成扩增域应用；只保 06-11～16 可能区间，贡献已从项目范围判定，不追日期。 |
| [2506.11136v1](https://arxiv.org/abs/2506.11136v1) JAFAR: Jack up Any Feature at Any Resolution | 2025-06-12～2025-06-16 | JAFAR 视觉和分辨率接口有项目意义，06-12～16 跨周，待当日目录具名恢复。 |
| [2506.11251v1](https://arxiv.org/abs/2506.11251v1) Measuring multi-calibration | 2025-06-16 | McMetric arXiv v1 为 06-16。06-13 FAIR 日期卡与 2026 修改分开；当期正文在 06-14 Daily 已记录历史线索，作为明确 W25 技术交接。 |
| [2506.11274v1](https://arxiv.org/abs/2506.11274v1) Learning a Continue-Thinking Token for Enhanced Test-Time Scaling | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11305v1](https://arxiv.org/abs/2506.11305v1) Don't Pay Attention | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11418v1](https://arxiv.org/abs/2506.11418v1) Efficient Long-Context LLM Inference via KV Cache Clustering | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11474v1](https://arxiv.org/abs/2506.11474v1) Med-PRM: Medical Reasoning Models with Stepwise, Guideline-verified Process Rewards | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11499v1](https://arxiv.org/abs/2506.11499v1) On the Effectiveness of Integration Methods for Multimodal Dialogue Response Retrieval | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11526v1](https://arxiv.org/abs/2506.11526v1) Foundation Models in Autonomous Driving: A Survey on Scenario Generation and Scenario Analysis | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11555v1](https://arxiv.org/abs/2506.11555v1) RAG+: Enhancing Retrieval-Augmented Generation with Application-Aware Reasoning | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11578v1](https://arxiv.org/abs/2506.11578v1) Collaborative LLM Inference via Planning for Efficient Reasoning | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11702v1](https://arxiv.org/abs/2506.11702v1) Configurable Preference Tuning with Rubric-Guided Synthetic Data | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11763v1](https://arxiv.org/abs/2506.11763v1) DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11886v1](https://arxiv.org/abs/2506.11886v1) Beyond Homogeneous Attention: Memory-Efficient LLMs via Fourier-Approximated KV Cache | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11924v1](https://arxiv.org/abs/2506.11924v1) Aligned Novel View Image and Geometry Synthesis via Cross-modal Attention Instillation | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11928v1](https://arxiv.org/abs/2506.11928v1) LiveCodeBench Pro: How Do Olympiad Medalists Judge LLMs in Competitive Programming? | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11930v1](https://arxiv.org/abs/2506.11930v1) Feedback Friction: LLMs Struggle to Fully Incorporate External Feedback | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11991v1](https://arxiv.org/abs/2506.11991v1) VGR: Visual Grounded Reasoning | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.11997v1](https://arxiv.org/abs/2506.11997v1) pLSTM: parallelizable Linear Source Transition Mark networks | 2025-06-16 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2506.12242v1](https://arxiv.org/abs/2506.12242v1) Large Language Models for History, Philosophy, and Sociology of Science: Interpretive Uses, Methodological Challenges, and Critical Perspectives | 2025-06-17 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |
| [2507.05791v1](https://arxiv.org/abs/2507.05791v1) GTA1: GUI Test-time Scaling Agent | 2025-07-09 | 窗外 W25 或以后。按此公告日交到对应周另查主题、修订信号和早稿。 |

## 版本、出版与原件恢复

- [Astra 2506.06205v1](https://arxiv.org/abs/2506.06205v1)已由 [06-10 Daily](../../../06/10/README.md#3-候选与判断)采纳其 06-09 arXiv 事件。作者项目卡 06-06 与有全文上架日分别核，本周不重复审查。Cartridges、世界模型重加权、Saffron、ConfQA 和 Lawsen 据 W23 具名交接。
- [Institutional Books 1.0](https://arxiv.org/pdf/2506.08300v1)旧稿留 Full Text Blocked，本次精确 v1 HTML 404，官方 PDF HTTP 200，11,140,452 bytes，SHA256 59b326f30a0dd12117ee086ec9115e3b7bb3713e07fb08351ade02715329e1cc。PDFKit 提取 2,046 行，核 §§4.6–4.7、5 及状态表。采用限数据流程、卷级 metadata 与消融范围。Harvard DASH 具名旧链接另有访问记录，采用 arXiv 正本。
- [CausalVQA v1](https://arxiv.org/pdf/2506.09943v1)的 HTML 只有 Introduction，正式 PDF 取回 5,188,122 bytes，SHA256 4c4f5e2b0bcd409841b332575df7ff606c01cdaa2872986decf879b61003cab2，纸面首页有 v1 页眉。06-11 FAIR [同一专题公告](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)目前有 MVP、IntPhys 2、CausalVQA 的链接，评测技术事件分别按精确 arXiv v1。现页链接可能在发布后补入，前置日期未声明 v1 原件届时发布。
- Mistral 官网 06-10 产品和当期 card 公开 Small/Medium 及 SFT+RL。2025-06-13 arXiv exact 证训练目标、基础设施和反证才入选技术事件。产品事件和论文技术事件不重复评分。作者当前产品页后修时间不替当日文档。
- SGLang 06-10 wheel、06-12 GA；Ray 06-12 wheel、06-13 GA；vLLM 06-10 RC、06-11 GA，均按各官方资产时点。verl v0.4.0 的 06-09 wheel 为 W23 06-07 tag 同核心交付，未见具名差分。Transformers v4.52.4-VJEPA-2-preview 是 tag-only 的兼容专用版本，[06-12 Daily](../../../06/12/README.md#3-候选与判断)已采用 FAIR V-JEPA 2 原机制。

- Sakana [ALE-Bench 2506.09050v1](https://arxiv.org/html/2506.09050v1)已进 [06-12 Daily](../../../06/12/README.md#3-候选与判断)的 06-11 当窗审阅。[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2506.09050)唯 v1 提交 06-10T17:59:56Z／最早 06-11T00:00:00Z／findable 登记 06-11T01:58:50Z，仅限本日。Sakana 06-17 作者重述不倒灌本窗。
