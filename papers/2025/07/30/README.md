# Daily Research — 2025-07-30

**规范：** V3
**窗口：** 2025-07-29 ～ 2025-07-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T13:34:36+08:00

## 1. 结论

官方 CS 公告 773 New／71 Cross／566 Replacement，不是候选数。本窗实际审阅 26 个评分家族，另有 1 项旧家族扩展（FMimic）和 3 项重要 Replacement；后四项均不重复评分。HCAttention 已整合 Ch45，Policy Cliff 已整合 Ch31，两处实际写入均通过独立 POST。STAG、MegatronApp、SmallThinker 的独立论文披露未闭，不计为确定窗内候选。整日独立验收通过；不可恢复的具名历史证据继续隔离。

## 2. 来源覆盖

[本日来源与停点](../_sources/daily-20250730/SOURCE.md)。仅十四个日频来源；有具名关联才定点核制品/代码，不另起按需目录扫描，不扫周频。主会话已独立核过实际停点及外部保留（§5），不把覆盖范围外推为无遗漏；混元严格零请求。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗末后 Research Index](https://web.archive.org/web/20250729225730id_/https://openai.com/research/index/) All 首卡 07-22、末卡 04-16；[07-29 Study Mode 正文](https://openai.com/index/chatgpt-study-mode/)与产品日志同名；[公开 API Changelog](https://developers.openai.com/api/docs/changelog)可见相邻 06-27／08-07 | 已检查 | 限这三条公开子流。Study Mode 未给可分离学习效果对照；API 日志没列七月，不推未披露活动或其他历史目录 |
| SRC-ANTHROPIC | [窗末后 Newsroom](https://web.archive.org/web/20250730064331id_/https://www.anthropic.com/news)首列仍是 07-24；[Platform 日志](https://platform.claude.com/docs/en/release-notes/overview#july-28-2025)夹 07-28／08-05，[Research 窗后原页](https://web.archive.org/web/20250730041243id_/https://www.anthropic.com/research/)是主题页 | 受阻 | Newsroom/Platform 日期子流无 07-29；Research 发布条目没有可核历史日期段，设置更新时间不是发布日期 |
| SRC-GOOGLE-AI | [07 月 Blog](https://research.google/blog/2025/07/)目标日 RLM 重述六月工作；[DeepMind 论文页](https://deepmind.google/research/publications/page/2/)07-21 至 08-01 夹窗；且实核 [当日代码变更](https://github.com/google-deepmind/regress-lm/commit/ef6a6d7377db1b7308cc002197f733ccb5c1cd44) | 受阻 | 已闭 Blog、DeepMind 可见日期与具名代码分支，Google Research Publications 尚无可用目标日分段，不能代表全论文流 |
| SRC-META-AI | [Research 08-02 UTC 快照](https://web.archive.org/web/20250802235858id_/https://ai.meta.com/research/)可读；[Newsroom 07-29 20:53 BJT](https://web.archive.org/web/20250729125359id_/https://about.fb.com/news/)实取只至 07-25 可见新闻 | 受阻 | 新闻精选不是 FAIR 论文目录；Research Publications 当前不可用，不换路且不报零 |
| SRC-QWEN | [作者旧 Blog](https://qwenlm.github.io/blog/)跨页夹 07-27 GSPO／08-04 Qwen-Image；[项目发布表](https://github.com/QwenLM/Qwen3/blob/main/README.md)标 30B-A3B-Instruct-2507 07-30 | 受阻 | Blog 子流无 07-29；官方型号发布在窗外。07-28／07-29 BF16/FP8 提交不是首公开证据，固定权重的公众可取得日期仍留缺口 |
| SRC-DEEPSEEK | [API 时间轴](https://api-docs.deepseek.com/updates/)05-28／08-21 夹窗；[Research 近邻首页](https://web.archive.org/web/20250728003046id_/https://www.deepseek.com/)实取 | 受阻 | API 发布流没有目标日条目；早于窗的官网首页不能替研究时序 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)原 time 07-17／08-01 夹窗；[K2 arXiv #549](https://arxiv.org/html/2507.20534v1)相关广播节与具名早稿记录点比 | 已检查 | 不就 PDF 逐字同一作保证；原 v1 可见的新贡献线索才重开，不以月中模型/已有报告再计家族 |
| SRC-TENCENT-HUNYUAN | 用户明确停止，本日零请求 | 受阻 | 仅用户解除方重开，不经替代入口 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research)超时，[官方产品日志](https://docs.z.ai/release-notes/new-released)无 2025 段，[作者仓 release 对象](https://api.github.com/repos/zai-org/GLM-4.5/releases?per_page=100)为空 | 受阻 | 07-28 GLM-4.5 仍是发现线索；空 release 表不认证制品发布，缺本日 Research 日期流或同事件原件 |
| SRC-BYTEDANCE-SEED | [站方英文论文与 Blog 日期流](../_sources/daily-20250730/SOURCE.md#seed-英文日期流)两子流均核到 07-31／07-24 夹窗 | 已检查 | 只限已读目录，不把日期午夜当发布秒，也不代表代码与外部首次公开 |
| SRC-BAIDU-ERNIE | [06-30 博客快照](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)可读；[ERNIE 正式 release 原表](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)仅 06-30 4.5 | 受阻 | 现行 Research 目录超时；官仓无本窗 release 对象，不证博客完整 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/)论文卡夹 06-04／09-19；[MiMo](https://api.github.com/repos/XiaomiMiMo/MiMo/releases?per_page=100)／[MiMo-VL](https://api.github.com/repos/XiaomiMiMo/MiMo-VL/releases?per_page=100) release 原表均空 | 受阻 | 无两仓 release 对象不等无制品；缺历史当日研究目录或具名公开原件 |
| SRC-MINIMAX | 现行三站索引与 [News](https://www.minimax.io/news)已读；[07-14 M1 研讨](https://www.minimax.io/news/minimax-m1-technical-seminar-2)、[07-30 WAIC 观察](https://www.minimax.io/news/minimax-ceo-keynote-at-waic-2025-everyones-ai)为两具名窗外正文 | 受阻 | 两篇不是目录相邻证明，存档未回到目标段；缺可核本窗连续 Research 流 |
| SRC-ARXIV | [官方 CS 三栏历史原件](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new)完整，页头 07-29；[尾批和定点](../_sources/daily-20250730/SCREENING.md)的 21 项均已窄准入并完成作者证据；Cross 保具名撤回和两个范围代表，Replacement 保三项实差及两项无可证核心变化 | 已检查 | 限已声明主题和具名纠错；未证首公开的论文隔离。排除分层和停止范围已独核，不把原榜当逐项全审 |

## 3. 候选与判断

下表列 26 个评分家族、1 项旧家族重要扩展与 3 项重要 Replacement。四个不重复评分的行记录本窗事件日期，不改家族原公开日。参见[首批回执](../_sources/daily-20250730/INDEPENDENT_ENTRY_20261123.md)、[Hume 八项和三处版差](../_sources/daily-20250730/ENTRY_HUME.md)及[其余十三项](../_sources/daily-20250730/ENTRY_TAIL_20261123.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UloRL 2507.19766v1](https://arxiv.org/abs/2507.19766v1) | 2025-07-29 | 分段续接解决长尾；低熵时屏蔽已高概率且轨迹奖励为 1 的 token 是另一个训练开关。 2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 Partial Rollout](../../../../books/part-04-training-system/33-grpo.md#partial-rollout减少-straggler也把-trajectory-变成持久状态)已分开续接、总预算截断和真逐段 behavior 分母；POIS 不替换采样合同 |
| [Flora 2507.19786v1](https://arxiv.org/abs/2507.19786v1) | 2025-07-29 | 按领域把已有问答与答案标签拼进长模板，构造不另要求生成新答案，后续仍需 SFT；长短能力有取舍。 2+1+2=5 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27 已管理上下文、标签与 packing；本例增加有限模板组合，不增加长期接纳规则 |
| [HCAttention 2507.19823v1](https://arxiv.org/abs/2507.19823v1) | 2025-07-29 | GPU 从压缩 K 算权重及选址，CPU 用驻留 V 做加权和并将结果返回 GPU；显存可容纳不等于完整系统净速或极长质量。 2+2+3=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Eviction 与 Offload](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload)，[独立 POST 通过](../_sources/daily-20250730/HCATTENTION_POST_20261123.md) |
| [CaliDrop 2507.19906v1](https://arxiv.org/abs/2507.19906v1) | 2025-07-29 | 冷分区保留 KV 和旧 query 条件下的归一量/输出，按 query 漂移选择复用统计、召回重算或不补。 2+2+2=6 | 标准完成 | 仅报告：`INFER-KV-CACHE` Ch45 已承载分区归一、漂移召回与 query 派生状态；本稿三分支只是受限实例，重算伪码不补写 |
| [Post-Completion Learning 2507.20252v1](https://arxiv.org/abs/2507.20252v1) | 2025-07-29 | 训练分别监督作答与自评后缀、RL 对齐外部规则，部署在完成标记停止。 2+2+2=6 | 标准完成 | 仅报告：`TRAIN-RLHF` Ch31 已分开自评监督、credit 和真实 verifier；后缀是具体 recipe，不新增长期梯度规则 |
| [Length Representations 2507.20398v1](https://arxiv.org/abs/2507.20398v1) | 2025-07-29 | 调注意力输出隐藏单元能改变部分模型的生成长度，不仅是可读探针；效果依模型、提示与微调条件。 2+1+2=5 | 标准完成 | 仅报告：`MODEL-MULTI-HEAD-ATTENTION` Ch15 的有限激活见证，不是单头定位，也不改 `MODEL-SAMPLING` Ch20 的硬停止合同 |
| [ARPO 2507.19849v1](https://arxiv.org/html/2507.19849v1) | 2025-07-29 | 在整轨迹与工具返回后的同前缀续采之间分预算，并区分共享前缀的 credit。 2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 Rollout Tree](../../../../books/part-04-training-system/33-grpo.md#rollout-tree-的分支预算应购买梯度信息而不是购买表面不确定性)已分开采样提案、分支祖先与真值 |
| [FAEDKV 2507.20030v1](https://arxiv.org/html/2507.20030v1) | 2025-07-29 | 历史 K/V 存为逐层选频的递推状态，读时重建，区别于保留原 token 子集。 2+2+2=6 | 标准完成 | 仅报告：`INFER-KV-CACHE` Ch45 的历史压缩有限变体，v1 不能闭合重建和同字节全账 |
| [RAG in the Wild 2507.20059v1](https://arxiv.org/html/2507.20059v1) | 2025-07-29 | 以混合语料分离 reader、任务、候选池、reranker 与路由收益。 2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Retrieval Router](../../../../books/part-07-agent/76-rag.md#retrieval-router-选择的是检索系统而不只是文档)已要求固定检索和无检索对照、下游效用与全费 |
| [Policy Cliff 2507.20150v1](https://arxiv.org/html/2507.20150v1#S4) | 2025-07-29 | 最优价值函数连续不推出硬最优动作连续；固定正温度的软最优分布与硬选择不同。 2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 Reward objective](../../../../books/part-04-training-system/31-rlhf.md#从-reward-到-policy-objective)，[独立 POST 通过](../_sources/daily-20250730/REVIEW_POLICY_CLIFF_20261123.md#实际写后通过) |
| [LRR-Bench 2507.20174v1](https://arxiv.org/html/2507.20174v1) | 2025-07-29 | 分项对照显示绝对位置和三维平移、旋转不是一个可互代的验收能力。 2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 难度切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度)已有生成约束、评分与切片分账 |
| [MoL-RL 2507.20278v1](https://arxiv.org/html/2507.20278v1) | 2025-07-29 | 训练中对反馈文本与决策分别用 CE、KL，再用带验证器的 GRPO，部署时不走同一外部反馈循环。 2+2+2=6 | 标准完成 | 仅报告：`TRAIN-GRPO` Ch33 的有限反馈内化见证，未隔离移除线上反馈循环的效用和代价 |
| [TransPrune 2507.20630v1](https://arxiv.org/html/2507.20630v1) | 2025-07-29 | 隐状态幅度与方向变化可单作候选信号，指令注意力能补任务条件。 2+1+2=5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23 的层级选择代理实例；不增新的验收或剪枝规则 |
| [METEOR 2507.20842v1](https://arxiv.org/html/2507.20842v1) | 2025-07-29 | 分开编码器内、独立投影后的跨编码器冗余和语言层的按题减载。 2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23 已分出口、支集与后续消费者预算；保跨编码器同档对照为有限见证 |
| [LoRA-PAR 2507.20999v1](https://arxiv.org/html/2507.20999v1) | 2025-07-29 | 按教师投票拆样本，按 LoRA 参数重要度分区，再分别调 SFT/RL。 2+1+2=5 | 标准完成 | 仅报告：`TRAIN-LORA` Ch30 的任务分组/动态更新选择有限实例，不立认知模块 |
| [GNSP 2507.19839v1](https://arxiv.org/html/2507.19839v1) | 2025-07-29 | 用旧特征统计约束新梯度，和对照蒸馏及模态对齐是三个开关。 2+1+2=5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23 的持续适配反侧；数值子空间不证明旧任务零干扰 |
| [SGPO 2507.20181v1](https://arxiv.org/html/2507.20181v1) | 2025-07-29 | 用当前 policy 的原答与同源改写组成偏好对，不等无外部参照。 2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 Preference Pair](../../../../books/part-04-training-system/34-dpo.md#preference-pair-选择是实验设计不只是数据量选择)，已区分候选生产、比较和冻结 pair provenance |
| [DPPF 2507.20424v1](https://arxiv.org/html/2507.20424v1) | 2025-07-29 | 在局部更新中用 worker 偏离均值促探索，再由共识回拉。 2+2+2=6 | 深入完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` Ch36 保有限通信对照；不采用原文未闭合的总界单调性 |
| [RRVF 2507.20766v1](https://arxiv.org/html/2507.20766v1) | 2025-07-29 | 良性图表把可渲染结果与参照图对比，反馈用于训练、不在单轮测试反复调用。 2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 Tool Feedback](../../../../books/part-04-training-system/33-grpo.md#tool-feedback-只能密化已有接口信息)，已分环境验证、反馈权限与终值 |
| [Heterogeneous Agentic AI 2507.19635v1](https://arxiv.org/pdf/2507.19635v1) | 2025-07-29 | 把 Agent DAG 降到异构放置，跨节点数据和容量进入约束。 2+2+1=5 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 异质 DAG](../../../../books/part-05-inference-system/56-inference-scheduling.md#异质-dag-需要-readinessresidency-与-deadline-共享一条控制链)已把就绪、驻留、deadline 和可执行状态分开 |
| [CWMI 2507.19855v1](https://arxiv.org/html/2507.19855v1) | 2025-07-29 | 冻结语言主干与状态预测模块分离；成对条件与答案评分接口可以独立核验。 2+1+2=5 | 标准完成 | 仅报告：`MULTIMODAL-WORLD-MODELS` Ch25 已分预测准确、成对反事实与控制资格；本例无新可验的行动比较 |
| [Conformative Decoding 2507.20956v1](https://arxiv.org/html/2507.20956v1) | 2025-07-29 | 先截指令模型候选支集，再用同族基座分布改权重，区别只调温度。 2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 分布组合](../../../../books/part-02-model/20-sampling.md#条件分布的对比组合与门控)已分支集、混合顺序、两路前向和缓存 |
| [PITA 2507.20067v1](https://arxiv.org/html/2507.20067v1) | 2025-07-29 | 固定参考模型，另从成对偏好训练引导，推理时改变逐 token 概率。 2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 分布组合](../../../../books/part-02-model/20-sampling.md#条件分布的对比组合与门控)已分辅助模型、偏好干预和原基座行为的独立验收 |
| [LLMControl 2507.19939v1](https://arxiv.org/html/2507.19939v1) | 2025-07-29 | 布局由多边形和位置掩码承载，外观由文本路径承载，另限结构注入。 2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 内容串扰](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从参考抽出风格或布局仍要检查内容串扰)已分结构、外观和参考泄漏 |
| [MAJ-EVAL 2507.21028v1](https://arxiv.org/html/2507.21028v1) | 2025-07-29 | 从文献抽评估维度并构建利益相关方角色，比较教学人口与人评一致性。 2+1+2=5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66 已分角色/量规、切片与真实人类证据；本例只保教学对照 |
| [Probabilistic Laplacian Eigenmaps 2507.21040v1](https://arxiv.org/html/2507.21040v1) | 2025-07-29 | 对邻接矩阵减恒等项，改变注意力聚合而非换一份归一化概率。 2+1+2=5 | 标准完成 | 仅报告：`MODEL-SELF-ATTENTION` Ch14 已区分归一化路由与有符号聚合；保有限新构型，不新增训练默认规则 |
| [FMimic 2507.20622v1](https://arxiv.org/html/2507.20622v1) | 2025-07-29 | New #586，VLMimic 同家族重要修订（论文扩展）：关键点转移、反馈细化及相关高精度评价；不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26，限扩展差额，组合对照不单归部件 |
| [GQSA 2412.17560v4](https://arxiv.org/html/2412.17560v4) | 2025-07-29 | Replacement #999，v3→v4 重要修订：新增分阶段制备资源与量化精度对照；不重复评分 | 深入完成 | 仅报告：分阶段资源与受测 PPL 不认证同条件 kernel 或服务净速 |
| [ProfilingDiT 2504.03140v2](https://arxiv.org/html/2504.03140v2) | 2025-07-29 | Replacement #1108，v1→v2 重要修订：Wan2.1 表 2 延迟单位从 ms 改 s；不重复评分 | 深入完成 | 仅报告：限定表头纠错，不采用绝对时延或 SLO |
| [MoPPS 2507.04632v3](https://arxiv.org/html/2507.04632v3) | 2025-07-29 | Replacement #1234，v2→v3 重要修订：主表和既有 32,768-token 表的 1.5B 分数修订；不重复评分 | 深入完成 | 仅报告：`TRAIN-GRPO` Ch33 的同质量与总费边界不变，不把修订认作新跑 |

## 4. 证据与知识整合

[六项证据与实际正文对照](../_sources/daily-20250730/EVIDENCE_BATCH_01.md)记录精确 v1、作者对照、反侧与费用。最需要分开的口径：UloRL 表 1 的 64K 每步时间与表 2 的 140K YaRN 质量；HCAttention 近似权重/位置的跨设备交接与 CaliDrop 冷分区统计校准；PCL 预测外部规则分值与独立裁判。未复现作者实验。

### [UloRL 2507.19766v1](https://arxiv.org/abs/2507.19766v1)

64K 按四段每步 601 秒，对单段 1240 秒；不把这个步时比较用于 140K 质量。逐段行为概率和 POIS 代理分母不等价。

### [Flora 2507.19786v1](https://arxiv.org/abs/2507.19786v1)

§3.2/图 3 中模板复用已有答案。表 5 相同 8k 样本的长度分布对照不能证明同 token 预算；原 8k 模型短任务均值 46.37，所选分布 44.82。

### [HCAttention 2507.19823v1](https://arxiv.org/abs/2507.19823v1)

§3.2 Eq. 2–5 先用压缩 K 为全部候选评分，再把选中位置和权重送给 CPU；完整 V 仍驻留在 CPU，由它加权后把结果返回 GPU，不重做 softmax。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) 已在磁盘取回完整 KV 之后、视频 CacheFlow 之前写入此分工及双向总账，唯一标记 `SF-2025-ARXIV-2507-19823`。[独立 POST](../_sources/daily-20250730/HCATTENTION_POST_20261123.md)确认生命周期条件是书稿建议，不是论文已验证的原子协议。表 2 的 25% GPU KV 预算在一个模型上 LongBench 同均值但有分项反退；4M 只说明能容纳，不能代替该长度的质量或净速。

### [CaliDrop 2507.19906v1](https://arxiv.org/abs/2507.19906v1)

§3.2 的旧 query 统计只作近似；低相似刷新时正文与 Alg. 2 对 query 选择不一致。表 1 同热分区 128 的均值可升而 Lcc 下降，host 与召回另计。

### [Post-Completion Learning 2507.20252v1](https://arxiv.org/abs/2507.20252v1)

Eq. 3–4 分别监督作答与后缀；外部准确和格式标签仍在，去评估 SFT 的均值低于完整法。停在完成标记不等训练或请求预算相同。

### [Length Representations 2507.20398v1](https://arxiv.org/abs/2507.20398v1)

图 2/3 的强弱单元对照支持部分设置的因果干预；只改首位置和所测 GQA 零样本不奏效，不能当硬限长或不损信息。

### [ARPO 2507.19849v1](https://arxiv.org/html/2507.19849v1)

New #191，`SF-2025-ARXIV-2507-19849`。§3.1–3.2 先用部分额度取完整轨迹，工具实际返回后观察生成熵变化来提议从共享前缀续采，剩余未用额度再补完整轨迹；提出硬／软 credit 处理，硬分配对共享段取对应子轨迹优势均值。表 1 的 Qwen2.5-3B 相对 GRPO 均值 50.4→52.8，MATH500 却 72.0→71.4。§4.6/Fig. 7 的调用减半只限 Qwen2.5-7B 的训练对照；固定组数不锁定独立环境执行、重复前缀 token、调用费或墙钟。高熵只提议分支，不判正确性或信用；Ch33 的树预算与分叉位置已经承载这个义务。

### [FAEDKV 2507.20030v1](https://arxiv.org/html/2507.20030v1)

New #287，`SF-2025-ARXIV-2507-20030`。§§3.2、4.1–4.2/Eq. 9–13：中段经 FFT 按层保频，早期 sink 和近窗保原表示；滚出近窗的 K/V 进入选频递推，读取仍须 IDFT 重建，不是仅扫稀疏位置，也不天然随新增长度恒内存。Eq. 13 的 V 拼接打印为重建 K，Eq. 11 和邻文分别重建 V；不补作确认的实现式。表 1 的 1024 档均值 29.45 对 SnapKV 28.86、FullKV 33.42，HotpotQA 34.26 低于 SnapKV 35.02；§5.3 只是指定 needle 位置和 1024 规模，§5.4 单 A6000/B1 生成 10 token，均不证明等物理字节、全历史无损、常数读出或任意上下文收益。相对于 Ch45 的派生状态，只报告此有限实现候选。

### [RAG in the Wild 2507.20059v1](https://arxiv.org/html/2507.20059v1)

New #303，`SF-2025-ARXIV-2507-20059`。§§2.1–2.5、表 1 与附录表 2/8：MassiveDS 约 1.4T token 的混合库，GPT-4o 的 SimpleQA EM 无检索 .343、全源直取 5 为 .463、全源先取 30 再重排为 .477；其 MMLU social science 反从 .900 到 .891。重排同时扩大候选池，不能隔离排序增益；Qwen3 提示路由在所测任务亦不稳定胜全源，不等专门训练的路由无效。Ch76 已以 reader 效用、固定对照和成本约束路由；只计窗内评价差额，不把早公开的同题框架另当发布。

### [Policy Cliff 2507.20150v1](https://arxiv.org/html/2507.20150v1#S4)

New #358，`SF-2025-ARXIV-2507-20150`。限 §2 假设 2.1–2.3、Prop. 2.4、§4.2–4.4 Prop. 4.3/4.6/4.7 及 §6 的优化边界。在转移固定的有限折扣 MDP 中，奖励小变使最优 Q 小变，但并列最优处硬动作可跳；固定正温度的熵正则是另一目标，软最优分布的连续性不外推到 greedy 或有限步 PPO。不采用文中的诱因或操作。

窄段已写入 [Ch31](../../../../books/part-04-training-system/31-rlhf.md#从-reward-到-policy-objective) 固定 prompt 的 KL 闭式及 reference 支持段之后、`Sequence reward` 标题之前，原目标未改。固定状态下 `δ = max_a |Q_new(s,a) - Q_old(s,a)|`，原第一名的间隔 `> 2δ` 足以保持唯一最优；这是复核者的充分性推导，非论文实测或一般神经 RL 保证。[主会话独立 POST](../_sources/daily-20250730/REVIEW_POLICY_CLIFF_20261123.md#实际写后通过)已通过新段、邻接及章末作者注，只签该实际写入。

### [LRR-Bench 2507.20174v1](https://arxiv.org/html/2507.20174v1)

New #370，`SF-2025-ARXIV-2507-20174`。§III–IV、Figs. 10–11：二维绝对定位简单项接近人类，不代表多视间相机运动／旋转；后两项作者计分的最佳值分别为 GPT-4o 16、InternVL2.5-72B 57，不能当原始正确率（该评分将低于 50 的准确率映为零）。Minecraft 图像类别识别并没检验几何可见性或真实动作，合成数据也不能自动证明无污染。只供已有 Ch66 切片规则作有限例子。

### [MoL-RL 2507.20278v1](https://arxiv.org/html/2507.20278v1)

New #425，`SF-2025-ARXIV-2507-20278`。§§3.1–3.4、4、5.1–5.2/表 1–4：约 3,000 条整理后的交互训练轨迹；反馈文本由 CE 学习，决策 token 由参考 KL 约束，后续 RL 仍依赖执行和正确性检查。Qwen3-8B 的 CodeAgent-Test 基座 83.00、MoL 76.00、再用 Dr.GRPO 87.00。Fig. 3(b) 接近的是纯 CE 与 MoL 后续 RL 的训练 reward 走势；表 4 的 CodeAgent-Test 持出分，纯 CE→Dr.GRPO 为 41.00，MoL→Dr.GRPO 为 87.00，过滤空 `think` 的 CE→Dr.GRPO 为 86.00。表格不隔离同模型同题有／无外环的因果和预算，去部署反馈不等去掉训练监督、不证明服务净省。Ch33 已分训练反馈与部署独立能力，不增配方。

### [TransPrune 2507.20630v1](https://arxiv.org/html/2507.20630v1)

New #591，`SF-2025-ARXIV-2507-20630`。§§3.1–3.3、4.2–4.3/表 1、4、6–7：按 attention/FFN 前后幅度与方向累积做视觉 token 重要度，再可加入指令注意力。LLaVA-1.5-7B 的 TTV-only（表 4）与 TransPrune-High（表 1）均报告 1.56 TFLOPs，TextVQA 分别为 50.9 和 57.8；表 4 的 FastV 为 2.01 TFLOPs、57.2。这是跨表的报告算量比较，不能当逐样本等预算对照。这里只说明内生变化不够表示问句需要的细节；TFLOPs 不等真实时延，Ch23 现有选择信号与可得时点已管理同一取舍。

### [METEOR 2507.20842v1](https://arxiv.org/html/2507.20842v1)

New #676，`SF-2025-ARXIV-2507-20842`。§§3.2–3.4、4.1–4.3/表 2–5：encoder 内逐段剪枝、独立投影后判跨 encoder 近冗余、LLM 按题调整保留量；前两阶段伴随训练，第三阶段才免训练。表 4 同四 encoder 设置、后投影且 576 token，跨 encoder 合作 OCR 65.5、各路单剪 62.4；表 5 平均 242 token，按题 65.0、固定 62.4，但逐层平均保留仍不同。Ascend 910B 的完整配置比较不隔离任一步，也不套用其它硬件。Ch23 现有多源投影、选择支集和分阶段预算已涵盖义务；这里只保跨路可比分项，不把早期标题仓当完整发布。

### [LoRA-PAR 2507.20999v1](https://arxiv.org/html/2507.20999v1)

New #750，`SF-2025-ARXIV-2507-20999`；§3.2–3.4、§4 表 1–4、§5。多教师投票给样本分组，按输出损失的梯度与对角 Fisher 代理选 LoRA 参数，分组各有重叠部分，依阶段更新。LLaMA2-7B，表 1 随机分组 25.85、五票 27.60，单教师无角色扮演 25.32；表 4 的两 epoch 列（训练阶段并不相同），`*PiSSA` .95 的 GSM8K 41.85 对 PiSSA+RL 37.45，同列 MMLU(Dolly) 24.14 又低于普通 LoRA 44.99。不能隔离数据、掩码、训练阶段和选参总预算；多教师标注与梯度统计不是免费。

### [GNSP 2507.19839v1](https://arxiv.org/html/2507.19839v1)

New #184，`SF-2025-ARXIV-2507-19839`；§3.2–3.5、§4 表 3–5。累积旧特征 Gram，按谱阈值投影更新以减少不必要的数据保留，仍付统计与 SVD；可保的是受支持的旧线性输入，不是联合换权后整个模型。表 3 单 GNSP 的 Transfer 61.4、Avg 73.4，对单 contrastive distillation 64.0/72.7，完整三开关 65.7/76.7；COCO R@1 29.0 仍低于 zero-shot 29.9。不能把三者收益都归投影，也不由有限 MTIL 推普遍无遗忘。

### [SGPO 2507.20181v1](https://arxiv.org/html/2507.20181v1)

New #374，`SF-2025-ARXIV-2507-20181`；§3.1–3.2、§4.3–4.4 表 3–6。外部 GPT-4 Turbo 用 SFT 参考生成首批改写目标，PPL 过滤后训 improver；后续同一模型分别原答与在 SFT 参考下改写，赋 chosen/rejected 再 DPO，不是独立人类偏好。表 4 当前 rejected 不变，换原 SFT chosen 为改写，AlpacaEval LC 15.00→20.62；表 6 7B 第二轮 LC 25.2→23.6 而原始 win rate 29.6→34.2。自动评委、长度与同源偏差、首批教师及每轮两份生成/更新均计费。

### [DPPF 2507.20424v1](https://arxiv.org/html/2507.20424v1)

New #491，`SF-2025-ARXIV-2507-20424`；§4–6、§7 表 2–4。用 worker 当前位置近似损失谷边界，实际省略对称分布下均值为零的方向项；鼓励远离均值是有条件代理，仍做共识回拉。表 3 同 τ=4 与表列 25% 通信，ResNet-50/ImageNet 测试误差 DPPF 23.07、LocalSGD 24.11；表 4 另有反侧：PyNet/CIFAR10 用 SAM 时 DPPF 2.89 高于 DDP 2.84。通信比例不是链路流量、端到端时延或全训练成本。

只对理论反侧加深：Thm. 1 假设梯度无偏且方差有界，`λ/α` 是小步长/多 worker 下的距离极限。Thm. 2 与 Appendix E.2 把正项 `D0/(2σ²r^(1−β))` 随 `r` 降误用于总界：后验尺度 `c_r` 允许随半径变，`c_r−1−log(c_r)` 却可升；附录称其他项不随 `r` 变，缺对 `c_r` 的额外约束。不采用「谷越宽，总泛化界必收紧」的结论；该争点不推翻有限表格对照，也不改变准入分。

### [RRVF 2507.20766v1](https://arxiv.org/html/2507.20766v1)

New #650，`SF-2025-ARXIV-2507-20766`；Method/Experiments 的训练设置、ChartMimic 表 1、消融及限制。Qwen2.5-VL-7B 用多次图表视觉反馈和最终结果练 GRPO，最多四轮；测试是单轮、无外部回路。ChartMimic 同基座的代码执行率 RRVF 97.83 对 SFT 69.00，Layout 80.97 对 63.60，但 Type 53.56 对 60.53、Color 46.41 对 51.89。SFT 有真值代码，RL 有额外 rollout、真实渲染和单独部署的 72B 训练奖励／反馈集群，不是同全费的比较；单独部署也不等于独立评价。可渲染、外观或评委分不认证语义正确，未取其他操作域。

### [FMimic 2507.20622v1](https://arxiv.org/html/2507.20622v1)

New #586，**同家族重要修订（论文扩展），不重复评分**。深入审阅仅及 §3.4.3 的关键点跨场景传递、§3.5 的反馈细化角色及相关评价；[VLMimic v1 §3（arXiv:2410.20927v1）](https://arxiv.org/html/2410.20927v1#S3)已公开视频 grounding、分层约束和迭代适配。FMimic v1 §4.6 表 6/7 同为五条视频，增加组合细化后，已见环境的高精度任务组 0.51→0.82、未见环境的高精度任务组 0.45→0.73。证据支持组合细化的有限对照，不单归关键点或接触中的任一部件；其它基线的示教类型和数量不同，§4.9 表 8 处理耗时不是实机全程。仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26 已分离目标适配与反馈验证；不写设备控制、操作或复现，不重收旧核心或改旧日期。

### [Heterogeneous Agentic AI 2507.19635v1](https://arxiv.org/pdf/2507.19635v1)

New #83，`SF-2025-ARXIV-2507-19635`；完整 v1 PDF §§3–5、表 4–5/Fig. 8–9。任务 DAG、跨设备数据和节点带宽约束放置，编译路径拟做硬件特定 lowering；§5 使用有实测就校准、否则配合 roofline 的模型，评估 Llama 3 8B/70B、FP16/FP8 的连续负载模拟，硬件供应不受限。TTFT 250ms/TBT 20ms 是互动筛选入参，H100::H100 是同质 TCO 比较线；离线另优化 tokens/s/$，不是实机多节点 SLA 或无排队时延。

### [CWMI 2507.19855v1](https://arxiv.org/html/2507.19855v1)

New #196，`SF-2025-ARXIV-2507-19855`；§III–IV/Eq. 7、§V-A/B。CPM 预训练用筛出的约 20 万视频-文本对，成对 PhysiCa-Bench 用模拟生成后人审；在该自建基准兼作微调与评估时，不与独立 PIQA 协议混算。§IV-D 的实测评分是给定前提和 `CPM(Premise)` 后的候选文字条件概率，不是正文也描述的逐候选仿真误差。去干预损失的 causal consistency 87.6→43.2，但仍有 85.3 accuracy；这两个分母不替真实反事实、实机行动或运行权限。

### [Conformative Decoding 2507.20956v1](https://arxiv.org/html/2507.20956v1)

New #728，`SF-2025-ARXIV-2507-20956`；§3.1/§4 Eq. 3 与 Figs. 2–3。写作设置在指令端 top-p 截断后用基座重权，不复活已排除 token；对照同 p=.95，组合配置 γ=.5，文本开头和固定生成设置是条件。采 OLMo 7B/OLMo 2 7B 的有限叙事评价，跨题多样性改善不代表每题创意或人工质量无损；预实验把混合放在截断前会折损质量。每 token 的两个 checkpoint 前向与两套状态照付，不推广 DPO 必损多样性或成本等同单温度。

### [PITA 2507.20067v1](https://arxiv.org/html/2507.20067v1)

New #309，`SF-2025-ARXIV-2507-20067`；§4–6/Alg. 1、表 1–2。学习由上下文/动作指向相对参考输出偏好的代理，用当前诱导策略收集比较；不直接借现成基座的 logits 当方向，也并非免偏好模型训练。GSM8K 表 1 的 pass@1 基座 69.1、PITA 77.11、Q# 78.4；PITA KL 6.15 又高于 Q# 2.65，不能把改善说成更贴参考。特定线性奖励假设下的理论不认证实际网络；比较采集、训练和推理附加读出按全费计。

### [LLMControl 2507.19939v1](https://arxiv.org/html/2507.19939v1)

New #238，`SF-2025-ARXIV-2507-19939`；§4.1–4.3/§5 表 1–3。普通图文生成里，path clip 多边形的空间编码与对象外观文本拼接，mask 限 cross-attention；结构参考是独立的 self-attention 注入，原文直认深层可泄漏外观。表 3 移除 mask 时 CLIP 0.3222→0.2911 而 FID 8.44→8.46；表 3 CLIP 列箭头与表 1 相反，不据此把单指标改作几何分数或宣称显著。文本/布局构造、掩码和参考特征都付费，不看身份复现或操作用途。

### [MAJ-EVAL 2507.21028v1](https://arxiv.org/html/2507.21028v1)

New #764，`SF-2025-ARXIV-2507-21028`；§3/§4.3、§5.4、附录表 1/4 的 StorySparkQA 行。文献抽取评价维度与支持段，生成角色、先独评再讨论并汇总。相同 Qwen-3-235B 的 Simple-Role 与完整法总体 Spearman .42→.43，答案相关度同 .43；Claude-3.7-Sonnet 的 .43→.47 但表 4 的 grammar Spearman .14 低于同模型 G-Eval 的 .20。模型熟悉语料、角色重采和讨论全费未隔离，关联及裁判内部一致性不等真值或取代人评。未采临床分项。

### [Probabilistic Laplacian Eigenmaps 2507.21040v1](https://arxiv.org/html/2507.21040v1)

New #769，`SF-2025-ARXIV-2507-21040`；§§3–4、Figs. 2–3。代理邻接用逐行 softmax，概率解释只属于 A；A−I 行和为零且可含负对角，不再是概率混合。推导依赖行球面/零均值及投影初始化；§4.1 特定初始化下层数增加还会聚团。§4.2 是 Shakespeare nanoGPT 和 16×16 ImageNet 的朴素小 ViT（约 26% 的原基线，不是同设置 40% 强基线比较），§4.3 GH200 GPT-2 小规模仅看训练损失。先核残差/Norm、相同设置比较、kernel/全训练费用，不推所有 Transformer 实际在作该概率推断。

### [GQSA 2412.17560v4](https://arxiv.org/html/2412.17560v4)

Replacement #999，**重要修订，不重复评分**。据 [Hume 独立定点对读](../_sources/daily-20250730/ENTRY_HUME.md#三条-replacement只保本次可证差额)，[v3](https://arxiv.org/html/2412.17560v3) 的表 5 与 [v4 附录 A/表 5、C/表 7、L/表 14](https://arxiv.org/html/2412.17560v4#A1)并非同一组结果。v4 补制备资源与精度：A100-40GB 的 7B BQPO 9.3 GB／5.1 h、E2E-OQP 7.6 GB／4.2 h 是分阶段记录；W4A8S50% 的 7B/13B PPL 与新增 Qwen2.5 不是同条件 kernel 或服务速度，不沿用旧 weight-only 倍数。仅报告，不改家族原日期或 Books。

### [ProfilingDiT 2504.03140v2](https://arxiv.org/html/2504.03140v2)

Replacement #1108，**重要修订，不重复评分**。[v1 表 2](https://arxiv.org/html/2504.03140v1#S3.T2) 对 [v2 Wan2.1 表 2](https://arxiv.org/html/2504.03140v2#S3.T2)，仅 480P／81 帧延迟单位 `ms→s`；`497/249/247` 和 `2.01×` 表内不变，不自行换算、不认作新跑，不采用绝对延迟或 SLO。仅报告，不改家族原日期或 Books。

### [MoPPS 2507.04632v3](https://arxiv.org/html/2507.04632v3)

Replacement #1234，**重要修订，不重复评分**。[v2 主表](https://arxiv.org/html/2507.04632v2#S4.T1) 对 [v3 主表](https://arxiv.org/html/2507.04632v3#S4.T1)，1.5B DS 50.54→52.00；MoPPS 与 w/ prior 五项及均值互换（51.67↔51.83），训练 rollout 列不换，7B 两行不变。[32,768-token 附录 D/表 5](https://arxiv.org/html/2507.04632v3#A4.T5) **v2 已有**，v3 只改 DS 四项与均值 53.17→53.85，训练 2933k 和两条 MoPPS 行未变。两表分别读；每题 16 次测试均值不等训练 rollout 数，不猜重跑。仅报告，Ch33 既有同质量与总费边界不变，不改家族原日期。

## 5. 缺口与下一步

- 本窗可执行项已清：来源和候选的限定证据、Books 取舍及两处实际写入均经独立复核。
- **本窗终态保留项：来源**：[机构停点与重开条件](../_sources/daily-20250730/SOURCE.md#coverage-作者终点)分开日期夹点、精选页、空 release 和失败入口。Anthropic Research、Google Research Publications、Meta FAIR、DeepSeek Research、Z.ai、ERNIE、MiMo、MiniMax 的指定缺口只待本窗可定日原目录或对应具名原件；Qwen 旧权重仅接受可定位的公开记录，混元仅用户解除才重开。已证子流不被缺口抹掉，定点重开条件按所引原件；缺口不用于正面证据、不进入 Books、不支持无遗漏断言。
- **本窗身份保留**：[STAG 与 MegatronApp](../_sources/daily-20250730/SCREENING.md#版本与早公开定点)只按具名可定日正文或实质增量重开。[SmallThinker](../_sources/daily-20250730/SOURCE.md#smallthinker-制品与论文)制品/框架为 07-27，独立论文披露差额缺可定日早期原件；公告身份和技术初评不构成候选或 Books 证据。FMimic 只计相对 2024 的已准入差额，不以期刊日期代公告。
- **窗外**：Qwen 官方项目表的 07-30 发布不入本窗；K2 的 07-22 同核心不重计。两者均不移动旧日期。

## 6. 复核

复核者：主会话（非作者，与 Hume 分批核对准入、逐项证据、Books 写后及整日）
结论：通过

[实际日级复核](../_sources/daily-20250730/INDEPENDENT_DAY_20261123.md)汇总独立覆盖、抽检范围、证据点修及两处书稿写后。30 条采用记录与证据标题一一对应，结构、链接及 diff 校验通过；终态保留项仍受 §5 限制。
