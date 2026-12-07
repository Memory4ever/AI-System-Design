# Daily Research — 2026-08-13

**规范：** V3
**窗口：** 2026-08-12T09:00:00+08:00 ～ 2026-08-13T09:00:00+08:00
**窗口说明：** 按用户授权保留既有小时窗、候选日期、评分、URL 与有效证据，只补前一北京时间自然日的遗漏。
**补充窗口：** 2026-08-12 ～ 2026-08-12
**冻结候选日期：** [补查前原档](../_sources/daily-20260813/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:21:30+08:00

## 1. 结论

**原小时窗。** 原报告检查 14 个 Daily 来源。arXiv 官方公告批次跨分类去重后共有 500 个身份；独立复核重新从批次首项逐题阅读标题，对边界项和高信号项继续阅读完整摘要，并在 AI for Science、纯领域应用、局部 benchmark 和仅参数改进进入候选分母前关闭后，冻结 29 个候选。候选率为 5.8%，不是把全部 AI 论文当作项目候选。

29 项均已核对 exact-v1、withdrawn 状态并完成 Source Review，其中 3 项进入本报告的展开式 Deep Analysis。独立复核恢复了作者初筛漏掉的 8 项，并将仅以新场景复述现有原则的多项 Books 提案降级为已有覆盖；最终 9 项长期机制增量已写入对应正文，1 项此前已有本 Source Family 的落盘证据，其余 19 项由现有命题覆盖。写后语义、owner 与相邻衔接复核通过，日报闭合。

**8 月 12 日补窗。** Qwen3.8-2.4T-A95B 开放权重和 vLLM 首日支持归为一个发布家族。作者说明区分跨节点高精度与单节点 FP4，后续配方分别给出了跨节点 FP8 和单节点 FP4 的工作点；制品、硬件与配置同时不同，不作单因素归因，也不重算 8 月 3 日的技术披露。arXiv 按窄主题补差额，不重审原小时窗 500 项或相邻旧窗 516 项；[增量停点](../_sources/daily-20260813/SUPPLEMENT_20261121.md)保留当前原件与待复核范围。

原 29 项不重评。增量新增 33 个材料家族（Qwen 1、arXiv 32），其中 29 项标准审阅、4 项深入审阅；1 项写入 Ch66、5 项已有对应 Books 命题、27 项仅报告。三类关键证据是：量化与运行拓扑的可行性不是单因素效果；标量置信和复用节省只在特定任务、阈值与对照下成立；评估量尺必须能在证据人口不变时区分推理/工具行为和测量构造。补窗日级独立验收通过；外部目录、日期疑义和较早稿件隔离在 §5，不计确定候选或支撑无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research／[官方 RSS](https://openai.com/news/rss.xml) 1,421 条按北京时间过滤到 08-12 两条：企业采用观察、客户案例，均无系统机制或对照增量 | 已检查 | 范围限该公开目录及具名原文 |
| SRC-ANTHROPIC | 复查 [Research 表](https://www.anthropic.com/research?hsLang=en) 08-13～08-10 切片，08-12 只有劳动再培训，范围外 | 已检查 | 原小时窗 08-13 Multiagent 日期保留项仍见 §5 |
| SRC-GOOGLE-AI | DeepMind／Google Research 可见发布与研究切片，08-12 [Empty Shelves](https://research.google/blog/empty-shelves-or-lost-keys-recall-is-the-bottleneck-for-parametric-factuality/) 对照 6 月 v2，主要机制与证据为重述 | 已检查 | 目录无可证明 08-12 历史全集的日级投影 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)首页和官方域有界补检，Muse Glimmer 发布为 08-10；[FAIR Publications](https://ai.meta.com/research/publications/)返回不可用 | 受阻 | 缺本窗论文目录或可证明其可见范围的官方历史切片 |
| SRC-QWEN | 原窗文章目录；补窗查 [作者发布记录](https://github.com/QwenLM/Qwen3.8#news)、[Model Studio](https://help.aliyun.com/en/model-studio/newly-released-models) 及具名 BF16／FP8 制品，8 月 12 日为开放权重，8 月 3 日技术正文已归原报告日 | 已检查 | 日期级声明，不推早期上传已可下载 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)与[变更日志](https://api-docs.deepseek.com/zh-cn/updates/)检查 07-31 Flash 到 08-13 V4-Pro 相邻发布 | 已检查 | 只限已公开目录，未见当日具名增量 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)公开旧列表止于 2025-11-07；[官方仓](https://github.com/MoonshotAI)看 K3 等具名研究发布 | 已检查 | 未恢复平台 Blog 08-12 原历史快照 |
| SRC-TENCENT-HUNYUAN | Research“全部”原入口已明确停止；补窗无此前合法取得的同日目录材料，不重试或绕行 | 受阻 | 原窗 ELR 与本次目录证据分开，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首屏读至 GLM-5.2 06-16 / GLM-5.3 08-14；API 08-18 是另外发布 | 已检查 | 只限官方可见新发布，不扫例行提交 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers)首屏读至 08-06，08-12 目录条目 Harness-IF 的链接正文只能确认 arXiv 08-13，见 §5 | 已检查 | 目录展示日期不作当日全文证据 |
| SRC-BAIDU-ERNIE | [研究与技术博客](https://ernie.baidu.com/research/)公开精选从 11-05 到 05-09 跨窗，参照官方仓与具名域检索 | 已检查 | 精选和可见 releases 不等同论文日级全集 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/)与[作者仓](https://github.com/XiaomiMiMo)可见切片及有界域查询 | 已检查 | 多数首页卡片不带日级日期，无当日完整目录 |
| SRC-MINIMAX | 中英 Research、[Agent 研究日志](https://agent.minimax.io/docs/techblog)与官方仓；H3 07-31 技术文、08-03 放权重 | 已检查 | 仅可见历史切片，未复原 08-12 完整日表 |
| SRC-ARXIV | 7 组主题查询各一页，共 157 个返回、144 个版本身份，含窗外及两份旧窗名录；官方 12 分类窄切片只补相关题名和别名，与邻旧窗精确已审 v1 去重，补 32 项 | 已检查 | 本次主题检查不主张全学科覆盖；具名日期缺口见 §5 |
| SRC-VLLM | 按需只查 [Qwen Day-0](https://vllm.ai/blog/2026-08-12-qwen3.8)和具名部署配方、构件 | 已检查 | 后续配方不能替代首日配置，未扫描周源 release |
| SRC-OPENREVIEW | 按需仅定位 [COLM 的 Actions Speak Louder than Words](https://openreview.net/forum?id=8rHKNOCDA8) 具名记录，未扫会议所有论文 | 受阻 | forum 要求浏览器验证，无公开时点原件；本次没有重试挑战 |

本表为补窗覆盖；原小时窗覆盖保存在[原档](../_sources/daily-20260813/baseline-before-supplement-20261121.md#2-来源覆盖)。实际停止点与依据见[增量记录](../_sources/daily-20260813/SUPPLEMENT_20261121.md)。原窗无另触发来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Detecting a Route Flip](https://arxiv.org/html/2608.11212v1) | 2026-08-13T08:00:00+08:00 | 将 MoE 量化损伤拆成 compute error 与 routing mediator；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Cutting AI Datacenter Energy with Reinforcement Learning](https://arxiv.org/html/2608.11226v1) | 2026-08-13T08:00:00+08:00 | 以实测功率遥测判断训练控制器的 actuator authority；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-COST`，[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [LinearKV](https://arxiv.org/html/2608.11231v1) | 2026-08-13T08:00:00+08:00 | hybrid LLM 的 position-independent cache 由单 recurrent state 初始化；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [InfraBench](https://arxiv.org/html/2608.11234v1) | 2026-08-13T08:00:00+08:00 | 以 durable state、distributed invariants 与 side effects 评价基础设施 Agent；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [CORA-Diff](https://arxiv.org/html/2608.11235v1) | 2026-08-13T08:00:00+08:00 | 用 confidence 与 persistence gate 只重算未决 diffusion token；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Lost in Compaction](https://arxiv.org/html/2608.11242v1) | 2026-08-13T08:00:00+08:00 | 识别 compaction 静默丢弃 session constraints 的系统风险；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Agent Safety Should Be a Runtime Contract](https://arxiv.org/html/2608.11274v1) | 2026-08-13T08:00:00+08:00 | preventive gate 与 action evidence chain 共同约束副作用；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Lifecycle-Optimal Tokenization](https://arxiv.org/html/2608.11361v1) | 2026-08-13T08:00:00+08:00 | 将 tokenizer 选择从训练压缩率扩为训练与部署总成本；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-TOKENIZER`，[Ch11](../../../../books/part-02-model/11-tokenizer.md) |
| [PAIR](https://arxiv.org/html/2608.11368v1) | 2026-08-13T08:00:00+08:00 | 以成对比较为统计单元重分配 GRPO rollout token；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [ForeWAM](https://arxiv.org/html/2608.11605v1) | 2026-08-13T08:00:00+08:00 | 用 Future-KV 暴露 latent dynamics 而不解码未来视频；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Transactional Continuity Kernel](https://arxiv.org/html/2608.11632v1) | 2026-08-13T08:00:00+08:00 | 以 predecessor、authority、freshness 和 effect uniqueness 原子激活 branch head；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [The Sleeping Agent](https://arxiv.org/html/2608.11775v1) | 2026-08-13T08:00:00+08:00 | 证明 gist compression 会选择性丢失 temporal expressions；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Total Recall at What Cost?](https://arxiv.org/html/2608.11879v1) | 2026-08-13T08:00:00+08:00 | memory 成本由内部行为而非对话长度单独决定；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-COST`，[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Agent Skills Can Be Harmful](https://arxiv.org/html/2608.11888v1) | 2026-08-13T08:00:00+08:00 | paired run 将功能失败和成本回归归因到具体 skill；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-PLATFORM`，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [RealisticTritonBench](https://arxiv.org/html/2608.12004v1) | 2026-08-13T08:00:00+08:00 | 真实 PR kernel 任务回到原框架验 correctness 与性能；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Kernel-Managed Expert Cache](https://arxiv.org/html/2608.12103v1) | 2026-08-13T08:00:00+08:00 | 比较 OS page cache 与 user-space expert residency 并暴露 reclaim 方法偏差；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [The Ingestion Tax](https://arxiv.org/html/2608.12114v1) | 2026-08-13T08:00:00+08:00 | 将模型装载从拷贝路径改为 file-backed GPU-readable pages；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Ready Cohorts](https://arxiv.org/html/2608.12123v1) | 2026-08-13T08:00:00+08:00 | deadline-feasible cohort 与 device-resident decision 决定 GPU control 是否值得；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [RoutePack](https://arxiv.org/html/2608.12146v1) | 2026-08-13T08:00:00+08:00 | 用 rollout 路由回放联合规划 expert placement 与 sample packing；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [The Information Abundance Paradox](https://arxiv.org/html/2608.12218v1) | 2026-08-13T08:00:00+08:00 | 长上下文训练会把学习压力从参数内化移向上下文依赖；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Convergent Detour Hijacking](https://arxiv.org/html/2608.12273v1) | 2026-08-13T08:00:00+08:00 | 恶意 skill 可在返回正确终点前制造隐蔽资源 detour；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-PLATFORM`，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [MaSRead](https://arxiv.org/html/2608.11218v1) | 2026-08-13T08:00:00+08:00 | 将 replicated latent store 的 convergence、routing、addressing 与 composition 拆成不同义务；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Deployment Decision Reliability](https://arxiv.org/html/2608.11323v1) | 2026-08-13T08:00:00+08:00 | 用 agent×task 方差和 held-out reliability 判断长时评测能否支持部署决策；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Devil Is in the Interface](https://arxiv.org/html/2608.11386v1) | 2026-08-13T08:00:00+08:00 | 控制底层能力不变后，工具组织方式仍改变探索、步骤数与行为一致性；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [When Agents Talk](https://arxiv.org/html/2608.11436v1) | 2026-08-13T08:00:00+08:00 | 共享记忆让 honeytoken 指纹可累积学习，传感器不能替代私有 reference monitor；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [A Full-Stack Characterization of High-Bandwidth Flash](https://arxiv.org/html/2608.11668v1) | 2026-08-13T08:00:00+08:00 | 区分 HBF 容量、带宽、page latency 与 KV/weight dataflow 的瓶颈；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Towards Understanding On-Policy Distillation](https://arxiv.org/html/2608.11829v1) | 2026-08-13T08:00:00+08:00 | 用 avg@K 与 pass@K 区分采样效率提升和能力边界扩张；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [LazyTrain](https://arxiv.org/html/2608.11919v1) | 2026-08-13T08:00:00+08:00 | 联合优化 checkpoint、activation placement、重算与 CPU/GPU/NVMe overlap；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DEEPSPEED`，[Ch41](../../../../books/part-04-training-system/41-deepspeed.md) |
| [Who Thinks Best Depends on How Long You Let Them](https://arxiv.org/html/2608.12150v1) | 2026-08-13T08:00:00+08:00 | 证明 token budget 可改变单项结果和模型排序，预算是 evaluation protocol 的一部分；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Qwen3.8-2.4T-A95B：开放权重与 vLLM Day-0 支持](https://vllm.ai/blog/2026-08-12-qwen3.8) | 2026-08-12 | 给出同一 Qwen3.5 衍生架构下，精确 FP4 制品、后端与并行组合如何改变 2.4T 的部署工作点；2 + 2 + 1 = 5 | 标准完成 | 仅报告：特定权重和 runtime 的发布事实，不改变 Ch49/50/54 的稳定机制 |
| [MESA](https://arxiv.org/html/2608.10108v1) | 2026-08-12 | 冻结读者和存取机制，用答案效用与 token 成本训练 query 级的结构组合选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) 的多视图按查询分配读取预算 |
| [Stream Forcing](https://arxiv.org/html/2608.10439v1) | 2026-08-12 | 分阶段改变训练的帧间噪声联合分布，从独立抽样过渡到推理式有序抽样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅在受限视频基线核特定课程，未验证可迁移的噪声配置或流式服务结论 |
| [Gated VLA-Cache](https://arxiv.org/html/2608.10824v1) | 2026-08-12 | 把视觉静态候选与动作置信触发的全量重算分离，暴露盲复用失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：门限、差值与成本只绑定同模型仿真，缺同复算预算的择时对照 |
| [ReOrder-OPD](https://arxiv.org/html/2608.10905v1) | 2026-08-12 | 同一训练池内以教师对学生前缀的可靠续写为 prompt 级排序信号，不改 token-level OPD 目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保相同训练 update 的排序对照，不推广为跨任务、迁移 teacher 或计入预开销后的通用最优顺序 |
| [ASMI](https://arxiv.org/html/2608.11138v1) | 2026-08-12 | 用注意力路径扰动补单遍置信度的筛查，负对照显示基于参数召回时该信号反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅在可编辑注意力的作者模型与受限问答切片验证，不作为通用置信门 |
| [SparSTAR](https://arxiv.org/html/2608.10519v1) | 2026-08-12 | 反证跨尺度/clip 沿用稀疏 mask，替代方案按当前尺度与 head 重建 selected blocks，不删生成 token；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的尺度/历史改变稀疏读域 |
| [When Do Anchor-Based Pointwise LLM Rerankers Help?](https://arxiv.org/html/2608.10528v1) | 2026-08-12 | 重建原实现后分别检验 shared-anchor 的对比打分、聚合和锚点构造，确认首段检索器改变聚合的边际价值；3 + 2 + 2 = 7 | 深入完成 | 仅报告：保确切 GCCP/PAGC 的复现与 BM25/E5 反侧，不写成所有锚点重排器的规则 |
| [OmniLens](https://arxiv.org/html/2608.10260v1) | 2026-08-12 | 同一低秩 probe 形态覆盖不同激活位置，分辨可解释读出和干预效益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：放大全模型探针范围的特定实现，不把探针分数升级为机制真值 |
| [Recovering Wasted Compute in Autoresearch Agents](https://arxiv.org/html/2608.10424v1) | 2026-08-12 | 分离跨分支可共享的确定环境失败和局部分支状态，验证避免重复 debug 与 search 空跑；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) 的共享环境约束正文 |
| [SkillZip](https://arxiv.org/html/2608.11079v1) | 2026-08-12 | 按触发、规则、工作流、工具 schema 与例外抽取覆盖义务，再因式分解重复技能文本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT`，[Ch74](../../../../books/part-07-agent/74-prompt.md) 的 typed consolidation 正文 |
| [ClusterBench](https://arxiv.org/html/2608.10956v1) | 2026-08-12 | 将集群回归基准按组件、节点/节点对、时间与环境身份记录，帮助定位同规格硬件和滚动软件的性能漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限 HPC 微基准证据，不推训练通信行为或 serving SLO |
| [SBCO](https://arxiv.org/html/2608.10157v1) | 2026-08-12 | 把带显式约束的规划 harness 优化拆为逐约束 verifier 与修复 policy，并保留独立可靠性门；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两类可判约束任务和生成计划预算，不泛化到开放任务或总成本 |
| [Post-Hoc Sparse Coding of Latent Communication Between Vision-Language Model Agents](https://arxiv.org/html/2608.10198v1) | 2026-08-12 | 以冻结异构模型信道的稀疏 payload 同时测重建和 downstream utility，揭示传输冗余及对照缺口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单模型对、单次，未匹配位置选择及低秩等替代压缩 |
| [Off-Axis, On Purpose](https://arxiv.org/html/2608.10251v1) | 2026-08-12 | 用等角随机旋转对照说明表征在 read-out 附近可破坏跨 token 混合，提前可读不等布局未变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模从零训练及其读出干预，未证明一般 Transformer 必须如此 |
| [Latent Critic](https://arxiv.org/html/2608.10430v1) | 2026-08-12 | 固定检测器，比 generic block 与定位到具体未落地参数的反馈，区分拦截质量和再尝试成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具仿真与有限标签，不使 latent critique 取得授权或 grounding 真值 |
| [CalibDCD](https://arxiv.org/html/2608.10462v1) | 2026-08-12 | 用已知非成员的多视角配对与有界修正校准后训练后的污染检测 proxy；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同构造 benchmark 下有限校准，不能签发单样本预训练成员证书 |
| [Cost-Aware Cross-Tier Transfer for Evolutionary Optimization](https://arxiv.org/html/2608.10694v1) | 2026-08-12 | 将搜索期应答、反思变异和部署模型分开，在同任务验证廉价搜索向上迁移何时失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 model ladders、任务和 token 单价估算，不改通用路由策略 |
| [Mitigating Context Interference for Reliable and Efficient Search Agents](https://arxiv.org/html/2608.10743v1) | 2026-08-12 | 分段遮蔽定位检索噪声来源，再将 query-conditioned 文档精炼并入搜索 rollout；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限闭集问答、教师提炼和额外模型，不能推出普遍丢弃旧/新文档 |
| [SkillLens](https://arxiv.org/html/2608.10775v1) | 2026-08-12 | 同一可视 skill schema 既可作为执行时检索证据，也可给 teacher 当训练侧特权输入，部署时 student 不需检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线 step 指标与训练来源条件不证长期闭环执行 |
| [StreamFlow](https://arxiv.org/html/2608.10949v1) | 2026-08-12 | 将视觉冗余筛掉的位置移到编码前，另用有限潜在历史和回答时的证据弱化信号触发检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相应视频协议下验证分阶段链路，未统一跨方法帧预算或外测延迟 SLO |
| [What Iterated Self-Feeding Probes of Language Models Measure](https://arxiv.org/html/2608.10986v1) | 2026-08-12 | 用共随机数和交叉固定模型/探针的正负对照，反证某些迭代自馈指标由探针构造决定；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 负控制一节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#负控制要指出切断了哪条信息通道) |
| [Power Law Graph Attention](https://arxiv.org/html/2608.10288v1) | 2026-08-12 | 区分输入依赖双线性算子的数学退化条件、分数近似、缓存推理的 token 等价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只核该架构的 cache 等价限制，不升级为通用冻结或加速计划 |
| [Reasoning Shortcuts and Value Symmetries](https://arxiv.org/html/2608.10420v1) | 2026-08-12 | 在异质变量域纠正全局值重命名与 padding 的评估错误，替代按每个真实变量域作用；3 + 2 + 2 = 7 | 深入完成 | 仅报告：纠正相应神经符号规则和测量，不外推大模型推理路径 |
| [Do Personalized Skills Help Coding Agents?](https://arxiv.org/html/2608.10319v1) | 2026-08-12 | 用保持测试集不参与 skill 生成的配对回放，对比个人、随机他人、通用和不使用 skill 的选择；2 + 2 + 1 = 5 | 标准完成 | 仅报告：有限开发者的模拟回放，证据与 skill 长度不匹配 |
| [RLMOpt](https://arxiv.org/html/2608.10471v1) | 2026-08-12 | 将 prompt 搜索决策交给递归 LM，计分、Pareto 选择与回归护栏留在固定 harness；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四个任务及各自模型设置，不以 matching rollouts 代总调用及模型成本 |
| [InSight-doc](https://arxiv.org/html/2608.10628v1) | 2026-08-12 | 将长文档视觉分辨率变为按区域行动的推理预算，配合 zoom trajectories 的训练和验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定页数、图像与 judge，未证明高分辨率预算跨任务可直接迁移 |
| [ReTree](https://arxiv.org/html/2608.10676v1) | 2026-08-12 | 搜索摘要保留来源边，在旧证据被反驳后使下游子树失效并恢复工作；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) 的派生记忆 rollback/lineage；本实现更粗 |
| [UniProbe](https://arxiv.org/html/2608.10835v1) | 2026-08-12 | 分别验同一计算轨迹的离线检测和仅用 prefix 的在线检测/重采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开源 LVLM、对象标签与可读 attention；不把 detector 预测当事实或授权 |
| [MERA](https://arxiv.org/html/2608.10333v1) | 2026-08-12 | 同一 invocation trace 先更新 skill、再适配学生、最后更新 router，用联合回放避免路由标签落在旧学生上；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证器、路由阈值与任务配置绑定，不推出通用 cost–quality 前沿 |
| [Dynamic Context Adapters](https://arxiv.org/html/2608.10525v1) | 2026-08-12 | 用独立固定大小的历史状态跨层注入 VLM，与把更多帧拼入序列的成本路径分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：特定 VLN-CE 配置及记忆注入消融，不证明历史长到任意程度无损 |
| [XCoT-VLA](https://arxiv.org/html/2608.10976v1) | 2026-08-12 | 将短语义动作 token 作为后续 flow-matching 轨迹 query 的条件，并按 token 作用分开 FFN；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短语义接口的 open-loop 驾驶对照，不作为真实控制部署或安全背书 |
| [Optimal Stopping of Self-Refining Foundation Models](https://arxiv.org/html/2608.10729v1) | 2026-08-12 | 在单调保留最佳分数、边际收益递减及常数成本条件下，把逐阶段停机策略化简为统一阈值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限符合 Markov 假设的可验证精炼及 EffiBench 对照，不能直接采用通用最优阈值 |

## 4. 证据与知识整合

### [Detecting a Route Flip](https://arxiv.org/html/2608.11212v1)

**旧约束。** MoE 量化常把质量回归统称为数值误差，因此工程上自然会优先保护 gate 或扩大个别张量精度。问题是 gate 的输出只决定路由，真正的损害还取决于被替换 expert 的计算差异；一次 route flip 可能无害，也可能放大误差。

**机制。** 作者以四组因果运行把损伤拆成 compute path 与 routing mediator：量化运行、冻结原路由、只替换路由以及参考运行。route margin 能提示是否容易翻转，却不能给出翻转的有害方向。设计含义是量化计划必须把 router、expert placement 与执行误差作为同一状态链观测，而不是只读 gate confidence。

**证据边界与 trade-off。** 证据覆盖 OLMoE 与跨模型实验，并包含 4-bit KV、BF16 gate 的受控组合；真实 int4 kernel 证据较弱，不能推出“任何 MoE 量化都必须保护全部 router”。更细的因果诊断增加 profiling 成本，却能避免把容量浪费在无害 flip 上。该边界已写入 Ch49 的 execution-plan contract，不改变 Ch21 的架构定义。

### [RoutePack](https://arxiv.org/html/2608.12146v1)

**旧约束。** RL rollout 已经产生真实 token-to-expert 路由，但训练系统通常仍分别决定样本 packing 与 expert placement；两套局部优化都合理，却可能让相同 step 的 attention padding 与 all-to-all 同时恶化。

**机制。** RoutePack 重放 rollout 路由，在 sealed planning window 内联合选择逐层 expert placement 和 attention/expert-aware sample packing。关键不是预测一个平均热度，而是保持 logical routing 在 forward/backward 期间的状态一致性，避免 planner 决策与执行时 ownership 漂移。

**证据边界与 trade-off。** 论文覆盖两个 Ling 模型、GSM8K 和单一 64×8 GRPO 配置；planner 开销未被完整计入端到端收益，也未证明 PP/CP、多节点和分布变化下仍成立。收益来自复用已有 rollout state，代价是更强的 step sealing、元数据与回放一致性。joint placement/packing branch 已写入 Ch36，Ch37 只承接通信后果。

### [The Information Abundance Paradox](https://arxiv.org/html/2608.12218v1)

**旧约束。** 增加训练上下文通常被视作“给模型更多证据”，但 pretraining objective 只要求降低下一 token 损失；当答案可直接从上下文读取时，模型未必需要把规律写进参数。

**机制。** 作者比较不同 context 条件，观察梯度贡献从 FFN 路径向 attention 路径移动，并用干预验证长上下文下的上下文依赖增强。它揭示了 data packaging 与 objective 的耦合：信息更多不等于 parametric knowledge 更强，训练系统需要区分 context-use 与 weight-internalization 的目标。

**证据边界与 trade-off。** 实验规模最高约 750M，不能直接外推到前沿 LLM 或所有数据混合。更短、打散或遮蔽的上下文可能增加内化压力，却牺牲长程建模与训练吞吐。该分支已写入 Ch28 的 objective/data coupling，并保留规模外推边界。

### [Cutting AI Datacenter Energy with Reinforcement Learning](https://arxiv.org/html/2608.11226v1)

在 7B、14B、72B GRPO 运行中结合功率遥测，显示 group-size 等 actuator 会在不同 sharding 下失去控制权。它支持“先证明 actuator authority，再闭合节能控制环”，但不证明跨集群节能比例。该原则已写入 Ch70，并 handoff 至训练 runtime。

### [LinearKV](https://arxiv.org/html/2608.11231v1)

v1 将 full-attention KV concatenation 与 linear layer state initialization 分开；代数上精确合并多个 state 不保证质量，单 state initializer 更稳。Ch45 已区分 token-indexed KV、fixed recurrent state、initializer/merge/reset 与失败回退，已有覆盖。

### [InfraBench](https://arxiv.org/html/2608.11234v1)

executor 与 evaluator 分开检查短期目标、持久状态、分布式不变量、副作用和清理；重复运行暴露一次 pass 隐藏的不稳定。Ch66 已要求 final-state、durability、risk 与重复运行分账，已有覆盖。

### [CORA-Diff](https://arxiv.org/html/2608.11235v1)

confidence+persistence gate 只继续更新未决位置并允许 block 提前终止，不改变 backbone/logit。结论限匹配的 Learn2PD/LLaDA/Dream 设置；Ch24 已把 mutable set、confidence/persistence gate、cache invalidation 与 fallback 串成同一 correction contract，已有覆盖。

### [Lost in Compaction](https://arxiv.org/html/2608.11242v1)

三类长上下文中，普通摘要会把持续有效约束当旧文本压缩；side channel 改善保留。Ch75 已将 constraint state 与语义摘要分离，并要求 version、scope、expiry 与执行前重验，已有覆盖。

### [Agent Safety Should Be a Runtime Contract](https://arxiv.org/html/2608.11274v1)

position paper 将 sandbox/permission 等 preventive control 与 test/log/diff/citation 等 evidential control 并置；不能把文献计数当因果证据。Ch78 已把 proposal、evidence gate 与 effect-time authority 分层，已有覆盖。

### [Lifecycle-Optimal Tokenization](https://arxiv.org/html/2608.11361v1)

总成本函数同时计训练成本与部署量、batch 相关推理成本；A10G/A100、1.3～2.3B、英语 FineWeb 结果不代表 7B+ 或多语种。Ch11 已将词表选择写为 lifecycle workload function。

### [PAIR](https://arxiv.org/html/2608.11368v1)

以 comparison pair 为统计单元，用 inclusion probability 修正 token allocation；无裁剪、无标准化、单步 estimator 才具设计无偏性。真实 GRPO 的 clipping、standardization 与多 epoch 会使实现成为近似；适用边界已写入 Ch33。

### [ForeWAM](https://arxiv.org/html/2608.11605v1)

Future-KV 由 frozen latent-action teacher 监督，用一次 Video DiT prefill 条件化 action denoising，部署不生成未来视频。Ch26 已区分 latent predictive state 与实时 controller，已有覆盖。

### [Transactional Continuity Kernel](https://arxiv.org/html/2608.11632v1)

只有 Commit 原子推进 authoritative branch head，并在提交时重验 ownership、pre-state、freshness 与 effect uniqueness。Ch81 已承载相同 transaction contract，已有覆盖。

### [The Sleeping Agent](https://arxiv.org/html/2608.11775v1)

matched compaction 把 temporal question 退化定位到日期/时间表达丢失，范围限 LoCoMo 十段对话。Ch75 已区分 facts、temporal order、constraints 与 execution frontier，已有覆盖。

### [Total Recall at What Cost?](https://arxiv.org/html/2608.11879v1)

同 backbone 与对话长度下，memory consolidation/retrieval 行为决定真实 token/call 成本，break-even 在模型间显著变化。Ch70 已按 archive write、derived view、summary、retrieval 与 rebuild 分解 memory amplification，已有覆盖。

### [Agent Skills Can Be Harmful](https://arxiv.org/html/2608.11888v1)

paired no-skill/skill 运行显示相关 skill 也可能把过重流程变成强制步骤。Ch84 已有 admission、cost-aware selection 与 no-skill baseline，已有覆盖。

### [RealisticTritonBench](https://arxiv.org/html/2608.12004v1)

任务来自真实 framework PR，kernel 必须回到原项目验证，避免孤立 shape 与宽松 tolerance 被利用。Ch66 已要求 buggy/candidate/reference state 与原仓库 validation path 同时可重放，已有覆盖。

### [Kernel-Managed Expert Cache](https://arxiv.org/html/2608.12103v1)

完整 expert-pool trace 比较 page-cache recency 与 static oracle，并揭示不同 reclaim 方法会污染设备流量。Ch54 已有 reclaim methodology 与 page-cache hit path，已有覆盖。

### [The Ingestion Tax](https://arxiv.org/html/2608.12114v1)

file-backed 权重以 mapped GPU-readable pages 与 DLPack 零拷贝缩短加载路径，同时要求 page alignment、resident cache 和正确的 activation ordering。证据集中 Apple、AMD APU、GH200 与低 batch decode，不覆盖 PCIe/batched prefill；该 Source Family 已在 Ch54 的加载路径正文中落盘。

### [Ready Cohorts](https://arxiv.org/html/2608.12123v1)

先证明 deadline-feasible cohort 上界，再判断 decision state 是否真正在 device；host decision 未移除时固定 device graph 反而更慢。Ch56 已用 ready work、deadline、device-resident decision 与 fallback 描述同一调度门，已有覆盖。

### [Convergent Detour Hijacking](https://arxiv.org/html/2608.12273v1)

skill description 控制 selection、body 控制 planning，攻击可绕一段受限 detour 后仍返回正确结果，终态 correctness 因此隐藏资源放大。Ch84 已要求 skill admission、paired no-skill baseline、运行时 path/cost budget 与撤回，已有覆盖；证据仍只覆盖一个平台与 mock backend。

### [MaSRead](https://arxiv.org/html/2608.11218v1)

论文把 query-blind KV fragment 作为 grow-only replicated store，以 content hash 保证身份与收敛，再用 opaque lexical tags 路由、hard attention mask 隔离读取。其关键增量是：存储收敛不等于可寻址，routing、addressing、recovery 与 final composition 必须分别验收。证据覆盖四类 store、自然语言多跳、两种模型家族；但 lexical connectivity 断裂时会确定性漏读，且最终回答仍受 frozen reader 限制。Ch77 已增加 latent memory 的 addressing contract，物理 KV 布局仍交给 Ch45。

### [Deployment Decision Reliability](https://arxiv.org/html/2608.11323v1)

论文用多种方差估计器拆分 agent、task 及交互效应，显示某些长时 benchmark 的总体榜单可靠性不能代表 hard slice 或 held-out family。Ch66 已要求 repeated runs、hierarchical sampling、item/rater/repeat variance 与 deployment slice，不需要因该受限三套 benchmark 再增加新机制；其具体比率不能外推为通用常数。

### [The Devil Is in the Interface](https://arxiv.org/html/2608.11386v1)

在底层信息和动作能力近似不变时，六种 tool architecture 仍改变 coding agent 的探索范围、重复运行一致性、步骤数和 token 使用。它把 tool schema 从“能力声明”推进为 behavior-shaping interface：平台需把命名、粒度、状态返回与组合方式纳入版本和评测，而不能只比较工具集合。证据来自 3 个 actor、11,700 条仓库任务轨迹，不证明同一排序迁移到 GUI、机器人或生产权限边界；机制已写入 Ch78。

### [When Agents Talk](https://arxiv.org/html/2608.11436v1)

论文证明共享记忆会把多个弱 honeytoken 指纹累积成可学习信号，因此“对可信 Agent 无害”的识别规则也可能被共享攻击者复用。Ch72 已把 shared-memory influence graph、private reference monitor、最小反馈与 effect-time authorization 分层，已有覆盖；honeytoken 仍只是指定 policy violation 的 sensor，不是攻击覆盖证明。

### [A Full-Stack Characterization of High-Bandwidth Flash](https://arxiv.org/html/2608.11668v1)

论文分解 HBF 的 page latency、plane parallelism、host/device path 与 KV/weight dataflow，避免把容量扩展直接写成 serving 加速。Ch54 已建立 persistent near-memory hierarchy、prefetch、resident state、SLO 与模拟/实机证据边界，已有覆盖；所测平台不能外推为所有 flash 或并发形态。

### [Towards Understanding On-Policy Distillation](https://arxiv.org/html/2608.11829v1)

作者在相同 sampling budget 下同时观察 avg@K 与 pass@K，发现 OPD 可提高小预算命中率，却不必扩张大预算下的可解问题集合。Ch33 已区分 policy mass relocation、sampling efficiency 与 capability boundary，并要求报告 budget-conditioned 指标，已有覆盖；该结论仅适用于所测 OPD 变体与 reasoning benchmark。

### [LazyTrain](https://arxiv.org/html/2608.11919v1)

固定 checkpoint/offload 规则在单 GPU 层流训练中简单可复现，但会让 PCIe、host memory 和 NVMe transfer 暴露在 critical path。LazyTrain 将 checkpoint selection、activation placement、recomputation 与通信 overlap 联合求解，再由 runtime 执行冻结策略。证据仅覆盖披露的 H800/RTX 3090、3B～27B 与对应 accuracy contract；MILP 求解、8-bit optimizer 和 fast clipping 引入 plan drift 与质量复验成本。该机制已接入 Ch41 的 offload working-set 主线，而非放入 Ch40 的多维并行 runtime。

### [Who Thinks Best Depends on How Long You Let Them](https://arxiv.org/html/2608.12150v1)

论文在固定任务上改变最大生成 token，观察到非单调 item 和跨 budget 模型排序反转。Ch66 已把 token/tool/attempt budget、truncation、abstention 与 operating curve 作为 evaluation identity，已有覆盖；四模型三 benchmark 的反转率不能作为跨域常数。

### [Qwen3.8-2.4T-A95B：开放权重与 vLLM Day-0 支持](https://vllm.ai/blog/2026-08-12-qwen3.8)

[Qwen 发布记录](https://github.com/QwenLM/Qwen3.8#news)列 8 月 12 日对外可用，[Model Studio 条目](https://help.aliyun.com/en/model-studio/newly-released-models)同日；只采官方日期，不将 8 月 9 日上传或 8 月 11 日模型卡提交当公开证明。Qwen 的 BF16／FP8 与 Inferact 的 NVFP4／MXFP4 是不同制品；开权重并未改变已公布的模型架构，已审 8 月 3 日技术正文不重计。Day-0 的 `Quick start`／`FP4 quantization`／`Optimizations` 说明：在现成 3.5 hybrid runtime 中，Inferact 选择部分层（含 routed experts）做 RTN 权重量化及激活校准，两个 FP4 示例都用 TP8、MTP-3；NVIDIA 示例显式选 FlashInfer CuTeDSL linear backend，AMD 则描述 AITER 与 MXFP4 路径。作者同时提到 attention 的 DP/TP 与 MoE 的 EP，不能把优化章节的吞吐配置混写成上面的 TP8 示例。

[维护方后续配方](https://recipes.vllm.ai/Qwen/Qwen3.8-2.4T-A95B)（9 月 14 日更新）把低延迟运行点具体为 8×B300 的 Inferact NVFP4、8×MI355X 的 Inferact MXFP4，以及两台 8 卡节点的官方 FP8 TP16；其 BF16 规格表另列 24 卡 B300／MI355X，且与同页预设命令标记的两节点 BF16 不一致，不采统一最低门槛或以生成命令证明实测。配方说明的是绑定拓扑与配置的路径，不证明所有平台、本业务输入输出、长上下文并发或生产 SLO。Day-0 只有 GSM8K、AIME25@3 的 FP8 对 NVFP4 初检并提示推理预算影响复现；精确比较预算、请求形状、batch、并发、硬件与端到端成本未在该表披露，不采等精度或跨硬件泛化。Ch49 已把量化制品与执行计划分开，Ch50 已分开 serving 机制和 release 兼容证据，Ch54 已分开权重与动态运行内存。新增的是该制品的配置证据，故仅报告，未重复加入通用机制或改书。

### [MESA](https://arxiv.org/html/2608.10108v1)

v1 §3–5 / Tables 1–2：五种记忆结构封装表示及其访问方法，离线先扫 31 个非空组合；部署 selector 只读 query 和可观察交互摘要，生成 evidence subset 后由不变的 reader 作答。AMA-Bench 同模型、同 prompt、五次 episode-disjoint 划分；主试验 Qwen3-32B 由该模型同源 LLM judge 判分，因果推断切片反低于 AMA-Agent；LoCoMo 用 conversation-disjoint 和 token-F1，不能混为同一结果。构建五视图、search 与 reader 生成都不因 fewer evidence tokens 自动变便宜。Ch77 已有多视图共享来源、按 query 分配结构读取预算和不能将派生视图当独立事实；搜索实现只保日报佐证，不另加通用原则。

### [Stream Forcing](https://arxiv.org/html/2608.10439v1)

v1 §3.1–3.3、§4.1、§4.3（表 4–7）：将 noise-level 的帧间联合分布从独立抽样经 10 档过渡至 inference-aligned，再在后者上训练；保 per-frame 覆盖、轨迹平滑与跨帧相关，不是推理时更改同一个单帧 schedule。作者用 UCF-101/Taichi-HD 256²、16 帧生成及 128 帧外推比较；只用两端抽样与中间课程的对照可支持此模型条件下的联合分布选择，不能把 FVD 当时序物理正确性或端到端时延，更不保证拉长后稳定。Ch24 已分开训练 noise population、推理中间状态和流水线历史质量；本次只保留该课程的受限证据，不据此推广其 logit-normal 参数或建新流程。

### [Gated VLA-Cache](https://arxiv.org/html/2608.10824v1)

v1 §IV 给的是每个动作 token 的 top-1/2 **softmax 概率**之差的均值；摘要/作者项目页简称 logit margin。观察相似先给复用候选，动作预测不确定才舍弃该次复用结果并做全量重算，不会因读取 margin 无需另训而零成本。§V Tables I–II 在 A100 仿真比较 full inference、原 VLA-Cache 与 gate，OpenVLA 和 OpenVLA-OFT 阈值分别在 LIBERO-Spatial 筛；OpenVLA-Goal/Long 对盲复用的恢复和 OFT 缓存本来稳定的对照不能合称必增益。FLOPs/step 不是闭环墙钟、deadline 或真机安全；亦没有复算次数配平的随机择时实验。作者页只链同一 arXiv，IROS accepted 不证明更早全文。仅保这条低置信回退实验，不能给 Ch26/45 的通用 policy 安全门。

### [ReOrder-OPD](https://arxiv.org/html/2608.10905v1)

v1 §Method 与 §Experiments，尤其 [Table 4–5](https://arxiv.org/html/2608.10905v1#Sx5.SSx3)：对当前 student 诱导出的前缀，多次由 teacher 续写，以 verifier 正解率定义 prompt 的 continuation reliability；不把置信度、teacher 独立正确率或 dataset difficulty 当等价。实际方案另采一个 student rollout，和同题 verifier-correct teacher 库作 ROUGE-5 最大重合度，再排序；真正训练的 rollout 另采，不把 proxy rollout 当目标。DeepMath-1K full-pool oracle 比较固定 prompt 池和更新预算的降序、随机与升序，另有 proxy 消融及 Qwen/Gemma 数学、Qwen 代码实验；三种子和个别 AIME 条件原方案更好，报告的省样本量特指评分而非端到端，teacher 库生成、verifier、排序与模型变化后的重估要计费。与 Ch33 已有的前缀深度课程、逐响应指导权重是不同控制面；该局部次序实证仅报告，不补写通用课程原则。

### [ASMI](https://arxiv.org/html/2608.11138v1)

v1 §Method、[§Experiments、表 1/3/4、图 4–5](https://arxiv.org/html/2608.11138v1#Sx4)与 Limitations：运行固定模型后扰动一层的 attention-head 输出，比较同一 greedy 答案的各 masked teacher-forcing 分布。CoQA、SQuAD、BabiQA 的受限实验证据支持在高输出置信的 grounded 子群中追加路径脆弱性信号；同一 SQuAD 去掉 passage 与 closed-book TriviaQA 负对照则在 MSP 持平或更差，Llama-2 的 BabiQA 还有 head masking 不敏感的例外。省额外随机生成不等无额外前向：作者设 40 个 mask，H100 MIG 的 CoQA 较 semantic entropy 便宜但短 SQuAD 反贵。AlignScore、基础模型及按 protocol 选层的结果未验证闭源、post-trained 或开放任务，也不证明 epistemic/aleatoric 可分。Ch66 的风险—覆盖与条件人口框架仍适用，仅保这项白盒受限测试。

### [SparSTAR](https://arxiv.org/html/2608.10519v1)

v1 Pattern Analysis、Method、Experiments / Tables 1–2：比较相同目标密度下 single-transfer、every-2 和 every-scale；同一旧 clip 成为参考，并不保证新 clip 查询仍重用旧选择。运行时对当前尺度、当前 head 的 128-token 连续 tile 打分，保 text、早层相关条件和生成 token 本身；选块是减少实际读取，不是释放 KV 或少生成尺度。实机是 8B InfinityStar、BF16、两张 H100 NVL，dense 用同提示/种子；其他加速器文中引用的数字不在该硬件重测，PSNR/SSIM 只是与配对 dense 输出相似，不证明质量等价。Ch24 已具体解释跨尺度 ID 必须按新网格和历史来源解释、稀疏读域与减少尺度不是一回事；局部 kernel 与速度留报告，不改 Ch49 的实现边界。

### [When Do Anchor-Based Pointwise LLM Rerankers Help?](https://arxiv.org/html/2608.10528v1)

v1 §3–7、§8.1：原文聚合式表面写均值，公开代码实际上先按 query/component min-max；还要固定截断、prompt 模板等，共八处补齐后 TREC-DL 的平均绝对差回到作者所报 1.6%。后续同实现内换 BM25 为 E5-base-v2，使用 Holm–Bonferroni 和 query-paired bootstrap 比较三种 score 关系。对比项大体保贡献，但加普通 pointwise relevance 的聚合在 22 个主要设置仅 5 个显著增益、一个显著反退；E5 的八个 BEIR 子集有七个无聚合增益证据，不等证明完全等价。简化锚点用固定规则混排 top 句子，实验证据不能外推到其他检索人口/成本；replication 结果也不是我们独立跑过。Ch76 已明确区分候选池与打分支路，Ch66 分开公开 artifact 与可复现执行。保留该实现的适用条件，不把一个锚式打分规则当成全局验收原则。

### [OmniLens](https://arxiv.org/html/2608.10260v1)

v1 §3–5 / Tables 1–2：residual、attention、MLP 的同宽激活共享 translator 结构而非必然共享权重；低秩参数与 optimizer state 缩放和 vocab projection 峰值是两件事。Top-k 只在截断集合重归一，改变目标；Top-k+IS 仍精确分块计算全词表 log-normalizer，只让子样本的 KL 求和项无偏，不等完全跳过词表。GPT-2 有 full-KL/秩对照，70B 的全类型覆盖来自系统实现；浅层翻译质量仍较低。观察到强读出和最有效干预点不相同，只记录这条表征测量的限制及受限工具，不把定位推广为机制因果或所有模型可用。

### [Recovering Wasted Compute in Autoresearch Agents](https://arxiv.org/html/2608.10424v1)

v1 §3–4 / Tables 1–3：在 AIDE/ML-Master 的同 underlying model 树搜索中，让全局 debug consultant 保存可跨分支复用的失败证据；AIDE 的重复错误明显少于原 scaffold，控制层引导 HPO 却在 ML-Master 触发不同的失败级联。TS 的改善与扩宽初始草稿区分，另有 MLEvolve 固定设置只换 selector；结果限九个表格任务与有效提交的样本。Ch81 已将 deterministic 环境事实、归一化、来源和分支私有状态分开，正好承载其增量；不把该实验作为自主科学研究/生产工具资格。

### [SkillZip](https://arxiv.org/html/2608.11079v1)

v1 §III–VI、Table I、Fig. 5：把既有技能编为带作用域的 typed units，共享重复义务但不可删稀有 exception，歧义原文留残差；常驻更新在 patch 应用时只重整受影响的 scope。BFCL-v4 Web Search、LiveMath、SpreadsheetBench 比同一模型、工具与训练后冻结技能，保留 no-skill、人工和 uncompressed 对照；无下游评测参与压缩选择不等没有评测费用或任意改写行为相等。Ch74 已具名承载 typed extraction、稀有 guard、未解析文本与后续 canary，未重复加段。

### [ClusterBench](https://arxiv.org/html/2608.10956v1)

v1 §III–VI：一次 Slurm 提交安排同节点/节点对的 CPU、GPU、内存、互联或 I/O 组件微基准，结果绑定 placement、编译/运行环境与实际同步窗口，连续测量再区分空间差异和配置变化。三个 NHR@FAU 集群的 CPU/GPU 等组件是不同测量，温频功耗相关不能判唯一原因；纯组件隔离正是好定位的代价，也不能替代模型 collective、mixed workload 或完整应用回归。仅保这项可复用的诊断模板证据，不从 HPC 数字推云推理 SLO。

### [SBCO](https://arxiv.org/html/2608.10157v1)

v1 verifier bank 与 alternation、§4–6 / T1、T4–5：固定优化器依次修订 verifier 的接口和实现以及 repair policy，质量门留不可靠约束为空；Travel 的空间距离等字段不足时，无信号不能靠多轮优化求得。与 HGM-C 比的主要预算是优化期生成的计划数，不是所有模型调用、token、规则构造或部署耗时；Shopping 和 Travel 有持出，但非可任意迁移的自我改写。仅保这类有现成校验器可重放约束的工作点，不改 Ch81/84 的准入规则。

### [Post-Hoc Sparse Coding of Latent Communication Between Vision-Language Model Agents](https://arxiv.org/html/2608.10198v1)

v1 §3–5 / T1–2：冻结 Qwen3.5-9B 与 LFM2.5-VL-1.6B 原 codec，取 activation 训练 SAE，用 uint16 索引与 FP16 值而非稠密 FP32 传输；payload 不含模型字典共享、packet header、实际序列化及网络成本。九项题的单跑，七项均分排除 dense 也零命中的 AIME；下游均分近似不足证明等质量。文中明确 1026 位置只有 18 个有效语义群，尚缺同位置数/相同字节预算下纯低精度、低秩或位置筛选对照；只支持固定链路可压缩，不归因 SAE 独有，不改跨 Agent 消息契约。

### [Off-Axis, On Purpose](https://arxiv.org/html/2608.10251v1)

v1 §2–5、Fig. 3–4 与训练种子表：在单种 12 层结构的收敛实例，用等角随机 rotation 与朝 read-out 的干预比较，后者的主要损伤在跨 token value mixing；Procrustes 只解释部分末层变化，不能以旋转概称输出写入。将层读出压到轴上可保 perplexity/LAMBADA/BLiMP，却缩小有效表示维度；选择 fixed rotation 和只加惩罚项的收敛差异受训练 seed 影响。只保小模型、指定读出坐标与指标下的反例；不将局部实证上升为所有注意力必经的隐层相变。

### [Latent Critic](https://arxiv.org/html/2608.10430v1)

v1 §2、§5 / T4–5：训练 LoRA 从冻结 actor 的生成得到参数 grounding 诊断。保持检测器在 prior action 前的位置一致，generic block 只报不通过，specific 条件反馈涉嫌缺来源的字段；后者在 500 ID/200 OOD ReAct 仿真设定改善 recovery 和参数 F1，但单人验证、合成标签与排除格式/缺参数例限制结论。可定位解码的额外读写和重试都要计，不构成授权、领域有效性、真实 executor 或线上低延迟证据；Ch78 的 proposal/evidence gate/effect-time 验证仍各自独立。

### [CalibDCD](https://arxiv.org/html/2608.10462v1)

v1 §4–5 / T2–4：同一已知非成员输入、同目标模型及同检测器只改提示视角，保留一致抬高误报的偏移向量；在求纠正映射的同时保留部分可能有会员信息的分量，并重训检测器。比较四库、三种 7–8B 后训练模型、两套 feature-based 基线；随机视角/单视角及移除 consensus 的消融反退，但对三种不同模型不能把观察到的 prompt 响应差全归后训练的因果干预。此校准依赖已知标签和原检测器人口，不补原训练语料不可观测性；仅报告受限 FPR/TPR 改善，不产生个体成员或数据合规断言。

### [Cost-Aware Cross-Tier Transfer for Evolutionary Optimization](https://arxiv.org/html/2608.10694v1)

v1 §3–5 / T2、§9：反思变异者不必每次执行高量 fitness answer，便宜模型在搜索中承担大多数 token，选好的 prompt 再不改动部署到贵层；固定部署短任务比较、无优化 seed 与只换 reflector/answerer 的控制显示向上转移不是恒成立。48 个主要工作点有 36 个获得同级昂贵搜索的持平或更好，价格按 token 数代入作者表，非账单或当下市场价；near-zero 下层能力和缺 prompt headroom 会失效，其显式度差异不能作已证明因果解释。相比现有 Prompt 与平台成本分账，只保受限的角色分离实证。

### [Mitigating Context Interference for Reliable and Efficient Search Agents](https://arxiv.org/html/2608.10743v1)

v1 §3.1–3.3 / T1–2 将历史动作、观察、最后一次文档分段遮蔽，帮助定位该测试中最新文档带来的干扰；重写和抽取对照从同一 query 出发，进一步用 teacher 训练 refiner，在 RL rollout 上应用。§4 / T3–4 把 exact match、平均检索调用、上下文长度与平均时间分别比较；删除文档遮蔽的是输入，不能证明它在未测试任务不提供必要反证。固定 QA 数据、GPT-4 派生 refinement 再加额外模型没有免费；保 Ch75/76 的证据选择原则，不写通用的检索轮次删减策略。

### [SkillLens](https://arxiv.org/html/2608.10775v1)

v1 Method / T2、T4–5，区分推理期 retrieval 与训练期 privileged VSC：前者给不改参数的执行器当前状态相关卡片并展开图像，后者给 teacher source-aligned 的卡片与视觉证据，student 只读任务自身屏幕与历史并用自产前缀蒸馏；消融的 text-only、随机和不相干卡是不同反事实。所比 Mind2Web、WebLINX-BG、OSWorld-G 的逐步动作/定位协议与真实长程工作流不同；不能用后来 v2 的另组独立检索结果替 v1，也不把不部署检索当训练免费。仅报告视觉卡和蒸馏的这个具体组合，不认为同一 skill 可穿透来源、版本与权限边界。

### [StreamFlow](https://arxiv.org/html/2608.10949v1)

v1 §3–4、T1–3、Fig. 3/5：中期在视觉编码前过滤帧内重复 patch，长期按相似维护有限 LoRA 压缩历史；回答时的 visual attention score 降低只触发潜在历史检索，不证明已 grounded。冻结 Qwen3.5-9B、单独训练压缩器，消融区分两级缓存；T3 前端、decoder、完整任务不是同分母，其他方法的帧策略各异。作者流式和离线视频协议不支持任意实时摄像、真实交互或不掉关键 cue；不将 attention 当权威 validator，不重复建立缓存机制 owner。

### [What Iterated Self-Feeding Probes of Language Models Measure](https://arxiv.org/html/2608.10986v1)

v1 §2–5、T1 与 §7：同序访问与共随机数保证未扰动双轨探针一致；在独立可解的 Domany–Kinzel 正对照验证已知性质，再分别固定模型改 probing construction 或固定 construction 改 checkpoint。构造规定传播锥，半径缩放在比较的模型组近似不变；固定构造下训练过零则呈差异，不能因前者为 artifact 就把所有读数否定。未点燃的增长指数未定义，不当成真实零；注意力消融不能唯一定位过零原因。Ch66 已把“交叉固定对象与探针 + 可解正控”补到负控制一节，不采用具体实测倍率，也不外推到自由生成或所有自我强化。

### [Power Law Graph Attention](https://arxiv.org/html/2608.10288v1)

v1 §3–5，尤其 Prop. 5.2、发号前既有 PLDR 架构：原结构允许 input-generated bilinear operator，严格输入不变时才可约成常量广义 SDPA；仅小数值波动不证明全前缀缓存等价。逐行 score 可在所有可见列共同加常数而不变分布，所以 `operator 不变` 是充分非必要；反过来测很小的 `A` 波动也不够，误差还作用在历史 K/V 与解码 margin，在训练以全块统计与逐前缀生成口径不同。作者的数值验证绑定 pinned releases/checkpoints；不采全架构加速或 generalization，也不把理论足以支撑的条件换成统一 cache 策略。

### [Reasoning Shortcuts and Value Symmetries](https://arxiv.org/html/2608.10420v1)

v1 §2–4、§6 / T1–3，对原 [全局对称定义](https://arxiv.org/html/2608.10420v1#S2)逐变量成立条件检查：异质颜色、形状等取值域上同一个共享置换不适用，padding 延拓又会让 verdict 随值的排列变化。以各变量自己的 (S_i) 上的置换作用保留语义域，CLE4EVR 的确切规则同任务、同解集比较显示 padding 的高未解释率与合法 componentwise 计算不一致。另一组结构预测并非全部成立，且学习模型只测相应弱监督规则，不能用这个数学修正推通用 LLM 的推理忠实性或只要有对称性就无 shortcut。归原领域的测量纠错，不改 Books。

### [Do Personalized Skills Help Coding Agents?](https://arxiv.org/html/2608.10319v1)

v1 §2–4 / T1–3：用 developer 的 evolution sessions 提取偏好并和 held-out sessions 的模拟用户轨迹配对测试；通用 skill 平均更强，但主比较与无 skill 的配对差未过常用显著阈值，两个 skill 的字数与规则数又不同。个人历史和新任务高度相关的子集才看到收益方向，模拟开发者并非真实 replications，不能在普通用户或生产权限下推个人 skill 一定值得注入。仅保 generic/no-skill 对照的验证提醒。

### [RLMOpt](https://arxiv.org/html/2608.10471v1)

v1 §3–4、Results：递归 LM 自决定候选、预算与诊断顺序，固定 harness 冻结 scorer、选择和 regression gate；任务模型匹配时用同 test population，主要同 seed 对照之外另有额外 seed。推理型搜索可反复看工具诊断且部分工具不计 task-LM rollout，故同 rollout 限并非搜索与 evaluator 等全费用；初始 seed 余量也能改变收益。只报告基于固定条件的 prompt search 证据，现有 Ch74/81 的验证权威不交给 optimizer 自证。

### [InSight-doc](https://arxiv.org/html/2608.10628v1)

v1 §3–5 / T1–4：以低分辨率浏览原页，对证据不足的 bbox 才提交 zoom 请求；训练使用人工/模型构建区域轨迹后做 SFT/RL，与只开放同工具但未适配的 VLM 控制比较。40 页上限仅影响长文档的实测部分；标准 judge 不是页面证据校验器，速度上限分析不替代所有 API 的实测时延。证据支持对所测任务将视图分辨率作为可选择资源，不能证明整个长文档均被模型访问或确认不可回答。仅报告精读策略，不修改 Ch23/75 的长期表示或证据状态。

### [ReTree](https://arxiv.org/html/2608.10676v1)

v1 §3–6：树节点绑定部分快照、开放问题与 passage 证据；发现冲突时整棵依赖子树剪掉，再从复原位置继续搜索。多跳 QA 的固定对照和 passage entailment 检查支持部分纠错，但硬剪会删除仍成立的分支，外部 store/遍历和修剪后重试也增长；固定当前 context 不能声称总工作量固定。Ch77 已有 authoritative lineage 和按依赖失效，本实现的整树剪枝不比已有更细的 rollback 普适，已有覆盖。

### [UniProbe](https://arxiv.org/html/2608.10835v1)

v1 §4–5：以 image patch、query 与 response token 的关系图读冻结 LVLM 一次 forward 的内部 trace；offline 对响应可做双向读数，在线明确替换成只读当前 prefix 的 response GRU，检测后重采样。POPE、对象标注与 self-caption 不是同人口；受限 CHAIR 标签和模型自生成的校准数据不是所有语义 hallucination 的真值。检测开销和重采样另计，未测试闭源/长视频/长期证据可靠性，不把近似延迟或报告的对象改进推广到支付真实效果的 guardrail。

### [MERA](https://arxiv.org/html/2608.10333v1)

v1 §3–4 / Alg. 1、T1–2：失败调用的经验先改 skill 前缀，学生 LoRA 消费这一前缀重训，router 则最后以当前学生产物校准；发布资格仍由整组联合回放与 verifier 控制。HumanEval+MBPP 的三种子直接 SLM pass 禁用路由，与启用回退后按 always-large 归一的成本是两个实验；TAU-2 又是 adapter-only 比较。只支持实际 verifier 覆盖和有限脚本任务，跨阶段 label freshness 的通用原则已存在，不由命中统计批准无可信 verifier 的自动发布。

### [Dynamic Context Adapters](https://arxiv.org/html/2608.10525v1)

v1 §3–4 / Fig. 2、T1–3：用独立动态压缩路径维护固定数历史槽，并把 compact memory 注入 VLM 多层，不追加所有历史位置；在同一实验内用 adapter 形式、压缩和向量长度做消融。VLN-CE 的 low-level action 与采用 waypoint、额外视觉数据的行不可直接归一，吞吐和显存也不证明保存了远处细节。保固定状态预算、压缩代价与语义遗漏的既有原则，只报告该注入工作点。

### [XCoT-VLA](https://arxiv.org/html/2608.10976v1)

v1 §3–4 / T3–4：离线从已有轨迹构建动作证据，再将场景说明压进有限短词表；主干分别把短 XCoT token 和轨迹 query 交各自 FFN，轨迹头读取前者而非把其直接提交控制器。trajectory-only、verbose CoT、latent token 等对照量的是日志中的 6 秒 open-loop 误差；更短输出未直接证明完整感知到控制 deadline 或安全。已存在的 Ch26 语义计划与低阶执行分责仍适用，不将这次有限表示替代升级成普遍驾驶结论。

### [Optimal Stopping of Self-Refining Foundation Models](https://arxiv.org/html/2608.10729v1)

v1 §III–VI 将验证分数建模为 Markov 状态，以线性终止收益、固定单轮成本和上限 (N) 决定继续或停止。`Obs. 1–2` 要求同一扰动下转移随起始分数不降、增量不升；实现保留当前最佳，所以新状态不会比旧状态低。依赖这些精确假设才从逐阶段阈值化简为一个阈值。§VIII Fig. 7 在同一 EffiBench 的 50 个独立于拟合任务上比较三模型的 UCB 与固定 1–6 轮，统一最多 10 轮，作者按 2026-03-17 token 价估算成本；标量 GP 拟合和 scorer 校准增加费用，同一验证域不覆盖不可验证输出、上下文持续增长或变动成本。只保这个可检查的停机条件，不写统一阈值或线上保证。

## 5. 缺口与下一步

- **终态保留项：** [Anthropic Multiagent Systems](https://www.anthropic.com/research/multiagent-systems) 只显示 2026-08-13，Hunyuan ELR 的展示日期与机器时间冲突；两者均缺可唯一归窗的带时区 creator-primary 时间。它们不用于正面证据、Books 或无遗漏断言。**定点重开条件：** 取得可解释首次公开时刻的官方记录后，只重开日期归属与受影响候选。
- 9 个 Books 增量已写入对应机制正文；2608.12114 此前已有唯一 Source Family marker，没有重复写入。
- **补窗外部目录保留：** [混元 Research](https://hunyuan.tencent.com/research) 原动态表面已明确停止，不重试或切换路径；[Meta FAIR Publications](https://ai.meta.com/research/publications/) 本次页面不可用。两者都缺可复查的目标日官方切片，不用于覆盖保证；收到同日合法可用的官方目录或作者具名正文后只核那个缺口。OpenReview 的具名日期障碍见下。
- 自馈 probe 的唯一 Books 增量已进入 Ch66 负控制一节，并经独立写后核对；其余新增不改书。
- **具名日期保留：** [Actions Speak Louder than Words](https://arxiv.org/abs/2608.11110v1) 的 arXiv v1 公告联合限定 08-12，但 Microsoft Research 归档显示 08-11、publication 页只有月级，另有 COLM 正式稿。须有较早作者全文、带时区公开时刻或可核首次公开的官方旧版，才定点恢复，未就此认定当窗首次或重复评分。Seed [Harness-IF](https://arxiv.org/abs/2608.11727v1) 的已证 arXiv 归属为北京时间 08-13，其 author listing 不证明 08-12 全文开放；另由真实归属日独立处理，不阻塞本窗。
- **补窗日期保留：** [CurveFP v1](https://arxiv.org/abs/2608.10010v1)、[DocsChisel](https://arxiv.org/abs/2608.10037v1)、[FlowScout](https://arxiv.org/abs/2608.10039v1)、[When Chain-of-Thought Helps and When It Hurts](https://arxiv.org/abs/2608.09942v1) 的官方排程与精确 `registered` 只能给跨日区间；定点作者源检索未发现可钉的同版当日公布记录。保留为有界线索，不作 08-12 正面证据，不入候选或 Books；取得同版官方日公告、或带清楚日期和公开身份的作者全文后，仅重开这些身份及后续实质修订的归属。
- **定点重开条件：** 按上列具名日期原件和组织目录片段恢复相应缺口。终态保留项不用于正面证据、Books 或无遗漏断言。无尚可执行的当窗普通待办。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

核对 14 个 Daily 来源义务、两个具名触发及范围限制；用七份实际主题响应复算 157 条返回、144 个去重身份，查已审精确 v1 与当窗日期，不以主题命中当候选。比对备份中原 29 行、原时窗及证据块均未动，复算全部 32 个新增 arXiv 初版的提交与公告/登记界，与 Qwen 权重发布组成 33 个家族。核对全部新增的贡献、证据记录和处置，重开标准审阅的五个具名边界：Optimal Stopping 有可采用的条件化停机证据；DuplexWorld、LinkedIn 支持 Agent、词表反推隐语料与 GUI grounding 四项不扩大到其它研究/版本，具体不准入理由留在来源档。OpenReview 和 Meta 的受阻目录、混元停止及其它跨日记录没有提升为证据。

Ch66 实际写后核对通过，取得的是固定模型改变探针、固定探针改变模型与可解正控，非跨模型稳定性保证；未点燃的指数无定义不同于真零。Ch33 的同池排序和 Ch76 的特定锚式重排复现保留在报告，不为这两个局部对照改书。V3、引用和限定差异检查通过；[独立终审原始范围](../_sources/daily-20260813/SUPPLEMENT_20261121.md#独立终审)。这不是全库召回或全部附件复读。


原小时窗复核者：`/root/aug09_16`；原小时窗结论：通过。以下为保留的历史验收，不能替代 8 月 12 日自然日补查的独立复核。

独立复核从 500 项官方公告身份首项开始重放题摘语义筛选，恢复 8 个 false negative，并确认 29/29 exact-v1 可访问、未见 withdrawn 标记、§3/§4 一一对应。对 Books 的 fresh-context 比较把 10 个原提案降级为已有覆盖；9 个真正增量已逐项核对 source-family marker、正文位置、owner、证据边界与相邻衔接，其中 LazyTrain 从 Ch40 修正到更匹配 offload working-set 的 Ch41。日期不确定的 Anthropic/Hunyuan 材料作为终态保留项隔离，不用于正面证据、Books 或无遗漏断言；取得带时区 creator-primary 时间记录时只定点重开归属。
