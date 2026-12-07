# Daily Research — 2025-12-30

**规范：** V3
**窗口：** 2025-12-29T09:00:00+08:00 ～ 2025-12-30T09:00:00+08:00
**窗口说明：** 按用户 2026-11-21 对固定 132 份既有 Daily 的授权，仅补遗漏，保留原小时窗、候选归属和有效证据；新增仅按前一完整北京时间自然日。
**补充窗口：** 2025-12-29 ～ 2025-12-29
**冻结候选日期：** [补查前真实原报告](../_sources/daily-20251230/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:50:02+08:00

## 1. 结论

补查新增 45 个材料家族，其中一项是早稿已有家族的当窗重要修订，均已完成相应的必要证据审阅。Books 整合 7 处（Ch24 两处、Ch34/36/55/66/84 各一处），已有覆盖 4 项、其余 34 项仅保留在日报。原候选为空，原审阅证据及其适用的历史窗口予以保留；本轮没有把原来的“候选 0”或日期未核结论当作终态。

最重要的两类取舍是把工作状态和提交状态分开，以及把模型分数与可执行决策分开。WeDLM 让空洞右侧的已知 token 先参与计算，但不推进可复用 KV；FUSCO 和 FinDEP 分别改变布局搬运、两池工作切分，不由局部吞吐保证服务尾部。MAI-UI 的错误摘要有助于接管，不代替数据披露许可和下一步执行检查；Scene-VLM 展示了先选阳性再读 Yes 如何破坏候选分母。概率、质量、运行性能和安全各自验收；外部边界见 §5。

## 2. 来源覆盖

沿用[本日原始记录](../_sources/daily-20251230/SCAN.md)的有效日源切片，只补新自然日、具名作者公开和实际触发项。补查入口、逐 DOI 依据、停止范围与筛选见[本日增量过程](../_sources/daily-20251230/REPAIR_20261121.md)。未将搜索空响应、宽目录、提交或登记字段单独作为日覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)当前2026/原始403与12/29官方限定替代 | 受阻 | 完整本窗历史分页外部隔离，搜索空不作零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当前10/See More同页；[Alignment](https://alignment.anthropic.com/)原始Dec19→16→12→8至Nov，独立比12/29至30 | 受阻 | Alignment恢复部分已检查；Research主目录历史保留 |
| SRC-GOOGLE-AI | [DeepMind正确Blog4](https://deepmind.google/blog/page/4/)24项Feb26至Nov25、最新December旧事件回顾Dec23，GemmaScope2 Dec19等；[Google2025Blog](https://research.google/blog/2025/)Dec18/15至Nov12 | 受阻 | 两Blog邻接实际检查；publications年级不能证明本窗首公开，局部隔离 |
| SRC-META-AI | [历史publications3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)1/02→12/26 AdvGame→12/18/16及page4/Blog2；[AdvGame v1](https://arxiv.org/abs/2512.20806v1) 另核精确 DOI 公告区间在 12-25 BJT。 | 已检查 | 非全局排序；Meta 页面显示 12-26，不与 arXiv 公告混同。该具名线索窗外，未展开攻防方法。 |
| SRC-QWEN | [Blog](https://qwen.ai/blog)迁移/动态空/公开组件有限恢复与12/29官方替代 | 受阻 | 本窗必要历史切片隔离 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates)12/01 V3.2至2026-04-24 V4，重比12/29至30 | 已检查 | 只更新目录，不授全研究零遗漏 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)26项至11/07及持续changelog Nov6→Oct27；[CLI0.69](https://github.com/MoonshotAI/kimi-cli/blob/0.69/CHANGELOG.md)五项及精确factory/必要tests/旧CLI相邻路径 | 已检查 | 0.69具体贡献前关闭，Dec29无时区不补时刻；不复用0.68评分 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)公开all API11/11全2026至02/03，有限浏览器/12/29官方替代 | 受阻 | 当前目录不保存本窗历史，隔离非零证明 |
| SRC-ZAI | [Research page2](https://www.zhipuai.cn/zh/research?page=2)累计18无更多，Dec21→10/9/8/7；[release](https://docs.z.ai/release-notes/new-released)Dec22→Jan14分别比本窗 | 已检查 | 不以release替Research首公开 |
| SRC-BYTEDANCE-SEED | [论文/Blog](https://seed.bytedance.com/en/public_papers)type1 18/94/next20两置顶Dec15/2再Oct21至Jun25；type2 root最新18/45/next20五置顶Dec24/18/16/2/Nov27至Jun25 | 已检查 | 两类型分别按本窗读邻接，混合置顶不称全局排序，展示日编码不授准确上线 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)两页原始1/08→12/23→12/09，比较本窗 | 已检查 | 只目录切片，不移ranking旧事件 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)Paper八项1/08→10/21，Blog15日期空/路由有限恢复与12/29替代 | 受阻 | Paper邻接已比；Blog历史部分隔离 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)12/13项1/27或28→12/23→10/27；[Agent](https://agent.minimax.io/docs/techblog.md)仅2026-05-13 | 已检查 | 按12/29至30比较，两Blog及Agent当前范围不当全部历史 |
| SRC-ARXIV | 原 Submitted/Agent 检索仅作线索；增量按四组主题和同义词、12 类 DataCite 250+23 条标题补页到尾、官方月页相关标题，以及 [当期延期公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/) 和具名 v1/DOI 联合上下界。原 59 个身份均排除为本日 arXiv 公告；作者早发另核。 | 受阻 | 本次约定主题/相关标题已收边，直接历史日公告未恢复、原 Agent 查询不作零命中；具体早发冲突见 §5。宽列表不是候选分母。 |
| SRC-OPENREVIEW | 只按已出现的同题旧稿和正式会议线索定点核；复用 ICML/PMLR、RSS、ICLR 等确切出版方或作者日期，未扫会议全库。 | 受阻 | 已有独立证据的旧稿做去重；特定论坛实际出现验证，停止并隔离需要历史公开字段的身份，见 §5。 |
| 表外：[腾讯 WeDLM](https://github.com/Tencent/WeDLM) | 作者 News 与 3624ddc 固定 README、首发 PDF/实现，定点对读后到 v1。 | 已检查 | 仅 12-29 作者发布，未逐像素比较或运行引擎；不补造 HF 时间。 |
| 表外：[Tongyi-MAI](https://github.com/Tongyi-MAI/MAI-UI) | 作者 12-29 News 与 arXiv exact v1，核技术报告与权重同家族。 | 已检查 | 不把后续 release、榜单或权重计为另一候选。 |
| 补检：[DataCite DOI 元数据](https://api.datacite.org/dois) | 精确 DOI、findable 与 registered；在同一自然日和 12 个分类有界标题补检，实际停止及日期反控留过程档。 | 已检查 | 不把登记时刻叫发布时间，不以索引证明所有首发均已检。 |

## 3. 候选与判断

下表新增公开日均为补充自然日，不移动旧记录。先核具体增量和可接受的最早正文；精确 arXiv 公告日的证明与早稿关闭理由见[过程 §3–4](../_sources/daily-20251230/REPAIR_20261121.md)。其中 WeDLM 按作者首发，不按同文 arXiv 版本日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [WeDLM: Reconciling Diffusion Language Models with Standard Causal Attention for Fast Inference](https://github.com/Tencent/WeDLM/blob/3624ddc9e9775ce162f6f60158745f9c79437582/paper/wedlm.pdf) | 2025-12-29 | 不将窗口物理工序、逻辑提交和持久 KV 混成一条顺序；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#因果模型也能学习并行块但不是无损改变原分布) |
| [MAI-UI Technical Report: Real-World Centric Foundation GUI Agents](https://arxiv.org/abs/2512.22047v1) | 2025-12-29 | 把双角色监控、可消费的错误摘要与独立外送否决分开；2+2+2=6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#从-skill-catalog-到-competence-aware-orchestration) |
| [FUSCO: High-Performance Distributed Data Shuffling via Transformation-Communication Fusion](https://arxiv.org/abs/2512.22036v1) | 2025-12-29 | 用描述符把 expert-major 与 device-major 的变换融入传输；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#单一路径-p2p-到可重放的多路径传输) |
| [LIME: Accelerating Collaborative Lossless LLM Inference on Memory-Constrained Edge Devices](https://arxiv.org/abs/2512.21835v1) | 2025-12-29 | 离线切 PP 与在线变更权重/KV 搬运配额解决不同问题；2+2+2=6 | 标准完成 | 仅报告 |
| [A Comedy of Estimators: On KL Regularization in RL Training of LLMs](https://arxiv.org/abs/2512.21852v1) | 2025-12-29 | 分离采样与数值依赖，检验 KL 梯度有偏与实训稳定的差别；2+2+2=6 | 标准完成 | 仅报告 |
| [TimeBill: Time-Budgeted Inference for Large Language Models](https://arxiv.org/abs/2512.21859v1) | 2025-12-29 | 用长度误差与执行预算共同选择 KV 留存，显式统计未完成；2+2+2=6 | 标准完成 | 仅报告 |
| [Accelerate Speculative Decoding with Sparse Computation in Verification](https://arxiv.org/abs/2512.21911v1) | 2025-12-29 | 让 verifier 多处稀疏化，接受长度相同仍可能损伤质量；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [nncase: An End-to-End Compiler for Efficient LLM Deployment on Heterogeneous Storage Architectures](https://arxiv.org/abs/2512.21571v1) | 2025-12-29 | 将 layout 和分布状态作为等价图候选，以通信及驻留成本选择；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Knot Forcing: Taming Autoregressive Video Diffusion Models for Real-time Infinite Interactive Portrait Animation](https://arxiv.org/abs/2512.21734v1) | 2025-12-29 | 把相邻块过渡和更长时的参考身份漂移分开处理；2+2+2=6 | 标准完成 | 仅报告 |
| [StreamAvatar: Streaming Diffusion Models for Real-Time Interactive Human Avatars](https://arxiv.org/abs/2512.22065v1) | 2025-12-29 | 区分 reference sink 的可驻留性与滑窗位置漂移、阶段训练；2+2+2=6 | 标准完成 | 仅报告 |
| [dUltra: Ultra-Fast Diffusion Language Models via Reinforcement Learning](https://arxiv.org/abs/2512.21446v1) | 2025-12-29 | 同时优化揭示位置和填充值，记录条件路径而非终局边缘概率；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#commitment-policy-可以从未来稳定轨迹学习) |
| [Efficient MoE Inference with Fine-Grained Scheduling of Disaggregated Expert Parallelism](https://arxiv.org/abs/2512.21487v1) | 2025-12-29 | 固定 A/E 分组内分开两边工作块与共享专家的重叠顺序；2+2+2=6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进) |
| [Rethinking Sample Polarity in Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2512.21625v1) | 2025-12-29 | 分离正/负 rollout 与 token 概率分段，观察训练基座改变结论；2+2+2=6 | 标准完成 | 仅报告 |
| [DPAR: Dynamic Patchification for Efficient Autoregressive Visual Generation](https://arxiv.org/abs/2512.21867v1) | 2025-12-29 | 以轻量模型预测熵分配 AR 图像 patch 预算而非平均分配计算；2+2+2=6 | 标准完成 | 仅报告 |
| [Tilt Matching for Scalable Sampling and Fine-Tuning](https://arxiv.org/abs/2512.21829v1) | 2025-12-29 | 用奖励倾斜后的速度修正换掉对 reward 或整路径的求导；2+2+2=6 | 标准完成 | 仅报告 |
| [Semiparametric Preference Optimization: Your Language Model is Secretly a Single-Index Model](https://arxiv.org/abs/2512.21917v1) | 2025-12-29 | 用可实现单指标分离偏好 link、方向辨识及同预算温度；2+2+2=6 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#一个-pair-loss-小例子) |
| [Unifying Learning Dynamics and Generalization in Transformers Scaling Law](https://arxiv.org/abs/2512.22088v1) | 2025-12-29 | 把优化主导与统计受限分开，但只在受限模型给风险上界；2+1+2=5 | 标准完成 | 仅报告 |
| [Aerial World Model for Long-horizon Visual Generation and Navigation in 3D Space](https://arxiv.org/abs/2512.21887v1) | 2025-12-29 | 用几何先验与历史分别提供视觉预测条件，并保留预测失败；2+1+2=5 | 标准完成 | 仅报告 |
| [StereoVLA: Enhancing Vision-Language-Action Models with Stereo Vision](https://arxiv.org/abs/2512.21970v1) | 2025-12-29 | 将双目几何与单目语言语义分开，并只监督交互区域深度；2+1+2=5 | 标准完成 | 仅报告 |
| [EVE: A Generator-Verifier System for Generative Policies](https://arxiv.org/abs/2512.21430v1) | 2025-12-29 | 固定候选动作模型也可比较不同反馈接口，而非直接重训；2+1+2=5 | 标准完成 | 仅报告 |
| [Demystifying ARM SME to Optimize General Matrix Multiplications](https://arxiv.org/abs/2512.21473v1) | 2025-12-29 | 针对 SME 的共享 L2 与 tile 覆盖改 packing，而非照搬 CPU 分块；2+1+2=5 | 标准完成 | 仅报告 |
| [DiverseGRPO: Mitigating Mode Collapse in Image Generation via Diversity-Aware GRPO](https://arxiv.org/abs/2512.21514v1) | 2025-12-29 | 同 prompt 内语义簇稀有奖励与早段结构约束分开；2+1+2=5 | 标准完成 | 仅报告 |
| [Perplexity-Aware Data Scaling Law: Perplexity Landscapes Predict Performance for Continual Pre-training](https://arxiv.org/abs/2512.21515v1) | 2025-12-29 | 从只看数据量转为固定基座下用困惑度矩拟合取样区间；2+1+2=5 | 标准完成 | 仅报告 |
| [Leash: Adaptive Length Penalty and Reward Shaping for Efficient Large Reasoning Model](https://arxiv.org/abs/2512.21540v1) | 2025-12-29 | 由平均长度约束反调 penalty，区别固定罚与运行硬上限；2+1+2=5 | 标准完成 | 仅报告 |
| [Towards Long-window Anchoring in Vision-Language Model Distillation](https://arxiv.org/abs/2512.21576v1) | 2025-12-29 | 按相距跨度约束学生 attention，区别改位置坐标与蒸馏结构；2+1+2=5 | 标准完成 | 仅报告 |
| [AstraNav-Memory: Contexts Compression for Long Memory](https://arxiv.org/abs/2512.21627v1) | 2025-12-29 | 容量节省既可减少每图 token，也可换更长历史，不能混算；2+1+2=5 | 标准完成 | 仅报告 |
| [AstraNav-World: World Model for Foresight Control and Consistency](https://arxiv.org/abs/2512.21714v1) | 2025-12-29 | 使未来观测与计划互相约束，避免把视觉连贯当行为已验；2+2+2=6 | 标准完成 | 仅报告 |
| [How Do Agents Perform Code Optimization? An Empirical Study](https://arxiv.org/abs/2512.21757v1) | 2025-12-29 | 写出优化 PR 和留下可检查的性能验证是两个验收对象；2+1+2=5 | 标准完成 | 仅报告 |
| [InstructMoLE: Instruction-Guided Mixture of Low-rank Experts for Multi-Conditional Image Generation](https://arxiv.org/abs/2512.21788v1) | 2025-12-29 | 让路由与整条图像指令同粒度，并以输出差异对付专家冗余；2+1+2=5 | 标准完成 | 仅报告 |
| [Fast Inference of Visual Autoregressive Model with Adjacency-Adaptive Dynamical Draft Trees](https://arxiv.org/abs/2512.21857v1) | 2025-12-29 | 让草稿树宽/深适应视觉位置困难，而非只按文本树规则；2+1+2=5 | 标准完成 | 仅报告 |
| [GQ-VAE: A gated quantized VAE for learning variable length tokens](https://arxiv.org/abs/2512.21913v1) | 2025-12-29 | 把 learnable 分词边界、码本与解码长度都纳入压缩试验；2+1+2=5 | 标准完成 | 仅报告 |
| [iSHIFT: Lightweight Slow-Fast GUI Agent with Adaptive Perception](https://arxiv.org/abs/2512.22009v1) | 2025-12-29 | 用本模型的感知控制选择是否局部精看，而非把全部请求上送；2+1+2=5 | 标准完成 | 仅报告 |
| [Prefill vs. Decode Bottlenecks: SRAM-Frequency Tradeoffs and the Memory-Bandwidth Ceiling](https://arxiv.org/abs/2512.22066v1) | 2025-12-29 | 把频率缩短漏电时间和 SRAM 容量增加漏电区分于带宽屋顶；2+1+2=5 | 标准完成 | 仅报告 |
| [See Less, See Right: Bi-directional Perceptual Shaping For Multimodal Reasoning](https://arxiv.org/abs/2512.22120v1) | 2025-12-29 | 区分保留证据的一致性与移除证据后的响应分离；2+1+2=5 | 标准完成 | 仅报告 |
| [Scene-VLM: Multimodal Video Scene Segmentation via Vision-Language Models](https://arxiv.org/abs/2512.21778v1) | 2025-12-29 | 先选阳性再读 Yes 无法生成全人口决策分数；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从标签或数字读出概率时先固定完整候选事件) |
| [An Equivariance Toolbox for Learning Dynamics](https://arxiv.org/abs/2512.21447v1) | 2025-12-29 | 等变关系同时约束梯度和曲率，但作用域随变换类型改变；2+1+2=5 | 标准完成 | 仅报告 |
| [Generative Actor Critic](https://arxiv.org/abs/2512.21527v1) | 2025-12-29 | 学习轨迹与回报的联合对象，允许从同一模型查询不同决策目标；2+1+2=5 | 标准完成 | 仅报告 |
| [Gamayun's Path to Multilingual Mastery: Cost-Efficient Training of a 1.5B-Parameter LLM](https://arxiv.org/abs/2512.21580v1) | 2025-12-29 | 将建立多语覆盖与后续高质语料巩固分成训练阶段；2+1+2=5 | 标准完成 | 仅报告 |
| [Hyperion: Low-Latency Ultra-HD Video Analytics via Collaborative Vision Transformer Inference](https://arxiv.org/abs/2512.21730v1) | 2025-12-29 | 端云按 patch 重要性和网络状态调负载，融合也要验收；2+2+2=6 | 标准完成 | 仅报告 |
| [Bridging the Copyright Gap: Do Large Vision-Language Models Recognize and Respect Copyrighted Content?](https://arxiv.org/abs/2512.21871v1) | 2025-12-29 | 把有无可见声明与模型识别、输出行为、拒答分开验收；2+1+2=5 | 标准完成 | 仅报告 |
| [Robust Federated Fine-Tuning in Heterogeneous Networks with Unreliable Connections: An Aggregation View](https://arxiv.org/abs/2512.22035v1) | 2025-12-29 | 不均匀断连使每轮类别支持被重采样，服务端按实际参与对齐；2+2+2=6 | 标准完成 | 仅报告 |
| [RLLaVA: An RL-central Framework for Language and Vision Assistants](https://arxiv.org/abs/2512.21450v1) | 2025-12-29 | 在同卡按阶段释放 rollout 与优化器驻留，并分离环境接口；2+2+1=5 | 标准完成 | 仅报告 |
| [TAMEing Long Contexts in Personalization: Towards Training-Free and State-Aware MLLM Personalized Assistant](https://arxiv.org/abs/2512.21616v1) | 2025-12-29 | 同一概念的短期状态可以失效，持久属性需要不同迁移合同；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [SymDrive: Realistic and Controllable Driving Simulator via Symmetric Auto-regressive Online Restoration](https://arxiv.org/abs/2512.21618v1) | 2025-12-29 | 将对称新视角恢复与后续局部外观融合分开评价；2+1+2=5 | 标准完成 | 仅报告 |
| [Flexible Multitask Learning with Factorized Diffusion Policy](https://arxiv.org/abs/2512.21898v1) | 2025-12-29 | 重要修订，不重复评分：新版旧任务配对测试反驳冻结专家即可保能力 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |

## 4. 证据与知识整合

以下三个旧证据段完整保留，所述“无共享 Books 修改”等是原运行时的判断，不适用于本次补查。增量证据从其后开始。

[59项完整题摘判断](../_sources/daily-20251230/ADMISSION.md)含[UniHetero](https://arxiv.org/abs/2512.23512)semantic/pixel generation对理解的不同影响、[TRM](https://arxiv.org/abs/2512.23075)长轨迹trust-region反证、[SAILS](https://arxiv.org/abs/2512.23260)SAE安全方向等具体potential。题摘已读不是精确正文/评价完成，理论假设、受控收益与安全边界未采用；潜在日期未知不变为“已有覆盖”或“仅报告”。

SGR、SPIRAL、private server、FasterPy、WMFM原摘要关闭理由撤销；必要v1局部核明确结构检索消融、模拟搜索错误传播/固定budget、部署burst/runtime边界、persistent exec计时/隔离变化、跨模态噪声强度反证。具体位置见ADMISSION；不据局部准入核冒称精确正文/Evidence通过，不采用性能或安全保证。其余4项具体范围/教程/综述理由未受共同错误影响。

[Kimi0.69具体关闭](../_sources/daily-20251230/KIMI_069.md)：缺配置None原先CLI已检查，0.69下移factory并新增echo/空URL静态测试；其余skills目录发现/安装版本无新执行授权机制。只该材料判断，不把兼容性/修复标签普遍关闭。无共享Books修改，必要日期恢复后再对唯一owner实际段落及相邻。

补查的精确版本和必要反侧如下。未标为实现静态核验的材料只依据论文/发布证据，不代表运行了制品或复现实验；未披露的服务并发、SLO、模型精度或外部成本不补造。

### [WeDLM: Reconciling Diffusion Language Models with Standard Causal Attention for Fast Inference](https://github.com/Tencent/WeDLM/blob/3624ddc9e9775ce162f6f60158745f9c79437582/paper/wedlm.pdf)

固定作者报告 §4.1/4.2、§5.2、§6 配合[输入重排](https://github.com/Tencent/WeDLM/blob/3624ddc9e9775ce162f6f60158745f9c79437582/wedlm/engine/wedlm_decoder.py#L227-L247)、[输出提交](https://github.com/Tencent/WeDLM/blob/3624ddc9e9775ce162f6f60158745f9c79437582/wedlm/engine/wedlm_decoder.py#L435-L443)和 attention 实读：已填 token 可先物理排到 mask 前，逻辑位置固定；只按原 mask 标志中首个空洞推进前缀，刚预测的 token 要以真实值前向后才有可提交的 KV，工作区写入不是持久历史。§6.2 的单 token 质量表与 §6.4/6.5 的并行吞吐不同设；放宽熵阈值可使数学质量反退，开放生成比确定序列难并行。Qwen2.5/Qwen3 继续训练、重复计算和重排都计费；不称保原 AR 分布的 exact speculative sampling，不报离开负载的倍率。12-29 依据作者首发及同一固定 PDF，12-30 arXiv v1 文本只新增首面页眉，不重复计。Ch24 在 MARS 与学习前沿之间补空洞右侧可用但不提交的设计。

### [MAI-UI Technical Report: Real-World Centric Foundation GUI Agents](https://arxiv.org/abs/2512.22047v1)

v1 §2.4/3.4 与 [LightAgent §2.2](https://arxiv.org/html/2510.22009v1#S2.SS2) 对读：端侧先执行、失配才转云已有先例，差额是同一端侧模型训练执行/监控双角色、错误摘要随统一历史适配接管者、敏感状态可否决。AndroidWorld 2B/32B 的随机等频切换和移除摘要对照支持该局部差额；少云调用不等端到端时延或能耗，一例未上传不等无泄露或已撤回动作。Ch84 在 STEPGATE 后补披露与恢复两道边界，Ch72 仍拥有通用披露合同。作者报 12-29 同日发布报告、项目与权重，不分列。

### [FUSCO: High-Performance Distributed Data Shuffling via Transformation-Communication Fusion](https://arxiv.org/abs/2512.22036v1)

v1 §2.3/§3.2–3.4、§5/Figs.7–11/表 3：片段描述符保源、转发和最终落位；同节点多个 expert 的副本可少走跨节点链路。8×8 H100、IB/NVLink 下比较 NCCL 和 DeepEP，真实路由回放与合成偏斜分开；训练是 EP64、16K 裁层步时，Serving 是 PD 下 prefill 侧 TTFT，非完整 decode 或任意 SLO。准备仍计费，低流量摊销受限，在线负载均衡只看发送侧。Ch36 在 SmallEP 与 rail 分流之间补布局映射的所有权，不采用代码/复现结论。

### [LIME: Accelerating Collaborative Lossless LLM Inference on Memory-Constrained Edge Devices](https://arxiv.org/abs/2512.21835v1)

v1 §III–V/Figs.11、15–17/表 V 以块内子层 offload、interleaved PP 及触发式 KV 搬运调节在显存吃紧时的行为。Llama3.3-70B 的四设备典型配置与 §V-C 五台起始/逐步限额设置分开，单发与突发的 microbatch 不同，部分基线 OOM 或超过实用时限；频繁更新阈值本身付额外搬运/估计成本。只保 Jetson 固定实验候选，不把路径名字叫跨后端 bitwise 保证；旧 PP 与 offload 仍共存，测得的选型参数不写 Books。DataCite 后改 LOIP 不替代 v1 的 LIME 名称。

### [A Comedy of Estimators: On KL Regularization in RL Training of LLMs](https://arxiv.org/abs/2512.21852v1)

v1 §3/§4.1–4.2/Figs.7–8。前作 [Rethinking KL](https://arxiv.org/html/2510.01555v1#S5) 已区别数值无偏与梯度无偏，本篇不是该命题首发。Qwen2.5-7B/MATH、Qwen3-4B/Countdown 的 A/B 比较中，async=10 时四种估计均对 off-policy 序列 KL 梯度有偏，但 K1-in-reward 与 K3-in-loss 可以稳定；后者并不据此与前者等效，不用 KL 代替行为分布校正。只报这组稳定性反例，非任意实现的 KL 选择法则。

### [TimeBill: Time-Budgeted Inference for Large Language Models](https://arxiv.org/abs/2512.21859v1)

v1 §4–6/Figs.7–8。以目标模型校准的响应长度分桶和 workload/profile 时间估计决定 KV eviction 比例；对原模型、固定比例等基线，分别按 Kill 与 Skip-Next 记过期和未完成。较保守的时间余量会改变质量/完成率折衷，预测和 profile 均要付费；不覆盖真实队列和外部动作，不把估计 WCET 命名成可证明上界。只报告受测模型的近似质量杠杆；11 月 AAAI 书目只显示题名而非核心正文。

### [Accelerate Speculative Decoding with Sparse Computation in Verification](https://arxiv.org/abs/2512.21911v1)

v1 §3.2–3.5/§4.1、4.4–4.5/表 2、5。8×H800 的 Llama3.1-8B/EAGLE-3 等对应对照里，anchor 层选择复用可在 QA 比不复用更退；组合注意力、FFN、MoE 近似时 CollegeMath 得分 58→53、接受长度同 2.89。复用依赖层间重合并支付检索/验证成本；不用平均接受长度签 exact。Ch48 的 SpecAttn 后已有近似 target 的验证不等原 dense target 精确，且可按精确要求保 dense verifier；本项额外三处稀疏是局部实验，不重复那条机制。

### [nncase: An End-to-End Compiler for Efficient LLM Deployment on Heterogeneous Storage Architectures](https://arxiv.org/abs/2512.21571v1)

v1 §3.1–3.3/§4。先用带布局和 SBP 的 e-graph 表示等价候选，再以 Roofline/通信与内存容量约束 extraction，随后按目标硬件排程/缓冲分配。Ryzen 5900X、Qwen3-0.6B/1.7B、FP32/FP16 相应支持、1/4/8 线程与 MLC、IPEX、llama.cpp 的对照只证 CPU 局部选型，搜索开销及跨硬件预测不因一次快而消失。旧公开工具已有 e-graph 组件，本文事件是联合设计/受控评估说明而非宣布工具首发。Ch49 已说明 typed equality space、layout 与 schedule / cost model 共同选择及图膨胀/编译成本，现有论点保留。

### [Knot Forcing: Taming Autoregressive Video Diffusion Models for Real-time Infinite Interactive Portrait Animation](https://arxiv.org/abs/2512.21734v1)

v1 §3/Alg.1/§4/表 1、Fig.9。短因果窗之外，临块有重叠的联合 refinement，参考图作为伪末帧按域内位置向前重锚；“向前”是位置安排，不是读取实际未来观测。累加消融显示只用参考仍会有块跳变，加重叠仍可能慢漂；表中 LongLive 的吞吐反而高，定性图在有限域，不证明无限稳定。仅报告此重叠/参考实现和代价，不倒用 v2 提交或换通用视频/物理主张。

### [StreamAvatar: Streaming Diffusion Models for Real-Time Interactive Human Avatars](https://arxiv.org/abs/2512.22065v1)

v1 §3.1–3.2/§4.1、4.3–4.4。先双向教师到 block-causal 蒸馏，再 adversarial refinement；reference sink 和参考相对重编码限制窗口漂移，模型训练、运行时状态与音频阶段条件分别计。Self Forcing 累加消融非等价 factorial，部分高 motion 值伴随模糊/形变；表 1 是单 H20 的固定 5 秒短片计时，非交互端到端。该证据不足以替代已有滑窗/锚点取舍，保域内替代实现，不把另一同日稿的重叠逻辑归入本篇。

### [dUltra: Ultra-Fast Diffusion Language Models via Reinforcement Learning](https://arxiv.org/abs/2512.21446v1)

v1 §3.1–3.5/§4.2–4.4（只对联训差额深入）。条件 Bernoulli 选择位置、内容模型采样值；完整 rollout 的转移似然与最终文本边缘分开，作者实验用终局任务分、teacher 平均似然及步数。Fast-dLLM 初始化是防随机规划器一开始揭示过快；小/大块、数学/代码及推理系数变化可改变阶步与准确率。完整训练/rollout/控制费用不能从较少步数抹掉。Ch24 在冻结 denoiser 分支后补联合更新。作者代码页 12-24 指 arXiv 提交同一平台而非具名独立正文，代码记到次年 1 月；按当期假日下界及登记定 v1，不提前代码发布日期。

### [Efficient MoE Inference with Fine-Grained Scheduling of Disaggregated Expert Parallelism](https://arxiv.org/abs/2512.21487v1)

v1 §2.2–2.3 / §4.2–4.3 / §5.4–5.5。共享专家驻 Attention 侧，稀疏专家可先接收两路共用激活；A/E 各自切块并在约束下比较两种次序。分组更换和请求时调整不同；A6000/A10/H20 的表 5 用裁层模型和作者重实现 PPPipe，表 6 是固定分组在线到达设置，Qwen/H20 单机近持平。转发、调参、缓冲和归并仍付费，不由吞吐给生产排队或尾延迟背书。Ch55 在 Janus 与 Q-first 之间补固定分组内的两端粒度及共享专家依赖。

### [Rethinking Sample Polarity in Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2512.21625v1)

v1 §3–§5/表 1，用仅正、仅负、两者及粒度加权对比三个数学/通用/蒸馏底座；正样本常锐化已有模式，负样本可维持探索，但 Qwen3-8B-Base 正侧会学猜答案，负侧回报也可能波动，蒸馏底座单侧更差。方法分别调低概率的正 token 和高概率的负 token，需更细的 logprob 统计和训练调参。仅报该有限 text-RLVR 对照，不能把正负极性当跨目标的固定算法规则。

### [DPAR: Dynamic Patchification for Efficient Autoregressive Visual Generation](https://arxiv.org/abs/2512.21867v1)

v1 §3.2/§4.1/4.5、表 6。在固定 VQ token 网格，另训熵模型构造变长 patch，patch transformer 产条件，小 decoder 还原细粒度 token。ImageNet 256/384 与匹配平均长度的静态 patch 对照支持所测范围内更稳的阈值移动；熵是压缩代理，受额外模型训练、解码深度、最大 patch 与分辨率制约。保同 VQ/静态基线，不把训练 FLOPs 或平均 patch 数换算成实际服务提速。

### [Tilt Matching for Scalable Sampling and Fine-Tuning](https://arxiv.org/abs/2512.21829v1)

v1 §3/§4.1/表 1。以 stochastic interpolant 的奖励 tilt 目标拟合校正速度，条件协方差只是低阶解释；SD1.5 对比基座及 Adjoint Matching，ImageReward 有效改善但 DreamSim 反退，较强 AM 在所测目标上仍更好。需要从原生成器采样并付奖励评估/新速度训练，理论条件和数值设定不证明黑盒任意奖励正向；只保通用生成和图像结果，不采科学应用。

### [Semiparametric Preference Optimization: Your Language Model is Secretly a Single-Index Model](https://arxiv.org/abs/2512.21917v1)

exact v1 §2.3–2.5、§3–6 的相关假设/误差界。已知 sigmoid 可直接拟合偏好频率；未知单调 link 下，需要策略可实现、参考支持及比较覆盖，观测等价不必然是同一策略。可用 profile/orthogonal/ranking 等有条件目标，不把排序当 cardinal score；识别到正尺度和语境平移再在持出上下文校准散度预算。需付链接估计或比较结构约束、额外校准数据，v1 无真实 LLM 对照；不倒填后来实验。Ch34 保原 DPO 推导后补这一替代分支。

### [Unifying Learning Dynamics and Generalization in Transformers Scaling Law](https://arxiv.org/abs/2512.22088v1)

v1 §4.1/§5.1/§7.1–7.2 以简化 Transformer 的 SGD 连续近似和正定初始核、极宽 FFN 与 lazy 邻域导出优化、近似和估计误差三项。Theorem 7.1 给受限计算分配下的指数阶段与带对数修正的上界，不是所有 Transformer 的实际 C^{-1/6} 或经验最优 token/参数配比；若噪声尺度随数据恶化，上界可退化。只报有条件理论，不补实测、后续大修或全套证明。

### [Aerial World Model for Long-horizon Visual Generation and Navigation in 3D Space](https://arxiv.org/abs/2512.21887v1)

v1 §3.4/§4.2–4.3/§5。只保粗几何投影作为视频条件、分离历史与投影的调制；统一调制在更长预测的反侧，延长视距时会漂移/模式崩塌，纹理可失真，依赖深度/标定。作者的模拟与离线图像对照不能证明真实环境自主安全，只报告生成与观测差额，不采用航线、控制实施或运行细节。作者项目页后来内容不能倒填首版。

### [StereoVLA: Enhancing Vision-Language-Action Models with Stereo Vision](https://arxiv.org/abs/2512.21970v1)

v1 §III-A/B、§IV-B/D、§V。几何与语义经 pooling 后按通道拼接，辅助深度与动作 head 共训、运行不需额外预测；全图深度和无深度的消融下，全图可能拖累训练。多摄像设置各用匹配规模但模型/相机不同，不能归因给多一只相机；不同视角、标定与分辨率仍是成本，小物体与长时程反侧。只保所测具身任务的监督选择，不泛化成操作安全。

### [EVE: A Generator-Verifier System for Generative Policies](https://arxiv.org/abs/2512.21430v1)

v1 §3.5/§5/§6.2–6.3。将冻结 policy 的 proposal 与 VLM 诊断通过单独消费接口合并；SetTable-Place 变更辨别信息和诊断模型的局部消融，另一些任务反退。多模型诊断、再求值及运行代价不能省略，成功例转移图不是所有失败分母，更不授物理安全。只报告非操作性的设计与受测约束。

### [Demystifying ARM SME to Optimize General Matrix Multiplications](https://arxiv.org/abs/2512.21473v1)

v1 §IV-B/C、§VI-A/B/D。A/B 在共享 L2 对齐并打包、转置按读路线上融合、边角 tile 专门消费；Apple M4 Pro 上测 LLaMA/DeepSeek 派生 shape（随机数输入），同 Apple Accelerate、LIBXSMM 等比。非整除小边界降低 tile 利用，专用尺寸和 pack 付实代价；精度、维度与库限定单 kernel，不代表模型/端侧实时。该硬件的实测选型放报告。

### [DiverseGRPO: Mitigating Mode Collapse in Image Generation via Diversity-Aware GRPO](https://arxiv.org/abs/2512.21514v1)

v1 §3.2–3.3/§4.1–4.3。按生成语义簇的样本数奖励少见模式，另将约束集中在早期去噪（改去 variance 分母、后段不加）；分别消融。Flux.1-dev 与 SD3.5-M 的 LoRA 输出、采样步数与奖励口径分别记录；baseline 去掉 KL，等质量不等同目标/预算，增加前段约束有费用及边际收益。指标只代理多样性，不能签独立图像价值或无 mode collapse。

### [Perplexity-Aware Data Scaling Law: Perplexity Landscapes Predict Performance for Continual Pre-training](https://arxiv.org/abs/2512.21515v1)

v1 §3.2–3.4/Figs.1、2、4。对基座打分后对不同均值/散度的数据子集 bootstrap 拟合，再在固定 token budget 中逼近目标区域；作者自己观察单调拟合不能包实际点，两矩也来自同一分布。局部 holdout 只检验同量与同构造，不证明 PPL 是真实知识差或跨语料最优。保通用数据选择边界，不采用医学结论；评分、分桶、拟合和目标域再验都付费。

### [Leash: Adaptive Length Penalty and Reward Shaping for Efficient Large Reasoning Model](https://arxiv.org/abs/2512.21540v1)

v1 §2/§3.1/§4.1/§7。DAPO loop 加 primal-dual 长度控制和正确性 shaping；R1-Distill-Qwen-1.5B 与 Qwen3-4B、32×H20，原 checkpoint/常数罚 Leash-C/外部模型分别作比较。训练进度反映平均长度和约束满足率，不是每题可达；短目标与 OOD 逐项表现不同，工具/多轮未验；另付训练、评估多采样、适配，不将更短换算为时延 SLA。

### [Towards Long-window Anchoring in Vision-Language Model Distillation](https://arxiv.org/abs/2512.21576v1)

v1 Head-level Position Alignment、Experiments/表 1、3。教师头加权对齐及长距离注重的蒸馏，对直接 YaRN 等窗口放大以及普通 SFT，长短上下文收益不同；消融文字的目标符号有重复，只依据表和明确对象，不补配方。有限多图语境，额外 teacher/对齐与数据开销，不能用合成检索过关保证任意跨图语义。AAAI 实际书目/会议后到不替这次 v1。

### [AstraNav-Memory: Contexts Compression for Long Memory](https://arxiv.org/abs/2512.21627v1)

v1 §3.2/§4.1/4.3、表 3–5。冻结 DINOv3，轻投影/下采样接 Qwen2.5-VL-3B；GOAT/HM3D 对照拆固定 50 帧原长度、固定压缩增帧、不同压缩率。压得更激进时成功率反退，增加帧还可能换训练 split；32×H20 的训练内存与步时不代真实推理尾部或真实导航能力。只报告视觉历史预算取舍；作者记录 12-30 代码与后续权重不是本窗制品。

### [AstraNav-World: World Model for Foresight Control and Consistency](https://arxiv.org/abs/2512.21714v1)

v1 §3/§4/必要消融。Qwen2.5-VL 与 Wan2.2 视频生成通过联合目标交换预测视觉和动作表示，对照去掉关键分支，区分预测指标、模拟行动结果和少量实际样例；模型容量、附加训练与生成皆增加费用。改善不证明视觉物理正确、消除累积误差或任何开放环境安全；仅报告耦合的实证，与同作者的历史压缩是不同论文/机制。

### [How Do Agents Perform Code Optimization? An Empirical Study](https://arxiv.org/abs/2512.21757v1)

v1 §3/§4.3/§5。总 324/83 含候选 PR，验证比较有效分母为 280/77；Agent 报告性能验证的比例更低，实际优化类型大量重叠。数据集来源和仓库门槛不同、只观察公开报告，缺记录不能说未运行；样本并不证明因果，也未证合并后的运行时收益。该样本只用于限定验收证据，现有项目的重测门不变。

### [InstructMoLE: Instruction-Guided Mixture of Low-rank Experts for Multi-Conditional Image Generation](https://arxiv.org/abs/2512.21788v1)

v1 §3.2–3.3/§4.3、表 4–5。全局指令混合与 token-wise 路由不同，负载均衡不等功能差异，另在输出空间约束模型。8×H100/20K 步同协议比较高 rank LoRA、Top-k 及混用位置；个别 token 路由不稳，正交对照只验证作者任务分项，不证明功能覆盖或泛化。训练数据混合、router、各专家与独立结果核都计费，只报告编辑管线差额。

### [Fast Inference of Visual Autoregressive Model with Adjacency-Adaptive Dynamical Draft Trees](https://arxiv.org/abs/2512.21857v1)

v1 §IV-A/B、§V-B/C。按图像相邻位置初始化，再用已有接纳反馈在有限预算内调整宽深；在 MS-COCO/PartiPrompts 及作者采样模式核树对照。严验与 LANTERN 放松模式应分账，后者不继承原分布；树建造、target 批处理及低命中仍收费； 图像局部规律不能签任意视频/文本或 SLO。只保所测视觉负载。

### [GQ-VAE: A gated quantized VAE for learning variable length tokens](https://arxiv.org/abs/2512.21913v1)

v1 §II-A/B、§III-A–C/Figs.3–6。gate 决定保留哪些离散向量，辅助 head 恢复变长范围；固定 token VQ 以及按相同 bytes/token 缩小词表的 BPE 是两个不同对照。等压缩下 TinyStories 的 LM 收敛较快，不代表常用词表 BPE 的总体压缩被超越；神经编解码和初始化敏感性有成本，未证通用 lossless 或真实语言吞吐。

### [iSHIFT: Lightweight Slow-Fast GUI Agent with Adaptive Perception](https://arxiv.org/abs/2512.22009v1)

v1 §3.1/§4–5/表 4–5 与 S.8。2.5B 的快速隐式理解可触发细粒度 UI 局部感知；固定快、固定慢与动态路径以及视觉模块消融对照。误选快路会漏细节，误选慢路额外付成本；action match 不是实际任务完成、权限或真实副作用验收。只报告所测 Android/GUI 评价的感知取舍，不把同日 MAI-UI 的端云治理能力归给 iSHIFT。

### [Prefill vs. Decode Bottlenecks: SRAM-Frequency Tradeoffs and the Memory-Bandwidth Ceiling](https://arxiv.org/abs/2512.22066v1)

v1 §III-B/§IV-H/J/K 模拟 45nm 通用 systolic accelerator，OpenRAM 静态/动态能耗、LLMCompass 延迟与 ScaleSIM 度量拼合。固定容量/频率扫点、再改外存带宽：预填可因缩时少付漏电，decode 达屋顶后升频收益变小；扩大带宽会改变 EDP 位置。非硅片实测或 SKU 建议，受阵列、驻留与工具模型约束，仅报告能耗敏感性。

### [See Less, See Right: Bi-directional Perceptual Shaping For Multimodal Reasoning](https://arxiv.org/abs/2512.22120v1)

v1 §3.1–3.3/§4.1/4.3、表 2–3。原图和保留证据图做一致性时，纯文本捷径仍可通关；再让删除证据的视图与原图分离，分别消融与比较训练次序。Qwen2.5-VL-7B 的 VQA、图表及合成 mask 是受限代理，一般模型又经历额外 GRPO，不把新增训练预算下的总差额全部归入两个约束。噪声、覆盖及独立物理因果未验，只报告训练对照。

### [Scene-VLM: Multimodal Video Scene Segmentation via Vision-Language Models](https://arxiv.org/abs/2512.21778v1)

v1 §4.5.2/App B.1–B.2/Fig.9/表 10。Comprehensive 为每个镜头输出 Yes/No，Concise 只给认为阳性的 ID，后随 Yes 条件已改变；重复五次的替代在有限对照更慢且更差，短列表不用估阈值时仍较便宜。MovieNet 等离线样本只支持 PR 权衡，不是校准概率，焦点窗口含后侧观察，输出因果不等在线输入因果。Ch66 补候选支持与报告分母的关系，而非另写视频分割方法。

### [An Equivariance Toolbox for Learning Dynamics](https://arxiv.org/abs/2512.21447v1)

v1 §3.1–3.2、§4–5。连续变换以特征方向导出一二阶关系，离散变换不能取同一导数，约束限在固定点集；§5.4 的驻点曲率退化特例有前作。已有 Noether/对称性结果放在这个框架下不是新发现；新域是一般等变和离散条件。需验证参数/输出变换及可微性，不能从局部曲率推所有训练轨迹、优化器或模型收敛。仅报告该受限理论。

### [Generative Actor Critic](https://arxiv.org/abs/2512.21527v1)

v1 §3.1–3.3/§4–5、表 1 等。以连续计划潜变量同时表示轨迹/回报，分别核最优期望的推断和针对较高回报的条件采样，offline→online 维持 ELBO 但加 replay/真实探索。D4RL MuJoCo/Maze2D 多轨对照不等真实控制或 LLM 采纳；回报模型、额外优化/rollout 会失配，不能由一次高回报拟合批准任意目标可达。

### [Gamayun's Path to Multilingual Mastery: Cost-Efficient Training of a 1.5B-Parameter LLM](https://arxiv.org/abs/2512.21580v1)

v1 §3.1–3.3/§5.1–5.4/§7。非英语覆盖起步，后期英语和质控份额增加，另有 annealing、扩上下文及后训；同 1–2B 评测对手的 tokenizer、数据、总训练预算不同。保同一模型分阶段设计及俄语/多语局部结果，不能把榜单归因于英语阶段或保证所有低资源语种。多源数据、分词、长窗口及后训成本在账；12-29 的 v2 提交不是本窗新公开。

### [Hyperion: Low-Latency Ultra-HD Video Analytics via Collaborative Vision Transformer Inference](https://arxiv.org/abs/2512.21730v1)

v1 §III–IV 将 patch importance 与传输质量设定绑定，并保本地/远端预测的加权汇合，解决全本地慢与全上送重的不同条件。主要效率/准确率对照在真实网络 trace 驱动的模拟，原型主要给 overhead，链路恶化仍有视觉信息损失，额外评分、传输和融合不能省略。[8 月 ICUI 题名排期](https://www.isocui.org/download/ICUI_2025_SESSION_SCHEDULE/spe#page=15)不含可比正文；保它为同项目早报告线索，不靠 12-25 提交字段确定日。只报该 Vision Transformer 视频分析配置，不推监控部署或性能保证。

### [Bridging the Copyright Gap: Do Large Vision-Language Models Recognize and Respect Copyrighted Content?](https://arxiv.org/abs/2512.21871v1)

v1 Experimental Setup/Main Results、表 1/Fig.7。固定视觉语料的有/无声明、人为类别和多个模型的输出相似性/拒答口径；可见声明仍不能保证模型识别或采用规则，拒答指标也不等政策实际执行。多模态评分、元数据识别与误拒测试都有成本；相似度和实验行为不构成法律合规判断。仅采用防御评价分责，不展开诱导获取内容的手法；AAAI 正式版是后到事件。

### [Robust Federated Fine-Tuning in Heterogeneous Networks with Unreliable Connections: An Aggregation View](https://arxiv.org/abs/2512.22035v1)

v1 §III–V/表 5。服务端用可得公开样本补缺类别，再按已到达模型与全局类别目标调聚合权重；逐轮 realization 推导不依赖整齐的故障概率模型，但仍需损失/异质性、训练步数与类别支持等前提。CNN/ResNet/ViT 和全量/LoRA 的受控故障矩阵、对权重和补训的消融不能给任意设备或 LLM 收敛及隐私保证；公开数据不覆盖时该补偿无从认证，需付更新/估计/服务端训练。

### [RLLaVA: An RL-central Framework for Language and Vision Assistants](https://arxiv.org/abs/2512.21450v1)

v1 §3.1–3.2/§4.3–4.4/§5.1、5.4。算法、环境轨迹与引擎用分离接口，rollout 前同步 actor，训练与推理在同卡轮换驻留，默认 FSDP2 CPU offload。Qwen3-VL-4B 的计数/数学单卡峰值是局部可行点，不代表所有数据与模型；受测多轮生成也有专用基线胜出。额外主机内存、搬运、checkpointing 和阶段切换须计，现有分离/共置设计不改。

### [TAMEing Long Contexts in Personalization: Towards Training-Free and State-Aware MLLM Personalized Assistant](https://arxiv.org/abs/2512.21616v1)

v1 §4.2–4.5/§5.3/表 3。动态历史保短期状态，模型在触发时把判断为长期的属性移入稳定库、丢弃较旧暂态；检索后另对上下文。LCMP-H 去一类记忆或去对齐影响结果，两个库不是独立真值，两代状态写错/过期使个性化偏离；存储持续性、迁移调用、读取和纠错都付费，局部 benchmark 不证长期真实偏好。Ch77 的 typed transition 已实际用本次语言与默认语言分别保留 session 和持久态，并把分类建议与迁移提交分开；本篇剩余概念级实现不替换该设计。

### [SymDrive: Realistic and Controllable Driving Simulator via Symmetric Auto-regressive Online Restoration](https://arxiv.org/abs/2512.21618v1)

v1 §III/§IV 的 paired-view 恢复使用已知视图约束，较大视角的恢复按有限顺序传播，再将物体外观编辑留给条件修补。对照检验新视图画质/一致性与并入场景视觉质量，不把两种指标拼成动态安全，可能积累误差且额外生成和相机条件均收费。只保通用视觉恢复与实验证据，驾驶动作、车辆行为与环境反事实不采用。

### [Flexible Multitask Learning with Factorized Diffusion Policy](https://arxiv.org/abs/2512.21898v1)

[RSS 早稿](https://sites.google.com/stanford.edu/ood-workshop-rss-25/accepted-contributions)已披露观测条件的专家输出融合与局部适配，旧表 VIII 是专家数对照。12 月 exact v1 [§IV-E6/表 VIII](https://arxiv.org/pdf/2512.21898v1#page=6)新增原 checkpoint、适配后不 replay、每旧任务 replay 5 条示范三者在同四个 LIBERO 旧任务上的配对，给出新增设计反证：冻结专家仍明显退旧任务，少量回放部分恢复而非不遗忘。观测 encoder 和 router 仍可变化，表未单独归因；只覆盖两个新任务和小样本回放，不证明终身策略、零成本或真实动作安全。Ch26 现有 ExpReS-VLA/RECALL 段已要求独立验新任务与旧任务保持，并指出固定子模块不保证行为、仅更新新任务仍会遗忘及回放需预算；这里补报告的实证，不重复书稿。

## 5. 缺口与下一步

当窗可执行的来源、证据和书稿工作已处理完毕；以下是明确隔离的外部保留项。

本窗终态保留项不用于正面证据、候选、Books 或无遗漏/效能/安全断言：

- OpenAI/Anthropic Research 主目录、Google publications、Qwen/Hunyuan/MiMo Blog 的完整历史切片及原 arXiv 日列表/Agent 历史接口未恢复；已有邻接切片和定点作者替代见 §2，不将辅助搜索当索引快照。重开条件：对应官方历史分页或可定位到该窗口的作者正式原件。原 59 个已读条目的 arXiv 日期已排除本补充窗；若收到具名作者早发，只重开该身份。
- 1-bit PTQ [21651](https://arxiv.org/abs/2512.21651v1)、CAT [22087](https://arxiv.org/abs/2512.22087v1)、SWE-RM [21919](https://arxiv.org/abs/2512.21919v1)、Teaching Errors [21422](https://arxiv.org/abs/2512.21422v1)、双工行为 [21706](https://arxiv.org/abs/2512.21706v1) 与 Agent 信息论 [21720](https://arxiv.org/abs/2512.21720v1)：具名同题审稿材料或实质差额有线索，但历史可见日期/所对应版本未证，原论坛出现验证时停止。重开条件：可合规访问的有日期同版本论坛公开记录、作者日期与同版手稿或出版方可核快照，才能确认早发或本日不同增量。SWE-RM 的 ICLR 2026 展示日期不替代匿名稿公开时间；arXiv 的日期联合界也不解决早稿。
- [Yume-1.5](https://arxiv.org/abs/2512.22096v1) 作者仓库宣称 12-26 报告/模型发布，固定 12-26 模型卡只有元数据，12-29 卡与技术差额只链接当时 arXiv/项目页，尚缺与作者声明吻合的精确早期正文和公开证据。重开条件：带日期的作者报告快照、公开视频技术原件或预计制品的实际可用版本说明。不能以仓库/HF 提交或当前页倒推。

窗外：12-30 美东延期批次所对应的 2026-01-01 BJT、以及 WeDLM 已去重的 12-30 BJT arXiv v1 不进入本窗。其他日期不随此补查调整。

## 6. 复核

复核者：`01a1fdd4-28c3-7760-a486-b8966b35241a`（独立于本日作者）。
结论：通过

本轮同一独核者已对实际报告六部分完成日级语义复核。按来源、主题和理由抽检负侧，复核全部 45 个拟入选家族及实际触发的日期/修订、评价反证与证据边界；抽检不是重读全部标题或附件。核准一项重要修订，核实际七处 Books 正文与直接两侧，以及四项已有覆盖的具体论点。独核的样本、未检查范围和实际磁盘记录见[本日独立复核](../_sources/daily-20251230/REPAIR_REVIEW_20261121.md)；[原独核](../_sources/daily-20251230/ROOT_ADMISSION_REVIEW.md)仅支撑保留层。结构和引用核验另见[作者过程](../_sources/daily-20251230/REPAIR_20261121.md)，不替代语义验收。
