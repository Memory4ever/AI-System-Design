# Daily Research — 2023-05-26

**规范：** V3
**窗口：** 2023-05-25 ～ 2023-05-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T12:32:26+08:00

## 1. 结论

本窗验收 63 项：51 项首版、12 项重要修订；8 项具名更版保留排除或去重理由。检索到的工具文档不等可执行，单跳编辑读回不保证多跳；局部合成回读、域外置信代理与实际部署验收分开。Pre-LN 的零均值表示转换是唯一 Books 整合，已通过 Ch17 实际独立写后复核。分项独立回执与来源范围已汇齐，63 项不是全榜审阅量；外部档案限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 项按原时区过滤，窗内唯一 [Democratic inputs to AI](https://openai.com/index/democratic-inputs-to-ai/) 发布 `2023-05-25T07:00:00Z`；已读治理征集正文，非已验证的模型或系统变更 | 已检查 | 仅可见 News feed，不等完整机构史 |
| SRC-ANTHROPIC | [Research 精确日期 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)无直接捕获，05-27 后邻不能代本窗原目录 | 受阻 | 缺具 dateline 的研究档案 |
| SRC-GOOGLE-AI | [Google Atom 本窗](https://blog.research.google/feeds/posts/default?published-min=2023-05-24T16%3A00%3A00Z&published-max=2023-05-25T16%3A00%3A00Z&max-results=50)零；[Publications 后邻](https://web.archive.org/web/20230526222836id_/https://research.google/pubs/)实际晚于本窗；DeepMind 风险预警文章只做安全非操作性题摘/日期核验，最早档亦晚于窗 | 受阻 | Atom 不替代两个目录，未声称风险稿具可裁本窗日期；边界内容不恢复 |
| SRC-META-AI | [Newsroom 外围日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-24T00:00:00&before=2023-05-26T23:59:59&per_page=100&_fields=link,date,date_gmt,title)空；[旧 FAIR 回放](https://web.archive.org/web/20230524060553id_/https://ai.facebook.com/research/)早于本窗、只有精选而无日期队列 | 受阻 | 缺该窗可裁技术目录 |
| SRC-QWEN | [官方 Qwen](https://qwenlm.github.io/)和阿里云发布页精确日段 CDX 都为空 | 受阻 | 尚无本窗具可裁日期目录 |
| SRC-DEEPSEEK | [官方 DeepSeek](https://www.deepseek.com/)与 DeepSeek-LLM 仓精确日段 CDX 都为空 | 受阻 | 尚无本窗具可裁日期目录 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)与旧域 Blog、源 GitHub 精确日段 CDX 都为空 | 受阻 | 尚无本窗具可裁日期目录 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，不访问 | 受阻 | 待用户明确解除暂停 |
| SRC-ZAI | [ChatGLM 主分支日期 HTML](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-24&until=2023-05-26)重试 200；实际四个提交为北京 05-24，本窗零 | 受阻 | 指定分支不覆盖机构目录 |
| SRC-BYTEDANCE-SEED | [2023 公开年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客、US/CN 四组 11/0/0/0、至终页；一条当窗 `PublishDate=1684944000000`，MeLoDy。[独立日期核验](../_sources/daily-20230526/SEED_DATE_INDEPENDENT.md)确认作者项目精确 CDX 首个 200 在北京 05-26；旧 Seed 正文及作者仓无该切片回放。 | 受阻 | 当代年档字段不能证北京 05-25 当时可读，[精确 arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.15719)及原榜的北京 05-26 公告不变；后来的会议稿不回填。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 日期 HTML](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-24&until=2023-05-26)重试 200，`commitGroups=[]` | 受阻 | 指定分支不覆盖机构研究档 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://mimo.xiaomi.com/)公开 MiMo 模型线从 2025 开始 | 不适用 | 只限该模型线 |
| SRC-MINIMAX | [官方 Research Blog](https://www.minimax.io/blog)及中文、旧域首页精确日段 CDX 都为空 | 受阻 | 尚无可裁同期目录 |
| SRC-ARXIV | 两份[真实回放](../_sources/daily-20230526/DISCOVERY.md#来源窗与-arxiv-证据)均为 `announced Thu, 25 May 23`，唯一 968 项、有序一致，New/Cross/Replace 为 614/77/277；同窗辅助 DataCite 为 1,060、四页。按来源清单做主题筛选、具名题摘及确版/更版取证，停止范围见[作者交接](../_sources/daily-20230526/AUTHOR_TAIL_HANDOFF.md)。 | 已检查 | 只限已列 CS 主题与具名排除；不逐篇读全榜，不从登记量推出论文首发或无遗漏。 |

## 3. 候选与判断

下表为当前已经完成作者证据的本窗事件。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Making Large Language Models Better Reasoners with Step-Aware Verifier v3](https://arxiv.org/pdf/2206.02336v3) | 2023-05-25 | 重要修订：新增按最终正确性分层的人评步骤分析，识别步骤质量和终答准确率方向可异；不重复评分 | 深入完成 | 仅报告：有限筛选对照，不证明验证器独立正确或终答获益 |
| [Dissecting Transformer Length Extrapolation via The Lens of Receptive Field Analysis v2](https://arxiv.org/pdf/2212.10356v2) | 2023-05-25 | 重要修订：训练长度加到覆盖模型该配置的有效感受野后，新增受限 shifted ALiBi 的稳定性对照；不重复评分 | 深入完成 | 仅报告：局部困惑度反证；不改 Ch13 对训练窗、数值和回读分验的要求 |
| [Chameleon: Plug-and-Play Compositional Reasoning with Large Language Models v2](https://arxiv.org/pdf/2304.09842v2) | 2023-05-25 | 重要修订：在已生成工具程序中禁用模块得到不同题套的退化幅度；不重复评分 | 深入完成 | 仅报告：受限诊断，不证明对所有工作流的必要性、调度最优或授权 |
| [DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining v2](https://arxiv.org/pdf/2305.10429v2) | 2023-05-25 | 重要修订：同一数据集按不同 proxy 规模形成不同配比，新增它们的轨迹/具体权重；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 代理规模和目标数据再验](../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测) |
| [DSEE: Dually Sparsity-embedded Efficient Tuning of Pre-trained Language Models v3](https://arxiv.org/pdf/2111.00160v3) | 2023-05-25 | 重要修订：新增候选适配尺寸消融与同骨干方法对照；不重复评分 | 深入完成 | 仅报告：GLUE 精度/参数取舍不证明剪枝部署收益 |
| [MatCha: Enhancing Visual Language Pretraining with Math Reasoning and Chart Derendering v2](https://arxiv.org/pdf/2212.09662v2) | 2023-05-25 | 重要修订：切 ChartQA 技能与错误分母，发现属性识别仍落后；不重复评分 | 深入完成 | 仅报告：小样本类别诊断，不隔离预训练、分辨率或模型规模的净因果 |
| [DePlot: One-shot visual language reasoning by plot-to-table translation v2](https://arxiv.org/pdf/2212.10505v2) | 2023-05-25 | 重要修订：新报告恢复结构度量的人评相关、下游基准差异与丢属性反例；不重复评分 | 深入完成 | 仅报告：证据只支持两个受测基准与原评价流程，不证明线性表保真 |
| [Optimizing DDPM Sampling with Shortcut Fine-Tuning v3](https://arxiv.org/pdf/2301.13362v3) | 2023-05-25 | 重要修订：加入同源 DDPM 下 DDIM 系列的固定 NFE 对照；不重复评分 | 深入完成 | 仅报告：CIFAR10 采样质量/附加训练差别，不给真实硬件总成本排序 |
| [TextDiffuser: Diffusion Models as Text Painters v2](https://arxiv.org/pdf/2305.10855v2) | 2023-05-25 | 重要修订：把新增的长文本布局失败与原小字 VAE 损失分开；不重复评分 | 深入完成 | 仅报告：作者展示的局部失败，不推出全长度频率或所有生成器固有边界 |
| [Decoder Tuning: Efficient Language Understanding as Decoding v2](https://arxiv.org/pdf/2212.08408v2) | 2023-05-25 | 重要修订：增加不同可读接口底座以及三同类情感任务的迁移对照；不重复评分 | 深入完成 | 仅报告：有限句级任务/shot，未证通用黑盒能力或同训练/接口成本 |
| [What Are You Token About? Dense Retrieval as Distributions Over the Vocabulary v2](https://arxiv.org/pdf/2212.10380v2) | 2023-05-25 | 重要修订：词表投影揭示训练前后共享词覆盖差异且词项补强新测 BEIR/MTEB；不重复评分 | 深入完成 | 仅报告：离线词项代理和同量尺检索变化不证内部因果或端到端检索成本 |
| [Evidence of Meaning in Language Models Trained on Programs v2](https://arxiv.org/pdf/2305.11169v2) | 2023-05-25 | 重要修订：更多相同语法、替代语义标签及 trace 深度分层，约束 probe 归因；不重复评分 | 深入完成 | 仅报告：有限 Karel 网格程序与探针，不推出一般程序语义或可执行正确性 |
| [Gorilla: Large Language Model Connected with Massive APIs v1](https://arxiv.org/pdf/2305.15334v1) | 2023-05-25 | 把正确 API 文档与弱召回分开，静态匹配只见已定义调用子树；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 工具资产与文档更新](../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新)，检索、参数/AST 与真实执行分验 |
| [Enabling Large Language Models to Generate Text with Citations v1](https://arxiv.org/pdf/2305.14627v1) | 2023-05-25 | 将回答覆盖与句/引文两种支持分母分开，显示引用指标也有捷径；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 答案覆盖、引用支持与来源信用](../../../../books/part-07-agent/76-rag.md#答案覆盖引用支持与来源信用分别验收)已分量尺与证据来源 |
| [MQUAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions v1](https://arxiv.org/pdf/2305.14795v1) | 2023-05-25 | 单跳编辑成功不保证依赖事实的问题可答，外置迭代干预改变访问权限；3+2+2=7 | 深入完成 | 仅报告：局部 GPT-J 多跳编辑压力测试，不能用异模型/权限结果统签编辑方式 |
| [Reasoning with Language Model is Planning with World Model v1](https://arxiv.org/pdf/2305.14992v1) | 2023-05-25 | 搜索把生成候选动作、想象后继状态和奖励选择分开，预测不获真实状态权限；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 学到的 Transition 不能提交环境事实](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实) |
| [Barkour: Benchmarking Animal-level Agility with Quadruped Robots v1](https://arxiv.org/pdf/2305.14654v1) | 2023-05-25 | 将受控赛道完成度、连续技能切换、速度及失败分开；2+2+2=6 | 标准完成 | 仅报告：单硬件/赛道与不同策略输入，非真实环境泛化或安全认定 |
| [Adapting Language Models to Compress Contexts v1](https://arxiv.org/pdf/2305.14788v1) | 2023-05-25 | 分块产生连续软提示，允许离线复用，匹配读取吞吐时仍有原文基线反超；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 压缩表示的信息交接](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)，已区分摘要、增长 slots、制备与回读 |
| [FLAN-MOE: Scaling Instruction-Finetuned Language Models with Sparse Mixture of Experts v1](https://arxiv.org/pdf/2305.14705v1) | 2023-05-25 | 把多任务指令阶段与单任务微调作为 MoE 效果的不同条件；2+2+2=6 | 标准完成 | 仅报告：局部组合/训练任务与作者 FLOPs 比较，不证生产成本 |
| [Trusting Your Evidence: Hallucinate Less with Context-aware Decoding v1](https://arxiv.org/pdf/2305.14739v1) | 2023-05-25 | 同模型有/无证据两次打分，提升参数先验冲突时的上下文影响；2+2+2=6 | 标准完成 | 仅报告：对人为冲突与指定可信文本的局部观察，不把上下文当真值或实测服务预算 |
| [Revisiting Parallel Context Windows: A Frustratingly Simple Alternative and Chain-of-Thought Deterioration v1](https://arxiv.org/pdf/2305.15262v1) | 2023-05-25 | 普通加权集成接近并行窗口分类结果，少样例跨窗口 CoT 却崩退；3+2+2=7 | 深入完成 | 仅报告：两模型下应用和提示的具体反证，不把它推广到任意联合长上下文模型 |
| [Pre-RMSNorm and Pre-CRMSNorm Transformers: Equivalent and Efficient Pre-LN Transformers v1](https://arxiv.org/pdf/2305.14858v1) | 2023-05-25 | 保持零均值残差时用 `d−1` 个坐标表达原空间；必须同改消费者与数值路径；3+2+2=7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 Norm 的代数约束与转换边界](../../../../books/part-02-model/17-transformer-layer.md#norm-的代数约束与转换边界)，实际 POST 通过 |
| [Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback v1](https://arxiv.org/pdf/2305.14975v1) | 2023-05-25 | 语言报分、输出条件概率和 selective coverage 的排序/校准作用可不同；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 verbalized confidence 与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#verbalized-confidence-必须与答案生成解耦并校准相对顺序)，本作的同次提示对照不替换独立置信读口 |
| [READ: Recurrent Adaptation of Large Transformers v1](https://arxiv.org/pdf/2305.15348v1) | 2023-05-25 | 冻结主干只做前向，回传限制在读逐层状态的独立 RNN；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 QLoRA 与独立旁路](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，冻结权重与去主干反传已分别解释 |
| [Winner-Take-All Column Row Sampling for Memory Efficient Adaptation of Language Model v1](https://arxiv.org/pdf/2305.15265v1) | 2023-05-25 | 保持完整前向，用部分激活近似反向并支撑不同的训练峰值与吞吐解；3+2+2=7 | 深入完成 | 仅报告：具体行列采样策略的误差和硬件测量，不能把少乘加等同实际整步更快或通用无偏 |
| [Solving Diffusion ODEs with Optimal Boundary Conditions for Better Image Super-Resolution v1](https://arxiv.org/pdf/2305.15357v1) | 2023-05-25 | 固定 SR 模型和 DDIM 步数对比起点，显示特定退化条件下的重建指标变化；2+2+2=6 | 标准完成 | 仅报告：参考集选择带来额外费用和条件依赖，未证明通用噪声或最优采样 |

| [NeuralMatrix: Moving Entire Neural Networks to General Matrix Multiplication for Efficient Inference v1](https://arxiv.org/pdf/2305.14405v1) | 2023-05-25 | 将非线性映射为分段 GEMM 以重用硬件，精度不能用平均掩盖；2+2+2=6 | 标准完成 | 仅报告：45nm 设计模拟与现有硬件实测不同 |
| [NAIL: Lexical Retrieval Indices with Efficient Non-Autoregressive Decoders v1](https://arxiv.org/pdf/2305.14499v1) | 2023-05-25 | 离线预计算词项表示，在线无 query encoder；2+2+2=6 | 标准完成 | 仅报告：索引构建、固定候选和在线排序分开 |
| [Sources of Hallucination by Large Language Models on Inference Tasks v1](https://arxiv.org/pdf/2305.14552v1) | 2023-05-25 | 把模型先验判真与当前前提实际支持分层；2+2+2=6 | 标准完成 | 仅报告：合成 NLI 错分不代自然幻觉率或训练成员资格 |
| [From Characters to Words: Hierarchical Pre-trained Language Model for Open-vocabulary Language Understanding v1](https://arxiv.org/pdf/2305.14571v1) | 2023-05-25 | 局部字符计算和跨词全局依赖各走不同路径；2+2+2=6 | 标准完成 | 仅报告：依赖词段与扰动训练，不外推语种或计算净收益 |
| [UniChart: A Universal Vision-language Pretrained Model for Chart Comprehension and Reasoning v1](https://arxiv.org/pdf/2305.14761v1) | 2023-05-25 | 分出图元/数据读取和高层问答两组目标；2+2+2=6 | 标准完成 | 仅报告：局部图表数据及预训/微调协议 |
| [SSD-2: Scaling and Inference-time Fusion of Diffusion Language Models v1](https://arxiv.org/pdf/2305.14771v1) | 2023-05-25 | 在相同步与词表中混合扩散解码器读出，绕过单一模型取舍；2+2+2=6 | 标准完成 | 仅报告：受测模型权重及 LLM judge，非事实验证 |
| [Estimating Large Language Model Capabilities without Labeled Test Data v1](https://arxiv.org/pdf/2305.14802v1) | 2023-05-25 | 迁移跨任务训练的置信读口以估计未标集的聚合正确率；2+2+2=6 | 标准完成 | 仅报告：误差对照非线上逐样本校准或无监督 |
| [Large Language Model Distillation Doesn't Need a Teacher v1](https://arxiv.org/pdf/2305.14864v1) | 2023-05-25 | 截断后同继承状态比较纯 LM 续训与在线教师；2+2+2=6 | 标准完成 | 仅报告：继承权重及相同后训练预算的收益/反退 |
| [Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning v1](https://arxiv.org/pdf/2305.14909v1) | 2023-05-25 | 模型造候选域、人工与验证器修正和外部搜索三方分开；2+2+2=6 | 标准完成 | 仅报告：普通仿真域的可满足性，不证明现实正确 |
| [Discriminator-Guided Multi-step Reasoning with Language Models v1](https://arxiv.org/pdf/2305.14934v1) | 2023-05-25 | 训练步骤打分进入候选选择，保同底座单路/自一致的反侧；2+2+2=6 | 标准完成 | 仅报告：普通算术和所测打分、生成与搜索预算 |
| [Focus Your Attention (with Adaptive IIR Filters) v1](https://arxiv.org/pdf/2305.14952v1) | 2023-05-25 | 历史控制的滤波系数加局部注意力，按模型配置读回；2+2+2=6 | 标准完成 | 仅报告：固定小模型合成任务，不排共享 Ch22 章位 |
| [Prompt position really matters in few-shot and zero-shot NLU tasks v1](https://arxiv.org/pdf/2305.14493v1) | 2023-05-25 | 同词提示与读出改变插入位置，区分位置敏感性和有效调参；2+2+2=6 | 标准完成 | 仅报告：受测 NLU 模板，不用测试集极值定部署位置 |
| [Self-Checker: Plug-and-Play Modules for Fact-Checking with Large Language Models v1](https://arxiv.org/pdf/2305.14623v1) | 2023-05-25 | 将文档可获得与句级证据筛选/判分分开；2+2+2=6 | 标准完成 | 仅报告：FEVER 的给定证据诊断，不作真实检索或通用查证保证 |
| [T1: Scaling Diffusion Probabilistic Fields to High-Resolution on Unified Visual Modalities v1](https://arxiv.org/pdf/2305.14674v1) | 2023-05-25 | 视图局部坐标采样和视图噪声共同改变生成质量与估算开销；2+2+2=6 | 标准完成 | 仅报告：小视频联合消融，非单因素或实机吞吐 |
| [Fusion-in-T5: Unifying Document Ranking Signals for Improved Information Retrieval v1](https://arxiv.org/pdf/2305.14685v1) | 2023-05-25 | 候选交互和上游分数是两种排序信号，融合过早也可反退；2+2+2=6 | 标准完成 | 仅报告：固定候选的 MS MARCO 排序，不签端到端检索费用 |
| [Cheap and Quick: Efficient Vision-Language Instruction Tuning for Large Language Models v1](https://arxiv.org/pdf/2305.15023v1) | 2023-05-25 | 分别核新视觉读口和联合更新对受测评价的差额；2+2+2=6 | 标准完成 | 仅报告：ScienceQA 有限配置，保模型规模标签不一致 |
| [SELF-ICL: Zero-Shot In-Context Learning with Self-Generated Demonstrations v1](https://arxiv.org/pdf/2305.15035v1) | 2023-05-25 | 自产示例与伪标签额外付费，需保同模型按任务升降；2+2+2=6 | 标准完成 | 仅报告：普通 BBH 任务与给定调用流程，不等新真值 |
| [DiffBlender: Scalable and Composable Multimodal Text-to-Image Diffusion Models v1](https://arxiv.org/html/2305.15194v1#A2.T3) | 2023-05-25 | 固定 box-only 读取时，分阶段扩条件的局部服从和分布量尺方向不同；2+2+2=6 | 标准完成 | 仅报告：普通物体布局和指定训练人口，不签组合无冲突 |
| [Optimal Linear Subspace Search: Learning to Construct Fast and High-Quality Schedulers for Diffusion Models v1](https://arxiv.org/pdf/2305.14677v1) | 2023-05-25 | 预先用参考去噪轨迹拟合有限步调度，须绑定模型和参考生成器；2+2+2=6 | 标准完成 | 仅报告：同参考的少步 FID，不等实机服务收益 |
| [Can Transformers Learn to Solve Problems Recursively? v1](https://arxiv.org/pdf/2305.14699v1) | 2023-05-25 | 受控输入与输出检查可识别一个有界递归捷径的失败分支；2+2+2=6 | 标准完成 | 仅报告：特定合成函数和失败子集，不认普遍验证 |
| [Improving Language Models with Advantage-based Offline Policy Gradients v1](https://arxiv.org/pdf/2305.14718v1) | 2023-05-25 | 同离线文本利用奖励/优势重权，而非再与环境交互；2+2+2=6 | 标准完成 | 仅报告：代理误差、行为策略和离线数据边界 |
| [BLIP-Diffusion: Pre-trained Subject Representation for Controllable Text-to-Image Generation and Editing v1](https://arxiv.org/html/2305.14720v1#S4.SS2) | 2023-05-25 | 预训练的参考条件与针对普通对象的少步适配分开；2+2+2=6 | 标准完成 | 仅报告：不作身份能力、同质量净加速或部署结论 |
| [Bi-Drop: Generalizable Fine-tuning for Pre-trained Language Models via Adaptive Subnetwork Optimization v1](https://arxiv.org/pdf/2305.14760v1) | 2023-05-25 | 从不同 dropout 子网络估梯度稳定性，再选本步进入优化器的梯度分量；2+2+2=6 | 标准完成 | 仅报告：训练梯度掩码不保证权重冻结，不是推理剪枝或显存降低 |
| [Measuring the Knowledge Acquisition-Utilization Gap in Pretrained Language Models v1](https://arxiv.org/pdf/2305.14775v1) | 2023-05-25 | 只在模型先能作答的普通事实上再审任务消费与域外失败；2+2+2=6 | 标准完成 | 仅报告：模型条件化的测量人口，不判语料成员或绝对知识量 |
| [Large Language Models are In-Context Semantic Reasoners rather than Symbolic Reasoners v1](https://arxiv.org/pdf/2305.14825v1) | 2023-05-25 | 普通逻辑任务改变语义相容性时答案质量可变，反证仅限原协议；2+2+2=6 | 标准完成 | 仅报告：不同提示/表面形态的受限诊断，不宣判一般算法 |
| [PURR: Efficiently Editing Language Model Hallucinations by Denoising Language Model Corruptions v1](https://arxiv.org/pdf/2305.14908v1) | 2023-05-25 | 已检证据的文字编辑分开测证据支持代理和原文字符保留代理；2+2+2=6 | 标准完成 | 仅报告：有限良性问答，不作上游检索或事实认证 |
| [An Efficient Multilingual Language Model Compression through Vocabulary Trimming v1](https://arxiv.org/pdf/2305.15020v1) | 2023-05-25 | 词表裁剪的时机改变部署产物与后续适配条件；2+2+2=6 | 标准完成 | 仅报告：指定语言和词表资产，不当主干剪枝或免下游训练 |
| [EmbodiedGPT: Vision-Language Pre-Training via Embodied Chain of Thought v1](https://arxiv.org/pdf/2305.15021v1) | 2023-05-25 | 计划约束视觉特征读出，控制策略产生动作，模拟任务成功率验收；2+2+2=6 | 标准完成 | 仅报告：限定模拟、示范数量和训练条件 |
| [SMARTTRIM: Adaptive Tokens and Parameters Pruning for Efficient Vision-Language Models v1](https://arxiv.org/pdf/2305.15033v1) | 2023-05-25 | 内容相关裁剪的 FLOPs、单请求墙钟和任务读数可反向；2+2+2=6 | 标准完成 | 仅报告：受测两骨干和单实例 CPU，不推生产速度 |
| [Understanding Arithmetic Reasoning in Language Models using Causal Mediation Analysis v1](https://arxiv.org/pdf/2305.15054v1) | 2023-05-25 | 普通算术的定点因果读出分有用变化和破坏性噪声；2+2+2=6 | 标准完成 | 仅报告：GPT-J/Pythia 受控短题，不声称定位唯一机制 |
| [Meta-Learning Online Adaptation of Language Models v1](https://arxiv.org/pdf/2305.15076v1) | 2023-05-25 | 根据读后问答训练文档级 token 更新权重，与外置记忆分开；2+2+2=6 | 标准完成 | 仅报告：模拟文本流与变化权重，不证明一般遗忘被消除 |
| [Cream: Visually-Situated Natural Language Understanding with Contrastive Reading Model and Frozen Large Language Models v1](https://arxiv.org/pdf/2305.15080v1) | 2023-05-25 | 视觉与 OCR 辅助读口分别影响冻结 LLM 可消费的证据；2+2+2=6 | 标准完成 | 仅报告：富文字图像，保辅助条件的退化与额外处理 |
| [Fourier Transformer: Fast Long Range Modeling by Removing Sequence Redundancy with FFT Operator v1](https://arxiv.org/pdf/2305.15099v1) | 2023-05-25 | 用频域压缩序列表示并恢复读出口，不等选择原文 token；2+2+2=6 | 标准完成 | 仅报告：LRA 计时与 Fourier-BART 质量各自核验 |
| [LMs with a Voice: Spoken Language Modeling beyond Speech Tokens v1](https://arxiv.org/pdf/2305.15255v1) | 2023-05-25 | 文本读出与连续谱预测共同训练，但音质与语言续写量尺分开；2+2+2=6 | 标准完成 | 仅报告：普通语音评价代理，不采身份或声音复制能力 |
| [Enhancing Retrieval-Augmented Large Language Models with Iterative Retrieval-Generation Synergy v1](https://arxiv.org/pdf/2305.15294v1) | 2023-05-25 | 用完整中间回答刷新整轮检索，迭代并非每次都增益；2+2+2=6 | 标准完成 | 仅报告：固定资料、评分器与读入预算的普通 QA |
| [A Tale of Two Features: Stable Diffusion Complements DINO for Zero-Shot Semantic Correspondence v1](https://arxiv.org/pdf/2305.15347v1) | 2023-05-25 | 融合两路特征可提高匹配命中，但平滑度不一定更好；2+2+2=6 | 标准完成 | 仅报告：普通物体点对应；零样本不等无预训或同成本 |
| [LayoutGPT: Compositional Visual Planning and Generation with Large Language Models v1](https://arxiv.org/pdf/2305.15393v1) | 2023-05-25 | 可见布局中间表示和图像结果有不同检测分母；2+2+2=6 | 标准完成 | 仅报告：有限二维场景与固定渲染器，不验证三维物理 |

## 4. 证据与知识整合

### [Making Large Language Models Better Reasoners with Step-Aware Verifier v3](https://arxiv.org/pdf/2206.02336v3)

Replace #725。[v2](https://arxiv.org/pdf/2206.02336v2) 已有候选采样、步骤验证和终答表 6。v3 §6.3／图 5–6 新对 code-davinci-002 的 GSM8K 200 题做单盲人评，采三个候选终答同对或同错的两组，各 100 题，并区别全路径分数、步骤分数与随机路径。正确组从全路径转步骤排序，含多余步骤的路径比例由 31% 降到 20%；错误组仍存在比全路径选出的正确步骤更少的样本（17%），不等全部错误位置被修复。同时表 6 的相同模型 GSM8K final accuracy 为 82.3→81.5。这个筛样只支持局部步骤分析，不是未滤数据的错误率、校准或同花费推理收益。

### [Dissecting Transformer Length Extrapolation via The Lens of Receptive Field Analysis v2](https://arxiv.org/pdf/2212.10356v2)

Replace #788。[v1](https://arxiv.org/pdf/2212.10356v1) 表 3 在训练长度 1024 时，显式 `w=160` 可稳定，而 shift `∆=6` 的 ALiBi 在 8192 上 arXiv/OpenWebText2 困惑度 39.4/169。v2 §5.2 表 2 对后一配置把训练长度增至 2048，同测试长度为 6.2/19.9；显式窗口一列仍是训长 1024，不把两者说成等训练预算的击败。表仅说明这个具体位置偏置与训练支持的组合缓解平均 loss 爆涨；测试深处的独立事实回读、真实部署精度及成本另验，训练窗不是安全授权。

### [Chameleon: Plug-and-Play Compositional Reasoning with Large Language Models v2](https://arxiv.org/pdf/2304.09842v2)

Replace #873。[v1](https://arxiv.org/pdf/2304.09842v1) 计划、模块清单和总结果已存在；v2 §5.2 表 5 对 ChatGPT 及报告所述 500 测试样本，在生成好的普通问答/表格题程序中禁用模块。知识检索在 ScienceQA/TabMWP 的得分分别变动 -7.8/-2.2，TabMWP 的表格 verbalizer 仅 -0.2；任务和模块不是都同强。该实验不给去模块后重新规划策略的比较，也未配平模型和调用成本，不能由局部去项决定任意环境中模块必需。

### [DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining v2](https://arxiv.org/pdf/2305.10429v2)

Replace #911。[v1](https://arxiv.org/pdf/2305.10429v1) 已有 280M/1B 等小代理的效果以及 8B 目标模型评价；v2 附录图 8 和表 8 新公开具体轨迹、最终域权。由 280M 换 1B 时，Pile-CC 0.6057→0.1199，OpenWebText2 0.1019→0.3289，已不是同一 Web 来源的主导配方。训练早期变化明显；图中的 EMA 是可视化，不是把目标模型换成在线加权，也不能当 50k 可安全早停的验证。没有证明唯一最优，也不将代理额外训练成本销掉；Ch27 已说明代理尺度改变需对照目标尺度及域留出。

### [DSEE: Dually Sparsity-embedded Efficient Tuning of Pre-trained Language Models v3](https://arxiv.org/pdf/2111.00160v3)

Replace #706。[v2](https://arxiv.org/pdf/2111.00160v2) 已有训练和部署剪枝的框架；v3 表 12 引入逐尺寸的 GLUE 消融，最优尺寸随任务变化：STS-B 与 QNLI 为 16，MRPC 为 32，表 13 加同 RoBERTa-large 的 MAM 比较。报告 70% 的 DSEE、100% 的 MAM/LoRA 是总参数比例口径，QNLI 上 94.4 对 94.7/94.8，RTE 上 84.9 对 80.4/85.2，不能说低比例稳定更强或同线上计算。没有以这张质量表证稀疏 kernel、总显存或尾延迟。

### [MatCha: Enhancing Visual Language Pretraining with Math Reasoning and Chart Derendering v2](https://arxiv.org/pdf/2212.09662v2)

Replace #786。[v1](https://arxiv.org/pdf/2212.09662v1) 已有图表反渲染和数学监督；v2 §5.2、图 2 在 ChartQA 两子集抽 100 问，去 7 项标注错误后，可重叠分类中图表属性只约 7.5%，且 MatCha 在该类不及 588 分辨率 PaLI，即使数值和抽取更强。另独立抽 100 个 MatCha 错误，排除 21 个标注错误，不能把这两个不同条件分母拼成自然错误比例。保留需要独立测颜色、形状或位置的反证，不归因于某单一预训练目标。

### [DePlot: One-shot visual language reasoning by plot-to-table translation v2](https://arxiv.org/pdf/2212.10505v2)

Replace #792。[v1](https://arxiv.org/pdf/2212.10505v1) 已提出 RMSF1 和图→表→问答流程；v2 §3 新查与人评的对照，表 1 的 Pearson r 为 RNSS 0.46、RMSF1 0.87，限该表格评估样本与量尺。表 5 的 FlanPaLM+Codex 合并分支在 ChartQA 均分 79.3 高于 MatCha 64.2，却在 PlotQA 均分 66.6 低于 91.5，且追加了语言/普通算术程序采样预算，不是同成本。表 7 明示颜色丢失导致碰巧答对；结构映射相关性、表格可消费和完整视觉证据须分开。

### [Optimizing DDPM Sampling with Shortcut Fine-Tuning v3](https://arxiv.org/pdf/2301.13362v3)

Replace #811。[v2](https://arxiv.org/pdf/2301.13362v2) 已讨论随机 DDPM 与确定性 DDIM，v3 附录 E 表 4 给同一个 CIFAR10 预训 DDPM、同为 10 NFE 的 SFT-PG／DPM-Solver FID 2.28／4.70；在 8 NFE 两种需附加训练的方法是 2.64／2.57，差额不总同向。NFE 仅是 score 调用次数，随机和确定性路径及额外训练不相同；不同 GPU／TPU 训练时间不能直接排序，不作任意数据域或生产速度主张。

### [TextDiffuser: Diffusion Models as Text Painters v2](https://arxiv.org/pdf/2305.10855v2)

Replace #913。[v1](https://arxiv.org/pdf/2305.10855v1) 附录已展示低分辨率小字在 VAE 路径中损失；v2 附录 Q 新举长文本、多关键词时布局模型字序混乱的失败。前者是压缩表示的细节问题，后者发生在生成所消费条件的上游。两类反例需用不同的排查路径，不能由 OCR 均分或更强采样器判已消除；原文没有给该类失败的自然发生率或统一最长文本阈值。

### [Decoder Tuning: Efficient Language Understanding as Decoding v2](https://arxiv.org/pdf/2212.08408v2)

Replace #784。[v1](https://arxiv.org/pdf/2212.08408v1) 已有 DecT 原型、标签词读出和 T5 规模比较。v2 §5.2/Table 6 新报告 10B CPM-Bee 的任务平均：零样本 61.9、16-shot 82.4、256-shot 85.6，原文标 5 seeds；不能当相同监督量下更强的架构或减训练比较。Appendix B/Fig. 5 只在同为情感分类的 IMDB/SST2/Yelp 迁移已训练的解码器，保持任务范围限制。它说明一种可访问模型分数的黑盒模型用法，接口如果不提供同一组分数未证可直接复用，也没有按相同训练/服务账比较整链。

### [What Are You Token About? Dense Retrieval as Distributions Over the Vocabulary v2](https://arxiv.org/pdf/2212.10380v2)

Replace #789。[v1](https://arxiv.org/pdf/2212.10380v1) 已有 MLM 词表投影、token amnesia 和五个 QA 数据集 top-20 读数，不将旧 lexical enrichment 重计。v2 §5.1/Fig. 3 在 NQ dev 去停用词/标点，DPR query/passage 的 top-20 共享词覆盖为 63%/53%，未训 BERT 参照为 16%/8%；对一个投影读口的训练关联，不是召回因果。v2 §6.3/Table 3 新 BEIR/MTEB，S-MPNet 经 enrichment 的 nDCG@10 从 43.1/44.6 到 44.1/45.7；DPR 增后在两者仍低于 BM25，不把局部增量说成普遍取代。另有词项富化、调参、索引和运行开销，§Limitations 的模型/对比训练边界不省。

### [Evidence of Meaning in Language Models Trained on Programs v2](https://arxiv.org/pdf/2305.11169v2)

Replace #919。[v1](https://arxiv.org/pdf/2305.11169v1) §4/Fig. 5 已把原模型状态保持不变，换替代语义标签重新训练 probe；不是干预模型执行。v2 App. B.1/Fig. 8 加保持操作符 token 分布的替代置换，原语义对当前/过去状态读出更好，两步以后的 Shift 对照差距则较小。App. B.2/Fig. 9–10 中替代标签在 trace 深度大于一时接近随机，不能用可拟合首状态证明探针负责整个语义推导。只证受控 Karel 网格、训练数据与探针定义下的读出差异，不将替代标签分数、一般解释忠实度和真实执行后的程序正确性混为一谈。

### [Gorilla: Large Language Model Connected with Massive APIs v1](https://arxiv.org/pdf/2305.15334v1)

New #573。§3.3 的 AST 只匹配普通模型加载调用中指定的函数、库/模型等参数；并非每个可选参数都查，更未实际运行参考 API。§4.1/Tables 1–2 的检索感知 Gorilla 在 Torch Hub 上，BM25/GPT-Index/正确文档 oracle 分别为 40.32/61.82/67.20；59.13 是另一个无检索微调分支的 zero-shot 基线；不能把 oracle 的回收量算成实际目录性能。Fig. 6 是选定的文档替换示例，不是开放目录或接口升级回归。检索、参数合同和 executor 各验；Ch78 现文已区分文档、AST 与实际行为，保本历史读数于日报。

### [Enabling Large Language Models to Generate Text with Citations v1](https://arxiv.org/pdf/2305.14627v1)

New #138。§3.2–3.4 的 correctness、句级引用召回和逐引文 precision 不共享分母：一句多引文可联合支持，单个只供部分信息的引文仍可能被自动指标不当地判无关。复制最相关段落可令引文分很高，却未回答完整。§5.3 的 gold passage 对照仍有漏答；§6 从 ASQA/ELI5 抽样、比较所列系统的人评，支持特定 TRUE/NLI 读数与人评关系，不验所有主张、引用对生成的因果效应或站点可信。重排会增加多次生成与评分；Ch76 已分离这些验收责任。

### [MQUAKE: Assessing Knowledge Editing in Language Models via Multi-Hop Questions v1](https://arxiv.org/pdf/2305.14795v1)

New #256。§3–4/Table 3 的反事实链要求修改事实和链末回答都正确，主实验抽 3,000 题，2–4 跳各 1,000。GPT-J 的 MEMIT 逐编辑／整实例读回为 97.4%／94.0%，但 Base→MEMIT 的不带 CoT 多跳是 43.4→8.1，带 CoT 为 42.1→12.3。§5/Table 5 同 GPT-J 的 MeLLo 以显式编辑记忆、逐步检索并检查冲突，和仅靠参数读出不是同等信息/调用条件；更强模型的结果又改变底座。证据支持按依赖链验收，不证明权重未改变即不失真、同资源必胜或任意同时写入一致。

### [Reasoning with Language Model is Planning with World Model v1](https://arxiv.org/pdf/2305.14992v1)

New #376。§3 拆开候选动作、模型给的后继状态与搜索奖励；数学题中的后继状态是中间变量，不是外部观测。§4.2/Table 2、Fig. 5 的 GSM8K 中普通 CoT 29.4、十路自一致 46.8、RAP 十次迭代 48.6、其聚合 51.6；十条路径与十次树展开并非相同 token/调用成本。模型多角色复用也不产生独立的校验者，早期估计错可传播；不授真实环境执行。Ch79 已分隔预测、排序与外部事实提交。

### [Barkour: Benchmarking Animal-level Agility with Quadruped Robots v1](https://arxiv.org/pdf/2305.14654v1)

New #153。§VI/Table III 的自定义小型实物平台中，专用组合与蒸馏出的统一策略分数分别 0.77±0.064、0.73±0.062（标准差），耗时 24.6±1.1 与 25.8±1.6 秒。统一策略不直接收到障碍类型，作者观察交接较顺滑，但并非在相同导航和提示权限下只换控制网络。专用组正文 71 次，图 8 说明 70 次，两处分母不合并；统一组 19 次。赛道完成度、速度、跌倒与再试分报，不能把赛道成绩或作者展示作为任意地形安全认证。

### [Adapting Language Models to Compress Contexts v1](https://arxiv.org/pdf/2305.14788v1)

New #250。§3 在段后加摘要位置，以其连续向量作后段 soft prompt，保留前段摘要会令提示随段数变长；训练对未来 token 做 LM loss，OPT-2.7B 的初始量测配置在两次压缩后停止跨段梯度。§4.1/Table 1 的训练、前段长度与 RMT/全注意力对照有各自容量；§5/Table 4 中 50 摘要向量在部分 ICL 任务增益，BoolQ 则从 zero-shot 60.2 到 55.8。§6.1/Table 5 单 A100 无 batching，原文 512-token 的 top-1 REPLUG 与 top-10 fused summaries 吞吐约相同（18／17 examples/s），PPL 改善 6.65%／4.59%；摘要预计算、索引及驻留并未包含在那一吞吐。现 Ch22 已有段摘要、增长、离线接口及原文回读，保反侧于报告。

### [FLAN-MOE: Scaling Instruction-Finetuned Language Models with Sparse Mixture of Experts v1](https://arxiv.org/pdf/2305.14705v1)

New #192。§3 将多任务指令阶段和直接下游任务微调分看；Table 1 的 FLAN-ST32B 和 FLAN-PaLM62B 在持出 MMLU direct 为 65.4/59.6，作者每 token 算量 32.1/91.6 GFLOPs；ST32B 是配置名，同版正文与 Table 1 的总参数口径冲突，不采用名称数字作总量，也不视为同预训练、同路由或等预算；表内 Reasoning/QA 是 held-in，不并入持出结论。§4.1 的辅助损失在 ECBASE 与 STBASE 方向可以相反，不能从案例签通用路由配方，也未报告同硬件/并发的 serving 成本。

### [Trusting Your Evidence: Hallucinate Less with Context-aware Decoding v1](https://arxiv.org/pdf/2305.14739v1)

New #219。§2.2 用同模型的有上下文与仅问题/已生成前缀两路 logits 加权差，不是直接改变底座参数；§3–4/Table 3 的 OPT-13B 标准 NQ 29.2→32.2，而修改证据的 NQ-SWAP 18.8→36.9。两类分别采用作者所述权重设置，说明在受控冲突设定可更跟随上下文，并非判断上下文真伪。所测摘要 factuality 也是任务评分，不是外部事实审计。需要第二路前向/状态及权重选择，未凭这些结果签发延迟或污染上下文下的可靠性。

### [Revisiting Parallel Context Windows: A Frustratingly Simple Alternative and Chain-of-Thought Deterioration v1](https://arxiv.org/pdf/2305.15262v1)

New #538。§2–3/Table 2 把共享问题的并行窗口方法与独立生成后按标签分数加权的 PE 比较，某些细粒度分类 PE 接近或更好。Table 3 的 HotpotQA 是 500 题、最多 18 个手写示范的配方；LLaMA-7B 两示范的单窗口／两窗口 EM 为 14.53／0.07，六示范时 20.13／19.13，严重下降不是任意示范数的定率。不能用同一个分类 gain 主张联合跨段推理，也不能由此排除其他全局信息交接方案；未验证长序列线上成本。

### [Pre-RMSNorm and Pre-CRMSNorm Transformers: Equivalent and Efficient Pre-LN Transformers v1](https://arxiv.org/pdf/2305.14858v1)

New #297。§3.1–3.3/Fig. 2 对满足结构条件的 Pre-LN 先将残差表示中心化，并一并修改投影与读出；只有落在零均值子空间才可用前 `d−1` 坐标确定最后一个，Eq. 5 保原维数的平方均值，Eq. 6 将重建折入分支投影；这不是随意减模型宽度。§4.1 区分普通 Pre-RMSNorm 上逐坐标 dropout 对零均值的破坏与使用压缩坐标的 Pre-CRMSNorm 分支，实测 DeiT 配置关闭 dropout、四张 A100 的训练使用对齐的 `d`。推理在 `d−1` 必须补齐的 GPU shape 下，额外解压可较未压的 Pre-RMSNorm 更慢；未证位等价或原优化器状态可接用。Ch17 已在既有局部中心化折叠之后补整条残差表示合同，[实际 POST](../_sources/daily-20230526/PRECRMS_POST_INDEPENDENT.md)通过。

### [Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback v1](https://arxiv.org/pdf/2305.14975v1)

New #363。§2/Table 1 的 gpt-3.5-turbo TriviaQA：`Label prob.` 的 ECE 0.144（温度变换后 0.096），单阶段 top-2 为 0.048／0.049；前者从十次同题生成及回答聚类估概率，不是取得 API token logits。TruthfulQA 的 top-4 未调 ECE 从 label prob 的 0.442 降至 0.199，但 50% coverage 下的准确率 0.422→0.395，不能用 ECE 替排序及风险放行。提示、答案与 scorer 可同时变，训练/语言/任务漂移和查询开销须另验；Ch66 已分开生成、独立置信读口、概率校准和风险覆盖。

### [READ: Recurrent Adaptation of Large Transformers v1](https://arxiv.org/pdf/2305.15348v1)

New #581。§2 用训练的小 RNN 逐层聚合冻结 T5 的 hidden states，梯度不穿过主干，前向与读口仍存在。§3–4/Table 1 的 T5-Base GLUE 评分均指作者自分割和三 seed 平均，READ/LoRA 84.97/84.89，GPU 能耗 2.06/10.58 kWh 是 V100 利用率线性估计、不是硬件总电量，且超参搜索另算。Table 2 的 T5-Base 推理内存 READ 0.966GB、LoRA 0.948GB，不等训练减存也自动减线上峰值；Ch30 已有只前向读出与仍经主干反传两类路径。

### [Winner-Take-All Column Row Sampling for Memory Efficient Adaptation of Language Model v1](https://arxiv.org/pdf/2305.15265v1)

New #540。§3–4 让影响大的行列对确定保留，再加权抽样余集；条件无偏证明对象是给定矩阵乘积/所述梯度项，非把近似放到带非线性前向、整个优化轨迹或所有梯度路径均等价。§5/Table 1 的 T5-Large（GLUE）LoRA 87.7，LoRA+WTA-CRS@0.3 为 87.4；Table 2 的 Base/Large 单 A100 80GB 峰值与 Fig. 6 T5-3B 多卡最大 batch 是两口径。作者 Limitations 指采样、数据搬运可拖慢线性算子，Fig. 9 较大可运行 batch 的结果不能给锁定 batch 同步耗时结论。只保局部费用曲线，不以采样出现替代更普遍的反向/估计验收。

### [Solving Diffusion ODEs with Optimal Boundary Conditions for Better Image Super-Resolution v1](https://arxiv.org/pdf/2305.15357v1)

Cross #689。arXiv v1 的公告日由当年日程与同一精确 DOI 注册上界联合限定在北京 05-25，非从 Cross 位置或把注册当发布时刻。§3.3–4.1 对 64→256 的固定 bicubic SR，作者用 300 参考 patch 的 LPIPS 选择单一候选噪声起点，按同一约 36M SR3 风格模型/Table 1 对比 DDIM-50：DIV2k LPIPS 0.1483→0.1053、PSNR 28.55→28.65，仍不及该表 DDPM-100 的 PSNR 29.16。不随图提供 ground truth，而是以离线参考集/采样预算换偏好；未证跨分布样本、其他降质过程、一般生成或总体最优。

### [NeuralMatrix: Moving Entire Neural Networks to General Matrix Multiplication for Efficient Inference v1](https://arxiv.org/pdf/2305.14405v1)

New #24。§4.1/Tables 3–4 将非线性分段近似和其他运算送已有 GEMM 结构，须供拐点参数与工作区。45nm accelerator 是设计模拟，现成 CPU/GPU/SoC 才作功耗测量；正文 GPU 3090Ti、表印 3900Ti，不取硬件倍数。SST-2 ALBERT FP16 92.50→88.42、INT8 89.76→85.28，而 BERT-Base FP16 92.32→92.32，不靠平均或表中括号差值抹掉反退。

### [NAIL: Lexical Retrieval Indices with Efficient Non-Autoregressive Decoders v1](https://arxiv.org/pdf/2305.14499v1)

New #60。§§5.4–5.5/Table 5 先在建库端造词项表示，在线不必每次跑 query encoder；固定 BM25 候选重排时，Contriever/NAIL 在 BEIR 为 .463/.465、MS-MARCO 为 .371/.377 nDCG@10。直接全索引检索另列，不能推召回等级相同。训练、索引写入/刷新、驻留和流量下的在线打分均付费，FLOP 不是并发时延。

### [Sources of Hallucination by Large Language Models on Inference Tasks v1](https://arxiv.org/pdf/2305.14552v1)

New #86。§5/Table 2 在普通 NLI 中用不蕴含的随机前提做反事实，再以各模型先独立判假设真或未判真分层。LLaMA-65B 的假阳性率 39.7/20.7、GPT-3.5 41.3/18.8。条件由模型自己的预判断产生，词频共现无法排除其他解释；不把条件比例当自然幻觉率、训练样本存在或已支持真实事实。

### [From Characters to Words: Hierarchical Pre-trained Language Model for Open-vocabulary Language Understanding v1](https://arxiv.org/pdf/2305.14571v1)

New #97。§3.5 先用英语 spaCy 划词，以 1024 字符表做最长 20 字符的词内编码，再以最长 512 词作全局交互。§4.2/Table 3 同时扰动微调和评价语言，SQuAD 仅变问题不变原段；不能把鲁棒性全归测试时换 tokenizer。开放的是词片段表而不是边界，制备和两路编码成本均需另验。

### [UniChart: A Universal Vision-language Pretrained Model for Chart Comprehension and Reasoning v1](https://arxiv.org/pdf/2305.14761v1)

New #234。§5.3/Table 5 在 512² 预训设置拆图表数据读出和高层理解目标；Table 4 是下游微调后，ChartQA relaxed accuracy 和摘要 BLEU 不共量尺。Table 6 的 150 样例只有前 100 双标、α=.54。只用局部机制和协议，不把训练数据、输入分辨率和多目标的效果归单一项，也不授图表所有细节忠实。

### [SSD-2: Scaling and Inference-time Fusion of Diffusion Language Models v1](https://arxiv.org/pdf/2305.14771v1)

New #239。§4/Table 3 固定体系在共同词表的 simplex 空间按权混合读出；`λ_user=0/.3/1` 的 factuality 为 9.34/9.64/7.26，来自 GPT-3.5-turbo judge。只采用同架构的权重窗口与反退；跨 OPT 还混架构、训练和量尺，不验证事实或相同费用。§4.2 脚注 15 的 `α=1` 设计有 core、带证据 user、无证据 user 三项 logits，不能从两个 checkpoint 推只有两项，也不据此计算实际串行调用或墙钟。

### [Estimating Large Language Model Capabilities without Labeled Test Data v1](https://arxiv.org/pdf/2305.14802v1)

New #260。§5.2/Table 1 的 12 个设置中，各组各自取最佳元模型/特征，有 7 组误差较传统代理改善至少 10%，另 5 组传统代理更准；不是同一配置七次获胜。摘要与 §1 的“40 标签”是平均达到同等**估算误差**的 §3.3 oracle 标签数，不是元训练规模或每任务保证；Table 2 则为 shot 消融。元模型消费其他有标任务，保独立留出与抽样预算。

### [Large Language Model Distillation Doesn't Need a Teacher v1](https://arxiv.org/pdf/2305.14864v1)

New #299。§§4.3/5.1/Tables 3–4 固定截断初始化（从 24 层去 12）、额外 C4 20B token；1.1B 是父 checkpoint 规格。8 张 A100 80GB 上 LM-only/在线 KD 约 32/48h，SST-2 却为 .5310/.6112；不能由平均收益称质量等价。两路都继承父训练，免同时载在线教师不是零预训、不保同峰值或总账。

### [Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning v1](https://arxiv.org/pdf/2305.14909v1)

New #327。§4 的普通家庭域方法由 GPT-4 提议初稿，§5.1/Table 1 的 53 是人工错误/修改注释计数，含轻微项，不等 53 次执行失败。§5.3/Table 2 中用修订域、已给初态及 GPT-4 目标翻译后，由 Fast Downward 达 Household 95%；Logistics 100% 是另一个场景。输出计划只在已给域谓词和状态中验证，不构成现实的安全性、权限或外部状态真实性。

### [Discriminator-Guided Multi-step Reasoning with Language Models v1](https://arxiv.org/pdf/2305.14934v1)

New #340。§4/Table 1 在 GSM8K 同一 LLaMA-7B，greedy/20 样本自一致/单 GRACE/GRACE+自一致为 12.9/20.7/16.2/30.9。单 GRACE 不总胜自一致；每步为多候选另打分，基座冻结不等评分器不训练。训练标签可来自合成路径，成本与验证独立性不能由最终准确率代替。

### [Focus Your Attention (with Adaptive IIR Filters) v1](https://arxiv.org/pdf/2305.14952v1)

New #350。§5.1/Table 2 是长度 64K、词表大小 30、两层宽 64 的合成关联回读；Focus 和 Hyena 均 100，Focus-H 28.0、Flash Transformer 26.7，非同一 Focus 配方。§3/Fig.1 的非重叠块系数右移一格，随后做局部 masked attention；§4.2 还含全局卷积和 FFT。系数生成、滤波状态和注意力都另付，不承诺任意长度、实际流式实现或端到端线性时延。

### [Prompt position really matters in few-shot and zero-shot NLU tasks v1](https://arxiv.org/pdf/2305.14493v1)

New #57。§3/Table 1 固定手工 prompt 用词和标签读出，只改变插入处；零样本手工 prefix 的 SST-2 位置最小/最大 54.82/85.20、参考模板 65.60，CR 范围 53.00–80.20。报告的是探索过的位置范围，不是独立验证的最佳政策。少样本有五个随机划分，连续提示还涉及位置和 token 分组；都不能从同一极值推统一位置。配方选择及留出回归另计。

### [Self-Checker: Plug-and-Play Modules for Fact-Checking with Large Language Models v1](https://arxiv.org/pdf/2305.14623v1)

New #136。§§3–4/Table 1 把查询、文档与句级选择和判定分开。FEVER 同 Self-Checker 的 Score 从默认检索的 47.35 到给金文档、不给金句的 62.71，是去掉部分检索负担的 oracle 诊断；78.89 是另行微调的系统。证据文档身份、句子消费和判分不能代签，搜索、额外前向和人工来源核验都计费。只取一般良性事实。

### [T1: Scaling Diffusion Probabilistic Fields to High-Resolution on Unified Visual Modalities v1](https://arxiv.org/pdf/2305.14674v1)

New #165。§3.1/§4.1/Table 2 的两只带星行都为 32² 小视频：均匀方案 FVD 900.03，局部视图采样加相应用噪声结构为 115.20。两项同时变动，且 MAC/显存是生成单视图的作者估算，不是时延。整段质量、每视图计算与采样/训练预算分别算；没有高分辨率同条件均匀分支，不认普遍速度或单项因果。

### [Fusion-in-T5: Unifying Document Ranking Signals for Improved Information Retrieval v1](https://arxiv.org/pdf/2305.14685v1)

New #175。§§4–5/Tables 2–3 把上游检索分数嵌入与跨候选注意力拆开。MS MARCO MRR@10 在保分数特征时，不加全局注意力 40.95，只在后 3 层加为 43.93，而全层为 40.83；后三层拿掉分数特征 42.79。候选的排序、交互 token 与 reranker 训练均付费；局部排序结果不说明召回或全链时延。

### [Cheap and Quick: Efficient Vision-Language Instruction Tuning for Large Language Models v1](https://arxiv.org/pdf/2305.15023v1)

New #400。§4/Table 2 用相同默认 ViT-B/16、LLaMA-7B，ScienceQA caption-only 为 82.65，加入视觉路径 86.32，再联合优化 87.34；前一差额引入可见信号，后一差额还改变训练，不能都归一种路由。作者 1.4h 是 8×A100 的适配阶段。Table 2 的最后一组与另表对 90.50 的模型标签不一致，本处不采用该数作规模证据；视图编码、适配与实际消费验证均保留。

### [SELF-ICL: Zero-Shot In-Context Learning with Self-Generated Demonstrations v1](https://arxiv.org/pdf/2305.15035v1)

New #408。§§2–4/Table 1 固定 text-davinci-003，由本模型先造示例和拟标签，再用于普通 BBH 问题。无 CoT 均分 50.39→53.78、有 CoT 52.48→55.04；无 CoT 的 Temporal Sequences .59→.40。没有人工演示池不等无额外生成和标注调用，拟标签不能当真值；不将条件输出和同预算能力混算。

### [DiffBlender: Scalable and Composable Multimodal Text-to-Image Diffusion Models v1](https://arxiv.org/html/2305.15194v1#A2.T3)

New #500。§3.3/附录 B Table 3 固定 COCO 5K 的 box-only 读取，分阶段加条件/全部从头同训的 YOLO 对照 15.82/13.09，但 FID 19.57/18.94 方向反过来。Table 2 的多条件运行不是同信息对照；预算还含分支训练、条件制备与多路推理。只用普通物体布局，不从检测器代理推全条件一致或图像真实。

### [Optimal Linear Subspace Search: Learning to Construct Fast and High-Quality Schedulers for Diffusion Models v1](https://arxiv.org/pdf/2305.14677v1)

New #168。§§3–4/Table 1 根据参考轨迹拟合跨步的线性组合。在 512² Stable Diffusion 同为 5 步、同以 1000 步 DDIM 输出作参照时，OLSS 48.79、DPM-Solver++ 56.08；相同表的其它列是不同生成参照，不是和真实图片的固定 FID。Fig.3 是单 A100 单图耗时；步数不自动等 NFE，更不含轨迹生成和系数制备、批式吞吐及真实输入压力。

### [Can Transformers Learn to Solve Problems Recursively? v1](https://arxiv.org/pdf/2305.14699v1)

New #186。§§4–5、§5.1.3 用清楚定义的两种合成输出顺序检验结构递归。按作者的 natural-order、(C=1) 条件，全部**已失败样本**中 91% 为少一个特定输出 token；不是全部输入的预测准确率。最大递归深度和训练设置变化会暴露不同捷径，注意图只用来提出诊断，不代真实干预或一般程序验证。

### [Improving Language Models with Advantage-based Offline Policy Gradients v1](https://arxiv.org/pdf/2305.14718v1)

New #204。§§2–4 在固定文本数据中按回报或相对参考价值重权整条输出，而非在线生成环境轨迹。Table 1 的正向 GPT-2 一支，情感代理 Reward/Advantage 为 73.2/72.3，流畅度 71.4/71.3；Table 2 的 COMET critic 概率另有 Advantage 91.9、仅行为克隆重权 88.7，不能混用分母或将前者普遍胜出。行为策略和奖励评估改变覆盖，学习 critic、取权重与回归都不是零费用。

### [BLIP-Diffusion: Pre-trained Subject Representation for Controllable Text-to-Image Generation and Editing v1](https://arxiv.org/html/2305.14720v1#S4.SS2)

New #206。§§3.2–3.3 把参考普通对象和类别映射成条件向量，缓存后再做下游适配。§4.2/Table 1 的 DreamBench 代理对照，零样本/短微调 DINO 为 .594/.670，CLIP-T 为 .300/.302；DreamBooth 则 .668/.305，不能由单读数判同质量。40–120 步、20–40 秒是单 A100 的后段范围，不含先期配对/预训，§5 也保有限参考下的过拟合限制，不取身份或媒体样本。

### [Bi-Drop: Generalizable Fine-tuning for Pre-trained Language Models via Adaptive Subnetwork Optimization v1](https://arxiv.org/pdf/2305.14760v1)

New #233。§3.2/Fig.2 用同批在不同 dropout 路径的梯度比较，再选择本步进入优化器的梯度分量。§3.2.3/Algorithm 1 的 Adam 伪码先遮当前梯度，后续递推与参数写回没有再掩码；旧动量非零时不能保证未选参数不变，未核实现。Table 2 的十种子 mean/max 分开：BERT-large 受测四项均分 80.26/79.96，CoLA 最大值 66.69/66.79（Bi-Drop/R-Drop）。多次梯度估计另计，不能推出免反传、权重冻结或推理参数变少。

### [Measuring the Knowledge Acquisition-Utilization Gap in Pretrained Language Models v1](https://arxiv.org/pdf/2305.14775v1)

New #242。§§2–4 用普通关系探针先定义该模型能答的资格人群，再给证据选择任务，比较原分布与未见关系；Fig.6 分识别和利用，Fig.7 的关系域外退步不排除型式变化或候选难度。目标人群随模型可回忆事实而变，不能用单数横排绝对知识；探针、构造证据、任务适配与留出评估均付费。不推实际语料成员资格。

### [Large Language Models are In-Context Semantic Reasoners rather than Symbolic Reasoners v1](https://arxiv.org/pdf/2305.14825v1)

New #276。§4.3/Table 3 保演绎与归纳各自的提示口径；同 GPT-4、few-shot CoT 的演绎在自然语义/符号输入为 90.0/67.6，移除规则或事实的分支还有 90.4，提示既可能借自然线索也可能被换表述影响。采样、模板与文字/符号表示未在任意任务控制，留普通封闭问答，不推出模型只有一种内部算法。

### [PURR: Efficiently Editing Language Model Hallucinations by Denoising Language Model Corruptions v1](https://arxiv.org/pdf/2305.14908v1)

New #326。§2.2/Eqs.1–3 与 §4.1/Table 2 分列 Attr（对已给证据的句级 NLI 代理）和 Pres（归一字符级 Levenshtein 距离的补数）。PaLM/NQ 上 PURR 为 Attr 44.8→59.8、Pres 91.0；EFEC 为 44.7→63.9、39.6：两代理呈取舍，但 Pres 不标记原文事实是否正确或语义是否保留。上游检索和编辑是不同费用；不认证事实或全链耗时，不采用噪声构造细节。

### [An Efficient Multilingual Language Model Compression through Vocabulary Trimming v1](https://arxiv.org/pdf/2305.15020v1)

New #398。§§2–4/Tables 1–2 的时点是先裁再微调或先微调再裁，均需保持分词到词表行的映射与生成输出约束。mBART/RU Table 1 的未裁、后裁、先裁 QA 为 78.7/58.0、79.0/58.2、75.5/49.9（答 F1/EM），提问生成两量尺也另列。该行 611M→456M 的缩减是词表相关资产，并非剪主干或证实延迟收益；稀有词、跨语言与生成回归另验。

### [EmbodiedGPT: Vision-Language Pre-Training via Embodied Chain of Thought v1](https://arxiv.org/pdf/2305.15021v1)

New #399。§§3–4 把计划作为视觉特征选择条件，由低层策略产生动作，再看模拟任务成功率；控制器不是独立验证者。Table 2 的普通 Meta-World 模拟 25 demos 汇总在 5 项任务、每项两视角：完整 81.2±2.0、去 planner-to-control 闭环 64.9±2.0、去 CoT 训练 58.7±2.0。训练信号和接口消融不能合并归因；保示范、视觉训练及环境评估费用，不采用实物或动作细节。

### [SMARTTRIM: Adaptive Tokens and Parameters Pruning for Efficient Vision-Language Models v1](https://arxiv.org/pdf/2305.15033v1)

New #407。§§3–4/Table 4 在 METER/VQA 单实例 Xeon E5-2640 v4 的分别比较，原 48.30 GFLOPs/343 ms/76.78，SmartTrim 2.0× 26.2/214 ms/76.44；FTKD 2.0× 26.0/192 ms/67.82。相近 FLOPs 下静态参照更快、质量也更低。动态选择、嵌块耗时、蒸馏与微调都付费；Tables 2–3 的 BLIP 不是同 CPU 箱上的整体计时。

### [Understanding Arithmetic Reasoning in Language Models using Causal Mediation Analysis v1](https://arxiv.org/pdf/2305.15054v1)

New #420。§§3–4/Figs.3–4 主模型是 GPT-J 6B，附录 E 检查 Pythia 2.8B。保持同题型，分别验随正确答案改变的输出与答案应不变但被改坏的输出；GPT-J 后段 MLP 的期望变化与中段的破坏峰错开。§4.4 的事实对照另测，不能用层读数倒推出完整算法或唯一权重。只用普通四则题，干预前向和独立答案核验另算。

### [Meta-Learning Online Adaptation of Language Models v1](https://arxiv.org/pdf/2305.15076v1)

New #437。§3/Fig.3 将读入文档后的加权 NLL 更新，与外层对该文档问答的损失分开：后者需训练期题答，不是纯无监督外置检索。§§4.2–4.3/Fig.4 比较 StreamingQA、SQuAD、ArchivalQA 的两条适配流程：均匀权重基线在适配后再用原 QA 微调数据微调一次，CaMeLS 不做，故不是只换 token 权重的消融。82M proxy 到 GPT-Neo 2.7B 只限所测任务；更会吸收不保证无遗忘，元训练、写权重与问答回归均付费。

### [Cream: Visually-Situated Natural Language Understanding with Contrastive Reading Model and Frozen Large Language Models v1](https://arxiv.org/pdf/2305.15080v1)

New #441。§§3–4/Tables 3–4 让视觉与 OCR/对象等辅助读口先形成可读表示，再交冻结 Vicuna。该组 DocVQA/ChartQA/InfoVQA 的有辅支为 80.0/61.6/42.4，测试无辅助为 45.8/50.0/22.8；不是只同规模换一个投影，也不能用提示长度作全部 OCR 费。训练序列与图像分辨率、辅助输入和冻结消费者应一起记，不能从高分推完整表格或像素保真。

### [Fourier Transformer: Fast Long Range Modeling by Removing Sequence Redundancy with FFT Operator v1](https://arxiv.org/pdf/2305.15099v1)

New #454。§4 将 hidden 序列上的低频截取用于压缩，而不是选择原始 token。§5/Table 2 在单 A100-80GB、同 batch 16 的 4K LRA Text 上，相对 vanilla 的每秒基准步数 17.7×、峰值显存 .18×；1–3K 用 batch 32，均不是在线生成。Table 3 的 BART/Fourier-BART/追加预训分支在 CNN/DM ROUGE-L 为 40.90/41.30/41.34；Table 4 的 ELI5 反向读数属于未追加预训的一行。FFT、逆变换、适配与细节可读性另验。

### [LMs with a Voice: Spoken Language Modeling beyond Speech Tokens v1](https://arxiv.org/pdf/2305.15255v1)

New #533。§§3–4 的接口同时消费输入谱并训练文本和连续谱读出，区别逐离散声码生成的接口。Table 1 在 LibriSpeech 的 3 秒前缀条件，ASR 转写交 GPT-2 Medium 的作者所称 log-perplexity 为 126.08，对 AudioLM 3-RVQ 138.96；ASR 和文本代理不是声学保真，Table 3 的监督分支与预训来源另验。只保普通语音接口，未取音频、无声纹/身份结论，并计语音编码、适配和合成的完整费用。

### [Enhancing Retrieval-Augmented Large Language Models with Iterative Retrieval-Generation Synergy v1](https://arxiv.org/pdf/2305.15294v1)

New #556。§3 取上一轮完整答案当下一次索引查询的信息，而不是逐片段触发。§4/Table 2 的 HotPotQA，T=1/2 的 EM 为 39.2/44.1、评审模型 Acc 为 65.5/71.2；MuSiQue 的评审 Acc T=2/4 为 41.0/40.8。Table 3 的 T=2 是两次 API 和每轮 5 段，和其他方法的计量人口、输入长度、出错复传及事实核验另算；不作净时延或任意任务增益。

### [A Tale of Two Features: Stable Diffusion Complements DINO for Zero-Shot Semantic Correspondence v1](https://arxiv.org/pdf/2305.15347v1)

New #580。§4/Tables 2–3 同近邻读出口，在 SPair-71k 的 PCK@.10，DINOv2/扩散/融合为 55.4/54.4/62.9，但 TSS 流场平均平滑量尺扩散 5.90、融合 5.96，后者不处处更平滑。双路预训练表征、提特征和近邻查询仍付费，“零样本”只指未为该对应任务训练，不给普通物体之外的语义或上线吞吐。

### [LayoutGPT: Compositional Visual Planning and Generation with Large Language Models v1](https://arxiv.org/pdf/2305.15393v1)

New #605。§§3–4/Tables 2–3 先产生可检的二维布局，再送渲染器。普通空间提示的 Table 3 第 1/8 行都用 GLIGEN：布局/图像 GLIP 准确率分别是 55.12/34.35 和 82.54/52.86。三个开关是坐标归一、in-context 示例的 CSS 格式、前置任务指令；不是有无示例或选例消融。选例、生成、渲染及检测各付费；不外推三维几何或具身执行。

## 5. 缺口与下一步

**本窗无可继续执行的必要工作。** 原 37 项、七个转入项和十九个追加确版均已有对应非作者证据。二十对具名更版已裁，六项尾批复核所列收窄均已写回。Ch17 的唯一 Books 整合已通过独立 POST，不重开。

**#199 定点不采用：** 原榜与[窄准入线索](../_sources/daily-20230526/SECOND_ADMISSION_INDEPENDENT.md#其余二十项十九项可进窄证据队列一项暂缓)只能界定经验最优、训练近似与实际采样的差别。已有良性材料不能把最近邻接近度认作整体互信息，也不能用它证明一般生成泛化；不读取或采用使能路径，不入 §3、正面证据或 Books。只有独立、良性的同分布定义与可比的非最近邻泛化原件到达时，才重开此命题。

**本窗终态保留项（当前查档限制）：** FAIR/Anthropic/Google Publications/DeepMind/Qwen/DeepSeek/Moonshot/MiniMax 缺本窗可裁目录；百度、智谱只证各一条分支当窗无提交。[Seed 独立日期核验](../_sources/daily-20230526/SEED_DATE_INDEPENDENT.md)只隔离 05-25 年档字段，待同窗第一方正文、同版 PDF 或带可验证日期的项目发布重开，不移动次日已证 arXiv 公告。相关缺档或暂停项不用于正面证据、不进入 Books、不支持无遗漏断言；遇具日期的原档或暂停解除，按[来源记录](../_sources/daily-20230526/DISCOVERY.md#机构定点与恢复)定点重开。

## 6. 复核

复核者：本轮主协调、Beauvoir、Sagan 与首轮具名分项回执的非作者复核者

[首批非作者准入](../_sources/daily-20230526/ADMISSION_INDEPENDENT.md)核实际原榜、边界与代表排除，含 #689 联合归窗；[首轮分项](../_sources/daily-20230526/SECOND_REVIEW.md)覆盖 13 项非 Ch17 首发和 12 项重要修订。主协调的 Ch17 [PRE](../_sources/daily-20230526/PRECRMS_PRE_INDEPENDENT.md)和[实际 POST](../_sources/daily-20230526/PRECRMS_POST_INDEPENDENT.md)独立复核第十四项首版及唯一 Books 写入；对第二组沿用[首轮校准](../_sources/daily-20230526/SECOND_ADMISSION_INDEPENDENT.md)，随后对实际[前十一项](../_sources/daily-20230526/SECOND_FIRST11_INDEPENDENT.md)单独核版本和证据，并落实四处条件。

此次新增的二十六项按三票覆盖：[七项及终轮来源/排除范围](../_sources/daily-20230526/SEVEN_AND_SCOPE_INDEPENDENT.md)、[Beauvoir 的前十项](../_sources/daily-20230526/TAIL_FIRST10_INDEPENDENT.md)、[Sagan 的后九项](../_sources/daily-20230526/TAIL_LAST9_INDEPENDENT.md)。两组确版回执各三处收窄已写回 §3/4，均维持仅报告，不新增 Books；[Seed 回执](../_sources/daily-20230526/SEED_DATE_INDEPENDENT.md)仅签 MeLoDy 的隔离。依分票实际范围合计覆盖 63 项及本窗停止范围；不把其中任何一票、全榜 ID 数或历史目录片段冒充整日穷尽。

结论：通过
