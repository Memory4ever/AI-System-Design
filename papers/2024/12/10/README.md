# Daily Research — 2024-12-10

**规范：** V3
**窗口：** 2024-12-09 ～ 2024-12-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:30:36+08:00

## 1. 结论

同一天的三条线索提醒我们不要把代理指标当成最终证据：事实回读正确还要测试新配对能否复用组合机制；低位表示节省的可能是 TP 的线上字节而不是 GEMM 计算；视频发布的来源标签既不等于放行检查，也不证明画面符合物理规律。

本窗 52 个候选家族，其中 1 个 Sora 发布/card 家族、42 篇首次 arXiv 原文、9 项重要修订。作者完成 35 项标准审阅、17 项深入审阅（含防御评价、设计反证及修订例外）；没有执行代码或复现实验。两处 Books 增量已落盘：Ch8 补受控顺序/权重移植对照，Ch49 补两阶段 TP 激活载荷压缩。独立终审与隔离历史来源缺口见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)，只取北京时间 12-09；六条中 Sora release/card 同族入选，三篇艺术创作例与一篇产品使用指南不重复。 | 已检查 | 未披 Sora Turbo 相对二月预览的可比训练与推理量测。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[新闻](https://www.anthropic.com/news?subjects=alignment)，沿 12-12 elections→12-03 Trainium/蒸馏事件，并查主题/日期。 | 已检查 | 无具名当日技术事件；不推断全公司。 |
| SRC-GOOGLE-AI | [DeepMind 目录页 3](https://deepmind.google/research/publications/page/3/)的 12-10→12-04、[Google Research 2024](https://research.google/blog/2024/) 12-10→12-04 段；12-09 量子纠错越出主线；DeepMind LTS 归并 arXiv #335 排除。 | 已检查 | 无。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 [FAIR 页 11](https://ai.meta.com/global_search/?page=11) 12-12→12-11→12-10→12-09→11-20；[Discrete Flow Matching](https://ai.meta.com/research/publications/discrete-flow-matching/) 12-09 是早稿收录；Llama 3.3 具名发布在北京 12-07。 | 已检查 | 仅覆盖指定主题，不外推未公开事件。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)，QwQ 11-28→QVQ 12-25 的有界目录，无 12-09 模型/架构项。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 09-05→12-10 与 [DeepSeek-V2.5-1210 官方发布](https://www.deepseek.com/news/v2-5-final/)；下个有日期的相关事件是 12-10。 | 已检查 | 日志不覆盖未公开研究。 |
| SRC-MOONSHOT | [Kimi 平台历史日志](https://platform.kimi.com/blog/posts/changelog)的 12-02→2025-01-13 段与 [MoonshotAI](https://github.com/MoonshotAI)主题/定日补检。 | 已检查 | 未找到窗内具名新增长上下文/Agent 技术材料。 |
| SRC-TENCENT-HUNYUAN | 用户范围暂停；不查询源、替代入口或不可分材料。 | 受阻 | 用户授权范围保留；只有解除暂停才重开，不记零结果。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，再读[技术公告](https://www.zhipuai.cn/en/news?tab=2)与[官方发布说明](https://docs.z.ai/release-notes/new-released)并限域定日。 | 受阻 | 现有目录不能闭合 2024-12-09 Research/新增技术正文。 |
| SRC-BYTEDANCE-SEED | [论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) p0 前后 12-19→12-08，已越窗；[博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 12-12→10-11，p20 无条。 | 已检查 | 12-08 的 MaskBit 是 Seed 目录标签，不替代精确修订公告。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)和[千帆 2024-12 日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 12-10→12-05，12-09 的 SDK 调用支持关闭。 | 已检查 | SDK 增加 API 入口没有证明推理引擎设计改变。 |
| SRC-XIAOMI-MIMO | [小米官方披露第 11 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：首个 MiMo 开源推理模型为 2025-04。 | 不适用 | 只就 MiMo 此源。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Research](https://agent.minimax.io/docs/techblog)与官方域定日查询。 | 受阻 | 无法恢复 2024-12-09 研究档。 |
| SRC-ARXIV | [当日官方回放](https://web.archive.org/web/20241209025530id_/https://arxiv.org/list/cs/new) New #1–376 / Cross #377–417 / Replacement #418–683，按 12 类主线词/定位筛并补主题标题，具体入窗、排除与修订见[发现记录](../_sources/daily-20241210/DISCOVERY.md)。 | 已检查 | 683 是回放宽榜条目，不是待全文审或有效论文总数。 |
| SRC-OPENREVIEW | 只定点核 arXiv #186 [Neuro-Symbolic](https://openreview.net/forum?id=CIcMZGLyZW) 与 #355 [WaveToken](https://openreview.net/forum?id=D9liZ0D8z8) 的早稿身份/公开时刻。本窗是后续 arXiv 收录，不另计。 | 已检查 | 具名暂停记录不查询、不反推、不走镜像；未扫会议批次。 |
| 表外：[NeurIPS](https://papers.nips.cc/paper_files/paper/2024/hash/29d319f7c1513c9ecd81d3a6e9632a6e-Abstract-Conference.html) | 仅定点验证 #186 的同家族归并。 | 已检查 | 无。 |
| 表外：[xAI Aurora](https://x.ai/news/grok-image-generation-release) | 原刊日期 12-09（无时区），公开发布正文只披露了交错图文 AR MoE 与产品铺开，未披露可归因量测或新机制足够细节，关闭贡献。 | 已检查 | 不依据原刊日期断定北京首次发布日。 |
| 表外：[Apollo Research](https://www.apolloresearch.ai/science/frontier-models-are-capable-of-incontext-scheming) | arXiv #248 题摘信号定点核作者原件，12-05 同核心正文已公开，不重复；只核日期与防御评估目的。 | 已检查 | 不采用能复现不当行为的材料。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sora Turbo 发布与 System Card](https://openai.com/index/sora-system-card/) | 2024-12-09 | 从闭门原型转成带多入口编辑的服务，分开验证放行、产物风险与可追溯性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [MAG-V: A Multi-Agent Framework for Synthetic Data Generation and Verification](https://arxiv.org/html/2412.04494v1) | 2024-12-09 | 用回答反推等义查询，比对工具与参数轨迹，而非只用 LLM judge 判断最终答案；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限轨迹一致性代理 |
| [Multi-Bin Batching for Increasing LLM Inference Throughput](https://arxiv.org/html/2412.04504v1) | 2024-12-09 | 不可补员的固定同步批按预估服务时间组批，收窄批内 max，但要重新付凑批等待；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同步满批模型和低负载反侧 |
| [MageBench: Bridging Large Multimodal Models to Agents](https://arxiv.org/html/2412.04531v1) | 2024-12-09 | 强制行动后消化新画面再决策，分开感知、解析、规划和环境结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三个受限环境 |
| [Understanding Hidden Computations in Chain-of-Thought Reasoning](https://arxiv.org/html/2412.04537v1) | 2024-12-09 | 用逐层 logit lens 测 filler 位置中可读的 3SUM 中间量，把可解码性与外显 CoT 分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小合成任务的读出证据 |
| [Towards Performance-Aware Allocation for Accelerated Machine Learning on GPU-SSD Systems](https://arxiv.org/html/2412.04569v1) | 2024-12-09 | 从 GPU 请求侧延伸到 SSD die/plane 与子页分配，区分 I/O 并发和地址放大；2 + 1 + 2 = 5 | 标准完成 | 仅报告：设备模拟与采样轨迹 |
| [Extractive Structures Learned in Pretraining Enable Generalization on Finetuned Facts](https://arxiv.org/html/2412.04614v1) | 2024-12-09 | 固定合成名称和配对，改变事实/蕴含顺序与只移植后段权重，区分记忆结论和复用组合方式；3 + 2 + 2 = 7 | 深入完成 | 整合：WORLDVIEW-LLM-INTELLIGENCE [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#记住两个事实不等于学会组合它们) |
| [Assessing and Learning Alignment of Unimodal Vision and Language Models](https://arxiv.org/html/2412.04616v1) | 2024-12-09 | 用对齐 probe 比较单模态表示几何与少配对数据的冻结 encoder 转接；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定 encoder 与配对数据协议 |
| [BigDocs: An Open and Permissively-Licensed Dataset for Training Multimodal Models on Document and Code Tasks](https://arxiv.org/html/2412.04626v1) | 2024-12-09 | 把许可筛选、来源元数据和训练/基准结构一起纳入文档多模态数据流水线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据与评测可复查的案例 |
| [One Communication Round is All It Needs for Federated Fine-Tuning Foundation Models](https://arxiv.org/html/2412.04650v1) | 2024-12-09 | 验证预训练底座的本地增量能否先独立完成、最后只聚合一次，节省反复通信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定数据拆分与任务/规模 |
| [Cross-Self KV Cache Pruning for Efficient Vision-Language Inference](https://arxiv.org/html/2412.04652v1) | 2024-12-09 | 相同 key 按同模态和跨模态 query 分开打分，另处理删掉条目后的归一变化；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；仅保本文局部观察 |
| [Diffusion-Augmented Coreset Expansion for Scalable Dataset Distillation](https://arxiv.org/html/2412.04668v1) | 2024-12-09 | 分开可传输的图像 patch、生成 seed 和固定 teacher 标签，训练端再现解码样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：蒸馏数据的存储/生成互换 |
| [Superpixel Tokenization for Vision Transformers: Preserving Semantic Integrity in Visual Tokens](https://arxiv.org/html/2412.04680v1) | 2024-12-09 | 用不规则区域而非统一网格定义视觉 token，比较区域完整性与聚合损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 ViT 编码侧取舍 |
| [Smoothie: Label Free Language Model Routing](https://arxiv.org/html/2412.04692v1) | 2024-12-09 | 用多模型回答嵌入之间的一致结构估样本质量，降低打标签压力但增加读出依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选输出/邻域预计算受限 |
| [Privacy-Preserving Retrieval Augmented Generation with Differential Privacy](https://arxiv.org/html/2412.04697v1) | 2024-12-09 | 生成时仅对需要私有证据的 token 动用私有投票，公有生成填充其余位置；2 + 2 + 2 = 6 | 深入完成 | 仅报告：明确邻接关系与任务预算的私有 RAG |
| [Transformers Struggle to Learn to Search](https://arxiv.org/html/2412.04703v1) | 2024-12-09 | 用均衡 lookahead 的 DAG 分布区分能写进模型的可达算法，与参数规模或 CoT 能否学到它；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：WORLDVIEW-LLM-INTELLIGENCE [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验) |
| [Addressing Attribute Leakages in Diffusion-based Image Editing without Training](https://arxiv.org/html/2412.04715v1) | 2024-12-09 | 分开文本串扰、区域内属性互换及区域外背景泄漏，用不同控制修复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定扩散编辑器与掩码条件 |
| [Espresso: High Compression For Rich Extraction From Videos for Your Vision-Language Model](https://arxiv.org/html/2412.04729v1) | 2024-12-09 | 固定视觉编码器的输出后区分帧内压缩与连续帧的时域合并，检验更多帧是否只是把 token 推爆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：EgoSchema 与 projector 对照 |
| [Ltri-LLM: Streaming Long Context Inference for LLMs with Training-Free Dynamic Triangular Attention Pattern](https://arxiv.org/html/2412.04757v1) | 2024-12-09 | 用局部 attention 图提出变长语义 span 而非固定块作为 GPU 热 KV/冷历史检索的单元；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练外的可变历史索引 |
| [REGENT: A Retrieval-Augmented Generalist Agent That Can Act In-Context in New Environments](https://arxiv.org/html/2412.04759v1) | 2024-12-09 | 按离示例状态的距离，在最近专家动作与 Transformer 提议之间显式插值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有专家演示的测试环境 |
| [Direct Quantized Training of Language Models with Stochastic Rounding](https://arxiv.org/html/2412.04787v1) | 2024-12-09 | 去掉跨 step 的高精度 master weight 时，概率舍入保留亚网格更新的局部期望；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-PRETRAINING [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [GUIDE: A Global Unified Inference Engine for Deploying Large Language Models in Heterogeneous Environments](https://arxiv.org/html/2412.04788v1) | 2024-12-09 | 用模型、设备内核 profile 与并行模拟估选型，量化跨框架可移植预测的残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选排序/测量反侧 |
| [LiFT: Leveraging Human Feedback for Text-to-Video Model Alignment](https://arxiv.org/html/2412.04814v1) | 2024-12-09 | 把带理由的多维人评转成视频 critic，并比较加权全样本与只训高分样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限训练及人评协议 |
| [UniMLVG: Unified Framework for Multi-view Long Video Generation with Comprehensive Control Capabilities for Autonomous Driving](https://arxiv.org/html/2412.04842v1) | 2024-12-09 | 以单视图和多视图分阶段训练时序/视角模块，显式把摄像机条件与语义控制分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉生成/条件控制而非闭环驾驶 |
| [SleeperMark: Towards Robust Watermark against Fine-Tuning Text-to-image Diffusion Models](https://arxiv.org/html/2412.04852v1) | 2024-12-09 | 把版权统计标记的训练与图像语义适配分开，检验下游微调后黑盒读出是否衰减；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [S³: Synonymous Semantic Space for Improving Zero-Shot Generalization of Vision-Language Models](https://arxiv.org/html/2412.04925v1) | 2024-12-09 | 多同义描述形成局部语义区域，以点到局部空间替代一个固定类名向量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 测试时类别匹配 |
| [Verb Mirage: Unveiling and Assessing Verb Concept Hallucinations in Multimodal Large Language Models](https://arxiv.org/html/2412.04939v1) | 2024-12-09 | 动作/动词幻觉单列，看对象纠错技术能否迁移到动词；2 + 1 + 2 = 5 | 标准完成 | 仅报告：动作语义的评价切片 |
| [C²LEVA: Toward Comprehensive and Contamination-Free Language Model Evaluation](https://arxiv.org/html/2412.04947v1) | 2024-12-09 | 把动态题目更新与不发布测试详情结合，维持跨版本评测的可追溯口径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检测协议不是无污染证书 |
| [Flash Communication: Reducing Tensor Parallelization Bottleneck for Fast Large Language Model Inference](https://arxiv.org/html/2412.04964v1) | 2024-12-09 | 只压 TP 集合通信的 row-parallel 激活，分片 owner 局部求和，两段精度可不同；3 + 2 + 2 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [FlowPolicy: Enabling Fast and Robust 3D Flow-based Policy via Consistency Flow Matching for Robot Manipulation](https://arxiv.org/html/2412.04987v1) | 2024-12-09 | 让动作空间的速度场跨时刻保持一致，试图用一步动作提案替代多步 flow 推进；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟操纵的动作推理预算 |
| [The Silent Prompt: Initial Noise as Implicit Guidance for Goal-Driven Image Generation](https://arxiv.org/html/2412.05101v1) | 2024-12-09 | 前移一部分视觉控制到噪声种子选择，区分先验偏好和每次文本指导；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成端离线建库与条件属性 |
| [Transformers Can Navigate Mazes With Multi-Step Prediction](https://arxiv.org/html/2412.05117v1) | 2024-12-09 | 在固定自回归解码内只换训练目标，检验显式预测前后多步能否改善路径规划；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型迷宫目标与位置数值条件 |
| [A Practical Examination of AI-Generated Text Detectors for Large Language Models](https://arxiv.org/html/2412.05139v1) | 2024-12-09 | 在实际低误报区域比阈值，而不是用 AUROC 代替发布或归责门槛；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Findings of the Second BabyLM Challenge: Sample-Efficient Pretraining on Developmentally Plausible Corpora](https://arxiv.org/html/2412.05149v1) | 2024-12-09 | 固定数据字数不等固定训练 FLOPs，分轨评价避免因小数据榜单直接推可迁移架构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：竞赛消融不控制全部配方 |
| [Benchmarking Open-ended Audio Dialogue Understanding for Large Audio-Language Models](https://arxiv.org/html/2412.05167v1) | 2024-12-09 | 同词不同语调、停顿或同音歧义作为声学意图测试，与逐字识别分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定合成/参考答案评测 |
| [LinVT: Empower Your Image-level Large Language Model to Understand Videos](https://arxiv.org/html/2412.05185v1) | 2024-12-09 | 向图像模型插入线性视频 tokenizer，区分瞬时抽样视觉细节与时域 token 聚合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定预训练视觉语言对齐的转接 |
| [ConQRet: Benchmarking Fine-Grained Evaluation of Retrieval Augmented Argumentation with LLM Judges](https://arxiv.org/html/2412.05206v1) | 2024-12-09 | 将搜索到的支撑证据、论证构造和生成归因拆成可单独查的评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：RAG 论证域指标与专家对照 |
| [BEExformer: A Fast Inferencing Transformer Architecture via Binarization with Multiple Early Exits](https://arxiv.org/html/2412.05225v1) | 2024-12-09 | 用连续层的相对 entropy 降幅选 early exit，而非固定置信阈值，再与二值学习对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：GLUE 分类与 FLOPs 上界读数 |
| [MAmmoTH-VL: Eliciting Multimodal Reasoning with Instruction Tuning at Scale](https://arxiv.org/html/2412.05237v1) | 2024-12-09 | 将重写、开放模型自过滤与数据混合分别消融，考察视觉 rationale 数据是量还是筛选起作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定 VLM 与评测数据 |
| [TeamCraft: A Benchmark for Multi-Modal Multi-Agent Systems in Minecraft](https://arxiv.org/html/2412.05255v1) | 2024-12-09 | 显式把未见目标、场景和队伍人数拆为不同协作泛化轴，以真实环境变化计完成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限环境与 VLA 观察权限 |
| [Mind the Time: Temporally-Controlled Multi-Event Video Generation](https://arxiv.org/html/2412.05263v1) | 2024-12-09 | 为局部事件文案绑定真实视频时间段，用时域 cross-attention 代替整段 prompt 的隐式排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成时间控制不是环境状态 |
| [SimC3D: A Simple Contrastive 3D Pretraining Framework Using RGB Images](https://arxiv.org/html/2412.05274v1) | 2024-12-09 | 给合成点云的 3D 表征预训练固定 2D 位置代理，检验配对的收益是否来自局部性而非 2D encoder 语义；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定 3D 任务与深度先验 |
| [Sparse autoencoders reveal selective remapping of visual concepts during adaptation](https://arxiv.org/html/2412.05276v1) | 2024-12-09 | 以 patch-level SAE 的重构与删项对照，区分图像提示适配复用旧概念和真正学新表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定 CLIP 层与解释读口 |
| [LLMs May Perform MCQA by Selecting the Least Incorrect Option](https://arxiv.org/html/2402.01349v3) | 2024-12-09 | 重要修订：增加无正确项、多选与移除误导项反事实，拆开选择相对排序与单项知识；不重复评分 | 深入完成 | 仅报告：多选可靠性修订 |
| [EM Distillation for One-step Diffusion Models](https://arxiv.org/html/2405.16852v2) | 2024-12-09 | 重要修订：加入训练时间分解，量化单步生成学生背后的 MCMC 教学费用；不重复评分 | 深入完成 | 仅报告：ImageNet 64×64 训练开销修订 |
| [Aesthetic Post-Training Diffusion Models from Generic Preferences with Step-by-step Preference Optimization](https://arxiv.org/html/2406.04314v2) | 2024-12-09 | 重要修订：GenEval、人工与美学同台后，step-aware 偏好提高美学也可能输布局对齐；不重复评分 | 深入完成 | 仅报告：复核图文对齐反侧 |
| [How language models extrapolate outside the training data: A case study in Textualized Gridworld](https://arxiv.org/html/2406.15275v2) | 2024-12-09 | 重要修订：新增少样本大模型与快速适配反侧，区分地图表示和仅展示推理文字；不重复评分 | 深入完成 | 仅报告：文本化格点和地图可用条件 |
| [OPT-Tree: Speculative Decoding with Adaptive Draft Tree Structure](https://arxiv.org/html/2406.17276v3) | 2024-12-09 | 重要修订：单独给树维护的实测时间占比和非贪心附加对照，不能以接受长度替速度；不重复评分 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [SwiftDiffusion: Efficient Diffusion Model Serving with Add-on Modules](https://arxiv.org/html/2407.02031v2) | 2024-12-09 | 重要修订：新增可独立核对的 SD3 工作点，验证 UNet 扩展到 DiT 并非无条件；不重复评分 | 深入完成 | 仅报告：只用单独列出的 SD3 分支 |
| [Scaling Laws for Post Training Quantized Large Language Models](https://arxiv.org/html/2410.12119v3) | 2024-12-09 | 重要修订：增加 LAMBADA/C4 跨数据集测量，并区分跨模型和同模型跨数据集；不重复评分 | 深入完成 | 仅报告：GPTQ 与给定量化和数据集 |
| [An Evolved Universal Transformer Memory](https://arxiv.org/html/2410.13166v3) | 2024-12-09 | 重要修订：加入运行成本、容量、频谱特征及跨模型匹配，显示省 cache 未等于更快；不重复评分 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [CAGE: Causal Attention Enables Data-Efficient Generalizable Robotic Manipulation](https://arxiv.org/html/2410.14974v2) | 2024-12-09 | 重要修订：把摄像环境外推与换夹爪/机械臂、外部多构型数据的外推分开；不重复评分 | 深入完成 | 仅报告：受限跨物理构型与数据覆盖 |

## 4. 证据与知识整合

### [Sora Turbo 发布与 System Card](https://openai.com/index/sora-system-card/)

[发布](https://openai.com/index/sora-is-here/)与[系统卡](https://openai.com/index/sora-system-card/)都在 12-09；RSS 分别为北京时间 18:00 与 08:00。Plus/Pro 分阶段开放，发布说明的最高 1080p、20 秒是产品上限，不是每档承诺。模型较二月预览快只属厂商说法，未给同质量、模型或硬件对照；发布页仍明确复杂长动作与物理失真，不能把编辑或画面连贯当世界状态可验证。卡的 Risk Identification/External Red Teaming/Investments in Provenance 比较的对象不同：输入/上传和输出各有筛查，超过 1.5 万次跨版本测试不构成同一部署分母；窄分类器合成样本精确率/召回不认证全链风险。C2PA 记录来源、默认可见水印提示观众、内部反查辅助核验，均不提供内容真实性、许可或防滥用证明。Ch72 开头已把 provenance、sensor 与 authorizer 分责并保全生命周期防线；不重抄 2 月模型原理，不记录滥用程序。

### [MAG-V: A Multi-Agent Framework for Synthetic Data Generation and Verification](https://arxiv.org/html/2412.04494v1)

§3.1–3.2、§4.1–4.2/Fig2：从回复反推相近问题，重跑并统计原/替代轨迹的工具名、参数等特征；用构造标签训练分类器，与 GPT judge 对照。去掉参数特征会掉分；原问/反推问同走错误路径也能一致，多条合法轨迹亦可能不同。论文明确不验证最终答案，故不把合成标签或相对准确率当行动正确及权益证据。

### [Multi-Bin Batching for Increasing LLM Inference Throughput](https://arxiv.org/html/2412.04504v1)

§3–5/Thm4.2、Eq7：满批才进服务队列、先凑齐先服务，服务时间取批内最大值；单服务者、Poisson 到达及均匀独立长度时等概率桶压低服务项。无服务器排队的理想化下，等桶的平均凑批项反而随桶数增到 `(B-1)k/(2λ)`。§6 Fig7 的吞吐改善限 GSM8K/Phi‑3.5 Mini greedy、A100‑80G、B=8、输出 cap 1024、全部同时到达且事先知道长度的 1→32 桶；不是预测误差与在线尾延迟实测，也没有与可回收槽位的 Continuous Batching 对比。Ch46 的动态补员不承诺静态批桶式最优；该受限权衡留日报。

### [MageBench: Bridging Large Multimodal Models to Agents](https://arxiv.org/html/2412.04531v1)

§3–5、Tables1–2：WebUI、Sokoban 与 Football 共 483 scenarios；后两者策略只见视觉反馈（WebUI 有少量文字），环境转移与评分另算。统一 CoT/在线历史窗口和仅解析错误的两次重试；mini 集 WebUI/Sokoban 3 次、Football 10 次。在线单轨和 oracle best-of-N 不共分母；Sokoban 增预算提升弱于 Football，解析失败和重复动作也共因于接口，不能把失败全归视觉表征或用游戏分衡量真实代理。

### [Understanding Hidden Computations in Chain-of-Thought Reasoning](https://arxiv.org/html/2412.04537v1)

§4–6：34M 四层从零训练模型，控制解题格式与 filler，把中间层状态投到输出词表追踪真实值的 rank，并比较训练条件。高排名只说明该读口能取出部分信息；未证明原生计算必须使用它、每步人类可读或部署可审计。不能把 3SUM 结果泛化到开放任务的隐藏思维。

### [Towards Performance-Aware Allocation for Accelerated Machine Learning on GPU-SSD Systems](https://arxiv.org/html/2412.04569v1)

§2.1–2.2、§3.1–3.2：MQMS 用可用 plane 动态写分配，细地址映射减少小请求 read‑modify‑write；对比 MQSim‑MacSim，LLM 部分以若干推理 kernel trace 驱动。I/O、设备响应和模拟结束时间是三种读数，排除将它们折成服务器 TTFT 或解释真实 GPU/SSD 量产加速；模型的数据复用与 SSD 物理条件变化仍需实机核对。

### [Extractive Structures Learned in Pretraining Enable Generalization on Finetuned Facts](https://arxiv.org/html/2412.04614v1)

§4–6/Table3、附 G：将新事实的参数改变量与读写该改变量的上/下游功能分开，冻结早、中与末层 MLP 对 first/second hop 的影响不同，但不唯一定位知识。80 个事实+蕴含作继续预训练，20 个新名字仅教新事实，先/交错比反序更易推出新蕴含；OLMo‑7B 反事实移植的平均 rank 9.13→1.13，只移植直接学旧蕴含的对照为 8.38；原蕴含的 rank 也改善至 3.30。附 G 换到 Llama/Gemma/Qwen 时效应较弱且依超参，有些反序点仍有相近非平凡泛化。Ch8 已落盘：在原子事实与 bridge-state 之间补上顺序和权重移植的证据，不把它升级为真实语料通则；核过修改与前后衔接。

### [Assessing and Learning Alignment of Unimodal Vision and Language Models](https://arxiv.org/html/2412.04616v1)

§2–3/Table1及附 B：固定视觉/文本 encoder，学习两侧投影；比单纯线性可分性更相关的是所测视觉聚类性质。SAIL 的 DINOv2 + GTE/NV‑Embed 与从头训练 CLIP 不同，所报 6% 指本次配对数据而非完整单模态预训练数据或总成本；单 A100 的对齐阶段不等整个模型训练。

### [BigDocs: An Open and Permissively-Licensed Dataset for Training Multimodal Models on Document and Code Tasks](https://arxiv.org/html/2412.04626v1)

§3–5：在来源准入、许可证筛选及项目元数据后，统一清洗、渲染和任务结构；基准另含 UI 和图转代码。固定训练 recipe 下看 DocOwl/Qwen2VL 等模型同任务前后差，再以外部闭源模型做参照；它不是模型大小/预算配平的对照，也不对所有样本权利或训练污染作独立证明。

### [One Communication Round is All It Needs for Federated Fine-Tuning Foundation Models](https://arxiv.org/html/2412.04650v1)

§3 的分析比较相同总本地更新路径的多轮/一轮差，依赖优化与本地更新的假设，并非任意非 IID 下等价。§4 用相同 QA/文图任务对照一/多轮和 LoRA/全参，1.1B～13B 家族与数据均不同；只支持受试配置的一轮可行区，不推出 1B 通用阈值、联邦训练吞吐或无数据泄露的保证。

### [Cross-Self KV Cache Pruning for Efficient Vision-Language Inference](https://arxiv.org/html/2412.04652v1)

§3.2/Eq1–4、§3.3/Alg1 与 §5：观察窗内按 Q/K 模态分四块并沿 query 累加，两路独立 Top‑K 后保近期项；Eq3/Alg1 写 AND，§5.1 形容拼接，实际集合不以该表述推断。n‑softmax 的固定 n=1 只是分母余量，Alg1 明示用于选择，不能当删去 values 或输出恢复。MileBench 在 LLaVA‑1.5 7B/13B、4096、部分任务 B=1 其余 B=24 下分项波动，并对个别数据集调 bias。§5.2 的局部生成计时仅 7B 单 RTX4090 的 ALFRED 样本、100 warmup，不是线上吞吐或等质量承诺。Ch45 已分别承载模态预算和删除引起重归一化；查询视角、交集规则和实现时序尚未闭合，不写成可移植机制。

### [Diffusion-Augmented Coreset Expansion for Scalable Dataset Distillation](https://arxiv.org/html/2412.04668v1)

§3–4：选择 compact patches，对每 patch 用指定 seed 超分/去噪后取 teacher 软标签，只传 patch、seed 和标签；学生端相同解码再训练。高/低分辨率及跨架构对照不能省掉复现解码器成本，seed 不是跨版本解码同一性的证明；数据存储下降不等学生训练总成本下降。

### [Superpixel Tokenization for Vision Transformers: Preserving Semantic Integrity in Visual Tokens](https://arxiv.org/html/2412.04680v1)

§4.1–4.2、§5.2–5.4/§6.4：先在像素上抽取局部特征，再按 superpixel 归并，避免 RGB 直接平均抹掉结构；与网格及其它 tokenizer 比较分类、迁移和鲁棒。superpixel 不是物体真值，区域 detokenization、数目、对齐和运行代价受具体分割器及编码器限制。

### [Smoothie: Label Free Language Model Routing](https://arxiv.org/html/2412.04692v1)

§3–5：可观测为 `query+输出` embedding，潜真值不见，图模型用距离估每个候选的样本质量。标准 Local/Global 路径须先付每个候选生成、向量化和邻居估计；§5.4 的替代是把候选生成移到持出样本离线做，只给新问题调用被选模型，此时依赖相似邻居。标注自由不等调用自由，一致性不把同家族的系统性误差变成事实；只认有限 ensemble 的对照。

### [Privacy-Preserving Retrieval Augmented Generation with Differential Privacy](https://arxiv.org/html/2412.04697v1)

§2.3、§3.1–3.2、§4/Fig3：按 disjoint vote partitions 构造私有预测，把能与公有预测相容的 token 与需要噪声投票的 token 分账；判别本身也走隐私机制，不是免费读取。保证针对作者邻接定义、释放生成文本与预算组合，不覆盖日志/索引、整个服务或重复会话自动合规。Trivia/NQ、OPT/GPT2/Pythia 的展示择每个预算最优超参，ε 约 10 是协议取舍不是低风险标签；私有模型调用、延迟和较长生成重新计费。

### [Transformers Struggle to Learn to Search](https://arxiv.org/html/2412.04703v1)

§3–6/Figs4、6–7、10：无 causal mask 的小 Transformer，1-hot 位置与 token，流式 DAG 训练和 exact-match 持出。均衡 lookahead 才在所测设置稳学；用多层 attention edges 还原在多顶点并行传递、合并可达集合，与可学算法相容而非所有 head 的唯一解释。图变大时多 seed 更难学，提高宽度与两种显式 trace/分解未统一解决。Ch8 已分训练/测试人口和更长组合外推；不改写成普遍的 LLM/Agent 搜索上限。

### [Addressing Attribute Leakages in Diffusion-based Image Editing without Training](https://arxiv.org/html/2412.04715v1)

§2.3、§3、§4.3/Fig6：限制对象词/EOS 表示的条件范围，cross attention 用区域约束并把原背景另行混合。仅 ORE 仍内外泄漏，ORE+区域约束与 ORE+背景恢复分别修不同失败。依赖已有区域和文本编码器，不能以生成外观证明对象属性完全独立或在无正确掩码时也可靠。

### [Espresso: High Compression For Rich Extraction From Videos for Your Vision-Language Model](https://arxiv.org/html/2412.04729v1)

§3.1、§4.2–4.5/Table4：先聚合空间邻域再时域分 segment 编码；在 EgoSchema 默认/needle 条件与 naive/STC 比较，默认 32 帧比 64/128 更好，naive 高帧 OOM，不能以更多帧判定更好理解；比较依赖相同视觉输入、长问答模型预算和训练配方。没有端到端服务吞吐或细节无损保证。

### [Ltri-LLM: Streaming Long Context Inference for LLMs with Training-Free Dynamic Triangular Attention Pattern](https://arxiv.org/html/2412.04757v1)

§3.2–3.5/§4–5：固定 chunk/local window 计算局部三角形分数，按区间索引从 Context Memory 回收所需历史；这省的是常驻热区，并不丢弃冷历史，而分段、检索、召回应付费。共同 InfLLM 超参、相同检索预算下报告有限长问题和 needle 测试；检索头消融和强制证据注入不是模型已有记忆，不据此承诺任意语义边界有效或精确历史可恢复。

### [REGENT: A Retrieval-Augmented Generalist Agent That Can Act In-Context in New Environments](https://arxiv.org/html/2412.04759v1)

§4–6/Eq1/Thm5.2：越近越像 retrieve‑and‑play，远处由学得 policy 主导；离散有限 horizon 的界依赖演示在状态空间的最坏覆盖和受限混合，非连续控制安全界。配置内同时核同训练数据 JAT、更多数据、JAT+同检索和不同基准；未见环境仍有该环境的演示可检索，不是无行为依据的零样本执行。

### [Direct Quantized Training of Language Models with Stochastic Rounding](https://arxiv.org/html/2412.04787v1)

§3.1–3.2/§4.3–4.6/Table1：更新先形成高精度临时量，跨 step 只保留舍入后的低位权重；固定相邻网格的无偏不消除 clipping、optimizer 状态和非线性训练偏差。约 130M、4×A100‑80G、序列 512、一 epoch 及 simulated quantization，非原生低位算力或实测显存节省。WikiText‑2 PPL 41.93 FP32、45.83 BitNet、55.75 8‑bit、73.41 直接 ternary；另做 ternary forward 仍用 STE，不能混入全程算术主张。Ch28 已拆 master/storage/GEMM 路径并讨论小更新消失与随机舍入；本篇只加早期 fake-quant 证据。

### [GUIDE: A Global Unified Inference Engine for Deploying Large Language Models in Heterogeneous Environments](https://arxiv.org/html/2412.04788v1)

§2.4、§3–5：将模型执行图、目标后端和设备 profile 接入并行模拟；TTFT、Decode 与批时延的预测误差规模不同，设备、框架、batch 和请求变化不配平时不能只归模型规模。该估计只适合提出待实测配置，不适合做容量保证、宣称实测加速或替代同工作负载端到端选型。

### [LiFT: Leveraging Human Feedback for Text-to-Video Model Alignment](https://arxiv.org/html/2412.04814v1)

§3–4/ Fig7：约一万条带原因的评注，区分量化分数与解释，训练 VLM critic 后给 T2V 的似然加权。以 CogVideoX‑2B 及 rejection sampling 作本系统内对照，另比 5B 不等同底座/数据；评价按视频质量、语义及时间维度分开。奖励代理可继承标注偏好；不能用全 16 项对照推断所有创作目标。

### [UniMLVG: Unified Framework for Multi-view Long Video Generation with Comprehensive Control Capabilities for Autonomous Driving](https://arxiv.org/html/2412.04842v1)

§3.3–3.4、§4.3：摄像机参数、3D box/地图与描述在不同条件通道，单/多视图的训练阶段提供不同的跨帧和跨视监督；nuScenes 消融以 FID/FVD 比较部分条件。它可验证图像级变化，不是同部署动作的反事实世界状态，不把多视图一致性当自动控制可靠证据。

### [SleeperMark: Towards Robust Watermark against Fine-Tuning Text-to-image Diffusion Models](https://arxiv.org/html/2412.04852v1)

§3.2–3.3、§4.1–4.4、§5 的质量及持久性对照：原持有人在生成输出读取水印，不要求黑盒访问被微调模型参数；潜空间版与像素扩散版的实现/模型不同，检测正确性和生成质量分别报告。有限微调与变换不能推出永久可取证、不可移除、可认证法律权属或阻止外传。Ch72 已明示权重标记、后训练、访问控制和取证权限；仅保防御评价，不引入复现对抗材料。

### [S³: Synonymous Semantic Space for Improving Zero-Shot Generalization of Vision-Language Models](https://arxiv.org/html/2412.04925v1)

§3.2–3.4、§4.5/Table4：LLM 产同义概念，持久同调约束候选空间，用样本的局部中心衡量相似；去同调及换生成器做对照。标签、同义生成或域变化可改变语义区域，结果只涵盖给定 17 组 zero-shot 分类/分割，不推出个体预测的开放词汇校准或概念恒定性。

### [Verb Mirage: Unveiling and Assessing Verb Concept Hallucinations in Multimodal Large Language Models](https://arxiv.org/html/2412.04939v1)

§3–5：同一模型对两种问答格式以及对象/动词条件并不稳定；只缓解对象幻觉的基线对动作帮助有限，并比较补充 verb 知识的训练。多选与 Y/N 的先验、图像难度与对象身份均影响错误；还不是逐帧可验证动作与物理交互，不能用单一答案支持统一迁移。

### [C²LEVA: Toward Comprehensive and Contamination-Free Language Model Evaluation](https://arxiv.org/html/2412.04947v1)

§3.1–3.3、§4 与 Limitations：按任务用自动生成/更新和试题保护缩小已知公开题 overlap，并在中英 22 任务、15 个开/闭源模型测试。须保存生成来源、日期和评分版本；没有私有预训练清单就不能排除同源数据、模板或评测后再次暴露，把名为 contamination-free 的设计收窄为降低特定风险。证据按分项不用作横向排行榜。

### [Flash Communication: Reducing Tensor Parallelization Bottleneck for Fast Large Language Model Inference](https://arxiv.org/html/2412.04964v1)

§3.2/Fig3–8、§4/Fig9、§5/Table5：O/down 投影部分和每 rank 分片、组量化交换，分片 owner 反量化后求和，再量化收集并恢复浮点。逻辑第一步类似 All2All，GPU peer access 是所报实现；组 scale/zero-point、buffer、pack 与转换入账。coarse INT4 C4 PPL 崩塌；下投影和第二段更敏感，INT6 是两段 INT4/INT8 而非原生六位。默认 1024 input/64 output、FP16 通信基线、权重 INT8 的 Fig9 是 8B/L40/TP4 与 70B/A100/TP8 两份 TTFT 对照，不能跨配置外推、等同生成吞吐或宣称任务无损；部分任务有反退。Ch49 已落盘并核对：把跨 rank bytes 与 GEMM 位宽分开，并保留高精度通信回退。

### [FlowPolicy: Enabling Fast and Robust 3D Flow-based Policy via Consistency Flow Matching for Robot Manipulation](https://arxiv.org/html/2412.04987v1)

Methods/Experiments：点云条件作为观测，训练时让同路径不同 τ 的表示趋向同到达动作，推理只做一步，再由环境执行评估。Adroit/MetaWorld 的成功率与策略推理时间在试验组对照；推理提速不等包含 sensor/control 的时延，更不能当真机安全或任意高频动作质量。

### [The Silent Prompt: Initial Noise as Implicit Guidance for Goal-Driven Image Generation](https://arxiv.org/html/2412.05101v1)

§3.2–3.4/§4：对空文本条件的生成后验表现离线刻画种子，按需求查询 seed library 后才执行正常生成；比较随机及相应对照，MSCOCO 10k prompts/DrawBench 200 只覆盖有限目标和 backbone。不是一次空文本生成能保证每个条件输出，建库、筛选和跨模型失配仍需结算。

### [Transformers Can Navigate Mazes With Multi-Step Prediction](https://arxiv.org/html/2412.05117v1)

§4.1–4.4、§5：从零训练参数可匹配 encoder-decoder，MLM‑U 用不同 mask 率学前后多位置，argmax 推理依然单 token；按 DFS 和 A* traces 对照，不把训练目标误读成并行推理。3M～25M 合成迷宫，§5.4 又显示较大网格对 RoPE 计算精度敏感。与 2412.04703 的随机 DAG/无 mask/readout 不同条件，不能凭两篇判互相矛盾或宣称一般规划能力。

### [A Practical Examination of AI-Generated Text Detectors for Large Language Models](https://arxiv.org/html/2412.05139v1)

§3.1–3.4、§5.4/Fig4：跨生成器、域和检测器，比较 AUROC 与固定 FPR 下的 TPR；相关性在低/高端比中部弱，部分 TPR@1% 接近零。检测器只给受测阈值下结果，不是文本归属和陌生产生方式的证明，不释放对抗程序。Ch66 的风险/阈值评价主线已有部署 operating point 与误报分母分责。

### [Findings of the Second BabyLM Challenge: Sample-Efficient Pretraining on Developmentally Plausible Corpora](https://arxiv.org/html/2412.05149v1)

§2–6：三个预算轨道及不同评估能力，文本部分 hybrid causal–masked 的表现好，多模态轨本届未超 baseline。报告检查算量/模型 backbone 登记的关联，提交同时改变 epochs、规模和优化；不把相关回归当在等预算、等数据下的架构因果。

### [Benchmarking Open-ended Audio Dialogue Understanding for Large Audio-Language Models](https://arxiv.org/html/2412.05167v1)

§3–5/附 D、F：歧义分支显式控制相同字串而用不同声学线索变更欲表达含义；对生成音频先转写，再用 GPT‑4 和文本参考/转写判输出语义。它揭示输入听懂与按字面答不同，但不独立验输出韵律、全双工延迟、在线插话或真实口音覆盖，judge 与合成数据依赖仍在。

### [LinVT: Empower Your Image-level Large Language Model to Understand Videos](https://arxiv.org/html/2412.05185v1)

§3.2–4.1/Table2：空间代表性聚合和时间 token 汇合分别控制，保原图文对齐的线性路径再用视频训练；含/不含模块在几种基准趋向不同。六种已有图像 VLM 提供迁移样本，不能把同一适配配方推广到没受测架构，或以简化表示证明闭环时序忠实。

### [ConQRet: Benchmarking Fine-Grained Evaluation of Retrieval Augmented Argumentation with LLM Judges](https://arxiv.org/html/2412.05206v1)

§3–5：用专家论证及其原始网页引文定点构造评价，测试多维 judge 而非单总分并与有专家标签样本比；网页可更新，引用不保证真实，参考支持与评分准确不是同一件事。结论只到所测长论证与 retrieval/quality/grounding 三类切片，不把 LLM judge 宣称为独立事实审计。

### [BEExformer: A Fast Inferencing Transformer Architecture via Binarization with Multiple Early Exits](https://arxiv.org/html/2412.05225v1)

§3–4：二值梯度近似、替换 FFN 与相对熵 early exit 同时存在，消融与最短执行路径对照仅给分类任务。所估 FLOPs/大小不是 bit-packed kernel 的实测延迟，exit 误判成本随任务和 batch 改变，不能外推到自回归 token 生成和端侧 walltime。

### [MAmmoTH-VL: Eliciting Multimodal Reasoning with Instruction Tuning at Scale](https://arxiv.org/html/2412.05237v1)

§2.1–2.3、§5.1–5.4：以开放模型重写出解释型回答，再按自己模型的筛验过滤；比较过滤、mix 和规模以及重写模型大小。12M 对只表数据规模，解释准确与模型判筛可能同源，类别增减会改训练分布；不把评测提升当内部 CoT 忠实、清除污染或最优通用配比。

### [TeamCraft: A Benchmark for Multi-Modal Multi-Agent Systems in Minecraft](https://arxiv.org/html/2412.05255v1)

§3.2–3.7、§4.1–4.4：程序生成目标和专家演示；中心/分散策略的观察权限及控制形式不同，并分记 subgoal、全任务与冗余动作。55K 任务变体不是部署样本；目标、场景和人数持出不能合成通用弱点百分比，图像/符号 grid 输入不是同政策，不能把分数差全归协调算法。

### [Mind the Time: Temporally-Controlled Multi-Event Video Generation](https://arxiv.org/html/2412.05263v1)

§3.2–3.4、§4.2–4.5：在全局描述外对 caption/video token 加时间位置关系，能接收事件区间与剪辑时间；与拼接 prompt 和模块消融比较时间对齐/质量。依赖时标数据、视频 token 粒度和匹配评估器，不支持精确物理事件时刻、持续状态一致或可控物理执行。

### [SimC3D: A Simple Contrastive 3D Pretraining Framework Using RGB Images](https://arxiv.org/html/2412.05274v1)

§3.2–3.3、§4.2–4.3、§5.2/5.4：单目深度重建点云，以投影位置作跨维训练目标，对照图像语义/位置学习和下游 3D 任务。免额外 2D encoder 不等无需视觉先验（深度估计仍在），位置优于语义局限于受测空间任务，不能推广到所有 3D zero shot 或真实传感条件。

### [Sparse autoencoders reveal selective remapping of visual concepts during adaptation](https://arxiv.org/html/2412.05276v1)

§3–4：从 ViT patches 训练 sparse dictionary，比较适配前后相同概念激活、分类重构和删项变化。另一种重构/latent 可能解释同数据；只支持在这些下游设置中已有特征足以解释大部分测得变化，不唯一定位 CLIP 原生概念、真实 label 或新能力。

### [LLMs May Perform MCQA by Selecting the Least Incorrect Option](https://arxiv.org/html/2402.01349v3)

[上一稿 v2](https://arxiv.org/html/2402.01349v2)；本次只取 §4.2–4.4、T4–6 的新增反证。已测选项稳定人口中，删除正确项之后仍可强选；删误导错项后，原来答错的有些转对。零语义替换、本来答错的筛选和部分只报告 GPT-4 系列均改变分母；拒答率、替换敏感性、一题的实际知识分开，不把这种反事实唯一归因为模型选择『最不错误』的内部算法。

### [EM Distillation for One-step Diffusion Models](https://arxiv.org/html/2405.16852v2)

[v1](https://arxiv.org/html/2405.16852v1)→v2 §5.3/Table6、附 D.4。ImageNet 64×64 的完整 EMD‑16 每步耗时高于 Diff‑Instruct；它不是仅 generator update 的读数，且训练时存在 student score matching。一步 inference 不意味着训练一步/便宜，只支持该 profile 与质量取舍，不认相同训练步数为总预算配平。

### [Aesthetic Post-Training Diffusion Models from Generic Preferences with Step-by-step Preference Optimization](https://arxiv.org/html/2406.04314v2)

[v1](https://arxiv.org/html/2406.04314v1)→v2 §5.3–5.4/Table3/Fig6。SPO 在受测美学优于纵向基线；GenEval 相对原 SDXL 有升幅却低于 Diffusion-DPO，人评也只接近或略强。去 time-conditioned critic、换随机初始化方式对照的是这份 recipe；生成偏好与空间布局不是同一目标，不能由张数、人感或指标折出通用对齐优势。

### [How language models extrapolate outside the training data: A case study in Textualized Gridworld](https://arxiv.org/html/2406.15275v2)

[v1](https://arxiv.org/html/2406.15275v1)→v2 §7.1–7.2/附 D.1–D.2。只核 heldout grid/cognitive map 与普通 CoT、none 少样本对照；不同基座的地图是否能靠提示构造并不一致，作者也报告 o1 baseline 下较强。所给地图、采样/训练说明及线上后续交互不能合并成任意未见环境仍会规划，评分要区分最短路径与可达路径。

### [OPT-Tree: Speculative Decoding with Adaptive Draft Tree Structure](https://arxiv.org/html/2406.17276v3)

[v2](https://arxiv.org/html/2406.17276v2) 已有阈值/深度与最优树；v3 §4.4 加 A100、50 nodes、temperature 0 下四种模型组合的 wall-time 分解，把建/更新/求树和 attention mask 算入。§4.6 的 MT‑Bench temperature=1 对照下仍有比基线慢的工作点，不能将生成质量、接受长度或相关性替净速度。Ch48 已分 draft、tree、verify 及同约束比较，不重讲旧机制。

### [SwiftDiffusion: Efficient Diffusion Model Serving with Add-on Modules](https://arxiv.org/html/2407.02031v2)

[v1](https://arxiv.org/html/2407.02031v1)→v2 §4.4/§6.7，采用可分离的 SD3 行。ControlNet 依赖图相同才容许重叠；BAL 在早段异步加载，不能承诺所有步数或条件下在正确时刻到位。§6.7 的速度结论仅支持 SD3 的对应子路径；质量表用 NoLoRA 对照不等与同步 LoRA 完全等价。只处理独立系统证据，不采用或查询用户暂停源、其不可分材料与合并结果。

### [Scaling Laws for Post Training Quantized Large Language Models](https://arxiv.org/html/2410.12119v3)

[v2](https://arxiv.org/html/2410.12119v2)→v3 附 F/Fig14–16：追加 OPT 的 SQNR/NLL 与替代数据集；分别在各集上训练随机森林看持出模型，然后用 WikiText2+C4 学预测同一批模型在 LAMBADA 的误差。后者没同时留出模型，没有支持跨硬件、未见 quantizer 或任意性能可预测，部署仍需独立校准。

### [An Evolved Universal Transformer Memory](https://arxiv.org/html/2410.13166v3)

[v2](https://arxiv.org/html/2410.13166v2)→v3 附 C.5–7/T19–23：H100 单卡 B=1 Llama‑3‑8B 的启用 eviction 运行更慢但省驻留；不 eviction 的同模块另测纯 overhead。Mistral 7B 的 zero-shot 与追加 20 轮适配分开，少量任务分数退步；不把 STFT 消融的 cache 大小或幅度推成通用速度收益。Ch45 已要求容量、计算、选索引开销与质量分开验。

### [CAGE: Causal Attention Enables Data-Efficient Generalizable Robotic Manipulation](https://arxiv.org/html/2410.14974v2)

[v1](https://arxiv.org/html/2410.14974v1)→v2 IV-C/IV-D/Table IV–VI，新增两类硬件换位和 RH20T Transport。新夹爪与整臂结果差异，RealMan+新环境例外；164 demonstrations、4 embodiments 下未见场景的 out-of-box Reach/Grasp/Drop 低于 semi-in-domain。评价动作、相机与操纵任务不可互换；不由特定抓取推广真机安全、未知接口或任意 embodiment。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

本窗隔离的历史原件：智谱 [Research](https://www.zhipuai.cn/zh/research)/[发布档](https://docs.z.ai/release-notes/new-released) 和 MiniMax [Research](https://www.minimax.io/blog)/[Agent Research](https://agent.minimax.io/docs/techblog) 未恢复能覆盖 12-09 的官方分段、空日证据或具名正文；现行页面和限域检索只能给线索，不能充当此窗覆盖。可接受替代材料为目标时期的官方目录快照或可验证到具体日期、标题的作者/厂商原件；只重开 §2 对应来源与新具名材料，不用于 Books 或任何“无遗漏”断言。用户暂停的腾讯研究源和具名材料不请求替代证据；解除暂停时才定点恢复。

窗外而不阻塞本窗：Meta Llama 3.3 的官方具名发布是 12-07；Neuro-Symbolic 和 WaveToken 的具名早稿证据及最小重开条件见发现记录。Seed MaskBit v2 最早符合公告日程是 12-10，不将 12-08 目录标签或提交时间写成当窗事件，回到报告日 12-11 按公告核增量。

## 6. 复核

复核者：主协调（非日报作者）；`day20241210` 独立回读 Ch8、Ch49 实际写入及相邻论证。

结论：通过

核对 52 个家族的当窗身份、证据段与 Books 决定：51 个 arXiv 家族落在相应公告区段，九项修订只采增量，Sora 用时戳不同的同窗发布和系统卡合并。抽核 #31、#112、#148、#190、#335、#371、#381/#398/#403 及 #473、#539、#571、#593 的范围、设计差额与修订排除，未重读其它宽榜条目。Neuro-Symbolic 以较早作者稿归 11-07，WaveToken 同核心保留早窗归属，未替换当日首公开。CSP 的集合表述差别保留为限制；删去了未充分绑定工作点的计时数字。Ch8 保留跨基座反例，Ch49 把通信载荷与 GEMM 位宽分开，不把论文算子当框架默认行为。历史机构目录缺口仍隔离于 §5。

机器校验：V3 格式/一致性、相对引用与 Markdown 空白检查通过。独立复核不代表实验复现或所有历史来源无遗漏。
