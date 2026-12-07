# Daily Research — 2025-08-22

**规范：** V3
**窗口：** 2025-08-21 ～ 2025-08-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T19:04:42+08:00

## 1. 结论

已取回 [arXiv 当日官方 CS 公告原件](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new)，公告正文有 704 个唯一 ID（405 New、43 Cross、256 Replacement），不等于逐项审阅。机构原件支持三个窄观察：DeepSeek V3.1 的模式与模板交付、Responses 维护包装与授权分工、Google 端侧生成的任务专用蒸馏与模型时间/整链时间分账。不据此判断内部训练、生产安全或移动端 SLO。

24 项已通过独立证据与整日复核：18 个 arXiv New、1 个 Cross、2 个不重复评分的重要修订、3 项机构披露。Books 2 项实际整合并通过 POST、3 项已有覆盖、19 项仅报告。Seed-OSS 的 08-21 官网同机制披露不重复计数；[分层排除和修订](../_sources/daily-20250822/TAIL_CALIBRATION.md)保留原归属。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 历史原件](https://web.archive.org/web/20250818150836id_/https://openai.com/research/index/)可见 08-07/08-05 卡片，08-21、08-24 两次近档查询仍回 08-18 同一原件；[API 日志](https://developers.openai.com/api/docs/changelog)明确分列 08-20 Conversations 与 08-21 connectors。 | 受阻 | API 当日正项已复核；Research 缺能定位目标日的历史目录或具名原件。 |
| SRC-ANTHROPIC | [官方 Newsroom 快照](https://web.archive.org/web/20250821195003id_/https://www.anthropic.com/news)及历史文章对象均有 08-20T16:00Z，但现页底层是日期级 08-20，不能只按转换值纳入；[平台日志](https://platform.claude.com/docs/en/release-notes/overview)夹于 08-19/26，Research 两快照无本窗连续日批次。 | 受阻 | [历史原字段及同导航对照](../_sources/daily-20250822/SOURCE.md#claude-code-企业公告发布时间复查)已落盘；企业公告题材通过、落窗未证。Research 历史目录单独保缺口。 |
| SRC-GOOGLE-AI | [Research 八月 Blog](https://research.google/blog/2025/08/)的 08-21 端侧原文已证；[DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)相邻 08-08/09-03，[Gemini API 日志](https://aistudio.google.com/docs/changelog#08-18-2025)相邻 08-18/26。另比较 Google Research Publications 08-20/29 两份首屏，各 15 卡、11 张换入，两个相关线索为已公开旧稿。 | 受阻 | Blog/API/DeepMind 精选可复核；Google Research 论文列表换卡不授首发日，缺可按日核的历史原件。 |
| SRC-META-AI | [官方博客 08-21 窗内](https://web.archive.org/web/20250821063950id_/https://ai.meta.com/blog/)与[08-24 窗后](https://web.archive.org/web/20250823225254id_/https://ai.meta.com/blog/)首屏 12 个原文链接相同，DINOv3 仍为 08-14；[FAIR Research 08-25 实际响应](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/)无相邻日期卡。 | 受阻 | 博客只支持该首屏夹查；Research 需目标日可定位目录或具名原刊。 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/blog/)日期轴实际夹在 08-19 Qwen-Image-Edit 与 09-23 下一卡之间，目标日无独立博客项。 | 已检查 | 仅博客，不能从这里断言所有制品或服务无变化。 |
| SRC-DEEPSEEK | [API 官方更新](https://api-docs.deepseek.com/updates/)、[官网 V3.1 公告](https://www.deepseek.com/news/deepseek-v3-1/)与[官方发布提交](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commit/6599f8e755113ef5dcf38bb8eb70364a591f7376)同族核对。公告日期为 08-21，制品创建与公网可见性分开；较早 Base 不重记。 | 已检查 | 公开卡片已固定；API 服务端内部模板和同质量延迟无法由开放制品证明。 |
| SRC-MOONSHOT | [官方平台 Blog](https://platform.kimi.com/blog)读到 08-01 与 [08-22 K2 Turbo 提升](https://platform.kimi.com/blog/posts/k2-turbo-enhance)，中间无目标日文章；后者保持窗外。具名 [Kimi-K2 Releases](https://github.com/MoonshotAI/Kimi-K2/releases)为空。 | 已检查 | 仅平台日期轴及该仓库的正式发行列表，不覆盖所有提交。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停；零请求，未走替代入口。 | 受阻 | 只有用户解除暂停才可恢复；不支持零结果或覆盖断言。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与[模型发布记录](https://docs.z.ai/release-notes/new-released)实际响应未闭合目标日；[作者 GLM-V News](https://github.com/zai-org/GLM-V)的相邻日期是 08-11/10-27，GLM-4.5 与 GLM-V 的具名 Releases 无记录。 | 受阻 | 只钉住所见模型子流，不替早期 Research 历史目录；只按带目标日期的原件恢复。 |
| SRC-BYTEDANCE-SEED | 站方英文论文、Blog 两个实际日期流分别夹在 08-13/09-01 与 08-14/09-09；Blog 目标日原对象 ID 2051 对应 [Seed-OSS 正文](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)。 | 已检查 | 英文两流的目标日范围已夹定；仓库创建时间与技术披露保持分别。 |
| SRC-BAIDU-ERNIE | [官方技术文章日期流](https://ernie.baidu.com/research/)19 条中读到 [08-14 FastDeploy](https://ernie.baidu.com/research/posts/fastdeploy2.0/)与 [09-12 PLAS](https://ernie.baidu.com/research/posts/plas/)的相邻日期，目标日无文章。 | 已检查 | 仅官网技术文章，不外推所有历史仓库事件。 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)实际 HTTP 200、未返回可读目标日日期轴，近档提示仅 12-17；具名 [MiMo](https://github.com/XiaomiMiMo/MiMo/releases)和 [MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL/releases)发行列表各为空。 | 受阻 | 无正式 release 记录不等无公开技术稿；需带日期的历史列表或具名原件。 |
| SRC-MINIMAX | 实取 [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[英文 News](https://www.minimax.io/news)和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)，可读列表未到目标日。具名 [MiniMax-M1 Releases](https://github.com/MiniMax-AI/MiniMax-M1/releases)为空。 | 受阻 | 不以当前入口或空 release 表断言历史无披露；只在找到可日期定位的原始技术页时重开。 |
| SRC-ARXIV | 08-21 CS 三栏正式原件实取，405 New、43 Cross、256 Replacement，合计 704 个唯一 arXiv ID。[原件、哈希](../_sources/daily-20250822/SOURCE.md)与[主题路由、分层排除、Cross/修订停点](../_sources/daily-20250822/TAIL_CALIBRATION.md)均有独立复核。 | 已检查 | #441 的 arXiv 日期已限定；#406 保留 CS Cross，不作原分类首次正面采用。不把公告数量当逐篇读证或全学科召回。 |
| 表外：[ISCA Archive](https://www.isca-archive.org/) | 只点核 Cross [#406 作者同稿](https://www.isca-archive.org/mlcslm_2025/wang25_mlcslm.html)与 [#441 作者同稿](https://www.isca-archive.org/interspeech_2025/li25b_interspeech.html)的身份及会议字段。 | 已检查 | 能核同稿身份，会议日期不能钉挂稿日；不替代两项原分类公告的日期判断，不扫会场。 |
| 表外：[IEEE Xplore](https://ieeexplore.ieee.org/) | 只点核 [#137 同题、同作者、同核心会稿 11114171](https://ieeexplore.ieee.org/document/11114171/)；`Date Added to IEEE Xplore: 19 August 2025`，摘要已含同类良性消融。 | 已检查 | 不补造 BJT 时分；该公开记录早于本窗，固定 arXiv v1 未见独立的当窗差额，不重计、不扫会场。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DLLMQuant v1](https://arxiv.org/html/2508.14090v1) | 2025-08-21 | 扩散轨迹时间和 mask 人口共同决定 PTQ 校准；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49 校准深度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)，实际 POST 通过 |
| [Hard Examples for GRPO v1](https://arxiv.org/html/2508.14094v1) | 2025-08-21 | 固定入组训练预算下，难度分层可能留下更多非零组内差分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO [Ch33 采题与候选支持](../../../../books/part-04-training-system/33-grpo.md#先决定采哪些题再决定候选支持) |
| [DPad v1](https://arxiv.org/html/2508.14148v1) | 2025-08-21 | 未定后缀可减少活跃注意力区域，已定历史与 prefix cache 另责；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 窗口与提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#顺序重开窗口与搜索是不同控制动作)，实际 POST 通过 |
| [Disentanglement in T-space v1](https://arxiv.org/html/2508.14413v1) | 2025-08-21 | 训练时按噪声状态独立拟合，采样仍串接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单状态方案区别于旧区间专家，等总成本结论未立 |
| [MCP-Universe v1](https://arxiv.org/html/2508.14704v1#S3.SS4) | 2025-08-21 | 格式、静态答案与本次外部真值需要不同 evaluator；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 接口与任务结果](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#http-成功只是质量判断的第一道门)及[量尺](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数)；外部事实已有时间与观察权限边界 |
| [Quantization Meets dLLMs v1](https://arxiv.org/html/2508.14896v1) | 2025-08-21 | 同模型下区分低位宽和任务失败面，异常激活不等因果解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：横向反例不新增部署机制 |
| [DeepSeek V3.1 API 发布](https://api-docs.deepseek.com/news/news250821/) | 2025-08-21 | 单家族两模式 API，模板与 tokenizer 随版本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：交付接口，不推内部训练机制 |
| [OpenAI Responses connectors](https://developers.openai.com/api/docs/changelog) | 2025-08-21 | Responses 增加厂商维护的第三方只读接入包装；2 + 1 + 2 = 5 | 标准完成 | 仅报告：维护责任变化，不是协议变化 |
| [Google 端侧生成披露](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/) | 2025-08-21 | 单任务离线蒸馏与移动端逐帧分工；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测设备和任务工程样例，不支持通用 SLO |
| [FinAgentBench v1](https://arxiv.org/html/2508.14052v1#S3) | 2025-08-21 | 文种排序与给定文种的 passage 排序分母不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：金融任务的评估实例，不推出端到端召回 |
| [PersRM-R1 v1](https://arxiv.org/html/2508.14076v1#S4) | 2025-08-21 | 例证为写作偏好的比较提供条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者分离的风格配对不是通用个体偏好 |
| [SimGenHOI v1](https://arxiv.org/html/2508.14120v1) | 2025-08-21 | 仿真的生成质量、跟踪与接触成功需分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟反侧，不改 Ch26 的物理提交边界 |
| [FOCUS v1](https://arxiv.org/html/2508.14437v1#S4) | 2025-08-21 | 频带条件输入恢复不等更新下游感知模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄退化与成本对照，不改适配默认 |
| [Ouroboros v1](https://arxiv.org/html/2508.14461v1#S4) | 2025-08-21 | 正反渲染联合约束不能由单向分数替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：回环一致不等真实几何 |
| [Vivid-VR v1](https://arxiv.org/html/2508.14483v1) | 2025-08-21 | 普通视频复原中保真与无参考感知分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部恢复反例，不改通用默认 |
| [SATURN v1](https://arxiv.org/html/2508.14502v1#S4) | 2025-08-21 | 关系条件排序与输入图的正确性分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同域对照不认证布局关系 |
| [Robust Inference Scheduling v1](https://arxiv.org/html/2508.14544v1#S4) | 2025-08-21 | 取消时已生成长度可提高重启后的估计下界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可重启的 greedy 模型例，不改线上策略 |
| [Collaborative Coordination v1](https://arxiv.org/html/2508.14635v1) | 2025-08-21 | 完成任务不等协调低冗余；2 + 1 + 2 = 5 | 标准完成 | 仅报告：抽象仿真评价例，不采措施 |
| [Source-Guided Flow Matching v1](https://arxiv.org/html/2508.14807v1#S3) | 2025-08-21 | 固定推前映射下可把终点重权移到源分布；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 Guidance 与 Prior](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#guidance-可以前移到-prior但误差会集中到初始状态)，不新写 |
| [Tinker v1](https://arxiv.org/html/2508.14811v1) | 2025-08-21 | 多视图编辑和视频补全各有证据责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多视图相似不是真实几何 |
| [Squeezed Diffusion v1](https://arxiv.org/html/2508.14871v1) | 2025-08-21 | 让主方向噪声更弱不一定改善生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定噪声分布的有限反例 |
| [Context-Aware Memory v1](https://arxiv.org/html/2508.14713v1) | 2025-08-21 | 固定大小的段落记忆与当前句输入分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通话段落连贯与条件账，不取身份 |
| [In-Context Recall v2](https://arxiv.org/html/2505.15009v2) | 2025-08-21 | 重要修订：修补零初始化的方向反例证明，撤去随机初始化延伸；不重复评分 | 深入完成 | 仅报告：修订不改原日有限采用 |
| [Critique-GRPO v5](https://arxiv.org/html/2506.03106v5#S5.SS7) | 2025-08-21 | 重要修订：独立对照表区分训练集全失败与下游得分；不重复评分 | 深入完成 | 仅报告：局部消融给出反侧，不改训练默认 |

## 4. 证据与知识整合

首批按 5–6 分完成标准审阅并经[非作者证据复核](../_sources/daily-20250822/INDEPENDENT_EVIDENCE_20261123.md)。位置、对照与边界详见[首批证据](../_sources/daily-20250822/EVIDENCE_BATCH_01.md)。两处写入只采用精确 PRE 所核的机制差额。

### [DLLMQuant v1](https://arxiv.org/html/2508.14090v1)

§3 将轨迹的时间区段和 mask 比例用作校准采样坐标，注意力乘积与置信加权重构另责。表 2–3 的同设置消融支持这一窄用法；不是全因子归因。表 4 LLaDA 的 34.59→50.14 TPS 与同表 1.71× 不一致，不采用汇总倍率，也不外推至生产 kernel。

Books：LoopPTQ 与 LoReS 之间一段（SF-2025-ARXIV-2508-14090）实际 POST 通过，只采同去噪步的状态分层和状态内的重构加权两层。

### [Hard Examples for GRPO v1](https://arxiv.org/html/2508.14094v1)

§2–4 的指令基座通过率估难后选四种 10% 子集。GSM8K Qwen3-4B 的 hard/random 分别较基座 +34.19/+29.49 个百分点；相同入组和训练配置不等无需全池 probe，也不是等实耗。全对、全错的组都失去这份组内差分；15 道 AIME 的 pass@8 差一题，不授“越难越好”。

### [DPad v1](https://arxiv.org/html/2508.14148v1)

§3.2 在前向前选出近端未定后缀，跨块恢复并重选；正文有随机采样细节，不采用摘要的确定性措辞。表 1 相同上限 256 的 GSM8K 并行对照 8.55→6.64 s，同时实际长 232→161、TPS 27.14→24.25；表 3 Dream MBPP 同实际长 512 时更快但小幅反退。不把组合峰值当同执行语义或普遍 SLO。

Books：窗口提交与 LocalLeap 之间一段（SF-2025-ARXIV-2508-14148）实际 POST 通过，只采前向可见性和提交资格的差别。

### [Disentanglement in T-space v1](https://arxiv.org/html/2508.14413v1)

Algorithms 2–3 分别是少状态共享模型、各 SNR 独立模型；Eq.12 在推理仍按时序接续。§4.1 的更少墙钟同时使用更多总模型和可并行资源；表 1 的 32 步吞吐 batch 8 下降 4.15%、batch 20 下降 1.45%，不外推总 GPU 成本或全 batch 无损。

### [MCP-Universe v1](https://arxiv.org/html/2508.14704v1#S3.SS4)

良性评估只取 §3.4 格式、静态内容和时变真值的分工。表 2 的 evaluator 数不是任务数，表 4 亦非安全只读子集或同例反事实；§4.1 部分模型的 harness 不同，§4.3 摘要对照方向不一。时间、provider、观察、无真值情况需另记，不提取操作方案和副作用场景。

### [Quantization Meets dLLMs v1](https://arxiv.org/html/2508.14896v1)

§3–4 的异常激活样本与横向比对独立于 DLLMQuant：表 4 同 LLaDA-8B W4A4 下，SmoothQuant 的 GSM8K/HumanEval 为 0.3/0.0、QuaRot 62.9/23.8、DuQuant 64.4/25.6，均不能据此等价于 FP 69.7/32.9；不采用错印均值或外推生产执行。

### [DeepSeek V3.1 API 发布](https://api-docs.deepseek.com/news/news250821/)

08-21 两个 API 别名交付同一家族的 Think/Non-Think，两者声明 128K。官方 08-21 [发布提交](https://huggingface.co/deepseek-ai/DeepSeek-V3.1/commit/6599f8e755113ef5dcf38bb8eb70364a591f7376)可固定开放制品的模板，不代表服务端逐字相同、内部训练控制器或同质量提速；较早 Base 不重计。

### [OpenAI Responses connectors](https://developers.openai.com/api/docs/changelog)

August 2025 的 Aug 21 行明示厂商维护 MCP 包装、用途为授权读取，与 Aug 20 状态接口及此前通用 remote MCP 不同。应用授权与 provider 的范围仍分责，当前支持集和策略不倒填发布日。

### [Google 端侧生成披露](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/)

离线 teacher 与单任务端侧 student 分工；逐帧处理目标约 33 ms。Pixel 8 Pro 约 6 ms、iPhone 13 GPU 10.6 ms 只是模型求值，不是整链、P95、能耗或同质量速度证明。技术披露不是已有产品首发，未采身份或仿冒用法。

后批按[独立准入](../_sources/daily-20250822/INDEPENDENT_TAIL_ENTRY_20261123.md)的采用范围处理，详细对照、前后版、日期与 Books 判断见[实际证据](../_sources/daily-20250822/EVIDENCE_TAIL_01.md)及[非作者实际回读](../_sources/daily-20250822/INDEPENDENT_TAIL_EVIDENCE_20261123.md)。

### [FinAgentBench v1](https://arxiv.org/html/2508.14052v1#S3)

§3–4/T1–3 分开文种候选和给定文种的段落标注；o4-mini 微调前后 nDCG@5 分别为 0.758→0.808、0.345→0.371，分母不同，不代表端到端串联。索引日期/数量口径不合并，不承诺复现或投资用途。

### [PersRM-R1 v1](https://arxiv.org/html/2508.14076v1#S4)

§3–4/T1 用合成配对训练评分器、以作者互斥人口测风格排序。所测 PersRM-R1 7B 高于同规模 RM-R1；跨文类 92.3 仍低于 70B 基线 93.7。不是同一用户真实选择或长期记忆。

### [SimGenHOI v1](https://arxiv.org/html/2508.14120v1)

Experiments T1、T3–4 分别衡量生成、仿真接触和跟踪。七物品比较中 7/7 接触优于 6/7，但 TTR 92.10% 低于 95.00%；小箱消融不是同口径。只采普通物品仿真读数，不提控制流程或硬件可达。

### [FOCUS v1](https://arxiv.org/html/2508.14437v1#S4)

§3–4/T1–2 分开输入修复和可选下游伪监督。ADE20k-C，FOCUS 17.72 s/frame、约 24 GB，对未适配 0.12 s/frame、约 2 GB；另有大 LR 组合发散和小 LR TENT 更优的拆分读数。

### [Ouroboros v1](https://arxiv.org/html/2508.14461v1#S4)

§4.1–4.2 先独立单步适配，再联合加往返约束与额外数据。T1 Hypersim PSNR 20.71 对 20.17，LPIPS 0.19 对 0.11 却退；§5.4 局部回环不证明物理内禀量唯一或同成本。

### [Vivid-VR v1](https://arxiv.org/html/2508.14483v1)

§3–4/T1–2 把蒸馏、输入投影和两路条件分开。SPMCS 对 SeedVR2-7B，PSNR 20.18 对 21.05，MUSIQ 70.03 对 53.23，方向相反；UGC50 去组件不能用无参考评分推真细节。只取普通恢复。

### [SATURN v1](https://arxiv.org/html/2508.14502v1#S4)

§3–4/Tables II–III 中 Visual Genome FID 56.45→21.62，按分值不按百分数；预测图 COCO 的 IS 34.54→15.41。截断试验不单独辨识生成顺序的贡献，也不把图字幕的相关分当真实布局。

### [Robust Inference Scheduling v1](https://arxiv.org/html/2508.14544v1#S4)

§2/4/6 在预测区间支持与单调 KV 模型内，只有取消时保留长度下界、先前产出丢弃。比较 H-SF 的理论比和双 A100 模型的轨迹仿真，不是线上预测器、尾延迟或服务可重启资格。

### [Collaborative Coordination v1](https://arxiv.org/html/2508.14635v1)

Metrics/实验 T1–3 分开成功、冲突和时间。受测 Qwen2.5-32B 能完结而同处冲突 7 次，启发式 1 次；提前结束、循环或步数上限不能塞进成功人口均值。只取抽象仿真度量。

### [Source-Guided Flow Matching v1](https://arxiv.org/html/2508.14807v1#S3)

§3/附录 A 的推前等式复算不依赖误印逆 Jacobian；只在映射精确、权重可规范化及能取样时成立。近似源和漂移误差分开，有限步离散未被覆盖。T1 FID 46.7 对 57.1，独立标签准确率 87.6 对 98.5；初态求样成本不可丢。现有 Ch24 的固定映射/重加权段已承载主张。

### [Tinker v1](https://arxiv.org/html/2508.14811v1)

§3–4/T1–2 的 one-shot 相对 DGE，DINO 0.958 对 0.948，但 15 分钟对 10 分钟；适配后 Aesthetic 有反退。保留深度、视图范围、底座适配和下游重建成本，仅普通场景。

### [Squeezed Diffusion v1](https://arxiv.org/html/2508.14871v1)

§3–4/Fig2 只取 CIFAR 普通图像分数：温和增大主方向噪声时 CIFAR-10 FID-10K 39.8→33.6；固定 seed 的补偿变体比较另列。精确率、召回和 FID 不互证，不推等总训练费或通用最优。

### [Context-Aware Memory v1](https://arxiv.org/html/2508.14713v1)

§2–3/T1 对普通话段落，全设置 CER 4.140%，同 64-token 去 prefix mask 4.633%，无记忆 baseline 5.850%。其他删模块改为 32 tokens，不能作为纯机制对照；固定前缀不等完整计算或无限历史。arXiv 日已限定，ISCA 同稿更早公开暂无证。

### [In-Context Recall v2](https://arxiv.org/html/2505.15009v2)

§3/A.4 的 v1→v2 加入非 trigger 后继位置零得分归纳并改后继索引，Remark 3.5 去掉高概率延伸；零初始化结论仍是受限无噪构造。[原家族记录](../../05/23/README.md)只采用另一必要论域，不改原日正文。

### [Critique-GRPO v5](https://arxiv.org/html/2506.03106v5#S5.SS7)

§5.7/T6 v4→v5 新增 R1-GRPO 行和全失败训练题列。无 shaping→有 shaping 下游均分 43.95→47.08，训练题全失败 16.83%→32.63%，R1-GRPO 为 25.85%。只限相同受测配方；探索解释非已控因果。[原家族记录](../../06/05/README.md)保原日期。

## 5. 缺口与下一步

- **本窗可执行待办：** 无。尾批 15 项证据与 Books 处置已通过实际回读，#372 的固定流重权已有 Ch24 正文覆盖。#31 的良性证据不可从原件主要评价条件分离，不列正面候选。#137 有良性消融，但按 §2 的 IEEE 同核早公开而排除，不以缺生产效果否定该消融。
- **日期隔离：** [Claude Code 企业公告](../_sources/daily-20250822/SOURCE.md#claude-code-企业公告发布时间复查)题材通过，历史 CMS 时间的语义仍不足以钉住下界，须同事件的可复查官方本窗对象或历史字段定义。Cross #406 的原分类首次日期未闭，只保 08-21 CS Cross；有精确公告或明确早期同稿才重开。不计两者为本窗首公开候选。
- **终态保留项：** §2 未闭合的 OpenAI Research、Anthropic Research、Google Research Publications、FAIR Research、Z.ai、MiMo 和 MiniMax 历史目录，按[原件和停点](../_sources/daily-20250822/SOURCE.md#机构补检的实际停点)隔离，只在有可核的目标日历史目录或具名原件时定点重开；不支持正面证据、Books 或无遗漏断言，不阻塞有效子流。混元按用户暂停保留，零请求、不替代；只有用户解除暂停才可恢复。
- **窗外：** Kimi 平台 08-22 条目事实归 08-22 BJT，不借用作本窗候选。不移动任何既有候选归属。

## 6. 复核

复核者：主协调者（非作者）。

结论：通过

[整日独立回执](../_sources/daily-20250822/INDEPENDENT_DAY_20261123.md)读回 24 项候选及证据、14 日频来源的子流与停点、具名会议核查，并按主题和排除理由抽检；撤回、重要修订和安全边界单列，不将未逐篇阅读的公告范围写成排除率。复用[首批准入](../_sources/daily-20250822/INDEPENDENT_ENTRY_20261123.md)、[首批证据与 Books PRE](../_sources/daily-20250822/INDEPENDENT_EVIDENCE_20261123.md)、[两处实际 Books POST](../_sources/daily-20250822/INDEPENDENT_BOOKS_POST_20261123.md)、[尾批准入](../_sources/daily-20250822/INDEPENDENT_TAIL_ENTRY_20261123.md)和[实际证据](../_sources/daily-20250822/INDEPENDENT_TAIL_EVIDENCE_20261123.md)。#137 已据同核早公开更新排除；Anthropic 日期缺口、Cross #406 原分类归属及不可恢复历史目录均不作正证。

[实际终稿读回](../_sources/daily-20250822/INDEPENDENT_DAY_20261123.md#final通过)与 V3 格式和一致性校验均通过。
