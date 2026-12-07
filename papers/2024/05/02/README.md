# Daily Research — 2024-05-02

**规范：** V3
**窗口：** 2024-05-01 ～ 2024-05-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:51:30+08:00

## 1. 结论

多 token 预测在同一个因果前缀上增加未来位置的监督，还会改变训练时词表张量的驻留。Meta/Fair 的原稿给出了逐头前反向和回收路径，代码任务与自然语言选择题在不同模型规模下也有相反结果。逐头执行及其通信条件已进入 Ch28。IBM 的草稿模型说明上一草稿 token 会改变后继草稿的条件，提交仍由目标模型验证。CacheGen 的当日修订加上量化后的压缩基线，故传输收益须按新版的匹配口径读。

同期原榜的 664 条是 New、Cross 与 Replacement 的宽发现面。仅用户授权窗口和相关主题进入筛选。正文保留 51 个材料家族，其中 8 个是实质修订，实际完成 25 项深入、26 项标准审阅。Books 有 2 项整合、4 项已有覆盖和 45 项仅报告。已隔离的外部限制见 §5；原 50 项验收沿用，新增的早期作者稿及 Ch25 写入已通过独立定点复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[完整 RSS](https://openai.com/news/rss.xml) 1436 项读至 2015-12-11，按窗口检索；[旧目录回放](https://web.archive.org/web/20240506034420id_/https://openai.com/news/research)实得 05-06 后到目录；[公开总报告](https://openai.com/index/disrupting-deceptive-uses-of-ai-by-covert-influence-operations/)查日期冲突。 | 受阻 | 当前 RSS 五条 05-01 CMS 日期与后到内容对象日期不符，无当日完整目录或同期披露时间。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[当窗 News 09:51Z](https://web.archive.org/web/20240501095149id_/https://www.anthropic.com/news)及[Team/iOS 原公告 15:32Z](https://web.archive.org/web/20240501153208id_/https://www.anthropic.com/news/team-plan-and-ios)，原对象 `publishedOn` 14:54Z。 | 已检查 | 可读当窗 Team 及 iOS 上线仅支持工作区、计费及同一用户会话同步的产品事实。研究回放的近邻技术条目已区分。 |
| SRC-GOOGLE-AI | [DeepMind 目录 p4](https://deepmind.google/research/publications/page/4/)到[p5](https://deepmind.google/research/publications/page/5/)夹在 04-25 与 05-06，[Blog p9](https://deepmind.google/blog/page/9/)，[Google Research 2024 真筛选](https://research.google/pubs/?category=2024) 730 条 49 页，按模型主题看 p1–5 和具名作者原稿。另核 [Gemini](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)历史日志。 | 受阻 | Google 原 DOCCI 论文已定位，其出版目录仅有年级归档。未拿到 05-01 机构的独立日级完整目录，日志夹窗无新增。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与[05-02 旧站精选](https://web.archive.org/web/20240502163116id_/https://ai.meta.com/research/)、[Blog p13](https://ai.meta.com/blog/?page=13)至[p14](https://ai.meta.com/blog/?page=14)和[工程 5 月归档](https://engineering.fb.com/2024/05/)；作者 arXiv 同日 MTP／IRPO／Lightplane 原件。 | 受阻 | FAIR 精选可读，所链历史检索未恢复 05-01 的完整出版段。已确认的同族原稿各仅计一次。 |
| SRC-QWEN | [官方 Blog p7](https://qwenlm.github.io/page/7/)实际 04-25～08-08，窗口两侧 04-25 与 05-11，[p8](https://qwenlm.github.io/page/8/)止于 01-25，[Qwen1.5 主支限窗](https://github.com/QwenLM/Qwen1.5/commits/?since=2024-04-30T16%3A00%3A00Z&until=2024-05-01T15%3A59%3A59Z)。 | 已检查 | 可查 blog 和具名仓窗无新增机制，早期 Qwen1.5 已有发布不重算。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[组织](https://github.com/deepseek-ai)、[DeepSeek-Coder 限窗](https://github.com/deepseek-ai/DeepSeek-Coder/commits/?since=2024-04-30T16%3A00%3A00Z&until=2024-05-01T15%3A59%3A59Z)和[V2 原仓自身历史](https://github.com/deepseek-ai/DeepSeek-V2)。 | 已检查 | Coder 指定主支限窗无历史提交，V2 原仓发布行标 05-06，未提前认定。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[Moonshot 组织](https://github.com/MoonshotAI)、[Kimi 原站](https://www.moonshot.cn/)及具名共享引擎 [Mooncake](https://github.com/kvcache-ai/Mooncake)。 | 受阻 | 平台 Blog 仅返动态外壳，GitHub 当前列表与后续 Mooncake 不能代替 2024-05-01 Kimi 历史研究档。 |
| SRC-TENCENT-HUNYUAN | 用户要求停止整源和已识别同身份材料。本日未访问相关入口。 | 受阻 | 只有用户解除对应停止后可定点重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[官方版本目录](https://docs.z.ai/release-notes/new-released)、[GLM-4 原仓](https://github.com/zai-org/GLM-4)，以及[ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/?since=2024-04-30T16%3A00%3A00Z&until=2024-05-01T15%3A59%3A59Z)、[CogVLM](https://github.com/zai-org/CogVLM/commits/?since=2024-04-30T16%3A00%3A00Z&until=2024-05-01T15%3A59%3A59Z)主支限窗。 | 受阻 | 当前研究含多年回顾，晚期发布目录与具名旧主支空列表不能证当日日级目录。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[2024 一方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)页标 0/20/40/60，已读 19/18/10/0 条；Blog 对应 2/0/0/0。[StoryDiffusion](https://storydiffusion.github.io/)另按可读当窗项目工件。 | 受阻 | 论文 47 对总数 52，Blog 2 对 31。05-01 目录 DINOISER 指 2023 原稿，无新技术增量。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[原仓 releases](https://github.com/PaddlePaddle/ERNIE/releases)、[主支限窗](https://github.com/PaddlePaddle/ERNIE/commits/?since=2024-04-30T16%3A00%3A00Z&until=2024-05-01T15%3A59%3A59Z)、[ERNIE Bot 包](https://pypi.org/project/erniebot/#history)以及博客时点 CDX。 | 受阻 | 主支未列当窗项，0.5.5 两文件在 04-29 03:58Z 发布。博客未恢复日级目录。 |
| SRC-XIAOMI-MIMO | [项目站](https://mimo.xiaomi.com/)、[首个 MiMo 工件](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL)以及[原始稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 已核该项目首次公开阶段在 2025-04，早于报告一年的窗口不适用。 |
| SRC-MINIMAX | [中文 Blog](https://www.minimaxi.com/blog)、[英文 Blog](https://www.minimax.io/blog)、双语 News p1–4、[Agent 技术 Blog](https://agent.minimax.io/docs/techblog)和[组织](https://github.com/MiniMax-AI)。 | 受阻 | 直接 News 分页未实际推进到 2024-05，现代站与组织入口不能回补历史首公开日。 |
| SRC-ARXIV | [当期日程](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)，[原榜](https://web.archive.org/web/20240501072638id_/https://arxiv.org/list/cs/new)同日 [14:53Z 回放](https://web.archive.org/web/20240501145351id_/https://arxiv.org/list/cs/new)。New/Cross/Replacement 375/45/244，去重 664，单页片段 1–664。按主题、主类/交叉类和修订信号提取，不扫描 Catchup。 | 已检查 | 原榜覆盖 cs 主题发现窗。830 条 DOI 登记及 OAI 430 条仅作时间和身份辅助，不计为当天新论文，也不替换原榜。 |
| SRC-MLSYS | [2024 作者同族正式目录](https://proceedings.mlsys.org/paper_files/paper/2024/hash/339caf45a6fa281cae8adc6465343464-Abstract-Conference.html)用于核 Lancet 较早或较晚角色。 | 已检查 | 出版元数据写 2024-05-29，与 05-01 arXiv 技术稿分账。 |
| 表外：[StoryDiffusion](https://storydiffusion.github.io/) | [早期项目页](https://web.archive.org/web/20240501082459id_/https://storydiffusion.github.io/)，同日分别恢复两张原作者 Methods 图。 | 已检查 | 仅支持较早的架构公开与演示，后到的定量评估需按版本日期另判。 |
| 表外：[pykan 工件](https://pypi.org/project/pykan/#history) | 作者 0.0.1 PyPI 发布及 04-29～05-01 Git 日期日志，评估与 exact v1 对照。 | 已检查 | 工件早于论文，git 作者时间不当作作者全文公开。 |
| 表外：[Inria 层级 3D Gaussians](https://web.archive.org/web/20240501093011id_/https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/) | 定点恢复 [原稿](https://web.archive.org/web/20240501102759id_/https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/hierarchical-3d-gaussians_low.pdf)和后至 06-19 的精确 arXiv。 | 已检查 | 作者正文在同期 05-01 已可读；后刊载未增加采用命题。 |

[来源、原榜和筛选依据](../_sources/daily-20240502/SOURCE_EVIDENCE.md) · [候选原件及修订对照](../_sources/daily-20240502/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Credible, Unreliable or Leaked?: Evidence Verification for Enhanced Automated Fact-checking (2404.18971v1)](https://arxiv.org/html/2404.18971v1) | 2024-05-01 | 将引用源可信度、可核证据与事后 fact-check 标签泄漏分开，避免事后判定被当作发生前证据。2+2+2=6 | 标准完成 | 仅报告 · 具名事实审核语料的来源诊断 |
| [Markovian Agents for Truthful Language Modeling (2404.18988v1)](https://arxiv.org/html/2404.18988v1) | 2024-05-01 | 把可见推理轨迹变成接收模型唯一可读的历史接口，使轨迹是否携带解题信息可被干预检验。2+2+3=7 | 深入完成 | 仅报告 · 限构造算术的条件信息实验 |
| [A Framework for Real-time Safeguarding the Text Generation of Large Language (2404.19048v1)](https://arxiv.org/html/2404.19048v1) | 2024-05-01 | 将可替换外部 validator 置于解码候选接受之前，并分别测验证调用、生成质量与防御边界。2+2+2=6 | 深入完成 | 仅报告 · 特定输出筛选台架 |
| [Plan of Thoughts: Heuristic-Guided Problem Solving with Large Language Models (2404.19055v1)](https://arxiv.org/pdf/2404.19055v1) | 2024-05-01 | 用模型的状态评价作为在线树搜索启发式，替换固定宽度或深度的计划展开。2+2+2=6 | 标准完成 | 仅报告 · 算术小规模搜索实例 |
| [HELPER-X: A Unified Instructable Embodied Agent to Tackle Four Interactive Vision-Language Domains with Memory-Augmented Language Models (2404.19065v1)](https://arxiv.org/html/2404.19065v1) | 2024-05-01 | 分别比较按任务检索提示与跨任务共享样例，检验原工具接口能复用到哪些互动任务。2+2+2=6 | 标准完成 | 仅报告 · 共享样例接口的模拟实验 |
| [Accelerating Production LLMs with Combined Token/Embedding Speculators (2404.19124v1)](https://arxiv.org/html/2404.19124v1) | 2024-05-01 | 以 target 末隐藏状态与上一草稿 token 一起决定后继草稿，改变独立预测头的条件连接。2+2+2=6 | 深入完成 | 已有覆盖 · INFER-SPECULATIVE-DECODING · [对应章节](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) |
| [Q-GroundCAM: Quantifying Grounding in Vision Language Models via GradCAM (2404.19128v1)](https://arxiv.org/html/2404.19128v1) | 2024-05-01 | 用峰值命中之外的不确定性、区域比率等检查定位图，避免不同归因图被单个 point 分数排序。2+2+2=6 | 标准完成 | 仅报告 · 热图归因和定位指标口径 |
| [Integrating Present and Past in Unsupervised Continual Learning (2404.19132v1)](https://arxiv.org/html/2404.19132v1) | 2024-05-01 | 将当前数据的学习、历史特征稳定与跨阶段判别给不同投影空间，检验单空间冲突。2+2+2=6 | 标准完成 | 仅报告 · 视觉持续学习的目标分责 |
| [Explicit Correlation Learning for Generalizable Cross-Modal Deepfake Detection (2404.19171v1)](https://arxiv.org/html/2404.19171v1) | 2024-05-01 | 将音画匹配信号与单模态表观特征拆开，用跨来源评价测合成检测器的迁移边界。2+2+2=6 | 深入完成 | 仅报告 · 内容匹配的防御分类实验 |
| [MACO: Exploring GEMM Acceleration on a Loosely-Coupled Multi-core Processor (2404.19180v1)](https://arxiv.org/html/2404.19180v1) | 2024-05-01 | 把 GEMM 数据分块、精度模式与多核调度写入有限 tile 指令接口，观察计算与数据流耦合。2+2+2=6 | 标准完成 | 仅报告 · 被测 GEMM 阵列和 ISA |
| [AdaOper: Energy-efficient and Responsive Concurrent DNN Inference on Mobile Devices (2404.19209v1)](https://arxiv.org/html/2404.19209v1) | 2024-05-01 | 用运行时能耗估计选择局部算子分割，分别核对异构并发的时延和整机能耗。2+2+2=6 | 标准完成 | 仅报告 · 单机端侧能耗及响应测量 |
| [Espresso: Robust Concept Filtering in Text-to-Image Models (2404.19227v1)](https://arxiv.org/html/2404.19227v1) | 2024-05-01 | 把生成器保留与下游概念识别分开，对比防御成功和正常概念误拒的取舍。2+2+2=6 | 深入完成 | 仅报告 · 概念过滤的误拒与覆盖 |
| [Understanding Multimodal Contrastive Learning Through Pointwise Mutual Information (2404.19228v1)](https://arxiv.org/html/2404.19228v1) | 2024-05-01 | 用对称对比目标的理想 PMI 最优相似度推导下游线性读出条件，并比较非线性集合核。2+2+3=7 | 深入完成 | 仅报告 · 总体最优和本文分类假设 |
| [GRAMMAR: Grounded and Modular Evaluation of Domain-Specific Retrieval-Augmented Language Models (2404.19232v1)](https://arxiv.org/html/2404.19232v1) | 2024-05-01 | 以同一 SQL 语义生成多种措辞，把知识缺口与检索／生成鲁棒性拆开评估。2+2+2=6 | 标准完成 | 仅报告 · 特定数据库和诊断注入 |
| [HydraLoRA: An Asymmetric LoRA Architecture for Efficient Fine-Tuning (2404.19245v1)](https://arxiv.org/html/2404.19245v1) | 2024-05-01 | 在异质适配数据上用共享输入因子 A、分支输出因子 B 与软路由限制更新族。2+2+2=6 | 标准完成 | 已有覆盖 · TRAIN-LORA · [对应章节](../../../../books/part-04-training-system/30-lora.md#共享哪些方向哪些系数保持独立) |
| [Transition Rate Scheduling for Quantization-Aware Training (2404.19248v1)](https://arxiv.org/html/2404.19248v1) | 2024-05-01 | 以离散权重跨格占比反馈潜变量步长，使学习率计划和实际整数权重变动分开可测。2+2+3=7 | 深入完成 | 仅报告 · 量化格点训练的局部对照 |
| [High dimensional analysis reveals conservative sharpening and a stochastic edge of stability (2404.19261v1)](https://arxiv.org/html/2404.19261v1) | 2024-05-01 | 将 full-batch Hessian 最大特征值边界与小批 SGD 二阶矩稳定性分开。2+2+3=7 | 深入完成 | 仅报告 · 二次模型与有限 SGD 诊断 |
| [DiffuseLoco: Real-Time Legged Locomotion Control with Diffusion from Offline Datasets (2404.19264v1)](https://arxiv.org/html/2404.19264v1) | 2024-05-01 | 多技能离线扩散策略用动作窗口和滞后观察适配实测控制，并报告动作频率与重规划成本。2+2+2=6 | 标准完成 | 仅报告 · 具体离线控制任务和实物边界 |
| [Approximate Nearest Neighbour Search on Dynamic Datasets: An Investigation (2404.19284v1)](https://arxiv.org/html/2404.19284v1) | 2024-05-01 | 把动态索引更新批量和频率加入近似检索评估，并反证静态性能排序直接适用。2+2+2=6 | 标准完成 | 仅报告 · 增量写入与查询工作点 |
| [Revisiting the Adversarial Robustness of Vision Language Models: a Multimodal Perspective (2404.19287v1)](https://arxiv.org/html/2404.19287v1) | 2024-05-01 | 把单模态防御的作用域与图文联合变化分开测，测训练约束对干净和扰动表现的不同影响。2+2+2=6 | 深入完成 | 仅报告 · VLM 受控稳健性和分布变化 |
| [On Improving the Algorithm-, Model-, and Data- Efficiency of Self-Supervised Learning (2404.19289v1)](https://arxiv.org/html/2404.19289v1) | 2024-05-01 | 单增强实例辨识更正历史特征更新，再用分布平方根目标增强稀疏刷新下的局部学习信号。2+2+2=6 | 标准完成 | 仅报告 · 小视觉模型的效率对照 |
| [Knowledge Distillation vs. Pretraining from Scratch under a Fixed (Computation) Budget (2404.19319v1)](https://arxiv.org/html/2404.19319v1) | 2024-05-01 | 把 teacher 前向计进预算后，区分普通蒸馏、高级中间监督和重复数据下的蒸馏收益。2+2+3=7 | 深入完成 | 仅报告 · 同预算的历史 MLM 量级对照 |
| [Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs (2404.19331v1)](https://arxiv.org/html/2404.19331v1) | 2024-05-01 | 用融合减少 depthwise 与 pointwise 之间写回 HBM，但须重新检验片上访存与重复计算。2+2+2=6 | 标准完成 | 仅报告 · 局部卷积访存及 kernel 基线 |
| [StablePT: Towards Stable Prompting for Few-shot Learning via Input Separation (2404.19335v1)](https://arxiv.org/html/2404.19335v1) | 2024-05-01 | 将 hard prompt/输入在冻结 encoder 编码、soft prompt 作查询，再分别看模板与初始化对小样本的方差。2+2+2=6 | 标准完成 | 仅报告 · 模板和初始化稳定性 |
| [Countering Reward Over-optimization in LLM with Demonstration-Guided Reinforcement Learning (2404.19409v1)](https://arxiv.org/html/2404.19409v1) | 2024-05-01 | 用示范的奖励读出定义目标误差，改变 RL 对可被无限放大的单代理分数的追求。2+2+3=7 | 深入完成 | 仅报告 · 示范奖励和有限代理目标 |
| [Lancet: Accelerating Mixture-of-Experts Training via Whole Graph Computation-Communication Overlapping (2404.19429v1)](https://arxiv.org/html/2404.19429v1) | 2024-05-01 | 把 MoE 重叠扩展到同图 non-MoE 计算和反向权重梯度，联合检查 partition 合法性和 collective 时序。3+2+2=7 | 深入完成 | 仅报告 · RAF/拓扑条件下的跨算子重叠证据 |
| [Can Large Language Models put 2 and 2 together? Probing for Entailed Arithmetical Relationships (2404.19432v1)](https://arxiv.org/html/2404.19432v1) | 2024-05-01 | 把孤立数字事实、世界真值关系和使用模型自身数字所得的一致性分账。2+2+2=6 | 标准完成 | 仅报告 · 固定事实及条件化一致性诊断 |
| [TwinDiffusion: Enhancing Coherence and Efficiency in Panoramic Image Generation with Diffusion Models (2404.19475v1)](https://arxiv.org/html/2404.19475v1) | 2024-05-01 | 将当前重叠一致性与邻近非重叠区域的边界优化连起来，并错开各步裁剪以填大 stride 的间隙。2+2+2=6 | 标准完成 | 仅报告 · 特定全景拼片采样 |
| [A Unified Theory of Exact Inference and Learning in Exponential Family Latent Variable Models (2404.19501v1)](https://arxiv.org/html/2404.19501v1) | 2024-05-01 | 用观测似然对数正规化项在隐充分统计量上的仿射形式，确定何时可保同族先验和后验。2+2+3=7 | 深入完成 | 仅报告 · 指数族假设下的精确边界 |
| [Extending Llama-3's Context Ten-Fold Overnight (2404.19553v1)](https://arxiv.org/html/2404.19553v1) | 2024-05-01 | 用少量合成长序列延伸特定 Llama-3-8B-Instruct，分别查长检索和短问答回归。2+2+2=6 | 标准完成 | 仅报告 · 有限 Llama 3 延长上下文 |
| [RepEval: Effective Text Evaluation with LLM Representation (2404.19563v1)](https://arxiv.org/html/2404.19563v1) | 2024-05-01 | 把 LLM 生成质量判别变成取 layer/位置与小样本投影问题，验证逐指标评分能否脱离提示输出。2+2+2=6 | 标准完成 | 仅报告 · 需独立标注的质量投影 |
| [SpComm3D: A Framework for Enabling Sparse Communication in 3D Sparse Kernels (2404.19638v1)](https://arxiv.org/html/2404.19638v1) | 2024-05-01 | 先定位被消费的数据单位，再分别结算稀疏通信载荷、索引和打包成本。2+2+2=6 | 标准完成 | 仅报告 · CPU/MPI 稀疏矩阵通信工作点 |
| [GS-LRM: Large Reconstruction Model for 3D Gaussian Splatting (2404.19702v1)](https://arxiv.org/html/2404.19702v1) | 2024-05-01 | 从 2–4 张已知位姿图直接用像素级 Gaussian 读出物体与场景，减少显式三维中间状态的依赖。2+2+2=6 | 标准完成 | 仅报告 · 静态图像重建台架 |
| [When to Retrieve: Teaching LLMs to Utilize Information Retrieval Effectively (2404.19705v1)](https://arxiv.org/html/2404.19705v1) | 2024-05-01 | 把是否查外部上下文变成可训练且可计价的动作，并比较问题流行度规则与同模型固定路由。2+2+2=6 | 标准完成 | 仅报告 · 训练代理和有限检索分布 |
| [Iterative Reasoning Preference Optimization (2404.19733v1)](https://arxiv.org/html/2404.19733v1) | 2024-05-01 | 用当轮政策生成带正确性差的成对轨迹，再将 chosen NLL 加到相对偏好目标约束绝对概率。2+2+3=7 | 深入完成 | 已有覆盖 · TRAIN-DPO · [对应章节](../../../../books/part-04-training-system/34-dpo.md#chosen-probability-也可能下降) |
| [Better & Faster Large Language Models via Multi-token Prediction (2404.19737v1)](https://arxiv.org/html/2404.19737v1) | 2024-05-01 | 为同一因果前缀增加不同 horizon 的独立目标并逐头回收词表张量，拆开训练监督与推理提交。3+2+3=8 | 深入完成 | 整合 · TRAIN-PRETRAINING · [对应章节](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径) |
| [DOCCI: Descriptions of Connected and Contrasting Images (2404.19753v1)](https://arxiv.org/html/2404.19753v1) | 2024-05-01 | 用相近画面的区别性长描述让语料和评价都覆盖关系、计数与局部细节。2+2+2=6 | 标准完成 | 仅报告 · 长描述的语料与评价实验 |
| [KAN: Kolmogorov-Arnold Networks (2404.19756v1)](https://arxiv.org/html/2404.19756v1) | 2024-05-01 | 首次列入本窗 arXiv 正文的可检验内容是把可训练非线性移到每条输入输出边，并量化小数据拟合与复杂度。2+2+3=7 | 深入完成 | 已有覆盖 · MODEL-FFN · [对应章节](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [Invisible Stitch: Generating Smooth 3D Scenes with Depth Inpainting (2404.19758v1)](https://arxiv.org/html/2404.19758v1) | 2024-05-01 | 用老视角已构建深度作为新视角 completion 的条件，并把生成几何质量单独放到有真值的测试里。2+2+2=6 | 标准完成 | 仅报告 · 几何不变量诊断的原型数据 |
| [MotionLCM: Real-time Controllable Motion Generation via Latent Consistency Model (2404.19759v1)](https://arxiv.org/html/2404.19759v1) | 2024-05-01 | 将潜空间动作一致性蒸馏和空间轨迹控制分开学习，比较质量、控制误差与一步延迟。2+2+2=6 | 标准完成 | 仅报告 · 固定样本的潜空间动作生成 |
| [Lightplane: Highly-Scalable Components for Neural 3D Fields (2404.19760v1)](https://arxiv.org/html/2404.19760v1) | 2024-05-01 | 将射线上离散采样的实际中间量受控留存或重算，同时暴露 Render 与 Splatter 两种方向的梯度边界。2+2+2=6 | 标准完成 | 仅报告 · 神经场渲染与反投影原型 |
| [Towards Accurate Post-training Quantization for Diffusion Models (2305.18723v4)](https://arxiv.org/html/2305.18723v4) | 2024-05-01 | Diffusion PTQ v3→v4 补充 timestep 主动采样校准策略的解释和与随机／启发式比较，重新限定分组误差。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2305.18723v3) | 深入完成 | 仅报告 · 既有分段量化的校准证据 |
| [ComPile: A Large IR Dataset from Production Sources (2309.15432v2)](https://arxiv.org/html/2309.15432v2) | 2024-05-01 | ComPile 增添公开子集的筛选、体积与去重依赖边界，区分不可当成公开现货的全构建量。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2309.15432v1) | 深入完成 | 仅报告 · 编译中间表示数据与公开子集 |
| [CacheGen: KV Cache Compression and Streaming for Fast Language Model Serving (2310.07240v5)](https://arxiv.org/html/2310.07240v5) | 2024-05-01 | CacheGen v4→v5 把 H2O/LLMLingua 也量化后重作比较，收窄带宽和首 token 结论。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2310.07240v4) | 深入完成 | 仅报告 · 历史质量匹配基线修订 |
| [SimAC: A Simple Anti-Customization Method for Protecting Face Privacy against Text-to-Image Synthesis of Diffusion Models (2312.07865v2)](https://arxiv.org/html/2312.07865v2) | 2024-05-01 | 在原防护核心之上增充适用性、图像质量和身份保护有效性不能同单项分数替代的实验讨论。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2312.07865v1) | 深入完成 | 仅报告 · 授权图片的防御评价边界 |
| [Do Diffusion Models Learn Semantically Meaningful and Efficient Representations? (2402.03305v2)](https://arxiv.org/html/2402.03305v2) | 2024-05-01 | 将二维扩散玩具任务的因子化失败从无条件结论收窄为小架构和训练人口下的解释。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2402.03305v1) | 深入完成 | 仅报告 · 旧强断言的实证收窄 |
| [Inference-Time Rule Eraser: Distilling and Removing Bias Rules to Mitigate Bias in Deployed Models (2404.04814v2)](https://arxiv.org/html/2404.04814v2) | 2024-05-01 | 追加训练人口失衡程度的防御对照和重复统计，检验旧修正的成功是否依赖单一基座分布。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2404.04814v1) | 深入完成 | 仅报告 · 视觉分类公平性与样本构成 |
| [Evidence from counterfactual tasks supports emergent analogical reasoning in large language models (2404.13070v2)](https://arxiv.org/html/2404.13070v2) | 2024-05-01 | 增加不同底座训练数据截止期、替代字母表及无工具条件对照，收窄对反事实类比的解释。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2404.13070v1) | 深入完成 | 仅报告 · 同任务的时间污染反查 |
| [How Far Are We to GPT-4V? Closing the Gap to Commercial Multimodal Models with Open-Source Suites (2404.16821v2)](https://arxiv.org/html/2404.16821v2) | 2024-05-01 | 对已有多模态报告补 OCR 比较行和多图对话的定性原件，明确训练单图与测试多图区别。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2404.16821v1) | 深入完成 | 仅报告 · 既有 InternVL1.5 的评价追加 |
| [StoryDiffusion 早期项目页（图片一致性与视频过渡）](https://web.archive.org/web/20240501082459id_/https://storydiffusion.github.io/) | 2024-05-01 | 跨图故事先共享当前图可读的批内参考 token，再用两个端图的语义条件约束过渡视频。2+2+2=6 | 标准完成 | 仅报告 · 早期架构图和作者演示 |
| [层级 3D Gaussians：分块建图与按投影尺度读取](https://web.archive.org/web/20240501102759id_/https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/hierarchical-3d-gaussians_low.pdf) | 2024-05-01 | 大场景可按空间分块训练，运行按屏幕投影范围跨层决定场景读集。 3+2+2=7 | 深入完成 | 整合 `MULTIMODAL-WORLD-MODELS` [Ch25 环境载体](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#环境载体显式模拟重建与可执行假设) |

## 4. 证据与知识整合

### [Credible, Unreliable or Leaked?: Evidence Verification for Enhanced Automated Fact-checking (2404.18971v1)](https://arxiv.org/html/2404.18971v1)

原榜 New #18，2404.18971v1。§§3–4 用 CREDULE 的标注和分组文本长度训练证据判断。§5 的 LIAR-PLUS、MOCHEG 等按源类别拆已经存在的泄漏风险，§6 明确只核文本。未来去除资料提高／降低最终 fact-check 性能属作者假说，不能由当前来源打标认证早期判定鲁棒性。

### [Markovian Agents for Truthful Language Modeling (2404.18988v1)](https://arxiv.org/html/2404.18988v1)

原榜 New #26，2404.18988v1。§§2.6–2.7 将 sender/receiver 的下一观测预测与 trace 绑定。§3 使用冻结 receiver 的下一观测损失回传 PPO 信号，不以人工轨迹标签定义目标。§4.1 的随机加法每题 15 项且训练后期有发散。§§4.2–4.3/Figs. 3–4 在原 trace 上做截断、数位替换等干预，且比较了未参与训练的接收模型。失去替代上下文只能证该设置下输出确实依赖 trace，未认证自然语言推理忠实、轨迹可迁移或模型没有另学编码。

### [A Framework for Real-time Safeguarding the Text Generation of Large Language (2404.19048v1)](https://arxiv.org/html/2404.19048v1)

原榜 New #43，2404.19048v1。原 v1 方法与实验对照逐步检查、条件检查与同模型普通生成，作者分别报告 detox 评分和版权文本相似性。将语句筛选与生成质量/时延分读，模型代理对其它人口可能误判，检查触发少不意味着防护充分。只采用受控防御与拒绝的评价边界。

### [Plan of Thoughts: Heuristic-Guided Problem Solving with Large Language Models (2404.19055v1)](https://arxiv.org/pdf/2404.19055v1)

原榜 New #46，2404.19055v1。§§3.1–3.3 与 §4/T1 把 Game of 24 的中间算术状态与建议动作接入改写的 POMCP。正确性可用确定检查器，随运行时间的成功率比较受模型调用、相同算式人口和结点开销影响。不能把局部符号任务的 89.4% 当现实执行成功率或一般计算等预算结论。

### [HELPER-X: A Unified Instructable Embodied Agent to Tackle Four Interactive Vision-Language Domains with Memory-Augmented Language Models (2404.19065v1)](https://arxiv.org/html/2404.19065v1)

原榜 New #51，2404.19065v1。§2/Fig.2 将按库共享示例与显式挑提示的两条分支分开。§3/T1–4 对同环境相关任务比较，新增提问 API 只支持模拟器可理解的有限问题。成功率与目标完成比例不能互替。附录限制含示例、工具及感知依赖，不能给现实环境的自主执行保证。

### [Accelerating Production LLMs with Combined Token/Embedding Speculators (2404.19124v1)](https://arxiv.org/html/2404.19124v1)

原榜 New #77，2404.19124v1。§3/Fig. 1 使用分阶段 MLP 读 target 隐状态与已提出 token embedding，multiple-candidate tree 仍由 target 打分。先以原文本训练，再用冻结 target 生成的 256-token 序列适配。Llama2-13B 三头、10 候选设置每步从 2.41 到 2.63 个 token。§4 T1/2 的单 A100 FP16 greedy 延迟与 Fig. 3 服务并发属于不同实验，较大的 k 使验证开销压过草稿收益。保留已有章节的条件依赖和 target 提交权，无跨负载吞吐承诺。

### [Q-GroundCAM: Quantifying Grounding in Vision Language Models via GradCAM (2404.19128v1)](https://arxiv.org/html/2404.19128v1)

原榜 New #79，2404.19128v1。方法和结果表比较 BLIP、ALBEF 等四类实证配置下点命中与区域/不确定性指标，讨论同峰值分数不同 mask 分布的反例。GradCAM 派生热图与外部真值只给有限评估，不能从命中证明模型内部使用图中位置的因果路径。

### [Integrating Present and Past in Unsupervised Continual Learning (2404.19132v1)](https://arxiv.org/html/2404.19132v1)

原榜 New #81，2404.19132v1。§3.1–3.3 拆学习目标，Osiris 保共享 backbone 及分投影，对照项目中现阶段类分辨、旧阶段保持和跨任务表示不能合并。§4 的无监督视觉序列与线性评价受任务 ID、数据回放配置和历史样本预算限制。专用头不认证共享骨干没有遗忘，也不等于通用增量训练方案。

### [Explicit Correlation Learning for Generalizable Cross-Modal Deepfake Detection (2404.19171v1)](https://arxiv.org/html/2404.19171v1)

原榜 New #99，2404.19171v1。原 v1 的 §V 中 T2–4 分开两类测试协议和移除匹配目标的结果，音画一致性分数可帮助检测取证，不能证明真实性、来源身份或通用防护。只保分类评估和虚警／覆盖边界，不整理合成冒用方法。

### [MACO: Exploring GEMM Acceleration on a Loosely-Coupled Multi-core Processor (2404.19180v1)](https://arxiv.org/html/2404.19180v1)

原榜 New #104，2404.19180v1。§§II–IV/Figs.1–2 的可变数据流与 tile ISA 分别控制阵列执行与核间工作。ResNet-50/BERT 工作量只支持被测 tile 与多核配置，精度模式的峰值不能当实际训练或 LLM 端到端吞吐，也不证明架构能替换已有 GPU 通用执行。

### [AdaOper: Energy-efficient and Responsive Concurrent DNN Inference on Mobile Devices (2404.19209v1)](https://arxiv.org/html/2404.19209v1)

原榜 New #113，2404.19209v1。§§2.1–2.2/Fig.1 用设备频率、带宽与负荷估算候选布局，动态规划和部分算子迁移避免每次重分整个图。§3/Fig.2 用 Xiaomi 9 Snapdragon 855 的 YOLOv2 在固定普通/高负荷与 CoDL 比较，作者高负荷测到时延减少 12.97%、能耗减少 16.88%。这是单机两个点位，较低时延不保证较低能耗，未验端侧 LLM 或设备间一般收益。

### [Espresso: Robust Concept Filtering in Text-to-Image Models (2404.19227v1)](https://arxiv.org/html/2404.19227v1)

原榜 New #122，2404.19227v1。原 v1 §§4–6 比较下游过滤、修改生成器及正常类别的影响，限定 Stable Diffusion、作者概念定义与分类条件。受测防御改进不授权广泛拦截、不给触发配置或规避流程。实际允许内容与漏拒、误拒及模型换代需另验；仅采用防御测量的分责。

### [Understanding Multimodal Contrastive Learning Through Pointwise Mutual Information (2404.19228v1)](https://arxiv.org/html/2404.19228v1)

原榜 New #123，2404.19228v1。§4.1 的总体 PMI 最优是已有命题。§§4.2–4.3 新增在跨模态标签条件、非奇异性及相似度函数可达到等假设下的分类上界及误差分析。§5 用每模态多个 token 表示及核均值替代双线性读出，§6 的 Conceptual Captions 及有限 zero-shot/linear probing 对照只给局部实证。不可由训练损失低直接认定预训练编码器达到 PMI、语义充分或所有分类任务可线性解。

### [GRAMMAR: Grounded and Modular Evaluation of Domain-Specific Retrieval-Augmented Language Models (2404.19232v1)](https://arxiv.org/html/2404.19232v1)

原榜 New #124，2404.19232v1。§3.1–3.4/Figs.1–2 分别保 SQL 模板、语气改写、实例答案和阶段证据。§4/T1 参考自由分数与人工参照的分歧，T2 中整体正确率可能给非鲁棒组更高分，剥去缺口组与分层采样显露该反例。§6 复数正确答案、工业库 schema/SQL 构造表达域有限。仅采用该测试装置的可观测差，不把行分数当真实因果故障标注。

### [HydraLoRA: An Asymmetric LoRA Architecture for Efficient Fine-Tuning (2404.19245v1)](https://arxiv.org/html/2404.19245v1)

原榜 New #131，2404.19245v1。§2/T1 先对照拆分、rank 和数据异质性。§3/Fig. 4 共享 A、多个 B 及输入相关权重，初始化聚类与路由另计费。§4/T2–3 的 Llama-2 适配比较须按可训练参数、目标投影、激活的分支及任务分组解释。矩阵相似不识别任务知识的唯一位置。基础共享投影、相似可能来自共同初始化以及等参数基线已由现章承载。

### [Transition Rate Scheduling for Quantization-Aware Training (2404.19248v1)](https://arxiv.org/html/2404.19248v1)

原榜 New #134，2404.19248v1。§§III–IV/Figs.1–2 显示同一学习率仍随潜变量距量化边界和梯度分布改变格点跨越频率。§IV 调整 latent 学习率追踪目标格点变动率，真实跨格数、稳定性、量化尺度仍须单验。§V/T1–3 对照同一系列 vision 低位宽网络的 SGD/Adam，不可把真实整数变化率当学习损失或推到所有 LLM QAT、整数推理速度。

### [High dimensional analysis reveals conservative sharpening and a stochastic edge of stability (2404.19261v1)](https://arxiv.org/html/2404.19261v1)

原榜 New #144，2404.19261v1。§§2–4/Figs.1–2 在二次随机回归推导一阶与二阶矩不同边界，噪声核曲线随 batch 改变，低批量近似与 NTK trace 相关。§5/Fig.3 用 FCN/MNIST 等检查，momentum 和实际 LR 依赖原配置。理论的二次模型与独立抽样条件不可移植为任意非凸模型或 Adam 的稳定 LR 公式。

### [DiffuseLoco: Real-Time Legged Locomotion Control with Diffusion from Offline Datasets (2404.19264v1)](https://arxiv.org/html/2404.19264v1)

原榜 New #146，2404.19264v1。§§III–IV 的 observation/action horizon 与控制更新不同，§§V–VII 比较离线基线与选择消融。四足硬件、轨迹示范分布和边缘推理限制实证，不把 zero-shot 实物结果泛化为任意控制或现场安全。

### [Approximate Nearest Neighbour Search on Dynamic Datasets: An Investigation (2404.19284v1)](https://arxiv.org/html/2404.19284v1)

原榜 New #156，2404.19284v1。§§3–4/Figs.2–3 在 SIFT1M 与 DEEP1B 派生流上对照五种方法，计更新和 query；不同流中 HNSW 和 ScaNN 优势随召回率改变。本文未给任意删除、再平衡以及长生命周期持久化结论，因此保留静态／动态分测的现有原则。

### [Revisiting the Adversarial Robustness of Vision Language Models: a Multimodal Perspective (2404.19287v1)](https://arxiv.org/html/2404.19287v1)

原榜 New #158，2404.19287v1。原 v1 防御微调与控件 T1–3 区分自然分布、分布外和组件消融，标准 CLIP、基础训练集合与 few-shot 路径分开。采用跨模态响应和正常准确率同时度量的防御证据，不展开攻击设置，不由该表认证现实安全或跨模型转移。

### [On Improving the Algorithm-, Model-, and Data- Efficiency of Self-Supervised Learning (2404.19289v1)](https://arxiv.org/html/2404.19289v1)

原榜 New #160，2404.19289v1。§3.2–3.3/Fig.2 分离 feature bank 更新与 SqrtKL 目标，§4/T1–4、Fig.3 检查有限数据／小骨干和去 SqrtKL 的对照。不同增强数和硬件时数不能直接当规模普适加速，其他领域数据与 MLM 未验证。

### [Knowledge Distillation vs. Pretraining from Scratch under a Fixed (Computation) Budget (2404.19319v1)](https://arxiv.org/html/2404.19319v1)

原榜 New #177，2404.19319v1。§§2–4/T2 比较 BERT 6/12 层 MLM、不同教师和 GLUE 下游，先固定 no-KD 一轮墙钟再给蒸馏相同时间，并另外切到有限数据重复。6 层 no-KD 与 vanilla KD 近似，TinyBERT/MiniLM 的特定额外监督有收益。约 1.8 倍 token 吞吐是本实验读数。保留 teacher 计算、样本多样性、超参搜索不同分母，不把结论外推到 AR、长文本或不同师生比。

### [Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs (2404.19331v1)](https://arxiv.org/html/2404.19331v1)

原榜 New #182，2404.19331v1。§III 的联结 tile 和通信缓冲使部分生成特征可被下一卷积直接消费。§IV–V 对照固定 GPU、张量形状和融合方向，邻域重叠与资源占用形成额外成本。仅保有限卷积工作量中的 kernel 证据，不把它外推为 transformer 全图优化。

### [StablePT: Towards Stable Prompting for Few-shot Learning via Input Separation (2404.19335v1)](https://arxiv.org/html/2404.19335v1)

原榜 New #184，2404.19335v1。§3.1–3.3/Fig.2 额外加语义 encoder、cross-attention decoder 和两类 loss。§4/T2–4 做 hard/soft 初值以及模块消融，SST-2/PHEME 主结果限分类。新增可训练参数和架构共变，不能把鲁棒性归因给分开输入本身或泛化到开放生成。

### [Countering Reward Over-optimization in LLM with Demonstration-Guided Reinforcement Learning (2404.19409v1)](https://arxiv.org/html/2404.19409v1)

原榜 New #218，2404.19409v1。§3.2/Fig.1 对同 prompt 的示范和生成奖励距离作优化，目标来自示范在同一 reward 上的读数。§5.2/T1 单奖励摘要仍可能异常冗长，§5.3/Fig.4 将独立长度目标并入后才修正该偏离。模型奖励、语言质量与长度各有证据，示范偏差会被继承，未证不再过度优化或能满足任意目标。

### [Lancet: Accelerating Mixture-of-Experts Training via Whole Graph Computation-Communication Overlapping (2404.19429v1)](https://arxiv.org/html/2404.19429v1)

原榜 New #227，2404.19429v1。§§3–5 对 RAF 的依赖和算子分轴求可调度范围，反向只重排依赖许可的 weight-gradient，前向按成本模型重排切片。§6/Fig.10 固定容量分配，先交换动态计数再收发有效数据，容量分配没有因此消失。§7/Figs.11–14 为八节点 A100/V100 集群、改造 GPT-2、512 token、不同可用 batch 和网卡的实验。后到 MLSys 出版元数据 05-29 保独立，缺早同稿证据，不把 arXiv 当开源提交日。调度须验证拓扑/依赖，作者最高端到端约 1.3× 不推广到任意 MoE。

### [Can Large Language Models put 2 and 2 together? Probing for Entailed Arithmetical Relationships (2404.19432v1)](https://arxiv.org/html/2404.19432v1)

原榜 New #230，2404.19432v1。§3.1–3.2 构造 6003 个对象/部件组合，T1 并列两端数字、真值关系以及以模型自身回答推出的关系。§4 指出组合重复使孤立事实汇总不能同一分母读，数值零和模板影响明显。正确关系与正确事实可能不同，条件化一致性不能认证内在符号算法或证明全部模型仅作统计推断。

### [TwinDiffusion: Enhancing Coherence and Efficiency in Panoramic Image Generation with Diffusion Models (2404.19475v1)](https://arxiv.org/html/2404.19475v1)

原榜 New #247，2404.19475v1。§§3.2–3.3/Fig.2 先在给定 mask 约束内优化 crop fusion，再把相邻步骤的采样网格错位。§§4.2–4.3/Fig.5 与消融分别比较视觉边界、整体分布、提示兼容与速度，局部平滑可能牺牲细节。固定全景生成负载给不到时序、三维或端到端普适保证。

### [A Unified Theory of Exact Inference and Learning in Exponential Family Latent Variable Models (2404.19501v1)](https://arxiv.org/html/2404.19501v1)

原榜 New #259，2404.19501v1。§§2.1–2.3 与 §3.1 式(10)把共轭条件与隐变量充分统计量绑定，该形式乘入联合后对应自然参数平移。§3.2 的 mixture/层级实例和后续精确 EM 推导仍依赖正规化、参数映射和真实期望可计算条件。它不提供一般非指数族或任意深网络精确推断，也不将数学条件写成所有优化问题都有闭式训练。

### [Extending Llama-3's Context Ten-Fold Overnight (2404.19553v1)](https://arxiv.org/html/2404.19553v1)

原榜 New #285，2404.19553v1。§§1–2/Figs.1–2 与 T1–3 使用 3.5K 合成样本、QLoRA 与 8×A800，8K 到 80K 是本训练设置。LongBench/InfBench、needle 和短 MMLU 各有分母，不能由某项延长支持推出现实长上下文推理或净预算。FlagEmbedding 当前提交历史仅作为角色线索，未把 commit 日期当权重可用时刻。

### [RepEval: Effective Text Evaluation with LLM Representation (2404.19563v1)](https://arxiv.org/html/2404.19563v1)

原榜 New #288，2404.19563v1。§3.1–3.3 取中间表示、用质量对比形成投影并训练读出。§4/T1、Fig.3 的人类 Spearman 相关随数据、评分维度和 token/layer 改变。投影的校准数据、判分人口和误差各自保留，相关性不等真实事实裁判或在其他模型可重用。

### [SpComm3D: A Framework for Enabling Sparse Communication in 3D Sparse Kernels (2404.19638v1)](https://arxiv.org/html/2404.19638v1)

原榜 New #321，2404.19638v1。§§5–6/Figs.4–5 顺稀疏形状构造消费端和本地位置，局部计算仍可替换，MPI 的 bulk/部分/无 buffer 是不同条件。§7/Figs.6–9/T2 在 Piz Daint CPU/MPI、固定图和 K/Z 下比较通信、内存和 SDDMM/SpMM 耗时，以 900 处理器序列和 1800 规模试验分读。元数据、同 rank 重排和同步另费，未证明 GPU 或 LLM 通用加速。

### [GS-LRM: Large Reconstruction Model for 3D Gaussian Splatting (2404.19702v1)](https://arxiv.org/html/2404.19702v1)

原榜 New #344，2404.19702v1。§3/Fig.2 patch 化图像和射线条件，Transformer 读出 per-pixel Gaussian，借可微渲染监督。T1 对照 Objaverse/RealEstate10K 和匹配的输入条件，所报 0.23 秒限单 A100 和小视图。§4.6 只核单次场景重建、位姿已知和未观测部分失真，不外推到可控世界状态。

### [When to Retrieve: Teaching LLMs to Utilize Information Retrieval Effectively (2404.19705v1)](https://arxiv.org/html/2404.19705v1)

原榜 New #345，2404.19705v1。§3 利用训练集中的作答正确性等代理构造是否发 RET 的监督。§4/T1 对照同底座 always/never retrieval，T3 看 PopQA 上不同问句的真实选择及准确率，T4 的 gold 与实际 top passage 差说明工具有独立误差。只认 NQ/SQuAD 训练与 PopQA 评价条件，不把未检索时正确率或 RET 当泛用知识置信度。

### [Iterative Reasoning Preference Optimization (2404.19733v1)](https://arxiv.org/html/2404.19733v1)

原榜 New #359，2404.19733v1。§2/Fig.1 用整条答案正确性从同题多条 CoT 采样取胜负，旧轮政策作 reference，式(1)中的 NLL 有全序列长度归一。§3/T1–2 比较仅 DPO、NLL 和组合，迭代实证限定数学/ARC 的原数据。多数投票读数另带 32 样本成本，答案正确不能标定每一步正确，直接的 chosen 概率下降问题已由 Ch34 承载。

### [Better & Faster Large Language Models via Multi-token Prediction (2404.19737v1)](https://arxiv.org/html/2404.19737v1)

原榜 New #361，2404.19737v1。§2/Figs.1–2 共享主干和 unembedding，独立头处理未来位置且逐头前反向回收 logits，参数梯度和主干接口梯度须累加。Appendix C/S5 的 0.3B 四头比单头 1.22 倍，原版有 FSDP 层权重通信重叠损失。§3.1/Fig.3 同预算代码对照有小模型反退。§3.7/Fig.5 中 7B 的四头自然语言选择题回退，T1 的部分 pass@k 比较选了测试最优温度。§3.2 只证特定 greedy self-speculative 验证配置。Ch28 唯一写入训练头驻留与成本。Ch18 保持预测条件架构的现有论证。

### [DOCCI: Descriptions of Connected and Contrasting Images (2404.19753v1)](https://arxiv.org/html/2404.19753v1)

原榜 New #370，2404.19753v1。§2/Figs.2–3 有意选择相近图片，由人工对齐关系和区别。§4/T4 的 PaLI 5B 有额外 DOCCI 微调，不与其他基座的零样本结果作公平规模推论。§5/T5 将整体分数与长描述遗漏分读。作者拍摄与文字材料分布有集中性，长度不能替代细节正确性或视场覆盖。

### [KAN: Kolmogorov-Arnold Networks (2404.19756v1)](https://arxiv.org/html/2404.19756v1)

原榜 New #372，2404.19756v1。§2.2/Fig.2.2 的可学习单变量边函数包含基函数与可调样条，接收端求和。§2.4 小网格扩展与 §3.1/Fig.3.1 固定合成函数对照说明某些目标的拟合预算更低，§3.5 仅一维局部样条遗忘例。PyPI 原 pykan 0.0.1 已于 04-29 07:03Z 上传，先计实现发布，当前采用后到论文的拟合和成本对照。正文自述计算慢及未测试广泛任务，Ch16 已解释逐边可训练函数与点激活差异。

### [Invisible Stitch: Generating Smooth 3D Scenes with Depth Inpainting (2404.19758v1)](https://arxiv.org/html/2404.19758v1)

原榜 New #373，2404.19758v1。§3.2/Fig.2 以投影得到的部分深度及图像约束补全，训练的估计／自训练依赖原数据。§4–5/T2–3 同时报非重叠视角误差及对齐设置，图像相似度上升不认证几何；原体素／深度条件、视觉质量和零视图错误须各自解读。不声称新视角拥有物理动力学或占据已核准。

### [MotionLCM: Real-time Controllable Motion Generation via Latent Consistency Model (2404.19759v1)](https://arxiv.org/html/2404.19759v1)

原榜 New #374，2404.19759v1。§3.2–3.3/Fig.3 从 MLD 蒸馏后给 latent motion 加受控轨迹分支，显式坐标为训练/消费条件。§4/T1–5 的 HumanML3D、AITS/FID/轨迹误差是不同分母，一步时间仅所测基座、实现及硬件，不证明可控动态系统或可供执行的物理动作。

### [Lightplane: Highly-Scalable Components for Neural 3D Fields (2404.19760v1)](https://arxiv.org/html/2404.19760v1)

原榜 New #375，2404.19760v1。§3.3–3.4 逐射线读 grid 与 splat 到网格是不同生命周期，自定义 kernel 重算局部梯度状态，§5.1/Fig.2 对比标准 autograd 渲染中间张量，§5.2–5.4 再测场景拟合和网络任务。小内存读数只指对应路径，整体训练仍有特征网格、采样与计算成本，不从可缩放性声称实际世界模拟。项目仓创建日期早于原稿，创建本身不能确定代码首次公开。

### [Towards Accurate Post-training Quantization for Diffusion Models (2305.18723v4)](https://arxiv.org/html/2305.18723v4)

原榜 Replacement #466，2305.18723v4。两版 §3–4 逐段对读。v4 在 timestep 校准构造中补采样与分布差分析，解释当前模型对时间敏感，T1 的条件/生成误差与最终 FID 各有分母。DDIM/LDM 与 100 去噪步的 bitwidth 配置分开。旧分组量化基本方案和新证据不重复评分，理论直觉不外推到任意 sampler 或量化预算。

### [ComPile: A Large IR Dataset from Production Sources (2309.15432v2)](https://arxiv.org/html/2309.15432v2)

原榜 Replacement #489，2309.15432v2。原 v1 已提出生产代码 LLVM IR 构建和链接到许可子集。v2 新有 §§3.3–3.5/T3 分开公开 subset 的 bitcode、文本 IR 和去重前后规模，记录当前许可类别筛选与 provenance 交付。§4 函数/模块统计仍只覆盖该构建采样，去重会缺失完整项目依赖闭包。可据此选择训练/评测分母，不推许可自动适用或可重建全部项目、编译质量。

### [CacheGen: KV Cache Compression and Streaming for Fast Language Model Serving (2310.07240v5)](https://arxiv.org/html/2310.07240v5)

原榜 Replacement #498，2310.07240v5。旧 v4 与当窗 v5 的 §7.1–7.3、T1 与 adaptation 图对读。v5 明确使用 vLLM 作相关比较、压缩基线也量化，Mistral-7B/LongChat T1 与多模型 §7.3 的分母各自保留。相近质量的 H2O 发送 KV 减少 3.5–4×、LLMLingua 3.3–4.2× 属 v5 特定对照，旧范围不可拼接当同配置。传输字节、decode 与 TTFT 独立核验。

### [SimAC: A Simple Anti-Customization Method for Protecting Face Privacy against Text-to-Image Synthesis of Diffusion Models (2312.07865v2)](https://arxiv.org/html/2312.07865v2)

原榜 Replacement #525，2312.07865v2。对读 v1→v2 §§3–4 及 T3 同一组防护实验。v2 补充分设定表现下滑和身份指标与图像质量分开解释。证据仅足说明受测授权图像／下游受限条件有局部防护差额，不给形象挪用、生成或规避步骤，也不把 proxy 当同意凭证或稳定的身份保护保证。

### [Do Diffusion Models Learn Semantically Meaningful and Efficient Representations? (2402.03305v2)](https://arxiv.org/html/2402.03305v2)

原榜 Replacement #555，2402.03305v2。对读 v1/v2 摘要、Figs.2–4 与结论。三种表征相位和受控二维 bump 的分布外失败仍在，v2 删除无法学习有效因子化表征的强断言，改为耦合解释的可能性。投影可视化与未见组合行为不能识别内部结构的唯一机制，不外推到真实扩散模型或否定可行架构。

### [Inference-Time Rule Eraser: Distilling and Removing Bias Rules to Mitigate Bias in Deployed Models (2404.04814v2)](https://arxiv.org/html/2404.04814v2)

原榜 Replacement #609，2404.04814v2。v1/v2 精确对读。旧版已有偏差代理和修正评测，v2 的 Bias Severity 小节/Fig.7 才按 CelebA 设不同少数类占比、训练不同基座，并将目标准确率与偏差分开。部分表加入波动统计。固定属性标签、同数据来源和有限基座设定不足以认证群体通用性或删除模型全部偏差，不记录操作性规避。

### [Evidence from counterfactual tasks supports emergent analogical reasoning in large language models (2404.13070v2)](https://arxiv.org/html/2404.13070v2)

原榜 Replacement #632，2404.13070v2。对读 v1/v2 追加 Appendix S2.4 与 Supplementary Figs.2–3。较新 GPT-4 的训练截止在被比较的早稿之后，作者检查新的随机字母表，并用较早截止模型或关闭代码辅助的轨迹另比。结果降低某个特定题实例照抄的解释权重，不排除相似程序或训练机制，版本和工具使用也不当同模型因果控制。

### [How Far Are We to GPT-4V? Closing the Gap to Commercial Multimodal Models with Open-Source Suites (2404.16821v2)](https://arxiv.org/html/2404.16821v2)

原榜 Replacement #641，2404.16821v2。v1→v2 核 OCR 表中的 Qwen-VL-Chat 补行与 §4/Fig.12 的多图对话。v2 称训练单图，后者展示零样本实例，不能用个例取得多图泛化、长视觉输入或跨图推理保证。模型结构、已有前稿规模结论及已知模型工件仍同族，不二次评分。

### [StoryDiffusion 早期项目页（图片一致性与视频过渡）](https://web.archive.org/web/20240501082459id_/https://storydiffusion.github.io/)

同日原作者发布页和静态方法图。同日作者 Methods 的 Fig.2 显示 current Q 读当前及从其他图片采样出的 K/V，并把叙事 prompt 分图同批去噪。Fig.3 显示两个端图经冻结 encoder 与语义插值，Transformer 残差给每帧 cross-attention 条件。两图当窗分别在 09:06:16Z、12:03:48Z 可实读，分别保图片一致性与视频连续性。早演示无系统定量对照，不将后到论文全实验抬前。

### [层级 3D Gaussians：分块建图与按投影尺度读取](https://web.archive.org/web/20240501102759id_/https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/hierarchical-3d-gaussians_low.pdf)

[同期作者项目](https://web.archive.org/web/20240501093011id_/https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/)在 UTC 05-01T09:30:11Z 已公开指向原稿，10:27:59Z 的 PDF 10,836,570 B、SHA256 `49d81578da94c00529ccb2dd2068f680d1d4cd0e0ac0e26652cf3e1c2345497e`，均属北京时间 05-01。[06-19 arXiv v1](https://arxiv.org/pdf/2406.12080v1)保同机制和评价，不另迁归属。

§§4.1–4.2、6.1–6.3、8.2–8.3 Figs. 3–4/Tables 2、4–6 区分共享粗重建、各块利用相邻视图及受控合并、包围盒树上按画面范围选 cut 与父子参数插值。尺度和旋转插值的轴对齐影响切换外观，训练费用、块载入、展开、实际渲染须分开。实测对比限给定轨迹、分辨率与设备，部分场景质量和显存需要额外权衡，不能据帧率称任意大静态场景可实时。§9 的预算自适应 LOD 属以后工作。Ch25 落入静态环境的表示与读出，不用数据生成替真实动态状态。

## 5. 缺口与下一步

**本窗终态保留**

以下各项不用于正面证据、Books 或无遗漏断言。

- **机构历史目录。** [OpenAI 旧研究目录](https://web.archive.org/web/20240506034420id_/https://openai.com/news/research)只恢复 05-06，五条后来报告的下属条目在 RSS 标 05-01，现存对象带 05-21 创建时钟，不能以日期标签给当日正文发布。仅重开五条同期可读原对象或原发布日志。Google Research 年级索引、FAIR 精选、Kimi 平台、智谱 Research、ERNIE 技术博客和 MiniMax 双语目录不足以复原当日完整技术段。有效替代为目标日可读的官方归档、日期落实到具名原文的发布记录或同一角色的原始工件。恢复时只核对应来源及已具名项目。
- **Seed 目录差额。** 2024 原 API 论文 47/52、技术博客 2/31。当前公开页和下一页没给剩余段，明确不以当前数组推断缺失项目无本日贡献。可接受同一 API 的缺项恢复或带当日日期和正文的作者记录。DINOISER 仍是 2023 已有版本，StoryDiffusion 已证早期方法图独立关闭。
- **访问停止。** 腾讯混元全源及已识别同身份保持用户停止。已停 OpenReview 身份仍不重开。停止项只能由用户解除并在必要公开原件可读后定点恢复。

**窗外归属**

- DeepSeek-V2 官方仓宣布开放日期为 05-06。Google [Gemini API](https://ai.google.dev/gemini-api/docs/changelog)已见 05-10 下一期条目。StoryDiffusion 后续具体技术稿 [2405.01434v1](https://arxiv.org/abs/2405.01434v1) 是另一证据角色，不将它的训练、评价或首次实现归给 05-01。

## 6. 复核

复核者：/root（原 50 项）与 /root/weekly_org（新增 Inria 项，非该项作者）

结论：通过

核对 14 个每日源的实际区间、三组原榜、会议和项目工件的日期角色以及 50 个候选的身份、准入、证据边界、状态与 Books 决定。重要修订按当前精确版本及所需前版核查。对新增确认的 5 项 New 和 2 项 Replacement 重新看方法、主要反证及原榜位置。分层复查了金融表格、轮内兼容与正文角色、代码和反事实对照、已公开工件、重复修订及报撤回的排除证据。其余无关宽表没有逐篇独立审阅。StoryDiffusion 的当窗图文和后到论文各自使用，OpenAI RSS 回填和 Seed 历史目录差额保持隔离。

独立核对 Ch28 `TRAIN-PRETRAINING` 单段适用边界、原文 §2/Fig.2、附录 C 表 S5 和盘面写后差异。索引对象 `14e46c374ca4a500e46f440b3a54eb265c662c33` 保持。V3、3 份 Markdown 的 12 个本地链接及 Git 空白检查通过。
- /root/weekly_org 独立通过 Inria 定点新增的准入、证据与 Ch25 PRE/实际 POST。对读同期项目、精确 15 页原 PDF 的 §§4、6、8、9 和后到 2406.12080v1。当日两个作者公开原件均在北京时间窗内，原项目页和 PDF 的上次修改时间分别为 UTC 04-30T21:21:07Z 与 21:19:51Z，也在北京时间 05-01。按相同官方路径查此前截至 UTC 04-30T15:59:59Z 无成功回放，结论限已证首到原件。实际 Ch25 仅预定位置新增一段与标记，写前 2624bc3e8080 至写后 f451483e9f3e，索引 4bd40419598f 保持。共 51 条候选与证据配对，V3、13 个当地链接和双 Git 空白检查通过。
