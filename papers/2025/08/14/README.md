# Daily Research — 2025-08-14

**规范：** V3
**窗口：** 2025-08-13 ～ 2025-08-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:05:26+08:00

## 1. 结论

8 月 13 日官方 CS 原榜含 415 项 New、50 项 Cross、270 项 Replacement，共 735 个不同 ID。报告收录 20 项 New 新贡献、4 项已有家族的实质版本差额；3 项写入书稿且独立写后通过，7 项已有具体覆盖，14 项仅报告。并行生成修改依赖图，稀疏 KV 修订修改历史中间状态，偏好目标改变两侧停止条件；三者有不同的正确性、成本和质量门槛。机构历史缺档不作为零事件或无遗漏依据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [8/7 原发布页](https://openai.com/index/gpt-5-system-card/)、[正式更新通知](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/openai-system-card-update-notice.pdf)与[8/13 版 PDF](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/openai-system-card-aug13.pdf)实取 | 受阻 | 可证出版方有更新；旧直接链接现为通知，目标 Wayback 仅定位到 8/23 后档，尚不能识别可采用的当日技术差额或严格 BJT 归属 |
| SRC-ANTHROPIC | [08-13 21:34 BJT Research 实档](https://web.archive.org/web/20250813133434id_/https://www.anthropic.com/research)正常取得，[原响应与检查](../_sources/daily-20250814/SOURCES_AND_TAIL.md#已实查的日期切片) | 受阻 | 归档壳未给目标日的逐条目录，须窗尾时间流或具名技术原件 |
| SRC-GOOGLE-AI | [官方 Research 八月博客](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/google-research-aug.html)的 8/14 条与 8/12 条夹目标日；[DeepMind Research](https://deepmind.google/research/)及[学术目录](https://research.google/pubs/)另查 | 受阻 | 所查月博客只签日期化切片；DeepMind 和 Google 学术逐日目录缺精确时窗档 |
| SRC-META-AI | [工程 AI Research p2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/ai-meta-engineering.html)已取；FAIR Publications 目标定位只返回 2026 后档 | 受阻 | 需本窗正式带日 FAIR/工程可核目录或具名原件，不以现代主题页代替 |
| SRC-QWEN | [官方博客原页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/qwen-blog.html)为 Qwen-Image-Edit 8/19 → Qwen-Image 8/4 | 已检查 | 本窗没有该可见切片的发布条目，不用博客判断所有提交或权重制品 |
| SRC-DEEPSEEK | [官方 API 记录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/deepseek-api.html)及[官方 Research News](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/deepseek-research.html)的所见正式条目均为 8/21 V3.1 → 5/28 R1 | 已检查 | 限实际公布的两条日期切片，不替全部研究或普通开发提交 |
| SRC-MOONSHOT | [官方 Kimi 平台 Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/kimi-blog.html)为 8/22 K2 提速 → 8/1 K2 高速版 | 已检查 | 限直接日期流；不签各 repo 普通提交或后台部署 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停；未请求任何入口或替代 | 受阻 | 仅在用户解除限制后重开 |
| SRC-ZAI | [Research 实取](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/zai-research.html)与[版本说明](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/zai-release.html)均无法复原 08-13 日期流，[具名边界](../_sources/daily-20250814/SOURCES_AND_TAIL.md#已实查的日期切片) | 受阻 | 只用本窗带日 Research/具名原件重开；08-11 模型发布不回填 |
| SRC-BYTEDANCE-SEED | [论文日期目录](../_sources/daily-20250814/seed-type1.json)与[英文 Blog](../_sources/daily-20250814/seed-type2.json)各首面 18 项跨窗；[M3-Agent 原条目](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/seed-m3-agent.html)标 8/13 | 已检查 | 只签两个目录可见段；[首公开冲突](../_sources/daily-20250814/SOURCES_AND_TAIL.md#两条具名时间冲突)隔离，不将浅层卡片日期、8/12 权重上传或次日公告互换 |
| SRC-BAIDU-ERNIE | [官方 Research 日期流](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/ernie-research.html)显式 8/14 技术报告 → 6/30 开源发布 | 已检查 | 此为官网主题切片；不借相邻的 8/14 报告或镜像说明填本窗 |
| SRC-XIAOMI-MIMO | [官方论文原表](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250814/mimo-home.html)为 MiMo-Audio 9/19 → MiMo-VL 6/4 | 已检查 | 限日期化论文列表，不替公司仓库代码历史 |
| SRC-MINIMAX | [正常 News 第 6 页](../_sources/daily-20250814/minimax-news-en-p6.json)为 8/22 → 8/11 → 8/5（按原 UTC 字段转换 BJT）；中英技术与 Agent Tech 是不同流 | 受阻 | News 已夹窗，但只是新闻目录；中英技术与 Agent Tech 需带日历史或具名原件 |
| SRC-ARXIV | [当日原榜](../_sources/daily-20250814/arxiv-cs-20250813-official.html)和[独立原类、主题尾批、代表排除、具名版本核对](../_sources/daily-20250814/REVIEW_HUME.md) | 已检查 | 仅指定分类范围和可确认的相关主题，并非 735 篇逐项证据复核；无 Catchup |

按需来源仅定点检查具名 ACL 早稿及 AIES 发表线索：ACL 的版本身份与同核心已核，AIES 原入口拒绝后停止，不扩扫会议。精确 arXiv v1 支持本日报采用的范围，不借发表页面添加机制或回填日期。

## 3. 候选与判断

首批、主题后批及具名修订的独立回执见 [同日复核](../_sources/daily-20250814/REVIEW_HUME.md)。候选及相应判断已通过整日独立验收。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Adapter Caching](https://arxiv.org/abs/2508.08343v1) | 2025-08-13 | 按工作负载拟合单节点 adapter 放置和饥饿约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 的分档、驻留、负载估计与尾延迟分账；本项为单节点拟合的反侧 |
| [Rich Morphology Tokenization](https://arxiv.org/abs/2508.08424v1) | 2025-08-13 | 对照切分算法与形态对齐对下游语法任务的不同影响；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 多语言分词](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平)已有切分代理和任务质量分责 |
| [Packing-Prefetch](https://arxiv.org/abs/2508.08457v1) | 2025-08-13 | 请求打包、KV 预取与较大片上暂存协同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 的实际缓冲、有效带宽与重叠窗口；此处是 TPU-like 仿真例 |
| [Apple Silicon Profiling](https://arxiv.org/abs/2508.08531v1) | 2025-08-13 | 把位宽的质量/容量选择与反量化实际资源瓶颈分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md) 的位宽、解包与消费者路径；端侧台架留作实例 |
| [ASPD](https://arxiv.org/abs/2508.08895v1) | 2025-08-13 | 找出可并行的生成分支，运行时在串行和并行模式间切换；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-DECODE` [Ch44 分支的可见依赖](../../../../books/part-05-inference-system/44-decode.md#为什么不能并行写出未来-token)，独立写后通过 |
| [RetroAttention](https://arxiv.org/abs/2508.09001v1) | 2025-08-13 | 为稀疏 KV 读取增加对已有近似 attention 输出的后续校正；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 历史近似状态校正](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)，独立写后通过 |
| [Beyond Ordinal Preferences](https://arxiv.org/html/2508.08486v1#S4) | 2025-08-13 | 同题排序观测不能自动确定跨题强度，给出无法从序数信息识别整体模型排序的反例；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#输入证据长背景与可更换的评分资产)已定义题内顺序与跨题强度不可互代 |
| [Steerable Pluralism](https://arxiv.org/html/2508.08509v1#S4.SS1) | 2025-08-13 | 同组按属性比较再向显式目标选样，区分评估规则和响应选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：构造目标与有限候选不能批准对真实个人偏好投放 |
| [MinionsLLM](https://arxiv.org/html/2508.08283v1#S5) | 2025-08-13 | 区分结构/动作校验和模拟环境指标筛选；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#synthetic-environment-必须先证明可执行再用于训练)已把结构、语义和可行性分开验证，保此反例 |
| [APO-hinge-zero](https://arxiv.org/html/2508.08466v1#S3.SS2) | 2025-08-13 | 分别截断偏好样本两侧的更新压力，不是只截 pair margin；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-DPO` [Ch34 两侧阈值](../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事)，独立写后通过 |
| [DocThinker](https://arxiv.org/html/2508.08589v1#S4.SS2) | 2025-08-13 | 对答案、区域读出和问题改写分别给监督；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#辅助几何监督不替代任务使用证据)已区分辅助几何读出与答案因果证据 |
| [Dynamic Rank Adjustment](https://arxiv.org/html/2508.08625v1#S4.SS3) | 2025-08-13 | 把全秩阶段的成本与低秩持续训练的更新面分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：全秩阶段效果与成本依赖不同阶段顺序；小型受测窄设置不足以指导 LLM 切换策略 |
| [AdaPT](https://arxiv.org/html/2508.08635v1#S3) | 2025-08-13 | 扩展分类词表和局部更新原权重是不同决策；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类输入/标签接口的受限实验，未显示稳定替代固定词表或低秩适配 |
| [Reasoning/Code 分工](https://arxiv.org/html/2508.08882v1#S5) | 2025-08-13 | 对比一体生成与分角色接口下的数学输出验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：精确 v1 完整 RL 尚未验证，过程代理和部分型号归属不够支撑角色分工的普适因果 |
| [MSQ](https://arxiv.org/html/2508.08991v1#S5) | 2025-08-13 | 将运动表示的时间与空间尺度分配给不同粒度的读口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：现有重建与编辑比较不能分离码率、数据和模型因素，不据此改变分配原则 |
| [READER](https://arxiv.org/html/2508.09072v1#S4.SS5) | 2025-08-13 | 让检索分支补现有神经草拟树，单列大批下 KV 写入代价；2+2+2=6 | 标准完成 | 仅报告：Ch48 已明确多来源候选、独立 target commit 和 batch 验证代价；本文重排只作具体工作负载佐证 |
| [SARM](https://arxiv.org/html/2508.08746v1) | 2025-08-13 | 区分序列和逐 token 的稀疏读出，以诊断奖励头信号；2+1+2=5 | 标准完成 | 仅报告：单基准得分及稀疏读出未支撑真实人偏好、解释忠实性或安全 |
| [AME](https://arxiv.org/html/2508.08644v1#S3.SS2) | 2025-08-13 | 先对齐视觉/语言的蒸馏表示，再比较约束目标；2+1+2=5 | 标准完成 | 仅报告：独立投影的窄视觉人口消融不能证明独立熵项、通用 VLM 或部署净收益 |
| [ReLSum](https://arxiv.org/html/2508.08404v1) | 2025-08-13 | 把排序所需压缩前移到文档侧、可预生成，并转用下游反馈训练；2+2+2=6 | 标准完成 | 仅报告：排序人口及线上业务对照不等证据质量或可移植部署优越 |
| [Selective KV-Cache Sharing](https://arxiv.org/html/2508.08438v1) | 2025-08-13 | 按隔离风险决定缓存是否可共享，显式计漏判和误判；2+2+2=6 | 标准完成 | 仅报告：保密责任仍由租户隔离合同承担，局部防御台架不能批准动态放宽边界 |
| [Echo v3](https://arxiv.org/html/2508.05387v3#S3) | 2025-08-13 | 补异构 rollouts 的 Qwen3-30B-A3B 受测点，不改同步协议；重要修订，不重复评分 | 深入完成 | 仅报告：受限的版本差额，不替换 Books 已有原理和通用验收 |
| [Dynamic Mask Sparse Attention v2](https://arxiv.org/html/2508.02124v2#S6) | 2025-08-13 | 补 kernel 参考端口径与头部分模式图；重要修订，不重复评分 | 深入完成 | 仅报告：受限的版本差额，不替换 Books 已有原理和通用验收 |
| [MixRAG v2](https://arxiv.org/html/2504.09554v2#S4.SS2) | 2025-08-13 | 新增同一读者使用不同检索器 Top-1 的任务对照；重要修订，不重复评分 | 深入完成 | 仅报告：受限的评价协议新增，Ch76 的责任和回退不变 |
| [RAGtifier v2](https://arxiv.org/html/2506.14412v2#S4.SS4) | 2025-08-13 | 新增扩检与重排的证据保留/投入上下文对照；重要修订，不重复评分 | 深入完成 | 仅报告：受限的评价协议新增，Ch76 的责任和回退不变 |

## 4. 证据与知识整合

### [Adapter Caching](https://arxiv.org/abs/2508.08343v1)

New #54，v1 §§IV–VII、Eq. 1/Table I。先测每步调度、载入和 adapter 算子成本，再拟合单节点不同 rank、到达率、上下行长度和显存 slot；所称避免 starvation 是可服务 token 吞吐追上给定负载的模型判据，不是逐租户 P99。ShareGPT 采样、rank 8/16 或 8/16/32、8–384 个 slot 的一小时复放中，Table I 的 throughput SMAPE 在两种粒度和两模型为 2.25–5.08%，TTFT 却为 17.44–18.95%；右侧放置估计是另一对照，不从左侧吞吐误差推 P99 或最优放置保证。profile、冷换入和状态空间开销都计费，结论不能扩展到多副本。Ch56 已有驻留策略与可观测请求负载分责，只保这个模拟适用反例。

### [Packing-Prefetch](https://arxiv.org/abs/2508.08457v1)

New #86，v1 §§III–V、Table I/Fig. 5。在同节点把新请求 prefill 和另一请求 decode 放在同一执行窗口，用前者未用完的 HBM 带宽预取后者 KV；额外片上空间用于暂存，不等原芯片容量。Llama3.1-8B FP16、TPUv6e-like、80 MB 基础缓冲再加 512 MB，在 2,048 prefill/128K 已缓存位置的极端点，相对串行的 decode 为 8.06×，packing-only 为 1.41×；1.83× 的阶段整体倍率来自另一个 512/16K 点，不能拼成同一测量。少 prefill 或更长 KV 的可重叠余量不足，预取不能掩完搬运。证据是定制 Timeloop、模拟额外 BEOL 容量，不是 TPU/BEOL 实机或生产时延；Ch54 已写预取的窗口、带宽和真实目标缓冲。

### [Apple Silicon Profiling](https://arxiv.org/abs/2508.08531v1)

New #123，v1 §§3–5、Figs. 12–18。统一内存的容量让大权重有可驻留配置；不同格式仍分别走加载、解包、码本 lookup 或原生算术。M2 Ultra 的 Llama 70B 单块与整模型 profile 分开；Figs. 13–14 的 14 种配置是该 profile 的子集，不是全部硬件/量化格。测得 FP16 在所报 prefill 有较低延迟，而低位 decode 可能省权重带宽、也可能让解包及标量操作成为主成本。IQ1_M 的 26.29% shader wait 对 IQ3_S 的 19.24% 是两个不同格式的局部观察，不能全归位宽或推广所有 MLX/Metal 版本。Ch44 已有真实 kernel 消费路径与完整 decode 验收；保这一具体台架的反侧，不宣称任意低位或跨平台性价比。

### [ASPD](https://arxiv.org/abs/2508.08895v1)

New #298，v1 §§3.2–3.3、4.1–4.3、Table 1。适配训练提供何时分叉和合流的监督，分支内还是自回归，分支共享主前缀、彼此不可见；同一生成时刻可共享位置 ID，合流后主序列按完整展开的顺序继续。不是由旧目标模型验收多 token 后保持原分布的 exact speculation。Table 1 Vicuna-7B 的逐项比较中，顺序适配和 ASPD 均分 7.70/7.74，但 Generic 9.20/8.80；Qwen2.5-7B-Instruct 两臂均分 9.11/9.03。不同工作负载可并行分支比例不同，适配、候选结构和测评预算不可省；不把峰值倍率或有近似均分写成等分布或端到端保证。 同论文 §4.5.3/Table 8 还把共享位置后直接续接（7.64 分、104.21 TPS）与按顺序重排后重做 Prefill（7.29、95.24 TPS）分开；这是书稿所需的合流费用反侧，不证明任意 join 都能复用 KV。

### [RetroAttention](https://arxiv.org/abs/2508.09001v1)

New #351，v1 §§3.3–3.5、4/Figs. 5–6。历史位置的近似输出保留在短窗；后续已经取回的 KV 页若填补此前未覆盖内容，就结合掩码更新早先的中间输出、重投影写回后层 KV。已发 token 不重写，也不是原逐位置计算的等价实现。相同相对 KV 取页预算下，相对 Quest 报告的额外内存流量为 CSQA 3.0%、MMLU 1.6%、GSM8K 2.0%（各任务平均）；Fig. 6 在 A100 80GB、batch 8、取页比例 0.15、1,024 decode steps 的平均口径下，窗宽 2 额外小于 1 ms/token、窗宽 8 约 2 ms，不签生产尾延迟。历史输出、查掩码、重投影和写回均占资源，有效暴露增加不能拿来改物理显存口径。 App A 的关键限制是同一历史位置的 Query 随重投影而变化，因此不同更新时刻的部分结果不能按同一个 Query 的精确合并来解释；Table 2 的 GPQA-D 仍同为 33.6，不保证质量全面上升。

### [Rich Morphology Tokenization](https://arxiv.org/abs/2508.08424v1)

New #74，[精确 v1 PDF](https://arxiv.org/pdf/2508.08424v1) §§2–4、Table 3/Fig. 1。将 BPE/Unigram 的选择同形态分析器预切分分开，在 Telugu、Hindi、English 上按受测词表训练、再监督适配与评估。Telugu 8,192 词表的总体均值，普通 BPE 为 66.40，Morfessor+BPE 为 68.16，普通 Unigram 73.32；相同档 Unigram 的相似任务平均 62.22，未超过前两者的 63.28/63.39，不能由总体判所有任务都更好。语法指标与形态对齐只有有限相关，token 数与熵不能替代留出任务。重拟合分词器并重训模型是独立代价，不能把小型语言模型/任务选择签成跨语种通则。Ch11 的逐语种诊断和语义质量分验已覆盖这项原则。

### [Beyond Ordinal Preferences](https://arxiv.org/html/2508.08486v1#S4)

New #98，v1 §§3–6/Theorem 4.1。只给同题哪条回答较好，仍可能存在两套效用，把每题的胜负都保住，却令总效用最优的模型相反；结论受模型可行集和只观察同题顺序的条件限制，不等“序数方法无效”。作者在有限标注预算下另测跨题支付意愿，五位人类标注者对超过 25,000 个题目/答案对提供此信号，工作量增幅是作者记述的主观估计。留出 MSE 衡量拟合该代理，不是证明真实跨人效用已统一；不同题的收益分布、标注尺度稳定性与总预算须单列。只保数学可识别性和实验协议，不采具体高风险示例或选用该代理作发布门槛。

### [Steerable Pluralism](https://arxiv.org/html/2508.08509v1#S4.SS1)

New #114，v1 §§4.1、5.1、5.3/Tables 1–2、附录 Table 9。对同组候选同时按指定属性评分，比较与用户提交的显式目标向量的距离；独立逐答案打分、无少样本的相对打分、含少样本的相对打分分开。在 HelpSteer2 与 MIC 的 Table 1 中采取贪心，报告的是离构造目标更近的模型选项比例，同距项不入分母；Table 2 中 MIC/Llama3B 将少样本加到直接提示，均值反从 50.1 到 49.4。每属性调用、候选生成、示例数据和回归都计费。只报告可控属性选择的受限价值，不由构造目标推断真实个人偏好、临床决策或无额外成本。

### [MinionsLLM](https://arxiv.org/html/2508.08283v1#S5)

New #21，v1 §§3.4–5、Tables 2–3。两路都从受语法约束的树开始，A 随机填充可用动作，B 由 LLM 提案后验结构；填充后另可按模拟环境指标筛样。受测采用最小有意义指标，不能把 B 相对 A 的差异归因给独立的模拟筛选。按 Gemma 3 的 1B/4B/12B 三档统计，基础组、A、B 的语法合法率均值为 39.5%、85.2%、92.6%；但 Table 3 两个复杂任务仍有后段完成指标始终为零。语法及动作表检查不能替整个任务成功；为每个环境准备状态、指标、模拟采样和训练样本的成本也不会消失。只取良性模拟和验收顺序，不推真实环境控制或泛化。

### [APO-hinge-zero](https://arxiv.org/html/2508.08466v1#S3.SS2)

New #90，v1 §§3.2、4.1/Table 1、5.1–5.2。在固定 reference 的两个 log-ratio 坐标上分别施加 hinge，一侧过阈不意味着另一侧也停止；§5.2 的整对 margin 解释不能代替 Eq. 11。同一 Qwen2.5-0.5B-Instruct、805 题 AlpacaEval 1.0 与评价设置下，从 APO 换到 APO-hinge-zero，原胜率、长度控制胜率分别增加 2.00、1.39 个百分点；Margin-Sigmoid 的对应两项却低于基础 Instruct。不同任务的得失并不一致，也未用长度分桶的两侧有效梯度率把因果解释测出来。阈值与系数调参、固定评价器与独立回归均有成本，不能据此批准任一 hinge 在未知数据上更好。 书稿只采 Eq. 11 按侧的停止规则：固定同一个 reference，两个分数组合即使有同样的 pair margin，也可能一组留一侧梯度、另一组两侧同时停止。此处不复制原文不一致的 β 数乘，也不是一般训练早停标准。

### [DocThinker](https://arxiv.org/html/2508.08589v1#S4.SS2)

New #153，v1 §§3、4.2/Table 3（正文实验表）。DocThinker-7B 在 1536²、4data4k 设置下分别移除区域 IoU 和改写奖励：InfoQA 为全量 0.689、去 IoU 0.637、去改写 0.658；TextVQA 的顺序为 0.827、0.803、0.772。保同输入设置的不同影响，不把跨任务性能合成统一效应。框和问题改写需要专门标注或评价，几何对齐与最终质量须分开检查；消融未证明单个答案真的因果使用了所报区域。不延伸到特定产业的使用资格。

### [Dynamic Rank Adjustment](https://arxiv.org/html/2508.08625v1#S4.SS3)

New #169，v1 §§4–5/Table 4。用低秩更新控制每步预算，但在部分期间切换至全秩更新基座，再返回低秩；不是冻结原权重后扩一个 adapter。论文在 DeBERTaV3-base/GLUE 微调时将全秩阶段放在前面，与从头训练日程分开。表中 Dynamic Rank (SVD) 平均 0.8714、AdaLoRA 0.8564，但作者的 Comp. 指标（训练期间可训练参数的平均比例）分别是 0.115 和 0.017，不能说以 AdaLoRA 的费用达到近全量结果，也非计量过的 GPU 加速。全秩阶段状态、分解和切回都有账；没有大生成模型同配置证据。

### [AdaPT](https://arxiv.org/html/2508.08635v1#S3)

New #175，v1 §§3–4、Figs. 3–4。给任务增加可训练的词项及其 embedding，同时只微调被选中的原参数；不是加一个低秩旁路，也不能据论文另处的成本表述写成无新增词项。Fig. 3 比较有无新增任务词项，图中任务收益并不齐整。Fig. 4 在 BERT-large、单 A100、batch 5、5,000 样本的设置中，作者对五个分类数据集平均所报纯微调 0.96 分钟、AdaPT 0.97 分钟是其分类实验中的推理测量，不等训练或在线生成速度。词表身份、扩展 embedding、选择原坐标和实际额外 token 都须记账，不能从可训练比例直接推出部署净省。

### [Reasoning/Code 分工](https://arxiv.org/html/2508.08882v1#S5)

New #293，v1 §§3、5。作者先比较一体推理/代码设置的过程指标，再提出分开的推理、代码接口。§5 定性报告双角色模仿学习在受测数学题的最终答案和中间指标较好，并明确完整 RL 仍在进行。§3 的装置说明和结果段对同基座分别写 3B 与 7B，不能拿来做匹配模型因果比较，critic 判的过程指标也不是独立真值。角色多出的生成、交接和单独失败模式没有被结果消除；只保良性数学输出评价的接口假设，不采执行示例、复现步骤或大范围泛化。

### [MSQ](https://arxiv.org/html/2508.08991v1#S5)

New #346，v1 §§5.1–5.2、Tables 1–2、App C.4。时空尺度有各自的离散表示，不同粒度可组合并交共享解码器；因此重建、编辑、源动作保真和目标动作控制需不同读数。MotionFix 同有源输入下，Ours 与 TMED 的 target R@1 为 68.18 和 62.90；该 retrieval 指标不证明各部位忠实，也不控制两模型码率、代码簿容量和全部训练预算。附录的尺度选择不是对任意任务都能继续边际改善；多尺度量化、额外 token 与第二阶段预测代价均须计入。只留普通时空表示分析，不推物理执行或身份复现。

### [READER](https://arxiv.org/html/2508.09072v1#S4.SS5)

New #384，v1 §§4.3–4.5/Table 3。检索以固定树形的单枝或加深一枝补神经候选，由目标统一验收；不重训是复用已有草拟器而非不花建库和搜索费。较长的已通过分支与短分支并批会多写填充，作者另重排 KV 以减少冗余移动，这是后端处理的额外费用，不等模型接受更长。Table 3 对同一目标比较草拟器，受测为 greedy、每测试集一次；以 Llama3.1-8B/EAGLE-3、GSM 为例，batch 8 的 EAGLE-3／READER 相对 AR 为 4.35×／4.92×，batch 32 为 3.42×／3.99×；各工作负载不能拼。不从峰值倍率推目标分布、随机采样或线上 SLO。

### [SARM](https://arxiv.org/html/2508.08746v1)

New #232，v1 奖励头方法与 RewardBench 2 Table 2。用序列级状态的稀疏读出供奖励评分，而不是由单 token 可解释直接承诺序列偏好。受测 4+0.2B 设置中，同参数随机层为 68.4、token 级稀疏预训 71.5、序列级 73.6（Overall）；Safety 子项从 token 级 92.9 到序列级 91.3，是不同方向。稀疏编码预训、解释评估与持出打分都有额外费用；不给解释真实性、因果或安全保证，不取操纵与复现材料。

### [AME](https://arxiv.org/html/2508.08644v1#S3.SS2)

New #179，v1 §§3.2–3.3、Table 4。少数据视觉分类蒸馏时保留 teacher/student 对齐的基本监督，再用两路重组表示上的熵约束处理边界样本；不把未对齐的低熵当类可分。Table 4 的切换对象是可学习投影，11 数据集 Base/New 的调和均值由 79.68 到 80.19，单数据集差额更大，不能由该表隔离熵项、解释所有数据收益或证明不确定性校准。投影、额外样本表示与 teacher/student forward 须计费，应用只限所测视觉迁移。

### [ReLSum](https://arxiv.org/html/2508.08404v1)

New #71，v1 方法、Tables 3–4。长文档不随每次排序直接送给 cross-encoder；训练摘要服务于下游查询相关排序，较短表述可预生成作为可复用文档资产，具体刷新未披露，和在线对单查询重新摘要不同。同 Table 3 的 None 对照，GRPO 的 NDCG@5 在 Golden-full/tail 增加 0.80%/1.03%；14 天线上 A/B 中 Units +0.34%、Orders +0.26% 的报告 p 值均小于 .05，GMV、Converted Visits 不能作同档证据，不合并为统一业务改进或通用证据回归。原文确认生产排序对照，但索引刷新、训练/推理摘要、固定 ranker、召回、敏感查询与长尾质量都需另外计量，不能从排序或业务读数推生成服务延迟。

### [Selective KV-Cache Sharing](https://arxiv.org/html/2508.08438v1)

New #79，仅精确 v1 防御策略与性能/限制段。比较全共享、每用户隔离及按敏感度约束共享：误判会减少可复用状态，漏判会让本不应共享的状态进入共享域；后置检测不能逆转已暴露阶段，不能替严格命名空间和授权。Fig. 12 在固定 16 RPS 下，相对 Cache Partitioning 的受测 token 吞吐为 1.36×–2.66×；这是受测实现与请求切片，不代表不同租户人口或长短请求的服务尾延迟。检测、隔离增加的 miss、存储和审核都须记账；证据不支持在未知输入上安全放松隔离。仅收防护和验收边界，不取攻击行为、样例或复现。

### [Echo v3](https://arxiv.org/html/2508.05387v3#S3)

Replacement #652，对照 [v2 §3](https://arxiv.org/html/2508.05387v2#S3)。v3 Table 1 新增 Qwen3-30B-A3B-Thinking-2507 的 Sokoban 基座 72.75% 和 Echo(GRPO) 82.20%，是同基座训练前后的受测质量，不是同 MoE 的 co-located Verl 结果。原有 Fig. 2 收敛曲线未新增该档；文中系统实验使用 Sequential，不能把该质量差额贷给异步。因此只留异构执行的一个新受测模型点；权重交接、等待、版本年龄、实际时延和端到端净成本均需独立对照。

### [Dynamic Mask Sparse Attention v2](https://arxiv.org/html/2508.02124v2#S6)

Replacement #641，与 [v1](https://arxiv.org/html/2508.02124v1#S6) 定点对读。v2 Table 2 补按场景选择 SDPA backend 的说明，不填未披露的具体后端，也不当新增 RTX 4090 kernel 时间。§6/Fig. 8 新增头部覆盖位置的现象描述，这是受测位置/可视化，不等跨输入稳定分工、可删除性或因果消融。Qwen3-1.7B 架构训练、kernel 比较与头部图不能互代，不另采新模型、线上速度或通用机制结论。

### [MixRAG v2](https://arxiv.org/html/2504.09554v2#S4.SS2)

Replacement #567，定点对读 [v1 §5.3/Tables 3–4](https://arxiv.org/html/2504.09554v1#S5.SS3) 与 v2 §4.2/Table 1。旧 v1 的检索对照已经存在，QA 使用真值文档，不代表检索入口传错时的结果。v2 将不同检索器的实际 Top-1 交同一 RECAP；Table Retrieval／MixRAG 的 Hit@1 为 0.3705／0.5410，对应端到任务的答案 EM 为 0.2541／0.3228；另一个 0.3238 属 Table 3 消融。此证据更贴近真实消费，但不单证表示转换的因果，不比较生产成本或跨版本提升。表资产、重排、解码与证据回归都要验，Ch76 的检索与答案分责不变。

### [RAGtifier v2](https://arxiv.org/html/2506.14412v2#S4.SS4)

Replacement #610，定点对读 [v1 §4.4](https://arxiv.org/html/2506.14412v1#S4.SS4)。向量扩检再重排、原答案评测不是 v2 新增。v2 Fig. 3 在 DataMorgana、Falcon-3-10B 约能放 50 份文档的设定，Pinecone@50 的 gold-document 比例 76.2%，Pinecone@80 后 BGE 重排保 20 份时为 76.7%。消耗更少 reader 文档不等检索/重排更快，证据是否在内也不是答案正确率；保这个容量切片，不能推出通用 K、同延迟或净服务成本下降。

## 5. 缺口与下一步

四条修订分别保新增模型点、对照端身份/局部可视化、下游检索端到任务接口、重排后证据保留。三处 Books 实际写入均已独立核验；两条 RAG 修订及完整日报也已通过独立日级验收。普通排除与明确撤回、诚信告警或同核心旧稿分列，未把普通待办归外部。

需保留两条独立日期事实：[OpenAI 卡片更新、Seed M3-Agent](../_sources/daily-20250814/SOURCES_AND_TAIL.md#两条具名时间冲突)。前者有官方更新但缺旧版差额，后者 8/13 目录标签与 8/14 arXiv 公告并存，先不拿它们作为本窗正证；只有定日旧稿或可证实质差额时重开。两条正式撤回按 [具名版本](../_sources/daily-20250814/SOURCES_AND_TAIL.md#撤回与精确尾批)排除，不评分、不入书。

**本窗终态保留项。** OpenAI 旧版差额、Anthropic 历史 Research、Google 学术/DeepMind 日期化目录、Meta FAIR、Z.ai Research、MiniMax 技术流与 Seed M3-Agent 首公开冲突均受已定位的日期或原件缺口限制。腾讯混元仍按用户要求停查，零请求。具体[定点重开条件](../_sources/daily-20250814/REVIEW_HUME.md#08-14-机构外缺独立停止条件)与[具名原件要求](../_sources/daily-20250814/SOURCES_AND_TAIL.md#两条具名时间冲突)逐项列出；这些保留不用于正面证据、不进入 Books、不支持无遗漏断言，不代表这些来源没有发布。

## 6. 复核

复核者：Hume（独立准入、证据、修订、三处 Books 写后和整日日级）
结论：通过

[首批准入](../_sources/daily-20250814/ENTRY_HUME.md)、[各批独立证据及实际写后复核](../_sources/daily-20250814/REVIEW_HUME.md)已存；该回执区分代表抽检、外部停止和当天所有实际采用项，[整日验收](../_sources/daily-20250814/REVIEW_HUME.md#L195)确认无未处理的本窗具名必要项，外部缺口保留，不主张全部来源无遗漏。
