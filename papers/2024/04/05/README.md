# Daily Research — 2024-04-05

**规范：** V3
**窗口：** 2024-04-04 ～ 2024-04-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:57:55+08:00

## 1. 结论

把 token 计算量做成预算，有三种不同的设计问题。MoD 固定一层参与计算的位置数，训练时选谁可以看全段，生成时不可以。LASP 保留线性 Attention 的同一计算，却用可累加的状态替代跨 rank 的逐 token KV，省字节并不等于去掉顺序依赖。MoE 预算研究则说明，即使质量只按验证 loss 衡量，训练最优与部署 decode 成本最优也可能不同。LASP 的前缀状态与反向状态梯度已进入 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)，与 LASP-2 的并行交换相邻。

本窗保留 41 个家族：35 个 arXiv 首公开、4 个重要修订及 2 个厂商公告；均已完成对应证据审阅与独立复核。原榜 322 New、46 Cross、289 Replacement 是全部 CS 的原始行数，不是本项目候选数。已有覆盖不重复改书，来源边界见 §5；本次未运行实现或复现实验。

## 2. 来源覆盖

日期、原始入口、主题选择以及修订筛选见[发现记录](../_sources/daily-20240405/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 Research 历史切片、[RSS](https://openai.com/news/rss.xml) 四月条目及 04-04 API changelog，回到 fine-tuning 原公告 | 已检查 | RSS 仅当日期佐证，不当实际发布时刻 |
| SRC-ANTHROPIC | Research、[Interpretability](https://www.anthropic.com/research/team/interpretability) 与 [News/Alignment](https://www.anthropic.com/news?subjects=alignment) 的模型、Agent、可靠性切片；核相邻的 04-02 与 04-23 线索 | 已检查 | 限公开历史切片；不称全机构无遗漏 |
| SRC-GOOGLE-AI | DeepMind Research/Blog p8–9 的 2024 年月份，Google Research 四月 Blog/Pubs 切片及当日同源 arXiv | 已检查 | DeepMind 月级目录与本窗原件证据分开；MoD 与 Gemini 修订不重计 |
| SRC-META-AI | [Meta AI Blog p8](https://ai.meta.com/blog/?page=8) 日期跨 03-20 至 04-11，核 FAIR 模型/架构窗内线索 | 已检查 | 限公开切片，不代表未列论文 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 的 04-02 至 04-16，以及作者 Base/Chat 两个 32B 工件提交链 | 受阻 | 找到实质 tokenizer 接口变化，工件当时对外可见状态不能由 commit 证明，见 §5 |
| SRC-DEEPSEEK | Research 入口和官方组织 2024 年模型/架构线索，止于相邻公开 DeepSeekMath/V2 | 受阻 | Research 历史逐日快照未恢复 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog) 可见 2024 条目与 GitHub 长上下文/Agent 线索 | 受阻 | 可达目录不能覆盖 04-04，未找到本日原件 |
| SRC-TENCENT-HUNYUAN | 按当时授权暂停，未访问或改用替代入口 | 受阻 | 仅在用户明确解除后重开 |
| SRC-ZAI | Research / 发布说明的 GLM 定点搜索及作者 arXiv 链；ChatGLM-Math 与 arXiv 同家族，计一次 | 已检查 | 未将今日产品页当作旧部署证明 |
| SRC-BYTEDANCE-SEED | 2024 语言、视觉与系统切片，论文 0/20/40、博客 0/20 至接口尾页；可见条目已检查 | 受阻 | 实取论文 47/接口总数 52、博客 2/31；总数与可见切片的差额未恢复，见 §5 |
| SRC-BAIDU-ERNIE | ERNIE 官方博客和仓库的语言、模型技术历史词切片 | 受阻 | 未恢复可到 04-04 的历史 Blog 列表 |
| SRC-XIAOMI-MIMO | 官方论文入口及 MiMo 初代的 [项目](https://github.com/XiaomiMiMo/MiMo)（2025） | 不适用 | 目标窗口早于 MiMo 该来源 |
| SRC-MINIMAX | 双语 Research/Blog、Agent 技术博客及官方组织的长上下文、训练与系统窗口 | 受阻 | 当前入口未恢复到 2024-04-04 |
| SRC-ARXIV | [当日官方 CS 历史快照](https://web.archive.org/web/20240404213247id_/https://arxiv.org/list/cs/new)，十二分类主题检索及标题查漏；核首发、Cross、实质修订 | 已检查 | 不宣称全学科召回；少数修订原件及归属问题见 §5 |
| 表外：[Cohere](https://cohere.com/blog/command-r-plus-microsoft-azure) | 只读 Command R+ 当日作者公告，以及同版 card/历史 Command R 的定位 | 已检查 | 未扫描 Cohere 历年发布；card 的训练与部署能力不外推 |

未见新的相关会议批次、套件发布或协议变更需要展开本窗的按需组；arXiv 评论里的会议接收并不等于同日会议批次。未访问暂停的 OpenReview 记录，也没有扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI: Introducing improvements to the fine-tuning API and expanding our custom models program](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program/) | 2024-04-04 | 将按 epoch 留存、可比较的模型快照和整集验证变成托管接口，而非只能取最终部署产物；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布) |
| [Cohere: Introducing Command R+](https://cohere.com/blog/command-r-plus-microsoft-azure) | 2024-04-04 | 从单轮工具接口扩到可接收上轮工具结果、再决定下一步的产品合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告：厂商接口实例，不授执行、权限或任务成功保证 |
| [Self-Organized Agents](https://arxiv.org/html/2404.02183v1) | 2024-04-04 | 按函数分派局部上下文，并让测试反馈返回对应的代码子树；2 + 1 + 2 = 5 | 标准完成 | 仅报告：题级递归分工与大项目维护不同 |
| [Emergent Abilities in Reduced-Scale Generative Language Models](https://arxiv.org/html/2404.02204v1) | 2024-04-04 | 语料与测试语言复杂度共同改变可观察的 zero-shot 尺度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：简化分布内的尺度反例 |
| [Linear Combination of Saved Checkpoints Makes Consistency and Diffusion Models Better](https://arxiv.org/html/2404.02241v1) | 2024-04-04 | 以验证目标搜索历史 checkpoint 的非凸组合，不限于单一收敛点或 EMA；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限质量与搜索预算 |
| [On Stronger Computational Separations Between Multimodal and Unimodal Machine Learning](https://arxiv.org/html/2404.02254v1) | 2024-04-04 | 把多模态收益区分成样本信息与平均情形计算分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：构造与困难性假设不能反推实际 VLM |
| [Mixture-of-Depths](https://arxiv.org/html/2404.02258v1) | 2024-04-04 | 固定计算槽数、动态选择参加整块的 token，把静态 shape 与按 token 分配算量分开；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#跳层决策必须分开训练时证据与生成时可见状态) |
| [APEX: Ambidextrous Dual-Arm Robotic Manipulation Using Collision-Free Generative Diffusion Models](https://arxiv.org/html/2404.02284v1) | 2024-04-04 | 受测任务中将环境障碍变化送回轨迹生成，而非只靠采样完的筛选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定双臂设置、无通用安全保证 |
| [Collapse of Self-trained Language Models](https://arxiv.org/html/2404.02305v1) | 2024-04-04 | 自生成在线回写可使拟合训练样本越来越容易而真实验证集越来越差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：GPT-2 自回灌反例，不是任意数据混合结论 |
| [Prompts As Programs: A Structure-Aware Approach to Efficient Compile-Time Prompt Optimization](https://arxiv.org/html/2404.02319v1) | 2024-04-04 | 把 prompt 组件 DAG 与搜索算子打包为可修改的离线对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定界搜索、收益需摊销 |
| [Heat Death of Generative Models in Closed-Loop Learning](https://arxiv.org/html/2404.02325v1) | 2024-04-04 | 有限分布自回灌的极限按采样温度与外源输入变化，退化不只是一种 mode collapse；2 + 1 + 2 = 5 | 标准完成 | 仅报告：过程假设不能直接替代真实训练数据研究 |
| [Attribution Regularization for Multimodal Paradigms](https://arxiv.org/html/2404.02359v1) | 2024-04-04 | 用决策归因差纳入训练目标，检验辅助模态是否参与；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部视听分类与归因代理 |
| [What Are We Measuring When We Evaluate Large Vision-Language Models?](https://arxiv.org/html/2404.02415v1) | 2024-04-04 | 在跨任务迁移矩阵发现输出长度可混淆所谓能力因子；2 + 2 + 2 = 6 | 标准完成 | 仅报告：因子与长度偏差不作普适能力坐标 |
| [Auxiliary task demands mask the capabilities of smaller language models](https://arxiv.org/html/2404.02418v1) | 2024-04-04 | 用同类问题的不同读出难度隔离部分作答负担，挑战固定评测协议下的能力尺度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测能力与二选一/生成读出不等价 |
| [Revisiting subword tokenization: A case study on affixal negation](https://arxiv.org/html/2404.02421v1) | 2024-04-04 | 对比词缀切分正确和否定义识别，发现前者不能替代后者的独立验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语词缀与测试任务 |
| [RESSA: Repair Sparse Vision-Language Models via Sparse Cross-Modality Adaptation](https://arxiv.org/html/2404.02424v1) | 2024-04-04 | 剪枝后适配需保持 merge 后的 mask，同时区分两侧模态与桥接组件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 VLM 质量恢复，不推断稀疏 kernel 加速 |
| [On the Multilingual Ability of Decoder-based Pre-trained Language Models](https://arxiv.org/html/2404.02431v1) | 2024-04-04 | 以局部激活干预检验语言条件表示对生成语种选择的关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：改变输出语种不等于改变/获得语言能力 |
| [MOPAR: A Model Partitioning Framework for Deep Learning Inference Services on Serverless Platforms](https://arxiv.org/html/2404.02445v1) | 2024-04-04 | 按资源性质切层，再沿主导算子横切，用通信账限制细分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分开 CPU/serverless 与多 GPU 配置，不采普适降本 |
| [Masked Completion via Structured Diffusion with White-Box Transformers](https://arxiv.org/html/2404.02446v1) | 2024-04-04 | 把结构压缩/去噪推成可解析的 masked encoder/decoder 设计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：假设结构与视觉结果域内 |
| [Convergence Analysis of Flow Matching in Latent Space with Transformers](https://arxiv.org/pdf/2404.02538v1) | 2024-04-04 | 对预训 latent 与估计速度场下的分布收敛给出独立误差条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Wasserstein 收敛不是生成质量或运行性能证明 |
| [Language Models as Compilers: Simulating Pseudocode Execution Improves Algorithmic Reasoning](https://arxiv.org/html/2404.02575v1) | 2024-04-04 | 将任务级可复用计划与实例级模拟分开，改变规划成本和失败归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是代码执行器或语义验证器 |
| [On the Importance of Uncertainty in Decision-Making with Large Language Models](https://arxiv.org/html/2404.02649v1) | 2024-04-04 | 在文本 contextual bandit 中测可用于探索的 epistemic signal，而不是只取预估 reward 最大值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：bandit 假设与数据边界 |
| [Calibrating the Confidence of Large Language Models by Eliciting Fidelity](https://arxiv.org/html/2404.02655v1) | 2024-04-04 | 将问题的不确定性与对既有答案的自洽信号分账后校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限选择题，不将自洽视为事实 |
| [Rethinking Kullback-Leibler Divergence in Knowledge Distillation](https://arxiv.org/html/2404.02657v1) | 2024-04-04 | 目标能表示时区分同一最优分布与有限预算下的不同拟合过程；2 + 1 + 2 = 5 | 深入完成 | 仅报告：作为现有蒸馏解释的限定反例；不重写受限支持下的 KL 取舍 |
| [Cross-Architecture Transfer Learning for Linear-Cost Inference Transformers](https://arxiv.org/html/2404.02684v1) | 2024-04-04 | 替换 attention 实现时，复用架构共有的预训组件而非全栈从零；2 + 2 + 2 = 6 | 标准完成 | 仅报告：继续训练方案，不证明长序列任务一致 |
| [Scalable Model Editing via Customized Expert Networks](https://arxiv.org/html/2404.02699v1) | 2024-04-04 | 将连续编辑写入独立专家与逐步增长的索引，区别于反复覆盖同一参数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限编辑流，无容量或路由安全承诺 |
| [InstantStyle: Free Lunch towards Style-Preserving in Text-to-Image Generation](https://arxiv.org/html/2404.02733v1) | 2024-04-04 | 分开条件特征减法和注入层位，区分风格响应与内容泄漏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 adapter/UNet 上的条件控制 |
| [Cross-Attention Makes Inference Cumbersome in Text-to-Image Diffusion Models](https://arxiv.org/html/2404.02747v1) | 2024-04-04 | 把去噪步分成更新条件与重用条件两个执行阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定阈值与模型/采样器配对，不是逐请求无损规则 |
| [The RealHumanEval: Evaluating Large Language Models' Abilities to Support Programmers](https://arxiv.org/html/2404.02806v1) | 2024-04-04 | 用真人任务结果校验静态 pass@k、复制率和接受率的代理资格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短任务的人机交互转化证据 |
| [Conifer: Improving Complex Constrained Instruction-Following Ability](https://arxiv.org/html/2404.02823v1) | 2024-04-04 | 分离约束难度递增和过程反馈两项训练数据变量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：教师与数据协议依赖 |
| [BAdam: A Memory Efficient Full Parameter Training Method](https://arxiv.org/html/2404.02827v1) | 2024-04-04 | 把全参可达与每 step 持有全部优化器状态分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部坐标更新，不能用作等价 Adam 或通用替代 LoRA |
| [Retrieving Examples from Memory for Retrieval Augmented Neural Machine Translation](https://arxiv.org/html/2404.02835v1) | 2024-04-04 | 跨三种消费者比较检索多样性和最近邻质量，发现同一排序不能独立于 reader 选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：翻译记忆设置下的反例，非通用 RAG 排序规则 |
| [Cherry on Top: Parameter Heterogeneity and Quantization](https://arxiv.org/html/2404.02837v1) | 2024-04-04 | 用参数影响而非只用幅值选择少量高精度权重，分开质量与表示开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：异构表示启示，不认证执行收益 |
| [Toward Inference-optimal Mixture-of-Expert Large Language Models](https://arxiv.org/html/2404.02852v1) | 2024-04-04 | 让专家数、边际训练 token 和固定质量下的 decode 成本共同进入预训练决策；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择) |
| [Linear Attention Sequence Parallelism](https://arxiv.org/html/2404.02882v1) | 2024-04-04 | 以可累加状态而非 token 序列作为 rank 边界的载荷，直到拓扑与串行依赖成为新压力；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束) |
| [On the Scalability of Diffusion-based Text-to-Image Generation](https://arxiv.org/html/2404.02883v1) | 2024-04-04 | 固定共同组件后比较 backbone 深宽、cross-attention 和数据密度，分开尺度与构型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内部数据、任务和规模域内的曲面 |
| [ChatGLM-Math: Improving Math Problem-Solving with a Self-Critique Pipeline](https://arxiv.org/html/2404.02893v1) | 2024-04-04 | 同一 critic 的阶段用途不同：拒绝采样监督先造正例，再用新 policy 采样做成对偏好；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数学及既定评价，未判断产品部署 |
| [MEGAVERSE v2](https://arxiv.org/html/2311.07463v2) | 2024-04-04 | 重要修订；多语言比较加入分模型可见性的污染诊断，不重复评分 | 深入完成 | 仅报告：检测迹象不等训练集真值 |
| [Gemini: A Family of Highly Capable Multimodal Models v2](https://arxiv.org/pdf/2312.11805v2) | 2024-04-04 | 重要修订；单列 Apps/API 后训练及模型与部署工具循环的责任，不重复评分 | 深入完成 | 仅报告：厂商解释的流程和受限内部对照，非完整实现 |
| [MeanCache v2](https://arxiv.org/html/2403.02694v2) | 2024-04-04 | 重要修订；以同用户样本和阈值/降维证据限定客户端缓存复用空间，不重复评分 | 深入完成 | 仅报告：相关 query 占比不是安全或实际命中率 |
| [StateFlow v2](https://arxiv.org/html/2403.11322v2) | 2024-04-04 | 重要修订；增加 ALFWorld 和与过程改进的组合检验，不重复评分 | 深入完成 | 仅报告：有限环境的流程证据，不签发通用 Agent 可靠性 |

## 4. 证据与知识整合

### [OpenAI: Introducing improvements to the fine-tuning API and expanding our custom models program](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program/)

用原公告的 *New fine-tuning API features* 与 [2024 年 4 月 API changelog](https://developers.openai.com/api/docs/changelog) 的 checkpoint 事件交叉核对：每个 epoch 产出的是可比较的 fine-tuned 模型快照，Playground 支持同 prompt 比较，验证也可从抽样 batch 改为整集。公告未说明优化器、RNG、数据游标或原子提交可由用户取出和恢复；因此只支持 artifact 与比较接口，不支持精确 resume，也不采客户案例当可重复性能。[Ch35 的转换与发布](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-转换与发布)已区分模型部署产物和可恢复训练状态。2026 年页首的停用更新不是这次 2024 事件。

### [Cohere: Introducing Command R+](https://cohere.com/blog/command-r-plus-microsoft-azure)

04-2024 的原公告与[作者模型卡](https://huggingface.co/CohereLabs/c4ai-command-r-plus)的 Tool Use 区分模型生成的工具调用、外部程序执行、结果再进入模型供下一步使用；一轮调用多个工具与跨轮依赖不是同一能力。卡也描述 grounded 输出及引用，不是把检索、授权或系统执行纳入权重。此前 [Command R](https://docs.cohere.com/changelog/command-r-retrieval-augmented-generation-at-production-scale) 已面向 RAG 和工具，故只记录 R+ 的实际接口分支与 Azure 首发声明，不采模型排位、普适低延迟或权重可下载日期推断。

### [Self-Organized Agents](https://arxiv.org/html/2404.02183v1)

v1 §§3–4、Table 1/Fig.5：母子节点交接函数说明、测试和变更；局部上下文可以小于聚合代码，而校验由任务测试约束。HumanEval 仍是题级通过率，图的总代码量按所有子函数相加，与单 agent 当次上下文规模不是一个量；没有控制调用预算或证明一致的大工程演进，更多代理也可能扩大协调成本。

### [Emergent Abilities in Reduced-Scale Generative Language Models](https://arxiv.org/html/2404.02204v1)

v1 §3/4、§5.1–2 Tables 2–3、§7：按 child-directed speech 词表过滤预训练与评价语料，比较 LLaMA-style 小模型与 Pythia/OPT；在过滤后的部分 zero-shot 题上小模型更接近大模型。增加 few-shot 示例并未显著改善小模型，且词频、长度、数据和既有模型共同变化。不能把这个对照解释为一般 ICL 的涌现阈值归零，或单独归因给减少词表。

### [Linear Combination of Saved Checkpoints Makes Consistency and Diffusion Models Better](https://arxiv.org/html/2404.02241v1)

v1 §§4–6、Tables 1–3：从训练轨迹窗口保留 checkpoint，以 FID 对组合系数做演化搜索，允许负系数；CIFAR-10、ImageNet-64 的 consistency/diffusion 对照出现同阶段胜过作者 EMA 的配置。部分训练和生成预算可以减少，但额外的储存、候选生成和评价都须计入；在同指标上选点与真正跨任务泛化也不同。只留「沿训练轨迹搜表示」这项受限替代。

### [On Stronger Computational Separations Between Multimodal and Unimodal Machine Learning](https://arxiv.org/html/2404.02254v1)

v1 §1 Theorems 1.2–1.3、§2 的 bimodal/unimodal 实验设定：在指定平均情形学习问题与假设下，有同目标的数据来源组合可改变可行的计算预算，而不只是提供更多样本。分离的构造、困难性和分布都有限定，不能把额外图像/音频在任意模型上更有效或更快当成结论；只审学习部分。

### [Mixture-of-Depths](https://arxiv.org/html/2404.02258v1)

v1 §3.1–3.6、Fig.2，§4.1–4.2/Figs.3、6、§5：保留 dense/残差直通的对照；每层对已定容量的 token 做 attention 和 MLP，未选 token 旁路且不会成为其他已选位置在该层的读源。整序列 top-k 用到未来分数，解码改用辅助分类或另训 predictor，只靠当前可见量决定路径；不同 decode 选路人口不享有原 top-k 的整段精确预算保证。作者 TPU 等训练算量 / held-out 500M token 对照支持其工作点，不把 step 局部时间或理论 FLOPs 当 GPU 在线 TPOT。Ch17 已说明固定容量旁路、因果 router 及 KV 不自动保留；同名的 depth slot 注意力不作为 MoD 依据。

### [APEX: Ambidextrous Dual-Arm Robotic Manipulation Using Collision-Free Generative Diffusion Models](https://arxiv.org/html/2404.02284v1)

v1 §§III–IV：作者在有限双臂任务上用简化目标约束生成轨迹，并比较加入和去掉障碍反馈。对照支持指定平台设置中障碍信息对生成轨迹有作用，不能据障碍导引目标宣称控制器对现实障碍和未观测动力学安全。保留受限方法比较，不采用操作规程或安全担保。

### [Collapse of Self-trained Language Models](https://arxiv.org/html/2404.02305v1)

v1 §§2–4、Fig.1 和附录超参：GPT-2 对自己最新生成的样本连续更新，另测 WikiText-2；随着自产数据 loss 下降，验证反而恶化，较大学习率在该实验更快进入重复。现象有意义，因为自产训练 loss 不能代替域外保真测试；单条更新链和此数据/采样设置不能外推到保留真实样本、经过质量筛选或异构教师的数据流程。

### [Prompts As Programs: A Structure-Aware Approach to Efficient Compile-Time Prompt Optimization](https://arxiv.org/html/2404.02319v1)

v1 §§2.2–3、§§4–6：把静态指令、格式、检索子组件放在 DAG 中，可只替换一个结点或其超参，有限标签用于筛动作。BigBench 指令优化与 retrieval-augmented semantic parsing 各有评估分割；后者没有同协议成熟基线，样本小，搜索耗掉推理与人工标签预算。不是编译器为 prompt 证明等价，也不替代线上交付回归。

### [Heat Death of Generative Models in Closed-Loop Learning](https://arxiv.org/html/2404.02325v1)

v1 §§3–5：离散有限支持、指定温度变换和经验分布更新下，恒等温度与高低温的渐近行为不同；升温趋向较均匀的支持，降温可集中到少部分输出，外源数据是否足够进入假设。这里控制的是抽样与每轮经验分布，不包含神经网络在大语料上的优化误差，也不给可搬用的混合比例阈值。

### [Attribution Regularization for Multimodal Paradigms](https://arxiv.org/html/2404.02359v1)

v1 §§3–5：对融合/分类的一组归因值施加正则；VGGSound 和 CREMA-D 上对比单模态、直接融合、modality dropout 等，作者报告整体改进很小或没有。反例限定的是该归因目标和分类指标：让两侧归因接近不等鉴别信息应各占一半，也不表明输入缺失或低可信时仍应强制使用。

### [What Are We Measuring When We Evaluate Large Vision-Language Models?](https://arxiv.org/html/2404.02415v1)

v1 §§2–4、Tables 2–3、§9：分别在 BLIP-2、MiniGPT-4、LLaVA、mPLUG-Owl 适配单一源任务，读跨目标任务的归一迁移矩阵；输出长度不匹配常伴随迁移下降。SVD/因子分析可提出 task grouping，但因子受预训练重合、源任务与不同优化预算限制，不能替代有监督的独立能力验证。OLIVE 是不同任务分布的样本，不用来直接扩算所有线上用户。

### [Auxiliary task demands mask the capabilities of smaller language models](https://arxiv.org/html/2404.02418v1)

v1 §§3–5/Figs.2–4：对照生成与强制选择、元语言判断与直接概率，同一能力主题在两种读法下不同比例地随参数与训练进度变化；OLMo 7B 中间 checkpoint 只覆盖两类问题。较低负担读出帮助识别既有能力，但也改变提示、输出支持集和基线猜中率，故不能用选择题得分推实际独立生成能力。

### [Revisiting subword tokenization: A case study on affixal negation](https://arxiv.org/html/2404.02421v1)

v1 §§3–5、§7：比较形态切分、词缀否定判定与情感任务，部分 tokenizer 的边界不符合形态学而语言模型仍可凭词知识处理常见例；生造词及词义与语用冲突时不同。评价是英语、有限模型与 prompts，切分指标不能单独决定 tokenizer 的语义价值。

### [RESSA: Repair Sparse Vision-Language Models via Sparse Cross-Modality Adaptation](https://arxiv.org/html/2404.02424v1)

v1 §§3–4、§6/Tables 1–4：固定剪枝结构，限制 merged adapter 更新不把置零位置填回，再对模态分支、Q-Former 等桥接位置与 teacher/logit 进行消融。受测的 BLIP-2 与 sparsity levels 支持质量修复；mask 仍成立不等密集或稀疏 kernel 同样快，存储和真实吞吐未由这些任务分数证明。

### [On the Multilingual Ability of Decoder-based Pre-trained Language Models](https://arxiv.org/html/2404.02431v1)

v1 §§3–5、§7：在六种语言中选出相对语言选择性的激活，再做无条件采样与省略目标语种的翻译实验；用语种分类器判读输出。有限干预改变语言出现概率，不分离所有底层语义，亦不保证质量或其他语言，不能据重叠率划出固定语言“所有权”。

### [MOPAR: A Model Partitioning Framework for Deep Learning Inference Services on Serverless Platforms](https://arxiv.org/html/2404.02445v1)

v1 §§II-C/D、III-A/B：先按相似资源占用纵切，重算子再横切，通信以压缩或共享内存处理。CPU 的 serverless 资源费用实验和五类 ChatGLM 在两台双 A40 服务器上的字符生成实验不合账，后者还比较跨 GPU 与跨机路径并记录精度变化。当前未以服务并发、队列、SLO 和成本相同的完整线上实验审阅，故不采通用倍率。

### [Masked Completion via Structured Diffusion with White-Box Transformers](https://arxiv.org/html/2404.02446v1)

v1 §§2.3–2.5、§3 的 CRATE-MAE 对照：用带结构的潜变量分布与去噪构造可解释算子，再堆叠编码/解码做遮盖预测。图像重建、迁移/分类结果表明这种设计可工作；结构假设、模型参数规模与训练调参共同变化，不证明现成 ViT 具有同样解释，或一般 Transformer 可逆。

### [Convergence Analysis of Flow Matching in Latent Space with Transformers](https://arxiv.org/pdf/2404.02538v1)

v1 pp.8–14，Assumptions 1–3、Theorems 14–15、17：预训数据和目标分布有界、具备压缩性等假设；分开预训练 autoencoder、估计速度场和离散 ODE 流，约束生成分布的 Wasserstein-2 距离。此数学结论约束特定估计问题，不是在任意 codec、数值步长或有限训练预算下保证图像语义保真，也不比较延迟。

### [Language Models as Compilers: Simulating Pseudocode Execution Improves Algorithmic Reasoning](https://arxiv.org/html/2404.02575v1)

v1 §§2–4/Table 1：先由 instructor 从示例构造任务级 pseudocode，另由 reasoner 模拟处理每个实例；对照包括 direct、CoT、自然语言任务计划和可执行代码分支。某些算法题受益于复用结构，但模拟不执行程序、任务模板与教师有先验、计划本身也耗调用，不能用结果认证任意程序正确性。

### [On the Importance of Uncertainty in Decision-Making with Large Language Models](https://arxiv.org/html/2404.02649v1)

v1 §§3–5：相同 GPT-2 124M 起点的文本 contextual bandit，对比 greedy reward 与不同 epistemic approximation 的 Thompson Sampling；记录离线数据集上的模拟交互收益，不测实际用户副作用。估计、重训练和探索均有代价；真实非平稳奖励、行动安全与多步规划不在该 bandit 对照中。

### [Calibrating the Confidence of Large Language Models by Eliciting Fidelity](https://arxiv.org/html/2404.02655v1)

v1 §§3–5 和 Limitations：由多次生成的分散程度与另问给定回答的支持程度合成置信度，与 verbalization、logit 代理比较六个对齐模型、四类选择题的校准。使用多个样本增加推理费，提示可改变测量；一致回答也可能同向出错。只采用两种置信信号要分开验的局部教训。

### [Rethinking Kullback-Leibler Divergence in Knowledge Distillation](https://arxiv.org/html/2404.02657v1)

v1 §3.2/Fig.3、§4.2、§5/Table 1、§6.1/Fig.4：若学生能表达教师在同一离散词表/条件上的分布，两方向 KL 的可达零点相同；有限优化的实验中，正向侧重头部、反向侧重尾部。AKL 以两处差距调整权重，反向调权对照变差；固定正反简单相加也是必要基线。该反例不能抹掉受限学生族、support、prefix 采样和训练协议下的目标准则差异。[Ch28](../../../../books/part-04-training-system/28-pretraining.md)的不同压力描述没有说同一可表达分布的最优点必须不同；不把此有限实验改写为任意 LLM 蒸馏中 KL 方向无意义。

### [Cross-Architecture Transfer Learning for Linear-Cost Inference Transformers](https://arxiv.org/html/2404.02684v1)

v1 §§3–5：迁移仍同形的 norm、MLP 与 embedding，另初始化线性成本块，比较冻结/解冻、混合与从零基线。该结果说明受测配置可用预训练起点少走部分训练；原始教师的 pretraining 成本没有凭复用消失，作者未细验关联回忆及在线推理，不能从收敛时间推部署 E2E。

### [Scalable Model Editing via Customized Expert Networks](https://arxiv.org/html/2404.02699v1)

v1 §§3.1–3.3/§4：编辑时保留 frozen 原模型，单项专家和增长的 neuron index 将定位与写入分开；在 ZsRE 等编辑样本上比较 reliability、泛化、locality 和持续扩展。实验未认证冲突生命周期、近邻错误或大规模驻留成本；当不能确认路由对象时，保留未改基座的对照而不是宣称编辑总不干扰。

### [InstantStyle: Free Lunch towards Style-Preserving in Text-to-Image Generation](https://arxiv.org/html/2404.02733v1)

v1 §§3.1–3.3、§4.3：作者分别改变图文表示中的内容扣除，以及将图像条件放进哪些 attention blocks；样例比较支持两者会改变风格强度和内容窜入。主证据为受测 adapter 的定性案例，选层和图文嵌入不都独立，不能当真实语义与风格完全正交的证明。

### [Cross-Attention Makes Inference Cumbersome in Text-to-Image Diffusion Models](https://arxiv.org/html/2404.02747v1)

v1 §§4–6、§8：比较早晚注入空条件，以 gate step 缓存条件/无条件 cross-attention 的输出信息，后续步复用。SD1.5、2.1、SDXL、PixArt-Alpha 有 COCO 测量与模型内对照；缓存持有、gate、guidance/sampler、prompt 与分辨率都影响收益，FID 与示例相似不保证每个 prompt 的语义不变。只保该近似执行路径。

### [The RealHumanEval: Evaluating Large Language Models' Abilities to Support Programmers](https://arxiv.org/html/2404.02806v1)

v1 §§3–6/Figs.2–4：213 名参与者在对照、补全或聊天条件下解决短编程题，记录完成任务、耗时与接受/复制；静态成绩和受助表现有关但差距不等比例，受测偏好代理未能替代任务完成。组间样本有限、界面及短时题域固定，不能把该结果当长期真实代码库生产率或任意界面的因果结论。

### [Conifer: Improving Complex Constrained Instruction-Following Ability](https://arxiv.org/html/2404.02823v1)

v1 §§3–4/Table 4：用 GPT-4 制备多约束指令、逐步增加难度并给过程反馈，Mistral-7B 对照包含随机/逆序、只留部分难度及单轮形式。各删减不等同纯难度因素随机试验；与公开 benchmark 跨集的相似度检查也不能证明完全无污染。保留“顺序与反馈单独消融”，不采用通用课程定律。

### [BAdam: A Memory Efficient Full Parameter Training Method](https://arxiv.org/html/2404.02827v1)

v1 §§2–3、Alg.1、Fig.2、Table 6：分块启用 Adam 内解，整轮可访问全参而不是每 step 同时更新全部状态。Llama 2-7B/Alpaca-GPT4 在一张 RTX3090 24GB 上比 LoRA、LOMO；同设备 Adam 对照另用 RoBERTa-large/SuperGLUE。两组不能拼成 7B 与全量 Adam 同质或同速；单块更新顺序、收敛和切换成本须另验，未报告部署 SLO。

### [Retrieving Examples from Memory for Retrieval Augmented Neural Machine Translation](https://arxiv.org/html/2404.02835v1)

v1 §§2–4/§7：用两类翻译方向和不同语料密度，对比检索候选选择、覆盖/多样性与三类翻译构型；较弱近邻时，覆盖和多样性在部分消费者更有用，自回归 encoder–decoder 对检索变动较不敏感。只保「对同样任务应联合验 retriever 和 reader」的支持证据，不把翻译记忆结果推广到开放域事实检索；实时费用与部署中的性能前沿未验。

### [Cherry on Top: Parameter Heterogeneity and Quantization](https://arxiv.org/html/2404.02837v1)

v1 §§3–4、§6.1–6.4/Tables 1–5：按影响分数为行内少量权重保留 FP16，普通权重低位且高位例外需独立保存索引。用 LLaMA2 PPL/任务及 Vicuna-1.5 双顺序 GPT-4 配对评价对照幅值选择，未直接提供同硬件同并发下加载、GEMM 与实际 decode 的端到端证明；3-bit 不是所有权重的总存储/带宽口径。

### [Toward Inference-optimal Mixture-of-Expert Large Language Models](https://arxiv.org/html/2404.02852v1)

v1 §§3–5、App.C：扫 Dense 基体约 100–730M、4/8/16/32 experts 与 SlimPajama 2.5B–20B 训练 token，再用 8×A100 40GB/NVLink 上 vLLM profiling 支持 decode 成本估计；质量拿验证 loss，不是线上任务成功。文中较少 experts 在一段等 loss 推理前沿更省，但须花更多训练；固定训练预算也可把一部分参数换成 token。高专家驻留、有效 batch、实现和新拓扑是模型条件，不采普适专家数、并发/尾延迟或宣传倍率。Ch7 已把模型形状、数据与目标 serving 共同选择，Ch21 的 active/total/expert placement 解释机制；模型家族的局部拟合留在日报。

### [Linear Attention Sequence Parallelism](https://arxiv.org/html/2404.02882v1)

v1 §§2.1–2.5/Fig.1、§4/Figs.3–4 与 Table 2：片内仍作局部 causal attention；片间前向读取并转发累计 `KᵀV`，有衰减的情形还受递推定义限制，反向沿逆序传播来自后段的状态梯度。§2.3 每 rank 边界有效载荷随 batch 和 head 维度、不随段 token 数，而链深、GPU 重叠、梯度与其他 collectives 仍有代价。128×A100 80GB 的 1B TNL 路径在 FSDP 为 4096K 容量而 DDP 为 2048K，不能用作同长度净加速；0.4B Linear Transformer/TNL 在 Pile、固定训练步的 loss 对照不证明任意实现逐位或长程泛化等价。

Ch36 新段只采用可相加、因果的 P2P 状态，保留全量 KV 对照、线性 attention 的形状条件、反向和真实成本。作者对主会话实际写入做 POST：读取了新段、前邻对角仿射分支和后邻 LASP-2 并行 AllGather，在 v1 §2/Fig.1 所支持的前向前缀、反向后续梯度和关键路径限制上相符；没有把线性摘要写成 softmax 正确性，也未添加重复尾注。

### [On the Scalability of Diffusion-based Text-to-Image Generation](https://arxiv.org/html/2404.02883v1)

v1 §§3.2–3.4、§§4–5：固定 VAE、文本编码、数据和训练设置比较 UNet 与重新配到同设置的 Transformer；以后者对照不拿原 PixArt 的不同 tokenizer/encoder 直接同表归因。不同层位/深宽及 caption 密度改变对齐结果，内部数据、评价器与构型限定了曲面。不将固定 FID 下的 SKU 数字搬成所有 guided sampling 的效率定律。

### [ChatGLM-Math: Improving Math Problem-Solving with a Self-Critique Pipeline](https://arxiv.org/html/2404.02893v1)

v1 §§3–4、§6/Table 4、§7：先用 critic 判别候选给拒绝采样 SFT，再从其产物采样做同题偏好，训练另含正样本 SFT；学术与场景题上的数据组合消融说明不能只拿固定数学题分数估计真实问法。自动评分、论文自报或外部榜单、一次 greedy 路径的口径不同；不采用“部署中已实现”等价于公开测量。

### [MEGAVERSE v2](https://arxiv.org/html/2311.07463v2)

以前公开的 [v1](https://arxiv.org/abs/2311.07463v1)不动；v2 的关键是 §3.2、§5、§7/A.6：模型和两种多模态任务的比较扩大，同时对公开/不透明训练输入使用不同污染诊断。补完/相似的信号只表明可疑，训练混合不可见、翻译和数据公开程度改变识别力，不能推出任一模型有确定训练重合，更不能以修订榜位作完整多语言能力因果证据。

### [Gemini: A Family of Highly Capable Multimodal Models v2](https://arxiv.org/pdf/2312.11805v2)

[v1](https://arxiv.org/pdf/2312.11805v1) §6 面向负责部署，v2 目录和正文增加单列的 §6 Post-Training Models。仅核 v2 §§6.1–6.4、Fig.7，以及 §6.5.2 / Fig.8 的工具循环边界：应用/API 对应独立交付变体，SFT、反馈造 RM 与 RLHF 分段；应用外层编排、工具结果和回复处理不能归给同一组模型权重。证据是厂商流程和受限内部评价，不证明配方可复现、每个机制的独立因果、跨渠道版本相同或现实部署安全；未读该修订中的不可分风险评测。

### [MeanCache v2](https://arxiv.org/html/2403.02694v2)

[v1 的日报](../../03/07/README.md)保留旧日期。v2 §2、§4.1.2/4.1.4、§5.3–5.5 把本地同用户复用空间定量化（作者 20 人、约 27K 查询），并分开相似阈值、PCA 储存和误命中分类；约 31% 是作者标尺下的相似比例，不是正确可复用或真实命中率。原始文本不集中仍不授联邦更新的隐私保证，未核实真实端到端 latency/SLO，不适用跨用户复用。

### [StateFlow v2](https://arxiv.org/html/2403.11322v2)

[v1](https://arxiv.org/abs/2403.11322v1)已公开状态机分相位；v2 §3.1、§4.2/Table 3 及 Appendix B 在 ALFWorld 文本交互增加环境对照，支持固定状态结构下分开 process grounding、局部 action 与可选迭代反馈。与 ReAct/多代理的 prompts、调用和构造预算不等；摘要的费用倍率与正文对照写法不同，故只采该受限实验中调用费用改善方向，不采倍率或迁移、自治安全结论。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- Qwen 32B 的 [Base 分词器提交](https://huggingface.co/Qwen/Qwen1.5-32B/commit/f6a7044caa8b012fcccbaeeff0d5e6897a49701a)涉及 tokenizer 配置，且 04-04 与 04-05 的提交不能合成同一事件。需要发布时的公开访问快照、作者带时区公告或公开 visibility/run receipt，同时给出对应 commit 和可见日期；收到后只重开 SRC-QWEN 的 32B 工件，不把现存提交戳当公开日或补入旧 Qwen1.5 技术首发。
- DeepSeek、Moonshot、ERNIE、MiniMax 的当前目录不等于该日历史清单。可接受各官方入口的 2024-04-04 当日快照、带日期的可达 feed，或当日可定位的具名作者原始记录；恢复后只查各行已限定的主题/时段。未将这些受限入口作为“无遗漏”证据。暂停来源只由用户明确解除后重开。
- Seed 需恢复同 2024 查询的论文/博客全语言分页，或官方确认总数是否包含未出现在可见切片的文章、并提供能限定其日期与主线范围的字段。现有尾页不能说明差额均与本日无关；只重开本来源缺量，不重跑已可见条目或 arXiv。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核 14 个每日入口、按需边界及 41 个候选的日期、增量、证据与处置，对照原榜将首公开与 4 个修订分开。OpenAI 的 epoch 产物不证明可恢复 trainer state，希望复用的 Cohere 工具接口也不拥有执行权限；Gemini 补证只取原版比较后实际新增的训练和编排分工。核 MoD 因果路由、LASP 的顺序状态传输、静态和交互式评价的读口；分层抽检低资源分类、机器人领域编排、安全信号及相邻发布，原宽榜不作逐篇审阅。`apr05_v3` 对照 v1 和 Ch36 实际段完成写后核验，前缀、反向状态梯度与 LASP-2 拓扑的前后衔接一致。V3、链接、空白检查通过，受阻原件仍按 §5 隔离。
