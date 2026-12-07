# Daily Research — 2024-10-24

**规范：** V3
**窗口：** 2024-10-23 ～ 2024-10-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:07:59+08:00

## 1. 结论

- 超大全局负例和硬件特化 attention 都能避开相似度矩阵的全量物化。Inf-CL 的跨卡回传仍须以共同归一统计量与 shard 归属计算梯度，FastAttention 则把收益限定在本机向量/矩阵流水、集合通信与旧 GPU 各自的工作点。
- sCM 当窗新增单 A100、512×512、1.5B 两步、单样本的作者时延。Janus 发布可读理解评测适配，Llama Stack 形成评测协议与数据 provider 的主线分工。Claude 与 OpenAI SDK 的实际补丁改变兼容或重试边界，均无本报告的线上复现。
- 官方原榜共 803 个项目位置，435 New／62 Cross／306 Replacement。497 个首次位置完成题目、范围和相关性初筛，定点 137 个身份；Replacement 57 对精确版本来自受影响主题。采用 113 个首次家族（含同族两份材料）、13 项重要修订和 5 个论文以外同族事件，共 131 个家族，27 深入、104 标准。Books 有 1 项已写入、4 项已有覆盖、126 项仅报告。§5 保留本窗的外部停点，非作者已完成复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[新闻 RSS](https://openai.com/news/rss.xml)、[API 更新](https://developers.openai.com/api/docs/changelog)，10-22 Lenfest→10-23 sCM→10-28 近邻，另核 1.52.1 精确包和上版。 | 受阻 | 具名研究及 SDK 差分已核；RSS/现页没有同日完整研究目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[更新日志](https://platform.claude.com/docs/en/release-notes/overview)，核旧公告、0.37.0 Git 及 PyPI、0.37.1 原差；Research CDX 共 0 条。 | 受阻 | 同代 Sonnet、桌面 beta 原公告属于前日；本窗有分发/兼容性变化，仍缺本日原目录。 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)／[p4](https://deepmind.google/research/publications/page/4/)、[2024 Research](https://research.google/pubs/?category=2024)、[2024 博客](https://research.google/blog/?category=2024)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 10-22→10-29／具名托管公告。 | 受阻 | 本日服务公告具备独立角色；历史研究完整日档缺。继续保持已知 Google/OpenReview 挑战停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p9](https://ai.meta.com/blog/?page=9)／[p10](https://ai.meta.com/blog/?page=10) 10-22 邻项、[10 月 Engineering](https://engineering.fb.com/2024/10/)；具名 Llama Stack 合入及工件。 | 受阻 | 具名端点变化已处理；缺完整同日 Publications 日档，已有视频权重权限墙保持停止。 |
| SRC-QWEN | [官方 p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/) 09-19→11-12；[72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)／[AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main) 11／8 条。 | 受阻 | 具名日期切片无本日新项；没有历史工程全目录。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/) 09-05→12-10、[Janus 记录](https://github.com/deepseek-ai/Janus/commits/main/?since=2024-10-22&until=2024-10-23)及上游评测具名补检。 | 受阻 | 已核本窗 Janus 评测工件角色；缺完整历史 Research 目录。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[平台更新](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04、[作者组织](https://github.com/orgs/MoonshotAI/repositories)相关发布入口。 | 已检查 | 所查旧公开切片无本日适用新事件。 |
| SRC-TENCENT-HUNYUAN | 用户明确整源停止，源本身及已识别同身份均未访问。 | 受阻 | 仅用户明确解除对应范围后才能定点重开。 |
| SRC-ZAI | [Research 首屏](https://www.zhipuai.cn/zh/research)／p2，[News p3](https://www.zhipuai.cn/zh/news?page=3) 09-12→10-28，[发布说明](https://docs.z.ai/release-notes/new-released)；CogVideo、GLM-4 的 10-22..23 主干及初开／合并 PR。 | 受阻 | 四个有界 PR 查询未得日内候选；缺当期 Research 深层目录，既有 LongReward 权重角色不再计。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[Papers](https://seed.bytedance.com/en/public_papers)；[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 三切片 19/18/10、博客 2/0。 | 受阻 | 论文可见 47/目录标 52，博客 2/标 31，所见论文邻项 10-22 和 10-24；当日完整清单缺。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者 release](https://github.com/PaddlePaddle/ERNIE/releases)、[平台日志](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 10-11→10-29。 | 受阻 | 所查产品或模型日志均无本日适用项；缺同日历史研究目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[作者组织](https://github.com/XiaomiMiMo)与[首论文](https://arxiv.org/abs/2505.07608v1)对照。 | 不适用 | 登记的 MiMo 研究家族与入口在本窗时未成立。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)／[中文博客](https://www.minimaxi.com/blog)／[Agent 技术](https://agent.minimax.io/docs/techblog)、[作者组织](https://github.com/MiniMax-AI)，两国新闻 API p8／9／10 到末行。 | 受阻 | 中文找到本日海螺创作者案例、英文可见末到 2025-02-09；案例缺技术对照，同日完整目录缺。 |
| SRC-ARXIV | [Wednesday 原公告](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new) 435 New／62 Cross／306 Replacement，官方 OAI cs 当日 528 行无续页，DataCite 当窗 976 注册（第二、三页为零）；分别使用时钟和版本。[侧记](../_sources/daily-20241024/ARXIV_EVIDENCE.md) | 已检查 | 分榜回放无有效 CDX 索引，DataCite 具名主题补检无额外适用材料；PixelBytes 精确 v2 的作者撤回见 §5。 |
| 表外：[Runway](https://runway.com/research/introducing-act-one) | 10-23 BJT 具名 Act-One 作者页，另核产品日志与公开示例。 | 已检查 | 内容为操作输入和结果示例，作者未披露可分离技术及对照；逐步交付另日。 |
| 表外：[Amazon Bedrock](https://aws.amazon.com/about-aws/whats-new/2024/10/anthropics-claude-35-sonnet-model-computer-amazon-bedrock/) | 为同代 Claude 家族查具名托管资料与作者兼容补丁；不扩扫 AWS。 | 已检查 | 只核托管/协议范围，原模型数值与 beta 定义已有。 |
| 表外：[VLMEvalKit](https://github.com/open-compass/VLMEvalKit/pull/541) | 由 Janus 作者精确公告触发，查 #541 原差分、入口与分支状态。 | 已检查 | 只核所指评测适配，不把该项目其它发布或模型数值算作本日整体变化。 |
| 补检：[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-22T16%3A00%3A00Z+TO+2024-10-23T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name) | 注册页 976/0/0；分别用日标与 00、01 小时做更新补检，到空页实际停；按 DOI 家族比较原公告和精确版本。 | 已检查 | 注册、更新、回放和公告不同；不能凭字段命中恢复缺失的原目录或覆盖历史全部工程项目。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI sCM 作者补发特定硬件的延迟实测](https://openai.com/index/simplifying-stabilizing-and-scaling-continuous-time-consistency-models/) | 2024-10-23 | 重要修订。同族新增可实测的端到端采样口径，不重复评分。 | 深入完成 | 仅报告 · 单样本照片生成数据点，不支持普遍加速或模型等价 |
| [Claude 托管交付及客户端 beta 兼容修订](https://github.com/anthropics/anthropic-sdk-python/compare/v0.37.0...v0.37.1) | 2024-10-23 | 重要修订。同族原公告之后，当窗轮子和两托管路由对 beta 的请求协议发生实变，不重复评分。 | 深入完成 | 仅报告 · 具体提供方与客户端版本的适配条件 |
| [OpenAI Python 异步首个传输异常的剩余预算](https://github.com/openai/openai-python/compare/v1.52.0...v1.52.1) | 2024-10-23 | 重要修订。同族纠错：一次实际异常后的再试门条件改为预算剩余，不重复评分。 | 深入完成 | 仅报告 · 客户端局部故障状态的回归证，不声称服务端幂等 |
| [Janus 理解评测适配与提示协议](https://github.com/open-compass/VLMEvalKit/pull/541) | 2024-10-23 | 重要修订。同族新增公共框架 adapter，可读具体图片占位与模型解码的比较条件。不重复评分。 | 深入完成 | 仅报告 · 精确评测复现入口及模板不同，不改模型 |
| [Meta Llama Stack 评测和数据提供方职责形成真实主线](https://github.com/ogx-ai/ogx/commit/821810657fd2cf7c8bad804a17169add791f23bf) | 2024-10-23 | 重要修订。同族从协议初开到本窗合入及 data provider 的独立实现；其余真实接口针对工作点加注，不重复评分。 | 深入完成 | 仅报告 · 限具名主线／provider，批任务可靠性尚未交付 |
| [Understanding the Effect of Algorithm Transparency of Model Explanations in Text-to-SQL Semantic Parsing](https://arxiv.org/html/2410.16283v1) | 2024-10-23 | SQL 解释粒度与人工复核。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 中档解释组在受测交互的后段表现提高，但展示内容也随档位变化，不能从界面结果背书数据库正确性或一般信任曲线 |
| [In-the-loop Hyper-Parameter Optimization for LLM-Based Automated Design of Heuristics](https://arxiv.org/html/2410.16309v1) | 2024-10-23 | 把算法结构和参数搜索分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 每个候选额外的内环评估须计完整目标调用，不能只按语言模型请求数量宣布总成本更低 |
| [Steering Large Language Models using Conceptors: Improving Addition-Based Activation Engineering](https://arxiv.org/html/2410.16314v1) | 2024-10-23 | 用软投影表达激活方向的集合。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 近似投影、均值中心化、幅值和模板改变有效性，Boolean 聚合的局部对照不提供任意风格可控或语义硬保证 |
| [VipAct: Visual-Perception Enhancement via Specialized VLM Agent Collaboration and Tool-use](https://arxiv.org/html/2410.16400v1) | 2024-10-23 | 感知工具与最终判断分工。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 仅静态审阅普通视觉 QA，不从编排推广外部执行权限 |
| [Subword Embedding from Bytes Gains Privacy without Sacrificing Accuracy and Complexity](https://arxiv.org/html/2410.16410v1) | 2024-10-23 | 词元边界不变时改用字节合成嵌入。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · §5 比普通翻译、分类和语言建模以及作者有限防御测试，字节词表小不能推形式隐私、安全或全部训练配置无额外开销 |
| [AttentionPainter: An Efficient and Adaptive Stroke Predictor for Scene Painting](https://arxiv.org/html/2410.16418v1) | 2024-10-23 | 并行提出笔划再缓解渲染重叠。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 训练效率与重构结果须回到所测 renderer、分辨率和轨迹先验，单次预测不保证任意笔划顺序有同样结构 |
| [Pantograph: A Machine-to-Machine Interaction Interface for Advanced Theorem Proving, High Level Reasoning, and Data Extraction in Lean 4](https://arxiv.org/html/2410.16429v1) | 2024-10-23 | 显式保留自动形式化证明的状态与共享变量。3 + 1 + 2 = 6 | 标准完成 | 仅报告 · §5 MiniF2F 对照只说明受测证明和搜索接口，真实有效性仍由 Lean 内核验，模型的分数和对状态的观察权各有责任 |
| [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](https://arxiv.org/html/2410.16438v1) | 2024-10-23 | 从音频词元库监督纯视觉语音读取。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 推理只接收视频，训练用同步音频提供帧级对齐监督，训练样本匹配的局部误差不外推录制环境 |
| [Improving Neuron-level Interpretability with White-box Language Models](https://arxiv.org/html/2410.16443v1) | 2024-10-23 | 把稀疏编码写进架构再复核解释评价。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 阈值、模拟模型和参照评判会改变分值，额外可读性不证明全部神经元语义被独立识别 |
| [Automated Planning Domain Inference for Task and Motion Planning](https://arxiv.org/html/2410.16445v1) | 2024-10-23 | 从少量演示得到动作前后件只是规划域提案。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 完整域正确、真实执行安全和测试身份外的物体条件都需独立证据 |
| [To the Globe (TTG): Towards Language-Driven Guaranteed Travel Planning](https://arxiv.org/html/2410.16456v1) | 2024-10-23 | 旅行计划的自然语言提取与约束验算分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 可满足性只对所提取字段和当前资源库存，译错或缺条件时求解器仍可能给出合法旧问题答案 |
| [Beyond Browsing: API-Based Web Agents](https://arxiv.org/html/2410.16464v1) | 2024-10-23 | 用封闭测试比较页面与结构化接口角色。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 混合总体成功率 35.8% 仍受自建 API 接入、现有世界、共享基础模型与失败分布限制，保留离线良性结果，无真实服务执行依据 |
| [DocEdit-v2: Document Structure Editing Via Multimodal LLM Grounding](https://arxiv.org/html/2410.16472v1) | 2024-10-23 | 文档编辑先定位结构再生成修改。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 数值约束和布局局部保留不同目标，图像合成效果不认证真实文档数据可信 |
| [In Search of the Successful Interpolation: On the Role of Sharpness in CLIP Generalization](https://arxiv.org/html/2410.16476v1) | 2024-10-23 | 权重插值时总体尖锐度仍弱于局部诊断。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 总尖锐度非稳定 OOD 指标，局部定位只是对所测数据、模型和插值轴的诊断，不能通用选择模型合并系数 |
| [Identifying Sub-networks in Neural Networks via Functionally Similar Representations](https://arxiv.org/html/2410.16484v1) | 2024-10-23 | 子网络候选用表示相似度提出并配对干预。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · §§3–5 用 Gromov–Wasserstein 比较成对输入产生的内部表示，T2 用结构已知的合成任务，另有 NLP 任务；相似度关注输入关系的几何，不能把局部替换效应外推为唯一可解释功能或普遍干预因果性 |
| [BIG5-CHAT: Shaping LLM Personalities Through Training on Human-Grounded Data](https://arxiv.org/html/2410.16491v1) | 2024-10-23 | 区分对话生成的目标风格与模型能力。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 生成者是特定模型，问卷和人类人格实体不同，保文本风格测量、所列数据分布和受限能力压力，未采个人识别或操纵 |
| [SINGAPO: Single Image Controlled Generation of Articulated Parts in Object](https://arxiv.org/html/2410.16499v1) | 2024-10-23 | 用图约束保存单图生成物体部件关系。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 受训练形状族和单图歧义制约，符合作品外观不能直接说明实物尺寸与控制都正确 |
| [Rulebreakers Challenge: Revealing a Blind Spot in Large Language Models' Reasoning with Formal Logic](https://arxiv.org/html/2410.16502v1) | 2024-10-23 | 成对区分形式推断和语境里可接受答案。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 语言常识可改语义条件，规则冲突可能被样本构造放大，不能据此判所有任务推理不可靠 |
| [Do Audio-Language Models Understand Linguistic Variations?](https://arxiv.org/html/2410.16505v1) | 2024-10-23 | 把同音频的多种表达视作训练正对。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 释义质量和语义不变要求由给定任务与人评支持，不能外推新语言或所有音频 |
| [Learning from others' mistakes: Finetuning machine translation models with span-level error annotations](https://arxiv.org/html/2410.16509v1) | 2024-10-23 | 学习错误 span 时保前缀路径边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 人工 span 标签、错误粒度及语言对影响收益，不能把局部反例当通用 preference 数据 |
| [TIPS: Text-Image Pretraining with Spatial Awareness](https://arxiv.org/html/2410.16512v1) | 2024-10-23 | 稠密视觉用途单独消融描述和掩码自蒸馏。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 一个文本图像模型的 dense/global 边界随任务、数据规模和 teacher 变化，非所有合成描述都改善空间理解 |
| [Scalability of memorization-based machine unlearning](https://arxiv.org/html/2410.16516v1) | 2024-10-23 | 遗忘流程将昂贵排序代理与实际删除结论分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只取授权防御评估；抽样高效与原标签排序相似不能证明训练数据已从衍生物或所有接口删除 |
| [Bayesian scaling laws for in-context learning](https://arxiv.org/html/2410.16531v1) | 2024-10-23 | 用有限合成 ICL 曲线区分先验和示范效率。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只采良性合成原理和拟合结果，参数可解释不等真实 LLM 内部算法，不采用其他实验的规避内容 |
| [Large Body Language Models](https://arxiv.org/html/2410.16533v1) | 2024-10-23 | 条件姿态与动作序列还需各自测时序。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只取普通虚拟 avatar，无说话者识别和普适设备速度 |
| [No more hard prompts: SoftSRV prompting for synthetic data generation](https://arxiv.org/html/2410.16534v1) | 2024-10-23 | 以目标语料拟合冻结生成器的软提示。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 训练对目标样本与生成器可微入口有依赖，不证明覆盖真实分布或其他生成器泛化 |
| [A Theoretical Understanding of Chain-of-Thought: Coherent Reasoning and Error-Aware Demonstration](https://arxiv.org/html/2410.16540v1) | 2024-10-23 | 中间推理扰动与末答案错误分开验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 理论假设、人工示范和误差类型须保持，不能外推任意语言模型 |
| [Can Transformers In-Context Learn Behavior of a Linear Dynamical System?](https://arxiv.org/html/2410.16546v1) | 2024-10-23 | 有限线性系统区分状态滤波与一步预测。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 线性协方差、数据发生器和训练长度是条件，同组估计性能不证内部学习了任意滤波算法 |
| [Implicit Contact Diffuser: Sequential Contact Reasoning with Latent Point Cloud Diffusion](https://arxiv.org/html/2410.16571v1) | 2024-10-23 | 接触阶段提议与普通台架执行分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 对原线缆布置／折叠台架仅采用阶段建议与连续优化的责任切分，实际控制安全、物性和传感变化需要另验 |
| [Optimizing LLMs with Direct Preferences: A Data Efficiency Perspective](https://arxiv.org/html/2410.16586v1) | 2024-10-23 | 偏好数据的正确性和难度需独立测量。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 有效性与区间关系只对原选择和偏好生成者成立，不能以数据量或同评判器分值替代现有任务验证 |
| [Distill-SynthKG: Distilling Knowledge Graph Synthesis Workflow for Improved Coverage and Efficiency](https://arxiv.org/html/2410.16597v1) | 2024-10-23 | 把多步构图蒸馏与下游证据召回分开验。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 更多边不保证可信事实，来源保留、重复处理与生成成本仍计 |
| [MotionGlot: A Multi-Embodied Motion Generation Model](https://arxiv.org/html/2410.16623v1) | 2024-10-23 | 多形态动作依同任务模板仍保不同出口。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 六组任务比较在限定 embodiment/数据上有效，动作表示相容不授跨硬件控制与现场安全 |
| [Benchmarking Smoothness and Reducing High-Frequency Oscillations in Continuous Control Policies](https://arxiv.org/html/2410.16632v1) | 2024-10-23 | 动作平滑与长期成功率分开作为评价。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 观测频率、控制器与动力学约束决定实际负担，平滑分改善不代成功、安全和重新调参的成本 |
| [LLMScan: Causal Scan for LLM Misbehavior Detection](https://arxiv.org/html/2410.16638v1) | 2024-10-23 | 监测内部变化仍须标定误报和预算。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 信号只支持所列模型和离线参照，统计依赖不等机制因果或上线授权 |
| [A Statistical Analysis of LLMs' Self-Evaluation Using Proverbs](https://arxiv.org/html/2410.16640v1) | 2024-10-23 | 同语义换表面表达时自评还有一致性损失。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 题面语义一致的人工假设、群组和模板改变结论，不能由此评价所有语言模型的自评资格 |
| [Semantic-guided Search for Efficient Program Repair with Large Language Models](https://arxiv.org/html/2410.16655v1) | 2024-10-23 | 普通修复搜索要同时计算运行内存与验证次数。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 验证成本、base 模型和真实 GPU 工作集各核；仅取善意单测修复，不把离线结果推广系统入侵或完整正确性 |
| [Dual-Model Defense: Safeguarding Diffusion Models from Membership Inference Attacks through Disjoint Data Splitting](https://arxiv.org/html/2410.16657v1) | 2024-10-23 | 分隔训练数据再核隐私代理与样本质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 多模型增加训练或推理费用，所测识别风险仅为局部经验，未证明形式隐私、永久删除或任意数据的泄漏上界 |
| [FastAttention: Extend FlashAttention2 to NPUs and Low-resource GPUs](https://arxiv.org/html/2410.16663v1) | 2024-10-23 | FlashAttention 移植要分别结算片上排程与设备通信。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 · `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#flashattention-优化的是执行不是模型语义) 保切块、有效 pair、数值归一 |
| [SafetyAnalyst: Interpretable, transparent, and steerable LLM safety moderation](https://arxiv.org/html/2410.16665v1) | 2024-10-23 | 审核权重与生成的结构化特征分开验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只采良性审核统计，风险权重的人群、标注质量和分布变动须独立核实 |
| [CoPS: Empowering LLM Agents with Provable Cross-Task Experience Sharing](https://arxiv.org/html/2410.16670v1) | 2024-10-23 | 经验选择条件与共享收益分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 实测只采用善意推理任务；检索库、任务分布和工具贡献改变有效性，定理不认证任意历史轨迹可迁移 |
| [DEAN: Deactivating the Coupled Neurons to Mitigate Fairness-Privacy Conflicts in Large Language Models](https://arxiv.org/html/2410.16672v1) | 2024-10-23 | 隐私与公平的自评代理会有相反变化。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 低代理分或内部相关减少可以是副效应证据，不能解释人群后果、报告全部安全属性或实际数据删除 |
| [Methods of improving LLM training stability](https://arxiv.org/html/2410.16682v1) | 2024-10-23 | 训练失稳同时检查块线性输出与注意力。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 · `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题) 保逐层诊断、训练配置与回退 |
| [PLDR-LLM: Large Language Model from Power Law Decoder Representations](https://arxiv.org/html/2410.16703v1) | 2024-10-23 | 替换打分关系时保普通解码的对照。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 小 batch、RefinedWeb feed 与网络形状共同影响效果，零/少样本结果不单独认证机制或大规模吞吐 |
| [Atomic Fact Decomposition Helps Attributed Question Answering](https://arxiv.org/html/2410.16708v1) | 2024-10-23 | 先分可归因事实再检索支持。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 保事实粒度、来源覆盖和检索成本，拆分若漏掉上下文或长程限定，局部对齐不保证整回答可追查 |
| [Influential Language Data Selection via Gradient Trajectory Pursuit](https://arxiv.org/html/2410.16710v1) | 2024-10-23 | 选择样本组时连同梯度方向的重复计算。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 投影、步长和代理训练增加成本，局部匹配不能给新目标或所有样本真实因果贡献 |
| [DENOASR: Debiasing ASRs through Selective Denoising](https://arxiv.org/html/2410.16712v1) | 2024-10-23 | 降噪后误差改善和分组差距需分别报。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 语音质量及标注人群影响结果，本项保受测 ASR 与训练人口，未据此作个人识别或通用公平证明 |
| [Collapse or Thrive? Perils and Promises of Synthetic Data in a Self-Generating World](https://arxiv.org/html/2410.16713v1) | 2024-10-23 | 递归合成需区分留存量、配比和计算配额。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 多保真实数据虽改变样本定义，也要相同训练/复用预算方可比较，不能把受测情境顺滑推广长期预训练 |
| [Magnetic Preference Optimization: Achieving Last-iterate Convergence for Language Models Alignment](https://arxiv.org/html/2410.16714v1) | 2024-10-23 | 偏好对策的末次迭代需要独立证明。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 定理前提和实际 token 级训练方案不同，保受测偏好源和训练预算，不能由有限动作博弈界证明一般策略全域收敛 |
| [Progressive Compositionality In Text-to-Image Generative Models](https://arxiv.org/html/2410.16719v1) | 2024-10-23 | 同场景改变单个组合关系后再训练生成方。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 正负图像质量和场景复杂度同时变化，优于样本集不能推独立 causal 提升或通用画质 |
| [DiffusionSeeder: Seeding Motion Optimization with Diffusion for Rapid Motion Planning](https://arxiv.org/html/2410.16727v1) | 2024-10-23 | 运动优化的扩散先验只负责给初值。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只取普通仿真及受控机械臂，具体场景、障碍几何和原优化器仍限制回退 |
| [Corrected Soft Actor Critic for Continuous Control](https://arxiv.org/html/2410.16739v1) | 2024-10-23 | 有界随机控制的动作密度受坐标变换影响。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 正则与采样分布改变会影响训练，雅可比后的密度最大值不能当安全或任意连续任务最优 |
| [The Scene Language: Representing Scenes with Programs, Words, and Embeddings](https://arxiv.org/html/2410.16770v1) | 2024-10-23 | 场景结构、实体描述与可见身份分别交付。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 几何关系和相似视觉 token 各有限制，不凭场景可渲染证明全世界状态或实体物理属性 |
| [Context-Aware LLM Translation System Using Conversation Summarization and Dialogue History](https://arxiv.org/html/2410.16775v1) | 2024-10-23 | 近期原对话与旧摘要各自占阅读预算。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 摘要丢失实体或纠错会把旧错误延续给翻译模型，试验依赖语对、历史管理与所用生成器 |
| [Sample-Efficient Curriculum Reinforcement Learning for Complex Reward Functions](https://arxiv.org/html/2410.16790v1) | 2024-10-23 | 稀疏复杂奖励先做训练阶段分配。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 所列控制场景的交互步数减少需对照奖励构造、课程与经验预算，不据此批准通用机器人控制 |
| [One-Step Diffusion Distillation through Score Implicit Matching](https://arxiv.org/html/2410.16794v1) | 2024-10-23 | 一步生成器的分布差可通过隐式 score 匹配训练。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 仅报告论文有限采样对照 |
| [Controlled Low-Rank Adaptation with Subspace Regularization for Continued Training on Large Language Models](https://arxiv.org/html/2410.16801v1) | 2024-10-23 | LoRA 约束更新方向时保新任务容量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 选子空间、保留样本和底座谱形状各有假设，不把局部保持视为无损跨域切换 |
| [Optimizing Chain-of-Thought Reasoning: Tackling Arranging Bottleneck via Plan Augmentation](https://arxiv.org/html/2410.16812v1) | 2024-10-23 | 先测计划安排失败再测按计划操作。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 可解析步骤不等真实环境功能等价，计划监督和闭环执行权各留校验 |
| [Guiding Reinforcement Learning with Incomplete System Dynamics](https://arxiv.org/html/2410.16821v1) | 2024-10-23 | 部分动力学只给策略更新提供代理。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只采正常仿真实验，不将模型局部有效或节省交互推出现实系统安全 |
| [Bridging Search and Recommendation in Generative Retrieval: Does One Task Help the Other?](https://arxiv.org/html/2410.16823v1) | 2024-10-23 | 共用生成式检索时分别检验搜索和推荐负迁移。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 多任务平均值掩盖任务退步，须保原域和生产索引／新物品时钟，不能从受测组推自动替换检索服务 |
| [Analyzing and Evaluating Correlation Measures in NLG Meta-Evaluation](https://arxiv.org/html/2410.16834v1) | 2024-10-23 | 评价指标的相关性受分组与系数定义共同影响。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 高相关并不能同时证明两个性质；样本人口、人评不确定度和评分聚合方式必须随结果给出 |
| [Trustworthy Alignment of Retrieval-Augmented Large Language Models via Reinforcement Learning](https://arxiv.org/html/2410.16843v1) | 2024-10-23 | 用数据把外源证据与参数事实冲突单独测。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 检索事实质量尚需自己验证，偏向上下文在它错误时不保证真值或授权，保限定数据与人工评分 |
| [ETHIC: Evaluating Large Language Models on Long-Context Tasks with High Information Coverage](https://arxiv.org/html/2410.16848v1) | 2024-10-23 | 长文评价加入高信息覆盖条件。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 正确率仍随任务闭包、标注方式和有效输入预算变化，不从覆盖率认定真的读取每段内容 |
| [Bridging the Modality Gap: Dimension Information Alignment and Sparse Spatial Constraint for Image-Text Matching](https://arxiv.org/html/2410.16853v1) | 2024-10-23 | 视觉文本匹配先验证跨模态维度对应。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 基于图片文本检索工作点，不能把自动对齐所学相关当成逐语义匹配，也不由离线检索指标授所有下游收益 |
| [Error Feedback under $(L_0,L_1)$-Smoothness: Normalization and Momentum](https://arxiv.org/html/2410.16871v1) | 2024-10-23 | 误差反馈与归一化动量的收敛条件分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 器件和通信量由具体 compressor 决定，定理不能替代未来模型的工程曲线 |
| [VistaDream: Sampling multiview consistent images for single-view scene reconstruction](https://arxiv.org/html/2410.16892v1) | 2024-10-23 | 多视角重建在父场景上共同修正。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保原定量视角和深度假设，多视角一致程度与几何真值、完全遮挡区域保真及采样费用不同 |
| [Bayes without Underfitting: Fully Correlated Deep Learning Posteriors via Alternating Projections](https://arxiv.org/html/2410.16901v1) | 2024-10-23 | 后验随机扰动保局部线性训练预测。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 训练值保持依线性化及有效秩，投影计算成本不能外推为任意模型不欠拟合 |
| [Hierarchical Clustering for Conditional Diffusion in Image Generation](https://arxiv.org/html/2410.16910v1) | 2024-10-23 | 层级聚类的编码和条件生成分开验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · §4 分 T1 的聚类、生成和 T3 条件消融，所测簇级形状可读不证明真实类别或多数据稳定 |
| [EnvBridge: Bridging Diverse Environments with Cross-Environment Knowledge Transfer for Embodied AI](https://arxiv.org/html/2410.16919v1) | 2024-10-23 | 环境可迁移经验先作提议再在当前约束复核。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 历史代码与动作可用性由当前环境决定，不允许拿环境相似度批准跨域真实动作 |
| [Pyramid Vector Quantization for LLMs](https://arxiv.org/html/2410.16926v1) | 2024-10-23 | 量化方向和增益由不同组件消费。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 方向格点降低存储不保证索引解码、解包和端到端单位成本，对照限各原模型、表示维度及所测设备 |
| [Math Neurosurgery: Isolating Language Models' Math Reasoning Abilities Using Only Forward Passes](https://arxiv.org/html/2410.16930v1) | 2024-10-23 | 仅前向选出的参数仍需数学与对侧任务配对干预。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 固定模板和多任务仅支持操作后局部差异，不能称某组唯一实现数学、普遍恢复全模型或作模型内定位真值 |
| [DiP-GO: A Diffusion Pruner via Few-step Gradient Optimization](https://arxiv.org/html/2410.16942v1) | 2024-10-23 | 扩散裁剪的层选择要和去噪时步绑定。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 单层被略过与采样步重用的费用不同，保原生权重、调参数据、裁剪开销和作者实测范围 |
| [Self-Evolving Multi-Agent Collaboration Networks for Software Development](https://arxiv.org/html/2410.16946v1) | 2024-10-23 | 普通代码任务的测试反馈可重提角色间消息。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 代码生成、自动测试和人工意图三者需要独立证据，不取自主越权或安全保证 |
| [Learning Mathematical Rules with Large Language Models](https://arxiv.org/html/2410.16973v1) | 2024-10-23 | 形式化规则的外推与同模板拟合分开验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只支持所列 synthetics 与模型训练，命中同映射不证明捕获任意推理法则 |
| [Proleptic Temporal Ensemble for Improving the Speed of Robot Tasks Generated by Imitation Learning](https://arxiv.org/pdf/2410.16981v1) | 2024-10-23 | 动作加快时区分纠偏、位置和原示范时标。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 速度变化仍依执行器、回环和安全抢占边界，报告仅取测量关系 |
| [Order Matters: Exploring Order Sensitivity in Multimodal Large Language Models](https://arxiv.org/html/2410.16983v1) | 2024-10-23 | 交互次序是多模态评测的一项自变量。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 波动可能由模板和位置共同产生，宜保原任务排序，不从变换后分值解释所有语义能力 |
| [Exploring Forgetting in Large Language Model Pre-Training](https://arxiv.org/html/2410.17018v1) | 2024-10-23 | 预训练忘却需跟踪同一实体与上下文。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 同实体是否读出取决于训练暴露时钟、题面和关联事实，不能把单 checkpoint 评分代替实际训练记录或长期保留 |
| [SG-FSM: A Self-Guiding Zero-Shot Prompting Paradigm for Multi-Hop Question Answering Based on Finite State Machine](https://arxiv.org/html/2410.17021v1) | 2024-10-23 | 多跳问答将检索与终止条件显式区分。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 状态名不是执行状态证据，保每个 hop 命中的正文、预算和错误回退，由原评价确认能否改善最终答复 |
| [Insights on Disagreement Patterns in Multimodal Safety Perception across Diverse Rater Groups](https://arxiv.org/html/2410.17032v1) | 2024-10-23 | 审核评价中的标注群体分歧是实测变量。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只采脱离高风险内容的汇总，不以权威均值覆盖组间反证 |
| [Arabic Dataset for LLM Safeguard Evaluation](https://arxiv.org/html/2410.17040v1) | 2024-10-23 | 地方语言审核量尺需保标注和自动评分分布。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 仅采定防御测量设计与汇总，不转载测试提示；语言理解、区域人口与标签预算决定比较 |
| [Optimizing Mixture-of-Experts Inference Time Combining Model Deployment and Communication Scheduling](https://arxiv.org/html/2410.17043v1) | 2024-10-23 | MoE 放置与 dispatch 顺序共享拥塞约束。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 · `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#expert-mapping-还要吸收设备速度的时间变化) 保专家放置、设备速度与实际通信预算 |
| [UnStar: Unlearning with Self-Taught Anti-Sample Reasoning for LLMs](https://arxiv.org/html/2410.17050v1) | 2024-10-23 | 遗忘训练保对照三类留存结果。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只取授权防御性删除评价，未证明所有改写、服务缓存和真实训练来源已不可恢复 |
| [Optimal Design for Reward Modeling in RLHF](https://arxiv.org/html/2410.17055v1) | 2024-10-23 | 偏好对采集可用信息量目标分配固定预算。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 每次标注的代价、模型特征与历史人群决定误差，不能从理论预算推任意开放奖励模型 |
| [FlowTracer: A Tool for Uncovering Network Path Usage Imbalance in AI Training Clusters](https://arxiv.org/html/2410.17078v1) | 2024-10-23 | 链路流数的失衡与链路时钟分开观察。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 仅取网络诊断，避免包含操作细节 |
| [Continuous Speech Tokenizer in Text To Speech](https://arxiv.org/html/2410.17081v1) | 2024-10-23 | 连续语音表示用条件生成恢复细节。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 少离散损失仍增加连续条件接入和模型依赖，语音质量人评、口音和实时性不由单分数认证 |
| [Masked Differential Privacy](https://arxiv.org/html/2410.17098v1) | 2024-10-23 | 给遮挡数据的差分隐私声明保同一邻接定义。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 核原数学假设和训练预算，不把形式相邻范围外的信息视为自动保护 |
| [Human-LLM Hybrid Text Answer Aggregation for Crowd Annotations](https://arxiv.org/html/2410.17099v1) | 2024-10-23 | 标注聚合时明确人工和模型分别读到哪些答案。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 语义近似不代表标准答案一致，按现任务的人工作业与审查成本测，不将模型增益外推为可取消人工标注 |
| [Enhancing Answer Attribution for Faithful Text Generation with Large Language Models](https://arxiv.org/html/2410.17112v1) | 2024-10-23 | 来源归属要按真正声明粒度评价。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 断句和摘要改变命题人口，标签支持不等答案完全可追溯 |
| [Exploring RL-based LLM Training for Formal Language Tasks with Programmed Rewards](https://arxiv.org/html/2410.17126v1) | 2024-10-23 | 程序奖励的可验证结果和探索稳定性分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 只採封闭的良性任务 |
| [PAPILLON: PrivAcy Preservation from Internet-based and Local Language MOdel ENsembles](https://arxiv.org/html/2410.17127v1) | 2024-10-23 | 本地重写、远端回答与本地整合是三个信任边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 留在本地的上下文与实际对外发出的文本须独立测试；在给定人群和 evaluator 的泄漏更低不等保密或批准对外披露 |
| [Aligning Large Language Models via Self-Steering Optimization](https://arxiv.org/html/2410.17131v1) | 2024-10-23 | 自己产生的偏好对仍要独立验证。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 选择强度和评价偏好共享可能使指标改善，独立答案质量、失败分布与训练费用仍需核实 |
| [LiNeS: Post-training Layer Scaling Prevents Forgetting and Enhances Model Merging](https://arxiv.org/html/2410.17146v1) | 2024-10-23 | 按深度调模型 patch 时保目标和非目标任务。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保 checkpoint 身份、目标类和共享参数，不能用 merge 后平均分代过去任务的单项回归 |
| [Are Visual-Language Models Effective in Action Recognition? A Comparative Study](https://arxiv.org/html/2410.17149v1) | 2024-10-23 | 视频源模型的帧级分割与整段识别分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 精确值更多不能推出动作时间定位有效，动作切分的局部任务和真实控制用途分开 |
| [Improving Pinterest Search Relevance Using Large Language Models](https://arxiv.org/html/2410.17152v1) | 2024-10-23 | 搜索相关性教师离线扩标签并保廉价在线学生。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 放量效果依作者产品与日志人口，行为、翻译特征与升级制品共变，不能隔离任何一项的普遍收益 |
| [Interchangeable Token Embeddings for Extendable Vocabulary and Alpha-Equivalence](https://arxiv.org/html/2410.17161v1) | 2024-10-23 | 词表外符号可互换也要保绑定身份。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 合成复制和重命名规则下表达成立不证自然语义、任意新增符号或训练免重估 |
| [Self-calibration for Language Model Quantization and Pruning](https://arxiv.org/html/2410.17170v1) | 2024-10-23 | 用模型自身样本作后训练量化校准需保审阅对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 采样成本、数据从模型来、应用人口和低比特回归彼此独立，不能代真实部署验证或训练语料溯源 |
| [From Attention to Activation: Unravelling the Enigmas of Large Language Models](https://arxiv.org/html/2410.17174v1) | 2024-10-23 | 首 token 注意力与激活异常必须分别做针对性检查。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 · `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#sink-与-outlier-需要跨-token跨深度共同诊断) 已分 token 归一与跨层 outlier |
| [Emphasizing Discriminative Features for Dataset Distillation in Complex Scenarios](https://arxiv.org/html/2410.17193v1) | 2024-10-23 | 合成小集所强调的区域需与数据代表性分别测量。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 教师特征、区域选择和采样数影响有效性，小范围与阈值指标不证完整数据可替代 |
| [Representation Shattering in Transformers: A Synthetic Study with Knowledge Editing](https://arxiv.org/html/2410.17194v1) | 2024-10-23 | 知识编辑前后分别验证原关系几何与被改事实。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 合成任务支持表征关系反例，不能由此从任意真实编辑识别内部知识碎裂 |
| [Language Model Non-myopic Generation for Reasoning and Planning](https://arxiv.org/html/2410.17195v1) | 2024-10-23 | 规划前看后续候选时需要独立费用与校准对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 较多试探牺牲生成预算，不能将成功路径自评分代实际执行和部署授权 |
| [VoiceBench: Benchmarking LLM-Based Voice Assistants](https://arxiv.org/html/2410.17196v1) | 2024-10-23 | 语音助手同时对齐输入人物条件与输出事实。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · ASR/TTS 路径和端到端系统同时变更，语音识别、回答正确和时延须各留评价 |
| [MiniPLM: Knowledge Distillation for Pre-Training Language Models](https://arxiv.org/html/2410.17215v1) | 2024-10-23 | 预训练蒸馏先按整序列差分选语料。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 保论文阶段分责 |
| [Few-shot In-Context Preference Learning Using Large Language Models](https://arxiv.org/html/2410.17233v1) | 2024-10-23 | 偏好示范支持的奖励候选仍需人和环境约束。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 语言建议不证明实际行为获准、能泛化或不需标注 |
| [Fine-Tuning Large Language Models to Appropriately Abstain with Semantic Entropy](https://arxiv.org/html/2410.17234v1) | 2024-10-23 | 拒答训练要按正确率与参与程度联合核验。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 熵高低取决于采样和 entailment，受测长短问答不能代医学法律结论或真假校准保证 |
| [Large Language Models Empowered Personalized Web Agents](https://arxiv.org/html/2410.17236v1) | 2024-10-23 | 个人偏好在封闭网页角色中是另一个评价输入。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 仅使用离线模拟，不授权读取用户资料、对外操作或返推真实人群行为 |
| [SELA: Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/html/2410.17238v1) | 2024-10-23 | 迭代 AutoML 需保存实验状态而非只留最高得分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 独立测目标过拟合、数据访问、训练开销和重跑条件，不能由一次得分保证流程通用 |
| [LVSM: A Large View Synthesis Model with Minimal 3D Inductive Bias](https://arxiv.org/html/2410.17242v1) | 2024-10-23 | 新视角生成两种模型保不同的可复用场景表示。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 实验限有姿态的输入、多视角误差和作者模型预算，不证明未观察几何恢复或视频任意运动 |
| [Breaking the Memory Barrier: Near Infinite Batch Size Scaling for Contrastive Loss](https://arxiv.org/html/2410.17243v1) | 2024-10-23 | 全批负例不变时用跨 rank LSE 合并分片。3 + 2 + 3 = 8 | 深入完成 | 整合 · `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#collective-进入计算图后completion-也成为-autograd-语义) 写入 ring 对比分母与梯度归属 |
| [Towards Reliable Evaluation of Behavior Steering Interventions in LLMs](https://arxiv.org/html/2410.17245v1) | 2024-10-23 | 激活干预要用持出语境和额外效应验证。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只取良性干预的评价准则，不复用高风险提示或声称可全面控制行为 |
| [Learning Precise, Contact-Rich Manipulation through Uncalibrated Tactile Skins](https://arxiv.org/html/2410.17246v1) | 2024-10-23 | 低分辨触觉用于局部接触反馈依然要核部署成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保原传感器人口、训练重复和常规台架；可以结算配准与新硬件失败，不能将受限任务成功推广物理安全 |
| [PyramidDrop: Accelerating Your Large Vision-Language Models via Pyramid Visual Redundancy Reduction](https://arxiv.org/html/2410.17247v1) | 2024-10-23 | 视觉 token 随深度裁剪须保之前层的读写资格。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 形状、裁剪率及序列布局依具体 LVLM，后段少 token 不授小字和细节都无损，也不等全局端到端固定比例加速 |
| [JMMMU: A Japanese Massive Multi-discipline Multimodal Understanding Benchmark for Culture-aware Evaluation](https://arxiv.org/html/2410.17250v1) | 2024-10-23 | 语言迁移评价需要区分广泛和地方情境。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 模板、语言、文化人口与标注解释不同，不能将一个总分解释为人群能力或通用基准同分 |
| [Altogether: Image Captioning via Re-aligning Alt-text](https://arxiv.org/html/2410.17251v1) | 2024-10-23 | 旧 alt-text 先与图像证据重新校对再用于训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 旧 metadata 可能含现图不可见事实，合成描述只能保所测读取和作者约束 |
| [A Simple Model of Inference Scaling Laws](https://arxiv.org/html/2410.16377v1) | 2024-10-23 | 多次生成覆盖率须把试次相关性与题目异质性分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 独立试次、隐藏难度人口与样本顺序影响曲线，不能从经验拟合倒推唯一学习算法或测试时计算线性收益 |
| [GE2E-KWS: Generalized End-to-End Training and Evaluation for Zero-shot Keyword Spotting](https://arxiv.org/html/2410.16647v1) | 2024-10-23 | 定制词检测把注册短语原型和测试阈值分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 阈值依所测语言、录制条件、字词及误报成本，窄限关键词检测，且无说话人身份推断 |
| [GazeMoDiff: Gaze-guided Diffusion Model for Stochastic Human Motion Prediction v2](https://arxiv.org/html/2312.12090v2) | 2024-10-23 | 重要修订。凝视条件的人体动作预测增加同基线的输入控制。不重复评分。 | 深入完成 | 仅报告 · 保持真值未来动作、动作指标和人评主观可信度三者分开，不能据作者可视化推出工作环境安全 |
| [Designing Network Algorithms via Large Language Models v2](https://arxiv.org/html/2404.01617v2) | 2024-10-23 | 重要修订。以候选流失和保留轨迹检验 ABR 自动设计。不重复评分。 | 深入完成 | 仅报告 · 仅取良性可复现媒体自适应控制，非真实网络泛化或外部运行权限 |
| [Stacking Your Transformers: A Closer Look at Model Growth for Efficient LLM Pre-Training v2](https://arxiv.org/html/2405.15319v2) | 2024-10-23 | 重要修订。模型增长新增 Samba 混合状态空间与瞬态检查。不重复评分。 | 深入完成 | 仅报告 · 训练比较仍须收取 base 成本并对齐目标 loss/数据，混合模型与稠密 Transformer 不能共用单一加速比例 |
| [Towards Understanding the Working Mechanism of Text-to-Image Diffusion Model v2](https://arxiv.org/html/2405.15330v2) | 2024-10-23 | 重要修订。扩散条件消融新增具名参考图分支。不重复评分。 | 深入完成 | 仅报告 · 两类参考图模型的注入路径、采样步和定性样图不同，没有证成任何条件都可安全提前停用或保持细节 |
| [Thinking Forward: Memory-Efficient Federated Finetuning of Language Models v2](https://arxiv.org/html/2405.15551v2) | 2024-10-23 | 重要修订。前向联邦适配拆解客户端每步与服务端每轮的计算账。不重复评分。 | 深入完成 | 仅报告 · 每层矩阵乘成本是简化假设，通信字节与每轮/每步的计算量须分别核，客户端内存减小不等全流程节省，保作者量测和估算角色 |
| [4Diffusion: Multi-view Video Diffusion Model for 4D Generation v2](https://arxiv.org/html/2405.20674v2) | 2024-10-23 | 重要修订。四维视频扩散修订披露越过八帧的时序反证。不重复评分。 | 深入完成 | 仅报告 · v1 已有多视点训练与 anchor loss，后者不能消除该反例；新增的是局限与图证 |
| [GLBench: A Comprehensive Benchmark for Graph with Large Language Models v3](https://arxiv.org/html/2407.07457v3) | 2024-10-23 | 重要修订。图语言基准新增同数据的模型容量对照。不重复评分。 | 深入完成 | 仅报告 · 数据集/任务/预训练接口耦合留在作者配置，不从拟合曲线接受普遍扩展规律 |
| [Compress Guidance in Conditional Diffusion Sampling v2](https://arxiv.org/html/2408.11194v2) | 2024-10-23 | 重要修订。稀疏 guidance 新增保留时步策略的对照。不重复评分。 | 深入完成 | 仅报告 · 固定 ImageNet/采样器下报质量与运行价，不把较少 guidance 调用改写为较少去噪步或其它模型等价 |
| [VPTQ: Extreme Low-bit Vector Post-Training Quantization for Large Language Models v2](https://arxiv.org/html/2409.17066v2) | 2024-10-23 | 重要修订。向量量化修订分开低位权重和确实可用的 kernel。不重复评分。 | 深入完成 | 仅报告 · 保权重格式、软件、设备/配置和没有可比 kernel 的空格，不能把位宽直接换算成端到端吞吐 |
| [Context-Parametric Inversion: Why Instruction Finetuning May Not Actually Improve Context Reliance v2](https://arxiv.org/html/2410.10796v2) | 2024-10-23 | 重要修订。上下文依赖反转新增关键上下文数据子集与完整微调对照。不重复评分。 | 深入完成 | 仅报告 · 性能变化只限作者数据、模型和评测冲突，筛选不证明任意语境的记忆归因 |
| [Critical Phase Transition in Large Language Models v2](https://arxiv.org/html/2406.05335v2) | 2024-10-23 | 重要修订。温度相关统计的新版增加跨 Pythia 模型的量测。不重复评分。 | 深入完成 | 仅报告 · token/词性映射与序列采样长度绑定，积分相关的实测现象不能代替模型普遍趋临界的理论或生成质量条件 |
| [WavTokenizer: an Efficient Acoustic Discrete Codec Tokenizer for Audio Language Modeling v2](https://arxiv.org/html/2408.16532v2) | 2024-10-23 | 重要修订。声学 codec 修订增加听感对照与声学码本诊断。不重复评分。 | 深入完成 | 仅报告 · 音频 token 预算、客观和主观指标须一起保留，单听感结果不授语义、ASR 或通用音频生成质量 |
| [BRIGHT v2 增加检索质量到回答结果的系统对照](https://arxiv.org/html/2407.12883v2) | 2024-10-23 | 重要修订。不同比较检索器的 StackExchange 问答结果首次形成系统对照，与检索排名测量分开。不重复评分。 | 深入完成 | 仅报告 · 保每套生成与评判身份、理想检索条件及不同任务的可比界限 |

## 4. 证据与知识整合

### [OpenAI sCM 作者补发特定硬件的延迟实测](https://openai.com/index/simplifying-stabilizing-and-scaling-continuous-time-consistency-models/)

10-23 RSS 时间 10:00Z，属本窗。今可读作者原文报告 1.5B sCM 的 ImageNet 512×512、两步生成、单 A100 单样本 0.11 秒，并说明未专门优化工程。更早 [2410.11081v1](https://arxiv.org/html/2410.11081v1) §5.2/Fig1/Tables1–2 已披 FID、模型规模、NFE 与采样计算，原件没有这项同样口径的 A100 壁钟。官方文声称与扩散路线相差约 50 倍，未给匹配图像质量、比较网络／kernel 与重复试验；只接纳带设备的绝对数据点，不能由步数或单卡数字给服务 SLO，也不据它重收训练机制。

### [Claude 托管交付及客户端 beta 兼容修订](https://github.com/anthropics/anthropic-sdk-python/compare/v0.37.0...v0.37.1)

10-22T15:00:07Z [v0.37.0 原发布](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.37.0) 先于北京时间窗口，[PyPI](https://pypi.org/pypi/anthropic/0.37.0/json) 的 wheel 16:06:23.310905Z 则属本窗。初版轮子包含原标签已经承诺的 typed beta、不同 provider 的适配和重试修订，不用一次上传把这些再次记为原创。相较 .37.0，[v0.37.1](https://pypi.org/pypi/anthropic/0.37.1/json) 所对应 Git 精确差分才改动 Bedrock/Vertex 接受 beta 查询形式的普通消息路径，轮子 19:15:01.802842Z。Bedrock 和 Vertex 的作者发布分别在 10-22T17:00:00Z 和 23:08:47Z，说明该产品在特定托管路由可用，当前后续 Haiku 摘要不回填。没有运行托管端、权限或恢复试验。前一日模型与桌面 beta 原证见[前一日](../23/README.md)，本日只核普通消息注册、兼容和交付边界。

### [OpenAI Python 异步首个传输异常的剩余预算](https://github.com/openai/openai-python/compare/v1.52.0...v1.52.1)

[v1.52.1 原发布](https://github.com/openai/openai-python/releases/tag/v1.52.1) 10-22T19:55:49Z，[PyPI wheel](https://pypi.org/pypi/openai/1.52.1/json) 再后约半分钟，均在本窗。#1803 的异步通用异常分支以 `remaining_retries > 0` 取代尝试过的次数，起始时 `retries_taken = 0` 与仍有预算可以同时成立。#1806 用 mock 分 status 与抛异常、同步与异步路线，源码限定为当前分支，既没有发送线上请求，也不能据可重试推出服务端只执行一次或证明所有异常都应重试。与 Claude SDK 的同机制库修订分库存证。

### [Janus 理解评测适配与提示协议](https://github.com/open-compass/VLMEvalKit/pull/541)

[VLM 框架适配](https://github.com/open-compass/VLMEvalKit/pull/541.patch) 10-23T05:50:14Z 打开、08:09:55Z 合并；[Janus 自身公告](https://github.com/deepseek-ai/Janus/commit/78aa8ad49dfb6f97470b230e0c4258a3454f65f7.patch) 06:09:31Z 提交仅 README 指向该 PR，公开原件由 PR 证日。最终补丁并列模型登记、图文映射、图片占位和实际调用原模型的语言生成，数据集相关 system prompt 影响计分接口，核默认采样设置、处理图像顺序与评分协议才可复现。现有 Janus 权重和理解/生成双路径早已归 [10-19 Daily](../19/README.md)，此工件不新增推理能力或论文已复现证据。

### [Meta Llama Stack 评测和数据提供方职责形成真实主线](https://github.com/ogx-ai/ogx/commit/821810657fd2cf7c8bad804a17169add791f23bf)

[初版接口 #287](https://github.com/ogx-ai/ogx/commit/e45f121c77d709c313910011d23e7ce4fd4c24b2) 在 10-22T15:45:06Z 初开（上一北京日）；合主线 16:31:19Z 后分成数据登记/读行、评分函数及 eval 批次或 job 接口。此升级不能仅以初开再记新设计，仍有待实测的协议。接着 #288 10-22T23:12:16Z 原提交加入 meta-reference 的 datasets／DatasetIO 路由和数据参数，仔细区分 provider 实现与 eval job 上生产。#267 代理 session 读/删、#281 解码约束、#221 Qdrant、#289 Together 按同家族实际 patch 承载，站内语义限制与依赖见侧记。上一日 0.0.43 轮子并不含本日主线变化，下一 0.0.44 的 PyPI 在 BJT 10-24；不泛化到各 provider 共享同一模式或发布成熟度。

### [Understanding the Effect of Algorithm Transparency of Model Explanations in Text-to-SQL Semantic Parsing](https://arxiv.org/html/2410.16283v1)

原公告 New [#4](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item4)，精确 v1。精确 v1 的用户试验将同一查询程序展示为三档解释，约百名参与者在人工任务中分别记录依赖、正确性、时间及信任变化。中档解释组在受测交互的后段表现提高，但展示内容也随档位变化，不能从界面结果背书数据库正确性或一般信任曲线。

### [In-the-loop Hyper-Parameter Optimization for LLM-Based Automated Design of Heuristics](https://arxiv.org/html/2410.16309v1)

原公告 New [#19](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item19)，精确 v1。LLaMEA-HPO 的流程和在线装箱、黑盒优化、TSP 实验将外层结构生成和内层参数搜索分责。报告在普通封闭优化回合中比较固定目标下的收益和 LLM 查询费用。每个候选额外的内环评估须计完整目标调用，不能只按语言模型请求数量宣布总成本更低。

### [Steering Large Language Models using Conceptors: Improving Addition-Based Activation Engineering](https://arxiv.org/html/2410.16314v1)

原公告 New [#21](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item21)，精确 v1。§3 用激活二阶统计定义受 aperture 控制的 conceptor，§4.1–4.2 比单方向和组合函数的输出。近似投影、均值中心化、幅值和模板改变有效性，Boolean 聚合的局部对照不提供任意风格可控或语义硬保证。

### [VipAct: Visual-Perception Enhancement via Specialized VLM Agent Collaboration and Tool-use](https://arxiv.org/html/2410.16400v1)

原公告 New [#48](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item48)，精确 v1。VipAct §§3–5 把细节问题分给视觉专家和专用消费者，由 orchestrator 组装证据，再以 BLINK、MMVP 与去模块结果检验。部分基线缺多图入口，增益限同协议和接入工具可用的角色。仅静态审阅普通视觉 QA，不从编排推广外部执行权限。

### [Subword Embedding from Bytes Gains Privacy without Sacrificing Accuracy and Complexity](https://arxiv.org/html/2410.16410v1)

原公告 New [#53](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item53)，精确 v1。SEB §4 对每个已有 subword 内部用共享字节表示合成词元向量，下游序列长度保持，词项表尺寸与计算量分开。§5 比普通翻译、分类和语言建模以及作者有限防御测试，字节词表小不能推形式隐私、安全或全部训练配置无额外开销。

### [AttentionPainter: An Efficient and Adaptive Stroke Predictor for Scene Painting](https://arxiv.org/html/2410.16418v1)

原公告 New [#57](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item57)，精确 v1。作者 Predictor/Fast Stroke Stacking 与 Stroke-density Loss 提出参数化笔划、按不相交关系安排绘制，用小笔划适配细节。训练效率与重构结果须回到所测 renderer、分辨率和轨迹先验，单次预测不保证任意笔划顺序有同样结构。

### [Pantograph: A Machine-to-Machine Interaction Interface for Advanced Theorem Proving, High Level Reasoning, and Data Extraction in Lean 4](https://arxiv.org/html/2410.16429v1)

原公告 New [#62](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item62)，精确 v1。Pantograph §4.2–4.4 分离持有目标状态、施加 tactic、回读分支变化。子目标可共享 metavariable，不能把分支结果简单独立拼接。§5 MiniF2F 对照只说明受测证明和搜索接口，真实有效性仍由 Lean 内核验，模型的分数和对状态的观察权各有责任。

### [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](https://arxiv.org/html/2410.16438v1)

原公告 New [#66](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item66)，精确 v1。AlignVSR §2.2 给视频到音频 unit bank 的跨模态注意，再用训练时帧级声音对齐约束局部读出。§3.1、§4/Table 1 的基本对照覆盖 LRS2 和 CNVSRC.Single，Table 2 只在 LRS2 上对比更强的系统。推理仍用训练得出的音频 unit bank。推理只接收视频，训练用同步音频提供帧级对齐监督，训练样本匹配的局部误差不外推录制环境。

### [Improving Neuron-level Interpretability with White-box Language Models](https://arxiv.org/html/2410.16443v1)

原公告 New [#69](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item69)，精确 v1。CRATE §4–5 将稀疏编码近似演算写进块，§5.2–5.4 在近似配对模型和训练阶段上分读任务损失、自动神经元描述与消融。阈值、模拟模型和参照评判会改变分值，额外可读性不证明全部神经元语义被独立识别。

### [Automated Planning Domain Inference for Task and Motion Planning](https://arxiv.org/html/2410.16445v1)

原公告 New [#71](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item71)，精确 v1。§§III–V 用演示的物体关系与状态序列推断候选前后件，再用显式低层规划和验证问题筛选；Fig4/5 计成功和规划调用，Table I 与 Fig7 分组合任务和实际普通桌面演示。完整域正确、真实执行安全和测试身份外的物体条件都需独立证据。

### [To the Globe (TTG): Towards Language-Driven Guaranteed Travel Planning](https://arxiv.org/html/2410.16456v1)

原公告 New [#75](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item75)，精确 v1。TTG §§3–5 在固定数据与合成请求语义下把 JSON 中间结构交 MILP，分测还原准确度、可解时延与人评。可满足性只对所提取字段和当前资源库存，译错或缺条件时求解器仍可能给出合法旧问题答案。

### [Beyond Browsing: API-Based Web Agents](https://arxiv.org/html/2410.16464v1)

原公告 New [#80](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item80)，精确 v1。Beyond Browsing §§4–6 在 WebArena 的受控服务上比页面、API 和混合访问，按可用端点、文档质量和任务类别分报。混合总体成功率 35.8% 仍受自建 API 接入、现有世界、共享基础模型与失败分布限制，保留离线良性结果，无真实服务执行依据。

### [DocEdit-v2: Document Structure Editing Via Multimodal LLM Grounding](https://arxiv.org/html/2410.16472v1)

原公告 New [#83](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item83)，精确 v1。DocEdit-v2 §§3–4 保留用户描述、区域定位和重新表述的命令，§§5–7 T1–3 分测命令、定位和最终合成。数值约束和布局局部保留不同目标，图像合成效果不认证真实文档数据可信。

### [In Search of the Successful Interpolation: On the Role of Sharpness in CLIP Generalization](https://arxiv.org/html/2410.16476v1)

原公告 New [#85](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item85)，精确 v1。§§2–3 对 CLIP zero-shot/finetuned 的插值路径分别试总体 adaptive sharpness 和逐层异常。总尖锐度非稳定 OOD 指标，局部定位只是对所测数据、模型和插值轴的诊断，不能通用选择模型合并系数。

### [Identifying Sub-networks in Neural Networks via Functionally Similar Representations](https://arxiv.org/html/2410.16484v1)

原公告 New [#87](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item87)，精确 v1。§§3–5 用 Gromov–Wasserstein 比较成对输入产生的内部表示，T2 用结构已知的合成任务，另有 NLP 任务；相似度关注输入关系的几何，不能把局部替换效应外推为唯一可解释功能或普遍干预因果性。

### [BIG5-CHAT: Shaping LLM Personalities Through Training on Human-Grounded Data](https://arxiv.org/html/2410.16491v1)

原公告 New [#92](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item92)，精确 v1。BIG5-CHAT §§3–5 比合成对话训练、SFT/DPO 和提示，分读行为量尺相关与普通推理。生成者是特定模型，问卷和人类人格实体不同，保文本风格测量、所列数据分布和受限能力压力，未采个人识别或操纵。

### [SINGAPO: Single Image Controlled Generation of Articulated Parts in Object](https://arxiv.org/html/2410.16499v1)

原公告 New [#95](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item95)，精确 v1。SINGAPO §§3–4 将可见部件和关节树作为不同输入，引导离散关系与形状参数生成，分整体、部件及可动边界指标。受训练形状族和单图歧义制约，符合作品外观不能直接说明实物尺寸与控制都正确。

### [Rulebreakers Challenge: Revealing a Blind Spot in Large Language Models' Reasoning with Formal Logic](https://arxiv.org/html/2410.16502v1)

原公告 New [#98](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item98)，精确 v1。RULEBREAKERS §§3–6 以两类逻辑规则构造结果一致性反例，按原模型、成对准确率和置信度评分。语言常识可改语义条件，规则冲突可能被样本构造放大，不能据此判所有任务推理不可靠。

### [Do Audio-Language Models Understand Linguistic Variations?](https://arxiv.org/html/2410.16505v1)

原公告 New [#101](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item101)，精确 v1。RobustCLAP §§3.1–3.2 建原音频问法的释义、按多视角对比约束分开，§5 比音频检索及零样本分类。释义质量和语义不变要求由给定任务与人评支持，不能外推新语言或所有音频。

### [Learning from others' mistakes: Finetuning machine translation models with span-level error annotations](https://arxiv.org/html/2410.16509v1)

原公告 New [#103](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item103)，精确 v1。TWA §4 对错误位置给加权 unlikelihood，把已经被错误前缀带偏的后文从正监督中移开。§§5–6/T5 对同源翻译数据的 SFT、DPO 与负损失比较。人工 span 标签、错误粒度及语言对影响收益，不能把局部反例当通用 preference 数据。

### [TIPS: Text-Image Pretraining with Spatial Awareness](https://arxiv.org/html/2410.16512v1)

原公告 New [#104](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item104)，精确 v1。TIPS §§3–4 分开合成描述、原描述混合、视觉分支掩码与自蒸馏，Appendix Tables 5–6 对这些成本和代表任务单测。一个文本图像模型的 dense/global 边界随任务、数据规模和 teacher 变化，非所有合成描述都改善空间理解。

### [Scalability of memorization-based machine unlearning](https://arxiv.org/html/2410.16516v1)

原公告 New [#106](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item106)，精确 v1。§§2.2–4 在所测集用更便宜 proxy 排序并测近似遗忘的性能、重复步骤的集中度与代价。只取授权防御评估；抽样高效与原标签排序相似不能证明训练数据已从衍生物或所有接口删除。

### [Bayesian scaling laws for in-context learning](https://arxiv.org/html/2410.16531v1)

原公告 New [#117](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item117)，精确 v1。§§3–4.1 在 GINC 合成生成任务拟合贝叶斯曲线并与经验曲线比较，把先验权重、示范效率和观测概率区分。只采良性合成原理和拟合结果，参数可解释不等真实 LLM 内部算法，不采用其他实验的规避内容。

### [Large Body Language Models](https://arxiv.org/html/2410.16533v1)

原公告 New [#118](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item118)，精确 v1。 同族 [N99 数据论文](https://arxiv.org/html/2410.16503v1) 另证 Allo-AVA，按一个家族。LBLM-AVA §§2–4 分输入语言和声音、姿态嵌入、并行扩散和时序后处理。N99 Allo-AVA 同来源配套数据按同族记录，以作者关键点适用域和同步质量作为附属工件证据。只取普通虚拟 avatar，无说话者识别和普适设备速度。

### [No more hard prompts: SoftSRV prompting for synthetic data generation](https://arxiv.org/html/2410.16534v1)

原公告 New [#119](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item119)，精确 v1。SoftSRV §§2–3 训练 contextual soft prompt，保持大生成模型冻结，再用产物微调同 Gemma 2B 并核 MAUVE 和下游。训练对目标样本与生成器可微入口有依赖，不证明覆盖真实分布或其他生成器泛化。

### [A Theoretical Understanding of Chain-of-Thought: Coherent Reasoning and Error-Aware Demonstration](https://arxiv.org/html/2410.16540v1)

原公告 New [#122](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item122)，精确 v1。§§3–4 的 Coherent CoT 允许模型用早期中间状态，而逐步 ICL 控制不同。固定构造下对独立中间扰动更敏感，并有限试用正确与错误成对示范。理论假设、人工示范和误差类型须保持，不能外推任意语言模型。

### [Can Transformers In-Context Learn Behavior of a Linear Dynamical System?](https://arxiv.org/html/2410.16546v1)

原公告 New [#127](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item127)，精确 v1。§3–4 用输入观测和可选的线性系统参数分别测隐藏状态／下一观测，Kalman filter 作对照，Fig.3 有参数缺失配置。线性协方差、数据发生器和训练长度是条件，同组估计性能不证内部学习了任意滤波算法。

### [Implicit Contact Diffuser: Sequential Contact Reasoning with Latent Point Cloud Diffusion](https://arxiv.org/html/2410.16571v1)

原公告 New [#136](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item136)，精确 v1。Implicit Contact Diffuser 原方法先生成接触关系的潜在序列，再交给 MPC 执行约束。对原线缆布置／折叠台架仅采用阶段建议与连续优化的责任切分，实际控制安全、物性和传感变化需要另验。

### [Optimizing LLMs with Direct Preferences: A Data Efficiency Perspective](https://arxiv.org/html/2410.16586v1)

原公告 New [#141](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item141)，精确 v1。作者 DPO 数据实验分别改变样本量、来源和训练偏好配对，在受测开源底座上看通用表现与对照组合。有效性与区间关系只对原选择和偏好生成者成立，不能以数据量或同评判器分值替代现有任务验证。

### [Distill-SynthKG: Distilling Knowledge Graph Synthesis Workflow for Improved Coverage and Efficiency](https://arxiv.org/html/2410.16597v1)

原公告 New [#146](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item146)，精确 v1。Distill-SynthKG §§3–5 先给片段补足上下文再抽实体、关系和命题，蒸馏只是替代原多步生成者；§7 比 triplet 覆盖和跨框架多跳回答。更多边不保证可信事实，来源保留、重复处理与生成成本仍计。

### [MotionGlot: A Multi-Embodied Motion Generation Model](https://arxiv.org/html/2410.16623v1)

原公告 New [#154](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item154)，精确 v1。MotionGlot 的训练把不同 embodiment 的时序动作映射到同一指令交互范式，同时保各行动维数和解码身份。六组任务比较在限定 embodiment/数据上有效，动作表示相容不授跨硬件控制与现场安全。

### [Benchmarking Smoothness and Reducing High-Frequency Oscillations in Continuous Control Policies](https://arxiv.org/html/2410.16632v1)

原公告 New [#159](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item159)，精确 v1。作者把损失正则和网络结构平滑分开，在 Gymnasium 和普通操纵台架看高频量、任务收益及是否响应快。观测频率、控制器与动力学约束决定实际负担，平滑分改善不代成功、安全和重新调参的成本。

### [LLMScan: Causal Scan for LLM Misbehavior Detection](https://arxiv.org/html/2410.16638v1)

原公告 New [#162](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item162)，精确 v1。LLMScan §§3–4 比较模型层级与 token 级内部统计，分别报告受测防御监测 AUC、正确率和检测开销。信号只支持所列模型和离线参照，统计依赖不等机制因果或上线授权。

### [A Statistical Analysis of LLMs' Self-Evaluation Using Proverbs](https://arxiv.org/html/2410.16640v1)

原公告 New [#163](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item163)，精确 v1。§§2–4 用 300 个成对谚语的替代字句分别评文本含义、打分偏移和跨模型差，Fig/T 表只说明这组语义判断和作者人群。题面语义一致的人工假设、群组和模板改变结论，不能由此评价所有语言模型的自评资格。

### [Semantic-guided Search for Efficient Program Repair with Large Language Models](https://arxiv.org/html/2410.16655v1)

原公告 New [#170](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item170)，精确 v1。精确 v1 对普通故障修复的 beam 扩宽、权重量化和逐 beam 执行分开，测试源中按候选语义合并或重用后测代码补丁结果。验证成本、base 模型和真实 GPU 工作集各核；仅取善意单测修复，不把离线结果推广系统入侵或完整正确性。

### [Dual-Model Defense: Safeguarding Diffusion Models from Membership Inference Attacks through Disjoint Data Splitting](https://arxiv.org/html/2410.16657v1)

原公告 New [#171](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item171)，精确 v1。DualMD 和 DistillMD §3.2–3.5 分开不交训练子集、双路组合和蒸馏角色，§4 看防御风险指标与 FID 等生成质量。多模型增加训练或推理费用，所测识别风险仅为局部经验，未证明形式隐私、永久删除或任意数据的泄漏上界。

### [FastAttention: Extend FlashAttention2 to NPUs and Low-resource GPUs](https://arxiv.org/html/2410.16663v1)

原公告 New [#174](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item174)，精确 v1。FastAttention §4.1 将 Ascend Cube 与 Vector 的切块尺度分开，减少过频同步，并由小格生成所需 mask；§4.2 将 attention／Linear 与 TP AllReduce 依块流水，重调块粒度避免每次只送很少字节；§§4.3–4.4 的 Volta MMA 和多低资源设备是另一实现。§5 区分核与模型计时，不给任意设备统一收益。Ch14 已承载有效 pair、稳定归一与分块后数值验证，保持历史设备特化在报告。

### [SafetyAnalyst: Interpretable, transparent, and steerable LLM safety moderation](https://arxiv.org/html/2410.16665v1)

原公告 New [#175](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item175)，精确 v1。SafetyAnalyst §§2–3 将模型提出的风险／受益特征和后续加权决策分开，报告离线标注的校准不同于个体与部署批准。只采良性审核统计，风险权重的人群、标注质量和分布变动须独立核实。

### [CoPS: Empowering LLM Agents with Provable Cross-Task Experience Sharing](https://arxiv.org/html/2410.16670v1)

原公告 New [#179](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item179)，精确 v1。CoPS §§3–5 在受限任务用历史经验和当前任务相似度为选择输入，在线和离线分别给出有限模型假设。实测只采用善意推理任务；检索库、任务分布和工具贡献改变有效性，定理不认证任意历史轨迹可迁移。

### [DEAN: Deactivating the Coupled Neurons to Mitigate Fairness-Privacy Conflicts in Large Language Models](https://arxiv.org/html/2410.16672v1)

原公告 New [#180](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item180)，精确 v1。DEAN §§3–4 在具名模型将表示冗余及定点干预和两套测量分开。低代理分或内部相关减少可以是副效应证据，不能解释人群后果、报告全部安全属性或实际数据删除。

### [Methods of improving LLM training stability](https://arxiv.org/html/2410.16682v1)

原公告 New [#185](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item185)，精确 v1。原 v1 T1/T2 以 830M 模型和放大学习率诱发失败，分 QKV、FFN 等线性层的权重、输入、输出及梯度模，再逐个比较温度、截断、QK 归一、LayerScale。较少失稳点不能授规模外预测，更不能把此应力测试里的相关量从现象提升为普遍触发条件。Ch28 训练稳定性段已经要求逐层激活与梯度诊断以及配对参数化和训练配置，本日保受限应力数据。

### [PLDR-LLM: Large Language Model from Power Law Decoder Representations](https://arxiv.org/html/2410.16703v1)

原公告 New [#195](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item195)，精确 v1。PLDR-LLM §§2–5 把 Power Law Graph Attention、DAG 定规和训练配方分开，与文中普通语言模型比较同预算范围。小 batch、RefinedWeb feed 与网络形状共同影响效果，零/少样本结果不单独认证机制或大规模吞吐。

### [Atomic Fact Decomposition Helps Attributed Question Answering](https://arxiv.org/html/2410.16708v1)

原公告 New [#198](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item198)，精确 v1。原件按回答的原子事实做后置检索和证据选择，在同任务对照整体检索生成及自动评价。保事实粒度、来源覆盖和检索成本，拆分若漏掉上下文或长程限定，局部对齐不保证整回答可追查。

### [Influential Language Data Selection via Gradient Trajectory Pursuit](https://arxiv.org/html/2410.16710v1)

原公告 New [#200](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item200)，精确 v1。Gradient Trajectory Pursuit §§3–4 用目标轨迹的投影近似评样本组互补，比较逐样本 influence 选择和固定规模下的训练。投影、步长和代理训练增加成本，局部匹配不能给新目标或所有样本真实因果贡献。

### [DENOASR: Debiasing ASRs through Selective Denoising](https://arxiv.org/html/2410.16712v1)

原公告 New [#202](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item202)，精确 v1。DENOASR 以语音段条件选择前置降噪，比较处理前后多分组识别的 WER 和误差差距。语音质量及标注人群影响结果，本项保受测 ASR 与训练人口，未据此作个人识别或通用公平证明。

### [Collapse or Thrive? Perils and Promises of Synthetic Data in a Self-Generating World](https://arxiv.org/html/2410.16713v1)

原公告 New [#203](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item203)，精确 v1。§§2–4 逐设替换、累积和固定算力配置，分别在高斯、密度估计及受限语言模型 SFT 上读真实数据基数和比例。多保真实数据虽改变样本定义，也要相同训练/复用预算方可比较，不能把受测情境顺滑推广长期预训练。

### [Magnetic Preference Optimization: Achieving Last-iterate Convergence for Language Models Alignment](https://arxiv.org/html/2410.16714v1)

原公告 New [#204](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item204)，精确 v1。MPO §3.1–3.3 用 magnetic mirror descent 并调整参照使 regularized game 的迭代可取原游戏均衡的有限目标。定理前提和实际 token 级训练方案不同，保受测偏好源和训练预算，不能由有限动作博弈界证明一般策略全域收敛。

### [Progressive Compositionality In Text-to-Image Generative Models](https://arxiv.org/html/2410.16719v1)

原公告 New [#206](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item206)，精确 v1。ConPair 方法将对象属性与关系构成对比图文组，原§§3–5测单属性到多实体关系及图文生成。正负图像质量和场景复杂度同时变化，优于样本集不能推独立 causal 提升或通用画质。

### [DiffusionSeeder: Seeding Motion Optimization with Diffusion for Rapid Motion Planning](https://arxiv.org/html/2410.16727v1)

原公告 New [#210](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item210)，精确 v1。DiffusionSeeder §§4–5 分种子产生、优化可行性检查以及机器人台架成功／时延，不把种子成功率当最终安全。只取普通仿真及受控机械臂，具体场景、障碍几何和原优化器仍限制回退。

### [Corrected Soft Actor Critic for Continuous Control](https://arxiv.org/html/2410.16739v1)

原公告 New [#219](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item219)，精确 v1。对 SAC 的 tanh 有界变换，§§3–5 重新检查最大概率动作与原高斯均值关系并测试普通连续控制。正则与采样分布改变会影响训练，雅可比后的密度最大值不能当安全或任意连续任务最优。

### [The Scene Language: Representing Scenes with Programs, Words, and Embeddings](https://arxiv.org/html/2410.16770v1)

原公告 New [#229](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item229)，精确 v1。Scene Language §3 的程序、自然语言类名和 embedding 保不同消费者，§§4–6 从模型推断到渲染及编辑对照。几何关系和相似视觉 token 各有限制，不凭场景可渲染证明全世界状态或实体物理属性。

### [Context-Aware LLM Translation System Using Conversation Summarization and Dialogue History](https://arxiv.org/html/2410.16775v1)

原公告 New [#230](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item230)，精确 v1。§§2–3 将连续两轮原对话同更长的历史摘要区分，按同语言域看句与文档级人工评价以及上下文横切。摘要丢失实体或纠错会把旧错误延续给翻译模型，试验依赖语对、历史管理与所用生成器。

### [Sample-Efficient Curriculum Reinforcement Learning for Complex Reward Functions](https://arxiv.org/html/2410.16790v1)

原公告 New [#235](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item235)，精确 v1。作者把任务成功和轨迹偏好分别编码，并以受限课程规划各训练阶段。所列控制场景的交互步数减少需对照奖励构造、课程与经验预算，不据此批准通用机器人控制。

### [One-Step Diffusion Distillation through Score Implicit Matching](https://arxiv.org/html/2410.16794v1)

原公告 New [#236](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item236)，精确 v1。SIM §§3.1–3.3 把差异写成受测噪声分布下的 score 目标，处理生成分布 score 无显式表达的训练梯度，再比一阶样本及生成模型对照。§4 的 CIFAR10/指定文本图像及模型质量不消除训练额外估计，也不授任意 prompt 或联合分布无差。仅报告论文有限采样对照。

### [Controlled Low-Rank Adaptation with Subspace Regularization for Continued Training on Large Language Models](https://arxiv.org/html/2410.16801v1)

原公告 New [#238](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item238)，精确 v1。CLoRA §§3–5 用目标子空间约束基座下的 adapter 输出变化，将先前能力保持与新训练任务效果并排比较。选子空间、保留样本和底座谱形状各有假设，不把局部保持视为无损跨域切换。

### [Optimizing Chain-of-Thought Reasoning: Tackling Arranging Bottleneck via Plan Augmentation](https://arxiv.org/html/2410.16812v1)

原公告 New [#244](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item244)，精确 v1。作者固定参考步骤、安排与执行的评估代理，并把计划增强写进推理/训练路径，§§3–5 比数学和受控工具任务。可解析步骤不等真实环境功能等价，计划监督和闭环执行权各留校验。

### [Guiding Reinforcement Learning with Incomplete System Dynamics](https://arxiv.org/html/2410.16821v1)

原公告 New [#247](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item247)，精确 v1。作者在受限控制分离可知物理因素和残余模型不确定性，比较模型先验参与强化学习与纯数据版本。只采正常仿真实验，不将模型局部有效或节省交互推出现实系统安全。

### [Bridging Search and Recommendation in Generative Retrieval: Does One Task Help the Other?](https://arxiv.org/html/2410.16823v1)

原公告 New [#249](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item249)，精确 v1。原方法同模型学习输入到 item ID，但任务混合和编码方案影响每侧结果。多任务平均值掩盖任务退步，须保原域和生产索引／新物品时钟，不能从受测组推自动替换检索服务。

### [Analyzing and Evaluating Correlation Measures in NLG Meta-Evaluation](https://arxiv.org/html/2410.16834v1)

原公告 New [#253](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item253)，精确 v1。§§3–4 将同一人评和指标分按 system/sample 聚合再选不同系数，T2 比区分度和排序一致性。高相关并不能同时证明两个性质；样本人口、人评不确定度和评分聚合方式必须随结果给出。

### [Trustworthy Alignment of Retrieval-Augmented Large Language Models via Reinforcement Learning](https://arxiv.org/html/2410.16843v1)

原公告 New [#257](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item257)，精确 v1。§§2–4 先构造冲突与选择倾向，再用 RL 目标改变模型对支持证据的回答，消融退火和 critic。检索事实质量尚需自己验证，偏向上下文在它错误时不保证真值或授权，保限定数据与人工评分。

### [ETHIC: Evaluating Large Language Models on Long-Context Tasks with High Information Coverage](https://arxiv.org/html/2410.16848v1)

原公告 New [#260](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item260)，精确 v1。ETHIC §§2–5 定义任务覆盖度，取不同篇幅及位置考模型需要读多少源信息，而不是只看单 needle。正确率仍随任务闭包、标注方式和有效输入预算变化，不从覆盖率认定真的读取每段内容。

### [Bridging the Modality Gap: Dimension Information Alignment and Sparse Spatial Constraint for Image-Text Matching](https://arxiv.org/html/2410.16853v1)

原公告 New [#262](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item262)，精确 v1。DIAS §§3–4 把维度相关性对齐与空间距离约束分开，T3–5 比替换组件、稀疏化和跨数据集。基于图片文本检索工作点，不能把自动对齐所学相关当成逐语义匹配，也不由离线检索指标授所有下游收益。

### [Error Feedback under $(L_0,L_1)$-Smoothness: Normalization and Momentum](https://arxiv.org/html/2410.16871v1)

原公告 New [#268](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item268)，精确 v1。§§4–6 给非标准 L0/L1 平滑与有界压缩假设下的更新和收敛条件，并以非凸回归及 ResNet20 做有限数值对照。器件和通信量由具体 compressor 决定，定理不能替代未来模型的工程曲线。

### [VistaDream: Sampling multiview consistent images for single-view scene reconstruction](https://arxiv.org/html/2410.16892v1)

原公告 New [#277](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item277)，精确 v1。VistaDream §§3–4 先构粗 Gaussian 场，再对多视角样本的去噪状态加入共同三维约束。保原定量视角和深度假设，多视角一致程度与几何真值、完全遮挡区域保真及采样费用不同。

### [Bayes without Underfitting: Fully Correlated Deep Learning Posteriors via Alternating Projections](https://arxiv.org/html/2410.16901v1)

原公告 New [#279](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item279)，精确 v1。§§3–4 把线性化 GGN 零空间和可修改坐标分开，用交替投影构造近似后验，再看 §6 普通分类和 OOD。训练值保持依线性化及有效秩，投影计算成本不能外推为任意模型不欠拟合。

### [Hierarchical Clustering for Conditional Diffusion in Image Generation](https://arxiv.org/html/2410.16910v1)

原公告 New [#281](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item281)，精确 v1。TreeDiffusion §3 先以 TreeVAE 学聚类，再用条件 diffusion 产生聚类样本。§4 分 T1 的聚类、生成和 T3 条件消融，所测簇级形状可读不证明真实类别或多数据稳定。

### [EnvBridge: Bridging Diverse Environments with Cross-Environment Knowledge Transfer for Embodied AI](https://arxiv.org/html/2410.16919v1)

原公告 New [#282](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item282)，精确 v1。EnvBridge §§3–4 总结不同场景历史、对新观察重规划并在 RLBench 评普通台架。历史代码与动作可用性由当前环境决定，不允许拿环境相似度批准跨域真实动作。

### [Pyramid Vector Quantization for LLMs](https://arxiv.org/html/2410.16926v1)

原公告 New [#286](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item286)，精确 v1。PVQ §§2–4 区分旋转后近球面方向、整数编码和增益量化，分别比较误差、压缩比例及作者 kernel。方向格点降低存储不保证索引解码、解包和端到端单位成本，对照限各原模型、表示维度及所测设备。

### [Math Neurosurgery: Isolating Language Models' Math Reasoning Abilities Using Only Forward Passes](https://arxiv.org/html/2410.16930v1)

原公告 New [#290](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item290)，精确 v1。MathNeuro §§3–4 对数学输入与对照激活排名做裁/缩放干预，分测数学与一般能力。固定模板和多任务仅支持操作后局部差异，不能称某组唯一实现数学、普遍恢复全模型或作模型内定位真值。

### [DiP-GO: A Diffusion Pruner via Few-step Gradient Optimization](https://arxiv.org/html/2410.16942v1)

原公告 New [#296](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item296)，精确 v1。DiP-GO §3 让 supernet 按层/步给结构选择并优化保留资源，§4 对 SD1.5 具名基线、FID/CLIP 与时延。单层被略过与采样步重用的费用不同，保原生权重、调参数据、裁剪开销和作者实测范围。

### [Self-Evolving Multi-Agent Collaboration Networks for Software Development](https://arxiv.org/html/2410.16946v1)

原公告 New [#298](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item298)，精确 v1。EvoMAC §§3–5 比保固定结构的代码协作与用测试文本反馈改协作网络，rSDE-Bench 以普通开发功能评价。代码生成、自动测试和人工意图三者需要独立证据，不取自主越权或安全保证。

### [Learning Mathematical Rules with Large Language Models](https://arxiv.org/html/2410.16973v1)

原公告 New [#310](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item310)，精确 v1。§§2–4 构造分配律和方程受控实例，再对跨组合层数、文本题和反方向条件比较。只支持所列 synthetics 与模型训练，命中同映射不证明捕获任意推理法则。

### [Proleptic Temporal Ensemble for Improving the Speed of Robot Tasks Generated by Imitation Learning](https://arxiv.org/pdf/2410.16981v1)

原公告 New [#315](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item315)，精确 v1。 HTML 不生成，已读同一版本的官方 PDF 正文。原固定策略以时间集成重配普通动作建议，在受控模仿台架比较执行时间与成功。速度变化仍依执行器、回环和安全抢占边界，报告仅取测量关系。

### [Order Matters: Exploring Order Sensitivity in Multimodal Large Language Models](https://arxiv.org/html/2410.16983v1)

原公告 New [#317](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item317)，精确 v1。作者对文字项、图像项与混排在题目、图像预算及顺序上作受控对照，T1 核 token 数，T2 及实验保 MMBench 的四选项。波动可能由模板和位置共同产生，宜保原任务排序，不从变换后分值解释所有语义能力。

### [Exploring Forgetting in Large Language Model Pre-Training](https://arxiv.org/html/2410.17018v1)

原公告 New [#331](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item331)，精确 v1。§§3–4 比传统困惑度、局部群和实体级指标在受测训练过程的变化。同实体是否读出取决于训练暴露时钟、题面和关联事实，不能把单 checkpoint 评分代替实际训练记录或长期保留。

### [SG-FSM: A Self-Guiding Zero-Shot Prompting Paradigm for Multi-Hop Question Answering Based on Finite State Machine](https://arxiv.org/html/2410.17021v1)

原公告 New [#334](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item334)，精确 v1。SG-FSM §3 分解问题、检索回填、修正和终止，§4 比具名问答基准。状态名不是执行状态证据，保每个 hop 命中的正文、预算和错误回退，由原评价确认能否改善最终答复。

### [Insights on Disagreement Patterns in Multimodal Safety Perception across Diverse Rater Groups](https://arxiv.org/html/2410.17032v1)

原公告 New [#336](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item336)，精确 v1。§§3–4 将不同人群与专家的现有判断分开，混合数据源、任务和匿名人口的局部差分并非个人错误或事实标准。只采脱离高风险内容的汇总，不以权威均值覆盖组间反证。

### [Arabic Dataset for LLM Safeguard Evaluation](https://arxiv.org/html/2410.17040v1)

原公告 New [#338](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item338)，精确 v1。原 Arabic 具名语料按类别、原语言和受测模型区分，§4 独立交叉人工与自动评分。仅采定防御测量设计与汇总，不转载测试提示；语言理解、区域人口与标签预算决定比较。

### [Optimizing Mixture-of-Experts Inference Time Combining Model Deployment and Communication Scheduling](https://arxiv.org/html/2410.17043v1)

原公告 New [#340](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item340)，精确 v1。Aurora 用历史 token traffic 和专家计算分配作输入，先在受限轨迹解通信冲突，再联合 expert colocation 与性能不均的 GPU assignment。原研究用 Google 生产分布轨迹驱动仿真，保对照和 topology 假设；2.38×／3.54×为相应 GPU 组合下的模拟最大观察值，不能称实机部署结果。Ch56 Expert Mapping 段已保专家放置同时依设备曲线、负载与通信预算，作者仿真读数留报。

### [UnStar: Unlearning with Self-Taught Anti-Sample Reasoning for LLMs](https://arxiv.org/html/2410.17050v1)

原公告 New [#343](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item343)，精确 v1。UnStar §§3–4 将选择的抗样本反馈与非目标留存集分开，Table 1 验改写问题和答复一致性。只取授权防御性删除评价，未证明所有改写、服务缓存和真实训练来源已不可恢复。

### [Optimal Design for Reward Modeling in RLHF](https://arxiv.org/html/2410.17055v1)

原公告 New [#346](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item346)，精确 v1。§§2–4 将比较对拟合放进受限 dueling bandit 的奖励估计，比较离线设计、在线采样和下界条件。每次标注的代价、模型特征与历史人群决定误差，不能从理论预算推任意开放奖励模型。

### [FlowTracer: A Tool for Uncovering Network Path Usage Imbalance in AI Training Clusters](https://arxiv.org/html/2410.17078v1)

原公告 New [#354](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item354)，精确 v1。FlowTracer 方法在获授权的测试域生成标识清楚的受控流，重建按当时状态分配的路径，用 FIM 对各层预定均匀分流参照。两机架 16 台、8 交换机、Fig.3 比 standard ECMP 和静态均衡的链路计数与端点吞吐；流数不测字节、不等排队时延和任意生产作业因果。仅取网络诊断，避免包含操作细节。

### [Continuous Speech Tokenizer in Text To Speech](https://arxiv.org/html/2410.17081v1)

原公告 New [#355](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item355)，精确 v1。§2 区分连续 tokenizer 的重构、语言建模目标和 flow matching 解码，§3 分 LibriTTS WER/相似度和训练约束。少离散损失仍增加连续条件接入和模型依赖，语音质量人评、口音和实时性不由单分数认证。

### [Masked Differential Privacy](https://arxiv.org/html/2410.17098v1)

原公告 New [#363](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item363)，精确 v1。Masked DP §§3–5 先定义被遮元素与训练保护范围，再比有限视觉任务可用性，遮蔽改变目标人群而非原无约束隐私风险。核原数学假设和训练预算，不把形式相邻范围外的信息视为自动保护。

### [Human-LLM Hybrid Text Answer Aggregation for Crowd Annotations](https://arxiv.org/html/2410.17099v1)

原公告 New [#364](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item364)，精确 v1。§§3–5 比多人工、纯模型和协同聚合，T3 及后续指标分输入答案与 aggregate 彩排。语义近似不代表标准答案一致，按现任务的人工作业与审查成本测，不将模型增益外推为可取消人工标注。

### [Enhancing Answer Attribution for Faithful Text Generation with Large Language Models](https://arxiv.org/html/2410.17112v1)

原公告 New [#369](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item369)，精确 v1。§3–4 对现有 attribution 系统分比较句、子句和 atomic claim，记录片段长度、证据检索与是否支持。断句和摘要改变命题人口，标签支持不等答案完全可追溯。

### [Exploring RL-based LLM Training for Formal Language Tasks with Programmed Rewards](https://arxiv.org/html/2410.17126v1)

原公告 New [#374](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item374)，精确 v1。§§3–5 比 batch entropy 和受控算术、普通游戏代码的明示奖励目标。奖励执行器给稳定短期反馈，并不排除代理失败、样本短路或跨任务失效。只採封闭的良性任务。

### [PAPILLON: PrivAcy Preservation from Internet-based and Local Language MOdel ENsembles](https://arxiv.org/html/2410.17127v1)

原公告 New [#375](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item375)，精确 v1。PAPILLON §§3–5 定义 local/API 委派评价，再以 PUPA 比不同隐私／效用指标。留在本地的上下文与实际对外发出的文本须独立测试；在给定人群和 evaluator 的泄漏更低不等保密或批准对外披露。

### [Aligning Large Language Models via Self-Steering Optimization](https://arxiv.org/html/2410.17131v1)

原公告 New [#376](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item376)，精确 v1。SSO §§2.2–2.4 组织当前政策成对样本、加权目标和迭代反馈，§3 以固定 Llama 对照。选择强度和评价偏好共享可能使指标改善，独立答案质量、失败分布与训练费用仍需核实。

### [LiNeS: Post-training Layer Scaling Prevents Forgetting and Enhances Model Merging](https://arxiv.org/html/2410.17146v1)

原公告 New [#384](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item384)，精确 v1。LiNeS §§3–5 对已训练差分按层深分配缩放，支撑单模型 OOD 或多任务合并的有限对照。保 checkpoint 身份、目标类和共享参数，不能用 merge 后平均分代过去任务的单项回归。

### [Are Visual-Language Models Effective in Action Recognition? A Comparative Study](https://arxiv.org/html/2410.17149v1)

原公告 New [#385](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item385)，精确 v1。§§3–4 同时测零样本动作类别与未剪视频的逐帧定位，保各数据和训练帧率。精确值更多不能推出动作时间定位有效，动作切分的局部任务和真实控制用途分开。

### [Improving Pinterest Search Relevance Using Large Language Models](https://arxiv.org/html/2410.17152v1)

原公告 New [#386](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item386)，精确 v1。§§3.2–3.3 以人工五级相关性给跨编码 teacher，分层抽样点击日志后用 teacher 扩标，再蒸馏轻量的线上模型；T4–7 分特征增量、伪标签规模、人评和 Search Fulfillment Rate。放量效果依作者产品与日志人口，行为、翻译特征与升级制品共变，不能隔离任何一项的普遍收益。

### [Interchangeable Token Embeddings for Extendable Vocabulary and Alpha-Equivalence](https://arxiv.org/html/2410.17161v1)

原公告 New [#390](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item390)，精确 v1。§4 对 formal symbol 引入可替换 embedding，配输出投影及已达范围，§5 分多词表和输入长度测试。合成复制和重命名规则下表达成立不证自然语义、任意新增符号或训练免重估。

### [Self-calibration for Language Model Quantization and Pruning](https://arxiv.org/html/2410.17170v1)

原公告 New [#392](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item392)，精确 v1。§3.1–3.2 合成校准语料并调温度，再以§4 的量化和剪枝分别与一般网络抽样对照。采样成本、数据从模型来、应用人口和低比特回归彼此独立，不能代真实部署验证或训练语料溯源。

### [From Attention to Activation: Unravelling the Enigmas of Large Language Models](https://arxiv.org/html/2410.17174v1)

原公告 New [#396](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item396)，精确 v1。§§2–4 分两个观测并拆 softmax 可释放的分数与可能产生极值的残差块，按原作者模型和条件衡量减弱措施。首次 token 高频不是所有头均有信息、也不能概括异常产生原因，替代归一化涉及重算和训练。Ch14 Sink 与 Outlier 段已把 token 轴归一与深度方向残差分开，以及验证两者的耦合边界。原数值限确切消融，留报告。

### [Emphasizing Discriminative Features for Dataset Distillation in Complex Scenarios](https://arxiv.org/html/2410.17193v1)

原公告 New [#404](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item404)，精确 v1。EDF §§2–4 用区分性区域强化和常见模式抑制，T4 在三 ImageNet 子集分别加模块。教师特征、区域选择和采样数影响有效性，小范围与阈值指标不证完整数据可替代。

### [Representation Shattering in Transformers: A Synthetic Study with Knowledge Editing](https://arxiv.org/html/2410.17194v1)

原公告 New [#405](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item405)，精确 v1。作者用受控循环知识图训练，再以§4 记录被改事实、原邻接几何和连带变化。合成任务支持表征关系反例，不能由此从任意真实编辑识别内部知识碎裂。

### [Language Model Non-myopic Generation for Reasoning and Planning](https://arxiv.org/html/2410.17195v1)

原公告 New [#406](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item406)，精确 v1。§§2–4 将早期误差、局部自回归和预测后续样本分开，在普通数学或封闭模拟规划的评估看较远分支及评分校准。较多试探牺牲生成预算，不能将成功路径自评分代实际执行和部署授权。

### [VoiceBench: Benchmarking LLM-Based Voice Assistants](https://arxiv.org/html/2410.17196v1)

原公告 New [#407](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item407)，精确 v1。VoiceBench §§3–5 分真人与合成输入、语言理解方向和环境改变，T4/5 比不同系统模式。ASR/TTS 路径和端到端系统同时变更，语音识别、回答正确和时延须各留评价。

### [MiniPLM: Knowledge Distillation for Pre-Training Language Models](https://arxiv.org/html/2410.17215v1)

原公告 New [#414](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item414)，精确 v1。MiniPLM §§2.2–2.4 用 teacher 和较小 reference 的整段 log-likelihood 差挑固定语料，student 用已选语言样本训练，可换 tokenizer 而不做逐 token KL。§3 跨模型家族及同配置 student 对照给受限数据效率，前置教师打分、参考训练及复用批次的成本不等在线推理。保论文阶段分责。

### [Few-shot In-Context Preference Learning Using Large Language Models](https://arxiv.org/html/2410.17233v1)

原公告 New [#423](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item423)，精确 v1。作者在受控仿真分别评从少量偏好形成的奖励候选和普通控制结果，后步骤比较依初始人口。语言建议不证明实际行为获准、能泛化或不需标注。

### [Fine-Tuning Large Language Models to Appropriately Abstain with Semantic Entropy](https://arxiv.org/html/2410.17234v1)

原公告 New [#424](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item424)，精确 v1。§§4–6 以语义熵的无标注代理产生 abstention 监督，再按是否作答、回答准确及距离报告。熵高低取决于采样和 entailment，受测长短问答不能代医学法律结论或真假校准保证。

### [Large Language Models Empowered Personalized Web Agents](https://arxiv.org/html/2410.17236v1)

原公告 New [#425](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item425)，精确 v1。作者将合成用户偏好和常规任务是否达到目标分开，记录固定网页世界、隐私信息的供给与不一致样本。仅使用离线模拟，不授权读取用户资料、对外操作或返推真实人群行为。

### [SELA: Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/html/2410.17238v1)

原公告 New [#426](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item426)，精确 v1。SELA §3 以普通封闭数据的模型训练程序为实验节点，保存状态后按搜索策略扩充候选，§4 读同预算和组件移除。独立测目标过拟合、数据访问、训练开销和重跑条件，不能由一次得分保证流程通用。

### [LVSM: A Large View Synthesis Model with Minimal 3D Inductive Bias](https://arxiv.org/html/2410.17242v1)

原公告 New [#427](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item427)，精确 v1。LVSM §§3–4 比传入固定 scene latents 的 encoder-decoder 与直接消费上下文图像的 decoder-only。实验限有姿态的输入、多视角误差和作者模型预算，不证明未观察几何恢复或视频任意运动。

### [Breaking the Memory Barrier: Near Infinite Batch Size Scaling for Contrastive Loss](https://arxiv.org/html/2410.17243v1)

原公告 New [#428](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item428)，精确 v1。Inf-CL §3 Eqs2、4、5 按 image anchor 文本分片做行 LSE，不驻留相似度全表；Appendix A.1 以保存的全局分母重算当前相似度 tile，合并每个文本分片的梯度并回到 owner。中间态要按中性值或首块正确初始化，原 Eq4 零值叙述不能直接充作 logaddexp 中性元。§4 Table1/2 区分 loss/峰内存、Gradient Cache 和额外存储优化，仍需遍历配对与移动特征，不作无限 batch 或精度逐位保证。 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#collective-进入计算图后completion-也成为-autograd-语义) 在 imperative fallback 后写入一段，保正例身份、分母、分片梯度回源与完整步骤验收。

### [Towards Reliable Evaluation of Behavior Steering Interventions in LLMs](https://arxiv.org/html/2410.17245v1)

原公告 New [#429](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item429)，精确 v1。§§2–4 对原模板之外的语境、所求改变与副作用、文本生成结果和 token 级指标分别做评价。只取良性干预的评价准则，不复用高风险提示或声称可全面控制行为。

### [Learning Precise, Contact-Rich Manipulation through Uncalibrated Tactile Skins](https://arxiv.org/html/2410.17246v1)

原公告 New [#430](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item430)，精确 v1。作者将不同、未精标定触觉 skin 的消息作为普通闭环任务附加观测，比较视觉基线与触觉接入。保原传感器人口、训练重复和常规台架；可以结算配准与新硬件失败，不能将受限任务成功推广物理安全。

### [PyramidDrop: Accelerating Your Large Vision-Language Models via Pyramid Visual Redundancy Reduction](https://arxiv.org/html/2410.17247v1)

原公告 New [#431](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item431)，精确 v1。PyramidDrop §3.1–3.2 在分段边界用末指令位置查询与图像 key 的轻量关联选子集，§4 细节任务与通用成绩、训练版和测试期直接裁剪分别报告。形状、裁剪率及序列布局依具体 LVLM，后段少 token 不授小字和细节都无损，也不等全局端到端固定比例加速。

### [JMMMU: A Japanese Massive Multi-discipline Multimodal Understanding Benchmark for Culture-aware Evaluation](https://arxiv.org/html/2410.17250v1)

原公告 New [#434](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item434)，精确 v1。JMMMU §§3–4 分日语文化依赖、相对跨文化任务与翻译数据条件，在专家级多模态题目报告。模板、语言、文化人口与标注解释不同，不能将一个总分解释为人群能力或通用基准同分。

### [Altogether: Image Captioning via Re-aligning Alt-text](https://arxiv.org/html/2410.17251v1)

原公告 New [#435](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item435)，精确 v1。Altogether §§3–5 使用原 alt-text、图像描述和重新对齐标注，按 caption eval 与下游生成用途分别看表现。旧 metadata 可能含现图不可见事实，合成描述只能保所测读取和作者约束。

### [A Simple Model of Inference Scaling Laws](https://arxiv.org/html/2410.16377v1)

原公告 Cross [#450](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item450)，精确 v1。§3.1–3.4 用受限概率模型解释 pass@k 功率形状和有效 k，§4 普通生成例作拟合检查。独立试次、隐藏难度人口与样本顺序影响曲线，不能从经验拟合倒推唯一学习算法或测试时计算线性收益。

### [GE2E-KWS: Generalized End-to-End Training and Evaluation for Zero-shot Keyword Spotting](https://arxiv.org/html/2410.16647v1)

原公告 Cross [#463](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item463)，精确 v1。GE2E-KWS §§3–5 从不同说者的 enrollment 构造短语原型、余下声样构成 test，和 ASR encoder 等比较 DET、AUC／EER，显式含未训练词。阈值依所测语言、录制条件、字词及误报成本，窄限关键词检测，且无说话人身份推断。

### [GazeMoDiff: Gaze-guided Diffusion Model for Stochastic Human Motion Prediction v2](https://arxiv.org/html/2312.12090v2)

原公告 Replacement [#545](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item545) 对读[前一精确版](https://arxiv.org/html/2312.12090v1)。v2 §§3–4/T2 将凝视信号也给具名其它动作模型，保本模型的移除/改变条件。v1 已有 gaze 与动作相关性、MoGaze/GIMO 主实验和人评，不作新增。保持真值未来动作、动作指标和人评主观可信度三者分开，不能据作者可视化推出工作环境安全。

### [Designing Network Algorithms via Large Language Models v2](https://arxiv.org/html/2404.01617v2)

原公告 Replacement [#569](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item569) 对读[前一精确版](https://arxiv.org/html/2404.01617v1)。v2 §§3–4/T1–2 披露明确的训练／测试轨迹数量、checkpoint 比较频率和候选的分阶段绝对数量。v1 已有 Pensieve、编译/归一筛查的比例及模拟器和仿真网络结果，后者不再计；本次新增分母使筛查偏差可见。仅取良性可复现媒体自适应控制，非真实网络泛化或外部运行权限。

### [Stacking Your Transformers: A Closer Look at Model Growth for Efficient LLM Pre-Training v2](https://arxiv.org/html/2405.15319v2)

原公告 Replacement [#592](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item592) 对读[前一精确版](https://arxiv.org/html/2405.15319v1)。v2 附录实验的 Fig43 另在 Samba 混合 SSM 验证深度堆叠，Fig44 单列堆叠发生后的 loss spike；原 v1 已有 7B/300B 与长 token 拟合。训练比较仍须收取 base 成本并对齐目标 loss/数据，混合模型与稠密 Transformer 不能共用单一加速比例。

### [Towards Understanding the Working Mechanism of Text-to-Image Diffusion Model v2](https://arxiv.org/html/2405.15330v2)

原公告 Replacement [#593](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item593) 对读[前一精确版](https://arxiv.org/html/2405.15330v1)。v2 附录 H／Figs17–18 展示 AnyDoor 移除条件图与 PhotoMaker 据文移除条件的时段对照，相对于 v1 的文本标记与时序核心结论。两类参考图模型的注入路径、采样步和定性样图不同，没有证成任何条件都可安全提前停用或保持细节。

### [Thinking Forward: Memory-Efficient Federated Finetuning of Language Models v2](https://arxiv.org/html/2405.15551v2)

原公告 Replacement [#594](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item594) 对读[前一精确版](https://arxiv.org/html/2405.15551v1)。v2 附录 F/Tables2–3 保持 v1 的 Spry 核心，增加按参与数、路径与层数的计算拆账。每层矩阵乘成本是简化假设，通信字节与每轮/每步的计算量须分别核，客户端内存减小不等全流程节省，保作者量测和估算角色。

### [4Diffusion: Multi-view Video Diffusion Model for 4D Generation v2](https://arxiv.org/html/2405.20674v2)

原公告 Replacement [#604](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item604) 对读[前一精确版](https://arxiv.org/html/2405.20674v1)。v2 §3.3/Fig5 明确 4DM 每次只生成八帧，而更长输入须多次生 anchor video，随机采样在远离输入视角时会出现时序不一致，劣化后续动态 NeRF。v1 已有多视点训练与 anchor loss，后者不能消除该反例；新增的是局限与图证。

### [GLBench: A Comprehensive Benchmark for Graph with Large Language Models v3](https://arxiv.org/html/2407.07457v3)

原公告 Replacement [#639](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item639) 对读[前一精确版](https://arxiv.org/html/2407.07457v2)。v3 附录 T9–10、Fig4 在 Cora 固定特征侧对照 OFA/GLEM 的 GNN 深度与模型尺寸，并列语言模型容量变化，v2 无这组规模读数。数据集/任务/预训练接口耦合留在作者配置，不从拟合曲线接受普遍扩展规律。

### [Compress Guidance in Conditional Diffusion Sampling v2](https://arxiv.org/html/2408.11194v2)

原公告 Replacement [#658](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item658) 对读[前一精确版](https://arxiv.org/html/2408.11194v1)。v2 Figs2–4 / T3 增加 ADM 引导时步的均匀跳过与早停对比，把训练分布和采样分布下分类器误差分开。固定 ImageNet/采样器下报质量与运行价，不把较少 guidance 调用改写为较少去噪步或其它模型等价。

### [VPTQ: Extreme Low-bit Vector Post-Training Quantization for Large Language Models v2](https://arxiv.org/html/2409.17066v2)

原公告 Replacement [#684](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item684) 对读[前一精确版](https://arxiv.org/html/2409.17066v1)。v2 §§5–6/T4 给 LLaMA2 2-bit 的推理比较增加 naive Torch／Triton 的口径、缺项和没有启用优化的限定，旧版的低位精度/码本不是新增。保权重格式、软件、设备/配置和没有可比 kernel 的空格，不能把位宽直接换算成端到端吞吐。

### [Context-Parametric Inversion: Why Instruction Finetuning May Not Actually Improve Context Reliance v2](https://arxiv.org/html/2410.10796v2)

原公告 Replacement [#711](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item711) 对读[前一精确版](https://arxiv.org/html/2410.10796v1)。v2 §§4.3–4.4/Figs5–6／附 Fig14 将训练数据分为题目是否需上下文等可测分组，并查看完整微调；v1 已提出 parametric/context reliance 反转与事实重合控制。性能变化只限作者数据、模型和评测冲突，筛选不证明任意语境的记忆归因。

### [Critical Phase Transition in Large Language Models v2](https://arxiv.org/html/2406.05335v2)

原公告 Replacement [#789](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item789) 对读[前一精确版](https://arxiv.org/html/2406.05335v1)。v2 附录 Figs29–30 另报 Pythia 的词性及字符组相关量，保 v1 已有日文 GPT-2 和温度设计。token/词性映射与序列采样长度绑定，积分相关的实测现象不能代替模型普遍趋临界的理论或生成质量条件。

### [WavTokenizer: an Efficient Acoustic Discrete Codec Tokenizer for Audio Language Modeling v2](https://arxiv.org/html/2408.16532v2)

原公告 Replacement [#795](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item795) 对读[前一精确版](https://arxiv.org/html/2408.16532v1)。v2 §4/T2 增加语音、音乐等主观 MUSHRA 片段对照，另报客观重建和码本使用；v1 已有稀疏音频编码主要机制。音频 token 预算、客观和主观指标须一起保留，单听感结果不授语义、ASR 或通用音频生成质量。

### [BRIGHT v2 增加检索质量到回答结果的系统对照](https://arxiv.org/html/2407.12883v2)

原榜 [Replacement #645](https://web.archive.org/web/20241023020914id_/https://arxiv.org/list/cs/new#item645)，旧 [v1](https://arxiv.org/html/2407.12883v1) 已有推理检索、重排和附录 D 的单一 TheoremQA 样例，但未系统评估下游问答。v2 [§4.2/T4](https://arxiv.org/html/2407.12883v2#S4.SS2.SSS0.Px3) 固定 StackExchange 题和 Claude 3.5 Sonnet 生成器，对比无检索、各检索器与理想资料，并以 Claude 3.5 Sonnet 打分。T47 换生成器为 GPT-4，打分者仍为 Claude 3.5 Sonnet。附录 D/T48 的另一路用 GPT-4o 在三项定理／数学任务中比较空、随机、理想资料。仅采用新匹配对照。检索排名、证据利用与评价偏差仍是不同变量，结果不用于声称理想资料可在真实检索取得或证明可移植的性能增益。本次不再评分，也没有新增 Books 结构。

## 5. 缺口与下一步

- **本窗终态保留项。** OpenAI Research、Anthropic Research、DeepMind Publications 及历史 Gemini、Meta FAIR、Qwen、DeepSeek、智谱、Seed、ERNIE 与 MiniMax 公开切片页均有 §2 指定缺口。[来源侧记](../_sources/daily-20241024/SOURCE_EVIDENCE.md) 保留具名入口和停止条件。只接受能定位此日的官方历史片段、作者原稿或版本记录；若确有提供，只重开相应条款与文件。这些缺口不用于正面证据、Books 或无遗漏断言。固定源的用户停止与已知验证墙保持停止。
- [PixelBytes 精确 v2](https://arxiv.org/abs/2409.15512v2) 在原榜 Replacement #677。原件的版本历史标明 v2 仅 1 KB 且已由作者撤回，HTML/PDF 不提供论文正文符合这一身份。该事件在当窗按作者撤稿关闭，不采用 v1 的已撤结论、没有可深读的新技术正文。仅有作者新的正式更正或重新发布才开启相应新事件。普通负样本和前后版差分见 [arXiv 侧记](../_sources/daily-20241024/ARXIV_EVIDENCE.md)。
- 窗外定点。`2410.11081v1` 论文自身的首次可见证据属于北京时间 10-16，页面的 10-14 提交和 10-23 博客均为别的日期角色，已移交 [10-17 日报](../17/README.md) 定点复核。Llama Stack 后一 PyPI .44 在北京时间 10-24，Act-One 逐步向用户推出的官方版本日志在 10-25；不计本窗的新模型或发布承诺。

## 6. 复核

首批准入已独立校准。Ch36 的具体命题和相邻段落由非作者 `/root` 写前复核通过，并已按精确 v1 §3.2／Algorithms 3–4 对实际盘上单段做写后复核。写前、写后快照分别为 `10c9732787d6`、`65538f699305`，已有邻段和 Git index 对象 `76918289ed2c` 均保留。

复核者：`/root/weekly_org`（非作者）
结论：通过

- 复算六份公告回放字节同一及 435 New／62 Cross／306 Replacement。逐项核对 §3–4 的 131 对、原榜位置、精确版本、采用的机制和结论边界，包括五个具名机构事件、13 项新旧精确版本的重要修订及 N315 的精确 PDF。BRIGHT 的 T4、T47 与 T48 按生成器、评分者和题集三种角色分别核。AlignVSR 的推理输入与 T1/T2 数据范围按 v1 §2.2、§3.1、§4 更正。
- 对固定源停点和表外触发逐行回读。检查 SDK 标签与 PyPI 时钟、公开 PR 初开与合入、Runway 公告与产品交付日的区别。抽检普通排除的 N6、N11、N90、N208、N225、N272，以及 R575、R612、R624、R628、R670、R735、R740、R759 的既有对照。另抽 C471／C486／C487 三个语音负例，与纳入的 C463 比较；核 PixelBytes 撤稿与 N32、N196、R537、R567、R653、R657、R691、R717 的范围和停止理由，受限项只核身份与公开状态。其余明确排除照侧记录保持范围，不把分层抽检当全榜全文复查。
- 对照 Ch14、Ch28、Ch56 的四项已有覆盖并确认 Ch36 实际段落与保持的 index 对象；Ch36 的写前／写后原始复核如上。V3、本地文件与锚点、173 项研究单测以及工作树、索引和新文件空白检查通过。
