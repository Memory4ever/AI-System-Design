# Daily Research — 2025-06-24

**规范：** V3
**窗口：** 2025-06-23 ～ 2025-06-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T16:09:33+08:00

## 1. 结论

本窗证据区分了三种往往被混称为「省 KV」的决策：LFPS 选择本步要查的历史 KV，MadaKV 解决单个注意力头在不同模态间如何分配容量，LazyEviction 解决保留还是不可逆淘汰时如何等待重要性复现。它们分别改变索引成本、保留对象和淘汰时序，不能互推实机延迟或质量。TrainVerify 把并行语义中的一部分变为可在集群启动前检查的符号等价问题；仍不能替代运行时、数值和恢复验证。

arXiv 原榜中 704 条 New、84 条 Cross、485 条 Replacement 是全 CS 列表行数，不是本报告的去重题摘分母。本文记录 40 个首次公布家族和 7 个受影响版本家族，合计 39 项标准审阅与 8 项深入审阅，已通过独立验收。其中，CloudMatrix 订正应收窄原有通信对照的采用范围；Guide-GRPO 本次把结论限制到额外前提及一阶局部改善。TrainVerify 的计划等价检查已补入 Ch36，并完成针对实际写入的独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 前档](https://web.archive.org/web/20250618015946id_/https://openai.com/research/)、[后档](https://web.archive.org/web/20250701212322id_/https://openai.com/research/)与 [Research Index 后档](https://web.archive.org/web/20250702152123id_/https://openai.com/research/index/)；后档可读 06-03、11、17、18 的相关日期，限定域查无 06-23 本项。 | 已检查 | 仅公开可见的模型/训练系统条目；静态研究首页不是全站发布档。 |
| SRC-ANTHROPIC | [06-24 Research 存档](https://web.archive.org/web/20250624031920id_/https://www.anthropic.com/research)最新可读发布字段止于 UTC 06-20 22:30（BJT 06-21），工程原目录相邻 06-13、06-26。SHADE-Arena 该档已随机构正文发于 06-16 UTC（BJT 06-17），06-23 arXiv 公告不是本窗首次正文。 | 已检查 | 限定可见历史研究/工程入口；不采用该材料的攻击执行内容。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)范围到 06-20→06-26；LIA（06-23）指向 [ACM 同一正文](https://doi.org/10.1145/3695053.3731092)，出版方登记 `published` 为 06-20，非本窗新增。同日 Google Blog 领域材料属 ROADMAP 暂缓；[Vertex AI 06-23 Veo 2](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_23_2025) 是已存在视频控制的 GA 里程碑，没披露新的生成机制。[Google Research MLE-STAR](https://research.google/pubs/mle-star-machine-learning-engineering-agent-via-search-and-targeted-refinement/) 与 arXiv 为一个家族。 | 已检查 | Google Research 采用有界题目/日期检索，非全论文目录；OpenReview 停查由独立行标明。 |
| SRC-META-AI | [FAIR Research](https://web.archive.org/web/20250625035424id_/https://ai.meta.com/research/)与[同日博客存档](https://web.archive.org/web/20250625035357id_/https://ai.meta.com/blog/)；博客可解析项目日期止到 06-18，官方域补检中 [Seamless Interaction](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics) 为 06-27。 | 已检查 | FAIR 研究首页不是全周期全文列表，不把展示入口视作零发布保证。 |
| SRC-QWEN | [历史博客第 2 页](https://qwenlm.github.io/page/2/)跨窗的可见条目为 06-05→06-26→06-27，限定官方域补检未得到 06-23 主线材料。 | 已检查 | 覆盖原博客归档及官方域限定检索。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/)与[透明度中心](https://deepseek.com/en/transparency/)；目标日位于 05-28 R1 更新及 08-21 V3.1 之间，原记录没有该日相关更新。 | 已检查 | 覆盖公开模型更新与报告列表，不代表实验内部分支全集。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)与[发布记录](https://platform.kimi.com/blog/posts/changelog)跨 05-20→07-11；同家族补查 [Kimi-Researcher](https://github.com/MoonshotAI/Kimi-Researcher/blob/project_page/index.html) 官方技术页为 06-20，目标 UTC 窗项目提交查询为空。 | 已检查 | API 日志及点名项目范围，不按存档首见补造发布日。 |
| SRC-TENCENT-HUNYUAN | 用户指示停查。 | 受阻 | 不访问官方、镜像或替代入口，不据此声明没有发布。仅获用户明确解除停止可重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查、[发布说明](https://docs.z.ai/release-notes/new-released)及限定日期域名检索；归档 availability 对 Research 只找到次年副本。 | 受阻 | 找不到该历史区间可读的官方主题列表；不把后来的 GLM 代际当作 06-23 新材料，也不作零命中断言。 |
| SRC-BYTEDANCE-SEED | [论文入口](https://seed.bytedance.com/en/public_papers)、官网新闻接口和[模型目录](https://seed.bytedance.com/en/seed_model_portfolio)。新闻日期翻页到 06-25→06-18，零当日可见条目；Seed1.6 为 06-25。论文接口实际 token 0/20/40 回传 0/1/0 可见行（总计字段 94）。 | 受阻 | 缺可回溯的本窗论文题目与 `PublishDate` 映射；新闻/模型页已检查但不能代替论文历史目录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[代码库](https://github.com/PaddlePaddle/ERNIE)限 06-23；[ERNIE 4.5 官方公报](https://ernie.baidu.com/blog/zh/posts/ernie4.5/)为 06-30，所附报告标 06-29，官方代码库 `commits` 目标 UTC 窗为空。 | 已检查 | 仅现存博客材料与具名代码仓时间边界。 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/)可见早期报告 MiMo-VL 为 06-04；[官方项目](https://github.com/XiaomiMiMo/MiMo-VL) 目标 UTC 窗提交为空，限定日期补检未见新的模型报告。 | 已检查 | 只覆盖相关早期报告与具名仓库，不推旧入口有完整历史。 |
| SRC-MINIMAX | [06-22 官方新闻原页](https://web.archive.org/web/20250622044642id_/https://www.minimax.io/news)可见 M1/Hailuo 02/Speech-02；[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02)日期 06-18，[日本会面](https://www.minimax.io/news/minimax-meetup-in-japan)为 06-21，M1 官方项目目标 UTC 窗无提交。限定域名与研究、Agent 博客补检未见本窗新增。 | 已检查 | 仅此历史记录与定向范围，不假定当前门户存有全历史。 |
| SRC-ARXIV | [官方 `cs/new` 原件回放](https://web.archive.org/web/20250623133404id_/http://arxiv.org/list/cs/new)、[当时公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[Juneteenth 调整](https://blog.arxiv.org/2025/06/17/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays/)；美东 06-22 周日公告在北京时间 06-23，原始页于该日 21:34:04 (UTC+8) 抓存。跨类别和来源按家族去重。[实际主题切片、筛选与修订](../_sources/daily-20250624/DISCOVERY.md)。 | 已检查 | 可复查原刊记录的限定主题和代表性补检，不声明学科全量召回。 |
| SRC-OPENREVIEW | 本窗有一件 Google 记录在用户停止范围，未访问原件或替代。 | 受阻 | 不作本窗候选与 Books 证据，仅用户解除停止后定点恢复。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BASE-Q: Bias and Asymmetric Scaling Enhanced Rotational Quantization for Large Language Models](https://arxiv.org/html/2506.15689v1) | 2025-06-23 | 旋转后区分均值偏差与 clipping 能量损失，并采用块级校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：针对作者的旋转 PTQ 配方。 |
| [BLUR: A Benchmark for LLM Unlearning Robust to Forget-Retain Overlap](https://arxiv.org/html/2506.15699v1) | 2025-06-23 | 测试混合遗忘/保留信息时的评价稳健性，揭示分离测试的盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评估限定，不构成删除保证。 |
| [Learn from the Past: Fast Sparse Indexing for Large Language Model Decoding](https://arxiv.org/html/2506.15704v1) | 2025-06-23 | 用相邻 decode step 的注意力模式缩小检索范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体 CPU offload 索引与任务边界。 |
| [Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling](https://arxiv.org/html/2506.15707v1) | 2025-06-23 | 相关轨迹按方向归组后分配 rollout，而非按样本数隐式加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定信号和搜索模型的局部比较。 |
| [MadaKV: Adaptive Modality-Perception KV Cache Eviction for Efficient Multimodal Long-Context Inference](https://arxiv.org/html/2506.15724v1) | 2025-06-23 | 跨模态预算按头自适应分配，再跨层补偿；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测多模态驱逐策略。 |
| [SPECS: Faster Test-Time Scaling through Speculative Drafts](https://arxiv.org/html/2506.15733v1) | 2025-06-23 | 用奖励与目标信号筛小模型草稿，按精度和实测墙钟评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是目标分布无损解码。 |
| [TrainVerify: Equivalence-Based Verification for Distributed LLM Training](https://arxiv.org/pdf/2506.15961v1) | 2025-06-23 | 将分布式训练图等价和真实运行正确性分界，用形状和阶段分解降低验证成本；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36：先检查计划等价，再验证运行结果](../../../../books/part-04-training-system/36-distributed-training.md#先检查计划等价再验证运行结果)。 |
| [On the Theoretical Understanding of Identifiable Sparse Autoencoders and Beyond](https://arxiv.org/html/2506.15963v1) | 2025-06-23 | 给出玩具叠加模型中重构充分成为真特征恢复所需的附加条件；2 + 1 + 3 = 6 | 标准完成 | 仅报告：真实网络没有可直接核验的 ground truth。 |
| [LazyEviction: Lagged KV Eviction with Attention Pattern Observation for Efficient Long Reasoning](https://arxiv.org/html/2506.15969v1) | 2025-06-23 | 不把短暂低注意力当不可逆驱逐证据，按观测到的复现间隔做延迟决策；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测数学工作负载的复现和窗口边界。 |
| [MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/html/2506.15692v1) | 2025-06-23 | 用 block 消融决定机器学习代码搜索的 refinement 粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：竞赛验证可用的受限代理。 |
| [OAgents: An Empirical Study of Building Effective Agents](https://arxiv.org/html/2506.15741v1) | 2025-06-23 | 重复试验并控制代理组件，显示一次运行不足以排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本轮协议与 GAIA/BrowseComp 结论。 |
| [MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents](https://arxiv.org/html/2506.15841v1) | 2025-06-23 | 在记忆压缩改变 rollout 上下文时，使训练可见历史与执行保持一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练/运行协议的局部实现，非平台内存承诺。 |
| [Hidden Breakthroughs in Language Model Training](https://arxiv.org/html/2506.15872v1) | 2025-06-23 | 从总体损失改为按更新子空间归因的样本损失变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型/基选择依赖的诊断工具。 |
| [EvoLM: In Search of Lost Language Model Training Dynamics](https://arxiv.org/html/2506.16029v1) | 2025-06-23 | 可控逐阶段实验显示中途 checkpoint 不等于同 token 量结束的独立 run；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两档规模与作者训练配方的证据，不新增比例定律。 |
| [OSWorld-Human: Benchmarking the Efficiency of Computer-Use Agents](https://arxiv.org/html/2506.16042v1) | 2025-06-23 | 把完成率、人工轨迹步骤基线和模型/执行实测时延分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测桌面任务评价边界。 |
| [DynScaling: Efficient Verifier-free Inference Scaling via Dynamic and Integrated Sampling](https://arxiv.org/html/2506.16043v1) | 2025-06-23 | 用答案分歧跨题分配额外样本，不强制部署外部 verifier；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多数稳定性不是正确性，预算模型局部。 |
| [PAROAttention](https://arxiv.org/html/2506.16054v1) | 2025-06-23 | 先按视觉轴重排，让同一个物理布局同时利于块跳过和低比特概率乘法，而非分别修补两个算子；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖视频注意力局部模式与校准。 |
| [Long-Context Generalization with Sparse Attention](https://arxiv.org/html/2506.16640v1) | 2025-06-23 | 区分 softmax 密分布的注意力质量稀释与预先裁剪历史，检验稀疏归一化和位置偏差的交互；2 + 1 + 3 = 6 | 标准完成 | 仅报告：受控任务机制，不为 serving 读量签证。 |
| [A Minimalist Optimizer Design for LLM Pretraining](https://arxiv.org/html/2506.16659v1) | 2025-06-23 | 在检查跨层共享状态预算前，先区分哪些层需要持久动量、哪些可只规范化当前梯度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训练实证的规模和对照有限。 |
| [Knee-Deep in C-RASP: A Transformer Depth Hierarchy](https://arxiv.org/html/2506.16055v1) | 2025-06-23 | 给无位置编码的特定有限精度 Transformer 建立保深表达能力层次；2 + 1 + 3 = 6 | 标准完成 | 仅报告：理论与形式语言实验不外推到任意 LLM。 |
| [GRPO-CARE: Consistency-Aware Reinforcement Learning for Multimodal Reasoning](https://arxiv.org/html/2506.16141v1) | 2025-06-23 | 检查答对和链答一致的分离，用 EMA 参考链答似然增补奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一致性是评价代理，不是推理验证器。 |
| [ControlVLA: Few-shot Object-centric Adaptation for Pre-trained Vision-Language-Action Models](https://arxiv.org/html/2506.16211v1) | 2025-06-23 | 通过零初始化的新增条件分支逐步施加对象条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定机械操作和对象识别前提。 |
| [Revela: Dense Retriever Learning via Language Modeling](https://arxiv.org/html/2506.16552v1) | 2025-06-23 | 让跨文档 attention 使用检索相似度，token 预测误差反向训练 retriever；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练目标改变，不是在线问答/延迟结论。 |
| [LaVi: Efficient Large Vision-Language Models via Internal Feature Modulation](https://arxiv.org/html/2506.16691v1) | 2025-06-23 | 视觉变化量调制 LN 仿射参数，而非加长主 LM 前缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉编码和条件融合仍需计费。 |
| [Chain-of-Thought Prompting Obscures Hallucination Cues in Large Language Models: An Empirical Evaluation](https://arxiv.org/html/2506.17088v1) | 2025-06-23 | Prompt 协议改变可检测信号，即使原答案质量改善也需重新校准检测器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 detectors、提示与标注。 |
| [UniFork: Exploring Modality Alignment for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2506.17202v1) | 2025-06-23 | 观察两任务随深度的模态对齐轨迹不同，并尝试浅共享深分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是统一理解/生成必然要分支的定理。 |
| [BREAD: Branched Rollouts from Expert Anchors Bridge SFT & RL for Reasoning](https://arxiv.org/html/2506.17211v1) | 2025-06-23 | 在自采样失败时从短专家锚点继续，缓解奖励全零；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专家访问和训练收益仍依赖可比预算。 |
| [No Free Lunch: Rethinking Internal Feedback for LLM Reasoning](https://arxiv.org/html/2506.17219v1) | 2025-06-23 | 隔离内在奖励的早期改善、继续训练崩退与起始 checkpoint 效应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本组 RLIF 设置下的负结果。 |
| [Emergent Temporal Correspondences from Video Diffusion Transformers](https://arxiv.org/html/2506.17220v1) | 2025-06-23 | 测量特定注意力层/时间步的点对应，而不是隐含假设所有层都表示运动；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 DiT 与跟踪指标的证据。 |
| [InfiniPot-V: Memory-Constrained KV Cache Compression for Streaming Video Understanding](https://arxiv.org/html/2506.15745v1) | 2025-06-23 | 在 query 不可知的视觉流写入期间，多次压缩使 KV 预算与流长解耦；2 + 2 + 2 = 6 | 标准完成 | 仅报告：KV 保留预算不是整个设备峰值。 |
| [MDPO: Multi-Granularity Direct Preference Optimization for Mathematical Reasoning](https://arxiv.org/html/2506.15706v1) | 2025-06-23 | 把链级、转移与局部 step 三种偏好信号区分开再对齐训练目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分粒度的有效性仅在所测数学与 instruct 基座。 |
| [RAST: Reasoning Activation in LLMs via Small-model Transfer](https://arxiv.org/html/2506.15710v1) | 2025-06-23 | 以小模型 RL 前后 logit 偏移干预较大同族基座的解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练内存与推理成本是两套预算。 |
| [LLMs Struggle to Perform Counterfactual Reasoning with Parametric Knowledge](https://arxiv.org/html/2506.15732v1) | 2025-06-23 | 分离与记忆一致和矛盾两种上下文，显示把知识读进 prompt 不意味着模型能重组它；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部反事实评价，不泛化 RAG 能力结论。 |
| [Visual symbolic mechanisms: Emergent symbol processing in vision language models](https://arxiv.org/html/2506.15871v1) | 2025-06-23 | 将物体位置索引与特征取回分开，再以干预验证阅读对应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代表模型与刺激条件受限。 |
| [Language Models can perform Single-Utterance Self-Correction of Perturbed Reasoning](https://arxiv.org/html/2506.15894v1) | 2025-06-23 | 区分注入的 on-policy 与 off-policy 错段，限定单次续写具备自纠能力的证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工扰动不等于自然错误人口。 |
| [Watermarking Autoregressive Image Generation](https://arxiv.org/html/2506.16349v1) | 2025-06-23 | 识别 VQ 图像去编码再编码破坏 token 水印的环节，并单独验证同步与表示稳定性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型/数据独立的来源认定与检测保证仍不成立。 |
| [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/html/2506.16565v1) | 2025-06-23 | 比较观察在模型内改写前后的视觉预测质量与操作筛选，不把所有分布外干扰直接交给预测器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉修补不是物理可靠性代理。 |
| [Measuring (a Sufficient) World Model in LLMs: A Variance Decomposition Framework](https://arxiv.org/html/2506.16584v1) | 2025-06-23 | 将同意图不同措辞与不同意图变动分开测，排除把随机性打入同一个准确率的做法；2 + 1 + 2 = 5 | 标准完成 | 仅报告：行为方差不是内部世界状态的识别证明。 |
| [With Limited Data for Multimodal Alignment, Let the STRUCTURE Guide You](https://arxiv.org/html/2506.16895v1) | 2025-06-23 | 区分层选择与保持邻域几何，改变少配对样本的冻结 encoder 对齐方案；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不涵盖生成式多模态训练或全域低数据承诺。 |
| [Machine Mental Imagery: Empower Multimodal Reasoning with Latent Visual Tokens](https://arxiv.org/html/2506.17218v1) | 2025-06-23 | 在同一自回归轨迹混入非像素 latent 视觉 token，不强制以语言描述视觉中间状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内部 latent 没有可解释性或长轨迹无误差证明。 |
| [Serving Large Language Models on Huawei CloudMatrix384（v3）](https://arxiv.org/html/2506.12708v3) | 2025-06-23 | 重要修订：移除跨节点/节点内链路的 per-die 带宽与延迟对照，改变性能证据可复核范围；不重复评分 | 深入完成 | 仅报告：约束材料采用，不更改 P/D 放置机制。 |
| [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models（HippoRAG 2 v2）](https://arxiv.org/html/2502.14802v2) | 2025-06-23 | 重要修订：补 corpus expansion 对照，连结图索引的相对优势和难题随语料膨胀退化可共存；不重复评分 | 深入完成 | 仅报告：保留该规模/任务下的长效边界。 |
| [Learning Dynamics in Continual Pre-Training for Large Language Models（v2）](https://arxiv.org/html/2505.07796v2) | 2025-06-23 | 重要修订：常数学习率及多种日程单独对照，分离分布转移与 annealing；不重复评分 | 深入完成 | 仅报告：受限 loss 拟合指标，不定义通用下游规律。 |
| [On Almost Surely Safe Alignment of Large Language Models at Inference-Time（InferenceGuard v3）](https://arxiv.org/html/2502.01208v3) | 2025-06-23 | 重要修订：补成本模型下目标权衡与受限鲁棒性评价；不重复评分 | 深入完成 | 仅报告：防御性测评局限，不作安全保证。 |
| [On Domain-Adaptive Post-Training for Multimodal Large Language Models（v3）](https://arxiv.org/html/2411.19930v3) | 2025-06-23 | 重要修订：新增空白图像反事实以检查任务合成器是否忽略文字侧信息；不重复评分 | 深入完成 | 仅报告：只采用跨模态设计对照，不采用垂域结论。 |
| [DopQ-ViT: Towards Distribution-Friendly and Outlier-Aware Post-Training Quantization for Vision Transformers（v3）](https://arxiv.org/html/2408.03291v3) | 2025-06-23 | 重要修订：拆开 post-Softmax 值域两端及 LayerNorm scale 异常的独立诊断；不重复评分 | 深入完成 | 仅报告：ViT/DeiT 的低位宽诊断不改 LLM 量化基线。 |
| [Adaptive Guidance Accelerates Reinforcement Learning of Reasoning Models（v2）](https://arxiv.org/html/2506.13923v2) | 2025-06-23 | 重要修订：明确 guided advantage 期望为正及小学习率、一阶范围，收窄「额外帮助」命题；不重复评分 | 深入完成 | 仅报告：本版修正适用边界，不把定理当普遍训练保证。 |

## 4. 证据与知识整合

### [BASE-Q: Bias and Asymmetric Scaling Enhanced Rotational Quantization for Large Language Models](https://arxiv.org/html/2506.15689v1)

§3.2–3.3 区分残存通道均值差导致的 rounding 与旋转后的 clipping；§4 引入平移校正、非对称缩放，并以全精度块输出为目标做块级校准。§5.3 的 WikiText2 对照中，平移校正在 Qwen2.5-3B、Llama3-8B 明显、Llama2-7B 边际，非对称缩放三个均改善。§5.2 的速度是 Llama2-7B、RTX 3090、输入 2048、batch 1–64、INT4 对 FP16 **prefill**，且整合特定 Triton/CUTLASS 路径；不是校正本身带来这个倍数，不是 decode、并发服务或相同质量生产优势。§5.1 OSTQuant 的可比较规模还受其 FSDP 支持限制。输出长度、生产 SLO 不适用；在线请求并发未测试。

### [BLUR: A Benchmark for LLM Unlearning Robust to Forget-Retain Overlap](https://arxiv.org/html/2506.15699v1)

§4.1 用混合提问与纯 retain 提问比较，保持保留目标问题相同，在部分基准上 ROUGE-L recall 下降；§4.2 另一种干扰下，一些方法仍稳健甚至提高，表示构造与方法存在交互，不能宣称所有 unlearning 都失败。§5 只支持将重叠程度纳入评估协议；指标是行为 proxy，不证实物理删除、绝对不可恢复或安全合规。本文不采用有风险的恢复途径、数据或操作细节。

### [Learn from the Past: Fast Sparse Indexing for Large Language Model Decoding](https://arxiv.org/html/2506.15704v1)

§4.2 按以往 attention 的固定位置和相对位移两类模式拟当前候选并扩张，而不是每一步独立遍历全历史。§5 在 Llama-3.1-8B-Instruct、greedy、LongBench 和 RULER 对比 full/exact top-k、StreamingLLM、Quest、MagicPIG；2% budget 实验看的是抽样/质量，RULER 的 4K–128K 不等于所有请求长度有相同净收益。CPU attention 使用 host KV，报告的索引/attention 分阶段测时依赖 Xeon Gold 6430 + RTX 4090 或 Xeon Platinum 8457C + L20。没有把加速数字外推成 batch serving 或网关延迟；线上 concurrency、SLO 未披露。

### [Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling](https://arxiv.org/html/2506.15707v1)

§3.1–3.3 的最优性以给定 rollout 成功代理和相关候选的方向划分为前提，重复采样同方向不等于获得独立证据。实现用语义相似性给轨迹分组，并仍需 PRM。§4.1 的对照是 Llama-3.2-1B/3B 或 Qwen2.5-1.5B Instruct、Qwen2.5-Math-PRM-7B、16–256 rollouts、MATH500 五次/AIME2024、2025 十次；§4.3 的 FLOPs 和 latency 单独比较 Llama-3.2-1B/MATH500 并计入 embedding 和 PRM，不把该表当跨模型等墙钟证明。实际 production SLO、并发不是论文检验对象。

### [MadaKV: Adaptive Modality-Perception KV Cache Eviction for Efficient Multimodal Long-Context Inference](https://arxiv.org/html/2506.15724v1)

§3.2–3.3 先根据头对文本/视觉的 attention 偏好配额，再用每层要保留的高重要性 token 数调节、将剩余或超支传给后层；不同模态不是统一池里的任意等价 token。§4.2 对照 MileBench 上的 full cache 及驱逐法；§4.4 的 KV GPU 内存和 decoding 测时为单 A100 上 20 个抽样条目的均值，20% / 5% 预算不是所有请求的总 GPU 峰值等比下降。§4.5 的模块消融和 §6 的实验限制不能支持跨模态模型、长视频或 serving SLO 保证。实际线上 batch/concurrency 不适用。

### [SPECS: Faster Test-Time Scaling through Speculative Drafts](https://arxiv.org/html/2506.15733v1)

§2.1–2.3 用小模型扩展分支，利用目标与草稿概率权重及奖励筛选，低奖励条件下转目标继续；改变的是搜索路径，不要求抽样复现 target-only decoder 分布。§3 的收敛针对作者给定的 KL-regularized objective 和边界假设，不是有限 beam 的同分布命题。§4 比较等 beam 宽度的较大目标模型 beam search，AMC23、MATH500、OlympiadBench 搭配奖励模型；§G.1 为单机三张 A100，各模型占一张、各开 vLLM endpoint，因此作者的至多约 19.1% latency 节省不能视为等 GPU 成本或 P95 服务收益。实际并发和生产 SLO 未披露。

### [TrainVerify: Equivalence-Based Verification for Distributed LLM Training](https://arxiv.org/pdf/2506.15961v1)

§3 的比较对象是每个逻辑张量及其分片张量组成结果，量化到所有合法输入，包含建模前向、反向、optimizer step；不是统计抽几步低误差。§4 把逻辑单设备图当规格，§5.2 用结构支持的 shape reduction 缩小单元，§5.3 以阶段输入输出及 lineage 组合验证；§7–8 在 nnScaler 的受测计划上包含 Llama3 405B、DeepSeek-V3 671B，但最大验证耗时以小时计，不是每 step 线上验证。真正的 kernel、collective/backend 实现、有限精度舍入和运行时执行并不由符号等价覆盖；也不能替代跨步状态/故障恢复测试或审查逻辑规格。`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#先检查计划等价再验证运行结果) 原有数学/执行/状态不变量保持不变；本次在其后补入「分片重组和分段 lineage 验证计划」及其与实跑的分界，经写后独立复核。

### [On the Theoretical Understanding of Identifiable Sparse Autoencoders and Beyond](https://arxiv.org/html/2506.15963v1)

§3.1–3.2 把 ground-truth feature 经受限网络叠加后再交由 SAE，论证输入极稀疏、激活稀疏、latent 维度充足等假设下的可识别性；观察空间重构好与学到真特征不是同一命题。§5.1 从 200 维真值压到 20 维玩具特征，改变单个前提时固定其余条件。§5.2.1/Pythia-160M 的比较是自动解释模型预测高激活样本的指标；加权损失提升的是可解释性 proxy，真实基座没有已知同等真值，不称为恢复证明。没有部署性能假设。

### [LazyEviction: Lagged KV Eviction with Attention Pattern Observation for Efficient Long Reasoning](https://arxiv.org/html/2506.15969v1)

§3–4 先观测关键 token 的重要性复现间隔，保最近窗口并对更旧位置按复现信号分配剩余预算。§5.1/表 1 对 DeepSeek-R1-Distill-Llama-8B、DeepSeek-R1-Distill-Qwen-7B 在 GSM8K/MATH-500 比较 FullKV、H2O、TOVA、RaaS；按平均生成长度设预算，不能把目标压缩率当所有请求的总峰值。§5.3/表 2 给其他策略加入同一观察窗口也会改善，说明收益不能都归于打分；§6 明确固定窗口和域泛化尚未解决。配置为 Hugging Face Transformers、V100 32GB、CUDA 12.8，生产请求 concurrency/SLO 未证；不报未经核验的一般时延倍数。

### [MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/html/2506.15692v1)

§3.2 先做块消融定位有影响的代码区域，再在该区域试替换，而不是每次重写整条流水线。§4.1–4.2 比较 MLE-bench Lite 的竞赛验证：同为 Gemini-2.0-Flash 时 v1 表 1 的 Any Medal 为 43.9% 对 AIDE 25.8%，表 4 分离了 ensemble 的额外收益；不能把后续机构页的 64% 写入 v1，也不能保证真实竞赛外的不同验证信号可归因，托管 GPU/精度未披露。5 月 27 日是 v1 提交而非公开日；本窗原榜与精确 DOI 登记相符。

### [OAgents: An Empirical Study of Building Effective Agents](https://arxiv.org/html/2506.15741v1)

§4.1–4.3 在 GAIA/BrowseComp 看工具、动态规划、记忆与 test-time scaling，加入重复试验和稳定对照。§4.2.2 在所测设置记忆收益依组件而异，不能从框架最终分数单独归因；工具/模型设置和随机波动应随比较公开。不是无条件「记忆必有益」或通用 Agent 排名，不报生产吞吐和延迟。

### [MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents](https://arxiv.org/html/2506.15841v1)

§3.1–3.2 以新的短内部状态替换旧状态及观察；训练计算 log-prob/value 时用 mask 恢复 rollout 实际看见的历史，而不是令训练看全上下文。§4.2 图 4 由 2-objective QA 训练推广至更多目标，最长 16 目标时一些基线已退化，不能据该端点断言同模型、等质量的生产内存收益；减少的是保存的上下文，环境、工具、日志和请求并发费用未覆盖。§5 的压缩信息丢失和其他环境风险仍在。

### [Hidden Breakthroughs in Language Model Training](https://arxiv.org/html/2506.15872v1)

§3.1–3.3 将 checkpoint 间的更新投向选定低秩基，以方向曲率近似把 loss 变化分配到样本和簇；不以总 loss 平滑作为没有能力变化的证据。§4 算术与 §5 英语语言建模给出局部实例；分解依赖基、近似误差与运行阶段，不能把一个簇等同可独立操控的能力，也未证明大规模预训练普遍存在相同「突变」。

### [EvoLM: In Search of Lost Language Model Training Dynamics](https://arxiv.org/html/2506.16029v1)

§2–3 以 1B/4B 的预训练、CPT、SFT、RL 配方分别评价通用和下游任务；§3.2 CPT 领域专注改善下游时可伤旧域，引入历史数据 replay 对照而非只报目标域。§4.1 表 3 的中途 checkpoint 与同 token 数独立短 run 在学习率/收尾日程不同，不能把 checkpoint 曲线直接当投入—产出缩放律。并未建立任务无关的阶段资源最优配比。

### [OSWorld-Human: Benchmarking the Efficiency of Computer-Use Agents](https://arxiv.org/html/2506.16042v1)

§3.1–3.4 对任务延迟和 LLM 调用分解，另对观测类型和样本可推广性讨论，模型规划/反思耗时不能由名义步数替代。§4.1、4.3 用人工演示产生步骤参照并按成功与效率加权，§5/表 4 区分单动作与分组动作，人工轨迹不是数学最优策略或真实用户 SLO。结果只用于通用桌面任务的效率评估。

### [DynScaling: Efficient Verifier-free Inference Scaling via Dynamic and Integrated Sampling](https://arxiv.org/html/2506.16043v1)

§3.2–3.4 从并行响应重新组织连续推理，并用答案多样性给不同 query 动态分配预算；这是跨题采样分配，与 DORA 的题内方向分配不同。§4.1–4.3 对比 verifier-free 基线和预算控制；不确定性随答案分歧变化，不代表共识一定正确；由采样费用不能直接推生产排队和多租户 P95。

### [PAROAttention](https://arxiv.org/html/2506.16054v1)

§4.1 在帧、高、宽的排列中为每头校准，把分散的强注意力收进 kernel 可处理的块；§4.2 在该布局中早段逐步使用不同掩码、后段共享，§4.3 按同一块粒度量化隐式概率矩阵参与的 PV。掩码丢边、低比特舍入与纯重排分别是三件事。§5.1–5.2 和表 1 的 CogVideoX/VBench 对照有多档密度、位宽及原 FP16 基线；重排加单一压缩与二者叠加效果不可拼接，部分指标有退步。需计入校准、掩码状态及预取与融合写回；不以受限视觉生成实验推出通用 attention 或生产时延。Ch24 已承载去噪阶段、块掩码、质量与端到端代价的设计判断，此实现留在日报，不新增章节。

### [Long-Context Generalization with Sparse Attention](https://arxiv.org/html/2506.16640v1)

§3 的有界 logit、固定温度 softmax 扩散结论与 entmax 的次线性非零支集熵界是条件命题；有零权重不代表先验知道相关 token，也不省计算所有 logits 的代价。§4.1 为每头、每 query 学随上下文长度的缩放，§4.2–5 比对位置编码；少层 decoder 的关联召回、复制、逆序与排序显示收益依任务，排序仍较早退化。Ch22 中稀疏选择器的可读集合与实现费用仍分账，本例只提供归一化反例，不主张可以停读强相关远端或推广到长上下文生产模型。

### [A Minimalist Optimizer Design for LLM Pretraining](https://arxiv.org/html/2506.16659v1)

§2–3 的受控设计在非末层使用本步梯度，输出层存一阶 EMA，先得更新方向再列归一化；这是按层拿掉持久状态，而非把所有层的动量压进低秩基。§4 表 5 把不同 LLaMA 规模的 C4 perplexity 与估算的权重和优化器状态之和分列，若干基线直接取他文结果，较小模型也不是一律优于 Muon。表 6 的 7B 只做单一 SCALE 运行，对比引述的 APOLLO 系列；不能由上述字节估算推端到端 peak、墙钟或下游质量。Ch28 已区分持久态、全梯度和质量验收；保留本配方为受限备选。

### [Knee-Deep in C-RASP: A Transformer Depth Hierarchy](https://arxiv.org/html/2506.16055v1)

§2–4 规定无位置编码、attention 内部计算例外且其余固定精度的模型，将表达能力映射到保深的计数逻辑并给出深度分离。§5 在未来掩码 Transformer 上以特定符号依赖语言检查长度泛化；§6 明确模型定义不同于标准实值 softmax Transformer。理论深度下界不变成通用自然语言样本效率或规模结论。

### [GRPO-CARE: Consistency-Aware Reinforcement Learning for Multimodal Reasoning](https://arxiv.org/html/2506.16141v1)

§3.2–3.3 在 Qwen2.5-VL-7B / SEED-Bench-R1 对照 outcome-only GRPO 的答题与链答一致变化；§4 新增 EMA 参考条件似然形成奖励，表 3 对比 KL 型和奖励型配置。§4.2 的 16 帧训练/32 帧评价与其他已发表配置比，不能视作所有变量同时控制；模型参考给答案高概率不代表逐步推理已验证，别当真实因果解释。

### [ControlVLA: Few-shot Object-centric Adaptation for Pre-trained Vision-Language-Action Models](https://arxiv.org/html/2506.16211v1)

§4.3 将对象条件从零初始化的新增 KV projection 接入，使微调起点近似原政策；它不是长期无遗忘的保证。§5.1–5.2 在六个操作任务比较 Diffusion Policy、Octo、ACT，并拆 pretrained、object condition 和适配分支；§7 的对象表示与初始任务环境限制不支持跨机器人、杂乱开放环境的同等成功率。没有确信可用的安全边界不进入 Books。

### [Revela: Dense Retriever Learning via Language Modeling](https://arxiv.org/html/2506.16552v1)

§3.1–3.2 将 retriever 相似度纳入 cross-document in-batch attention，由 next-token loss 学检索，而非先生成标注 query-doc pair。§4.1–4.2 用 BEIR/CoIR 的 NDCG@10 比较 REPLUG 等同规模实现；§5.2 显示训练数据组成影响跨域。检索排序改善不等生成答案或无成本训练，跨文档批内语境的计算另计。

### [LaVi: Efficient Large Vision-Language Models via Internal Feature Modulation](https://arxiv.org/html/2506.16691v1)

§3.2–3.3 对文 token 的 LN 做逐 token 视觉条件仿射增量，把视觉融合从主 attention token 轴移到条件支路。§4.1–4.3 比较 LLaVA-OV-7B 等条件与调制消融，作者不同图像/视频类别和效率基准不构成统一质量比较。视觉编码、条件网络与训练并未消失；不据 FLOPs 算出生产吞吐或无额外内存承诺。

### [Chain-of-Thought Prompting Obscures Hallucination Cues in Large Language Models: An Empirical Evaluation](https://arxiv.org/html/2506.17088v1)

§4.2–5 分别测任务质量、检测分数分布与检测 AUROC；表 2、4 覆盖 Llama-3.1-8B-Instruct、DeepSeek-R1-Distill-Llama-8B 等在多个 QA/摘要集上的 CoT 与非 CoT，使用 informativeness 与 truthfulness 两种标签。质量改善与检测退化可共存，而非所有模型或检测器都降，不能用原阈值假定新提示协议可靠。

### [UniFork: Exploring Modality Alignment for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2506.17202v1)

§3.1 从受测专家与共享骨干看到图文对齐曲线的深度差异；§3.2 共享浅层，在深层解耦理解/生成参数。§4.2 表 2 比 Fully Shared 与两类专家，§4.5 观察分支曲线同机制预期一致；但 alignment proxy 与因果机制不是同一个测量，更多专用参数和训练协议也参与对照，不能推完全共享必然有害。

### [BREAD: Branched Rollouts from Expert Anchors Bridge SFT & RL for Reasoning](https://arxiv.org/html/2506.17211v1)

§2.1–2.2 在随机游走模型中构造 SFT 难模仿或普通 RL 成功太稀的条件；§3.2 只在失败时利用专家短前缀生成分支作为训练课程，而非测试阶段偷偷给答案。§4.1 图 7–8 用 Qwen-2.5-3B-Instruct、NuminaMath-CoT 的匹配训练、部分 trace budget baseline 及 solve-none 比例作证；按 step/FLOPs 的收敛和专家可得性不能当 GPU 墙钟或没有专家时的保证。

### [No Free Lunch: Rethinking Internal Feedback for LLM Reasoning](https://arxiv.org/html/2506.17219v1)

§3 和 §4 分开 token/trajectory entropy 与 self-certainty，部分目标等价只在作者定义下。数学集训练曲线显示 base 早期进步、训练延长后可低于起点、instruct 起点获益有限；§5/表 2 将一部分 MATH500 早期改善归因于答案符合格式，不把内部奖励写成可普遍替代外部 verifier 的证据。

### [Emergent Temporal Correspondences from Video Diffusion Transformers](https://arxiv.org/html/2506.17220v1)

§3.1–3.4 以生成视频伪真值与 CogVideoX-2B 的 30 层/50 去噪时间步分开追踪 Q/K 匹配，发现不同位置和时间不均匀。§4.1–4.2 在 TAP-Vid-DAVIS/Kinetics 另用真实跟踪标注比较，§5 测单独运动引导应用；不从某层点对应推出模型具备可操作物理世界模型，也不泛化到任意注意力和采样器。

### [InfiniPot-V: Memory-Constrained KV Cache Compression for Streaming Video Understanding](https://arxiv.org/html/2506.15745v1)

§3.1–3.3 在视觉流编码触达 KV 预算时反复压缩，不等 query 才从完整 KV 选；时间冗余和 value norm 的两条信号各有消融。§3.3 表 2 用 Qwen-2-VL-7B、3K/6K 缓存比较限容量输入压缩，§4 比较长视频/在线流基线；query-agnostic 淘汰可能丢失后续稀有细节，加上视频编码、压缩临时区后的总内存、多人并发和 SLO 不由 KV 长度上界保证。

### [MDPO: Multi-Granularity Direct Preference Optimization for Mathematical Reasoning](https://arxiv.org/html/2506.15706v1)

§4.1–4.3 将 Solution2Solution、Inference2Inference、Step2Step 放在同一优化与数据构造中。§5–6 用 Qwen2-7B-Instruct、Meta-Llama-3-8B-Instruct 在 GSM8K/MATH 比 DPO 家族，并在表 3 去掉单个组；容易计算的 GSM8K 上 step 增量小，不把小模型数据与损失形式同时变化当纯策略增益。

### [RAST: Reasoning Activation in LLMs via Small-model Transfer](https://arxiv.org/html/2506.15710v1)

§2.2 以小模型 RL 前后分布之差调较大模型的采样，§3.1 的数学实验上限 16,384 tokens、每种设置最多 32 次、改版 vLLM，§4.1 / §4.3 把同分布变化和代价分开看。无需对大模型做 RL 不等于少占在线内存或比大模型更快，因为推理还包含小模型和分布合成；同族共享 token 接口及合适偏移是前提。

### [LLMs Struggle to Perform Counterfactual Reasoning with Parametric Knowledge](https://arxiv.org/html/2506.15732v1)

§3.3.1–3.3.2 比较外部事实支持、添加或与参数 prior 相冲突时的多步推理，后两类特别易失败；§4.2 的 toy graph/微调跟踪还可看到保存既有知识的代价。§6 明确静态图单边编辑等条件；不能证明所有领域的上下文提示必败或重训练不可修复。

### [Visual symbolic mechanisms: Emergent symbol processing in vision language models](https://arxiv.org/html/2506.15871v1)

§2.1 的相似度图不独立证明机制；§2.2、§2.4 对 Qwen2VL-7B 的投影/注意力角色做因果中介和干预，再用 §2.5 的错误案例核对位置索引失误。这是简单组合物体场景的功能证据，不称 VLM 具有一般符号推理、因果物理或所有注意力头分工。

### [Language Models can perform Single-Utterance Self-Correction of Perturbed Reasoning](https://arxiv.org/html/2506.15894v1)

§3.1–3.3 表 1 比直接回答、注入两类带错的推理开头然后续写，在多个模型/数学集出现部分恢复但平均准确度下降。§4 明确注入的 off-policy 人工错误可能更容易纠正；结果不应回答「生产中模型能否自动检测并恢复自然生成错误」，更不说明多轮自评肯定有效。

### [Watermarking Autoregressive Image Generation](https://arxiv.org/html/2506.16349v1)

§3.1–3.2 用 tokenizer 周期一致性和检测同步缓解 token 图样在可见图像中不易复现；§4.1–4.3、表 2 分别衡量检测与生成质量、三种 VQ 自回归模型及混合模态情况。作者显著性依赖统计零假设和受测条件，不外推到连续 latent、扩散混合或真实数据来源认定。本报告只保留正向检测条件，不提供移除或绕过内容。

### [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/html/2506.16565v1)

§IV–VI 在视觉模型预测控制中对比同类任务有无新背景干扰，模型预测不稳定时对观察做干预，再用另一个判定器筛选。§IV-B 明确合成出来的图可发生物理不实交互；受测操作成功不能证明对接触物的正确模拟、安全控制或真实世界全泛化。

### [Measuring (a Sufficient) World Model in LLMs: A Variance Decomposition Framework](https://arxiv.org/html/2506.16584v1)

§3 将响应方差拆为受试意图、表达差异及残差，后者混合采样和不确定性；§4 图 2–5 中较大模型的语义敏感优势不均匀，有域不占优。无直接观察内部表示，故采用的是评价因子分解，不把它当世界模型、真实性或任一域建议的保证。

### [With Limited Data for Multimodal Alignment, Let the STRUCTURE Guide You](https://arxiv.org/html/2506.16895v1)

§4 分别选可匹配的表示层并在对齐时加保邻域的正则；§5 表 2 与图 3 在 22 个图像分类、Flickr30k/MS COCO 检索数据上比较未正则化及 last-layer，样本数实验重复五次，并测试其他语言 encoder 与 DINOv2 的配对。增益对应冻结表征、指定任务和相对基线，不是生成模型只需 1% 训练数据。

### [Machine Mental Imagery: Empower Multimodal Reasoning with Latent Visual Tokens](https://arxiv.org/html/2506.17218v1)

§3.2–3.4 将初始图像 embedding 蒸馏、文本监督下的 latent relaxation 与 RL 区分。§4.2–4.3 的 VSP、拼图等任务及表 1–2/图 4 显示合成显式推理文字未必胜直接标签；变长 latent 到 8 时作者还观察到反退。这是任务有效性，不证明 latent 对应人类想象或部署端到端更快。

### [Serving Large Language Models on Huawei CloudMatrix384（v3）](https://arxiv.org/html/2506.12708v3)

[06-20 的 v2 复核](../20/README.md#serving-large-language-models-on-huawei-cloudmatrix384-v2) 已处理峰值算力指标变化。本次只比较 [v2](https://arxiv.org/html/2506.12708v2) → v3：§3 将 910C 写作 910，并删去原 Table 1 的节点内/间、NPU-NPU/NPU-CPU、512 B 延迟与 per-die 带宽结果，相应 UB/RDMA 描述收缩；这不是独立证据证明物理芯片更换。评测仍为作者 DeepSeek-R1 部署工作负载，原 v2 表不能填作 v3 新版证据，旧峰值 TFLOPS 算力分母也不能补回。此处保留经证据支持的披露限制，不替换 P/D 的系统机制或外推厂商公平性。

### [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models（HippoRAG 2 v2）](https://arxiv.org/html/2502.14802v2)

相比 [v1](https://arxiv.org/html/2502.14802v1)，新增 §6.3/图 3：NQ、MuSiQue 分四片，固定其中一片评价逐步加入带 distractors 的其余分片，比 NV-Embed-v2 检索。简单 QA 中两者都保有较高表现；较难的关联问题上，两者随 corpus 增长以相近趋势下降，图方法可保有相对优势但不免退化。不是线上不忘却或固定延迟的证据，增量图维护成本与工作负载另测。

### [Learning Dynamics in Continual Pre-Training for Large Language Models（v2）](https://arxiv.org/html/2505.07796v2)

[v1](https://arxiv.org/html/2505.07796v1) 已有转移曲线、replay、OOD loss 和开放模型 Llama3.2-1B，不能算本日首发。v2 新的 §3.1–3.2 将转移项和学习率衰减解释置于常数学习率的对照及不同日程下，分别观察基域/迁入域损失；§4.1 补 re-warmup 与 loss potential 的使用边界。结论仍是指定训练轨迹上的验证 loss 估计；改变数据相似度、模型或关注下游能力须重新验证，未产生新的普遍 token 比例定律。

### [On Almost Surely Safe Alignment of Large Language Models at Inference-Time（InferenceGuard v3）](https://arxiv.org/html/2502.01208v3)

[v2](https://arxiv.org/html/2502.01208v2) 已有约束 MDP 和与所指定成本函数绑定的数学保证。v3 新增附录 D.3 的防御性权衡与 D.4 的额外受限评价；图 4 对 Alpaca-7B / PKU-SafeRLHF 与 Vicuna-7B / HEx-PHI 分别给出受测 Pareto，而表 8 的 helpful/harmless 比较依赖特定 DeepSeek 判分。推理要承担候选计算和安全判分的开销，实测任务和判分不能代替现实外部安全标准，尤其不准用作开放环境保证。没有采用绕过操作或攻击重现内容。

### [On Domain-Adaptive Post-Training for Multimodal Large Language Models（v3）](https://arxiv.org/html/2411.19930v3)

[v2](https://arxiv.org/html/2411.19930v2) 已有单阶段微调和任务合成设计，v3 附录 F/表 12 新增完整与图像或 caption 局部受损的反事实，区分输入出现与合成器实际使用该模态；10% 空白图像是受测训练设置，不是默认要抹图的操作范式。合成任务质量 proxy、受影响分布和实际端到端 MLLM 能力区别对待；不采用任何领域或生物细节。

### [DopQ-ViT: Towards Distribution-Friendly and Outlier-Aware Post-Training Quantization for Vision Transformers（v3）](https://arxiv.org/html/2408.03291v3)

TanQ、MAD-guided scale 不是本窗新增；[v2](https://arxiv.org/html/2408.03291v2) 已有相应两条方法。精确 v3 §3 表 1–2 用 ImageNet 对 near-zero/near-one attention 值及 LayerNorm scale 极值做独立扰动；仅按值出现频率配置 bin、或用极值敏感均值改 layer scale，会错失该 ViT 的高权重位置信息或扭曲重参数化。§5.4 的 DeiT-S 3-bit 和其他模型消融不证明 LLM 同样受益或存在 kernel 性能增益。

### [Adaptive Guidance Accelerates Reinforcement Learning of Reasoning Models（v2）](https://arxiv.org/html/2506.13923v2)

与 [v1](https://arxiv.org/html/2506.13923v1) 对照，v2 对 Guide-GRPO 小学习率的一步改进单列未解决题的 guided advantage 期望为正，比较范围明确到一阶；提示后的轨迹不是无条件正贡献信号。作者受测训练/预算及 Appendix E reweighting 不能替代真实任务的正优势验证，也不能推任意步长、多步收敛或不同模型域更好。正文数学和实际实验分别采用，无需重审 v1 其余机制。

## 5. 缺口与下一步

- 用户停止范围：SRC-TENCENT-HUNYUAN 全渠道、SRC-OPENREVIEW 的指定 Google 原件及同一身份替代物隔离，不寻找其他路径。不得作为候选、当日零命中、Books 或无遗漏的依据。仅用户解除相应指示后定点重开。
- 本窗终态保留项：`SRC-ZAI` 缺覆盖目标日期的官方历史 Research/发布清单，`SRC-BYTEDANCE-SEED` 缺可回溯论文列表的题目—`PublishDate`。这些缺口不用于正面证据、不进入 Books、不支撑无遗漏或性能、安全保证。若取得带日期的公开官方主题目录、当日官方简报、可解析原页历史档或明确的当日原文，只定点重开对应来源；已检查的 Seed 新闻与模型目录不重扫。

## 6. 复核

复核者：`/root`（原稿 44 项及 Ch36 写后）、`/root/audit_20250624`（三项定点补查及整日一致性）

结论：通过

回读原榜身份、精确版本、正文证据和候选处置；对代表排除单独复核范围、早期披露与相同机制（如 SHADE-Arena、LIA、跨域 IR 和仅扩大难度的榜单），不表示所有未保留项均被深读。补查三项的原证独立复核通过，并按复核纠正 SCALE 的显存口径和 PAROAttention 的阶段掩码描述。TrainVerify 写后回读通过，后续在 Ch36 独立的通信算法段增加内容不改该训练计划验证段。详见来源记录和 V3 校验。
