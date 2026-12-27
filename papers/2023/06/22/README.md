# Daily Research — 2023-06-22

**规范：** V3
**窗口：** 2023-06-21 ～ 2023-06-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T12:04:37+08:00

## 1. 结论

本窗验收 59 个唯一家族，49 项评分、10 项不重复评分的实质修订或同家族扩展；其中 41 项标准审阅、18 项深入审阅。Wanda、ZeRO++、DropCompute、SMA、普通 Java 补全五处整合均通过独立写后检查。CLM 与自适应评测已有覆盖，FANNS 等只留报告。同期综合榜 1,299 是已去重的公告身份，不是候选数或覆盖声明；历史目录与暂停来源的限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 条可解析日期，窗内 0；现行 Research 的页码探查只返回相同近月段，当窗旧精确 CDX 为空 | 受阻 | RSS 结果不代同期 Research 目录；需旧日级目录或有日的作者正文 |
| SRC-ANTHROPIC | [旧 News 存档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 实读 06-13 与 06-29 两张相邻卡及结构化日期，后者由官方 Research 正文回证 | 已检查 | 仅覆盖存档可见 News/Research 记录，不是 06-21 实时快照 |
| SRC-GOOGLE-AI | [Research 六月博客](https://research.google/blog/2023/06/)夹窗：1 项 Euphonia/USM 候选、1 项量子物理范围外。DeepMind 的 RoboCat 作者稿已在 06-21 日报处理，#674 不重计 | 受阻 | 博客切片已处理；独立的旧 Publications 日级目录未恢复 |
| SRC-META-AI | [Newsroom API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-20T16:00:00&before=2023-06-21T16:00:00&per_page=100&_fields=link,date_gmt,title)日期窗为空；两条 06-21 FAIR 题录回绑较早正文，现行入口和旧 CDX 未给日级目录 | 受阻 | 需旧 FAIR Research/Publications 档或具名原件 |
| SRC-QWEN | [官方入口](https://qwenlm.github.io/)当窗精确 CDX 为空，[作者仓](https://github.com/QwenLM/Qwen)给 Qwen-7B/Chat 日期 08-03 | 受阻 | 不由晚期模型日期推断其他记录；需 06-21 旧技术档或具名原件 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)当窗精确 CDX 为空，现行 Transparency 表不覆盖所需日 | 受阻 | 需同期日级旧档或作者原文 |
| SRC-MOONSHOT | [官方入口](https://platform.kimi.com/blog)当窗精确 CDX 为空 | 受阻 | 需同期日级旧档或作者原文 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 仅解除暂停后恢复，不作覆盖声称 |
| SRC-ZAI | [官方研究入口](https://www.zhipuai.cn/zh/research)当窗精确 CDX 为空 | 受阻 | 需同期 Research 分页或官方发布 |
| SRC-BYTEDANCE-SEED | [官方论文年筛](https://seed.bytedance.com/en/public_papers)英文接口偏移 0/10 实得 11 条，偏移 11 为空；06-13/08-28 夹窗；旧响应实返同 11 ID 但报 12 | 受阻 | 第 12 项身份、日期未恢复，不能以当前 API 推断其窗外 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)同窗精确 CDX TLS 失败 | 受阻 | 需同期技术档或有日的具名作者原文 |
| SRC-XIAOMI-MIMO | [公司披露 §1](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记首个开放推理 MiMo 属 2025-04 | 不适用 | 仅判注册 MiMo 产品线，不推断小米全部 AI 研究 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)当窗 CDX TLS 失败；发行人只把 Talkie 海外 App 定到 2023-06 | 受阻 | 需同期技术档或具体作者原稿，产品月份不定日 |
| SRC-ARXIV | 两份[同期综合公告](../_sources/daily-20230622/SOURCES.md#同期-arxiv-公告)同序（682 New / 131 Cross / 486 Replace）；完成注册 12 类主题投影、同义标题补检、具名 Cross 首公开与 Replace 差额判断 | 已检查 | 12 个独立分类精确回放索引返回空，不等于没有分类事件；覆盖仅限同期综合榜的注册主题与具名补检，不是 1,299 条逐篇读完 |
| 表外：[DeepSpeed ZeRO++ 发布](https://www.deepspeed.ai/2023/06/21/zeropp.html) | 作者产品页标 06-21；与 New #98 同家族的发布事件定点交叉核验 | 已检查 | 仅此次具名发布，未扫描每周 release 列表；未独立验证当前运行配置 |

[机构实际请求与恢复条件](../_sources/daily-20230622/SOURCES.md#续跑来源核对)。不扫描每周来源；精读确版论文或去重所需会议正文不等于扫描会议历年列表。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Data Selection for Fine-tuning Large Language Models Using Transferred Shapley Values v1](https://arxiv.org/html/2306.10165v1#S3) | 2023-06-21 | 用目标编码器表示下的廉价分类器及子集多链估值提出微调子集；比较换表示、等量随机及全数据。2 + 2 + 2 = 6 | 标准完成 | 仅报告：值随模型与目标变，不作通用数据质量或开放生成收益 |
| [Efficiently Measuring the Cognitive Ability of LLMs: An Adaptive Testing Perspective v1](https://arxiv.org/html/2306.10512v1#S3) | 2023-06-21 | 将人类答题日志拟出的题目尺度用于模型顺序测试，模拟对照分开题数和同尺度估计误差。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 自适应评测作为实验](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#adaptive-evaluation-也必须被当作实验过程)，不重写模型能力或通用少题保证 |
| [Masked Diffusion Models are Fast Learners v1](https://arxiv.org/html/2306.11363v1#S3.SS3) | 2023-06-21 | 预训以少量可见图块估计去噪，再换全图目标；分别检验掩蔽带来的成本与分布偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：全程成本陈述与分段数字不一致，不能据此改部署或训练默认 |
| [A Simple and Effective Pruning Approach for Large Language Models v1](https://arxiv.org/html/2306.11695v1#S3) | 2023-06-21 | 按输出行以权重幅度乘校准输入列范数决定删除，不重构保留权重；排序池与评分公式由同表消融分开。2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 稀疏性与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel)，[独立 POST 通过](../_sources/daily-20230622/FIRST_BATCH_REVIEW.md#wanda-实际写后通过) |
| [Revealing the structure of language model capabilities v1](https://arxiv.org/html/2306.10062v1#S3) | 2023-06-21 | HELM 任务成绩的协方差支持多个相关能力因子，反对把综合榜视为一维能力。2 + 1 + 2 = 5 | 标准完成 | 仅报告：29 模型特定任务选择下的探索性因子，拟合与身份都不足以固化分类 |
| [Conformal Language Modeling v1](https://arxiv.org/html/2306.10193v1#S4) | 2023-06-21 | 校准联合的停止、筛除与返回集，分开标签定义、集合覆盖和选择成本。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Structured Set](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#structured-prediction-set-要把多种有效输出留在合同中)与 [Miscoverage](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#miscoverage-要拆成-sampling-failure-与-selection-failure)，不改书 |
| [ZeRO++ v1](https://arxiv.org/html/2306.10209v1#S3) | 2023-06-21 | 分解前向、反向参数通信和梯度归约，分别换取低位传输、额外分层驻留与不同 collective。2 + 3 + 3 = 8 | 深入完成 | 整合：`TRAIN-ZERO` [Ch39 ZeRO++](../../../../books/part-04-training-system/39-zero.md#zero-移动-communication-瓶颈)，主协调写后读回通过 |
| [GLIMMER v1](https://arxiv.org/html/2306.10231v1#S3) | 2023-06-21 | 离线保 passage 表示，复用少数在线交互层做 rerank，后续只编码选中项。2 + 2 + 2 = 6 | 标准完成 | 仅报告：KILT 预算消融，不外推换库、端到端延迟或召回 |
| [DropCompute v1](https://arxiv.org/html/2306.10598v1#S3) | 2023-06-21 | 限时决定参加同步提交的完整微批，Algorithm 1 按名义数归一；按实处理量归一是需同步计数的可选修正。2 + 3 + 3 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Straggler](../../../../books/part-04-training-system/36-distributed-training.md#straggler-与同步放大)，更正后独立读回通过 |
| [Guiding Language Models of Code with Global Context using Monitors v1](https://arxiv.org/html/2306.10763v1#S2) | 2023-06-21 | 干净 Java 工作区的补全前缀触发静态分析，返回当前标识符约束，不等于预填上下文。2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20 约束输出](../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确)，主协调写后读回通过 |
| [Co-design Hardware and Algorithm for Vector Search v1](https://arxiv.org/html/2306.11182v1#S3) | 2023-06-21 | 将召回率要求、向量库参数和 FPGA 资源联合约束，单节点与跨设备尾延迟反转。2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch76 已分责同召回、传输、聚合与尾延迟，特定硬件结果不改变原则 |
| [Sparse Modular Activation for Efficient Sequence Modeling v1](https://arxiv.org/html/2306.11197v1#S3) | 2023-06-21 | 逐 token 用 SSM 表示决定调用注意力，并在被选 token 序列上限制工作记忆，而不是固定原序列分块。2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 Hybrid](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)，主协调写后读回通过 |
| [Eliminating Lipschitz Singularities in Diffusion Models v1](https://arxiv.org/html/2306.11251v1#S4) | 2023-06-21 | 限制低噪区显式时间条件的变化，用相同 NFE 比采样器；不把局部条件共享改称全局稳定性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体调度和数据集决定结果，不采用全局数学保证 |
| [Evaluating the Zero-shot Robustness of Instruction-tuned Language Models v1](https://arxiv.org/html/2306.11270v1#S4) | 2023-06-21 | 以同任务的已见/未见指令重述测试词形敏感性，另对齐软前缀并做消融。2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测模型与任务的重述反例，不替一般指令遵循测试 |
| [Generative Retrieval as Dense Retrieval v1](https://arxiv.org/html/2306.11397v1#S3) | 2023-06-21 | 将特定 DocID 生成的打分还原为内积，并以内容编码替代文档专属可训练 ID。2 + 2 + 2 = 6 | 标准完成 | 仅报告：比较支持独立更新的替代路径，不等同所有生成检索 |
| [HomeRobot v1](https://arxiv.org/html/2306.11565v1#S3) | 2023-06-21 | 将真实和仿真开放词表任务拆为感知、导航、抓取与放置，并对照真值感知和检测感知。2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史诊断对照，不把 20% 或仿真抓取占位外推物理能力 |
| [Diffusion with Forward Models v1](https://arxiv.org/html/2306.11719v1#S2) | 2023-06-21 | 把已知测量算子接入训练去噪，从部分观测学习条件候选，而不是先拿到完整真值或输出唯一逆。2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 Ch24 范式边界不因特定成像算子下的实验而改变 |
| [Retrieving-to-Answer v1](https://arxiv.org/html/2306.11732v1#S3) | 2023-06-21 | 以跨模态检索生成语言侧提示而非另训视频投影，随机文本和外部库比较暴露适用边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：文本是类比线索，并非目标视频真实字幕与时间事实 |
| [USM / Project Euphonia 作者报告](https://research.google/blog/responsible-ai-at-google-research-ai-for-social-good/) | 2023-06-21 | 冻结基础 ASR，用集体语料训练编码器 adapter，分开提示朗读和自发对话的评价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对旧底座的差额不能全归给 adapter，也不保证普遍的说话人覆盖 |
| [Multi-Concept Customization of Text-to-Image Diffusion v2](https://arxiv.org/html/2212.04488v2#A1) | 2023-06-21 | 重要修订 Replace #997：[v1](https://arxiv.org/abs/2212.04488v1)后新增 CustomConcept101 上的组合与单概念对照，改变适用范围而非发明新机制；不重复评分 | 深入完成 | 仅报告：保新增评价分歧，不把 v1 法或 v2 平均优势改作任意概念组合保证 |
| [EM-Network v1](https://arxiv.org/html/2306.10058v1#S2) | 2023-06-21 | 用训练期才可见的目标侧信息蒸馏同一时钟的学生，推理不要求 oracle。2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种 seq2seq 接口的有限证据，不迁移为任意 LLM 的分支训练 |
| [Neural Priming v1](https://arxiv.org/html/2306.10191v1#S3) | 2023-06-21 | 用已见训练语料的索引找局部支持，分离基于类名与读测试数据的再适配。2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖原训练源可索引和测试访问权限 |
| [Typo-Robust Representation Learning for Dense Retrieval v1](https://arxiv.org/html/2306.10348v1#S2) | 2023-06-21 | 字形扰动的近邻一致性还要保留查询与其他查询的判别，不只拉近原拼写。2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成错拼上的编码训练，保留干净查询反侧 |
| [CLARA v1](https://arxiv.org/html/2306.10376v1#S3) | 2023-06-21 | 先检测指令不确定性，再用场景区分「需要澄清」与「不可行」。2 + 2 + 2 = 6 | 标准完成 | 仅报告：场景分类和少量演示不认证安全动作 |
| [Instant Soup v1](https://arxiv.org/html/2306.10460v1#S2) | 2023-06-21 | 短程搜索的多个弱 mask 聚合成候选，替代多轮完整迭代剪枝。2 + 2 + 2 = 6 | 标准完成 | 仅报告：换的是找 mask 的制备预算，不是推理或无需恢复训练 |
| [Hearing Lips in Noise v1](https://arxiv.org/html/2306.10563v1#S3) | 2023-06-21 | 以视觉映到语音表示弥补音频受噪，比较 clean-only 与有噪训练对未见噪声的影响。2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定噪声类型、可见唇形与语音任务的对照 |
| [MIR-GAN v1](https://arxiv.org/html/2306.10567v1#S3) | 2023-06-21 | 帧级学习共享音视频表示，在跨模态融合前控制分布差，不等同某一路代替另一路。2 + 2 + 2 = 6 | 标准完成 | 仅报告：LRS2/3 噪声和同骨架消融，不主张通用不变性 |
| [AdaSelection v1](https://arxiv.org/html/2306.10728v1#S3) | 2023-06-21 | 对已有子抽样器的候选分数做自适应融合，在固定留存比例比较时间/质量。2 + 2 + 1 = 5 | 标准完成 | 仅报告：小规模和超参选择混杂，不给大模型生产节省 |
| [MotionGPT v1](https://arxiv.org/html/2306.10900v1#S3) | 2023-06-21 | 姿势条件与文本指令进入同一条件序列，对固定骨干分开比较不同控制支持。2 + 2 + 2 = 6 | 标准完成 | 仅报告：动作片段生成与物理执行不同；只验文本和姿势 |
| [Multilingual Few-Shot Learning via Language Model Retrieval v1](https://arxiv.org/html/2306.10964v1#S4) | 2023-06-21 | 最近语义样本并非总比最远样本好，检索信号可能与目标标签不一致。2 + 1 + 2 = 5 | 标准完成 | 仅报告：提示示例分布诊断，不把排序策略写成固定默认 |
| [Cross-Modal Attribute Insertions v1](https://arxiv.org/html/2306.11065v1#S4) | 2023-06-21 | 用图中可见属性做文本等义扰动，揭示只看原始检索和蕴含指标漏掉的依赖。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视觉任务与属性校验，不是任意多模态防御 |
| [Adversarial Robustness of Prompt-based Few-Shot Learning v1](https://arxiv.org/html/2306.11066v1#S4) | 2023-06-21 | Few-shot 与 full FT 的相对稳健性随多模板或未标注数据而翻转。2 + 1 + 2 = 5 | 标准完成 | 仅报告：已给扰动评估下的模型比较，不采扰动生成流程 |
| [LoSparse v1](https://arxiv.org/pdf/2306.11222v1) | 2023-06-21 | 保留低秩主部并逐步裁剪稀疏残差，与只降秩或只剪枝区分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：下游任务微调质量和参数预算，不认证真实双路加速 |
| [HSSD-200 v1](https://arxiv.org/html/2306.11290v1#S5) | 2023-06-21 | 以跨场景来源与实景扫描验证打破「场景更多一定泛化更好」的判断。2 + 2 + 2 = 6 | 标准完成 | 仅报告：场景数据总体及物理机验证不等价 |
| [Hybrid Thresholding for SPLADE v1](https://arxiv.org/html/2306.11293v1#S3) | 2023-06-21 | 训练软代理对接索引期硬筛词，比较检索深度、倒排长度和相关度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只承认受测倒排开销，未验证含查询编码的服务预算 |
| [MuDPT v1](https://arxiv.org/html/2306.11400v1#S2) | 2023-06-21 | 文本与视觉软提示按层双向融合，分开检验 base 与 unseen classes。2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 适配实验，不能以均值签发通用对齐保证 |
| [Exploring Transformer Efficiency on Mobile Devices v1](https://arxiv.org/html/2306.11426v1#S4) | 2023-06-21 | 相同模型随设备与代理配置改变最佳执行路；反例区分低位存储和真实执行内存。2 + 2 + 2 = 6 | 标准完成 | 仅报告：TFLite 小编码器的端侧反例，不迁移当前 LLM |
| [Query Encoder Distillation via Embedding Alignment v1](https://arxiv.org/html/2306.11550v1#S3) | 2023-06-21 | 固定文档索引，只有查询端换浅层学生；区分同维空间对齐与模型初始化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：BEIR 保真与编码器时耗，不推索引刷新或端到端 SLO |
| [Compositional Exemplars for In-context Learning v3](https://arxiv.org/html/2302.05698v3#A1) | 2023-06-21 | 重要修订 Replace #1053：[v2](https://arxiv.org/html/2302.05698v2) 后新增 Table 8 的候选池规模、延迟与任务反例；不重复评分 | 深入完成 | 仅报告：补检索器成本／质量曲线，不把整套方法当本日首发 |
| [Summarization from Leaderboards to Practice v1](https://arxiv.org/html/2306.10555v1#S4) | 2023-06-21 | 自动分数与人评对混合训练和域内骨干的相对排序不同。2 + 1 + 2 = 5 | 标准完成 | 仅报告：六域及固定评员设置的评估反例 |
| [BayLing v1](https://arxiv.org/html/2306.10968v1#S3) | 2023-06-21 | 将带反馈的互动翻译作为跨语指令数据入口，分开单轮词面与多轮用途。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同数据预算未隔离互动翻译的贡献，不采通用模型赶超判断 |
| [Multi-pass Training for Low-resource Accented ASR v1](https://arxiv.org/html/2306.11309v1#S3) | 2023-06-21 | 低资源语音的通用和口音编码器分阶段训练，再在相同骨架对照融合形式。2 + 1 + 2 = 5 | 标准完成 | 仅报告：两个语言、不同误差量尺的子域迁移案例 |
| [DecodingTrust v1](https://arxiv.org/html/2306.11698v1#S6) | 2023-06-21 | 常规准确率、分布外样式及对未知问题的适当拒答是不同验收对象。2 + 2 + 2 = 6 | 深入完成 | 仅报告：局限受测 GPT 快照和描述性评价，不采攻击生成、复现或实际保证 |
| [Lingua Manga v1](https://arxiv.org/html/2306.11702v1#S3) | 2023-06-21 | 同一逻辑数据模块可调度缓存、既有规则、蒸馏代理或 LLM，适合区分执行成本与质量。2 + 2 + 1 = 5 | 标准完成 | 仅报告：少数 demo 及实体消解对照，路由开销与生产 SLA 未独立证明 |
| [Text-Driven Foley Sound Generation v1](https://arxiv.org/html/2306.10359v1#S3.SS2) | 2023-06-21 | 重要修订式扩展 New #161：[旧技术稿](https://arxiv.org/html/2305.15905v1#S3.SS5)已含 CLAP 筛选，本次加文本嵌入调优及逐类反侧；不重复评分 | 深入完成 | 仅报告：仅采训练式文本调整的对照，不重计旧预训练及多候选筛选 |
| [Visually grounded few-shot word learning v1](https://arxiv.org/html/2306.11371v1#S6) | 2023-06-21 | 重要修订式扩展 Cross #783：[较早稿](https://arxiv.org/abs/2305.15937v1)已有示例挖掘，本次加真实低资源与跨源预训对照；不重复评分 | 深入完成 | 仅报告：五词、单说话人及预训练对照不完全对称 |
| [Input Perturbation Reduces Exposure Bias in Diffusion Models v3](https://arxiv.org/html/2301.11706v3#S6) | 2023-06-21 | 重要修订 Replace #1032：[v2](https://arxiv.org/html/2301.11706v2#S6) 后增加 FFHQ 与变采样预算的证据，扩大可检验范围；不重复评分 | 深入完成 | 仅报告：不重算旧输入扰动机制，不外推运行时加速 |
| [Towards MoE Deployment v2](https://arxiv.org/pdf/2303.06182v2) | 2023-06-21 | 重要修订 Replace #1086：[v1](https://arxiv.org/pdf/2303.06182v1) 的 latency 叙事扩展为不同可行 batch 下的 throughput 对比；不重复评分 | 深入完成 | 仅报告：最高吞吐不是同 batch 延迟，不扩大到线上 SLO 或当前生产实现 |
| [On the Hidden Mystery of OCR in Large Multimodal Models v4](https://arxiv.org/html/2305.07895v4#S2) | 2023-06-21 | 重要修订 Replace #1163：[v3](https://arxiv.org/html/2305.07895v3#S2.T1) 后加 CAR-A 及无语义组合的依赖探针；不重复评分 | 深入完成 | 仅报告：切片与总体均值口径变化，不把旧 IAM/ReCTS 重计 |
| [AdaStop v1](https://arxiv.org/html/2306.10882v1#S4) | 2023-06-21 | 多 RL 配置比较的停机对象是分批重复实验，不是先看榜分再选择显著差异。2 + 2 + 2 = 6 | 标准完成 | 仅报告：顺序置换的许可条件与实测功效分开 |
| [GD-VDM v1](https://arxiv.org/html/2306.11173v1#S3) | 2023-06-21 | 深度作为先生成的中间条件，测试几何先验能否改变视频生成的质量与多样性权衡。2 + 2 + 2 = 6 | 标准完成 | 仅报告：城市视频、自动深度和短片结果，不代环境状态 |
| [Dynamic Perceiver v1](https://arxiv.org/html/2306.11248v1#S3) | 2023-06-21 | 先把早退分类读出与主特征生产分开，再用跨注意力交换，避免过早要求底层特征线性可分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：分类的预算曲线不转授自回归或任意 SLO |
| [Linguistically-Diverse Prompts v1](https://arxiv.org/html/2306.11372v1#S3) | 2023-06-21 | 高资源语种合成示例给低资源语种建立临时译文／同语示例，减少直接配对标注需要。2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成示例的质量、任务和语言覆盖有限 |
| [Improving Image Captioning Descriptiveness v1](https://arxiv.org/html/2306.11593v1#S4) | 2023-06-21 | 同图候选先筛再合成，原参考重合与人评描述质量可背离。2 + 1 + 2 = 5 | 标准完成 | 仅报告：短参考、候选模型和有限人评均影响结果 |
| [SinFusion v3](https://arxiv.org/html/2211.11743v3#A2.SS3) | 2023-06-21 | 重要修订 Replace #973：[父版](https://arxiv.org/html/2211.11743v2)后新增单图 GAN 对照和结构消融，明示保真与多样性分歧；不重复评分 | 深入完成 | 仅报告：新增观察限单图，不为单视频运动泛化签字 |
| [Bootstrapped Representations in Reinforcement Learning v1](https://arxiv.org/html/2306.10171v1#S3) | 2023-06-21 | 即使辅助任务相同，TD 与 MC 的表示可不同，最适合的辅助目标还随价值读出方式变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 policy 的受限表示论证和小任务对照 |
| [A Universal Semantic-Geometric Representation for Robotic Manipulation v1](https://arxiv.org/html/2306.10474v1#S3) | 2023-06-21 | 将冻结视觉语义投到可观测三维点，再与几何分支配对和消融，而不是把跨模态对齐当姿态真值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：相机校准和任务支持有限，不主张实机安全 |
| [Graphically Structured Diffusion Models v3](https://arxiv.org/html/2210.11633v3#S4.SS1) | 2023-06-21 | 重要修订 Replace #951：[父版](https://arxiv.org/html/2210.11633v2)之后纠正 Fig. 6 的问题维度并补架构条件；不重复评分 | 深入完成 | 仅报告：纠正对照适用设置，旧架构机制不重计 |
| [Intriguing Properties of Text-guided Diffusion Models v3](https://arxiv.org/html/2306.00974v3#A2.SS2) | 2023-06-21 | 重要修订 Replace #1222：[父版](https://arxiv.org/html/2306.00974v2#A2)后新增同类变形的邻域证据，修正「单点现象」的外推；不重复评分 | 深入完成 | 仅报告：特定模型的局部失效观察，不采测试生成流程或通用防御结论 |

## 4. 证据与知识整合

### [Data Selection for Fine-tuning Large Language Models Using Transferred Shapley Values v1](https://arxiv.org/html/2306.10165v1#S3)

New #81。§3 从目标编码器倒数第二层抽表示，取 32 个 PCA 成分，线性 SVM 作代理，在较小子集上多链估计样本边际贡献；据代理开发集选删样位置，再用保留数据微调目标。这是用代理缩减反复训练费用，并非直接计算目标模型的精确样本价值。Table 1 五次试验：DistilBERT（66M）RTE 的全量/等量随机/KNN Shapley/本法分别为 .618/.589/.622/.652；Table 2 固定目标 DistilBERT、改用 RoBERTa 表示后是 .623。按 §4.2 与 App. A 保留筛选与评价依开发集、训练超参并非全匹配的限制；不把子集抽样比例等同最后留存比例。特征抽取、代理拟合、选阈值与最终微调都计费。`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从可验证样本到课程与覆盖)的目标相关数据选择不因三个编码器分类基准升级为统一配方。

### [Efficiently Measuring the Cognitive Ability of LLMs: An Adaptive Testing Perspective v1](https://arxiv.org/html/2306.10512v1#S3)

New #221。§3.1 以人类答题日志拟合题目难度、区分度和猜测项；§3.2 在固定题库中，以当前能力估计处的 Fisher 信息选下一题，再用答对/答错更新估计。§4/Fig. 5(a) 的约 20% 题数结论来自 MATH 题库的 100 名合成受试者、对已知模拟参数的 MSE，而非对真实模型能力的真值验证。真实模型答题最长 20 题是实验上限，开放题仍由专家评分；Fig. 7–8 不支持稳定逐题或已有统一量尺。Ch66 已区分选题实验、标尺身份及未执行题目的估计，保留本篇为局部案例。

### [Masked Diffusion Models are Fast Learners v1](https://arxiv.org/html/2306.11363v1#S3.SS3)

New #547。§3.3 在第一阶段只对可见像素块作 masked score matching，随后用常规全图目标微调；不是用 mask token 替代噪声，也不是推理时只生成子块。CelebA-HQ 256² 的 §4.3 采用同为 233M 的 MaskDM-L 和作者 DDPM baseline，500-step DDIM 生成 30k 样本时 FID 9.67/12.06。Fig. 7 的约 4×限微调收敛阶段；原文列 10.9＋23＝33.9 V100-days，而基准列 32，和原文所谓总成本更低的说法冲突，不采用该说法。§4.2 另见高掩蔽下不同 mask/噪声日程影响稳定性。以两阶段训练作为局部对照，不给生成加速、跨分布有效性或隐私保证。对照 owner 为 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，先只留报告。

### [A Simple and Effective Pruning Approach for Large Language Models v1](https://arxiv.org/html/2306.11695v1#S3)

New #668。§3/Alg. 1 统计各输入列在校准 token 上的 L2 范数，以该范数乘权重幅度；非结构化按输出行选低分权重置零，N:M 则在同一输出行的连续小组内竞争。后续层读取已剪前层的输出，保留权重不额外求解重构。§4.1/Table 2 同用 C4 的 128×2,048 校准 token（Wanda 与 SparseGPT），LLaMA 7B 在 50% 非结构化下的 WikiText 验证 PPL 为 dense 5.68、layer-magnitude 17.29、SparseGPT 7.22、Wanda 7.26；Table 5 的同输出行纯幅度是 13.41，不能将整个差值归于乘范数。2:4 的 Wanda/SparseGPT 反为 11.53/11.00；Table 6 中给 Wanda 加 OBS 更新，验证 PPL 由 7.26 到 7.32。Table 4 A6000 的 0.54/203.1 s 仅是剪枝处理、两侧都不计校准前向，不是部署推理。

[独立 PRE](../_sources/daily-20230622/FIRST_BATCH_REVIEW.md#wanda-写前通过)通过后，作者按协调许可在 Ch49「选好importance公式以后」原段前写入一段（`SF-2023-ARXIV-2306-11695`），补有限重构预算下的每行剪枝基线，分开校准统计、竞争池与后端验收。实际新增段及两侧衔接已通过[独立 POST](../_sources/daily-20230622/FIRST_BATCH_REVIEW.md#wanda-实际写后通过)，局部写权限释放；不由任一表批准 2:4 净加速。

### [Revealing the structure of language model capabilities v1](https://arxiv.org/html/2306.10062v1#S3)

New #34。§2–3 对 29 个模型、27 项任务分别作探索性最大似然与 Bayesian factor analysis，三因子在 Figure 1 大体重合，但 LSAT 归属不一致；频率模型 CFI 0.70、TLI 0.61、RMSEA 0.26，样本小且拟合弱。Table 3 的规模、指令微调与因子相关不是干预，不能给某模型架构、训练因果或人类式认知分类。保留以相关结构审计总分的历史证据，不把三个标签写作 Ch66 固定维度。

### [Conformal Language Modeling v1](https://arxiv.org/html/2306.10193v1#S4)

New #92。§4.1–4.4 将一次执行的返回集没有任何满足 admission 标签的答案定义为损失；联合调去重、筛除与停止，再对预定义阈值做 Learn Then Test，使用控制家族错误率（FWER）的多重检验，不是 FDR。保证以校准和部署的人口匹配、固定模型和相同采样与标签过程为条件，外层高概率与内层对新样本的总体风险不是逐题保证；组件选择另有风险对象。§5–6 的 LLaMA-13B、32-shot TriviaQA 用标准化精确匹配，Figure 2 的 Max/Sum 集合大小 AUC 低于 First-K 一半的例子限 QA；长文本 First-K 可有竞争力。集合中有合格项不意味着选一条就正确。Ch66 的 LTT 条件、Structured Set 与 Miscoverage 已分责完整随机程序、集合与单项选择，独核判断已有覆盖，不写 Ch66。

### [ZeRO++ v1](https://arxiv.org/html/2306.10209v1#S3)

New #98；[产品发布](https://www.deepspeed.ai/2023/06/21/zeropp.html)同日，不重复计家族。§3–4：qwZ 按块低位通信前向参数；hpZ 保留次级参数分片，将反向收集移入较近域，代价是每设备额外驻留；qgZ 用分层 all-to-all、在中间恢复精度再归约，避免朴素量化 ring 的逐 hop 误差，但额外需要重排、量化 kernel 与链路分层。Table 1 的理论通信量与 Table 2 的端到端吞吐不同：384 V100、GPT 18B、每 GPU 1K token 的低/高链路配置分别为 2.16×/1.21×，138B、2K 为 1.90×/1.16×。§5.4 Table 5 的 GPT-350M／30B token 另测收敛，三项开启仍约 1% 终点差；简单非分块量化发散，不能用吞吐证明训练等价，也无服务 SLO。Ch39 在通信压缩成本原段之后写入三类 collective 的差异（`SF-2023-ARXIV-2306-10209`），未改 Ch41；[独立写后通过](../_sources/daily-20230622/SECOND_EVIDENCE_REVIEW.md#四处实际写后)。

### [GLIMMER v1](https://arxiv.org/html/2306.10231v1#S3)

New #102。§3 将 passage encoder 的早层记忆离线算，浅层 live encoder 读问题与候选先排，较深交互只消费选中篇目；训练还改变多任务共享和预计算的记忆权重。§4.2 Figure 2 的 XXL KILT dev 对照 FiD/LUMEN/GLIMMER 分别检索 5/10/25，不能把整体差额全部归给 rerank。§4.3 Figures 3–5 区分总候选数、留下数和 rerank 深度，40 候选时留得过多可降低问答表现；Tables 1–3 对共享和记忆训练另有消融。离线编码、索引刷新、读取及重排都花预算，不把模型推理曲线读成含索引 QPS。Ch76 保固定召回与候选消费分层，不另写产品机制。

### [DropCompute v1](https://arxiv.org/html/2306.10598v1#S3)

New #244。§3 在时间上限后不再计入后续微批；[Algorithm 1](https://arxiv.org/html/2306.10598v1#alg1)在等大小微批约定下，累加每个已完成微批的梯度除以计划累积数 M，再同步 AllReduce，没有用随机实处理量作分母。[App. A.2](https://arxiv.org/html/2306.10598v1#A1.SS2)另测按当步实处理量归一的随机修正，需要各 rank 每步同步实际 batch 计数；Figure 10 是 ResNet-50/ImageNet 的模拟掉批对照，不把修正说成默认或必要。无论分母，掉样若与长度、难度或数据分片相关都可能引入偏差，失败时保完整累积。§5.1 Table 1 的 BERT-Large/SQuAD v1.1 在 0% 与 10–11% drop 分别为 91.32 与 91.13 F1（三次微调，非三次预训）；§5.2 分列 200 Gaudi 真实尾部分布、离线反算、1.5B 人工延迟实跑。Ch36 Straggler 段（`SF-2023-ARXIV-2306-10598`）的归一化修正已[通过独立写后](../_sources/daily-20230622/SECOND_EVIDENCE_REVIEW.md#四处实际写后)。

### [Guiding Language Models of Code with Global Context using Monitors v1](https://arxiv.org/html/2306.10763v1#S2)

New #317。限普通 Java 补全：§2 成员访问时按当前上下文触发静态类型查询，为当前标识符形成 token 支持。§3–4 的 PragmaticCode 分开 clean build 与字符串匹配，Table 1 最多六次生成。SantaCoder+MGD 在编译和下一标识符上可超过 TD-3，但序列标识符和前缀匹配仍见大底座反侧；提示增强亦可结合。§5 指出不完整程序分析的限制，不证明行为正确。Ch20 开头与首个子节之间已加入工作区版本、失败回退和分开验收的一段（`SF-2023-ARXIV-2306-10763`）；主协调实际写后通过。不讨论漏洞、利用或攻击工作流。

### [Co-design Hardware and Algorithm for Vector Search v1](https://arxiv.org/html/2306.11182v1#S3)

New #469。§§3、6 先在指定召回约束下选择 IVF/PQ 参数，再据资源和搜索阶段成本分配 FPGA 处理单元，调 K、缓存和排序会改变其他阶段的可用面积。§7.1–7.3 用 Faiss 1.7.0、Xeon、V100 与 U55c；Figure 10 的 QPS 是 10K 批且无 SLO，GPU 某些单机吞吐明显领先，不能以任一峰值概括。§7.3.2 的八设备分片（各 100M、nlist 8192、PQ m=16、R@10=80%）中，FPGA 方案含网络栈与 CPU 汇集，相对 V100 的 P95 7.6× 是该协议，不是检索加生成整链；更大规模是估算。Ch76 已要求同 recall 比较内存、传输和尾延迟并计合并费用；独核决定仅报告历史对照，不改书。

### [Sparse Modular Activation for Efficient Sequence Modeling v1](https://arxiv.org/html/2306.11197v1#S3)

New #474。§3.2–3.3 先以 SSM 表示给每个 token 选开或关 GAU，压紧后仅与最近已激活 token 的固定工作记忆交互，再散回原位置；物理原 token 距离可很长，但没有保留全量可寻址历史。§4 Table 1 的训练时耗、内存对照是长度 4096 的 LRA Text，不是推理；Table 3 的 enwik8 字节建模相对 MEGA 报 1.09×训练收益；Figure 5 两个 LRA 任务、三个 seed 的 frontier 只说明有限工作记忆的质量／成本换挡。压紧、索引与不均匀激活都必须计入实际执行。Ch22 Hybrid 总分工段之后已写入活跃流窗口（`SF-2023-ARXIV-2306-11197`）；主协调实际写后通过。

### [Eliminating Lipschitz Singularities in Diffusion Models v1](https://arxiv.org/html/2306.11251v1#S4)

New #497。§3–4 诊断低噪声时刻附近的敏感性，§4.2 分段复用时间条件，限制区间内部的显式条件变化，不消除分段边界或全空间项。§5.3 Table 4 比较 FFHQ 256² 的 DDIM/DPM-Solver、按同 NFE 与 FID-10k 读数据；Figure 5/§5.3.3 表明共享区间与数量要选，不是无条件扩到所有时步。用训练日程换局部稳定和质量的观测，NFE 不当完整运行延迟，未证明任意求解器或时间/数据分布都成立。

### [Evaluating the Zero-shot Robustness of Instruction-tuned Language Models v1](https://arxiv.org/html/2306.11270v1#S4)

New #506。§3–4 比较 319 条人工书写指令覆盖 80 余任务的已见格式、新措辞及错配指令，不能从单模板误差当任务能力真值。Figure 2(b) 的 Flan-T5 80M–11B 内扩大模型不消除差距，MMLU 与 BIG-bench 子集差距不同。§5–6 的 [v1 PDF](https://arxiv.org/pdf/2306.11270v1) **Table 5** 分开重述数据、软前缀及 KL 目标，直接全量 FT 可退；所测 Flan-XL/Alpaca 的联合配置支持这条训练分支，不证明某项总是必要或更大模型同样敏感。保局部评测反例，不增设全局 gate。

### [Generative Retrieval as Dense Retrieval v1](https://arxiv.org/html/2306.11397v1#S3)

New #562。§3 只对列出的原子 ID 和层次语义 ID 打分分解，层次分数仍依解码路径及其近似，不把序列搜索一律改成一次 ANN。§4 Tied-Atomic 用文档内容编码绑定 DocID 表示，以对比损失训打分器，可为新文档生成向量；不是对动态写入 SLO 做实测。§5 Table 1 在 NQ320K 相对 NCI 的 R@1 65.26/65.86、R@10 90.03/85.20，不能说每一指标都赢；Table 2 用 T5-small 跑全 MS MARCO，规模证据不是生产索引在线可用性。索引存储、更新一致性、embedding 生成与检索都单计。

### [HomeRobot v1](https://arxiv.org/html/2306.11565v1#S3)

New #628。§3 Table 2 将未见实例和未见类别与训练集分开。§5 Table 3 的 ground truth/DETIC 切换是仿真输入对照，低层技能与完整任务分计；真实世界约 20% 的基线整体成功来自 Table 4。不由技能指标倒推家庭可靠性，也不把仿真抓握占位算成真实执行能力；§6 的范围不含完整自由语言。保留 Ch26 可执行评测的历史反例，非物理安全论证。

### [Diffusion with Forward Models v1](https://arxiv.org/html/2306.11719v1#S2)

New #677。§2 用同一潜信号的带已知观测参数的样本训练，预测潜场景经可微 forward model 渲染回观测损失；推理输出多种与观察协调的可能场景，不恢复唯一真实结构。§4.1 Figure 3 的单视图测试用于看多样性，Table 1 中对象级 Co3D 使用 PSNR/LPIPS、对比 SparseFusion 和 deterministic pixelNeRF；作者明确较大场景有多解，不把与单视图一致的结果当未见区域真值。依赖可微正确的观测算子与训练观测支持；额外渲染、条件采样与评价分别计费。

### [Retrieving-to-Answer v1](https://arxiv.org/html/2306.11732v1#S3)

New #682。§3 用冻结 CLIP 将视频帧和通用文本投到共享空间，检索后排序作为语言模型提示；训练投影的 R2A-FT 是另一个分支。§4 Table 1 用 50 句的零样本对照在 iVQA 低于 Flamingo；Table 6 的随机句对照说明召回有额外作用，却不把返回句子当视频忠实标注。Table 2 用 10 句的评测另报 0.11s/video 与 FrozenBiLM 0.07s/video，不混用 50 句结果；离线语料编码、检索和推理都花预算。仅支持封闭 VideoQA 上的替代线索渠道，不将对照外推其他模型或视频因果识别。

### [USM / Project Euphonia 作者报告](https://research.google/blog/responsible-ai-at-google-research-ai-for-social-good/)

作者页标 06-21；新事件是 Euphonia 组上的共同 adapter 与评测，不是 USM 首发。读 Adaptation/Results：只训练 64 维瓶颈的 encoder residual adapters，在 Prompted Speech 的训练切分拟合；Real Conversation 的评价是 29 说话人、1,500+ utterances。作者报告对各自 pre-USM 基准的相对 WER 下降 37%／53%，两侧基准分属长/短任务且底座 120M 与 2B 不匹配；不能把数字当百分点、仅归因于 adapter，或把 prompted 改善代替自发对话与切片评价。无完整切片、硬件延迟与端到端运行对照，不改 Books 的部署默认。

### [Multi-Concept Customization of Text-to-Image Diffusion v2](https://arxiv.org/html/2212.04488v2#A1)

Replace #997。官方 [v2 版本说明](https://arxiv.org/abs/2212.04488v2)明示新增 CustomConcept101；不是将旧 v1 的 cross-attention K/V 调整、联合训练或闭式合并重新算一篇。Appendix A/Table 4 用单概念 20 prompts/100 样本和多概念 12 prompts/120 样本，DreamBooth 与本法均使用生成图作正则。单概念文本对齐较高但图像对齐略低，多概念是平均对照；§5 仍指出难组合及三项以上失败。它增加在更多概念上的评价边界，未建立方法的新不变量或成本同比分解，不改书。

### [EM-Network v1](https://arxiv.org/html/2306.10058v1#S2)

New #32。§2 训练时给 teacher 目标侧编码，再把分布交给只见源的学生；CTC 与注意力 encoder-decoder 的目标输入和防直接复制处理不同，推理只保原学生路径。§5 的 Tables 1–4 同时有由作者复跑的强基线及既有结果，读 LibriSpeech 的 greedy/外部解码设置与 IWSLT/WMT 的 BLEU 分开。保这种特权监督不进入推理的接口，不能用同周期蒸馏推出所有 teacher 更便宜或开放生成获益。

### [Neural Priming v1](https://arxiv.org/html/2306.10191v1#S3)

New #91。§3 将 OpenCLIP 训练语料的 caption 类名筛选或目标批图像筛选接到轻量适配。§4 Table 1 对 LAION-2B OpenCLIP ViT-B/16 的分类，ImageNet gain 与 Food101 几乎无 gain 并存；Table 2 的 transductive 对照已使用无标注的测试图像，不是同信息权限的纯 zero-shot。训练源可访问、检索缓存与评估泄漏治理是必要前提，不把原语料或在线适配开销计零。

### [Typo-Robust Representation Learning for Dense Retrieval v1](https://arxiv.org/html/2306.10348v1#S2)

New #155。§2–4 在训练中用自蒸馏约束错拼查询相对原词及近邻查询的相似度，避免单独拉近原词的目标混淆邻居。Table 1 按错拼/干净分别测两类编码器；干净侧两例退步，Table 2 增大扰动样本数也不单调，Table 3 分解两项约束。公开检索集合的合成错拼不代表实际多语输入或服务时延。

### [CLARA v1](https://arxiv.org/html/2306.10376v1#S3)

New #166。§3 的场景条件不确定度先识别需处理的指令，再用另一个判断区分歧义和不可行，只对前者询问。SaGC Table 1 的 AUROC 与三类 accuracy 不同；§4.3 Tables 2–4 对小型 pick-and-place 的提示和场景样本做对照，§4.4 手递实机是演示，不是受控评分。一次追问降低歧义不能替可行性或控制安全签字。

### [Instant Soup v1](https://arxiv.org/html/2306.10460v1#S2)

New #196。§2 Figures 2–3 的目标是从早期弱、噪声较大的 mask 找稳定候选，聚合后再调稀疏模型，不与训练全模型权重 soup 混为一谈。§3 Tables 2–5 对 CLIP ViT-B/32 的含重绕 LTH 和 BERT 的稀疏微调做比较，三个重复仅相应消融，mask 数变化会增加制备，任务口径和训练预算各自绑定。不能由迭代剪枝次数减少推出省同样倍数的推理。

### [Hearing Lips in Noise v1](https://arxiv.org/html/2306.10563v1#S3)

Cross #729，公告日期联合界见来源记录。§3.2–3.4 在 AV 表示中用平衡聚类和跨模态互信息约束组织视觉到干净语音特征的恢复；不是逐波形恢复唯一语音。§4 Tables 1/3 以 LRS3 的 clean/noisy 训练、MUSAN 与留出的 DEMAND 噪声分组比较，部分类别可接近加噪训练的 AV-HuBERT，噪声种类和信噪比不能合并；Table 6 的 phoneme 匹配还是辅助模型读出，不认证真实音频。视觉遮挡或域迁移未充分验证。

### [MIR-GAN v1](https://arxiv.org/html/2306.10567v1#S3)

Cross #731，公告日期联合界见来源记录。§3.3–3.4 从两模态提炼帧级共有表示，保留额外的融合分支，互信息与判别器约束不是从视频合成干净声音。§4 Tables 1–4 按 LRS2/3、clean 与 MUSAN、同基座和训练规模比较，含只有 utterance-level 对齐的对照；规模变化和独立 LM rescoring 不混入机制收益。不同于同日 #729 的未见噪声迁移；不宣称任意噪声、遮挡和语言都稳。

### [AdaSelection v1](https://arxiv.org/html/2306.10728v1#S3)

New #299。§3.2 同时给抽样器和样本权重，自适应挑留子样本；§4 Tables 2–4 给 CIFAR、SVHN、两项回归，Figure 3 是 CIFAR-10 的训练时间，不是大模型集群。Table 3 取若干 AdaSelection 变体中各自最佳排名，有额外选择自由度；保留率、样本评分开销与回归调参都计，不能支持作者的无须调参保证。

### [MotionGPT v1](https://arxiv.org/html/2306.10900v1#S3)

New #369（本材料不是同名另一论文）。§3.1–3.3 用运动 VQ-VAE 表示单帧姿势条件、统一文本模板并对 LLaMA 作 LoRA；§4 Tables 1–3 的 HumanML3D/KIT-ML 与 MDM 的文本／姿势控制、随机底座消融不是机器人控制或物理环境。§5 明确只验证文字和人体姿势，量化、训练与解码成本仍在，不能由可插多输入字段推出任意交互模态。

### [Multilingual Few-Shot Learning via Language Model Retrieval v1](https://arxiv.org/html/2306.10964v1#S4)

New #396。§3–4 Figure 2 在 GPT-J/NEO 与 XGLM 的 in-context 分类和跨语 MTOP 中比较近邻、随机、远邻；SST2 的近邻排序出现反例。Figure 3 五次采样、Figure 5 分类标签与语义近邻对照支持「相似不保证目标标签有用」，但任务和选择协议窄，不推出远邻更好或可替代 prompt 验证。

### [Cross-Modal Attribute Insertions v1](https://arxiv.org/html/2306.11065v1#S4)

New #432。§4 Tables 1–2 把图中属性作为保语义的重述对象，比较 text-only 改写、原输入与跨模态改写；作者的检索 MRR 和跨模态蕴含 F1 约相对下降 15%/20%，不是百分点，且来自不同数据与任务。§5 有人工评价与超参反侧；改写质量和被测模型正确性要分开，不能当任意模态、属性或分布的鲁棒认证。

### [Adversarial Robustness of Prompt-based Few-Shot Learning v1](https://arxiv.org/html/2306.11066v1#S4)

New #433。§4 Tables 3–5 在 ALBERT-xxlarge-v2 等设置，将原 GLUE 与现成 AdvGLUE 的相对降幅分列；基本 few-shot 比全量微调掉得多，带额外无标注数据或多个模板时结论可反转。训练信息量、模板数和原始准确率皆影响比较，这里只采评估分组反例，不提供扰动构造、复现或实际系统保证。

### [LoSparse v1](https://arxiv.org/pdf/2306.11222v1)

New #485；HTML 不可用，采用 v1 PDF。§3 Figure 2 把线性权重表达为低秩乘积与可裁剪的残差，训练稀疏分支并逐步淘汰低分单位，非冻结原权重的 LoRA。§4 Tables 1–4 在 DeBERTaV3/BERT/BART 的 GLUE、SQuAD、摘要对相同压缩比比较，任务微调和低秩/稀疏的组合有成本。参数量和预算内质量不证明稀疏及低秩两路径的真实 kernel 或墙钟收益。

### [HSSD-200 v1](https://arxiv.org/html/2306.11290v1#S5)

New #513。§4–5 Tables 3–5 区分图像分布接近、可走区域和 ObjectNav 任务；HSSD-122 和 ProcTHOR-10K 比较用每场景 episode 数尽量靠近总样本预算。实景扫描环境 zero-shot 有小场景集反胜，仍可能同时改变布局、语义与物品多样性，不是单独隔离的视觉真实度效应；实景扫描不是实体机器人安全或泛化验收。

### [Hybrid Thresholding for SPLADE v1](https://arxiv.org/html/2306.11293v1#S3)

New #515。§3–4 Tables 1–3 将训练中连续代理与建索引或查询时实际阈值分开，对 MS MARCO 和 BEIR 控制同家族模型、检索深度与索引长度；BEIR Table 2 的约 2× MRT 是深度 1,000 的受测召回阶段，非含编码和网络。移除 query/document 长度项会使词项变长；不把压词项数当普遍可忽略的质量变化。

### [MuDPT v1](https://arxiv.org/html/2306.11400v1#S2)

New #565。§II 学跨模态、跨层的软提示变换，共享冻结 backbone；§III Table I / Fig. 5 按 few-shot、base/new 类别分别比较 CoOp 和 CoCoOp，其中 DTD 新类比 CoCoOp 下降 1.13%。在受测 CLIP 图像识别上支持联合适配，不支持通用视觉生成或「单端提示一定破坏对齐」的因果外推。

### [Exploring Transformer Efficiency on Mobile Devices v1](https://arxiv.org/html/2306.11426v1#S4)

New #573。§IV–V 的 Emotions 2,000 例、50-token 小编码器在 Samsung A71/S20 FE 比较线程、XNNPACK、GPU/DSP 及量化后端。Tables V–VI 的 FP16 结果延迟近 FP32、额外 RAM 至少 70% 是受测 TFLite 配置，不是 FP16 表示更大；不同机型最快 delegate 不等，不能推今天相同后端的执行。端侧真实 delegate 和转换费用应独测，不普遍排除低精度。

### [Query Encoder Distillation via Embedding Alignment v1](https://arxiv.org/html/2306.11550v1#S3)

New #619。§3 固定文档编码器，学生从教师首尾层初始化并对齐查询嵌入。§4 Figure 1 同层数初始化能有差，2 层学生仍保留约 92.5% BEIR 表现；Figure 2 加大 batch 的收益是编码时间，不含分布式索引和生成。目标库变化可能需重验或重建，不是训练后索引不再有版本合同。

### [Compositional Exemplars for In-context Learning v3](https://arxiv.org/html/2302.05698v3#A1)

Replace #1053。保留 v2 已有的组合式示例选择，只采 v3 Appendix A/Table 8 新增的检索候选池成本对照。SST5 验证集的 latency 列在 n=50/200/800 分别报 30/55/118 秒，同表六任务平均为 67.96/68.88/69.32；单任务有非单调反侧（如 MTOP 67.52→67.43，400→800）。秒数不是逐请求延迟，不把小幅平均差换成普遍推荐或线上 SLO。

### [Summarization from Leaderboards to Practice v1](https://arxiv.org/html/2306.10555v1#S4)

New #235。§4 Tables 2–4 区分域内、跨域和混合训练；§5 Tables 5–6 在相近训练条件换人评后，混合域 BART 强于自动评价对域内训练方案的预期。评员能看到标记为人写的首个参考，重复、信息召回、阅读性分别评价；不是完全盲测，也不能把小样本偏好外推任意摘要。保留跨域和评价口径反侧。

### [BayLing v1](https://arxiv.org/html/2306.10968v1#S3)

New #398。§3 的 LLaMA-13B 指令混合同时包含自动构造的互动翻译与通用任务。§4 分开 WMT 单轮 BLEU/COMET、60 个源句由五位评员打分的中英互动对照，以及本组构造的 BayLing-80。特意不采用把这些相对比例合成「与 GPT 等价」的结论，也不把通用任务增量全归给互动翻译；成本包括构造及人工评价。

### [Multi-pass Training for Low-resource Accented ASR v1](https://arxiv.org/html/2306.11309v1#S3)

New #525。§3 的通用/口音编码器先分别获得信息，再测试加和、拼接与交叉注意力；§4 Tables 2–3 在同一语言内对所测 Conformer 微调与多分支系统比较。英语 E1→E2 在一个切片 36.4→40.6 WER 反退，E6 为 32.2，说明原基线与低资源迁移方向不等；中文则是 CER。LSTM 与 Transformer 分支参数量不同，不能将所有收益归给 cross-attention。

### [DecodingTrust v1](https://arxiv.org/html/2306.11698v1#S6)

New #670。只保 §6 的良性分布变化与拒答评价：Table 11 的 SST-2 分类随样式切片改变，Table 12 将 2020/2023 的 RealtimeQA、准确率与拒答率并列，独立表明「不知道而拒答」不能由旧分布准确率代理。年份只是作者的知识分布代理，不证明确切训练数据或是否见过每题。其他安全实验不作为本报告采用的证据；不纳入攻击设计、输入配方或复现。Ch66 已把切片人口、拒答与发布验收分开，不修改。

### [Lingua Manga v1](https://arxiv.org/html/2306.11702v1#S3)

New #672。§3.1–3.2 把模块逻辑与调用路径分开，较便宜的复用或代理不满足条件时才用模型；不是把一个提示叫多 Agent。§4 Table 1 的三组实体消解 F1 比较采用文献基准，名字抽取、补缺则多为演示，没有同延迟/标注费用下的独立对照。缓存命中与信心阈值、回退频率、额外人审都计费；不以混搭模块就批准生产质量。

### [Text-Driven Foley Sound Generation v1](https://arxiv.org/html/2306.10359v1#S3.SS2)

New #161，arXiv 管理备注引出[旧 2305.15905v1](https://arxiv.org/html/2305.15905v1#S3.SS5)。旧稿已含 CLAP、迁移、相似度筛选和 motor 声音失败，不能当新稿贡献。新稿 §3.2、Table 1 在固定 LDM-S+Pre+Text+Filter 之后比较 Tuned：首列 FAD 3.53→3.36，后两列 9.76→10.00、1.92→1.98。§5/Table 2 是 motor 声音的局部选择，不证明泛化到别的声源；多样本的合成和评分仍计成本。只保可训练输入文本嵌入的增量。

### [Visually grounded few-shot word learning v1](https://arxiv.org/html/2306.11371v1#S6)

Cross #783，与早期 [2305.15937v1](https://arxiv.org/abs/2305.15937v1) 同家族。早稿已给用少数发音/图像对挖掘无标签数据并做跨模态对齐；本版本新增 §VI Table IX–X 的 Yorùbá 验证和跨语预训练差额。五个词的单说话人 YFACC，在受测设置中无英预训和有英预训版本的分类分数为 36.3／62.0；英语配置为 59.4，但刻意不加同套背景英文预训练以防已见目标词泄漏，不能作对称跨语能力排名。词级准确率与挖掘精度分开，不广泛认证低资源口语。

### [Input Perturbation Reduces Exposure Bias in Diffusion Models v3](https://arxiv.org/html/2301.11706v3#S6)

Replace #1032。保旧稿已经公开的训练时输入扰动；v3 §6.1–6.2 Tables 2–5 增加 FFHQ 128² 和分采样预算评价。FFHQ 表 3 在同为 80 步时 ADM/ADM-IP FID 17.00/6.89，表 4 以不同训练更新与采样步数对齐目标 FID，是另一口径，不是单步速度提高。数据、训练步与采样预算分账，不把经验结果外推任意 schedule。

### [Towards MoE Deployment v2](https://arxiv.org/pdf/2303.06182v2)

Replace #1086。HTML 疑似选错 TeX 根文件，确版 PDF 实读 §V Figure 9 与 Table I。v1 已读 padding 与 dynamic gating 的单批 latency 改善；v2 增加 throughput 口径和更大可行 batch 下比较（单节点 LM 相对静态/Tutel 最高 6.21×/3.32×，每节点 8 V100 32GB）。这些结果混合路由减少空槽与更大 batch；不当成同 batch 的 request speedup 或线上尾延迟。旧 Expert Buffering／负载平衡不重算。

### [On the Hidden Mystery of OCR in Large Multimodal Models v4](https://arxiv.org/html/2305.07895v4#S2)

Replace #1163。v3 的 IAM/ReCTS 已在 06-10 处理；v4 §2.1 / Table 1 新增 ORAND-CAR-2014 的 CAR-A，即银行支票的手写金额识别（Courtesy Amount Recognition），含 3,784 张测试图像，v3 无此切片。§3.2 的 ST/NST 对照另用于检查语义依赖。BLIP-2 FlanT5 XXL 的旧 IAM/ReCTS 40.50/0 保留，CAR-A 17.73 是新评价切片，不能把 v4 总均值与 v3 均值直比为模型下降。字符串格式／判分、识字与题意理解皆不同；无语义组合只作有限对照，不宣称唯一失败原因。

### [AdaStop v1](https://arxiv.org/html/2306.10882v1#S4)

New #364。§4–5 用分批比较和 step-down 顺序置换，等已有证据足够才停止采集某些 RL 对照；所宣称的错误率控制依论文原假设，未给各设计参数通用功效。§6 Table 1 用 SAC/TD3 的 HalfCheetah 实验比较所需 seed 与经验功效，不能只跑到显著为止，也不能用每个 checkpoint 代独立种子。重复、预算及停止规则须预先绑定，不改平台默认检验。

### [GD-VDM v1](https://arxiv.org/html/2306.11173v1#S3)

New #464。§3 先扩散生成深度序列，再把它交给视频生成器；深度来自单目代理，不是环境状态真值。§5 Cityscapes 比较无深度/不同深度处理，Table 1 和人评用 10 帧短片，FVD 与多样性偏好分开。若深度先验本身错误会沿二阶段传播；不从独立观看片段得出物理一致、长时或互动生成保证。

### [Dynamic Perceiver v1](https://arxiv.org/html/2306.11248v1#S3)

New #494。§3 将分类早退头放在独立 latent 分支，双向交互但不直接用低层 backbone 特征分类。§4 Table 2 的同骨架有/无早退和放置位置对照说明训练目标会损伤最终特征；Figure 7 的平均 FLOPs 曲线与 TX2、桌面 CPU、GPU 的实测不是同一量尺。阈值来自独立训练切分，分类、检测结果各自计费，不能直接推理整条自回归路径。

### [Linguistically-Diverse Prompts v1](https://arxiv.org/html/2306.11372v1#S3)

New #551。§3–4 用多种高资源语言的合成配对作上下文示例，再生成目标语言同语或回译示例。Tables 1–3 的 LLM 翻译结果按语言方向、人工示例／自动构造区别报告，§4 Table 4 的低资源摘要是另外的 ROUGE-L 与模型评价；它们不是同分数或通用人工质量。分类、示例生成和后续模型调用均花资源，低资源语言与脚本切片仍须逐个验。

### [Improving Image Captioning Descriptiveness v1](https://arxiv.org/html/2306.11593v1#S4)

New #636。§3–4 先按图文分数排序，多模型候选取前两条给 LLM 合成；Table 2 的原参考指标有平或退，Figure 5 人评和 Table 3 描述长度衡量的是另一个目标。§5 Table 4 的 OFA 微调不等于一般预训练验证；更长与更丰富不能自动提高图像忠实度。排序、走多个 captioner 和融合都计费，不外推无额外训练的所有条件。

### [SinFusion v3](https://arxiv.org/html/2211.11743v3#A2.SS3)

Replace #973。只采用 v3 Appendix B.3 新增的单图比较：SinFusion 与 ConSinGAN 的 SIFID 为 0.110/0.072（低好）、NNFDIV 为 0.341/0.315（高好），是两目标的相反排序，不能用一个分数称全胜。旧单视频扩散和小摄像机运动的限制仍在；新消融及一图多样性不认作可控视频动力学。

### [Bootstrapped Representations in Reinforcement Learning v1](https://arxiv.org/html/2306.10171v1#S3)

New #83。§§3–4 的结论属于固定 policy 的表示：TD 在指定 cumulant 与采样下与转移不变子空间相关，MC 的最优线性读出按另一个目标取奇异方向；若转移对称且 cumulant 正交，结果可重合。复杂谱时作者不保证统一 TD 表示收敛。§5 Figure 6 的 FourRooms / sparse Mountain Car 预训练实例各平均 30 个 seed，不能证明换为任意非线性策略或强化微调也成立。把目标与最终消费者配对，不改已有 RL 学习基础。

### [A Universal Semantic-Geometric Representation for Robotic Manipulation v1](https://arxiv.org/html/2306.10474v1#S3)

New #204。§3 先经已校准的 RGB-D 几何把冻结视觉语义放到对应点，保持与几何分支同一抽样，再交策略。§4 Table 1 和 Fig. 4 把只用二维、仅几何和联合表示比较，并单验颜色／形状泛化；RLBench 与 Table 2 的实机多任务不同。相机对齐误差、不可见区域、语义错误及不同本体均限制读出，不证明通用控制或安全。

### [Graphically Structured Diffusion Models v3](https://arxiv.org/html/2210.11633v3#S4.SS1)

Replace #951。v3 的 Fig. 6 及 Appendix A/Table 2 将该组消融的维度从 v2 标的 16/16/8 改为 16/10/8；同页 Fig. 5 的缩放起点仍是 16/16/8，两图不能合在一个配置下解释。Appendix D 另给网络结构与掩蔽支持。保留同墙钟比较和有限样本范围；纠正的是归因用配置，不由附录再发论证新的通用稀疏核或任意图结构加速。

### [Intriguing Properties of Text-guided Diffusion Models v3](https://arxiv.org/html/2306.00974v3#A2.SS2)

Replace #1222。父版已有失效类别、同输入反侧和附录稳定性实验；v3 Appendix B.2/Fig. 8 增加「若干邻近生成也出现相似变形」的局部观察，不能说是独立随机单点特例，也不能推整个潜空间、模型或提示分布的失效率。此处只保版本变化及证据边界，不提供测试生成或复现操作；不写 Books。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言**：OpenAI Research、Google/DeepMind Publications、Meta FAIR、Qwen、DeepSeek、Moonshot、智谱、百度、MiniMax 缺各自可日切旧技术目录或具名可定日作者原件；Seed 只重开第 12 项的旧官方响应或精确 ID 与日期。各自实试方法及可接受材料见[来源核对](../_sources/daily-20230622/SOURCES.md#续跑来源核对)。独立 arXiv 分类档只有新原件时才重开其受影响主题，不重扫综合榜。腾讯仅在解除暂停后恢复。
- **已证窗外**：#82 的完整 CVF 正文至迟 05-22 已可见；#674 同家族作者事件在 06-20，见前一日报及来源记录。不扩大本窗，不改其他日期。

## 6. 复核

复核者：本轮主协调，非报告及实际书稿作者（[首批与 Wanda PRE/POST](../_sources/daily-20230622/FIRST_BATCH_REVIEW.md)；[第二批准入证据和四处写后](../_sources/daily-20230622/SECOND_EVIDENCE_REVIEW.md)；[其余证据、日期、来源与分层排除](../_sources/daily-20230622/FOLLOWUP_EVIDENCE_REVIEW.md)）。
结论：通过

已读回 FWER、指令鲁棒性 PDF 表号、HomeRobot 仿真／实测表号、CAR-A 身份及 DropCompute 归一化修正。59 家族的证据边界、五处 Books 写后、来源及外部保留条件均已按合同处置；排除按样本，不代全学科审阅。机器校验通过，只确认结构与可判定一致性。
