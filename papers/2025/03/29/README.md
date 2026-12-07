# Daily Research — 2025-03-29

**规范：** V3
**窗口：** 2025-03-28 ～ 2025-03-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:45:04+08:00

## 1. 结论

北京时间 03-28 的约定来源和主题已按实际可取范围审阅，本日经非作者独立验收通过。36 个家族中，16 项标准审阅、20 项深入审阅（含 8 条不重复评分的实质修订）；Books 处置为 34 项仅报告、2 项实际整合。Ch27 保留配比、模型规模与试训步数的联合选择，Ch5 保留末层异常坐标读出及反例；两处均经独立 POST。外部缺档与日期限制见 §5，不以本日通过断言来源无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [03-28 Research Index 官档及官方 RSS 的 03-27→03-31 夹档](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点) | 已检查 | 所核 Research/RSS 无当窗条目，不外推全站 |
| SRC-ANTHROPIC | [03-28 与 04-02 Research 档、03-31 News 实档](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)，按 `publishedOn` 区分窗外 Tracing 与当窗 Economic Index | 已检查 | Economic Index 实稿经独立回读并范围排除：使用分类与人群分布不等匹配任务成败或服务成本 |
| SRC-GOOGLE-AI | [DeepMind Publications（含 QuestBench 日期核验）、03-29 Blog 与 03-28 Google Research Pubs](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点) | 受阻 | DeepMind 可见切片已核；03-28 摘要卡不等于论文公告，正式 Google Research Pubs 无可恢复的日级切片 |
| SRC-META-AI | [正式 Publications p9（03-25→03-30）及 03-28/04-02 Blog 官档](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点) | 已检查 | 已核分类与可见历史 Blog；不外推至不可恢复的独立历史首页 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 确认当窗 [QVQ-Max](https://qwenlm.github.io/blog/qvq-max-preview/)，相邻 03-27 Omni 不重收 | 已检查 | QVQ-Max 实稿经独立回读并范围排除：MathVision 思考限额图不能归因于新架构或支持替换既有配置 |
| SRC-DEEPSEEK | [本窗后侧官档、可展开官站技术动态及官方 API 变更](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)，官方动态 03-25→05-28 | 已检查 | 所核技术入口不见本窗增量，不外推未恢复的按日论文史 |
| SRC-MOONSHOT | [Kimi Blog 03-03→04-07、MoonshotAI 公开目录](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点) | 受阻 | Blog 无本窗条目；MoBA/Moonlight 的精确项目 Release API 403，详情只据实际有效来源 |
| SRC-TENCENT-HUNYUAN | 用户停查，不访问、不重试 | 受阻 | 本窗不用于候选或覆盖断言；仅用户明确恢复授权才重开 |
| SRC-ZAI | [Research 与官方发行页](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)实际页面和历史定位 | 受阻 | 尚无可读的本窗 dated Research 切片，保留发行说明作为窄补充 |
| SRC-BYTEDANCE-SEED | [04-27 Research 历史档与实际公开目录](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)，论文 token 0/20 与博客 token 0 跨窗复算 | 已检查 | 本窗公开论文/博客无 03-28 条目；不以精选索引代全站 |
| SRC-BAIDU-ERNIE | [技术博客与官方版本入口](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)；已实读百度智能云 [03-16 4.5/X1](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)和 [04-25 Turbo](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda)的日级原稿 | 受阻 | 两份原稿只确认各自发布，缺目标日 03-28 的技术目录 |
| SRC-XIAOMI-MIMO | [小米 Q1 正式披露 p.3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 首个开源推理大模型 MiMo 于 2025 年 4 月推出 | 不适用 | 无 |
| SRC-MINIMAX | [官方中英与 Agent 技术博客、01-15 MiniMax-01](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点) | 受阻 | 历史索引不夹本窗，官方组织 API 403；不声称无当窗技术条目 |
| SRC-ARXIV | [CS 原榜快照及分层停点](../_sources/daily-20250329/DISCOVERY.md#arxiv-原榜与停点)，436 New／44 Cross／309 Replacement；CS Cross #440 `2503.20807v1` 另定点核同日 [stat.ML 主分类 New #1](https://web.archive.org/web/20250328112421id_/https://arxiv.org/list/stat.ML/new) | 已检查 | #440 两榜同族，不增家族计数；限合同主题与具名修订，Collab 旧稿日界在 OpenReview 行隔离 |
| SRC-OPENREVIEW | [实际触发：Collab 与 QuestBench 的论坛/公开会议材料](../_sources/daily-20250329/SOURCES.md#实际触发入口) | 受阻 | 两个直接论坛验证即停；可见 PDF 不作早稿公开日或实质差分证明 |
| 表外：[PMLR v265](https://proceedings.mlr.press/v265/) | 定点对 New #101 的 01-12 PMLR 正文和 arXiv v1 同核 | 已检查 | 日期不在本窗；证据见 [具名说明](../_sources/daily-20250329/REVISIONS.md#已比对但不重复列项以及待关) |

## 3. 候选与判断

本节为作者证据和处置。首批六项准入已独立通过；其余家族与修订仍待非作者校准，不是独立验收后的数量。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Data Mixture Optimization](https://arxiv.org/abs/2503.21023v1) | 2025-03-28 | 以不确定性联合选择混合比例、模型规模和训练步数；3+2+2=7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 配比试训的预算选择](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子)一段，独立 POST 通过 |
| [MoQa](https://arxiv.org/abs/2503.21135v1) | 2025-03-28 | 按稀疏激活、参数映射和专家相关性选择混精度对象；2+2+2=6 | 标准完成 | 仅报告：有限混精度质量，非匹配的完整服务选型 |
| [How do language models learn facts?](https://arxiv.org/abs/2503.21676v1) | 2025-03-28 | 用受控数据分布和过程测量区分回忆平台期与获得精确记忆；2+2+2=6 | 标准完成 | 仅报告：合成事实干预不足以改变真实训练课程 |
| [As easy as PIE](https://arxiv.org/abs/2503.21714v1) | 2025-03-28 | 剪枝回归按重复预测分歧拆分，不只有平均准确率；2+2+2=6 | 标准完成 | 仅报告：分歧组和 EL2N 对照不认证因果剪枝阈值 |
| [Outlier dimensions favor frequent tokens](https://arxiv.org/abs/2503.21718v1) | 2025-03-28 | 异常维可能承载可由其它分量反衡的词频先验；3+2+2=7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5 末层坐标与读出](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从每个神经元存一条知识开始)一段，独立 POST 通过 |
| [Optimal Stepsize for Diffusion Sampling](https://arxiv.org/abs/2503.21774v1) | 2025-03-28 | 在参考轨迹的离散误差上优化有限求值的时间网格；3+2+2=7 | 深入完成 | 仅报告：有限参考的 DP 校准，无通用最优或全费收益 |
| [Dative Alternation](https://arxiv.org/abs/2503.20850v1) | 2025-03-28 | 重新排列非目标训练语句，以反事实顺序检验构式偏好；2+2+2=6 | 标准完成 | 仅报告：受控语言语料不替直接监督或领域验证 |
| [UniDisc](https://arxiv.org/abs/2503.20853v1) | 2025-03-28 | 图文共享离散掩码的扩散预测支持指定区域联合补全；3+2+2=7 | 深入完成 | 仅报告：固定序列和引导条件下的质量，不作 AR 总替代 |
| [ScreenLLM](https://arxiv.org/abs/2503.20978v1) | 2025-03-28 | 跨帧状态与动作意图共同作 GUI 观察/预测接口；2+2+2=6 | 标准完成 | 仅报告：标签和离线问答不认证在网页上成功执行 |
| [Hierarchical AllReduce](https://arxiv.org/abs/2503.21013v1) | 2025-03-28 | 分级选择通信节点和流处理拥塞；2+2+2=6 | 标准完成 | 仅报告：模拟拓扑的可行替代，不代实机采纳 |
| [Shared Geometry](https://arxiv.org/abs/2503.21073v1) | 2025-03-28 | 全局/局部 token 坐标可比性与跨模型 steering 控制分验；3+2+2=7 | 深入完成 | 仅报告：对齐不授权通用语义或干预迁移 |
| [Sora3R](https://arxiv.org/abs/2503.21082v1) | 2025-03-28 | 视频生成 latent 接受点图生产约束，分开视频和几何接口；2+2+2=6 | 标准完成 | 仅报告：有限坐标、质量和计算分界 |
| [UGen](https://arxiv.org/abs/2503.21193v1) | 2025-03-28 | 渐开放视觉词表，改变共享生成训练的目标支持；2+2+2=6 | 标准完成 | 仅报告：模型、视觉码和训练配方耦合 |
| [PilotANN](https://arxiv.org/abs/2503.21206v1) | 2025-03-28 | 低维 GPU 生成提案、CPU 原向量复核和扩展；3+2+2=7 | 深入完成 | 仅报告：容量、等 recall 吞吐和租价须分别验 |
| [LLaVA-CMoE](https://arxiv.org/abs/2503.21227v1) | 2025-03-28 | probe experts 提出扩容位置，分任务路由和任务内选择；2+2+2=6 | 标准完成 | 仅报告：离散任务与路由条件限制泛化 |
| [CoLA](https://arxiv.org/abs/2503.21383v1) | 2025-03-28 | 用较小的离散 latent action 空间控制预训练 LLM 的逐 token 生成；3+2+2=7 | 深入完成 | 仅报告：较小动作空间不等于更少生成步或搜索开销 |
| [BOLT](https://arxiv.org/abs/2503.21483v1) | 2025-03-28 | 用 query 分数分布采样跨视频帧而非只取峰值；2+2+2=6 | 标准完成 | 仅报告：必须把相关性特征提取计入总成本 |
| [UI-R1](https://arxiv.org/abs/2503.21620v1) | 2025-03-28 | 136 条动作训练例结合动作类别和位置规则；2+2+2=6 | 标准完成 | 仅报告：精确 v1 离线结果，不授权执行或继承 v2 |
| [Safety–Capability Trade-offs](https://arxiv.org/abs/2503.20807v1) | 2025-03-28 | 将安全后训练的能力退化联系到数据/上下文的可分条件；3+2+2=7 | 深入完成 | 仅报告：仅吸收防守验收边界，不纳入攻击方法 |
| [SyncSDE](https://arxiv.org/abs/2503.21555v1) | 2025-03-28 | 联合 score 和耦合项把多图一致作为采样内目标；3+2+2=7 | 深入完成 | 仅报告：提示对齐和配对一致不能互代 |
| [JiraiBench](https://arxiv.org/abs/2503.21679v1) | 2025-03-28 | 安全评分分开拒答与答复后的分类表现；2+2+2=6 | 标准完成 | 仅报告：只取防御评估口径，未采用语料细节 |
| [Unified Bridge Algorithms](https://arxiv.org/abs/2503.21756v1) | 2025-03-28 | 从端点耦合构造桥路径，在给定扩散系数下学习 drift；3+2+2=7 | 深入完成 | 仅报告：理论特殊情形与实作采样条件不能互签 |
| [MemInsight](https://arxiv.org/abs/2503.21760v1) | 2025-03-28 | 分开自动派生记忆属性的检索命中与最终输出；2+2+2=6 | 标准完成 | 仅报告：有限归因与长对话切片，保原对话回退 |
| [VideoMage](https://arxiv.org/abs/2503.21781v1) | 2025-03-28 | 多主体视频在合并时分责主体与时序 LoRA；2+2+2=6 | 标准完成 | 仅报告：身份质量与时间一致有反退 |
| [MobileVideoGPT](https://arxiv.org/abs/2503.21782v1) | 2025-03-28 | 帧与 token 各有预算，保留关键帧及跨帧冗余判定；2+2+2=6 | 标准完成 | 仅报告：设备、上下文和实现成本不继承 |
| [InternVL-X](https://arxiv.org/abs/2503.21307v1) | 2025-03-28 | 浅层小网格，晚层上采样并重新注入高分辨率视觉旁路；3+2+2=7 | 深入完成 | 仅报告：Ch23 已承载延后细节读取，保模型特异反例 |
| [Fwd2Bot](https://arxiv.org/abs/2503.21757v1) | 2025-03-28 | 同一语言主干先离线产连续摘要，供随后独立指令复用；3+2+2=7 | 深入完成 | 仅报告：首次成本和复用分布未闭，无无损或实测盈亏点 |
| [LoCoRe](https://arxiv.org/abs/2503.21772v1) | 2025-03-28 | 多候选图的局部描述在重排模型中共享上下文；2+2+2=6 | 标准完成 | 仅报告：已有 list-wise 代价与回退，图像指标不外推 RAG |
| [Compression-Aware Memory Controller v2](https://arxiv.org/html/2503.18869v2) | 2025-03-28 | 重要修订 / 不重复评分；两列合成功耗定量修正，不是新硬件 | 深入完成 | 仅报告：未定位受影响的旧 Books 数字 |
| [Sparse Feature Circuits v3](https://arxiv.org/html/2403.19647v3#S3.SS2) | 2025-03-28 | 重要修订 / 不重复评分；新增 Gemma 下受控电路与最弱组对照 | 深入完成 | 仅报告：Ch5 已区分 SAE 未解释残差和原模型行为 |
| [DiffCR v2](https://arxiv.org/html/2412.16822v2#A10) | 2025-03-28 | 重要修订 / 不重复评分；新增 B16 比例扫描和缓存对照 | 深入完成 | 仅报告：不能泛化固定 FID 损失或生产吞吐 |
| [OmniBench v4](https://arxiv.org/html/2409.15272v4#S5.SS2) | 2025-03-28 | 重要修订 / 不重复评分；新增带 codec 消费约束的指令适配 | 深入完成 | 仅报告：仅限特定 RVQ 不适用的输入，不泛化过滤 |
| [Video-R1 技术首稿](https://arxiv.org/html/2503.21776v1#S3.SS2) | 2025-03-28 | 重要修订 / 不重复评分；早稿已有标准 GRPO，本窗新增扰序对照时序奖励 | 深入完成 | 仅报告：固定帧数的实验，非普遍时序验证 |
| [Cross-modal Information Flow v2](https://arxiv.org/html/2411.18620v2#A6) | 2025-03-28 | 重要修订 / 不重复评分；新增固定模型的末层视觉删位实测 | 深入完成 | 仅报告：层窗诊断不是批准所有模型晚层删视觉 |
| [TREAD v2](https://arxiv.org/html/2501.04765v2#S4.SS3) | 2025-03-28 | 重要修订 / 不重复评分；追加路由位置、相对/绝对迁移与 REPA 组合 | 深入完成 | 仅报告：设计条件受限，不固化层位或 REPA 配方 |
| [TriplaneTurbo / Progressive Rendering Distillation 技术首稿](https://arxiv.org/html/2503.21694v1#S3.SS2) | 2025-03-28 | 重要修订 / 不重复评分；同核已演示，本窗只计逐步渲染监督和步数对照的新证据 | 深入完成 | 仅报告：无 3D 真值不等无 3D 先验或教师成本 |

## 4. 证据与知识整合

[首批准入原件与定点边界](../_sources/daily-20250329/DISCOVERY.md#首批准入校准)已获独立校准。[机构官档](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)、[第二批 13 项](../_sources/daily-20250329/EVIDENCE_2.md)、[第三批六项](../_sources/daily-20250329/EVIDENCE_3.md)、[第四批三项](../_sources/daily-20250329/EVIDENCE_4.md)及[八条具名修订差分](../_sources/daily-20250329/REVISIONS.md)分别交独立复核。

### [Data Mixture Optimization](https://arxiv.org/abs/2503.21023v1)

§§2–5 的 472 个真实小规模预训练 run 用于训练/验证预测器，搜索倍率是在该预测器上按训练 FLOP 估出的寻优收益。便宜试验作为提案，目标规模再付一次评价，不能按代理排序直接替生产配比。[Ch27 实段](../../../../books/part-04-training-system/27-data.md#L269)已整合联合选配比、规模与试训步数的分支，并经[独立 POST](../_sources/daily-20250329/INDEPENDENT.md#ch27-与-ch5-实际写后复核)。

### [MoQa](https://arxiv.org/abs/2503.21135v1)

§§3–4 将激活统计、路由到专家的映射和专家相关性分开，以专家级混合位数和组内通道保护分配预算。Table 2 的 OLMoE 2.95-bit 在 WikiText2/C4 为 10.59／18.42 PPL，GPTQ-3 为 11.65／18.86，原 16-bit 为 7.41／11.42；Table 3 的 MoE-Girl 2.89-bit 平均 47.70%，仍略低于 GPTQ-3 的 47.87%。位宽与任务不同，不能把 PyTorch 质量对照当目标 kernel、驻留元数据或并发收益。仅报告：[Ch21](../../../../books/part-02-model/21-moe.md#固定显存下副本数量与精度预算必须联合选择)已分访问频率与质量敏感性，本例不另立专家分配规则。[证据与比差](../_sources/daily-20250329/EVIDENCE.md#训练与精度)

### [How do language models learn facts?](https://arxiv.org/abs/2503.21676v1)

§2/Figs. 2–3 的合成传记先出现总体属性统计，再在平台后习得个体属性。重新训练时替换参考 checkpoint 产生的 attention pattern，多数平台内快照可改善后续学习，但最早快照是反例，不能反推出唯一回忆电路。§4/Fig. 5 的旧数据 replay 没有消除初跌、能缓解末端；正文与图注对初跌缓和程度的表述不同。仅报告：[Ch4](../../../../books/part-01-worldview/04-why-models-learn.md#从基础机制继续追问学习边界)已有可表示、可训练及有效泛化的区分，不拿人工传记直接规定真实课程。[证据与比差](../_sources/daily-20250329/EVIDENCE.md#训练与精度)

### [As easy as PIE](https://arxiv.org/abs/2503.21714v1)

§2–4 在 BERT/BiLSTM 的受测设置中每配置 30 次初始化；单标签比较两组预测众数，多标签任一多数标签的归属改变即入组。分歧不等于变错，按分歧选出的子集不是独立验证集。Table 4 是测试集（如 BERT/IMDB 的 IIBP-WR 在 50%–90% 剪枝时 PIE 比例均为 10%）；Fig. 4 是训练集早期 EL2N 的 20 个分位箱，不是删除样本再验泛化。仅报告：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L2012)已有重复变异与受控翻转的分账，本文不新增生产阈值。[证据与比差](../_sources/daily-20250329/EVIDENCE.md#评估表示与生成)

### [Outlier dimensions favor frequent tokens](https://arxiv.org/abs/2503.21718v1)

§4 Table 1、Fig. 3 与附录给末层置零和直接读出反侧：Pythia-12B 支持高频倾向及上下文分量重排，受测 OPT/Gemma 的下一 token 准确率影响很小，Stable 也不遵循同一词频解释。词频只是公开语料代理，不以幅值直接决定删维或量化。[Ch5 实段](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L46)已整合此诊断，并经[独立 POST](../_sources/daily-20250329/INDEPENDENT.md#ch27-与-ch5-实际写后复核)。

### [Optimal Stepsize for Diffusion Sampling](https://arxiv.org/abs/2503.21774v1)

§3/Alg. 1 在固定教师轨迹的有限节点上做经验网格搜索。App. A Eq. (14) 只比较进入该步的场差；后续近似省略交叉项，不能证明跨步距离保序或精确 DP 最优子结构。[独立复核的一维 Euler 反例](../_sources/daily-20250329/INDEPENDENT.md#首批余四项正式证据)中，入步距参考为 1、2，满足场差条件，一步后距离却为 0.5、0。Table 3 的 200 步 DDIM 教师，20 步 OSS 按实例为 28.07 PSNR、512 样本平均网格为 26.47，同用 1000 步参考。Table 7 的 Flux GenEval，10 步 OSS-ave 总分 0.645 接近 100 步 Flow Matching 的 0.649，但 position 0.220→0.195，离线搜索和幅度校准也未免。仅报告：[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1858)已区分离线时间校准和线上固定网格，本例只支持受测经验网格，不认证精确最优性。[证据与比差](../_sources/daily-20250329/EVIDENCE.md#评估表示与生成)

### [Dative Alternation](https://arxiv.org/abs/2503.20850v1)

§5.1 长序列先出的训练条件可让验证 PPL 更低，但弱化目标构式的短先偏好。去掉近似构式后残余曝光不是零的证明；不新增英语之外的监督规则。

### [UniDisc](https://arxiv.org/abs/2503.20853v1)

§3.4 按置信度逐步填掩码，保给定区域。Fig. 4 的无 CFG 档接近；Fig. 3 同拟合 loss 约需 13.2× 训练计算，不是质量或服务倍数。§4 检索表的 DataComp 联合检索 AR 0.17→UniDisc 0.64，但单图像检索 0.96→0.95，不沿作者概括写成所有检索分项占优。作者项目同窗实档，和预印本同核。

### [ScreenLLM](https://arxiv.org/abs/2503.20978v1)

§§2.3–2.4 通过像素变化/OCR 构造状态，打字可漏。Table 1 Photoshop 当前动作 Tool 0.243→0.338；Table 3 的失败是格式/规格违例，不是工具执行失败。

### [Hierarchical AllReduce](https://arxiv.org/abs/2503.21013v1)

Table 2：BCube 条件 10.2 对 Ring 18.0 模拟轮，另一 Jellyfish 条件 62.2 反输 PS 51.2。拓扑规划、通信语义与设备端训练步费用未合并验证。

### [Shared Geometry](https://arxiv.org/abs/2503.21073v1)

§6 用共同 token 支持拟合 unembedding 对齐，图 4–5 仅支持受测家族转移；§5 的近邻 PCA 不能提供全局逆映射。迁移依任务、层位和幅度，非安全验收结论。

### [Sora3R](https://arxiv.org/abs/2503.21082v1)

§3.4 限共享内参与中心主点。Table 2 Sintel ATE 0.271，劣于 MonST3R 0.155；少外部模块不等单步或免后处理，也不证明世界模型的动作边界。

### [UGen](https://arxiv.org/abs/2503.21193v1)

Table 2 同 1.1B 主干的图像生成 42.5→52.1，但仍低于专用 AR 55.9。开放视觉 ID 影响支持集，不能归成单改数据比例或同全训练预算。

### [PilotANN](https://arxiv.org/abs/2503.21206v1)

§6/Table 4 LAION 100M 同 recall@10=0.90，2,103→11,285 QPS（约 5.37×）；按作者平台时租 1.69 与 2.81 USD/h 则为 3.2× 每美元吞吐，不是同卡倍数或 P99。CAGRA 放得进显存则可胜，Ch76 的异构提名/复核责任不重复写。

### [LLaVA-CMoE](https://arxiv.org/abs/2503.21227v1)

Table 3 随机同层数→提议层使 Grounding 20.98→25.63，仍低于全层 31.68；GQA 上同层数随机反胜。冻结旧专家或无 replay 不保证旧路由和表现。

### [CoLA](https://arxiv.org/abs/2503.21383v1)

§3 只把离线 inverse encoder 的目标可见性用于训练，在线 policy 不读下一 token。§4.3 Math500 RL 42.4 对 38.2，MCTS 68.2 另付；底座若加模块也能损失原 MathQA。

### [BOLT](https://arxiv.org/abs/2503.21483v1)

App. B/Table 11 单 A100、LLaVA-OneVision-7B 输入 16 帧，采样约 0.003s，CLIP 与 VLM 分别 1.21s、1.32s，所列合计 2.53s；这不是“采样只加 0.003s”的完整请求。Table 2 已知真片段是上界参照而非部署输入，有字幕长视频子项仍可退。

### [UI-R1](https://arxiv.org/abs/2503.21620v1)

§3.2 精确 v1 按动作和标注点击区域奖励；Table 3 AndroidControl 相对基础 72.3→82.6 grounding，低于 OS-Atlas 88.0。离线定位不是授权或执行，v2 不迁日。

### [Safety–Capability Trade-offs](https://arxiv.org/abs/2503.20807v1)

§2 区分用对齐损失和用参数半径作约束；Thm. 1–4 依赖可实现分布或局部光滑。只取应独立验收安全与任务表现的条件，不采用攻击材料、阈值或上线豁免。

### [SyncSDE](https://arxiv.org/abs/2503.21555v1)

§4/Table 2 调参后 BG-LPIPS 优于 PTI（0.222 对 0.379），CLIP-S 较弱（0.313 对 0.322）；最优耦合、固定系数与可付出的多分支预算分验。

### [JiraiBench](https://arxiv.org/abs/2503.21679v1)

§4/Table 2 改提示语言不保证各安全类别同向。因系统拒绝未产生分类的模型不能并作全错；人群、先验、拒答、误报和漏报单独验。不引样本或复现。

### [Unified Bridge Algorithms](https://arxiv.org/abs/2503.21756v1)

§3/Alg. 1 的零扩散情形回到条件 FM；非零扩散下，要对参考路径有限 KL 仍有共同扩散条件，理想边际匹配不是有限步数和批量的最优性。

### [MemInsight](https://arxiv.org/abs/2503.21760v1)

§5/Table 2 LoCoMo 的记忆检索 recall@5 26.5→60.5 仅为选定实例；Llama Priority adversarial 28.7 低于 DPR 34.9。检索命中不能代最终答案。

### [VideoMage](https://arxiv.org/abs/2503.21781v1)

§3 分配主体/时序 LoRA；Table 1 相对 MotionDirector 的 CLIP-I 0.634→0.670、时间一致 0.987→0.983。不以一个指标或多模块名义授权角色和运动完全分解。

### [MobileVideoGPT](https://arxiv.org/abs/2503.21782v1)

Table 3 所测配置去帧筛后 MVBench 53.5→54.0，非普适裁减；Table 1 是 GPU batch-one 生成吞吐，不是手机实时，也未免前置图像分支。

### [InternVL-X](https://arxiv.org/abs/2503.21307v1)

§3.2/Table 4 同浅 256→深 1024 时，仅上采样 47.91、加 HR 旁路 49.78；恒定 1024 为 49.93。上采样不会凭空恢复细节；训练成本与后端条件不能从压缩比移走。

### [Fwd2Bot](https://arxiv.org/abs/2503.21757v1)

§§3.2–3.5 用第一次语言主干前向的连续摘要响应后续问题。Table 7 双遍改善 TextVQA，Table 5 联合训练的 COCO I2T 不及纯判别。附录是摊销估算，未给首次请求成本或实测盈亏点。

### [LoCoRe](https://arxiv.org/abs/2503.21772v1)

§3.4 只在召回后的候选上跨图重排。Table 4 无 gallery shuffle 训练 mAP 68.0→65.1；Table 5 按 100 候选核时延/显存，不能忽略粗召回和重复窗口。

### [Compression-Aware Memory Controller v2](https://arxiv.org/html/2503.18869v2)

v1→v2 Table IV 两列 7 nm／4 GHz 的合成功耗约降一数量级：LZ4（16,384 bits）的单 lane 928.686→92.869 mW，32 lane 29,717.955→2,971.796 mW，吞吐和面积列不变。DRAMSim3 的访问能量是另一份模拟，不能与逻辑合成功耗拼成整机能效。未定位 Ch54 直接依赖旧数，保具名纠错、仅报告。

### [Sparse Feature Circuits v3](https://arxiv.org/html/2403.19647v3#S3.SS2)

v3 §§3.2/4 增 Gemma-2-2B 受控题对。Fig. 3 的 SAE feature 与 neuron nodes 计量不同，残差被删后模型表现下降，不能宣称已解释全部行为。Table 2 最弱组是平衡数据上四个职业×性别组各自职业分类准确率的最小值：裸 Shift 对 CBP 在 Pythia 为 76.0 对 67.7，在 Gemma 反成 50.0 对 86.7；92.9 还付额外重训。保 BOS 注解例外，不沿用 Pythia 人评。Ch5 已有未解释残差与原行为验收的区分，Gemma 只加本次受控对照，故仅报告。

### [DiffCR v2](https://arxiv.org/html/2412.16822v2#A10)

v1 已有分层／时刻比例；v2 新增 App. H 缓存对照与 App. J/Table 6 的 PixArt-Σ／MS-COCO-30K、B16 扫描。名义比率 0→90% 为 11.90→7.12 s、FID 27.80→29.21（+1.41，不能用“小于 1”覆盖这一档）；约三分之一时刻仍跑完整模型，缓存基线有作者复拟。仅报告这个受限质量–成本反侧，不改 Ch24 的路由规则。

### [OmniBench v4](https://arxiv.org/html/2409.15272v4#S5.SS2)

v3 已有缺失模态控制；v4 §5.2 新增 MIO-Instruct 7B 的 6.4K 三模态适配，原模型／原 tokenizer SFT／过滤其 speech-only RVQ 不支持 token 依次为 24.8%／25.7%／29.2%。Table 3 的 Qwen2.5-Omni 联合 56.13%，缺单模态对照，不能从排名推模态因果。仅报告特定 codec 的消费限制，不写成通用非语音筛选。

### [Video-R1 技术首稿](https://arxiv.org/html/2503.21776v1#S3.SS2)

[02-23 早稿](https://raw.githubusercontent.com/tulerfeng/Video-R1/main/previous_version/Video-R1-main-previous/README.md)已有正确性与格式 GRPO；本窗 §3.2 只新增有序组胜过扰序组时的奖励。Table 2 在同 16 帧比较 wo-temporal→完整 32.7→34.6（VSI-Bench）；去图像训练数据是另一路，32 帧亦不是匹配对照。扰序 rollout 另付且会改变观察，不认证真实时序；仅报告，不固定 Ch33 奖励配方。

### [Cross-modal Information Flow v2](https://arxiv.org/html/2411.18620v2#A6)

v1 已有层窗阻断；v2 App. E 去高范数 patch 后重测，App. F/Fig. 14 才对 LLaVA-v1.6-13B 实际删末 20 层视觉位置，作者报告约 40% 推理时间下降，受测准确率基本不损。末层删位不是输入剪枝或注意力阻断，不移植到层位证据不同的 InternVL 或在线尾时延。仅报告：Ch23/45 的真实读写与位置预算仍分别验收。

### [TREAD v2](https://arxiv.org/html/2501.04765v2#S4.SS3)

v1 已有训练绕行；v2 Fig. 7–8/Table 6 才追加起止层的控制。DiT-XL/2 按相对层深移植 FID 18.81，保绝对首两层、尾四层为 7.38；Table 3 的 DiT-B/2 400K 等步数 TREAD→TREAD+REPA 为 21.34→20.06，但训练费不同，亦非推理剪枝。只报告层位和回注的条件反例，不为 Ch24 固化层数或联合训练配方。

### [TriplaneTurbo / Progressive Rendering Distillation 技术首稿](https://arxiv.org/html/2503.21694v1#S3.SS2)

窗前 [03-24 实际作者 demo 固定版本](https://huggingface.co/spaces/ZhiyuanthePony/TriplaneTurbo/raw/0f09c8d679da4ceeb679b5131faa3998dcbf59c8/app.py)已可导出网格。本窗只收 §3.2 的逐步渲染蒸馏和 §4.3/Table 2：K=1／2／4 的 R@1 分别为 14.4／22.4／32.3；是指定多视角渲染与 CLIP 口径，仍付多视角教师、渲染和推理步数。仅报告；无 3D 真值不等无 3D 监督先验，不把早期演示重新计入。

## 5. 缺口与下一步

无普通待办。本窗终态保留项不用于正面证据、Books 或无遗漏断言；按下列证据定点重开。

- [Collab 旧 ICLR 论坛](https://openreview.net/forum?id=7ohlQUbTpp)与 [QuestBench 旧 ICLR 论坛](https://openreview.net/forum?id=BwGeIhGPgn)均在实际验证页停止。仅在有可读的原论坛版本及公开日、或同等有日期的官方完整原件，能确认旧稿与本窗的实质差额时，重开对应一项。QuestBench 03-28 DeepMind 卡只有题摘，不能充当同日技术正文；两项均不据可见卡或未定日 PDF 入选。
- [官档缺口](../_sources/daily-20250329/SOURCES.md#官档日期与机构停点)按源重开：Google Research Pubs 需本窗日级出版索引或可定日具名原稿；Meta 缺独立历史 Publications 首页，只在可读当期条目或新具名原稿改变已核分类切片时重开；Moonshot 的 MoBA/Moonlight 需带日期的项目 release 或官方技术差额；Z.ai、ERNIE、MiniMax 需 03-28 历史技术目录或带可核公开日的具名技术稿。已有的 DeepMind、Meta 分类与 Blog、百度智能云日级稿及其余有效来源不重跑。
- 混元为用户停查，受阻、不访问、不重试；仅用户明确恢复授权后定点重开。

## 6. 复核

复核者：主会话 Codex（本日报及两处 Books 整合非作者）

结论：通过

[整日独立验收回执](../_sources/daily-20250329/INDEPENDENT.md#八项修订差分与整日独立验收)汇总四批逐项准入及证据、八项重要修订差分、来源与分层排除抽检、[Ch27／Ch5 两处实际 POST](../_sources/daily-20250329/INDEPENDENT.md#ch27-与-ch5-实际写后复核)。非作者回读了 #428 落盘的 Euler 反例、近似最优性边界与仍有效的经验数据。抽检不代表逐项审完整原榜；外部缺件按 §5 定点重开。

作者 V3 格式与可判定一致性校验通过，不代语义复核。
