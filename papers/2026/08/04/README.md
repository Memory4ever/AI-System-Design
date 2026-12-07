# Daily Research — 2026-08-04

**规范：** V3
**窗口：** 2026-08-03T09:00:00+08:00 ～ 2026-08-04T09:00:00+08:00
**窗口说明：** 按用户恢复的既有 279 份日报增量补查，仅补遗漏；保留原小时窗及其候选日期、评分、链接和有效证据。
**补充窗口：** 2026-08-03 ～ 2026-08-03
**冻结候选日期：** [补查前原报告](../_sources/daily-20260804/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:47:08+08:00

## 1. 结论

原小时窗恰逢 arXiv 8 月首个大批次：官方公告索引包含 1,275 个跨分类身份。该数字没有变成候选分母；经逐项题摘语义筛选与独立 false-negative 复核，候选分母由 9 项纠正为 20 项，新增项集中在 Agent memory、KV 证据、缓存安全、异构 Kernel、调度、Diffusion refinement 与 Evaluation。20 项 v1 HTML 均可访问、未见 withdrawal，已按分数完成深入审阅。

其中 AFlex、LiveMem 与受控 orchestration 比较的长期机制已经存在于 Books；其余 17 项形成正文整合。报告不把发现列表规模当作项目贡献规模。

补窗覆盖北京时间 8 月 3 日全天，独立验收确认 4 个新增家族：3 份机构技术披露、1 个运行时兼容性实测事件。GPT‑Live 的并行状态重建已融入 Ch42 并通过独立写后复核。另有 45 篇已读精确 v1 的 [编号月与推算公告日冲突](../_sources/daily-20260804/ARXIV_DATES_20261121.md)，其[拟议条目和证据](../_sources/daily-20260804/ARXIV_DATE_HOLD_20261121.md)单独保留，不计确认家族、不作本窗正面证据或 Books 依据。18 个已在 8 月 3 日原报告处理的同一事件仍按原历史归属保留，本次不重新给这些日期背书。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原 [Research](https://openai.com/research/) 保留；补查 [官方 RSS](https://openai.com/news/rss.xml) Jul31～Aug06 邻界。Aug03 北京时间有 GPT‑Live 工程正文和 Circles 应用案例；后者不准入 | 已检查 | 工程披露的实际增量与证据见补查记录；Aug04 安全卡纠错另归真实日期 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [有日期目录第 2 页](https://www.anthropic.com/listing/research/default/2)共 24 条，相关邻接 Jul28～Aug10，中间无 Aug03 研究列项；到窗前项即停，不扩扫旧列表 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 原记录相邻 Jul28/Aug05；补查 [Google Research Publications](https://research.google/pubs/) 的模型训练、多模态与推理节点和限定日期官网搜索，[MAGE](https://arxiv.org/abs/2604.09803v1) 核回更早公开 | 受阻 | Google Pubs 年级索引与站内搜索未恢复主线主题官方日级历史段，不能证明 Aug03 无新增；精确重开见 §5 |
| SRC-META-AI | [Research / Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) 原 WaiT 为既有 arXiv 家族，补查现版目录与 [Engineering Aug03（站点日期）](https://engineering.fb.com/2026/08/03/)，GEM 公开元数据为 `2026-08-03T18:00:17+00:00`，即北京时间 Aug04，已交真实归属日 | 受阻 | 现版 Publications 无可靠 Aug03 历史截面，不用 Engineering 单站替代；精确重开见 §5 |
| SRC-QWEN | 旧入口 [QwenLM](https://qwenlm.github.io/) 原结论不覆盖新站；补查 [官方内容目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 和 [杭州发布](https://www.alibabacloud.com/en/press-room/alibaba-unveils-qwen3-8-max)，核到 Aug03 10:00 +08 的 Qwen3.8-Max 技术发布 | 已检查 | Model Studio Aug02 日期级列项及后续权重为不同事件，不重复采用 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 原窗无新机制正文；补查 [官方 API Changelog](https://api-docs.deepseek.com/updates/) Jul31 V4-Flash 与 Aug13 V4-Pro 相邻项，未见 Aug03 深层机制更新 | 已检查 | 无 |
| SRC-MOONSHOT | [旧 Kimi Blog](https://platform.kimi.com/blog) 停在 2025，按 [新研究目录](https://www.kimi.ai/blog/) Jul16/Oct24 夹窗补查，GitHub 组织日期级新仓检索无当期列项 | 已检查 | 未以旧索引静默替代新目录 |
| SRC-TENCENT-HUNYUAN | 保留原 [Research](https://hunyuan.tencent.com/research) 的 Jul21/Aug11 邻接记录；补窗公开入口仅返回动态壳，未取得可用于补窗的日级历史列表。组织具名索引不等 Research 目录 | 受阻 | 既有平台停止限制不绕行；只用已获授权且能复查的既存原始记录恢复该历史截面 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 中文 All 首屏实际读到 Aug26/Aug14/Jun16，Aug03 在 Aug14/Jun16 之间；未翻更旧页 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 原记录下一相关 Aug05；补查 [Publications](https://seed.bytedance.com/en/public_papers) 第 1 页 20/278 截止 Aug06，尝试普通 `page=2` 仍回第 1 页 | 受阻 | 当前目录缺截至 Aug03 的前一段，不能用首页或旧未附原件说明代替实际停止位置；精确重开见 §5 |
| SRC-BAIDU-ERNIE | 旧 [Blog](https://ernie.baidu.com/blog/zh/) 已迁；现 [ERNIE Research](https://ernie.baidu.com/research) 有日期的 18 项中 Nov05/May09 夹窗，核 [官方仓 releases](https://github.com/PaddlePaddle/ERNIE/releases) 不扩查普通提交 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 8 篇 Paper 最晚 Jun29，当前 15 条 Blog 混有无日期项；官方站定日搜索和仓库窄检索未恢复可靠的 Aug03 发布证据 | 受阻 | Blog 不以首页观测替代日期，具名恢复见 §5 |
| SRC-MINIMAX | [Research / Blog](https://www.minimax.io/blog) 原窗按旧入口；补查 [官方 News 与 IR](https://ir.minimax.io/news-events/new-releases) Jul31、Aug03、Aug13 相邻段，核到 [H3 开放说明](https://www.minimax.io/news/minimax-h3-open-source) 的新技术披露；[旧 Agent Tech Blog](https://agent.minimax.io/docs/techblog) 重定向至新 Code 目录 | 受阻 | H3 技术披露成立，但旧 Agent Tech Blog 的 Aug03 历史目录未恢复；不将当前 Code 列表视作旧日页 |
| SRC-ARXIV | 原窗 Tuesday 08:00 北京时间 1,275 个宽身份与 20 项审阅维持。补窗以 [官方日程](https://info.arxiv.org/help/availability.html)、官方精确版 Atom 和 [DataCite](https://api.datacite.org/dois) 窗内登记导航查主题切片；45 个试算包络与 [官方编号月规则](../_sources/daily-20260804/ARXIV_DATES_20261121.md) 冲突 | 受阻 | 另十个较早提交无法约束到同日，不从同日登记倒定首公开。具名保留和停止分层见 §5 与补查记录 |
| SRC-TENSORRT-LLM | [#17126](https://github.com/NVIDIA/TensorRT-LLM/issues/17126#issuecomment-5166238920) Aug03 新增具名 GB10 实测诊断，回核 Jul31 原线程、Aug01 修复草稿与当前未合并 PR | 已检查 | 入选的是新测量，不把修复草稿或局部测试说成已发布版本的验证 |
| SRC-DEEPEP | [#700](https://github.com/deepseek-ai/DeepEP/issues/700) 原报告 Jul26，Aug03 只建议已有修复；报告人 Aug06 才核回 | 已检查 | 不将 Aug06 确认提前，不以单问题断言全版本行为 |
| SRC-JAX | [jax-triton #430](https://github.com/jax-ml/jax-triton/pull/430) 对照 [Jul31 #429](https://github.com/jax-ml/jax-triton/pull/429) 的两精确补丁，应用差异与稳定 patch-id 相同，仅提交、分支标识不同 | 已检查 | 同一未合并提案重复挂载，不另列候选 |
| SRC-KUBEFLOW | [#13957](https://github.com/kubeflow/pipelines/issues/13957) Aug03 arm64 兼容性追踪，核作者的单节点自建测试与未发布区分 | 已检查 | 非正式 release，未提出新的模型/训练生命周期控制语义 |
| SRC-OPENREVIEW | [SARE 具名作者条目](https://openreview.net/forum?id=xER1qHMs88) 由早期提交线索触发；原论坛页验证限制，题名 PDF 没有可信日级首次公开字段 | 受阻 | 只需可核日级公告、论坛历史公开可见性与同版时序，不用搜索日期 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Memory Reward Inflation](https://arxiv.org/html/2608.00017v1) | 2026-08-04T08:00:00+08:00 | 揭示由同一模型自评 memory 的错误会沿检索、采信与再写回形成正反馈；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Request-Level Energy Attribution](https://arxiv.org/html/2608.00026v1) | 2026-08-04T08:00:00+08:00 | 证明 batched execution 下 token 比例不是请求边际能耗的可靠归因，并建立可校准的 Shapley reference；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-COST [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Action Chunk Scheduling](https://arxiv.org/html/2608.00337v1) | 2026-08-04T08:00:00+08:00 | 把远程 VLA batching 从同质 request queue 改写为受 robot action-consumption rate 约束的闭环调度；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [The Gate, Not the Cache](https://arxiv.org/html/2608.00391v1) | 2026-08-04T08:00:00+08:00 | 以受控交叉实验表明 VLA token skipping 的闭环可靠性由 gate provenance 而非 reuse/delete 机制本身决定；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Diagnose Before You Compress](https://arxiv.org/html/2608.00423v1) | 2026-08-04T08:00:00+08:00 | 让 trace reduction 保留各组件的独立 bottleneck witness，避免用预测标签循环证明 serving 诊断；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Practical Online KV Cache Compaction](https://arxiv.org/html/2608.00902v1) | 2026-08-04T08:00:00+08:00 | 揭示 Agent KV 压缩的决定变量是 proxy-query 可用时机，立即压缩与延迟压缩具有不同信息边界；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [When Does LLM Orchestration Pay Off?](https://arxiv.org/html/2608.00685v1) | 2026-08-04T08:00:00+08:00 | 在相同优化预算下比较单模型与 orchestration，要求把质量增益与额外调用成本共同归因；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Celty](https://arxiv.org/html/2608.01536v1) | 2026-08-04T08:00:00+08:00 | 将权重与激活双重稀疏的格式、解码和共享累加放入同一 GPU Kernel contract；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [V-Mem](https://arxiv.org/html/2608.01543v1) | 2026-08-04T08:00:00+08:00 | 让 memory retrieval 先判断证据模态，再执行跨模态检索与锚定；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Does Accuracy Equal Evidence?](https://arxiv.org/html/2608.01631v1) | 2026-08-04T08:00:00+08:00 | 区分压缩后答案正确、推理链受支持和对被删状态的反事实依赖；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [PrefixPlace](https://arxiv.org/html/2608.01655v1) | 2026-08-04T08:00:00+08:00 | 联合 prefix 计算、传输、复制与显存占用决定跨副本放置；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Preserving Admission Responsibility](https://arxiv.org/html/2608.01657v1) | 2026-08-04T08:00:00+08:00 | 将共享 prefix cache 的 eviction 外部性归因到产生新 KV block 的 tenant，并让责任跨请求持续；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MULTI-TENANT [Ch71](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md) |
| [LaCache](https://arxiv.org/html/2608.01718v1) | 2026-08-04T08:00:00+08:00 | 用 query 与响应前缀双重语义检查降低共享 semantic cache 的碰撞提交风险；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [REFLEX](https://arxiv.org/html/2608.01784v1) | 2026-08-04T08:00:00+08:00 | 按 Diffusion refinement 位置与收敛状态分配专家计算，而非沿用固定 token budget；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AFlex](https://arxiv.org/html/2608.01891v1) | 2026-08-04T08:00:00+08:00 | 将 Attention/FFN 分解后的资源配置与频率控制联合起来，暴露 SLO、pipeline bubble 和能源的跨层取舍；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [TELLER](https://arxiv.org/html/2608.01975v1) | 2026-08-04T08:00:00+08:00 | 把 request、host、CUDA、Kernel 与通信事件串成可检验的跨层因果切片；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-TRACE [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [Resource-Fair Scheduling](https://arxiv.org/html/2608.02244v1) | 2026-08-04T08:00:00+08:00 | 形式化长 KV request 对同 batch 短请求施加的 max-driven 成本外部性，并给出 throughput-fairness 分支；2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [ParEvalLayer](https://arxiv.org/html/2608.02444v1) | 2026-08-04T08:00:00+08:00 | 将部分评测的继续、停止、淘汰和保留写成显式决策状态，避免观察后改规则；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [LiveMem](https://arxiv.org/html/2608.02515v1) | 2026-08-04T08:00:00+08:00 | 将长期推理状态的生命周期从 active context/KV window 中分离，定义 context turnover 下的 state continuity；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [WorldExam](https://arxiv.org/html/2608.02603v1) | 2026-08-04T08:00:00+08:00 | 把 world model 评测拆为外观、可控性、空间一致性和反应性，而非单一视频质量；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [How we built a realtime system for responsive voice AI in six months](https://openai.com/index/continuous-voice-interaction-with-gpt-live/) | 2026-08-03 | 新工程正文（不重评 [Jul08 模型发布](../../07/09/README.md)）：旧实例在线、替身预填后切换；媒体路径与可修订/最终 transcript 分离；3 + 2 + 2 = 7 | 深入完成 | 整合：INFER-REQUEST-LIFECYCLE [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#会话状态可以并行重建交付责任要等就绪才切换)，写后独立复核通过 |
| [TensorRT-LLM #17126：GB10 FP8 block-scales 实测追加](https://github.com/NVIDIA/TensorRT-LLM/issues/17126#issuecomment-5166238920) | 2026-08-03 | 同设备下前端架构判定与 C++ 派发的架构 alias 可让量化 scale 布局不一致；2 + 2 + 2 = 6 | 深入完成 | 仅报告：已见特定路径反证，Ch49 的布局契约不因未合入草案改变 |
| [Qwen3.8-Max: A New Bar for Coding and Cowork](https://qwen.ai/blog?id=qwen3.8) | 2026-08-03 | 把真实工作 RL 扩容拆成任务、工作区、harness，再用跨类型验证与在线 batch 平衡联结；2 + 2 + 1 = 5 | 标准完成 | 仅报告：公布了部署设计方向，未隔离各因素对收益与成本的贡献 |
| [Open General Intelligence: MiniMax H3 Is Now Open Source](https://www.minimax.io/news/minimax-h3-open-source) | 2026-08-03 | 新开放说明（不重评 [Jul31 首报](../01/README.md)）：本地 H3-Base 不等于开放 Context-IR、2K 重生成和 sparse 路径；2 + 2 + 1 = 5 | 深入完成 | 仅报告：受许可、开放组件和具体 artifact 版本约束，不采用托管端点的效果或性能宣称 |

## 4. 证据与知识整合

### [Memory Reward Inflation](https://arxiv.org/html/2608.00017v1)

正文把自评 memory 的错误沿“检索—信任—再写回”循环放大，与一次性回答误差分开，并以独立纠错器打断回路。实验只覆盖作者的 BIRD 代理环境，不证明任意 judge 都能校准。Ch77 应把 memory quality signal 与 memory write authority 分离：同一生成器的高分只能作候选证据，不能单独授权持久化或提升 provenance。

### [Request-Level Energy Attribution](https://arxiv.org/html/2608.00026v1)

§3 定义 batch energy 与 attribution target，§4 以重放 request subsets 计算 exact Shapley reference，再用低成本请求特征校准在线估计；实验覆盖三类 GPU 与 static/continuous batching。它支持“能耗是共享执行的边际成本，不等于 token 占比”，但不证明 Shapley 是唯一业务公平定义。拟在 Ch70 请求级成本段加入离线 ground truth、在线 estimator、误差预算与 chargeback policy 的分层。

### [Action Chunk Scheduling](https://arxiv.org/html/2608.00337v1)

§3 将 robot policy serving 建模为 MDP 并让 scheduler 读取 action chunk consumption；§4 同时含仿真和真实机器人 fleet。最高 18% throughput 只属于披露负载，不能外推到任意网络/控制频率。拟在 Ch56 VLA scheduling handoff 中加入：deadline 来自每台机器人剩余 action buffer，不是普通 token queue age；同质 fleet 仍可使用简单 batching，异质 consumption 才需要 state-aware scheduling。

### [The Gate, Not the Cache](https://arxiv.org/html/2608.00391v1)

§3 将 reuse/delete 与 self-harvested/clean gate 交叉，发现两种 skipping 都会在污染 gate 下累积失败；§4 以 actuation slack 执行无跳过 dense refresh，§5 在两个 policy、多个 suite 与实机上复核。该结论不证明 dense refresh 对所有控制环都免费。拟在 Ch26 stale-action/state 段加入：gate 本身必须绑定产生它的 dense observation revision，动作执行窗口可隐藏 refresh latency，但不能放松 controller veto。

### [Diagnose Before You Compress](https://arxiv.org/html/2608.00423v1)

§4 分为 candidate nomination、coverage-priority sequence 和 target-system truth verification，强制每个 scheduler/prefill/decode/KV 组件至少保留两个直接 witness；§5 与 16 种政策比较。其 F1/AUC 不证明缩减集合覆盖未测 production workload。拟在 Ch66 workload reduction 后加入：代表性分布不能代替 failure/bottleneck coverage；label 必须来自被测 target 的直接 measurement，不能由待评估预测器生成。

### [Practical Online KV Cache Compaction](https://arxiv.org/html/2608.00902v1)

§3 区分 static 与 online compaction，§4 对 boundary、repeat-prefill 和 delayed future-query proxy 做消融；立即压缩常伤害 Agent 任务，延迟获得真实 future queries 后恢复部分效果。80% 压缩结果受模型、BrowseComp-Plus/WideSearch 与预算约束。拟在 Ch45 在线 KV 分支补入：compaction decision 的信息时点是 contract；未知 future query 时优先保留、延迟或使用可恢复 tier，而不是把离线 oracle 结果当在线能力。

### [When Does LLM Orchestration Pay Off?](https://arxiv.org/html/2608.00685v1)

正文固定模型与优化预算，对单模型和编排方案比较 model-specific accuracy 与额外调用成本；结论随任务、基础模型和预算变化。它不证明 orchestration 普遍优于单次调用。Ch66 已要求 evaluation identity 同时冻结 workflow、模型、harness、预算与成本，故保持已有覆盖。

### [Celty](https://arxiv.org/html/2608.01536v1)

论文把双稀疏 SpMspV 的压缩格式、共享累加与 SIMT 解码共同设计；证据来自作者 Kernel 与模拟/微基准，不证明生产端到端收益。Ch49 应把 sparsity metadata、operand-sharing domain 与 decoder layout 纳入 execution-plan identity；规则矩阵或稀疏度不足时，dense Kernel 仍是更稳定回退。

### [V-Mem](https://arxiv.org/html/2608.01543v1)

方法先预测当前问题需要哪种证据模态，再在该模态检索并用跨模态 anchor 校验，而非把文本相似度当统一 relevance。作者评测不证明路由器在开放域可靠。Ch77 应把 modality route 视作可撤销检索计划，原始证据仍保留 provenance；路由低置信时回退多模态并行检索。

### [Does Accuracy Equal Evidence?](https://arxiv.org/html/2608.01631v1)

实验在固定 trace 上分别测最终答案、chain support 与对被删 KV 的 perturbation faithfulness，说明答案偶然正确不能证明压缩保留了证据。该结论限被测模型与任务。Ch45 的 lossy admission 应同时要求任务质量与证据保持；高风险请求仍需 full-KV replay 或不压缩。

### [PrefixPlace](https://arxiv.org/html/2608.01655v1)

论文把 prefix-compute、首次复制、传输和显存驻留共同放入 epoch planner，并保留 local-copy/recompute 分支。作者 trace 不证明任意集群的最优放置。Ch56 应让 prefix identity、replica residency 与 transfer time 进入调度状态；复用弱或拓扑漂移时回退局部计算。

### [Preserving Admission Responsibility](https://arxiv.org/html/2608.01657v1)

§II 定义 admission-responsibility gap，§III 以 metered new blocks、persistent debt、promotion gate 和 debt-directed eviction 保留责任。vLLM 实验支持 one-touch pollution 下隔离改善，但不证明 debt policy 对所有租户目标公平。拟在 Ch71 cache isolation 段加入：replacement value 回答“留谁”，admission debt 回答“谁承担回收”；idle capacity 仍可 work-conserving 共享，责任不能随请求结束消失。

### [LaCache](https://arxiv.org/html/2608.01718v1)

方法先用 query 找候选，再以新生成的前若干 token 与缓存 response 做二次语义匹配，降低相似问题、不同约束导致的错误复用。它仍依赖 embedding、阈值和威胁模型。Ch72 应把 semantic hit 视作 proposal 而非 truth：高风险响应需要 provenance、tenant/policy identity 与验证，失败回退真实推理。

### [REFLEX](https://arxiv.org/html/2608.01784v1)

正文保持 router 结构不变，却按 block-relative refinement position 与收敛 frontier 动态分配 expert budget。作者 workload 只支持该 Diffusion-MoE 分支。Ch24 应说明：并行 refinement 中 token 的计算价值随 step 变化；自适应预算换来调度与训练复杂度，短轨迹或校准不足时固定预算仍合理。

### [AFlex](https://arxiv.org/html/2608.01891v1)

§III 显示 Attention/FFN 的 energy-optimal frequency 随 phase/workload 改变，§IV 联合 global provisioning、local DVFS 与 interleaved pipeline；A800/Qwen3/Mixtral 作者实验只支持该 operating point。Ch55 已纳入“operator specialization 只有在通信、bubble、控制稳定性共同核算后才成立”，无需重复。

### [TELLER](https://arxiv.org/html/2608.01975v1)

系统以 NVTX、CUPTI 与日志关联 request、host、CUDA、Kernel 和 communication，构造 call-chain tree 与 causal slice，再用受限搜索定位性能根因。证据只覆盖作者环境。Ch69 应把 correlation 与 causality 分开：trace context 建立候选依赖，干预或重放才支持根因；缺层或时钟漂移时只能报告相关性。

### [Resource-Fair Scheduling](https://arxiv.org/html/2608.02244v1)

§2 将 batch step 的 max KV footprint 外部性形式化，§3 给出 ISJL 及竞争界；数值实验不是生产 trace。拟在 Ch56 fairness 段补入：token-metered revenue 与 max-driven GPU cost 并不天然对齐，co-batching 应约束 active-context 差距；FCFS 在简单公平诉求下仍合理，LJF/ISJL 用灵活性换成本一致性。

### [ParEvalLayer](https://arxiv.org/html/2608.02444v1)

论文把 partial evaluation 的继续、提前停止、淘汰与保留定义为预注册四状态规则，避免观察中途按结果改阈值。它不能证明所有任务都可安全早停。Ch66 应要求停止规则、最小证据量与失败成本进入评测合同；不满足可分层假设时回退完整评测。

### [LiveMem](https://arxiv.org/html/2608.02515v1)

§2 明确定义 context turnover 下 memory state continuity，§3 用 recurrent memory state、side attention 和 memory-oriented post-training 使历史状态在原 token/KV 释放后仍可用；实验只支持作者模型与评测。Ch22 已区分 bounded active context、persistent state、重建与失效边界，保留现有正文。

### [WorldExam](https://arxiv.org/html/2608.02603v1)

评测将外观质量、action controllability、空间一致性与交互反应性分开，避免把视频观感外推为可规划环境。1,474 个案例与 20 个模型只证明该 suite 的区分能力，不证明 causal correctness。Ch66 应把 world-model evaluation 绑定 action schema、状态可达性与 closed-loop reactivity；自由视频生成分数不能替代环境契约。

### [How we built a realtime system for responsive voice AI in six months](https://openai.com/index/continuous-voice-interaction-with-gpt-live/)

采用 Aug03 工程文 *Enabling continuous inference*、*Deriving discrete turns* 与 *Safely testing*，不复算 Jul08 的模型能力。候选实例用新上下文预填并与旧实例短时并行，ready 再切换；因为压缩改旧 prefix 会失效原 KV，不应在媒体循环内同步等压缩完成。UI 能接受暂定转录，分析落盘则要求最终记录。厂商影子测试报告了 CPU 侧、队列、网络及重连/长会话瓶颈；未披露受测硬件、精度、并行、绝对容量及 cutover 原子条件，不能当成部署契约或端到端 SLO 保证。独立写前复核后，实写 `INFER-REQUEST-LIFECYCLE` [Ch42 恢复段](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#会话状态可以并行重建交付责任要等就绪才切换)：旧章的恢复资格与 checkpoint 没覆盖活流在新前缀重建期间的交付责任；新增片段只吸收先保持旧服务权、付重叠计算与状态验证成本、候选就绪再切换。Ch23 的表示层状态提交不变。缺少 ready 证据或余量时继续旧实例或走明确重连/重建是设计推论，不归给原文未公开的回退实现；媒体顺序与指标未写入 Books。

### [TensorRT-LLM #17126：GB10 FP8 block-scales 实测追加](https://github.com/NVIDIA/TensorRT-LLM/issues/17126#issuecomment-5166238920)

原问题和修复草稿均早于本窗；本事件是 `2026-08-03T12:21:36Z` 的 GB10 实机证据。报告者分开观测 Python 的实际架构识别、C++ 的归一后派发与单个 FP8 GEMM 对 BF16 的数值对照：调用确实进入 SM120 兼容分支，但两端 scale dtype/layout 判断可失配。仅原评论的单处矩阵与设备，非同版全模型验收。[修复 PR](https://github.com/NVIDIA/TensorRT-LLM/pull/17166) 公开快照未合并，且另一配置的后续现场证据出现可启动但输出质量失配，不用于本窗支持，也不把别版证据归因于本窗测试。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已分开 scale 粒度/物理布局与实际 kernel 消费契约。版本确认与实际端到端数值回归不能省略。

### [Qwen3.8-Max: A New Bar for Coding and Cowork](https://qwen.ai/blog?id=qwen3.8)

[官方内容 API](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) `path=qwen3.8` 的 `extra.date` 和杭州发布证明 Aug03 技术披露，不以 Model Studio Aug02 日期级列项给本事件改归属。*Scaling Real-World RL Systems* 说明把任务时长、工作区复杂度和 harness 版本拆成单独可组合因素，异质评估由执行结果、rubric 与 Agent 检查汇合，训练批在任务/难度/工作区/harness 上在线平衡。文中学习曲线没有分因素干预；表格还混用或择优选择 harness，不能推出任一组件的因果或等预算模型优越。2.4T 总量、95B 激活和开放权重计划是厂商规格；这篇不证明硬件吞吐、显存节省或权重实际下载。

### [Open General Intelligence: MiniMax H3 Is Now Open Source](https://www.minimax.io/news/minimax-h3-open-source)

Aug03 原文 *System Overview*、*H3-Base*、*H3-Regenerate-2K*、*Local Deployment* 和 *License*；与 Jul31 的联合生成公开说明比较。此时新增可分辨的边界：H3-Base 以模态专用 encoder/VAE 入序列再由共享 Transformer 联合预测音频/视频 latent，但托管 Context-IR 与 2K 重生成未随初版开放，发布说明仅承诺 full-attention 推理，不能拿模型支持 sparse attention 证明发布包支持。作者演示不是同模型、输入、GPU 与预算固定的消融。社区许可不是无限开源许可；[当前模型仓](https://huggingface.co/MiniMaxAI/MiniMax-H3)可核文件/许可身份，但公开 HF 初始化提交已为北京时间 Aug04，未证明开链时刻或完整发布包在 Aug03 可下载，未运行权重。

## 5. 缺口与下一步

可执行补查已处理。以下为本窗的外部终态保留项，不用于正面证据、Books 或无遗漏断言。日期冲突的 45 个版本及其证据在[独立留档](../_sources/daily-20260804/ARXIV_DATE_HOLD_20261121.md)保留；因归属未证，Ch27 本轮草段撤回，仅恢复本轮两处新增片段，未改已有 Books。定点重开条件如下。

外部覆盖限制：Google Research/Meta Publications 的当前目录不能提供 Aug03 主线日级截面；混元 Research 历史目录受外部入口限制；Seed Publications 第 1 页止于 Aug06，新站普通第 2 页参数不能恢复其前一段；MiMo Blog 的现版无日期项与 MiniMax 旧 Agent Tech Blog 迁站同样未恢复 Aug03 层。需要各官方入口的带可核日期的目标段原件，或作者官方导出/精确正文身份和日期来定点复查。不用本段限制冒充不存在新材料、证明候选来源铺齐或批准 Books 采用。

日期保留：除上述 45 个编号月冲突版本，`2607.28636/28639/28640/28641/28642/28645/28667/28670/28674/28683` 的官方 v1 提交标记与精确 DOI 登记上界也无法把首次公开约束在同一个北京自然日。这些线索不计确认家族、不给正面证据、不作为 Books 采用依据。仅在取得对应精确 v1 的官方日公告/原始邮件、可信作者早稿公开时间，或 `28674` 对应 OpenReview 可核公开版时重开；第三方 `Aug03` 标签、当前页或无法验证的投稿时刻不能修正归属。

## 6. 复核

原小时窗复核者：独立复核智能体（2026-09-07）
原小时窗结论：通过

复核纠正 11 项 false negative。以 1,275 个 official-announcement identity 为分母逐题摘重筛；20 项均复核 exact-v1、withdrawal、评分、证据边界与 owner。3 项已有覆盖真实，17 项长期机制均位于 canonical owner 的正文区。

复核者：root（独立于补窗报告作者 `aug04_author`）
结论：通过

检查 14 个必查源的边界与三批 77 条精确 arXiv 导航分层；原 20 行与 20 个证据段逐字保留。独立核验全部 4 个确定的新事件的原件、日期与采用命题；复核筛选的 Circles、MAGE、JAX 重复挂载、DeepEP、Kubeflow 与代表性论文排除。官方的发号月份规则使 45 个初稿候选不能只凭时间包络入表，另十个日期跨日；全部隔离并写明定点重开条件。Ch42 实际改动写后通过，未采用未确日期的 Ch27 草稿。见[终审与范围](../_sources/daily-20260804/SUPPLEMENT_20261121.md#独立终审)。V3 与范围内差异检查通过，不等同全源无遗漏。
