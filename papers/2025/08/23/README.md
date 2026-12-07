# Daily Research — 2025-08-23

**规范：** V3
**窗口：** 2025-08-22 ～ 2025-08-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T19:06:09+08:00

## 1. 结论

独立 DAY 已通过。官方 CS 公告 395 New／55 Cross／275 Replacement（725 个唯一 ID，只是原始分母）；采用 21 项，原 17 项与补查四项的证据和处置均已独立复核。15 项仅报告，三项已有覆盖（StreamMem、IPIGuard 的权限分责、SDGO 的防御验收口径），三项实际整合（SparK、DeepConf、SparseLoCo，写后复核通过）。MuSeD 为当窗重要修订，不重复评分；ERNIE #1165 是恢复纠错，不重评模型；Meta DeepConf 与 arXiv 同家族，只计一次。隔离的外部缺口不计为已覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 08-18 实取 Research index；API changelog 无具名当窗线索；现行 ChatGPT 历史栏列 08-22 项目记忆。 | 受阻 | 研究目录不能夹窗，项目记忆缺可归 BJT 的同期官方首公开证据。 |
| SRC-ANTHROPIC | Research 原快照仅壳；08-22 BJT 03:50 Newsroom 原档的教育/合作两条，原页展示和元数据均标 08-21；不把午夜规范字段当首时。 | 受阻 | 只确认具名公告身份；待有实条目的晚窗 Research/Alignment 正式档。 |
| SRC-GOOGLE-AI | Research Blog 月档夹窗，DeepMind 08-22 11:41 快照实读第 1 页；08-20 Publications 无日期栏；Indaba 议程是领域活动样本。 | 受阻 | DeepMind 午后及 Google 学术目录未闭，不由 Blog 或活动议程替代。 |
| SRC-META-AI | FAIR 论文目录及 DeepConf 与 #164 去重；Engineering 公开日期查询当窗为空，08-15 至 08-28 对照实取一条、1 页。 | 已检查 | 止于这两个官方子流；不由此声称全 Meta 研发/专题制品零发布。 |
| SRC-QWEN | Model Studio 中国站确认 08-22 `qwen-mt-image` / `qwen-deep-research` 服务公告；窗前 08-18 Blog 原档已有文本 `qwen-mt-turbo`，不混为同一接口。 | 受阻 | 后续 Deep Research 文档不回填当日 API 及技术机制；窗前目录不代本日。 |
| SRC-DEEPSEEK | API 更新日志夹点 08-21／09-22，V3.1 官宣在 08-21；08-22 主分支固定差分只改 README/示意。 | 已检查 | 日志与具名制品的窄范围；不声称本窗 parser、权重、API 消费改动。 |
| SRC-MOONSHOT | 官方 Blog 夹窗；实读 08-22 K2 Turbo 提速公告与 Kimi-K2 默认分支当窗空列表。 | 已检查 | 提速公告只有厂商速度口径；不以单仓代所有研究制品。 |
| SRC-TENCENT-HUNYUAN | 按用户要求全渠道停查。 | 受阻 | 无访问、无覆盖、不找替代。 |
| SRC-ZAI | Research 首段最旧 12-09；GLM-4.5 仓日期查询为空，两张 GLM-4.5/4.5V 卡主分支历史实取无当窗提交。 | 受阻 | 历史 Research/发布未恢复到当窗；具名卡与仓不代目录。 |
| SRC-BYTEDANCE-SEED | 官方英文论文/Blog 各 18 条日期夹窗；Seed-OSS 官博属前窗，窗内固定提交是许可证文件/文案和图片链接。 | 已检查 | 两个有界子流加具名模型制品，不概括全部仓库。 |
| SRC-BAIDU-ERNIE | 英文 Research 19 条夹窗；`develop` 具名 #1164 YAML、#1165 恢复纠错的合并和差分均已取得。 | 已检查 | #1165 仅核受影响的恢复边界，未验证实跑；旧中文 Blog 导向 2026 首页。 |
| SRC-XIAOMI-MIMO | 当前论文目录八个无日期名目；两张 2508 卡主分支均无当窗提交，最邻近前件同属 08-21。 | 受阻 | 具名仓／模型卡不代历史机构发布目录；待同期公告或具名原件。 |
| SRC-MINIMAX | 中文研究 01-15／10-27、具名 07-16 公告；M1 默认分支当窗空列表，官方 Hub 名录所见 10 月前制品不落本窗。 | 受阻 | 中文 News 仅壳、旧 Agent 工程导向现站；待当时正文或固定发布制品。 |
| SRC-ARXIV | [当日官方 CS 原榜](https://web.archive.org/web/20250822115302id_/https://arxiv.org/list/cs/new) 395/55/275；榜单、补查四项、普通排除分层及 #655 官方 v4 撤回状态已由[独立 DAY](../_sources/daily-20250823/INDEPENDENT_DAY_20261123.md)复核。[作者分层](../_sources/daily-20250823/DAY_PACKET_20261123.md#普通排除分层与实际样本)记录 18 个 arXiv 普通样本。 | 已检查 | 限具名信号和有界抽样，不宣称 725 条均已逐篇审阅；#67 早版依 OpenReview 行隔离。 |
| SRC-OPENREVIEW | 由 New #67 同题早版触发；官方会期和作者同题链接实见。 | 受阻 | 具名 forum 返回验证页，停查；不由会期补最早公开日。 |
| 表外：[RISC-V峰会](https://riscv-europe.org/summit/2025/presentations) | #1 同题摘要的机制、对照已见于 5 月官方原件。 | 已检查 | 只查具名早版，不扫峰会。 |
| 表外：[IEEE](https://ieeexplore.ieee.org/document/11254640) | #219 会期、正式 IEEE 归档和 arXiv 公告分开。 | 已检查 | 只核具名记录，不扫会议。 |
| 表外：[NeMo-Skills](https://api.github.com/repos/NVIDIA-NeMo/Skills/pulls/718) | 教程页签 08-22，具名 PR 打开与合并都在 BJT 本窗后。 | 已检查 | 只作日期去重；未见当窗公开原件，不作模型发布归属。 |

机构已取得原件、隔离范围和精确重开条件见[来源终态](../_sources/daily-20250823/SOURCES.md#机构终态与重开条件)；不把有界检查写成机构全域覆盖。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [#64 Shifted Speculative Sampling v1](https://arxiv.org/abs/2508.15044v1) | 2025-08-22 | 换目标分布时须同时换接受和拒绝补项；2+2+2=6。 | 标准完成 | 仅报告：Ch48 候选对照；实际跨基座倾斜关系未证成。 |
| [#137 SparK v1](https://arxiv.org/abs/2508.15212v1) | 2025-08-22 | 保留 token 历史而压 K 通道，以统计近似缺项；2+2+2=6。 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 统计补值](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#spark-key-channel-reconstruction)，[实际 POST](../_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)通过。 |
| [#164 Deep Think with Confidence v1](https://arxiv.org/abs/2508.15260v1) | 2025-08-22 | 分开完整投票、在线挑样及早停；2+2+2=6。 | 深入完成 | 整合：`INFER-DECODE` [Ch44 单轨迹筛门](../../../../books/part-05-inference-system/44-decode.md#deepconf-trace-admission)，[实际 POST](../_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)通过。 |
| [#219 CM-ASD v1](https://arxiv.org/abs/2508.15371v1) | 2025-08-22 | 置信同时调候选窗口和近似核验门；2+1+2=5。 | 标准完成 | 仅报告：Ch48 不采用方向未闭的 verifier。 |
| [#241 When Audio and Text Disagree v1](https://arxiv.org/abs/2508.15407v1) | 2025-08-22 | 分开单源能力、跨模态信号冲突和置信；2+1+2=5。 | 标准完成 | 仅报告：Ch23 已分冲突检测、目标来源与真值。 |
| [#321 TurboMind v1](https://arxiv.org/abs/2508.15601v1) | 2025-08-22 | 本窗为低位数据路径的独立论文解释和证据，非能力首发；2+2+2=6。 | 标准完成 | 仅报告：Ch49 不重收已有机制或跨格式排行榜。 |
| [#364 SparseLoCo v1](https://arxiv.org/abs/2508.15706v1) | 2025-08-22 | 稀疏外同步兼顾局部补偿与外动量关系；2+2+2=6。 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 残差与外动量](../../../../books/part-04-training-system/36-distributed-training.md#sparselo-co-outer-momentum)，[实际 POST](../_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)通过。 |
| [#368 StreamMem v1](https://arxiv.org/abs/2508.15717v1) | 2025-08-22 | 未知 query 的流式视觉 KV 选择和原型共同保留；2+2+2=6。 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45：读取、保留与淘汰](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)已管未知 query 的留存与不可逆误删；[独立确认](../_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)，不另写。 |
| [#128 SemToken v1](https://arxiv.org/abs/2508.15190v1) | 2025-08-22 | 将输入 span 压缩与生成词表身份分开；2+1+2=5。 | 标准完成 | 仅报告：Ch11 的实际位置/KV 与 LM 消费协议未闭。 |
| [#383 Dissecting Tool-Integrated Reasoning v1](https://arxiv.org/abs/2508.15754v1) | 2025-08-22 | 分开答对和生成 token 预算曲线；2+1+2=5。 | 标准完成 | 仅报告：PAC 方向不闭，token 不代工具及服务全成本。 |
| [#425 Bayesian nonlinear dynamics v1](https://arxiv.org/abs/2508.15345v1) | 2025-08-22 | 已知转移与未知部件隔开，在条件模型内边缘化参数；2+1+2=5。 | 标准完成 | 仅报告：Ch25 不将有条件的参数后验外推为状态、因果或控制保证。 |
| [#429 GOAT v1](https://arxiv.org/abs/2508.15442v1) | 2025-08-22 | TTS 轨迹后训练与推理采样作用分账；2+1+2=5。 | 标准完成 | 仅报告：Ch24 不由受测 CER 和自然度代理推广通用多模态保证。 |
| [ERNIE #1165 恢复纠错](https://github.com/PaddlePaddle/ERNIE/pull/1165) | 2025-08-22 | 校准跳批期间的进度/计时路径与空数据 rank 的 sampler，非新恢复算法；2+1+2=5。 | 深入完成 | 仅报告：Ch35 保持既有恢复合同，修复不证明逐值等价。 |
| [#557 MuSeD v2 评价修订](https://arxiv.org/abs/2504.11169v2) | 2025-08-22 | 重要修订：两标签列的版差与新增同表定义对照；不重复评分。 | 深入完成 | 仅报告：同西语台架评价条件变动，非模型训练或跨语言审核机制。 |
| [#105 Sorald v1](https://arxiv.org/abs/2508.15135v1) | 2025-08-22 | 规则命中不能代修后功能验证，仅防御性反证；2+1+2=5。 | 标准完成 | 仅报告：Ch73 本已要求分开静态与行为验收，试件非 LLM。 |
| [#161 CARE v1](https://arxiv.org/abs/2508.15253v1) | 2025-08-22 | 分开保留原有正确回答与修正原有错误，仅防御性评价；2+1+2=5。 | 标准完成 | 仅报告：Ch76 不将局部自动评分当作外部证据真值或系统普适修复。 |
| [#347 SurGE v1](https://arxiv.org/abs/2508.15658v1) | 2025-08-22 | 按引文覆盖、逐级相关与组织评价长综述；2+1+2=5。 | 标准完成 | 仅报告：Ch76 不以已知引用池和元数据代理代学术核证。 |
| [#124 SafeLLM v1](https://arxiv.org/abs/2508.15182v1) | 2025-08-22 | 只取配对基座的良性保留评价；2+1+2=5。 | 标准完成 | 仅报告：Ch72 已有原任务保留验收，证据不支持等价、误拒或不可逆声称。 |
| [#189 IPIGuard v1](https://arxiv.org/abs/2508.15310v1) | 2025-08-22 | 区分许可计划和不可信工具结果；保良性效用与墙时反侧；2+2+2=6。 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 权限与执行验收](../../../../books/part-07-agent/78-tool-calling.md#安全执行需要-preventive-gate-与-evidential-gate)已分提议、授权、实际效果和结果证据；台架数字仅留日报。 |
| [#230 Exploiting Vocabulary Frequency Imbalance v1](https://arxiv.org/abs/2508.15390v1) | 2025-08-22 | 词表扩张下高频词与罕见词损失反向，区分固定字符量与实测算力；2+2+2=6。 | 标准完成 | 仅报告：[Ch11 Scaling Contract](../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量)已分信息量、词表成本与尾部；两语料诊断不升为通用扩词表规则。 |
| [#341 SDGO v1](https://arxiv.org/abs/2508.15648v1) | 2025-08-22 | 只取分基座的原任务质量、良性过拒和实际作答区别；2+1+2=5。 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 防御与实际任务质量](../../../../books/part-06-ai-infrastructure/72-security.md#图文输入的控制通道与联合语义)已分拒答观察器、良性误拒及任务结果；不新增训练或模态机制。 |

## 4. 证据与知识整合

见[首批固定版本必要证据](../_sources/daily-20250823/EVIDENCE.md)、[后批精确证据](../_sources/daily-20250823/TAIL_EVIDENCE.md)与[DAY 补查四项作者必要证据](../_sources/daily-20250823/DAY_FOLLOWUP_EVIDENCE_20261123.md)，以下为对应原件可承担的判断。

### [#64 Shifted Speculative Sampling v1](https://arxiv.org/abs/2508.15044v1)

不是为原 target 换一个更快的 draft：draft 偏好位移要能转移为本 target 的正确概率倾斜，才能让改过的接受及正残差实现理想分布。v1 表 4 的 OPT-6.7B 确有 BoN-5 对照（22.7→7.8 s，目标前向 640→115）；Llama-3-8B 相对标准 SD 反而慢（10.7 vs 7.6 s），且奖励代理不替安全与能力回归。仅报告，不覆盖 Ch48 的原无损合同。

### [#137 SparK v1](https://arxiv.org/abs/2508.15212v1)

可保原 token 覆盖而缩短每 token 的 K；按观测 query 打分，decode 用统计近似补缺项，不是无损恢复。在 Llama-3.1-8B-Instruct RULER 16K/20% token 预算的 SnapKV 对照中，SnapKV 80.18，同为 0.8 K 裁剪时 ThinK 3.03、SparK 77.51。mask/统计/展开另计，作者保留 TTFT 及短输入反侧。只对直接窄点积与统计补值的消费差别加深；Ch45 实写及独立 POST 通过。

### [#164 Deep Think with Confidence v1](https://arxiv.org/abs/2508.15260v1)

离线对已完成的轨迹加权或筛选；在线先为本题生成热身轨迹来定最低窗口置信门，途中可截断该轨迹，最终投票共识仍另行判定。计全部已生成 token；同 512 上限，GPT-OSS-120B AIME25 的多数投票→DeepConf-low 是 97.1→97.9% / token -84.7%，HMMT25 则 92.8→92.0%。高置信错误、为门槛付费及端到端性能仍独立验收。只对同题冻结门、只追加完整窗口的单轨迹筛选加深；Ch44 实写及独立 POST 通过，Ch56 的全局停票职责不变。

### [#219 CM-ASD v1](https://arxiv.org/abs/2508.15371v1)

动态候选长度之外还放宽到允许非 top-1 的候选，不能继承无损保证。WMT14 EN-DE 表内 4.7× / BLEU 28.91 介于两个固定窗口在同基线下的速度之间，不是普遍净胜。v1 的低置信阈值方向在公式与叙述间相反，摘要实验表文又错置一组 ROUGE，均不补作实际控制参数。会议不是原文先公开。

### [#241 When Audio and Text Disagree v1](https://arxiv.org/abs/2508.15407v1)

只取防御性评价。同音频 AQA 的 Qwen2-Audio-Instruct 在音频单源、相符、冲突配对下绝对准确率分别 87.5%、100.0%、1.5%；两个受测模型在冲突时最高 token 概率仍高。该置信代理不能替跨模态证据核验；合成条件、英语和受测模型限定外推。仅报告，保 Ch23 已有分源判断。

### [#321 TurboMind v1](https://arxiv.org/abs/2508.15601v1)

低位权重预打包不只是写 INT4：论文把面向 fragment 的离线转布局、在线载入/反量化和 attention 的 Q/KV 对齐拆开解释。固定旧 tag 已公开低位权重与 KV 能力及实际转换代码，本窗只保论文路径与测试。在相同 AWQ 系列的多 GPU Figure 14 对照中，论文给 vLLM v0.9.1+MARLIN 相比平均吞吐 +13%、TTFT -12%；这是系统组合而非单项因果证据。INT8 对 FP8 不当等格式结果。仅报告。

### [#364 SparseLoCo v1](https://arxiv.org/abs/2508.15706v1)

跨 replica 发送块内稀疏量化的 pseudo-gradient，把未实际发送的部分作为本地误差反馈；外层全局 momentum 不再是免费叠加。512M、8 replica、同 H=15/163 次同步，DiLoCo 的 0.48 GB/2.76 对 3.12% 密度时的 17 MB/2.73，过稀反退；另一个固定密度对照中叠 Nesterov 使 loss 2.72→3.39。附录 A 的 8B 对象存储实测另算，不拼成同一组真实训练收益。只对实际量化发送扣账与外动量的联合验收加深；Ch36 实写及独立 POST 通过。

### [#368 StreamMem v1](https://arxiv.org/abs/2508.15717v1)

最终问题未到时，通用代理选择视觉 KV，保部分原条目与按帧聚合的原型；原型不是细节复原。同 6K 的对照总分只差 0.1，多细节反退 0.4；另一组真实问题对照显示代理遗漏。在线开放式评判不和离线 MLVU 拼，原型插入序号的两处说法不同，不写实现路径。[Ch45 既有段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)已经区分已知查询的本步读取与未知查询下的不可逆淘汰；独立确认已有覆盖，不另写。

### [#128 SemToken v1](https://arxiv.org/abs/2508.15190v1)

冻结语义编码器选择可合并相邻 span，生成时另用当前 query 判断旧 span。offset 只承载作者声明的原词表解码，未闭 LM 位置、KV、嵌入及训练适配合同。v1 表 2 完整方案 PPL 17.0、去 AR-budget 18.1，表内 latency 列同方向，但主表未把各行与模型、长度及编解码全费绑齐。仅保输入压缩可与输出词表分离，不移植摘要倍率。

### [#383 Dissecting Tool-Integrated Reasoning v1](https://arxiv.org/abs/2508.15754v1)

以 token 预算—准确率曲线的面积衡量同底座开关；§5.3 表 3 Qwen3-32B 为 38.31→39.62，但低预算仍会反退，Qwen3-8B 端点与打印差值不合。PAC 公式与文字择优方向相反，不采 PAC 的成本规则。该比较没计工具全费用，不能作预算最优或墙钟判断。

### [#425 Bayesian nonlinear dynamics v1](https://arxiv.org/abs/2508.15345v1)

用接口量让已知转移不直接依赖待学参数，条件高斯/共轭假设使参数可边缘化，但状态及接口仍是粒子近似。模拟看已知目标函数 RMSE，实际系统没有该真值，只比较已有状态测量；稀薄区域误差仍大。不外推为任意模型完整解或因果辨识。

### [#429 GOAT v1](https://arxiv.org/abs/2508.15442v1)

同 RMS 采样对照，中文难集 CER 13.72→6.61，UTMOS 2.849→3.254；同 RAS 难集 CER 8.16→6.28，表现受采样对照影响。ASR 转录分数与自然度代理独立，不代音色身份、线上质量或端到端耗时。

### [ERNIE #1165 恢复纠错](https://github.com/PaddlePaddle/ERNIE/pull/1165)

19:28:32 BJT 实际合并至 `develop`。VL SFT 修进度调用与跳过已消费批次时的计时；按 global step、累积步数计算跳批和 RNG 载入边界仍在。另一个 `DistDataLoader` 的无数据占位分支不再指定 batch sampler，另一类 loader 未改。只采用静态核实的差分，不与 #1164 配置改动合算，也不称恢复前后逐值一致。

### [#557 MuSeD v2 评价修订](https://arxiv.org/abs/2504.11169v2)

v1→v2 表 3 对调多个受测模型的文本／多模态标签列；不把这个版差视作模型能力升降。v2 新表 4 内，同西语台架的多模态标签上 GPT-4o 82.00→85.00、Claude 82.00→86.75，是判定定义变动的对照，不跨模型版本、人评一致性或语言外推。仅报告聚合比较，不重复评分。

### [#105 Sorald v1](https://arxiv.org/abs/2508.15135v1)

2,393 个片段的 3,529 个受测静态问题消除 3,423 个；原代码通过的 8,212 个测试修后有 1,962 个失败，大部分是访问或构建兼容，断言失败 78。不同分母和故障层不能互代；只取防御性验证，非 LLM 修复或线上错误率。

### [#161 CARE v1](https://arxiv.org/abs/2508.15253v1)

NQ 验证消融把原正确结果能否保持与原错误能否纠正分开。完整方案 Res./Boost 为 0.766/0.291，去预训练分支为 0.804/0.140；更多纠错可以伴随保真反退。另一个短输出单 A100 对照比普通 RAG 稍慢。只取防御性评价，不把不可靠检索同恶意输入或自动真值判定画等号。

### [#347 SurGE v1](https://arxiv.org/abs/2508.15658v1)

金标综述引用也用于播种 arXiv 元数据池，约 30% 金标引用无法从入口取得，未闭目标文章排除或时间截断。AutoSurvey→StepSurvey 的覆盖 0.0351→0.0630，同表句级相关性反而 0.4870→0.4636；元数据 NLI 与组织评分不能替逐句学术核证。

### [#124 SafeLLM v1](https://arxiv.org/abs/2508.15182v1)

[v1 §V-C3](https://arxiv.org/html/2508.15182v1#S5.SS3.SSS3) 表 VI 的配平个案不作频率证据；同基座的表 V 良性对照中，Vicuna-7B-v1.5 的 OpenBookQA 34.7→34.7、TruthfulQA 36.3→36.2，其余两个基座各自两项同分。只证这些测试评分接近，不证统计等价、良性误拒率或长期保留；不采追踪、遗忘配方及不可逆声称。

### [#189 IPIGuard v1](https://arxiv.org/abs/2508.15310v1)

许可计划规定可做什么，不可信工具结果是数据，不会扩展权限；实际授权与执行结果还要分别验收。[v1 §4.2.1](https://arxiv.org/html/2508.15310v1#S4.SS2.SSS1) 的总体良性效用 68.04%→67.01%，Workspace 的保守判定会损及部分合法任务。另一个[小样本同设置的表 2](https://arxiv.org/html/2508.15310v1#S4.T2) 中，GPT-4o-mini 平均任务完成墙时 7.13→13.88 秒，不和总体效用拼为同批数据，也不代生产尾时延。

### [#230 Exploiting Vocabulary Frequency Imbalance v1](https://arxiv.org/abs/2508.15390v1)

[v1 §3](https://arxiv.org/html/2508.15390v1#S3) 的 24K–196K BPE 对照在两个英文语料分别固定约 400 亿原字符、85M 非嵌入参数和优化配置（五个种子）；词表改动仍改变 token 序列及词表头，未见含可变词表头的逐组实际算力账。top 2,500 高频词在 24K 时单 token 覆盖已逾 95%，但随词表扩张逐词损失再降约 0.10 nats，低频词反退。逐词损失是子词损失之和；范数约束反向改变高频与总损失，但也改变了优化条件，不单证因果或跨语言扩词表规则。

### [#341 SDGO v1](https://arxiv.org/abs/2508.15648v1)

[v1 表 2](https://arxiv.org/html/2508.15648v1#S4.T2) 的同基座无防护→SDGO 对照：Llama3.1-8B 的 MMLU 70%→69%、GSM8K 88%→90%、XSTest 良性过拒 6%→10%；Qwen2.5-7B 对应 76%→75%、94%→91%、2%→6%。拒答读数不是实际给出结果或答对的比例，任务退进也不能跨基座合并；只取聚合防御验收，不采训练机制或攻击内容。

## 5. 缺口与下一步

- 本窗无待执行的采证或 Books 项。#655 [官方 v4](https://arxiv.org/abs/2508.09632v4) 已独立确认为行政撤回，不入选、不取邻版回填。#295 缺可独立采用的良性误报和防御验收，#664 仅扩样且核心类别语义不变，均已独立关闭。
- 本窗终态保留项：OpenAI 缺可归 BJT 的同期首公开证据，Qwen 缺同期接口原件，Anthropic/Google 及 Z.ai/MiMo/MiniMax 缺部分当窗历史目录或正文；各项按[机构来源终态](../_sources/daily-20250823/SOURCES.md#机构终态与重开条件)所列原件定点重开。#67 早版 forum 要求验证，只有可正常取得的同期正式原件才能定点重开，不猜首发。以上缺口不用于正面证据、Books 或无遗漏断言。
- 不访问混元、不用 Catchup、不绕过限制，不重开已验收日报。

## 6. 复核

复核者：主协调者（非作者）
结论：通过

独立复核复用[首批八项证据、三处实际 Books 写后及 StreamMem 已有覆盖](../_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)和[后批九项证据回执](../_sources/daily-20250823/INDEPENDENT_TAIL_EVIDENCE_20261123.md)。[独立 DAY 回执](../_sources/daily-20250823/INDEPENDENT_DAY_20261123.md)另核补查四项实证及 Books 处置、原榜及归属、强信号与 #655 的官方 v4、普通排除的分层样本、实际机构覆盖和停点。SDGO 附件已删除原文未证实的 XSTest 拒答识别方式，仅保留原文报告的拒答率与解释边界。

终稿已由非作者[实际读回](../_sources/daily-20250823/INDEPENDENT_DAY_20261123.md#final通过)。机器校验：V3 格式与一致性通过，不替代独立语义复核。
