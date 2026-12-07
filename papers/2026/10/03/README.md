# Daily Research — 2026-10-03

**规范：** V3
**窗口：** 2026-10-02T09:00:00+08:00 ～ 2026-10-03T09:00:00+08:00
**窗口说明：** 按用户 2026-11-21 授权仅补遗漏；原滚动窗、候选日期、评分、链接及有效证据不搬移。
**补充窗口：** 2026-10-02 ～ 2026-10-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T11:08:40+08:00

## 1. 结论

原滚动窗对 14 个每日来源作有限检查，确认候选、候选证据审阅及 Books 修改均为 0。北京时间 10 月 2 日自然日补查覆盖了原窗口起点前的官方 arXiv 公告，以及更早公开的 Qwen Code nightly。当前表新增 14 个家族：九篇精确初版、四个原家族的重要修订、一个精确发布。九篇达到标准审阅，其中四篇因具体采用命题加深核查；四项修订及版本契约只深入受影响部分。四处实际 Books 写入及增量整日报独立复核通过。

原滚动窗检查记录于 2026-10-03T09:17:44+08:00；其有限发现中 8 条标记10/02的条目已作具体判断：Google FL博客是旧论文传播事件，不是机制首次公开或已审重复；Anthropic Academy是工程师培养与合作公告；Meta六条为数学研究，其中两条相近题目读完整摘要后仍没有建立本项目模型/系统机制增量，其余四条标题范围关闭。它们的10/02日期未全部核实为北京时间落窗，不列确定候选，也不以日期含糊掩盖贡献判定。

[arXiv 官方排程](https://info.arxiv.org/help/availability.html)给出的正常公告对应北京时间 10/02 08:00，早于原滚动窗起点、在补充窗内。补查依据官方 New / Cross / Replacement 的实际身份，不把宽清单的命中条数视为候选数，也不把提交字段当公开。校准 KV 评分、部署适配状态、优化器增量和草稿重选各有可迁移的设计差额；实验仍限作者配置，不证明任意并发收益、真实控制安全或采样等价。具名目录限制和已更正量保持隔离。

## 2. 来源覆盖

原 query 与停点见[原窗口来源记录](../_sources/daily-20261003/SOURCES.md)及[原准入记录](../_sources/daily-20261003/ADMISSION.md)。新增公告分组、同一版本的首公开判据、负侧及停止位置见[补查来源](../_sources/daily-20261003/SUPPLEMENT_20261122.md)。下面的“已检查”仅指明示的有限切片；没有全站完整性声明。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/)原首屏9条；补查 [News RSS](https://openai.com/news/rss.xml) 的 10/02 日期线索三项，各读原页核心 | 已检查 | 两客户实践与一宏观随笔贡献关闭，RSS 日期不等原正文首公开 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)有限首屏，初始timeout后恢复；[News](https://www.anthropic.com/news)发现10/02 Academy并读核心全文 | 已检查 | 培训公告贡献关闭；不要求不影响处置的日时刻恢复 |
| SRC-GOOGLE-AI | 原有 Blog 两入口、TEE/FL 精确原文判定复用；补按日看两个官方 RSS 各 100 项，DeepMind 无日期命中、Google Research 命中同一 FL；[pubs](https://research.google/pubs/) 仍仅年级/未来发表 | 已检查 | pubs 逐日首公开定位受阻，§5 隔离；不把全年目录当日扫描 |
| SRC-META-AI | Research空文本后恢复[Publications首屏](https://ai.meta.com/results/?content_types%5B0%5D=publication)，6条10/02数学题到9/24；两项完整题摘、四项标题范围关闭；[Blog](https://ai.meta.com/blog/)最新7/27段 | 已检查 | 当前原页日期不证明精确首次公开；已明确范围关闭的不另建日期请求 |
| SRC-QWEN | 原 [Research](https://qwen.ai/research) 动态目录无卡片；补 [npm 登记](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 定位 [exact nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20261001.a7deb01bcb)，与相邻真实版本比较 23 个 delta commits，定点读有契约变化者 | 受阻 | 工程 release 已处理，不替代模型研究索引 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)最新V4.1导航→[Flash原页](https://www.deepseek.com/news/deepseek-v4-1-flash/)明确9/10 | 已检查 | 有限最新入口无确定窗内事件，非所有原站零发布 |
| SRC-MOONSHOT | 原 Blog、组织 10 个更新库；[Kimi Code Release 定点核](https://github.com/MoonshotAI/kimi-code/releases) 仅窗外安全/revert；补查 [npm 包登记](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 无同日匹配 | 已检查 | Updated 不是发布时刻；包的日期切片不是整个机构的研究覆盖 |
| SRC-TENCENT-HUNYUAN | 原滚动窗实际读取官方 Research “全部”page 1 的有限切片；自然日补查按外部访问约束不复访或换入口 | 受阻 | 原读取不证明补充窗覆盖；仅留 §5 的许可原件恢复条件 |
| SRC-ZAI | 首查[Research时间排序](https://www.zhipuai.cn/zh/research)，top8/26；[release notes](https://docs.z.ai/release-notes/new-released)top8/26→8/18 | 已检查 | 最新段无确定窗内事件，不扩历史报告 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)无日期SeedRealtime卡片→原页恢复8/05；[Publications](https://seed.bytedance.com/en/public_papers)第1/13页20/242，Newest→oldest top8/18 | 已检查 | 止于旧日期首屏，不扫描242项库存 |
| SRC-BAIDU-ERNIE | [中文Blog](https://ernie.baidu.com/blog/zh/)第1/2页，最新5/09、之后旧条目 | 已检查 | 有限最新页无确定窗内事件 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)Paper8条top6/29；首条纠错[工具重复原页](https://mimo.xiaomi.com/zh/blog/mimo-v2-6-tool-call-repetition)浏览器恢复9/27，API更新9/25 06:00+08 | 已检查 | 其余Blog无目录日期且未有逐日完整列表，§5隔离该覆盖断言；已知纠错窗外 |
| SRC-MINIMAX | [英文Blog](https://www.minimax.io/blog)、[中文Blog](https://www.minimaxi.com/blog)→minimax.cn/blog最新8/13，有限首屏停止；[Agent TechBlog](https://agent.minimax.io/docs/techblog)仅空导航 | 已检查 | Agent动态目录缺dated文章，§5隔离；双语Blog不当全站零发布 |
| SRC-ARXIV | 原 recent 和 submittedDate 查询隔离；补查 10/02 [官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-10-02) 的 12 类分组，按主题和具名线索读取完整题摘及关键修订，详见补查停点 | 已检查 | 原 Agent/RAG/Memory API timeout 非零；自然日官方清单替代常规公告发现，不声称所有分类逐项或作者站零遗漏 |

没有实际事件触发按需来源；本日周六，不加载每周来源、不提前创建Weekly。历史1～2月额度暂停维持，不恢复任何历史cursor。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AgSpec](https://arxiv.org/html/2610.01108v1) | 2026-10-02 | 会话和按输出形式的代码索引与 verifier 反馈联动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 scaffold 和工作负载的索引、长度预算取舍 |
| [EchoPress](https://arxiv.org/html/2610.00412v1) | 2026-10-02 | 真实首块重建校准每层/KV head 的虚拟评分；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，首块校准与全局逐出 |
| [JEPA-TTT](https://arxiv.org/html/2610.00722v1) | 2026-10-02 | 固定部署动力学变化下，分离 episode 重置与 predictor/optimizer/replay 延续；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，测试时更新与 episode 边界 |
| [Commute-Time-Preserving World Models](https://arxiv.org/html/2610.01373v1) | 2026-10-02 | 残差位移和 logdet 保留谱尺度，以特定对称环境度量服务目标规划；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25「Latent Geometry 不等于 Planning Cost」](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-geometry-不等于-planning-cost)，不新增通用控制代价命题 |
| [From Gradients to Capabilities](https://arxiv.org/html/2610.02179v1) | 2026-10-02 | 分开监督权重、当前梯度与共享动量造成的表面 teacher 更新同向；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 多 Teacher](../../../../books/part-04-training-system/29-sft.md#多-teacher-debate-把-supervision-变成版本化的集体状态) |
| [DRelay](https://arxiv.org/html/2610.01439v1) | 2026-10-02 | 全块读取仍在 proposal 层，沿已选 prefix 作有限候选重选；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 并行草稿](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) |
| [When Do Causal World Models Help Modular LLM Agents](https://arxiv.org/html/2610.00012v1) | 2026-10-02 | 反事实接口可识别与能被动作消费者利用是两个条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限诊断的提示与结构化工具差异，不建立通用读出机制 |
| [LEGO-OPD](https://arxiv.org/html/2610.00333v1) | 2026-10-02 | 按 prefix 的视觉变化校准跨教师语言先验与图像差，区别混合整份分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 prefix 三份评分的具体训练变体，未授通用惯例 |
| [HAWK](https://arxiv.org/html/2610.00623v1) | 2026-10-02 | 训练 drafter 匹配替换上下文造成的 target 预测位移，而非仅追原轨迹；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知特征与训练支持轴的受限实现对照 |
| [LumoTree v2](https://arxiv.org/html/2609.23900v2) | 2026-10-02 | 重要修订：提交状态的材料化边界及树路径采样前提；不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，逻辑 prefix/processor 状态及 hybrid 原子提交；不采用受纠错的量 |
| [EfficientRollout v2](https://arxiv.org/html/2606.18967v2) | 2026-10-02 | 重要修订：计时实现、重复试验与顺序消融证据；不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 rollout](../../../../books/part-05-inference-system/48-speculative-decoding.md#agent-与-rollout同一提交原则遇到新的状态边界)，机制不变 |
| [Unbiased Top-k Estimation for On-Policy Distillation v2](https://arxiv.org/html/2609.34447v2) | 2026-10-02 | 重要修订：纠正实际训练耗时及相对开销，不改固定 prefix 梯度命题；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 Distillation](../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher)，未采用旧时间 |
| [RoboActualizer v2](https://arxiv.org/html/2609.36413v2) | 2026-10-02 | 重要修订：realization 的语言条件、干净目标及实验预算纠错；不重复评分 | 深入完成 | 仅报告：修正原实验协议，与原初版边界分存 |
| [Qwen Code v0.24.7-nightly.20261001.a7deb01bcb](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20261001.a7deb01bcb) | 2026-10-02 | immutable tool result 的发布/读取和有界归属恢复改变精确版本契约；2 + 2 + 1 = 5 | 深入完成 | 仅报告：预发布的实际差额，不授上线、通用 exactly-once 或防护保证 |

## 4. 证据与知识整合

原滚动窗没有候选 Evidence 或 Books 采用链路。[原准入记录](../_sources/daily-20261003/ADMISSION.md)支持具体关闭或窗外停止，不代替自然日补查。Google 旧论文未见有效本地审阅，不称“已审重复”。以下是补充窗口的版本化结论；均未独立执行代码或复现实验。四个实际采用点以[写前提案](../_sources/daily-20261003/PRE_20261122.md)对照评议，仅落已授权的四处，不把提案当写后收据。

### [AgSpec](https://arxiv.org/html/2610.01108v1)

§3.1–3.2、§4.1–4.4、Appendix A：把只为一次请求建检索库，改为会话/已打开的工作区/离线静态语料三种寿命，索引实际 emitted diff/tool 序列的形式；按 target–role 离线估计可付费的上界，再用验证接受情况修正长度。验证权不转给 corpus，满 cap 时的接受量有截尾。单 RTX PRO 6000 Blackwell 96GB，vLLM 0.17.1、TP1、三种 4-bit 约 24–27B target、greedy、16K 最大 context，以 batch 1/16 的 token throughput、仓库任务与接受长度为证据；不是生产多租户、开放采样或 SLO。Fig. 6 的 emission-form 收益主要在首轮，后续已积累同形文本；Fig. 7 同 workload 下固定长草稿由单槽有利变成 batch 16 不利。前者是 trace replay，不能与在线延迟归因混用。索引驻留、会话隔离、global provenance 与拒绝成本仍在；这里只保配置对照示例。

### [EchoPress](https://arxiv.org/html/2610.00412v1)

§2.2–2.4 的虚拟块评分读取 prefill Q/K，重建首块用于每层每 KV head 内的分位映射，真实首块分数保留。§3.4 Table 1 在 Qwen3-8B 的 RULER-4K 子集、高逐出下，分层分头映射优于一张全局映射；长上下文不是一律更准，32K 高逐出和长文代码补全有反侧。§3.3/Appendix B 的单 A100 80GB、BF16/FA2、batch 1、128K 合成计时中，Qwen3-8B 的 **压缩附加开销**约 77.02→3.94 s，但**含压缩的 Prefill**约 112.16→38.16 s。质量用两种 8B、BF16/SDPA、greedy、LongBench/RULER，不与计时当同一实验，输出上限随任务；并发 SLO 未测。只压 Prefill，不解决长期 Decode KV 增长；Ch45 新段只采首块锚和分数预算，不采用跨负载倍率。

### [JEPA-TTT](https://arxiv.org/html/2610.00722v1)

§3–4、Table 1、§5：动作空间/观察映射/评分固定，动力学只变化一次并持续；冻结 encoder/reward，通过真实动作和紧随的观察自监督更新 predictor，跨 episode 保参数、AdamW 状态和 replay。PushT/Two-Room/Reacher/OGBench-Cube 各两种 shift，三独立部署、每个 500 episode；同一套 CEM/reward 的 frozen JEPA 对照以及 compute-matched sparse、dense stream、dense replay 分开。后两者的汇总 best 0.671→0.678、AUC 0.548→0.571，反对“全部增益来自 replay”；密集窗口覆盖也有用，同样不是无条件获益。更低 latent MSE 与规划得分是两阶段证据，作者仿真不覆盖再次变动、同一模型跨任意任务或真机安全；不拿局部规划指标作为在线更新净成本。Ch25 接在 episode reset 分支之后。

### [Commute-Time-Preserving World Models](https://arxiv.org/html/2610.01373v1)

§3.3–3.5 Theorem 1/Corollary 1.1、§4 Table 1、§5：位移预测在确定性、可逆环境、固定点和相应谱条件下配合协方差 logdet 正则，能保留慢方向的逆平方根特征值尺度；平方 L2 对应秩截断的往返度量，不等同于任意有向动作成本。离散网格的已知谱与连续像素控制是不同证据；六个连续任务三个 seed 的 CEM 对照，100-step 难度下 Two-Room 有明显差距，但 PushT 中双方都明显下降，参数量/实现亦不同。不外推任意 stochastic 动力学、真实执行安全或更省计算；Ch25 已讲对称几何不替有向可达/控制，保这个受限构造作日报佐证。

### [From Gradients to Capabilities](https://arxiv.org/html/2610.02179v1)

§3–5、Table 1、Figures 2/4/5/7、§7：同样的域权重不代表同样的域内长度权重，扩展 response cap 会改变有效监督人口；固定 checkpoint 才可比 raw gradient 与 optimizer update。六个受控 batch 中两种规则的 raw 梯度平均 cosine 0.68、用同 saved Adam state 后模拟参数更新 0.96；按 teacher 比较时，扣掉同状态下将当前梯度置零的 update，域内增量几乎不相关，改成共同输入才回升。五训练 seed 小模型的 4-domain 平均成绩掩盖分项变化、共享 moment 与 BF16 位级变化不能认证监督协同；主实验 Qwen3-1.7B、四个教师、500 步，8K cap 是部分对照，不能外推规模或每次都改用 SGD。Ch29 实际只采权重、历史与增量分账。

### [DRelay](https://arxiv.org/html/2610.01439v1)

§3–6：native greedy 第一个错误中正确候选常在 top-16；单编辑 oracle 不等上线结果。全块读出只看草稿候选证据，因果 selector 可 keep/repair 并沿已选路径推进，单条结果由 target 核验；训练后缀的 teacher-prefix 与线上 prefix 不等。Qwen3-4B/8B、单 H800 推理，主表温度 0/1、15 提案/top-16，八组数学/代码/对话/指令数据；多并发只在两个 greedily decoded 测试组。去 Global Read 的 accepted length（口径包含 target token）7.58→7.16，额外 selector 单轮约 0.55 ms；这是提案路径收益与费用，不证明转换后任意采样 law、各负载 net gain 或生产 SLO。Ch48 写入全块 proposal 读出与提交分责。

### [When Do Causal World Models Help Modular LLM Agents](https://arxiv.org/html/2610.00012v1)

v1 §3–7/表 1–2：观察条件的低误差不保证干预后的条件误差；要求未消解的 back-door/shift 条件，介入样本满足覆盖，局部机制/组合误差不能淹没增益。APIBank Stateful 的具类型接口与可执行前置条件对齐，发现边和 oracle 边提高有限点估计；零样式可读性的原始因果边在 retail/ALFWorld 可能不增反退，补提示又同时改变注意力分配，不能归功于图本身。作者定义模块和 oracle、集中 trace、单 seed 或较宽区间，模型与测试设置按实验 cell，不能拼总体；不代表隐私联邦实现、通用自主或实际工具安全。已有表示/动作职责不变，本次仅报告诊断对照。

### [LEGO-OPD](https://arxiv.org/html/2610.00333v1)

§3.2/Fig. 2、§4/Tables 1–3 与 Appendix D：在同一个 student prefix，用语言老师作 prior，并用另一老师有图/去图的 log 概率差作为视觉信号；按后者自身 KL 位移定预算，组合成一份 OPD 标签。去图不是图像边缘化、跨老师组合不自动是真实后验；二阶近似对大位移会超目标。Qwen3-VL-2B 学生、4B 对应教师、top-16、AdamW 200 步、同数据预算下，固定过强视觉系数使文本和部分多模态推理退步；相同教师组合的 H-OPD 及固定系数有对照，但多个评测采样 seed 不等独立训练复现。三份前向、词表归一、采样与长序列费用仍在。Ch29 已分视觉条件反事实与教师职责，暂不把该训练配方升格为长期惯例。

### [HAWK](https://arxiv.org/html/2610.00623v1)

§3–4/Table 1–5/Appendix B：相似度选层和池化 target 的视觉特征减少 drafter 读取；另一条训练信号比较同位置“原 prefix 与替换 token 后 prefix”的 target 预测位移，比仅在替换上下文做直接蒸馏更利于后位接受，且没有使候选取得 target 权限。主证据 SmolVLM-256M、单 RTX A5000、BF16、batch 1、4K 输入/500 输出上限，十个测试每项 80 问，greedy 与 T=1 分读；过强 pooling 抹去收益，两个 7B 模型仅同小训练预算的 EAGLE-3 对照。作者未报任务质量，也未度量并发 SLO；加上离线特征、受扰动 target 前向和训练费后，不从接受量推全部净收益。仅作特征与训练对照实例。

### [LumoTree v2](https://arxiv.org/html/2609.23900v2)

LG/Replacement；只取 §III–V 的受影响命题：branch scratch 读取自己的因果 ancestors，recurrent/conv/KV 必须沿同 materialized accepted path 发布；新 emitted 但未被 target 消费的 token 要独立标识。受限 synthetic recurrence、选词与 attention 检查各有边界，不能相互认证端到端概率。窗外 [v3 §VII-F](https://arxiv.org/html/2609.23900v3) 明示 presence/frequency/repetition penalty 要按每个候选的逻辑历史，旧数值及整条轨迹保证不可采，且 top-k ties 与 min-p 仍有差异。仅用它界定 v2 失效，不把 v3 复测移日、不按新家族评分。Ch48 已分别拥有 history-dependent processor、状态等价及 hybrid 原子提交，不改书。

### [EfficientRollout v2](https://arxiv.org/html/2606.18967v2)

对比 [06-18 原家族](../../06/18/README.md)：v2 §5/表 2 还改变 W4 drafter 的 CPU 等待成本；附录三 paired seeds 是 Qwen2.5-7B 的 rollout/full-step 复核，表 7 组件序列基于同一更早执行路径，与表 2 不是同一次计时，不能把新旧最大降幅的差全归给自起草算法。已知早段 compute-bound、策略漂移与完整 step 分母的机制结论仍成立，保全部 rollout、重算和优化器 step 不被吞吐代理替代，不重写原证据或扩展线上吞吐。

### [Unbiased Top-k Estimation for On-Policy Distillation v2](https://arxiv.org/html/2609.34447v2)

[09-30 原家族](../../09/30/README.md) 已采用固定 prefix 头部原概率和尾样本补项。v2 §5/Table 4 改八组总训练耗时，最大相对增加约 6% 不再是约 2%；保 1.7B/4B 学生、Qwen3-8B 教师、8×H200 与同 `k` 对照，不能把局部 `k+1` 坐标数当全 vocab 前向、归一或更新成本。Ch29 未采旧的 2%，固定 prefix 的条件期望与完整 rollout 区别不变。

### [RoboActualizer v2](https://arxiv.org/html/2609.36413v2)

保 [10-01 原家族](../01/README.md) 的冻结 V-JEPA 编码器/双分支结论，只审 v2 §3/Eqs.3、6–7、§4 与 B：实现端仍显式读任务语言，损失对 clean 样本误差计权，RoboTwin 的训练分母是每任务 50 个 demonstration；LIBERO 4 次 Euler 去噪与 10 步 action 执行不同，性能表分项改变不由相同总体均值覆盖。v2 没认证新全面真机边界，不移入后续版本证据。

### [Qwen Code v0.24.7-nightly.20261001.a7deb01bcb](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20261001.a7deb01bcb)

[实际版本比较、官方日期与 PR 停点](../_sources/daily-20261003/SUPPLEMENT_20261122.md#qwen-code-发布真实-delta-而非累计-changelog)。发布前，物理执行结束、关断回执、字节校验和公开投影可能各在不同时钟；本次 release 改变的是恢复沿原 operation 保留身份、显式区分拒绝与期限/占有者变化，以及将已提交的工具结果异步投影给受权限控制的读者，读取不会再执行命令。Hosted MCP 的原 owner 回收与 Broker fencing 不放松；公开结果权限、原始字节与共享预览不默认打开，private ACP child 尚未接生产 caller。作者分开的 Java、浏览器、故障测试和 bounded storage fixtures 不能合成真实端到端的生产保证，也不授任意 exactly-once。只报告差额，不复述绕过或将前一夜已有 approval/unknown 机制再次收录。

## 5. 缺口与下一步

无可执行待办。以下外部保留项已隔离，不计作正面覆盖或证据。

本窗终态保留项（已隔离）如下，不评分、不进入Books、不支持正面证据、Coverage、无遗漏断言或安全/性能保证；每项保留定点重开条件：

- [Qwen研究索引](https://qwen.ai/research)：Web与浏览器都没有材料卡片，旧站停于2025，限定补搜索为空。需要原或补充窗口的官方有日期列表/具体模型原文（含修订说明）；可接受官方原页、RSS或带公开日期的作者发布。工程 release 只改工程覆盖；恢复后只重开对应窗和相关 family。
- 腾讯混元官方动态 Research：自然日增量按明确外部访问限制不复访、不换入口或使用镜像。只有用户提供允许使用且可核验的目标日官方原件时定点重开；不使用历史滚动窗记录给自然日覆盖或候选签字。
- [Google publications](https://research.google/pubs/)：首屏只有年份且混有2027 to-appear，无法将潜在主线论文映射首次公开日。需要官方逐日新增记录或具体相关family的首公开正文+时刻；当前不把年级库存计零。可接受作者有日期原页/官方公告；只恢复相关条目，不全抓11573项。
- [MiMo其余无日期Blog目录](https://mimo.xiaomi.com/)：最新具体纠错已恢复9/27，其他卡片的首公开时刻/逐日列表没有取得，不能由一条旧日期证明全目录无新文。需要窗口内官方有日期切片或具名新原页；可以官方Blog日期或作者同family公告代替，定点核身份/事件后再贡献准入，不重读旧论文池。
- [MiniMax Agent TechBlog](https://agent.minimax.io/docs/techblog)：当前返回导航、没有dated文章，不能支持该入口无发布。需要本窗官方dated目录或具名相关原文；可用官方技术文章/RSS/Release同family字段替代。只重开Agent本窗切片，已有双语Blog检查不推倒。
- arXiv Agent/RAG/Memory 主题[API](https://export.arxiv.org/api/query)：原提交代理查询 timeout/HTTP000，不记零命中。补窗常规批次改用官方公共公告及主题定位，不凭它补签原 API 成功；具名异常线索须可验证的公告/作者稿，只定点恢复，不能将旧提交结果自动入池。

窗外线索（不属于本窗，不阻塞本日完成）：[Toward provably private learning from federated data](https://arxiv.org/abs/2609.31494)，v1提交原值9/25 16:34:25UTC、v4提交9/30 02:32:53UTC，均不是本窗首次公开证据。root定点查九/十月Report及Books未命中，不称已审。准确首公开仍需官方announcement/作者更早原页确认，之后仅重开真实归属日报与其必要TEE/privacy命题。历史当前暂停，本轮不启动恢复。

窗外 [Kepler 作者正文](https://www.wensenwu.com/thoughts/kepler) 显示 2026-09-01，已披露同核心，不按本日 arXiv 重计；若需研究只在授权归属日定点恢复。`LumoTree` v3 只用于指出 v2 结论不可采用，未纳入本窗，也不修改其他 Daily。

## 6. 复核

复核者：root（增量非作者）。

结论：通过

核对补窗 14 家族的版本日期、机制与必要反侧。重开九篇初版有关方法、对照/局限，四项采用分别实读第45、25、29、48章写后正文、前后接续与各章末注，图区和吞吐数据未写入生产保证。四项重要修订只核受影响命题，不扩大到所有版本；LumoTree 只以窗外纠错识别 v2 的不能采用处，不倒填窗外结果。Qwen 确认真实相邻 delta 与发布时间，不扩为全库；代表排除包括已有部署原件的 Kepler、未实质变化的修订及限定范围的题摘。来源表的有界切片和未覆盖条件不支撑无遗漏。目标 V3、相对链接和限定差异检查通过；旧滚动窗无候选与原复核仍是历史层。

### 原滚动窗复核（历史）

原复核者：root（非作者）。

原结论：通过

root实际核Google Blog核心、对应arXiv完整题摘/history及v4两段决定性机制、Anthropic Academy核心公告、Meta Gaussian/Alpha-Cycle两完整题摘、四条明确数学标题范围及arXiv正常公告排程；同意具体关闭，不把模型相关理论一刀切，也不把submit字段当公开日期。当前候选0，没有候选全文或Books写后待验。

实际负侧范围是8条10/02日期发现（Google1、Anthropic1、Meta6）的上述核心/题摘/标题层级。root追加实际打开kimi-code 2.1.1/2.1.0 Releases安全/revert说明及9/24资产、9/23日期，MiMo具体纠错原页9/27与API9/25 06:00UTC+8；确认两具名安全/纠错信号窗外停止，不冒充本日Evidence/Books审阅。root已实际审阅14来源有限范围/停止点、隔离及六部分处置，修正了Hunyuan日期/读取条数易混措辞和非作者范围记录。未声称独立全文重读所有来源卡片、旧API命中或数学附件。本轮额外跨模型复核未启用；非作者独立智能体复核已执行。

额外独立终审者oct03_accept有限检查本日六部分/来源与合同，发现A3成功query编号含混及A5四负侧缺具体标题身份；已分别改为第1、2、4组成功、第3组timeout，并补四真实标题及具体范围理由。完成态接口另将§5明确标为终态保留项、§6通过结论独立成行；没有改校验器或扩新材料池。

机器检查：作者与root实际运行完成态V3校验通过；三新增文件用 `git diff --no-index --check /dev/null <文件>` 检查，无空白错误，普通限定diff-check也无错误。root另实际核限定cached diff-check与三文件尾空白，无错误；这些机器结果不能替代上述语义复核。本轮没有stage、commit或push，保留运行前所有staged/unstaged改动。
