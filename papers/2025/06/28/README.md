# Daily Research — 2025-06-28

**规范：** V3
**窗口：** 2025-06-27 ～ 2025-06-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T17:21:03+08:00

## 1. 结论

本窗保留 23 个材料家族（22 个首公开候选，1 个重要 model card 修订）。其中最清楚的设计提醒是：MoE 投机验证按每轮真实触发的专家成本结算；固定数据预算下，训练样本新鲜度和评分范式也不能混同为单一算法。证据主要是作者给定负载、模型与数据上的局部实验，未做独立复现。Cascade 已深入审阅且长期判断在 Ch48 有覆盖；Gemini 2.5 Pro GA 卡版本也已深入审阅，其余为作者标准审阅；未写 Books。差额源的边界与独立日级复核见下。

## 2. 来源覆盖

原始查询、日期和边界见[发现记录](../_sources/daily-20250628/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及官方索引按六月 27 日模型／训练／推理主题边界补检。 | 已检查 | 窗内社区公告复述此前变更，未确证新的技术可用性事件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与具名 Project Vend 原公告及档案。 | 已检查 | Project Vend 原始发布佐证落北京时间 06-28，不收为本窗。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research June](https://research.google/blog/2025/06/)和 [Model Cards](https://deepmind.google/models/model-cards/)；REGEN、Gemini 2.5 Pro 卡定点。 | 已检查 | REGEN 是早前推荐论文的博客，不借领域指标扩充 RAG；Gemini 卡修订单独入选。明确停止的指定原件未访问。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[机构索引第 8 页](https://ai.meta.com/global_search/?page=8)命中和同期 Blog、dataset card。 | 已检查 | Seamless Interaction 归并为一个家族；作者的 arXiv 后载体不另计。 |
| SRC-QWEN | [团队 Blog](https://qwenlm.github.io/)、双语站文、创建提交、档案与 06-27 官方视频。 | 已检查 | Qwen VLo 站文署期与历史上线证据不同，不用演示推导模型 factorization 或倒填首次公开日。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)和具日期的模型新闻检索，核已见 R1 邻近发布。 | 已检查 | 未在所核入口确证本窗主线贡献。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和 [MoonshotAI](https://github.com/MoonshotAI) 按长上下文、模型、Agent 当日查。 | 已检查 | 现站非历史逐日目录；未确证本窗主线贡献。 |
| SRC-TENCENT-HUNYUAN | 按用户明确停止指令，不访问官方入口或同一材料的替代入口。 | 受阻 | 用户停止；不对相关覆盖或候选作正面断言。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首查；[zai-org](https://github.com/zai-org)与[发布说明](https://docs.z.ai/release-notes/new-released)限定当日和训练／架构／Agent。 | 已检查 | 未在所核入口确证本窗主线贡献。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)和[项目组织](https://github.com/ByteDance-Seed)当日模型／训练／多模态切片；Seed1.6 原站交叉。 | 已检查 | 所见后续披露不因检索日期倒纳本窗。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)及 [官方项目](https://github.com/PaddlePaddle/ERNIE)定点核 ERNIE 4.5。 | 已检查 | 后续开源不倒纳本窗。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)技术时间线、[项目](https://github.com/XiaomiMiMo)和日期限定检索。 | 已检查 | 未在所核入口确证本窗主线贡献。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[项目](https://github.com/MiniMax-AI)与[Agent 技术博客](https://agent.minimax.io/docs/techblog)当日切片。 | 已检查 | M1 既有发布不倒纳；未确证本窗技术变更。 |
| SRC-ARXIV | [窗内原榜](https://web.archive.org/web/20250627013954id_/https://arxiv.org/list/cs/new)、窗前差分与同 SHA 校验；New、Cross 和相关 Replacement 主题切片，无下一页。 | 已检查 | EraRAG 同核心技术报告首次对公众可得日期未闭；不是零命中；撤回项不支持结论。 |
| 表外：[SSDBM](https://ssdbm.org/2025/program.html) | 仅为已发现的 GPU 追踪工作恢复正式会议及海报。 | 已检查 | 会议原海报已披露核心证据，日榜版本不重复收。 |
| 表外：[ACL Anthology](https://aclanthology.org/2025.acl-long.857/) | Agent-RewardBench 精确身份；不是新增会议扫描。 | 已检查 | 七月发表不改六月的预印本归属。 |

没有独立触发其他按需来源；每周来源本日不重复扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Utility-Driven Speculative Decoding for Mixture-of-Experts](https://arxiv.org/html/2506.20675v1) | 2025-06-27 | 专家权重触达并集使增加 accepted tokens 未必回本；按观测净效用试探 K 或停用；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#moe-verification-还要结算-target-expert-expansion) |
| [Diffusion Tree Sampling: Scalable inference-time alignment of diffusion models](https://arxiv.org/html/2506.20701v1) | 2025-06-27 | 以树复用终端奖赏，替代高噪声状态的一次性价值猜测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对固定 prior/奖励的采样与搜索实验，未证部署成本 |
| [MAGPIE: A dataset for Multi-AGent contextual PrIvacy Evaluation](https://arxiv.org/html/2506.20737v1) | 2025-06-27 | 将任务成功和 context-dependent 披露作为两个变量，而非用静态拒绝代理多轮隐私；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成情景下验证边界，不用于安全承诺 |
| [Characterization and Mitigation of Training Instabilities in Microscaling Formats](https://arxiv.org/html/2506.20752v1) | 2025-06-27 | 拆解全矩阵低精度训练的发散，定位前反向与激活/归一数值边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：精度消融依赖仿真算术、架构和规模，不改写原生硬件路径 |
| [Multi-lingual Functional Evaluation for Large Language Models](https://arxiv.org/html/2506.20793v1) | 2025-06-27 | 用程序化模板与等价扰动测语言内稳健性，纠正一次静态翻译题的跨语言代表性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模板、语言和任务受限，不作可互换评测 |
| [Leaner Training, Lower Leakage: Revisiting Memorization in LLM Fine-Tuning with LoRA](https://arxiv.org/html/2506.20856v1) | 2025-06-27 | 区分全量与低秩训练的近邻记忆，避免用逐字命中误判泄露风险；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察性相似度代理，未给 LoRA 隐私保证 |
| [Omniwise: Predicting GPU Kernels Performance with LLMs](https://arxiv.org/html/2506.20886v1) | 2025-06-27 | 将 code 和 GPU/compiler 配置绑定到性能计数近似，作为实测前筛查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理适用两个 AMD 平台，不替代 profiling |
| [Response Quality Assessment for Retrieval-Augmented Generation via Conditional Conformal Factuality](https://arxiv.org/html/2506.20978v1) | 2025-06-27 | 把事实判定拆为可校准的子命题保留率，显式结算 group-conditional 覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保证依赖评分器和校准分布，不等现实事实 |
| [Learning to Skip the Middle Layers of Transformers](https://arxiv.org/html/2506.21103v1) | 2025-06-27 | 相同估算 FLOPs 下与薄 dense 比，给动态跳层的收益建立负对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模预训练、静态单例 FLOPs 反例不否定一般条件计算 |
| [Compressed and Smooth Latent Space for Text Diffusion Modeling](https://arxiv.org/html/2506.21170v1) | 2025-06-27 | 把扩散步的运算落在较短的连续 latent，另用扰动训练补 decoder 的分布错位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量/延迟受瓶颈长度、噪声、步数和对照条件限制 |
| [Task-Aware KV Compression For Cost-Effective Long Video Understanding](https://arxiv.org/html/2506.21184v1) | 2025-06-27 | 按问题召回关键时间段细 KV、其余保粗摘要，替换对所有片段固定等压缩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双份视觉摘要、召回和漏细节代价未获生产验证 |
| [Agent-RewardBench: Towards a Unified Benchmark for Reward Modeling across Perception, Planning, and Safety](https://arxiv.org/html/2506.21252v1) | 2025-06-27 | 把整条任务结果拆解成感知、规划、安全的步骤级 reward 检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：安全切片和结果得分不能互相授权 |
| [Latent Prototype Routing: Achieving Near-Perfect Load Balancing in Mixture-of-Experts](https://arxiv.org/html/2506.21328v1) | 2025-06-27 | 将路由分配从事后 load penalty 改为有原型、频率正则的聚类选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：均衡度不是通信收益，工作稿的可迁移性未证 |
| [TopK Language Models](https://arxiv.org/html/2506.21468v1) | 2025-06-27 | 将解释性稀疏从训练后分解移到模型内，并可沿原生 neuron 追踪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：稀疏介入的解释实验不证推理 kernel 加速 |
| [Bridging Offline and Online Reinforcement Learning for LLMs](https://arxiv.org/html/2506.21495v1) | 2025-06-27 | 把策略样本新鲜度从 DPO/GRPO 目标分离并单独控制同步间隔；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把局部等效变成可替换训练 recipe |
| [Mind2Web 2: Evaluating Agentic Search with Agent-as-a-Judge](https://arxiv.org/html/2506.21506v1) | 2025-06-27 | 用任务级树形 rubric 分开检查答案与引用支持，显露部分成功和硬门未过；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需活网站及逐任务标尺，不能把单一排名视为绝对能力 |
| [Potemkin Understanding in Large Language Models](https://arxiv.org/html/2506.21521v1) | 2025-06-27 | 测量定义题过关后实际使用仍互相矛盾，反证单点概念代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：行为条件反例，不能证明模型内部没有相应概念 |
| [WorldVLA: Towards Autoregressive Action World Model](https://arxiv.org/html/2506.21539v1) | 2025-06-27 | 让动作和观测双向训练共享表示，并单独打断动作块内部的误差传播；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LIBERO 受限消融、未证实机控制或物理一致性 |
| [Data Efficacy for Language Model Training](https://arxiv.org/html/2506.21545v1) | 2025-06-27 | 固定数据规模仍可把 score/order 与 selection 分开做有对照的训练决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评分、对照及预处理成本只在作者训练尺度有证 |
| [Where to find Grokking in LLM Pretraining? Monitor Memorization-to-Generalization without Test](https://arxiv.org/html/2506.21551v1) | 2025-06-27 | 用训练样本跨专家路由距离与路径一致性检测 loss 平台期之后的泛化信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一开放 checkpoint 的事后相关，不替代 held-out 验证 |
| [Whole-Body Conditioned Egocentric Video Prediction](https://arxiv.org/html/2506.21552v1) | 2025-06-27 | 把全身关节层级和时距作为世界模型动作条件，而不是只看首图和目标指令；2 + 2 + 2 = 6 | 标准完成 | 仅报告：动作可控视觉预测，未触达真实反馈的闭环 |
| [Seamless Interaction: Dyadic Audiovisual Motion Modeling and Large-Scale Dataset](https://ai.meta.com/research/publications/seamless-interaction-dyadic-audiovisual-motion-modeling-and-large-scale-dataset/) | 2025-06-27 | 在同步双方信号上生成倾听与动作响应，补单方语音到嘴唇的条件缺口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视听对话动作生成不是可执行物理控制 |
| [Gemini 2.5 Pro GA — 06-27 Model Card 修订](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf) | 2025-06-27 | 同版测试中新揭示 GA 图到文的安全切片与文本切片不同向；重要修订，不重复评分 | 深入完成 | 仅报告：绑定 GA 版卡和厂商评估，不重定义安全能力或发布规则 |

## 4. 证据与知识整合

### [Utility-Driven Speculative Decoding for Mixture-of-Experts](https://arxiv.org/html/2506.20675v1)

§3–7.4，图 13、15、17–19：把每轮有效 token 数与相对不投机轮次的时间成本合算，短试探后用较优 K 运行较长区间，亏损时选 K=0 并退避；不修改 target 的提交权限。作者在单 RTX 6000 Ada 48GB 上用 vLLM 0.6.6、n-gram、五个 MoE、七个解码偏重任务及等比例混流做对照。固定 K=3 在 Mixtral 的数学任务可减速，Cascade 在同测法下缓解损失，但在 OLMoE 上并未普遍胜过静态 K。vLLM 0.8.2 的 EAGLE 对照只有 Mixtral，且停用后仍执行 drafter 以保留其 KV，降低恢复成本但停用本身不免费。实际长度分布、生产并发和 SLO 不足以外推，不给通用提速或最优 K 保证。Ch48 的“Acceptance 不是独立常数”及“MoE verification”已分别解释在线缩短或关闭，以及专家触达、batch 和加载成本；持有 drafter KV 只是有条件的实现例。

### [Diffusion Tree Sampling: Scalable inference-time alignment of diffusion models](https://arxiv.org/html/2506.20701v1)

§4.1–4.4 将 noisy states 视为有限步树节点，沿访问路径回传真实末端奖励来更新价值估计；现成 diffusion prior 不重训。DTS 是无穷 rollouts 下的目标分布一致性，不是有限预算的精确采样；贪婪 DTS* 只搜高奖励样本。§5.1 表 1 按 prior 的函数评估次数对照梯度、SMC 等方法，在 MNIST/CIFAR-10 条件生成比较 FID/CMMD；§5.2 图 9 在 Stable Diffusion 1.5/DrawBench 比较不同目标，某些美学高预算下 SMC 更强。树维护、串行探索和奖励调用成本不能由 NFE 倍数兑换为端到端提速。

### [MAGPIE: A dataset for Multi-AGent contextual PrIvacy Evaluation](https://arxiv.org/html/2506.20737v1)

§3–5/表 1–2：158 个、15 类情景用角色化共享规则而非全局禁止来区分任务效用与隐私；情景以模型生成并由五位标注者抽查相同 25 项。四个模型分别测识别、请求披露及活跃多轮协作，GPT-4o 的私有信息分类错误 25.2%，其多轮条件的泄露率 59.9%；分母与交互协议不同，不作直接百分点因果比较。作者正文的 Claude 型号写法局部不一致，避免用该行推广型号排名。只支持测量时分开看披露与完成，不识别实际企业事故率或证明提示词足够。

### [Characterization and Mitigation of Training Instabilities in Microscaling Formats](https://arxiv.org/html/2506.20752v1)

§3、§4–6，图 1–6、表 1：在 OLMo/FineWeb-Edu 的 MX PyTorch 仿真、合成 residual MLP 学生教师 under sweep，把全面量化和保持激活/归一 BF16、只量化 forward 比较。合成实验中两个受限干预各将 6 个发散降到 2 个；主实验中 E4M3 权重加 BF16 激活的验证 loss 在已有规模接近 BF16。合成诊断观察到 LN 仿射权重的块内聚集 overflow 和相关的乘性梯度误差，并非全部发散的唯一因果；没有 Blackwell 原生吞吐、通信或超出扫参空间的稳定性保证。

### [Multi-lingual Functional Evaluation for Large Language Models](https://arxiv.org/html/2506.20793v1)

§3–5/图 2–5/附录 B：CL-GSM Symbolic 变更数字与干扰项并程序计算答案，CL-IFEval 则生成可判的约束，对照 M-GSM、M-MMLU 与 Belebele。高资源英语/法语/西语的静态结果容易掩盖部分功能差距，但当加入较低资源语言时 CL-IFEval 与 Belebele 的差异方向可变；数学与指令模板也不是同一构念。不能把间距全部归于语言、数据污染或模型家族，本例只支持按模板、不变量和语言切片独立验收。

### [Leaner Training, Lower Leakage: Revisiting Memorization in LLM Fine-Tuning with LoRA](https://arxiv.org/html/2506.20856v1)

§4–5、§7，图 1–6、表 1：在 GPT-2 家族和训练样本重复度扫参中，分别计逐字、意译与更宽松的句相似度尾部；全量、LoRA 和只训 head 的结果不同。在 ChatDoctor 的一组规模对照中，全量对任务 ROUGE 更好而近邻尾部也更强，Llama 3.2 1B 的 LoRA 超参扫参也表明 rank 和任务取舍会改变观察。仅表明特定模型/样本/相似度下的统计信号，不是数据是否曾进入训练的判定，也不等于隐私保护。

### [Omniwise: Predicting GPU Kernels Performance with LLMs](https://arxiv.org/html/2506.20886v1)

§3–4：约 95.5 万 HIP kernel 和配置增强的带标签样本（不是独立程序数），保留约 4,000 kernel 作测试；预测输入包含代码和编译标志/架构条件，真值来自 MI250/MI300X 实测。作者在所定义测试上报告所选计数预测超过 90% 落在 10% 相对误差内；同一程序可由编译标志、架构和等价代码产生多个样本，统计不能推出新算法族、新架构或端到端负载外推。建标签仍需 profiling，不用模型猜测做性能验收。

### [Response Quality Assessment for Retrieval-Augmented Generation via Conditional Conformal Factuality](https://arxiv.org/html/2506.20978v1)

§3 与实验表格：以检索证据的支持度给细粒度 claim 打分，再按分组校准阈值；低支持命题被丢掉而非奖整条回答。论文比较固定阈值/既有事实过滤的保留率和覆盖，所报告的保留改善只对给定评测、校准人口与判定口径成立。更换 retriever、校准分布漂移、未覆盖人口以及证据自身错误不受此结论约束；非参考答案评测不等无校准数据。SIGIR 后发表不是本次另一首公开。

### [Learning to Skip the Middle Layers of Transformers](https://arxiv.org/html/2506.21103v1)

§2–4/图 2/附录训练配置：12 层 Llama 形状的 gated 模型按 token 对称绕过中部，配归一化与稀疏目标；用相近的 2–12 层 dense、约 10B FineWeb 训练 token 和约 100M 验证 token 对照。门稀疏率升高虽降低乐观 batch1 FLOPs，验证交叉熵不优于较浅 dense。没有编排、packing 或端到端墙钟证明，也不将该尺度的阴性结果推广到任意模型和 adaptive inference。

### [Compressed and Smooth Latent Space for Text Diffusion Modeling](https://arxiv.org/html/2506.21170v1)

§4–5/图 2、表 1–4：压缩 BERT 表征，decoder 同时用中间激活重建和随机 mask/Gaussian 扰动适配反推 latent；Table 1 的 latent loop MSE 衡量训练与推理错位，不是输出无损证明。所测文本任务在单 A100/bfloat16、batch 512、128/512 token 及五次计时条件比较扩散/AR；压短 latent 能换采样速度但质量受长度限制，N=128 与 N=16 不是等质量。不能把局部相对 token-diffusion 的速度对照扩展为在线端到端 SLA。

### [Task-Aware KV Compression For Cost-Effective Long Video Understanding](https://arxiv.org/html/2506.21184v1)

§3–4/表 1–4：Video-X²L 从 Video-XL 得双级 chunk KV；从 query 和相关性估计召回少量低压缩 KV，其余使用高压缩并恢复时间顺序。表 2 的 VNBench 固定设置中，相对同系无压缩基线，4×/72× 配置减少缓存并缩短该测法下的解码。图 2 的单 A100 80GB 只绑定 needle 测试，不能移给表 2 作生产硬件与流量条件。双级已生成状态、重加载、oracle 成本和漏检不由 decode 数字抵消。

### [Agent-RewardBench: Towards a Unified Benchmark for Reward Modeling across Perception, Planning, and Safety](https://arxiv.org/html/2506.21252v1)

§3–5/表 1–2：对若干类多模态步骤构造正负候选，相同输入判哪个反馈可接受，人工检查后为 1,136 例；表 2 按维度宏平均，指定 GPT-4o 的总分 61.4、safety 39.2，差距提醒不能用总体分替代关键切片。作者另在 VisualWebArena 100 个数据样本上把固定 policy 配不同 reward 作搜索相关性对照；这不是线上安全保证，也不能说明替换 reward 是全部下游差异的原因。作者预印本与后续 ACL 正式论文为同一家族。

### [Latent Prototype Routing: Achieving Near-Perfect Load Balancing in Mixture-of-Experts](https://arxiv.org/html/2506.21328v1)

§2（路由机制）、§3/表 1（结果）：学习 latent token 表示与 expert prototypes，用分配和频率约束折衷语义专门化、负载均衡；不只是换规模画利用率。作者比较 vanilla 与若干工作稿的 LPR 配置，并报告部分设置内 Gini 与 min/max 改善，仍须结合质量及专家专门化读，柱状来自有限训练或路由分析；负载均衡也会改变语义分工，尚不足以认证同质量、负载和拓扑下 All-to-All、训练 wall time 或服务吞吐。

### [TopK Language Models](https://arxiv.org/html/2506.21468v1)

§2–5/表 1：在部分早期 FFN 直接保留 top-k 激活、最后两层仍 dense；Llama 形态、k=64、指定宽度与层数对照 vanilla。例 D=1024、L=24 验证 perplexity 11.76→14.96，许多下游准确率相近；神经元干预及随 checkpoint 的追踪提供局部解释证据，而非所有特征单义或不损 LM 质量。没有将 top-k 计算、访存和硬件 sparse kernel 实测为相同协议的端到端收益。

### [Bridging Offline and Online Reinforcement Learning for LLMs](https://arxiv.org/html/2506.21495v1)

§2–4/表 1–3、图 2–3：同 Llama-3.1-8B-Instruct，在 NuminaMath/可验证数学与 WildChat/奖励模型打分上比离线、周期同步及每步同步 DPO 与在线 GRPO。所测试的半在线 DPO 接近在线 DPO/GRPO，三类均优于离线；固定 reference 的部分在线 DPO 长度崩塌，参考策略同步与 rollout 策略同步是两种状态。Math 以抽样 50 次表征随机解码、非可验证任务有两个 judge；不外推出任意 reward、同步间隔或按硬件小时计价的更快训练。

### [Mind2Web 2: Evaluating Agentic Search with Agent-as-a-Judge](https://arxiv.org/html/2506.21506v1)

§3.2–3.5、§4.1–4.4/表 3：叶节点判真假，各层先判硬条件后汇总 partial credit，judge 读取实时页面核引用；130 任务构造至少 1,000 人时，九系统各 3 次，人工只做 Subset-30，统一计时也限该子集。作者表内 agent 最高整题成功约 28%、人工约 54%，不能把部分完成或 pass@3 当成整题一次成功；链接时变、人工量表的判定与 judge 错误都需另估。

### [Potemkin Understanding in Large Language Models](https://arxiv.org/html/2506.21521v1)

§2–4/表 1–2：用人工定义标尺筛过定义，再评三域中的分类、生成、编辑；模型定义总正确 94.2%，用法条件违例按模型/任务不一。生成再由同模型判断的 incoherence 和自动下界另属测量协议，含生成题/判分的偏差，支持定义正确不推出一致用法，不是对训练内容或因果表征的直接观测。

### [WorldVLA: Towards Autoregressive Action World Model](https://arxiv.org/html/2506.21539v1)

§3–4/图 3、表 3 对相同模拟任务拆 Action Chunking、World Model 及 action attention mask。动作块长的 naive AR 依赖前序动作而放大误差；mask 限制后续动作看先前动作，视觉仍条件化。表 3 的 World Model + chunk 行均值 76.6%，加 mask 同口径 78.1%；无 World Model 的另外对照不能拼成 mask 单因果。默认多数任务 K=5、Long K=10，每任务 50 rollout，画面指标和控制成功不可相互代签。

### [Data Efficacy for Language Model Training](https://arxiv.org/html/2506.21545v1)

§3–5/表 1–4：以训练轨迹 loss 和梯度一致性产生 LQS，按 score 多层 Folding 重组成重复难度课程而不重复条目，选择子集是可选机制。在给定 RedPajama 与若干模型/预算比较 random 常规法（三 seed 平均）及顺序对照，折叠在作者表里优于简单升降序；追加数学和代码训练不等预训练通用。评分所需额外状态/计算与分布须另外核算，数据顺序收益不能自动换算成同质量训练成本。

### [Where to find Grokking in LLM Pretraining? Monitor Memorization-to-Generalization without Test](https://arxiv.org/html/2506.21551v1)

§3–4.4/图 1–6、表 1：在单次预训练的 OLMoE 7B checkpoint 对比训练 loss 平台和配对下游独立任务的准确率，四域出现不同步的后续抬升；训练样本的跨层 expert 选择 edit distance 与内部一致性提供相关工具。表 1 选在已经用 test 定义的上升阶段，部分相关系数超过 .97；不是预注册报警器，单层 NTK 分析不证深模型采用该机制或密集模型同样成立。

### [Whole-Body Conditioned Egocentric Video Prediction](https://arxiv.org/html/2506.21552v1)

§3–4/图 2–6/表 1–2：Nymeria 的相对根位姿和关节运动与第一视角视频成对，CDiT 随机时间跳跃、用已知干净历史预测目标帧；推理滚动，而非让未来真帧提供条件。与 CDiT、Diffusion Forcing 在 2 秒后 LPIPS/DreamSim 及 16 秒序列质量和原子动作上比较，作者再示例以视频相似度对反事实动作排序。手部动作可见性和持续漂移仍限所测数据，视觉相似不能签物理正确或真实机器人成功。

### [Seamless Interaction: Dyadic Audiovisual Motion Modeling and Large-Scale Dataset](https://ai.meta.com/research/publications/seamless-interaction-dyadic-audiovisual-motion-modeling-and-large-scale-dataset/)

[作者公告](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics/)与签名数据卡确定 06-27 披露；后续[同家族 arXiv v1 §2–6](https://arxiv.org/html/2506.22554v1)用于核实方法。双端发声分别编码，重采样 12.5→30 fps 与运动对齐，可再条件化对方视觉；flow-matching DiT 输出人脸运动和身体姿态，2D/3D 是不同渲染出口。超过 4,000 小时的同步对话、按参与者切分；案例主要是美国成年人母语英语会话，实验用单双侧条件、主观评价与 FFD/Sync-C，Table 20 提醒对 lip sync 的提升未必与整体逼真主观率同向。不是实时闭环通用反应或跨文化泛化。

### [Gemini 2.5 Pro GA — 06-27 Model Card 修订](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf)

[官方卡目录](https://deepmind.google/models/model-cards/)及 PDF 封面均标 06-27。处理的是证据更新，不是 [06-17 GA 上线](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/)。Ethics/Safety 与 Frontier Safety 段将同卡的 GA、05-06 Preview、03-25 Experimental 相对 Gemini 1.5 Pro 002 分列：GA 的英语文本与多语违规略减，图到文违规却略增；作者复查的损失绝大部分是误报或非严重问题。新版自动测量改进采样与判定，不能与过去不同卡表直接算差；assurance 与自动结果也不是同一分母。厂商仅重测部分关键 frontier 项，没有新触线不等全部已测，GA 的 Deceptive Alignment 在此版本仍未完成。这里只支持按版本与模态计量，并持有未测范围，不推出实际缓解措施更新、内部评测可复现或风险已排除。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据，不支撑当日候选、Books 或覆盖无遗漏；仅依明确条件定点重开）：

- [EraRAG 同核心早稿](https://github.com/EverM0re/EraRAG-Official/commit/724dba6c074df13d4e8aea7333005fb2e652a8d4)：日榜 v1 可确认本窗 arXiv 事件，但 06-25 作者 Git 树已含同名技术报告及 LSH 实现，不能等同公众可见。需要能绑定全文的当时公开 push、档案或作者说明，区分 06-27 首发与窗外同核心先公开。只重开本家族。
- 腾讯混元及明示停止的指定 Google 原件由用户隔离，不以替代入口继续追查，不声称覆盖。重开以用户明确授权并给出精确材料为准。

本窗外：Project Vend 的正式组外公开线索归 06-28 自然日；GPU Variability 的同内容 SSDBM 机构展示归会期 06-23～25，旧报告不因本窗查证被移动。只在原归属确需恢复时定点重开。

## 6. 复核

复核者：主智能体 `/root`（非本日报研究稿作者）
结论：通过

核对了 14 个到期来源的入口、时间边界与实际停止点；arXiv 以本窗官方公告、两份同正文历史快照和同期公告规则锁定，New、Cross、Replacement 宽列表不作为逐篇审读队列。逐项核对 23 个保留家族的归属、必要原件和处置：21 项标准审阅、1 项按评分深入、1 项重要修订深入且不重评分。Cascade 去除缺少统一对照条件的性能数字，回读 Ch48 对在线关停和 expert union 的现有解释，未为吸收而改书。Gemini 核对六月 GA 和卡片更新的区别，不以新版切片替代实际风险验收。

定点复查有技术或日期分歧的 EraRAG、GPU Variability、Qwen VLo、Project Vend 及近窗修订；分别处理为隔离、已公开同核心、演示不准入或窗外。按理由抽查 RAG-VisualRec（应用）、VLA 类比（无新机制）、DaCe/Neko（编译移植），并核重复、会议标注型修订；没有声称逐篇重读未入选的宽列表，也未访问明示停止的来源及原件。V3、相对链接与空白检查通过；机器校验不替代上述判断。
