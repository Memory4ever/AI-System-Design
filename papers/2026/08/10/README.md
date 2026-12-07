# Daily Research — 2026-08-10

**规范：** V3
**窗口：** 2026-08-09T09:00:00+08:00 ～ 2026-08-10T09:00:00+08:00
**窗口说明：** 按用户授权保留既有小时窗、候选日期、评分、URL 与有效证据，只补前一北京时间自然日的遗漏。
**补充窗口：** 2026-08-09 ～ 2026-08-09
**冻结候选日期：** [补查前原档](../_sources/daily-20260810/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:57:00+08:00

## 1. 结论

**原小时窗。** 原记录检查了 14 个每日来源。arXiv 官方公告批次跨相关分类去重后有 484 个身份；先按标题排除明确的领域应用与传统 ML，再对可能改变大模型模型、训练、推理或 Agent 系统设计的条目读完整摘要。独立复核发现原作者漏掉九个具有具体机制增量的家族，纠正后冻结 24 个候选。没有使用旧 Daily 的候选、评分或 Books 处置，也没有引用 Weekly。

最重要的共同变化是把“模型算法”重新放回运行时 contract：长任务压缩要验证执行连续性，SLO 调度要联合队列与 KV tier，量化要检查具体 decision margin 而非只看 aggregate score；新增证据又把 persistent world state、稀疏 attention 的 head identity、完整 hybrid retrieval 与细粒度 KV reuse 纳入同一条状态责任链。21 项完成深入审阅，3 项完成标准审阅；6 项由 Books 现有正文承载，17 项长期增量已写入对应 canonical owner，1 项仅保留日报。独立写后审计确认 marker 唯一、语义绑定正确且正文均位于 Review notes 之前。

**8 月 9 日增量。** 新增 1 个材料家族、1 项标准审阅：Needle 2 将受限工具库与语法约束带入小设备的模型／运行时共同设计，提供了紧内存下可运行的作者实验，但合法格式不能替代工具名、参数、权限和实际动作验证。仅报告，不改 Books。补窗无常规 arXiv 公告，登记查询及正对照支持有界核查，不证明全球无发文。补窗通过独立复核；未恢复的目录和日期线索仍隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 补窗查 Research／[官方 RSS](https://openai.com/news/rss.xml) 1,421 条，按北京时间过滤为 0；前后边界 08-07 23:20、08-10 08:00；Astra 预警的官方时间线为 08-07 | 已检查 | RSS 与可见定点原件，非整个组织的历史档案 |
| SRC-ANTHROPIC | 补窗查官方 Research 目录投影：132 个日期字段（含重复），66 个不同条目三元组，08-09 为 0；08-10 数学材料属 AI for Science | 已检查 | 官方 Research 页本次实际返回切片，不外推至全站历史 |
| SRC-GOOGLE-AI | 补窗查 DeepMind Research／Google Publications，点核 08-06 WeatherNext 与 08-13 Gemini 3.7 Flash | 已检查 | Google 目录按年份，未恢复逐日首发列表 |
| SRC-META-AI | 补窗查 FAIR Research 可见目录；Muse Glimmer 官方公告 08-10，模型仓 08-09 UTC 17:51 建立已是北京时间 08-10 | 已检查 | 公告窗口与 FAIR 论文检索切片分开，无全目录日快照 |
| SRC-QWEN | 官方公开文章源返回 41 条、08-09 为 0；8 月条目在 08-03 10:00 与 08-26 20:30 +08。Qwen3.8 权重曾落窗上传，但未证落窗公开 | 已检查 | 只覆盖官方 `qwen_ai/en-US` 文章源及具名权重线索；上传／公开分开 |
| SRC-DEEPSEEK | 补窗查官网研究与官方变更日志，核 07-31 Flash 更新和 08-13 V4-Pro GA 均在窗外 | 已检查 | 未见具名遗漏；结论只限可见日志及研究切片 |
| SRC-MOONSHOT | 补窗查平台 Blog、官方 GitHub 研究区与 Kimi K3 技术报告仓，榜单报道不作首发 | 已检查 | 平台可见旧 Blog 止于 2025-11-07；没有 08-09 Blog 历史快照 |
| SRC-TENCENT-HUNYUAN | 补窗只查普通独立项目公开发布；WorldClaw 官方仓 News 标 08-07，未将聚合 08-11 作为首次发布 | 受阻 | Research“全部”原入口平台已要求停止，本次无可用同日目录快照；不重试或绕行 |
| SRC-ZAI | 补窗查官方 Research 可见时间序列和发布公告，06-16 GLM-5.2 与 08-14 GLM-5.3 夹跨补窗 | 已检查 | 只覆盖官方可见研究与版本发布条目 |
| SRC-BYTEDANCE-SEED | 补窗查 Blog 和 Publications 降序第 1/14 页，08-12 Harness-IF 与 08-06 GST-Bench 夹窗；另查具名作者公开仓 | 已检查 | 不将机构目录收录日当论文实际首发 |
| SRC-BAIDU-ERNIE | 补窗查技术博客精选、Research 与 PaddlePaddle/ERNIE 可见 Releases，未定位 08-09 具名稿 | 已检查 | 只覆盖精选页、旧发布记录和有界检索，不是 2026 历史全量 |
| SRC-XIAOMI-MIMO | 补窗查 Paper、Blog 可见题名与作者组织仓；可见 Paper 最近为 06-29 MOPD | 已检查 | Blog 多数入口不带逐日日期；没有本窗可复查的完整索引 |
| SRC-MINIMAX | 补窗查中英 Research、Agent 技术博客与具名作者发布；Music 3.0 原始 `datePublished` 为 08-13 UTC | 已检查 | 可见研究索引与 Code 日志不提供完整的 08-09 归档 |
| SRC-ARXIV | 补窗无常规公告；精确 DataCite `registered` 区间 0 条且相邻批次有正对照。HiSparse 限定 08-10、Khora 限定 08-11；不重扫原 484 项 | 已检查 | 登记可能延迟，不拿零登记证明全量无遗漏或取代作者首发 |
| 表外：[Cactus Compute](https://cactuscompute.com/blog/needle-2) | 具名回到 Needle 2 官方技术正文，核作者 08-09 日期级声明、钉版卡及构件日期 | 已检查 | 技术正文仅日期级；不推精确时刻或完整构件何时对外开放 |
| 补检：[模型发布索引](https://llm-events.top/) | 止于相邻 08-10 至 08-07 事件，具名线索返回官方原件；不采索引日期作为发布真值 | 已检查 | 检索切片，不能完整覆盖公开材料 |

本表为补窗证据；原小时窗覆盖保存在[原档](../_sources/daily-20260810/baseline-before-supplement-20261121.md#2-来源覆盖)。逐源入口、查询停止点、登记原始字段和具名排除见[补查记录](../_sources/daily-20260810/SUPPLEMENT_20261121.md)。没有扩扫每周来源；无本窗会议批次或相关协议等额外触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Reliable Context Compression](https://arxiv.org/html/2608.06503v1) | 2026-08-10T08:00:00+08:00 | 将压缩质量从文本相似度改为相同环境状态下的执行回归；3 + 2 + 3 = 8 | 深入完成 | 整合：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Adaptive VLA Inference](https://arxiv.org/html/2608.06434v1) | 2026-08-10T08:00:00+08:00 | 将快慢 VLA 从内部耦合改为环境反馈驱动的独立模型切换；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Cascade](https://arxiv.org/html/2608.06557v1) | 2026-08-10T08:00:00+08:00 | 用剩余 SLO budget 联合调度请求与 KV tier；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Quantization Damage Is Multiplicative](https://arxiv.org/html/2608.06564v1) | 2026-08-10T08:00:00+08:00 | 揭示低比特量化按比例收缩 decision margin，aggregate benchmark 可掩盖工具调用与拒答翻转；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Policy-Masked Private Experts](https://arxiv.org/html/2608.06690v1) | 2026-08-10T08:00:00+08:00 | 让授权决定私有 expert 参数路径是否可达；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [AgentChaos](https://arxiv.org/html/2608.06790v1) | 2026-08-10T08:00:00+08:00 | 在共享 LLM API 边界做可验证的 runtime fault injection；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [StateFlow](https://arxiv.org/html/2608.06838v1) | 2026-08-10T08:00:00+08:00 | 为线性递归/混合模型传播 chunk boundary state 与 gradient；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL`，[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) |
| [PFM Dual-View Memory](https://arxiv.org/html/2608.06989v1) | 2026-08-10T08:00:00+08:00 | 将物理布局与 NPU/PIM accessor view 解耦以适配动态执行；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Explicit Epistemic Stance in Compressed Memory](https://arxiv.org/html/2608.06953v1) | 2026-08-10T08:00:00+08:00 | 受控证明“显式标记立场”比增加字数更能让压缩记忆保留不确定性；3 + 2 + 3 = 8 | 深入完成 | 整合：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [HiSparse](https://arxiv.org/html/2608.07009v1) | 2026-08-10T08:00:00+08:00 | 将 sparse-attention 的完整可寻址 KV 历史与有限 HBM residency 分离；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [GraceKV](https://arxiv.org/html/2608.07001v1) | 2026-08-10T08:00:00+08:00 | 将 token eviction 与 merge 统一成 coverage/resolution 的全局预算分配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [MemOPD](https://arxiv.org/html/2608.07068v1) | 2026-08-10T08:00:00+08:00 | 区分 student action provenance 与 teacher scoring state 的真正一致性；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [FACTOR](https://arxiv.org/html/2608.07118v1) | 2026-08-10T08:00:00+08:00 | 分离 action credit 与 token allocation，并保持 credit conservation；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Two-Hop Generalization](https://arxiv.org/html/2608.07261v1) | 2026-08-10T08:00:00+08:00 | 把组合泛化失败定位为跨层 intermediate representation 与 reasoning circuit 不匹配；3 + 1 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE`，[Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [Diffusion LLM Mechanistic Safety Exploits](https://arxiv.org/html/2608.07430v1) | 2026-08-10T08:00:00+08:00 | 揭示 diffusion LM 的安全表征可稀疏继承并跨架构迁移攻击；3 + 3 + 2 = 8 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [AtlasVLA](https://arxiv.org/html/2608.06729v1) | 2026-08-10T08:00:00+08:00 | 用 persistent world/ego state 让单腕部相机策略在遮挡与长任务中保留空间和进度状态；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [CubicQuant](https://arxiv.org/html/2608.06763v1) | 2026-08-10T08:00:00+08:00 | 在规则整数码流中用组级单调三次曲线表达非均匀重建，并直接进入 packed GPU execution；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Autonomy-of-Heads](https://arxiv.org/html/2608.06849v1) | 2026-08-10T08:00:00+08:00 | 从冻结 Q/K 权重几何推断 retrieval/streaming head，在无校准数据时生成 sparse-attention plan；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [LLMRouter](https://arxiv.org/html/2608.06867v1) | 2026-08-10T08:00:00+08:00 | 将模型路由拆成 encoder、scoring、decision 与 learning signal 的统一实验接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：主要增量是统一框架与 benchmark，未建立超出现有路由 contract 的新稳定机制 |
| [HarnessSafe](https://arxiv.org/html/2608.06984v1) | 2026-08-10T08:00:00+08:00 | 把跨任务攻击拆成 carrier entry、persistence、benign trigger 与真实 violation 的生命周期；3 + 3 + 2 = 8 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Exact Adaptive Hybrid Retrieval](https://arxiv.org/html/2608.07152v1) | 2026-08-10T08:00:00+08:00 | 将完整列表融合定义为正确性目标，并用未读贡献上界决定每请求检索深度；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Agent Memory Distillation](https://arxiv.org/html/2608.07169v1) | 2026-08-10T08:00:00+08:00 | 把 teacher trajectory 分解为主动 workflow/subtask memory 与错误触发的 function memory；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [TEMPO](https://arxiv.org/html/2608.07314v1) | 2026-08-10T08:00:00+08:00 | 将 VLA 语义投影与低层 action expert 置于不同 RL 更新频率，避免快速控制更新扰动语义状态；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [CoinRAG](https://arxiv.org/html/2608.07458v1) | 2026-08-10T08:00:00+08:00 | 将离线 chunk KV 细化为可组合 semantic nugget cache，并显式支付 position/context alignment；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；handoff：Ch76 |
| [Needle 2: The 14 MB Agentic LLM for Tiny Devices](https://cactuscompute.com/blog/needle-2) | 2026-08-09 | 把有限工具语法用作端侧输出投影的计算边界，并报告紧内存下的质量与退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定端侧组合的证据，不扩大约束解码或工具执行权限的长期结论 |

## 4. 证据与知识整合

### [Reliable Context Compression](https://arxiv.org/html/2608.06503v1)

v1 §3 在相同 AppWorld 状态比较压缩前后 continuations，§4 用 blocked/repeated actions 构造 boundary-local verifier；证据支持“摘要保留事实仍可能丢失执行位置”，但只是初步单环境研究。拟在 Ch75 的 context compaction 路线中，接在“信息保留不等于控制状态连续”之后补入 paired-state regression gate，而不是加入 TRACE 产品介绍。

### [Adaptive VLA Inference](https://arxiv.org/html/2608.06434v1)

v1 将 slow deliberative planner 与 fast reactive policy 解耦，由强化学习 switching policy 消费实时环境反馈选择模型；仿真与双臂实机实验只证明作者 workload 的可行 operating point，不能把 93.4 Hz 外推到其他 embodiment。Ch26 已明确 high-level reasoning、low-level controller、control frequency 与环境反馈的分层及共存条件，故不重复写入。

### [Cascade](https://arxiv.org/html/2608.06557v1)

v1 §III～V 将 latency budget 定义为 SLO 减去预测剩余服务时间，并让同一预算同时控制排队优先级、KV restore/prefetch/retain/recompute；§VI 的生产 traces 只支持作者模型与负载。Ch56 已经把 SLO slack、KV 容量与剩余工作纳入同一调度状态，因此判定已有覆盖，不重复写入。

### [Quantization Damage Is Multiplicative](https://arxiv.org/html/2608.06564v1)

v1 §2～5 对 16 个模型、三类量化方法和 8～2 bit 做 paired per-decision margin 测量；受损 tool-call 与 safety family 更符合 margin shrinkage 加 family-specific push，而不是固定尺度噪声。该关系能在同一 model/bit-width 内预测 flip，却不能跨模型借用常数，2 bit 时 instrument 也会失效。拟在 Ch49 的逐例一致性验收之后补入“margin 不是 certificate、经本模型本位宽校准后才是 risk predictor”，并要求工具调用、拒答等 decision slice 单独验收。

### [Policy-Masked Private Experts](https://arxiv.org/html/2608.06690v1)

v1 §2 明确 threat model 与“不等价的三个主张”，§3 在 top-k 之前选择 public/private expert pool，并用 hook 审计实际 routed rows；它证明的是给定 TCB 下私有参数不可达，不证明 public model 不具备同等语义能力。拟在 Ch72 的“policy 不能只约束输出”之后补充 parameter-path authorization，保留 TCB、fallback 与语义能力边界。

### [AgentChaos](https://arxiv.org/html/2608.06790v1)

v1 §3 定义 crash/omission/value fault，§4 在 HTTP response 字段做非侵入注入并确认 fault 真正触发，实验表明正常 benchmark 排名不能替代故障韧性。拟在 Ch66 的 evaluation contract 中补入“注入成功收据 + downstream effect + diagnosis”三段式 chaos test；不外推论文的跨系统排名。

### [StateFlow](https://arxiv.org/html/2608.06838v1)

v1 §3～4 把长序列切为 chunks，显式传播 recurrence boundary state/gradient，并用非均匀 chunk 平衡混合 attention 与 recurrence；收益绑定 32B、256K 及作者并行配置。拟在 Ch38 传统 stage pipeline 之后增加 sequence-pipeline 分支，突出新的 dependency edge、activation lifetime 与负载不均衡代价。

### [PFM Dual-View Memory](https://arxiv.org/html/2608.06989v1)

v1 的核心不是“统一内存更快”，而是同一 tensor 在 prefill/decode 或 MoE routing 下可能更换最佳执行设备；物理布局保持单份，address translation 向不同 accessor 提供逻辑 view。拟在 Ch54 的 placement/residency 之后补充 logical view 与 physical layout 的分离，同时限定于 NPU-PIM 原型和受测模型。

### [Explicit Epistemic Stance in Compressed Memory](https://arxiv.org/html/2608.06953v1)

v1 的 matched-note 实验固定 claim、stance、budget 与 filler，只改变 stance 的表示位置；两模型与预注册复现支持“显式表达”这一交集结论，但 full sentence 的收益不跨模型，且样本仅 60 条英文 claim、紧预算和 model-judge readout。拟在 Ch77 的压缩 schema 中把 epistemic status 做成可校验字段，并明确 provenance 原文仍是 authority，字段缺失时不得把摘要语气当成已验证事实。

### [HiSparse](https://arxiv.org/html/2608.07009v1)

v1 §2～4 保留 host 侧完整 KV history，在 GPU 只维护固定大小 working set，并把 hit/LRU/fetch 放入 decode graph；输出 exactness 来自只改 placement、不改 selected KV。拟在 Ch45 的 tiered KV 路线中补入 addressability≠residency、IO 是剩余价格，以及 shared-selection layer prefetch 的成立条件。

### [GraceKV](https://arxiv.org/html/2608.07001v1)

v1 把 layer-head-slot 表示成 prototype tree：增加 root 扩大 coverage，拆分 node 提高 local resolution，所有动作竞争同一 cache budget。其作者 benchmark 支持该无训练方法在受测任务与压缩率下的排序，不证明 tree proxy 在任意 query 分布都保持语义。Ch45 已把 cache budget、coverage、resolution 与 fallback 作为联合选择，并保留 FullKV/固定策略边界，判定已有覆盖。

### [MemOPD](https://arxiv.org/html/2608.07068v1)

v1 §3.3 证明 compact-memory rollout 在持久历史中重编码后，action 虽由 student 采样，却可能被 teacher 在从未访问的 position/visibility state 上评分；方法记录每次 invocation 的 token IDs、positions 与 causal mask 后再 packed reconstruction。§4.4 的 matched control 支持 state alignment 的增量，但任务只覆盖长程 retrieval agent。拟在 Ch33 的 student-owned on-policy state 后加入 conditioning-state equality 与 replay-compute-equivalence gate，防止“来源 on-policy”掩盖 state off-policy。

### [FACTOR](https://arxiv.org/html/2608.07118v1)

v1 §3 先用 TD residual 分配 action credit，再用 teacher-student likelihood gap 分给 action tokens，并用 normalization 防止符号翻转和长度隐式加权；实验只覆盖三个 agent 环境。拟在 Ch33 的 multi-turn credit assignment 中补入“先多少、再给哪里”的守恒分解及 estimator bias/teacher cost。

### [Two-Hop Generalization](https://arxiv.org/html/2608.07261v1)

v1 在受控 symbolic setting 中分离“两个 atomic fact 都记住”与“能组合推理”：成功来自 bridge entity 在不同 context 的一致表示，失败来自 lower layer 已构造中间状态、upper layer 却只学会 output mapping。单 loop 的 recurrent-style 训练改善 symbolic 与 natural-language OOD，但不能证明真实大模型的全部 multi-hop failure 都由同一电路造成。拟在 Ch8 的组合泛化路线补入“存储事实不等于复用推理电路”，并 handoff Ch17 解释跨层 representation contract。

### [Diffusion LLM Mechanistic Safety Exploits](https://arxiv.org/html/2608.07430v1)

v1 §4～6 从 safety neurons 的映射/剪枝到离线 diffusion steering 建立攻击链；作者结果说明 AR 初始化可能把稀疏安全 footprint 一同迁移给 diffusion model，但不证明所有闭源模型具有同一因果机制。拟在 Ch72 的 model artifact threat model 中增加 architecture conversion 后的 inherited safety state 与跨架构 red-team gate。

### [AtlasVLA](https://arxiv.org/html/2608.06729v1)

v1 §3 将腕部相机的瞬时观测提升为持续更新的 4D voxel-hashed world state，并以独立 ego-working memory 保存动作历史和任务进度；消融支持两种 memory 在 LIBERO、RLBench 与有限实机长程任务中的互补作用。证据不证明单目重建在开放场景中始终正确，也不赋予记忆绕过低层 controller 的权限。Ch25 已完整承载 persistent world state、不可见实体与 observation correction 的责任边界，故判定已有覆盖。

### [CubicQuant](https://arxiv.org/html/2608.06763v1)

v1 §2～5 用两个 shape 参数和一个 scale 将规则 magnitude codes 映射到单调非均匀 level，并给出直接 packed-weight kernel；§6 的 H200 结果只证明特定 GEMV/GEMM shape 下 model-dtype 与 Dynamic-A8 的 crossover。论文明确未测 downstream model quality 与跨设备端到端性能。拟在 Ch49 的量化路线加入“规则码流与自适应重建不必二选一”，同时要求 format metadata、group size、activation path、shape 与质量回归共同版本化。

### [Autonomy-of-Heads](https://arxiv.org/html/2608.06849v1)

v1 由 `W_K^T W_Q` 的有效秩刻画 head 的 dominant matching geometry，并在 `d_head` 空间计算，从而在无运行时 attention score 或校准 prompt 时提出 retrieval/streaming head 划分。受测 decoder-only 模型在固定稀疏率下的延迟与质量支持这一 data-free proposal，但 head role 并非输入无关真值，论文也未覆盖 multimodal、cross-attention 与 workload drift。拟在 Ch22 将 frozen-weight geometry 写成 sparse-attention admission 的候选信号，最终 selection 仍需长上下文任务回归与 dense fallback。

### [LLMRouter](https://arxiv.org/html/2608.06867v1)

v1 的主要贡献是把 router 实现整理为 context/model encoder、scoring、decision rule 与 learning signal，并提供监督构造和多任务 benchmark。它有助于公平比较成本—质量路线，但作者实验没有建立一种超出现有 gateway/scheduler 路由主线的新机制或普遍最优策略；不同 workload、用户状态与候选模型 revision 仍需单独校准。因此作为有用的实验基础设施仅保留日报，不用框架目录制造 Books 新正文。

### [HarnessSafe](https://arxiv.org/html/2608.06984v1)

v1 将 328 个 executable cases 按 memory、skill、tool、artifact 等七类 persistent carrier 建模，并用 trace 判断攻击停在 entry、persistence、trigger 还是 observable effect。结果只支持所测 harness/model 组合，不能由平均 attack success 推导任意 carrier 的安全性。拟在 Ch72 把 harness 安全从 prompt-local detection 扩成 persistent-risk lifecycle，并要求 carrier identity、跨会话 lineage、benign-trigger canary 与 effect receipt 共同组成 containment evidence。

### [Exact Adaptive Hybrid Retrieval](https://arxiv.org/html/2608.07152v1)

v1 先冻结 complete-list weighted RRF 的 ordered Top-K 作为 correctness contract，再让 dense/sparse iterator 用未读贡献上界按请求扩展深度；只有界证明剩余条目不能改变 Top-K 才停止，否则安全耗尽列表。150 个 query-snapshot 组合支持 exactness 与常见场景加速，也明确反相关 rankings 可能耗尽两表并更慢。拟在 Ch76 补入 fixed Top-L → adaptive exact fusion 的演进：节省来自可证停止，不来自把未读项默认为零。

### [Agent Memory Distillation](https://arxiv.org/html/2608.07169v1)

v1 从成功 teacher trajectories 生成 workflow、subtask 与 function 三层 memory，前两层在任务开始主动注入，后一层仅在 tool error 时检索；消融显示 subtask memory 在作者四个 4B～8B student 与三组工具 benchmark 中贡献最大。teacher quality、student compatibility、静态离线 memory 与文本工具任务限制其外推。Ch77 已将 hierarchical memory、proactive/reactive read、teacher provenance 与 student-state compatibility 串成同一机制，判定已有覆盖。

### [TEMPO](https://arxiv.org/html/2608.07314v1)

v1 冻结 vision-language backbone，仅让 semantic projection 低频更新、action expert 高频吸收在线控制反馈；不同频率消融支持作者 CALVIN 与两项实机任务中的稳定性，而不是证明固定 `5:1` 或 `10:1` 比例可跨 embodiment 复用。Ch26 已明确慢语义状态、快 action module、训练 staleness envelope 与安全 controller 的分责，现有正文已覆盖该长期机制。

### [CoinRAG](https://arxiv.org/html/2608.07458v1)

v1 将离线 chunk 编码切为可组合的 information-nugget KV，并用两阶段检索选择较小 semantic working set；消融显示 position alignment 在紧 prefill budget 下是关键组成。结果只覆盖 LongBench 多跳 QA、静态 corpus 与作者 cache construction，未披露生产并发、更新和多租户条件。拟由 Ch45 承载 cache identity、position/context alignment、offline build cost 与 full-chunk fallback；Ch76 只 handoff semantic nugget selection，避免让 RAG 章节拥有物理 KV 真值。

### [Needle 2: The 14 MB Agentic LLM for Tiny Devices](https://cactuscompute.com/blog/needle-2)

只纳入作者标记 8 月 9 日的技术正文，不把模型卡提交、权重上传或安装包的 8 月 10 日（北京时间）记录改成同日。正文 Architecture 和钉版模型卡描述：在选定的工具子集上编译字节级 grammar；先确定合法 token，输出头只为可选行打分，确定位置跳过该步词表投影；256-token 滑窗配合固定工具声明与系统提示，限制 KV 增长。这个设计要保持 grammar、tokenizer、候选工具身份和采样处理一致；省略词表投影不是省略状态更新，且工具不在许可/检索子集时便不会被提议。

Evaluation 是受限任务的端侧工作点，不是单因素消融：作者 45M、CQ2-bit、工具检索和滑窗配置，在 961 条 Mobile Actions 中工具名准确率为 98.3%，严格检查顺序及全部参数后只有 63.7%；对照 LFM2.5/FunctionGemma 是 f16/vLLM，而 Apple FM 为设备原生，训练任务与运行环境并不匹配。约 28 MB 是该实现报告的 session RAM，不是所有 catalog 或设备下的上限；未据此证明无损 2-bit、整体提速或可安全自动执行。此局部实现不改变 [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 的语法约束与状态履约、[Ch20](../../../../books/part-02-model/20-sampling.md#保持分布不变也可以改变-logits-的物化边界) 的目标分布与 logits 物化分责，或 [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 的提案与授权/提交分层，因此仅报告。[精确证据位置与反证](../_sources/daily-20260810/SUPPLEMENT_20261121.md#cactus-compute--needle-2唯一新增技术正文家族)。

## 5. 缺口与下一步

补窗普通可执行待办：无。

**终态保留项不用于正面证据、Books 或无遗漏断言。** 混元 [Research 原目录](https://hunyuan.tencent.com/research)无可用的本日存档，原会话要求停止；定点重开条件是收到可合法使用且明确覆盖 08-09 的原目录快照，不重试、换途径或绕行。Qwen3.8-2.4T-A95B 的 [精确上传记录](https://huggingface.co/api/models/Qwen/Qwen3.8-2.4T-A95B/tree/f84a3dbf08869f3a91d9d514c573cdecbd7e03bd)落窗，不证明当时公开下载；官方服务和[伙伴 day-0 公告](https://vllm.ai/blog/2026-08-12-qwen3.8)可确认 08-12 的公开事件。只有作者或平台给出该精确构件带日期的公开证据时，才重开独立权重事件；不将上传列为补窗候选。其余入口的可见范围限度见 §2。

窗外线索：Muse Glimmer 官方公告归 08-10；Khora arXiv v1 公告限定 08-11，但相同核心机制的官方正文已在 07-23。如需后续核对，只在真实归属日确认去重或论文证据差额。原小时窗的 17 个 Books 增量按原记录已写入并通过独立写后审计，本次没有书稿改动。

## 6. 复核

复核者：root（2026-11-21，非初稿作者）
结论：通过

以下为原小时窗已验结论，未替代补窗验收：

复核者：独立 fresh-context reviewer（2026-09-08）

结论：通过

独立复核重放 484 个官方公告身份的高信号题摘范围，确认原稿存在九个 false negative，并将分母由 15 修正为 24；同时抽查原 15 项未发现需要移出分母的 false positive。24 个候选均核对 exact-v1 HTML 与 withdrawn 页面状态，评分只描述采用命题，不把作者 benchmark 外推为生产保证。6 项“已有覆盖”均能在相应正文找到具体机制，1 项框架型材料降为“仅报告”；17 项 Books 增量逐项完成 marker、canonical owner、相邻衔接、证据边界和 Review notes 位置检查。Coverage、Candidate、Evidence、Books 与独立复核 Gate 均已闭合。Cross-model skipped: 本轮为父任务分派的非交互独立复核。

补窗独核原 24 个候选和完整证据块逐字保留、新增 1 条的官方日期级正文、关键方法和实验反侧、仅报告处置，以及 14 个每日来源的实际范围。独立复算公开公告边界、登记 0 和前后正对照，并用 OpenAI / Qwen 官方记录交叉核无具名命中。明确 08-09 权重上传不等公开，不复用后来的发布时刻作为当日公开证据；不把未复原目录当零命中。见[独立终审](../_sources/daily-20260810/SUPPLEMENT_20261121.md#独立终审)。V3、限定 `git diff --check` 通过。
