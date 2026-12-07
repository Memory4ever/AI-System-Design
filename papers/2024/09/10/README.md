# Daily Research — 2024-09-10

**规范：** V3
**窗口：** 2024-09-09 ～ 2024-09-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:48:53+08:00

## 1. 结论

北京时间 09-09 的 arXiv 公告保留原榜 261 新稿、37 跨投、198 替换，共 496 个按公告位置计的记录。按主题和版本信号初筛后，27 个材料家族获得处置，含 20 个 New、6 个有实质差额的替换稿、1 个主干接口事件。21 项深入、6 项标准审阅完成。

Sirius 的完整模型用共享历史复算最近窗口，并同时核候选及缓存进度，已把这一取舍写入 Ch48，经独立写前和实际写后复核。其余判断见证据段。厂商 SDK、旧发布日、作者提交和真正的可见公告分别记。历史目录和停止项影响见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [新闻原站回放](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)、[Research](https://openai.com/research/)及[官方 API 日志](https://developers.openai.com/api/docs/changelog)，08-29 Assistants File Search 至 09-12 o1。核 [Python SDK 1.44.1](https://github.com/openai/openai-python/releases/tag/v1.44.1) release 和 [上传](https://pypi.org/pypi/openai/1.44.1/json)。 | 已检查 | 1.44.1 在北京时间 09-10。News 和 API 结果只及可见发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Claude Enterprise](https://www.anthropic.com/news/claude-for-enterprise)至[后到 Workspaces](https://www.anthropic.com/news/workspaces)，另核 [Python SDK 版本元数据](https://pypi.org/pypi/anthropic/json) 09-04 v0.34.2 前后。 | 受阻 | 可见产品原件未显示当窗发布，09-05 News 原站回放此次 429，历史完整目录没有恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[Blog 第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 2024 年筛](https://research.google/pubs/?category=2024)及 [Gemini API 日志](https://aistudio.google.com/docs/changelog)的本窗附近。 | 受阻 | Research 年筛 730 项、49 页无日期顺序，未定位到 09-09 的完备日目录。当前可见其他官方列表未提供本窗新候选。 |
| SRC-META-AI | [FAIR Research 精选](https://ai.meta.com/research/)、[AI Blog 第 10 页](https://ai.meta.com/blog/?page=10)覆盖 08 月末到 09-18，[工程博客 2024-09 档案](https://engineering.fb.com/2024/09/)筛当月可见条目。 | 受阻 | 精选和工程博客不补全 FAIR 历史日级目录。Sirius 作者归属包含 FAIR，实际 arXiv 位置单记。 |
| SRC-QWEN | [官方博客第 6 页](https://qwenlm.github.io/page/6/)覆盖 [08-29 Qwen2-VL](https://qwenlm.github.io/blog/qwen2-vl/)至 09-19；[主干 09-08～10](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-08&until=2024-09-10)嵌入两条 09-09 提交。 | 已检查 | 具名 cf3f9b8 改评估工具 fork 链至主仓，另一个更新 README；此处未见模型或评估协议差额。 |
| SRC-DEEPSEEK | [V2.5 官方公告](https://www.deepseek.com/en/news/deepseek-v2-5/)、[作者模型卡提交历史](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commits/main)、[DeepSeek-V2 主干日期切片](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-08&until=2024-09-10)。 | 已检查 | 权重与文档相关更新在 09-05/06，所查入口没有当窗版本差额，未推断所有分支。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)的 09-02 Unreal 接入至后继 2025 条目，[正式 API 日志](https://platform.kimi.com/blog/posts/changelog)的 08-28 至 09-30，另验 [官方组织](https://github.com/MoonshotAI)可见项目。 | 已检查 | 可见平台和当期公告无目标日发布。组织首页不足支持代码历史全覆盖。 |
| SRC-TENCENT-HUNYUAN | 按既有整源停止，未访问源入口、该源的已知同身份内容或替代发现。 | 受阻 | 保持已明确的停点与解锁条件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布日志](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-08&until=2024-09-10)和 [CogVideoX 主干](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-08&until=2024-09-10)。当日 [#254](https://github.com/zai-org/CogVideo/pull/254#event-14183726814)合入角色明确。 | 受阻 | 精确 PR 已核，旧 Research 及完整产品目录仍缺。主干后继 i2v draft 日期是 09-10。 |
| SRC-BYTEDANCE-SEED | [官方 2024 论文](https://seed.bytedance.com/en/public_papers)按 UI 原接口读取 0/20/40 页，实得 19/18/10，09-03 可见范围外条目至 09-13 Seed-Music。全年 Blog 页 1 为 10-11、12-12，页 2 与 3 空。 | 受阻 | 论文可见 47/52、博客 2/31，缺失项无日和主题。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)及 [ERNIE 主干 09-08～10](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-08&until=2024-09-10)。 | 受阻 | 主干日期查询组为空，当前技术博客截面不覆盖 2024-09-09。 |
| SRC-XIAOMI-MIMO | [官方组织](https://github.com/XiaomiMiMo)及[首份所核模型技术稿](https://arxiv.org/abs/2505.07608v1)起于 2025。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文新闻 API 第 9 页](https://www.minimax.io/api/news?page=9&locale=en)、[中文第 9 页](https://www.minimax.cn/api/news?page=9&locale=zh)各 5 项，下页均空。核 [Video-01](https://www.minimax.io/news/video-01)、[伙伴日](https://www.minimax.io/news/3-billion-interactions)、[现行 API 页面](https://www.minimax.io/news/video-generation-api)的日期和分工。 | 受阻 | 现目录结束在 2025-02／2024-10，具名迁移/API 日期缺可确认当窗的同期工件。 |
| SRC-ARXIV | [当年公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)与[星期一的完整原站回放](https://web.archive.org/web/20240909111215id_/https://arxiv.org/list/cs/new)，三栏共 496，按位置核原文、修订前后、主题与范围分层。 | 已检查 | DataCite 仅作注册时间正控，发布身份取原榜。筛选证据见[原始记录](../_sources/daily-20240910/SOURCE_EVIDENCE.md)。 |
| 表外：[Apple Developer 活动日程](https://developer.apple.com/news/?id=zvdnvggt) | 从美区 09-09 厂商材料按活动预告的 10:00 PT 转北京时间；对照[原稿](https://www.apple.com/newsroom/2024/09/apple-introduces-iphone-16-and-iphone-16-plus/)及[本次 Apple Podcast 原回放](https://podcasts.apple.com/ca/podcast/apple-event-september-9/id1473854035?i=1000668923190)。 | 已检查 | 发布会为北京时间 09-10 01:00，原回放更晚，见 §5 窗外交接。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NESTFUL: A Benchmark for Evaluating LLMs on Nested Sequences of API Calls](https://arxiv.org/html/2409.03797v1) | 2024-09-09 | 嵌套 API 的引用身份与整链评测。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [现有章节](../../../../books/part-07-agent/78-tool-calling.md#模型输出只是-proposal)。Ch78 已区分每次调用提议、输入绑定、调用凭据和最终可执行整链。 |
| [How Do Your Code LLMs Perform? Empowering Code Instruction Tuning with High-Quality Data](https://arxiv.org/html/2409.03810v1) | 2024-09-09 | 可执行生成测试过滤指令数据与去污染。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`TRAIN-SFT` [现有章节](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)。Ch29 数据质量已区分指令难度、实质可解性、能力切片与评测泄漏。 |
| [Sirius: Contextual Sparsity with Correction for Efficient LLMs](https://arxiv.org/html/2409.03856v1) | 2024-09-09 | 共享 KV 的周期纠正与候选回滚。3 + 3 + 3 = 9。 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [现有章节](../../../../books/part-05-inference-system/48-speculative-decoding.md#接受函数粒子与响应级仲裁改变不同的-law)。实际增量是共用状态的重写和候选提交同时变化，位置为 Ch48 的 Law 段，区分 Ch45 ReSA 已提交 token 重建边界。 |
| [Epistemic Uncertainty and Observation Noise with the Neural Tangent Kernel](https://arxiv.org/html/2409.03953v1) | 2024-09-09 | 神经切线回归的观测噪声及后验协方差。2 + 1 + 2 = 5。 | 标准完成 | 仅报告：推导和二维观察属于固定 NTK 的回归案例。 |
| [Confidential Computing on nVIDIA H100 GPU: A Performance Benchmark Study](https://arxiv.org/html/2409.03992v1) | 2024-09-09 | 保密 GPU 的正常推理开销随请求与模型变化。2 + 2 + 2 = 6。 | 深入完成 | 仅报告：三个模型的防御部署开销分层，无法形成通用 TEE 选型阈值。 |
| [Goal-Reaching Policy Learning from Non-Expert Observations via Effective Subgoal Guidance](https://arxiv.org/html/2409.03996v1) | 2024-09-09 | 从先验观察学价值与子目标，再改变在线探索。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已区分目标、候选、模型内验证和真实执行，新增证据为有限仿真。 |
| [Qihoo-T2X: An Efficiency-Focused Diffusion Transformer via Proxy Tokens for Text-to-Any-Task](https://arxiv.org/html/2409.04005v1) | 2024-09-09 | 全局代理 token 压缩与局部纹理的不同通路。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已要求把交互读集、局部计算、生成轨迹与实际墙钟分开验收。 |
| [Investigating Neural Audio Codecs for Speech Language Model-Based Speech Generation](https://arxiv.org/html/2409.04016v1) | 2024-09-09 | 同类 codec 重训后区分重建和生成指标。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 的 token 表示身份与下游消费者判据已分开。 |
| [On Evaluation of Vision Datasets and Models using Human Competency Frameworks](https://arxiv.org/html/2409.04041v1) | 2024-09-09 | 把视觉数据题难、区分力与模型能力拆开拟合。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。评估身份已有参照构念、模型人口和题目。 |
| [COLUMBUS: Evaluating COgnitive Lateral Understanding through Multiple-choice reBUSes](https://arxiv.org/html/2409.04053v1) | 2024-09-09 | 图结构谜题区分辨读、关系与求解。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 的构念和信息通道诊断允许把结构描述作为有边界的 oracle。 |
| [Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](https://arxiv.org/html/2409.04109v1) | 2024-09-09 | NLP 研究提案的盲评与实际验证分工。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已区分实际 outcome、评审代理与对照条件。 |
| [From Calculation to Adjudication: Examining LLM judges on Mathematical Reasoning Tasks](https://arxiv.org/html/2409.04168v1) | 2024-09-09 | 条件化数学评审，在答案有差时计算选优能力。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已区分 scorer 构念、条件对照与最终结果。 |
| [GALLa: Graph Aligned Large Language Models for Improved Source Code Understanding](https://arxiv.org/html/2409.04183v1) | 2024-09-09 | 代码图编码器与语言模型的两段式对齐。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`TRAIN-SFT` [现有章节](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)。Ch29 已有异模态监督目标与消费接口分层。 |
| [Reassessing the Validity of Spurious Correlations Benchmarks](https://arxiv.org/html/2409.04188v1) | 2024-09-09 | 基准需要诱发、区分并跨数据一致测到混杂。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已要求构念成立、测量可区分与人口迁移分别验证。 |
| [Fast Forwarding Low-Rank Training](https://arxiv.org/html/2409.04206v1) | 2024-09-09 | 低秩空间的更新外推用小验证集截停。3 + 2 + 2 = 7。 | 深入完成 | 仅报告：`TRAIN-LORA` [现有章节](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)。低秩更新的有限反证适合报告，尚无正证可把该线搜作为通用调度。 |
| [Learning vs Retrieval: The Role of In-Context Examples in Regression with LLMs](https://arxiv.org/html/2409.04318v1) | 2024-09-09 | ICL 回归用命名、匿名和改标签函数分离先验贡献。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已要求记录条件干预、实际参照及可访问线索。 |
| [Open-MAGVIT2: An Open-Source Project Toward Democratizing Auto-regressive Visual Generation](https://arxiv.org/html/2409.04410v1) | 2024-09-09 | 不等长子词典与子 token 因子分解的发布增量。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 已有视觉 token 序列、词表容量、重建和消费效率的分工。 |
| [VILA-U: a Unified Foundation Model Integrating Visual Understanding and Generation](https://arxiv.org/html/2409.04429v1) | 2024-09-09 | 统一视觉表征的重建与语言对齐用不同读出校验。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 表示供给侧已有重建和语义消费者的不同标准。 |
| [Theory, Analysis, and Best Practices for Sigmoid Self-Attention](https://arxiv.org/html/2409.04431v1) | 2024-09-09 | sigmoid 幅值与不需行归一化的执行分开。3 + 3 + 2 = 8。 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [现有章节](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)。Ch14 已有非概率权重、no-op 与长度控制，改变算子仍须分开验训练和执行。 |
| [Accelerating Training with Neuron Interaction and Nowcasting Networks](https://arxiv.org/html/2409.04434v1) | 2024-09-09 | 连接图预测未来权重，按真正达到目标的步骤和时间计。2 + 2 + 2 = 6。 | 深入完成 | 仅报告：实证依赖小模型、另训预测器和施用频次，当前不形成预训练默认调度。 |
| [QuEST: Low-bit Diffusion Model Quantization via Efficient Selective Finetuning](https://arxiv.org/html/2402.03666v3) | 2024-09-09 | QuEST 新加量化适配和敏感值证据。重要修订，联系前版，不重复评分。 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。量化机会取决于所测扩散模型和适配训练，当前缺通用执行证据。 |
| [TaskCLIP: Extend Large Vision-Language Model for Task Oriented Object Detection](https://arxiv.org/html/2403.08108v2) | 2024-09-09 | TaskCLIP 新增同义命名变化与原任务反向结果。重要修订，联系前版，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已要求区分提示扰动、原任务基线与目标分布。 |
| [UnsafeBench: Benchmarking Image Safety Classifiers on Real-World and AI-Generated Images](https://arxiv.org/html/2405.03486v2) | 2024-09-09 | UnsafeBench 补图像审核的适配器对照和外域条件。重要修订，联系前版，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已分出同分布、外部分布与已验证风险边界。 |
| [Zero-Shot Video Editing through Adaptive Sliding Score Distillation](https://arxiv.org/html/2406.04888v2) | 2024-09-09 | ASSD 新证据分开编辑程度、稳定性与时序一致。重要修订，联系前版，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 的责任与成本已区分编辑目标、保留约束和度量。 |
| [Trust the PRoC3S: Solving Long-Horizon Robotics Problems with LLMs and Constraint Satisfaction](https://arxiv.org/html/2406.05572v2) | 2024-09-09 | PRoC3S 台架增加模拟可行与实际执行的反例。重要修订，联系前版，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 的模拟候选、反馈修订与实际执行分层可承载。 |
| [Training-free Camera Control for Video Generation](https://arxiv.org/html/2406.10126v2) | 2024-09-09 | CamTrol 改定量比较基座且补深度轨迹消融。重要修订，联系前版，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 的统一成本与条件身份可解释相机运动约束的代理边界。 |
| [CogVideoX #254 · RIFE 主干输入适配](https://github.com/zai-org/CogVideo/pull/254#event-14183726814) | 2024-09-09 | 解码帧的默认 RGB 与插帧入口无条件反转冲突。1 + 2 + 1 = 4。 | 深入完成 | 仅报告：输入适配局部修正，上一日 padding 改动只作同族合入角色。 |

## 4. 证据与知识整合

### [NESTFUL: A Benchmark for Evaluating LLMs on Nested Sequences of API Calls](https://arxiv.org/html/2409.03797v1)

当窗事件为原榜 New 30。§§3–5 给每一步保留前驱结果名和字段引用，从公开嵌套工作流抽取可执行数据，另留仅有接口文档而不能执行的 API。Table 2 按部分序列与完整序列分开计，局部命中仍可能因参数绑定或先后次序无法完成全链。非执行集至多证结构匹配，可执行集对照亦不推真实外部动作授权或到达状态。

已有覆盖：`AGENT-TOOL-CALLING` [现有章节](../../../../books/part-07-agent/78-tool-calling.md#模型输出只是-proposal)。Ch78 已区分每次调用提议、输入绑定、调用凭据和最终可执行整链。

### [How Do Your Code LLMs Perform? Empowering Code Instruction Tuning with High-Quality Data](https://arxiv.org/html/2409.03810v1)

当窗事件为原榜 New 34。§2 与 Table 2 先对三个现成数据集检查 HumanEval／LiveCodeBench 的数据泄漏，去除命中后重测。§3.2 训练测试生成器并以实际测试通过数选择答案，§4.4 Tables 4–6 另外比较复杂度、答案测试与覆盖采样。生成测试和代码仍可能共享错误，Best-of-N 与训练改善只保受测 Llama3-8B-Base 和代码生成。

已有覆盖：`TRAIN-SFT` [现有章节](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)。Ch29 数据质量已区分指令难度、实质可解性、能力切片与评测泄漏。

### [Sirius: Contextual Sparsity with Correction for Efficient LLMs](https://arxiv.org/html/2409.03856v1)

当窗事件为原榜 New 45。§§2.3、3.2–3.4 与 Fig. 3 给出严格短草稿承受的接受进度及稀疏模型在推理切片的退化。§4 Alg. 1 和 §§4.1–4.3 让 full 复算最近块并回写共享 KV，再按该次 token likelihood 门截断第一个拒绝处候选并替换。full 仍读此前共享历史，截断可恢复本窗口进度，原 target law 缺保证。§5.2 驻留 8B 与卸载 70B 的 decode 时延分开，§5.3 Tables 4–5 有阈值、周期和消融，不从 APU 推并发、TTFT 或生产收益。作者网页引用的 2404.11912 实为 TriForce，Git 有较早提交时间，本日只确认 arXiv 公开稿角色。

整合：`INFER-SPECULATIVE-DECODING` [现有章节](../../../../books/part-05-inference-system/48-speculative-decoding.md#接受函数粒子与响应级仲裁改变不同的-law)。实际增量是共用状态的重写和候选提交同时变化，位置为 Ch48 的 Law 段，区分 Ch45 ReSA 已提交 token 重建边界。

### [Epistemic Uncertainty and Observation Noise with the Neural Tangent Kernel](https://arxiv.org/html/2409.03953v1)

当窗事件为原榜 New 93。§§3.1–3.2 用与观测噪声匹配的正则目标构造 NTK-GP 后验均值，再分别给上界及显式拟合噪声获得协方差的方法。§4 Fig. 1 与 Appendix D 在低维回归展示差异。核的固定近似、先验与噪声假设均参与等式，样本图不能认证任意有限宽网络已校准。

仅报告：推导和二维观察属于固定 NTK 的回归案例。

### [Confidential Computing on nVIDIA H100 GPU: A Performance Benchmark Study](https://arxiv.org/html/2409.03992v1)

当窗事件为原榜 New 105。§3 固定服务栈，把吞吐、TTFT、ITL 分别定义，再在 §4 Tables 1–3 对照同 H100 工作点 TEE on/off。作者概括平均开销低于 7%。短序列（输入与输出合计 ≤100）和 TTFT 切片损失较明显，70B 用 4-bit 以适配单 H100，因此无法仅以参数量解释组间差。只采用正常运行下的性能测量设计，未验证数据保密性、不同硬件和生产并发。

仅报告：三个模型的防御部署开销分层，无法形成通用 TEE 选型阈值。

### [Goal-Reaching Policy Learning from Non-Expert Observations via Effective Subgoal Guidance](https://arxiv.org/html/2409.03996v1)

当窗事件为原榜 New 106。§4 从未标注观察学目标条件价值及局部子目标，在线阶段用子目标引导探索，分开直接终点奖励与中间进度。§5.2–5.4 把覆盖变化、子目标距离及不同先验轨迹一起对照，模拟导航和机械臂任务中的样本效率改善未验证真实平台安全、接触可执行或任意低质轨迹收益。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已区分目标、候选、模型内验证和真实执行，新增证据为有限仿真。

### [Qihoo-T2X: An Efficiency-Focused Diffusion Transformer via Proxy Tokens for Text-to-Any-Task](https://arxiv.org/html/2409.04005v1)

当窗事件为原榜 New 112。§§3.2.1–3.2.3 先按局部块提取 proxy token 做全局交互，再把全局信号传给原粒度的局部窗口，局部补分支承担纹理。§3.3 的交互形状与 §4 Figs. 4–5 的理论 GFLOPs／视频显存属于不同证据，压缩率随分辨率和时间分组而变。尚缺同质量完整采样墙钟或跨视频输入等价性。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已要求把交互读集、局部计算、生成轨迹与实际墙钟分开验收。

### [Investigating Neural Audio Codecs for Speech Language Model-Based Speech Generation](https://arxiv.org/html/2409.04016v1)

当窗事件为原榜 New 118。§§3–4／Tables 1–4 对比现成权重和在较可比训练条件下重训的音频 codec，分别量化重建和两条普通语音生成路径（masked、AR/NAR），masked 使用已知语义 token。重训后多项指标改善，WER 接近，音质、重建和后续模型可用性需分别核验。

已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 的 token 表示身份与下游消费者判据已分开。

### [On Evaluation of Vision Datasets and Models using Human Competency Frameworks](https://arxiv.org/html/2409.04041v1)

当窗事件为原榜 New 126。§2 3PL 把题目难度、区分力、猜测参数与模型能力分别拟合。§3.1/3.3 Figs. 5、7 看异常输入和小子集排序。参数和采样价值依赖模型人口、标签与错误分布，弱模型的高置信异常关系也更弱。拟合潜变量不能当人工注释或跨模型族绝对能力。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。评估身份已有参照构念、模型人口和题目。

### [COLUMBUS: Evaluating COgnitive Lateral Understanding through Multiple-choice reBUSes](https://arxiv.org/html/2409.04053v1)

当窗事件为原榜 New 129。§§3–4 用 18 类规则从带属性的图构图、渲染，并用近似候选形成 1,008 道多项选择。§6.2 Fig. 5 分层给题型、视觉内容和正确结构描述。同一模型对结构 oracle 的条件反应只帮助定位错误来源，不能证它从原始图像独立求解。样本含规则不平衡和多项选择约束。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 的构念和信息通道诊断允许把结构描述作为有边界的 oracle。

### [Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](https://arxiv.org/html/2409.04109v1)

当窗事件为原榜 New 153。§§2–4 和 Fig. 1 让专家盲审三种条件下各 49 份 NLP 想法，区分专家写作、模型想法与人工参与筛选，§5 Fig. 2 比较新颖性和可行性的不同方向。只采去身份、分层赋分和评委分配。主观新颖性、是否实际实施与研究正确性分别取证。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已区分实际 outcome、评审代理与对照条件。

### [From Calculation to Adjudication: Examining LLM judges on Mathematical Reasoning Tasks](https://arxiv.org/html/2409.04168v1)

当窗事件为原榜 New 170。§§3–4 Table 1 和 Figs. 2–3 将答案都对、都错、仅一个正确与真正选得更好分开。仅一个正确的切片中，候选性能差与评审能力有关，§§5–7 相关和文风扰动不足于识别评审真正采用的依据。受测 Qwen2-72B 较稳定地提高选择输出的任务分数，不能由此推普适的评审规模规律。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已区分 scorer 构念、条件对照与最终结果。

### [GALLa: Graph Aligned Large Language Models for Improved Source Code Understanding](https://arxiv.org/html/2409.04183v1)

当窗事件为原榜 New 177。§3.2 先冻结语言模型，以图到代码与图问答监督 GNN/adapter，再混合图对齐与下游监督调整。§4 Tables 3–4 与同超参下游直训对照，跨语言结果非所有模型同向，图可建性及数据过滤改变人口。只采用图到普通程序表示的诊断。

已有覆盖：`TRAIN-SFT` [现有章节](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)。Ch29 已有异模态监督目标与消费接口分层。

### [Reassessing the Validity of Spurious Correlations Benchmarks](https://arxiv.org/html/2409.04188v1)

当窗事件为原榜 New 180。§3.2–3.4 与 Table 1 分开考验 ERM 退化、方法区分力和评分收敛性。作者用比较参考分类器构造背景捷径难度代理，Figs. 3–5 用修改过的受控图像背景核方向。最坏组准确率间不一致可以指向基准未命中构念，代理仍受参考训练、数据划分与样本影响。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已要求构念成立、测量可区分与人口迁移分别验证。

### [Fast Forwarding Low-Rank Training](https://arxiv.org/html/2409.04206v1)

当窗事件为原榜 New 187。§3 从最近两个优化状态得到实际更新方向并重复线搜，32 条独立小验证集负责停，再恢复正常梯度更新。§§4–5 保 1,000 例测试集，以达到原五轮训练测试损失的费用和较长训练质量分账。§6 Fig. 8 全秩即使只改 attention 权重也立即退步，梯度几何分析不能代所有全秩或低秩任务。

仅报告：`TRAIN-LORA` [现有章节](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)。低秩更新的有限反证适合报告，尚无正证可把该线搜作为通用调度。

### [Learning vs Retrieval: The Role of In-Context Examples in Regression with LLMs](https://arxiv.org/html/2409.04318v1)

当窗事件为原榜 New 221。Fig. 1 给同类数值回归输入不同信息。原名可提示关联，匿名字段减弱名字信息，标签函数随机重建使原先验失配，Direct QA 无例子作控制。Figs. 3–6 随例数和特征数改变性能，匿名字段仍可能含分布线索，函数变化也改变任务难度，差值不能分解为两种纯内部机制。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已要求记录条件干预、实际参照及可访问线索。

### [Open-MAGVIT2: An Open-Source Project Toward Democratizing Auto-regressive Visual Generation](https://arxiv.org/html/2409.04410v1)

当窗事件为原榜 New 251。§§2.2–2.3 将大离散符号拆为不对称子词典，位置内先后预测子 token，并将词典容量与单次预测输出拆账。§3 Tables 2–4 分别核重建与 ImageNet 条件生成，保留不同指标和分类器引导设置。作者 HF 06-15 已有 tokenizer 权重。本窗只采 N251 的论文和同日 AR 权重的新角色。

已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 已有视觉 token 序列、词表容量、重建和消费效率的分工。

### [VILA-U: a Unified Foundation Model Integrating Visual Understanding and Generation](https://arxiv.org/html/2409.04429v1)

当窗事件为原榜 New 257。§3.1 在预训练视觉和文本初始化下同时保留对比对齐与可重建的残差量化分支，冻结视觉编码器的尝试不利重建，从头或另让文本端更新也有失败。Table 1 同报 rFID 和零样本分类，§4.3 Tables 2–5 另测图文、视频理解和生成。各套对照仍有数据和模型差。

已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 表示供给侧已有重建和语义消费者的不同标准。

### [Theory, Analysis, and Best Practices for Sigmoid Self-Attention](https://arxiv.org/html/2409.04431v1)

当窗事件为原榜 New 258。§§2–3 的逐元素 sigmoid 权重无行和为一的约束，长度相关 bias（近似取负对数）在初始化附近缓和权重质量随长度扩张，有界输入下的正则性/表达定理不能代任意训练稳定性。§4 Fig. 1 比较不需要在线 softmax 行 max/sum 的 FlashSigmoid 与 FlashAttention2，H100 的受测形状只提供局部 kernel 速度。§5 另列模型对照和反例，不能推出生产吞吐。

已有覆盖：`MODEL-SELF-ATTENTION` [现有章节](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)。Ch14 已有非概率权重、no-op 与长度控制，改变算子仍须分开验训练和执行。

### [Accelerating Training with Neuron Interaction and Nowcasting Networks](https://arxiv.org/html/2409.04434v1)

当窗事件为原榜 New 260。§§3–4 用以 head 和各权重组连接为约束的图处理过去数个参数状态，再预测替代跳步。§5 Tables 1–4 核达到参考优化器目标的步数，同时列同分布／未见任务和无图预测对照。7M Transformer 的低附加时间和已测外推成功不能推广到其他规模、优化器或长时稳定性。

仅报告：实证依赖小模型、另训预测器和施用频次，当前不形成预训练默认调度。

### [QuEST: Low-bit Diffusion Model Quantization via Efficient Selective Finetuning](https://arxiv.org/html/2402.03666v3)

当窗事件为原榜 Replacement 349。相对 [v2](https://arxiv.org/html/2402.03666v2)，均匀时间步取样的收益递减已有旧 Table 8，此版转为 Fig. 5，并新增 §3.2 的 QALoRA 对照及 Appendix D 大激活证据。受测 ImageNet LDM 中，作者认为 QALoRA 未达同选择原层训练的性能保持，单配置不确定低秩方案的普遍方向。Task-loss 消融和工件大小也不等低比特 kernel 执行时间。

仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。量化机会取决于所测扩散模型和适配训练，当前缺通用执行证据。

### [TaskCLIP: Extend Large Vision-Language Model for Task Oriented Object Detection](https://arxiv.org/html/2403.08108v2)

当窗事件为原榜 Replacement 364。相对 [v1](https://arxiv.org/html/2403.08108v1)，v2 §3.1、§§4.1–4.5、Tables 2/4 和 Fig. 4 增加视觉描述词库相关流程以及同义任务名评测。相对 CoTDet，原 COCO-Tasks 测例较弱，而受测替换名称集合反超。14 个命名替换只支持此任务措辞和具体检测器条件，不能等同新任务与现实环境泛化。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已要求区分提示扰动、原任务基线与目标分布。

### [UnsafeBench: Benchmarking Image Safety Classifiers on Real-World and AI-Generated Images](https://arxiv.org/html/2405.03486v2)

当窗事件为原榜 Replacement 380。相对 [v1](https://arxiv.org/html/2405.03486v1)，旧版本已分训练／测试和外部评价。v2 的 PerspectiveVision Baselines 及 Evaluation §新增对同一标注体系的 CLIP 线性探针与提示适配，受测同分布 F1 与外部不同图像来源分开。线性探针的站内 F1 略高于 LLaVA LoRA，单一站内指标不足决定真实域审核阈值。Table 7 仅识别为有限防御评价，不采用攻击细节、复现或跨域可靠性结论。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已分出同分布、外部分布与已验证风险边界。

### [Zero-Shot Video Editing through Adaptive Sliding Score Distillation](https://arxiv.org/html/2406.04888v2)

当窗事件为原榜 Replacement 393。相对 [v1](https://arxiv.org/html/2406.04888v1)，本版重述图像和视频引导，主要采用新增 Figs. 5–7 的各去噪时刻单步可视化和融合权重对“改得动、留得住”的对照。用户评分、CLIP 对齐和帧间代理各回答不同问题，作者样本及权重扫描不保证任意图像编辑、语义保持或生产质量。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 的责任与成本已区分编辑目标、保留约束和度量。

### [Trust the PRoC3S: Solving Long-Horizon Robotics Problems with LLMs and Constraint Satisfaction](https://arxiv.org/html/2406.05572v2)

当窗事件为原榜 Replacement 394。相对 [v1](https://arxiv.org/html/2406.05572v1)，v2 §§5–6 Table 2 和 Appendix D 新增实台架每任务五个初始状态种子的结果。原机制仍是先生成候选技能结构，再独立求连续参数是否满足约束，反馈可要求改候选。台架失败含感知及仿真到实机差距，且台架只跑模拟筛出的最好方法，现表不能和全部 baseline 比实机优劣或证明安全。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 的模拟候选、反馈修订与实际执行分层可承载。

### [Training-free Camera Control for Video Generation](https://arxiv.org/html/2406.10126v2)

当窗事件为原榜 Replacement 397。相对 [v1](https://arxiv.org/html/2406.10126v1)，v2 §4.1 更换定量比较的基础模型，§4.2 主表与 Appendix A.3 的 8 个基本轨迹设定不同。Appendix A.4/Table 4 新增复杂轨迹深度系数优化对照，CLIPSIM 改变小而视频质量及轨迹误差指标有不同幅度。采用新增反证和口径修正，两版均值不可直接相拼，未证任意生成骨干迁移。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 的统一成本与条件身份可解释相机运动约束的代理边界。

### [CogVideoX #254 · RIFE 主干输入适配](https://github.com/zai-org/CogVideo/pull/254#event-14183726814)

当窗事件为21:43:11 主干合入。原 PR 09-08 17:12:56 北京时间创建。202484e 已改 F.pad 的右边和下边补量，本窗合入不重计这条早改动。09-09 主干 SHA f47370a… 的 [PR patch](https://github.com/zai-org/CogVideo/pull/254.patch) 中，41990b… 把 vreader 帧通道逆序并复制，再转 CHW 和归一化。作者注释称 BGR→RGB。但合入依赖容许 scikit-video 1.1.11，已核 [该发行 wheel](https://pypi.org/pypi/scikit-video/1.1.11/json) 中默认 FFmpegReader 输出 rgb24，设置 OpenCV 只为获取帧数。受支持的默认读取路径原已是 RGB，反转会交换红蓝。这个静态反例限制“修复”口径，未运行 RIFE，也不外推其他读取器或设备。

仅报告：输入适配局部修正，上一日 padding 改动只作同族合入角色。

## 5. 缺口与下一步

**本窗终态保留项。** 下列材料不用于正面证据、Books 或无遗漏断言。

- **Google Research、FAIR、Anthropic 的历史目录。** Google Research 年筛没有可定位到单日的完整时间字段，FAIR 入口为精选，Anthropic 09-05 News 回放返回 429。在具名同期官方目录、署名发布或精确日期与正文的证据组合可读时，只重开对应来源。已核同期目录和具名材料不能给未见条目签无遗漏。
- **Z.ai、Seed 和 ERNIE 的历史目录。** Z.ai 当前 Research 与发布日志不覆盖完整本窗。Seed 可读论文 47/52、博客 2/31，ERNIE 当前技术博客断代。接受相应目录的同期时间切片、Seed 完整游标或可界定日期的具名原件后定点重开。
- **MiniMax 历史视频 API。** 08-31 的基本产品与后来迁移的 API 页面为不同证据角色。缺同期公开接入正文、官方 SDK 或可定日 API 工件，不把它当本窗上线、实现或 Books 依据。取得其中足以核首可用日期的原件时，只恢复该产品线关联。
- **混元整源及已经明确停止的同身份 OpenReview。** 沿用既有停止范围，未尝试替代入口。只按既定恢复条件接受明确授权与正常可访问的原材料。

**窗外交接**

- iPhone 16 与 Apple Intelligence 活动为北京时间 09-10 01:00，预告先前公布。OpenAI Python 1.44.1 的 GitHub release 时间 09-09 19:38:35 UTC，即北京时间 09-10 03:38:35。Z.ai 主干的 i2v draft 为 09-10 07:45:24，仅作后到代码身份。三项属于 09-11 日报的来源日。未经该日独立筛选，不在本窗补写其采用结论。

## 6. 复核

复核者：`/root`（非报告作者）

结论：通过

复核两份原榜的完整字节和 26 个入选 arXiv 位置、精确稿和关键控制，按目标论文、既有重要修订和主干事件核实际证据。分层检查先前题名、迟到登记、版本文字变动、领域应用、防御范围、真实日期和历史目录。重新打开 OpenVLA 与 Self-InCorrect 相邻精确版本、MLIR 既有实现与本次论文的角色、日窗边界的 Apple 和 SDK 原时间。核 CogVideoX 合并及源补丁，用可声明依赖的 scikit-video 1.1.11 发布 wheel 证实默认 `rgb24`，主干无条件反转可交换红蓝。该静态反例不替代其他配置的运行测试。

Ch48 Sirius 实际只新增一段。复核者按 exact v1 §§4–5 检查概率、状态改写和回滚范围，已完成写前及实际写后验收，既有暂存对象保持。V3、Markdown 内链、42 项窗口测试、工作区及暂存区 whitespace 均通过。
