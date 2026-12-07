# Daily Research — 2025-04-24

**规范：** V3
**窗口：** 2025-04-23 ～ 2025-04-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:12:26+08:00

## 1. 结论

本窗恢复 arXiv CS 原榜（374 New、35 Cross、281 Replacement，不是阅读篇数）。已完成 30 项新材料的分项审阅（19 标准、11 深入，其中一项 6 分发生评价纠错而定点深入）和 6 项重要修订的精确版本比较。三处 Books 整合已通过独立写后，其他 3 项已有覆盖、30 项仅报告。独立整日结论见 §6；当期历史目录或早稿的精确缺失不作为无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS 与 04-21/04-24 Research Index 实际夹窗](../_sources/daily-20250424/SOURCES.md) | 已检查 | 既有公开技术的 Images API 上线，非模型首发；限两路 |
| SRC-ANTHROPIC | [实际 Research、Engineering、同窗 News 原文](../_sources/daily-20250424/SOURCES.md) | 已检查 | 具名政策只保防守治理观察、不另收 |
| SRC-GOOGLE-AI | [DeepMind 历史卡及 Google Research 四月；Mobility AI 实读](../_sources/daily-20250424/SOURCES.md) | 受阻 | 具名文章离项目主线，Pubs 缺逐日可验证资料 |
| SRC-META-AI | [Publication p8/9、Blog 与 04-23 Litmos](../_sources/daily-20250424/SOURCES.md) | 受阻 | 具名客户案例不准入；缺同期 Research 根 |
| SRC-QWEN | [Blog 两分页 03-28／04-29 夹窗](../_sources/daily-20250424/SOURCES.md) | 已检查 | 限实际 Blog |
| SRC-DEEPSEEK | [官网与 API 日志、V3/R1 具名 release](../_sources/daily-20250424/SOURCES.md) | 受阻 | 限具名；未恢复历史 Research 日目录 |
| SRC-MOONSHOT | [26 张 Kimi Blog 卡、两 Kimi-VL 工件实际提交](../_sources/daily-20250424/SOURCES.md) | 已检查 | 本窗两工件历史无提交，非全组织 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除授权后定点重开 |
| SRC-ZAI | [现 Research 与 04-20～24 旧源 CDX、版本记录](../_sources/daily-20250424/SOURCES.md) | 受阻 | 缺可定日同时期历史目录 |
| SRC-BYTEDANCE-SEED | [官方论文 API 19 条及 Blog API 17 条](../_sources/daily-20250424/SOURCES.md) | 已检查 | ICLR 参会稿不是原技术再发布 |
| SRC-BAIDU-ERNIE | [现技术 Blog、目标范围 CDX、06-30 旧档与 04-25 官文](../_sources/daily-20250424/SOURCES.md) | 受阻 | 缺本日历史目录，近邻具名不足 |
| SRC-XIAOMI-MIMO | [首代资产与官方仓证据](../_sources/daily-20250424/SOURCES.md)；本窗早于首代公开资产及官方仓建档，仅指 MiMo 注册技术线 | 不适用 | 不据创建字段断定精确发布时间 |
| SRC-MINIMAX | [官方双语及 Agent 旧入口、具名 Speech-02](../_sources/daily-20250424/SOURCES.md) | 受阻 | 现目录不能还原本窗 |
| SRC-ARXIV | [04-23 实榜、补主题与具名修订](../_sources/daily-20250424/DISCOVERY.md)逐项复核入选和按理由抽检排除。 | 已检查 | 限实际切片，不宣称大榜全读。两个具名早稿边界见 §5。 |
| SRC-OPENREVIEW | LongMamba 的具名论坛验证页，未重试；与 ICLR 同核稿及 arXiv v1 对照。 | 受阻 | 仅需可定日同核原件明确是否窗前公开，不扩大到全会。 |
| SRC-TENSORRT-LLM | [当期固定 rc0 原官方 release 文与公开时标](../_sources/daily-20250424/SOURCES.md) | 已检查 | API 403 不重试；未运行版本，不能给性能承诺 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [D²MoE](https://arxiv.org/html/2504.15299v1) | 2025-04-23 | 学习额外精度 router，用低位基底与残差增量降低搬运；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 权重位片驻留](../../../../books/part-05-inference-system/54-gpu-memory.md#L680) |
| [RAGDoll](https://arxiv.org/html/2504.15302v1) | 2025-04-23 | 跨请求流水中联合检索、生成批形状和各级驻留；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 分阶段批量和驻留](../../../../books/part-05-inference-system/56-inference-scheduling.md#L318) |
| [KeyDiff](https://arxiv.org/html/2504.15364v1) | 2025-04-23 | 按 key-only 差异化保留集合，避免把选择建在显式 attention map；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有界的 key 代理和组合问题的近似 |
| [LithOS](https://arxiv.org/html/2504.15465v1) | 2025-04-23 | 结合 TPC 空间分配、队列限制和 kernel 小块；3 + 3 + 2 = 8 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 空间借用的归还边界](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L187) |
| [Adaptive Parallel Reasoning](https://arxiv.org/html/2504.15466v1) | 2025-04-23 | 训练父子分支和合流，分顺序临界路径与总工作；3 + 2 + 2 = 7 | 深入完成 | 仅报告：所试 Countdown 与异构预算，不等通用服务效率 |
| [Bigram Subnetworks](https://arxiv.org/html/2504.15471v1) | 2025-04-23 | 用冻结权重的可学习 mask 和消融确认 next-token 的局部变换；3 + 2 + 2 = 7 | 深入完成 | 仅报告：作者受限任务，不改变 Ch5 的因果干预条件 |
| [WALL-E 2.0](https://arxiv.org/html/2504.15785v1) | 2025-04-23 | 通过探索得到可执行环境规则，作为模型预测约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟环境案例，不扩展为实体部署许可 |
| [StreamRL](https://arxiv.org/html/2504.15930v1) | 2025-04-23 | 拆样本级流动与 optimizer 提交、慢尾估计和分派；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 固定策略与提前消费](../../../../books/part-04-training-system/31-rlhf.md#L1780) |
| [LiveCC](https://arxiv.org/html/2504.16030v1) | 2025-04-23 | 按时间顺序交错视觉帧和弱标注 ASR，区分停顿与结束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时间对齐与特定自制评价，未改变真实安全或通用实时性 |
| [MMInference](https://arxiv.org/html/2504.16083v1) | 2025-04-23 | 对不同模态断点使用相异的置换索引来执行稀疏注意；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-PREFILL` [Ch43 跨模态布局与逻辑可见性](../../../../books/part-05-inference-system/43-prefill.md#L507) |
| [TTRL](https://arxiv.org/html/2504.16084v1) | 2025-04-23 | 用测试问题上自产多数样本构造训练反馈；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 测试时适配与独立泛化](../../../../books/part-04-training-system/33-grpo.md#L650) |
| [OpenAI gpt-image-1 Images API](https://openai.com/index/image-generation-api/) | 2025-04-23 | 已有图像能力开放 API 的输入、资源和治理边界；2 + 2 + 1 = 5 | 标准完成 | 仅报告：当时接口、计费与部署资格，不是新架构 |
| [TensorRT-LLM v0.20.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0) | 2025-04-23 | 固定预发布中的多模态服务／测试支持及非融合 MLA 路径；2 + 2 + 1 = 5 | 标准完成 | 仅报告：候选版本的实现制品，不改 Ch49 常设门 |
| [异构推理](https://arxiv.org/html/2504.15303v1#S3) | 2025-04-23 | 离线规划与线上路由分责；2+2+2=6 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [LongPerceptualThoughts](https://arxiv.org/html/2504.15362v1#S3) | 2025-04-23 | 短视觉解释提供长轨迹生成支架；2+2+2=6 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [IV-Bench](https://arxiv.org/html/2504.15415v1#S4) | 2025-04-23 | 将静图参照与动态视频证据联合评价；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Diffusion SAE](https://arxiv.org/html/2504.15473v1#S4) | 2025-04-23 | 分开采样阶段的可读概念与实际干预；2+2+2=6 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Exponential Races](https://arxiv.org/html/2504.15475v1#S4) | 2025-04-23 | 通过另一种 exact 耦合分析每轮的期望生成量；3+2+2=7 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [IRPO](https://arxiv.org/html/2504.15477v1#S4.SS3) | 2025-04-23 | 用位置与相关性加权已知排序偏好；2+2+2=6 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [TOPIC](https://arxiv.org/html/2504.15517v1#S4) | 2025-04-23 | 用提示和任务图复用旧策略权重；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Multilingual Benchmarking](https://arxiv.org/html/2504.15521v1#S5) | 2025-04-23 | 用人类偏好对照本地与译制基准；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [SPECI](https://arxiv.org/html/2504.15561v1#S4) | 2025-04-23 | 扩展技能码本并分别维护公用与专用参数；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [CaLE](https://arxiv.org/html/2504.15630v1#S4) | 2025-04-23 | 用读出指标选层而非只重排 logits；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Embodied Moderation](https://arxiv.org/html/2504.15699v1#S5) | 2025-04-23 | 输入防守分别评估功能提示见过与未见；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [RePOPE](https://arxiv.org/html/2504.15707v1#S3) | 2025-04-23 | 原图重标改变固定模型输出的评测排名；2+2+2=6 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Phys-AR](https://arxiv.org/html/2504.15932v1#S4) | 2025-04-23 | 按扩散时点构造视觉 token，再用属性代理训练；2+2+2=6 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [GUI Process Rewards](https://arxiv.org/html/2504.16073v1#S4) | 2025-04-23 | 过程分选择拟动作与实际失败重试分开；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [ReflectionFlow](https://arxiv.org/html/2504.16080v1#S4) | 2025-04-23 | 旧图条件化纠错与换提示、初始噪声分责；2+2+2=6 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [ICL Conformal](https://arxiv.org/html/2504.15722v1#S2) | 2025-04-23 | 非因果打分配交换性得到边际覆盖口径；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Private ICL](https://arxiv.org/html/2504.16000v1#S3) | 2025-04-23 | 明确训练 DP 对一个训练 prompt 的保护；2+1+2=5 | 标准完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Low-Rank Reward v3](https://arxiv.org/html/2407.04615v3) | 2025-04-23 | 重要修订：新增稀疏 reward 拟合误差对照，不重复评分 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [LiveXiv v3](https://arxiv.org/html/2410.10783v3) | 2025-04-23 | 重要修订：更正静态名次并补人工核集排序差，不重复评分 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Gradient Entanglement v2](https://arxiv.org/html/2410.13828v2) | 2025-04-23 | 重要修订：新增四基座、两个评价分割的绝对概率轨迹，不重复评分 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [NaturalBench v3](https://arxiv.org/html/2410.14669v3) | 2025-04-23 | 重要修订：同量表新增两个模型的对照，不重复评分 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [SWITCH v2](https://arxiv.org/html/2410.19503v2) | 2025-04-23 | 重要修订：新增蒸馏质量与相对训练时间对照，不重复评分 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |
| [Compression-Aware Memory Controller v3](https://arxiv.org/html/2503.18869v3) | 2025-04-23 | 重要修订：硬件模拟时钟、吞吐与面积纠错，不重复评分 | 深入完成 | 仅报告：受测边界或精确修订不改章节常设判据 |

[首批独立复核](../_sources/daily-20250424/INDEPENDENT.md)与[后批分项回执](../_sources/daily-20250424/INDEPENDENT_STAGE2.md)。LongMamba、π0.5 的首公开窗边界不列确定候选。

## 4. 证据与知识整合

### [D²MoE](https://arxiv.org/html/2504.15299v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#d2moe)。已有覆盖；已独立复核。

### [RAGDoll](https://arxiv.org/html/2504.15302v1)

[必要证据、评价反侧及 Books](../_sources/daily-20250424/EVIDENCE.md#ragdoll)。批间驻留与计算期间的异步预取分开；已融入 Ch56，并通过[实际写后](../_sources/daily-20250424/INDEPENDENT.md#ch56-ragdoll实际-post-通过)。

### [KeyDiff](https://arxiv.org/html/2504.15364v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#keydiff)。实际原始 keys 均值与理论松弛的单位向量均值已分开，独立回核通过，只报告。

### [LithOS](https://arxiv.org/html/2504.15465v1)

[必要证据、评价反侧及 Books](../_sources/daily-20250424/EVIDENCE.md#lithos)。TPC 借还限定在后续合法 launch；已融入 Ch63，并通过[实际写后](../_sources/daily-20250424/INDEPENDENT.md#ch63-lithos实际-post-通过)。

### [Adaptive Parallel Reasoning](https://arxiv.org/html/2504.15466v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#adaptive-parallel-reasoning)。仅报告；已独立复核。

### [Bigram Subnetworks](https://arxiv.org/html/2504.15471v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#bigram-subnetworks)。仅报告；已独立复核。

### [WALL-E 2.0](https://arxiv.org/html/2504.15785v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#wall-e-20)。仅报告；已独立复核。

### [StreamRL](https://arxiv.org/html/2504.15930v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#streamrl)。固定生成策略时提前消费样本、不提前更新 optimizer，已由 Ch31 承载。

### [LiveCC](https://arxiv.org/html/2504.16030v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#livecc)。同一模型版本参与生成与裁判的边界已独立回核，只报告。

### [MMInference](https://arxiv.org/html/2504.16083v1)

[必要证据、评价反侧及 Books](../_sources/daily-20250424/EVIDENCE.md#mminference)。布局与逻辑可见性的分责已写入 Ch43，并通过[独立实际写后复核](../_sources/daily-20250424/INDEPENDENT.md#ch43-实际-postch56-修订-prech63-局部重签)。

### [TTRL](https://arxiv.org/html/2504.16084v1)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#ttrl)。逐 benchmark 适配和跨题集检验分开，Ch33 已覆盖该边界。

### [OpenAI gpt-image-1 Images API](https://openai.com/index/image-generation-api/)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#openai-gpt-image-1-images-api)。仅报告；已独立复核。

### [TensorRT-LLM v0.20.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0)

[必要证据、评价反侧及 Books 比差](../_sources/daily-20250424/EVIDENCE.md#tensorrt-llm-v0200rc0)。仅报告；已独立复核。


[第二批完整证据与 Books 比差](../_sources/daily-20250424/BATCH2_EVIDENCE.md)、[固定版本作者差分](../_sources/daily-20250424/REPLACEMENTS.md)与[独立复核](../_sources/daily-20250424/INDEPENDENT_STAGE2.md)支持以下定点结论。

### [异构推理](https://arxiv.org/html/2504.15303v1#S3)

同一 8×V100 的 Llama-3-8B 在 24 req/s 对普通轮询有收益，但加权 RR 同负载吞吐最高；两机 V100+A800 的 14B 测法另算。不能把 profile 代每次真实完工或尾部 SLO。

### [LongPerceptualThoughts](https://arxiv.org/html/2504.15362v1#S3)

可核选项不验证解释因果；V* 在 SFT→再做 DPO 为 60.53→60.31，视觉和文字评测不并账。教师生成、筛选和后训练都要付费。

### [IV-Bench](https://arxiv.org/html/2504.15415v1#S4)

967 视频的 2,585 图文查询并非同数量独立场景。固定 32 帧时分辨率提高只改进部分模型；标注、视频读入和回归另计，不推通用分辨率。

### [Diffusion SAE](https://arxiv.org/html/2504.15473v1#S4)

所测 SD1.4 中间块的时点、条件支路和稀疏度会改变诊断；阶段间干预幅度不匹配，不能宣布不同阶段独占某功能。

### [Exponential Races](https://arxiv.org/html/2504.15475v1#S4)

共享随机性不改目标模拟；Tunstall 界随接受分布和 k，非实测速度且有限 k 受字母表影响。序列 drafting 下旧 GSD 可胜，校验与树成本另计。

### [IRPO](https://arxiv.org/html/2504.15477v1#S4.SS3)

可微代理的无偏梯度不代表缺失用户偏好无偏；推荐有 20 个候选、检索与 QA 各 10，NDCG 与 Recall 不代开放生成正确。

### [TOPIC](https://arxiv.org/html/2504.15517v1#S4)

RVT 1-shot 的 23.8→49.1 是跨阶段均值，最终为 25.3；真机 Table IX 比 SAM-E，不能混账。新任务仍需示教和适配，不授权实际执行。

### [Multilingual Benchmarking](https://arxiv.org/html/2504.15521v1#S5)

中文 CMMLU 正文 0.682 与同语 Table 2 MMLU/GlobalMMLU 的 0.473/0.487 人评相关不同，题目和任务人口不齐，不能辨翻译的因果贡献。

### [SPECI](https://arxiv.org/html/2504.15561v1#S4)

冻结旧技能槽不保证选择器和整套行为不忘；LIBERO 顺序、ER/PackNet 条件与结果口径不同，存储、回放和旧任务回归均计。

### [CaLE](https://arxiv.org/html/2504.15630v1#S4)

受控探针与实际特征放大/残差是不同干预，监督、无监督策略的选择权限不同；CounterFact 与独立 QA 不能互证，不定位一条事实所在层。

### [Embodied Moderation](https://arxiv.org/html/2504.15699v1#S5)

功能提示的见过指训练人口，不是推理时是否隐藏。同一 1B 例 FPR 0.0508/0.0834，局部分类时间不代真实感知和行动授权；不采用操作实施。

### [RePOPE](https://arxiv.org/html/2504.15707v1#S3)

共用的正问含 9.3% 错标和 13.8% 含糊，不能按三切片重复累加。模型答复不变，标签与分母变化能改 F1 排名，不能解释为模型改好。

### [Phys-AR](https://arxiv.org/html/2504.15932v1#S4)

Uniform OOD 的 VQGAN 无/有 RL 为 0.884/0.281，DDT 则 0.763/0.057。在人工合成的速度误差上配对，不代真实动力学、安全或可执行。

### [GUI Process Rewards](https://arxiv.org/html/2504.16073v1#S4)

静态 oracle 不是部署 scorer；动态 Integration 还含三次重试，Web Shopping 为 34.8、整组 71.6。不能把额外试次归过程模型，结果只限受控环境。

### [ReflectionFlow](https://arxiv.org/html/2504.16080v1#S4)

相同 width×depth 的 2×8 与 1×16，Overall 均 .78，位置 .57→.69、属性 .55→.51；生成和裁判次数不等实际预算或全指标必胜。

### [ICL Conformal](https://arxiv.org/html/2504.15722v1#S2)

该线性合成任务用预测区间而非参数置信；候选标签需构造扩展输入，只能批并行，网格仍有费用。域变化或破坏交换性时不授覆盖。

### [Private ICL](https://arxiv.org/html/2504.16000v1#S3)

保证限线性注意力、机制随机性与受限回归任务，所测 500 held-out 和重复轮次数不是同一人口。不能外推推理服务、请求或日志。

### [Low-Rank Reward v3](https://arxiv.org/html/2407.04615v3)

v2 已有一次 scorer 前向；v3 App.C.3 的拟合改善不保证任意候选排序和线上速度。训练、验证与读写均另计。

### [LiveXiv v3](https://arxiv.org/html/2410.10783v3)

表 5 并非新增；Idefics2 静态平均 12→13、LiveXiv 仍 12，表 6–7 添名次列。平均绝对差小不证明个体排序稳或训练没接触。

### [Gradient Entanglement v2](https://arxiv.org/html/2410.13828v2)

共享参数下 chosen/rejected 同向早已提出，新增 TL;DR/UltraFeedback 的跨基座轨迹，不是新损失或两种缓解方案的优越证明。

### [NaturalBench v3](https://arxiv.org/html/2410.14669v3)

G-Acc 新两行为 47.3/55.1，GPT-4o 39.6 与人类 92.1 未变。不改变成对图像构造，不用一项分数认定真实能力。

### [SWITCH v2](https://arxiv.org/html/2410.19503v2)

Table 5 时间以 GKD=1×，ROUGE-L 增益相对 KD，两个基准不互换；旧版已有教师介入机制，本次不支持线上加速。

### [Compression-Aware Memory Controller v3](https://arxiv.org/html/2503.18869v3)

固定 32 lanes，精确正文改 4 GHz/8 TB/s 为 2 GHz/2 TB/s，面积约 5.69 mm²；摘要元数据仍旧。新版功率列不自洽，不选数值、不作 GPU 实机结论。

## 5. 缺口与下一步

- 本窗无可执行待办。候选表及四处 Books 链接已修复并[定点复验](../_sources/daily-20250424/INDEPENDENT_STAGE2.md#整日非作者签收)；下列外部保留项仅按各自条件重开。
- 本窗终态保留项：LongMamba 的 ICLR/OpenReview 同核早稿未能定日，只在能证明实际公开的同期同核原件到达时重开；π0.5 的作者原档只证窗中已可见，不以窗口上界为首公开，定点等带时区的原始发布或当时可定日的同核正文。用户暂停的混元只有解除后才访问。
- Google Research Pubs、FAIR/DeepSeek/Z.ai Research、ERNIE、MiniMax 各自只在[来源记录](../_sources/daily-20250424/SOURCES.md#可复开处)的带日历史目录或具名正文恢复时重开。保留项均不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Mencius（Codex，本日非作者）

已对照首批及后批分项回执核对 36 项实际投影、三处 Books 写后回执及本窗来源停止边界。§3 的表格断行和四处 Books 链接均已修复，定点回核通过。V3 通过；[整日非作者签收](../_sources/daily-20250424/INDEPENDENT_STAGE2.md#整日非作者签收)覆盖实际已查范围，不包含 §5 隔离项。

结论：通过
