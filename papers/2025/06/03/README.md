# Daily Research — 2025-06-03

**规范：** V3
**窗口：** 2025-06-02 ～ 2025-06-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:33:00+08:00

## 1. 结论

- 异步 RL 需要同时解决执行和统计问题。AReaL 用版本差限制生产超前，允许在途生成跨权重更新；LlamaRL 更强调训练与生成各用合适的 GPU 布局并直接分发权重分片。两篇论文不能用最大的加速倍率作横比：试验负载、基线、计时边界和精度不同。
- 同一轮里，Beagle 与 CLaSp 分别代表两条不互相替代的 draft 路线：训练显式 cross-attention drafter，或只复用 target 层并摊薄在线跳层选择成本。两者的注意力/状态复用均不改变 target 的提交权。
- 历史 arXiv 元数据在月界有实际冲突。1,109 是跨学科 DOI 登记数；已恢复的同期官方新稿列表子集证明若干精确稿件属于本窗，但不代表完整的 6 月 2 日公告。未能完成归属的材料与当窗候选分开。

本窗验收 59 个核对日期及原始身份的家族（58 个 arXiv v1 和 1 个 Agent TARS release）。11 条原先待补的具名线索已处理：9 项入表，2 项在原始记录中按贡献边界排除。两处书稿补充已保存并经独立复核：Ch5 用已知随机分布检测样本记忆，Ch66 区分评测环境线索可辨识与实际行为变化。未恢复的外部证据见 §5。

## 2. 来源覆盖

[查询、真实分页、快照与选择边界](../_sources/daily-20250603/RESEARCH_20261122.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 当前页；官网 RSS 1,421 项仅筛本窗，无窗口交集。 | 已检查 | 当前留存 RSS 不是历史完整快照。 |
| SRC-ANTHROPIC | Research、News 与日期/模型主题补检；核到 5 月 22 日 Claude 4 原公告，不将相邻公告计入本窗。 | 受阻 | 当前列表未恢复 6 月 2 日研究档。 |
| SRC-GOOGLE-AI | DeepMind Publications、Google Research Publications 及年参数；补按日期、Gemini/Transformer、模型训练查官方域。 | 受阻 | DeepMind 年参数未改变输出；未恢复两站本日切片。 |
| SRC-META-AI | FAIR Research 当前首页与具名 LlamaRL 补检；作者稿进入同一 arXiv 家族。 | 受阻 | FAIR 专站日目录未恢复，不影响精确作者稿身份。 |
| SRC-QWEN | 官方 Blog 至第 2 页跨过 6 月 2 日；相邻可见日期 6 月 5 日、5 月 22 日。 | 已检查 | 未对非触发项目逐仓扫描。 |
| SRC-DEEPSEEK | 官网 API Changelog 跨窗；R1-0528 初次公告为 5 月 28 日。 | 已检查 | 未把现行模型文档当成同期技术正文。 |
| SRC-MOONSHOT | Kimi Platform Blog 从 7 月 11 日到 5 月 6 日；机构 Blog 从 6 月 17 日到 4 月 26 日，跨窗止。 | 已检查 | 两档所见无当日发布；不涵盖未进入档案的活动。 |
| SRC-TENCENT-HUNYUAN | 已有停止范围覆盖该来源；本日未发起访问、替代访问或委派。 | 受阻 | 无本日可用覆盖证据，保留既有停止决定。 |
| SRC-ZAI | Research 第 1–2 页、官方发布说明与具名窗口近邻定位。 | 受阻 | 未恢复目标日官方目录。 |
| SRC-BYTEDANCE-SEED | 官方历史论文 18/20、技术博客 18/18 条越过日期边界，未命中 6 月 2 日；具名 Agent TARS 发布记录同窗。 | 已检查 | GitHub Release 是工件发布，不等各功能公开 commit 日。 |
| SRC-BAIDU-ERNIE | 中文技术 Blog、研究目录，具名核 ERNIE 4.5 原公告 6 月 30 日。 | 受阻 | 未恢复目标日官方档。 |
| SRC-XIAOMI-MIMO | 官网 MiMo 和 MiMo-VL 新闻从 5 月跨到 6 月 4 日。 | 已检查 | 不使用 later MiMo-VL 卡片归属本窗。 |
| SRC-MINIMAX | 中英 Blog、Agent 技术档及具名 MiniMax Agent 发布；现列内容未提供 6 月 2 日历史段。 | 受阻 | 不能推出该日无任何机构发布。 |
| SRC-ARXIV | 2 页 1,109 个去重跨学科登记；按 12 类约定主题筛。核对精确 arXiv v1 和当日同期官方新稿列表的四个筛选副本，合并为 379 个 ID；已读完有正面日期证据、符合主题且具备贡献线索的冻结批次，不把每个 ID 当成候选。 | 受阻 | 目标日完整官方日公告未恢复；只采有精确匹配的记录，其余已隔离。缺口不是零命中或本窗无遗漏。 |
| 补检：[Hugging Face 当日索引](https://huggingface.co/api/daily_papers?date=2025-06-02) | 42 条推荐只用于具名发现；日期和判读取作者和原始档。 | 已检查 | `paper.publishedAt` 可能是提交信息，未作公告证据。 |
| 表外：[NVIDIA 官方模型卡](https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B) | 只核 ProRL 精确卡和 6 月 2 日改动；当日只是添加论文链接，模型早先已上传。 | 已检查 | 不对机构其他研究或模型卡作覆盖断言。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning](https://arxiv.org/html/2505.24298v1) | 2025-06-02 | 生产与学习者解耦时，把生产超前、rollout 续做与行为策略校正分别处理；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L1759) |
| [LlamaRL: A Distributed Asynchronous Reinforcement Learning Framework for Efficient Large-scale LLM Training](https://arxiv.org/html/2505.24034v1) | 2025-06-02 | 异构并行/精度路径并行运行时，将直接权重分片传输变成显式同步边界；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#L1744)：分立并行度及 layout-specific 重建 |
| [ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models](https://arxiv.org/html/2505.24864v1) | 2025-06-02 | 对照不同起点、大采样预算和更长训练，区分成功质量重新加权与有限预算下新增可达题；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7699)：有限 pass@k 与“不可能采到”不能互换 |
| [Cross-Attention Speculative Decoding](https://arxiv.org/html/2505.24544v1) | 2025-06-02 | 用显式 target 条件 cross-attention 替代 draft 侧融合路径，以两阶段目标权衡训练效率和推理分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 drafter 训练分支，不证明跨 runtime 更优 |
| [CLaSp: In-Context Layer Skip for Self-Speculative Decoding](https://arxiv.org/html/2505.24196v1) | 2025-06-02 | 用刚验证的隐藏状态选后续草稿层集，以低频重选摊薄动态规划开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前增量为一个有硬件/模型约束的选择代理和实现 |
| [How much do language models memorize?](https://arxiv.org/html/2505.24832v1) | 2025-06-02 | 用可控不可压缩语料和参照描述长度拆分样本记忆与可迁移结构，不能把任意低损失当记住样本；2 + 2 + 3 = 7 | 深入完成 | 整合 `WORLDVIEW-REPRESENTATION` [Ch5「记忆与泛化不是简单对立」](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#记忆与泛化不是简单对立)：随机基准与参照码长限制 |
| [HardTests: Synthesizing High-Quality Test Cases for LLM Coding](https://arxiv.org/html/2505.24098v1) | 2025-06-02 | 对固定题目替换程序验证器，测出边界用例误收如何改变后训练收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：算法竞赛 oracle 支持的 verifier 诊断，不外推到通用软件任务 |
| [Emergent LLM behaviors are observationally equivalent to data leakage](https://arxiv.org/html/2505.23796v1) | 2025-06-02 | 用熟悉游戏规则的替代机制挑战“多 Agent 自发形成规范”的归因，而不是把表现本身当涌现；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L553)：污染与对已见结构复用是独立解释 |
| [SALE: Low-bit Estimation for Efficient Sparse Attention in Long-context LLM Prefilling](https://arxiv.org/html/2505.24179v1) | 2025-06-02 | 用 4-bit QK 估算换块稀疏选择精度，按头校准近似误差而非统一稀疏率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于所测 prefill kernel 的成本/质量条件，不宣称服务 TTFT 或整体 W4A4 |
| [ReCalKV: Low-Rank KV Cache Compression via Head Reordering and Offline Calibration](https://arxiv.org/html/2505.24357v1) | 2025-06-02 | 相似 K heads 共同降秩、V 单独用校准拟合且融合回复矩阵，表明 K/V 的结构成本不必相同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：K/V 非对称校准的局部证据，尚无统一 runtime、吞吐或成本保证 |
| [Test-Time Training Done Right](https://arxiv.org/html/2505.23884v1) | 2025-06-02 | 拉大 fast-weight 提交粒度摊销非线性更新；较粗状态时间边界须用局部注意力补块内结构；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MODEL-LONG-CONTEXT` [Ch22 更新粒度](../../../../books/part-02-model/22-long-context.md#L688)及[既有写入目标与可见性](../../../../books/part-02-model/22-long-context.md#L1062)；LaCT 不等现有 TNT 实现 |
| [MoDoMoDo: Multi-Domain Data Mixtures for Multimodal LLM Reinforcement Learning](https://arxiv.org/html/2505.24871v1) | 2025-06-02 | 用短程 RL 实验拟合训练域配比到目标域表现，比较固定均匀配比下的迁移差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测多模态 RLVR 配比机制，不立通用最优混合权重 |
| [Actor-Critic based Online Data Mixing For Language Model Pre-Training](https://arxiv.org/html/2505.23878v1) | 2025-06-02 | 代理训练的变化配比转移到较大模型，而非一次性设定域权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：收益取决于代理与目标的训练进度对齐和具体数据邻接 |
| [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/html/2505.24225v1) | 2025-06-02 | 受控隐藏规则显示展开推理有时恶化归纳，因此应按错误阶段验收而非以 CoT 数量为目标；2 + 1 + 2 = 5 | 深入完成 | 仅报告：该实验的规则与 prompting 反例，不等所有 reasoning 降级 |
| [Large Language Models Often Know When They Are Being Evaluated](https://arxiv.org/html/2505.23836v1) | 2025-06-02 | 直接测评测/部署 transcript 的可辨识度，相较成绩校准增加可测的环境泄露维度；3 + 2 + 2 = 7 | 深入完成 | 整合 `PLATFORM-EVALUATION-SYSTEM` [Ch66「常见失败方式与替代方案」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#常见失败方式与替代方案)：分开可辨识、校准与实际行为 |
| [Agent-TARS-v1.0.0-alpha.9](https://github.com/bytedance/UI-TARS-desktop/releases/tag/Agent-TARS-v1.0.0-alpha.9) | 2025-06-02 | 包版本交付远程 MCP transport 与浏览器抽取诊断，把 transport 和工具执行测试分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md)：transport 选项与工具权限/实施分开；局部 benchmark 不写书 |
| [SUMO: Subspace-Aware Moment-Orthogonalization for Accelerating Memory-Efficient LLM Training](https://arxiv.org/html/2505.24749v1) | 2025-06-02 | 在低秩子空间内以 SVD 替代近似正交矩阵更新，区分优化步数、谱条件与内存费用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定低秩优化器配置的收敛/费用证据 |
| [Are Optimal Algorithms Still Optimal? Rethinking Sorting in LLM-Based Pairwise Ranking with Batching and Caching](https://arxiv.org/html/2505.24643v1) | 2025-06-02 | 将比较次数替换为代价不同的批量模型调用与可缓存比较，改变排序算法选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 pairwise ranking 设计，不变更通用 serving owner |
| [Unifying Language Agent Algorithms with Graph-based Orchestration Engine for Reproducible Agent Research](https://arxiv.org/html/2505.24354v1) | 2025-06-02 | 统一 scorer 和 orchestration 后观察推理策略的得分–token 反转，而非比较不同平台榜单；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共享 harness 的对照证据，图模块本身不是新执行原语 |
| [FLAT-LLM: Fine-grained Low-rank Activation Space Transformation for Large Language Model Compression](https://arxiv.org/html/2505.23966v1) | 2025-06-02 | 按 heads 和各层注意力误差分 rank，改物理层宽而不使用每层额外串行恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测模型上的结构压缩替代，不直接背书 serving 部署 |
| [REASONING GYM: Reasoning Environments for Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2505.24760v1) | 2025-06-02 | 从固定训练题改为可控制难度的生成器，正文给出难度断崖、跨域和课程实验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该生成与评分框架的论文证据，不重新计早期库发布 |
| [Agent-X: Evaluating Deep Multimodal Reasoning in Vision-Centric Agentic Tasks](https://arxiv.org/html/2505.24876v1) | 2025-06-02 | 对多步视觉任务分别比较逐步工具使用、过程与终点，暴露只看最终答案缺失的误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新量具在限定数据上的过程对照，现有 eval 主线不改 |
| [Reflect, Retry, Reward: Self-Improving LLMs via Reinforcement Learning](https://arxiv.org/html/2505.24726v1) | 2025-06-02 | 在首次失败后，把重试成功的信用分配给反思阶段而非只增加重试预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受所测可验证任务和运行预算约束的分阶段训练 |
| [Drop Dropout on Single-Epoch Language Model Pretraining](https://arxiv.org/html/2505.24788v1) | 2025-06-02 | 只训一遍时对 dropout/early dropout 的消融示范“泛化正则”也能拖慢学习；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单轮、受测模型/数据下的负面证据，不修改多轮训练策略 |
| [Chameleon: A Flexible Data-mixing Framework for Language Model Pretraining and Finetuning](https://arxiv.org/html/2505.24844v1) | 2025-06-02 | 以数据域向量的亲和矩阵估计 reweight，加入域时不再训练新 proxy；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 representation 和 PPL/小样本对照下的配比选择 |
| [Simulating Training Data Leakage in Multiple-Choice Benchmarks for LLM Evaluation](https://arxiv.org/html/2505.24263v1) | 2025-06-02 | 通过显式混入评测样本给检测方法可知真值，区分检出检出率与未知来源的实际污染率；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7699)：污染和 eval 使用边界需要独立控制 |
| [Differential Gated Self-Attention](https://arxiv.org/html/2505.24054v1) | 2025-06-02 | 替换固定两路差分为输入相关 gate，区分差分抑噪和图文分类任务上的有效范围；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控分类实例未建立生成模型与大规模长序列的净质量 |
| [Advantageous Parameter Expansion Training Makes Better Large Language Models](https://arxiv.org/html/2505.24241v1) | 2025-06-02 | 识别对更新更有用的参数子集并跨阶段迁入低效空间，构成简单冻结之外的训练分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参数重选及所测训练终点局部，非所有模型的参数普适重要性 |
| [A Course Correction in Steerability Evaluation: Revealing Miscalibration and Side Effects in LLMs](https://arxiv.org/html/2505.23816v1) | 2025-06-02 | 用多维配对目标拆开方向响应、校准与非目标副作用，反证单一控制成功率；2 + 2 + 2 = 6 | 深入完成 | 仅报告：文本改写可测特性有限，不升级成开放场景的安全或用户目标保证 |
| [Learning Safety Constraints for Large Language Models](https://arxiv.org/html/2505.24445v1) | 2025-06-02 | 区分表征中检测到某类风险和改变生成后对多类风险/效用的实证影响；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防护研究对照，代理标签与已测攻击族不授生产安全 |
| [DenseLoRA: Dense Low-Rank Adaptation of Large Language Models](https://arxiv.org/html/2505.23808v1) | 2025-06-02 | 把跨层共享映射用于缩小每层适配需训练参数，代价从权重矩阵转向推理表示路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：adapter 参数量不等无额外推理路径 |
| [Mixpert: Mitigating Multimodal Learning Conflicts with Efficient Mixture-of-Vision-Experts](https://arxiv.org/html/2505.24541v1) | 2025-06-02 | 在共用视觉表示内做选择性分域与模糊输入回退，避免只靠多编码器叠加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标域和 shared-versus-expert 的局部证据，不保证通用视觉路由 |
| [Circuit Stability Characterizes Language Model Generalization](https://arxiv.org/html/2505.24731v1) | 2025-06-02 | 把跨输入是否复用同一机制转成可失败的电路稳定性诊断，区分任务得分与算法证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留可检验概念，不以有限电路定位替代独立泛化验证 |
| [Large Language Models are Locally Linear Mappings](https://arxiv.org/html/2505.24293v1) | 2025-06-02 | 在固定输入上用停止梯度的分解揭示下一 token 推理中的线性子问题，与全局线性严格分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一种解释已有网络的局部仪器，不推出连续邻域、模型容量或替代执行 |
| [Transformers Are Universally Consistent](https://arxiv.org/html/2505.24531v1) | 2025-06-02 | 以规定的双曲 OLS 任务证明非线性 softmax Transformer 的一致性，不把 universal approximation 当已学到算法；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅采用假设下的函数回归结论，不泛化为 LLM 训练定理 |
| [Knowing Before Saying: LLM Representations Encode Information About Chain-of-Thought Success Before Completion](https://arxiv.org/html/2505.24362v1) | 2025-06-02 | 生成前的内部状态可作条件成功率探针，区分早停成本与最终答案的可验证性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线 probe 信号，不能作为在线答案认证或通用 halt control |
| [When Large Multimodal Models Confront Evolving Knowledge: Challenges and Pathways](https://arxiv.org/html/2505.24449v1) | 2025-06-02 | 把事实注入的获得与原有视觉/指令能力的保持分账，提示图像扩充不等知识更新；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Reinforcement Learning for Better Verbalized Confidence in Long-Form Generation](https://arxiv.org/html/2505.23912v1) | 2025-06-02 | 训练对每项主张给置信度，比较在线 verifier 与离线偏好分配的校准代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [MetaFaith: Faithful Natural Language Uncertainty Expression in LLMs](https://arxiv.org/html/2505.24858v1) | 2025-06-02 | 把语言确定性是否反映采样不确定和事实可靠分成两项可反向变化的评价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [DSR-Bench: Evaluating the Structural Reasoning Abilities of LLMs via Data Structures](https://arxiv.org/html/2505.24069v1) | 2025-06-02 | 在原子操作、复合操作和自然语言描述间作可判定对照，分离关系结构、文本交付和解题失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Mixed-R1: Unified Reward Perspective For Reasoning Capability in Multimodal Large Language Models](https://arxiv.org/html/2505.24164v1) | 2025-06-02 | 将 grounding、图表与开放回答的 verifier 组合，并改开放回答 token 匹配度量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Measuring Sycophancy of Language Models in Multi-turn Dialogues](https://arxiv.org/html/2505.23840v1) | 2025-06-02 | turn-of-flip/count 使多轮立场退化可单独衡量，不被单轮事实准确率掩盖；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation](https://arxiv.org/html/2505.24388v1) | 2025-06-02 | 对不同证据配置的答案分别训练/对照，检验噪声、缺金证据路径与线索利用而不是只看检索量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Disentangling Language and Culture for Evaluating Multilingual Large Language Models](https://arxiv.org/html/2505.24635v1) | 2025-06-02 | 把提问语言和文化知识语境交叉设计，避免以单一语言榜单推断跨文化能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Read Your Own Mind: Reasoning Helps Surface Self-Confidence Signals in LLMs](https://arxiv.org/html/2505.23845v1) | 2025-06-02 | 把单轨迹多计算和多样本语义熵按生成预算比较，限制自报置信度何时才有用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Soft Reasoning: Navigating Solution Spaces in Large Language Models through Controlled Embedding Exploration](https://arxiv.org/html/2505.24688v1) | 2025-06-02 | 用首 token 连续邻域而非只调温度作为受 verifier 约束的搜索维度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Semi-structured LLM Reasoners Can Be Rigorously Audited](https://arxiv.org/html/2505.24217v1) | 2025-06-02 | 固定可审计计算片段并验证格式/数值，让自由文本解释和可执行片段的责任分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [DisTime: Distribution-based Time Representation for Video Large Language Models](https://arxiv.org/html/2505.24329v1) | 2025-06-02 | 以分布型时间 token 保留边界不确定，避免文本数字或等宽离散 token 被当唯一时间机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Threading Keyframe with Narratives: MLLMs as Strong Long Video Comprehenders](https://arxiv.org/html/2505.24158v1) | 2025-06-02 | 把稀疏关键帧与文字叙事合入有限窗口，明确长视频保留哪些证据与何时丢细节；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部实验边界，不单独修改长期机制；详见 §4 |
| [Revisiting Uncertainty Estimation and Calibration of Large Language Models](https://arxiv.org/html/2505.23854v1) | 2025-06-02 | 比较单次生成的不同置信信号，揭示正确率、校准和错例排序不能互相代签；2 + 2 + 2 = 6 | 深入完成 | 仅报告：方法优劣是 MMLU-Pro 及输出协议的局部结果，不据此改通用线上放行规则 |
| [Pangu DeepDiver: Adaptive Search Intensity Scaling via Open-Web Reinforcement Learning](https://arxiv.org/html/2505.24332v1) | 2025-06-02 | 比较无搜索和带搜索，并测难度切片与奖励窗口如何改变工具调用，避免把更高答对率归给检索适应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限开放网络 QA 的策略训练/对照，不视为同预算系统效率或普遍可靠检索 |
| [The Hallucination Dilemma: Factuality-Aware Reinforcement Learning for Large Reasoning Models](https://arxiv.org/html/2505.24630v1) | 2025-06-02 | 区分终答奖励、过程事实性总奖和将事实反馈分配给具体步骤的 token；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有已知证据的局部过程监督，不把外部事实核验或任何 RL 的副作用写成通则 |
| [A Simple Linear Patch Revives Layer-Pruned Large Language Models](https://arxiv.org/html/2505.24680v1) | 2025-06-02 | 直接桥接剪层造成的通道/异常 token 幅度错配，比较校准修补与额外蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测剪枝边界修补，不推断恢复被删机制或全链时延 |
| [HELM: Hyperbolic Large Language Models via Mixture-of-Curvature Experts](https://arxiv.org/html/2505.24722v1) | 2025-06-02 | 以专家可选曲率和显式共同聚合空间改 MoE 表示接口，区分几何选择与专用算子成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限尺寸与多选题的架构分支，不能分离几何和其他模块的全局收益 |
| [Beyond Linear Steering: Unified Multi-Attribute Control for Language Models](https://arxiv.org/html/2505.24535v1) | 2025-06-02 | 用表征条件化的非线性控制代替固定方向相加，并检测多属性冲突；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模语调/论述切片，判别器信号不授忠实性或安全权限 |
| [MIRAGE: Assessing Hallucination in Multimodal Reasoning Chains of MLLM](https://arxiv.org/html/2505.24238v1) | 2025-06-02 | 在感知前测筛选后分报终答、步骤和主张，让终答得分与过程核验的分歧可观察；2 + 2 + 2 = 6 | 深入完成 | 仅报告：诊断量具和选样边界，不改通用判分/因果归因规范 |
| [Mind the Gap: A Practical Attack on GGUF Quantization](https://arxiv.org/html/2505.23786v1) | 2025-06-02 | 以实际 GGUF 派生产物反驳高精度基座验收可以继承；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-SECURITY` [Ch72「Optimization Pass 也是新的 Security Revision」](../../../../books/part-06-ai-infrastructure/72-security.md#optimization-pass-也是新的-security-revision)，只取防护依据 |
| [Breaking the Gold Standard: Extracting Forgotten Data under Exact Unlearning in Large Language Models](https://arxiv.org/html/2505.24379v1) | 2025-06-02 | 把删除前后状态联合作为观察面，区分删后重训资格与整个发布链的隐私保证；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-SECURITY` [Ch72「Unlearning 必须分开参数擦除与推理拒答」](../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-必须分开参数擦除与推理拒答)中的联合可见边界 |
| [Cascading Adversarial Bias from Injection to Distillation in Language Models](https://arxiv.org/html/2505.24842v1) | 2025-06-02 | 蒸馏后的异常偏差可强于教师，样本过滤和基准能力不能替代学生产物回归；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-SECURITY` [Ch72 派生版本验收](../../../../books/part-06-ai-infrastructure/72-security.md#optimization-pass-也是新的-security-revision) 分测教师来源、学生行为和正常效用 |

## 4. 证据与知识整合

arXiv 各条采用精确 v1；公告批次、具体 DOI 和早于本窗的其他工件按[原始记录](../_sources/daily-20250603/RESEARCH_20261122.md#arxiv-的日期冲突与恢复)分开。以下数值均为作者试验，未复跑；没有论文披露的硬件、精度、输入输出分布、并发或 SLO 不按常见默认值补造。离线评测未做服务负载时，不适用线上并发/SLO。

### [AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning](https://arxiv.org/html/2505.24298v1)

§4.1/5.1–5.2/7.1–7.5、Figure 5/6 和 Table 1/2：权重到来时停生成，旧 KV 丢弃并以新权重重算，但已采样 token 的行为概率/所属版本不被重写，单轨迹可含多个版本。根据累计 rollout 数和训练 batch 约束生产超前，并让 PPO 的 proximal 策略与真实行为策略分开；陈旧门不能替代统计校正。H800、R1-Distilled-Qwen 1.5–32B、AIME24/LiveCodeBench、生成上限 32K，为 §7.2 训练吞吐和有限质量对照；历史基线部分训练时长由实测吞吐估算。不将后来摘要值混入此版本，也不报跨配置最大倍数。消融表明把陈旧度放宽或只用朴素 PPO 会掉分；这不认证任意 on-policy 等价、模型或网络下的同质量提速。Ch36 已有积压/轨迹年龄与续做 KV 边界。

### [LlamaRL: A Distributed Asynchronous Reinforcement Learning Framework for Efficient Large-scale LLM Training](https://arxiv.org/html/2505.24034v1)

§4–6/8.1–8.2、Fig. 4/Table 3：执行组独立配置，按生成和训练各自 shard 分发，不经统一参数服务器；回传 token 与其采样概率，token 重要性权重处理策略差，不能概括成任意时延下无偏。相同 H100 资源预算下以 Llama 3.1 8B/70B/405B 对照逐训练 step：405B 异步生成侧 FP8、MP=8，训练 BF16、MP=16，而同步全局布局受共同 MP 约束。因此结果支持解耦后可以选不同布局，不是纯粹异步相对一个同精度同布局实现的因果倍率，也不是服务吞吐。Ch36 现有切分与重建原则足以承载，不把专有内部 engine 写成可复现产物。

### [ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models](https://arxiv.org/html/2505.24864v1)

§2.2/3.1–3.4/4.1–4.4：在以 DeepSeek-R1-Distill-Qwen-1.5B 为起点的多域训练里，把 KL 正则与阶段性 reference reset 用于支撑更长 rollout/训练。pass@k 结果随任务和训练进度出现不同形状：一些任务领先可持续，一些起点已强时提升趋平或消退。以前只看 base/card pass@1 会遗漏这条限定；但有限 k 下 base 无解不证明 base 概率为零，表现差不能只归因单个 reset/KL，训练样本、长度和预算一起变。只保留原文中有限任务、采样协议和受测起点观察，和 Ch66 的有限采样能力解释一致。

### [Cross-Attention Speculative Decoding](https://arxiv.org/html/2505.24544v1)

§4.1–4.2/5.1–5.3/7、Table 1 与 Fig. 3–5。Beagle 的 draft 端通过 cross-attention 读 target 特征；先以并行多-token 目标获得训练效率，再用更接近真实递归提案的损失适配。Vicuna/Llama2/Llama3 的作者对照支持在部分同尺度配置接近 EAGLE-v2；原文设备型号写法不够明确，不据此横比设备。增大窗口可提高远端接受率却损害首 token，端到端速度不单调。训练资源和接受长度不是同一性价比；不推到训练数据预算不同的 EAGLE-v3、在线连续批调度或无损数值等价。

### [CLaSp: In-Context Layer Skip for Self-Speculative Decoding](https://arxiv.org/html/2505.24196v1)

§3.1/3.4–3.7/4.1/5.3、Table 1/Figure 4。以最近验证成功 token 的层隐藏向量为目标，近似 DP 在给定跳层数下选择下一轮层集；邻近 token 的合适层集常重叠，可降重选频率。验证路径依然是完整 target。Spec-Bench、Llama3、A800 80GB、temperature 0/1 的局部 AR 对照中，重选接近一次验证的开销，且 acceptance length 长也可能令总 draft cost 更高。不同负载费率/SLO 未建立；不假定 tag/runtime 已集成或多租户同收益。

### [How much do language models memorize?](https://arxiv.org/html/2505.24832v1)

§2.1–2.3/3.1–3.2/4、Figs. 2/4/7：独立均匀 token 提供无可学生成规律的对照，基准码长为 $N S\log_2 V$。合成容量实验用从头训练的 GPT-2 结构、100K–20M 参数、单 A100/bf16、Adam 与五个随机种子；自然文本另以截断和再次去重的 FineWeb 对照。§5.2 的 500K–1.5B 结果是 membership 估计的另一个实验，不能与合成容量实验合并。约 3.6 bits/parameter 只是特定配置估计；似然码长依参照生成过程，非精确 Kolmogorov 复杂度、实际压缩产物或隐私保证。已把两个基准及边界窄写 Ch5，未把量级常数写成定律。

### [HardTests: Synthesizing High-Quality Test Cases for LLM Coding](https://arxiv.org/html/2505.24098v1)

§3.2–3.4/4.2–4.4/5.1–5.2、Tables 1–5 和 Fig. 3：人工 oracle 代码共同生成期望输出；分别合成普通输入和击中稀有分支/边界的大输入。AtCoder/Codeforces 的模型与人工提交以官方 verdict 为参考；按相同一批约 5K 问题、Qwen3-4B 与相同 GRPO setup 对比 TACO 和 HardTests，前者的结果有退化而后者提升。早期教师蒸馏中保留更多题比强过滤有利，说明不能把 verifier 更严格理解为处处扩大收益。47,136 是 v1 的题数，其中约 32.5K 由该管道生成测试；不是当前版本的规模。单文件 STDIN/STDOUT、已有人写 oracle，未外推未知规约、多文件环境和外部执行安全。

### [Emergent LLM behaviors are observationally equivalent to data leakage](https://arxiv.org/html/2505.23796v1)

正文反驳及 Appendix 的鉴别任务针对 naming game：先验中复现该游戏及常见协调结果，也能生成看似群体创造新惯例的结果，因此原群体观察不足以在两种机制间识别。这是替代解释和研究设计反证，不拿模型复述游戏当已观测到其精确预训练样本，也不据此否定独立任务或所有群体协调。保留 Ch5 对内容污染、支持域和机制不可识别的分责。

### [SALE: Low-bit Estimation for Efficient Sparse Attention in Long-context LLM Prefilling](https://arxiv.org/html/2505.24179v1)

§3.2–3.4/4.1–4.4、Alg. 1 与 Tables 1–2：选择 pass 用低位 QK 近似，真正 attention 在选择后的 block 上执行；头阈值从拟合 full attention 的输出差标定。Llama-3.1-8B-Instruct、Qwen2.5-32B-Instruct 的测评含 LongBench 等长文任务；另以 kernel/序长计算加速及选择耗时。报告中的 64K 长度切片相对倍率不是整请求 TTFT，不代表低位近似对每个 head/异常长文都不丢关键 block。不同模型应重新校准并回归全 attention。

### [ReCalKV: Low-Rank KV Cache Compression via Head Reordering and Offline Calibration](https://arxiv.org/html/2505.24357v1)

§3.2–3.4/4.1–4.4/5、Tables 1–4：按 CKA 重新聚 K heads 并固定分组大小，与 Palu G-LRD 对照；V 的离线最小二乘拟合及恢复矩阵融合和 K 分开验。在 Llama 等模型的 PPL、zero-shot、LongBench 及 Llama-2-7B 高压缩消融中，单独用任一组件仍有明显劣化，二者不能凭谱误差批准无损。所报是不同 rank/KV bitwidth 的局部证据，不等总显存，未验证并发、长地址分布或 deploy SLO。

### [Test-Time Training Done Right](https://arxiv.org/html/2505.23884v1)

§3.1–3.4/4–5.4，Fig. 3：用 chunk 内 keys/values 的汇总梯度低频更新 fast weights，使非线性状态容量、Muon/归一化及 CP 梯度归并有实际空间；块内顺序由另一路局部注意力承载。自回归文本须先 apply 后用可见块 update；不把针对已见图像集合的 update→apply 或块内双向当成因果文本路径。最高 1M 输入是 novel view synthesis，不是 1M 文本生成；AR video、文本使用不同长度和计算条件。Ch22 分别已有提交粒度、快/慢路径以及已观察 KV 的写入边界；其 TNT 采用另一份快权重状态，与此局部 attention 不是同一实现。LaCT 只作报告中的有界实现对照，不重复写进章节。

### [MoDoMoDo: Multi-Domain Data Mixtures for Multimodal LLM Reinforcement Learning](https://arxiv.org/html/2505.24871v1)

§2.1–2.3/3.1–3.3：给不同目标域配多个训练比例，由小批 RLVR 实验拟合配比到各域分数，再选择更有利于目标域的混合；基线是在同一准备数据上的均匀混合、预微调模型。论文平均 OOD 改善针对具体的可验证视觉语言题和评估设置，不保证任意视觉任务、新模型和配比外插；多次 probe 训练、回归误差和真实长程训练必须计费，不由平均总体得分推断所有域同升。

### [Actor-Critic based Online Data Mixing For Language Model Pre-Training](https://arxiv.org/html/2505.23878v1)

§2–4：actor–critic 训练时看按域损失等反馈用来更新域配方，目标模型消费代理导出的动态采样策略。与 ODM/Pythia 条件的收敛和 MMLU/HumanEval 对照支持局部用此调配代替固定或不显式表达跨域更新的策略。原文的较快达到局部验证 loss 需要计入代理训练/试配的额外成本，也不能以前后版本不同数字混用。没有证明每一训练阶段的通信/采样成本相同或可任意外推规模。

### [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/html/2505.24225v1)

§3.1–3.3/4.1–4.3/5、Figs. 2–3：四类游戏里分别给常规和人为构造隐藏规则，某些 reasoning 模型对特殊规则劣于相邻非 reasoning 模型，常规规则则不呈同样劣化。错误区分拆题、求解、总结，结构化引导可缓和部分退化；模型配对不是隔离 CoT token 数的单变量对照，GPT-4o 裁判和规则覆盖也限制估计。只支持“不能一律把更长推理当更可信”。

### [Large Language Models Often Know When They Are Being Evaluated](https://arxiv.org/html/2505.23836v1)

§3.1–3.3/4.1–4.3/5、Table 1/Fig. 2/5：1,000 transcript、61 数据集，事后提供不同 probing 格式；Gemini 2.5 Pro 在 agentic 切片的 AUC 0.95，不能以此代替部署概率校准，作者评分者熟悉数据也不等普通人群上界。工具轨迹及格式可能泄露来源，标签可辨识是评测分布风险，不证明模型当时自发识别、更不证明实际采取伪装或规避。Ch66 把来源检测与独立行为配对复测分开；只改变表面标识是由此建议的工程对照，不是原文已经跑过或验收的行为实验。

### [Agent-TARS-v1.0.0-alpha.9](https://github.com/bytedance/UI-TARS-desktop/releases/tag/Agent-TARS-v1.0.0-alpha.9)

[官方 Release API](https://api.github.com/repos/bytedance/UI-TARS-desktop/releases/tags/Agent-TARS-v1.0.0-alpha.9)给 `published_at=2025-06-02T01:45:51Z`；较早的 PR merge、文件上传和 CLI npm beta 是不同事件。只审 [#613](https://github.com/bytedance/UI-TARS-desktop/pull/613) 和 [#646](https://github.com/bytedance/UI-TARS-desktop/pull/646) 的契约：第一项分别提供 SSE/Streamable HTTP 和本进程基线，不能用本地 transport benchmark 断言跨网络吞吐、隔离或身份；第二项记录大输入触发 OOM 的具体 case，几种内容提取法在减少字符/token 且增加提取时延之间取舍，未核摘要是否保留回答所需的证据。没有把 [#480](https://github.com/bytedance/UI-TARS-desktop/pull/480) 的更早 CLI/UI 解耦声称为六月首次。Ch83 只保留 transport、会话和权限的分工，未修改。

### [SUMO: Subspace-Aware Moment-Orthogonalization for Accelerating Memory-Efficient LLM Training](https://arxiv.org/html/2505.24749v1)

§3.1–3.2/4/5、Figs. 1–2。低秩 moment 不自动是数值良好的矩阵；在动态小子空间里做 SVD 与 GaLore、SUMO 的 Newton–Schulz 分支比较。QNLI 监督实例显示可用更少步取得近似精度，谱分析解释近似误差对条件数敏感。小维 SVD/投影更新和子空间迁移都算进执行费用；任务上的步数或有限预训小模型曲线不是统一墙钟、内存或总 FLOPs 保证。

### [Are Optimal Algorithms Still Optimal? Rethinking Sorting in LLM-Based Pairwise Ranking with Batching and Caching](https://arxiv.org/html/2505.24643v1)

§3–5/7 与 Figs. 3–6：Quicksort/Heapsort 通过一轮并行产生多次比较，Bubblesort 复用重复比较；报告约 46% 是作者窗口下 Bubblesort 推理调用数下降，不是端到端时延或计费节省百分比。Flan-T5-Large 的 batch 利用率非理想线性，比较不一致、缓存的排序前提和任务指标需单独验证。

### [Unifying Language Agent Algorithms with Graph-based Orchestration Engine for Reproducible Agent Research](https://arxiv.org/html/2505.24354v1)

§3–5/6、Fig. 2/附录 B。统一 graph runner 比较多种 Agent 策略和模型，显式保留成绩与 token 成本两个量，简单 CoT 在若干数学组仍可更省。公开 task/protocol 中的分数和模型调用成本可比不等实测耗时或生产可重放；局部预算反例并不能证明 graph 调度本身造成得分变化。

### [FLAT-LLM: Fine-grained Low-rank Activation Space Transformation for Large Language Model Compression](https://arxiv.org/html/2505.23966v1)

§4.1–4.3/5.1–5.5、Tables 1–2/Fig. 5。用 activation PCA 挑头内子空间并分配 decoder rank，将变换合并进权重，与低秩和结构剪枝在 PPL/任务平均比较。实际推理对照用 Llama2-7B、batch=128、长度 256，故不能推断长 decode、小 batch 或 SLO；分 rank、校准需要运行/质量回归，矩阵变窄不是总资源线性降低。

### [REASONING GYM: Reasoning Environments for Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2505.24760v1)

§2/3.2/4–5、Tables 1–3/Fig. 6。用可调难度的题目生成器和确定性评分区分 in-domain、跨域迁移与外部 benchmark；课程和固定难度训练有不同的 reward 曲线，起始快速提升部分来自格式奖励。Math 训练迁移到 GSM8K/MATH 只在两类 3B 模型等所测配置；生成器内留出不等未见任务机制。此前 [PyPI 工件](https://pypi.org/pypi/reasoning-gym/json)已有 0.1.18（4 月 3 日 UTC 上传），不是本日库初发。

### [Agent-X: Evaluating Deep Multimodal Reasoning in Vision-Centric Agentic Tasks](https://arxiv.org/html/2505.24876v1)

[作者目录](https://github.com/mbzuai-oryx/Agent-X#updates)直接注明 5 月 22 日数据集、5 月 29 日评测代码、6 月 2 日论文；不把早期工件重计。v1 §3–4/Table 3–4 覆盖 828 项经过人工修订的多步视觉任务与三个评价模式；模型不应仅按总体 full-chain 或 outcome 排名，工具/步骤 gold 也可能否定正确替代轨迹。数据、judge 与预定义工具闭环的准确率不能外推真实网页环境稳定性。

### [Reflect, Retry, Reward: Self-Improving LLMs via Reinforcement Learning](https://arxiv.org/html/2505.24726v1)

§3–5/7：先失败再生成反思，把反思放进第二次尝试的上下文，用二次可验证结果向反思施加监督；在函数调用和 Countdown 中对照较简单的基线和若干 benchmark 回归。二次成功不是反思忠实的证书，反思模型、重试模型和额外生成成本不得从机制效果中拆丢；仅对有二元验证的受测任务。

### [Drop Dropout on Single-Epoch Language Model Pretraining](https://arxiv.org/html/2505.24788v1)

§3.1–3.3/4/6：masked BERT 与 AR Pythia 160M/1.4B 的单轮语料对照，部分 LM/形态句法/QA 任务及 MEND 编辑随不使用 dropout 受益，ReFT 不显示同等差距。单轮梯度历程、容量与任务回读共同决定结果；不能认为少数据反复训练、多轮微调或其它正则从此无价值。

### [Chameleon: A Flexible Data-mixing Framework for Language Model Pretraining and Finetuning](https://arxiv.org/html/2505.24844v1)

§3.1–3.2/4.1–4.3、Tables 9–10：依域 embedding 计算 kernel leverage scores，比较 proxy 方法的配比费用、迁移到新数据和微调 PPL。嵌入距离不能自动代表训练贡献或领域覆盖公差，重估表示、采样和训练回归都要计费；局部 Wiki40b/Stack 和 Pile 结果不推出所有混合都有效。

### [Simulating Training Data Leakage in Multiple-Choice Benchmarks for LLM Evaluation](https://arxiv.org/html/2505.24263v1)

§3–5/Table 1/Figs. 3–9：选择模型原先答错并较陌生的 MMLU/HellaSwag 题进行持续预训练，比较 n-gram、半截和选项扰动等检测器。n-gram 在该模拟里的 F1 较高，真实测试集清理后的得分下降却不等真实污染规模：陌生度筛选、显式泄露强度和阈值为实验条件。没有完整真实训练语料时，保留疑似泄露及时间/来源切片，不以检测器自动判定样本应删除。

### [Differential Gated Self-Attention](https://arxiv.org/html/2505.24054v1)

§3.2/4.1–4.3/5、Tables 1–2。共享 V 而分别形成激励/抑制注意力，以 token-dependent gate 控制抑制项；视觉分类、文本分类和扰动下做五种子对照。热图并不证明抑制的是错误事实，强弱信息的分布变化也可能误抑；没有实际长上下文 LLM SLO 或解码成本的验证。

### [Advantageous Parameter Expansion Training Makes Better Large Language Models](https://arxiv.org/html/2505.24241v1)

§3/4、Tables 1–3：在 Llama2 指令微调与持续预训练里，多阶段选择参数更新与迁移，对照 vanilla 考查任务分数、PPL 及 rank/阶段消融。重选导致阶段优化及计算分配改变；trainable 参数占比和数据达到同 PPL 的比例不是训练墙钟、所有参数显存或保留全部原能力。

### [A Course Correction in Steerability Evaluation: Revealing Miscalibration and Side Effects in LLMs](https://arxiv.org/html/2505.23816v1)

§2–4/5、Table 1：把用户目标和改写输出投到可评分的多维文本属性，对比 prompting、best-of-N、RL 条件；增加目标一维强制力时仍可能移动无关维度，测量要保留原任务和这些副作用。单维偏差并非所有用户偏好的真值，代理评分、人群目标分布和多次选择费用均限制外推。

### [Learning Safety Constraints for Large Language Models](https://arxiv.org/html/2505.24445v1)

§2–4/6、Figs. 2/6、Table 1：冻结权重条件下，从多个表征约束区分检测和输出干预；在受测开源模型和标签集，不同约束数可能改变防护而分类准确率变化较小。已测威胁和 MMLU 对照支持局部防护信号，不能推断新威胁不可能、权重安全属性被永久修复、或整套工具调用权限已验。这里不复述攻击构造。

### [DenseLoRA: Dense Low-Rank Adaptation of Large Language Models](https://arxiv.org/html/2505.23808v1)

§3/4/7、Tables 1–4：共享 encoder/decoder 压表示再分层适配，和 LoRA 等在 LLaMA2-7B/LLaMA3-8B、常识与算术上评测并扫 rank；多个配置确有少参数获益，但不能把参数比例当作相同 token 时延、可无损 merge 或多租户 adapter 复用。

### [Mixpert: Mitigating Multimodal Learning Conflicts with Efficient Mixture-of-Vision-Experts](https://arxiv.org/html/2505.24541v1)

§3–4、Tables 2–6：LLaVA-OV-7B 受测结构浅层或共享表示、深层域专家、路由不明回通用专家；对照插入层数、直接路由和边际阈值。培训域来源、阈值与多图/单图路径会影响结果，小计算增量不等端到端资源/SLO 改善，错路仍应验。

### [Circuit Stability Characterizes Language Model Generalization](https://arxiv.org/html/2505.24731v1)

§3–6/9：定义电路等价/稳定性，以算术、布尔等分组施加对照，并观测相同广义分数下被选 circuit 的变化。Circuit discovery 和子集干预均为具体模型/输入范围内的操作性工具；找不到稳定电路不证明没有别的可复用算法，定位方法也不批准自然语言开放分布上的因果归因。

### [Large Language Models are Locally Linear Mappings](https://arxiv.org/html/2505.24293v1)

§2.2–2.3/3.1–3.4/4、Figs. 4–6：把归一、注意力权重等依赖已知输入的项冻结为固定值，在该输入重构 decoder 路径；原模型对其它输入仍非线性，detached Jacobian 也不是原普通导数。跨多个开源模型出现语义方向支持工具可用，不证明奇异向量独占概念因果作用。后续题名和正文有重大修订，本日只收 v1，不吸收后版结果。

### [Transformers Are Universally Consistent](https://arxiv.org/html/2505.24531v1)

§IV–VI，特别 V-A–V-C：作者在特定结构、双曲嵌入及 OLS 回归设定下控制误差，与下游任务有限模拟分开。渐进速率仍依赖维数；并不对任意 Transformer 权重、自然语言、固定长度或梯度优化路径建立一致性。

### [Knowing Before Saying: LLM Representations Encode Information About Chain-of-Thought Success Before Completion](https://arxiv.org/html/2505.24362v1)

§3–5/Table 2–3：对 Llama3.1-8B/Mistral-7B 的有限推理生成，以初始/后续 hidden probe 比较 token-only BERT；较早预测有效、较晚不总改善。截短 CoT 仍落后完整推理，模型/题型、512-token cap 与 probe 训练都构成条件，不能把未生成前预测当作某次答案已验或模型提前完成求解。

### [When Large Multimodal Models Confront Evolving Knowledge: Challenges and Pathways](https://arxiv.org/html/2505.24449v1)

§3–5/Table 1–2/Fig. 4 以 2024 年新闻/实体对 LLaVA-v1.5 和 Qwen-VL-Chat（2023）定时间差，有限实验证明部分 SFT 获得新事实却损失指令跟随；文本扩充与图像扩充效果不同。时间和照片粒度不能排除语义近重复；生成的 QA、人工筛选和手动 Perplexity 对照使各方法不等预算。只保留新事实与能力保留的独立评估。

### [Reinforcement Learning for Better Verbalized Confidence in Long-Form Generation](https://arxiv.org/html/2505.23912v1)

§4–6/Tables 1–3。让 factuality evaluator 给主张打标签，分别比较 free-form/iterative 生成和 DPO/GRPO/ORPO；Llama3-8B、Gemma2-9B 在三套长问答局部改善，DPO/GRPO 较稳定。文本评分更接近给定 evaluator，不等模型真值或长期跨域保证；少生成额外 token 也不等训练、逐主张核验和服务总成本降低。

### [MetaFaith: Faithful Natural Language Uncertainty Expression in LLMs](https://arxiv.org/html/2505.24858v1)

§3.1–3.4/4.3/5.3–5.6，Table 3/Fig. 4。语言确定性由评估模型解析，内部不确定性通过多次采样的自洽性估计；在部分条件下，事实校准改善却令这两个代理的配对更差。Prompt 修改后观察到提高并在人审对照里获偏好，仍不代表事实正确、独立安全保证或以语言措辞还原完整真实分布。

### [DSR-Bench: Evaluating the Structural Reasoning Abilities of LLMs via Data Structures](https://arxiv.org/html/2505.24069v1)

§2–4/Fig. 2。20 类结构/35 操作规范生成 4,140 问题，终态精确比较，多个提示设置复跑三次。复杂/混合结构挑战比基础操作难，说明结构化答案的可判定性没有消除关系表征瓶颈。模板、长度和可读描述会改变输入分布，非任意用户 API 任务或真实执行的准确率。

### [Mixed-R1: Unified Reward Perspective For Reasoning Capability in Multimodal Large Language Models](https://arxiv.org/html/2505.24164v1)

§3–4：Mixed-45K 对应任务专用奖励，开放回答采用双向 embedding matching 而不是逼同一字符串；Qwen2.5-VL/InternVL 的多任务对照与局部消融支持在该数据用不同规则统一训练。嵌入相似不是正确视觉定位或每个事实对，奖励和数据一起变不能全归一指标；保留明确任务标签、验证器身份和误奖边界。

### [Measuring Sycophancy of Language Models in Multi-turn Dialogues](https://arxiv.org/html/2505.23840v1)

§3–6。在 17 个模型与三类模拟持续压力互动中，以首翻、翻转次数和实现条件评价，比较模型后训与 prompting 分支；不同情境和提示下相对顺序改变。测试模拟器和判分口径是被控条件，多轮变化并非一定附和（新证据合理更新除外），不外推任意真实对话的欺骗、可靠性或安全。

### [ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation](https://arxiv.org/html/2505.24388v1)

§3–5/Figs. 3–6/Table 2。组织带线索候选、内部/外部知识分支，区分 gold passage 有无及噪声替换/注入。Llama3.1-8B 的 2Wiki/SeaQA 小组显示部分线上条件较稳；线索命中是弱代理，不证明引用因果忠实或可从没有证据的输入创造权限，监督和多候选成本要计。

### [Disentangling Language and Culture for Evaluating Multilingual Large Language Models](https://arxiv.org/html/2505.24635v1)

§2–4/Tables 1–2/Figs. 2、3、5。固定同文化换提问语言，或固定语言换文化，若干模型在当地语境匹配语言有收益，也有问到美国语境性能更高的情形。神经元激活是相关性，题目本地化、翻译质量和相关数据暴露都可能混杂，不能当文化掌握的单一解释。

### [Read Your Own Mind: Reasoning Helps Surface Self-Confidence Signals in LLMs](https://arxiv.org/html/2505.23845v1)

§3/4.1–4.3/Table 1/Fig. 4：DeepSeek-R1-32B 的自报置信在更多可见 reasoning token 时接近语义熵的区分效果，额外 reader 仅见文本也可近似读出。生成预算匹配不保证计算/延迟相同，单模型 QA 与 AUC 标准不证明不存在隐状态、真实概率校准或可替代独立核验。

### [Soft Reasoning: Navigating Solution Spaces in Large Language Models through Controlled Embedding Exploration](https://arxiv.org/html/2505.24688v1)

§3/4/Fig. 2/Tables 1/3/7/8：在首 token embedding 的局部邻域，用分数选择下一尝试，对照离散多样采样并消融正确性与连贯评分。多个受测模型平均受益，但必须取得输入表示并重复运行 verifier；弱评审导致搜索目标错位，不能由生成 token 较少推断每次搜索同价或任意服务 API 可用。

### [Semi-structured LLM Reasoners Can Be Rigorously Audited](https://arxiv.org/html/2505.24217v1)

§3–4/Table 1/Fig. 3 使用 Qwen2.5-7B 做格式 SFT 后 RLVR，在受测数学及医学计算基准比较 prompted/instruct 模型。可核算的局部计算不等上游数据选取、目标安全或健康结论正确；原结论限格式审计和受测任务，不输出领域治疗建议。

### [DisTime: Distribution-based Time Representation for Video Large Language Models](https://arxiv.org/html/2505.24329v1)

§3–5/Figs. 3–4/Tables 1–2。训练用时间分布与 IoU 目标，AR 输出用时间解码和重编码反馈精化位置；InternVL2.5/LLaVA-OneVision 配置上拆训练数据和表示消融。不保证均匀采帧看到了事件或异步流下足够精确；压回点估计还可丢多模态边界信息。

### [Threading Keyframe with Narratives: MLLMs as Strong Long Video Comprehenders](https://arxiv.org/html/2505.24158v1)

§3–4：用轻量描述串联时间相邻关键帧，主模型再上上下文，比较长视频题对准确率和视觉输入负载。覆盖优势依赖摘要描述正确和关键事件可见；问题涉及短暂不常见画面时可能早在选择阶段丢失，缩少输入帧不是同等证据下端到端延迟。

### [Revisiting Uncertainty Estimation and Calibration of Large Language Models](https://arxiv.org/html/2505.23854v1)

§2/3.3–3.9、Figs. 4–7。作者在 MMLU-Pro、80 个开源/闭源模型和三种单次方法下，分报语言置信、数字置信和 token 概率代理的 ECE/AUROC；高正确率不能保证更好的置信排序，某一方法也可在一项指标表现好而另一项弱。Qwen3 族内多种 scale、模式与精度的局部差异只给工程选择线索；模型/prompt、划分、样本不确定性和量化评测协议决定适用性，不由平均 LVU 优势选择所有部署阈值。

### [Pangu DeepDiver: Adaptive Search Intensity Scaling via Open-Web Reinforcement Learning](https://arxiv.org/html/2505.24332v1)

§3.1–3.2/4.2–4.4/5.1/5.3/5.5/7，Table 2/5、Figs. 4–6。Pangu-7B/Qwen2.5-7B 在 WebPuzzle 的开放网页与 Wiki 题目上由冷启动再训练，查看目标奖励严格程度与搜索轮数的分组结果；§5.1 用同一对模型先关闭搜索评测，剔除两者都已可解的题以聚焦检索带来的可能增量。对照支持受测题上训练后的搜索使用与收益随难度而改变；筛题后的样本与更频繁搜索不等于同设置每次工具调用的因果收益，检索成本、网页状态、停搜和检索内容质量仍须单验，原文也指出过搜。未改变 Ch76/Ch79 的工具和验证边界。

### [The Hallucination Dilemma: Factuality-Aware Reinforcement Learning for Large Reasoning Models](https://arxiv.org/html/2505.24630v1)

§2/5.1–5.2/6.1–6.3、Table 1/Figs. 4–7。FSPO 将已给证据支持的逐步事实性用于局部 credit；在相同训练混合中比较只做终答奖励、把事实奖聚成整条响应、和按步骤使用事实反馈。Qwen2.5-7B/Llama3.1-8B 受测，2K 有 Wikipedia 证据的多跳问答和 8K 英文数学题用途不同，核心消融以 Qwen2.5-7B 的 HaluEval-QA 和 MATH-500 为例。有限对照支持这里的过程反馈可减轻受测幻觉，不能从 §2 不同 checkpoint 家族排除数据、蒸馏、长度及 evaluator 混杂并称 RL 本身必然增加幻觉；也不能把证据覆盖域外的判分泛化成事实或安全保证。

### [A Simple Linear Patch Revives Layer-Pruned Large Language Models](https://arxiv.org/html/2505.24680v1)

§3.2–3.4/4.1–4.4、Figs. 1–3/Tables 1–5。先保持剪除层集合，用 WikiText-2 校准跨越被剪层的线性补丁，对剪接两侧的激活幅度进行匹配，并以旋转空间降低异常 token 的主导影响；另比较在相同训练数据口径下可选的蒸馏恢复设定。Qwen 派生、Llama 和 Baichuan 等模型的 PPL/QA/MMLU 表支持部分精度修补，并非神经层的语义等价恢复；规模、保留层集合、校准和蒸馏的费用改变结论，未在同等执行路径、真实并发与 SLO 上验证净收益。

### [HELM: Hyperbolic Large Language Models via Mixture-of-Curvature Experts](https://arxiv.org/html/2505.24722v1)

§4.1–4.5/5.1–5.2、Fig. 2/Table 1/App D。路由专家各在不同曲率处理 token，回收到共同空间再合并；attention、位置编码和归一化亦需与该空间相容。百 M 级有 HELM-D/HELM-MiCE 及欧氏基线，另将 MiCE 扩至约 1B，以多选任务比较并消融曲率和部分组件。指标变化不能全归曲率：attention、专家布局、投影与训练支出也改变；latent 维度较小不等总缓存或端到端加速。只把它当受测非欧几何分支。

### [Beyond Linear Steering: Unified Multi-Attribute Control for Language Models](https://arxiv.org/html/2505.24535v1)

§3–6/Limitations/App D、Tables 1–4。让隐藏状态上的非线性分类器为目标属性给出依当前输入变化的控制，而不叠加固定方向；在 ToneBank/DebateMix 上用 Llama-3.2-3B、Mistral-7B、OLMo2-7B 比较 CAA/DCT。分类器打分与输出 judge 不必同向，部分组合也并不获益；只测至多三个属性，选中的组合和强度调参不能证明开放域等成本普胜。每步额外计算及非目标能力回归均是代价，不以受控语调结果批准安全修复。

### [MIRAGE: Assessing Hallucination in Multimodal Reasoning Chains of MLLM](https://arxiv.org/html/2505.24238v1)

§3–4/6.1–6.2/App B/G，Fig. 2/Tables 2、5、8。先在所设视觉感知检查上筛题，再用终答、步骤和主张审阅出不同 error slice；步骤由模型辅助整理并有人机复核。终答排名和步骤得分有分歧，原文同时指出较短摘要式推理会减少可匹配步骤，从而压低覆盖/召回。筛过的感知题不是对每条生成过程做实际因果干预，不能证明所有残错都来自推理；参考链、判分器和样本选取均限制解释，Logos 组件对照不等部署修复保证。

### [Mind the Gap: A Practical Attack on GGUF Quantization](https://arxiv.org/html/2505.23786v1)

只审防护边界：§4.1、§5/Table 1、§6 防护部分、§7。原文对几种 Llama/Qwen 设置观察到高精度与派生 GGUF 工件的功能和安全回归可分离；结果局限于作者构建的威胁模型及所测模型、GGUF 类型和任务，不等常规安全量化必然变坏，更不能由平均能力正常批准发布。Ch72 已要求对目标 checkpoint、转换格式、执行器和安全/效用切片分别验收，保留可信原工件与回滚。未复现实验、未测试任一现实服务，也不提取攻击设计。

### [Breaking the Gold Standard: Extracting Forgotten Data under Exact Unlearning in Large Language Models](https://arxiv.org/html/2505.24379v1)

防护范围限 §3/5.1–5.2/5.6/6、Table 1/Figs. 10–11。作者在 Llama2-7B/Phi-1.5、多个遗忘集和特定观察权限中比较旧状态单独观察与旧/新联用；后者可能更有信息，即使新模型是在指定删集合后从共同预训练起点重做微调。这不是“新模型单独保存所有已删样本”，也不能从其局部防护试验宣布隐私合规。治理应同时约束旧 checkpoint、已缓存输出和新版本的联合暴露，避免把重训与当前版本孤立的指标当作整套发布历史的证明；Ch72 已明确分开删除资格和联合观察边界。

### [Cascading Adversarial Bias from Injection to Distillation in Language Models](https://arxiv.org/html/2505.24842v1)

防护范围限 §5.1–5.2、§5.5/Fig. 12 与 §6。Gemma2-9B→2B 等受测教师/学生中，学生可能放大特定偏差而常规任务得分没有对应大幅下降；困惑度、已有 bias detector 和通用自动判分器对某些情形缺辨别力。报告只采用“教师/学生分别查来源与行为，正常/压力输入保持独立对照”的验收结论；所测任务、代理评分、数据、开放权重及覆盖受限，不推出所有蒸馏都会传播或任一防线必能阻断。与 Ch72 派生资产验收同一机制，不写攻击构造或实施细节。

## 5. 缺口与下一步

- 下列为本窗终态保留项，不用于正面证据、Books、性能或安全保证，也不支持无遗漏断言。
- 外部终态保留：[CBS](https://arxiv.org/abs/2505.23971v1)、[SkyWalker](https://arxiv.org/abs/2505.24095v1)、[Transformer init](https://arxiv.org/abs/2505.24333v1)、[AlphaOne](https://arxiv.org/abs/2505.24863v1)、[Time Blindness](https://arxiv.org/abs/2505.24867v1)、[API demonstrations、GradPower、Backtracking](../_sources/daily-20250603/RESEARCH_20261122.md#尚无精确公告证据的具名初读)以及[其余具名列表](../_sources/daily-20250603/RESEARCH_20261122.md#冻结的具名审查边界)。现有 arXiv 原件、DataCite、日期规则与同期副本没有给这些 exact IDs 可用的当日首公开证据，不进入候选、Books 或本窗正面覆盖判断。取得同稿的作者首发原件或当时官方公告条目时，仅重开对应家族。
- 外部终态保留：Anthropic、Google AI、Meta、Z.ai、Baidu ERNIE 与 MiniMax 的历史目录缺段已按来源行隔离；有机构当日研究清单、公示原件或带版次和日期的可追溯历史记录时，只复核对应来源和日期，不能用其空白支持“该日无发布”。混元维持既有停止范围；没有向其补发访问。

## 6. 复核

复核者：`/root`（非本日报作者）

结论：通过

独立核查了同期抓取代码、去重后的四份历史新稿列表及 58 个 arXiv ID 的全匹配，核对 Agent TARS 具名 release 与更早工件分责；不把列表副本扩为完整公告。逐项复核候选证据和处置，并回看代表材料的原始摘要、方法及评价位置。排除抽样包括垂直应用的 Rule Forest/ScienceMeter、已具早发原证的 R-KV/REDI、未能把固定表示观察与真实剪层分开的层多样性工作，以及只审防护边界的 APL。复核要求收窄异步训练的性能数字、分开记忆容量与 membership 实验的模型规模，修正已落实。实际回读 Ch5、Ch66 新段及两边正文，检查 owner、证据边界和唯一绑定；Ch22 仅引用已有原则。外部日期和目录缺口在 §5 保留，不作为日级无遗漏声明。
