# Daily Research — 2025-12-23

**规范：** V3
**窗口：** 2025-12-22T09:00:00+08:00 ～ 2025-12-23T09:00:00+08:00
**窗口说明：** 用户授权2025已有Daily遗漏补查；旧完整行/日期/score/window及连续§4冻结，新增仅前一完整BJT自然日。
**补充窗口：** 2025-12-22 ～ 2025-12-22
**冻结候选日期：** [补查前原报告](../_sources/daily-20251223/baseline-before-supplement-20261015.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:01:41+08:00

## 1. 结论

本轮只补 2025-12-22 北京完整自然日，启动时已有 GLM-4.7 候选行、原小时窗及原四段证据保持原文。GLM 同题同链接补了证据：前轮推理是否回送与本轮是否生成新推理分责，旧 Ch75 实际落稿与 POST 复用，不重写。Atlas 和已早发的 Seed-Prover 1.5 等只去重，不倒填晚出的技术博客或把新渠道计成新机制。

补充窗口新增 57 个候选家族（其中 ImagineNav++ 是旧家族的实质修订）；加原 GLM 共 58，均已完成相应范围的证据审阅，逐项见 §4。九个本轮机制已写入八个章节：训练层主序和更新资格、持久 KV 写入门、扩散批处理两种预算、多阶段资源共驻、MoE 选择性补偿、动作槽复验、导航关键帧、RAG 索引粒度及视觉评估输入身份。另三项的具体长期论点已有覆盖，其余 45 项以本报告保留受限对照；既有 GLM Ch75 不计本轮九处。只按公布实验采用受支持命题，不宣称复现、任意负载收益或安全保证。

本轮恢复了旧错批入口没有覆盖的 12-22 arXiv 已公告材料。985 个登记身份是导航，不等于 985 篇本日新正文；旧 227 完整题摘及 42 必要局部只按有效命题复用，原批的具名后公告和确有早稿者不迁入本日。原机构缺历史片段、具体早稿和跨日区间分别隔离；现有证据不支持这些保留项进入候选、书稿或覆盖结论。

## 2. 来源覆盖

复用[原始来源停止](../_sources/daily-20251223/SOURCE_STOPS.md)与[旧每日补查](../_sources/daily-20251223/SUP_SOURCES_20261015.md)的同日有效层；本次[实查 §2、§5–6、§9](../_sources/daily-20251223/REPAIR_20261121.md)记录查询、纽约时钟、实际分页及新命中。仅每日及本日具名触发，不扫描每周入口。不以有限来源判断全机构零研究。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原 Research 9 条/LoadMore；指定 RSS 1293 项，窗内 Atlas、Customers；另核 [12-22 官方发布](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) / [年度回顾 FAQ](https://help.openai.com/en/articles/20001042) | 已检查 | Atlas 同事件去重；Customers 及年度回顾是应用现有功能，非机制。RSS 不替全渠道历史。 |
| SRC-ANTHROPIC | 原 Research 10 条/SSL、Alignment Dec19→16→12→8→Nov；具名 [Vibe physics](https://www.anthropic.com/research/vibe-physics) 为 2026-03-23，链接论文是专项高能物理 | 受阻 | 稿面 12-22 非公开日，且专项不在研究范围；2025 Research 历史缺段。 |
| SRC-GOOGLE-AI | 本日原DeepMind正确page4/24跨Feb26–Nov25；Research2025第1页12条Dec18→Nov12；ScopeDec19T12Z/GenesisDec18T19Z | 受阻 | 两已知事件早于新增日；publications年字段不授个体firstpublic |
| SRC-META-AI | 本日原global_search page3 24混合项/Dec18水印与SAM Audio邻接 | 受阻 | 不是严格历史主列表，公告不授论文firstpublic；不继承别日correct-page成功 |
| SRC-QWEN | Newton5本日page_config60/articles40，仅元数据date/extra.date，Dec19Layered→Dec23TTS/VoiceDesign/ImageEdit，新Dec22无项 | 受阻 | 有限数组以外历史缺段；不读futurebody、不授全机构零研究 |
| SRC-DEEPSEEK | 本日原updates Apr24/Dec1→2024May17无Next；旧小时V3空及本轮新增日00–09BJT REST空 | 已检查 | 指定目录/仓库route，不授全网保证 |
| SRC-MOONSHOT | 本日原26Blog Nov7/6→2024May29无Next、changelog Nov6→Oct27→Sep5；旧小时/新增早段KimiK2均空 | 已检查 | 指定切片，不全机构/全branch |
| SRC-TENCENT-HUNYUAN | 本日原publicList全部11仅2026；新增早段T1/Video1.5/WorldPlay三REST空；原Video/WorldPlay所见committed Dec23不挪 | 受阻 | 2025目录缺段；author/commit/pushed不是public |
| SRC-ZAI | 本日原Researchpage2 18无More；Newton3/作者实际release notes明确GLM4.7 Dec22；旧core/footnotes＋当前指南必要域分责 | 已检查 | 已知发布日已解，不追offset；未知不同早稿/当前recipe不倒填2025，模块404后停止 |
| SRC-BYTEDANCE-SEED | 原 type2 year2025 第 0 页 15/49，next20，Dec24→18→16→2；type1 18/94，next20，两置顶后 Oct21→Jun25。Seed-Prover 1.5 同正文已见 [12-19 作者公开讨论](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Seed.20Prover.201.2E5.20proves.2011.20.2F.2012.20Putnam.202025.20in.209.20hours.html)，不重计 Dec22 arXiv 或倒签 Dec24 官方博文 | 受阻 | 列表非严格排序；未恢复 Seed 1.8 初始卡的精确公开事件和历史缺段。 |
| SRC-BAIDU-ERNIE | 本日原中文Blog两页Dec23→Dec9→Nov21；Preview1203完整短文只榜单/申请体验，原具体C | 已检查 | 已知Dec23窗后，不追小时或借Feb26技术稿回填 |
| SRC-XIAOMI-MIMO | Flash 已知 Dec16；原 edd3187 仅维护引用，补查早段 REST 空；[Miloco 作者发布](https://github.com/XiaoMi/xiaomi-mimo-vl-miloco#-news)区分 11-14 权重、Dec22 [报告](https://arxiv.org/html/2512.17436v1) | 已检查 | 报告有整套模型对照及 OCR/MathVision 反退，但没有短答开关、端侧时延或中间训练阶段对照；不将现成组合评分为新独立机制。 |
| SRC-MINIMAX | 原模型 Blog 12 条 Dec23→Oct27；[官方模型发布账](https://platform.minimax.io/docs/release-notes/models)确认为 Dec22，[技术博文](https://www.minimax.io/blog/minimax-m21)为 Dec23；旧独立 Agent 66 行/llms 54 项均只到 2026 | 受阻 | 发布账只给版本及能力，不能给 Model Card、VIBE/Octo 协议定日；更早卡公开记录和 Agent 2025 历史缺段。 |
| SRC-ARXIV | 2025-08-06 [官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)与 exact v1 / DataCite；官方 Atom 核心 48/48、补类 44/44，各一页；十二月十二分类目录实际相关标题段、AR/PF/PL/OS 等正反控；登记一页 985 唯一身份仅导航 | 受阻 | 已确认 v1 公告用 12-22 01:00Z 下界与逐 DOI 原登记上界；精确历史日公告未恢复，跨日或具体早稿只隔离受影响项（§5）。 |
| SRC-OPENREVIEW | 由 Turn-PPO、GPA、Vidarc 等具名早稿触发；已取得的官方原稿/索引与作者身份只校准对应核心，不扫会议 | 受阻 | 两篇精确 notes HTTP 403、forum challenge；具体可公开日期和 Turn-PPO 版本差缺证，不重试或换途径绕过。 |
| 表外：[NeurIPS 正式论文目录](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3c4141c12660ad3625eb4ae845e0a6f9-Abstract-Conference.html) | 仅 Canon Layers 同题、同作者及同核心，与作者指向的 12-09 已更新 SSRN 正文对读；AAAI/DATE 只核具名后发角色 | 已检查 | 不扫描会议全集；会务题名和后续出版日不证明早稿公开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-4.7](https://z.ai/blog/glm-4.7) | 2025-12-22 | 前轮推理块是否回送与当前轮是否生成新推理分责，明确原序列/轮次/模板身份、错误继承及窗口/KV成本；2 + 1 + 2 = 5，标准审阅＋具体owner gap受影响域加深，Newton8 Source/score/PRE通过 | 深入完成 | 整合：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) CoFact原end marker后/Context承诺标题前单自然段及本人末note已真实保存；Newton10实际POST、[root2实际接纳释放](../_sources/daily-20251223/ROOT_REVIEW_20261015.md)，本人note行政读回闭合 |
| [4D-RGPT: Toward Region-level 4D Understanding via Perceptual Distillation](https://arxiv.org/abs/2512.17012v1) | 2025-12-22 | 4D 特征及几何量蒸馏替推理时外部 4D 模块；2 + 1 + 2 = 5 | 标准完成 | 仅报告：区域问答蒸馏的局部替代 |
| [Infinite-Homography as Robust Conditioning for Camera-Controlled Video Generation](https://arxiv.org/abs/2512.17040v1) | 2025-12-22 | 把由旋转决定的几何变换与平移视差学习分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定视频架构的相机控制对照 |
| [Dynamic Tool Dependency Retrieval for Efficient Function Calling](https://arxiv.org/abs/2512.17052v1) | 2025-12-22 | 以实际调用轨迹重检索后继工具，而非固定查询候选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78 实际调用前缀/Discovery Frontier](../../../../books/part-07-agent/78-tool-calling.md) |
| [Bandwidth-Efficient Adaptive Mixture-of-Experts via Low-Rank Compensation](https://arxiv.org/abs/2512.17073v1) | 2025-12-22 | 保留原路由，只给高权重已选专家加载低秩补偿；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49 按已选专家热度补偿](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Taming the Memory Footprint Crisis: System Design for Production Diffusion LLM Serving](https://arxiv.org/abs/2512.17077v1) | 2025-12-22 | 扩散刷新/复用的查询工作区与投影 logits 峰值不再混用同一预算；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING`，[Ch46 查询 token 与临时 logits 分预算](../../../../books/part-05-inference-system/46-continuous-batching.md) |
| [Can Large Reasoning Models Improve Accuracy on Mathematical Tasks Using Flawed Thinking?](https://arxiv.org/abs/2512.17079v1) | 2025-12-22 | 标准终局奖励可保干净成绩，却不自动学会修复错前缀；2 + 1 + 2 = 5 | 标准完成 | 仅报告：错前缀干预的窄反例 |
| [When F1 Fails: Granularity-Aware Evaluation for Dialogue Topic Segmentation](https://arxiv.org/abs/2512.17083v1) | 2025-12-22 | 精确边界 F1 把分段密度/标注颗粒度误作语义能力；3 + 1 + 2 = 6 | 深入完成 | 仅报告：两标注集的分段指标纠错 |
| [Learning to Plan, Planning to Learn: Adaptive Hierarchical RL-MPC for Sample-Efficient Decision Making](https://arxiv.org/abs/2512.17091v1) | 2025-12-22 | 把规划虚拟样本依赖按 critic 不确定性退火，而非固定混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测模拟控制的采样取舍 |
| [Reinforcement Learning for Self-Improving Agent with Skill Library](https://arxiv.org/abs/2512.17102v1) | 2025-12-22 | 相似任务顺序 rollout 让后续真实复用成绩进入早期技能训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单环境的技能复用训练对照 |
| [Atom: Efficient On-Device Video-Language Pipelines Through Modular Reuse](https://arxiv.org/abs/2512.17108v1) | 2025-12-22 | 移动多阶段视频任务常驻共用 encoder/decoder 替重复载入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两类移动视频流水线的部署对照 |
| [Bridging Training and Merging Through Momentum-Aware Optimization](https://arxiv.org/abs/2512.17109v1) | 2025-12-22 | 训练期留下因子化曲率统计，复用于后续合并而非事后重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型训练附带统计与合并的成本被分别测量 |
| [The Effect of Negation on CLIP in Medical Imaging: Limitations of Contrastive Language-Image Pretraining](https://arxiv.org/abs/2512.17121v1) | 2025-12-22 | 冻结视觉塔，成对正反描述对比改变否定检索与肯定能力取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：配对语言检索反侧 |
| [TCDE: Topic-Centric Dual Expansion of Queries and Documents with Large Language Models for Information Retrieval](https://arxiv.org/abs/2512.17164v1) | 2025-12-22 | 查询和语料双向主题扩展比只扩一侧更匹配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：双向扩展的检索对照，不代替下游评价 |
| [ABE-CLIP: Training-Free Attribute Binding Enhancement for Compositional Image-Text Matching](https://arxiv.org/abs/2512.17178v1) | 2025-12-22 | 属性术语与局部视觉 patch 子分数可纠正全局 embedding 的绑定混淆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部匹配条件下的属性绑定对照 |
| [Anatomical Region-Guided Contrastive Decoding: A Plug-and-Play Strategy for Mitigating Hallucinations in Medical VLMs](https://arxiv.org/abs/2512.17189v1) | 2025-12-22 | 用区域而非全图构造对比解码，独立检验模型是否利用目标区域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体视觉塔和区域分支的对照 |
| [MMRAG-RFT: Two-stage Reinforcement Fine-tuning for Explainable Multi-modal Retrieval-augmented Generation](https://arxiv.org/abs/2512.17194v1) | 2025-12-22 | 分开 point-wise 召回学习，再用 list-wise 与 QA 奖励共同训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两阶段监督的小规模多模态检索对照 |
| [Reasoning Palette: Modulating Reasoning via Latent Contextualization for Controllable Exploration for (V)LMs](https://arxiv.org/abs/2512.17206v1) | 2025-12-22 | token 采样前选择 latent 前缀，改变 rollout 的探索单位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测数学任务的探索接口替代 |
| [Mindscape-Aware Retrieval Augmented Generation for Improved Long Context Understanding](https://arxiv.org/abs/2512.17220v1) | 2025-12-22 | 检索 query 与答案生成共同消费全局语境，但银证据非真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限基准上的全局语境和银证据对照 |
| [DAVE: A VLM Vision Encoder for Document Understanding and Web Agents](https://arxiv.org/abs/2512.17221v1) | 2025-12-22 | 以多个文本 decoder 训练后合并视觉特征，缓解单 decoder 耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单组 decoder/编码器配置的迁移测量 |
| [Learning When to Look: A Disentangled Curriculum for Strategic Perception in Multimodal Reasoning](https://arxiv.org/abs/2512.17227v1) | 2025-12-22 | 视觉推理的再观察时机单独奖励，不只给答案正确性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限训练中观测奖励的设计对照 |
| [Video Detective: Seek Critical Clues Recurrently to Answer Question from Long Videos](https://arxiv.org/abs/2512.17229v1) | 2025-12-22 | 按当前问题压缩视频块，递归携带少数记忆 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测长视频 QA 的递归压缩对照 |
| [Accelerating Multi-modal LLM Gaming Performance via Input Prediction and Mishit Correction](https://arxiv.org/abs/2512.17250v1) | 2025-12-22 | 草拟动作与对应预测状态成对复验，区分小修与清队重规划；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26 逐动作槽复验](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Mitty: Diffusion-based Human-to-Robot Video Generation](https://arxiv.org/abs/2512.17253v1) | 2025-12-22 | 保留人类演示连续条件，直接对机器人视频做去噪监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：配对视频条件有何作用的模拟对照 |
| [Verifiability-First Agents: Provable Observability and Lightweight Audit Agents for Controlling Autonomous LLM Systems](https://arxiv.org/abs/2512.17259v1) | 2025-12-22 | 把工具执行回执、语义判定和检测后处置时延分别验收；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只采分责，不采互相冲突的检测或处置比率 |
| [Scalable Distributed Vector Search via Accuracy Preserving Index Construction](https://arxiv.org/abs/2512.17264v1) | 2025-12-22 | 经验折点选择分区粒度，让少读局部分区与跨机器读放大同台比较；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG`，[Ch76 构造粒度与跨 shard 读放大](../../../../books/part-07-agent/76-rag.md) |
| [AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators](https://arxiv.org/abs/2512.17267v1) | 2025-12-22 | 组合已有和生成的评估器，再用少量人工信号校准，迁移需重验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小样本校准和迁移条件的评价证据 |
| [Understanding Generalization in Role-Playing Models via Information Theory](https://arxiv.org/abs/2512.17270v1) | 2025-12-22 | 把用户、角色和对话分布漂移分开诊断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控角色数据上的分布切片诊断 |
| [ProCache: Constraint-Aware Feature Caching with Selective Computation for Diffusion Transformer Acceleration](https://arxiv.org/abs/2512.17298v1) | 2025-12-22 | 按去噪时相安排 cache，并在复用步选择性重算抑制累积误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测扩散骨干上缓存误差及回算的局部对照 |
| [EMAG: Self-Rectifying Diffusion Sampling with Exponential Moving Average Guidance](https://arxiv.org/abs/2512.17303v1) | 2025-12-22 | 根据跨 timestep attention 变化选择生成弱参照的中层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测扩散模型及噪声表的参照构造 |
| [Deep But Reliable: Advancing Multi-turn Reasoning for Thinking with Images](https://arxiv.org/abs/2512.17306v1) | 2025-12-22 | 工具轨迹冷启动与错误时的多尺度探索奖励改变工具使用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测工具轨迹及奖励组合的局部对照 |
| [CodeDance: A Dynamic Tool-integrated MLLM for Executable Visual Reasoning](https://arxiv.org/abs/2512.17312v1) | 2025-12-22 | 视觉推理让可组合、可检验的中间操作替代固定单调用接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测视觉操作集合上的中间可检验性 |
| [EMMA: Concept Erasure Benchmark with Comprehensive Semantic Metrics and Diverse Categories](https://arxiv.org/abs/2512.17320v1) | 2025-12-22 | 删除目标的残留、非目标损伤与代理指标误差不能互相抵消；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 Concept-level Suppression](../../../../books/part-06-ai-infrastructure/72-security.md#concept-level-suppression-不等于参数擦除) |
| [Task Schema and Binding: A Double Dissociation Study of In-Context Learning](https://arxiv.org/abs/2512.17325v1) | 2025-12-22 | 同类任务 schema 与实例 binding 的实测转移不应混为一个信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控任务切片上的绑定反例 |
| [UCoder: Unsupervised Code Generation by Internal Probing of Large Language Models](https://arxiv.org/abs/2512.17385v1) | 2025-12-22 | 自造代码题的执行行为聚类用于筛训练样本，而非用一个通过阈值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测代码分布上的自造数据筛选 |
| [CIFE: Code Instruction-Following Evaluation](https://arxiv.org/abs/2512.17387v1) | 2025-12-22 | 代码任务的部分满足率不能替原要求全部满足；2 + 1 + 2 = 5 | 深入完成 | 仅报告：受测代码指令评估的分母纠错 |
| [SWE-Bench++: A Framework for the Scalable Generation of Software Engineering Benchmarks from Open-Source Repositories](https://arxiv.org/abs/2512.17419v1) | 2025-12-22 | 三份仓库状态比较把新增测试信号与环境失败分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有普通仓库的基准构造与噪声分责 |
| [ImagineNav++: Prompting Vision-Language Models as Embodied Navigator through Scene Imagination](https://arxiv.org/abs/2512.17435v1) | 2025-12-22 | 旧家族重要修订：按观察年龄和相邻相似度保代表真帧，近期密、远期疏；不重复评分 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26 实际观察的分龄关键帧](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Learning What to Write: Write-Gated KV for Efficient Long-Context Inference](https://arxiv.org/abs/2512.17452v1) | 2025-12-22 | 近期全存，年龄到期再判断写入长期 KV，区别于只少读或事后淘汰；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45 进入持久层前准入](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Zero-Shot Recognition of Dysarthric Speech Using Commercial Automatic Speech Recognition and Multimodal Large Language Models](https://arxiv.org/abs/2512.17474v1) | 2025-12-22 | 同一逐字转写指示对不同 ASR/MMLM 的效果方向可能相反；2 + 1 + 2 = 5 | 标准完成 | 仅报告：配对转写接口反侧，不引申领域安全 |
| [GroundingME: Exposing the Visual Grounding Gap in MLLMs through Multi-Dimensional Evaluation](https://arxiv.org/abs/2512.17495v1) | 2025-12-22 | 视觉定位评测加入无匹配项，防止强行输出框得分；2 + 1 + 2 = 5 | 深入完成 | 仅报告：所测定位基准的无匹配测量纠错 |
| [Robust-R1: Degradation-Aware Reasoning for Robust Visual Understanding](https://arxiv.org/abs/2512.17532v1) | 2025-12-22 | 把图像退化感知与生成长度目标分开，检查是否真的减少无效推理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测退化集中的长度与质量取舍 |
| [When De-noising Hurts: A Systematic Study of Speech Enhancement Effects on Modern Medical ASR Systems](https://arxiv.org/abs/2512.17562v1) | 2025-12-22 | 配对音频反例：减噪预处理可能降低 ASR 表现；3 + 1 + 2 = 6 | 深入完成 | 仅报告：成对预处理和识别器的局部反例 |
| [Kinematics-Aware Diffusion Policy with Consistent 3D Observation and Action Space for Whole-Arm Robotic Manipulation](https://arxiv.org/abs/2512.17568v1) | 2025-12-22 | 观测与全臂动作共用三维坐标，加入运动学约束再解逆运动学；2 + 2 + 2 = 6 | 标准完成 | 仅报告：全臂控制任务的表示替代与几何成本 |
| [GreedySnake: Accelerating SSD-Offloaded LLM Training with Efficient Scheduling and Optimizer Step Overlapping](https://arxiv.org/abs/2512.17570v1) | 2025-12-22 | SSD 卸载按层处理微批；上一轮更新须在下一轮该层消费前完成；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-ZERO`，[Ch39 跨轮更新资格](../../../../books/part-04-training-system/39-zero.md) |
| [Enabling Disaggregated Multi-Stage MLLM Inference via GPU-Internal Scheduling and Resource Sharing](https://arxiv.org/abs/2512.17574v1) | 2025-12-22 | 保留视觉编码、prefill、decode 的逻辑边界，以分时及共驻替代三份独立 GPU 池；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION`，[Ch55 E/P/D 逻辑边界及物理共址](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Torrent: A Distributed DMA for Efficient and Flexible Point-to-Multipoint Data Movement](https://arxiv.org/abs/2512.17589v1) | 2025-12-22 | NoC 仍点对点，把复制放在端点 DMA，用拓扑顺序及设置成本换共享数据路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：片上 AXI 搬运对照，不改训练网络或 GPU 路径 |
| [Sharing Knowledge without Sharing Data: Stitches can improve ensembles of disjointly trained models](https://arxiv.org/abs/2512.17592v1) | 2025-12-22 | 不能联合原数据时，用冻结模型的中间激活接口补充集成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结双模型二元任务的协作替代 |
| [HeadHunt-VAD: Hunting Robust Anomaly-Sensitive Heads in MLLM for Tuning-Free Video Anomaly Detection](https://arxiv.org/abs/2512.17601v1) | 2025-12-22 | 冻结多模态骨干的头特征可替文本解码作局部视频异常读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两数据集上的冻结骨干局部读出 |
| [Simulstream: Open-Source Toolkit for Evaluation and Demonstration of Streaming Speech-to-Text Translation Systems](https://arxiv.org/abs/2512.17648v1) | 2025-12-22 | 流式翻译评价统一记录修订、时延和全文质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测流式翻译协议的评价对照 |
| [When the Gold Standard isn't Necessarily Standard: Challenges of Evaluating the Translation of User-Generated Content](https://arxiv.org/abs/2512.17738v1) | 2025-12-22 | 相同翻译受参考文本的规范化策略影响，提示对齐不等能力提高；2 + 1 + 2 = 5 | 深入完成 | 仅报告：所测非标语料的参考口径反例 |
| [DEER: A Comprehensive and Reliable Benchmark for Deep-Research Expert Reports](https://arxiv.org/abs/2512.17776v1) | 2025-12-22 | 整篇报告无显式引用的命题也入核，并追踪继承来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专家报告样本中的 claim 与证据回溯边界 |
| [Planning as Descent: Goal-Conditioned Latent Trajectory Synthesis in Learned Energy Landscapes](https://arxiv.org/abs/2512.17846v1) | 2025-12-22 | 训练时复用推理时的 latent 能量下降，收窄采样与规划失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟规划的训练容量和预算对照 |
| [InfSplign: Inference-Time Spatial Alignment of Text-to-Image Diffusion Models](https://arxiv.org/abs/2512.17851v1) | 2025-12-22 | 将局部物体出现与相对布局的注意力代理反馈给扩散采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两对象和所测扩散架构的推理引导 |
| [InSPECT: Invariant Spectral Features Preservation of Diffusion Models](https://arxiv.org/abs/2512.17873v1) | 2025-12-22 | 改变扩散的终点谱而非只改训练后采样步数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测目标谱和预算下的训练取舍 |
| [Visually Prompted Benchmarks Are Surprisingly Fragile](https://arxiv.org/abs/2512.17875v1) | 2025-12-22 | 同一题的视觉标记、输入编码和抽样均须保 provenance，不能互作对照；3 + 1 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 标注、编码与抽样分责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Dexterous World Models](https://arxiv.org/abs/2512.17907v1) | 2025-12-22 | 把手网格动作条件与静态场景渲染分开，用预测视频做局部候选比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测渲染条件下的候选评分代理 |
| [Both Semantics and Reconstruction Matter: Making Representation Encoders Ready for Text-to-Image Generation and Editing](https://arxiv.org/abs/2512.17909v1) | 2025-12-22 | 语义和像素重建并非同一 latent 目标，较大通道可损害生成或编辑；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 按消费者分配信息与容量](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量) |

新增 arXiv 行的日期是唯一 exact v1 Submitted 经历史日程约束、再与 arXiv 登记方的 findable DOI 原值组合所得公告自然日；非全球首次公开的自动断言。具体旧稿、替代版本及日期缺口按[作者原件表](../_sources/daily-20251223/REPAIR_20261121.md)和 §5 分责。

## 4. 证据与知识整合

以下四段为原报告冻结证据，描述当时的范围；其“尚无可采用命题”不涵盖后续按补充窗口确认的候选。

目前尚无可采用的确定本窗命题，不将日期隔离当“已有覆盖”或“仅报告”。[必要局部与改判](../_sources/daily-20251223/NECESSARY_ADMISSION.md)列42个v1精确位置与支持边界，不把完整题摘称Evidence完成。PTTA实际N=2/4/8/12反侧撤回原成熟适配关闭初判；UI schema稿保留typed decoding机制但明确消融为draft placeholders；20677的角色扮演/作者明称fabricated文本不授真实隐藏目标或外泄，关闭理由是实际正文而非日期失败。

安全局部已处理unlearning surrogate metric、LoRA backdoor、跨环境长链攻击、guardrail分母、watermark传播、graph detector及RL生成/训练提示干预；不授真实安全保证。日期未定的potential保持原增量，不评分，不采用到本窗Books。MiniMax[固定初始卡](https://huggingface.co/MiniMaxAI/MiniMax-M2.1/raw/1aeff0e74785fbc01aa9b0e2e1ca03d40c1be9f2/README.md)的Octo单违例失败、VIBE运行交互验证与Terminal配置差异由Feynman实际核验；VIBE仅公开prompts而rubric/verifier/sandbox未公开的界限保留。固定SHA证明所读内容身份，不证明23窗口已公开，不能把current或固定卡补为窗内协议。

两项误排定点修正：VizDefender18853v1 §4.2.2/4.3.2/附录D.2的组件定位与缺原图/上下文时方法、意图误判，是评价边界而非只有传统水印应用；19228v1 IV-B4/TableII、V-B3/TableVI、VI中同模型不同语料的局部execution退步，反驳代码专长必然迁移文档属性任务。root复用Feynman同身份/窄命题实际必要原源层，已同步逐项potential，未声称root读全文。前者不授变化即攻击意图或水印安全，后者预算未统一，不授纯语料因果、普遍排序或新SFT算法；两者均保留首公开缺口，不评分、无Books。

具体Books差额：[TRAIN-RLHF条件提案](../_sources/daily-20251223/BOOKS_CONDITIONAL_DELTA.md)已对读[Ch31](../../../../books/part-04-training-system/31-rlhf.md)“Sequence reward 与 token updates”及相邻Ch30/32。已有proxy/数值mismatch并不覆盖故意改变generation/train prompt但reward不变的干预；给出精确v1位置与局部替换草案。日期隔离下不请求当前写入、不冒称整合，root仅在日期/Evidence成立后协调。

### [GLM-4.7](https://z.ai/blog/glm-4.7)

[官方发布说明](https://docs.z.ai/release-notes/new-released)确认 Dec 22；同事件发布正文的 Preserved Thinking 与 Turn-level Thinking 说明及评测脚注由[既有单篇原始审阅 §1–2](../_sources/daily-20251223/SUP_GLM_SOURCE_20261015.md)保留。复用该发布版证据，不把后来[接口指南](https://docs.z.ai/guides/capabilities/thinking-mode)的具体默认值当作 2025 年合同，也不把 GLM-4.5 已有的 Interleaved Thinking 算作新增。

短任务只保留回答和工具结果仍合理；长轨迹要分开决定是否回送前轮推理、是否生成本轮新推理。采用条件是保持来源轮次、顺序及模型/模板身份，分别验收两开关；前轮错误和敏感派生内容可能持续进入输入，也需计入窗口和 KV 成本。关闭新推理不等于清除旧状态，不兼容或质量回退时应回到普通历史、原文回读和独立验收。厂商整模型成绩及不同领域评测配置不能隔离单开关收益；机制独立对照、硬件精度、并发及总成本为 Not Disclosed，不授净省费、缓存命中或安全保证。

该分责已实际整合至 `AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) 的可编辑 trace 与公开承诺边界之间，[原写后复核 §10](../_sources/daily-20251223/SUP_INDEPENDENT_20261015.md)与[root 实际接纳 §2](../_sources/daily-20251223/ROOT_REVIEW_20261015.md#2-实际正文-post-接纳并释放)有效。本轮只补同题同 URL 的报告证据，不重复写书或把旧日级裁决当作本轮验收。

以下均为精确 v1 的必要结果、反侧及采用条件；完整首批、次批与标准证据分别见[作者 §3、§7–9](../_sources/daily-20251223/REPAIR_20261121.md)，原有效安全限制继续保留。除非具体写明，全文或系统成本未实证，当前正文未运行模型、外部代码、攻击或复现实验。

### [4D-RGPT: Toward Region-level 4D Understanding via Perceptual Distillation](https://arxiv.org/abs/2512.17012v1)

[精确正文](https://arxiv.org/html/2512.17012v1)：§4.2、§6.1/6.3 Tables4–5：以 latent 和显式几何双支监督 NVILA-Lite-8B。4D-SFT、拼接、位置编码为同数据局部对照，后两者需在线 teacher；蒸馏不需在线几何模块但增加训练费用。STI/区域问答不证明度量恢复，部署显存/并发/墙钟未独测，保作这条蒸馏路径的受限对照。

### [Infinite-Homography as Robust Conditioning for Camera-Controlled Video Generation](https://arxiv.org/abs/2512.17040v1)

[精确正文](https://arxiv.org/html/2512.17040v1)：§4.1/§5.1/5.4 Table3：姿态/内参决定对初始 latent 的无限远单应变换，残余由冻结 Wan2.1 外的相机编码和注意力学习；相对于估深重投影减少一种误差传递，不恢复真实深度。主 81 帧和消融 41 帧用不同分辨率/预算（各四 H100）；旋转和内参增广按累加实验，遮挡与真实场景泛化未闭。

### [Dynamic Tool Dependency Retrieval for Efficient Function Calling](https://arxiv.org/abs/2512.17052v1)

[精确正文](https://arxiv.org/html/2512.17052v1)：§4–6：query+已调用轨迹形成显式依赖聚类或小分类器的动态 shortlist；与静态、末工具、BM25 比四类数据、多骨干，Qwen3 小模型获益但部分域只持平、低依赖域有限。预测到达终止工具对指标有影响；离线 FSA/FCA 不保证工具真实 effect 或权限；编码、逐轮检索与漏召回是成本。 现有 Ch78 的 AutoTool 已以真实已执行前缀给出下一工具提案，Discovery Frontier 可在下一步修订且不授权限；此处只补另一套离线对照。

### [Bandwidth-Efficient Adaptive Mixture-of-Experts via Low-Rank Compensation](https://arxiv.org/abs/2512.17073v1)

[精确正文](https://arxiv.org/html/2512.17073v1)：§3.1–2、§4.1–4.4/Figs7–8/T2：HQQ 低比特底座，离线依峰度启发式分配 rank，在线给已激活专家按权重选 top-n 恢复 INT3 残差。Mixtral/DeepSeekMoE 测得较平坦路由的模型多补几位恢复更明显，但跨模型 rank/配置不同，不能归成路由平坦的单因果。WikiText2/少样本质量与 H100/DDR 场景分开，NDP 是仿真；不授真实部署收益。Ch49 写的是固定路由内的条件补偿，不重写路由策略。

### [Taming the Memory Footprint Crisis: System Design for Production Diffusion LLM Serving](https://arxiv.org/abs/2512.17077v1)

[精确正文](https://arxiv.org/html/2512.17077v1)：§3、§4.2–5、§6.1/6.2/6.6、§7 区分整序列刷新和块内查询；投影沿待投影的 token 轴分块，每块计算完整词表 logits，不把词表切开独立采样。LLaDA-8B-Instruct/FP16、单 4090/L40S、定 256 输出及步数，性能和 HumanEval/GSM8K 质量各有不同对照；L40S 3.12 倍对 Sparse 不对最快 Fast，max−min 不是 p95。当前步放得下不保证未来多个刷新同时发生也放得下。Ch46 在扩散状态批处理段补两个预算，未采用硬 SLO 或生产容量承诺。

### [Can Large Reasoning Models Improve Accuracy on Mathematical Tasks Using Flawed Thinking?](https://arxiv.org/abs/2512.17079v1)

[精确正文](https://arxiv.org/html/2512.17079v1)：§3.2–3.4、§4.2/4.3、§5.1：Qwen3-4B、GRPO/LoRA、150 steps/每题两样本、相同终局奖励；人为单错前缀的 mixed 模型干净约41%、扰动24% vs 干净RL 19%，未调基座20%。100题误差宽、合成单错误与真实连续错误不同，不把有限差额当统计保证或新 GRPO 算法。

### [When F1 Fails: Granularity-Aware Evaluation for Dialogue Topic Segmentation](https://arxiv.org/abs/2512.17083v1)

[精确正文](https://arxiv.org/html/2512.17083v1)：§5.1/§6/§7.1 Table3、§8、§10：先给相邻窗口分数、再设最小间隔选择边界；TextTiling、CSM、规则等在两个有代表对照的标注集上，高 purity 可伴过分切分，朴素定期切分在密度匹配时反而接近。purity/coverage 仍依赖同套 gold、无独立 coherence 真值和置信区间，仅作分段评测反例。

### [Learning to Plan, Planning to Learn: Adaptive Hierarchical RL-MPC for Sample-Efficient Decision Making](https://arxiv.org/abs/2512.17091v1)

[精确正文](https://arxiv.org/html/2512.17091v1)：§4.1/4.3–4.4、§5.2 Table2：RL 建议 MPPI，规划数据参与 value update；模型偏差使虚拟样本越多未必越好。Acrobot 近似同终点、Lunar Lander 固定比例优、赛车的适应比例训练步改善；50 episode 对照非50次独立训练。求解、并行采样和 critic ensemble 都花算力，未验证真实执行安全或端到端净时延。

### [Reinforcement Learning for Self-Improving Agent with Skill Library](https://arxiv.org/abs/2512.17102v1)

[精确正文](https://arxiv.org/html/2512.17102v1)：§3.2.2–3.2.3/§4.1/4.4 Table2/限制：训练两项同场景任务，后任务真实用且成功才给复用奖励；与空库相比，带库提高所测各阶段的 SGC 并减少步数和 token；未训练 agent 带库时 TGC 反降（30.7 对 34.7）。AppWorld 单环境、同场景构链和额外 rollout/外库费用，不能把相关使用当独立因果或任意跨任务技能保真。

### [Atom: Efficient On-Device Video-Language Pipelines Through Modular Reuse](https://arxiv.org/abs/2512.17108v1)

[精确正文](https://arxiv.org/html/2512.17108v1)：§3.1–3.3/§5.1–3 Tables2–3：CLIP-ViT/L-14、Llama 3.2-1B、MiniLM，Pixel/Samsung 上成对流程有加载摊销和短流程时延改善；多任务共享 decoder 不等专用模型质量，作者报告召回/CIDEr 局部退步，分量成本与全部设备内存应分开。仅限边缘小模型与测得视频流水线，不授额外任务常驻成本为零。

### [Bridging Training and Merging Through Momentum-Aware Optimization](https://arxiv.org/abs/2512.17109v1)

[精确正文](https://arxiv.org/html/2512.17109v1)：§3.1/§4.3/4.4.4 Tables2/8：同底座 BERT-base 的四个 GLUE 专家对比 Task Arithmetic/TIES/DARE 等；额外跟踪曲率、saliency 与初始参数有费用，GPT-2 124M/FineWeb 独立测量比 AdamW 吞吐降、峰值内存升，不能从合并分数推任意 rank 收敛或同大模型全生命周期净省。

### [The Effect of Negation on CLIP in Medical Imaging: Limitations of Contrastive Language-Image Pretraining](https://arxiv.org/abs/2512.17121v1)

[精确正文](https://arxiv.org/html/2512.17121v1)：§3.2–3.3/§5.1/5.4：CheXagent 文本塔、标准批内负例 vs 加相反提示/图像，70 图、top-10 上否定改善而正例有退步。既有 CoN-CLIP 目标不算新算法；归纳仅限语言条件检索控制，不评价临床诊断，少量配对和注意力读出不证明通用否定处理。 70 张图、99 条 prompts 和前十邻居是不同分母，仅评价配对检索。

### [TCDE: Topic-Centric Dual Expansion of Queries and Documents with Large Language Models for Information Retrieval](https://arxiv.org/abs/2512.17164v1)

[精确正文](https://arxiv.org/html/2512.17164v1)：§3.1–3.3/§4.1/4.4–5：生成子题伪文档和语料主题句，再拼入两端索引；TREC DL/MS MARCO/BEIR 的 BM25/向量与两侧单独消融，双向不是每个数据集/指标均赢；生成/索引/在线 query 调用都有成本，同检索分数不等下游生成可靠。

### [ABE-CLIP: Training-Free Attribute Binding Enhancement for Compositional Image-Text Matching](https://arxiv.org/abs/2512.17178v1)

[精确正文](https://arxiv.org/html/2512.17178v1)：§3.1–3.3、§4.1/4.2.3 Fig5：CLIP/FG-CLIP 上分离对象/属性短语精化与 token-patch 配对，ARO-A/ABC-6K 增益明显而 SugarCrepe 只用局部一项近乎不变；额外相似度和评估样本人群不保证实例定位或检索延迟。

### [Anatomical Region-Guided Contrastive Decoding: A Plug-and-Play Strategy for Mitigating Hallucinations in Medical VLMs](https://arxiv.org/abs/2512.17189v1)

[精确正文](https://arxiv.org/html/2512.17189v1)：§3 方法/§4 实施/§5 消融 Fig3：Phi-3.5-Vision 的原分支和区域分支在 token/attention/logit 作用，3090/BF16、LoRA 适配与零样本分别评价；部分 250 例由 GPT-4o 分类不是人类金标准。成本包括区域推断与双分支，遮罩错会损伤外围证据；不采用医疗准确/安全保证。

### [MMRAG-RFT: Two-stage Reinforcement Fine-tuning for Explainable Multi-modal Retrieval-augmented Generation](https://arxiv.org/abs/2512.17194v1)

[精确正文](https://arxiv.org/html/2512.17194v1)：§3 方法/§4 Tables3等：同 Qwen2.5-VL 骨干做粗筛及精排+生成，附候选证据输出；WebQA/MultiModalQA，3B Mini-WebQA 消融与7B主设置分开，BF16/LoRA/G=4。删除阶段改变候选和训练量，报告出的推理不等因果可解释或生产 RAG 成本更低。

### [Reasoning Palette: Modulating Reasoning via Latent Contextualization for Controllable Exploration for (V)LMs](https://arxiv.org/abs/2512.17206v1)

[精确正文](https://arxiv.org/html/2512.17206v1)：§3.2–3.4/§4.1–4.2 Table3：VAE 从问题-解答表征学潜变量，解码前缀；Qwen3-1.7/4/8B 的 GRPO/RLOO 数学对照有若干任务反退，平均正幅不等稳定策略语义。要支付 VAE、SFT 冷启动、前缀与采样，缺少跨模型和相同总费用的泛化证据。

### [Mindscape-Aware Retrieval Augmented Generation for Improved Long Context Understanding](https://arxiv.org/abs/2512.17220v1)

[精确正文](https://arxiv.org/html/2512.17220v1)：§3.2/3.3.1/§5.2.2/5.5/限制：层级摘要支持跨段检索与回答；NarrativeQA 20 书银标签校验与 summary/provider 选择消融支持局部收益。RoI 依赖全局摘要重建、可能错总括内容且动态文档过期；不推断更少输入 token 抵过预处理、LLM 标注与原证复核。

### [DAVE: A VLM Vision Encoder for Document Understanding and Web Agents](https://arxiv.org/abs/2512.17221v1)

[精确正文](https://arxiv.org/html/2512.17221v1)：§3.2–3.3、§4.1/§5.4/§7：先文档/网页 SSL，分别和不同 decoder 联训，再学合并系数，配合通用视觉蒸馏；无合并、平均/Fisher/学系数在 doc/web 测得差异，合并需额外训练和拟合。仅支持所测 decoder/分布，不证明任意架构兼容。

### [Learning When to Look: A Disentangled Curriculum for Strategic Perception in Multimodal Reasoning](https://arxiv.org/abs/2512.17227v1)

[精确正文](https://arxiv.org/html/2512.17227v1)：§3.1–3.2.1/§4.1/4.6.3 Table10：文本推理 SFT 后才视觉扎根，RL 将句级信号和观测动作配对；同冷启动有/无奖励的四视觉推理数据比较，8 H100、5 SFT epochs 与2 RL epochs。措辞是潜在代理，不证明看见/因果或预算公平全覆盖；保标注、多阶段训练及失配费用。

### [Video Detective: Seek Critical Clues Recurrently to Answer Question from Long Videos](https://arxiv.org/abs/2512.17229v1)

[精确正文](https://arxiv.org/html/2512.17229v1)：§3.2/§5.1/5.4–5.5：每段问题与可学记忆一并输入，与 LoRA/LongVA/LongLLaVA 比时延、内存及线索分数。1fps 一小时是作者操作点，不等实时全帧或任意问题可追溯；较强压缩损失质量，换问题的旧表示不可假定可重用；训练、解码与原片回读另计。

### [Accelerating Multi-modal LLM Gaming Performance via Input Prediction and Mishit Correction](https://arxiv.org/abs/2512.17250v1)

[精确正文](https://arxiv.org/html/2512.17250v1)：§5.1–3 与 §6 Figs6–9 实为 TD-MPC2/DMC Humanoid-Walk；真实当前观测编码与该动作槽的预测 latent 比偏差，小偏差用蒸馏控制残差，大偏差清掉未执行队列。500 步实验规划调用 500→282、报告约省 9ms/步，回报 935→869；三步预测和特定仿真不授权真实控制或实时安全。Ch26 在按时钟舍弃过期动作之后补状态复验条件。

### [Mitty: Diffusion-based Human-to-Robot Video Generation](https://arxiv.org/abs/2512.17253v1)

[精确正文](https://arxiv.org/html/2512.17253v1)：§3.2、§4.1/4.6 Table2、§5：人类 latent 不加噪，与机器人待去噪 latent 双向对齐；5B、两个数据集分别训练优于混合，拿走视频比拿走文本损失更大。视频中的专家评定成功不是控制和真实机器人闭环；配对合成与推理费用限制迁移。

### [Verifiability-First Agents: Provable Observability and Lightweight Audit Agents for Controlling Autonomous LLM Systems](https://arxiv.org/abs/2512.17259v1)

[精确正文](https://arxiv.org/pdf/2512.17259v1)：exact-v1 PDF Methodology / Results / Tables1–2：签名回执只支持经过受信执行接口的观察，不能证明内部意图；轻量审核与独立控制器分别提出警报与执行处置。150 episode、A100/40 核/7–13B，模型、事件人口未细分；正文 heuristic 检测改善 12.4% 与 Table1 的 21.8→11.9s 不合，处置约6秒/FPR<7% 又分别与 9.2s/9% 冲突。不采用倍率或安全保证，只保测量责任的窄区分。

### [Scalable Distributed Vector Search via Accuracy Preserving Index Construction](https://arxiv.org/abs/2512.17264v1)

[精确正文](https://arxiv.org/html/2512.17264v1)：§3.2–3.3、§4.1–4.3、§5.1–5.6：粗分区增加局部读，细分区增加跨 shard 通信。本法在经验折点分片，再对子层中心递归直至根可驻单机；上层剪漏不能由下层补回。固定约 Recall@5=0.9、Lsv3/NVMe 的 46 节点 8B 实测与 1T 模拟分责；闭源对照部分重实现。Ch76 加的是构造粒度/检索层条件，不是固定密度定理、流更新保证或 RAG 答案质量。

### [AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators](https://arxiv.org/abs/2512.17267v1)

[精确正文](https://arxiv.org/html/2512.17267v1)：§3/§4.1–4.6/§5/限制：MetricBank、生成 rubric 与 regression 在五任务与单 judge 特定对照，配对检查正确性扰动/稳定性；高 P 低 N、模型换代退化、人工分布与代理 reward 不包价值。生成、候选评估、标注成本不能忽略；不授独立 evaluator 或可靠自动奖赏保证。

### [Understanding Generalization in Role-Playing Models via Information Theory](https://arxiv.org/abs/2512.17270v1)

[精确正文](https://arxiv.org/html/2512.17270v1)：§3.2–3.4、§4.1–4.2/限制：R-EMID 用中间推理条件估计响应分布；Qwen3-4B/Llama3-8B 的 SFT/数据增强/GRPO 家族比较，受估计器与角色任务影响。额外推理有成本，上界不紧，不把分数当普遍的跨角色风险认证。

### [ProCache: Constraint-Aware Feature Caching with Selective Computation for Diffusion Transformer Acceleration](https://arxiv.org/abs/2512.17298v1)

[精确正文](https://arxiv.org/html/2512.17298v1)：§3.2–3.3/§4.1/4.4 Table4：非均匀 schedule 离线搜索，深层/重点 token 少量重算；PixArt-α/DiT-XL/2/FLUX 的步数、分辨率和评估人口不得拼接。加重算质量改善但略慢；搜索与分布/模型重校计费，不授无损或任意服务 SLO。

### [EMAG: Self-Rectifying Diffusion Sampling with Exponential Moving Average Guidance](https://arxiv.org/abs/2512.17303v1)

[精确正文](https://arxiv.org/html/2512.17303v1)：§3.4.1–3.4.2、§4.1–4.3/§6：短 EMA 代替任一固定弱分支，DiT-XL/2 ImageNet 与 SD3 COCO 的引导消融；各自 DDIM 250 与 FlowMatch 26 步及分辨率，不能混合。计算/维护 attention 统计与额外前向有费，偏好/感知指标不授视频等领域或安全保证。

### [Deep But Reliable: Advancing Multi-turn Reasoning for Thinking with Images](https://arxiv.org/abs/2512.17306v1)

[精确正文](https://arxiv.org/html/2512.17306v1)：§3.3、§4.1/4.3 Table2：高分辨率视觉问答中不做 SFT 在难集明显退、易集可不用工具，进一步用探索不足的错误轨迹调节奖励。有限数据/合成轨迹不能因多步推理就认为修复每类错或最省工具；工具、生成与验证均付费。

### [CodeDance: A Dynamic Tool-integrated MLLM for Executable Visual Reasoning](https://arxiv.org/abs/2512.17312v1)

[精确正文](https://arxiv.org/html/2512.17312v1)：§3.1–3.2、§4.1/4.3/4.4 Table3/§5：执行式视觉工具与原固定 schema 对照、工具频次/奖励消融；只终局会少用，逐次正奖励会过用。迁移个案不代普遍正确性，含合成监督、完整交互/执行和安全边界成本，不涉及攻击或实际外部操作。

### [EMMA: Concept Erasure Benchmark with Comprehensive Semantic Metrics and Diverse Categories](https://arxiv.org/abs/2512.17320v1)

[精确正文](https://arxiv.org/html/2512.17320v1)：§3.2、§4.1/4.3、§5 只取防御性测量。v1 的 12 个指标、五域五方法把目标检出与非目标相似概念/一般质量分开；代理过于依赖类别、样本分母及原模型，低检出不是删除、隐私或治理保证。Ch72 Concept-level Suppression 已分开目标行为、良性近邻和独立恢复评价，无新段。

### [Task Schema and Binding: A Double Dissociation Study of In-Context Learning](https://arxiv.org/abs/2512.17325v1)

[精确正文](https://arxiv.org/html/2512.17325v1)：§3.2–3.4/§4.2/§5：所测 activation patch 中晚 MLP 的类别迁移与 residual 的映射转移不同；固定任务模板、预选层、依赖实际 prior 测度，排名相关差在 N=24 子集不显著。实验支持表中局部现象，不等精确分离全架构、普遍 ICL 因果理论或无需示例。

### [UCoder: Unsupervised Code Generation by Internal Probing of Large Language Models](https://arxiv.org/abs/2512.17385v1)

[精确正文](https://arxiv.org/html/2512.17385v1)：§2.2–2.4/§3.3/§4.3 Table3/限制：随机、最大输出簇、低 PPL、成功阈值对照，主要 Python，处理每题 128 候选成本大，迭代出现某些任务反退。自造 tests 和一致输出可共错，不签工程规范、安全或绝对正确。

### [CIFE: Code Instruction-Following Evaluation](https://arxiv.org/abs/2512.17387v1)

[精确正文](https://arxiv.org/html/2512.17387v1)：§4.4/§5/§7 Table1/限制：同 1000 Python 任务在功能与原子约束双侧评分，soft 明显优于 strict；功能主要由评审而非完整执行、人核只抽样。约束计数、任务难度和 judge 版本要保留，不把软分数或安全分类标签当实际安全。

### [SWE-Bench++: A Framework for the Scalable Generation of Software Engineering Benchmarks from Open-Source Repositories](https://arxiv.org/abs/2512.17419v1)

[精确正文](https://arxiv.org/html/2512.17419v1)：§3.3–3.4/§4.1/§5：分别基线、只加入测试的基线、完整变更的执行输出筛选生成基准；11,133 可用实例由 137,048 初始 PR 筛出、多语言成功率不同，平均处理约67分钟。开发者测试稀疏、judge 和环境导致选择偏差；可复现测试不保证业务/维护性或历史无污染。

### [ImagineNav++: Prompting Vision-Language Models as Embodied Navigator through Scene Imagination](https://arxiv.org/abs/2512.17435v1)

[精确正文](https://arxiv.org/html/2512.17435v1)：旧 [ImagineNav v1](https://arxiv.org/html/2410.09874v1) §3 已有合成视点、VLM 选择与 PointNav；本日只审新 §III-C/III-D、§IV-G Table V。分段内保最接近特征中心的真实观察，远段剩余可继续增长。HM3D 无历史与全量 SR 都是 56.0，统一阈值为 65.0/58.3 帧，分龄为 67.0/21.8 帧；不是等帧数因果，不授真实导航、无限历史或低墙钟。Ch26 的 NavForesee 与 D3D-VLP 中间新增历史组织分支，生成提案和真实证据不混。

### [Learning What to Write: Write-Gated KV for Efficient Long-Context Inference](https://arxiv.org/abs/2512.17452v1)

[精确正文](https://arxiv.org/html/2512.17452v1)：§2.2–3.3、§4.2–4.3、§5.1–4/Figs7–9：各层各 head 学 pre/post-RoPE K 门；prefill 的旧位置只把过门的项放入全局池，decode 新项均写 local ring，超龄再按 gate 晋升。冻结 Llama 3.1 8B，32k HELMET/14 任务质量和 H200/单请求 200k–500k 运行模拟不同，不把长串测试当质量或长期硬总预算；非齐页、copy、训练和回读均有费用。Ch45 把写入前的持久层准入与现有读/保留/淘汰分开。

### [Zero-Shot Recognition of Dysarthric Speech Using Commercial Automatic Speech Recognition and Multimodal Large Language Models](https://arxiv.org/abs/2512.17474v1)

[精确正文](https://arxiv.org/pdf/2512.17474v1)：exact-v1 PDF §3.1–3.4/§4.3 Table4/§5.3：TORGO 736 语句、8 人，四传统 ASR 与四 MLLM，仅后四有逐请求提示成对。GPT-4o 的 WER 在重度配对切片下降 7.36 个百分点，但轻度切片上升，Flash 重度退步、Pro 的词率差异不显著且语义分亦受损。API 默认、单次采样、英语单数据及语义代理不能外推机制或临床用途，不采推荐阈值。

### [GroundingME: Exposing the Visual Grounding Gap in MLLMs through Multi-Dimensional Evaluation](https://arxiv.org/abs/2512.17495v1)

[精确正文](https://arxiv.org/html/2512.17495v1)：§3/§4.2/4.3.2、§5.3：1005 条视觉定位任务四类、统一提示和 IoU 条件；正例定位与无法定位的拒答差异大，RefCOCOg 正负总量控制的 SFT 改善特定拒答口径。合成负例和 prompt/output schema 都影响指标，不能用训练后拒答百分比认证可靠拒答或上线安全。

### [Robust-R1: Degradation-Aware Reasoning for Robust Visual Understanding](https://arxiv.org/abs/2512.17532v1)

[精确正文](https://arxiv.org/html/2512.17532v1)：§3.2–3.3/§5.1–3 Table3：基于合成退化强度标注的结构化监督，与去链及去奖励消融；强退化处简单适配失效，长度按参考推理塑形，不测真实识别出的最优预算。训练、拟合/对照 token 及推理时限不可由局部分数倒推。

### [When De-noising Hurts: A Systematic Study of Speech Enhancement Effects on Modern Medical ASR Systems](https://arxiv.org/abs/2512.17562v1)

[精确正文](https://arxiv.org/html/2512.17562v1)：§3.2–3.5/§4.2/§5.1：同 500 条语音和人工噪声，直接输入 vs 单 MetricGAN-plus-voicebank，四种 ASR 的受测条件语义 WER 均变差。噪声合成、单增强器与域内转写归一，不能声称所有降噪有害，仍应按原声/预处理配对验收。附加预处理和模型/API费用，全流程时延未证。

### [Kinematics-Aware Diffusion Policy with Consistent 3D Observation and Action Space for Whole-Arm Robotic Manipulation](https://arxiv.org/abs/2512.17568v1)

[精确正文](https://arxiv.org/html/2512.17568v1)：§IV/§V-C Fig4/§VI：与仅末端/原关节表达和无约束的点位生成比较；加入运动学时平均 IK 残差降，任务局部增益较小。动作点可由某组关节达到不是路径无碰、动态稳定或实机风险保证；扩散、IK求解与成功任务测试费用分列。

### [GreedySnake: Accelerating SSD-Offloaded LLM Training with Efficient Scheduling and Optimizer Step Overlapping](https://arxiv.org/abs/2512.17570v1)

[精确正文](https://arxiv.org/html/2512.17570v1)：§3.4、§4.1/4.3–4.4、§6.1–5/Figs10–13：层主序摊销权重/梯度 I/O，换 activation checkpoint 搬运。只复用已被最后消费者用完的旧参数或 activation 主机缓冲，并在下轮该层用前完成新权重；全局范数/裁剪、溢出及 optimizer 更新资格仍须等全局。GPT 30/65/175B、A5000/A100 及不同 SSD/主机对照，延迟更新改变饱和点而非相同大 batch 的饱和吞吐。Ch39 落实际生命周期，不认证恢复等价或整栈倍率。

### [Enabling Disaggregated Multi-Stage MLLM Inference via GPU-Internal Scheduling and Resource Sharing](https://arxiv.org/abs/2512.17574v1)

[精确正文](https://arxiv.org/html/2512.17574v1)：§2.3/Fig6、§4.1–5、§6/T1–3、§7：encode 与 prefill 在同进程按经验预算分块、串行执行；独立进程 decode 异步共驻，状态交接有不同载荷。FlashCodec 在长视频同时改解码，短视频对照固定 decord；224px 负载 vLLM-S 达标更好，物理拆分保持最好 P99 TBT。Qwen2.5-VL-32B/InternVL3-38B、不同 TP/DP 和 SLO 不合并。Ch55 只加保逻辑边界的共驻分支，不许推出无干扰、硬时限或无限池共享。

### [Torrent: A Distributed DMA for Efficient and Flexible Point-to-Multipoint Data Movement](https://arxiv.org/abs/2512.17589v1)

[精确正文](https://arxiv.org/html/2512.17589v1)：§III-A/D、§IV-C–F：所有端点准备后逐跳存转，配置随端点增加，无优化链在所测拓扑比路由器 multicast 走更多路径。Versal VPK180 3×3 只有一个完整 GeMM，测 DeepSeek-V3 提取的单头 attention 和 MLA 搬运；对 XDMA 的增益同时来自多维布局与链路，16nm 是另做综合。该结果不改 GPU、多机通信或端到端推理设计。

### [Sharing Knowledge without Sharing Data: Stitches can improve ensembles of disjointly trained models](https://arxiv.org/abs/2512.17592v1)

[精确正文](https://arxiv.org/html/2512.17592v1)：§3/§4.4/§5.2/§6：在冻结的两个 nnUNet 上训练翻译中间表示的 stitch，再与单模型、简单集成、联合/联邦基线比较两个数据对，分别考察各方留出集；加组合可改善单域外而非每域单调优，联邦/合并数据仍是可行强基线。需本地样本、额外训练/前向，单类二元分割不授多任务、隐私或线上净收益。

### [HeadHunt-VAD: Hunting Robust Anomaly-Sensitive Heads in MLLM for Tuning-Free Video Anomaly Detection](https://arxiv.org/abs/2512.17601v1)

[精确正文](https://arxiv.org/html/2512.17601v1)：§方法 Robust Head Selection/§实验效率与消融：按多提示一致性选 head，再训轻量读出与时间定位；相对文本生成减少开销，但需要少样本校准，不等无训练或真实事件因果。视觉阈值、标注、预训练与域漂移均限制检测，未授生产误报/安全。

### [Simulstream: Open-Source Toolkit for Evaluation and Demonstration of Streaming Speech-to-Text Translation Systems](https://arxiv.org/abs/2512.17648v1)

[精确正文](https://arxiv.org/html/2512.17648v1)：§2.1–2.3/§3.1–3.2 Table1：增量解码与重译使用同一长音频 trace，统计修订 flicker、延迟、全段 COMET/BLEU、RTF；同 Canary/Seamless 配置下滑窗和 VAD 的质量—响应调节不一致。不是通用模型顺序，编码、更新分段与长音频部署均需另验。

### [When the Gold Standard isn't Necessarily Standard: Challenges of Evaluating the Translation of User-Generated Content](https://arxiv.org/abs/2512.17738v1)

[精确正文](https://arxiv.org/html/2512.17738v1)：§3.1/§4.1.3/§5/限制：四参考集分类、零样本同模型跨指南和 reference-less 分开，Gemma2局部跟随，部分 Llama 拒答或 Tower 忽略。COMET/参考差额受规范混杂、有限语言和提示，不采通用更好的翻译结论。

### [DEER: A Comprehensive and Reliable Benchmark for Deep-Research Expert Reports](https://arxiv.org/abs/2512.17776v1)

[精确正文](https://arxiv.org/html/2512.17776v1)：§4.3–4.4/§6.3–6.5/限制：50专家题/13领域，句级回溯引用与实际外证支撑分开；728人工 claim 子样本、抽取召回仍经 LLM 判断，GPT-5-mini 与 GPT-4.1 设置不同。追溯只是候选出处，不能把全文真实或独立专家评价当作事后打分证成；要算抓取、judge 与核验费用。 728 条人工 claim 取自两份报告；BC 隐式证据的较高匹配仅限正确分类的 131 条。

### [Planning as Descent: Goal-Conditioned Latent Trajectory Synthesis in Learned Energy Landscapes](https://arxiv.org/abs/2512.17846v1)

[精确正文](https://arxiv.org/html/2512.17846v1)：§4.2–4.5/§5.1–5.4/§6：hindsight 选目标步骤，精修多个短视距、读逆动力桥；OGBench state-only cube、6.5M、报告八 seed；多步提交降低 normalize 时间但回报/成功受训练数据域变化。未证开域物理安全或任意规划长期有效；搜索/再规划和候选放弃计费。 本法 200K 更新、20 个 episode、一个 checkpoint；OGBench 对照为 1M、50 个 episode、三个 checkpoint，预算和协议不齐。

### [InfSplign: Inference-Time Spatial Alignment of Text-to-Image Diffusion Models](https://arxiv.org/abs/2512.17851v1)

[精确正文](https://arxiv.org/html/2512.17851v1)：§3.2/§4 的 VISOR/T2I-CompBench：解析两个对象和有限空间关系，逐步位置/存在成本引导，SD1.4/2.1、50步；需可访问 cross-attention、额外梯度与调参，较好空间分不等通用 prompt 保真，不授任意 backbone 可复用。

### [InSPECT: Invariant Spectral Features Preservation of Diffusion Models](https://arxiv.org/abs/2512.17873v1)

[精确正文](https://arxiv.org/html/2512.17873v1)：§3.1–3.2/§4.1–4.3：固定 U-Net 预算比较 DDPM 与可保持特定谱统计的有色噪声，2K/10K、CIFAR10等设置及采样步不同；谱统计保持不等保内容、低训练迭代不等全费用加速，缺大模型/文本条件普遍对照。

### [Visually Prompted Benchmarks Are Surprisingly Fragile](https://arxiv.org/abs/2512.17875v1)

[精确正文](https://arxiv.org/html/2512.17875v1)：§3.2、§4–7/Figs4–9：固定题目、标记指向和样本，渲染/编码仍能改 BLINK 局部任务及 VPBench 的模型相对排序；九模型/接口真实预处理不齐。语义对照 MME 仅比较抽样和 JPEG，没有同样的标记干预。Ch66 加三个可独立重放的输入条件；不写某标记普遍最优、某种评价通用稳健或描述可操作操纵。

### [Dexterous World Models](https://arxiv.org/abs/2512.17907v1)

[精确正文](https://arxiv.org/html/2512.17907v1)：§3.2–3.4/§4.2–4.3：同 camera path 的场景和手部渲染条件、真固定相机数据与合成对照，视频相似性/末帧 LPIPS 用作候选排序。局部图像质量和真实动态是不同量；真实控制、接触力和长期仿真没有验证，渲染、每候选扩散与独立验收都计费。

### [Both Semantics and Reconstruction Matter: Making Representation Encoders Ready for Text-to-Image Generation and Editing](https://arxiv.org/abs/2512.17909v1)

[精确正文](https://arxiv.org/html/2512.17909v1)：§3.2/3.3、§4.1–4.3、§5.4/T2/T6：分配语义和像素监督，所测 stride16 条件下高维可改善重建而 GenEval 下降，32c/96c 在生成、重建、编辑间优劣不一；rFID 不替编辑准确、无损或总成本。Ch23 已明确按消费者验收及较大容量退化，保新反例不再补段。

## 5. 缺口与下一步

**本窗终态保留项**不支持正面证据、Books 或无遗漏断言，也不支撑性能或安全保证。只按以下证据定点重开，不将确定的日程下界或登记上界冒称实际发布时间。

- **更早正文与实际修订。** [Turn-PPO 17008](https://arxiv.org/abs/2512.17008v1) / [GPA 17131](https://arxiv.org/abs/2512.17131v1) 的 arXiv 公告包络确认在本日，轮级训练归因和渐进参数平均各有机制潜力；已有 ICLR 具体稿件线索，缺可公开日期及 Turn-PPO 真正版本差，不能提前列当窗首稿。[Vidarc 17661](https://arxiv.org/abs/2512.17661v1) 的闭环视频条件控制也有具名早稿，缺同核心正文的原始可访问日期。[MAGNet 17900](https://arxiv.org/abs/2512.17900v1) 的 [作者仓库](https://github.com/Von31/MAGNet-code)勾选 Dec 3 paper release，[作者讲解](https://people.eecs.berkeley.edu/~vongani_maluleke/blogs/blog-magnet.html)已有同一按人/时步去噪、只标年；Dec22 arXiv 不抵消这一早发信号，需核早稿快照或确切当窗实质修订。接受匹配内容的日期级官方公告或原公开档，不用 Submitted/会期/仓库提交代替。已遇 OpenReview 精确站点停止，不重试或换途径。
- **全区间跨日。** [20662](https://arxiv.org/abs/2512.20662v1)、[20664](https://arxiv.org/abs/2512.20664v1)、[20666](https://arxiv.org/abs/2512.20666v1)、[22175](https://arxiv.org/abs/2512.22175v1)、[VISTA 22183](https://arxiv.org/abs/2512.22183v1) 的最早公告 12-22 01Z，实际登记 12-25 或 12-30；保留其上下文遵从、结构验证代理、多概念生成不均、去噪运动/外观时相、感知推理接口的窄潜力。VISTA 有同核心 ICLR 原 PDF，未给该正文精确公开日。只收能消除跨日的同稿公告/公开原件，详见[作者 §6](../_sources/daily-20251223/REPAIR_20261121.md#6-官方主题检索与具名日期差额)。
- **登记在窗、下界更早。** [Dion2 16928](https://arxiv.org/abs/2512.16928v1) 有 [11-21 项目说明](https://github.com/microsoft/dion/issues/16)但非该正文公告；[PAACE 16970](https://arxiv.org/abs/2512.16970v1) 计划条件上下文、[InfoTok 16975](https://arxiv.org/abs/2512.16975v1) 自适应 token 的同核心 ICLR 稿、[LongSHOTBench 16978](https://arxiv.org/abs/2512.16978v1) 的长任务分级人工核验，以及 [AniX 17796](https://arxiv.org/abs/2512.17796v1) 场景与动作控制均缺匹配的在窗正文日。后两项精确提交分别比截点早 33 秒、42 秒，不能向后取整。需日期级原件，不作队列内默认新稿。[MemoryGraft 16962](https://arxiv.org/abs/2512.16962v1) 的日期同样跨日，只保历史经验不能自行成为授权的防御边界；不恢复操作性内容或采用结果。
- **MiniMax 固定卡及协议。** 独立发布账只证 Dec22 版本事件；Dec23 技术博文确在窗后。04694889 树无 README；1aeff0e 固定卡仅证明正文身份，不证明 Dec22 已可读。需对应快照的真实公开日期与相同 VIBE/Octo 材料范围，复用原有效审阅；不把当前卡、配置、提交时间或后发博文填回。
- **机构历史和可选 artifact。** Anthropic Research、Google publications、Meta、Qwen、腾讯混元、Seed、MiniMax Agent 所缺段见 §2；只等目标日可恢复的官方原目录/对应正文，不用当前不完整目录或空搜推出全渠道为零。WG-KV、GreedySnake 具名 GitHub REST 受 rate-limit，未执行实现/未复现；exact-v1 正文足以支持报告限定命题，不靠 repo 创建或提交代日期。

**已知窗外，不阻塞本日。** Remoe 18674、VizDefender 18853、19011/19025/19027/19228 等的 arXiv 全包络已界定为 BJT 12-23；19027 同机制另已 [10-14 公开](https://www.alignmentforum.org/posts/whkMnqFWKsBm7Gyd7/recontextualization-mitigates-specification-gaming-without)，旧 Ch31 只保留条件提案。UCCL-EP 19849 包络全属 BJT 12-24；MPK 22219 最早 BJT 12-23、末界 12-30，只定窗外，不杜撰精确日。旧 [SUP_CURRENT](../_sources/daily-20251223/SUP_CURRENT_20261015.md) 的 19011v3/19027v2/20677v6 影响域仍独立，不以新版结论回填旧首发。后续只在实际归属日按需恢复，不在本次另建日报。

## 6. 复核

复核者：`01a1fd6f-33e6-7f60-8aca-d27698e3fc85`（与作者 `01a1fd6f-346b-7280-907a-fed36982dc26` 独立）。

结论：通过

[当前独核 R14](../_sources/daily-20251223/REPAIR_REVIEW_20261121.md#r14-实际六部分-day-通过待作者完成态与-final)实际读完六节，核对了查询停点、分层排除、58 个候选与同题同链接证据、九处实际书稿及保留边界。审中按原 Table 2 修正 17102 带库比较方向，保留未训练组 TGC 反退；17344 不重复收旧 PEFT 机制，17900 隔离早稿，17435 只纳入同家族实质修订。实际书稿写后见 R7/R10/R13。旧 [SUP 独核 §14–15](../_sources/daily-20251223/SUP_INDEPENDENT_20261015.md)已撤旧 DAY 并暂停；仅复用 GLM [旧 Source](../_sources/daily-20251223/SUP_GLM_SOURCE_20261015.md)、[旧实际书稿接纳](../_sources/daily-20251223/ROOT_REVIEW_20261015.md)与[原独核](../_sources/daily-20251223/INDEPENDENT_REVIEW.md)中对应的有效命题，不继承旧完成声明。当前稿 V3、本地引用、冻结原文与限定 `git diff --check` 均已检查；机械通过不代替独立语义复核。
