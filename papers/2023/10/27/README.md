# Daily Research — 2023-10-27

**规范：** V3
**窗口：** 2023-10-26 ～ 2023-10-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T22:58:19+08:00

## 1. 结论

已核的设计差额分别出现在数值格式、模型架构、检索路径、训练拓扑、生成语料与评测口径。低比特容量不能代部署时延，命中证据不能代替读取全文，分片易配置也不决定质量与时间排序。DoReMi 子版改了表头的量纲与配置说明；API-Bank 扩了评测人口且父版对话分母有冲突。原四项及上一批十项已有独立回执。最后一组收 DDCoT 和 DEFT 的确版工作点，另三项不重收已在窗前公开的机制。无 Books 改动。

## 2. 来源覆盖

以 [当日来源账](../_sources/daily-20231027/DISCOVERY.md) 为复查入口。UTC 窗为 10-25 16:00 至 10-26 16:00，左闭右开；相邻档日期不作本窗覆盖依据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 实读 1,481 日期字段，07:00Z 命中 [Frontier Risk and Preparedness](https://openai.com/index/frontier-risk-and-preparedness/)，主要是介绍拟建能力与职责，不是规则细节或实测 | 受阻 | RSS 不代 Research 原目录；缺同期可枚举研究发布或可定日的其他正文 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的 10-25～27 旧站确址 CDX 无 200 | 受阻 | 缺可读同期目录或带日期技术条目，不能以旧档空数组认定无发布 |
| SRC-GOOGLE-AI | 查 [Research 10 月 Blog](https://research.google/blog/2023/10/) 26 日两条：Spectron 同 v3 早证据，MLCommons 系成立预告；[DeepMind 5630](https://deepmind.google/research/publications/5630/) 属神经科学范围外，两篇有 Google/DeepMind 作者的确版由原榜纳入 | 受阻 | Research `/pubs/` 与 DeepMind `/research/publications/` 同期 CDX 无 200，团队署名不能代完整机构目录 |
| SRC-META-AI | 旧站[窗内实存首页](https://web.archive.org/web/20231026070742id_/https://research.facebook.com/)和相邻快照的精选论文区无新条目；现旧 Publications 精确路径无可用同期存档；[具名目录项](https://ai.meta.com/research/publications/dynamic-subgoal-based-exploration-via-bayesian-optimization/)已去重，另有团队署名的 LLM-FP4 从原榜纳入 | 受阻 | 首页精选不代 Publications；需要可枚举同期 Research 目录或具名可定日发布正文 |
| SRC-QWEN | [Blog](https://qwenlm.github.io/blog/) 同期 CDX 未恢复；博客源仓、Qwen、Qwen-VL 三个默认分支限窗 API 重查均 200 空数组；导航摘要与 [10-31 通义 2.0 官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2) 不符 | 受阻 | 默认分支无匹配提交不证无公开事件；需可定日的正式历史公告、公开 ref 或模型制品 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 同期 CDX 未恢复；[DeepSeek-Coder 默认分支限窗](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-10-25T16%3A00%3A00Z&until=2023-10-26T15%3A59%3A59Z&per_page=30)重查 200 空数组。[DreamCraft3D 作者页同窗回放](https://web.archive.org/web/20231026054747/https://mrtornado24.github.io/DreamCraft3D/)实载项目展示及署名，Code 控件禁用，机构代码仓可见默认分支最早保留提交在 12 月 | 受阻 | 已核具名展示，不当代码或新机制发布；其窗前表格确版与机构全目录仍分开，只按具名原件或可枚举同期入口恢复 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 同期 CDX 未恢复，[早站默认分支限窗](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2023-10-25T16%3A00%3A00Z&until=2023-10-26T15%3A59%3A59Z&per_page=30)重查 200 空数组 | 受阻 | 需同期 Kimi/Moonshot 技术目录或具名公开稿；仓与后起博客均不证明当日无发布 |
| SRC-TENCENT-HUNYUAN | 用户要求保持暂停，未访问 | 受阻 | 只在用户授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 同期 CDX 未恢复；[ChatGLM3 当前 main 最早提交](https://github.com/zai-org/ChatGLM3/commit/bd5bfb247316f4cff396a4c079217da40c6c772d)是北京 10-27，不用提交时钟冒充公开时刻 | 受阻 | 本窗缺可读同期栏目或足以绑定当窗发布的旧 ref、公告/制品 |
| SRC-BYTEDANCE-SEED | [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) US locale 11 条、无续页，当窗前后为 10-20 SALMONN 和 11-18 Make Pixels Dance | 受阻 | 只闭现行明细切片，缺同期可枚举官页及其他具名技术资产 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 同期 CDX 未恢复；现 ERNIE 仓默认分支始于 [2025 首提交](https://github.com/PaddlePaddle/ERNIE/commit/1f0849ed820776448580f3150546f7a9b0e7a68e)，百度[官方版本介绍](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)确认 4.0 邀请测试在 10-17 | 受阻 | 不以后起代码替 2023 发布；需同窗可枚举旧目录或能定日的旧技术制品 |
| SRC-XIAOMI-MIMO | [集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 首款 MiMo 在 2025 年发布 | 不适用 | 仅限 MiMo 研究线 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog) 同期 CDX 无 200，后起 MiniMax-01 仓限窗 API 限流 | 受阻 | 不以现代仓代早期发布，需同时期可定日 abab 技术正文或目录 |
| SRC-ARXIV | [同期原榜](https://web.archive.org/web/20231026103551id_/https://arxiv.org/list/cs/new)实取 373 New、36 Cross、261 Replace；完成本日续跑的限定主题题摘、具名版本差与最后五项，止于[来源账](../_sources/daily-20231027/DISCOVERY.md)所列范围 | 已检查 | 只代表约定主题检查；早稿及部分时间不明的技术差额隔离，见 §5；不称宽榜逐项精读或无遗漏 |
| SRC-OPENREVIEW | 定点核 [CLEX](https://openreview.net/forum?id=wXpSidPpc5)、[TD-MPC2](https://openreview.net/forum?id=Oxh5CstDJU)、[SEDD](https://openreview.net/forum?id=71mqtQdKB9)、[TiC-CLIP](https://openreview.net/forum?id=TLADT8Wrhn) 等既有家族，以及最后五项的同题记录；三条 ICLR 题摘用固定的 10-15 导出复点 | 受阻 | 具名早期表格的首公开或版差仍缺确版；不以后期会稿代替，逐项重开见 §5 |
| SRC-MLCOMMONS | [当日 MLCommons 公告](https://mlcommons.org/2023/10/mlcommons-announces-the-formation-of-ai-safety-working-group/)和 [Google 对应公告](https://research.google/blog/supporting-benchmarks-for-ai-safety-with-mlcommons/)是同一工作组事件 | 已检查 | 首阶段取已有 HELM 为基础、筹建测试池和汇总规范，未给可执行 benchmark、分母或分数，不视作技术产物发布 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [1-PAGER v1](https://arxiv.org/html/2310.16568v1#S7) | 2023-10-26 | 把语料索引变成生成时约束，使同一过程输出搜索路径和答复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先沿一条证据走完检索与生成)分开命中、实际可见证据和输出归属。 |
| [ConvNets Match ViTs v1](https://arxiv.org/html/2310.16764v1) | 2023-10-26 | 用适配同后端的预算估算挑战架构固定排序，并区分预训练验证 loss 与迁移结果；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md) 已分规模拟合、模型配方与留出任务，不能从本例为新任务选择模型。 |
| [LLM-FP4 v1](https://arxiv.org/html/2310.16836v1#S5) | 2023-10-26 | 搜索浮点格式和剪裁，并把部分激活通道缩放重参数化到权重侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)分开量化数学、数值回归、格式落地和净执行成本。 |
| [Redco v1](https://arxiv.org/pdf/2310.16355v1#page=3) | 2023-10-26 | 同四张 A100、相同模型/名义精度对照训练布局工具，显示运行时间与 PPL 排序并不相同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md)已有成对布局与通信；不把有限配对改成训练框架选型结论。 |
| [QMoE v1](https://arxiv.org/html/2310.16795v1#S5) | 2023-10-26 | 分开专家三值量化与码流实际可消费的空间收益，在巨型 Switch 上同时给驻留量、损失和端到端边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 可逆权重压缩与低精度近似](../../../../books/part-05-inference-system/49-tensorrt-llm.md#可逆权重压缩与低精度近似要分别验收)已要求分别验编码恢复、近似质量与实际消费费用。 |
| [CommonCanvas v1](https://arxiv.org/html/2310.16825v1#S6) | 2023-10-26 | 把图源许可切片、缺文字监督和模型容量分别列出，并给大小两类模型在同人评协议的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA` [Ch27 采集授权与拆分边界](../../../../books/part-04-training-system/27-data.md#采集授权与拆分边界)已有分区来源和用途审计；此工作点不定义普遍的语料规模或监督配方。 |
| [RECAP v1](https://arxiv.org/pdf/2310.16656v1#page=7) | 2023-10-26 | 固定一组图像与继续训练预算，区分原字幕、教师重标、自动指标和人工提示遵循；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 采集协议](../../../../books/part-04-training-system/27-data.md#collection-protocol-为什么先于-filtering-定义数据)已有按缺失监督选择字幕及独立检查模型/任务回归的边界。 |
| [DoReMi v3](https://arxiv.org/html/2305.10429v3) | 2023-10-26 | 重要修订：平滑参数、消融量纲及 oracle 对照资格的实质澄清；保留相同结果，不重复评分 | 深入完成 | 仅报告：`TRAIN-DATA` [Ch27 数据分布就是优化权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)不依赖这组参数默认值或特定表头。 |
| [API-Bank v2](https://arxiv.org/html/2304.08244v2#S7) | 2023-10-26 | 重要修订：评测集扩充、训练集与 Lynx 对照，以及分能力评分；仅采 v2 论文版本差额，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已分开工具检索、调用参数、语言结果及终态验证。 |
| [Data Provenance Initiative v1](https://arxiv.org/html/2310.16787v1#S3.SS1) | 2023-10-26 | 沿来源及重包装链对审计集复核平台元数据，限定同分母对照，保留确版表注冲突；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 Data lineage](../../../../books/part-04-training-system/27-data.md#data-lineage-是训练可复现性的前提)已要求固定来源、许可、变换及实际消费，不把平台标签当许可。 |
| [RCAgent v1](https://arxiv.org/pdf/2310.16340v1#page=11) | 2023-10-26 | 分开已有规则能分析的离线样本与规则外诊断建议的人评，只记防御性观测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-MONITORING` [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md)已把诊断、独立根因证据与授权处置分开；有限人工帮助度不支持新自动处置链。 |
| [AgentBench v2](https://arxiv.org/pdf/2308.03688v2#page=6) | 2023-10-26 | 重要修订：良性切片的指标、测试人口与模型名单有实质变化；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有指标和环境版本、分片、聚合与部署门禁分账。 |
| [Constrained Text Generation Evaluation v1](https://arxiv.org/pdf/2310.16343v1#page=5) | 2023-10-26 | 无硬约束的文本生成在词汇出现、顺序和精确长度上有不同通过率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md)已区分提示遵循、语法终止与语义验收，不从此实验推解码器保证。 |
| [LLM-Embedder v2](https://arxiv.org/pdf/2310.07554v2) | 2023-10-26 | 重要修订：增加跨生成器复用检索器的对照及个别任务反侧；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先沿一条证据走完检索与生成)把取证资格、排序与消费者的实际下游表现分开验。 |
| [DDCoT v1](https://arxiv.org/html/2310.16436v1#S4.SS2) | 2023-10-26 | 分开视觉识别与语言推理，并在同一视觉题子集检查中间证据的提供方式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已区分模态信息的取得、对齐和消费；局部答案率不证明解释忠实或新增通用接口。 |
| [DEFT v1](https://arxiv.org/pdf/2310.16776v1#page=6) | 2023-10-26 | 对编辑指令用输入表征选子集，给保留比例与任务切片反侧；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)已分候选池、选中量、筛选成本和留出任务，不添加固定抽样率。 |

## 4. 证据与知识整合

### [1-PAGER v1](https://arxiv.org/html/2310.16568v1#S7)

§§3–4 用 FM-index 约束生成的搜索路径逐次缩小语料匹配范围；这一过程拿到可定位文本，不表示答题器看过召回段全文。Open-NQ Table 1，移除约束的 1P／1P 为 Hits@1 29.3／46.3、答案 EM 29.3／31.7；同 1P 检索结果给外置 T5 reader，EM 到 34.2，而 TREC 的对应比较为 36.4／38.5。WebQuestions 的两者逆序 20.5／20.4。Table 3 中 beam=1 时约束方案 EM 28.7 低于无约束 29.0，beam=5 才反转为 31.7 对 29.3；多路搜索之外仍有索引驻留和每步约束成本。只比较 top-1 阅读协议，不保证引用充分、生产延迟或多文档质量。

### [ConvNets Match ViTs v1](https://arxiv.org/html/2310.16764v1)

Fig. 1 把 NFNet 在 JFT-4B 从不同训练预算得到的 checkpoint 做 ImageNet 微调；NFNet-F7+ 预训练 8 epochs 约 110k TPU-v4 core-hours，微调 1.6k，90.3% Top-1；改变微调的重复增强到 90.4%，不将差值当预训练收益。引用的 JFT-3B ViT-g/14 90.2%，120k TPU-v4 core-hours 是作者测训练速度后换算，不是同语料、同设备、同代码的全程实测。固定预训练预算，最小原分布 loss 也不总选出最好迁移点。值是架构、数据、硬件适配和任务共同作用，不是卷积取代 Transformer。

### [LLM-FP4 v1](https://arxiv.org/html/2310.16836v1#S5)

§4 先联合选择指数/尾数和最大值以控制量化误差，再把激活的通道整数指数偏置移到权重侧；activation 仍保留 per-tensor 共享实数 scale。Table 1 的 LLaMA-13B 用 32 条样本校准量化行，E/W/A 均 4-bit 的 FPQ 基线 44.5、提案 63.1，仍不及未量化对照 68.9；4/4/8 时简单浮点 minmax 67.9，优于完整方案 67.5，不存在固定排序。§5.4/Table 6 的标准 E2M1 对 E2M1×E1M2 MAC 面积是 443/432 µm²，仅为 40nm、0.5GHz 综合估算，不是 GPU 吞吐、端到端延迟或当前硬件原生支持。10-17 的[公开固定仓树](https://github.com/nbasyl/LLM-FP4/tree/367a8bfc3170f56217d7b76f2f2ae20cc9ba7eb3)只有项目 README 和待发布承诺，不能给本窗论文的表提前定日。Ch49 的执行路径与数值验收边界不改。

### [Redco v1](https://arxiv.org/pdf/2310.16355v1#page=3)

§2.1 依据参数树为 QKV/O 与 FFN 两端选择相配分轴，再由设备 mesh 分配；可整除性与后继布局约束不能由轴编号省略。早期 [PyPI 0.4.7](https://pypi.org/project/redco/0.4.7/) 已有 mesh 与切分规则，不把这些当本窗首次。Table 2 的 4×A100、FP32/AdamW 在 WikiText 微调 OPT-2.7B，Redco／FSDP／Alpa 为 18／27／16 分钟、PPL 10.31／10.29／10.43；GPT-J-6B 为 34／48／29 分钟、8.45／9.11／9.01。只在作者工作点比较；未归一 token 或各实现调度和完整费用，不把速度、停止条件和值的差异归到命名规则；不凭设备接口推跨拓扑通用排序。

### [QMoE v1](https://arxiv.org/html/2310.16795v1#S5)

New #351。§§3–4 先按校准对专家权重做有损三值化，再以定宽字典索引承载高频权重组，把解码并入矩阵向量乘；编码恢复的是三值参数，不是原 BF16。SwitchTransformer-c2048 的 Table 7 含未压缩层和元数据，3142→158.6 GB，平均 0.807 bit/parameter 是整个 checkpoint 的存储口径，不是原生精度或任意模型；同模型 C4 验证损失（128 条验证样本、见 §5.1）由 BF16 的 1.18 到三值 QMoE 的 1.26（默认 160K 校准）。Fig. 5 右只量单提示生成 128 token：压缩权重实际跑在 4×A6000 或 8×3090，未压缩 c2048 是共享专家权重复用模拟出的理想时延下界，不是同等硬件实测；单层速度反而不能代含多 token 命中同专家时重复 GEMV 的全程。还需计 CPU RAM、原模型读取和离线量化。只采用论文的质量、容量和运行对照，不给早提交的仓代码首公开定日或给生产速度背书。

### [CommonCanvas v1](https://arxiv.org/html/2310.16825v1#S6)

New #364。§§3–4/App. B 用 YFCC 的图源条件分区、排除 ND 训练项，以既有 BLIP-2 生成监督；图源身份与教师来源不能合并认定。§6.2/Fig. 7 的 512² PartiPrompts 盲序成对偏好里，商业分区小模与含 NC 分区的小模相对 SD2-base 只有 37%/38%；换用较大的 SDXL U-Net 的 L-NC 未检到显著差异，不是等价性试验，也不能独占归因给语料、字幕或许可条件。§5.2 的「不到 3%」是另做的 LAION 子集规模试验，以 COCO 指标看工作点；§5.1 的工程加速也不是 BLIP-2 字幕或减少数据带来的因果倍数。仅报告，不把图源分类、生成图片或人评结果当许可意见、教师数据许可或通用训练保障。

### [RECAP v1](https://arxiv.org/pdf/2310.16656v1#page=7)

New #286。§§4.3/5 对同一 Stable Diffusion v1.4、同一图集合和额外训练步数，比较原 Alttext 与 PaLI 产生的短/长等量混合字幕；自动 Table 1 的 FID 分别为 17.53/14.84（未经同样追加训练的原 checkpoint 是 17.87）。Table 2 的 MS-COCO 全样本成功图 33.4%/48.1%、每提示四 seed 至少一张成功 60.0%/76.0%，两个分母不可混，图 1 与人评用 1M 续训点，其余主要为 250K。§6 的文本嵌入距离与语义反侧区分短字幕较快改善 FID、长字幕的语义收益，不能证明哪条成因唯一，也不能从 FID 保证关系或文字正确。本项目采用的是这组重标对照，不把 DALL·E 3 早期重标机制、不同训练协议或推理时优化并入。

### [DoReMi v3](https://arxiv.org/html/2305.10429v3)

Replacement #520。[v2](https://arxiv.org/pdf/2305.10429v2) 已有参考/代理的 group-DRO 配权与 The Pile 的 `+6.5` 百分点、`2.6×` 到达步数对照；v3 Algorithm 1 和 §3 把所述平滑常数从 `1e-4` 改为 `1e-3`，并说明用新权重重新采样。App. A Tables 6–7 的相同值如 `2.39/2.32`，从 worst/avg pplx 表头改为 worst/avg **log-pplx**，不可把标签澄清当新跑分；§4 还明确 GLaM 的手调权重用到评价集下游任务，只是 oracle 参照。没有找到对先前实验重新运行的说明，不把改配置文本反推因果，不重复收论文主机制或旧数字。Ch27 已分数据配权、代理和真实训练验收，不把论文修订值当生产默认。

### [API-Bank v2](https://arxiv.org/html/2304.08244v2#S7)

Replacement #503。[v1](https://arxiv.org/pdf/2304.08244v1) 已分调用、检索后调用和规划，正文列 53 个工具。Table 1 三档对话数 `214 + 50 + 8 = 272`，但同版摘要及正文称 264；两处 API 调用数均为 568。保留对话分母冲突，不择一计算精确增量比例。v2 的评测表为 314 对话/73 工具（正文 753 次调用），与 Table 2 新列的训练集 1,888 对话、2,138 API 分开；不能把增加的 API 数当评测分母。Table 3 不同能力切片下，GPT-4/GPT-3.5-turbo 的调用正确率在 Plan+Retrieve+Call 为 70.00%/22.00%，在 Retrieve+Call 却是 37.04%/38.52%；总正确率与文本 ROUGE 也非同量尺，且新增 Lynx 是该训练集微调工作点。只比较本版的离线结果，不把变更人口与模型配置的跨版分数归因为改进，不用调用正确率或模拟任务批准生产可靠性。现只确证论文新增材料，不给训练数据或权重的独立发布定日。

### [Data Provenance Initiative v1](https://arxiv.org/html/2310.16787v1#S3.SS1)

New #345。[作者公告](https://cohere.com/blog/data-provenance-explorer-launches-tackle-data-transparency-crisis)的结构化 `datePublished` 为北京 10-26 00:00:16，明确是同一审计的 Explorer，不是另一项候选。v1 §§2.2–2.3 按数据源、数据集与集合逐层保存许可和归属，再导出符号化溯源卡。Table 2 的 1,858 项研究集里，GitHub 标为未指定的 1,339/1,858（72.1%），作者协议仍保留 570/1,858（30.7%），不把补齐元数据等同于获许可。Hugging Face/Papers with Code 的表内总计 `1289/1299`（69%/70%）与同表图注 `72%/83%` 不一致；不采用范围概括或两站排名，等可绑定版本的计数勘误，只重开这两格。选取的微调数据集合并非全生态随机样本，不是对任一具体数据的法律意见。Ch27 已要求沿来源、变换和实际消费分别追溯，不追加书稿。

### [RCAgent v1](https://arxiv.org/pdf/2310.16340v1#page=11)

New #140。只采防御性的 Flink 故障建议评价：§IV.B 从能由现成规则解释的任务中按根因去高频，得到 161 个离线案例；另对规则解释不了的病例聚类后选 36 个代表样本由 SRE 标注，不是生产事故全流量。§V.D/Table V 的 H-Helpfulness，ReAct `1.36±.03`、常规 RCAgent `2.47±.17`、追加 TSC `2.92±.21`，是专家帮助度，不等已验证的修复/恢复率，也不把各臂均视为等调用成本。不给 Table V 各指标倒填一个共同分母，不采用任何操作性工具路径或自助处置结论。

### [AgentBench v2](https://arxiv.org/pdf/2308.03688v2#page=6)

Replacement #585。限定良性切片，[v1](https://arxiv.org/pdf/2308.03688v1) 已有八环境框架和家务模拟。父子 Tables 1–3 分别核到模型数 25→27、数字纸牌计分名 Win Rate→Reward（标准 test 均 20，不能将同名模型 50.0→74.5 当胜率提升）、侧向思维 test 100→50。v2 另有 Claude 2 家务切片 54.0，GPT-4 0613 的该切片两版仍 78.0；不能用一个值相同推所有环境、测试集合或归一权重相同。本窗新增是明确绑定版本的评测口径与结果，不重收原框架，不以离线平均分替现场可靠性，也不进入操作性安全任务。

### [Constrained Text Generation Evaluation v1](https://arxiv.org/pdf/2310.16343v1#page=5)

New #141。§§3–4 对模型输入自然语言约束，而非改变解码器。GPT-4 的 Table 2 词汇项命中（允许合理词形变化）`.9933`；Table 6 的不同样本协议下，精确句位 CSR `.87`、顺序 `.80`、精确长度 `.12`，长度容差到 ±3 则是 `.68`。不能跨题池把 `.9933-.12` 当一项干预效应；真正可用的对照是同长度试验中，改变验收容差即可大改通过率。关系指标还依赖所用解析器，不能给生成正确性、生产 JSON 或严格预算签字。只保测量口径，不给 Ch44 追加一种运行机制。

### [LLM-Embedder v2](https://arxiv.org/pdf/2310.07554v2)

Replacement #628。[v1](https://arxiv.org/pdf/2310.07554v1) 已有统一多任务检索和从既有 LLM 取得软监督、Tables 1–4 的主结果与消融；v2 Appendix C/Table 12 新增把同一检索器换给 Aquila/Qwen/Baichuan2/Llama-2-13B。Qwen-7B-Chat 固定生成器，BGE→LLM-Embedder 时 PopQA `.4447→.4782`，MMLU `.5787→.5762`；Llama-2-13B-Chat 对两量尺亦见相反方向。子版未在这组跨生成器的表重做工具检索/会话搜索的排序评价；不要把单任务升降说成通用检索器优胜，也不能从受测生成器推出实际引文正确或生产净收益。

### [DDCoT v1](https://arxiv.org/html/2310.16436v1#S4.SS2)

New #190。§3 先用语言侧标出需要视觉信息的子问，再由视觉识别侧提供其可见证据，生成的解题说明要另经终答验证。ScienceQA 的 IMG 切片，Table 2(b) 中，在文中 T5 基线增加原图直接输入是 `62.82`，低于仅文本的 `72.93`；Table 3 中同类分工变体不显式标不确定为 `78.19`，有该路径为 `83.34`，去掉联合推理为 `77.49`。前者不是图像无用，后者也不是解释真实或任意 VLM 加模块就会提升；识别模型、所用训练与评价切片固定才有这组比较。会议 note 的 `pdate` 不作公开日，其 `odate` 为北京 11-03；本窗仅采用同期 New 的 v1，不回填会稿和后来的代码。

### [DEFT v1](https://arxiv.org/pdf/2310.16776v1#page=6)

New #341。§§4–6 在已标注的 DCoEDIT 上选子集时只读取任务说明和输入，先留分层种子，再以句子表征聚类、按距中心择样；「无监督」修饰选择步骤，不表示微调不用编辑目标。Table 2 用留 32.5% 的一个选优配置微调 Flan-T5-Large；相对用全 DCoEDIT 的 CoEDIT-Large，Asset 的 SARI `46.8` 对 `44.7`，WNC 是 `79.0` 对 `80.2`，JFLEG 也未胜全量。不同种子量下的随机与难样本排序会变，样本条数不能代 token、墙钟或全部选参开销。只取同期原榜确证的 v1 工作点，不把未定日的匿名稿或 2024 的改题会稿当权威父版；若恢复可证窗前同表的原件，只重开本项归属。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言，只按下列条件定点重开。

- **本窗终态保留项**：PromptAgent、DreamCraft3D、CycleAlign 的核心已在北京时间 10-14 同题公开，不重收；仅在取得绑定窗前公开日期的早附件或可定时的本窗独立新增对照时，分别重开 BBH Table 1、参考视角/视频人评、对 PRO 的人评与裁判差额。CycleAlign 的会议撤回件不采作正面证据；其早公开记录只用于去重。CLEX、TD-MPC2、SEDD、TiC-CLIP 仍分别缺长度对照、模拟计费表、语言扩散表、时间切片计算对照的早附件或可定日增量。TiC-CLIP 已早见时间切片、rehearsal 和 2.5× 计算，不以这些重开。上述与 §2 的机构缺件不进入正面证据或 Books，不支撑无遗漏或性能保证，见[各项恢复入口](../_sources/daily-20231027/DISCOVERY.md#最后五项定点收束)。

## 6. 复核

复核者：Heisenberg（非原四项作者）；主对话（非后十二项作者，未采用作者自查代复核）

[原批分次回执](../_sources/daily-20231027/CALIBRATION.md)与[最后两条及整日回执](../_sources/daily-20231027/CALIBRATION.md#最后两条候选与整日复核)覆盖 16 个家族、具名高信号排除、代表切片和机构范围。API-Bank 已修正父版样本分母的矛盾口径；DDCoT 和 DEFT 只收本窗确版所测切片。无 Books 写后待办。

结论：通过
