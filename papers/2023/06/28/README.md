# Daily Research — 2023-06-28

**规范：** V3
**窗口：** 2023-06-27 ～ 2023-06-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T11:53:36+08:00

## 1. 结论

已恢复 arXiv 当窗综合公告，初轮按项目主题去重得 80 条线索，另有具名补入；宽榜和词面命中不等于实际审阅量。共入表 36 条（35 项研究材料、1 条重要修订）。[整日独立复核](../_sources/daily-20230628/FINAL_INDEPENDENT.md)已通过。

Books 实际只新增 SugarCrepe 的一段难负例制备与可测捷径平衡，Ch66 已[独立写后通过](../_sources/daily-20230628/SUGARCREPE_INDEPENDENT.md)；Kosmos-2、Computron、Restart、适配器因子组合、H2O 与 DragDiffusion 已有覆盖。[H2O](../_sources/daily-20230628/H2O_READBACK_INDEPENDENT.md) 只计同预算质量对照，不重收早公开策略或吞吐；[LongCoder](../_sources/daily-20230628/LONGCODER_INDEPENDENT.md) 的早权重与本窗公开实现／无预训练消融分记。未能恢复的原件仅按 §5 的条件定点重开，不视为无材料。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实取、独核 1,487 个带日期条目；转换北京时间后 06-27 为 0，邻近为 06-13 与 06-28。另由主协调定日检索官方 [Research](https://openai.com/research/)，仅见邻日材料，未见 06-27。 | 受阻 | RSS 与定日检索不代注册 Research 同期目录；无可按当日完整读取的第一方历史目录，隔离为 §5 保留项。 |
| SRC-ANTHROPIC | [旧 News 存档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)可见六月条目为 06-13、06-29。主协调另核 [Alignment 档](https://alignment.anthropic.com/)，2023 年 6 月无条目，前后可见月份为 2022-12 与 2023-07。 | 受阻 | News 与 Alignment 是不同入口，均不替注册 [Research](https://www.anthropic.com/research) 的同期目录；仅就可见切片记载，不作研究全集零命中断言。 |
| SRC-GOOGLE-AI | [六月博客档](https://research.google/blog/2023/06/)两页读至 06-01，唯一 06-27 条目是 Prefix Conditioning 的作者解说，核心机制有 2022 v1；同期 Google Publications、DeepMind 旧 publications 的精确档案索引空。 | 受阻 | 已取得博客，缺两家同期可按日切分的 Publications 入口或具名可证的技术发布。 |
| SRC-META-AI | [FAIR SIE 原件](https://ai.meta.com/research/publications/self-supervised-learning-of-split-invariant-equivariant-representations/)标 06-27；[旧 v1](https://arxiv.org/abs/2302.10283v1)已有该机制。另实取 [06-23 的旧 Publications 首屏](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)，恢复标 06-27 的硬盘故障论文卡。 | 受阻 | 卡在标称日期前已可见，不证明正文首次公开；正文入口受限，分页和同期目录仍缺。详见[具名机构记录](../_sources/daily-20230628/TAIL_SCREEN_20261222.md#具名机构原件更新)。 |
| SRC-QWEN | 官方博客精确地址当窗 CDX 返回空；[作者仓](https://github.com/QwenLM/Qwen)的 Qwen-7B 开放版本线在 8 月。 | 受阻 | 空索引和后续开放版本不能排除本窗其他官方技术材料。 |
| SRC-DEEPSEEK | 官方首页当窗精确 CDX 返回空。 | 受阻 | 缺同期研究目录或可定位到当窗的官方技术原件。 |
| SRC-MOONSHOT | Kimi 平台博客当窗精确 CDX 返回空。 | 受阻 | 缺同期研究目录或具名原件。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问原入口或镜像。 | 受阻 | 只在用户解除暂停后重开。 |
| SRC-ZAI | Research 精确路径当窗 CDX 返回空；[作者仓公告](https://github.com/zai-org/GLM-130B#news)将 ChatGLM2-6B 发布记为 06-25，而非本窗。 | 受阻 | 仅排除 06-27 为此模型首发，仍需旧研究入口或本窗具名技术事件。 |
| SRC-BYTEDANCE-SEED | 官方 2023 年筛，US 论文 count=20 返回 11 项且无下一页；CN 论文、US/CN 博客年筛均为空。 | 受阻 | 现行回填索引不等同同期实录；不能证明本窗无材料。 |
| SRC-BAIDU-ERNIE | [Baidu 6-K](https://ir.baidu.com/static-files/57040d53-594b-43af-b885-8362db120c05#page=6)将 ERNIE 3.5 发布记为 5 月；[06-27 采访报道](https://m.bjnews.com.cn/detail/1687869157168510.html)谈工程变化，而[相同评测说法在 06-21 已见](https://news.cnyes.com/news/id/5222842)。 | 受阻 | 旧官方技术博客索引空；采访和早期转述只证说法，不证模型性能或新对照。只有具名新增技术原件或原始评测协议才重开。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)把首个开放 MiMo 推理模型放在 2025-04。 | 不适用 | 仅限注册的 MiMo 模型线。 |
| SRC-MINIMAX | 注册英文、中文博客精确地址的当窗 CDX 均返回空。 | 受阻 | 缺同窗技术档或作者精确日期原件。 |
| SRC-ARXIV | [同期综合公告](../_sources/daily-20230628/DISCOVERY.md#arxiv-公告边界)两份实读、哈希独核，06-27 期 545 New、75 Cross、338 Replace；[分类与主题检索](../_sources/daily-20230628/DISCOVERY.md#分类主题的实际检索)初轮去重后 80 条线索。重点 Replace 的版差落在[初查](../_sources/daily-20230628/DISCOVERY.md)、[后批](../_sources/daily-20230628/TAIL_SCREEN_20261222.md)与[二次筛选](../_sources/daily-20230628/TAIL_NEXT_20261222.md)，另有具名补入。 | 已检查 | 限记录的主题及具名材料，不把宽榜当逐篇审阅队列；#885 外链缺可比较的同期表格快照，见 §5。 |

## 3. 候选与判断

下表为本窗通过准入的研究材料与重要修订；H2O 只计本窗论文的量化对照，不重收早公开机制。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kosmos-2: Grounding Multimodal Large Language Models to the World](https://arxiv.org/html/2306.14824v1) | 2023-06-27 | 给文本片段可解码的图像局部地址，复用自回归词表做文本到框与框到文本；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 区域地址监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督)及[离散表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示)，非作者已确认双向监督与自由生成分验。 |
| [SugarCrepe: Fixing Hackable Benchmarks for Vision-Language Compositionality](https://arxiv.org/html/2306.14610v1) | 2023-06-27 | 无图负控揭示选项风格可以伪造组合性进步；把负例图像真值与文本侧可辨别性作为不同设计约束；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 负控制](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#负控制要指出切断了哪条信息通道)的 DSGym 与 TsT 段之间；[实际独立 POST 通过](../_sources/daily-20230628/SUGARCREPE_INDEPENDENT.md)。 |
| [Computron: Serving Distributed Deep Learning Models with Model Parallel Swapping](https://arxiv.org/pdf/2306.13835v1) | 2023-06-27 | 在既定分片布局下并发搬运权重，用独立链路聚合带宽，消息开销仍在；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 路径计价](../../../../books/part-05-inference-system/54-gpu-memory.md#从-memory-hierarchy-开始)与[容量及恢复](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复)已覆盖按实际链路与完成依赖验收，保留固定分片恢复案例。 |
| [Mirage: Towards Low-interruption Services on Batch GPU Clusters with Reinforcement Learning](https://arxiv.org/pdf/2306.14086v1) | 2023-06-27 | 后继作业提前排队，以暂时并占资源换较短中断，负载改变最合适的提前量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留用户侧调度仿真权衡，不替 Ch63 定义真实队列 policy、共享公平或资源成本。 |
| [Restart Sampling for Improving Generative Processes](https://arxiv.org/html/2306.14878v1) | 2023-06-27 | 分开大幅回加噪声与反向 ODE，交换初始误差收缩和额外求解；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 采样路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展)；保留早期证据，不增重复正文。 |
| [ViNT: A Foundation Model for Visual Navigation](https://arxiv.org/html/2306.14846v1) | 2023-06-27 | 目标图与当前图组合编码，局部距离和动作策略与长时拓扑规划分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四种本体中的受限迁移对照，不改变 Ch26 已有目标条件和控制职责边界。 |
| [Retrieving Supporting Evidence for LLMs Generated Answers](https://arxiv.org/html/2306.13781v1) | 2023-06-27 | 对支持、否定、不相关的自验结果分层人工核查，揭示一致性不是真实性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已分开信息条件、证据依赖与抽样人口；保留分层读数，不建议写入。 |
| [Low-Rank Prune-And-Factorize for Language Model Compression](https://arxiv.org/html/2306.14152v1) | 2023-06-27 | 把剪枝留下的任务信息先转成低秩初始化，再微调低秩权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：与 Ch49 的训练产物、执行布局分账兼容；无新的硬件执行证据，不提 PRE。 |
| [Constraint-aware and Ranking-distilled Token Pruning for Efficient Transformer Inference](https://arxiv.org/html/2306.14393v1) | 2023-06-27 | 学习逐层剪枝预算、按样本排名去 token，把额外打分成本与实际运行比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已要求按布局和后端真实计价；保留 BERT CPU 实验，不推生成路径。 |
| [Supervised Pretraining Can Learn In-Context Reinforcement Learning](https://arxiv.org/html/2306.14892v1) | 2023-06-27 | 分开行为轨迹与最优动作监督，给出上下文策略近似后验采样的条件；2 + 2 + 3 = 7 | 深入完成 | 仅报告：任务支持和最优动作标注来自受限实验／定理条件，不改真实 Agent 的学习或执行契约。 |
| [Beyond Scale: the Diversity Coefficient as a Data Quality Metric Demonstrates LLMs are Pre-trained on Formally Diverse Data](https://arxiv.org/html/2306.13840v1) | 2023-06-27 | 用固定语言探针和批间距离估计公开语料异质性，并用人工参考分布定标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定探针的异质性诊断不是训练效用，不改 Ch27 的语料验收。 |
| [DesCo: Learning Object Recognition with Rich Language Descriptions](https://arxiv.org/pdf/2306.14060v1) | 2023-06-27 | 以类名移除和上下文负短语训练检测器消费描述，区分“见到文字”和“用到文字”；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定底座的训练对照，不把它混成 Ch66 的评测数据制备或一般视觉监督。 |
| [RobuT: A Systematic Study of Table QA Robustness Against Human-Annotated Adversarial Perturbations](https://arxiv.org/html/2306.14321v1) | 2023-06-27 | 分报改动后的准确率和原正确样本的条件保持率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对 Ch66 的分母与条件测量提供表 QA 案例，不扩署通用稳健性。 |
| [Composing Parameter-Efficient Modules with Arithmetic Operations](https://arxiv.org/html/2306.14870v1) | 2023-06-27 | 同底座组合适配器因子，分别测联合平均收益、专用能力反退与系数敏感度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 多个 Adapter 能否直接相加](../../../../books/part-04-training-system/30-lora.md#多个-adapter-能否直接相加)已有因子与有效增量分辨、组合验证及回退边界。 |
| [Language Models as Knowledge Embeddings](https://arxiv.org/pdf/2206.12617v2) | 2023-06-27 | 重要修订：v1→v2 修正受泄漏影响的实验结果；不重复评分。 | 深入完成 | 仅报告：撤回对旧测量的依赖，不重收旧算法、不改变既有书稿。 |
| [Decoupled Diffusion Models with Explicit Transition Probability](https://arxiv.org/html/2306.13720v1) | 2023-06-27 | 分别学习信号重建和噪声，在低、高调用预算下核验各自工作点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单数据集不同训练产物的 NFE–FID 对照，不改变 Ch24 的采样路径和成本判断。 |
| [Zero-shot spatial layout conditioning for text-to-image diffusion models](https://arxiv.org/html/2306.13754v1) | 2023-06-27 | 将内部交叉注意力用作布局掩码代理，以采样梯度换可控性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 LDM 的布局—保真取舍，不推任何底座上的零成本布局接口。 |
| [Decompose and Realign: Tackling Condition Misalignment in Text-to-Image Diffusion Models](https://arxiv.org/html/2306.14408v1) | 2023-06-27 | 用户指定局部文字与条件图配对，以额外评分分支校准全局提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留多条件冲突的实测反侧，不替生成框架定义自动条件配对。 |
| [A-STAR: Test-time Attention Segregation and Retention for Text-to-image Synthesis](https://arxiv.org/html/2306.14544v1) | 2023-06-27 | 分开惩罚同一步概念重叠和跨步注意力消失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：双对象提示的代理消融，不证明通用属性绑定。 |
| [Localized Text-to-Image Generation for Free via Cross Attention Control](https://arxiv.org/html/2306.14636v1) | 2023-06-27 | 以一次前向中的注意力调制消费空间布局，分别观察定位、画质与墙钟；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留一个原生采样工作点，不采用题名的零开销外推。 |
| [On-Device Evaluation Toolkit for Machine Learning on Heterogeneous Low-Power System-on-Chip](https://arxiv.org/html/2306.14574v1) | 2023-06-27 | 分开整模型、编译后算子和静态 ELF 资源计量，以参数标签关联源层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留受限 uTVM/RIOT 板上计时案例，不把后端局部统计写成通用端侧或框架归因标准。 |
| [H₂O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models](https://arxiv.org/pdf/2306.14048v1#page=9) | 2023-06-27 | 仅论文增量：固定 20% KV 预算时对照近期留存与结合重击项的任务质量；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 读取、保留与淘汰](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)已区分未知未来下的不可逆留存及错删质量成本，本案保留历史量化反例。 |
| [Learning-to-Rank Meets Language: Boosting Language-Driven Ordering Alignment for Ordinal Classification](https://arxiv.org/html/2306.13856v1) | 2023-06-27 | 分开有序文字模板与跨模态成对约束，并用消融区分模板顺序和预测误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有序分类的 CLIP 配方与反例，不变更多模态表示或普通文本排序的主线判断。 |
| [PTVD: A Large-Scale Plot-Oriented Multimodal Dataset Based on Television Dramas](https://arxiv.org/html/2306.14644v1) | 2023-06-27 | 从完整剧集定位剧情事件跨度，分测事件检索与二元匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留有标注成本的中文电视叙事切片，不从该数据集改写通用视频监督与检索协议。 |
| [LongCoder: A Long-Range Pre-trained Language Model for Code Completion](https://arxiv.org/html/2306.14893v1) | 2023-06-27 | 区分周期性聚合 bridge 与按代码语法选出的 memory，保留当窗公开实现及无预训练消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是普通代码补全的受限稀疏上下文对照，不改变 KV 实际驻留、性能或通用代码行为判断。 |
| [Symbolic Chain-of-Thought Distillation: Small Models Can Also "Think" Step-by-Step](https://arxiv.org/html/2306.14050v1) | 2023-06-27 | 同解释条数下比较随机、似然和多样性等教师样本筛法；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留选样成本和强随机基线，不重复引入通用 CoT 蒸馏或改变 Ch29。 |
| [Language models are weak learners](https://arxiv.org/html/2306.14101v1) | 2023-06-27 | 以重加权样本生成自然语言摘要，再加权组合由摘要条件化的分类预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结模型和免参数训练不等于免调用；只保留表分类的比较和反例。 |
| [Chain-of-Thought Prompt Distillation for Multimodal Named Entity and Multimodal Relation Extraction](https://arxiv.org/html/2306.14122v1) | 2023-06-27 | 用训练期富视图监督文本条件化软提示，部署只需原文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是文本学生与富视图对照，不改变 Ch29 的训练／部署职责。 |
| [The Neuro-Symbolic Inverse Planning Engine (NIPE): Modeling Probabilistic Social Inferences from Linguistic Inputs](https://arxiv.org/html/2306.14325v1) | 2023-06-27 | 分开语言解析与有限模拟世界中候选目标后验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只测受控玩具情境对人类判断的拟合，不改变 Ch79 的执行责任或意图判断边界。 |
| [DomainStudio: Fine-Tuning Diffusion Models for Domain-Driven Image Generation using Limited Data](https://arxiv.org/html/2306.14153v1) | 2023-06-27 | 少样本适配时同时约束样本间相对差异与高频细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：留有限域适配的保真／多样性反侧，不改采样或适配默认值。 |
| [DragDiffusion: Harnessing Diffusion Models for Interactive Point-based Image Editing](https://arxiv.org/pdf/2306.14435v1) | 2023-06-27 | 用内部特征持续跟踪用户拖动点，在一个选定噪声时点优化 latent；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)已分开点、目标、可更新区域与软保真。 |
| [DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models](https://arxiv.org/pdf/2306.14685v1) | 2023-06-27 | 用可微光栅化把图像先验的梯度传回可编辑曲线参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只留矢量产物与像素域监督分工的受限案例，不当成直接生成 SVG 或可编辑性验证。 |
| [Faster Segment Anything: Towards Lightweight SAM for Mobile Applications](https://arxiv.org/html/2306.14289v1) | 2023-06-27 | 不重收早机制；保留图像编码蒸馏后复用 decoder 的初步对照和可证当窗整模型制品；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ViT-B 教师 mask 一致性和制品形态，不改变移动端速度或视觉分割精度契约。 |
| [Exploring the Robustness of Large Language Models for Solving Programming Problems](https://arxiv.org/html/2306.14583v1) | 2023-06-27 | 固定同一题集和判题，分模型比较题面包装对正确率的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：40 道普通入门题的格式对照，不改变通用程序正确性或评价契约。 |
| [Learning to Modulate pre-trained Models in RL](https://arxiv.org/html/2306.14884v1) | 2023-06-27 | 冻结 Decision Transformer，用轨迹状态选择 LoRA 模块并与任务 ID oracle 对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个仿真序列上的路由差距，不改变通用适配或真实环境假设。 |
| [InterCode: Standardizing and Benchmarking Interactive Coding with Execution Feedback](https://arxiv.org/html/2306.14898v1) | 2023-06-27 | 只采普通只读查询：用执行结果判定，并分列单轮与多轮反馈预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体查询集与评价器的有限比较，不为通用自动执行或隔离背书。 |

## 4. 证据与知识整合

### [Kosmos-2: Grounding Multimodal Large Language Models to the World](https://arxiv.org/html/2306.14824v1)

按综合 New #514 采用 v1 公告。Microsoft 作者卡与仓说明只写六月，未找到更早可定日的同内容公开原件；当前仓的通用任务数字不能倒填 v1。v1 [§2](https://arxiv.org/html/2306.14824v1#S2)先解析网页 caption 的名词块，用 GLIP 定候选框，经阈值和 NMS 筛选，再把名词块的框沿依存关系赋给扩展后的短语；GrIT 的约 91M 图、115M 片段与 137M 框是派生标签，不是人工独立核实的区域真值。[§3.1/3.3](https://arxiv.org/html/2306.14824v1#S3.SS1)把每张图切成 32×32 个量化格（224² 输入下每格 7×7），以两个格子 ID 表示框角，标记短语边界及框边界，多框另分隔。模型由 Kosmos-1 初始化，以新词表、训练混合和双向指令沿用自回归目标，不是把独立检测器的输出直接当对话返回，也不是训练全程没有检测教师。

[Table 2](https://arxiv.org/html/2306.14824v1#S4.T2)的 Flickr30k Entities test 零样本 R@1 为 78.7，GRILL 为 18.9，经该任务微调的 FIBER 为 87.4；按 ANY-BOX、IoU > 0.5，无法解码成框算失败。另一个口径 [Table 3](https://arxiv.org/html/2306.14824v1#S4.T3)用首个生成框计算 RefCOCOg test 准确率，Kosmos-2 61.65 vs zero-shot GRILL 47.5、微调 FIBER 87.32；不能与 R@1 跨协议合并。[Table 5](https://arxiv.org/html/2306.14824v1#S4.T5)未做指令微调的 Kosmos-1→2，Flickr30k caption CIDEr 65.2→66.7，而 VQAv2 46.7→45.6。1.6B 可训练参数、约 25B tokens、256×V100 是作者训练配置；比较没有隔离地址 token、GrIT 与训练混合的单一贡献，精度/推理成本不采用。框是二维引用、不是像素 mask、稳定对象 ID、3D 状态或控制许可。Ch23 已明确双向区域地址监督，以及坐标码、几何和自由生成数量需分验；保留 v1 的早期确例与反侧在本日，不为增加名字改书。

### [SugarCrepe: Fixing Hackable Benchmarks for Vision-Language Compositionality](https://arxiv.org/html/2306.14610v1)

按综合 New #430 采用 v1 公告，作者制品未核得更早可定日的同内容公开证据。[§3、附录 E Table 8](https://arxiv.org/html/2306.14610v1#A5.T8)把图像拿走，用独立于图像的常识 Vera、语法 Grammar 分别判断哪条 caption 更像自然文本；例如旧 ARO 的 VG-Attribution 上 Vera 无图仍达 82.59。这是测试构念的负控制，不是网络/系统攻击，也不等于视语模型一概不看图。为在受限条件下比较，作者在 COCO 上重建 ARO+CREPE 并统一成二选一、统一正文本来源；对比并非旧集的所有原始协议。

[§4.1 算法 1](https://arxiv.org/html/2306.14610v1#S4.SS1)把三层责任分开：用 ChatGPT 改写更流畅的难负例；人看图剔除仍真实的「假负例」；用 Vera 与 Grammar 的正减负分差在二维格中配对中心镜像，较大一侧抽到较小一侧的数量。后一步降低已知分差的符号捷径，却会改变样本组成；不能证明未测语体或更强文本基线无效。[Table 6](https://arxiv.org/html/2306.14610v1#S5.T6)最终 7,512 项分七种替换/交换/新增切片，两文字基线约 49–50%；OpenAI ViT-B/32 的对象替换 90.92%、对象交换 61.38%，对应人类估计 100%/99%，不能用对象替换掩盖交换。[Table 5](https://arxiv.org/html/2306.14610v1#S5.T5)相同 ViT-B/32 微调策略在重建 ARO+CREPE 的 Replace 从 77.06 到 94.51，而 SugarCrepe Replace 为 84.76 到 88.27；题集随负例生成和筛选改变，证明改进不宜跨协议继承，不能单因果归给某一种偏差。测试限图选文、对比式 VLM 与所测文本探针；作者用两张 RTX A6000 和 OpenCLIP evaluator，非吞吐/精度优劣对照，未复跑。生成、人核、抽样和重验都付费。

已在 [Ch66 负控制](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#负控制要指出切断了哪条信息通道)的 DSGym 与 TsT 段之间补一段：固定原图与正例、人核排除假负例、按实测文字分差镜像抽样，并保留各阶段人口；未参与筛选的无图探针另验是工程建议，不是论文已做的实验。[实际 PRE／POST](../_sources/daily-20230628/SUGARCREPE_INDEPENDENT.md)只通过此段和相邻衔接，不代表一般视觉能力提升或整日验收。

### [Computron: Serving Distributed Deep Learning Models with Model Parallel Swapping](https://arxiv.org/pdf/2306.13835v1)

§3 把 batch 依赖与 load/offload 队列分开：分片在 CPU 和其对应 GPU 间搬运，worker 异步传递加载条目，但计算须等本地参数完成；模型换入和换出可重叠，计时直到两者完成。§5.1/Figs. 5–7 在一台 Perlmutter 节点（EPYC 7763、四张 A100，各用 PCIe 4.0 x16）以约 24 GB FP16 OPT-13B、两实例交替阻塞、仅容一模型强制换模，固定模型比较 TP 与 PP。多链路缩短传输，但 TP 仍为每个较小张量发一条消息，消息固定成本不会按分片同比缩小；swap 仍占主要延时。§5.2/Figs. 8–9 用 TP=2/PP=2、三或六模型和合成到达测请求分布，部分请求明显慢于孤立换模。这不是生产负载、TTFT 或共享 PCIe 上行的保证。Ch54 已把共享路径计价、同机多路径传输和全部完成方可释放后继分开；Computron 是用固定模型分片恢复驻留的具体案例，不另写书。[独立证据与已有覆盖判断通过](../_sources/daily-20230628/SECOND_BATCH_INDEPENDENT.md)。

### [Mirage: Towards Low-interruption Services on Batch GPU Clusters with Reinforcement Learning](https://arxiv.org/pdf/2306.14086v1)

后继作业等前驱结束再提交时，队列等待进入服务中断；提前提交允许一段作业重叠，目标在中断与重叠之间计取代价。§§5–6 使用三套生产集群轨迹的时间分割，在 Slurm 仿真比较 reactive、均值提前量、集成与 RL；Figs. 8–9 按负载对一节点和八节点的两段 48 小时任务比较，轻载 Fig. 10 则可见某些中断更小的策略产生更多重叠，作者选择 MoE+DQN 折中。新作业启动、加载 checkpoint 与数据仍占节点；不能把可能重用的准备时间等同没有额外资源成本，亦未测其他租户被挤占的净效应。Ch63 已将等待分布、保守 admission 和共享预算分开；这次只保用户侧策略和反例在日报，不把 trace 仿真写成集群调度合同。

### [Restart Sampling for Improving Generative Processes](https://arxiv.org/html/2306.14878v1)

§4 解耦回加噪声与反向 ODE：回到较高噪声时刻不调去噪器，但重复下降要重新求值；§4.2 的条件 Wasserstein 界把此前误差收缩与额外求解误差分开，依赖所述 Lipschitz、状态/矩界与步长条件，不是生成质量定理。Table 1 的 CIFAR-10/EDM-VP 表中 Restart 43 NFE/FID 1.90，Heun 35 或 63 NFE 均为 1.97，不能当严格等预算或实测墙钟倍率。Fig. 4 增大重启次数先改善后退；Fig. 5 在 SD v1.5、512²、5,000 个 COCO 文本、不同 guidance 下分别对比 FID、CLIP 和 Aesthetic，132 NFE 对应该 CFG 口径下 66 步，不是 132 步或实测端到端时间。Ch24 已明确重新加噪往返是不同于改时间网格的路径选择，强度与原生基线、NFE 和完整成本分验；本案留早期确例，不另写书。

### [ViNT: A Foundation Model for Visual Navigation](https://arxiv.org/html/2306.14846v1)

以当窗 New #520 为准，作者视频的原始发布偏移换算也在北京时间 06-27，同一家族只计一次。[v1 §3](https://arxiv.org/html/2306.14846v1#S3)复用 GNM 的按速度归一化相对航路点，但将当前图和目标图共同编码为独立目标 token，与观测历史结合预测距离和局部动作；§4 的拓扑记忆、子目标生成和图搜索再把局部策略接到长时探索。不能把图规划收益全归模型骨干。[Table 3](https://arxiv.org/html/2306.14846v1#S6.SS2)测四种平台无接管时离起点的最大位移，未见过的 Go 1 为 45 m 对 GNM 8 m，Jackal 则 438 对 427 m；模型容量同变，指标不是目标成功率或实际避障安全。§6.3 的 CARLA 结果是整模微调，不与实机零样本合并。原文给出异构真实轨迹约百小时的训练数据量，长时路径还需图库维护、子目标生成与执行端，不用位移指标推断部署成本。依据 [Ch26 闭环主干](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)，仅在日报保留该目标接口与迁移切片，不改书。

### [Retrieving Supporting Evidence for LLMs Generated Answers](https://arxiv.org/html/2306.13781v1)

§§2–3 在 MS MARCO v1 dev 的 6,980 题上让 GPT-3.5-turbo 先答，再把问题和生成答案合入查询，由不同检索器拿回文本，最终仍由同一模型做支持判断。Table 2 对三类预测各抽 100 条手核，支持／否定／不相关判断的正确数为 80/71/74；这是按预测类别取样，不能求全人口准确率、召回或“幻觉占比”。三种检索器都吃组合查询，论文未给只用原问题的对照；不相关、弃答和事实为假也不合并。保留自验误差和独立证据的工程含义，不采用扩展查询提升真实性的结论；检索、reader、自验与人核均有成本。Ch66 的负控制与独立证据分责已有，不另写书。

### [Low-Rank Prune-And-Factorize for Language Model Compression](https://arxiv.org/html/2306.14152v1)

§§3–4 先做一阶非结构剪枝以取任务相关权重，再用按行简化的重要性加权 SVD 初始化分解；微调时随机用原稀疏矩阵替换因子作正则，部署产物是低秩权重而非运行时稀疏混合。Table 2 的 BERT-base/RTE，在相同参数比例 50% 时 LPAF 68.2 低于 CoFi 69.3，25% 时则 68.0 对 66.4；Table 1 参数递减及 FLOPs 是计算量证据，不是板上墙钟。剪枝排名、分解、混秩训练和目标后端验证都要付费；不从保留率或个别任务分数推统一加速。Ch49 已区分训练产物、质量许可和真实执行，不为该配方增独立正文。

### [Constraint-aware and Ranking-distilled Token Pruning for Efficient Transformer Inference](https://arxiv.org/html/2306.14393v1)

§4 让门控选择哪些层做 token 剪枝，预算决定保留多少，输入相关的注意力排名决定保留谁；排名蒸馏用于训练，不等部署再跑一套预测器，也不把门关闭解释为跳过整个 Transformer 层。Table 1 测独立评分模块的开销，Table 6 另在 8 核 Xeon 2 GHz、ONNX Runtime、batch=1 下计 BERT 推理：20News 512 tokens 为 347.6→47.0 ms，SQuAD 同表仍有 0.2 点质量反侧。训练蒸馏、实际选择与压紧和后端回归不能从 FLOPs 扣掉；不推 GPU、不同并发或自回归解码。Ch49 已有剪枝布局和硬件性能分验，这里保留单一执行证据。

### [Supervised Pretraining Can Learn In-Context Reinforcement Learning](https://arxiv.org/html/2306.14892v1)

§3 的行为历史可由次优策略采集，但查询状态的训练标签来自目标任务的最优策略，不是猜日志下一步；测试把观测与交互回写上下文，不做梯度更新。Fig. 3 的线性 bandit 对照把离线动作选择与在线累积 regret 分开，在线均值和标准误来自 200 个测试任务；线性特征映射跨该族任务固定，不能当异构真实 MDP 覆盖。§6/Theorem 1 对多步模型用额外历史条件版训练，并要求任务分布支持、理想拟合和 compliant 行为：记录动作在给定可见状态与已有历史后不能再由隐藏任务直接决定。该条件下比较的是轨迹分布与后验采样，不是给原始训练流程或任意历史保证等价。最优标签来源、训练预算与交互成本不能省略；只留该受限训练／推断分工，不据此改 Agent 自主更新的书稿判断。

### [Beyond Scale: the Diversity Coefficient as a Data Quality Metric Demonstrates LLMs are Pre-trained on Formally Diverse Data](https://arxiv.org/html/2306.13840v1)

New #82，§2.2 用 GPT-2 对文本批次提取近似 Fisher 表示，再取批对余弦距离的均值；不是词表计数或真实语料覆盖率。Table 1 比八份公开语料与混合，并把几乎反复同一 token 和近均匀随机 token 作为两端参考。后者可高分却没有自然语义；这两个数是该探针下的人为参照，不是任意分布的数学上下界。不同 tokenizer、批长、抽样或探针不继承比较；并未在同数据量下训练模型证明效用，亦不推知闭源训练集。多批计算与更换探针后的重验均有成本，只保留公开样本的异质性诊断。

### [DesCo: Learning Object Recognition with Rich Language Descriptions](https://arxiv.org/pdf/2306.14060v1)

New #186，§3.2 在训练查询中移除中心类别词、构造与画面可区分的负短语，让底座不能只凭类名跳过附加条件。Table 3 对同一 GLIP 底座直接加描述的前两行显示稀有类 AP 无提升，控制条件改变时盒／置信变化也很小；这是与上下文构题分开的消融。p.7 的 20.8→12.2 是另一试跑，不合并进该表。不要把描述更长当阅读证据，也不把检测描述当真值；生成、筛选正负短语及重训和消融均付费。只保留训练条件依赖案例，不与 SugarCrepe 的测试集构造等同。

### [RobuT: A Systematic Study of Table QA Robustness Against Human-Annotated Adversarial Perturbations](https://arxiv.org/html/2306.14321v1)

New #308，§§3–4 使用人工核过的普通表头、行列和问句变换。Post-Acc 在改动后的测试人口计分；R-Acc 只在原本答对的例子中看改后仍对的比例。Table 3 的 GPT-3.5 行重排切片为 Post-Acc 36.6、R-Acc 88.7，每类抽约 200 项；两数不能互换，也不能推出多数问题可解或跨任务稳健。需保原题与变换题的配对、合法性和逐切片分母；制备、审核、双侧调用均计费。只保留普通表 QA 评价，不延伸至攻防操作或总体安全结论。

### [Composing Parameter-Efficient Modules with Arithmetic Operations](https://arxiv.org/html/2306.14870v1)

New #530，§3.1 的操作在模块参数坐标做逐元素组合；对于 LoRA，分别相加两个因子一般不等于把完整有效增量相加，不能把已有 task arithmetic 说成这篇首创。Table 3 的 RTE/MNLI 合并 LoRA 平均 82.5，对单一模块最高平均 81.3，但对各任务各自的专用配置按作者表仍退 2.5、0.6 点；IA³ 平均无收益。Fig. 2 的两任务对系数敏感度也不同。资源账包括原适配器训练、同基座对齐、找系数和逐任务回归；不采用遗忘、隐私或普适可组合性主张。Ch30 已承载因子与有效增量不同、兼容和行为分项验收，只留案例。

### [Language Models as Knowledge Embeddings](https://arxiv.org/pdf/2206.12617v2)

Replace #677。[v2 版本说明](https://arxiv.org/abs/2206.12617v2)称修复数据泄漏后纠正部分结果；比 [v1](https://arxiv.org/pdf/2206.12617v1) 与 v2 Table 2，同名 C-LMKE BERT-base 在 FB15k-237 的 MRR 从 0.404 降到 0.306、Hits@10 从 0.556 降到 0.484，但 WN18RR MRR 为 0.598→0.619。§4 的训练细节也变，不能把所有差额单因归给泄漏；不采用 v2 跨两数据集均明显优越的矛盾叙述，也不把一次纠错当完整污染审计。仅记录该窗数值纠错；后到 v2→v3 文字收窄已由 07-01 日报验收，本日不重跑，不再计家族分。

### [Decoupled Diffusion Models with Explicit Transition Probability](https://arxiv.org/html/2306.13720v1)

New #32。§3.2 将信号演化和布朗噪声分开参数化，训练预测重建与噪声，不是往冻结 checkpoint 里插一个求解器。[v1 Table 1](https://arxiv.org/pdf/2306.13720v1#page=7)的无条件 CIFAR-10，DDM/LSGM 的 FID 在 10 NFE 是 13.92/27.64、1000 NFE 是 2.40/2.19，排序随预算反转。只报告此曲线读数；不能写作同底模消融、端到端省时或全预算最优。

### [Zero-shot spatial layout conditioning for text-to-image diffusion models](https://arxiv.org/html/2306.13754v1)

New #45。[v1 §§3–4](https://arxiv.org/pdf/2306.13754v1#page=6)从冻结的 2.2B LDM 内部交叉注意力构造掩码代理，在启用引导的去噪步用 BCE 梯度改噪声预测，仍需通过 U-Net 回传；默认只引导前半程。比较优先用同底座消融，分开外部分割器、Paint-with-Words 与异底座 Stable Diffusion。更强引导可提高部分掩码 mIoU，却使 FID 变差，小物体仍可能漏；没有为布局重训不等于推断免费。

### [Decompose and Realign: Tackling Condition Misalignment in Text-to-Image Diffusion Models](https://arxiv.org/html/2306.14408v1)

New #349。§3 让用户先配对文字片段和条件图，分别评分，再用配对分支注意力改写全局分支；需额外分支，不是自动解冲突。[v1 Table 1](https://arxiv.org/pdf/2306.14408v1#page=7) 深度条件中，**SD+ControlNet** 到该方法的文本相似度是 0.6971→0.7554，条件距离却是 91.54→93.24（越低越好）。不混入 T2I-Adapter，不宣称两项目标同步改进。

### [A-STAR: Test-time Attention Segregation and Retention for Text-to-image Synthesis](https://arxiv.org/html/2306.14544v1)

New #403。§3 在测试时用两个损失迭代更新 latent：同一步减少不同概念的注意力重叠，跨步保留先前已覆盖的概念，不需要用户掩码。[v1 Table 2](https://arxiv.org/pdf/2306.14544v1#page=8)的 animal–object 切片，无干预／仅保留／仅分离／两者为 0.78／0.83／0.82／0.84；是 BLIP 生成描述与提示的文本代理，不是独立属性真值。引导增加反传，不能推断全分布收益。

### [Localized Text-to-Image Generation for Free via Cross Attention Control](https://arxiv.org/html/2306.14636v1)

New #440。将用户布局直接注入前向交叉注意力，不逐步对掩码损失反传。[v1 p.7 COCO 对照](https://arxiv.org/pdf/2306.14636v1#page=7)中，同一 SD 2.1、V100、50 步，检测器 mAP50 从 0.0588 到 0.1650，KID 从 0.00733 到 0.00786（越低越好），墙钟从 9.20 到 9.28 秒；只在该工作点支持定位代理改善及其代价，不等于零开销或生成整体画质提高。

### [On-Device Evaluation Toolkit for Machine Learning on Heterogeneous Low-Power System-on-Chip](https://arxiv.org/html/2306.14574v1)

公告 #412。§§IV–VI 分开整模型的板上重复计时、uTVM RPC 的编译后算子测时与静态 ELF 资源。编译可融合或添加量化操作，参数标签只能辅助回到源层。[v1 Table V](https://arxiv.org/pdf/2306.14574v1#page=6) 在 STM32F746 的小型 TFLite sinus 模型中，第二个融合算子为 46.682 µs、占算子测时总量 80.23%，不是整模型墙钟占比；Tables III–IV 的跨板单模型测量关闭缓存，仅十次运行，不用来排通用板卡名次。

### [H₂O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models](https://arxiv.org/pdf/2306.14048v1#page=9)

New #180 只采用论文证据，不作机制首发。[06-21 公开推送的同一仓头](../_sources/daily-20230628/H2O_DELTA.md)已有近期窗口与高累积注意力位置的结合、基准脚本和吞吐；同任务配方已见，未在该同版仓树找到匹配的质量结果。[v1 p.9 Table 4](https://arxiv.org/pdf/2306.14048v1#page=9) 的 OPT-30B、5-shot COPA 中，Local 48 和 H2O 84 均用 20% KV 预算，Full 85 是不同预算参照。只支持该任务上应同预算测「留谁」，不说明物理显存减少到 20%、无损、端到端收益或新算法首发；选择、更新和物理回收须另行计价。按已核早仓与论文的差额采用该量化对照，不声称穷尽此前所有披露。Ch45 已分别处理不可逆留存、错删后的恢复与实际页／字节，无需另增书稿。

### [Learning-to-Rank Meets Language: Boosting Language-Driven Ordering Alignment for Ordinal Classification](https://arxiv.org/html/2306.13856v1)

New #88。[v1 §§3.2–3.3／Table 5](https://arxiv.org/pdf/2306.13856v1#page=8) 分开 RankFormer 的秩模板混合与图文语义／顺序的成对训练约束。Morph II 的两组消融模板顺序分相同（71.87%），年龄预测 MAE 却从 2.29 变为 2.13；模板嵌入的顺序不能代替图像侧验收。只采用所测有序分类的训练取舍；不把模板分当因果量，不推广到文本排名或生成顺序。成对构造和微调仍有成本，未作端到端性能评估。

### [PTVD: A Large-Scale Plot-Oriented Multimodal Dataset Based on Television Dramas](https://arxiv.org/html/2306.14644v1)

New #444。[v1 §3](https://arxiv.org/pdf/2306.14644v1#page=5) 让标注者先通看完整剧集，再将专业剧情句定位在视频上；95.3% 的定位记录可用连续跨度、4.7% 需多个片段，不能假设剧情证据都在单一短窗。[Table 3](https://arxiv.org/html/2306.14644v1) 在预训加任务适配下双向 Hit@10 为 17.5%／18.5%；另报的 89.1% 是匹配二分类，不是检索命中率。约 1,183 小时人工标注是这份题集的制备成本；所测是中文电视叙事和具体模型输入，论文 `p < 0.5` 不作为显著性证据。[作者项目页](https://ptvd.github.io/)只用于定位制品，不把本窗论文公告当数据或代码的公开时刻。

### [LongCoder: A Long-Range Pre-trained Language Model for Code Completion](https://arxiv.org/html/2306.14893v1)

New #541。06-27 06:15:36Z 的 [Public PushEvent `30026107140`](../_sources/daily-20230628/LONGCODER_INDEPENDENT.md) 证明 CodeBERT `refs/heads/master` 当窗公开推入 [LongCoder 实现目录](https://github.com/microsoft/CodeBERT/commit/7831e8df6b678a3060eeeb7de28a6caca65892c6)，不是把 Git 提交时间当公开时间。06-08 的 HF 根树已有权重、配置和分词文件，未列 README、单列代码或评估；由此不能断言权重内部从未实现早期机制，也不重计权重发布。

v1 §4 在单侧局部窗口之外分工：周期性 bridge 聚合较早代码块，memory 则从语法结构选取可被后续访问的位置。[v1 p.7 Table 6](https://arxiv.org/pdf/2306.14893v1#page=7) 的无预训练 Java Edit Similarity 为完整 60.81、去 bridge 57.48、去 memory 60.35、改等距 memory 60.42，只表明所测两种稀疏访问取舍不等价。§5.2 的局部 512 与最多保留 592 个历史 KV 是论文的配置边界，不是各行物理驻留相同或实测吞吐。公开实现证明制品存在，不验证推理性能；仅保留此普通代码补全对照，不改 Books。

### [Symbolic Chain-of-Thought Distillation: Small Models Can Also "Think" Step-by-Step](https://arxiv.org/html/2306.14050v1)

New #181。[v1 §§2–4 与 Fig. 7](https://arxiv.org/html/2306.14050v1#S4)从教师样本中按正确答案过滤，再以平均每题五条、相同总解释数比随机、嵌入聚类的多样性、教师似然及配额选样；不重收旧作已有的每题多解释蒸馏。随机是强基线，部分多样性设置更好，但子样本都没追上用完整样本池训练的模型。Table 2(b) 的 OPT-1.3B few-shot OpenBookQA，SCoTD 57.8 低于 label-only 59.8、高于单 greedy-CoT 48.8；协议含金答案过滤与解码差异。等条数不等 token 或花费，答对不证明解释是真实推理。

### [Language models are weak learners](https://arxiv.org/html/2306.14101v1)

New #207。[v1 §§3–4](https://arxiv.org/html/2306.14101v1#S3)用当前权重取样有标签表格记录，让冻结模型生成文本摘要，把摘要作为分类上下文，再用 AdaBoost 组合分类器；不是首次在冻结模型上做 boosting，也非任意分布里的弱可学性定理。普通 vehicle 切片中，50/10/40 划分、三个随机种子，GPT-3 Curie 的摘要分类器→Summary Boosting 测试错误率 0.510→0.410，Table 2 的同数据 XGBoost 为 0.260。只保此基线边界，摘要生成、序列化及多轮分类调用并未消失。

### [Chain-of-Thought Prompt Distillation for Multimodal Named Entity and Multimodal Relation Extraction](https://arxiv.org/html/2306.14122v1)

New #223。[v1 §3.4 与 Table 3](https://arxiv.org/html/2306.14122v1#S3.SS4)把带图像描述和 LLM 解释的训练富视图，与仅用原文本产生软提示的学生分开，再约束两侧预测；部署不在线取图或显式生成解释。MNRE F1：CoT+CPD 74.56，CoT+MV 70.41、CoT+PrefixD 71.62，直接用富视图的 CoT 仍为 74.74。不称恢复实例图像、解释可信或等成本；图像描述、解释生成和一致性训练是前置成本。

### [The Neuro-Symbolic Inverse Planning Engine (NIPE): Modeling Probabilistic Social Inferences from Linguistic Inputs](https://arxiv.org/html/2306.14325v1)

New #310。[v1 §§2–5／Fig. 2](https://arxiv.org/html/2306.14325v1#S3)用语言模型把已给场景、规则与观测动作转成符号条件，再由预设的有限世界和行动模型计算目标后验；不是由 LLM 直接选目标，也非行动策略更新。四类玩具变体共 18 个刺激，46 人中排除 6 人后以每刺激人类均值作参照。NIPE 与该参照的相关 R=0.927，直接零样本 GPT-4-0314 为 0.658；两侧采样协议不同，世界模型、手设成本与解析未单独消融，相关不是后验校准或真实意图识别。只保玩具评价证据，不作执行权限或安全主张。

### [DomainStudio: Fine-Tuning Diffusion Models for Domain-Driven Image Generation using Limited Data](https://arxiv.org/html/2306.14153v1)

New #240。v1 §§3–4 对齐成对生成样本的相对相似关系，另外约束高频细节，不是逐像素复制教师。Table 1 的训练近邻 Nearest-LPIPS 与类簇内部 Intra-LPIPS 各自衡量不同对象。Appendix B Table 7 在 10-shot 下把相似项权重从 0.5 加到 2.5，FID 从 71.77 降到 64.08，Intra-LPIPS 从 0.572 降到 0.543，且作者报告强约束下视觉不自然；不是保真、多样性和感知质量一起改善。只保 256²/A6000 和所测少样本适配，适配训练、采样和单独评估均计费。

### [DragDiffusion: Harnessing Diffusion Models for Interactive Point-based Image Editing](https://arxiv.org/pdf/2306.14435v1)

New #358。[v1 §2／Fig. 2](https://arxiv.org/pdf/2306.14435v1#page=4) 先对单图做 UNet LoRA 和反演，再在一个选定噪声时点反复更新 latent，用内部特征更新拖动点，未编辑区是软约束。单噪声时点不等一次模型求值，最后仍要去噪；Figs. 3–4 仅作图示，不回填后出的 DragBench。要分别验目标位移、原图外观和端到端代价；[Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)已写对应关系、latent 更新与保持边界，不另改书。

### [DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models](https://arxiv.org/pdf/2306.14685v1)

New #456。[v1 §§3–5](https://arxiv.org/pdf/2306.14685v1#page=9)用可微光栅化将像素域扩散先验的梯度传给曲线控制点和不透明度；可编辑的是曲线产物，不是扩散模型直接解码 SVG。§§5.2–5.3 的 CLIP 文图余弦为本法 0.3494、Canny 0.3280、CLIPasso 0.3075；同族代理不等人评、编辑成功或更快，Fig. 7 的反侧主要为质性。前置采样、光栅化和逐样例迭代均计费；不认证最少笔画或通用编辑接口。

### [Faster Segment Anything: Towards Lightweight SAM for Mobile Applications](https://arxiv.org/html/2306.14289v1)

New #296。[两条公开推送及确版 notebook](../_sources/daily-20230628/MOBILESAM_RVT_INDEPENDENT.md)区分窗前 06-26 的 `29990097313`（TinyViT 编码器权重，旧 notebook 仍读取原 SAM 成品）与当窗 `30026177387`（06-27 14:19:20 北京时间，含 image/prompt/mask 三部分的整模型 checkpoint）。这是制品差额，不重收早公开的换编码器机制，不另计家族或声称运行复现。[v1 §3.2／Table 2](https://arxiv.org/pdf/2306.14289v1#page=5)仅采用 ViT-B 的解耦蒸馏比较：200 个同提示样本对 teacher mask 的 mIoU 为 0.72→0.75，预算、数据、批量、步数和 GPU 不匹配。不是人工真值、TinyViT 指标、速度或单机制的因果证明。

### [Exploring the Robustness of Large Language Models for Solving Programming Problems](https://arxiv.org/html/2306.14583v1)

New #414。[v1 §§4–5／Table 1](https://arxiv.org/html/2306.14583v1#S5)在 40 道 AOJ ITP1 英文入门题上，每种格式、每个模型、每题生成 100 份，用同题测试判定。Raw HTML→Fully Markdown，题均 solved rate 为 Codex 30.9%→39.9%、ChatGPT 90.1%→89.0%、InstructGPT 75.9%→74.5%；不是 pass@100。方向随模型改变，且改题意的试验另有评价目的，不能并到格式结果。不据此判训练记忆、普遍正确性或任一格式的净收益。

### [Learning to Modulate pre-trained Models in RL](https://arxiv.org/html/2306.14884v1)

New #536。[v1 §2.2](https://arxiv.org/html/2306.14884v1#S2.SS2)用轨迹状态表示的均值查询学习的键，从池中选 LoRA 模块，主干 DT 冻结；oracle 另得任务 ID。[Appendix H Table 7 的训练终点](https://arxiv.org/html/2306.14884v1#A8.T7)，L2M／oracle／全参 FT 的 CW10 平均成功率为 0.65／0.77／0.09，DMC6 归一化分为 0.43／0.70／0.24，不合并单位。主文 §3.3 另报 76%／75% 的 oracle 数，未与附录数合写。CW10 每任务 100K 更新步不等训练、数据或环境交互全成本一致；路由与模块池有费用，只保仿真任务的局部差距，不写成无遗忘或真实环境保证。

### [InterCode: Standardizing and Benchmarking Interactive Coding with Execution Feedback](https://arxiv.org/html/2306.14898v1)

New #544。只采用其普通只读查询评估。v1 §4.2 比较执行结果而不是查询文本；满分要求参考记录集合及顺序匹配。[Table 2](https://arxiv.org/html/2306.14898v1#S5.T2) 的 SQL 全集 GPT-4 单轮为 9.1%，最多十轮 Try Again 为 73.7%；可见信息和尝试次数一起改变，不是等算量或可单独归因给反馈的比较。不采用其他任务，不能用此查询集认证通用程序正确性、隔离或自动执行能力。

## 5. 缺口与下一步

以下均为终态保留项，不用于正面证据、Books、无遗漏断言或性能结论。仅按各项条件定点重开：

- **机构同期目录：** OpenAI／Anthropic 的注册 Research，Google Research／DeepMind Publications、FAIR，以及 Qwen、DeepSeek、Moonshot、Z.ai、Seed、Baidu、MiniMax 的未覆盖入口，只有恢复能按北京时间 06-27 核验的第一方同期目录／分页，或取得能绑定本窗的具名技术原件时，才重开 §2 对应行。Meta 硬盘故障卡另需能证明与项目直接相关的同期正文或出版方可比较摘要；Baidu 另需具名新增技术原件或原始评测协议。混元仅在暂停明确解除后重开。
- **SQL-PaLM #885：** [v2/v3 版差](../_sources/daily-20230628/DISCOVERY.md#具名-replace-的初轮版差)只证明新增动态结果表链接和措辞订正。仅在取得可定日到 06-27、可与前版比较的表格快照且含实质新结果时重开；后到动态表不代同期证据。
- **RVT #543：** [早期 PDF 指针与正文回放](../_sources/daily-20230628/MOBILESAM_RVT_INDEPENDENT.md)跨北京午夜，arXiv 没有独立增量。只有取得可界定同版作者 PDF 开放日的同期公开正文回放或公开送达记录时才重开日期裁决。

## 6. 复核

复核者：本轮非作者主协调（整日）；Einstein、Raman 及行为尾批接力复核者各按分项回执
结论：通过

[整日独立回执](../_sources/daily-20230628/FINAL_INDEPENDENT.md)已回读实际 §§2–5、同窗原件、分层排除和 Books 处置。确认 14 个注册日源均列明检查或限制，两份 arXiv 原榜哈希一致，主题检索范围与停止位置清楚；OpenAI／Anthropic 的 News、定日检索与 Alignment 不代同期 Research 全量目录，Seed 的年筛也不代同期实录。

36 项均核定日期、确版、证据与 Books 判断：32 项标准审阅、4 项深入审阅（含 1 项重要纠错、不重评分）；29 项仅报告、6 项已有覆盖、1 项整合。[SugarCrepe 独立 PRE／POST](../_sources/daily-20230628/SUGARCREPE_INDEPENDENT.md)验证 Ch66 的单一写入与相邻段落。具名排除与批次依据见[发现账](../_sources/daily-20230628/DISCOVERY.md)、[版本差额](../_sources/daily-20230628/TAIL_SCREEN_20261222.md#三组-replace-的实际版差)、[后批筛选](../_sources/daily-20230628/TAIL_NEXT_20261222.md#已关闭的作者筛选)和[整日回执所链接的各项独核](../_sources/daily-20230628/FINAL_INDEPENDENT.md#候选排除与-books)。

机器校验：`validate_research.py` 的 V3 结构／一致性校验通过（1 份报告）；窗口测试 42 项通过。机器校验不替代上述独立回执。
