# Daily Research — 2025-02-13

**规范：** V3
**窗口：** 2025-02-12 ～ 2025-02-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:57:20+08:00

## 1. 结论

最需要区分的是「当前能看见什么」：KV 在线调度的理论反例假定**当前请求的准确长度**已知，未知的是未来到达；实际服务还需要为长度误差留空间。这一条件已在 Ch56 更正。训练目标也要对齐真实推理协议：CE 下降或 pass@1 上升未必提高大预算下的答案覆盖，覆盖也不是实际选择成功率。Ch29 已补这一差额。Ch36 补齐线性 Attention 的状态摘要交换与 softmax K/V 交换的不同条件；Ch24 补齐视频已知块的双向读取和下一块的并行预测，不把它当逐 token AR 的无损替代。

在本窗限定的来源及主题切片中，47 个去重家族达到相应证据审阅要求（12 深入、35 标准），其中 3 个是重要修订；6 处 Books 整合已落实并完成写后检查，另 5 项已有覆盖，其余 36 项仅报告。Ch36 的 DSV 段另外区分动态稀疏下按头重排和按序取远端 K/V；Ch70 新增同步训练三层资源时间账。原榜行数不等于候选数；缺失的历史发布目录、首公开日期不确定项和用户暂停范围均隔离，未当作已覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 窗口定点查 Research/Index；核 [02-12 Model Spec 发布](https://openai.com/index/sharing-the-latest-model-spec/) 及旧规范、精确快照；OpenAI 竞赛研究由 arXiv 原榜核实。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research 窗后近时快照](https://web.archive.org/web/20250213034847id_/https://www.anthropic.com/research)，查 Research 列表的嵌入发表字段；最新可见为 02-10 Economic Index。与官方站点目标日模型/Agent 定点检索交叉。 | 已检查 | 所查历史官方目录无相关当窗命中，不代表机构所有发布渠道。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 检查 February 段、到 02-06 条；[Google Research Publications](https://research.google/pubs/) 单日站点补检，再与 arXiv 精确家族归并。 | 已检查 | 指定精确家族排除；PAR 目录不是窗内完整原件，见 §5。 |
| SRC-META-AI | [Meta AI Blog 第 10 页](https://ai.meta.com/blog/?page=10) 命中明确 02-12 更新，检查[实际更新段](https://ai.meta.com/blog/segment-anything-2/)并定点查 FAIR 相关发布；止于目标日。 | 已检查 | SAM 2.1 的现有 checkpoint 新分发不计技术增量。 |
| SRC-QWEN | [Qwen Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)最旧为 02-25，[第 4 页](https://qwenlm.github.io/blog/page/4/)最新为 01-28；相邻分页各有 5 条，覆盖本窗边界，另作 02-12 的模型、训练和推理定点查漏。 | 已检查 | 官方 Blog 切片无当窗新发布；不当作站外研发成果的全量索引。 |
| SRC-DEEPSEEK | [官方 Transparency Center](https://deepseek.com/en/transparency/) 模型与报告日期、[官方变更日志](https://api-docs.deepseek.com/updates/) 定点查 2025 年 2 月与 arXiv 新论文相交。 | 已检查 | 无相关当窗新增。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 读 02-19、02-17 与上一条 2024-09-02 之间切片；[作者组织](https://github.com/MoonshotAI) 定点补模型/长上下文研究入口。 | 已检查 | 无相关当窗新增。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及相关或不能隔离的材料；未访问本源及替代入口。 | 受阻 | 用户重新授权才重开相应范围；不计覆盖。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 先查目录，再用 02-12 站点定点检索和 [New Released](https://docs.z.ai/release-notes/new-released) 佐证；止于可访问切片。 | 受阻 | 未取得覆盖当窗的官方完整历史目录；无被识别但未取回的具体原文。 |
| SRC-BYTEDANCE-SEED | [发布目录](https://seed.bytedance.com/en/public_papers) 的定点日期/主题补检；[AI Infra 历史页](https://seed.bytedance.com/en/blog_list/ai-infra) 到 02-12 UltraMem，核官方正文及同机制的早稿。 | 已检查 | UltraMem 当日博客未提供不同方法/新实验证据，不重计旧家族；原榜单列独立论文。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 与 PaddlePaddle/ERNIE 发布的当窗站点查询，止于日期及技术主题交集。 | 受阻 | 目前导航优先新模型，未取得此日完整历史技术目录；无被识别但未取回的具体原文。 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo) 的 [GitHub 仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 创建于 2025-04-26；该 MiMo 研究源晚于目标日期。 | 不适用 | 不是将网络失败当不适用。 |
| SRC-MINIMAX | [MiniMax Research](https://www.minimax.io/blog) 与官方 News 的 02-12 定点查询和产品日期对读，核 [01-15 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)、[02-28 Image-01](https://www.minimax.io/news/image-01)；只查技术主题。 | 受阻 | 可见导览与按日索引不等完整发布目录；未见可回查的目标日技术材料。 |
| SRC-ARXIV | [官方当日原榜](https://web.archive.org/web/20250212190721id_/https://arxiv.org/list/cs/new) 三段显示 526 New / 65 Cross / 359 Replacement。按 12 分类主题交集做有界检索及新命名补检，仅对具体修订信号定点版本对读。[检索与停止点](../_sources/daily-20250213/SOURCES.md#arxiv-查询及停止点) | 已检查 | 原榜规模非候选数；不宣称全学科召回。按需源只跟随具体验证：已公开材料的作者/工件证据，不扩扫会议或每周源。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Model Spec，2025-02-12 精确修订](https://model-spec.openai.com/2025-02-12) | 2025-02-12 | 把可应用指令、无指令权限来源与授权委派写成显式合同；重要修订，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。 |
| [Competitive Programming with Large Reasoning Models](https://arxiv.org/html/2502.06807v1) | 2025-02-12 | 同一比赛提交上限对读手工选样系统与通用推理 checkpoint；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：受限模型与比赛协议，不能隔离训练和计算因素。 |
| [Klotski](https://arxiv.org/html/2502.06888v1) | 2025-02-12 | 专家选取已给定时，多批共用权重并用专家执行顺序隐藏 I/O；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：指定 offload 执行计划的受限比较，不能移作 GPU 常驻的调度规则。 |
| [SyncMind](https://arxiv.org/html/2502.06994v1) | 2025-02-12 | 用可执行验收区分旧视图恢复、主动求助和额外预算；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) 的版本绑定与恢复验收。 |
| [Online Scheduling for LLM Inference with KV Cache Constraints](https://arxiv.org/html/2502.07115v1) | 2025-02-12 | 给出准确已到达长度下的 memory-aware 准入以及确定性在线最坏情形边界；3 + 2 + 2 = 7。 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#当前能放下不等于未来可完成)。 |
| [Rethinking Fine-Tuning when Scaling Test-Time Compute](https://arxiv.org/html/2502.07154v1) | 2025-02-12 | CE 的单样本目标可与大预算独立抽样覆盖反向，直接以指定采样预算改目标；3 + 2 + 2 = 7。 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#sft-的平均-loss-不保证生成分布的-diversity)。 |
| [LASP-2](https://arxiv.org/html/2502.07563v1) | 2025-02-12 | 因果线性 Attention 可并行收分片摘要、按序组装，再与 softmax 层区分交换对象；2 + 2 + 2 = 6。 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)。 |
| [Scaling Pre-training to One Hundred Billion Data for Vision Language Models](https://arxiv.org/html/2502.07617v1) | 2025-02-12 | 区分 VLM 常用榜单的饱和与难覆盖分组的增益，并同量比较质量筛选取舍；3 + 2 + 2 = 7。 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 质量过滤](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)。 |
| [Next Block Prediction](https://arxiv.org/html/2502.07737v1) | 2025-02-12 | 视频 AR 的已知块可双向计算，一步预测下一空间块；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆)。 |
| [HALO](https://arxiv.org/html/2502.06812v1) | 2025-02-12 | 视频全局偏好外加入 patch 反馈且观察何时缓解局部失真；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：局部与全局标量如何配合有一个配置的证据。 |
| [Policy-Guided Tree Search](https://arxiv.org/html/2502.06813v1) | 2025-02-12 | 学习扩展、分支、回退和停止，改变固定树预算下的搜索动作；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：固定猜测器和任务的一例，不覆盖普遍验证。 |
| [Diffusion Instruction Tuning](https://arxiv.org/html/2502.06814v1) | 2025-02-12 | 用生成模型的文字到区域注意力监督 VLM 的对齐，不改视觉编码器合同；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：跨范式辅助监督的局部验证。 |
| [LoCA](https://arxiv.org/html/2502.06820v1) | 2025-02-12 | 除频域系数外学习可用位置，以另一种适配子空间替代固定低秩；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：有限任务中的 PEFT 实现替代。 |
| [Entropy Adaptive Decoding](https://arxiv.org/html/2502.06833v1) | 2025-02-12 | 临界步才委托更大模型，以接受分布变化换容量；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：数学任务下的近似路由方案。 |
| [InvarExplore](https://arxiv.org/html/2502.06844v1) | 2025-02-12 | 利用保持浮点函数的离散排列和连续对称变换改善低比特误差；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：特定 2-bit 量化与校准设置。 |
| [Self-Supervised Prompt Optimization](https://arxiv.org/html/2502.06855v1) | 2025-02-12 | 用同题输出两两比较替代优化阶段的外部参考，保持终测与优化信号分离；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：评价器承担筛选，但不能替代真值。 |
| [KG²RAG](https://arxiv.org/html/2502.06864v1) | 2025-02-12 | 语义 seed 后跟随事实边扩大集合，并把块按图结构组织成段落；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：单类多跳语料上的检索与组织对照。 |
| [Mix Data or Merge Models?](https://arxiv.org/html/2502.06876v1) | 2025-02-12 | 在多目标对齐下比较数据混合、参数合并以及参数冲突处理；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：具体偏好套件和初始化条件下的比较。 |
| [Learning Conformal Abstention Policies](https://arxiv.org/html/2502.06884v1) | 2025-02-12 | 将单输出、集合与弃答分开，对比通过阈值调整的实用取舍；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：MCQA 的校准协议与实证，不采通用安全保证。 |
| [MARIA masked infilling](https://arxiv.org/html/2502.06901v1) | 2025-02-12 | 冻结双向可见性分支加因果 KV 生成分支，以窄融合头完成空缺填充；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：特定 masking workload 的双干线路径。 |
| [Emergence of Episodic Memory in Transformers](https://arxiv.org/html/2502.06902v1) | 2025-02-12 | 用训练过程中位置与 attention 消融区分短距序列效应和泛记忆主张；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：小模型中的表征证据，不写入 Agent 记忆。 |
| [Quantum-Inspired Adapters](https://arxiv.org/html/2502.06916v1) | 2025-02-12 | 保持正交的组合结构以训练参数预算换取非低秩表示自由度；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：小适配器在窄任务的证据。 |
| [Do Attention Heads Compete or Cooperate during Counting?](https://arxiv.org/html/2502.06923v1) | 2025-02-12 | 从单头语义可分性到多头联合的句法输出，区分探针读得出与模型用得上；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：受控计数模型的机制证据。 |
| [From Image to Video: Diffusion Representations](https://arxiv.org/html/2502.07001v1) | 2025-02-12 | 相同 WALT 架构的图像/视频目标对照，把时空特征收益与语义任务分开；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：可读特征的训练目标对照。 |
| [Does Training on Synthetic Data Make Models Less Robust?](https://arxiv.org/html/2502.07164v1) | 2025-02-12 | 给容易夸大的合成数据盲点放大主张补一个受控负证；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：说明结论只限一个盲点和训练设置。 |
| [Bag of Tricks for Inference-time Computation](https://arxiv.org/html/2502.07191v1) | 2025-02-12 | 把 proposer 随机性与 verifier 选择放进同一对照，不只报 Best-of-N 名次；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：多任务多模型的解码配置证据。 |
| [Monte Carlo Tree Diffusion](https://arxiv.org/html/2502.07202v1) | 2025-02-12 | 将部分去噪轨迹变成可分叉、评估和继续的搜索状态；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：有可用规划评价器的仿真分支。 |
| [Graph RAG-Tool Fusion](https://arxiv.org/html/2502.07223v1) | 2025-02-12 | 从语义 seed 递归补依赖，区别发现工具与能满足参数/运行前提；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：工具图已知且完整时的召回结果。 |
| [CodeI/O](https://arxiv.org/html/2502.07316v1) | 2025-02-12 | 将可执行 I/O 行为转成语言推理监督，拆开执行核验与解释真值；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：数据转换和核验的有限分支。 |
| [Mask-Enhanced Autoregressive Prediction](https://arxiv.org/html/2502.07490v1) | 2025-02-12 | 训练时腐化部分可读输入而保留 decoder-only 因果目标；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：长上下文训练边界的受控比较。 |
| [Recursive Inference Scaling](https://arxiv.org/html/2502.07503v1) | 2025-02-12 | 把重用预算放到前段层再接后段，区别反复全模型执行；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：参数/计算控制的早期对照。 |
| [Training Deep Learning Models with Norm-Constrained LMOs](https://arxiv.org/html/2502.07529v1) | 2025-02-12 | 通过不同 norm-ball 给各层选择方向，把约束和无约束更新放进同一框架；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：受词表/层类型与模型族约束的优化器对照。 |
| [Attention Learning is Needed to Efficiently Learn Parity Function](https://arxiv.org/html/2502.07553v1) | 2025-02-12 | 为可学位置选择给出与固定注意力的受限可学习性反例；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：k-parity 特化理论，不扩展到真实语言规模。 |
| [CENT: CXL-Enabled GPU-Free LLM Inference](https://arxiv.org/html/2502.07578v1) | 2025-02-12 | 用 near-bank 算力与 CXL 互联承接内存主导的 decode，分开容量和执行；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：硬件原型设计、模型化证据。 |
| [DMWM](https://arxiv.org/html/2502.07591v1) | 2025-02-12 | 把动态状态推进和逻辑一致性约束分成两路，测试想象误差的条件；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：DMControl 受限想象证据。 |
| [DPO-Shift](https://arxiv.org/html/2502.07599v1) | 2025-02-12 | 重分配 chosen/rejected 梯度，明确保绝对概率与扩大 margin 的冲突；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md)。 |
| [MAGELLAN](https://arxiv.org/html/2502.07709v1) | 2025-02-12 | 让 Agent 先估计目标学习进展，再把在线交互预算分给值得练习的目标；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：有清楚任务空间的在线课程选择。 |
| [Structured Fisher Approximation with a Low-Rank Extension](https://arxiv.org/html/2502.07752v1) | 2025-02-12 | 给按行列和低秩优化器一个 Fisher 结构预算解释，区别状态省与收敛代价；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：作者 LLaMA 小规模对照。 |
| [Machine Learning Fleet Efficiency](https://arxiv.org/html/2502.06982v1) | 2025-02-12 | 将同步训练的产出损失拆为完整获配、已持久化进展和程序理想时间三个可对责层；2 + 3 + 2 = 7。 | 深入完成 | 整合：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#利用率与有效利用率)。 |
| [DSV: Exploiting Dynamic Sparsity to Accelerate Video DiT Training](https://arxiv.org/html/2502.07590v1) | 2025-02-12 | 以预测的关键 K/V 进入 sparse 训练，并对 head 与 sequence 通信布局重选；2 + 2 + 2 = 6。 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)。 |
| [Lightweight Dataset Pruning](https://arxiv.org/html/2502.06905v1) | 2025-02-12 | 用早期难度/不确定性代理替代为筛样训练完整模型；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：图像分类数据与特定选择成本对照。 |
| [BenchMAX](https://arxiv.org/html/2502.07346v1) | 2025-02-12 | 多语言同题能把生成式任务差距与仅凭判别榜的推断做分离；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：跨语言同题与翻译表型的有限评价。 |
| [Preconditioner Diagonalization](https://arxiv.org/html/2502.07488v1) | 2025-02-12 | 旋转梯度基底后复用对角自适应统计，而不是只在原坐标进一步压缩；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：小模型与分解开销受限对照。 |
| [LUNAR](https://arxiv.org/html/2502.07218v1) | 2025-02-12 | 区分抑制生成并保持正常回答与不可逆物理删除；2 + 2 + 2 = 6。 | 深入完成 | 仅报告：防御性评价，不采绝对删除或操作性测试。 |
| [SeerAttention：v3 评价扩展](https://arxiv.org/html/2410.13276v3) | 2025-02-12 | 新增带多对照的长上下文结果，改变从静态 sparsity 推端到端成本的判断；重要修订，不重复评分。 | 深入完成 | 仅报告：既有机制的具名评估扩展。 |
| [Unstable Unlearning：v2 安全证据扩展](https://arxiv.org/html/2410.08074v2) | 2025-02-12 | 把后续正常更新后的抑制回归从单一配置扩到多方法、多任务；重要修订，不重复评分。 | 深入完成 | 仅报告：安全约束只采合成模型状态复验。 |
| [Auditing Prompt Caching（仅防御性证据）](https://arxiv.org/abs/2502.07776v1) | 2025-02-12 | 实证可观察的 cache 差异让跨主体复用不能只靠性能目标；2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。 |

## 4. 证据与知识整合

### [OpenAI Model Spec，2025-02-12 精确修订](https://model-spec.openai.com/2025-02-12)

[2024-05-08 初稿](https://cdn.openai.com/spec/model-spec-2024-05-08.html#follow-the-chain-of-command) 已有高权限优先及不要跟随不可信来源的原则；本日精确版本 “Follow all applicable instructions” 与 “Ignore untrusted data by default” 把来源归到权限级别，外部引用、工具输出、多模态数据默认只有数据资格，同级后指令可以覆盖前指令，授权委派需来自已适用的上级指令。这是把旧判断变成更明确的行为合同，既不是发明层级，也不是授予外部数据执行权。[发布文](https://openai.com/index/sharing-the-latest-model-spec/) 的初步 adherence 观察不是各环境的隔离证明，规范也明确不等于所有生产模型都符合。Ch72 区分上游角色真实性与模型指令遵循，并把实际工具动作交给独立授权，不需再写一份厂商规则。

### [Competitive Programming with Large Reasoning Models](https://arxiv.org/html/2502.06807v1)

精确 v1 §3.4、§4.2/Fig. 7：o1-ioi 在 2024 IOI 的现场设置下，从每题 10,000 个样本用公共测试、模型生成测试和学得分数筛 50 次提交，得 213／600，作者的随机取 50 反事实约 156；放宽为 10,000 提交才到 362.14，不能当同比赛条件结果。后来的 o3 checkpoint 是同 6 题的回测，50 提交限额下 395.64，不需要该手工 pipeline，但模型、训练数据与生成/选样实现不同，训练量和推理硬件/精度不是等算对照。支持同任务上通用路线能够替代具体竞赛启发式的一例，不识别 RL 单一因果，也不代表线上部署速度。

### [Klotski](https://arxiv.org/html/2502.06888v1)

精确 v1 §5–7、§9.1–9.5/Tab. 3：跨请求小批让一份专家权重在搬回后复用，Attention 时先搬门控和热专家，等路由实际确定后再安排其余专家，把热专家的执行窗用于冷专家传输。批组变大也会占更多 KV、激活更多专家，算出的批组设置在一个大的模型格仍会 OOM。作者的两类 offload 平台、Mixtral-8×7B / 8×22B、BF16 主设置、WikiText-103 512 入 / 32 出、batch 4–64 的离线 prefill+decode 结果和较大吞吐倍数绑定基线；无线上到达、租户公平或质量等价验证，量化曲线也不与原精度合并。

### [SyncMind](https://arxiv.org/html/2502.06994v1)

精确 v1 §2–4.1、§4.4、§4.7、Appendix A：基于历史 Python 库变更和可执行 tests 建 out-of-sync 样本，把主动求助、环境动作和提交解答分开。作者用 OpenHands 的 7 个 LLM，30 轮标准设置和 50 轮边界；额外轮次在两个 Llama-3.1 规模上并非同向，帮助可用时也不代表 agent 会主动调用。已知实情的模拟协作者不是现实人类、oracle 一次性提示不是共同工作能力。Ch81 已让恢复态、workspace revision、patch 和结果回执绑定，状态变化后需再验且不能只凭对话续写；本评价是该约束的有限实证。

### [Online Scheduling for LLM Inference with KV Cache Constraints](https://arxiv.org/html/2502.07115v1)

精确 v1 §3、Eq. 1、§6 Theorem 6.2、§8.1：单 worker、等长输入块/离散单位步下，调度器在到达时理想地知道输出长度；尚不知道的是后续到达。当下内存检查不充分，因为运行中 KV 继续增长；先预测活跃集合的生命周期可避免一部分未来死路。作者对比事后最优，给出对抗到达下确定性平均完成时延没有独立于 KV 容量的常数竞争比。现有 Ch56 把“未知”的归属修正到未来到达，真实输出预测留 reserve、实际页对账和处置退路。后续 [v3 撤回](https://arxiv.org/abs/2502.07115v3) 明点名定理 5.3 需要补 lemma，本窗不采用该定理、v1 随机化扩展或 §8.1 预测误差下的简化建议。未撤回 [v5](https://arxiv.org/html/2502.07115v5#S4) 保留确定性最坏界的定性结论，以请求数标界、假设不同；仅作核验，不作为本窗新证据混入模型。§7 是根据推理轨迹设定的仿真，不是 SLA 生产实测。

### [Rethinking Fine-Tuning when Scaling Test-Time Compute](https://arxiv.org/html/2502.07154v1)

精确 v1 §4.1/Tab. 1、§5.1–5.4/Figs. 2–3：对独立抽样下已知正确 completion 的命中概率取负 log，\(N=1\) 是 CE；\(N>1\) 时给常被采到的样本衰减权重。Llama-3-8B-base 直接回答 MATH 的 12k/500 划分中，CE 继续训练时 pass@1 提高而高 \(N\) 下降；等 4 epoch 比较在大 \(N\) 有 DCO 收益，训练 \(N\) 过大在小 \(N\) 并非最佳。CoT 下同一答案可来自多轨迹，§5.4 仅以 Monte Carlo 估计答案边际，Lean 的逐步变体单列。增加生成/核验费用不可忽略；没有 oracle 时 pass@N 只是覆盖潜力，不证明部署选择率、实际并发成本或任意任务的校准。Ch29 已补预算与目标对齐，对照 Ch20 保留覆盖和选择的差别。

### [LASP-2](https://arxiv.org/html/2502.07563v1)

精确 v1 §3.2–3.5、Fig. 2、Appendix A.1：因果线性层传的是各段 \(K^\top V\)，本 rank 只组合早于自己的状态；前向一次 AllGather，后向另一次收状态梯度并累积后缀。收集量随 rank 数和 head/state 维度，不能只看序列长度独立便承诺省显存；混合里的 softmax 层仍须传实际 K/V。§4.2/Fig. 3 的 2048K、64 A100、纯 Linear-Llama3-1B、batch 1 中相对 LASP-1 +15.2%、相对 Ring Attention +36.6%；不是混合模型或全拓扑保证，§4.4 另用 8 A100/16K 衡量收敛，不拼成同一实验。Ch36 原有一条按 state tile 逐站传播的分支，新段说明什么时候可以并行收集全部分片摘要，普通 softmax 则用另一份交换对象。

### [Scaling Pre-training to One Hundred Billion Data for Vision Language Models](https://arxiv.org/html/2502.07617v1)

精确 v1 §3、§4.1–4.3/Tabs. 2–3、§5.1/Fig. 4、App. D：Contrastive SigLIP 架构里，10B→100B unique pair 的 Western-centric 指标改善很小，Dollar Street 10-shot 在 ViT-L/H 为 +5.8/+5.4 个百分点。不要和另一组过滤试验混为同一因果：后者固定 5B、英语、ViT-L，比较 CLIP 筛、分类器筛、原始等量抽样，CLIP 在部分常用任务领先但文化切片有反侧。该实验不证明所有过滤、所有语言或生成模型均同向，也不以代理量表签署包容性结论。Ch27 已有过滤重写支持集、按目标人群验 retention 和覆盖以及剔除支持不能重权重补回的论点；这是具名例证，不另扩章节。

### [Next Block Prediction](https://arxiv.org/html/2502.07737v1)

精确 v1 §3.1–3.3、§4.2/Tab. 1、§4.5/Fig. 7、Tab. 3：现块双向、块间按因果，每位置读完现块后一次预测下一块对应位置；无下一块随机变量的联合重估，不是用旧 AR checkpoint 保分布。作者单 A100、同 700M 和视频 tokenizer、K600 5 帧条件＋12 帧预测、128²、768 tokens 的逐行方案 48 vs 768 次串行步骤，在这一格生成时 1.35s vs 15.04s；更大整 clip 块更快但 FVD 回退，跨时间形状也有反侧。精度和线上并发/SLO 未作依据，不把生成正文的局部墙钟当含排队的服务保证。Ch24 区分已知块与待提交块，保逐 token 或小块回退。

### [HALO](https://arxiv.org/html/2502.06812v1)

精确 v1：§3.2–3.3 将 GPT-4o 的 patch 标注蒸馏到局部奖励，再通过 Gran-DPO 同视频级奖励合用，不仅是以整段均分挑样。§4–5/Tabs. 1–3 对照基础视频生成模型、VBench/VideoScore 及 patch 人类标注，消融能支持局部支路的作用；局部与全局分数来源相关，局部一致不代表视频时间一致，也不保证自动评分完全符合人评。要付教师标注、奖励模型和偏好训练费用。

### [Policy-Guided Tree Search](https://arxiv.org/html/2502.06813v1)

精确 v1：§2/Fig. 1 把扩展、分支、退回以前节点等动作交给策略，而非让候选模型在单一路径上不断续写。§4/Tabs. 1–3 分开 8B/70B Llama-3.1 与 CoT、self-consistency、其他树策略；不同任务使用不同 shot 数，生成 token 只是成本代理，不含训练策略、验证和串行回退的墙钟，不能据此证明全费用降低。

### [Diffusion Instruction Tuning](https://arxiv.org/html/2502.06814v1)

精确 v1：§3–4/Figs. 4–6 先以对齐器变换 Stable Diffusion v1.4 的文字–视觉图，再让 VLM 在 SFT 中匹配，非直接替换视觉表示。§7–8 对 OpenFlamingo、MiniCPM-v2.5 和 Llama-3.2-11B-Vision 的多套任务、固定样本和不同对齐策略有比较；通用边界由 13 万样本级训练、有限教师分辨率与 exact-match/不同评审口径限定，注意力对齐也不是因果定位证明。

### [LoCA](https://arxiv.org/html/2502.06820v1)

精确 v1：§3–4 用 iDCT 表达增量，在连续系数和离散位置之间交替估计更新；理论表述绑定近似与结构假设。§5/Tabs. 1–5 覆盖 RoBERTa/GLUE、GPT-2/E2E、LLaMA 指令与 ViT；位置优化对比固定位置能检验额外自由度，但少参数不等于低峰值显存，搜索/重构和基准评审成本仍在。

### [Entropy Adaptive Decoding](https://arxiv.org/html/2502.06833v1)

精确 v1：§3–4/Fig. 1, Tab. 1 用滚动 logits 熵切换模型，不存在 speculative decoding 的分布验证；MATH 的 3B／11B 与 0.5B／14B 等匹配各有质量–使用比例曲线。所谓成本按每步参与参数的平均量估计，不含切换两套权重、prefix/KV 重建、排队和真实吞吐；熵亦非正确性概率。

### [InvarExplore](https://arxiv.org/html/2502.06844v1)

精确 v1：§3.2–4.2/Tabs. 1–4 用 activation 校准引导离散 permutation，并与 scaling 和 rotation 合并。OPT 1.3B–13B 的 WikiText-2/C4 PPL 及六个推理任务给出对强基线的增量，旋钮受低比特位宽、分组、校准长度和额外优化内存约束。浮点等价不保证低比特等价或 kernel 端到端提速；没有据此宣称任何实际部署吞吐。

### [Self-Supervised Prompt Optimization](https://arxiv.org/html/2502.06855v1)

精确 v1：§3.1–3.2/Fig. 4 将执行模型、pairwise 评价器和改写 prompt 模型分开；优化集不需要答案，不等于最终不需测真值。§4/Tabs. 1–4 用 GPT-4o-mini 执行、不同优化器和评价器、五个测试集、三次平均。一例 sample 数和分数并不单调；相对 API 费用只对应当时模型/流程，依赖 judge 的排序质量和泛化。

### [KG²RAG](https://arxiv.org/html/2502.06864v1)

精确 v1：§2/Fig. 2 先离线抽三元组与 chunk 连接，再在线语义检索、图扩展和上下文重组；§3/Tabs. 1–4 的 HotpotQA 和 Shuffle-HotpotQA 分开检索与答题指标，图扩展消融不是任意图都可靠。依赖抽取质量、图的版本和额外图索引/整理费，不证明无幻觉或取代传统 RAG。

### [Mix Data or Merge Models?](https://arxiv.org/html/2502.06876v1)

精确 v1：§3–5/Fig. 1, Tabs. 3–7 比较 Llama3、Mistral 在静态和顺序 DPO 下的混合与合并，先验已有对齐基座；TSVM 的后续分支对参数异常值加权并调整秩。帮助、诚实和无害评测切片可不一致，经验排名依赖数据、选分和可合并起点；也不是所有合并都节省专门模型训练或保证部署安全。

### [Learning Conformal Abstention Policies](https://arxiv.org/html/2502.06884v1)

精确 v1：§III–IV 将两个策略阈值用于单标签、集合与拒绝，多个 LLM/VLM 多选题对照 LAC/APS；覆盖、候选集合大小、准确以及拒答是不同分母。App. A 证明的是标准单阈、独立同分布的保障，不能转成任意逐例阈值、分布漂移或开放生成必安全；政策学习和收集校准样本也计费。

### [MARIA masked infilling](https://arxiv.org/html/2502.06901v1)

精确 v1：§3/Fig. 1 把冻结 MLM 的 masked context hidden 和 AR 的已揭开 prefix hidden 对齐，训一个读出模型；保留因果分支 KV 不是双模型都免费。§4/Tab. 2、Figs. 3–4 的 PPL、50% masking 生成吞吐与 GPT-4o-mini 评审 ELO 要分开；1B 最快，7B 在某些长度与 DiffuLlama 7B 近似，并非所有模型及开销都胜过迭代去噪。

### [Emergence of Episodic Memory in Transformers](https://arxiv.org/html/2502.06902v1)

精确 v1：§2–4/Tabs. 1–6 在 GPT-2 small/medium、WikiText-103/FineWeb 比较位置设置与训练节点，再消融 induction heads，受测序列回忆偏向被清除。相近 PPL 不代表注意力时序结构一致；滞后效应主要为很短的 2–4 个 lag，且实验并非真人任务。没有证据支持长时记忆、普遍作用头或大型指令系统类比。

### [Quantum-Inspired Adapters](https://arxiv.org/html/2502.06916v1)

精确 v1：§3–5/Tabs. 1–4 的 Hamming-weight 保持分块与 composition 改变 PEFT 假设空间，正交与不同组合各做消融。GLUE 的 DeBERTaV3-base 和 VTAB 的 DINOv2-large 与 LoRA/OFT 比较的是参数数和质量；不测真正量子实现、LLM 长生成、线上吞吐或端到端显存。

### [Do Attention Heads Compete or Cooperate during Counting?](https://arxiv.org/html/2502.06923v1)

精确 v1：§5–6/Figs. 2–4 在单层、16 头、合成 Count01 上分别看线性读出、原模型头组合与十 seed 的稳定性。许多单头已有可读信息，但按实际输出路径单独用仍接近机会水平，联合聚合才解决表面输出要求。结论不跨到大规模语言模型、任意计算任务或可安全删头证书。

### [From Image to Video: Diffusion Representations](https://arxiv.org/html/2502.07001v1)

精确 v1：§3.4、§4.2/Fig. 1 控制 backbone 家族，固定读出协议看 I-WALT 与 V-WALT，跟踪、相机姿态和依赖运动的任务改善比 ImageNet/Places365 更明显。不同训练数据、噪声层和读取预算仍可能影响差距；特征读出不是闭环动作或生成质量认证，不能归纳为视频任务总是更适合。

### [Does Training on Synthetic Data Make Models Less Robust?](https://arxiv.org/html/2502.07164v1)

精确 v1：§2–3/Fig. 1、Limitations/Tab. 1 用 Llama-2-7B-hf＋分类头，把 MultiNLI 常规分量和 HANS 字词重叠盲点分开；多数初始化没有出现预想的普遍放大，20K 起点符合预期且真实数据通常更稳。不能解释成合成数据从不加重偏见，也不能由曲线排除其他训练和污染因素。

### [Bag of Tricks for Inference-time Computation](https://arxiv.org/html/2502.07191v1)

精确 v1：§4.1–4.3/Fig. 1 在多尺寸 Llama/Qwen/Mistral 等八项任务比较六类策略，并消融 temperature、prompt 与 reward/self-evaluation；不同传播模型和任务的最好设置不相同。调参和生成/评分计全费；GPU 小时是作者实验总账，不是某个线上方法的推理延迟预算。冻结的是原榜 v1，未用后来同家族排版。

### [Monte Carlo Tree Diffusion](https://arxiv.org/html/2502.07202v1)

精确 v1：§3/Fig. 2 让部分去噪作为树节点、指导强度作为动作，并用跳步模拟评价候选；§5/Tabs. 1–3 在 OGBench 的 maze/multi-cube/视觉部分观测中比较多种计算预算下的成功率。收益需要可比较的价值、合成环境和可重放轨迹；额外评估与树状态均计费，不是现实控制安全或实时证明。

### [Graph RAG-Tool Fusion](https://arxiv.org/html/2502.07223v1)

精确 v1：§3/§5、App. C/Tab. 3 对照向量索引、混合与图扩展，ToolLinkOS 为人工构造工具库、ToolSandbox 为另一个基准。补齐图中的间接依赖改善 mAP/recall，但图本身看不到未标依赖、凭证或状态，候选集合也无执行权；多步工具成功率及权限应另验。

### [CodeI/O](https://arxiv.org/html/2502.07316v1)

精确 v1：§2/Fig. 1 将程序与可运行测试转换成预测输入或输出的监督，用重执行/对照测试检查最终预测并指导多轮修订；§3–4/Tabs. 1/3–4 比较同一指令训练线路与 Qwen2.5-Coder 7B 上的格式/阶段消融。测试接受不代表 CoT 忠实、程序普遍正确或未测输入也对；多轮生成、执行及训练费用均有。

### [Mask-Enhanced Autoregressive Prediction](https://arxiv.org/html/2502.07490v1)

精确 v1：§3/Fig. 2 随机遮挡部分输入，仍使用 next-token 目标，不额外提供双向读取；SFT 还复制部分样本，必须区别和等 token 预训练的成本。§4–6/Tabs. 1–7 的 NTP 对照在长上下文 needle/多文档上有局部收益，普通任务和掩码比例不单调；注意力更集中是解释假说，不能保证真实事实与任意长上下文。

### [Recursive Inference Scaling](https://arxiv.org/html/2502.07503v1)

精确 v1：§2–4/Figs. 2,4–6 先在同架构宽度、约 600M/1B 和训练 compute 量尺下对读前段重复、全网重复与标准基线，随机化训练允许推理时少重复但与高预算效果有折衷。§5 视觉同算力格中高分辨率 baseline 可反超，权重共享不保证计算、缓存和时延不增；不把拟合指数外推为所有 LLM 规模律。

### [Training Deep Learning Models with Norm-Constrained LMOs](https://arxiv.org/html/2502.07529v1)

精确 v1：§3/Tabs. 1–4 的线性极小 oracle 使本步方向受所选矩阵范数控制；有约束和无约束更新不同，不只把 Adam 学习率换个名字。§5–6/Fig. 1, Tab. 5 在 NanoGPT 几个宽度和单个 3B 配方对比学习率迁移与损失，不能把步数或低状态记账外推到任意规模、分片和墙钟。

### [Attention Learning is Needed to Efficiently Learn Parity Function](https://arxiv.org/html/2502.07553v1)

精确 v1：§2–4/Fig. 1 的输入是二进制向量及有结构的 k-parity，特定难度、假设和可用参数计数下学习的 attention 可有更好的参数量级，固定头无法直接继承。不能把表达复杂度和通用训练速度混同；附录的小实验不支撑真实语言任务对任意 FFN 的上界。

### [CENT: CXL-Enabled GPU-Free LLM Inference](https://arxiv.org/html/2502.07578v1)

精确 v1：§4–7/Tab. 4 把 Llama2 7B/13B/70B 的激活与权重/KV 在 near-bank 与 CXL 节点分布，用 vLLM A100 80GB/NVLink 对比评估；512 输入 3584 输出的饱和 batch 与模拟 CENT 不是对称实机测量。已有内存映射、设备数、拓扑、精度和模型长度不可跨格口推；数字不外推为可采购 TCO 或预测线上尾延迟。

### [DMWM](https://arxiv.org/html/2502.07591v1)

精确 v1：§2 图 1–2、§3/Tab. 2, Figs. 4–6 让 RSSM 表示转移、逻辑网络给状态/动作历史一致性监督，通过仿真 DMC 对照不同 horizon 和环境交互预算；逻辑一致性及作者 reward 不是现实因果或安全包络，规则可用性、误差反馈与额外推演成本制约适用。

### [DPO-Shift](https://arxiv.org/html/2502.07599v1)

精确 v1：§2–4/Theorem 2.1/Figs. 2–4 在原 DPO 上调整 rejected 项，比较一步扰动下 chosen 对数似然与平滑 margin 的权衡，并在 UltraFeedback/Capybara、Llama3-8B/Qwen2-7B 复核；不同规模最佳设置不同，GPT-4o 评判的 MT-Bench 不是偏好真实度。Ch34 已把「保 chosen 的绝对拟合」与「扩大相对约束」和重分配两侧梯度分开，且要求保每侧指标。

### [MAGELLAN](https://arxiv.org/html/2502.07709v1)

精确 v1：§3/Fig. 1 预测任务成功率的前后差，依语义泛化补较少采样的目标；§4/Figs. 3–6 对比专家标桶或显式在线估计，Little-Zoo 在训练任务曲线有多 seed，新目标整体替换的复训只有一条初始 seed 的代表点。不能凭更快信号推真实世界策略，额外能力模型及评估也计费。

### [Structured Fisher Approximation with a Low-Rank Extension](https://arxiv.org/html/2502.07752v1)

精确 v1：§3–5/Tabs. 1–3 将小尺寸因子分开近似 Fisher 结构，RACS 以行列缩放，Alice 另留低秩子空间；§7 的 C4 LLaMA 至 1B 与 Adam 等比较，是否末层用 Adam 改变 PPL 和状态分母。到目标损失的步数、优化器状态估计和实际完整墙钟不是同一指标，不给大模型免费替换处方。

### [Machine Learning Fleet Efficiency](https://arxiv.org/html/2502.06982v1)

精确 v1 §4.3/Figs. 8/11、§5：同步任务的所有 chip 需同时到位，不能用任一芯片繁忙替代；分母是池的 chip-time。运行层把保存在 checkpoint 的推进与启动、输入和故障重算拆开：丢失的未提交步不算这层进展。程序层以未优化 HLO 的数学 FLOPs 和给定设备峰值组成 ideal time 对同段实际时间，不是实测 FLOPs、质量或电耗。§5 的 TPU 内部任务分层、异步 checkpoint 和拓扑例证用来定位责任，不是统一受控的跨厂商提升；异质 cohort 份额变化会导致总均值误判。Ch70 已把可以核对的同口径分母写入，未给未公开负载签收益。

### [DSV: Exploiting Dynamic Sparsity to Accelerate Video DiT Training](https://arxiv.org/html/2502.07590v1)

精确 v1 §5、§7.1–7.2、§9/Tab. 2、§10：稠密阶段用低秩读出学相关 K/V 排序，进入稀疏后仍定期校准，不能当无损稀疏选择；按 head 做 all-to-all 有头间慢 rank，按序留本地 Query 则只取关键远端 K/V，但受真实选择范围和临时驻留限制。混合调度平衡二者。§9 的 32/64 H100、BF16 计算/FP32 梯度通信、不同型号与 4K–125K 训练质量，以及系统扩至 130K/260K 是不同测量组；不混速度和 FVD 分母，且附加预测/索引和峰值不能省略。Ch36 记两个交换路径与 dense 回退，和 LASP 的可加摘要不同。

### [Lightweight Dataset Pruning](https://arxiv.org/html/2502.06905v1)

§3.2–3.3、§4/Tabs. 1–3 和 Fig. 4：前若干 epoch 的难度/不确定性与保留采样分开，极端剪枝下 DUAL score 单用会退，Beta 采样只在受测设置缓解。CIFAR-10/100 中 30 epoch 探针不同于完整 200 epoch 方案；同架构、迁移、加噪为分开设定，不外推至 LLM 预训练/语料去偏。净成本含先训练探针、选择与重训。

### [BenchMAX](https://arxiv.org/html/2502.07346v1)

§3.3/Fig. 2 的机器翻译、母语后编辑和模型选择是不同的证据角色。§4/Tab. 6、§5/Tab. 8 将 17 语言下的开放生成、指令规则判分、代码执行及判别任务排行分开；放大模型通常增加均分却不必抹平语言差异。英源样本、译文选择器与各 API 实际上下文上限约束结论，不能当完整本地文化/安全能力。项目 README 同日发布数据，是此家族 artifact，不重复占行。

### [Preconditioner Diagonalization](https://arxiv.org/html/2502.07488v1)

§3.1–3.2 使用周期分解、旋转后的对角近似，再映回权重更新；中间步只有近似成立。§5/Tabs. 1–2 的 ImageNet ResNet/ViT 与 60–350M LLaMA/C4 不应合计，收敛曲线或更少步非完整训练墙钟。重新分解、保存基底和二阶状态都计费；未证明适合任意跨卡布局。

### [LUNAR](https://arxiv.org/html/2502.07218v1)

§3、§5、限制讨论把干预和 retain/forget 评价分开。表示改变可促使模型在指定人口承认不知道，PISTOL 的复合 deviation score 混合留存与遗忘项，不能由一个比例宣布内部知识消失、合规删除或未来修改后仍稳健。只采设计验收边界，未采用附录测试操作，不给保留集合外的隐私保证。

### [SeerAttention：v3 评价扩展](https://arxiv.org/html/2410.13276v3)

原榜 Replacement 758 的 v3 说明指向新增结果，现排版在 §4.1–4.2；前一 v2 §5 已有 gate、LongBench 路线及内核指标。v3 加 DuoAttention 对照和 RULER 端到端长上下文配置（Table 1、§4.2）；长上下文下准确和速度需同设置读，streaming heads 比例不等真实 sparsity，A100 的部分比较有 OOM、短上下文 gain 也不恒定。限定为 prefill 的新增评价，不是新架构或 decode 保证。

### [Unstable Unlearning：v2 安全证据扩展](https://arxiv.org/html/2410.08074v2)

原榜 Replacement 748。相对 v1 §3–5 的以 MACE 为主要机制对照，v2 §3/Tabs. 1–2 纳入更多抑制分支与 SD v1.4/v2.1 的更新后分项，§5 增小型解释模型；不同概念与方法的回归程度不一致。只采用部署中更新后须重新验证抑制与非目标质量的防御结论，不采用可操作的绕过、测试配方或保证。

### [Auditing Prompt Caching（仅防御性证据）](https://arxiv.org/abs/2502.07776v1)

精确 v1 摘要与 [§6 防御讨论](https://arxiv.org/html/2502.07776v1#S6)只支持在其有限、指定时点 API 设置下复用边界需要显式隔离及持续验收；所见现象不能向当前版本、所有租户或供应商内部实现外推。Ch72 已以 principal-specific namespace、独立 pool 或关共享来区分租户，且将命中和模型语义身份共同绑定；不复述测试操作、受影响服务标定或识别路径。

## 5. 缺口与下一步

本窗终态保留：智谱、百度文心、MiniMax 的必查历史目录，不以现行导览、相邻发布或搜索无命中作完整覆盖证据。只在取得 2025-02-12 可读取的官方发布目录、归档完整页或能定位到时窗的具名官方原件时，重开对应固定源切片，见[来源记录](../_sources/daily-20250213/SOURCES.md#固定源恢复边界)。辅助索引没有具体疑似材料，并不是论文正文缺口。

本窗终态保留：Google PAR 目录标 02-12，论文提交晚于本榜收录阈值，项目只链接 arXiv 未带独立全文日期。需要本窗日期有据的同核心作者正文或可复核首公开公告才改判，不采正面证据、不进入 Books。若只证窗外正式公开则转交真实归属日，不能提前计入此窗。

用户暂停的整源、关联或不能隔离的材料和精确指定家族保持隔离；只有用户重新授权才重开授权涉及的部分。不用于正面推断、Books 或覆盖声明。

## 6. 复核

复核者：主会话（非本日报作者）；`feb13_author` 为六处 Books 的非写入复核者

结论：通过

独立核对 14 个每日来源的限定查询、停止点和缺口；复算 46 个 arXiv 候选均在原榜对应区段，另核 OpenAI 官方当日的行为规范修订。复核全部 47 项的日期、贡献、证据与处置；对修订、早稿、撤回及安全边界定点核回原件，对领域应用、AI for Science、综述和局部任务按类别抽检，不把原榜 950 行当筛选队列或无遗漏证明。收窄 KV 调度对长度和未来到达的假设；将并行摘要通信、动态稀疏的两种布局、视频块的条件分解和计费分母分别复验。六处 Books 在 Ch24、Ch29、Ch36（两处）、Ch56、Ch70 已写入，非写入者核对了实际段落与邻接。`validate_research.py --report` 只作结构一致性校验，未宣称论文实验复现或线上性能。
