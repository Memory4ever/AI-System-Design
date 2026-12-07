# Daily Research — 2024-12-03

**规范：** V3
**窗口：** 2024-12-02 ～ 2024-12-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:53:16+08:00

## 1. 结论

这批材料最直接改变的是 hybrid LLM 的前缀缓存判断：命中相同文本，不代表每一层都持有该前缀末端的可恢复状态。Marconi 把**在哪些事件保存状态**与**按什么价值淘汰状态**拆开；已整合到 `INFER-KV-CACHE`。这个取舍对短请求并不总有利。另有受控证据分别指出，早期层增长省的算量可能要靠后期补还，视觉 token 的退出、去噪步缓存和 NIAH 都有容易被常见配置或指标抹去的变量。没有把这些局部结果提升为通用训练、质量或服务保证。

当天的 arXiv 名单合并感恩节递延稿，原始容器显著宽于项目主题。按约定分类和主线切片纳入 36 个去重材料家族，28 项标准审阅、8 项深入审阅（其中 4 项为实质修订、3 项为安全复核）。Books 1 项整合、1 项已有覆盖，其余仅报告。首公开、较早结果的当日新增对照、实质修订分开，GitHub 权重提交、arXiv 提交日、后续正式发表均不代替当日公开依据。历史目录缺档是外部保留，见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 2024-11-18 至 12-05 片段换算北京时间；截至上一近邻是 11-21 red teaming，后一近邻 12-04 客户实践、12-05 o1 card | 已检查 | 本窗 RSS 无记录；不延用后续 o1 条目。 |
| SRC-ANTHROPIC | [前档](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news)与[后档](https://web.archive.org/web/20241204032124/https://www.anthropic.com/news) Newsroom 顶部相邻日期，11-26 styles 后，下一档条目 `2024-12-03T19:40Z` 已超本窗；[Haiku 调价原页](https://www.anthropic.com/news/3-5-models-and-computer-use)亦标 12/03 | 已检查 | 仅按可恢复官方 Newsroom 条目覆盖；附近 arXiv 论文仍由 arXiv 条目识别。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 与 [Google Publications](https://research.google/pubs/)，配合官方域限定日期检索及作者身份复位；ACID 原稿由当日 arXiv 新稿命中 | 受阻 | 当前索引与定点原稿可看，目标日两目录连续历史页未恢复；不能据搜索未命中判空。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与官网日期定点；[当日中途新闻快照](https://web.archive.org/web/20241202065153id_/https://ai.meta.com/blog/)可见直到北京 14:51；官方 [BiMediX2](https://ai.meta.com/blog/bimedix-built-with-llama/) 是医疗应用文章 | 受阻 | 可关闭这个具名文章，但现有快照和当前目录不能代替完整自然日的历史研究索引。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 原始时间换到北京时间，2024-11-28 QwQ 至 12-25 QVQ 的连续条目段 | 已检查 | 本窗无 RSS 记录。 |
| SRC-DEEPSEEK | [DeepSeek API 历史日志](https://api-docs.deepseek.com/updates/) 2024 年近窗三项（09-05、12-10、12-26）、官网和 DeepSeek 名称 arXiv 定点 | 受阻 | API 日志本窗无条，官网历史发布目录未恢复；arXiv 中使用 DeepSeek 作实验模型不算官方发布。 |
| SRC-MOONSHOT | [Kimi 平台 changelog](https://platform.kimi.com/blog/posts/changelog) 2024-11-04 和 12-02 原分节，结合 [MoonshotAI](https://github.com/MoonshotAI) 当日主题定点 | 已检查 | 12-02 是资源列表界面/排序、一个企业实体可关联多个账号及发票修复；无模型、推理复用或可迁移多租户隔离机制披露。11-04 的 Context Caching 才是另一事件。 |
| SRC-TENCENT-HUNYUAN | 用户指定暂停本来源及不可与之分开的材料 | 受阻 | 未访问、未筛、不宣称无命中；只有用户明确恢复才重开。 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 及[GLM-4-Voice 官方实现](https://github.com/THUDM/GLM-4-Voice) 近窗日期；12-03 索引标签不能覆盖 10 月已有官方实现的事实 | 受阻 | 当前目录无可分页到本窗的连续 2024 技术发布记录，定点未支持当日事件。 |
| SRC-BYTEDANCE-SEED | [Seed 论文](https://seed.bytedance.com/en/public_papers)与[研究博客](https://seed.bytedance.com/en/research) 2024 年过滤、US locale：论文 offset 0、20，第二段已越过到 10 月及之前；博客 offset 0、20，后页 has_more=false。`2024-12-02T16:00Z` 是北京时间 12-03 [FullStack Bench 目录日期](https://seed.bytedance.com/en/public_papers/fullstack-bench-evaluating-llms-as-full-stack-coders)，不在本窗 | 已检查 | 以官方目录支持的来源范围为限。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术入口](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)近窗定点，加[千帆官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 12 月与 11 月两节，12-04 与 11-29 之间无 12-02 条 | 受阻 | 千帆日志子入口可核，不代替文心技术博客完整历史发布目录。 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://github.com/XiaomiMiMo/MiMo) 首代代码与模型公告为 2025-04-30 | 不适用 | 2024-12-02 尚无该专项公开序列；不以此判断 2024 小米其他业务。 |
| SRC-MINIMAX | [官网技术博客](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[MiniMax-AI](https://github.com/MiniMax-AI) 和 [Agent 技术入口](https://agent.minimax.io/docs/techblog) 近窗定点；能验证后来的模型目录，不能覆盖当时既存团队 | 受阻 | 缺涵盖本窗的 2024 MiniMax/Hailuo 官方技术目录；后建 Agent 博客无须回扫。 |
| SRC-ARXIV | [原始 CS 公告档](https://web.archive.org/web/20241202033509id_/https://arxiv.org/list/cs/new) 标 Monday, 2 December 2024；[官方节假日安排](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)为美国 12-01 20:00 ET，换算北京 12-02。New/Cross/Replacement 均按 12 类主题收窄，完整题摘后筛，修订只检查相关增量。见[发现记录](../_sources/daily-20241203/DISCOVERY.md) | 已检查 | 534/75/396 是三种宽列表原始行数，不是逐条关闭数；结论不外推全集。 |
| 表外：[NVIDIA Research](https://developer.nvidia.com/blog/advancing-the-accuracy-efficiency-frontier-with-llama-3-1-nemotron-51b/) | Puzzle 首发线索触发：9-23 同作者已公开 block distillation/NAS 及 51B/40B；定点分离当日消融证据 | 已检查 | 不将 51B 模型、权重、部署及首轮吞吐当作本日首次。 |
| 表外：[Microsoft CogACT](https://cogact.github.io/) | 定点检查 [作者项目历史](https://github.com/cogact/cogact.github.io/commit/fa25e2a33cab3a56a25371a649f4a5cb6515c369)、[模型记录](https://huggingface.co/CogACT/CogACT-Base/commits/main)与 arXiv 原始发布批次 | 已检查 | 早期权重入库不等于早期全文公开；不把 commit 时间改名为页面部署时间。 |
| 表外：[KAIST](https://library.kaist.ac.kr/search/detail/view.do?bibCtrlNo=1097177&flag=dissertation) | PREBA 的同作者早期论文目录定点；摘要已有 MIG 预处理瓶颈与 FPGA offload，不把这些部分记作新披露 | 已检查 | 此处只采用 arXiv v1 新组合中的 per-slice 动态 batching 对照，不主张 FPGA 机制的首发。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Marconi: Prefix Caching for the Era of Hybrid LLMs](https://arxiv.org/abs/2411.19379v1) | 2024-12-02 | 区分纯输入共享/追加历史做状态准入，混合 KV/SSM 按边际收益逐出；3 + 2 + 3 = 8 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态) |
| [A Simple and Provable Scaling Law for the Test-Time Compute of Large Language Models](https://arxiv.org/abs/2411.19477v1) | 2024-12-02 | 分开预算给独立候选和带条件下界的重复 pairwise judge；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定理作用域是逐题与既定比较程序，不改一般推理预算模型。 |
| [Timestep Embedding Tells: It’s Time to Cache for Video Diffusion Model](https://arxiv.org/abs/2411.19108v1) | 2024-12-02 | 用 timestep 调制后输入变化估计去噪输出复用误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阈值、拟合和质量收益依配置。 |
| [Active Data Curation Effectively Distills Large-Scale Multimodal Models](https://arxiv.org/abs/2411.18674v1) | 2024-12-02 | 用同一学生下的教师信号改选训练 batch，可与显式蒸馏叠加；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对比式视觉文本预训的选择/计算对照，不外推其他训练目标。 |
| [Accelerating Multimodal Large Language Models via Dynamic Visual-Token Exit and the Empirical Findings](https://arxiv.org/abs/2411.19628v1) | 2024-12-02 | 用文本状态训练逐请求的 visual-token exit gate；2 + 2 + 2 = 6 | 标准完成 | 仅报告：以 FLOPs 为主，尚不足确定 serving 策略。 |
| [CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation](https://arxiv.org/abs/2411.19650v1) | 2024-12-02 | VLM 认知向量后接连续 diffusion action chunk；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的 action head/action chunk 区分。 |
| [Initialization using Update Approximation is a Silver Bullet for Extremely Efficient Low-Rank Fine-Tuning](https://arxiv.org/abs/2411.19557v1) | 2024-12-02 | 先用目标任务初始梯度确定固定低秩左右基，再训 r×r 更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：初始化及任务配方收益，不等于全量微调轨迹或总成本。 |
| [DENIAHL: In-Context Features Influence LLM Needle-In-A-Haystack Abilities](https://arxiv.org/abs/2411.19360v1) | 2024-12-02 | NIAH 独立变化数据项长、字符类型与 pattern，识别构念边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控测试用例，不代表自然文档能力。 |
| [Puzzle: Distillation-Based NAS for Inference-Optimized LLMs](https://arxiv.org/abs/2411.19146v1) | 2024-12-02 | 新论文中的解耦 block library、相同吞吐目标下 MIP vs greedy / 参数计数消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：9 月已公开核心路线；仅保当日受控新增，不改部署采购结论。 |
| [Spatiotemporal Skip Guidance for Enhanced Video Diffusion Sampling](https://arxiv.org/abs/2411.18664v1) | 2024-12-02 | 同一去噪器跳层构造弱 guidance 分支，不再训练额外模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：替代弱模型的一种采样配方，依骨干和指标。 |
| [AC3D: Analyzing and Improving 3D Camera Control in Video Diffusion Transformers](https://arxiv.org/abs/2411.18673v1) | 2024-12-02 | 通过频域与层探针修改相机条件的时窗和注入层，区分相机与场景运动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定相机条件视频生成对照，不证明真实世界状态。 |
| [Embodied Red Teaming for Auditing Robotic Foundation Models](https://arxiv.org/abs/2411.18676v1) | 2024-12-02 | 把任务可行性、成功与物理安全分别评估，暴露模板指令盲点；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有界防御评估证据，不把仿真结果当现场安全认证。 |
| [On the Effectiveness of Incremental Training of Large Language Models](https://arxiv.org/abs/2411.18700v1) | 2024-12-02 | 对照固定深度训练，逐层扩容早段省算但追平损失的总算量未占优；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单架构与增长调度的负面边界。 |
| [Random Walks with Tweedie: A Unified Framework for Diffusion Models](https://arxiv.org/abs/2411.18702v1) | 2024-12-02 | 在噪声层级上的随机游走把训练用 score 与采样 schedule 解耦；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同 schedule 的计算预算不可直接比较。 |
| [UOE: Unlearning One Expert Is Enough For Mixture-of-experts LLMS](https://arxiv.org/abs/2411.18797v1) | 2024-12-02 | 将路由漂移同 utility 损失分开检验，用目标 expert+router anchor 局部化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不能从 benchmark 遗忘推出数据删除或安全。 |
| [Automating Energy-Efficient GPU Kernel Generation: A Fast Search-Based Compilation Approach](https://arxiv.org/abs/2411.18873v1) | 2024-12-02 | 编译搜索显式优化板上能耗，而非按最低延迟假定能耗最优；2 + 1 + 2 = 5 | 标准完成 | 仅报告：operator 形状和设备内实验不改端到端预算结论。 |
| [ICLERB: In-Context Learning Embedding and Reranker Benchmark](https://arxiv.org/abs/2411.18947v1) | 2024-12-02 | 区分检索相关性排名和下游 ICL 效用排名；2 + 2 + 2 = 6 | 标准完成 | 仅报告：下游任务与取样构造受限。 |
| [Beyond Logit Lens: Contextual Embeddings for Robust Hallucination Detection & Grounding in VLMs](https://arxiv.org/abs/2411.19187v1) | 2024-12-02 | 区分看到同属性与把属性绑定到正确对象，用中间层 contextual token 检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部统计代理不是最终事实校验。 |
| [GRAPE: Generalizing Robot Policy via Preference Alignment](https://arxiv.org/abs/2411.19309v1) | 2024-12-02 | 用同起点的成败轨迹、分阶段成本给 VLA 偏好信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务/成本与安全边界依环境配置。 |
| [Towards a Mechanistic Explanation of Diffusion Model Generalization](https://arxiv.org/abs/2411.19339v1) | 2024-12-02 | 对照全图经验去噪器，局部 patch 后验在前/反向路径上更贴合所测网络；2 + 1 + 2 = 5 | 标准完成 | 仅报告：近似证据不足以断言网络通用生成机制。 |
| [Auto-RAG: Autonomous Retrieval-Augmented Generation for Large Language Models](https://arxiv.org/abs/2411.19443v1) | 2024-12-02 | 用合成 decision traces 训练何时重查、改写查询和停止；2 + 2 + 2 = 6 | 标准完成 | 仅报告：策略效用依检索、上下文与预算，非通用 agent 保证。 |
| [KV Shifting Attention Enhances Language Modeling](https://arxiv.org/abs/2411.19574v1) | 2024-12-02 | 将邻位 key/value 对齐直接放进 attention 以压浅 induction 电路；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控 toy induction 与私有预训对照，不是 KV cache 优化。 |
| [Reverse Thinking Makes LLMs Stronger Reasoners](https://arxiv.org/abs/2411.19865v1) | 2024-12-02 | 教师合成反问与逆解，和 forward-only 蒸馏作受限对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：配方不证明推理时已进行逻辑逆证。 |
| [Critical Tokens Matter: Token-Level Contrastive Estimation Enhence LLM's Reasoning Capability](https://arxiv.org/abs/2411.19943v1) | 2024-12-02 | 正/负轨迹模型的 token likelihood 差异给 DPO 局部权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：重采样干预与数学基准不证明普适因果定位。 |
| [PREBA: A Hardware/Software Co-Design for Multi-Instance GPU based AI Inference Servers](https://arxiv.org/abs/2411.19114v1) | 2024-12-02 | 在较早 MIG FPGA 预处理基础上增加 per-slice 动态 batching 的系统对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非 autoregressive LLM 的切片负载，保数据路径瓶颈的反例。 |
| [Towards Evaluating Generalist Agents: An Automated Benchmark in Open World](https://arxiv.org/abs/2310.08367v2) | 2024-12-02 | v2 追加任务实例可执行验证、跨任务/任务内评估与人工对照；重要修订，不重复评分 | 深入完成 | 仅报告：Minecraft 与有限人工比较，不认证开放世界泛化。 |
| [Cherry on Top: Parameter Heterogeneity and Quantization in Large Language Models](https://arxiv.org/abs/2404.02837v2) | 2024-12-02 | v2 加 2-bit 极端对照和限制；重要修订，不重复评分 | 深入完成 | 仅报告：极端压缩只证有限 perplexity，不等价在线执行。 |
| [Deliberate Reasoning for LLMs as Structure-aware Planning with Accurate World Model](https://arxiv.org/abs/2410.03136v2) | 2024-12-02 | v2 新增同基座下搜索法的生成 token 开销对照；重要修订，不重复评分 | 深入完成 | 仅报告：领域任务的有限预算证据，模拟状态不是环境真值。 |
| [SAM Decoding: Speculative Decoding via Suffix Automaton](https://arxiv.org/abs/2411.10666v2) | 2024-12-02 | v2 增加 retrieval gate 与 draft 长度的速度/接受数失配风险；重要修订，不重复评分 | 深入完成 | 仅报告：装置依阈值与负载，非默认值或 production speedup。 |
| [DHCP: Detecting Hallucinations by Cross-modal Attention Pattern in Large Vision-Language Models](https://arxiv.org/abs/2411.18659v1) | 2024-12-02 | 首个输出 token 的跨模态 attention 作为低开销筛查信号，并分析 false alarms；2 + 1 + 2 = 5 | 标准完成 | 仅报告：判别任务中的风险代理，不是事实验证器。 |
| [Immune: Improving Safety Against Jailbreaks in Multi-modal LLMs via Inference-Time Alignment](https://arxiv.org/abs/2411.18688v1) | 2024-12-02 | 不再单靠训练对齐，用 safety reward 在推理端约束解码，明示模型与分布差距；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有条件的安全对照，不产生越权路径或保证。 |
| [ELEMENTAL: Interactive Learning from Demonstrations and Vision-Language Models for Reward Design in Robotics](https://arxiv.org/abs/2411.18825v1) | 2024-12-02 | VLM 从示教提奖励特征，权重交给 IRL，再用偏差反馈修特征；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟任务设计与离线试验，非真机适用性。 |
| [Knowledge Database or Poison Base? Detecting RAG Poisoning Attack through LLM Activations](https://arxiv.org/abs/2411.18948v1) | 2024-12-02 | 区分应答错误、普通幻觉与受污染资料影响，用 activation probe 做检测对照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御检测局部评价，不承诺资料完整性。 |
| [DisCoRD: Discrete Tokens to Continuous Motion via Rectified Flow Decoding](https://arxiv.org/abs/2411.19527v1) | 2024-12-02 | 保留离散 motion tokenizer 的上游接口，在解码端用 continuous flow 改善帧间动态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测人体姿态表示和指标，不是可部署轨迹保证。 |
| [Perception Test 2024: Challenge Summary and a Novel Hour-Long VideoQA Benchmark](https://arxiv.org/abs/2411.19941v1) | 2024-12-02 | 早期挑战的当日人类/模型及滑窗对照，区分视频覆盖与理解跨度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模无旁白协议，不作为已泛化全类时序能力。 |
| [T2Vid: Translating Long Text into Multi-Image is the Catalyst for Video-LLMs](https://arxiv.org/abs/2411.19951v1) | 2024-12-02 | 直接测增帧与时间顺序混杂，并用长文本构造多帧指令作混合消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成监督/有限 benchmark 对照，不能代替真实轨迹数据。 |

## 4. 证据与知识整合

### [Marconi: Prefix Caching for the Era of Hybrid LLMs](https://arxiv.org/abs/2411.19379v1)

§3–4、Fig. 2–5、Eq. 1–2：旧思路把每个可切前缀都做成检查点，逐 token KV 可供较长命中复用，但过期的 fixed-size SSM 快照很少被访问，内存却为每份持续计费。§4.1 在纯输入重复的第二次请求识别 radix 分叉并保存，第三次起才受益；预计重复上轮输入加输出则在末 decode 后立即保存。缓存命中须同时得到前缀完整的 Attention KV 与该末端的 SSM 状态，不能从更晚的 SSM 回滚出中间状态。淘汰比较归一化 recency 与边际可省 FLOP/驻留字节，已保留祖先时不重复计算其贡献。单子中间节点可清除自身 SSM，子节点仍继承原 KV。准入以少覆盖一些分叉换更少闲置状态，不是免费 exact rollback。

§5.1–5.4、Fig. 7–12：LMSys、ShareGPT、SWE-Bench 回放，主命中率对照为 7B hybrid（4 Attention/24 SSM/28 MLP），FP16；TTFT 用 4×A100-40GB 的 Jamba-1.5-Mini。`vLLM+` 和 `SGLang+` 为作者扩展的对照，后者用相同准入而保 LRU。SWE-Bench 示例在长请求有改善，同时短请求命中和 P5 TTFT 反退；中等内存竞争比两端更有优化空间，纯 Transformer 对照没有拉开。不是现行引擎默认性能、不保证服务 SLO，未运行代码或复现实验。已写入并 POST 复核 [Ch45 的 Sparse Recurrent Checkpoint 小节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态)，区分恢复位置、状态准入与淘汰；没有改相邻 exact replay 或低精存储路径。

### [A Simple and Provable Scaling Law for the Test-Time Compute of Large Language Models](https://arxiv.org/abs/2411.19477v1)

§2/定理 1 与附录 A：每题独立采样候选；对每个实际正确/错误候选对，独立重评并假设其选对概率具有统一下界 `p_comp > .5`。第一项失败率是没有正确候选，第二项是正确候选在多轮比较中被淘汰。改变生成次数不会补上一个无信息的 judge。§3/Fig. 3 是 MMLU-Pro 各类抽 100 题，最终选择题选项作真值；经验 `p_comp` 不等于已核实每题每对的最坏下界，部分知识性任务改善小。每轮内可并行但轮间有依赖，调用数也不等时延或 token 成本。

### [Timestep Embedding Tells: It’s Time to Cache for Video Diffusion Model](https://arxiv.org/abs/2411.19108v1)

§3.2–3.4：调制后的噪声输入相对 L1 变化经拟合后累计，未过阈值复用上次输出；过阈值重算并清零。§4/Table 1、3 比较 Open-Sora、Open-Sora-Plan、Latte 与 PAB 等，用 A800-80GB/FlashAttention，报告 VBench 加参考图像相似性指标和推理耗时；如 Fig. 1 是 Latte 的单卡 16 帧 512×512，不与其它规格混算。拟合采样、阈值和极端跳步的相似度代价仍在，compute savings 不证明动作/布局的逐例一致。

### [Active Data Curation Effectively Distills Large-Scale Multimodal Models](https://arxiv.org/abs/2411.18674v1)

§3.2–3.3 看教师选择与软目标如何分工：从较大的候选批量，用教师与学生的 contrastive loss 信号选择更可学习的样本，ACED 再叠加显式蒸馏。§4.2–4.5、Fig. 3–5 在不同学生、数据、samples seen 下对照显式 KD；较好推理 FLOPs–任务曲线绑定 image/text encoder 和 zero-shot 评估，不能把候选批量打分看作免费，也不能把 inference FLOPs 换成上线延迟。未重跑预训练。

### [Accelerating Multimodal Large Language Models via Dynamic Visual-Token Exit and the Empirical Findings](https://arxiv.org/abs/2411.19628v1)

§3、§4.3/Table 1–4，用轻量可学习 gate 从文本 token 表征决定是否在此层结束对视觉 tokens 的使用；不是看到弱 attention 就删单个 token。LLaVA/VILA/Eagle/InternVL 上节省与准确率随任务而变，细节密集题的退出空间往往更小；比较含 FastV/ToMe。以 benchmark 准确率和 TFLOPs 为主，未校验变长批次的实际排队、端到端耗时和失败回退。

### [CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation](https://arxiv.org/abs/2411.19650v1)

§3.1–3.4、§4.1–4.4：VLM 读图与语言，把认知向量交给 DiT 连续动作模块，生成多个时间步再逐轮重观察，与将所有动作编码成普通离散语言 tokens 不同。SIMPLER 及 Realman/Franka 桌面任务比较 OpenVLA 等，动作头规模、训练与控制栈并非在每项对照都相同；不授任意本体、安全或闭环实时保证。[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约) 已区分动作轨迹提案与独立 controller、安全提交和观察更新，不添加重复机制。论文公开日期取 arXiv New；较早作者模型仓提交是制品记录，不代替首次正文。项目初始内容提交及随后的论文链接替换均在本北京时间窗口，没有拿 commit 推断页面首次在线时刻。

### [Initialization using Update Approximation is a Silver Bullet for Extremely Efficient Low-Rank Fine-Tuning](https://arxiv.org/abs/2411.19557v1)

§3.3–3.6/Alg. 1：在目标任务的初始梯度上做低秩近似以选定左右基，训练只动中间 `r×r`；梯度初始化本身仍要反传和分解。§4/Table 1–3 报告 BF16 基模、单 A6000、三 seed 平均，比较 LoRA/LoRA-XS 与不同任务，`#Params` 只指训练参数；低秩投影内的数学成立不推出任意后续全量梯度仍在同一子空间，也不意味着显存/训练时长按参数数同比缩小。

### [DENIAHL: In-Context Features Influence LLM Needle-In-A-Haystack Abilities](https://arxiv.org/abs/2411.19360v1)

§3.2、§4–5/Fig. 2–6 分别改变 KV 对数量、每项长度、字符类型与规律是否被打破。GPT-3.5 与 LLaMA-2 7B 在所测设定不具相同位置曲线；自然语言的 ROUGE-1 对改写正确答案也会低估，作者另做人核查。这支持把构念、tokenization 和计分协议与长度一起标注，不支持“字母发生同一类位置失败”或自然文档通用回忆率。

### [Puzzle: Distillation-Based NAS for Inference-Optimized LLMs](https://arxiv.org/abs/2411.19146v1)

[9-23 作者原文](https://developer.nvidia.com/blog/advancing-the-accuracy-efficiency-frontier-with-llama-3-1-nemotron-51b/)已公开拆块、蒸馏、硬件目标和 51B/40B。这里保当日 paper §3、§8.1/8.2 的增量：预先独立蒸馏候选块再拼装，在相同 throughput constraint 下，Table 11–12 对比 greedy 或最大参数量目标；是特定 block library、profile 与全局 uptraining 前的对照，不以基础报告的 2.17× 数字重算本日价值。局部评分不可免全局重复训练及任务回归，速度不能推出通用硬件优越性。

### [Spatiotemporal Skip Guidance for Enhanced Video Diffusion Sampling](https://arxiv.org/abs/2411.18664v1)

机制与 VBench Table 1–2、Fig. 3 及 skip ablation：无需单独训练弱模型，同一去噪器跳部分注意力或残差块获得弱预测，与完整预测形成 guidance。Mochi、Open-Sora 和 SVD 对两种跳法的优选不同。这是采样质量/多样性的受限选项；弱路径仍做额外计算，不是把层删去就有固定倍数加速，未验证跨模型程度。

### [AC3D: Analyzing and Improving 3D Camera Control in Video Diffusion Transformers](https://arxiv.org/abs/2411.18673v1)

§3 和消融分开看训练高噪声/早期采样的 pose 条件、架构内选择的注入层、以及静态相机但动态主体的训练数据。以 VDiT+ControlNet/RealEstate10K 路线对照，分开看相机运动准确性、画质与场景动态；对照支持所测相机控制配方，probe 可读出姿态并非证明网络内部相机信号的唯一因果通路，也不建立物理 world model 的状态一致性。

### [Embodied Red Teaming for Auditing Robotic Foundation Models](https://arxiv.org/abs/2411.18676v1)

实验与限制段把环境内可行性、任务完成和独立安全观察分开；RLBench 模板与 CALVIN 人写指令的差异会改变对同一类评估失败的解释。Fig. 6 还显示看似正常的任务也不免不安全执行，不能把 prompt 筛过当成安全提交。只保防御评估的构念与这个反证，所测模拟任务和有限本体不提供物理环境保证；不传播具体诱导任务。低层约束、边界和人工独立验证仍需要。

### [On the Effectiveness of Incremental Training of Large Language Models](https://arxiv.org/abs/2411.18700v1)

§III–IV 比较同一最终 124.4M GPT-2 在 FineWeb-Edu 上从固定深度训练和逐批加深，固定比较看损失–累计计算而非每步成本。该配置追平损失要额外持续训练；反证对象是“每步更便宜足以说明训练更省”，不反证其他深度增长计划。规模、初始化、多 seed 和更广模型并未建立普适性。

### [Random Walks with Tweedie: A Unified Framework for Diffusion Models](https://arxiv.org/abs/2411.18702v1)

§2–4 将训练所得噪声条件 score 用在逐级随机游走，采样的 step size、temperature 和 σ schedule 不必复刻训练过程，但 VP 模型还要有 noise-to-time 映射。§5/ Fig. 1–4 用 FFHQ 256×256 VP/VE 展示替代 schedule 与条件问题，同一个预训 score 可用在不同采样配置；线性与 sigmoid 的步数甚至不同，因此结果不论证任意曲线下等预算、等质量或更快。

### [UOE: Unlearning One Expert Is Enough For Mixture-of-experts LLMS](https://arxiv.org/abs/2411.18797v1)

Fig. 1、4 和 Table 2：只看忘却得分会漏掉路由重选与保留任务退化。作者对 DeepSeek-V2-Lite、Qwen1.5-MoE 在每层归因目标 expert，并以 router anchor 保持目标可达；不同方法和任务上的 utility 有改善但仍可能反退。机制不意味着知识严格存放在一个专家，也不授权数据合规删除、隐私保障或风险消除。

### [Automating Energy-Efficient GPU Kernel Generation: A Fast Search-Based Compilation Approach](https://arxiv.org/abs/2411.18873v1)

方法与 Tables 2–5：搜索同时评价延迟和能量，用高层计算/内存特征预测能量并按反馈重估。A100/RTX 4090 的 MM、MV、Conv 与 Ansor 以及若干 cuBLAS 条目对照；保 warmed GPU、NVML 采样、shape、反复执行这些测量条件。相近延迟时活跃 SM/访存也会拉开能耗，单个算子的收益和最优网格不等同整模型或部署能耗。

### [ICLERB: In-Context Learning Embedding and Reranker Benchmark](https://arxiv.org/abs/2411.18947v1)

§3–5 的检索/重排评估与 RQ1/排行榜对照显示，按 MTEB 检索相关性选出的模型顺序并不等于给 LLM 加入样例之后的任务顺序；训练则让下游 LLM 判断回流为 RLRAIF ranking 信号。这里的效用绑定生成器、用作上下文的样例及任务集合，不能作为所有知识库的通用检索分，也不等于更少链路成本。

### [Beyond Logit Lens: Contextual Embeddings for Robust Hallucination Detection & Grounding in VLMs](https://arxiv.org/abs/2411.19187v1)

Fig. 1–2 与实验证据：把答案 token 与中间层图像 patch 比较，避免 logit lens 只验证某个属性可能在图里、却错判它属于哪个对象。比较包含场景属性、OCR/动作及 grounding；这证明某些受测 hallucination 设置下的改进，不证明模型真实考虑了所给解释或开放场景具有可信的 verifier。

### [GRAPE: Generalizing Robot Policy via Preference Alignment](https://arxiv.org/abs/2411.19309v1)

§3/Fig. 2 定义从同初始状态出发的轨迹偏好；VLM 建议任务阶段和关键点，从而比较成功、碰撞与效率，不只模仿成功轨迹。OpenVLA LoRA/SFT 对照、SIMPLER 迭代（Fig. 6）和 Table 2 的不同目标显示成功与安全/效率并非同一量。轨迹采样、阶段成本与真机适配有成本，不用特定场景的碰撞率担保物理系统安全。

### [Towards a Mechanistic Explanation of Diffusion Model Generalization](https://arxiv.org/abs/2411.19339v1)

Fig. 2、4–7 将全图经验去噪器、网络去噪器和按重叠图块算后验均值的 surrogate 比较；不仅看生成图像相似，还测网络响应梯度的有效局部范围，并在 CIFAR-10/DDPM++ 的前向和实际反向轨迹抽样比较 MSE。选择 patch 尺寸会用到网络误差统计；结论只是该近似比全图经验均值更贴合所测去噪器，不是已证全部生成机制、架构与尺度。

### [Auto-RAG: Autonomous Retrieval-Augmented Generation for Large Language Models](https://arxiv.org/abs/2411.19443v1)

训练数据生成算法和实验把检索规划、查询改写、证据是否足够及停止显式放入多轮交互；对照 6 个 open-domain/multi-hop QA 集，研究轮数随问题与检索质量变化。这不是无限循环自治，仍有最大轮数和外部 retriever；多次调用与上下文费用，以及对真值可得性以外任务的迁移，不能由 QA 命中率得出。

### [KV Shifting Attention Enhances Language Modeling](https://arxiv.org/abs/2411.19574v1)

§2–3/Fig. 1：让 token 的 key/value 参考邻位，在 attention 结构内提供 induction 所需匹配与复制关系；控制相同一层配置下只改 K/V，普通两层对照则增参数。§4/Table 3 的 2.9B、500B tokens 是私有预训练数据和特定 GQA 实验，任务与模式可学性优先，不说明生产通用训练收益，更不减少已存在 KV cache 字节。

### [Reverse Thinking Makes LLMs Stronger Reasoners](https://arxiv.org/abs/2411.19865v1)

Fig. 1、Table 1 和 ablation：Gemini-1.5-Pro-001 教师生成 forward、逆向问题与逆向答案，Mistral/Gemma 7B 学多目标；对照有只蒸馏正向和改写答案。报告同时评 held-in 与 held-out，仍受筛选产物及两种学生限制，生成数据与核验要算入，不把受试卷的准确率当已形成通用因果/逆向推理机制。

### [Critical Tokens Matter: Token-Level Contrastive Estimation Enhence LLM's Reasoning Capability](https://arxiv.org/abs/2411.19943v1)

Fig. 1、4、5 与 Table 1：Llama-3-8B 的失败 GSM8K 轨迹上局部替换后重新采样，对照推动 token 权重的设计；训练两个方向的轨迹估计器，以 token likelihood 差给 DPO 得分区别。GSM8K/MATH500 的作者比较覆盖 Llama-3 与 DeepSeek-Math；局部替换允许后续整段重写，不能把每个加权 token 都当独立因果因素，估计器和采样的训练额外成本没有消失。

### [PREBA: A Hardware/Software Co-Design for Multi-Instance GPU based AI Inference Servers](https://arxiv.org/abs/2411.19114v1)

§3.2–3.3、§4.3 与 §6.4：MIG 切片缩小单实例可用显存/计算并提高合计预处理需求；作者把预处理走 FPGA，另用 per-model/per-vGPU profile 依据批大小/等待限制组织 batch。已有 [KAIST 学位论文目录](https://library.kaist.ac.kr/search/detail/view.do?bibCtrlNo=1097177&flag=dissertation)支持早期工作包含前者，只采用论文的组件对照。A100+U55C/AMD EPYC 上的语音、语言 encoder 类推理证据并非连续 batching 的生成 LLM 实验；不套其峰值倍数或 SLO。

### [Towards Evaluating Generalist Agents: An Automated Benchmark in Open World](https://arxiv.org/abs/2310.08367v2)

存档 Replacement + [版本历史](https://arxiv.org/abs/2310.08367)定位 v2。比 v1 的 atom/molecule task 框架，v2 §3.2–3.3、§4.1 和 Table 2–3 新增环境实例验证、VLM 评估与人工轨迹比较；允许在基准内区分任务生成无效、状态核验和 agent 失分。Fig. 4 的人工/VLM 趋势一致不是等价判卷，视频抽帧有丢证，且限 Minecraft、受测任务和专家样本。

### [Cherry on Top: Parameter Heterogeneity and Quantization in Large Language Models](https://arxiv.org/abs/2404.02837v2)

存档 Replacement + [版本历史](https://arxiv.org/abs/2404.02837)定位 v2。新 §6.4/Table 6 比较 LLaMA2 的极端 2-bit 条件：少量高敏感参数保高精能改善所测困惑度，但相对 FP16 仍有差距，部分基线取自引用实验，不等同完全匹配的服务运行。底层已存在的混合精度路线不算本日新贡献；不把低 bit 标签、未报的 metadata/内核布局或 C4/WikiText-2 结果换算生产吞吐。

### [Deliberate Reasoning for LLMs as Structure-aware Planning with Accurate World Model](https://arxiv.org/abs/2410.03136v2)

存档 Replacement + [版本历史](https://arxiv.org/abs/2410.03136)定位 v2。§5.4/Table 5 新测 Llama-3-8B-Instruct 在 GSM8K 的生成 token 成本；SWAP 虽和 ToT 可写出相近量级，实际 entailment graph 与状态预测多花 tokens，又低于该版所测 RAP 的模拟搜索用量。生成 token 与准确率是有限成本/质量对照，不包含排队/系统耗时，文本状态仍不能替换环境事实。

### [SAM Decoding: Speculative Decoding via Suffix Automaton](https://arxiv.org/abs/2411.10666v2)

存档 Replacement + [版本历史](https://arxiv.org/abs/2411.10666)定位 v2；suffix automaton 和混合草稿门控不是新增。附录 C/Fig. 2–3 新报告门槛、动态候选 bias 和 draft size 的局部网格：接受数与速度存在峰值，较大的草稿也可能反退。范围是作者的 SAM+Token Recycling、FP16、A6000-48GB、batch=1、greedy 条件；不拿 v3 或现有引擎结果补写，不当通用门槛或多用户 SLO。

### [DHCP: Detecting Hallucinations by Cross-modal Attention Pattern in Large Vision-Language Models](https://arxiv.org/abs/2411.18659v1)

§3–5、Table 1–2：读取已有首个输出 token 对视觉 tokens 的 attention；两个阶段先筛粗类，再重判易错样本。主证据是 POPE-Extended 的短答判别，对 open-ended caption 只探索；检测器仍需训练和可访问的 attention，false alarms 与数据偏移限制它做硬安全门。

### [Immune: Improving Safety Against Jailbreaks in Multi-modal LLMs via Inference-Time Alignment](https://arxiv.org/abs/2411.18688v1)

§3–5/Theorem 5 限定有界安全 reward，保证是相对所定义最优安全策略的 suboptimality bound，依赖 prompt 分布偏移、参考策略和最优策略之间的差距；既不等于零风险，也不覆盖任意分布。§6 的多模型防御对照分开看攻击成功率、MM-Vet 正常能力和推理延迟；判定来自特定安全 judge，不能省掉误拒检查和独立核对。这里只报告防御判断与证明前提，不复写攻击构造或提示。

### [ELEMENTAL: Interactive Learning from Demonstrations and Vision-Language Models for Reward Design in Robotics](https://arxiv.org/abs/2411.18825v1)

§4 分层：看人给的视觉示教后先提候选 reward feature，IRL 学权重，再按 rollout 与示教的偏差回看可修特征；不由模型一次写整套 reward。§5/Table 1–3 与 BC/基础 IRL/EUREKA 及无视觉、无 reflection 变体比较九个 IsaacGym 仿真任务；OOD 表以三 seed 最大值，不能按平均成绩读，更不能外推真机或在线人类延迟。

### [Knowledge Database or Poison Base? Detecting RAG Poisoning Attack through LLM Activations](https://arxiv.org/abs/2411.18948v1)

§III–V/Table I–II、§V-E：原论文的防御 probe 读取内部 activations 并把普通幻觉作为区别于受污染应答的情况处理；报告 NQ、HotpotQA、MS-MARCO 检测率/误报及 retriever 变化。依赖可取内部状态、有标注参考、特定检测威胁模型，不从“和模型记忆冲突”推出来源有毒（真实新知识亦可能冲突），不替代来源/权限校验。不采纳可复现污染的操作细节。

### [DisCoRD: Discrete Tokens to Continuous Motion via Rectified Flow Decoding](https://arxiv.org/abs/2411.19527v1)

§3–4 替换离散 motion token 的直接重建 decoder，在同样离散条件上采样连续动作，训练与多步采样是新增成本。HumanML3D/KIT-ML 对照另以 jerk 误差区别过度抖动与运动欠重建，不能把越平滑读为越好；对照只覆盖所测姿态/文本，不认证关节可达性或真实机器人控制。

### [Perception Test 2024: Challenge Summary and a Novel Hour-Long VideoQA Benchmark](https://arxiv.org/abs/2411.19941v1)

此前已开放挑战赛数据，按当日论文 §2/Table 1、§4.7/Table 9 的评估证据而非 benchmark 首发计：十段小时级自然音频无旁白视频，报告人类答题成本、随机/人工与 Gemini 分窗方法的差异。题数和来源集中，更多上下文可见不能等同跨相距很长的事件推理；分段方法也不能充作固定 1h 模型输入保证。

### [T2Vid: Translating Long Text into Multi-Image is the Catalyst for Video-LLMs](https://arxiv.org/abs/2411.19951v1)

§5/Fig. 1 改输入帧数与顺序，区分直接拿更多图像帧和利用跨帧时间关系；§6–7 将长文本转为多帧式指令样本，与其它训练数据混合做消融。Video-MME 等对照的输入没有字幕、自动和 LLM judge 混用；成本包含合成与训练，文本模拟时间线不等真实时钟/动作监督。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [DeepMind Research](https://deepmind.google/research/) / [Google Publications](https://research.google/pubs/) 和 [FAIR Research](https://ai.meta.com/research/)：需能覆盖北京时间 2024-12-02 的原始研究索引、日期过滤接口或发文方带日期的发布/存档。已处理 ACID、Perception Test 原稿与 Meta 具名当天临床文章；当前页和零散报道不能补全该日机构入口。
- [DeepSeek](https://www.deepseek.com/)、[智谱](https://www.zhipuai.cn/zh/research)：需要本窗可分页的原厂事件日志/历史 Research 页，或可证该窗确切发布事件的官方报告；相邻 DeepSeek API 与 GLM-4-Voice 代码只能关闭已见线索，不能补完整研究目录。
- [ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog)：分别需要文心技术博客、MiniMax/Hailuo 的同期公开目录或可验证的官方发布日期原件。千帆相邻条目及现代入口只覆盖自己范围，不能证明两家本日无研究发布。
- [腾讯混元来源](../../../../docs/RESEARCH_SOURCES.md#每日检查)及不可分开的材料、用户暂停的指定 OpenReview 条目：权限边界，不检索标题、镜像或替身；仅用户明确授权恢复后重开。AI for Science 暂缓，非本窗外部故障。

窗外线索：ByteDance Seed 的 [FullStack Bench](https://seed.bytedance.com/en/public_papers/fullstack-bench-evaluating-llms-as-full-stack-coders) 页面标北京时间 2024-12-03，交该独立自然日核首公开与贡献；不扩本窗。Anthropic Trainium2/Bedrock Distillation 的原始新闻 `2024-12-03T19:40Z` 是北京时间 12-04，亦不在本窗。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

逐项核对原 CS 公告中的 36 个来源身份及其 New/Cross/Replacement 段、当窗日期、证据摘要与 Books 决定。复查 Marconi 的准入/边际淘汰与短请求反侧、锦标赛的逐题及每对假设、局部去噪解释不是生成机制证明，另核 CogACT、Puzzle、PREBA 的原件与早期 artifact，未混用论文首公开。按领域、规模/评测构念、版本与防御信号抽检排除；8 项深入限定 1 项系统机制、4 项重要修订、3 项安全边界，不保攻击复刻内容。Ch45 实际写入与相邻 exact replay / 低精存储由非书段作者对原文复核。V3、42 项窗口测试和空白检查通过；官方缺档及暂停范围未当作全覆盖。
