# Daily Research — 2024-10-09

**规范：** V3
**窗口：** 2024-10-08 ～ 2024-10-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:09:47+08:00

## 1. 结论

SwiftKV 用同一个浅层输出提前生成各深层自己的历史 KV，再由 AcrossKV 单独决定哪些深层共享一份缓存。HCache 处理另一种问题，即在请求历史被卸载后，如何按层组合 hidden-state 重投影、原 token 重算和完整 KV 搬回。TidalDecode 在完整历史上减少每层读取，周期纠正是原论文提案，未打开这条路径测主性能。三个结果分别关注生成缓存、恢复缓存和消费缓存。

Differential Transformer 对两个独立归一的注意力分布做带符号读取。质量比较要和逐头归一、两路匹配以及 H100 吞吐开销一起读。以上落 Ch43、Ch45、Ch14 三处，保原完整执行路径和已验证的回退。LayerKV v2 新增排队重负载的 P99 TTFT 证据；均值、P99、吞吐和 kernel 时间不可互换。OpenMathInstruct-2 v2 则把同一实测的说法收窄至强、弱模型生成的等量数据，撤下此前的 on-policy 解释。

Anthropic Message Batches 的 v0.36.0 初版公开工件在本窗。批状态、单项结果与输出文件的顺序彼此独立，历史服务限制不能代替内部调度或逐项时延验证。

原榜 813 New / 82 Cross / 638 Replacement，共 1,533 个唯一 ID。共 115 个家族获得处置，包括 86 个 New、1 个 Cross、27 个具实质差分或纠错的修订与 1 个官方 API 发布。证据 45 项深入、70 项标准，Books 3 项整合、45 项已有覆盖、67 项仅报告。整日报告已通过非作者验收。[来源与原榜](../_sources/daily-20241009/SOURCE_EVIDENCE.md)、[筛选记录](../_sources/daily-20241009/PAPER_NOTES.md)。

## 2. 来源覆盖

精确 URL、查询、实际停止位置及材料边界见 [来源记录](../_sources/daily-20241009/SOURCE_EVIDENCE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research、News RSS 及版本历史的 10-07 至 10-09 日界 | 受阻 | 本窗具名 Hearst 公告为内容合作。未恢复同期逐日 Research 历史目录。 |
| SRC-ANTHROPIC | Research、当期 Message Batches 发布、SDK 0.36.0 与 PyPI 同件，及次日 News 回放 | 受阻 | 公测技术原件已处理。完整 Research 同期逐日目录仍缺。 |
| SRC-GOOGLE-AI | DeepMind Publications 第4页／Blog 第9页，Google Research 2024 目录，Gemini/Vertex 相邻日志 | 受阻 | Research 原日目录未恢复。已停止身份保持停止。 |
| SRC-META-AI | FAIR、Meta News 第9–10页，10月工程归档与 Llama Models 当日主干 | 受阻 | Llama Models 主干无命中。旧 FAIR Publications 不达目标日。 |
| SRC-QWEN | 官方博客第5–6页，2.5/更名 VL 主干 UTC 单日，72B 基础和 AWQ 工件 | 已检查 | 两主干日期过滤为空；所查 72B 权重未变。 |
| SRC-DEEPSEEK | 历史 API、V2 主干与 V2.5 权重/card | 已检查 | V2.5 98b11844 只新增模型卡库标签。 |
| SRC-MOONSHOT | Platform Blog、Changelog 历史、GitHub 组织公开目录 | 已检查 | 09-30 产品功能早于窗口；未见另一具名独立发布。 |
| SRC-TENCENT-HUNYUAN | 按用户指示全源和已识别同身份停止 | 受阻 | 用户明确解除停止且原始资料可用后，只定点重开受影响项。 |
| SRC-ZAI | Research 前两页、Release Notes、GLM-4/CogVideo 当日主干 | 受阻 | 主干日期过滤均返回空；缺同期 Research 完整原日目录。 |
| SRC-BYTEDANCE-SEED | Research、论文目录及 2024 分类 API 至偏移 60 | 受阻 | 实际论文 47 条、博客 2 条，小于声明 52/31；所见目录事件只作线索。 |
| SRC-BAIDU-ERNIE | 技术博客、官方 Release、当日主干与千帆历史 | 受阻 | 主干日期过滤为空；旧博客最近的可查快照跨年。 |
| SRC-XIAOMI-MIMO | 官方站、仓和首期技术原件 | 不适用 | 系列在 2025 年出现。 |
| SRC-MINIMAX | 中英文公开博客和第8–10页、Agent Tech Blog 与组织 | 受阻 | 目录未覆盖到目标日，Video‑01 工件按实际公开时点处理。 |
| SRC-ARXIV | [Tuesday 原榜](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new)、14:47:34Z 在窗止与 16:18:44Z 后界。主题初筛 327/16/286 | 已检查 | 另核 DataCite 9 页，1,605 DOI 与原榜相交 891。 |
| 表外：[SWE-bench](https://www.swebench.com/multimodal.html) | 仅核官方 10-07 初件身份及 10-08 arXiv v1 评测增量 | 已检查 | 较旧仓工件和后继正式版本不重复纳入。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic Message Batches API 的批与单项契约](https://www.anthropic.com/news/message-batches-api) | 2024-10-08 | 官方 v0.36.0 三种批状态在固定 SDK 证明。2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch42 已覆盖请求终态与资源回收，此处只采具名历史 beta 的客户端契约 |
| [FaithEval 的上下文证据分型](https://arxiv.org/html/2410.03727v1) | 2024-10-08 | Fig3 将原题替换为无答案、冲突或反事实背景，§4/Figs4–6 分别比较固定模型在三种证据条件下的行为。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，证据支持、输出拒答与标准答案要分开测 |
| [配对偏好的生成式判别](https://arxiv.org/html/2410.03742v1) | 2024-10-08 | §§3–4 的 Con-J 先生成对比理由再判二元偏好，T1–3 比较 scalar、生成和无理由变体，Fig4 改变训练偏差强度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限判别任务与偏好数据切片 |
| [按样本顺序重采样并合并 SFT 参数](https://arxiv.org/html/2410.03743v1) | 2024-10-08 | §2.2–2.3/T1 先比较参数选择与平均，再改变训练样本的排列。2 + 2 + 2 = 6 | 标准完成 | 仅报告：在有限模型和训练批次中测顺序敏感性 |
| [稀疏低精度模型的可合并适配](https://arxiv.org/html/2410.03750v1) | 2024-10-08 | §§2.3–2.5 的稀疏保持和量化感知适配更新限制可合并域。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，低位与固定 sparsity mask 下合并适配器需要单验 |
| [流式 ASR 的定长左上下文](https://arxiv.org/html/2410.03752v1) | 2024-10-08 | 论文把长音频流的短分段、对齐及左上下文单独控制。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，streaming 的可见前缀及语音表示接口 |
| [先预测语义再迭代去噪](https://arxiv.org/html/2410.03755v1) | 2024-10-08 | Fig1 将 D-JEPA 的无噪语义表示与后续预测去噪配合，Table1/Fig2 报 ImageNet256 对照、不同采样效率和净时延。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者生成管线与条件规模内的实测 |
| [跨层权重共享低秩基](https://arxiv.org/html/2410.03765v1) | 2024-10-08 | §§3.1–3.3/Figs2–4 把若干层权重拼入共同 SVD，保同一基底与每层不同系数。2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体权重矩阵种类和压缩率依实测 |
| [人评不确定性会污染相关系数](https://arxiv.org/html/2410.03775v1) | 2024-10-08 | 原 NLI 与 SummEval/MT-Bench 的 Tables1–3、Figs1–2 分人-人和人-机、按一致性切分，并用随机判别器模拟边界。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，分布与 annotator 身份、同群抽样共同决定比较 |
| [多模型候选词表的 top-k 并集](https://arxiv.org/html/2410.03777v1) | 2024-10-08 | §§3–4/Figs2–3/T1–2 将模型选择和候选词并集合并分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：融合机制对共同词表、模型质量差和解码接口敏感 |
| [语音文本模型的自造交叉指令](https://arxiv.org/html/2410.03798v1) | 2024-10-08 | §§3.2–3.4/Figs2–4 将语音识别后理解任务与对指令的响应拆开，利用原文本 LLM 自造指令和答案再做语音扩展。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者文本 teacher 及语音任务外推 |
| [跨层激活聚合的推测草稿](https://arxiv.org/html/2410.03804v1) | 2024-10-08 | §§3.1.1–3.1.2/Fig2 沿层聚合目标已确认前缀的 decoder-layer 激活，并在草稿端投影为 cross-attention 的 K/V。同一草稿周期复用条件，不能把目标现成的 KV cache 当输入。2 + 2 + 2 = 6 | 深入完成 | 仅报告：跨层草稿的额外读取与拟合还需配对 |
| [图式模型路由的未见模型验证](https://arxiv.org/html/2410.03834v1) | 2024-10-08 | §2.3/Fig5 将 task、query、LLM 与观测性能组织成图，§3 数据切分与 T2–3 固定模型和成本，§4 比较关系模型的选择。2 + 2 + 2 = 6 | 标准完成 | 仅报告：平台模型集合和费用口径的具名对照 |
| [SWE-bench Multimodal 的普通软件修复测量](https://arxiv.org/html/2410.03859v1) | 2024-10-08 | 10-08 v1 §§2.2–3 提供公开数据工件之外的筛选、人工评阅、带图与纯文本对照。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，诊断必须隔离输入、任务和验证器变化 |
| [推理解法轨迹与内部化规划](https://arxiv.org/html/2410.03864v1) | 2024-10-08 | §§2.2–2.4/Fig2 用候选推理方式搜轨迹，然后在不同预算和题集比较外置与内部化选择，§3/T3–4 对照固定策略。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控良性数学与逻辑任务 |
| [空间关系随观察姿态改变](https://arxiv.org/html/2410.03878v1) | 2024-10-08 | Fig5 把位姿作为 scene graph 条件，T1 与人标核对区分布局和关系。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，坐标帧、观察与评测状态必须显式 |
| [家庭活动的反事实规划测量](https://arxiv.org/html/2410.03907v1) | 2024-10-08 | §3/Figs2–4/T2 修改正常模拟情景的一项条件后重新标注计划，§4 对照人评和模型结果。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，普通任务方案与外部执行验证分离 |
| [SwiftKV 的深层 KV 提前生成](https://arxiv.org/html/2410.03960v1) | 2024-10-08 | §§3.2–3.5/Fig1/Eq2，边界 hidden 经各后层的 KV 投影，只有提示末 token 继续经过完整深层处理以产生首个新 token。3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#phase-aware-layer-executionprefill-与-decode-不必共享同一计算图)，phase-aware layer execution |
| [学习粗粒度语音单位](https://arxiv.org/html/2410.04029v1) | 2024-10-08 | §3/Fig2 用迭代蒸馏塑造伪音节分界及可控率，§§4–5/T1–4 分界识别、token 速率和下游语音重建。2 + 2 + 2 = 6 | 标准完成 | 仅报告：一套分段模型与声音分布下的计算预算 |
| [顺序事实编辑的层内权重更新](https://arxiv.org/html/2410.04045v1) | 2024-10-08 | 普通事实序列中 Fig2/T1 比较权重回卷、选择性更新与遗忘/蛮改，分别报 edit efficacy、泛化及 specificity。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限事实任务与基线的人口 |
| [自纠正训练区分初答与修复](https://arxiv.org/html/2410.04055v1) | 2024-10-08 | T1 给模型没有训练时的自纠正基线，T2 与方法段比较学习后在视觉与语言条件下的结果。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md)，反思可改善已知错误仍须独立核验 |
| [跨层低秩张量适配](https://arxiv.org/html/2410.04060v1) | 2024-10-08 | §§3.1–3.2/Fig1 把层和头等轴纳入张量分解，再在同参数数量比较独立 LoRA。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，LoRA 共享因子要对任务、层位和有效秩分别验 |
| [ϵ-VAE 的生成式视觉解码](https://arxiv.org/html/2410.04081v1) | 2024-10-08 | §3/Fig1 将常规 decoder 换为 latent 条件的迭代 denoising。2 + 2 + 2 = 6 | 深入完成 | 仅报告：部署取舍受解码步数、下采样与分辨率影响 |
| [模型续训的学习率路径切换](https://arxiv.org/html/2410.04103v1) | 2024-10-08 | §§2–3/Figs4–5 比较以前一公共训练路径续接，再调整后段学习率的版本更新。2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型、多版本训练计划比较 |
| [不可回答的视觉问题对照](https://arxiv.org/html/2410.04107v1) | 2024-10-08 | §3/Figs2–4 建成可答/不可答配对集，§4/T2 分领域比较拒答和正常作答。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，输入是否支持回答与评估测量分开 |
| [蒸馏的动态 teacher 与双向参数映射](https://arxiv.org/html/2410.04140v1) | 2024-10-08 | §§3.1–3.3/Figs2–3 用逆重参数化从较小网构造动态 teacher，按通道、分支共享。2 + 2 + 2 = 6 | 标准完成 | 仅报告：网络宽深可重参数化及受控视觉训练任务 |
| [概率推断视角的偏好约束](https://arxiv.org/html/2410.04166v1) | 2024-10-08 | 比较按偏好事件构造训练目标而非只做单一 pair 似然，Figs1–2 先用函数控制台架，再看普通仿真任务。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控目标、数据和策略族的优化现象 |
| [扩散时间区间的单师多生](https://arxiv.org/html/2410.04191v1) | 2024-10-08 | §3 将一个较大去噪 teacher 分解为多个各管噪声时间段的 student，再保一定共享训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同学生装载和样本路径的成本未充分覆盖 |
| [组合偏好目标的组件检验](https://arxiv.org/html/2410.04203v1) | 2024-10-08 | T1–2 将常见目标变化写成不同组件并分别消融。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md)，分开偏好比率、margin 和长度条件 |
| [长文注意力的相关合并与选择](https://arxiv.org/html/2410.04211v1) | 2024-10-08 | §4.1/Fig2 先组织合并查询，再按相关性选可见键值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限长文与微调配置 |
| [不经多步蒸馏的一步图像超分](https://arxiv.org/html/2410.04224v1) | 2024-10-08 | Fig4/T1 与损失定义给一致细节和高频指标对照，比较直接训练一步与其它扩散超分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：真实图像降质和作者 decoder 路径 |
| [知识冲突的引用与采信分测](https://arxiv.org/html/2410.04241v1) | 2024-10-08 | T1–2 给模型条件、反事实来源和定点回答示例，区分引用标记与模型是否改变选择。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，检索来源与生成的引用责任分开 |
| [Transformer 替代算子的条件复杂度界](https://arxiv.org/html/2410.04271v1) | 2024-10-08 | §§2–4/Theorems1.1–1.4 用文档相似度的有限定义比较表示长度与注意力表达能力。2 + 2 + 2 = 6 | 深入完成 | 仅报告：正式任务定义与最坏输入下界 |
| [用梯度掩码分出表示训练路径](https://arxiv.org/html/2410.04332v1) | 2024-10-08 | §4.1/Fig3 和附录 Table2 在普通数字 autoencoder 中按监督信号对表示子集做反向路由。2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅保 §4.1 的良性 MNIST 表示实验 |
| [替换 tokenizer 时恢复输入输出映射](https://arxiv.org/html/2410.04335v1) | 2024-10-08 | §§3.1–3.3 扩展词表并初始化替换层。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md)，词表变化需要版本化 embedding 与输出头 |
| [长文 RAG 的文档与示例预算](https://arxiv.org/html/2410.04343v1) | 2024-10-08 | §§3.2–3.3/Fig3 分文档、演示样例及多轮子查询，§§4–5/T1/Figs4–6 在作者 LLM/检索器下比较相同有效上下文与经验拟合。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，检索深度及迭代成本必须在同有效上下文比较 |
| [用 ordinal 排名训练偏好](https://arxiv.org/html/2410.04346v1) | 2024-10-08 | §§3–4.1/Tables1–3 分离数据、比较方法与受测排序／生成效果，要求同一 prompt 有多个标序回答。2 + 2 + 2 = 6 | 标准完成 | 仅报告：比较多候选排名的人口和目标 |
| [DPO 的 token 重要性估计](https://arxiv.org/html/2410.04350v1) | 2024-10-08 | §5 区分目标推导，§§6.1–6.2/Fig2 由两个模型估计相对权重，§7.4/Fig3 给普通摘要对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同族解答样本的估计权重和效果 |
| [外部视频模型引导去噪轨迹](https://arxiv.org/html/2410.04364v1) | 2024-10-08 | §§3.1–3.3/Fig2、§4/T1–2 和 T3 的强度、步数对照核早期去噪沿外部或同一模型的预测插值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部 teacher 开销和提示遵从需要配对 |
| [FPGA 内存阵列 GEMV 叠层](https://arxiv.org/html/2410.04367v1) | 2024-10-08 | §§III–V/Figs2–6/Tables III–V 对照 tile 控制、placement 与 BRAM 代价，区分后布局频率、算子吞吐和整模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备、存储宏块和频率配置边界 |
| [随机 Transformer 的输入输出适配再测](https://arxiv.org/html/2410.04368v1) | 2024-10-08 | Fig1/T1 对同任务比较只训输入输出、训练全模型及 LSTM，包括错配设置。2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结随机主干的受控算法任务 |
| [SparseVLM 的文字条件视觉剪裁](https://arxiv.org/html/2410.04417v1) | 2024-10-08 | §§3.2–3.4/Figs2–3 选与视觉更相关的文字 raters，再据注意力对视觉 token 作剪裁和回收聚合。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md)，视觉裁剪需要区分选择依据、聚合证据和逐任务质量核验 |
| [长上下文逻辑检索难点拆测](https://arxiv.org/html/2410.04422v1) | 2024-10-08 | §§3–4/Tables1–4/Figs1–3 将直接、多匹配和逻辑条件检索分开。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，检索条件与任务评估粒度分开 |
| [图像描述的早退门与蒸馏](https://arxiv.org/html/2410.04433v1) | 2024-10-08 | §3.3 与 §4 的推理机制按门限在不同深度提前退出。2 + 1 + 2 = 5 | 标准完成 | 仅报告：具名视觉任务中的小规模早退对照 |
| [上下文学习的表示与判别切口](https://arxiv.org/html/2410.04468v1) | 2024-10-08 | Fig2–3 对比基于独立 encoder 的对齐、质心分类与中间层读数。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部小模型与指定输入格式的解释证据 |
| [ErrorRadar 的数学修复与定位分测](https://arxiv.org/html/2410.04509v1) | 2024-10-08 | 原 Fig3/T2 保人工标注与普通学生解题过程，分别测是否发现错误及定位。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，局部定位、答案质量与反事实输入应分开 |
| [可逆 adapter 合并多个输入](https://arxiv.org/html/2410.04519v1) | 2024-10-08 | §3.1–3.3/Fig2 用训练的合并与反向拆分 adapter 在共享主干输入中编码多样本，再按请求位置恢复预测。2 + 2 + 2 = 6 | 深入完成 | 仅报告：模型本身重训练的多输入映射与 serving batching 分开 |
| [端侧工具名随机化与函数选择](https://arxiv.org/html/2410.04587v1) | 2024-10-08 | §§3–4/Figs1–3 用函数名/参数名掩码及不相干示例减少训练依赖。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，工具 schema 的语义与实际执行授权独立 |
| [REFUEL 的对话后续回报估计](https://arxiv.org/html/2410.04612v1) | 2024-10-08 | §3.1–3.2 用相对未来回报回归并连接逐轮优化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟用户与固定问题两种分布不同 |
| [生成式普通机器人策略的在线失败监测](https://arxiv.org/html/2410.04640v1) | 2024-10-08 | §4/Figs2–6/Tables1–2 以可重叠动作 chunk 的时间一致性和 VLM 判断任务进度组成两个检测，台架和受控实机分别看。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，局部执行一致性、进度判断与控制回退角色 |
| [多模态模型的主动观察对照](https://arxiv.org/html/2410.04659v1) | 2024-10-08 | §3 数据约束与 §4.2/Fig4 明确通过局部视觉操作获得额外观测，测输入预算变化下的任务效果。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部裁图或放大与真实视角控制分开 |
| [用规则分歧选训练样本](https://arxiv.org/html/2410.04715v1) | 2024-10-08 | §3/Fig1 先生成质量规则，再用相关性与 DPP 选规则、建立打分计划，§§4–5/Figs2–3、Tables1–2 比较同源评分与有限下游任务。2 + 2 + 2 = 6 | 标准完成 | 仅报告：由规则生成器和选择器共同定义训练人口 |
| [固定样本预算下的指令多样性](https://arxiv.org/html/2410.04717v1) | 2024-10-08 | §§3.1–3.2/Figs2–3 在给定合成样本总数下解耦指令数量、每族样本和长尾分布。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，指令族覆盖与单族模板扩充要单独盘点 |
| [生成中间状态的扩散校正](https://arxiv.org/html/2410.04721v1) | 2024-10-08 | 作者在自回归多模态生成循环插入扩散修正，Figs4–5/T1 以局部条件约束和图像序列量表比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告：正常故事图像的有限半闭环结果 |
| [时空预测的分解顺序](https://arxiv.org/html/2410.04733v1) | 2024-10-08 | §3.3/Fig4 区分 Full、分解及交错空间/时间轴，§4/Tables2–5 比较不同训练与数据条件。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，时空历史接口和未来预测需明确 |
| [多模态 token 级评分位置](https://arxiv.org/html/2410.04734v1) | 2024-10-08 | Fig2/T1 将输入图文和回答整体送入判别器，但让各 token 产出局部错误分数，对比 response-level head。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限标注文句和输出范围 |
| [TableRAG 的 schema 与 cell 两次索引](https://arxiv.org/html/2410.04739v1) | 2024-10-08 | 原方法 Fig2 将字段名称与格内值分开编码检索，再取原表的数据供回答。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，派生索引应保留原数据位置和检索边界 |
| [冲突事实训练中的形式性偏好](https://arxiv.org/html/2410.04784v1) | 2024-10-08 | T2–3 窄看 Llama2-7B 微调改变冲突样本表述及 style 的配对，量的是给定数据的选择率。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，变化应区分语言形式与事实质量 |
| [长文图检索的停止预算](https://arxiv.org/html/2410.04790v1) | 2024-10-08 | T1/Fig4 按层级加权图组织段落，候选随问答进度增加，比较停止耐心的回答结果和 TFLOPs。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，多轮检索的展开、停止与费用分开 |
| [把注意力分数作为特征图做局部处理](https://arxiv.org/html/2410.04798v1) | 2024-10-08 | [较早的 DAPE](https://arxiv.org/html/2405.14722v3#S3.SS2) 已对分数做点级 MLP。新稿 §3.3/Fig1 把归一前的分数作为特征图，将 1×1 扩为沿 key 轴 1×k，约束下三角有效位置。2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练窗、CAE 邻域与数据集对照 |
| [语言模型结构的低成本代理排序](https://arxiv.org/html/2410.04808v1) | 2024-10-08 | Fig1/T1 组成结构搜索代理的近似算子，与手工统计、耗时和排序相关性比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理的所选搜索空间和预算 |
| [扩散个性化的持续低秩适配](https://arxiv.org/html/2410.04891v1) | 2024-10-08 | §3 的旧知识保留与新适配更新配合，T1–2、Fig2 分对象与风格在不同序列的遗忘与新样本质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：对象和风格保留的受限训练证据 |
| [预测下一状态学到的物体关系](https://arxiv.org/html/2410.04940v1) | 2024-10-08 | 作者比较基于 next-state 的对比动态和自编码学习，Figs2–4 在受控模拟数据测对象读出与状态预测。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，表示探针、预测损失与物理状态分别验 |
| [HCache 的逐层混合恢复与双阶段存盘](https://arxiv.org/html/2410.05004v1) | 2024-10-08 | §§3.1–4.2/Figs5–8 由保存的 hidden 在 GPU 做同模型 KV 投影。3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点)，部分状态重建与传输费用 |
| [DEPT 的 embedding 与共享主干分工](https://arxiv.org/html/2410.05021v1) | 2024-10-08 | §2 的 universal、specialized 与 adaptive 词嵌入变体将部分域/语言词表映射和共享主干划开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：多语与领域分布可分的局部训练对照 |
| [选择训练任务以适配普通机器人](https://arxiv.org/html/2410.05026v1) | 2024-10-08 | Fig2–4 分 GP 协方差选择和神经策略按任务成效校验，再看普通机械臂模拟状态和 RGB。2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名任务族和台架的样本选择策略 |
| [借重参数化选择初始化尺度](https://arxiv.org/html/2410.05052v1) | 2024-10-08 | 论文 Tables1–3 分激活 gate 前后的尺度、参数设定和训练配置，用初始化变换测 loss spikes。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)，训练稳定性要回到输出分布与 residual 路径 |
| [TidalDecode 的跨层位置索引与周期修正](https://arxiv.org/html/2410.05076v1) | 2024-10-08 | §3.1/Figs2–3/Alg1 保留每层完整地址可索引的 KV，在选定层更新 Top-k 索引，其余层读自己的 KV 子集。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，跨层选择和 ReSA 已提交状态的稠密修正 |
| [按字节比较跨模态通用压缩](https://arxiv.org/html/2410.05078v1) | 2024-10-08 | Fig2 的 7 组分布与作者压缩器比较训练数据混合及测试字节，能支持有限跨模态迁移。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定混合训练人口、codec 口径和模型大小 |
| [给奖励与参考约束不同 token 掩码](https://arxiv.org/html/2410.05102v1) | 2024-10-08 | 模型分开 token 级奖励及 KL 掩码，Figs2–4 画不同稀疏度与质量/距离的边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：良性情感控制和偏好任务的阈值证据 |
| [对比训练通用多模态嵌入](https://arxiv.org/html/2410.05160v1) | 2024-10-08 | §§2.2–3.2/Figs2–3 把多任务输入编码成统一 embedding，使用对比损失及 GradCache 扩批。2 + 2 + 2 = 6 | 标准完成 | 仅报告：指令化嵌入评测仍依数据混合与抽样方式 |
| [RAG 的参数知识与外部引用路径](https://arxiv.org/html/2410.05162v1) | 2024-10-08 | 原方法的构造 query 和 intervention、T2/Figs1–2 对比 Atlas 中复制和参数知识的路径。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，来源读取与生成归因不是同一证据 |
| [AtSpeed 的推荐 top-k 推测验证](https://arxiv.org/html/2410.05165v1) | 2024-10-08 | §3.1–3.3/Fig2 分严格 Top-k 与放松采样下的 draft 训练和验证，§4/T1–2 区分 walltime、接受步数和推荐指标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限良性推荐的排名与采样证据 |
| [普通 VLA 的语言驱动模拟验收](https://arxiv.org/html/2410.05191v1) | 2024-10-08 | Figs1–2 及方法把仿真环境、自然任务措辞改写与批量评价分离。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，任务描述、物理状态和执行证据分开 |
| [由回答约束评估参考](https://arxiv.org/html/2410.05193v1) | 2024-10-08 | §3/Fig2 以待评答案修订 reference，§4/T1–2 比较有/无参考及关联。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定原 judge、新参考与 gold 的依赖 |
| [视频评价的非高斯特征差异](https://arxiv.org/html/2410.05203v1) | 2024-10-08 | 原 §§3–5/Figs2–4、T1 分别对照视频 embedding 分布、样本量对距离稳定性的影响及模糊扰动。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，对照评价分布、样本量与指标偏好 |
| [视觉语言适配的置信度加权硬负样本](https://arxiv.org/html/2410.05210v1) | 2024-10-08 | Fig3/T1 比较硬负目标的置信度加权、组合能力和已有识别性能。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定底模和图文组合任务的正反实验 |
| [程序模板合成可核的良性训练样本](https://arxiv.org/html/2410.05224v1) | 2024-10-08 | Figs1–2/T1 中模板把可读规则、随机输入及答案关系绑定，比较合成样本与原混合数据的有限结果。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，合成器、训练与独立评估必须独立记账 |
| [GSM-Symbolic 的模板与扰动对照](https://arxiv.org/html/2410.05229v1) | 2024-10-08 | §3.1/Fig1 区分人工符号模板与采样出来的数字／名字变化，§4/Figs2–6 再加条件或表面相关但不必要的句子，报告受试模型分布。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，诊断需要区分模板、重复抽样和真实任务迁移 |
| [GUI 里基于图像的指代定位](https://arxiv.org/html/2410.05243v1) | 2024-10-08 | 原 Table1 的合成与实屏数据和 Tables2–3 的原始指代、planner 指代分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只核普通 GUI 任务的观察与定位 |
| [按训练置信度选混合监督信号](https://arxiv.org/html/2410.05248v1) | 2024-10-08 | 原 §§3.2–3.3/Figs1–2 用参考模型的训练置信度按例分组，再以共同系数混合预测 logits 与标签，常规 NTP 损失仍用原样本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：混合后的训练身份与生成质量仍独立 |
| [扩散偏好训练的迭代参考选择](https://arxiv.org/html/2410.05255v1) | 2024-10-08 | §4/Figs1–2 比较选历史参考或新阶段策略，§5/T1 对比固定评价者的图像偏好。2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照范围只保固定数据和扩散步设置 |
| [差分 Transformer 的带符号读取](https://arxiv.org/html/2410.05258v1) | 2024-10-08 | §2.1/Eqs1–3/Fig2 两组不同的 Q/K 分别做 softmax，再加权相减、乘同一个 V，并做逐头归一化与固定缩放。3 + 3 + 2 = 8 | 深入完成 | 整合 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)，两组归一注意力的差分接口 |
| [逐段扩散的普通人体运动生成](https://arxiv.org/html/2410.05260v1) | 2024-10-08 | 论文按时间 chunk 逐段生成运动，用冻结去噪器产生可被条件策略消费的状态。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，运动提案和实际动作控制分离 |
| [压缩 OCR 视觉 token 和坐标字段](https://arxiv.org/html/2410.05261v1) | 2024-10-08 | §3/Figs2–4 物化更短视觉序列并将位置坐标序列化，用受控训练人口分别测双语 OCR 与定位。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，视觉序列压缩与 grounding 坐标契约分开 |
| [PrefixQuant 的前置异常 token](https://arxiv.org/html/2410.05265v1) | 2024-10-08 | §§4–5/Figs2–5、T1–3 区分 token 集中的激活异常和通道变换，先由校准选前置 token 并预建其 KV，再对正常 token 用静态量化。3 + 2 + 2 = 7 | 深入完成 | 仅报告：依具体模型、静态格式和 prefix 身份新增校准规则 |
| [限制视觉 projector 的少样本适配](https://arxiv.org/html/2410.05270v1) | 2024-10-08 | T1 与 Fig2 比较冻结上游、只调最后视觉投影，记录 11 个数据集、支持集和学习率/正则敏感性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 CLIP 尺寸、支持集和正则选择下的对照 |
| [MindFlayer 的异质随机 worker 容忍度](https://arxiv.org/html/2410.04285v1) | 2024-10-08 | 原榜 Cross #852。2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论时钟与简化试验，不外推跨域集群 |
| [Pensieve v3 的 TP 缓存分片与基线更新](https://arxiv.org/html/2312.05516v3) | 2024-10-08 | 公开 TP worker 的两层缓存分片，并更新既有 TensorRT-LLM 对手的版本和数据。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，完整地址历史与驻留容量区分 |
| [Head-wise sharing v2 的实际共享路径对照](https://arxiv.org/html/2402.11819v2) | 2024-10-08 | Head-wise sharing v2 的实际共享路径对照。重要修订，不重复评分 | 深入完成 | 仅报告：权重共享与 GQA/激活缓存需各自计量 |
| [eSSM v3 的块对角效率消融](https://arxiv.org/html/2402.15290v3) | 2024-10-08 | eSSM v3 的块对角效率消融。重要修订，不重复评分 | 深入完成 | 仅报告：定理与模型底层假设保留 |
| [VL-ICL Bench v2 的长上下文与示例扩容](https://arxiv.org/html/2403.13164v2) | 2024-10-08 | VL-ICL Bench v2 的长上下文与示例扩容。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，以支持集和输入长度分别测 multimodal ICL |
| [Many-shot ICL v2 的开放模型比较](https://arxiv.org/html/2405.09798v2) | 2024-10-08 | Many-shot ICL v2 的开放模型比较。重要修订，不重复评分 | 深入完成 | 仅报告：受限于版本与不同可用窗口 |
| [WISE v2 的固定条件消融](https://arxiv.org/html/2405.14768v2) | 2024-10-08 | WISE v2 的固定条件消融。重要修订，不重复评分 | 深入完成 | 仅报告：仅良性事实更新及 OOD 复核 |
| [SpinQuant v3 的端侧整模型吞吐](https://arxiv.org/pdf/2405.16406v3) | 2024-10-08 | SpinQuant v3 的端侧整模型吞吐。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，同预算对照量化变换和真实执行路径 |
| [冻结多模态主干 v2 的扩任务对照](https://arxiv.org/html/2405.16700v2) | 2024-10-08 | 冻结多模态主干 v2 的扩任务对照。重要修订，不重复评分 | 深入完成 | 仅报告：新增辅助任务用不同可见模态协议 |
| [Superposed Decoding v4 的收益与计算预算](https://arxiv.org/html/2405.18400v4) | 2024-10-08 | Superposed Decoding v4 的收益与计算预算。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，对同计算或同提案数的候选质量验收 |
| [MIPRO v2 的良性输入稳健对照](https://arxiv.org/html/2406.11695v2) | 2024-10-08 | 同一 Iris 输入与评分协议下，新增比较受控拼写变化的试验。重要修订，不重复评分 | 深入完成 | 仅报告：小型任务和目标函数依赖 |
| [Self-MoE v2 的构建费用与 seed 反证](https://arxiv.org/html/2406.12034v2) | 2024-10-08 | Self-MoE v2 的构建费用与 seed 反证。重要修订，不重复评分 | 深入完成 | 已有覆盖 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)，活跃参数与训练、调度成本应单列 |
| [BELIEF v2 的同事实提示比较](https://arxiv.org/html/2406.12277v2) | 2024-10-08 | BELIEF v2 的同事实提示比较。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，评估条件先绑定输入与示例来源 |
| [组件读出的随机初始化控制](https://arxiv.org/html/2406.13131v3) | 2024-10-08 | 组件读出的随机初始化控制。重要修订，不重复评分 | 深入完成 | 仅报告：读出和干预的局部模型样本 |
| [长文探针和生成落差的复测](https://arxiv.org/html/2406.14673v2) | 2024-10-08 | 长文探针和生成落差的复测。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，可线性读出与行为输出分测 |
| [MIGU 修订的参数选择依据](https://arxiv.org/html/2406.17245v2) | 2024-10-08 | MIGU 修订的参数选择依据。重要修订，不重复评分 | 深入完成 | 仅报告：预算、模型和普通持续学习实验 |
| [并行 Jacobi v2 的分规模与检索消融](https://arxiv.org/html/2406.17404v2) | 2024-10-08 | 并行 Jacobi v2 的分规模与检索消融。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，提案并行需分别验接受和核验开销 |
| [Spectra v3 的可比位宽和容量条件](https://arxiv.org/pdf/2407.12327v3) | 2024-10-08 | Spectra v3 的可比位宽和容量条件。重要修订，不重复评分 | 深入完成 | 仅报告：参数容量推算、模型族与执行速度平衡 |
| [持续预训练混合比例 v2 的误差与变更边界](https://arxiv.org/html/2407.17467v2) | 2024-10-08 | 持续预训练混合比例 v2 的误差与变更边界。重要修订，不重复评分 | 深入完成 | 仅报告：需另验新领域和训练阶段 |
| [新视角控制 v2 的错误位姿条件对照](https://arxiv.org/html/2408.06157v2) | 2024-10-08 | 新视角控制 v2 的错误位姿条件对照。重要修订，不重复评分 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，受控渲染的中间几何证据与生成先验分开 |
| [HySem v2 的输出 JSON 结构校验](https://arxiv.org/html/2408.09434v2) | 2024-10-08 | HySem v2 的输出 JSON 结构校验。重要修订，不重复评分 | 深入完成 | 仅报告：普通表格抽取结构与语义容量分开 |
| [预训练数据判别 v3 的校准系数敏感性](https://arxiv.org/html/2409.14781v3) | 2024-10-08 | 预训练数据判别 v3 的校准系数敏感性。重要修订，不重复评分 | 深入完成 | 仅报告：身份判断只限同语料、口径和模型 |
| [Quad v2 的影响估计和多样性消融](https://arxiv.org/html/2409.16986v2) | 2024-10-08 | Quad v2 的影响估计和多样性消融。重要修订，不重复评分 | 深入完成 | 仅报告：受具体代理模型与训练数据口径 |
| [PEAR v2 的固定 head 系数分布](https://arxiv.org/html/2409.19745v2) | 2024-10-08 | PEAR v2 的固定 head 系数分布。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，诊断改变路径与任务质量分开 |
| [LayerKV v2 的 P99 延迟与高负载反例](https://arxiv.org/html/2410.00428v2) | 2024-10-08 | LayerKV v2 的 P99 延迟与高负载反例。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md)，队列/传输/执行 TTFT 分账 |
| [OpenMathInstruct-2 v2 修正数据来源比较的表述](https://arxiv.org/pdf/2410.01560v2) | 2024-10-08 | OpenMathInstruct-2 v2 修正数据来源比较的表述。重要修订，不重复评分 | 深入完成 | 仅报告：训练数据口径纠错，不以同一结果重评分 |
| [SONICS v3：训练域内与整首合成歌曲跨域评估](https://arxiv.org/html/2408.14080v3) | 2024-10-08 | 新增同一检测器接受已见训练域和另一整首歌曲测试域的直接对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 各测试域与下载缺失的限制 |
| [FLORES v2：修订样本及版本分母](https://arxiv.org/html/2409.00626v2) | 2024-10-08 | 补齐 Hausa devtest 修订窗口，给定唯一句子及 edited subset 的分母。重要修订，不重复评分 | 深入完成 | 仅报告 · 数据集版本影响评估比较 |

## 4. 证据与知识整合

### [Anthropic Message Batches API 的批与单项契约](https://www.anthropic.com/news/message-batches-api)

官方 v0.36.0 三种批状态在固定 SDK 证明。发起取消后仍要等批状态 ended，每条可成功、出错、取消或过期。终态结果写入无序 JSONL，通过 custom_id 关联原请求。公告公测限指定模型，10,000 条、24 小时及价格折扣是商业约束，不能推出内部 admission、逐项延迟、重复提交幂等性或 GPU 内存回收。SDK release 10-08 15:48:24Z、PyPI 15:48:55Z 落同一北京时间自然日；12-17 GA 与其他平台另记。

### [FaithEval 的上下文证据分型](https://arxiv.org/html/2410.03727v1)

[同期原榜 New #31](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item31)。Fig3 将原题替换为无答案、冲突或反事实背景，§4/Figs4–6 分别比较固定模型在三种证据条件下的行为。样本生成和验证依作者规则，局部失败不证明已经识别模型使用了哪条证据。

### [配对偏好的生成式判别](https://arxiv.org/html/2410.03742v1)

[同期原榜 New #46](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item46)。§§3–4 的 Con-J 先生成对比理由再判二元偏好，T1–3 比较 scalar、生成和无理由变体，Fig4 改变训练偏差强度。理由质量与判决准确率分别核，更顺的理由不代替外部人评。

### [按样本顺序重采样并合并 SFT 参数](https://arxiv.org/html/2410.03743v1)

[同期原榜 New #47](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item47)。§2.2–2.3/T1 先比较参数选择与平均，再改变训练样本的排列；§3/T2–4、Fig3–4 对照单次 SFT 和不同重采样与融合配置。固定顺序造成的收益差需要计额外训练次数，不能把多次模型合并的质量增益只归给单一参数。

### [稀疏低精度模型的可合并适配](https://arxiv.org/html/2410.03750v1)

[同期原榜 New #51](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item51)。§§2.3–2.5 的稀疏保持和量化感知适配更新限制可合并域；§3/T1–5 对照合并前后准确率和 adapter rank，代价含配置搜索。权重支持、量化格点和后端实际可用性分账。

### [流式 ASR 的定长左上下文](https://arxiv.org/html/2410.03752v1)

[同期原榜 New #53](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item53)。论文把长音频流的短分段、对齐及左上下文单独控制。Tables II–V 分看不同 LLM 左窗口、CTC 强制对齐质量、已训练长度之外的拼接音频及同等待时间附近的 WER。有限公开语音和分块边界不能推出长会议或开放口音的同质量实时性。

### [先预测语义再迭代去噪](https://arxiv.org/html/2410.03755v1)

[同期原榜 New #55](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item55)。Fig1 将 D-JEPA 的无噪语义表示与后续预测去噪配合，Table1/Fig2 报 ImageNet256 对照、不同采样效率和净时延。固定生成配置中的 FID 和阶段耗时不能直接折成实际应用延迟。

### [跨层权重共享低秩基](https://arxiv.org/html/2410.03765v1)

[同期原榜 New #62](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item62)。§§3.1–3.3/Figs2–4 把若干层权重拼入共同 SVD，保同一基底与每层不同系数。§4/T1–4 比对各架构与压缩率，采用误差低的层组，不将更少独立参数当成更少 KV 或普遍净快。

### [人评不确定性会污染相关系数](https://arxiv.org/html/2410.03775v1)

[同期原榜 New #71](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item71)。原 NLI 与 SummEval/MT-Bench 的 Tables1–3、Figs1–2 分人-人和人-机、按一致性切分，并用随机判别器模拟边界。总体一致并不认证每种题项和 scorer 行为，保评者人口与原评测协议。

### [多模型候选词表的 top-k 并集](https://arxiv.org/html/2410.03777v1)

[同期原榜 New #73](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item73)。§§3–4/Figs2–3/T1–2 将模型选择和候选词并集合并分开。不同 tokenizer 的 token 对齐、每个模型一次计算和委托费用都要计，不能把混合 logits 当原任一模型生成分布。

### [语音文本模型的自造交叉指令](https://arxiv.org/html/2410.03798v1)

[同期原榜 New #89](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item89)。§§3.2–3.4/Figs2–4 将语音识别后理解任务与对指令的响应拆开，利用原文本 LLM 自造指令和答案再做语音扩展；训练与多语言任务结果依特定底模。层激活差异不能单独认证真实语音理解。

### [跨层激活聚合的推测草稿](https://arxiv.org/html/2410.03804v1)

[同期原榜 New #93](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item93)。§§3.1.1–3.1.2/Fig2 沿层聚合目标已确认前缀的 decoder-layer 激活，并在草稿端投影为 cross-attention 的 K/V。同一草稿周期复用条件，不能把目标现成的 KV cache 当输入。§4/T2–5 分开单设备、客户端网络和消融。候选由目标验收，接受长度、feature 搬运和实际墙钟不互换，网络结果限特定延迟轨迹。

### [图式模型路由的未见模型验证](https://arxiv.org/html/2410.03834v1)

[同期原榜 New #107](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item107)。§2.3/Fig5 将 task、query、LLM 与观测性能组织成图，§3 数据切分与 T2–3 固定模型和成本，§4 比较关系模型的选择。留出 LLM 的可推广性依已观测边和身份特征，不推 provider 隐藏变更。

### [SWE-bench Multimodal 的普通软件修复测量](https://arxiv.org/html/2410.03859v1)

[同期原榜 New #121](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item121)。较早 10-07 HF card 仅列数据规模及模式，实际公开下界未知。10-08 v1 §§2.2–3/T2–5 给 517 个 test 任务、JavaScript 与视觉工件的筛选，比较有图与无图以及失败类别。只采用面向正常仓库功能修复的作者评测，测试波动与评分器环境有成本，分数不证明生产修复授权或通用 Agent 能力。

### [推理解法轨迹与内部化规划](https://arxiv.org/html/2410.03864v1)

[同期原榜 New #126](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item126)。§§2.2–2.4/Fig2 用候选推理方式搜轨迹，然后在不同预算和题集比较外置与内部化选择，§3/T3–4 对照固定策略。轨迹能被解码不等观测模型真实思维或具备动作权限。

### [空间关系随观察姿态改变](https://arxiv.org/html/2410.03878v1)

[同期原榜 New #133](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item133)。Fig5 把位姿作为 scene graph 条件，T1 与人标核对区分布局和关系。可用数据中的相对坐标效果不等实机空间重建、遮挡记忆或动态安全。

### [家庭活动的反事实规划测量](https://arxiv.org/html/2410.03907v1)

[同期原榜 New #150](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item150)。§3/Figs2–4/T2 修改正常模拟情景的一项条件后重新标注计划，§4 对照人评和模型结果。规划的语言指标与传感器、末端操作成功和实机安全必须分别测。

### [SwiftKV 的深层 KV 提前生成](https://arxiv.org/html/2410.03960v1)

[同期原榜 New #177](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item177)。§§3.2–3.5/Fig1/Eq2，边界 hidden 经各后层的 KV 投影，只有提示末 token 继续经过完整深层处理以产生首个新 token。AcrossKV 才合并相邻层缓存。蒸馏冻结基底、调整后段 Q/K/V，部分跳算和物理页数分开。§4/T1–2、Figs3–4 对照 Llama3.1 8B/70B、单／4 H100 与请求到达、长度，质量和 TTFT/TPOT 各验，不能移作旧 checkpoint 的透明优化。 整合 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#phase-aware-layer-executionprefill-与-decode-不必共享同一计算图)，phase-aware layer execution。已完成正文修改和非作者写后核验。

### [学习粗粒度语音单位](https://arxiv.org/html/2410.04029v1)

[同期原榜 New #212](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item212)。§3/Fig2 用迭代蒸馏塑造伪音节分界及可控率，§§4–5/T1–4 分界识别、token 速率和下游语音重建。边界准确度、音频表达和实际批流延迟不可替代。

### [顺序事实编辑的层内权重更新](https://arxiv.org/html/2410.04045v1)

[同期原榜 New #218](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item218)。普通事实序列中 Fig2/T1 比较权重回卷、选择性更新与遗忘/蛮改，分别报 edit efficacy、泛化及 specificity。一个编辑通过不认证其他事实保持或普适位置。

### [自纠正训练区分初答与修复](https://arxiv.org/html/2410.04055v1)

[同期原榜 New #224](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item224)。T1 给模型没有训练时的自纠正基线，T2 与方法段比较学习后在视觉与语言条件下的结果。第一次答对和已错后修复是不同人口，不能只靠汇总判定。

### [跨层低秩张量适配](https://arxiv.org/html/2410.04060v1)

[同期原榜 New #226](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item226)。§§3.1–3.2/Fig1 把层和头等轴纳入张量分解，再在同参数数量比较独立 LoRA；§4.1–4.3/T1/Figs2–4 核良性语言任务部分。低秩限制和可训练数是名义参数预算，实际服务合并和效果另验。

### [ϵ-VAE 的生成式视觉解码](https://arxiv.org/html/2410.04081v1)

[同期原榜 New #239](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item239)。§3/Fig1 将常规 decoder 换为 latent 条件的迭代 denoising。§4/T1–3 区分重建、以同量级 DiT 使用这些 latent 生成、感知损失及 AdaGN 等消融。指标及重建质量以各设置为限，额外解码步和计算预算必须一起计。

### [模型续训的学习率路径切换](https://arxiv.org/html/2410.04103v1)

[同期原榜 New #249](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item249)。§§2–3/Figs4–5 比较以前一公共训练路径续接，再调整后段学习率的版本更新；§4/T2–5 查过数据混合、额外训练预算、LLaMA/Qwen 1.2B。学得更好不直接证明权重日常更新都省预算。

### [不可回答的视觉问题对照](https://arxiv.org/html/2410.04107v1)

[同期原榜 New #250](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item250)。§3/Figs2–4 建成可答/不可答配对集，§4/T2 分领域比较拒答和正常作答。不可答判据和模板分布有限，不能把一个 aggregate 变成一般可靠性。

### [蒸馏的动态 teacher 与双向参数映射](https://arxiv.org/html/2410.04140v1)

[同期原榜 New #262](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item262)。§§3.1–3.3/Figs2–3 用逆重参数化从较小网构造动态 teacher，按通道、分支共享；§4 与静态 teach/从零训练对比。等价初始化不保证量化、换架构或优化路径相同。

### [概率推断视角的偏好约束](https://arxiv.org/html/2410.04166v1)

[同期原榜 New #275](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item275)。比较按偏好事件构造训练目标而非只做单一 pair 似然，Figs1–2 先用函数控制台架，再看普通仿真任务。既不把有限连续动作拟合外推，也不从目标式证明真实奖励的唯一性。

### [扩散时间区间的单师多生](https://arxiv.org/html/2410.04191v1)

[同期原榜 New #287](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item287)。§3 将一个较大去噪 teacher 分解为多个各管噪声时间段的 student，再保一定共享训练；§4/T1–4、Figs7–8 分开 FID、学生数量与内存。每步小网与减少步数可叠加但不是同一机制，切换和多学生常驻成本依执行路径。

### [组合偏好目标的组件检验](https://arxiv.org/html/2410.04203v1)

[同期原榜 New #296](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item296)。T1–2 将常见目标变化写成不同组件并分别消融。数学上可组合的参数项并不等于训练效果统计独立，仍要控模型、训练轮次和标注人口。

### [长文注意力的相关合并与选择](https://arxiv.org/html/2410.04211v1)

[同期原榜 New #301](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item301)。§4.1/Fig2 先组织合并查询，再按相关性选可见键值；§4.2–4.4 的 LongLoRA 和位置扩展是独立改动；§5/T1–3 的时间、显存、PPL 与分类分别对比。固定预算和位置配置变动须共同核，不能把全部收益归到一个 attention 组件。

### [不经多步蒸馏的一步图像超分](https://arxiv.org/html/2410.04224v1)

[同期原榜 New #308](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item308)。Fig4/T1 与损失定义给一致细节和高频指标对照，比较直接训练一步与其它扩散超分。无参考度量及视觉纹理不是原细节恢复证明，时间依硬件和尺寸。

### [知识冲突的引用与采信分测](https://arxiv.org/html/2410.04241v1)

[同期原榜 New #317](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item317)。T1–2 给模型条件、反事实来源和定点回答示例，区分引用标记与模型是否改变选择。作者合成冲突的真实可检测性仍需核，引用不认证检索事实。

### [Transformer 替代算子的条件复杂度界](https://arxiv.org/html/2410.04271v1)

[同期原榜 New #337](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item337)。§§2–4/Theorems1.1–1.4 用文档相似度的有限定义比较表示长度与注意力表达能力；最坏计算界依 SETH/OVC、维度与误差域。不能据此断言近似、固定局部或特定训练分布必需二次 attention，也没有测真实 kernel。

### [用梯度掩码分出表示训练路径](https://arxiv.org/html/2410.04332v1)

[同期原榜 New #368](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item368)。§4.1/Fig3 和附录 Table2 在普通数字 autoencoder 中按监督信号对表示子集做反向路由；另用受限 decoder 检查泄漏。控制可更新的参数不独立证明某表示存有完整语义，生成模型外推和其他应用不用于采用。

### [替换 tokenizer 时恢复输入输出映射](https://arxiv.org/html/2410.04335v1)

[同期原榜 New #370](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item370)。§§3.1–3.3 扩展词表并初始化替换层；§4/T2、Figs2–3 分报训练损失、能力及中英文长度下的解码。较少 token 与单位 token 解码度量不同，改词表会改变同名 token 的识别与参数身份。

### [长文 RAG 的文档与示例预算](https://arxiv.org/html/2410.04343v1)

[同期原榜 New #373](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item373)。§§3.2–3.3/Fig3 分文档、演示样例及多轮子查询，§§4–5/T1/Figs4–6 在作者 LLM/检索器下比较相同有效上下文与经验拟合。额外调用和 LLM 长文能力是混合因素，曲线不是普遍扩尺度律。

### [用 ordinal 排名训练偏好](https://arxiv.org/html/2410.04346v1)

[同期原榜 New #376](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item376)。§§3–4.1/Tables1–3 分离数据、比较方法与受测排序／生成效果，要求同一 prompt 有多个标序回答。截断名次、漏标签、标序方法和尺度变化影响结果，不能从 NDCG 单值推出整模型质量。

### [DPO 的 token 重要性估计](https://arxiv.org/html/2410.04350v1)

[同期原榜 New #379](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item379)。§5 区分目标推导，§§6.1–6.2/Fig2 由两个模型估计相对权重，§7.4/Fig3 给普通摘要对照；权重随数据、教师和标注漂移，不等真实反事实 credit 或一般逆倾向统计。

### [外部视频模型引导去噪轨迹](https://arxiv.org/html/2410.04364v1)

[同期原榜 New #385](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item385)。§§3.1–3.3/Fig2、§4/T1–2 和 T3 的强度、步数对照核早期去噪沿外部或同一模型的预测插值。额外采样和调用换时序改善，视觉一致性、提示匹配与时间各计。

### [FPGA 内存阵列 GEMV 叠层](https://arxiv.org/html/2410.04367v1)

[同期原榜 New #387](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item387)。§§III–V/Figs2–6/Tables III–V 对照 tile 控制、placement 与 BRAM 代价，区分后布局频率、算子吞吐和整模型。比较同精度和阵列规模前不能把 GEMV 单项指标读成 LLM 服务实测。

### [随机 Transformer 的输入输出适配再测](https://arxiv.org/html/2410.04368v1)

[同期原榜 New #388](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item388)。Fig1/T1 对同任务比较只训输入输出、训练全模型及 LSTM，包括错配设置。局部算法可学不等自然语言或预训练不重要，训练外长度也需独立测试。

### [SparseVLM 的文字条件视觉剪裁](https://arxiv.org/html/2410.04417v1)

[同期原榜 New #407](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item407)。§§3.2–3.4/Figs2–3 选与视觉更相关的文字 raters，再据注意力对视觉 token 作剪裁和回收聚合。§4/T1、§5 解析 token 数、FLOPs 与视图/任务退步。文中条件选择依当前 prompt，回收表示不等逐个保留原视觉证据。

### [长上下文逻辑检索难点拆测](https://arxiv.org/html/2410.04422v1)

[同期原榜 New #411](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item411)。§§3–4/Tables1–4/Figs1–3 将直接、多匹配和逻辑条件检索分开。探针能读显式属性与完整答案检索是不同指标，样例的逻辑深度和长度组合不能证明一般规划因果。

### [图像描述的早退门与蒸馏](https://arxiv.org/html/2410.04433v1)

[同期原榜 New #416](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item416)。§3.3 与 §4 的推理机制按门限在不同深度提前退出；§5/Figs4–5/T1–4 将缩时和质量、样本扰动及阈值分开。蒸馏损失不保证错误描述可由浅层自识别。

### [上下文学习的表示与判别切口](https://arxiv.org/html/2410.04468v1)

[同期原榜 New #435](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item435)。Fig2–3 对比基于独立 encoder 的对齐、质心分类与中间层读数。可读标签与推动最终预测的机制分开，模板和模型变化不必保同样回路。

### [ErrorRadar 的数学修复与定位分测](https://arxiv.org/html/2410.04509v1)

[同期原榜 New #454](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item454)。原 Fig3/T2 保人工标注与普通学生解题过程，分别测是否发现错误及定位。基准正确与能生成正确证明是不同目标，不能泛化到全部多模态推理。

### [可逆 adapter 合并多个输入](https://arxiv.org/html/2410.04519v1)

[同期原榜 New #459](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item459)。§3.1–3.3/Fig2 用训练的合并与反向拆分 adapter 在共享主干输入中编码多样本，再按请求位置恢复预测。§§4–5/T1+ 的质量/吞吐依任务和混合度；adapter 数学可逆不认证经过非线性共享主干后每条结果等于独立前向。

### [端侧工具名随机化与函数选择](https://arxiv.org/html/2410.04587v1)

[同期原榜 New #493](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item493)。§§3–4/Figs1–3 用函数名/参数名掩码及不相干示例减少训练依赖；§5/T2–3 对照固定 schema 的正常函数任务。基准选择正确不能证明发起调用时有外部授权。

### [REFUEL 的对话后续回报估计](https://arxiv.org/html/2410.04612v1)

[同期原榜 New #503](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item503)。§3.1–3.2 用相对未来回报回归并连接逐轮优化；§4/T1–2 对比把模型当用户的交互案例与预采样的问题，分开长对话和单轮。模型用户评分和生成预算须固定，不将该结果写成人类真实偏好。

### [生成式普通机器人策略的在线失败监测](https://arxiv.org/html/2410.04640v1)

[同期原榜 New #517](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item517)。§4/Figs2–6/Tables1–2 以可重叠动作 chunk 的时间一致性和 VLM 判断任务进度组成两个检测，台架和受控实机分别看。分数可作告警，不能由离线监测自动批准动作或真机安全。

### [多模态模型的主动观察对照](https://arxiv.org/html/2410.04659v1)

[同期原榜 New #525](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item525)。§3 数据约束与 §4.2/Fig4 明确通过局部视觉操作获得额外观测，测输入预算变化下的任务效果。特定静态图基准不等拥有探索能力、真实传感器或外部动作授权。

### [用规则分歧选训练样本](https://arxiv.org/html/2410.04715v1)

[同期原榜 New #552](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item552)。§3/Fig1 先生成质量规则，再用相关性与 DPP 选规则、建立打分计划，§§4–5/Figs2–3、Tables1–2 比较同源评分与有限下游任务；测与直接打分的拟合及下游效果。偏好不代表客观数据质量，相似结果也不说明所有规则适合迁移。

### [固定样本预算下的指令多样性](https://arxiv.org/html/2410.04717v1)

[同期原榜 New #554](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item554)。§§3.1–3.2/Figs2–3 在给定合成样本总数下解耦指令数量、每族样本和长尾分布。效果系于生成模板、数据预算与模型范围，不外推任意真实用户人口。

### [生成中间状态的扩散校正](https://arxiv.org/html/2410.04721v1)

[同期原榜 New #556](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item556)。作者在自回归多模态生成循环插入扩散修正，Figs4–5/T1 以局部条件约束和图像序列量表比较。附加去噪是另一执行和质量环节，不能把模型编辑当成物理纠错。

### [时空预测的分解顺序](https://arxiv.org/html/2410.04733v1)

[同期原榜 New #563](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item563)。§3.3/Fig4 区分 Full、分解及交错空间/时间轴，§4/Tables2–5 比较不同训练与数据条件。普通视频预测中参数/空间结构不同，误差不能替代在线世界模型一致性或可执行动作支持。

### [多模态 token 级评分位置](https://arxiv.org/html/2410.04734v1)

[同期原榜 New #564](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item564)。Fig2/T1 将输入图文和回答整体送入判别器，但让各 token 产出局部错误分数，对比 response-level head。定位更细仍受训练标注和句子边界，不能因此保证事实正确。

### [TableRAG 的 schema 与 cell 两次索引](https://arxiv.org/html/2410.04739v1)

[同期原榜 New #566](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item566)。原方法 Fig2 将字段名称与格内值分开编码检索，再取原表的数据供回答。T1、Fig3 和实验把 token 开销、唯一值比例和任务结果分列；百万 token 是表尺度，不是生成器能逐项读取和推理的证明。

### [冲突事实训练中的形式性偏好](https://arxiv.org/html/2410.04784v1)

[同期原榜 New #588](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item588)。T2–3 窄看 Llama2-7B 微调改变冲突样本表述及 style 的配对，量的是给定数据的选择率。语言更正式不是更多独立事实证据。

### [长文图检索的停止预算](https://arxiv.org/html/2410.04790v1)

[同期原榜 New #591](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item591)。T1/Fig4 按层级加权图组织段落，候选随问答进度增加，比较停止耐心的回答结果和 TFLOPs。图结构和问答 proxy 一旦迁移需重测，不凭少查几个节点保证事实已覆盖。

### [把注意力分数作为特征图做局部处理](https://arxiv.org/html/2410.04798v1)

[同期原榜 New #595](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item595)。[较早的 DAPE](https://arxiv.org/html/2405.14722v3#S3.SS2) 已对分数做点级 MLP。新稿 §3.3/Fig1 把归一前的分数作为特征图，将 1×1 扩为沿 key 轴 1×k，约束下三角有效位置。§§4.1–4.2/Figs2–3 比训练长度、总 token 和测试外推；§4.5 的未屏蔽反例属不同信息条件，不计作因果模型增益。该质量差不能说明 dense 成本消失。

### [语言模型结构的低成本代理排序](https://arxiv.org/html/2410.04808v1)

[同期原榜 New #601](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item601)。Fig1/T1 组成结构搜索代理的近似算子，与手工统计、耗时和排序相关性比较。zero-cost 之名不代表无梯度、无校准或真训练费用，排行只用于提出候选。

### [扩散个性化的持续低秩适配](https://arxiv.org/html/2410.04891v1)

[同期原榜 New #642](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item642)。§3 的旧知识保留与新适配更新配合，T1–2、Fig2 分对象与风格在不同序列的遗忘与新样本质量。它仍需要身份与提示分布，不能把视觉相似分数当最终一致性。

### [预测下一状态学到的物体关系](https://arxiv.org/html/2410.04940v1)

[同期原榜 New #660](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item660)。作者比较基于 next-state 的对比动态和自编码学习，Figs2–4 在受控模拟数据测对象读出与状态预测。探针可读不等潜在组件天然是独立物体或真实物理量。

### [HCache 的逐层混合恢复与双阶段存盘](https://arxiv.org/html/2410.05004v1)

[同期原榜 New #688](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item688)。§§3.1–4.2/Figs5–8 由保存的 hidden 在 GPU 做同模型 KV 投影；按整层选择与 token 重算或 KV offload 混合，先聚合 GPU 写出，再由主机按层组织连续块。§5/6/T2–3、Figs9–15 的 MII 0.2.0 原型、SSD 和设备实测要看质量、IO 饱和和 TBT。MHA 的 hidden/双 KV 宽度关系不能套 GQA/MQA，生产跨节点与重启恢复另验。 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点)，部分状态重建与传输费用。已完成正文修改和非作者写后核验。

### [DEPT 的 embedding 与共享主干分工](https://arxiv.org/html/2410.05021v1)

[同期原榜 New #697](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item697)。§2 的 universal、specialized 与 adaptive 词嵌入变体将部分域/语言词表映射和共享主干划开。§3/T1–4 比较随机或已有初始化与不同训练人口；§4/Fig4 的适配另有前提，不能把跨数据分布收益当免费增加可共享参数。

### [选择训练任务以适配普通机器人](https://arxiv.org/html/2410.05026v1)

[同期原榜 New #698](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item698)。Fig2–4 分 GP 协方差选择和神经策略按任务成效校验，再看普通机械臂模拟状态和 RGB。后验方差或样本效率不能作为实机安全确认。

### [借重参数化选择初始化尺度](https://arxiv.org/html/2410.05052v1)

[同期原榜 New #710](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item710)。论文 Tables1–3 分激活 gate 前后的尺度、参数设定和训练配置，用初始化变换测 loss spikes。随网络宽度、优化器和训练种子变化，保有限证据不宣称所有异常只由初始化造成。

### [TidalDecode 的跨层位置索引与周期修正](https://arxiv.org/html/2410.05076v1)

[同期原榜 New #718](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item718)。§3.1/Figs2–3/Alg1 保留每层完整地址可索引的 KV，在选定层更新 Top-k 索引，其余层读自己的 KV 子集；这是少读而非释放历史。§3.2/Fig4 提出定期对受影响历史重跑 Prefill 修正，但 §4 评测明确未开该分支。跨层重叠、层位置选择和真实 kernel 预算限于受测 Llama 等设置。

### [按字节比较跨模态通用压缩](https://arxiv.org/html/2410.05078v1)

[同期原榜 New #720](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item720)。Fig2 的 7 组分布与作者压缩器比较训练数据混合及测试字节，能支持有限跨模态迁移。模型参数、解码状态及实际流延迟不能因压缩率更低而忽略。

### [给奖励与参考约束不同 token 掩码](https://arxiv.org/html/2410.05102v1)

[同期原榜 New #734](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item734)。模型分开 token 级奖励及 KL 掩码，Figs2–4 画不同稀疏度与质量/距离的边界。两组位置可重叠，偏好改善不认证学到了一般的因果责任分配。

### [对比训练通用多模态嵌入](https://arxiv.org/html/2410.05160v1)

[同期原榜 New #759](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item759)。§§2.2–3.2/Figs2–3 把多任务输入编码成统一 embedding，使用对比损失及 GradCache 扩批；§4/T2–3 按分布与任务比较 LoRA/全量。样本内外任务分开，不能凭平均 retrieval 指标保证未测模态。

### [RAG 的参数知识与外部引用路径](https://arxiv.org/html/2410.05162v1)

[同期原榜 New #761](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item761)。原方法的构造 query 和 intervention、T2/Figs1–2 对比 Atlas 中复制和参数知识的路径。文句和模型固定，内部归因无法保证每条答案来源或检索整体可信度。

### [AtSpeed 的推荐 top-k 推测验证](https://arxiv.org/html/2410.05165v1)

[同期原榜 New #764](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item764)。§3.1–3.3/Fig2 分严格 Top-k 与放松采样下的 draft 训练和验证，§4/T1–2 区分 walltime、接受步数和推荐指标。Top-k 候选去重、已验证范围与放松路径均不能给通用采样等价。

### [普通 VLA 的语言驱动模拟验收](https://arxiv.org/html/2410.05191v1)

[同期原榜 New #775](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item775)。Figs1–2 及方法把仿真环境、自然任务措辞改写与批量评价分离。测试覆盖只给具名模拟器和动作分布，不能授权真机或证明真实环境不变。

### [由回答约束评估参考](https://arxiv.org/html/2410.05193v1)

[同期原榜 New #777](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item777)。§3/Fig2 以待评答案修订 reference，§4/T1–2 比较有/无参考及关联。更高人评相关也可能随评价人口和参考模型同源变动，须与独立规则比较。

### [视频评价的非高斯特征差异](https://arxiv.org/html/2410.05203v1)

[同期原榜 New #778](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item778)。原 §§3–5/Figs2–4、T1 分别对照视频 embedding 分布、样本量对距离稳定性的影响及模糊扰动。分布度量适合所选 encoder 和采样，不替代视觉时序和人评。

### [视觉语言适配的置信度加权硬负样本](https://arxiv.org/html/2410.05210v1)

[同期原榜 New #780](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item780)。Fig3/T1 比较硬负目标的置信度加权、组合能力和已有识别性能。置信度同源，减少误标惩罚不等看见开放世界的反事实能力。

### [程序模板合成可核的良性训练样本](https://arxiv.org/html/2410.05224v1)

[同期原榜 New #784](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item784)。Figs1–2/T1 中模板把可读规则、随机输入及答案关系绑定，比较合成样本与原混合数据的有限结果。模板会限制覆盖，训练成功也不证明未知规则可生成正确。

### [GSM-Symbolic 的模板与扰动对照](https://arxiv.org/html/2410.05229v1)

[同期原榜 New #787](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item787)。§3.1/Fig1 区分人工符号模板与采样出来的数字／名字变化，§4/Figs2–6 再加条件或表面相关但不必要的句子，报告受试模型分布。题模和评测快照变化使评分不可直接从 GSM8K 汇总迁移；没有证明单项模型内部推理机制。

### [GUI 里基于图像的指代定位](https://arxiv.org/html/2410.05243v1)

[同期原榜 New #794](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item794)。原 Table1 的合成与实屏数据和 Tables2–3 的原始指代、planner 指代分开。像素命中不证明任务完成、动作安全或跨应用状态稳定，未采用开放自动执行。

### [按训练置信度选混合监督信号](https://arxiv.org/html/2410.05248v1)

[同期原榜 New #796](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item796)。原 §§3.2–3.3/Figs1–2 用参考模型的训练置信度按例分组，再以共同系数混合预测 logits 与标签，常规 NTP 损失仍用原样本；§4/T1 比较指令应答。模型自己的训练置信度不是独立数据真值或对所有任务的普适准则。

### [扩散偏好训练的迭代参考选择](https://arxiv.org/html/2410.05255v1)

[同期原榜 New #802](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item802)。§4/Figs1–2 比较选历史参考或新阶段策略，§5/T1 对比固定评价者的图像偏好。更广候选支持需要重新采样与算费，KL 约束不自动保证风格覆盖。

### [差分 Transformer 的带符号读取](https://arxiv.org/html/2410.05258v1)

[同期原榜 New #804](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item804)。§2.1/Eqs1–3/Fig2 两组不同的 Q/K 分别做 softmax，再加权相减、乘同一个 V，并做逐头归一化与固定缩放。§3.8/T6 的归一/头数消融与 App A/T7 的 3B、13B H100 吞吐分别看。权重可带负，行和为 1−λ；不能将负权解释成自然语义噪声或直接复用普通 checkpoint。 整合 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)，两组归一注意力的差分接口。已完成正文修改和非作者写后核验。

### [逐段扩散的普通人体运动生成](https://arxiv.org/html/2410.05260v1)

[同期原榜 New #806](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item806)。论文按时间 chunk 逐段生成运动，用冻结去噪器产生可被条件策略消费的状态。Figs1–2/T1–2 分表示误差、文本贴合和作者时延，限数字动作和正常操控。

### [压缩 OCR 视觉 token 和坐标字段](https://arxiv.org/html/2410.05261v1)

[同期原榜 New #807](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item807)。§3/Figs2–4 物化更短视觉序列并将位置坐标序列化，用受控训练人口分别测双语 OCR 与定位。标称 token 减少不认证长小字、任意输入分辨率或服务延迟。

### [PrefixQuant 的前置异常 token](https://arxiv.org/html/2410.05265v1)

[同期原榜 New #809](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item809)。§§4–5/Figs2–5、T1–3 区分 token 集中的激活异常和通道变换，先由校准选前置 token 并预建其 KV，再对正常 token 用静态量化。§6 独立计代码路径和推理长度。不同模型所选 prefix 和动态基线有别，不能套到任意输入或保证全图吞吐。

### [限制视觉 projector 的少样本适配](https://arxiv.org/html/2410.05270v1)

[同期原榜 New #813](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item813)。T1 与 Fig2 比较冻结上游、只调最后视觉投影，记录 11 个数据集、支持集和学习率/正则敏感性。局部分类平均不能代替开放生成或真实搜索吞吐。

### [MindFlayer 的异质随机 worker 容忍度](https://arxiv.org/html/2410.04285v1)

[同期原榜 Cross #852](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item852)。原榜 Cross #852。作者 v1 提交 10-05 21:11:32Z，最早例行公告 10-08 00:00Z，`arxiv.content` findable 注册为 10-08 03:39:08Z，均约束公告为 BJT 10-08。§§2–4/Figs1–2 的不同完成时钟与截断选择给出有界梯度估计条件；§6/Figs3–5 分论文的二次问题及 MNIST 台架。近最优迭代不认证真实通信、恢复或 GPU 运行费。

### [Pensieve v3 的 TP 缓存分片与基线更新](https://arxiv.org/html/2312.05516v3)

[同期原榜 Replacement #980](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item980)。对读 [前一精确版本](https://arxiv.org/html/2312.05516v2)。v2 已有 GPU-only 消融、非连续 multi-token kernel、四卡与 TensorRT-LLM v0.9 对照。v3 §4.4.2 具名说明每个 TP worker 持 GPU 与 CPU 分片，§6.2–6.3/Figs10–11 换 TensorRT-LLM v0.12 基线并重报长队列下的吞吐和延迟。缓存恢复、GQA 分组、GPU 预算与改基线各自影响比较，不能向新缓存版本外推。

### [Head-wise sharing v2 的实际共享路径对照](https://arxiv.org/html/2402.11819v2)

[同期原榜 Replacement #1032](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1032)。对读 [前一精确版本](https://arxiv.org/html/2402.11819v1)。v1 已有 DirectShare/PostShare。v2 App. F.3–F.6、G.1–G.2 补按不同匹配函数、选权、延迟以及与 GQA 的比较。复用的是训练权重，不自动表示共享了 KV 状态；局部配置、微调及加载路径共同影响收益。

### [eSSM v3 的块对角效率消融](https://arxiv.org/html/2402.15290v3)

[同期原榜 Replacement #1036](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1036)。对读 [前一精确版本](https://arxiv.org/html/2402.15290v2)。v2 已有 block-diagonal SSM 与 LRA 等任务。v3 §5.8.2/Table4 对 block/head 数分离效率，图8 单列 SSM 极点实部的设置观察。它支持实验维数和实现下的权衡，不能把初始化或单尺度实测外推到 LLM 的精确扫描能力。

### [VL-ICL Bench v2 的长上下文与示例扩容](https://arxiv.org/html/2403.13164v2)

[同期原榜 Replacement #1068](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1068)。对读 [前一精确版本](https://arxiv.org/html/2403.13164v1)。v1 已有任务族和主结论，v2 App. D.4.5–6 新增 LLaVA-OneVision 不同尺寸及上下文扩展对照，少量/长期训练历史不完全同约束。只看同协议的 shot 与 visual support sensitivity，不能把长窗口等同默写新技能。

### [Many-shot ICL v2 的开放模型比较](https://arxiv.org/html/2405.09798v2)

[同期原榜 Replacement #1124](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1124)。对读 [前一精确版本](https://arxiv.org/html/2405.09798v1)。v1 已有 Gemini/GPT‑4O、多示例及 batch query 分析。v2 §§3–4/Fig3 新增 Llama3.2/InternLM-XComposer2.5 与 Gemini 的非医学受控视觉任务对照。训练环境与上下文支持不同，两种开放模型未同样获益，不能概括开放权重或厂商能力。

### [WISE v2 的固定条件消融](https://arxiv.org/html/2405.14768v2)

[同期原榜 Replacement #1133](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1133)。对读 [前一精确版本](https://arxiv.org/html/2405.14768v1)。v1 已有双轨记忆、合并策略和 Figure6 的延迟曲线，v2 App. B.6/Fig12 新增随机前置 token 对照。生成目标、触发与保留能力分别核，对指定数据与模型给边界，不将前置标签视作普遍检索优化或权限控制。

### [SpinQuant v3 的端侧整模型吞吐](https://arxiv.org/pdf/2405.16406v3)

[同期原榜 Replacement #1142](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1142)。对读 [前一精确版本](https://arxiv.org/pdf/2405.16406v2)。exact v2 已有训练正交矩阵与基准精度。v3 PDF §4.5/Table6 新增 M1 Pro CPU、Llama 3 8B、W4A8 的整模型 ms/token，并把运行的 Hadamard 分支和不同 kernels 分开。限指定 CPU/指令集与实现，不能以代数等价或一台设备外推 GPU。

### [冻结多模态主干 v2 的扩任务对照](https://arxiv.org/html/2405.16700v2)

[同期原榜 Replacement #1146](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1146)。对读 [前一精确版本](https://arxiv.org/html/2405.16700v1)。v1 已含稀疏共享子网与固定底模多模态迁移。v2 新增 SEED、TextVQA、POPE 设置与相应测试，区分模态映射、可训练参数和任务；扩任务不证明所有视觉能力来自同一子网。

### [Superposed Decoding v4 的收益与计算预算](https://arxiv.org/html/2405.18400v4)

[同期原榜 Replacement #1152](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1152)。对读 [前一精确版本](https://arxiv.org/html/2405.18400v3)。v3 已有叠加草稿表示与基于独立前向的复核。v4 §4.5 及 App. G 对混合 Nucleus 与叠加在固定费用对照的覆盖增加，新增层间线性观察有限。覆盖/困惑度不能替代精确目标采样、候选排序和端到端资源。

### [MIPRO v2 的良性输入稳健对照](https://arxiv.org/html/2406.11695v2)

[同期原榜 Replacement #1195](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1195)。对读 [前一精确版本](https://arxiv.org/html/2406.11695v1)。v1 已有多阶段指令/示例联合候选、Bayesian 路径与通用推理。v2 App. E.6/Fig12 与 Table9 补有意拼写变化的普通 Iris 分类，在评测协议不变时检查目标优化敏感性。只取这一良性新增对照，不扩大到其他领域。

### [Self-MoE v2 的构建费用与 seed 反证](https://arxiv.org/html/2406.12034v2)

[同期原榜 Replacement #1200](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1200)。对读 [前一精确版本](https://arxiv.org/html/2406.12034v1)。v1 已有基础路由和专家、迁移与遗忘对照。v2 §4.8 给构建费用并由附录 T8 报仅 seed 数据的有限反证。T7 是异文章对照不作因果，比较固定总预算、专家数和调度前不能推出模型优势。

### [BELIEF v2 的同事实提示比较](https://arxiv.org/html/2406.12277v2)

[同期原榜 Replacement #1207](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1207)。对读 [前一精确版本](https://arxiv.org/html/2406.12277v1)。v1 已有多模板/事实和内部知识读出，v2 §6.1/T6–7 区分事先训练、指令模型和 zero-shot/带 demo 人口。换题型词面和输出空间会改变对错，不把改写实验的准确率认作事实是否存储。

### [组件读出的随机初始化控制](https://arxiv.org/html/2406.13131v3)

[同期原榜 Replacement #1209](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1209)。对读 [前一精确版本](https://arxiv.org/html/2406.13131v2)。v2 有 good component 读出，v3 §3.3/App. A.5/T7、A.7 新增随机初始化对照和 prune tests。组件可单独预测、全层重权和历史任务匹配不是同一个事件，不能据此随手删头或保证因果机制。

### [长文探针和生成落差的复测](https://arxiv.org/html/2406.14673v2)

[同期原榜 Replacement #1214](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1214)。对读 [前一精确版本](https://arxiv.org/html/2406.14673v1)。v1 已有 KV 检索和 MDQA 探针。v2 App. C–D/Figs5–10 复测 Gemma 并引入 PCA/UMAP 几何与逐层正确首 token logits；别把投影空间分离或多个任务的人口混成内部访问保证。

### [MIGU 修订的参数选择依据](https://arxiv.org/html/2406.17245v2)

[同期原榜 Replacement #1225](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1225)。对读 [前一精确版本](https://arxiv.org/html/2406.17245v1)。v1 已有固定掩码阈值、主要曲线与 walltime 表；v2 Table11 新列 gradient/weight 与 activation×gradient 选择比较，Fig13 展开旧 Fig4 的阈值条件。方法、相同阈值和总体执行费用需要分别对照。

### [并行 Jacobi v2 的分规模与检索消融](https://arxiv.org/html/2406.17404v2)

[同期原榜 Replacement #1228](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1228)。对读 [前一精确版本](https://arxiv.org/html/2406.17404v1)。v1 已有含噪训练和 TR-Jacobi 推测流程。v2 Fig5–6/T5 新增有无检索及不同 StarCoder2 规模的良性代码加速对照；准确率/实测需要输出长度、模型、GPU 和软件版本绑定，不推自动修复权限。

### [Spectra v3 的可比位宽和容量条件](https://arxiv.org/pdf/2407.12327v3)

[同期原榜 Replacement #1272](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1272)。对读 [前一精确版本](https://arxiv.org/pdf/2407.12327v2)。v2 已有 trace、FP16 和三值模型规模比较。v3 PDF §2.2/Figs3–4 增离散 Shannon entropy 与高斯拟合差分熵，另把硬件容量/带宽的理论推算显式分开。表示熵不是实际存储格式，带宽受限推算未认证服务墙钟。

### [持续预训练混合比例 v2 的误差与变更边界](https://arxiv.org/html/2407.17467v2)

[同期原榜 Replacement #1289](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1289)。对读 [前一精确版本](https://arxiv.org/html/2407.17467v1)。v1 已有两个语料领域与经验 CMR。v2 Figs6–7/App. C/T3–5 新增拟合与外推误差、固定模型下的训练 token 远外推及阈值问答。固定学习率、质量代理、模型大小和原领域，不当普遍 scaling law。

### [新视角控制 v2 的错误位姿条件对照](https://arxiv.org/html/2408.06157v2)

[同期原榜 Replacement #1309](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1309)。对读 [前一精确版本](https://arxiv.org/html/2408.06157v1)。v1 已有单图加几何粗图引导。v2 §§3.1–3.2/Figs3–4 分开无 guidance 的 3D 压力和错误视角条件影响。作者定性协议支持加入错条件会偏离，不能推通用相机注册或新视角真值。

### [HySem v2 的输出 JSON 结构校验](https://arxiv.org/html/2408.09434v2)

[同期原榜 Replacement #1317](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1317)。对读 [前一精确版本](https://arxiv.org/html/2408.09434v1)。v1 已有上下文裁剪、表格规整及 token 统计。v2 §2.3/App. A.5 明确单独 syntax-corrector，T1–4 分表格有效性、输出排版错误和识别。修好 JSON 外形不能证明 cell identities 或数据事实，例子只取通用数据形状。

### [预训练数据判别 v3 的校准系数敏感性](https://arxiv.org/html/2409.14781v3)

[同期原榜 Replacement #1367](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1367)。对读 [前一精确版本](https://arxiv.org/html/2409.14781v2)。v2 已含参考语料；v3 §5.2 新 T5 改校准参数，旧 T4 仍是 reference 变更。AUC 在作者构造的语料分布为风险估计，不能签发具体文本归属、训练版权或隐私事实。

### [Quad v2 的影响估计和多样性消融](https://arxiv.org/html/2409.16986v2)

[同期原榜 Replacement #1375](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1375)。对读 [前一精确版本](https://arxiv.org/html/2409.16986v1)。v1 已有影响与数据多样性结合。v2 §3.3/Fig3、§4.3/Figs4–5/T5 另给 attention 影响近似以及阈值/多样性作用；样本排序改变后训练分布也变，不等严格单点删除的目标模型因果。

### [PEAR v2 的固定 head 系数分布](https://arxiv.org/html/2409.19745v2)

[同期原榜 Replacement #1395](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1395)。对读 [前一精确版本](https://arxiv.org/html/2409.19745v1)。v1 已有候选抑制 head 与缩放。v2 §5.6/Fig4 新增 Llama2-7B 的实际系数分布，解释不同 head 不需同强度；旧的上下文修正、免额外前向是已有主张，新增图未独立测真实延迟和存储。

### [LayerKV v2 的 P99 延迟与高负载反例](https://arxiv.org/html/2410.00428v2)

[同期原榜 Replacement #1405](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1405)。对读 [前一精确版本](https://arxiv.org/html/2410.00428v1)。v1 已有逐层 KV 和 SLO scheduler。v2 §5.2.3/Fig7 单列 P99 TTFT 并修订 mean 峰值，在特定 ShareGPT 到达率附近相对于排队变长的 vLLM 变化很大；拥塞区 FIFO、近 GPU 余量与吞吐轻退同在，保 P99/mean/SLO 三种口径，不能视作 Prefill kernel 速度。

### [OpenMathInstruct-2 v2 修正数据来源比较的表述](https://arxiv.org/pdf/2410.01560v2)

[同期原榜 Replacement #1419](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1419)。对读 [前一精确版本](https://arxiv.org/pdf/2410.01560v1)。前版摘要、正文与结论标成 on-policy；v2 exact PDF 守原 7.8% 读数和去污染流程，但把主张缩回强 teacher 对等量弱 student 数据。它没有隔离 on-policy 优劣的因果，也没有增加一次训练实验。相同题集、答案源和过滤机制仍是采用边界。 既有 [10-04 证据](../04/README.md) 限原数据生成和清理。

### [SONICS v3：训练域内与整首合成歌曲跨域评估](https://arxiv.org/html/2408.14080v3)

[同期 Replacement #1323](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1323)列有纠错。[v2](https://arxiv.org/html/2408.14080v2)已有数据分类、SpecTTTra 与已见／未见、长／短对照。v3 §3.1/Table 2、Appendix B 真正新增从 597 首 SingFake 训练歌曲到 480 首域内测试／验证，以及保留 SONICS 数据切片的对照。三个已训练模型 ConvNeXt、ViT、EfficientViT 的 F1 分别从 0.86／0.84／0.88 降至 0.33／0.64／0.35；不同下载可用率和测试域均计入边界。这里只采用防御性检测评估，模型阈值和音乐域差异绑定了结果，不能把差额单独归给某个生成器或当生产检出率。

### [FLORES v2：修订样本及版本分母](https://arxiv.org/html/2409.00626v2)

[同期 Replacement #1328](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item1328)。[v1](https://arxiv.org/html/2409.00626v1)对数据已有审查，v2 §§3.2–3.4/Tables 1–2 更新四语言与 dev／devtest 的修订人口。Hausa dev 的有改动唯一句数 538→632，原留空的 devtest 现核 70/1012（约 6.9%）。修订后对比原文为预测、修订为参照，词距离等量尺只在确实被改动的句子上算；改动样本的 49.2% 唯一词差异不等整套数据或模型译文错误率。保独立质量和数据版本约束，报告中引用具体比例用于定性校核，不把它迁至其他语种或生产翻译。


## 5. 缺口与下一步

- 本窗可执行工作已关闭。范围排除和具名纠错见 [筛选记录](../_sources/daily-20241009/PAPER_NOTES.md)。
- **本窗终态保留项**。OpenAI、Anthropic、Google Research、Meta FAIR、智谱、Seed、百度及 MiniMax 的缺口见 §2 和[入口收据](../_sources/daily-20241009/SOURCE_EVIDENCE.md)。这些限制不用于正面证据、Books 或无遗漏断言。取得本日可核的原站列表、同期官方等价快照或完整 Seed 历史页后，按对应来源定点重开。Google 已指定停止身份和腾讯混元源及相关身份须有用户明确解除停止、所需原件可读，才定点重开。
- [HERO 的本日 arXiv v1](https://arxiv.org/html/2410.05116v1)列原榜 New #741。作者指向更早同身份 OpenReview `yMHe9SRvxk`，入口实际要求浏览器验证，检查已停止。现有证据只能定位本日 arXiv 登记角色，缺同期较早正文的公开日及技术差分，无候选或 Books 采用。用户明确解除停止且可提供同时期有日期的官方正文或官方公开记录后，在本项定点重开。
- 窗外线索：SWE-bench Multimodal 在 10-07 的 HF 原上传仅保存数据工件记录，10-08 技术评测依据只采 v1。OpenAI MLE-bench、Meta 后继发布不填本窗。OpenMathInstruct-2 的原首版与数据工件仍归其先前日期，只收本日正式修订的解释差额。

## 6. 复核

复核者：`/root/week_acceptance` 终审。`/root` 的非作者首批校准及三处 Books 实际写前、写后复核予以复用。

结论：通过

复算原榜新条目／跨分类／替换 813／82／638 个唯一 ID，核对前后实体、北京时间窗口、主题筛选及 14 个固定来源的入口、实际停止和保留范围。对读全部 115 个候选的原材料与本稿，包括 86 个 New、1 个 Cross、27 个重要修订和 1 个 Anthropic SDK 公开工件。逐项检查修订相对精确前件的差额，补回 SONICS 的检测跨域偏移和 FLORES 的数据版本与分母。纠正 MoA 的目标层激活与草稿端 K/V 角色，修正 FaithEval、OPO、TIS-DPO、IMAGine、PredFormer 等原件定位。FLORES 链接对应原榜 #1328 的 `2409.00626`。

代表性排除样本覆盖两项机构内容合作和元数据变更证据、传统视觉／领域应用／综述、旧公告 Cross、重复机制、勘误、撤回和受限安全材料。定点复读 N551、N595、N741、R896、R920、R1075、R1155、R1239、R1402，并记录各自的排除或停止依据；终态来源无需绕过限制。未将其余宽榜未入选条目逐项重读正文。详见[来源记录](../_sources/daily-20241009/SOURCE_EVIDENCE.md)和[筛选记录](../_sources/daily-20241009/PAPER_NOTES.md)。

Ch14 带符号读取、Ch43 分界层生成 KV、Ch45 逐层混合恢复各有一段及自身来源标记，实盘均在具名 owner 邻段。对读版本对应的 §2.1、§§3.2–3.5、§4，检查三处书稿实际差分与暂存锚 `dc9001fb`、`9ebd6fc1`、`bc8b61d6`。其余决定为 45 项已有覆盖、67 项仅报告。

V3、Markdown 相对链接与锚点、工作区和暂存区 Git diff 空白校验均通过。§5 所列原件限制有各自的定点重开条件。
