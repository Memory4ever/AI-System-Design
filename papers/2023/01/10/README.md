# Daily Research — 2023-01-10

**规范：** V3
**窗口：** 2023-01-09 ～ 2023-01-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:43:59+08:00

## 1. 结论

压缩激活前先问能不能直接归约，其次再问值不值得压缩。Ch37 增补线性投影与稀疏索引的区别；代码数据的安全反例由 Ch72 已有论证承接。arXiv 宽表 250 条，主题筛选后纳入 11 个首发和 2 个重要修订家族，13 项均已审阅，1 项整合、1 项已有覆盖、11 项仅报告。机构目录限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；Shared Foundations 为通用湖仓改造 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [当日 CS 三段公告及筛选](../_sources/daily-20230110/DISCOVERY.md)；按清单 12 类查模型、训练、推理、平台与 Agent，查完当日列表 | 已检查 | 仅限主题切片 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Does compressing activations help model parallel training? · 2301.02654v1](https://arxiv.org/html/2301.02654v1) | 2023-01-09 | 激活压缩会改变 TP 归约路径，链路与编解码共同决定整步代价；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-TENSOR-PARALLEL [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#为什么-tp-偏好高速互联) |
| [TrojanPuzzle: Covertly Poisoning Code-Suggestion Models · 2301.02344v1](https://arxiv.org/html/2301.02344v1) | 2023-01-09 | 静态源数据检查和通用困惑度不能替代更新后的代码安全回归；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Filtering, Distillation, and Hard Negatives for Vision-Language Pre-Training · 2301.02280v1](https://arxiv.org/html/2301.02280v1) | 2023-01-09 | 过滤既改变正例覆盖也改变重复率，需与难负例训练分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：迁移方向随任务变化。 |
| [What You Say Is What You Show: Visual Narration Detection in Instructional Videos · 2301.02307v1](https://arxiv.org/html/2301.02307v1) | 2023-01-09 | 允许整段没有正例，改变教学视频对齐信号的构造；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖步骤说明及转录。 |
| [HierVL: Learning Hierarchical Video-Language Embeddings · 2301.02311v1](https://arxiv.org/html/2301.02311v1) | 2023-01-09 | 片段叙述和视频摘要应在哪个尺度对齐有同监督量反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖层级标注和选择题协议。 |
| [Training trajectories, mini-batch losses and the curious role of the learning rate · 2301.02312v1](https://arxiv.org/html/2301.02312v1) | 2023-01-09 | 参数平均与步长调度的对应需要匹配梯度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：简化动力学不覆盖完整训练轨迹。 |
| [CHARM: Composing Heterogeneous Accelerators for Matrix Multiply on Versal ACAP Architecture · 2301.02359v1](https://arxiv.org/html/2301.02359v1) | 2023-01-09 | 任务图中小矩阵的权重影响是否要划出异形执行单元；2 + 2 + 2 = 6 | 标准完成 | 仅报告：部署收益限于具体板卡和矩阵组合。 |
| [CodeTalker: Speech-Driven 3D Facial Animation with Discrete Motion Prior · 2301.02379v1](https://arxiv.org/html/2301.02379v1) | 2023-01-09 | 运动码本编码什么，决定跨说话人的重建与口型误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限人脸运动先验。 |
| [Exploring Efficient Few-shot Adaptation for Vision Transformers · 2301.02419v1](https://arxiv.org/html/2301.02419v1) | 2023-01-09 | 监督适配的获益与测试类别距基类的关系有关；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据是跨域视觉分类。 |
| ["No, to the Right" -- Online Language Corrections for Robotic Manipulation via Shared Autonomy · 2301.02555v1](https://arxiv.org/html/2301.02555v1) | 2023-01-09 | 执行中纠正语言可以调整人操纵的低维动作空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工输入、状态可见性和额外示范共同限定结果。 |
| [Beyond web-scraping: Crowd-sourcing a geographically diverse image dataset · 2301.02560v1](https://arxiv.org/html/2301.02560v1) | 2023-01-09 | 区分地域代表性与采集渠道，需要等量替换和异源复测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能把分类训练收益归给 CLIP。 |
| [Towards Fast Adaptation of Pretrained Contrastive Models for Multi-channel Video-Language Retrieval · 2206.02082v2](https://arxiv.org/html/2206.02082v2) | 2023-01-09 | 重要修订：视频转词的评价新增视觉编码器替换对照；不重复评分 | 深入完成 | 仅报告：多处预训练和词表资源并未对齐。 |
| [Fast and Low-Memory Deep Neural Networks Using Binary Matrix Factorization · 2210.13468v2](https://arxiv.org/html/2210.13468v2) | 2023-01-09 | 重要修订：从图像网络扩至语言建模，压缩有困惑度代价；不重复评分 | 深入完成 | 仅报告：存储估计没有提供实机执行计划。 |

## 4. 证据与知识整合

以下为作者实验或推导，未作复现。质量对照不据以比较部署速度；未列硬件、精度、批量等不作跨配置推断，非在线负载不适用服务并发、生成长度与 SLO。

### [Does compressing activations help model parallel training? · 2301.02654v1](https://arxiv.org/html/2301.02654v1)

§3.2–3.3：Megatron-LM 中线性编码可先 AllReduce 再解码（前提是共享同一无偏置映射）；各卡独立选 Top-K 则不能按压缩后的序号相加，作者换 AllGather，仍要按索引合并。PP 是点对点传输，其量化实现反向仍送完整尺寸梯度。§4.1–4.3 表 1、3、5：BERT Large FP16、微批 32、序列 512，最后 12 层降到 50 维（A1）；TP4/PP1 四卡 V100 微调，平均迭代在本地 PCIe 机器从 736.01 到 624.62 ms，在 AWS p3.8xlarge NVLink 机器从 261.48 到 270.22 ms。不同机器，不能隔离互联因果；TP2/PP2 的 GLUE 表另有 CoLA、RTE 风险，不能拼成同配置无损加速。Ch37 在 FP4 分组代价之前补上求和兼容性与反例。

### [TrojanPuzzle: Covertly Poisoning Code-Suggestion Models · 2301.02344v1](https://arxiv.org/html/2301.02344v1)

§VI-A–D、表 I、图 9：作者比较 CodeGen-Multi 在干净与受污染 Python 数据上的微调。350M 模型在固定万份文件上的平均困惑度走势相近，面向风险情境的补全检查仍有不安全建议；2.7B 另有受限示例。多次候选中至少一次命中不等于单次实际采用率；§VII 未验证通用清洗保证。Ch72「资产边界也存在于训练数据到更新 artifact 的转换」已分开数据准入、版本绑定的独立行为回归与回退，代码情境仅扩充反例。

### [Filtering, Distillation, and Hard Negatives for Vision-Language Pre-Training · 2301.02280v1](https://arxiv.org/html/2301.02280v1)

§3–4.2 表 1–3：DiHT 的 ViT-B/32 对照组均处理 40 亿样本，剪掉缺动作的图文对改善复杂文本对齐，却伤 ImageNet 物体识别；唯一对减少也改变重复率。冻结教师给出概念软目标，HN-NCE 在分母重加权难负例，作者观察到互补收益，不能将整套增益算给过滤。表 4 的 PMD 含 COCO 和 Flickr 训练样本，不能当严格零样本证据。

### [What You Say Is What You Show: Visual Narration Detection in Instructional Videos · 2301.02307v1](https://arxiv.org/html/2301.02307v1)

§3.1、图 2/4/5：按转录与关键步骤的句子相似度选出 32 小时训练正例；VND 从头训练优于把全部 331 小时当正例的时间容差基线。词义接近但没有演示仍会误选；表 2 还需 HowTo100M 伪标与重训，不能据此认定仅靠对时或仅靠语音就能验证画面。

### [HierVL: Learning Hierarchical Video-Language Embeddings · 2301.02311v1](https://arxiv.org/html/2301.02311v1)

§3.3–3.5、表 1：聚合片段特征与整段摘要对比，并保留局部配对。Ego4D 上把同量摘要随机配给短片，整体弱于分层方案，EgoMCQ 跨视频小项例外；只训摘要又损害片段辨认。额外摘要与聚合成本真实存在，SummaryMCQ、ShuffleMCQ 的收益不证明开放世界意图理解。

### [Training trajectories, mini-batch losses and the curious role of the learning rate · 2301.02312v1](https://arxiv.org/html/2301.02312v1)

§4 引理 2、表 1 与图 5–7：若沿两条轨迹同批梯度不变，可把参数平均改写为对历史更新重加权。ImageNet 上 ResNet-34、动量 0.9 的 SGD 实验中，两点平均与对应日程损失接近，参数和梯度方向却分离。以日程省去保存平均权重是待检选择，不能据此互换 Adam 训练状态。

### [CHARM: Composing Heterogeneous Accelerators for Matrix Multiply on Versal ACAP Architecture · 2301.02359v1](https://arxiv.org/html/2301.02359v1)

表 5–8、图 8：在 VCK190 上按矩阵尺寸分配不同规模的 AI Engine 阵列，并按依赖交错多任务。BERT、ViT 的矩阵吞吐以两种引擎组合最佳，NCF 也有小矩阵，但占计算量不足 0.8%，单引擎反而最优；复制八份还会牺牲复用。流水线要有足够独立任务，后到任务可能等更久；矩阵吞吐不是在线请求延迟。

### [CodeTalker: Speech-Driven 3D Facial Animation with Discrete Motion Prior · 2301.02379v1](https://arxiv.org/html/2301.02379v1)

§4.5 表 3、图 7：自重建训练码本，再以语音自回归查询。比把形状混入码本，单独编码运动在 VOCA-Test、BIWI-Test-A 重建误差更低，后者口型顶点误差也降。更多部件会过拟合，§5 还承认形状与运动独立是假设；此对照没有证明离散化总胜连续回归。

### [Exploring Efficient Few-shot Adaptation for Vision Transformers · 2301.02419v1](https://arxiv.org/html/2301.02419v1)

§4.1、§4.3.1、图 3 和表 3：DINO ViT-small 上用类别原型初始化逐层 K/V 前缀，配合偏移适配和原型正则；比去掉正则，多数域有益。Meta-Dataset 十域中，加 ImageNet 基类监督有利于相近类别，却拖累其他域。每个测试任务还要用支持集更新，不能由参数少推断净时延优势。

### ["No, to the Right" -- Online Language Corrections for Robotic Manipulation via Shared Autonomy · 2301.02555v1](https://arxiv.org/html/2301.02555v1)

§4.2、图 3–4、§5：LILAC 编码最近一句话，按状态依赖门控并生成正交动作基，由人输入坐标。12 人在 Panda 的五种操作中，比单轮共享控制及模仿策略更常完成抓取、搬运和整项任务。额外纠正示范、已知物体位置及人工在线干预未消除，不是自主控制或安全保证。

### [Beyond web-scraping: Crowd-sourcing a geographically diverse image dataset · 2301.02560v1](https://arxiv.org/html/2301.02560v1)

§6 表 4：CLIP ViT-B/32 零样本识别 40 类时各区准确率不同。§7 表 7、图 10 是另一条 ImageNet 分类训练线：固定总量与类平衡替入非洲或东南亚样本，本区增益超过欧洲；加入 GeoDE 后在 DollarStreet 也有平均改善。众包有成本，同渠道采集仍影响分数，不是全球代表性证明。

### [Towards Fast Adaptation of Pretrained Contrastive Models for Multi-channel Video-Language Retrieval · 2206.02082v2](https://arxiv.org/html/2206.02082v2)

[v1 表 2](https://arxiv.org/html/2206.02082v1)已有离散词配文本编码器；v2 §3.4、§4.2–4.4 表 2 同时列 S3D 和 CLIP。用下游问答名词、动词建词表，每个视觉向量召回 15 个词，池化后交文本模型。固定 ASR 输入，换 CLIP 后 How2QA 准确率由 84.6 到 93.2，超过 FrozenBiLM 的 86.7，但 ActivityNet-QA 为 41.4 对 43.2。额外多模态预训为零不含既有编码器、词表、ASR 与适配；不能推断普遍优于连续表示，亦未改变 Ch23 连续与离散表示的取舍。

### [Fast and Low-Memory Deep Neural Networks Using Binary Matrix Factorization · 2210.13468v2](https://arxiv.org/html/2210.13468v2)

[v1 表 I–II](https://arxiv.org/html/2210.13468v1)是 LeNet；v2 算法 1、§III 与表 XII 将二值因子配实数矩阵的训练扩至 PTB 两层 LSTM，除输出映射外均分解。按二值 1 位、实数 32 位计，650 维模型 FLM-DNN 的估算存储低于 SMF，困惑度却为 93.51 对 92.92，原模型为 82.7；1500 维也反退。故不能照搬结论的保精度概括，更无 Ch49 所需的实际低位内核与时延证据。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：两篇 EMNLP 2022 早稿的公开月份为 2022-12，见筛选记录 N11、N48。若补对应历史窗口，先核会议或作者更早正文日期；不在本窗重列。

## 6. 复核

复核者：主协调者（非作者，独立于 jan_b）

结论：通过

核对公告三栏和主题边界、13 个家族的日期、审阅依据与处置，包括两项修订的新增对照。核查 N102/106、R155 安全边界、R164 撤回、R193/214/247 变更及 N11/48 早稿，抽查 N2/22/23、R235 和 Meta 湖仓条目；未全审宽表。回查激活压缩 v1 §3.2–3.3 及表 2–3，确认 Ch37 实写的线性条件、索引反例及不同机器限制，Ch72 已有数据准入与行为回归的区分。 V3 单份校验通过。

补核（2026-12-27T22:37:53+08:00）：early_audit 按公告逐一核对 13 项题名和版本，确认补全的 10 个题名与证据段匹配，另查 DiHT 和 LILAC 原文。候选与 Books 处置不变。独立复核和 V3 校验通过。
