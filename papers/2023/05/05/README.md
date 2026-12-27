# Daily Research — 2023-05-05

**规范：** V3
**窗口：** 2023-05-04 ～ 2023-05-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:43:53+08:00

## 1. 结论

已恢复 arXiv 05-04 综合公告 496 条（274 New、44 Cross、178 Replace），不是 496 篇新论文。本窗收 22 个家族（21 篇论文 v1、一项 Anthropic 概念笔记），4 项已有覆盖、18 项仅报告，未写 Books。五个尾批已获非作者校准，四组更版没有达到本次新增采用门槛。Google 博文虽落窗，导航论文已见于前一日实际公告，不重复计首发。整日独立终审已通过；机构历史档的保留范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)1492 日期节点按此 BJT 日为 0；[Research](https://openai.com/research/)精确 CDX 无当窗正文。 | 受阻 | 需当日 Research 档或具名原件，不把 News 零命中代 Research。 |
| SRC-ANTHROPIC | [研究索引具名记录](https://www.anthropic.com/research/distributed-representations-composition-superposition)、[作者原文](https://transformer-circuits.pub/2023/superposition-composition/index.html)均标 05-04，读了讨论和限制；同日 Research 根路径 CDX 无命中。 | 受阻 | 具名笔记正常进入贡献判断；缺同期其它相关研究的历史目录。 |
| SRC-GOOGLE-AI | [05-04 定日 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-03T16%3A00%3A00Z&published-max=2023-05-04T16%3A00%3A00Z&max-results=50)唯一 [IndoorSim 博文](https://research.google/blog/indoorsim-to-outdoorreal-learning-to-navigate-outdoors-without-any-outdoor-experience/)为 05-04 01:22 BJT，链接[前一公告中的论文](https://arxiv.org/abs/2305.01098v1)。[当窗 Publications JSON](https://web.archive.org/web/20230503190645id_/https://research.google/static/data/publications-f5a16c70a12efcb4fe21934d9791631f58d6603a2f6e8441a06861fddf3cf601.json)实取 15,081 条跨年记录，2023 年 178 条无日期字段，且与 05-02 BJT 同路径旧捕获的载荷摘要一致；[精确查询与停止范围](../_sources/daily-20230505/ADMISSION_HANDOFF.md#补证)。旧 DeepMind Publications 无当窗精确捕获。 | 受阻 | Blog 已处理；历史目录已恢复但不能按日归属，待独立的日级记录或相关具名首发正文。不以目录相同证明整日无发布。 |
| SRC-META-AI | [旧 FAIR Publications](https://ai.facebook.com/research/publications/)当窗精确 CDX 无捕获；另实读同期 [Research 首页](https://web.archive.org/web/20230504084215id_/https://research.facebook.com/)、[Publications 首屏](https://web.archive.org/web/20230504054658id_/https://research.facebook.com/publications/)和 [Blog](https://web.archive.org/web/20230504055008id_/https://research.facebook.com/blog/)。首屏 10 条，继续页和约定主题入口无当窗捕获。 | 受阻 | 展示首屏无法按日归属；只按[实际停止位置](../_sources/daily-20230505/TAIL_SCREEN.md#meta-机构历史切片)恢复相关续页、发布日志或具名原件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗精确 CDX 无捕获；[04-11 模型公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)不属于本窗。 | 受阻 | 缺当日可验证的技术原件，不能据晚开源判不适用。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)当窗精确 CDX 无捕获。 | 受阻 | 需定日技术原件或同期目录。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)当窗精确 CDX 无捕获。 | 受阻 | 需同期研究档或历史发布记录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问任何入口或镜像。 | 受阻 | 只在授权解除暂停后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当窗精确 CDX 无捕获，[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B) 368 可达记录按 BJT committer 为 0。 | 受阻 | 可达仓提交不是同期技术发布目录。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)终页 US/CN 论文/博客切片 11/0/0/0，无当窗 `PublishDate`。 | 已检查 | 限官方留存年筛，不代全站历史。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)当窗精确 CDX 无捕获，[可达旧分支](https://github.com/PaddlePaddle/ERNIE/branches/all?query=legacy)512 提交按 BJT committer 为 0。 | 受阻 | 需要历史定日模型/训练系统公告，旧仓不代全源。 |
| SRC-XIAOMI-MIMO | [小米发布材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)称 MiMo 开源推理模型于 2025-04 首推。 | 不适用 | 仅 MiMo 公开项目。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)当窗精确 CDX 无捕获。 | 受阻 | 缺当日官方研究记录，不把当前博客当历史全量。 |
| SRC-ARXIV | [原榜 03:35:07Z](https://web.archive.org/web/20230504033507id_/https://arxiv.org/list/cs/new)实体首末共 496；约定主题先取 50/2/20 个 New/Cross/Replace 线索，另有 DataCite 670 日登记仅供定点交叉。[发现记录](../_sources/daily-20230505/ADMISSION_HANDOFF.md)、[首批](../_sources/daily-20230505/ADMISSION_INDEPENDENT.md)和[尾批及更版独核](../_sources/daily-20230505/TAIL_INDEPENDENT.md)各限所述范围。 | 已检查 | 实际只筛约定主题及具名更版，不由宽榜数字推全学科覆盖。 |

## 3. 候选与判断

候选已按[首批准入](../_sources/daily-20230505/ADMISSION_INDEPENDENT.md)及[尾批、日期与更版独核](../_sources/daily-20230505/TAIL_INDEPENDENT.md)锁定。更版具体差异与不重复采用的理由见[原始记录](../_sources/daily-20230505/TAIL_SCREEN.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Don't Stop Pretraining? Make Prompt-based Fine-tuning Powerful Learner](https://arxiv.org/pdf/2305.01711v1) | 2023-05-04 | 在继续预训练中加入消费者模板，纠正普通域续训的负效应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RoBERTa 和指定任务格式条件，不改默认续训配方。 |
| [Few-shot In-context Learning for Knowledge Base Question Answering](https://arxiv.org/pdf/2305.01750v1) | 2023-05-04 | 拆分普通逻辑草稿、权威实体及关系绑定和最后答复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限授权 KBQA 及实际 schema，代码发布分开。 |
| [Multimodal Procedural Planning via Dual Text-Image Prompting](https://arxiv.org/pdf/2305.01795v1) | 2023-05-04 | 视觉示例和文字步骤双向条件化，另测人用说明质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限普通说明，不签真实动作执行。 |
| [Pre-train and Search: Efficient Embedding Table Sharding with Pre-trained Neural Cost Models](https://arxiv.org/pdf/2305.01868v1) | 2023-05-04 | 估价器用于选表列切分并分账规划缓存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DLRM 的成本对照与不全匹配的生产基线。 |
| [SCOTT: Self-Consistent Chain-of-Thought Distillation](https://arxiv.org/pdf/2305.01879v1) | 2023-05-04 | 对照答案产生教师理由，再检查学生是否对条件理由敏感；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#多语校准标签分歧与解释监督)。 |
| [Improving Contrastive Learning of Sentence Embeddings from AI Feedback](https://arxiv.org/pdf/2305.01918v1) | 2023-05-04 | 句对监督从硬对比变为带软分数的对比；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评分来源和数据人口不同，不等同人工判准。 |
| [DiffFacto Controllable Part-Based 3D Point Cloud Generation with Cross Diffusion](https://arxiv.org/pdf/2305.01921v1) | 2023-05-04 | 分开部件局部样式与全局布局并验证接触一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限类别、点云和固定部件协议。 |
| [TempoSum: Evaluating the Temporal Generalization of Abstractive Summarization](https://arxiv.org/pdf/2305.01951v1) | 2023-05-04 | 不同新闻源的时间外验证会改变指标对人评的吻合；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具体时段和度量反例，不推断预训练泄漏。 |
| [Zero-Shot Listwise Document Reranking with a Large Language Model](https://arxiv.org/pdf/2305.02156v1) | 2023-05-04 | 在固定召回集上生成候选排序而非逐项独立打分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限排序窗口、额外调用与召回条件。 |
| [Explaining Language Models' Predictions with High-Impact Concepts](https://arxiv.org/pdf/2305.02160v1) | 2023-05-04 | 把可预测概念和人为去除对普通分类的影响分开验证；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)。 |
| [Towards Being Parameter-Efficient: A Stratified Sparsely Activated Transformer with Dynamic Capacity](https://arxiv.org/pdf/2305.02176v1) | 2023-05-04 | 通过分层专家给 token 不同容量，分账参数与活跃计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多语翻译与 FLOPs，不是推理吞吐保证。 |
| [The Benefits of Label-Description Training for Zero-Shot Text Classification](https://arxiv.org/pdf/2305.02239v1) | 2023-05-04 | 用类别叙述提供少量训练监督，不消费目标文本样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有标签语义先验，不是无监督学习或任意标签集泛化。 |
| [Making the Most of What You Have: Adapting Pre-trained Visual Language Models in the Low-data Regime](https://arxiv.org/pdf/2305.02297v1) | 2023-05-04 | 对同域无标签池自标，将正确标签权重和过滤选择分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限同域数据池及受测任务，噪声和生成费仍在。 |
| [Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes](https://arxiv.org/pdf/2305.02301v1) | 2023-05-04 | 理由和标签使用不同任务前缀，部署不必生成理由；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#trace答案与可观测目标分别定义)。 |
| [CodeGen2: Lessons for Training LLMs on Programming and Natural Languages](https://arxiv.org/pdf/2305.02309v1) | 2023-05-04 | 把正常补全与插入能力的训练目标、语料搭配分别评测；3 + 2 + 2 = 7 | 深入完成 | 仅报告：给定 1B 试验不能替别的模型或规模挑训练目标。 |
| [Generating Synthetic Documents for Cross-Encoder Re-Rankers: A Comparative Study of ChatGPT and Human Experts](https://arxiv.org/pdf/2305.02320v1) | 2023-05-04 | 合成答复作训练文档在监督与跨域零样本的结果方向可以反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语料与评估切片都不同，不认生成内容正确。 |
| [Distributed Representations: Composition & Superposition](https://transformer-circuits.pub/2023/superposition-composition/index.html) | 2023-05-04 | 玩具码分开特征可组合、方向相别和共现稀疏；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#分布式表示与-superposition)。 |
| [Unsupervised Improvement of Audio-Text Cross-Modal Representations](https://arxiv.org/pdf/2305.01864v1) | 2023-05-04 | 同域新增数据中分离教师软相似度的作用，并保留通用池反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有域选择和教师成本，非盲域泛化。 |
| [GPT-RE: In-context Learning for Relation Extraction using Large Language Models](https://arxiv.org/pdf/2305.02105v1) | 2023-05-04 | 测是否允许 NULL 拒绝，分开假阳性人口与关系预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据集间不能将总分差归给 NULL 比例。 |
| [A Neural Divide-and-Conquer Reasoning Framework for Image Retrieval from Linguistically Complex Text](https://arxiv.org/pdf/2305.02265v1) | 2023-05-04 | 分开组合条件里的分解、否定和合并，保多命题负结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测图文及有限分项，不等通用逻辑能力。 |
| [Learngene: Inheriting Condensed Knowledge from the Ancestry Model to Descendant Models](https://arxiv.org/pdf/2305.02279v1) | 2023-05-04 | 在已有层继承策略上加入自动选层，同目标子模型比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：祖先训练、层选择和后代训练并不等总费用。 |
| [Visual Chain of Thought: Bridging Logical Gaps with Multimodal Infillings](https://arxiv.org/pdf/2305.02317v1) | 2023-05-04 | 合成叙事缺段的质量由一致性和新颖度分别评；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限普通故事，不用合成状态填补事实证据。 |

## 4. 证据与知识整合

### [Don't Stop Pretraining? Make Prompt-based Fine-tuning Powerful Learner](https://arxiv.org/pdf/2305.01711v1)
§§2–4/Tables 1–2：用文本和对应任务模板一起做继续预训练。Table 1 的 RoBERTa-large 同固定任务集按五 seed 汇总正收益比例，硬提示设置下常规 TAPT 的各列并非总受益，PCP 在所测列有 8/8 正结果。这是收益方向计数而非准确率 100%；模板、配对合成、无标签集可见性和继续训练都是成本。

### [Few-shot In-context Learning for Knowledge Base Question Answering](https://arxiv.org/pdf/2305.01750v1)
§§3–4/Table 2 的普通 GrailQA 40-shot：6 候选及重检索的 EM/F1 50.6/56.0、53.2/58.5，多个完全监督基线仍更高。草稿和实体／关系绑定能帮助填补知识库术语不匹配，不能从可执行推出正确意图或事实。目录、召回、额外调用和执行均付费。[日期交接](../_sources/daily-20230505/TAIL_SCREEN.md#首批三项的日期与证据范围)将论文与代码可用性分开。

### [Multimodal Procedural Planning via Dual Text-Image Prompting](https://arxiv.org/pdf/2305.01795v1)
§§3–4/Tables 1、4 分开人工方案比较和图→文桥的消融。用额外视觉表示回馈普通文字步骤可改善特定指标，人工比较的任务子集和自动的 2,000 条协议不共用分母；必须把图像、说明、重生成成本及真实执行与否分别账。没有实际执行安全、完成率或产品可靠性证据。

### [Pre-train and Search: Efficient Embedding Table Sharding with Pre-trained Neural Cost Models](https://arxiv.org/pdf/2305.01868v1)
§4/Table 3 的成本估计同为 39.99 ms，去规划缓存后作者搜索耗时由 10.75 到 95.87 秒。Table 4 的生产 DLRM 尺度与端到端吞吐另列，因 OOM 多个基线先用了 NeuroShard 列切分，不能把 6.6% 端到端改善都归成本预测器，也未证明无 profiling。保留训练成本预算和 workload 依赖；不迁移到稠密 LLM。

### [SCOTT: Self-Consistent Chain-of-Thought Distillation](https://arxiv.org/pdf/2305.01879v1)
§§3–5/Fig.6：教师按实际或反事实答案出理由，学生训练再区分两类；用改变理由是否改变输出验证条件反应。人评、LAS 与任务准确率分开，人评 κ=0.26，不能解释为内部因果或理由已真。Ch29 已有正反解释监督及真实答案、条件反应、解释忠实分别测的规则。

### [Improving Contrastive Learning of Sentence Embeddings from AI Feedback](https://arxiv.org/pdf/2305.01918v1)
§§3–4/Tables 1、2、4：AI 为句对给多级相关性，以 soft InfoNCE 保留不确定性的相对次序。STS 的 CLAIF 成绩与同 backbone 基线不逐子集都赢；软监督来源与合成规模也一起变（113,773 对与放大到 1,215,618 对为不同设置），不能把整体差只归损失权重，不等人类相关性标签。

### [DiffFacto Controllable Part-Based 3D Point Cloud Generation with Cross Diffusion](https://arxiv.org/pdf/2305.01921v1)
§§3–4/Tables 2、4 分开部件样式、全局位置及条件扩散。椅子的部件接触距离 SNAP 在所列控制基线和本法为 41.12、31.76、13.32（表内刻度）；只证明特定连接的几何贴合，和视觉真实、类别泛化及运行成本不是同一指标。

### [TempoSum: Evaluating the Temporal Generalization of Abstractive Summarization](https://arxiv.org/pdf/2305.01951v1)
§§3–5/Fig.2、Table 3 同时区分人评忠实与模型指标。QAFactEval 与人评 Spearman 在早期到未来的 BBC 0.406→0.317、CNN 0.303→0.377。体裁、主题、时间与预训练可见性可能共同改变，不是训练泄漏或记忆机制的单因素实验；保留按时段和来源重校指标的评价边界，不据此给 Book 规则加一个通用阈值。

### [Zero-Shot Listwise Document Reranking with a Large Language Model](https://arxiv.org/pdf/2305.02156v1)
§§3–5/Table 1：同 BM25 前 100，在 TREC DL19 UPR 与 LRL 的 nDCG@10 分别为 0.5910、0.6580；该 LRL 实际按有限列表窗逐段重排，长文可能截断。分组、校验重复／遗漏 ID、额外调用以及真正的召回上限不能从单个排序分数消掉。

### [Explaining Language Models' Predictions with High-Impact Concepts](https://arxiv.org/pdf/2305.02160v1)
§§3–5/Tables 1、3 同时报告复现模型输出与人工删除概念后的 regular classification 影响，并对优化项做消融。聚合的概念分数既依赖选法，也不证明该人可命名概念是原模型唯一原因。Ch5 已先区分读出、受控替换和原先自然消费。

### [Towards Being Parameter-Efficient: A Stratified Sparsely Activated Transformer with Dynamic Capacity](https://arxiv.org/pdf/2305.02176v1)
§§3–4/Tables 2–3：分层专家与 token 选择改变激活容量。M4 同 148M 的两种 SMoE 分别 217M、247M FLOPs/token，不能从同参数数目推等算，M15 的 32-expert vanilla 虽 1.77B，作者仍给 606M FLOPs/token，低于若干更小参数的 963M SMoE 配置。只报告容量、BLEU 与算量分账；没有同机吞吐或路由队列可靠性证据。

### [The Benefits of Label-Description Training for Zero-Shot Text Classification](https://arxiv.org/pdf/2305.02239v1)
§§2–4/Tables 3–4 在 14 种模板上比较零样本提示与用标签描述训练。训练输入不含目标分类文本，但仍有作者词语、定义、verbalizer 及单独的超参选择数据；报告模板分布的波动，非移除类别先验。

### [Making the Most of What You Have: Adapting Pre-trained Visual Language Models in the Low-data Regime](https://arxiv.org/pdf/2305.02297v1)
§§3–4/Table 1、Fig.5 从同源无标签图像池自标；重训分开真实标签权重及伪标签筛选。控制权重时 ImageNet 和 VQAv2 不在同一个混合比例达到各自最佳；同域池和额外生成、过滤、视觉适配不能从成本账消失。未证任意无标签外域也能补同样监督。

### [Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes](https://arxiv.org/pdf/2305.02301v1)
§§3–4/Figs.4、8 通过不同前缀将答案与理由当成两个训练目标，部署仍可只选择标签分支。770M／80% 对 540B 只指带标注的 ANLI 和论文给定 few-shot 参照，不能当全面替代、教师采集便宜或理由忠实。Ch29 已保留训练过程监督不等部署必须输出理由的机制，当前不重复写入。

### [CodeGen2: Lessons for Training LLMs on Programming and Natural Languages](https://arxiv.org/pdf/2305.02309v1)
§§3.1–3.3/Tables 1–2：限普通代码补全/插入，小模型的 prefix/causal 和 span corruption 取舍随训练数据混合变化。The Stack 轮次的普通 HumanEval 相较因果基线下降约两点，并非 prior 条件同方向；不以最终较大模型代 1B 控制。权重早期对象、模型卡和公开论文日期按[日期补证](../_sources/daily-20230505/TAIL_SCREEN.md#首批三项的日期与证据范围)分开。

### [Generating Synthetic Documents for Cross-Encoder Re-Rankers: A Comparative Study of ChatGPT and Human Experts](https://arxiv.org/pdf/2305.02320v1)
§§3–4/Table 2 比较相同交叉编码器在人工答复、合成答复训练后跨域排名。监督同域使用人类文档的一组优于受测生成组；零样本 DL20 与 MS MARCO DEV 有相反主结果，DL19 又按 MAP 或 nDCG 得到不同排序。不把训练文档当生成内容为真，也不把人类数据配对差异当单因素证明。

### [Distributed Representations: Composition & Superposition](https://transformer-circuits.pub/2023/superposition-composition/index.html)
颜色和形状的理想编码是思想实验：可组合不要求所有方向正交，是否容许复用取决于共现和读出相互干扰。无真实网络容量测量或任务分数。Ch5 已按多个方向共享与可否独立读出解释碰撞，不增书。

### [Unsupervised Improvement of Audio-Text Cross-Modal Representations](https://arxiv.org/pdf/2305.01864v1)
§4.1/Table 2 中 OC 行的域选择 `DS` 对照，`ADS→ADS+SL` 的 ESC-50、UrbanSound8K、TUT17 分别 78.8→83.5、73.2→75.5、29.8→31.8，为三次平均；通用数据 `DU` 加软目标在 TUT17 反向。添加软监督在同一选域数据条件下才可比较；选择语域、教师打分、伪标签训练均有成本，未证跨域普适。只查文字表格，没有播放或使用媒体。

### [GPT-RE: In-context Learning for Relation Extraction using Large Language Models](https://arxiv.org/pdf/2305.02105v1)
Table 1/Fig.6 使关系抽取可选 NULL 并另测其误纳；SemEval 的 17.40% 和 SciERC 的 90.16% 是不同来源的 NULL 比例，不是只改基率的同任务实验。仅保留须按同人口记录无关系拒绝和正类匹配、不能以去掉 NULL 的提高替线上使用的有限证据。

### [A Neural Divide-and-Conquer Reasoning Framework for Image Retrieval from Linguistically Complex Text](https://arxiv.org/pdf/2305.02265v1)
§4.5/Tables 2–3：System 2 否定模块开／关的总体和静态指标为 32.4／32.0、59.3／57.3；视频无变化。五命题的 16 例中该法仅对 3、OFA 对 5，增加分解、否定和证据合并没有单调收益；不作任意多模态逻辑解释。

### [Learngene: Inheriting Condensed Knowledge from the Ancestry Model to Descendant Models](https://arxiv.org/pdf/2305.02279v1)
[前作](https://ojs.aaai.org/index.php/AAAI/article/download/20833/20592)已给层继承；本 v1 Table 2 的同目标 ViT、CIFAR100 中一组五类样本对照，自动、启发式、特征蒸馏依次 86.40／69.36／72.60，VGG 差异更窄。只采用本次自动选择的局部证据，祖先预训练、选层、标注与目标训练成本分别结算，不推最优或等总费。

### [Visual Chain of Thought: Bridging Logical Gaps with Multimodal Infillings](https://arxiv.org/pdf/2305.02317v1)
§§5–6/Table 2 的 VIST 人评，与不补段相比，一致性的胜／平／负 31.21／43.62／25.18，新颖度为 34.64／23.92／41.44。两个端点不单调；生成插段只能作可能解释，不等真实观测或从无证据中恢复事实。

## 5. 缺口与下一步

- 本窗无可执行的必要证据待办。[尾批独核](../_sources/daily-20230505/TAIL_INDEPENDENT.md)包括五个新增、四组更版、CodeGen2/DStB/KB-BINDER 和 SCOTT/TempoSum/NeuroShard 的日期与证据范围。四组更版不重列；DiffFit v4 的 DreamBooth 与 LLaMA/Alpaca 真实场景变化留在[版本档](../_sources/daily-20230505/TAIL_SCREEN.md#精确-replace-四组)，不据参数计数推等质优胜。
- 本窗终态保留项：§2 的机构历史档缺口仅在取得可归属北京 05-04 的同期机构目录、公开发布日志或具名第一方原文时重开相应来源。未获归属的切片不用于正面证据、不进入 Books、不支持无遗漏断言。Google 已恢复的 JSON 只有年字段，博客只支持对应具名事件；暂停的混元只在用户解除暂停后重开。

## 6. 复核

复核者：本轮主协调，非日报作者

见[整日非作者终审](../_sources/daily-20230505/FINAL_INDEPENDENT.md)、[首批非作者准入](../_sources/daily-20230505/ADMISSION_INDEPENDENT.md)及[尾批、日期和更版独核](../_sources/daily-20230505/TAIL_INDEPENDENT.md)。已核同期公告及主题范围、22 项确版证据、4 项现存 Books 锚点和机构日期缺口隔离；本窗未修改 Books。

结论：通过
