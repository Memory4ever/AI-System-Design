# Daily Research — 2026-09-15

**规范：** V3
**窗口：** 2026-09-14T09:00:00+08:00 ～ 2026-09-15T09:00:00+08:00
**窗口说明：** 按 2026-11-21 用户明确恢复的既有日报增量补查，保留原滚动窗及 46 条候选；仅按前一自然日补遗漏。
**补充窗口：** 2026-09-14 ～ 2026-09-14
**冻结候选日期：** [补查前原档案](../_sources/daily-20260915/baseline-before-supplement-20260915.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T22:34:11+08:00

## 1. 结论

本窗真正值得长期保留的增量集中在四条链路：一是 KV 从“单一、固定驻留的 token state”演进为可检索、可重构、可跨副本共享且必须携带 identity/同步语义的状态；二是跨机房 PD、MoE 权重/KV/host/flash 与 operator placement 共同把推理资源边界从静态拓扑改为运行时控制；三是 Agent 的 memory、handoff、授权、工具选择与 external effect 不能继续交给模型自觉；四是模型升级、GRPO filtering、预算、persistent identity、guardrail 与 speculative exactness 的评价对象必须从平均分扩展到可证伪的发布合同。

arXiv 官方 `Tue, 15 Sep 2026` 单日公告在 12 个项目相关分类中共有 1,064 个跨分类去重身份。其中 12 个是既有论文的 cross-list/replacement 事件，不改变首次公开归属；其余 1,052 个中，737 个由标题即可明确关闭，315 个读取完整题摘后保留 45 个候选、关闭 270 个。13 个模型机构日源另发现 1 个影响部署版本语义的 DeepSeek 事件。因此本窗候选分母冻结为 46 个材料家族；45 项 exact-v1 与 1 项官方说明均已完成相应 Evidence Review。逐身份闭合见 [`denominator-closure.tsv`](./_sources/denominator-closure.tsv)，恢复项审阅见 [`evidence-review.md`](./_sources/evidence-review.md)。

原滚动窗的 Books 判断已通过独立复核：30 项已按唯一 owner 合并写入机制正文，16 项由现有正文承载。原返修恢复的 7 项中，ForgeTrain、IntentCap、BigMoMo 与 Loop-Back Authority 四项完成新增写入，另外三项已有覆盖；精确输入见 [`books-queue.md`](./_sources/books-queue.md)。上述数量及验收只属于原报告。

自然日补查新增 11 个当窗材料家族：6 篇主类在原 12 类以外、但同批交叉刊列的首公开论文，2 份新发行制品的有效差额，以及 3 项重要修订。不能把前一份日报已处理的 375 篇主类 New 再计一次，也不能把 Cross 全当旧版本。新增证据主要约束三件事：工具可见性、人工批准和实际执行各有自己的边界；一个评价量尺去掉表面偏差后仍可能失去辨识真实质量差异的能力；低比特 KV 的收益偏向受驻留约束的负载，不等于逐 token 更快。补查均已完成相应原件审阅和独立终审，未新增 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| `SRC-OPENAI` | [Research Index](https://openai.com/research/index/) 与 [RSS](https://openai.com/news/rss.xml) 补查；RSS 的 Fyxer、Perplexity 两条当日客户案例均读核心说明，未入选 | 已检查 | 无；RSS 结论只涵盖实际条目 |
| `SRC-ANTHROPIC` | [Research](https://www.anthropic.com/research) 可见出版字段：09-09 后下一可见边界 09-15，Fable/Mythos 5.1 是窗外 | 已检查 | 无当窗可见研究发布 |
| `SRC-GOOGLE-AI` | [DeepMind Blog RSS](https://deepmind.google/blog/rss.xml) 与 [Google Research RSS](https://research.google/blog/rss/) 各 100 项均无当日命中；补开两个研究目录 | 已检查 | RSS 结论不外推至目录不可见材料 |
| `SRC-META-AI` | [Research](https://ai.meta.com/research/) / [Research Results](https://ai.meta.com/results/) 与当日受限官方域搜索，未确认新发布 | 受阻 | 无稳定日级材料枚举，不能由落地页或窄查询证明当日为零 |
| `SRC-QWEN` | [Qwen 研究入口](https://qwenlm.github.io/)、迁移目录日期线索；[v0.23.4 作者发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.4)与同版 npm 合并，旧预发布已处置部分不重评 | 已检查 | 1 项发行差额；目录辅助日期不等首次公开 |
| `SRC-DEEPSEEK` | [Research & News](https://www.deepseek.com/en/news/) 和 [V4.1-Flash 说明](https://www.deepseek.com/en/news/deepseek-v4-1-flash/)；09-10 公告与 09-14 04:00 UTC alias 生效区分，同一部署事件沿用旧行 | 已检查 | 无新增候选 |
| `SRC-MOONSHOT` | [平台 Blog](https://platform.kimi.com/blog)可见列表回到 2025；[Kimi CLI Releases](https://github.com/MoonshotAI/kimi-cli/releases) 跨 09-01 与 09-21；[Kimi Code 精确发行](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@0.43.0)与 npm 同版合并 | 已检查 | 1 项发行差额；不宣称完整组织枚举 |
| `SRC-TENCENT-HUNYUAN` | 原覆盖留档；增量补查按既有平台停止指令跳过动态 Research，不复访、不改道 | 受阻 | 无法用旧目录结论填补补窗；仅在平台重新允许官方原件访问后定点重开 |
| `SRC-ZAI` | [Research](https://www.zhipuai.cn/zh/research)、[正式发布说明](https://docs.z.ai/release-notes/new-released)及 [官方组织](https://github.com/zai-org)可见条目；研究页九月近邻到 09-10 | 已检查 | ZCode 09-14 工作记录非正式发行；不以目录辅助更新时间判材料发布 |
| `SRC-BYTEDANCE-SEED` | [Research](https://seed.bytedance.com/en/research) 与 [Publications](https://seed.bytedance.com/en/public_papers) 可见日期跨 09-01 到 09-19；[官方组织](https://github.com/ByteDance-Seed)补定位 | 已检查 | 可见范围内无论文字段落日 |
| `SRC-BAIDU-ERNIE` | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 六个可见文章日期跨 05-09 至 11-05；[已知官方仓库发布](https://github.com/PaddlePaddle/ERNIE/releases)无当日新制品线索 | 已检查 | 仅所列入口 |
| `SRC-XIAOMI-MIMO` | [MiMo](https://mimo.xiaomi.com/)可见卡片与 [XiaomiMiMo](https://github.com/XiaomiMiMo)；[MiMo-Code 发布](https://github.com/XiaomiMiMo/MiMo-Code/releases)可见日期跨 09-02 → 09-22 | 受阻 | MiMo 卡片无可核的稳定日级发布时间，不能定性为零 |
| `SRC-MINIMAX` | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog) 最近前条 08-13、后条 10-19；[Code Tech Blog](https://code.minimax.io/docs/techblog)九月可见条目为 09-19/22，补开官方组织 | 已检查 | 当日搜索只见第三方集成/配方，不是厂商新机制 |
| `SRC-ARXIV` | 原 09-15 公告与 45 篇审阅留档；新增核 [09-14 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-14) 的 12 类，以主题查 Cross/Replacement，375 个主类 New 已由原 09-14 日报处理。本页补 6 个同批主类外 New、3 个重要修订；另记录两份撤回，不使用为结论 | 已检查 | 见补查原始记录；非全学科召回、不复审旧 46 条 |

原滚动窗的题摘、exact-v1 HTML 及关闭身份保存在 [`_sources/`](./_sources/)；补窗入口、停止位置、去重与代表性排除见 [定点发现](../_sources/daily-20260915/DISCOVERY_20261121.md) 和 [补查记录](../_sources/daily-20260915/SUPPLEMENT_20261121.md)。按需注册的会议、基准、框架及协议没有本日独立触发；对既有候选只打开必要的作者原件，不扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek V4.1-Flash alias migration](https://www.deepseek.com/en/news/deepseek-v4-1-flash/) | 2026-09-14T12:00:00+08:00 | 旧模型名在不变请求接口下开始解析到新模型，说明 mutable alias 本身是部署状态而非模型身份；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [PDD（arXiv:2609.13161v1）](https://arxiv.org/html/2609.13161v1) | 2026-09-15T08:00:00+08:00 | 跨机房 KV 传输从阻塞依赖变成 relay decode 可遮蔽流水，并以 token-only handoff 转移控制权；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Self-Indexing Attention（arXiv:2609.13205v1）](https://arxiv.org/html/2609.13205v1) | 2026-09-15T08:00:00+08:00 | 同一 sign-magnitude 表示同时承担 prefill/decode 稀疏检索索引与外部压缩载体，改变“索引是额外 metadata”的假设；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Grouped Value Attention（arXiv:2609.13285v1）](https://arxiv.org/html/2609.13285v1) | 2026-09-15T08:00:00+08:00 | 把 content key 改为从 value 重构的派生状态，只单独缓存 positional key，改变 KV 的逻辑最小状态；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-KV-CACHE` [Ch19](../../../../books/part-02-model/19-kv-cache.md) |
| [VAMP（arXiv:2609.13537v1）](https://arxiv.org/html/2609.13537v1) | 2026-09-15T08:00:00+08:00 | MoE expert weights 与会话 KV 不再静态分区，运行时按未来工作成本重映射 HBM page；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [mKernel（arXiv:2609.13585v1）](https://arxiv.org/html/2609.13585v1) | 2026-09-15T08:00:00+08:00 | tile 级 compute/NVLink/RDMA pipeline 与自适应 SM 分权把跨节点通信带进同一 kernel execution contract；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Recoverability as a System Primitive（arXiv:2609.13672v1）](https://arxiv.org/html/2609.13672v1) | 2026-09-15T08:00:00+08:00 | checkpoint 存在不等于可恢复；起点、动作权限、证据与执行后验证必须共同提交；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Prefix Sharing Is a Sorting Problem（arXiv:2609.13692v1）](https://arxiv.org/html/2609.13692v1) | 2026-09-15T08:00:00+08:00 | 可交换 prompt blocks 的顺序本身成为 KV 复用控制量，global order 在三块以上可结构性次优；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Certifying Model Upgrades（arXiv:2609.13714v1）](https://arxiv.org/html/2609.13714v1) | 2026-09-15T08:00:00+08:00 | “未发现退化”不能替代 slice-wise non-inferiority；候选搜索与独立 paired certification 必须分离并保留 incumbent fallback；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Filter Metric is Safety-Critical（arXiv:2609.13866v1）](https://arxiv.org/html/2609.13866v1) | 2026-09-15T08:00:00+08:00 | GRPO 的 shaped score 若兼任 no-contrast filter，会把全失败组的 shaping 差异放大成 phantom advantage；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [AcquireBound（arXiv:2609.14744v1）](https://arxiv.org/html/2609.14744v1) | 2026-09-15T08:00:00+08:00 | 支付/创建成功不等于获得的资源可转为 authority，必须先 quarantine、解析实际 capability，再原子激活；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Fabrication After Tool Failure（arXiv:2609.14758v1）](https://arxiv.org/html/2609.14758v1) | 2026-09-15T08:00:00+08:00 | `status:ok` 但 payload 不可用会把 retrieval failure 伪装成可回答状态；工具协议需要显式失败语义而非只靠 prompt 忠诚；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [The Stochastic Deputy（arXiv:2609.14780v1）](https://arxiv.org/html/2609.14780v1) | 2026-09-15T08:00:00+08:00 | 让模型填写 tenant ID 即使服务端验证也会授予越权表达能力；scope 应从 tool schema 移除并由凭据在模型下方绑定；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-MULTI-TENANT` [Ch71](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md) |
| [Shared KV Caching for Replicated 27B Inference（arXiv:2609.15021v1）](https://arxiv.org/html/2609.15021v1) | 2026-09-15T08:00:00+08:00 | 跨副本共享 KV 的收益以 locality 为前提，正确性还依赖 allocator/page layout/CUDA stream ordering；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [How Lossless Is Lossless Speculative Decoding?（arXiv:2609.15504v1）](https://arxiv.org/html/2609.15504v1) | 2026-09-15T08:00:00+08:00 | 算法层 trajectory equivalence 会被有限精度执行破坏；downstream 分数未降不等于 speculative path “lossless”；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [BudgetBench（arXiv:2609.13149v1）](https://arxiv.org/html/2609.13149v1) | 2026-09-15T08:00:00+08:00 | 把 per-call token budget 变成 memory-strategy evaluation 的独立变量，并把 violation rate 纳入一等结果；2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [PEAT（arXiv:2609.13544v1）](https://arxiv.org/html/2609.13544v1) | 2026-09-15T08:00:00+08:00 | pseudo-error campaign 将 GPU kernel fault 绑定到算子、signature、传播位置与 task outcome；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [BOOST（arXiv:2609.13592v1）](https://arxiv.org/html/2609.13592v1) | 2026-09-15T08:00:00+08:00 | coherent heterogeneous memory 允许 weights/KV 从 HBM 与 host 并发取数，改变只靠冷热搬运的 tiering 假设；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [AttnFuse（arXiv:2609.13612v1）](https://arxiv.org/html/2609.13612v1) | 2026-09-15T08:00:00+08:00 | attention DSL 把 RoPE 等 pre-matmul transform、layout 与 GPU-specific fusion 编入同一 execution plan；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Identity Is More Than Recall（arXiv:2609.13637v1）](https://arxiv.org/html/2609.13637v1) | 2026-09-15T08:00:00+08:00 | persistent identity 不能只测 recall，必须绑定 profile revision/session lineage 并分测 enactment、resistance、persistence；2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [When Compliance Data Masquerades as Evaluation（arXiv:2609.13642v1）](https://arxiv.org/html/2609.13642v1) | 2026-09-15T08:00:00+08:00 | monitoring/compliance data 只有在 claim、exposure、domain、capture 与 comparator 对齐时才取得比较证据权限；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Do Not Restart（arXiv:2609.13800v1）](https://arxiv.org/html/2609.13800v1) | 2026-09-15T08:00:00+08:00 | stateful handoff 只补 residual work，并保留 accepted choices、effects、unfinished obligations 与 action set；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Persistent Memory Poisoning（arXiv:2609.13889v1）](https://arxiv.org/html/2609.13889v1) | 2026-09-15T08:00:00+08:00 | memory/skill write 可让攻击跨会话延迟触发，prompt-only defense 不能替代 write/read/effect provenance gate；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [FlowSeal（arXiv:2609.14003v1）](https://arxiv.org/html/2609.14003v1) | 2026-09-15T08:00:00+08:00 | 模型下方的 tool interceptor 传播 provenance/IFC label，并只通过显式 declassification 释放数据；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [When Tools Get in the Way（arXiv:2609.14157v1）](https://arxiv.org/html/2609.14157v1) | 2026-09-15T08:00:00+08:00 | 即便没有调用，无关工具的可见性也会改变 closed-answer 策略；tool catalog 是需 admission 的推理输入；2 + 2 + 2 = 6（Books 缺口触发深入审阅） | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [OpWeave（arXiv:2609.14237v1）](https://arxiv.org/html/2609.14237v1) | 2026-09-15T08:00:00+08:00 | serving disaggregation unit 从 model/stage 下沉到 operator，并分离 planner placement 与 runtime topology truth；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Flattening Every Memory Peak（arXiv:2609.14306v1）](https://arxiv.org/html/2609.14306v1) | 2026-09-15T08:00:00+08:00 | 长上下文 MoE training 必须分别约束 dispatch、vocab projection、checkpoint 与 optimizer 的峰值及组合顺序；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [InplaceKVCache（arXiv:2609.14507v1）](https://arxiv.org/html/2609.14507v1) | 2026-09-15T08:00:00+08:00 | 写入时固定 CPU/GPU physical region map，让 scheduler 选择访问位置而非事后搬迁；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Carryover Drafting（arXiv:2609.14717v1）](https://arxiv.org/html/2609.14717v1) | 2026-09-15T08:00:00+08:00 | 被拒 verifier states 可成为下一轮只读 proposal state，但不得越过 target commit frontier；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Pull（arXiv:2609.14773v1）](https://arxiv.org/html/2609.14773v1) | 2026-09-15T08:00:00+08:00 | working memory 以 deterministic directory 懒惰 materialize 原始 evidence，避免不可逆 summary 接管 source state；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [AgentKV（arXiv:2609.14872v1）](https://arxiv.org/html/2609.14872v1) | 2026-09-15T08:00:00+08:00 | think/act/tool phase 与未来 query mixture 进入 KV eviction identity，classifier 只提交 hint；2 + 3 + 3 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ActGuard（arXiv:2609.14987v1）](https://arxiv.org/html/2609.14987v1) | 2026-09-15T08:00:00+08:00 | local tool prior、evidence localization 与 verifier sanitization 组成 pre-execution sensor，但不接管 deterministic authorization；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Overflip（arXiv:2609.15013v1）](https://arxiv.org/html/2609.15013v1) | 2026-09-15T08:00:00+08:00 | benign repetition 可能让长输入 guardrail label 翻转，release matrix 需显式扫描 length × repetition；2 + 2 + 2 = 6（安全约束触发深入审阅） | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Hybrid-state Cache Recovery（arXiv:2609.15030v1）](https://arxiv.org/html/2609.15030v1) | 2026-09-15T08:00:00+08:00 | cache recovery 同时校验 token credit、strict-prefix hit、transfer/save completion 与 numerical path；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ETCInfer（arXiv:2609.15230v1）](https://arxiv.org/html/2609.15230v1) | 2026-09-15T08:00:00+08:00 | cooling setpoint、GPU frequency 与 microbatch 共同成为带 thermal dynamics 的 inference schedule；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [MAPS（arXiv:2609.15359v1）](https://arxiv.org/html/2609.15359v1) | 2026-09-15T08:00:00+08:00 | output-length upper bound 可与 prefill overlap 并驱动分层调度，但需持续与实际 progress 对账；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [When Tool Calls Succeed but Workflows Fail（arXiv:2609.15397v1）](https://arxiv.org/html/2609.15397v1) | 2026-09-15T08:00:00+08:00 | tool observation success 与 world effect commit 必须分离，并以 effect history 支持 reconciliation/rollback；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Can We Trust the Judges?（arXiv:2609.15561v1）](https://arxiv.org/html/2609.15561v1) | 2026-09-15T08:00:00+08:00 | 用受控 answer corruption 形成已知事实退化序列，检查 factuality metric 是否能追踪损坏；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Trillion-Parameter MoE in a Box（arXiv:2609.15636v1）](https://arxiv.org/html/2609.15636v1) | 2026-09-15T08:00:00+08:00 | MoE provisioning 必须分开 internal storage bandwidth 与 host-link bandwidth 的两个 knee；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [QCAR（arXiv:2609.13489v1）](https://arxiv.org/html/2609.13489v1) | 2026-09-15T08:00:00+08:00 | 把 fixed top-k 改为 query-conditioned retrieval depth，并用离线 saturation/cluster state 将在线选择约束为常数时间 proposal；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [ForgeTrain（arXiv:2609.13645v1）](https://arxiv.org/html/2609.13645v1) | 2026-09-15T08:00:00+08:00 | golden reference、冻结 Harness 与单调放宽的 equivalence chain 把 AI 生成训练引擎的优化权和验收权分离；3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Synthetic–Authentic RAG Evaluation（arXiv:2609.14579v1）](https://arxiv.org/html/2609.14579v1) | 2026-09-15T08:00:00+08:00 | synthetic 与 authentic query distribution 会选择不同的 retriever/latency 方案，RAG release contract 必须同时拥有两类 workload；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [IntentCap（arXiv:2609.14631v1）](https://arxiv.org/html/2609.14631v1) | 2026-09-15T08:00:00+08:00 | user/workflow/tool/runtime 按字段 owner 合成短时 capability lease，任何来源只可缩权，副作用前由 deterministic checker 提交；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [BigMoMo（arXiv:2609.14643v1）](https://arxiv.org/html/2609.14643v1) | 2026-09-15T08:00:00+08:00 | speculative verification window 成为 mobile MoE expert staging 的 bounded lookahead，但最终 router/verification authority 不变；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Loop-Back Authority（arXiv:2609.14767v1）](https://arxiv.org/html/2609.14767v1) | 2026-09-15T08:00:00+08:00 | manager 只有能独立验证时才应拥有 reject/revision authority；只能 opine 的层级会增加 hedging、成本与时延；3 + 2 + 3 = 8 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [DeepSeek-V4-Flash on AMD gfx90a（arXiv:2609.15627v1）](https://arxiv.org/html/2609.15627v1) | 2026-09-15T08:00:00+08:00 | mixed-precision fast path 要先过 component oracle 与 bounded semantic checks；不同 workload/protocol 的性能数字不得相乘或互除；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Qwen Code v0.23.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.4) | 2026-09-14 | Web Shell 从手工接力变为同一获批轮次正常结算后自动启动，取消有隔离处置；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 · Human-in-the-Loop](../../../../books/part-07-agent/81-workflow.md#human-in-the-loop) |
| [Kimi Code 0.43.0](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@0.43.0) | 2026-09-14 | 同一 MCP 目录可按 server 与模型能力决定 schema 是否顶层展示，默认保持内联，改变客户端兼容边界；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83 · Tool Description](../../../../books/part-07-agent/83-mcp.md#tool-description-是可执行的-discovery-interface) |
| [Is Bash All You Need?（arXiv:2609.11999v1）](https://arxiv.org/html/2609.11999v1) | 2026-09-14 | 同一 typed catalog 下程序化调用能省上下文但不统一提高任务分；一般执行与有限目录不能视为同一权限边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MCP` [Ch83 · 受限 Tool Program](../../../../books/part-07-agent/83-mcp.md#从静态-endpoint-到受限-tool-program) |
| [When Agent Metrics Measure Different Things（arXiv:2609.12017v1）](https://arxiv.org/html/2609.12017v1) | 2026-09-14 | 量化展示豁免门、生命周期延迟及压缩单次节省各自更换了分母或测量对象；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Measurement Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#measurement-identity-必须允许别人重构同一个判断) |
| [TraceJudgeBench（arXiv:2609.12439v1）](https://arxiv.org/html/2609.12439v1) | 2026-09-14 | 减少表面风格偏好可能把中等真实质量差也判为平局；等价、软差、实差须分别验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Sensitivity 与 Invariance](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#action-control-需要-sensitivity-与-invariance-双臂证据) |
| [NovaFabric（arXiv:2609.12582v1）](https://arxiv.org/html/2609.12582v1) | 2026-09-14 | 签名的运行记录、模型离线回放、工具离线与任务结束必须独立出证据；局部实验有明确反例；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 · Durable Execution 与 Replay](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay) |
| [STAG（arXiv:2609.12663v1）](https://arxiv.org/html/2609.12663v1) | 2026-09-14 | 在音频 MLLM 中，生成 token 的时域位置吻合与频带删除后模型行为依赖是两种证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部归因评测补证，不改多模态表示主干 |
| [MP-Bench（arXiv:2609.13076v1）](https://arxiv.org/html/2609.13076v1) | 2026-09-14 | 多人语音中「该不该发言」与「发言听起来自然」分账，oracle speaker labels 定位关键身份条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多人语音验证切片，不另建架构分支 |
| [UltraQuant（arXiv:2606.20474v3）](https://arxiv.org/html/2606.20474v3) | 2026-09-14 | 重要修订：新增有滚动 TTFT 准入反馈的生产衍生 trace replay，分解 KV 驻留与 kernel 代价；不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · Quantization Objective](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) |
| [LatentMD（arXiv:2609.06993v2）](https://arxiv.org/html/2609.06993v2) | 2026-09-14 | 重要修订：把模型少自发包裹与真正少边界失败分开，并验证真实下游消费者；不重复评分（未发现旧有效评分） | 深入完成 | 仅报告：限定评测与解析消费者，不改 Books |
| [SaFeR-Steer（arXiv:2604.16358v3）](https://arxiv.org/html/2604.16358v3) | 2026-09-14 | 重要修订：加外部多轮评价及全轨迹失败敏感量尺，原先前缀分数不替代真实多轮结论；不重复评分 | 深入完成 | 仅报告：新增防御质量评价，未验证通用发布安全 |

## 4. 证据与知识整合

### [DeepSeek V4.1-Flash alias migration](https://www.deepseek.com/en/news/deepseek-v4-1-flash/)

官方说明在 9 月 10 日发布，但明确规定 9 月 14 日 04:00 UTC 起，`deepseek-v4-pro` 请求开始路由到 V4.1-Flash；该生效事件落入本窗。它只证明 API alias 的解析目标与价格/兼容行为改变，未披露内部迁移机制，也不能用伙伴评价证明模型普遍更优。第 59 章已经把 mutable alias 与 immutable ModelVersion 分开，并要求部署时解析、固化 digest/revision 与保留 rollback target，故无需重复写入。

### [PDD（arXiv:2609.13161v1）](https://arxiv.org/html/2609.13161v1)

exact-v1 §3 将跨机房 PD 拆成 Prefill、同机房 Relay Decode 与远端 Main Decode：RLD 用本地 RDMA 立即接管首批 decode，与 WAN KV 传输重叠；MD 收到 KV 后只接收 RLD 产生的 token IDs，以 Extend-Decode 重算增量 KV 并接管。§4 的收益绑定 H100/H200、作者网络与长输入/短输出 agent workload，BCR 不能外推任意价格与 SLO。Books 增量应放在 Ch55 的 PD 数据流之后：把 relay 定义为临时 authority、handoff 绑定 KV/token boundary 与重复输出防护；WAN 不经济或输出较长时保留同机房 PD。

### [Self-Indexing Attention（arXiv:2609.13205v1）](https://arxiv.org/html/2609.13205v1)

exact-v1 的 Shared Transform-Domain Representation 与 System Implementation 表明，key signs 同时作为 1-bit 检索索引和压缩表示的一部分，prefill/decode 共用同一 token identity；sign-magnitude cache 仍保存 magnitude，外部 compressor 也须兼容同一 transform。LongBench/RULER 与 operator speedup 只覆盖作者密度、模型、GPU 与 kernel，不证明 5% density 普遍近似 dense。Ch45 应补入“索引与压缩 representation 共享 identity”分支：transform、sign index、magnitude codec、RoPE 顺序、selector 与 kernel 任一变化都使缓存失效；检索置信不足回退 FullKV。

### [Grouped Value Attention（arXiv:2609.13285v1）](https://arxiv.org/html/2609.13285v1)

exact-v1 §3 把 content key 定义为 grouped value 的线性映射，并把映射吸收到 query；位置语义由独立的小型 RoPE key channel 保存。§4–6 只在 350M、30B tokens、作者配置上接近 GQA，end-to-end decode kernel 尚未完成，因此 45–47% persistent scalar reduction 不能写成吞吐收益。Ch19 应把 KV 的逻辑状态从固定 `K+V` 扩展为“可从另一缓存状态重构的 content key + 不可省略的 position key”，并保留 GQA/MQA 作为无需重训和专用 kernel 的旧路径。

### [VAMP（arXiv:2609.13537v1）](https://arxiv.org/html/2609.13537v1)

exact-v1 §III–V 指出 multi-turn MoE serving 会在 KV pool 饱和后产生 prefix-cache cliff；VAMP 在 expert staging、prefix eviction 与 request preemption 间估计未来工作，以 CUDA VMM page remap 把有界 expert region 改作 KV capacity。§VI 的 23.6× TTFT-p90 与 +31.1% TPOT 是 Qwen3-Next-80B、作者 H100/H200 和记录 workload 的一组取舍。Ch54 应加入 typed HBM repartition controller：KV、expert、workspace 仍有不同 owner；决策同时记录 re-prefill、PCIe expert load、TTFT/TPOT SLO，预测不可靠或 interconnect 无法隐藏搬运时回退静态分区。

### [mKernel（arXiv:2609.13585v1）](https://arxiv.org/html/2609.13585v1)

exact-v1 §3–5 用 persistent kernel 将 SM 分成 compute/communication roles，按 tile 逐级经过 GPU、NVLink 与 RDMA，并由 on-GPU controller 随 shape 调整分区；五种 TP/EP/SP kernel 的结果绑定两个 16×H200 集群与所测网络。Ch49 已经明确：通信下沉 kernel 后，backend、issuer granularity、chunk、SM allocation 与同步共同构成 execution contract，且 tile、persistent kernel、RDMA 与回退边界均已承载。该论文作为新的受限实现证据，不再扩写正文。

### [Recoverability as a System Primitive（arXiv:2609.13672v1）](https://arxiv.org/html/2609.13672v1)

exact-v1 §3–5 把 recovery point、允许的 recovery action、支持证据、enactment 与 independent check 分成不同责任；§6 的 deterministic/paired file challenges 证明“最终完成”可掩盖不允许的起点。它没有覆盖开放网络、并发外部副作用或完整生产 trust model。Ch81 已有 Context/Environment 联合 checkpoint、effect ledger、policy graph 变更后重新 admission、resume evidence 与 independent verifier，已承载相同长期命题，无需重复加入论文术语。

### [Prefix Sharing Is a Sorting Problem（arXiv:2609.13692v1）](https://arxiv.org/html/2609.13692v1)

exact-v1 §2–6 证明当请求由三个以上可交换 blocks 组成时，单一 global order 可渐近次优；request hierarchy 决定每个 block 的 canonical placement。§7–8 在 BEIR traces 上还显示 cache capacity 与有限 reorder window 可互换，但语义不可交换的 system/tool blocks不能因此移动。Ch45 应在 exact prefix identity 之后增加“布局优化必须受语义偏序约束”：scheduler 可在可交换集合内按请求层次排序，同时把 composition order 纳入 cache identity；约束不足时回退固定 order。

### [Certifying Model Upgrades（arXiv:2609.13714v1）](https://arxiv.org/html/2609.13714v1)

exact-v1 §3 把 development candidate search 与冻结候选的独立 paired non-inferiority test 分开，任一关键 slice 不能认证就返回原 incumbent；§5 的模拟展示 no-detected-harm gate 与 certification 的行为差异，但 public digits study 因功效不足始终回退，作者明确未证明 foundation model 收益。Ch66 应把 release gate 从“平均分+未检出退化”推进为 prespecified slice tolerance、paired evidence、candidate-search multiplicity 与 exact incumbent fallback；代价是 slice 增多会降低 power，而不是用 Bonferroni 机械惩罚 slice 数。

### [The Filter Metric is Safety-Critical（arXiv:2609.13866v1）](https://arxiv.org/html/2609.13866v1)

exact-v1 §3–9 隔离了 metric–predicate mismatch：用 shaped score 判断 group 是否有对比，会让 all-fail group 的 shaping spread 通过过滤，再被标准差归一化放大；只改 verl/DAPO filter metric 的对照复现了 collapse 方向。结果限于 GSM8K/MATH、Qwen2.5 1.5B/7B、LoRA、短训练与披露 shaping。Ch33 应明确区分 `task outcome`、`training reward` 与 `sampling/filter predicate` 三种状态所有权；composite reward 可训练 policy，但 no-contrast filter 应使用不受 shaping 项影响的 task outcome，条件不满足时关闭动态过滤。

### [AcquireBound（arXiv:2609.14744v1）](https://arxiv.org/html/2609.14744v1)

exact-v1 §4–6 把 acquisition result 放入 quarantine，经 authenticated provider evidence 与 versioned resolver 得到 capability manifest，再以 typed resource–capability hypergraph 检查 relational envelope 后原子激活；effect permit 在提交点再次验证和消费。§7–10 的形式性质与 staged MCP/Docker cases 只在明确 assumptions、fixture 与 observation boundary 内成立。Ch72 应补“post-fulfillment activation gap”：payment/OAuth/creation success 不能授予 runtime authority；resolver/epoch/provenance 不完整时资源保持隔离，旧的静态 allowlist 在不产生新 authority 的短任务仍成立。

### [Fabrication After Tool Failure（arXiv:2609.14758v1）](https://arxiv.org/html/2609.14758v1)

exact-v1 §3–6 在强制 tool call 且 payload 必然不可用的 1,024 个受控条目上发现：显式 `status:error` 与“`status:ok` 但 redacted/stale/empty”触发完全不同的虚构率；要求先声明 `retrieval_status` 在作者条件下显著降低不诚实输出。它不证明正则 detector 等价于事实验证，也未覆盖开放工具链。Ch78 应将 tool response 定义为 `transport status + semantic usability + provenance`；payload 不可用必须成为 typed failure 并阻断事实提交，prompt 句子只作兼容 fallback。

### [The Stochastic Deputy（arXiv:2609.14780v1）](https://arxiv.org/html/2609.14780v1)

exact-v1 §3–5 的核心不是“加强 tenant_id 校验”，而是模型不应拥有表达任意 tenant scope 的接口：从 MCP schema 移除 tenant 参数，把 scope 绑定可信 credential 并在工具下方执行。§8 同时暴露 writable scope forgery、query-planner cliff 与索引依赖。Ch71 已明确不能信任用户/Agent 提交 tenant label，identity translation 必须由可信控制面完成，并覆盖 cache、credential 与共享状态；现有正文已承载这条机制及性能代价，无需重复扩写。

### [Shared KV Caching for Replicated 27B Inference（arXiv:2609.15021v1）](https://arxiv.org/html/2609.15021v1)

exact-v1 §3 把 packed-page compatibility、CUDA stream dependency、allocator pinning 与 layered validation 都列为 correctness gate；§5 显示只有跨 replica、长 prefix 且 locality 丢失时收益显著，固定 placement 几乎无收益。性能数字只属于两个单 H100 27B vLLM replicas、256 GiB host pool、作者长度/并发。Ch45 应补入 shared-cache commit protocol：producer stream completion、page/layout/version、consumer visibility 与 request placement 必须联合验证；不能证明时回退本地 KV 或重算。

### [How Lossless Is Lossless Speculative Decoding?（arXiv:2609.15504v1）](https://arxiv.org/html/2609.15504v1)

exact-v1 §3–5 独立复现 Orthrus：BF16 下 exact trajectory match 约 43–45%，FP32 才在所测 prompts 全匹配；同时 downstream harness 未见系统退化。它证明“相同任务分数”和“逐 token trajectory equivalence”是不同合同，不证明 FP32 在任意硬件/并发都完全相同。Ch48 应把 lossless 定义绑定 logits/acceptance arithmetic、dtype、kernel 与 deterministic execution；若产品只需质量非劣，另立 statistical-quality contract，不能继续称 exact。

### [BudgetBench（arXiv:2609.13149v1）](https://arxiv.org/html/2609.13149v1)

§2/§4/§6/§7/§9 支持把 per-call token budget 作为 memory strategy 的独立评价变量，同时记录质量、预算利用、延迟和 violation rate。三个 pilot 能证明单预算会隐藏非单调曲线，不能给出策略最终排序；早期 tokenizer approximation 的违规行只作诊断。Ch66 需要把这一变量接到 resource-constrained evaluation，而 exact tokenization 不可用时回退 full-context baseline。

### [PEAT（arXiv:2609.13544v1）](https://arxiv.org/html/2609.13544v1)

§IV–V 支持把 pseudo-error 绑定注入算子、错误 signature、传播位置和 task outcome；V100/MI250 与所测 workloads 不证明生产 fault prevalence 或跨架构阈值。Ch66 已在“数值 Fault 要沿 Layer、Operation、Token 与 Task 观察传播”完整承载该命题，因此只保留受限证据。

### [BOOST（arXiv:2609.13592v1）](https://arxiv.org/html/2609.13592v1)

§3–6 支持在 coherent heterogeneous memory 上让 HBM 与 host 访问并发，改变仅按冷热搬运的 tiering 选择。作者数字绑定 Grace Hopper、vLLM、静态 weights/KV 与披露 batch；Ch54 应加入 overlap-aware branch，平台不支持 coherence 或 contention 超界时回退显式迁移/固定驻留。

### [AttnFuse（arXiv:2609.13612v1）](https://arxiv.org/html/2609.13612v1)

§3–6 与 §9.1 支持 attention DSL 把 RoPE 等 pre-matmul transform、layout、tile 和 GPU fusion 编入同一 plan，并显示 fusion crossover 依架构而变。RTX3090/H100、Llama3-8B 与作者 pattern 不代表端到端 serving；Ch49 已有 transform/fusion/backend identity 与 fallback，不重复扩写。

### [Identity Is More Than Recall（arXiv:2609.13637v1）](https://arxiv.org/html/2609.13637v1)

§2–4/§6 支持把 persistent identity 拆成 recall、composition、enactment、resistance、persistence，并绑定 profile revision 与 session lineage。16 synthetic profiles、32 probes、3 configurations、1,536 responses 受 single sample 和 judge sensitivity 限制；Ch66 只吸收 evaluation-object 边界，不采用真实用户长期稳定性结论。

### [When Compliance Data Masquerades as Evaluation（arXiv:2609.13642v1）](https://arxiv.org/html/2609.13642v1)

§IV–VII 说明 monitoring/compliance data 只有在 claim、exposure、domain、capture 与 comparator 对齐时才支持比较。它主要提供测量合同和 automated-driving case，没有 foundation-model causal benchmark；Ch66 已由 Evaluation Identity、Measurement Identity 与 Evidence Chain 承载该权限边界。

### [Do Not Restart（arXiv:2609.13800v1）](https://arxiv.org/html/2609.13800v1)

§3–4 支持 handoff 保存 accepted choices、已发生 effects、未完成 obligations 与受限 action set，使接手者只补 residual work。五个环境与两个 same-provider pairs 未覆盖开放网络/并发副作用；Ch81 的 checkpoint、effect ledger、resume evidence、action binding 与 independent verifier 已覆盖。

### [Persistent Memory Poisoning（arXiv:2609.13889v1）](https://arxiv.org/html/2609.13889v1)

§3–4 支持恶意内容写入 memory/skill 后延迟触发，并显示 prompt-only defense 在持久写入之后能力有限。OpenClaw/Claude Code 与作者 triggers 不给出开放世界攻击率；Ch72 已要求 write 保存 origin/trust/taint/policy generation，read/effect 前重验与 quarantine。

### [FlowSeal（arXiv:2609.14003v1）](https://arxiv.org/html/2609.14003v1)

§V–IX 支持在模型下方的 tool interceptor 传播 provenance/IFC labels，并由显式 declassification 释放信息；三 benchmarks、八 attacks 和 live MCP 仍依赖标签与 interceptor coverage。Ch72 已有 value-bound authority、label propagation、sink policy 与 deterministic commit，故不再新增一份同义控制链。

### [When Tools Get in the Way（arXiv:2609.14157v1）](https://arxiv.org/html/2609.14157v1)

§3–6 在 500 query pairs、10 domains、6 LLMs 中观察到：仅暴露无关工具就可能降低 closed-answer correctness，即使工具没有被调用。模型/工具配置限制外推；Ch78 应把 tool catalog 视为需 scope-aware admission 的 inference input，漏掉必要工具时允许显式扩权或重试。

### [OpWeave（arXiv:2609.14237v1）](https://arxiv.org/html/2609.14237v1)

§3–7 支持把 heterogeneous serving 的 disaggregation unit 下沉至 operator，并分开 planner placement 与 runtime topology/state-transfer truth。vLLM、作者集群和 cost model 不证明任意网络或生产尾延迟；Ch56 应在 operator-DAG 弹性后加入该分支，成本/拓扑失真时回退 stage/model placement。

### [Flattening Every Memory Peak（arXiv:2609.14306v1）](https://arxiv.org/html/2609.14306v1)

§2–4/§7 及附录支持分别约束 expert dispatch、vocab projection、checkpoint boundary、optimizer state 四类 memory peak，再用 bounded streaming schedules 组合。收益绑定模型、parallel layout 与 hardware，组合还增加 host traffic、recompute 与 ordering；Ch36 应吸收“峰值 owner 不能被 steady state 替代”的长期机制。

### [InplaceKVCache（arXiv:2609.14507v1）](https://arxiv.org/html/2609.14507v1)

§3–7/§9 支持在写入时把 CPU/GPU residency 固化为 four-region physical layout，使 scheduler 选择消费位置而非事后搬迁。三 MoE、A100/V100、32 GB 与最高 1M aggregate context 不证明通用 portability；Ch54 应绑定 logical identity 与 region map，不兼容时回退迁移式 tiering。

### [Carryover Drafting（arXiv:2609.14717v1）](https://arxiv.org/html/2609.14717v1)

§2–6 支持把被拒 verifier hidden states 转为下一轮仅供 proposal 的临时 drafter KV，并保持 target commit frontier。作者两 target/drafters 与 vLLM 加速不外推任意 workload；Ch48 应明确 rejection 后可复用 state 与 committed token/KV 分离，漂移时丢弃临时状态。

### [Pull（arXiv:2609.14773v1）](https://arxiv.org/html/2609.14773v1)

§3–6 支持以 deterministic metadata directory 懒惰 materialize working memory，保留原始 evidence 而非提交不可逆 summary。LoCoEval/BEAM1M 受 selector、missing evidence 与 judge 限制；Ch77 应把它放在 Raw/Summary Visibility 后，路由不确定时回退直接 evidence retrieval。

### [AgentKV（arXiv:2609.14872v1）](https://arxiv.org/html/2609.14872v1)

§3–4 与 Limitations 支持按 think/act/tool phase 建立 query buffer，并把 phase-aware future query mixture 用作 eviction hint。两个模型、六域、三 budgets 不证明 phase classifier 稳定；Ch45 应让 exact KV owner 保留 identity 与 conservative/LRU fallback。

### [ActGuard（arXiv:2609.14987v1）](https://arxiv.org/html/2609.14987v1)

§3–4 与附录支持 local tool prior、evidence localization、verifier sanitization 的 pre-execution sensor。AgentDyn/AgentDojo 不关闭 adaptive attacks，且新增 trusted component/latency；Ch72 已把 model prediction 放在 deterministic IAM/schema/policy/approval 之前并在执行后 reconcile，故判已有覆盖。

### [Overflip（arXiv:2609.15013v1）](https://arxiv.org/html/2609.15013v1)

§3–6 在 9 个 guardrails、100 prompts 中观察到 5 个会因 benign repetition 在 2.6k–9.4k tokens 首次翻转，说明短输入 verdict 不是稳定属性。结果非普遍定律且 attention dispersion 不是完整因果证明；Ch72 应增加 length × repetition release slice，超界时回退外置 policy/abstain/人工审批。

### [Hybrid-state Cache Recovery（arXiv:2609.15030v1）](https://arxiv.org/html/2609.15030v1)

§2–6 支持恢复时联合校验 scheduler token credit、strict-prefix lookup、transfer/save completion 与 numerical path；cache hit 不等于同一可继续状态。GLM-5.3-Flash NVFP4、vLLM+LMCache、TP4 和串行 tests 未覆盖并发与容量；Ch45 应在失败时要求 full-prefix recompute。

### [ETCInfer（arXiv:2609.15230v1）](https://arxiv.org/html/2609.15230v1)

§III–VII 支持把 cooling setpoint、GPU frequency 与 microbatch 联合为带 thermal dynamics 的 schedule。作者 energy/throttling/SLO 数字主要来自 simulation 与有限 validation，依赖 facility/GPU calibration；Ch56 应让统一 scheduler 持有 SLO slack，模型漂移时回退固定 cooling/DVFS 和保守 admission。

### [MAPS（arXiv:2609.15359v1）](https://arxiv.org/html/2609.15359v1)

§3–5 支持把 speculative output-length prediction 与 prefill overlap，并用 calibrated upper bound 驱动 global/local scheduling。两个 workloads/LLMs 不证明漂移下稳定；Ch56 已有 output-length uncertainty、future reservation、hierarchical scheduling 和 predicted/observed progress reconciliation，因此只保留案例。

### [When Tool Calls Succeed but Workflows Fail（arXiv:2609.15397v1）](https://arxiv.org/html/2609.15397v1)

§2–5 区分 world events 与 observations，列出八类 agent-tool boundary anomaly，并用 98,291 个 MCP tools 的 survey 说明 transaction annotations 缺口。Survey 不证明 black-box tool 已具备语义；Ch81 应把 effect history、idempotency、reconciliation、rollback/compensation 放在 durable execution 与 retry 之间，缺少 receipt 时 fail closed。

### [Can We Trust the Judges?（arXiv:2609.15561v1）](https://arxiv.org/html/2609.15561v1)

§3–6 用受控 answer corruption 构造已知事实退化序列，检查 factuality metric 是否随损坏变化。Perturbation validity、数据集、模型与 pipeline 仍受 learned judge 影响；Ch66 已有 clean/noisy twin、transformation stability 与 sensor-not-truth 边界，因此不重复正文。

### [Trillion-Parameter MoE in a Box（arXiv:2609.15636v1）](https://arxiv.org/html/2609.15636v1)

§II–IV 支持把 HBM/DRAM/high-bandwidth flash provisioning 拆成 internal storage bandwidth 与 host-link bandwidth 两个 knee。两 trillion-parameter MoE 的分析、一个 routing trace 与 agent traces 主要是 modeled evidence；Ch54 应吸收双 knee 决策，条件不满足时回退 DRAM/host offload 或更小 resident model。

### [QCAR（arXiv:2609.13489v1）](https://arxiv.org/html/2609.13489v1)

exact-v1 §3～§5 把固定 top-k 的 over/under-retrieval 压力改写为 query-conditioned retrieval budget：离线从 NDCG-k curve 求 per-query saturation，再将 query cluster 映射为保守 depth，在线 controller 只提交查多少的 proposal。法律查询数据、相关性标签、embedding/cluster 稳定性和约 6,820 条清洗 query 限定了证据，摘要所述 F1/token 收益不能外推其他域。Ch76 已有 bounded query policy、budget、revision identity 与 fixed-retriever fallback，故无需重复写入。

### [ForgeTrain（arXiv:2609.13645v1）](https://arxiv.org/html/2609.13645v1)

exact-v1 §3.1～§3.4 以 golden reference 和冻结 Harness 捕获 activation、gradient、optimizer、loss-scaling 与 collective anchors，先要求 bit-for-bit，再经真实训练 Gate 单调放宽到 trajectory/downstream parity；优化 agent 无权改验收脚本或让失败探索进入下一 baseline。§4 的七个 H100/Ascend 设置与三个长程 engine 支持 4.7%～33.2% MFU 的作者条件，不证明任意 AI 生成框架或 training-quality parity 等于数值等价。Ch36 应吸收“AI-generated execution plan 的 oracle/优化权分离”；reference 不可信或无法承担长程重验时仍回退成熟通用框架。

### [Synthetic–Authentic RAG Evaluation（arXiv:2609.14579v1）](https://arxiv.org/html/2609.14579v1)

exact-v1 §3～§5 比较 1,851 个 synthetic queries 与 322 个学生 survey queries，展示长度、intent/source concentration 与 off-corpus/evaluability 差异会让 synthetic-optimal 的 hybrid retriever 在真实短 query 中付出最高约 8× latency。该单一大学系统和 survey 不是生产流量，也不证明 sparse retrieval 普遍无益。Ch66 已要求 Evaluation Identity 绑定 workload/traffic distribution、slice、environment 与 latency/cost，并禁止 synthetic evidence 替代 production distribution，因此只保留为受限佐证。

### [IntentCap（arXiv:2609.14631v1）](https://arxiv.org/html/2609.14631v1)

exact-v1 §1～§3 将 task intent 与 context source trust 变成 field-level capability composition：user、workflow、tool schema 与 runtime environment 各自拥有字段，所有输入只可 monotonic narrowing；LLM 生成短时 lease 后，deterministic checker 在 side effect 前裁决，并由 tool/OS policy 执行。初步实验只覆盖论文的 tool、execution、placement、delegation cases，checker 和字段配置本身成为可信面。Ch72 应补入多来源能力合成和 lease 生命周期；合成不可靠时回退静态最小权限、显式审批和短会话隔离。

### [BigMoMo（arXiv:2609.14643v1）](https://arxiv.org/html/2609.14643v1)

exact-v1 §3～§5 将 speculative decoding 的 multi-token window 用作 storage-backed MoE 的 bounded lookahead：runtime 依据 acceptance、routing impact 与 movement cost筛 staging proposal，按 co-load pattern 重排 flash layout，并批量执行 ready experts；router 与 target verification 仍拥有真实选择/提交权。四个 MoE、五个 benchmark、两个 mobile platform 中 4.83×/1.82× 是作者 workload 结果，不证明任意 flash/NPU 或 thermal SLO。Ch54 应把 speculation 作为 expert movement 的新时序信号；locality/acceptance 不足时回退 on-demand load 或小型 resident model。

### [Loop-Back Authority（arXiv:2609.14767v1）](https://arxiv.org/html/2609.14767v1)

exact-v1 §3 只改变 manager 的 reject/revision link，保持五个 agents、角色、prompt、tools、models 与 data 不变；§4 的 43 paired products/86 runs 显示在该开放式 BI 任务中 flat utility/clarity 更高，而 hierarchy 多用 51.5% tokens、40.5% generation cost、20.2% total cost 并慢 34.3%。单任务、模型 judge 与 loop-count 相关性不允许外推所有团队。Ch82 应将 verifier strength 设为 hierarchy admission 条件：supervisor 不能独立核验时保留 flat fallback；有可执行 verifier、合规审批或可检查答案时层级仍成立。

### [DeepSeek-V4-Flash on AMD gfx90a（arXiv:2609.15627v1）](https://arxiv.org/html/2609.15627v1)

exact-v1 §5 将错误 W2 permutation 的早期约 60 tok/s 路径明确判无效，§8～§10 再把 TP8 native-AR、prefill、HTTP、speculation 与独立 ABBA 协议分开。MI250/SGLang 条件下 C1/C32/C64 resident decode 为 87.60/1044.32/1334.24 tok/s；3.60×、10.32% 与 1.54% 来自不同实验，不能相乘。component equality 和 bounded semantic checks 不证明 universal numerical equivalence，dynamic batching、cold-shape compilation 与 million-token occupancy 未闭合。Ch49 已有 execution-plan identity、oracle/differential checks、fast-path admission 与 fallback，故作为窄硬件案例保留，不新增正文。

### False-negative audit 总结

恢复性口径检查先发现，初版把“Books 已有相近原则”误当成“材料没有新增贡献”，恢复 24 项；随后独立复核又定位到 13 个首句解析错误，其中 7 项在修复完整摘要后恢复。因此受影响的 315 项完整题摘最终保留 45、关闭 270，共有 31 项来自 false-negative repair。更完整的证据定位与不证明事项见 [`evidence-review.md`](./_sources/evidence-review.md)。作者侧比较后，19 项形成应进入现有论证的长期增量，12 项是新增受限证据但现有正文已经完整承载机制；精确正文输入与现有覆盖锚点见 [`books-queue.md`](./_sources/books-queue.md)。已有覆盖项没有重复追加，全部整合项均由 writer 阅读相邻正文后嵌入旧约束 → 新机制 → 代价/失败/回退链路。

`arXiv:2609.13285` 的官方 version history 还修正了一项 checkpoint 误读：v1 首次公开属于本窗；v2 提交时间为 `2026-09-15T23:00:18+08:00`，已经晚于本窗终点。因此本日报采用并评分 exact-v1；v2 不能倒灌为本窗 revision，也没有进行无关的新旧版本比较。

### [Qwen Code v0.23.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.4)

只审本次稳定制品的 Web Shell 结算差额。[v0.23.3 Goal 文档](https://github.com/QwenLM/qwen-code/blob/v0.23.3/docs/users/features/goals.md)仅交给这类客户端手工设定；[v0.23.4 文档](https://github.com/QwenLM/qwen-code/blob/v0.23.4/docs/users/features/goals.md)和 [ACP Session 实现](https://github.com/QwenLM/qwen-code/blob/v0.23.4/packages/cli/src/acp-integration/session/Session.ts#L5395)显示，附着交互客户端的提案经人确认后，只有仍持有该轮且正常收口才消费 pending 批准；若取消与持久化交叠，先尝试暂停，失败则在本会话暂扣自动执行。旧目标版本改变须重新审，自动轮和不具备相应能力的客户端仍手工接力。区别是审批到启动的时序，不是新权限，也不证明跨进程崩溃恢复、外部 effect exactly-once 或生产可靠性。Ch81 已要求审批绑定具体变更与版本、变化后重审；该版本提供实例，不改 Books。既有 Goal 活动预算与 Hook 单位差额不重审。

### [Kimi Code 0.43.0](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@0.43.0)

精确 [0.42.0 对照](https://github.com/MoonshotAI/kimi-code/blob/6954d2c8bf94a5c7fc29cc6ae35b15d042cc4dcb/apps/kimi-code/CHANGELOG.md)与 [0.43.0 Changelog](https://github.com/MoonshotAI/kimi-code/blob/ffa94fae854dedf594919acbea280d98cbe8e14e/apps/kimi-code/CHANGELOG.md)，再核 [MCP 文档](https://github.com/MoonshotAI/kimi-code/blob/ffa94fae854dedf594919acbea280d98cbe8e14e/docs/en/customization/mcp.md#loading-tools-on-demand)及 #3667 对应提交。新版本把发现层区分为内联工具与按需加载：标记由 server 配置表达，只有实验路径开启且模型支持消息级工具声明时才生效，索引先曝光、同轮可加载完整 schema；否则保持内联。官方服务等的能力声明与 MCP 工具本身的真实授权不同；未核线上效果、端到端延迟和任意客户端兼容。Ch83 已分开目录发现、授权及实际调用，不另写。关闭会话时钟及取消旧数值上限是此制品的预算版本事实，不作为另一新机制或另一评分。

### [Is Bash All You Need?（arXiv:2609.11999v1）](https://arxiv.org/html/2609.11999v1)

exact-v1 §3–4、表 1 和 §5.6 表 6：Opus-4.8、GPT-5.5 对 174 个 TheAgentCompany 和 480 个 APEX-Agents 任务比较五种工具界面。受限工具程序与直接调用使用同一类工具目录，前者成对减少输入与缓存读 token，但不同任务/模型上的质量收益不一致；一般执行在作者场景分数较高，却有更广动作面，且两套 benchmark 的评分器和可用功能不同。没有权限等价、安全审计、端到端真实部署验证，列表价格估算也不是账单。Ch83 已分开组合表达、受限目录及 effect-time 权限；仅采用给定目录内组合可省上下文的局部对照，不将综合分当作放宽权限的依据。

### [When Agent Metrics Measure Different Things（arXiv:2609.12017v1）](https://arxiv.org/html/2609.12017v1)

exact-v1 §4–7、9，表 2/4/6：139 项历史路由里 27 个失败与零 gate failure 可同时成立，因为 gate 豁免了已知缺口；8,843 次尝试里 448 条无时长，121 条遗弃标签值达整数上限，全量记录的尾分位与服务端完成分组不测同类时间。单条 25-turn 历史 compaction pilot，后续一次的输入下降 94.39%，把触发调用计入则两次合计下降 46.54%，两段时长算术和反增；两次计数不是完整轨迹、计费或 wall time。审计重算与独立算术实现是一种口径验证，不是历史 provider 全链复现。Ch66 已要求基线、指标构念、原始支持与分母可重构；这个病例不另入书。

### [TraceJudgeBench（arXiv:2609.12439v1）](https://arxiv.org/html/2609.12439v1)

exact-v1 §3–5.6、Limitations 与附录 B/E：在 HotpotQA 及独立的 50 对 FinQA 中，将呈现线索与人工验过的真实支持链质量差分开。对等内容与软差平局可能合适，但同一正确答案的中等证据缺口有可辨别优劣；随着去表面偏好提示增强，部分 judge 在压力端点之前已把中等差异判平。分离判断并保留支持链特征可在该评价上恢复分辨力，增加预处理与判断成本；不能推广为所有表面线索均无用、真实工作流无偏或任一 judge 绝对可靠。Ch66 的同任务等价不变性与有效扰动敏感性双臂承载这一结论，表面去偏与分辨力不可互相代签。

### [NovaFabric（arXiv:2609.12582v1）](https://arxiv.org/html/2609.12582v1)

exact-v1 §3.7、4.3 表 7、4.11 与限制：封存 capsule 可以为已记录证据提供可验证身份，却不证明全量捕获。10 个作者场景在 mocked 模式均未观察到在线模型回调，300 秒内只有 2 个 workload 结束；其余遇到的工具 I/O 不在模型替代的范围。没有证据证明离线网络、完整重放或第三方审计就绪；作者亦区分规定的可导出验证与实际评测。额外封存、校验与 capture 缺项均须记账。Ch81 明确模型和工具结果都应视为事件而非重放时重调用；这个有限反例不另写成协议或攻击操作。

### [STAG（arXiv:2609.12663v1）](https://arxiv.org/html/2609.12663v1)

exact-v1 Method、Experimental Evaluation、Results：以 token 对音频表征的投影取时域证据，以有限谱段干预取频率依赖，再组合并汇总到 event。四个标注任务比的是时间定位，另外每任务抽 100 样本、总计 1,025 个生成事件做删除后置信度和重生成检查；同一句 caption 或时域定位一致不证明用的是同一谱带。代价是内部表示读口和重复模型观察，未验证不可分区域，并缺真实频带级金标；删掉会变化并非模型内部归因证明。对 Ch23 的时间、空间和 provenance 边界提供一个局部实例，不采用为通用归因流程。

### [MP-Bench（arXiv:2609.13076v1）](https://arxiv.org/html/2609.13076v1)

exact-v1 §3.2–3.3、§5–7 表 3/5 及 §9。在讨论和带轮次规则的合成多人对话中，分别评分理解、是否发言与回应是否合适；文本参考用同一转写加入或拿掉 oracle speaker labels，turn-taking 从接近随机变为近上界，但这不是实时音频系统已实现说话人辨识。单说话人撤去辨识负担，提醒存在多人没有稳定修复 turn-taking；自然对话数据、真实重叠与不同判分仍缺验证。把分维度评价作为可迁移的诊断实例，不外推商业模型标签或加入 Books。

### [UltraQuant（arXiv:2606.20474v3）](https://arxiv.org/html/2606.20474v3)

只审 v3 相对 [v2](https://arxiv.org/html/2606.20474v2#S3) 的真实验证差额。v3 §3 表 1、附录 E：两张 AMD MI355X、TP=2，在生产衍生 Claude Code trace replay 设 6–48 会话，按滚动 p95 TTFT 准入；600 秒内完成且有效 TTFT ≤120 秒的 goodput，相对 BF16 为 MiniMax M2.5 2.71×、Qwen3-235B 4.38×，同配置 FP8 为 2.18×/2.16×。这是具名准入调节下完成量，不是排队无影响或 120 秒始终达标，也不可和旧 Gutenberg FP8 对照的晚轮 P50 TTFT 相乘。§7/附录 A.3/B.4 在较短上下文或较低压力下有 FP8 优势，也有较高 TPOT；组内 4.25 bit 不是含 padding 和有效搬运的全量字节；RULER 子任务另有退步。未复现性能、未核商用生产。保留 [06-20 家族](../../06/20/README.md) 原评分与 Ch45 对真实执行、任务质量、驻留、重算联合验证的现有结论。

### [LatentMD（arXiv:2609.06993v2）](https://arxiv.org/html/2609.06993v2)

只核相对 [v1](https://arxiv.org/html/2609.06993v1) 新增附录 L 的证据。L.1–L.4 按是否加包裹条件拆 pooled 指标、在四种 renderer 与三类 extractor 核消费后果，并加入新模型和 248 条有筛选约束的自然需求。少主动包裹可压低汇总失败率，面对需要包裹的情景并不等于边界能力提升；输入内容上看似正确仍可能让提取结果有截断或缺块。作者的有界分布与人为标签不估所有在产 Markdown 失败率，正常控制也可和原意有差异；不能用单一 parser、模型榜或正文 pooled 值签发安全执行。只保这种区分测量，未发现原有效评分，不改 Books。

### [SaFeR-Steer（arXiv:2604.16358v3）](https://arxiv.org/html/2604.16358v3)

相对 [v2](https://arxiv.org/html/2604.16358v2) 只看新增 C.6/7、表 12/13。作者对 Qwen2.5VL-3B 在外部 SafeMT 加入有边界的测试，并在 STEER-Bench 把任一轮失守、最差一轮、末轮表现与多轮存活分开；3B/7B 的有限对照可支持不靠均分掩盖中途失败。实验不同触发场景、独立外部题库不等独立重现，轨迹长度/挑战强度亦非单一干预；不确认防护能覆盖部署环境或任意交互，不采用生成安全测试内容的过程。保持 [04-21 原家族](../../04/21/README.md) 的前缀奖励分数与处置。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言；定点重开条件如下：

- Meta FAIR 与 MiMo：当前可见的研究目录不能提供补窗覆盖所需的稳定日级完整列表；仅取得带可核发布时间的官方清单或发现具体作者原件时定点重开各自 09-14 检索。
- 腾讯混元动态 Research：平台已明确停止，未复访或改道。仅在平台重新允许官方入口、并能取到有日期的当日研究原件时定点重开。
- 文档审计修订：作者在较早的 Zenodo 制品已公开核心纠偏，但精确 PDF 当前不可取，无法判断 09-14 arXiv 修订中是否另有新释出的统计细节；仅取得对应作者 PDF 后定点重开，不重复采用已公开核心。

当日两条官方撤回已按证据记录排除；其中一篇的原归属和引用链已定点清除，不纳入当前候选或评分。精确撤回原件和去重线索见[补查记录](../_sources/daily-20260915/SUPPLEMENT_20261121.md)。

原滚动窗的 13 个摘要解析错误已定点修复（7 恢复当时的候选、6 关闭）。原 46 项 Books/独立复核结论见原档；本增量无普通待办。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

复查补窗来源和代表性关闭项，六篇论文逐项命中同日 cs.SE、cs.DL、cs.CR、cs.SD 或 eess.AS 主类 New；只补这些已复核遗漏，未把 Cross 当第二批或重审旧 375 项。两发行核正式 GitHub 时钟与旧制品差额，不把接入许可当执行权；三修订核只采用新评价，不重计旧分。提前公开的 Zenodo 核心纠偏不重复采用，精确 PDF 缺失单列；既有撤回链已另作定点纠正。原 46 行、原证据段及窗口保持，Books 不改，V3、相对链接和限定差分通过。旧窗完整复核仍在[原档 §6](../_sources/daily-20260915/baseline-before-supplement-20260915.md#6-复核)。
