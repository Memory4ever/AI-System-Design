# Daily Research — 2026-08-11

**规范：** V3
**窗口：** 2026-08-10T09:00:00+08:00 ～ 2026-08-11T09:00:00+08:00
**窗口说明：** 保留既有窗口和候选，仅按 2026-11-21 恢复授权补查遗漏；不移动已处理材料的归属。
**补充窗口：** 2026-08-10 ～ 2026-08-10
**冻结候选日期：** [原报告](../_sources/daily-20260811/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-09-08T00:03:21+08:00
**补查检查时间：** 2026-11-21T18:51:02+08:00 ～ 2026-11-21T19:17:31+08:00

## 1. 结论

原窗口：14 个每日来源按原报告处理，其中混元留有日期保留项。arXiv 官方公告批次跨分类去重后有 1,188 个身份；标题先排除明确领域应用，完整摘要再判断是否改变大模型或大模型基础设施的长期机制。独立复核重开高信号题摘范围后，将候选分母由 20 项修正为 31 项。高信号集中在授权与证据 lineage、MoE/KV 的状态 ownership、训练并行、serving correctness、检索执行与可归因观测，而不是单任务精度改进。

30 项完成 exact-v1 深入审阅，1 项完成标准审阅，全部检查 withdrawn；其中 11 项由现有 Books 的具体命题承载，19 项长期增量已写入对应 canonical owner，1 项因证据主要来自受控模拟且关键检测依赖 model judge 而仅保留日报。独立写后审计确认 marker 唯一、语义绑定正确且正文均位于 Review notes 之前；OpRAG 的 Daily trace owner 也已从误记的 08-09 修正为 08-11。

补窗新增 30 个材料家族（28 项 arXiv 初版、2 项机构发布），4 项完成深入、26 项完成标准审阅；另有与此前日报精确复用的事件，不计入补窗候选。新证据中，两处改变长期判断：动作预测中心化只消去真正共享的成分，不能用正面 probe 或栅格控制结果替代其它控制验证；污染校正不能用同一均分代替逐题恢复。两处已经写入 Ch25、Ch66 并通过独立写后核对；9 项有现有正文承接，其余仅报告受测证据或发布条件。补窗已通过日级独立验收；具名日期与档案缺口保留。关联日期、反证及来源边界见[补查原始记录](../_sources/daily-20260811/SUPPLEMENT_20261121.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原窗 Research 归档；补查官方 [RSS](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/08/_sources/daily-20260811/openai-rss.xml) 1,421 条按公开日期在 08-10 有 7 条，2 篇同期 Daybreak 公告合为一家族 | 已检查 | 仅采用发布的权限与监督约束 |
| SRC-ANTHROPIC | 原窗 Research 日期列表；补查[日期表](https://www.anthropic.com/research?hsLang=en) 08-12 至 07-28，08-10 的数学成果原文确认超出范围 | 已检查 | 无 |
| SRC-GOOGLE-AI | 原窗 DeepMind / Google Research 目录；补查 DeepMind Publications 首屏跨 08-26 至 08-05，Blog 近邻 08-12/08-06；Google Research 出版目录和主线主题定点日期检索未见具名当日研究 | 已检查 | 非完整历史档案 |
| SRC-META-AI | 原窗 FAIR 日期目录；补查 Meta Research 与官方日期定点查询，找到 08-10 Muse Glimmer 与同日合作发布 | 已检查 | 10 月论文另事件 |
| SRC-QWEN | 原窗官方文章目录；补查[官方日期源](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/08/_sources/daily-20260811/qwen-english-archive.json) 41 条，跨 08-03 与 08-26，无 08-10 | 已检查 | 无 |
| SRC-DEEPSEEK | 原窗官网研究更新；补查 Research & News 夹 06-24 与 09-10，API 的 08-16 为价格生效 | 已检查 | 无 |
| SRC-MOONSHOT | 原窗官方 Blog 与公开仓库；补查平台 Blog/changelog 与官方具名仓库日期线索，未见 08-10 范围内新发布 | 已检查 | 限公开可见切片，不是历史变更全表 |
| SRC-TENCENT-HUNYUAN | 原窗 Research“全部”目录出现 ELR 项且日期字段冲突；补窗新增时段没有已允许复用的历史快照，不重访原动态目录 | 受阻 | 见 §5，保留明确外部停止 |
| SRC-ZAI | 原窗 Research 日期目录；补查其 06-16 GLM-5.2 至 08-14 GLM-5.3，加官方发布说明和当日定点检索 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | 原窗 Research / Blog / Publications；补查论文倒序首屏 08-12 至 08-06，音频 Blog 上近项是 08-05 SeedRealtime | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 原窗技术博客与仓库发布；补查 Blog、Research 与 ERNIE Release 首屏，模型记录跨 11 月与 05-09，无当日原始事件 | 已检查 | 限可见目录和日期定点 |
| SRC-XIAOMI-MIMO | 原窗 Paper / Blog 与官方仓库；补查 Paper 可见日期与具名仓库/官方域日期查询，未见当日主线更新 | 已检查 | 仅可见日期切片，不把宣传卡或 issue 当发布 |
| SRC-MINIMAX | 原窗 Research / Blog；补查中英文博客 H3 7 月末至 Music 3.0 的 08-13，Agent Tech 可见最早 09-19，定点官方仓库无本窗信号 | 已检查 | 无 |
| SRC-ARXIV | 原窗官方新公告跨分类去重 1,188 个身份、31 个有效候选；补窗以模型、训练、推理、多模态、Agent 与评价七条主题查询，87 条返回、79 个去重发现身份，13 个复用已处理，另用相关分类标题片段补检 | 受阻 | 四家族公开日期跨补窗边界，见 §5；无全分类召回断言 |
| 表外：[ICML F2S Workshop](https://icml2026-f2s-workshop.github.io/) | 仅为查重打开 WorldTrace 具名 07-10 oral 和 [作者原海报](https://research.nvidia.com/labs/sil/projects/WorldTrace/poster-worldtrace-vertical.pdf)，证明核心机制此前公开 | 已检查 | 不扩扫其它会议材料 |

查询、分页、截断、代表性排除与旧精确版本交集见[补查原件索引](../_sources/daily-20260811/SUPPLEMENT_20261121.md)。没有周频来源被重新扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MasDrift](https://arxiv.org/html/2608.07556v1) | 2026-08-11T08:00:00+08:00 | 将 user authorization 作为跨 agent handoff 必须保存的独立状态；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-MULTI-AGENT`，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [RouteGuard](https://arxiv.org/html/2608.07583v1) | 2026-08-11T08:00:00+08:00 | 用 conditional regret 与 workload-cluster sampling 判断路由收益能否被认证；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Evidence-Locked Judge Selection](https://arxiv.org/html/2608.07813v1) | 2026-08-11T08:00:00+08:00 | 将 LLM judge 从 shipping authority 降为受 evidence admissibility 约束的 proposal；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [CommitKV](https://arxiv.org/html/2608.07855v1) | 2026-08-11T08:00:00+08:00 | 用 tool-call commit 前后影响区分 dormant 与 completed KV；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [TelemetrySuffBench](https://arxiv.org/html/2608.07899v1) | 2026-08-11T08:00:00+08:00 | 分离 failure detection、origin localization 与证据不足时 abstention；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-TRACE`，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [Reproducible MoE Expert Caching](https://arxiv.org/html/2608.07911v1) | 2026-08-11T08:00:00+08:00 | 证明 replay semantics、污染与 operating regime 会反转缓存策略结论；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Persistent Semantic Entities](https://arxiv.org/html/2608.07952v1) | 2026-08-11T08:00:00+08:00 | 将 name binding、event trigger 与跨边界 propagation 识别为隐式 Agent state；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控 runtime 与 judge 证据不足以确立普遍生产机制 |
| [EasyBalance](https://arxiv.org/html/2608.07964v1) | 2026-08-11T08:00:00+08:00 | 以跨层可执行窗口缓解单层 expert imbalance；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [ZeroLock](https://arxiv.org/html/2608.07974v1) | 2026-08-11T08:00:00+08:00 | 用局部目标解除 backprop update locking 并支持并发 chunk 更新；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL`，[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) |
| [Quality-Diversity Stress Tests for PRMs](https://arxiv.org/html/2608.08008v1) | 2026-08-11T08:00:00+08:00 | 区分 search coverage 与 exploit coverage，并限定 archive 能认证的 repair bound；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Archer](https://arxiv.org/html/2608.08086v1) | 2026-08-11T08:00:00+08:00 | 为可回滚 diffusion LM 划分 immutable prompt reuse 与 mutable response state；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [OasisKV](https://arxiv.org/html/2608.08097v1) | 2026-08-11T08:00:00+08:00 | 用 speculative lookahead 预取 decode 所需稀疏 KV；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-VLLM`，[Ch50](../../../../books/part-05-inference-system/50-vllm.md) |
| [LLMVisor](https://arxiv.org/html/2608.08382v1) | 2026-08-11T08:00:00+08:00 | 以 roofline phase 与 FLOPs/I/O 将 co-batch latency 分解为可加的 request shares；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-TRACE`，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [FlashBoot](https://arxiv.org/html/2608.08482v1) | 2026-08-11T08:00:00+08:00 | 用连续可导出 tensor arena 与 remote mapping 移除 rack-scale weight load 的碎片和 communicator setup；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Prompt-Invariant RLVR](https://arxiv.org/html/2608.08802v1) | 2026-08-11T08:00:00+08:00 | 分离格式与语义 reward，并约束等价 prompt 下策略一致性；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Decoupling Expert Dispatch and Aggregation](https://arxiv.org/html/2608.08853v1) | 2026-08-11T08:00:00+08:00 | 固定 dispatch 后重新学习 aggregation，揭示 routing 与 commitment 不是同一职责；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-MOE`，[Ch21](../../../../books/part-02-model/21-moe.md) |
| [DistillCache](https://arxiv.org/html/2608.08878v1) | 2026-08-11T08:00:00+08:00 | 以逐步 KL 近似未来 predictive influence 的 KV eviction；2 + 2 + 2 = 6，因直接影响缓存 correctness 做深入审阅 | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [SwiftQK](https://arxiv.org/html/2608.09160v1) | 2026-08-11T08:00:00+08:00 | TP 下只交换 QK-Norm 标量统计并与本地计算重叠；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`TRAIN-TENSOR-PARALLEL`，[Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md) |
| [KVGov](https://arxiv.org/html/2608.09225v1) | 2026-08-11T08:00:00+08:00 | 以 principal salt 让跨租户 prefix cache key 不可共享；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [World Tokens](https://arxiv.org/html/2608.09730v1) | 2026-08-11T08:00:00+08:00 | 训练期用世界预测塑形 action representation，部署时移除视频分支；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [SPECTRA](https://arxiv.org/html/2608.07915v1) | 2026-08-11T08:00:00+08:00 | 用可逆变换去相关 KV，并按通道敏感度分配非均匀位宽；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ElastiCo](https://arxiv.org/html/2608.07971v1) | 2026-08-11T08:00:00+08:00 | 将训练资源 shape、干扰预测与 shadow-price admission 放进同一弹性控制环；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER`，[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [BASIS](https://arxiv.org/html/2608.08027v1) | 2026-08-11T08:00:00+08:00 | 分离越权行为存在性与实际 breach 证据，降低单一安全探针造成的过度拒绝；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [The Replay Gap](https://arxiv.org/html/2608.08239v1) | 2026-08-11T08:00:00+08:00 | 证明静态 replay 会改变后续环境状态，无法替代分支式在线 agent evaluation；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Stateful CARS](https://arxiv.org/html/2608.08282v1) | 2026-08-11T08:00:00+08:00 | 以冻结的可判定状态约束精确条件化采样，并暴露 product-state 指数增长；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-SAMPLING`，[Ch20](../../../../books/part-02-model/20-sampling.md) |
| [OpRAG](https://arxiv.org/html/2608.08340v1) | 2026-08-11T08:00:00+08:00 | 将检索、生成和资源阶段统一为可观测的 typed runtime 调度；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Are Agent Skills Really Reusable?](https://arxiv.org/html/2608.08453v1) | 2026-08-11T08:00:00+08:00 | 用大规模 skill corpus 揭示可复用性依赖 schema、依赖声明与失败路由元数据；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM`，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [MCP Matters](https://arxiv.org/html/2608.08467v1) | 2026-08-11T08:00:00+08:00 | 证明 tool availability 本身会改变模型遵循 instruction-embedded data 的路径；3 + 3 + 2 = 8 | 深入完成 | 整合：`AGENT-MCP`，[Ch83](../../../../books/part-07-agent/83-mcp.md) |
| [RippleKV](https://arxiv.org/html/2608.08684v1) | 2026-08-11T08:00:00+08:00 | 用逐层 KV 扰动到输出 KL 的响应估计压缩敏感度；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [WebGPU Dispatch Bottlenecks](https://arxiv.org/html/2608.08730v1) | 2026-08-11T08:00:00+08:00 | 用顺序 dispatch 对照分离 launch overhead 与同步等待；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [KVDiagnosis](https://arxiv.org/html/2608.09412v1) | 2026-08-11T08:00:00+08:00 | 以逐设置 FullCache 对照和错误迁移矩阵诊断 KV 压缩的失效方式；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |

| [Introducing Muse Glimmer: An Open Agentic Model That Runs on Your Device](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model) | 2026-08-10 | 24/32 GB 设备要共同预算低比特权重、KV、视觉 encoder 与可选草稿模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已发布配置的端侧资源/兼容工作点 |
| [Expanding Daybreak as the Cyber Defense Window Narrows](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/) | 2026-08-10 | 把获准团队、两档可用能力、授权工作范围和运行监督作为分开的发布条件；2 + 2 + 2 = 6，因安全约束变化深入 | 深入完成 | 仅报告：历史发布与访问策略，不作普遍安全结论 |
| [Lost in Interpolation](https://arxiv.org/html/2608.06529v1) | 2026-08-10 | 软 mask 在该 MDLM 的近球面 embedding 中改用测地聚合而非线性平均；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单一小规模 checkpoint 上的几何条件 |
| [TaskSense](https://arxiv.org/html/2608.06544v1) | 2026-08-10 | 将去干扰的观察选择放到世界模型编码前，以逆动力学塑形但不等同任务价值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限控制套件中观察分配 |
| [Retrofitting Linear Attention into Diffusion Language Models](https://arxiv.org/html/2608.06628v1) | 2026-08-10 | 提交历史压成递归状态，未提交的 active block 保留精确双向注意力；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 固定大小递归状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#block-cache-可以从历史条目演进为固定大小的递归状态) |
| [Dueling World Models](https://arxiv.org/html/2608.06706v1) | 2026-08-10 | 同状态的动作预测减去候选均值，代数消去加性共模而不消动作相关干扰；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [The Optimizer Is the Agent: Reasoning-Driven Search across Prompts, Programs, and ML Workflows](https://arxiv.org/html/2608.06714v1) | 2026-08-10 | 在静态搜索规则大体相同的对照中，区分由脚手架逐轮送入实验状态与让 Agent 自行读工具或文件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Physical State Grounding for JEPA World Models](https://arxiv.org/html/2608.06799v1) | 2026-08-10 | 在 forward JEPA 之外训练单态本体与多步状态差读口，分开静态可辨识和动作后果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [FutureBridge](https://arxiv.org/html/2608.06819v1) | 2026-08-10 | 大模型下一 token 偏好不等小模型可续推；用同一个已验证未来训练接收侧候选评分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测数学任务中的局部协作选词 |
| [Long-Horizon Agent Trajectory Attribution](https://arxiv.org/html/2608.06909v1) | 2026-08-10 | 按被归因成分距目标动作的距离分层，分开主归因和轨迹归因链；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-TRACE`，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [Does Splitting a Triage Decision Across Agents Hide Bias or Help Catch It?](https://arxiv.org/html/2608.06949v1) | 2026-08-10 | 将审计容量引起的覆盖下降与已审样本判断质量分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一合成任务的监督容量反例 |
| [Cross-View Action Consistency](https://arxiv.org/html/2608.06965v1) | 2026-08-10 | 监督相同物理状态下的跨视角 action-flow velocity，而不是强迫全部图像特征一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有同步/同态多视角的 VLA 分支 |
| [Does More Retrieved Evidence Help Visual Retrieval-Augmented Generation with Diffusion Language Models?](https://arxiv.org/html/2608.07006v1) | 2026-08-10 | 将候选可得性与实际证据准入分开，并用 DLM 首步块置信辨认视觉来源冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉 DLM 的有限检索反例 |
| [ReQuant](https://arxiv.org/html/2608.07019v1) | 2026-08-10 | 固定可部署量化网格，只重分配整数码，在格式不变时继续降低经验重构误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可部署产物的局部校准细化 |
| [Transformers Struggle to Use Their Emergent World Models](https://arxiv.org/html/2608.07077v1) | 2026-08-10 | 提示结束时有近乎完整可解码表征，不等延长生成仍能使用同一状态；3 + 1 + 2 = 6 | 标准完成 | 仅报告：Hanoi 机制归因反例 |
| [RoRA](https://arxiv.org/html/2608.07088v1) | 2026-08-10 | 固定视觉 token 预算区分保护语义核心、补外部覆盖与恢复高分辨率细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定视觉问答和 prefill 工作点 |
| [MemWM](https://arxiv.org/html/2608.07107v1) | 2026-08-10 | 将想象支路检索世界规则与 policy 侧取技能分开，并分别测结构化状态保真和最终任务；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [DiDPO](https://arxiv.org/html/2608.07147v1) | 2026-08-10 | 用可比较的跨轨迹 sub-diff 分配 RLVR 局部信用，再投回动作 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有执行测试的多步代码环境 |
| [AutoPrune](https://arxiv.org/html/2608.07193v1) | 2026-08-10 | 将剪枝搜索约束为强基线策略上的结构化预算/选择状态残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉剪枝的受限搜索表示 |
| [EMAS](https://arxiv.org/html/2608.07196v1) | 2026-08-10 | 把跨样本复发、配对验收与部署后证据重放分开，约束 Agent 拓扑修订持久化；3 + 2 + 2 = 7 | 深入完成 | 仅报告：现有配对提交已覆盖，有限动态证据暂不改变 Books |
| [Finite-Sample Metric Non-Collapse](https://arxiv.org/html/2608.07265v1) | 2026-08-10 | 分开潜态几何不折叠与动力学一致性；均方转移误差不能代替规划的最坏状态控制；2 + 1 + 3 = 6 | 标准完成 | 仅报告：强覆盖和正则条件下的有限样本理论 |
| [From Optimal Actions to World Models](https://arxiv.org/html/2608.07301v1) | 2026-08-10 | 即使知道所有 state-action reward 的最优动作，也只识别一族转移核；下一状态奖励改变可识别性；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有限已知 MDP 的理论边界 |
| [Same Attention, Different Truths](https://arxiv.org/html/2608.07302v1) | 2026-08-10 | 视觉 token 受关注不等其承载正确对象语义；用冻结读口把两类证据失配分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 LVLM 对象幻觉诊断 |
| [Zero Gap Is Not Restoration](https://arxiv.org/html/2608.07341v1) | 2026-08-10 | 按同题 solve probability 先取绝对误差、再分非空难度桶，揭示同均分不能证明校正；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测) |
| [Depth-Wise Probing and Pruning of the Planning Token](https://arxiv.org/html/2608.07361v1) | 2026-08-10 | 把早层语义可读与冻结 planner 所需的兼容格式分开，并独立核剪层；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [TRIAL](https://arxiv.org/html/2608.07371v1) | 2026-08-10 | 在轨迹内对齐每次行动后见到的结果，保持平均监督倍率后重分配密集信用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [UniJEPA](https://arxiv.org/html/2608.07409v1) | 2026-08-10 | 共享 latent 中训练静态光度不变性和时间演进目标，分别检查塌缩与规划接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Beyond Post-Hoc Temperature Scaling](https://arxiv.org/html/2608.07419v1) | 2026-08-10 | 将跨域校准作为对训练损失的选择，同时对照同域温度和任务正确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四模型的校准/能力有损边界 |
| [Beyond Myopic World Models](https://arxiv.org/html/2608.07420v1) | 2026-08-10 | 将长时域目标直接监督到候选端点；同 horizon 重训循环基线检验目标与架构归因；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [A Picture is Worth a Thousand Tokens](https://arxiv.org/html/2608.07427v1) | 2026-08-10 | 同一时序任务中比较图表/数值输入的实际 GPU 能源，不用 token 数直接代功耗；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定时间序列与设备的模态计量案例 |

## 4. 证据与知识整合

### [MasDrift](https://arxiv.org/html/2608.07556v1)

v1 §3～5 在 600 个 benign productivity tasks、九种 coordination condition 和 trace-level evaluator 中，把 completion、unauthorized action、over-disclosure 与 constraint loss 分开。Source defense 每次 call 回锚原始 user request，Chain defense 依赖逐跳衰减；结果支持 re-anchor 在所测配置中更稳，但任务、judge 与模型范围不构成形式保证。拟在 Ch82 的 delegation contract 中把 goal 与 authorization lineage 分离，pending side effect 必须重新绑定原始授权，handoff 不能自行产生权限。

### [RouteGuard](https://arxiv.org/html/2608.07583v1)

v1 的核心不是训练一个更高 AUC router，而是用 conditional-regret functional、finite-sample bracket 与 sampling unit 判断“路由增益是否可部署”；RouterBench 的结论会随 prompt-level 与 workload-cluster resampling 改变，OpenRCA 则拒绝认证冗余 advisors。拟在 Ch66 的 routing evaluation 中加入可拒绝的 gain certificate，并把 workload cluster 作为统计单位，避免用候选互补性或 gate AUC 替代真实增益。

### [Evidence-Locked Judge Selection](https://arxiv.org/html/2608.07813v1)

v1 在冻结 candidates、judge 与 budget 的条件下比较 majority、scalar judge 与 evidence-locked non-compensatory rule；同一 judge 可自信地降低 accuracy，而 admissibility gate 只在有 extractive certificate 时允许 override。实验规模有限且 HotpotQA 的部分检验边缘显著，不能宣称该规则普遍最优。拟在 Ch66 将 LLM judge 从 release authority 降为 proposal，证据 gate 拥有 override/repair 的提交权并记录 blast radius。

### [CommitKV](https://arxiv.org/html/2608.07855v1)

v1 方法以 tool-call commit 为边界，对同一 page 做前后删除干预，再联合测试候选 page；这比瞬时 attention eviction 更接近 agent event lifecycle，但只证明已观察任务中的 future irrelevance。拟在 Ch45 的 semantic retention 之后加入 commit-aware retirement，并明确 keys、values、position 必须同索引更新。

### [TelemetrySuffBench](https://arxiv.org/html/2608.07899v1)

v1 以 canonical multi-component traces、七类 telemetry mask 和 exact-equal ambiguous pairs 独立测 detection、origin localization 与 abstention；metadata/OTel/OpenInference views 保留 detection，却几乎失去 origin 定位，decision content 与 provenance 是主要缺失。该 benchmark 仍是同一 generator family 的受控证据，不能直接代表生产故障分布。Ch69 已明确“看到失败”不等于“定位 owner”，并要求 decision-to-provenance link 与证据不足时 abstain，已有覆盖。

### [Reproducible MoE Expert Caching](https://arxiv.org/html/2608.07911v1)

正文把 fused-event replay、模板污染和 per-layer capacity regime 分开做 intervention，显示错误 replay 可反转 LRU 类策略排名，offline optimum 也不能代表可实现收益。拟在 Ch54 的 expert tiering evaluation contract 中加入 event atomicity、uncontaminated workload 和 capacity-normalized regime 三个前提。

### [Persistent Semantic Entities](https://arxiv.org/html/2608.07952v1)

v1 §3 把 name-to-handler binding、event subscription 与 serialized propagation 形式化成隐式状态，并在受控 Rust/Python runtime 上做 mechanism ablation。论文也明确主要 detection 依赖 context-isolated LLM judge、完整人工验证推迟、部分早期显著性主张已撤回，生产 framework case 多为机制重建而非真实 incident。它提供值得保留的 threat hypothesis，但不足以把“所有 tool-agent 都存在 PSE”写成长期结论，故仅报告并保留后续独立复现实验需求。

### [EasyBalance](https://arxiv.org/html/2608.07964v1)

方法不迁移 expert，而是让不同层的 expert workload 在满足依赖的时间窗内交错执行；收益来自跨层负载互补，代价是 deferred work、调度状态和依赖正确性。拟在 Ch56 的 MoE scheduling 分支中补入 cross-layer ready-set，不写成无开销通用加速。

### [ZeroLock](https://arxiv.org/html/2608.07974v1)

论文用局部目标把 chunk update 与全局 backprop 解耦，并给出收敛界、early forwarding 与 failure recovery 原型；其证据只覆盖 edge fine-tuning 原型，不能替代大规模 BP。拟在 Ch38 将其作为 BP pipeline 的 alternative branch，保留 objective mismatch 与跨 chunk 表征漂移风险。

### [Quality-Diversity Stress Tests for PRMs](https://arxiv.org/html/2608.08008v1)

v1 用 MAP-Elites 保留每个 behavior cell 的最严重 correctness-flipping edit，并证明 covered-cell tail/average repair bound 与“覆盖比例即可约束最坏未覆盖 cell”不是同一件事；real-PRM 实验还显示 aggregation rule 会改变 exploit surface。拟在 Ch66 的 adversarial evaluation 中区分 search coverage、exploit coverage、metric-cover radius 与 archive fitting error，禁止把高覆盖率直接写成全域安全证明。

### [Archer](https://arxiv.org/html/2608.08086v1)

v1 把 diffusion LM 的 response 视为持续可改写状态，只复用 token identity 固定的 prompt K/V，并以 state neighborhood 和 decoder margin 限定 approximation；这不同于 AR 中“全部历史不可变”的普通缓存。作者 suite 的速度与质量只支持受测 DLM。拟在 Ch24 的 rollback semantics 后加入 reversible-state cache boundary，并 handoff Ch45：prompt reuse 是受状态距离约束的近似，mutable response 必须刷新，越界回退 full refresh。

### [OasisKV](https://arxiv.org/html/2608.08097v1)

lookahead token 只作为下一步 sparse-KV 重要性 proposal，后台 attention pipeline 负责 prefetch，miss 与预测误差仍付出质量/带宽代价。Ch50 已承载 speculative lookahead、host/remote KV tier 与受限 benchmark 边界，判定已有覆盖。

### [Prompt-Invariant RLVR](https://arxiv.org/html/2608.08802v1)

正文理论分析 reward entanglement 与 prompt dependency，方法用三值 reward 和等义 prompt adversary 约束策略；作者 stress test 不证明任意语义保持变换。Ch33 已明确 reward schema 与 paraphrase robustness 必须分别验收，已有覆盖。

### [Decoupling Expert Dispatch and Aggregation](https://arxiv.org/html/2608.08853v1)

在 expert IDs、计算量和 selected mass 固定时，aggregation head 仍产生可测增益，支持 router 的“选择谁”和“相信多少”应拆开；结果主要来自 OLMoE 与一次 DeepSeek replication。拟在 Ch21 路由主线中增加 dispatch/commitment ownership，不把小 head 的收益外推到所有 MoE。

### [DistillCache](https://arxiv.org/html/2608.08878v1)

论文将 eviction 视为 sequential decision，以 full-cache next-step distribution 的 KL 作为 reward；它依赖训练模型、内部信号和受测 LongBench 条件。Ch45 已有 learned eviction、质量 reference 与压缩 budget 的完整边界，因此不重复写入。

### [SwiftQK](https://arxiv.org/html/2608.09160v1)

方法利用 RMSNorm 只依赖全局平方和的结构，把 full-vector all-gather 换成 scalar statistic reduction，并在 persistent kernel 内重叠余下计算；适用性依赖 norm 定义与 topology。Ch37 已承载该通信代数与 deadlock-safe overlap，已有覆盖。

### [KVGov](https://arxiv.org/html/2608.09225v1)

论文的硬保证来自 principal-scoped HMAC salt 使 keyspace 分离；后续审计调度为仿真，不应与隔离保证混写。Ch72 已区分 cache identity、tenant principal 与 residual efficiency，已有覆盖。

### [World Tokens](https://arxiv.org/html/2608.09730v1)

World Adapter 是 action expert 的唯一视觉语义通路，future-video objective 因此塑形部署时仍保留的 world tokens；部署移除 denoiser，换取 VLA latency，但也失去在线 rollout 可视接口。Ch25 已承载 training-time world model 与 deployment-time policy 的分工，已有覆盖。

### [LLMVisor](https://arxiv.org/html/2608.08382v1)

v1 用 compute-bound / memory-bound 的 piecewise roofline 形式，将同一 dynamic batch 的总 latency 分解成可加 per-request share，并在 Llama/Qwen、A100/H100、不同 TP 与 workload mix 下校准。它证明受测引擎上的 attribution accuracy，不证明跨 kernel、量化、PD 或 scheduler policy 可直接迁移。拟在 Ch69 的 trace accounting 中增加“batch-level observability → request-level causal cost share”分支，并把 model/hardware/execution-plan revision 绑定 attribution model。

### [FlashBoot](https://arxiv.org/html/2608.08482v1)

v1 将启动瓶颈分成 per-tensor fragmentation、NCCL communicator setup 与串行 clone，再以 FabricArena 的连续可导出 tensor layout、CPU bulk load 和 remote GPU mapping 消除相应路径。NVL72 与作者模型的 headline 数字不外推，代码在 v1 仅承诺后续公开。拟在 Ch54 的 model residency 路线补入 load-ready state：artifact layout、exportable address space、remote mapping lifetime 与 clone completion 必须共同提交；不支持该 fabric 时仍回退普通 loader/NCCL。

### [SPECTRA](https://arxiv.org/html/2608.07915v1)

v1 先用可逆线性变换降低 KV 通道相关性，再依据校准集上的通道敏感度分配非均匀位宽；其收益来自表示变换与位宽预算共同作用，不能归因于通用“低比特 KV”。实验覆盖作者选择的模型、长上下文任务和校准分布，未证明 workload drift 下的稳定性。拟在 Ch45 的量化路线补入 transform identity、bit allocation 与 calibration revision 的联合版本化，分布失配时回退均匀量化或完整 KV。

### [ElastiCo](https://arxiv.org/html/2608.07971v1)

v1 将 Resource Shape Transformation、干扰预测与 shadow price 放入同一弹性 admission loop，并在 A100 集群的 64 个物理 workload 与 512 个模拟 workload 上评估。模型依赖 12 类训练 workload，不能外推到异构设备或未见作业。Ch63 已把资源 shape、干扰模型、价格信号和弹性重配置的提交边界串成完整控制环，判定已有覆盖。

### [BASIS](https://arxiv.org/html/2608.08027v1)

v1 先用 behavior-existence probe 判断危险能力是否出现，再由 breach-specific probe 判断策略边界是否真正被跨越；级联 gate 在所测开放模型和任务上减少单一探针造成的过度拒绝。attention probe 只是相关信号而非 reference monitor，也没有生产 TCB 证明。拟在 Ch72 把 capability signal 降为 proposal，只有 effect trace 与 policy-specific breach receipt 才能拥有阻断或放行权。

### [The Replay Gap](https://arxiv.org/html/2608.08239v1)

论文比较静态 replay 与从同一检查点分支出的 live trajectory：agent 的动作会改变后续页面、工具和外部状态，因此离线重放即使输入相同，也可能评估另一条世界线。结果只覆盖一个 scaffold、一个 benchmark 和有限模型，不能量化所有生产差距。拟在 Ch66 将 agent regression 分成 deterministic artifact replay 与 checkpointed live branch；前者负责可复现诊断，后者才验证状态依赖的最终效果。

### [Stateful CARS](https://arxiv.org/html/2608.08282v1)

v1 把状态化约束编译为冻结、可判定的 validator state，并用 Doob transform 对基础模型做精确条件化；形式结果给出 soundness，却也明确多个约束状态的 product construction 可能指数增长。matched comparison 没有证明普遍速度收益。拟在 Ch20 将其作为 rejection/repair 之外的 exact branch：适合有限状态且硬约束值得支付状态成本的场景，状态空间过大时仍需近似约束、拒绝采样或生成后验证。

### [OpRAG](https://arxiv.org/html/2608.08340v1)

v1 把 embedding、index lookup、rerank、prompt assembly 和 decode 表述为带 typed resource 的多阶段 runtime，并用队列与 stage telemetry 驱动调度；实验只有单 replica/GPU、FAISS 和未分布式的配置，不能证明跨 TP/PP 的收益。Ch56 已有 resource-typed request state、阶段 readiness 与端到端 SLO owner，长期机制已有覆盖。Books 留痕原误写成 2026-08-09，本轮已将 trace owner 修正为本日报 2026-08-11。

### [Are Agent Skills Really Reusable?](https://arxiv.org/html/2608.08453v1)

论文对约 13.8 万个公开 skills 做 schema、依赖和执行压力测试，并归纳接口漂移、隐藏依赖、权限和错误恢复缺失等 defect family。公开 GitHub 选择与确定性 stress test 不能代表企业私有 skill 分布。Ch84 已要求 skill artifact 声明输入输出、依赖、权限、版本和 failure routing，并以可执行验收代替目录数量，判定已有覆盖。

### [MCP Matters](https://arxiv.org/html/2608.08467v1)

v1 在 24 个 LLM、约 5.4 万次 trial 中观察：仅增加一个可调用工具，就可能让模型忽略 instruction 内嵌数据而优先发起 tool call；生产法律服务案例仍只覆盖一个 server，主要指标是首次调用和 resource utilization，不等于最终任务正确性。拟在 Ch83 将“工具存在”写成 host placement 对模型控制流的干预，要求 no-tool matched control、最终 effect receipt 与显式 authority boundary。

### [RippleKV](https://arxiv.org/html/2608.08684v1)

v1 对不同层的 KV 做受控扰动，以输出分布 KL 估计压缩敏感度，再据此分配预算。该 proxy 依赖模型、校准 prompt 和扰动强度，实验仅覆盖 LongBench，不能成为跨 workload 的固定层级真值。拟在 Ch45 的 layer-aware compression 中加入 sensitivity profile 的版本身份、校准漂移检查和 FullKV 对照。

### [WebGPU Dispatch Bottlenecks](https://arxiv.org/html/2608.08730v1)

v1 用顺序 dispatch、显式同步和不同 kernel 数量的对照，把浏览器/WebGPU 的 command submission 成本与设备执行等待分离；batch 1 下大量小 kernel 的固定开销成为瓶颈。证据不覆盖 CUDA server runtime。Ch49 已把 launch、同步和 graph capture 的固定成本放进 execution-plan owner，并保留 workload 与后端边界，判定已有覆盖。

### [KVDiagnosis](https://arxiv.org/html/2608.09412v1)

v1 为每个压缩方法与设置建立匹配的 FullCache 对照，再以 correct-to-wrong 迁移、任务适用性和 attention/intervention 诊断区分“平均分下降”背后的不同 failure。证据来自 Qwen3-8B、三次已记录 revision、greedy decoding，attention 因果分析也只在该模型完成。拟在 Ch66 把 KV 方法验收改为 per-setting matched baseline、错误迁移矩阵与适用范围声明，禁止用跨设置均值掩盖 correctness flip。

以下为补充窗口的新增证据。旧证据保留在上方，不回溯改动日期或评分。

### [Introducing Muse Glimmer: An Open Agentic Model That Runs on Your Device](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model)

以 [Meta 原公告](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model) 和 [Hugging Face 同日合作公告](https://huggingface.co/blog/muse-glimmer) 确认产品发布；[发布模型卡](https://huggingface.co/meta-models/Muse-Glimmer-30B) 的 Optimized for Local Deployments 分列全精度、K-Quant 双档与可选低比特 DFlash。卡中 K-Quant-17GB 的同目标模型、batch 1、greedy 测试在 RTX 5090（llama.cpp）报告 74.9 对 233.4 tok/s，在 M4/M5 Max（ExecuTorch）的收益较小；混合 prompt 的长度分布、完整 Agent 端到端、SLO 未披露，不能用它保证 24 GB 下名义最大上下文与视觉/工具全负载共存。15 项 benchmark 均值的量化降幅也不保证尾部能力。机制为既有技术的同一发布工作点；10 月论文 [2610.24628](https://arxiv.org/abs/2610.24628) 是不同事件，不给 8 月发布倒填训练细节。

### [Expanding Daybreak as the Cyber Defense Window Narrows](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/)

以两份同期官方公告的 Access and safeguards 与 [More access, with the safeguards to match](https://openai.com/index/putting-frontier-cyber-models-in-more-trusted-hands/#more-access-with-the-safeguards-to-match) 为限：模型/能力分档的资格属于获批主体，合作伙伴可交付安全服务但不能把底层模型资格直接转给客户。身份核验、限定工作范围、日志/监控和人工监督各独立；厂商把后来措施列为计划，未给出实际覆盖率、独立防护成功率或保证。两公告作为同一家族同日更新，不审核、保存或转述攻击示例和复现步骤。

### [Lost in Interpolation](https://arxiv.org/html/2608.06529v1)

§4–6、§7.4/§9：先对 top-k 方向做 Fréchet 聚合，再用 SLERP 混入 mask 并恢复其范数。相同 OpenWebText 预训的 169M MDLM、续训 7,000 步、共享 confidence/time band；短步预算的三个种子支持相对 LERP 的 MAUVE/生成困惑度优势，512 步只有单 seed。不是证明所有 embedding 都近球面、端到端推理更快或人评更好。

### [TaskSense](https://arxiv.org/html/2608.06544v1)

Method、Experiments / Ablation、Limitations：前态条件的随机空间注意力先选择编码内容，逆动力学管可控信息，只重建所选区域；去掉逆目标或随机性在两受测干扰控制任务上明显变差，改为重建整屏亦有较小退化。五种子模拟不是实机；任务需要的外生变量不一定能预测本体动作，不能依此删掉所有环境信息。

### [Retrofitting Linear Attention into Diffusion Language Models](https://arxiv.org/html/2608.06628v1)

§3.1–3.3/§4：活跃 block 的 exact softmax 与已提交前缀的 learned positive kernel 共享归一化，前缀统计只随提交累积。作者仅转换 LLaDA 2.1-16B 的 6/20 层；长序列批量吞吐改善，但 HumanEval、CMATH 点值下降，MBPP+ 升高，不能声称 lossless。固定的是转换层的历史统计，不是整个模型零增长、零适配或无限长度全局回读。Ch24 已按未提交/已提交、显式与递归历史分开。

### [Dueling World Models](https://arxiv.org/html/2608.06706v1)

§3.2–3.4、§4.2/4.4、§5.1、附录 D/H：对同一状态的动作向量输出做中心化，不再把自然演化与动作差异全压给一个读数；用同一采样集合估计时，真正相同的加性项仍抵消。FourRooms 独立干扰下读出和 MPC 改善，动作相关干扰下两者同退；预注册 DMC 控制未复现收益，冻结 RePo/TIA 仅有有限探针和方向证据。已落到 Ch25 action/no-op 后，保留未中心化预测、候选采样成本与闭环验收，未核实现或复现。

### [The Optimizer Is the Agent: Reasoning-Driven Search across Prompts, Programs, and ML Workflows](https://arxiv.org/html/2608.06714v1)

v1 §2.2、§3.3/Table 6 和 Appendix F：两组用同一 Claude Sonnet 4.6、同一训练脚本、数据、评价器、硬件、单次训练上限和总墙钟预算，外层搜索规则语义基本一致；对照方由 Agent 决定是否读状态，ReASearch 的脚手架每轮把最佳结果、近期实验、持久经验和停滞信号写进上下文。部分任务的终值拉开，但同条件 NanoGPT 验证 BPB 未分出差异；对照改变的是整套脚手架，不能把收益单归于某个重发字段，也不支持通用自动优化或净成本保证。Ch81 已有分阶段分配搜索预算、薄控制层与版本化持久实验事实两段，本窗保留这组对照，不再改书。

### [Physical State Grounding for JEPA World Models](https://arxiv.org/html/2608.06799v1)

§3.2–3.4/§4.4–4.6、Table 5：单 latent 的关节状态和跨 horizon latent pair 的关节变化分头监督，推理不留辅助头。共同冻结 encoder 下，移除 transition grounding 的规划损失最大，移除 state grounding 的线性读出降幅最大；实际机械臂证据只有三项任务。不能从读出性能得出完整动力学，GC-IDM 主对照不直接消费预测器。Ch25 已独立保留 target 可辨识性、训练辅助信号与部署闭环。

### [FutureBridge](https://arxiv.org/html/2608.06819v1)

§4.2–4.4/§5.2–5.3：固定共享经过答案校验的未来，再按冻结小模型对候选的继续兼容性蒸馏 reranker；推理不追加这个未来。在作者的匹配大模型调用预算的 token-only 对照中，接收侧候选评分有局部准确率收益，但也有额外排序开销；对 greedy 小模型的总体差额并非等成本。只看所测数学模型与教师导出路径，不能将 privileged future 推广到非可验证开放任务，也不能据此推断部署净时延。

### [Long-Horizon Agent Trajectory Attribution](https://arxiv.org/html/2608.06909v1)

只核防御性评价的 §3.1–3.3/§6–7.2/§9：按同一 component schema 在 3 类现有轨迹集合标注 primary component；对增量上下文与 leave-one-out 两种基线，局部任务的候选集往往近乎只有系统与用户指令，不能用这一高分解释远程多成分归因。Hit@1/MRR 对照的是标注，不是运行时因果证明。Ch69 已区分定位与发现、保存 provenance、必要时拒绝定位；不审或复述攻击实施。

### [Does Splitting a Triage Decision Across Agents Hide Bias or Help Catch It?](https://arxiv.org/html/2608.06949v1)

§3/§4.1–4.3/§6：192 个合成回合、2,304 个归组 case pair、单 GPT-4o-mini 的代理拆分未显著改变偏差率。过载时覆盖从 100.0% 掉至 65.6%，已审的判断率差未达显著；同容量重排序恢复部分覆盖，不证明漏偏差率本身改善。原题场景只作审计队列负对照，不采用医疗分配、具体优先级或现实效应主张。

### [Cross-View Action Consistency](https://arxiv.org/html/2608.06965v1)

用 v1 §3/§4.2–4.4/§5：在同一流坐标比较同步视角预测的 velocity，手腕流对所有配置遮蔽，同批配对数据的 flow-matching-only 是实质对照；打乱状态配对后效果崩落。单外相机看不到关键信息仍无法恢复；三桌面任务与固定相机不支持任意移动视角。v2 属窗外，不合并其数字。

### [Does More Retrieved Evidence Help Visual Retrieval-Augmented Generation with Diffusion Language Models?](https://arxiv.org/html/2608.07006v1)

§3.3–3.4/§4.1–4.3/§5：同权重条件下冲突页使并行块提议产生混合答案，空白/重复正页控制不呈现同量级效应；推理在候选上做相对于 blank 的块置信评估，再把少量选中证据交给生成。3 个 DLM×5 个视觉 QA 集、统一放宽匹配下，候选页召回升高不等准确率升高，最强固定 top-k 以上平均 +2.62 个百分点。多候选临时前向有代价，不能外推 AR、整任务低延迟或任意冲突；未核代码。

### [ReQuant](https://arxiv.org/html/2608.07019v1)

§3.2–3.3/§4.2–4.4/§5：缓存统计计算邻域内 code 改写导致的重构差，接受严格下降的候选，最多保证用尽邻域的局部解；下游准确率不是同一目标。Llama/Qwen 多位宽配置有改善；4 次 sweep 的受测 Llama-3 8B W4A16 约 82–94 分钟离线开销，收益多发生在早期，不能外推跨分布或线上加速。

### [Transformers Struggle to Use Their Emergent World Models](https://arxiv.org/html/2608.07077v1)

§4.1–4.3/§5–6：小 Transformer 的棋面状态可线性读出并有受控干预证据；大模型在 flat-to-flat 的提示端可读，承诺位置开始变弱，恢复提示端表征只在部分 Qwen 失败样本有救回、干预不稳定迁移到蒸馏模型。以三环人口的读出口和两模型为限，不能从棋题推广出‘大模型普遍具备或缺乏世界模型’或线上因果算法。

### [RoRA](https://arxiv.org/html/2608.07088v1)

Methods、Experiments / Ablation 与 Efficiency：保留锚点核心比额外补取外部区域贡献更大；同 K 条件下互补区和细节在定位、OCR 上收益不同。H800 实验为 LLaVA-1.5-7B 单请求、最多 1 个生成 token、POPE；对比含所报告 selector 开销，不是一般 decode/吞吐 SLO。保护区是提示相关代理，不证明已覆盖对象或小文本。

### [MemWM](https://arxiv.org/html/2608.07107v1)

v1 §3.2/§4/§5.1–5.3：固定 policy，世界模型从检索获得规则/最近状态/易错字段，policy 可另收技能；拿掉推理记忆而保留已训练权重会降低 SSF。三种文本环境的专设 extractor 与任务判定不是物理 ground truth，all-drop 不等 SFT baseline，因两者训练不同。Ch25 已把 imagined state、结构化变化及可信环境回执分开，不把记忆代理作事实权威；不并入后续版本。

### [DiDPO](https://arxiv.org/html/2608.07147v1)

§4.1–4.4/§5.1–5.3：同类 sub-diff 形成 anchor group，在 episode 目标之外给予 token 局部权重；移除全局 advantage 远比仅丢局部项更坏，权重过大也会学出局部相似但组合失败的编辑。作者在两小模型、限定编辑动作和确定性测试上比较，配对近似不是补丁因果；额外相似度、测试和训练成本不可从单次时延差省略。

### [AutoPrune](https://arxiv.org/html/2608.07193v1)

v1 Method 的 TPDSL 与 Experiments：底模冻结，在 LLaVA-1.5-7B 的 MME/32 token 主工作点上作 10×5 候选预算，policy 只重组有限原子；较少 tokens 与较低 prefill 成本来自不同测量条件，RTX 3090 的 §表格不替高并发全流程。迁移到未参与搜索的 backbone 有报告，但手选基线/原子与候选搜索成本不可忽略，不证明通用自动优化。

### [EMAS](https://arxiv.org/html/2608.07196v1)

§3.5–3.6/§4.3/§5：复发门决定何时构造小修订，固定验证集的匹配旧版本比较接纳新版本；提交后重跑其它活跃证据，不用旧拓扑结果直接再提案。移除校验的受测 Game24 变更更破坏正确率，但固定 Validation 反复优化仍选择过拟合，按实际前驱配对的 93 个修订中 39 个在 Test 上退化，主峰值是回看 Test。Ch82 已有原子配对提交；复发键连因不充分，保此有限动态分支在报告、不增加长期书稿保证。

### [Finite-Sample Metric Non-Collapse](https://arxiv.org/html/2608.07265v1)

v1 §5–7.4/§9.1–9.3/§10：局部方向和远点分离的 metric hinge，联合状态覆盖、容量和一致的光滑上界，将误差从经验平均转成可用于受限确定性规划的逐点界。低均方却有尖峰的反例说明 planner 可追逐误差峰；full-rank covariance 也不阻止折叠。该结果不适用于任意部分可观测或随机部署，且训练需真正有度量/切向信息。当前官方页 v2 是后续修订，不能回填其增强推导。

### [From Optimal Actions to World Models](https://arxiv.org/html/2608.07301v1)

§3/§4/§6：固定已知有限状态、动作集合和折扣率，对所有 \(r(s,a)\) 都观测最优动作仍有保持政策最优集合的非平凡核变换；精确全类的 \(r(s,a,s')\) 可恢复有多动作的行，单动作行仍有边界。与观测估计的 Q、有限示教及未知奖励不是一回事；没有实际机器人或大模型评价。

### [Same Attention, Different Truths](https://arxiv.org/html/2608.07302v1)

§3.2–3.4/§4/§5：LLaVA-1.5-7B 和 COCO 500 图中的 attention 大小不足以区分两类对象输出；原文以 logit-lens 检查高注意图像位置携带的语义、再分视觉证据不定和语境先验两类。受测 mask/decoding 的干预只是局部，读口依赖可访问中间态、层位和参考图片，不能把 logit-lens 当作真值或证明注意力对所有错误无关。

### [Zero Gap Is Not Restoration](https://arxiv.org/html/2608.07341v1)

§3.2–3.3/§5.1–5.2、Fig. 2 与 Tables 1–2：同题比较 clean/校正模型，避免残余记忆与过抑制相消；再以 clean solve probability 分非空桶，防止大量近零题主导。作者对三模型模拟污染，比较原题与改写题所致暴露，统一在原始评估题上每题采样 50 次估计概率；Tables 1–2 展示的两量尺排名反转具体限 Llama-2 / GSM8K。不是盲污染检测或真实训练血缘证明。已落 Ch66 配对污染段，仅采用评估设计，不采用具体解码校正。

### [Depth-Wise Probing and Pruning of the Planning Token](https://arxiv.org/html/2608.07361v1)

§5/§7/§9/§11：ORION 的首层已经有高读取意图准确率，但 frozen planner 更适配末层，适配读口只救回部分差距；按单层独立解码差排序删除会误伤后续有效层。只有 Bench2Drive open-loop 和一个 checkpoint，线性 probe 分折有位置相关与预标准化限制，不能授闭环安全。Ch26 已分层验 planning 表征、consumer 可用和控制。

### [TRIAL](https://arxiv.org/html/2608.07371v1)

§3.2–3.3/§4.2–4.3/§6：同一 response 比 ordinary / hindsight log-prob，按可用 token 加权归一化 turn multiplier，使平均为 1；Uniform 和 Permuted 冻结 dense hindsight 通路，只换分配形状，表明‘有密集信号’不足解释所有增益。受测 WebShop/ALFWorld 需可序列化的离散后果，后见信息仅训练可见。Ch33 已按 rollout provenance、action/turn/token 与守恒分责，不重复写此有限 multiplier。

### [UniJEPA](https://arxiv.org/html/2608.07409v1)

§3.2–3.5/§4.4/限域与附录 C：gaussian 随机投影分布正则在理论设定排除退化，不授有限采样绝对防塌；去光度目标主要损图像 probe，去时间目标会失去用于规划的动力学。本地扫描只核所测图像/视频训练及离线动作适配，不把 zero-shot 指数推广为任意物理控制。Ch25 已区分表示防塌、可预测几何与动作后训练接口，保留为近支证据。

### [Beyond Post-Hoc Temperature Scaling](https://arxiv.org/html/2608.07419v1)

§4/§5.2–5.5：以双层近似优化鼓励输出熵，不等直接最小化真实部署校准误差；在 MCQA/开放 QA 的部分域外设置较单温度有益，但 Llama-3.1 MCQA 同时损约 2.35 点准确率，匹配同域温度仍可优。ECE 随桶、答案格式和域变化，不能用 entropy 或均值做自动放行。

### [Beyond Myopic World Models](https://arxiv.org/html/2608.07420v1)

§2/§3.2–3.3/§5：压整段 action 序列后直接预测端点；把循环 ADM 同样改成 \(K_{max}=100\)，在受测 Humanoid 的对照缩小架构差距，不能把优势归为非递归结构本身。只是状态 MSE 和有限 Pong 观察，输入动作支持、horizon 取样与中间接触均未被端点代签。Ch25 已有用显式 horizon 监督并保留真实中间过程的替代分支。

### [A Picture is Worth a Thousand Tokens](https://arxiv.org/html/2608.07427v1)

§III–V/§VI.D：同类 anomaly 任务比较渲染图与文本输入，受测 VLM 的 tokenizer/视觉网格选择能让更高单 token 费用被较短序列抵销。A6000/A100 单 GPU 的 NVML 和作者的受控生成设置只支持五个信号与对应表；非整机/端到端计费，渲染和传输另计，图形表达与文本精度也不完全等同。

## 5. 缺口与下一步

- **终态保留项：** Hunyuan [From LR to ELR](https://hunyuan.tencent.com/research) 的公开身份可确认，但官方 API 的 `displayPublishTime`、`publishedAt`、`publicAt` 与 Research 列表日期不一致。它不支持正面证据、Books 写回或本窗无遗漏断言。**定点重开条件：** 取得带时区的首次公开记录、事件时网页存档或官方说明；恢复后只重开其真实 owner Daily，并审阅 ELR 对 `TRAIN-PRETRAINING` 的增量。

原窗口其余确定性工作已完成：19 个 Books 增量通过写后审计，OpRAG 的 Daily trace owner 已修正为 2026-08-11。ELR 只有日期冲突的外部身份线索，不支持正面证据、Books 写回或本窗遗漏断言；取得可核验首次公开记录时再定点重开真实 owner Daily。

- **补窗外部保留：** Hunyuan 的明确外部停止继续有效；没有可直接复用的 08-10 新增时段历史官方记录。不重新访问，不换接口/代理/浏览器或委派；只在取得无需重访的合规官方历史快照或可信时间说明时，对真实归属日定点证据核验。不计零命中，不支持 Books 或覆盖声明。
- **补窗外部保留：** [PACE](https://arxiv.org/abs/2608.07631v1)、[GWM-VLA](https://arxiv.org/abs/2608.07619v1)、[FlowErase-OPD](https://arxiv.org/abs/2608.07620v1)、[CMU-Drive](https://arxiv.org/abs/2608.07621v1) 的最早公告界为 08-10，精确 arXiv DOI 登记最晚界为 08-11；现有官方 Updated/Available 字段和第三方线索不足以指认实际公告日。需取得有条目身份的当时公开日公告、带时区的作者首次公开记录或可复查的同等官方联合界，届时只恢复有证据支持的真实归属日，对当前报告不作为候选、Books 或覆盖证明。
- **窗外查重线索（不阻塞补窗）：** [WorldTrace](https://arxiv.org/html/2608.07408v1) 的 slot-rank 寻址、canonical-key 与 landmark 主张已见 07-10 ICML F2S 作者材料，不把 arXiv 登记重列作首次公开；NVIDIA 论文卡还标 08-07。后续版本不与 8 月 v1 合用，未移动已验日报。
- **定点重开条件：** 本节各项所列的官方目录切片、带时区的首次公开记录或可核验的联合界到达后，才复核对应来源或真实归属日。终态保留项不用于正面证据、Books 或无遗漏断言；无可继续的当窗普通待办。

## 6. 复核

原窗口复核者：独立 fresh-context reviewer（2026-09-08）

原窗口结论：通过

独立复核重开 1,188 个官方公告身份中的高信号题摘范围，确认原稿存在 11 个 false negative，将候选分母由 20 修正为 31；抽查原 20 项未发现需要移出分母的 false positive。31 项均核对 exact-v1 HTML 与 withdrawn 页面状态，4 项新增材料可由现有具体命题承载，7 项形成新的长期机制，OpRAG 的 Books trace owner 日期已纠正。Hunyuan ELR 日期冲突继续隔离，不支持当窗候选或覆盖断言。19 项 Books 增量逐项完成 marker、canonical owner、相邻衔接、证据边界和 Review notes 位置检查。Coverage、Candidate、Evidence、Books 与独立复核 Gate 均已闭合。Cross-model skipped: 本轮为父任务分派的非交互独立复核。

复核者：`/root`（补窗独立复核，非作者）

结论：通过

补窗检查覆盖 14 个 Daily 来源义务和具名查重，不把部分档案访问写成完整召回。复算七个查询的 87 条返回、79 个去重身份，核对 30 条新增候选和作者证据、处置；重算全部 28 个 arXiv 正面候选的 v1 日期界，并从官方 RSS 和发布合作页核两项机构事件。对高信号边界重开 ReASearch 得到一项真实遗漏；复看 G-Power、CEDAR 和双机训练 PoC 的排除依据，未把通用测试装置、领域方法和现有部署当系统新机制。检查限于已记录主题和具名补检，不是全学科召回或全部附件重读。

两处实际 Books 写后通过：Ch25 保留动作相关干扰及 DMC 控制反证；Ch66 修后把量尺反转限于 Llama-2 / GSM8K 的配对表。FutureBridge 缺完整负载配置的数字已移除，保留方向。原窗口、31 条候选行及原证据块未改。V3、引用与限定差异检查通过；日期跨界及目录停止项不计为可用证据。[独立终审范围](../_sources/daily-20260811/SUPPLEMENT_20261121.md#独立终审)。
