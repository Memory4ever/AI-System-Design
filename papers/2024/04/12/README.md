# Daily Research — 2024-04-12

**规范：** V3
**窗口：** 2024-04-11 ～ 2024-04-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:32:00+08:00

## 1. 结论

这一天最值得保留的是两种改变执行依赖的取舍。CQIL 让选定的中间层共读一个入口状态，以改变模型计算图换更短的单 token 关键路径；Superposition Prompting 则改变同一批检索文档的可见关系，先分别评估证据，再决定哪些可以合读。前者不等价于原模型的层内并行，后者在剪枝时可能丢掉只有联合阅读才看得出价值的证据。这两点分别已进入 Ch44、Ch76。另一个共同提醒来自 RULER、Infini-attention 和 OpenEQA：能接收更长输入、保存固定大小状态、得到一个正确答案，分别不能证明有效利用了历史、可以取回原文或确实看到了环境。

在主题切片和机构去重后留下 44 个材料家族：37 个 arXiv 首次公开正文、1 个官方 benchmark 发布和 6 个重要修订。26 个标准审阅、18 个深入审阅；2 条写入 Books，另有 7 条判为已有覆盖。没有复现代码或 benchmark；未采用当前模型结果反填 2024 年切片。机构目录缺口已按 §5 隔离。

## 2. 来源覆盖

实际查询、停止点、去重和代表性排除见[本日发现记录](../_sources/daily-20240412/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)，按条目日期读取 04-01～04-21 段 | 已检查 | 相邻 04-05、04-14；未见 04-11 相关发布 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[研究/对齐 News 索引](https://www.anthropic.com/news?subjects=alignment)，按 04-11 与主题检索 | 受阻 | 历史目标日目录未恢复，见 §5 |
| SRC-GOOGLE-AI | [Google Research 2024-04](https://research.google/blog/2024/04/)整月旧档；[DeepMind p9](https://deepmind.google/blog/page/9/)四月邻段及按名定点 | 已检查 | 本日 Patchscopes 博客复述窗外原稿；Gemma v2 有独立新评价，见 §4 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 [Blog p8](https://ai.meta.com/blog/?page=8) 04-10～04-15 邻段，读 [04-11 OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/) 和发布件 | 已检查 | OpenEQA 一家族；论文、博客、仓库不重计 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 04-02 Qwen1.5-32B 至 04-16 CodeQwen1.5 | 已检查 | 未见本窗独立事件 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新说明](https://api-docs.deepseek.com/updates/)及 [VL](https://github.com/deepseek-ai/DeepSeek-VL)/[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news) 的邻近发行记录 | 受阻 | 缺目标日可枚举技术档，见 §5 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[作者组织](https://github.com/MoonshotAI)及目标日长上下文/Agent 定点补查 | 受阻 | 未获 04-11 日级技术档，见 §5 |
| SRC-TENCENT-HUNYUAN | 本轮依授权暂停，不访问 | 受阻 | 非访问故障；明确恢复授权后才查，不作覆盖断言 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[GLM 仓库](https://github.com/zai-org/GLM-4)与 [CogView3](https://arxiv.org/abs/2403.05121)身份定点 | 受阻 | 现目录无本日历史切片，见 §5 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)的 2024 后端论文 0/20/40、文章 0/20；按原始日期字段换算北京时间 | 受阻 | 实返 47/52 与 2/31，实返内未见 04-11；差额不可记为零，见 §5 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE)与四月目标日技术定点 | 受阻 | 未恢复当日技术档；季度/备案日期不当技术发布，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)和[第一篇技术报告](https://arxiv.org/abs/2505.07608)的 2025 年发布边界 | 不适用 | 目标日早于此来源 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及[作者组织](https://github.com/MiniMax-AI)，对照 [04-17 abab6.5](https://www.minimax.io/news/abab65-series) | 受阻 | 目标日技术档未恢复，见 §5 |
| SRC-ARXIV | [官方历史榜回放](https://web.archive.org/web/20240411061046id_/https://arxiv.org/list/cs/new)的 12 分类主题切片，从 New 到 Replacements 末尾；按 ID/事件去重 | 已检查 | 37 个本窗首次 arXiv 正文家族、6 个合窗重要修订家族；并非全 CS 审阅 |
| 补检：[定点来源恢复](https://arxiv.org/) | 仅查正式身份、精确正文或同家族更早公开，不把搜索结果作证；无按需发布触发其他队列 | 检索受限 | 机构缺口仍各自隔离于 §5；OpenEQA 已由官方发布和公开提交核实 |

## 3. 候选与判断

日期为北京时间自然日归属；arXiv 用窗口公告榜，新稿证据锁定 v1，修订事件锁定对应历史版本。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Variational Stochastic Gradient Descent for Deep Neural Networks](https://arxiv.org/html/2404.06549v1) | 2024-04-11 | 显式估计随机梯度的不确定性，让同一坐标的历史和本步观测承担不同权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型视觉训练的优化器对照 |
| [Less is More for Improving Automatic Evaluation of Factual Consistency](https://arxiv.org/html/2404.06579v1) | 2024-04-11 | 同一事实性评估器的训练数据，去噪和局部反例增强可优于单纯增加条数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评估器数据配方的受限对照 |
| [GOAT-Bench: A Benchmark for Multi-Modal Lifelong Navigation](https://arxiv.org/html/2404.06609v1) | 2024-04-11 | 把多模态单目标导航改成共享环境状态的连续目标序列，直接检查记忆能否复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真导航条件对照 |
| [FairPair: A Robust Evaluation of Biases in Language Models through Paired Perturbations](https://arxiv.org/html/2404.06619v1) | 2024-04-11 | 同一组别下重新比较对照生成，另估模型重复采样的组内波动；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自然文本偏差的受控评估 |
| [GenCHiP: Generating Robot Policy Code for High-Precision and Contact-Rich Manipulation Tasks](https://arxiv.org/html/2404.06645v1) | 2024-04-11 | 高层语言策略不必生成底层接触控制；以带顺应性与终止条件的受控动作接口交给独立控制器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定装配台、动作接口与位姿条件的对照 |
| [RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/html/2404.06654v1) | 2024-04-11 | 固定最大输入只保可接收，改变长度和检索、追踪、汇聚、问答才能测有效利用；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [正文](../../../../books/part-02-model/22-long-context.md#生产评估不能只看最大长度) |
| [Efficient Denoising using Score Embedding in Score-based Diffusion Models](https://arxiv.org/html/2404.06661v1) | 2024-04-11 | 把部分 score 估计前移到显式数值求解，为训练节省与外部预处理成本划界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小图像扩散的有条件替代流程 |
| [CulturalTeaming: AI-Assisted Interactive Red-Teaming for Challenging LLMs' (Lack of) Multicultural Knowledge](https://arxiv.org/html/2404.06664v1) | 2024-04-11 | 把文化情境交给人提出，以模型提示辅助挖掘评价盲区，比较辅助程度影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文化知识评估的人机分工案例 |
| [SafeGen: Mitigating Unsafe Content Generation in Text-to-Image Models](https://arxiv.org/html/2404.06666v1) | 2024-04-11 | 提示与输出过滤以外，检验生成器内部表示干预能否补充防护而保留正常质量；2 + 1 + 2 = 5 | 深入完成 | 仅报告：特定模型、检测器与数据下的防御证据 |
| [CoVoMix: Advancing Zero-Shot Speech Generation for Human-like Multi-talker Conversations](https://arxiv.org/html/2404.06690v1) | 2024-04-11 | 从逐句独立 TTS 切到多说话人语义流与联合声学混合，显式覆盖交叠和轮次；2 + 1 + 2 = 5 | 标准完成 | 仅报告：电话对话语料上的生成对照 |
| [CQIL: Inference Latency Optimization with Concurrent Computation of Quasi-Independent Layers](https://arxiv.org/html/2404.06709v1) | 2024-04-11 | 近似替换可替代中层的层间输入，在多卡缩短同一 token 的依赖链，同时以旁路和微调恢复质量；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) |
| [Transferable and Efficient Non-Factual Content Detection via Probe Training with Offline Consistency Checking](https://arxiv.org/html/2404.06742v1) | 2024-04-11 | 把在线多次采样的自一致性工作移到训练标签阶段，在线只运行探针；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线成本与在线代理误差的局部对照 |
| [Language Generation in the Limit](https://arxiv.org/html/2404.06757v1) | 2024-04-11 | 把每步给出未见合法样本与识别全部语言分开，前者存在而后者不总可能；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md) |
| [Adapting LLaMA Decoder to Vision Transformer](https://arxiv.org/html/2404.06773v1) | 2024-04-11 | 用序列末分类标记与训练阶段的软掩码，检验因果式视觉编码能否承担全局任务；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉编码掩码与训练支持的有限对照 |
| [Not All Contexts Are Equal: Teaching LLMs Credibility-aware Generation](https://arxiv.org/html/2404.06809v1) | 2024-04-11 | 将可信度作为回答的独立条件，区分拿到可信度标签和按其生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拟造上下文冲突与自动可信标注的对照 |
| [Simpler becomes Harder: Do LLMs Exhibit a Coherent Behavior on Simplified Corpora?](https://arxiv.org/html/2404.06838v1) | 2024-04-11 | 在原文与简化文本对上检验分类 label 是否稳定，反证换成易读文本一定无害；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类输入变化的负面实验 |
| [Control-DAG: Constrained Decoding for Non-Autoregressive Directed Acyclic T5 using Weighted Finite State Automata](https://arxiv.org/html/2404.06854v1) | 2024-04-11 | 将非自回归 DAG 路径搜索和词汇、实体与长度约束统一到同一个有限状态问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DA-T5 词法约束与质量/时延对照 |
| [Superposition Prompting: Improving and Accelerating Retrieval-Augmented Generation](https://arxiv.org/html/2404.06910v1) | 2024-04-11 | 以分支和汇合改变文档可见性，独立缓存并评分去留，再让答案消费入选文档；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名) |
| [GraSAME: Injecting Token-Level Structural Information to Pretrained Language Models via Graph-guided Self-Attention Mechanism](https://arxiv.org/html/2404.06911v1) | 2024-04-11 | 不仅序列化三元组，也在 token 层让结构边控制信息交换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：WebNLG 图补充通路的局部证据 |
| [Set-Encoder: Permutation-Invariant Inter-Passage Attention for Listwise Passage Re-Ranking with Cross-Encoders](https://arxiv.org/html/2404.06912v1) | 2024-04-11 | 列表式交互保留段间竞争信息，但令原输入排列不再左右候选分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在受控检索与蒸馏条件下的排序结构 |
| [HRVDA: High-Resolution Visual Document Assistant](https://arxiv.org/html/2404.06918v1) | 2024-04-11 | 把视觉内容筛选与按指令选择的 token 筛选分开，检验高分辨率细节收益能否抵过更多视觉 token；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文档领域和 token 预算的对照 |
| [GoEX: Perspectives and Designs Towards a Runtime for Autonomous LLM Applications](https://arxiv.org/html/2404.06921v1) | 2024-04-11 | 事后确认只有在工具边界可验证可撤销或损失受限时才成立，应先明确 effect 的提交语义；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Accelerating Inference in Large Language Models with a Unified Layer Skipping Strategy](https://arxiv.org/html/2404.06954v1) | 2024-04-11 | 以请求无关、分散的中层省略换可批处理的可预期开销，区别逐请求 early exit；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定预算下的受限裁层对照 |
| [LM Transparency Tool: Interactive Tool for Analyzing Transformer Language Models](https://arxiv.org/html/2404.07004v1) | 2024-04-11 | 为上下游分量构造贡献路径和局部归因，区别直接读一张 attention 图；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可解释诊断工具的有限案例 |
| [Improving Language Model Reasoning with Self-motivated Learning](https://arxiv.org/html/2404.07017v1) | 2024-04-11 | 让同一任务正误答案诱导多条解释，比较答案正确性提供的排序监督与 RL；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部推理任务下的代理奖励 |
| [Groundedness in Retrieval-augmented Long-form Generation: An Empirical Study](https://arxiv.org/html/2404.07060v1) | 2024-04-11 | 把答对与每句可归因分开，进一步区分请求检索证据与预训练语料可找到的相近支持；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Graph Chain-of-Thought: Augmenting Large Language Models by Reasoning on Graphs](https://arxiv.org/html/2404.07103v1) | 2024-04-11 | 按当前图状态做多轮受限读取，而不是把若干候选节点当互相独立文本段；2 + 1 + 2 = 5 | 标准完成 | 仅报告：显式图接口在 GRBench 的条件结果 |
| [From Model-centered to Human-Centered: Revision Distance as a Metric for Text Evaluation in LLMs-based Applications](https://arxiv.org/html/2404.07108v1) | 2024-04-11 | 以可检查的编辑类别补足传统文本相似度难以区分参考组织和论述结构的切片；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模写作评价而非实测用户返工 |
| [Continuous Language Model Interpolation for Dynamic and Controllable Text Generation](https://arxiv.org/html/2404.07117v1) | 2024-04-11 | 以同底模 LoRA 增量的凸组合调节多个输出属性，并直接测属性耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一底模和风格评价下的模型插值 |
| [What needs to go right for an induction head? A mechanistic study of in-context learning circuits and their formation](https://arxiv.org/html/2404.07129v1) | 2024-04-11 | 不只观察两个训练现象同时出现，用训练中干预区分电路哪一部分决定相变；2 + 2 + 3 = 7 | 深入完成 | 仅报告：两层合成模型中的训练干预，不交接通用 LLM 学习因果 |
| [Leave No Context Behind: Efficient Infinite Context Transformers with Infini-attention](https://arxiv.org/html/2404.07143v1) | 2024-04-11 | 局部精确注意力与段间压缩记忆分工，固定状态并不代表远端可逐字访问；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的固定状态读写](../../../../books/part-02-model/22-long-context.md#fixed-state-recall-要分解-transitionconvolution-与-interference) |
| [Scaling Laws for Data Filtering -- Data Curation cannot be Compute Agnostic](https://arxiv.org/html/2404.07177v1) | 2024-04-11 | 数据筛选应与训练曝光和重复成本联合求解；排名可在预算转折后反转；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Move Anything with Layered Scene Diffusion](https://arxiv.org/html/2404.07178v1) | 2024-04-11 | 对同一分层表征的多个布局联合去噪，把对象移动和对象外观一致性绑成两项约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态图像编辑的布局约束 |
| [InstantMesh: Efficient 3D Mesh Generation from a Single Image with Sparse-view Large Reconstruction Models](https://arxiv.org/html/2404.07191v1) | 2024-04-11 | 稀疏视图生成与几何重建分工，让网格可微提取直接受深度/法线监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对象级离线图像到网格证据 |
| [RealmDreamer: Text-Driven 3D Scene Generation with Inpainting and Depth Diffusion](https://arxiv.org/html/2404.07199v1) | 2024-04-11 | 用跨视角补全与深度先验分别约束静态场景的外观和几何；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态前向视角的生成对照 |
| [BRAVE: Broadening the visual encoding of vision-language models](https://arxiv.org/html/2404.07204v1) | 2024-04-11 | 多编码器有互补偏置，合用一个瓶颈采样器能控制进入语言模型的长度，不会免掉编码计算；2 + 2 + 3 = 7 | 深入完成 | 仅报告：多编码器读出选择的模型特定对照 |
| [GoodDrag: Towards Good Practices for Drag Editing with Diffusion Models](https://arxiv.org/html/2404.07206v1) | 2024-04-11 | 把连续拖动引起的偏差分解为分阶段去噪与相对固定特征的运动监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限编辑轨迹的稳定性证据 |
| [OpenEQA: Embodied Question Answering in the Era of Foundation Models](https://open-eqa.github.io/assets/pdfs/paper.pdf) | 2024-04-11 | 把利用已有观察答题、主动获取新观察，以及不看环境的先验基线分开；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [A Generic Shared Attention Mechanism for Various Backbone Neural Networks (v2)](https://arxiv.org/html/2210.16101v2) | 2024-04-11 | 在旧 DIA 上补共享 LSTM 轻量分支及 ViT/扩散条件的对照；重要修订，不重复评分 | 深入完成 | 仅报告：小视觉模型上的扩展证据 |
| [MiniLLM: Knowledge Distillation of Large Language Models (v4)](https://arxiv.org/html/2306.08543v4) | 2024-04-11 | 修订 UnNI 的抽样母体和表中同一列分数，不能跨版比较蒸馏效果；重要修订，不重复评分 | 深入完成 | 仅报告：评价口径纠正 |
| [SALMON: Self-Alignment with Instructable Reward Models (v2)](https://arxiv.org/html/2310.05910v2) | 2024-04-11 | 新加直接评价奖励模型，分离给定原则的偏好判断与受训策略表现；重要修订，不重复评分 | 深入完成 | 仅报告：特定奖励模型和偏好套件的新增对照 |
| [VMamba: Visual State Space Model (v2)](https://arxiv.org/html/2401.10166v2) | 2024-04-11 | 为既有 2D selective scan 增补实现演进、布局与速度/精度代价及扫描路线对照；重要修订，不重复评分 | 深入完成 | 仅报告：视觉骨干在受测实现栈上的工程证据 |
| [Gemma: Open Models Based on Gemini Research and Technology (v2)](https://arxiv.org/html/2403.08295v2) | 2024-04-11 | 在原模型报告中加入 Gemma 1.1 IT 的人评、指令与安全评价，版本身份决定指标解释；重要修订，不重复评分 | 深入完成 | 仅报告：特定 release 的版本和评价事实 |
| [A Large-Scale Exploration of μ-Transfer (v2)](https://arxiv.org/html/2404.05728v2) | 2024-04-11 | 补普通参数化下的 LR sweep 反对照，说明小模型 LR 并非不分参数化就能迁移；重要修订，不重复评分 | 深入完成 | 仅报告：这里是宽度与学习率的实验增量，不是任意 scale 的保证 |

## 4. 证据与知识整合

### [Variational Stochastic Gradient Descent for Deep Neural Networks](https://arxiv.org/html/2404.06549v1)

§3 Algorithm 1 与 §3.3 的固定方差比退化式、§4 Tables 1–2：用随机梯度作为真实梯度的带噪观测，学习更新其精度而不只调固定 EMA 系数；如果训练噪声随步/坐标变化，是否值得另维护噪声状态是一项具体优化器选择。CIFAR100/Tiny ImageNet 在同数据增强、各自网格搜索与三种子下的对照只支持小规模试训；额外张量与逐步运算进入总成本，表 2 仅为 RTX 2080 Ti、CIFAR100 单次迭代，非 LLM 优化器分片、长训或分布式稳定性证据。

### [Less is More for Improving Automatic Evaluation of Factual Consistency](https://arxiv.org/html/2404.06579v1)

§2–3、Tables 2–6、§3.4：以 AlignScore 为对照，修正训练污染、缩小子集并增加实体/数字等最小扰动对。SUMMAC、TRUE、SummEdits、LLMR 的 AUC 改进不等逐项均提升；干净子集和增强并非同一因素。接受结论是先检查标签和可区分反例、再讨论更多数据，不采用测试套件胜率作任意生成评估准确率。

### [GOAT-Bench: A Benchmark for Multi-Modal Lifelong Navigation](https://arxiv.org/html/2404.06609v1)

§3–7、Tables 1–2：在 HM3D 依次给类别、参考图像或语言目标，对照单体 RL、技能链与显式语义地图；分 seen/unseen 并比较子任务和记忆/噪声切片。显式状态在受测设置有助，但导航表示与控制算法都变，且无真实机器人环境、动作保证或跨场景永久记忆。

### [FairPair: A Robust Evaluation of Biases in Language Models through Paired Perturbations](https://arxiv.org/html/2404.06619v1)

§2–4、Table 3、§7：把对照续写投到同一身份组别比较，重复从同一提示采样估计变异基线；样本单元与距离度量影响结果。常见非毒性文本的英语姓名/性别切片不能替代更广的群体、语言和安全评估。多次生成有成本；评分不是判断个体或直接批准产品部署。

### [GenCHiP: Generating Robot Policy Code for High-Precision and Contact-Rich Manipulation Tasks](https://arxiv.org/html/2404.06645v1)

§III–V、Tables I–II：在同类接触装配子任务比较刚性位置动作与受控顺应动作，报告受测成功率；位姿估计和提示的额外信息也改变结果。只采动作接口能保留反馈这一负边界，不外推其他器件、环境或真实安全保证。

### [RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/html/2404.06654v1)

§3–6、Tables 2–3 及 App. B/D/E：四类共 13 项，4K–128K 各长度每任务 500 合成样本，按各模型模板加答案前缀，以目标匹配/召回评估。85.6% 是 Llama2-7B 在 4K 的表内参照；GPT-4、Command-R、Yi-34B、Mixtral 是该 v1 在 32K 仍过线的四个，不是今天的模型排行。简单 needle 接近满分仍可在多步追踪和汇聚失分；Yi 分项受 distractor 和 needle 类型影响。文中开源模型推理配置列 BF16/8×A100/greedy，不借此声称掌握闭源服务硬件；concurrency/SLO 不适用该能力协议。Ch22 已要求按位置/任务分层量有效利用，并把兼容窗口和质量/成本分开；不将合成阈值写成生产标准。

### [Efficient Denoising using Score Embedding in Score-based Diffusion Models](https://arxiv.org/html/2404.06661v1)

§3 Algorithms 1–2、§4 Tables 1–3：数值求解 log-density Fokker–Planck 后，将预估 score 作为特征监督；CIFAR10/CelebA 计时比较 DDPM/DDIM 在若干 SSIM 质量点的去噪。先算 score 也付费，SSIM 不替开放生成质量；不能把几组有限图像计时外推到高分辨率基础模型全训练或服务。

### [CulturalTeaming: AI-Assisted Interactive Red-Teaming for Challenging LLMs' (Lack of) Multicultural Knowledge](https://arxiv.org/html/2404.06664v1)

§2.3、§3 Table 2 与 App. A.2/A.5/A.8：比较工作坊的辅助模式、成题过程与独立模型零样本表现。参与群体、评估问题与 verifier 都受采样约束；找到难题不表示题目代表各文化的常态，也不把模型编造的文化解释变成事实。

### [SafeGen: Mitigating Unsafe Content Generation in Text-to-Image Models](https://arxiv.org/html/2404.06666v1)

按安全信号深入；取 §III–VI、Fig.10/Table IV 的防御侧。模型内部抑制与外部过滤分层，作者用 NudeNet、对齐和正常图像质量比较安全/可用性，并比较与外层措施叠加；检测器漏报、原图样本、目标类别和基座均约束结果。只保防御取舍，不记录诱导样例或绕过方法；不把检测器改善升级为普遍安全保证，也不影响其他独立防护层。

### [CoVoMix: Advancing Zero-Shot Speech Generation for Human-like Multi-talker Conversations](https://arxiv.org/html/2404.06690v1)

§3–6、Table 1/Fig.4/App. A–B：对话文本生成一组各自时间对齐的离散语义流，再联合预测混合声谱；对照独立片段拼接、单流和联合流，轮次/交叠从调后处理变成模型可见的时序变量。客观/听评只对应受测双流电话对话资料；不采任何与复现个体身份相关的接口，不外推多说话人数、任意语种或低延迟流式输出。

### [CQIL: Inference Latency Optimization with Concurrent Computation of Quasi-Independent Layers](https://arxiv.org/html/2404.06709v1)

§3 Fig.2、§4 Algorithm 1/Fig.3、§5 Tables 1–3 与 App. C/E。首尾层比中段对输入替换敏感。组内各层同时读组首激活，部分原注意力中间量旁路传给后层；这是改变依赖和 checkpoint 的近似，既不是对原网络只做调度，也不是删层或在同层做 TP。作者测试 LLaMA-1、8×A100 80 GB/NVLink、batch 1–256 的平均推理时延，最高 LLaMA-33B 局部降幅 48.3%；常用配置做 8K-step LoRA 调整，App. E 的无 LoRA 结果须单列，旁路增加跨卡传输，图 4 的 DeepSpeed 对照还采用相对单卡基线，未披露足以重建完整 prompt/output、服务并发、尾延迟/SLO 的信息。保留未替换层、内层 TP 或原执行图，按质量与全费用决定。 Ch44 已在 FFN 跳过的对照后落正文；写后核对 Eq.3–4 与段落两侧，仅采用更换读状态所换来的并行及不同语义，不写倍率为系统指标。

### [Transferable and Efficient Non-Factual Content Detection via Probe Training with Offline Consistency Checking](https://arxiv.org/html/2404.06742v1)

§3–4、Tables 2–5/Limitations：比较从内部表示检测非事实输出的探针、在线一致性与跨模型分工。多份样本只用于离线标签，不证正确；多种模型和问答集表现不同，随机输出一致也可共同错。迁移需统一模型层/输出协议，并同时记 offline 采样费用；不代替有来源的句级核验。

### [Language Generation in the Limit](https://arxiv.org/html/2404.06757v1)

§2 Theorem 2.1 和 §4–5、§7–8：目标来自已知可数个无限语言之一，成员查询可用，完整正例按任意顺序揭示。证明以逐步有限前缀与候选相容性约束构造一个还未见的目标内元素，经过未知有限时刻持续成立；不能据此得覆盖目标比例、有效终止检测、语言识别或有限样本训练保证。带 prompt 的后续定理还有额外健壮性或 oracle 假设。Ch4 现有有限证据、列表识别与 partial enumeration 限定已分开这三类目标；不转签到 Transformer 实际机制。

### [Adapting LLaMA Decoder to Vision Transformer](https://arxiv.org/html/2404.06773v1)

§3–4、Fig.2/Tables 1–6：末尾分类标记及从软掩码调度到目标掩码改变信息流，对照 hard mask 和增强配置。A100/batch 1024 的图像吞吐与视觉分类/分割设置不等同文本 autoregressive 或 VLM 能力；训练阶段可见性和推理可见性需分别验。

### [Not All Contexts Are Equal: Teaching LLMs Credibility-aware Generation](https://arxiv.org/html/2404.06809v1)

§3–5、Tables 2–3/Fig.3：将片段可信标注及其解释加入训练，在合成冲突、噪声以及开放问答取证场景对照。一些性能差距来自检索/分段和自动标注；gold credibility 不是部署可知。将其视为按证据权限选择的受测分支，不靠自报置信或模型标注签发事实。

### [Simpler becomes Harder: Do LLMs Exhibit a Coherent Behavior on Simplified Corpora?](https://arxiv.org/html/2404.06838v1)

§3–4、Tables 1–2：对照 11 个预训练分类器/提示模型、六数据集/三语言原文与简化对应预测；说明易读不等预测可靠。部分简化可能改变语义、格式或标注解释，不把预测翻转一律归因于某机制；只取防御/回归评估，不复述对抗构造。

### [Control-DAG: Constrained Decoding for Non-Autoregressive Directed Acyclic T5 using Weighted Finite State Automata](https://arxiv.org/html/2404.06854v1)

§3–4、Tables 1–3、§7/App. B：将候选 DAG 与 WFSA 约束组合，比较无约束、束搜索及受限路径；SGD/DART 的实体错误率、生成质量与局部速度并列。无法找到可行路径、词面约束不真等语义，Python 实现与候选图规模也影响开销，不外推普通 AR 推理。

### [Superposition Prompting: Improving and Accelerating Retrieval-Augmented Generation](https://arxiv.org/html/2404.06910v1)

§3.2–3.3 Figs.2–4、§4–5、Table 6/App. A.3/C：共享 preamble，各文档只读自己和祖先，复制 query 在各分支读单文档，用模型分数剪枝，最终只向答案暴露保留路径；这与普通串联 prompt 不是同一信息集，只有图固定后的缓存/并行才不改变该图本身。跨文档组合可能被剪掉，MuSiQue 多轮选择需额外调用，保宽候选/串联联合读作对照。作者 NQ-Open 的 93× 对应理论 compute cycles，不是实测净时延；A100 80 GB 的 PyTorch 中位计时仅 30 次、输出 5 token，整套检索不计入且还有离线缓存存储/加载、重复 query、并行预算。precision/真实并发与生产 SLO 未独立证实。 Ch76 已在常规按分数拼接后落正文；写后核对路径、缓存及联合证据漏失的回退与上下文。

### [GraSAME: Injecting Token-Level Structural Information to Pretrained Language Models via Graph-guided Self-Attention Mechanism](https://arxiv.org/html/2404.06911v1)

§3–5、Tables 1–6：在序列化图的 token 表示上接入图结构聚合及文本自注意力，比较 T5、不同结构实现与预训练；更大图的 BLEU、受限 human preference 都不证明模型输出含所有图事实。预训练与结构转换增加费用，不外推开放知识检索或通用图适配。

### [Set-Encoder: Permutation-Invariant Inter-Passage Attention for Listwise Passage Re-Ranking with Cross-Encoders](https://arxiv.org/html/2404.06912v1)

§3–5、Tables 1–3：段内独立编码对齐 query，通过跨段注意力读上下文，集合重排前后相应候选得分等变（对迭代顺序无依赖），融合 kernel 改善训练容纳段数。TREC DL/TIREx 的 nDCG@10 及蒸馏数据仍有模型规模、语料和算力差异；不把物理实现的任意排列误称 bitwise 保证，也不跳过最终生成验证。

### [HRVDA: High-Resolution Visual Document Assistant](https://arxiv.org/html/2404.06918v1)

§3–4、Tables 2–3：先除内容无关 patch，再让指令决定可见 token，另有高分辨率视觉主干和多阶段文档训练。与 Qwen-VL 的若干阈值计时及不同文档任务分数只支持局部节省/质量取舍；漏掉细字无法事后恢复，保完整高分辨率或可回读原图。

### [GoEX: Perspectives and Designs Towards a Runtime for Autonomous LLM Applications](https://arxiv.org/html/2404.06921v1)

§4.1、§5.2–5.3/Figs.3–4、§6.1：单一事务系统能在提交前检查并 rollback；跨系统的反向操作只是一种补偿，回到测试副本初态也不保证未对外发送通知或未被其他事务消费。另需运行时合并授权范围、真实 postcondition 与人审。论文是设计/原型而非安全形式证明、线上业务结果或任意行为批准；不可逆 effect 保 pre-effect 硬确认。Ch81 的恢复分支、补偿不可擦除历史和高风险明确确认已承载。

### [Accelerating Inference in Large Language Models with a Unified Layer Skipping Strategy](https://arxiv.org/html/2404.06954v1)

§3 Algorithm 1、§4–5 Tables 3–6：按目标速度定义固定跳层集合，保留首尾，比较 baseline、连续或动态策略；BLOOMZ-7B 的 WMT-22 表仅覆盖 batch 1/2/8。层被删会改模型输出；同样可做批处理和 KV 缓存不等相同质量，原文 target speedup 不代真实 tokens/s 或线上 SLO。

### [LM Transparency Tool: Interactive Tool for Analyzing Transformer Language Models](https://arxiv.org/html/2404.07004v1)

§2–4 的信息流、head/FFN 归因与示例：按各残差部件对预测的作用找到可追踪子路径，适合提出干预线索；示例不是可验证穷尽的因果图，也无跨模型覆盖率/运行成本基线。真正功能归因仍需明确反事实和控制。

### [Improving Language Model Reasoning with Self-motivated Learning](https://arxiv.org/html/2404.07017v1)

§2–3、Tables 4–7：用正误答案得到候选 rationale，训练排序奖励并对 LLaMA2-7B 做相应 RL；同一题型也有持平/较弱切片，训练语料与比较模型不同。正确答案是对 rationale 的弱代理，不能证明中间步忠实；采样、教师和奖励模型应计入训练成本。

### [Groundedness in Retrieval-augmented Long-form Generation: An Empirical Study](https://arxiv.org/html/2404.07060v1)

§3.2–3.4、§4 Figs.1–3、§5–6：三个长问答数据集、四个模型系列；句级 grounding 代理对检索上下文及从可访问训练语料检出的文档分开判定，题级部分匹配却仍可有不受两者支持的句子。不满足代理或搜索漏召回不等已证假，不以训练语料找到文档证明此次生成真实依赖，也不外推闭源训练数据可回溯。Ch76 已有 `D_K/E/C` 与 reader 逐 claim 支持的分解，保留精确证据、人工高风险核验而不重写同一节。

### [Graph Chain-of-Thought: Augmenting Large Language Models by Reasoning on Graphs](https://arxiv.org/html/2404.07103v1)

§4–5 Tables 2–4/Fig.4：对照 text RAG、固定 Graph RAG 与用图交互器逐步读节点/边的版本，1,740 问题来自十图、以模板为主。变化还包括检索与交互预算，不授任意图正确性；图可能漏边或过时，保最终与权威原文对账。

### [From Model-centered to Human-Centered: Revision Distance as a Metric for Text Evaluation in LLMs-based Applications](https://arxiv.org/html/2404.07108v1)

§3–4、Table 3/App. C Table 5：比较自动生成的修改类别、传统相似分数与人工偏好；20 个选定学术段落/五位专家，小规模相关不能替真实编辑工作量或独立随机样本。GPT-4 既提出编辑又左右分数，改变 judge 可能改口径，保人类独立复核。

### [Continuous Language Model Interpolation for Dynamic and Controllable Text Generation](https://arxiv.org/html/2404.07117v1)

§2–4、Figs.2–4：固定多个 LoRA 锚点，分别测单轴插值和多轴混合。选定属性有近单调趋势，也存在互扰；分类器分数和训练域不能证明任意权重插值可控、能力不变或安全。保同基座/参数身份和每个属性及原任务的分开回归。

### [What needs to go right for an induction head? A mechanistic study of in-context learning circuits and their formation](https://arxiv.org/html/2404.07129v1)

§2–3 Figs.3–5、App. F/H/I：两层小 Transformer 学合成序列，对训练期间的注意力/连接做 clamping；复合匹配、匹配-复制与其他子电路的协作不同于训练后冻结点作归因。各 head 有冗余与不同错误，App. H 的残差拟合有支持也有反对、不能定论，App. I 仅在少量种子测试；小模型 loss plateau 是限定现象，不是所有自然语言 ICL 或相变的因果解释。

### [Leave No Context Behind: Efficient Infinite Context Transformers with Infini-attention](https://arxiv.org/html/2404.07143v1)

§2、§3 Tables 1–4/App. A：在写入当前段之前，从历史矩阵和归一累积量读取；与本段 softmax 输出过按 head 学习的门，随后写入累加/误差更新，状态可以不随段数线性增长，但处理更多段仍有计算。1B 先做 4K continued pretrain、再 5K passkey 任务微调，测试至 1M；8B 的 BookSum 是另一预训练/微调协议，500K 评测不是通用记忆。有限目标、不同配方与额外训练不能推出任意长度无损，未测 serving SLO。Ch22 现有压缩/显式历史边界和后续受限反证已承载，保必要时精确原文取证。

### [Scaling Laws for Data Filtering -- Data Curation cannot be Compute Agnostic](https://arxiv.org/html/2404.07177v1)

§3–6 Figs.3–5/Eq.3 与 App. C/A.5–A.7 的混合拟合边界：以 DataComp 128M 图文池、CLIP/T-MARS score 分桶，按曝光次数对比；CLIP 过滤 10–20% 对 40% 的相对关系在受测 32M→640M 反转，后者是 samples seen 预算口径，不是报告的硬件 FLOPs。单桶质量参数、重复衰减与跨桶交互用于外推配比，并以持出的混合训练校验；拟合对初始化、score proxy、重复样本和特定对比目标敏感，不能按曲线直接选任意语言数据或声称一般最优。先做同基座预算匹配的小试训；拥挤、总费或 held-out 结果不足时保较宽候选/基线。 Ch27 的数据配比要求按模型、token budget 与评价联动，在数据复用段保留质量—重复—净成本边界；DataComp 的拟合参数与拐点作为报告例证，不作为通用教程参数。

### [Move Anything with Layered Scene Diffusion](https://arxiv.org/html/2404.07178v1)

§3–4、Tables 1–4：用多个布局的联合 denoise 优化共享 layer，移动后可重渲染，控制实验与原图移动消融支持局部空间操作。编辑响应与初次层表示优化不共计，遮挡拆分、层表示和视觉一致性不是持久三维身份。

### [InstantMesh: Efficient 3D Mesh Generation from a Single Image with Sparse-view Large Reconstruction Models](https://arxiv.org/html/2404.07191v1)

§3–4 Figs.2–4、Tables 1–4：同单图先由多视图模型补六帧，再稀疏重建，其中可微等值面替代只对体渲染优化；GSO/OmniObject3D 的视角协议、有效裁剪和纹理/几何指标各异。合成帧不是真实补观测，时间含义随渲染与提取配置变化，不外推精确场景或实时环境模型。

### [RealmDreamer: Text-Driven 3D Scene Generation with Inpainting and Depth Diffusion](https://arxiv.org/html/2404.07199v1)

§4.2–4.3、§5.5 Fig.8 与 Tables 1–2：同一个 3D Gaussian 状态同时写入跨视角图像补全与深度约束，分别移除时，一种出现高方差梯度/无结构点云，另一种反映外观可以对上而几何仍错。这使逐图像对齐与可用几何必须分开验收；不能从质量分或用户偏好推出真实或背面几何，更未测 action-conditioned dynamics。每场景数小时优化不等 feed-forward 生成。

### [BRAVE: Broadening the visual encoding of vision-language models](https://arxiv.org/html/2404.07204v1)

§2–3、§4.4 Tables 5–7/Fig.5、§6：分别测冻结视觉 encoder 的任务切片；以共享投影后的 MEQ-Former 联合采样，比较每 encoder 配各自 Q-Former 后拼入同一个 FlanT5-XL 的方案。移掉少量 encoder 在两个任务上有限退化，部分 encoder/dropout 的反侧不支持通用任务最优；注意力分配不是唯一因果。共同训练资料、视觉分辨率、LM 微调、全部 encoder forward 和 resampler 均付费；现接口不会先免掉无关 encoder，基线仍需单 encoder 和逐任务验收。

### [GoodDrag: Towards Good Practices for Drag Editing with Diffusion Models](https://arxiv.org/html/2404.07206v1)

§3.3–3.4、§5 Algorithm 1、Tables 1–2、Figs.12–14：编辑扰动在同一个时刻集中叠加时，仅末段去噪不足；分段交错则改变了何时纠偏。每步向上一步特征拟合也会累积误差，固定初始特征可减漂移，却扩大匹配距离并可能使拖动不动；需要更多优化步，原文比较不是等 compute。Drag100 DAI、Gemini 评分及人评依赖点/掩码，支持局部反馈/锚点边界，不授通用对象身份或端到端净速。

### [OpenEQA: Embodied Question Answering in the Era of Foundation Models](https://open-eqa.github.io/assets/pdfs/paper.pdf)

[Meta 当日发布](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/)链接的作者稿 §2.1–2.4、§3.2–3.4、§4–5 Table 2/Fig.5：已有视频的 EM-EQA 与主动探索的 A-EQA 用不同观察获取合同；人类问答和 LLM-Match 是评估口径。Table 2 GPT-4V 在 EM-EQA 55.3、在随机 184 问的 A-EQA 41.8，人物基准分别 86.8 和 85.1；作者引言综合值不是同一个列。文本盲答 GPT-4 在 EM-EQA 仍 33.5，部分空间题甚至接近 VLM；长、几乎穷尽的探索又可能增加问题无关帧。只支持受测材料的观察设计与盲答基线，不证明任意房间、真实机器人控制或 Agent action 可安全自动执行。 Ch26 的补观察段已区分证据是否足够、选择补观察与消费新视角，并明确 OpenEQA 判分不能替真实闭环；盲基线数据留报告。

### [A Generic Shared Attention Mechanism for Various Backbone Neural Networks (v2)](https://arxiv.org/html/2210.16101v2)

v1 §IV–V 已有跨层参数复用，官方总页的与 1905.10671 文字重叠说明不能当新方法。v2 §III-C/D、§IV-A/B Fig.8 加强轻量参数分支和 UViT/CIFAR10 生成的 FID 证据。新增特定条件证据，不把原复用操作重新首发，不将参数节省当状态/执行时间保证；排除与项目暂缓的医学领域部分。

### [MiniLLM: Knowledge Distillation of Large Language Models (v4)](https://arxiv.org/html/2306.08543v4)

[03-01 的 v2](../../03/01/README.md) 已审的反向 KL 增量不重审。对读 v3/v4 §3.1 与 Table 1 受影响列：v3 写 60K core set，v4 从 core 随机抽取 10K 后再按目标长度切片，GPT-2 教师 UnNI ROUGE-L 34.9→31.8；这一变化不能归因模型训练。只保表/抽样协议变更，不用于改旧候选归属或推翻原方法；未披露足以逐样本重构本次抽样的身份。

### [SALMON: Self-Alignment with Instructable Reward Models (v2)](https://arxiv.org/html/2310.05910v2)

v2 Appendix D 的 Anthropic Helpful/Harmless/Adversarial 偏好对直接考查 reward model，原方法 §3 的原则条件化及 PPO 训练已在 v1；Appendix E 的挑选样例只作补充。新表分开评价奖励与策略，不认证换原则仍可靠、偏好标签等于真实安全或模型自身可取代独评。

### [VMamba: Visual State Space Model (v2)](https://arxiv.org/html/2401.10166v2)

v1 已有 2D scan。v2 §§3.2–3.3/4.3/5.4 与 Tables 4–5 把跨方向 scan 与 kernel/layout、dtype 演进拆开；在 PyTorch 2.0、batch 32 下不同图像尺寸的吞吐及同为 Triton 的 scan 对照显示多方向模型能力不能由速度单独解释。称 V0–V3 的原文是开发实现细目，不是 arXiv revision。级联路线需要更多跨维搬运/顺序工作，文本 LLM 或通用 state-space kernel 未被此稿复现。

### [Gemma: Open Models Based on Gemini Research and Technology (v2)](https://arxiv.org/html/2403.08295v2)

对读 v1/v2 §6.1、§6.2 与安全评估 Tables 5/8：新增 Gemma 1.1 IT 2B/7B 横向人类偏好/指令与 safety 切片（相对受测 Mistral 7B v0.2 指令模型或其他基线），人评列有分歧/并列与区间。不是复发初代权重、并非当前 v4；训练改动、judge、人群和任务没有由该表完全隔离，不用一个平均值证明后训练机理或安全保证。

### [A Large-Scale Exploration of μ-Transfer (v2)](https://arxiv.org/html/2404.05728v2)

v2 新 §4.5/Table 3，固定目标损失对照的 SP 在宽度 128/512/2048 最佳网格 LR 分别为 2^-6、2^-8、2^-10；相邻表中的 10B sweep 在 v1 已有，不算 v2 新发现。主要比较 C4/T5 tokenizer、不同宽度、TPU/FSDP；网格粗、较宽 sweep 有不稳，μP 也受可训 norm gain 的 LR 缩放与 batch 约束。只收对照增强，不预签任意深度或 optimizer 的低成本迁移。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。上述相邻记录和有界官方域补检没有恢复可枚举的目标日目录。可接受替代件是带目标日期并能定位同窗技术正文的官方发布索引、归档快照、原论文或作者版本公告。获得后只定点重开该行与受影响候选，不重新扫全月。

- [SRC-ANTHROPIC](https://www.anthropic.com/research)：Research／Alignment 索引未恢复到 2024-04-11；定点重开 04-11 的 Claude、训练、Agent 及可靠性研究入口。
- [SRC-DEEPSEEK](https://api-docs.deepseek.com/updates/)：公开版本邻档只有已辨识的 03 月 VL 与 05 月 V2 等；重开目标日的官方模型、算法、训练/推理技术档，不以产品或备案旁证代论文。
- [SRC-MOONSHOT](https://platform.kimi.com/blog)：目前可见博客/项目组织切片缺目标日；重开 04-11 长上下文、模型或 Agent 的具名技术原文。
- [SRC-ZAI](https://www.zhipuai.cn/zh/research)：当前 Research 和发布档未还原目标日；重开 04-11 GLM 架构、训练、推理或多模态技术条目。
- [SRC-BYTEDANCE-SEED 的 2024 论文分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)已到声明末页但分别缺 5 和 29 条身份、日期；只在收到含缺失目标日切片的官方分页原件或具名同日原件后重开。
- [SRC-BAIDU-ERNIE](https://ernie.baidu.com/blog/zh/)：季度结果无法定位 04-11 技术档；重开窗口内的 ERNIE 正文或作者发布件。
- [SRC-MINIMAX](https://www.minimax.io/blog)：能确认 04-17 abab6.5 线索但未见合窗历史档；重开 04-11 基础模型、多模态、长上下文或 Agent 的原始技术件。

SRC-TENCENT-HUNYUAN 仍按已有授权暂停，未访问或用等价入口替代；不视为访问故障、不自行重开。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对 284／33／214 公告三组范围、44 项的日期与各项对应证据（36 New、1 首公开 Cross-list、6 重要 Replacement、1 官方 OpenEQA 发布），并分层抽检范围外任务、无设计差异的算法复用、重要修订和撤回/安全信号的排除；不把邻接列表当完整日目录。对 Seed 原返回重算东八区日期与停止 token，修正相邻目录日期和 47/52＋2/31 缺口状态，未改保留候选的日期。OpenEQA 以 Meta 04-11 发布和当日具名材料为准，不合并另一版评价人口。CQIL 改变的是模型依赖，不从近似并行推出不变语义；Superposition 只在可见图既定时正确复用 KV，剪枝可能掉跨文档证据。Ch44、Ch76 实际写入由非写入者 `apr12_v3` 对照各精确论文和邻段复核。V3、相对链接、Markdown 和空白检查通过。未复现 benchmark。
