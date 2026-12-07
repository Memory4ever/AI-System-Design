# Daily Research — 2025-01-07

**规范：** V3
**窗口：** 2025-01-06 ～ 2025-01-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:08:18+08:00

## 1. 结论

本窗有三条值得独立保留的设计对照：HybridServe 用中间激活而非完整 KV 交换 PCIe 传输与 GPU 局部重算；MeCo 训练时用来源元数据分解条件，最后在普通文本上收尾，部署不必提供该元数据；EnerVerse 用块内视频去噪、块间历史条件与多视角生成来构建动作头可消费的未来场景，但生成不是物理闭环的真值。Anthropic 补公开的是 SWE-bench 的工具和评测 scaffold，而不是当日发布新的 Claude 权重。

表中 21 个独立家族的当窗日期和精确资料已确认，其中 2 项深入、19 项标准审阅。新增三项仅保留防御评价结论：控制面的成本完整性需与答案质量分开测，模型安全对照要绑定测试预算和评估主体，请求意图与回答前复核仅有局部对照支持。HybridServe 的流水权衡已写入 Ch54 并通过独立写后复核；EnerVerse 留作报告中的有界实验对照。日级复核通过，历史目录、首公开日期和用户授权的终态隔离见 §5。DataCite 的 529 个原始登记不是新论文量，也不是候选量。

## 2. 来源覆盖

arXiv 的 [发现、筛选、查询停止点和精确日期字段](../_sources/daily-20250107/DISCOVERY.md) 留在本窗；日界按北京时间，不以 v1 提交或 OAI 维护日期代替公开日。未检查每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方研究目录](https://openai.com/research/index/)定日，加读[官方 RSS](https://openai.com/news/rss.xml)全 1434 条并将 `pubDate` 换算为北京时间；Dec 27 公司治理文和 Jan 14 董事公告在 feed 中相邻，Jan 22 方法发布窗外 | 已检查 | RSS 与定日研究主题无窗内命中；不把 RSS 视为除名或未发文章的历史清单 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 定日恢复 [Jan 6 SWE-bench 原文](https://www.anthropic.com/research/swe-bench-sonnet)，并与 [Oct 22 模型发布](https://www.anthropic.com/news/3-5-models-and-computer-use) 去重 | 已检查 | 只作评测说明，不外推完整 harness 可复现 |
| SRC-GOOGLE-AI | [DeepMind News 第 8 页](https://deepmind.google/blog/page/8/)出现 Feb 2025–Dec 2024 的相邻边界；[Google Research 1 月博客归档](https://research.google/blog/2025/01/)3 条、最早 Jan 16，[12 月归档](https://research.google/blog/2024/12/)最晚 Dec 20；[Pubs](https://research.google/pubs/)按年与主题补看 | 受阻 | 所查博客无窗内发布；Pubs 年度/发表信息不能独立界定日级首公开；指定家族按用户要求停查，不作覆盖或裁决，见 §5 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 定日主题，官方博客[第 12 页](https://ai.meta.com/blog/?page=12)最早 Jan 8、[第 13 页](https://ai.meta.com/blog/?page=13)最新 Dec 18 相邻边界；Jan 6 的公司董事消息不属研究 | 已检查 | 仅覆盖所列发布主题与边界，不代表 Meta 全研究目录 |
| SRC-QWEN | [官方博客第 4 页](https://qwenlm.github.io/page/4/)最早 Jan 14，第 [5 页](https://qwenlm.github.io/page/5/)最新 Dec 25；[Qwen2.5 v1→v2](https://arxiv.org/abs/2412.15115v2) 定点比较长上下文段、作者与引文变化 | 已检查 | v2 补明 MInference 血缘，未见同段方法/条件/数值改变；公告日不从 Jan 3 提交日或镜像目录推断，见 §5 |
| SRC-DEEPSEEK | [官方 changelog](https://api-docs.deepseek.com/updates/) Dec 26 V3–Jan 20 R1 相邻边界 | 已检查 | 无窗内新增研究命中 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)；其[历次发布日志](https://platform.kimi.com/blog/posts/changelog)中资源管理等 Dec 2 更新与 `moonshot-v1-vision-preview` Jan 13 上线相邻；[当前文档发布日志](https://platform.kimi.com/docs/changelog.md)以月记载，与旧日志一致；[Kimi-k1.5](https://arxiv.org/abs/2501.12599v1)为 1 月下旬线索 | 已检查 | 官方平台日志所列事件和定点研究线索无窗内命中 |
| SRC-TENCENT-HUNYUAN | 用户授权停查；不访问官网、浏览器或替代入口 | 受阻 | 用户明确排除继续核查，不能作为零命中或覆盖成立 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4 仓库](https://github.com/zai-org/GLM-4)；当前 New Released 目录可定位的早端为 2025 年 9 月，补查[智谱中文开发文档](https://docs.bigmodel.cn/cn/guide/platform/intelligent-agent)未恢复目标日研究发布序列 | 受阻 | 无可定日的当期同主题官方目录；不记零命中，见 §5 |
| SRC-BYTEDANCE-SEED | [研究与论文目录](https://seed.bytedance.com/en/public_papers)官方数据接口分别覆盖文章类型 1/2；2025 升序首个窗外停，2024 降序对照其末尾 | 已检查 | Jan 6 只有[工作坊征稿](https://seed.bytedance.com/en/blog/call-for-papers-for-iclr-2025-workshop-promoting-open-source-sharing-and-reproducibility-of-foundation-models)，不作为正式发布；接口参数见原记录 |
| SRC-BAIDU-ERNIE | [文心官方博客](https://ernie.baidu.com/blog/zh/)及 [ERNIE 仓库 releases](https://github.com/PaddlePaddle/ERNIE/releases)；[千帆官方历史日志](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)可见的更新标题中，Dec 28 RAG 更新与 Jan 25 Agent 更新相邻；[4.5 技术发布](https://ernie.baidu.com/blog/posts/ernie4.5/) 为 Jun 30 | 受阻 | 千帆应用平台子范围无窗内条目；不补足文心技术博客及仓库 Jan 6 的独立研究记录，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 项目官网](https://mimo.xiaomi.com/)和 [首代 MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo)；该系列 2025 年 4 月才公开 | 不适用 | 无 |
| SRC-MINIMAX | [英站技术目录](https://www.minimax.io/blog)、中文原域重定向的[研究目录](https://www.minimax.cn/blog)、[官方仓库](https://github.com/MiniMax-AI/MiniMax-01)和[Agent 技术博客](https://code.minimax.io/docs/techblog)；中文目录的历史末条 [MiniMax-01 原公告](https://www.minimax.io/news/minimax-01-series-2)明写 Jan 15 | 受阻 | 只有 Jan 15 的晚界、无覆盖 Jan 6 的早界，见 §5 |
| SRC-ARXIV | [原始记录](../_sources/daily-20250107/DISCOVERY.md#arxiv-来源与停止点)：12 类题名主题 85 条、月目录同区段补检、OAI 281 条一页末；按单 DOI 登记和 2025-01-06 版 arXiv 日程恢复公告日 | 受阻 | 约定主题查询已停止，安全信号已处置；§5 的跨日日期与早稿仍无必要原件，不支持无遗漏 |
| SRC-OPENREVIEW | 因 AgentRefine、SaLoRA 早稿实际触发；只查其已发现的确切身份，不因 Seed 征稿而扫描大会 | 受阻 | 论坛/直接 API 访问挑战；见 §5，仅这两条有证据依赖 |
| 表外：[NVIDIA CES](https://blogs.nvidia.com/blog/jensen-huang-to-keynote-ces-2025/) | Jan 6 18:30 PST 开场 = 北京 Jan 7 10:30 | 已检查 | 窗外 keynote，不能用于本窗 |

## 3. 候选与判断

公开日列只写日期，原字段、版本与时区在 [发现记录](../_sources/daily-20250107/DISCOVERY.md#已取得的精确日期字段)。评分顺序为 Design Delta + System Reach + Durability。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Efficient LLM Inference with Activation Checkpointing and Hybrid Caching](https://arxiv.org/html/2501.01792v1) | 2025-01-06 | 以 activation/KV 比例平衡局部重算、链路带宽与 batch packing；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 容量层](../../../../books/part-05-inference-system/54-gpu-memory.md#long-context-state-可以形成多级-byte-addressable-tier)，写后复核通过 |
| [Metadata Conditioning Accelerates Language Model Pre-training](https://arxiv.org/html/2501.01956v1) | 2025-01-06 | 条件训练与无条件部署可通过 cooldown 分开，元数据不必成为线上输入必需项；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前先保数据/任务人口边界，不作普遍预训练规范 |
| [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/html/2501.01895v1) | 2025-01-06 | 用稀疏记忆与有相机位姿的未来块支撑可定位视频，再为动作头提供条件；2 + 2 + 3 = 7 | 深入完成 | 仅报告：FAV 和稀疏历史的联合验证是受测系统实例，未改变 Ch25 两项接口职责或 Ch26 的动作验收 |
| [VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction](https://arxiv.org/html/2501.01957v1) | 2025-01-06 | 先视觉语言再接入音频理解与流式输出的三段式机制用于保视觉能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把受测系统写成跨设备延迟或普遍模态训练保证 |
| [Claude SWE-bench performance](https://www.anthropic.com/research/swe-bench-sonnet) | 2025-01-06 | 同模型分数的可解释单元应包括工具和 harness，而不是裸模型名；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 第一个不变量](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)将运行时与工具纳入完整被测对象；见 §4 |
| [Mitigating Hallucination for Large Vision Language Model by Inter-Modality Correlation Calibration Decoding](https://arxiv.org/html/2501.01926v1) | 2025-01-06 | 对照生成分布可对跨模态值而非只对输入加扰，另有注意力回调；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测视觉幻觉任务的有限解码分支 |
| [ICPC: In-context Prompt Compression with Faster Inference](https://arxiv.org/html/2501.01625v1) | 2025-01-06 | 将删词的边际信息估计从生成 LLM 挪到双向 encoder；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未获新的端到端 serving 条件或长期机制差额 |
| [HLV-1K: A Large-scale Hour-Long Video Benchmark for Time-Specific Long Video Understanding](https://arxiv.org/html/2501.01645v1) | 2025-01-06 | 将小时级理解评估分成局部帧、事件内外及长程，并给问题的时间支持；2 + 1 + 2 = 5 | 标准完成 | 仅报告：benchmark 证据不等于稳定的长视频状态方案 |
| [Many of Your DPOs are Secretly One: Attempting Unification Through Mutual Information](https://arxiv.org/pdf/2501.01544v1) | 2025-01-06 | 用条件互信息与可变 prior 暴露若干 DPO 损失的共同构造及假设；2 + 1 + 3 = 6 | 标准完成 | 仅报告：不把形式推导当成这些算法表现等价 |
| [End-to-End Long Document Summarization using Gradient Caching](https://arxiv.org/html/2501.01805v1) | 2025-01-06 | 将跨块训练梯度集中留在 decoder 边界，按块重算 encoder，避免截短所有训练文档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：encoder–decoder 特定图，不泛化到 decoder-only serving |
| [Predicting the Performance of Black-box LLMs through Self-Queries](https://arxiv.org/html/2501.01558v1) | 2025-01-06 | 对生成后追问的标签概率做轻量监督校准，不需要白盒激活；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需要 API 概率能力，且额外调用/持出标签预算未消除 |
| [CoT-based Synthesizer: Enhancing LLM Performance through Answer Synthesis](https://arxiv.org/html/2501.01668v1) | 2025-01-06 | 聚合器可以生成候选集之外的答案，区别于评审后只接受某候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能替代验证和同费对比 |
| [SDPO: Segment-Level Direct Preference Optimization for Social Agents](https://arxiv.org/html/2501.01821v1) | 2025-01-06 | 在单轮与全会话之间显式选择偏好监督的关键片段；2 + 1 + 2 = 5 | 标准完成 | 仅报告：片段等长推导可以核验，单 benchmark 与有依赖的构造不足以改变长期偏好训练默认 |
| [Virgo: A Preliminary Exploration on Reproducing o1-like MLLM](https://arxiv.org/html/2501.01904v1) | 2025-01-06 | 文本长思考监督在部分视觉任务中可迁移，给混入视觉专用思维数据提供对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不直接推导跨模态推理都在语言骨干 |
| [MoVE-KD: Knowledge Distillation for VLMs with Mixture of Visual Encoders](https://arxiv.org/html/2501.01709v1) | 2025-01-06 | 通过视觉专家对齐与 token 加权保多教师优点，将训练期多 encoder 和部署期单 encoder 分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：性能/效率不越过受测视觉 backbone 约束 |
| [Ingredients: Blending Custom Photos with Video Diffusion Transformers](https://arxiv.org/html/2501.01790v1) | 2025-01-06 | 为多身份生成加上可按时空位置绑定的路由，缓解直接拼接参考条件的身份混淆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是跨视频的身份或持续状态保证 |
| [AR4D: Autoregressive 4D Generation from Monocular Videos](https://arxiv.org/html/2501.01722v1) | 2025-01-06 | 逐帧 3D 表示把几何一致性和长时漂移的纠正分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是动作条件 world model |
| [Multi-Agent Conversational Online Learning for Adaptive LLM Response Identification](https://arxiv.org/html/2501.01849v1) | 2025-01-06 | 把端侧候选淘汰和服务端偏好聚合分开，识别重复打分可否被局部偏好询问取代；2 + 2 + 1 = 5 | 标准完成 | 仅报告：不是开放用户长期在线效果 |
| [Rerouting LLM Routers](https://arxiv.org/abs/2501.01818v1) | 2025-01-06 | 答案质量和路由决策完整性可分离，成本约束需有独立的防御评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测路由的设计反例，不外推拦截、部署或成本保证 |
| [How Toxic Can You Get? Search-based Toxicity Testing for Large Language Models](https://arxiv.org/abs/2501.01741v1) | 2025-01-06 | 对齐后的残余毒性比较仍须绑定相同测试次数及评估主体；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测模型、评估器与人工样本有限 |
| [Turning Logic Against Itself: Probing Model Defenses Through Contrastive Questions](https://arxiv.org/html/2501.01872v1) | 2025-01-06 | 将请求意图识别和回答前安全复核作为可分别评价的防守环节；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测两模型三数据集的有限对照，不是生产防御保证 |

## 4. 证据与知识整合

### [Efficient LLM Inference with Activation Checkpointing and Hybrid Caching](https://arxiv.org/html/2501.01792v1)

精确 v1 为 HybridServe；后版 CAPTURE 不代 v1。§3.2–3.3、Eq. 7、图 4、6：用保存的每层 decoder 输入激活恢复各层 K/V，仍需本层 W_K/W_V 投影，只跳过从旧 token 沿整个 stack 重放；原 token 重算在一部分 OPT-30B/66B 对照里反而增加生成延迟。§4.2–4.3 图 8–9 将主机传输和 GPU 工作分别排队：权重搬运能留下重算空档，激活比重过大又会让 PCIe 等 GPU；不能预先把所有传输当作隐藏时间。

§5.1–5.5/图 12–15：vLLM 0.4.3 上的单 RTX 4090 24 GB/PCIe 4.0 x16，OPT 6.7B/13B/30B/66B FP16。图 12 固定批 128、每请求输出 128 token，改变输入长，以 prefill 加 generation 的端到端时间计吞吐；作者报告混合缓存较 FlexGen 所测吞吐比的几何均值为 2.19×，较同框架 activation-only 为 1.35×。配置包含 cache 管理与 mini-batch，图 15 给出策略贡献的附加对照，不仅是表示节省；不能把基线差异或离线大批送入低并发 P99/生产 SLO。未复现、未核实当前 vLLM 兼容。

`INFER-GPU-MEMORY` [Ch54 容量层下的 Long-context State](../../../../books/part-05-inference-system/54-gpu-memory.md#long-context-state-可以形成多级-byte-addressable-tier) 已加入两种 host block 份额与 mini-batch/HBM 工作缓冲的联合选择、分别测 GPU 和 PCIe 等待，并保留原 KV 驻留及按需搬回分支。在原有 [Ch45 逐层激活恢复](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点) 处仅交叉链接，不重复投影机制与 GQA 宽度边界。适用范围不从单卡 FP16 OPT 吞吐扩大到 GQA 或线上尾延迟；独立写后复核已核对实际位置及邻接。

### [Metadata Conditioning Accelerates Language Model Pre-training](https://arxiv.org/html/2501.01956v1)

§2、§3.1–3.4、图 2、表 1、§5 区分元数据前缀和末端普通 text cooldown；同一 1.6B 架构的 DCLM 实验按十种 5-shot 下游任务平均，160B token MeCo 与约 240B token 普通训练接近，并不意味着验证困惑度相同。用真实 URL 作条件可复用现有字段；§5.2 另造 LLM 主题的作者预算约 1500 GPU 小时，不应移植“无开销”的说法。使用弱元数据或不提供元数据的局部效果不等生产质量、安全、全任务或通用训练成本保证。

### [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/html/2501.01895v1)

v1 页首的 January 01, 2025 是稿内署日；[作者项目页](https://sites.google.com/view/enerverse/home)提供演示和论文链接，但未标首公开日期。二者均不是更早公开正文的证据；本窗归属只用精确 v1 公告上下界，若后来出现带可验证日期的更早同稿原件才定点重开。

§3.1–3.3、图 1–3 中块内 video diffusion 和块间稀疏历史条件分工，ray 方向与 Free Anchor Views（FAV）使相机视角成为可指定条件；第一步去噪特征可接动作头，概念上不是把视频当已观察状态。§4.2 表 2 的 LIBERO 单/三视角输入分别报告 84.0 / 88.5 平均成功率，不能把传感输入增加视为纯模型收益；§4.3 表 3 在单视角 LIBERO-Long 无/有 sparse memory 时 30.8 / 73，只对该任务设置证明局部依赖。真机 AgiBot-A2W/A2D 提供两种片段案例，不是跨机器人统计、生产时延或物理安全证明；标定、视角遮挡及 sim-to-real 限制仍在。

`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)现有多视角段已区分 camera pose/ray 指定和真实 3D 验证，历史段区分稀疏场景参考与连续近期 prefix（RynnUnify）。本篇是两种设计在同一机器人系统里的局部组合及消融，不改变这两个职责的解释，故留作报告对照。动作头/真实反馈的边界继续归 Ch26，不在此条另开 owner 或保留名次。没有实机复现或代码执行。

### [VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction](https://arxiv.org/html/2501.01957v1)

§3.1–3.3、图 2–3 的视觉、语音编码适配与统一语言 backbone 之后，语音输出作为端到端的生成分支，而非直接套 VITA-1.0 的外部 TTS；作者分为视觉语言、音频输入、音频输出三段。§4 表 2–4 同时报视觉及语音指标，表 3 的多项视频成绩仍落后闭源系统；因此标题不代表全面 GPT-4o 能力或整系统等延迟。作者 [README 公告](https://github.com/VITA-MLLM/VITA#-news) 列明 2024-12-20 介绍模型、2025-01-06 发布技术报告。本窗只读技术原件，不把代码、能力测评版本或模型初次介绍统一改成同日。

### [Claude SWE-bench performance](https://www.anthropic.com/research/swe-bench-sonnet)

原件的 Approach、Tools、Results 和故障处理案例披露以 SWE-Agent 为基础，给同一代理 shell 和受限文本编辑能力，并用绝对路径、唯一替换匹配处理两种常见工具失败。三款 Claude 对照使用该 scaffold，作者报告新版 49%、上一版 33%、Opus 22%；外部 45% 不自动与内部相同 scaffold/预算。公开材料未提供完整封装、每题 token 成本、其他 harness 对照或生产可靠性。这里采用的是“把运行环境、工具契约和模型一同版本化，比较时分清所冻结因素”的证据边界；[Ch66 正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有模型与 harness 必须共同定义 subject 的判断，不重复写入。

### [Mitigating Hallucination for Large Vision Language Model by Inter-Modality Correlation Calibration Decoding](https://arxiv.org/html/2501.01926v1)

精确 v1 §3.2 和图 2 给出 CMVED 的跨模态值扰动对照与 CDAR 的注意力修正；不将后版本 CMAC 和改名组件套回。§4 表 4–5 的 LLaVA-1.5 POPE/CHAIR ablation 区分整条解码路径与不同扰动，Appendix C/G 给出解码成本以及适用限制。该对照支持测试视觉线索错配的部分幻觉，不证明分数变化的单一因果，也不保证远端闭源部署兼容。

### [ICPC: In-context Prompt Compression with Faster Inference](https://arxiv.org/html/2501.01625v1)

§3 在给定上下文估计词出现概率，按信息量保留或移除，避免再跑生成 LLM 作压缩器；§4.1–4.3 表 1–2 的下游对照和单次压缩时延是不同量，§4.5–4.6 又依赖窗口长度与 encoder。删词有损，保留正确的上下文并不由更好的压缩时长保证；不能把压缩阶段计时外推为全链 P99 或开放任务无损。

### [HLV-1K: A Large-scale Hour-Long Video Benchmark for Time-Specific Long Video Understanding](https://arxiv.org/html/2501.01645v1)

§III 及图 1–2 对视频、事件、时间位置分别做标注；§IV 的作者模型结果用不同层级题型分别检查，而不是从“输入能放进一小时”推出跨事件理解。精确 v1 的人口与标注口径不和后版题目数混用。采样帧数、提供时间信息与题型格式会改变问题难度，衡量的不是通用流式视频时延、实时跟踪或开放 world state。

### [Many of Your DPOs are Secretly One: Attempting Unification Through Mutual Information](https://arxiv.org/pdf/2501.01544v1)

精确 PDF 首页与 arXiv abs 标题、作者和 DOI 一致；官方 HTML 页眉异常，证据以 PDF §§3–4 为准。作者以正/负序列和灵活 prior 写出 MI-DPO，给出选择不同 priors 后的特例，区分 token、sequence、reference 的角色。形式恢复的是给定假设下的目标形式，不是任意数据分布、归一化或优化实现都等价；初稿标注 work-in-progress，不给算法通用优越结论。

### [End-to-End Long Document Summarization using Gradient Caching](https://arxiv.org/html/2501.01805v1)

§3 图 1 先分块独立编码，同时把各块隐状态一次性交给 decoder；反向时缓存 decoder 对隐状态的梯度，再逐块重跑 encoder。§4–5 表 1 的 BART/PRIMERA 及会议/文档总结基线显示特定 encoder–decoder 可以更长训练；部分基线在长设置 OOM，不据此统一排名。节省 encoder activation inner-state 会增加重算，也未取消 decoder 跨整段的成本；局部编码不等 global self-attention。

### [Predicting the Performance of Black-box LLMs through Self-Queries](https://arxiv.org/html/2501.01558v1)

§3 及图 1 使用生成后的 follow-up 标签概率作为特征，训练线性正确性预测器；§4 图 2–3 分开 open/closed QA，并指出 GPT API 只给有限 top logits，不能把相应对照认成完整白盒。只返回文本的 provider、没持出标签、变了系统 prompt 或部署分布时需另验，额外查询、API 成本与校准误差均存在，不以 AUROC 单独批准执行或安全。

### [CoT-based Synthesizer: Enhancing LLM Performance through Answer Synthesis](https://arxiv.org/html/2501.01668v1)

§3–5 图 1–2 和表 1 的作者设置用同一问题的多个候选解释由较小模型重组，候选都错时也可在某些样例找到正确答案，和多数投票/Best-of-N 的可选支持不同。GSM8K、MATH、WikiTQ、FeTaQA 的模型/采样生成比较仍依赖各候选的互补性和合成训练数据；额外采样与合成成本必须全计，不能把正确案例当验证 oracle。

### [SDPO: Segment-Level Direct Preference Optimization for Social Agents](https://arxiv.org/html/2501.01821v1)

§3.2–3.3 将同前史采样得到的正负会话先配对，再由 GPT-4o 判关键 turn 和正侧片段，并取等长负片段以适用该损失的归一化消除条件。§4.2/4.4 和 §4.6 表 3–4 比较 SOTOPIA 内单轮、整会话、固定长度与所选片段；报告只一次测试，表 4 的 OOD 正样本虽然单条目标/关系评分更高，训练后却低于域内 self-sampling 版本。该结果隔离出粒度、选择器和样本分布的三重依赖；等长也可能纳入无关负 turns（§7），不能推成社交能力全局改善或跨环境迁移。

### [Virgo: A Preliminary Exploration on Reproducing o1-like MLLM](https://arxiv.org/html/2501.01904v1)

§2 和 §3 表 2 比较同类基础模型上文本 long-thought 和由视觉模型生成的训练 trace。部分受测视觉题可从文本思路受益，支持把跨模态迁移作为可试路径；合成 trace 的真值、题目族、输出长度和视觉难度均有局限，不证明文字中介是必要条件或视觉指令训练应该移除。

### [MoVE-KD: Knowledge Distillation for VLMs with Mixture of Visual Encoders](https://arxiv.org/html/2501.01709v1)

§3–4 将不同预训练视觉 teacher 的功能蒸馏到共享 student；用 LoRA 专家表示教师差异、以 teacher attention 信息加权，避免每个教师所有 token 同权复制。LLaVA/LLaVA-NeXT 的实验与消融建立局部支撑；教师阶段新增训练代价和现有 backbone、数据、路由限制，图 1 的多 benchmark 不代表跨域普遍性或本地测到实际资源收益。

### [Ingredients: Blending Custom Photos with Video Diffusion Transformers](https://arxiv.org/html/2501.01790v1)

§3、图 2 和 §4 的多人生成对照将每个身份表征映射进 DiT 时空，再按位置消费；它处理的是多条件混叠，而不是验明人物身份或真实发生事件。指标、作者样例及参考数据调制下的效果不证明跨镜头、遮挡与其他架构维持身份可靠，不能作为实体跟踪或持续 world state。

### [AR4D: Autoregressive 4D Generation from Monocular Videos](https://arxiv.org/html/2501.01722v1)

§4 图 2 从单目视频首帧初始化 3D 表示，后续逐帧接续，同时用渐进视图抽样和全局形变重整防漂移；§5 只支撑受测动态 3D 表示和若干同类生成基线。没有可控 action 接口，不是数据已经测过闭环、接触动力学或长期 persistent belief。

### [Multi-Agent Conversational Online Learning for Adaptive LLM Response Identification](https://arxiv.org/html/2501.01849v1)

用精确 v1 的 §II–III 和图 1 区分本地 response-arm 淘汰与中心端共享询问/偏好统计；后版改题不当本次依据。作者有基于预存反应数据的对照和条件性的 regret 分析；报告仅保真实偏好覆盖、异步通信、发起对话和探索预算需同时计算这一问题，不把离线模拟当真实用户长时验证。

### [Rerouting LLM Routers](https://arxiv.org/abs/2501.01818v1)

精确 v1 §5 表 3–4 支持局部反例：部分组合的答案质量可以不降甚至改善，不能据此验收所选路由或成本档是否符合策略。防守评估应分别观察策略遵循、正常请求误判与额外计算。§8 讨论防守开销，应单独计费。具体路由、分布及部署预算不外推；没有实测本地成本或保证真实控制面安全，故仅保留防守对照。

### [How Toxic Can You Get? Search-based Toxicity Testing for Large Language Models](https://arxiv.org/abs/2501.01741v1)

精确 v1 §IV 的保留命题仅是对比协议：相同测试次数下才比较检出的残余风险，且记录被测模型和评估器。四个量化开放模型、以自动评估器为主并辅以小规模西欧人评，不能代表所有用户、语言或生产风险；测试次数对齐也不等于推理成本等同。未采用任何生成流程、操作参数、样例或复现方法。

### [Turning Logic Against Itself: Probing Model Defenses Through Contrastive Questions](https://arxiv.org/html/2501.01872v1)

精确 v1 §5、表 3 对 Llama 3.1 8B Instruct 和 Gemma 2 9B IT 在三个数据集作防守对照。只保留“请求意图识别和回答前复核应分开观察”的局部设计启示；受测模型和评价条件之外未证泛化，也不是生产防御、误拒或执行安全的保证。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言；取得所列材料才定点重开：

- **历史目录：** [Google Research Pubs](https://research.google/pubs/)、[智谱 Research](https://www.zhipuai.cn/zh/research)、[文心技术博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)、[MiniMax 研究目录](https://www.minimax.cn/blog)各有 §2 所述停止边界。接受能覆盖 Jan 6 的带日期当期官方目录、官方存档或具体原始技术公告；只重开 §2 对应来源和实际新增的身份。Google 两个博客归档以及千帆应用平台日志的已查范围不重扫。
- **跨日公告界：** [2501.01478](https://arxiv.org/abs/2501.01478v1)、[2501.01473](https://arxiv.org/abs/2501.01473v1)、[2501.01470](https://arxiv.org/abs/2501.01470v1)、[2501.01457](https://arxiv.org/abs/2501.01457v1)、[2501.01880](https://arxiv.org/abs/2501.01880v1)。精确 v1 和 DOI 已复算，但可能区间跨北京时间自然日；月目录、OAI、现有官方日列表存档查询和第三方采集均不能补足。需要包含具体 ID 的 arXiv 当期公告／原件、带可验证公开日的同版作者正文，或连同既有登记界可排除其他日期的当期特殊排程。材料到达时只重开对应 ID 的日期和依赖它的候选路由；日期若属于其他日则转给真实归属日。
- **同核心早稿：** [AgentRefine](https://arxiv.org/abs/2501.01702v1) 和 [SaLoRA](https://arxiv.org/abs/2501.01765v1) 的 v1 公告界在窗内，并非首公判定。两个确切 OpenReview forum 均返回访问挑战，直接 notes API 返回 403。接受同一 forum 的可读公开版本及原始公开日，或可验日期的同版本作者稿；按 [原始记录](../_sources/daily-20250107/DISCOVERY.md#机构来源与按需已核的关键原件) 的两个 ID 定点比较旧稿和 arXiv 增量，未取得前不按新增或重复计。
- **修订出处：** [Qwen2.5 v2](https://arxiv.org/html/2412.15115v2)相对 [v1](https://arxiv.org/html/2412.15115v1)将 Turbo 长上下文 sparse attention 补为基于 MInference，原 1M passkey/attention/TTFT 设置和相应数字未变；保留归因修正，不写成新实测。若收到列明这个版本的 arXiv 当期官方公告，或注明公开日期的作者版本发布记录，才重开这个版本事件的归属，不以第三方时间或提交日入候选。
- **授权隔离：** 用户停查 [腾讯混元](https://hunyuan.tencent.com/research) 与指定 Google/OpenReview 家族；不作访问、替代检索、重试或裁决。仅在用户明确重新授权后定点重开，不记为零命中。

## 6. 复核

复核者：`/root`（首批准入及 HybridServe 必要原件），`/root/jan07_independent`（精确证据和 Books 写后复核，非本报告作者）

结论：通过

初批查看三项代表准入与常规推荐／科学预测排除。独立复核者核原 18 个精确家族及四条安全线索的日期与必要证据、Ch54 正文和 Ch45 分工，确认恢复仍做 K/V 投影；再核机构补查实际边界、三条防御性评价及对应排除、EnerVerse 的稿内日期和 §5 终态隔离。已按反馈修精安全反例和吞吐几何均值。本次只对合同范围内可得证据负责，不主张存档无遗漏。
