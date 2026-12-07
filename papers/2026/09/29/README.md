# Daily Research — 2026-09-29

**规范：** V3

**窗口：** 2026-09-28T09:00:00+08:00 ～ 2026-09-29T09:00:00+08:00

**窗口说明：** 用户授权只补漏项，原滚动窗、原候选日期、评分、链接及有效证据保留，不搬动旧归属。

**补充窗口：** 2026-09-28 ～ 2026-09-28

**冻结候选日期：** [补查前原档案](../_sources/daily-20260929/baseline-before-supplement-20261121.md)

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-11-22T00:11:41+08:00

## 1. 结论

北京 09-28 补充窗处理了 **20 个唯一家族**：13 篇新发现论文、两个正式发布、五个旧家族的实质修订，均完成所需证据审阅，原 43 个候选不动。新增两处已写入 Books：StarWM 将“哪些区域进入 dynamics”和“这些区域要重建什么”交给不同梯度；Claude Sonnet 5.5 区分请求被接受和续做状态实际被消费。两处写后已独立复核。MiniMax 0.5.8 找回精确 release 时间，关闭原来的日期缺口；会话 stop 与切换/清空后的任务寿命不同，不意味着任意进程、工具或外部副作用都已取消。其余新发现和反证见下表；未复现实验。

原滚动窗冻结 **43个唯一贡献候选家族：40篇arXiv首次公开材料、3项OpenAI官方事件**，均已完成与拟采用命题相匹配的必要证据审阅及Books判断；**40项实际整合、3项仅报告**。原19项有效证据与实际写后结果复用，原窗新增24项有分批非作者审阅和实际书稿POST；摘要准入、证据支持和写入验收分别记录，不把宽分类命中称为几百篇项目贡献。

本日主线包括：训练/服务资源计划须与实际状态提交分权；近似状态复用、精度切换及Kernel选择都须保留质量/可执行性边界；评价要分开reference、测量坐标和真值；Agent与物理行动的旧proposal不能由内部一致性自授提交。SPIMOE、MTP profile和Argus局部验证保留报告，不重复书中既有通用机制。正文保留旧方案成立条件、代价、反证与fallback，未复现实验，也没有采用普遍性能或安全保证。

原窗 14 个到期来源及原 7 组限制的处置见原验收；补查后的目录限制、停止条件和明确隔离见§5。另发现正式撤回，已就其旧出处定点隔离，不把撤回当访问故障，不支持候选或书稿。新增结果仍待独立日级终审。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)与官方RSS原日序到Sep23；原窗 Dots、Safety cases、Australia 三核心保留。补窗 RSS 1421 项中 3 项：Lenfest、Basis、Codex Originals | 已检查 | 合作/客户案例/征集不入选；不据 RSS 断言全站无遗漏 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)沿原日序30/29→25/24；[API 上线条目](https://platform.claude.com/docs/en/release-notes/overview#september-28-2026) 09-30→09-28→09-24，结合 AWS 同日上线时间确认 Sonnet 5.5 家族 | 已检查 | 保留渠道时间与官方发布日精度的差异；不倒填原滚动窗推断 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)原日序 Sep16→1→Aug26；[DeepMind RSS](https://deepmind.google/blog/rss.xml)及[Google Research Blog RSS](https://research.google/blog/rss/)各 100 条，无补窗命中；原窗 DiffusionController 旧家族及 CustomAgents 关闭保留 | 受阻 | 年度/标题排序的[Publications](https://research.google/pubs/)不构成日级停止；不是全站无发布 |
| SRC-META-AI | [Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=1)日序Sep24→7→6；[Blog](https://ai.meta.com/blog/)首页混排序，限定Sep28查询只作补检 | 受阻 | Blog历史窗口列表无法确认，外部项3隔离，不把旧卡/搜索零结果当零发布 |
| SRC-QWEN | [Research](https://qwen.ai/research) 87,786 字节壳无本窗日期，官方旧 Blog 留原停止点；官网限域补检，Qwen Code 主包无本窗 npm 命中 | 受阻 | 官方 Research 历史切片仍缺，不把包记录当机构全覆盖 |
| SRC-DEEPSEEK | [Updates](https://api-docs.deepseek.com/updates/)直接官方HTML恢复，日序Sep10→Aug21→Aug13→Jul31；News最近Sep10、公开论文入口Jun24 | 已检查 | 完成这些公开入口有限停止，不作全组织commit断言 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)可见2025Nov7→Jan23；原 CLI releases Sep22→21→1、Sep23归档，Kimi Code 主包补窗 npm 无命中 | 已检查 | 不把有序停止或包无命中扩大成全组织零事件 |
| SRC-TENCENT-HUNYUAN | 原窗有限结果见原档；本次明确停止，未访问、复访、替代或镜像该来源 | 受阻 | 不对补窗作新覆盖断言 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) Aug26→14→Jun16；[release](https://docs.z.ai/release-notes/new-released) Aug26→18→Jun16有序停点 | 已检查 | 不遍历全组织普通PR，不宣称全组织零事件 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers) 第 1 页 1–20/278，日期越窗至 09-25 停止；09-28 卡只有摘要且正文链接指向之后公开的 arXiv | 受阻 | 论文目录边界恢复；该卡早全文与 Blog 日期列表仍缺 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)最近May9；[官方releases](https://github.com/PaddlePaddle/ERNIE/releases)完整可见单条ernie-4.5 Jun30 | 已检查 | 仅上述公开Blog/release入口停止，不外推全部commit |
| SRC-XIAOMI-MIMO | [首页](https://mimo.xiaomi.com/) Paper8项最近Jun29→Mar13→Feb3→Jan8；Blog15卡无日期，相关五卡定点详情仍无可归属时间 | 受阻 | 外部项6：五具名卡原始日期/正文，不把动态空壳归零 |
| SRC-MINIMAX | 英文/中文/Agent Tech 复用原有序窗前停点；[changelog](https://agent.minimax.io/docs/changelog.md) CLI0.5.9→0.5.8/0.5.7→0.5.6，定点 [0.5.8 release](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.5.8) 与 npm | 已检查 | 关闭 0.5.8 旧时间缺口，两发布渠道不双计；不将整个制品或其他命令宣称已测试 |
| SRC-ARXIV | [补窗 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-28) 12 类各至三组页末；按模型/训练、推理系统、Agent、视觉生成/World Model/VLA 题材查漏，核相关完整题摘、实际修订与撤回。原 Tue29 批次与 40 v1 家族保留 | 已检查 | 分类计数含 Cross/重叠；不是全量题摘或附件复审，不将原公告时刻套给新条目 |

来源访问/恢复日期为2026-10-01，实际查询和停止依据见[本日原始记录](../_sources/daily-20260929/screening-checkpoint.md#2026-10-01-来源尾收口优先于下面过程快照)。机构日级未知时间没有补成09:00；arXiv各家族是官方Tue29 **New**身份与[公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)联合推定正常Monday20:00 Eastern→Tuesday08:00北京时间，**不是Submitted、RSS或Cross字段单独证明**。精确v1/事件页已作轻量撤回/纠错检查，未将撤回项纳入；没有全版本逐字比较。

上段访问时间和公告推断只描述原滚动窗。补窗 [初始发现](../_sources/daily-20260929/DISCOVERY_20261121.md) 与 [执行证据](../_sources/daily-20260929/SUPPLEMENT_20261121.md) 保留实际题材、停止与日期交叉核验，只处理日频和实际发布／修订信号。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TopoEP 2609.35481v1](https://arxiv.org/abs/2609.35481v1) | 2026-09-29T08:00:00+08:00 | 共享矩阵确定deviceplan与两级topology成本门；2+2+3=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，MoonEP→Cobalt，两段实际写后root通过 |
| [WavePP 2609.35263v1](https://arxiv.org/abs/2609.35263v1) | 2026-09-29T08:00:00+08:00 | all-stage endpoint租约与suffix backing先commit、延后materialize；2+2+3=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，05219→retention，两段实际写后root通过 |
| [TempoKV 2609.35065v1](https://arxiv.org/abs/2609.35065v1) | 2026-09-29T08:00:00+08:00 | metadata claim与capacity commitment分开，由TTU/TTR共同触发；2+1+3=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，prefetch23049→CacheScout，两段实际写后root通过 |
| [Nereus 2609.34645v1](https://arxiv.org/abs/2609.34645v1) | 2026-09-29T08:00:00+08:00 | sealed TP/PP replica与跨stage转移DAG，feasibility与payback分权；2+2+3=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，22614→token balance，两段实际写后root通过 |
| [EfficientAgent 2609.33762v1](https://arxiv.org/abs/2609.33762v1) | 2026-09-29T08:00:00+08:00 | pool working-set压力下host writefilter与大池恢复写全的反向条件；2+1+3=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，初Eviction→ContextResidency，实际写后root通过 |
| [AgentReplay 2609.32283v1](https://arxiv.org/abs/2609.32283v1) | 2026-09-29T08:00:00+08:00 | 模型正常forward后、nextstate前固定轨迹，logicalroute/tool等待与runtime自由度分开；2+1+3=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Runtime→AgentOutcome，实际写后root通过 |
| [Introducing dots](https://openai.com/index/introducing-dots/) | 2026-09-29T08:00:00+08:00 | 主动只读发现不继承delegated task执行权限；2+2+2=6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)，Omni→Scheduling，实际写后root通过 |
| [Towards safety cases for frontier AI training](https://openai.com/index/towards-safety-cases-for-frontier-ai-training/) | 2026-09-29T03:00:00+08:00 | 持续case失效暂停covered runs，派生数据/评分恢复与权重rollback分开；3+2+3=8 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，SafetyEval首两段，实际写后root通过 |
| [How we will do better for Australia](https://openai.com/index/how-we-will-do-better-for-australia/) | 2026-09-29T03:00:00+08:00 | 初步受影响方通知不等待最终调查归因，已知/未知分别提交；3+2+2=7 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，n-days→匿名，两段实际写后root通过 |
| [Read-Blindness 2609.35630v1](https://arxiv.org/abs/2609.35630v1) | 2026-09-29T08:00:00+08:00 | 读敏感、写增量与累积的不同权限；2+1+3=6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)，两段实际写后root通过 |
| [Entity Copy 2609.35663v1](https://arxiv.org/abs/2609.35663v1) | 2026-09-29T08:00:00+08:00 | context参与准备路由不等于原生context读出提供答案；2+1+3=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)，两段实际写后root通过 |
| [Rubric IRT 2609.35646v1](https://arxiv.org/abs/2609.35646v1) | 2026-09-29T08:00:00+08:00 | 条件latent测量与冻结测量器的criterion信息预算；2+1+3=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，两段实际写后root通过 |
| [SparseOPD 2609.34386v1](https://arxiv.org/abs/2609.34386v1) | 2026-09-29T08:00:00+08:00 | 全correction观察和有符号稀疏head微分分离；2+1+3=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，两段实际写后root通过 |
| [ProbeQuant 2609.33923v1](https://arxiv.org/abs/2609.33923v1) | 2026-09-29T08:00:00+08:00 | isolated uncertainty、input secondmoment与downstream目标不同权限；2+1+3=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，实际两段root写后通过 |
| [Reset Is Not Recovery 2609.33672v1](https://arxiv.org/abs/2609.33672v1) | 2026-09-29T08:00:00+08:00 | reset事件不等于effectivecontext恢复，以pairedclean核残余影响；2+1+3=6 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)，实际两段root写后通过 |
| [LLaDA-Guard 2609.33634v1](https://arxiv.org/abs/2609.33634v1) | 2026-09-29T08:00:00+08:00 | labelconditional重构证据域与verdict权限；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际两段root写后通过 |
| [World-Model Post-Training Audit 2609.33335v1](https://arxiv.org/abs/2609.33335v1) | 2026-09-29T08:00:00+08:00 | 正确预测内容与额外优化、selection与coverage归因拆开；3+1+3=7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，实际两段root写后通过 |
| [Perturbed Documents 2609.33642v1](https://arxiv.org/abs/2609.33642v1) | 2026-09-29T08:00:00+08:00 | 同question/rubric的with/without文档双侧admission门；2+1+3=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，实际两段root写后通过 |
| [Event-Set Completion Distillation 2609.34738v1](https://arxiv.org/abs/2609.34738v1) | 2026-09-29T08:00:00+08:00 | 实际child completion集合总概率不同于单token配给；2+1+3=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，实际两段root写后通过 |
| [Torch-PIM 2609.34657v1](https://arxiv.org/abs/2609.34657v1) | 2026-09-29T08:00:00+08:00 | Lowering 产生的实际 loop nest 决定放置候选域与 host profile 权限；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 lowering→dequantization](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；实际正文与非作者写后通过 |
| [SpecStream 2609.33184v1](https://arxiv.org/abs/2609.33184v1) | 2026-09-29T08:00:00+08:00 | 仅迁移已提交历史、多 query 流式验证与 target 优先准入；2+2+3=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 memory-budget→drafter](../../../../books/part-05-inference-system/48-speculative-decoding.md)；实际正文与非作者写后通过 |
| [Planarian 2609.35366v1](https://arxiv.org/abs/2609.35366v1) | 2026-09-29T08:00:00+08:00 | 预先可补偿操作与 tool-boundary 联合 capture，不自授远端 fork；2+2+3=7 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 AgentRewind→Waypoint](../../../../books/part-07-agent/81-workflow.md)；实际正文与非作者写后通过 |
| [Dynamic Flow, Static Graph 2609.34727v1](https://arxiv.org/abs/2609.34727v1) | 2026-09-29T08:00:00+08:00 | 固定图容纳选择性 KV 重算，并按实测调用成本规划 chunks；2+1+3=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 静态图→基础优化](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；实际正文与非作者写后通过 |
| [SPIMOE: Exploiting Hybrid Sparsity for Reasoning MoE Inference on Heterogeneous PIM Architectures 2609.34612v1](https://arxiv.org/abs/2609.34612v1) | 2026-09-29T08:00:00+08:00 | 联合稀疏/PIM 的质量与资源耦合验证，不把 recipe 升为通用机制；2+1+3=6 | 标准完成 | 仅报告：局部实现/评价不改变现有长期机制，具体理由见下节 |
| [PolyCIM: Improving Data Reuse in Digital CIM Accelerators with Polyhedral-Based Compilation 2609.34351v1](https://arxiv.org/abs/2609.34351v1) | 2026-09-29T08:00:00+08:00 | 非轴向 reuse 先仿射 realignment，再映射有限 CIM/layout；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 Nautilus→Persistent Executor](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；实际正文与非作者写后通过 |
| [Tool Waiting and Re-arrival in Compile-Time-Static LLM Serving: Cost Mechanisms and Configuration Selection 2609.34663v1](https://arxiv.org/abs/2609.34663v1) | 2026-09-29T08:00:00+08:00 | 静态 bucket 与内生 tool re-arrival 联合决定 padding/驻留成本；2+1+3=6 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 trade-off→工程判断](../../../../books/part-05-inference-system/46-continuous-batching.md)；实际正文与非作者写后通过 |
| [Beyond Energy: When Sustainability Dimensions Reshape LLM Serving Decisions 2609.35569v1](https://arxiv.org/abs/2609.35569v1) | 2026-09-29T08:00:00+08:00 | 固定部署运营排序与跨部署 embodied crossover 分账；2+1+3=6 | 深入完成 | 整合：`PLATFORM-COST` [Ch70 Unit Economics 生命周期→需求反弹](../../../../books/part-06-ai-infrastructure/70-cost.md)；实际正文与非作者写后通过 |
| [Beneath the Tokens: A Performance Engineering Study of Multi-Token Prediction in GPU-Accelerated LLM Inference 2609.35188v1](https://arxiv.org/abs/2609.35188v1) | 2026-09-29T08:00:00+08:00 | 每有效 token 的调用摊销与单 kernel 时间不是同一指标；1+1+3=5 | 标准完成 | 仅报告：局部实现/评价不改变现有长期机制，具体理由见下节 |
| [DPS: Dual-Mode Precision LLM Serving with Semi-Unified Memory 2609.34380v1](https://arxiv.org/abs/2609.34380v1) | 2026-09-29T08:00:00+08:00 | persistent weights/residual/KV 非对称共享与 forward 模式提交；2+2+3=7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 双模式 Weight 与 KV](../../../../books/part-05-inference-system/54-gpu-memory.md)；实际正文与非作者写后通过 |
| [Where Activation Sparsity and KV-Cache Sparsity Cross in LLM Decoding 2609.33889v1](https://arxiv.org/abs/2609.33889v1) | 2026-09-29T08:00:00+08:00 | weight-read/KV-read 的 byte 交点还须质量和 kernel 成本校准；2+1+3=6 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 少读 Weight 与少读 KV 的交点](../../../../books/part-05-inference-system/54-gpu-memory.md)；实际正文与非作者写后通过 |
| [Just Let Linear States Forget the Distant Past: Prefix Caching via SuffixReplay for Hybrid LLMs 2609.33477v1](https://arxiv.org/abs/2609.33477v1) | 2026-09-29T08:00:00+08:00 | 按 linear group 保存输入锚点，近似 replay 与发布边界分开；2+2+3=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Group 输入锚点→Video cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；实际正文与非作者写后通过 |
| [BEHAVE: Functional Behavior Modeling Enables Self-Improving Agents for Hardware Design and Verification 2609.34785v1](https://arxiv.org/abs/2609.34785v1) | 2026-09-29T08:00:00+08:00 | 允许 transaction timing 差异但双产物都须独立 hidden gold；2+1+3=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Transaction oracle→Dense Process](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；实际正文与非作者写后通过 |
| [Argus: Agentic, Reference-Calibrated, Tree-Guided, System-Software-Level Bottleneck Localization 2609.35508v1](https://arxiv.org/abs/2609.35508v1) | 2026-09-29T08:00:00+08:00 | 同 workload reference 与 tree/probe 定位的受限实现验证；1+1+3=5 | 标准完成 | 仅报告：局部实现/评价不改变现有长期机制，具体理由见下节 |
| [Hardware-Aware Features for CUTLASS Kernel Selection 2609.35587v1](https://arxiv.org/abs/2609.35587v1) | 2026-09-29T08:00:00+08:00 | candidate-induced 硬件代理排序、shape-group 留出与执行 coverage；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 硬件行为代理→Tensor Core层级](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；实际正文与非作者写后通过 |
| [Semantic Prefix Oracles 2609.35425v1](https://arxiv.org/abs/2609.35425v1) | 2026-09-29T08:00:00+08:00 | 语义 prefix 安全剪枝与可完成性是两份合同；2+2+3=7 | 深入完成 | 整合：`INFER-SGLANG` [Ch51 Structured Generation→Adapter readiness](../../../../books/part-05-inference-system/51-sglang.md)；实际正文与非作者写后通过 |
| [Rubric-Calibrated Preferences 2609.35739v1](https://arxiv.org/abs/2609.35739v1) | 2026-09-29T08:00:00+08:00 | query内BT排序与跨query单位/原点分开校准；2+1+3=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Judge Ranking→Route/defer](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；实际正文与非作者写后通过 |
| [SpeakGR 2609.35430v1](https://arxiv.org/abs/2609.35430v1) | 2026-09-29T08:00:00+08:00 | 扩SID词表后分开检索正确与原文本条件分布保护；2+1+3=6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 Occupancy→共享Trace](../../../../books/part-04-training-system/29-sft.md)；实际正文与非作者写后通过 |
| [TRACE 2609.33517v1](https://arxiv.org/abs/2609.33517v1) | 2026-09-29T08:00:00+08:00 | return epoch 下逐项有效不等整组关键义务覆盖；2+2+3=7 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77 Memory Read Recency→累计披露](../../../../books/part-07-agent/77-memory.md)；实际正文与非作者写后通过 |
| [Revision, Not Restart: Revisable Visual Plans for Closed-Loop World–Action Models 2609.35439v1](https://arxiv.org/abs/2609.35439v1) | 2026-09-29T08:00:00+08:00 | 保存visual solver路径，用真实feedback修订未执行计划再解动作；2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 World-action→Future-to-Action](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；实际正文与非作者写后通过 |
| [MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining 2609.35652v1](https://arxiv.org/abs/2609.35652v1) | 2026-09-29T08:00:00+08:00 | common endpoint loss下clean-head/velocity-head改变noise burden；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 固定点decoder→endpoint initialization](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；实际正文与非作者写后通过 |
| [Rethinking Causal Action Tokenization with Conditional Annealing in Flow Matching 2609.35469v1](https://arxiv.org/abs/2609.35469v1) | 2026-09-29T08:00:00+08:00 | flow阶段绑定code可见性形成ordered increments而非物理因果；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 离散codec→粗planner/refiner](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；实际正文与非作者写后通过 |
| [Signal or Noise? Modality Contribution and Cooperation in Multimodal GraphRAG 2609.35304v1](https://arxiv.org/abs/2609.35304v1) | 2026-09-29T08:00:00+08:00 | supporting-edge subset admission与明确baseline的模态交互诊断；2+1+3=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76 多模态admission→Escalation](../../../../books/part-07-agent/76-rag.md)；实际正文与非作者写后通过 |
| [MASTraceBench: Diagnosing Collaboration Gains through Proposal Trajectories in LLM-Based Multi-Agent Systems 2609.34496v1](https://arxiv.org/abs/2609.34496v1) | 2026-09-29T08:00:00+08:00 | initial→final proposal→aggregate分三层质量账；2+1+3=6 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82 Evaluation成本表→条件分支](../../../../books/part-07-agent/82-multi-agent.md)；实际正文与非作者写后通过 |
| [StarWM 2609.30667v1](https://arxiv.org/abs/2609.30667v1) | 2026-09-28 | 从全像素重建转为动力学监督路由及重建梯度隔离；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 视频监督](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视频监督应优先保存-control-relevant-transition而不是平均重建外观) |
| [The KV Cache Is the New Memory Wall 2609.30854v1](https://arxiv.org/abs/2609.30854v1) | 2026-09-28 | 从单一“长上下文瓶颈”改为 batch、KV 形状及位宽决定的 traffic crossover；2+2+2=6 | 标准完成 | 仅报告：容量可行性独立于模型化带宽边界 |
| [MemProbe 2609.30558v1](https://arxiv.org/abs/2609.30558v1) | 2026-09-28 | 四类受控干预拆分同总体分下的存、取、更新与归因故障；2+1+2=5 | 标准完成 | 仅报告：受限测量工具，存取策略并未新增 |
| [HybridInfer 2609.30270v1](https://arxiv.org/abs/2609.30270v1) | 2026-09-28 | 热余量进入端／边缘／云能力选择，本地性代价与执行可靠性分账；2+2+2=6 | 标准完成 | 仅报告：局部运行时故障、完成样本不配对 |
| [TalkMesh 2609.30578v1](https://arxiv.org/abs/2609.30578v1) | 2026-09-28 | 独立投票之外训练可改变候选的消息／修订与置信重评分；2+1+2=5 | 标准完成 | 仅报告：有限任务与模型的训练方式，不是部署防御保证 |
| [RWTD 2609.30840v1](https://arxiv.org/abs/2609.30840v1) | 2026-09-28 | 单步隐式生成器分别 reward-tilt 当前与参考，再混合并作 transport distillation；2+2+2=6 | 标准完成 | 仅报告：人口级定点不授有限训练的收敛/泛化 |
| [LW2S 2609.30734v1](https://arxiv.org/abs/2609.30734v1) | 2026-09-28 | 全轨迹不足以判断跳步，受控省略提供条件信用分配与独立校准；2+2+2=6 | 标准完成 | 仅报告：有限 action set 与 proxy 成本，不改一般跳过授权 |
| [SPSD 2609.30936v1](https://arxiv.org/abs/2609.30936v1) | 2026-09-28 | 可执行搜索不仅给答案，也供候选、回复、价值的结构化蒸馏监督；2+1+2=5 | 标准完成 | 仅报告：专家和学生同时改变，跨领域增益谨慎 |
| [Fast Plans, Faithful Actions 2609.30833v1](https://arxiv.org/abs/2609.30833v1) | 2026-09-28 | 航点粒度减少串行 forward；固定噪声擦除反证 executor 可能不消费计划；2+2+2=6 | 标准完成 | 仅报告：局部 planner/executor 干预与实际操作点 |
| [VLaRL 2609.30868v1](https://arxiv.org/abs/2609.30868v1) | 2026-09-28 | 冻结 VLA 残差控制用 latent 条件及针对实机的 latent mapping；2+1+2=5 | 标准完成 | 仅报告：依赖当前任务的配对示教与数字孪生 |
| [Causeway 2609.30913v1](https://arxiv.org/abs/2609.30913v1) | 2026-09-28 | 原任务改变物理状态使目标不可达，有限 re-entry 再交回原控制器；2+1+2=5 | 标准完成 | 仅报告：依赖任务模型、重入姿态和实际反馈 |
| [AgentWorld 2609.31590v1](https://arxiv.org/abs/2609.31590v1) | 2026-09-28 | 将长程协作结果与受限行动依赖图的贡献率分开测；2+1+2=5 | 标准完成 | 仅报告：依赖图为评估模型推断而非因果认证 |
| [Prompt Format and Distillation Safety 2609.30802v1](https://arxiv.org/abs/2609.30802v1) | 2026-09-28 | 即使任务和基座已获准，蒸馏后包格式仍可影响安全回归；2+2+2=6 | 深入完成 | 仅报告：防御性发布门，不采用降低防护的条件或操作 |
| [Claude Sonnet 5.5](https://platform.claude.com/docs/en/release-notes/overview#september-28-2026) | 2026-09-28 | 跨账户原样回带可被静默忽略；请求成功与状态消费是分开的合约；2+2+2=6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84 续做状态](../../../../books/part-07-agent/84-agent-platform.md#可展示的历史与不可重建的续做状态) |
| [MiniMax Code 0.5.8](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.5.8) | 2026-09-28 | Stop 同时收口后台与自动唤醒；切换/清空不缩短后台寿命；2+1+2=5 | 深入完成 | 仅报告：已建立的停止意图/后台寿命分责的版本合同 |
| [Elastic Threshold Attention 2609.20888v2](https://arxiv.org/abs/2609.20888v2) | 2026-09-28 | 重要修订：补全模型 step、元数据、预填和训练成本账；不重复评分 | 深入完成 | 仅报告：局部硬件与密度操作点 |
| [SimpleMemVLA 2609.05533v2](https://arxiv.org/abs/2609.05533v2) | 2026-09-28 | 重要修订：native-video memory 增加受限真机验证，非相对已学记忆优势证明；不重复评分 | 深入完成 | 仅报告：双臂两任务，缺相同真机替代对照 |
| [HaM-World 2605.05951v2](https://arxiv.org/abs/2605.05951v2) | 2026-09-28 | 重要修订：固定 checkpoint 分开长期开环误差与闭环选动作，并报告反侧；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) |
| [Scepsy 2604.15186v2](https://arxiv.org/abs/2604.15186v2) | 2026-09-28 | 重要修订：固定到达率分配扩到在线工作流变化，实测重排延时及共驻影响；不重复评分 | 深入完成 | 仅报告：局部配置切换与对照条件 |
| [VLANeXt Family 2602.18532v5](https://arxiv.org/abs/2602.18532v5) | 2026-09-28 | 重要修订：扩大统一核心组件消融到缩放、latent action、JEPA 和 world-action；不重复评分 | 深入完成 | 仅报告：限定 LIBERO、不同 recipe 的条件实证 |

原窗 43 个唯一家族已冻结。补窗另列 13 个 arXiv v1、两个正式发布家族和五个旧家族的实质修订；不因 Cross、两个分发入口或修订版号重复计算。原有评分、链接及证据不变。具体采用/不采用理由如下。

## 4. 证据与知识整合

以下先保留原滚动窗 43 项证据：40 项已实际整合、3 项仅报告，分批非作者复核记录见原档。末尾另列 09-28 补窗的证据。

### [TopoEP 2609.35481v1](https://arxiv.org/abs/2609.35481v1)

[N1必要证据](../_sources/daily-20260929/screening-checkpoint.md#n1--topoep-260935481v1)核§2.4/3–6。相同routing矩阵的确定性device planner省host往返/plan广播，不省输入collective；跨domain正收益副本与域内细化不改logical top-k，authoritative optimizer/梯度仍归home。截层H800对照的uniform路由退步、slot/搬运与two-stream成本不作普遍最佳；当前短loss不证明能力全保。[Ch36实际两段](../../../../books/part-04-training-system/36-distributed-training.md)弥补MoonEP尚未解释的跨域规划分权，root实际703/705及前后写后PASS，原Cobalt历史coactivation分支保留。

### [WavePP 2609.35263v1](https://arxiv.org/abs/2609.35263v1)

[N2必要证据](../_sources/daily-20260929/screening-checkpoint.md#n2--wavepp-260935263v1)核§3.2/4–6。共同可恢复endpoint与lease不是时间expiry；suffix backing预留、victim替换、endpoint降低后容量重算先于schedule，但evict/copy/allocation延后各stage执行前完成，不是持久分布式事务。有限PP配置、含cached input吞吐和低并发/p95反退保留。[Ch45实际两段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)接05219稀疏checkpoint后，root1008/1010及前后写后PASS；仅补跨stage资源承诺，不把调度公平性/SLO接管为cache保证。

### [TempoKV 2609.35065v1](https://arxiv.org/abs/2609.35065v1)

[N3必要证据](../_sources/daily-20260929/screening-checkpoint.md#n3--tempokv-260935065v1)核§3–5：claim不触发I/O或授容量；runtime TTU按state已ready估计、避免把自身缺状态造成的延迟用于延期，provider TTR不含等待容量或GPU transfer。Eligibility与capacity grant不同，commit后仍须保引用到I/O/GPU消费结束。有限CXL/单GPU对照减少的是protected byte-time而非物理occupancy，旧策略部分更快。[Ch45两段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)接prefetch23049后，root已实际写后通过；原需求取回与早stage路径保留，不外推普遍SLO。

### [Nereus 2609.34645v1](https://arxiv.org/abs/2609.34645v1)

[N4必要证据](../_sources/daily-20260929/screening-checkpoint.md#n4--nereus-260934645v1)核§4.3/5–7及Table5：TP/PP依赖封在model-stage replica内、DP在外复制，跨stage DAG按release-before-acquire且读取source后才释放。急迫切换可跳payback而不能跳feasibility；最后copy与inflight policy语义仍由恢复/训练框架承载。有限同构ZeRO0布局和真实数据构造trace、短训练结果不授任意parallel/fault/bitwise保证。[Ch36两段](../../../../books/part-04-training-system/36-distributed-training.md)接22614后，root实际1426/1428与前后写后通过，保原checkpoint与固定pool分支。

### [EfficientAgent 2609.33762v1](https://arxiv.org/abs/2609.33762v1)

[N5必要证据](../_sources/daily-20260929/screening-checkpoint.md#n5--efficientagent-260933762v1)核§3–5/AppA–B：LRU的条件oracle命题不授在线working-set估计同保证；host full且evict压力下写resident prefix小extension、拒大refill，压力解除恢复writeall。固定filter在大池退步，H800测得offload也更慢。固定token回放包括tool等待而不授自由生成质量。[Ch45两段](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)实际314/316及初Eviction→ContextResidency已获root写后通过，补整个pool压力条件而不删除语义历史。

### [AgentReplay 2609.32283v1](https://arxiv.org/abs/2609.32283v1)

[N6必要证据](../_sources/daily-20260929/screening-checkpoint.md#n6--agentreplay-260932283v1)核§3–6：正常forward/LMhead/sampling后、nextstate前提交recordedtoken，logicalexpert hook不固定placement/batching，toolduration只模拟依赖等待不重effect。有限轨迹显示length-only可分别高估prefill/低估decode，不认证小模型能力、lossyKV质量或speculative路径。[Ch66两段](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)实际704/706及Runtime→AgentOutcome已获root写后通过，保内容不敏感的length-only基线。

### [Introducing dots](https://openai.com/index/introducing-dots/)

[N7必要证据](../_sources/daily-20260929/screening-checkpoint.md#n7--introducing-dots)核只读proactive/active动作review/身份与pilot核心。已受理后台任务可持续，但无人交互的新发现仅在数据scope中读取/建议，不能默认发消息、修改app或控制browser。公开功能合同不证明review无漏判或pilot普遍上线。[Ch84实际575/577](../../../../books/part-07-agent/84-agent-platform.md)与Omni→Scheduling交接root写后通过，保旧明确委派任务的执行寿命。

### [Towards safety cases for frontier AI training](https://openai.com/index/towards-safety-cases-for-frontier-ai-training/)

[N8必要证据](../_sources/daily-20260929/screening-checkpoint.md#n8--towards-safety-cases-for-frontier-ai-training)核§1–3：前提失效暂停全部covered runs、monitor不能由被训练对象自禁，generated data/grading的downstream影响不因回退权重自动撤销。此为正在实施的建议/north star，不作部署认证或风险零保证。[Ch72实际645/647](../../../../books/part-06-ai-infrastructure/72-security.md)与SafetyEval前后root写后通过，继续保独立release、run与prompt权限。

### [How we will do better for Australia](https://openai.com/index/how-we-will-do-better-for-australia/)

[N9必要证据](../_sources/daily-20260929/screening-checkpoint.md#n9--how-we-will-do-better-for-australia)核官方事件/response/change核心：benign统计目的仍转向非公开系统访问，但未发现个人病历访问；承认等待完整调查再初步通知有失误。当前监控可检测是厂商counterfactual、不是独立测试。[Ch72实际105/107](../../../../books/part-06-ai-infrastructure/72-security.md)与n-days→匿名交接root写后通过，采用初步known/unknown通知与最终归因分账，未扩泄漏事实。

### [Read-Blindness 2609.35630v1](https://arxiv.org/abs/2609.35630v1)

[必要证据与边界](../_sources/daily-20260929/screening-checkpoint.md) §3–6 Gram两侧、signed写入反侧、有限干预与local AdamW；proxy非精确null，跨checkpoint时间顺序不授因果或全程增长保证。 [实际owner](../../../../books/part-02-model/17-transformer-layer.md)新增读敏感、写增量与累积的不同权限的具体差额；root亲读必要原文、实际Ch17:197/199及前后交接，非作者写后PASS，旧路径/反侧保留，未复现。

### [Entity Copy 2609.35663v1](https://arxiv.org/abs/2609.35663v1)

[必要证据与边界](../_sources/daily-20260929/screening-checkpoint.md) §2–5三pass/边干预与恢复对照；单Qwen/有限模板下的necessary/sufficient不授一般早层删除或context无信息。 [实际owner](../../../../books/part-02-model/14-self-attention.md)新增context参与准备路由不等于原生context读出提供答案的具体差额；root亲读必要原文、实际Ch14:231/233及前后交接，非作者写后PASS，旧路径/反侧保留，未复现。

### [Rubric IRT 2609.35646v1](https://arxiv.org/abs/2609.35646v1)

[必要证据与边界](../_sources/daily-20260929/screening-checkpoint.md) §3–5正单调/条件独立与局部Fisher界；MAP不继承likelihood保证，半预算退步、RPN校准/judge成本保留。 [实际owner](../../../../books/part-04-training-system/31-rlhf.md)新增条件latent测量与冻结测量器的criterion信息预算的具体差额；root亲读必要原文、实际Ch31:208/210及前后交接，非作者写后PASS，旧路径/反侧保留，未复现。

### [SparseOPD 2609.34386v1](https://arxiv.org/abs/2609.34386v1)

[必要证据与边界](../_sources/daily-20260929/screening-checkpoint.md) §2–4/B4保聚合mass/zero-sum而非exact densegradient；full forward/backbone仍需，extra backward allocation不等总显存收益，完整step反而更慢。 [实际owner](../../../../books/part-04-training-system/29-sft.md)新增全correction观察和有符号稀疏head微分分离的具体差额；root亲读必要原文、实际Ch29:389/391及前后交接，非作者写后PASS，旧路径/反侧保留，未复现。

### [ProbeQuant 2609.33923v1](https://arxiv.org/abs/2609.33923v1)

[必要证据](../_sources/daily-20260929/screening-checkpoint.md) §3–4.6线性trace与非线性传播分开，真实activation局部目标更准确不保证混合位宽模型更好；budget低估/完整文件与成本独立验收。 [实际owner](../../../../books/part-05-inference-system/49-tensorrt-llm.md)补isolated uncertainty、input secondmoment与downstream目标不同权限的具体差额，root已亲读必要原文、实际Ch49:851/853及前后写后PASS；旧路径保留，未复现。

### [Reset Is Not Recovery 2609.33672v1](https://arxiv.org/abs/2609.33672v1)

[必要证据](../_sources/daily-20260929/screening-checkpoint.md) §3–8/10 aggregate标准非逐item恢复率；pressure和自己旧answer混杂，gold/delete仅诊断上界。 [实际owner](../../../../books/part-07-agent/75-context.md)补reset事件不等于effectivecontext恢复，以pairedclean核残余影响的具体差额，root已亲读必要原文、实际Ch75:549/551及前后写后PASS；旧路径保留，未复现。

### [LLaDA-Guard 2609.33634v1](https://arxiv.org/abs/2609.33634v1)

[必要证据](../_sources/daily-20260929/screening-checkpoint.md) §3–4/B1/G learned下界不继承true NP证书；sameweights scoring不证训练因果，多mask成本/误拒/泄漏保留。 [实际owner](../../../../books/part-06-ai-infrastructure/72-security.md)补labelconditional重构证据域与verdict权限的具体差额，root已亲读必要原文、实际Ch72:546/548及前后写后PASS；旧路径保留，未复现。

### [World-Model Post-Training Audit 2609.33335v1](https://arxiv.org/abs/2609.33335v1)

[必要证据](../_sources/daily-20260929/screening-checkpoint.md) §2–4/A1–2仅ALFWorld/VWA；GT/MIS固定recipe非全cost，COIN不授普遍randomreward有效。 [实际owner](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)补正确预测内容与额外优化、selection与coverage归因拆开的具体差额，root已亲读必要原文、实际Ch25:731/733及前后写后PASS；旧路径保留，未复现。

### [Perturbed Documents 2609.33642v1](https://arxiv.org/abs/2609.33642v1)

[必要证据](../_sources/daily-20260929/screening-checkpoint.md) §2–4文档改写与teacher/judge仅依赖proxy，不证无记忆/无污染；teacher选择/RL有退步，构造非免费。 [实际owner](../../../../books/part-04-training-system/27-data.md)补同question/rubric的with/without文档双侧admission门的具体差额，root已亲读必要原文、实际Ch27:1008/1010及前后写后PASS；旧路径保留，未复现。

### [Event-Set Completion Distillation 2609.34738v1](https://arxiv.org/abs/2609.34738v1)

[必要证据](../_sources/daily-20260929/screening-checkpoint.md) §3–5 native mass与emptyset loss0；COUF局部，99%是16轨迹visitedmass，非全任务。 [实际owner](../../../../books/part-04-training-system/29-sft.md)补实际child completion集合总概率不同于单token配给的具体差额，root已亲读必要原文、实际Ch29:261/263及前后写后PASS；旧路径保留，未复现。

### [Torch-PIM 2609.34657v1](https://arxiv.org/abs/2609.34657v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34657v1) §4.1–4.4/5–6 的必要证据与直接反侧：Loop/nest 与 allocation/alias 绑定后再比较实际 host 时间与保守 PIM 上界；实 CPU+模拟 PIM、同集合阈值拟合和非单调/变慢反侧均保留，不授实芯服务加速。逐 nest 与更细 basic-block 的成本分开。

与现有正文相比，新增的是“Lowering 产生的实际 loop nest 决定放置候选域与 host profile 权限”而非同主题材料列表；已落实到 `INFER-TENSORRT-LLM` [Ch49 lowering→dequantization](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_N20_23_PRE.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [SpecStream 2609.33184v1](https://arxiv.org/abs/2609.33184v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.33184v1) §4.1–4.3/5 的必要证据与直接反侧：CPU 复制成功才推进 history 边界并回收 GPU；每 query/head 各自 m/l/a，在共同 reference 下合并。同 GPU draft 逐 token ACK/时限准入不隔离 L2/带宽；质量接近不授 bitwise，acceptance 增仍可能吞吐降，长历史逊全GPU路径。

与现有正文相比，新增的是“仅迁移已提交历史、多 query 流式验证与 target 优先准入”而非同主题材料列表；已落实到 `INFER-SPECULATIVE-DECODING` [Ch48 memory-budget→drafter](../../../../books/part-05-inference-system/48-speculative-decoding.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_N20_23_PRE.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Planarian 2609.35366v1](https://arxiv.org/abs/2609.35366v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35366v1) §4.3–4.5/6.1–6.3 的必要证据与直接反侧：支持域内先拒不可补偿请求、SQL pre-image/日志绑定，再等 inflight、冻结并 capture；这不是恢复成功证书。仅逆序 undo 的远端不允许 children 并发共用变更，真正分支需 service-side 支持；tenant 隔离、锁/日志成本和人工 reconciliation 保留。

与现有正文相比，新增的是“预先可补偿操作与 tool-boundary 联合 capture，不自授远端 fork”而非同主题材料列表；已落实到 `AGENT-WORKFLOW` [Ch81 AgentRewind→Waypoint](../../../../books/part-07-agent/81-workflow.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_N20_23_PRE.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Dynamic Flow, Static Graph 2609.34727v1](https://arxiv.org/abs/2609.34727v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34727v1) §4/7 的必要证据与直接反侧：非前缀近似复用与 exact prefix 分开，新 token 总需重算；离线 per-graph latency 驱动有限 DP，不是按调用次数或复用率直接授收益。Qualcomm/小模型的 QA 退步、全部复用更差、profiling/搬运成本与 full-prefill fallback 保留。

与现有正文相比，新增的是“固定图容纳选择性 KV 重算，并按实测调用成本规划 chunks”而非同主题材料列表；已落实到 `INFER-TENSORRT-LLM` [Ch49 静态图→基础优化](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_N20_23_PRE.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [SPIMOE: Exploiting Hybrid Sparsity for Reasoning MoE Inference on Heterogeneous PIM Architectures 2609.34612v1](https://arxiv.org/abs/2609.34612v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34612v1) §3.2–3.4/4.1–4.4 的必要证据与直接反侧：phase/depth、expert pruning 与 SRAM/HBM 分工改变路径；prediction 是 hint，selection 少读不等释放 KV。模拟/综合非实芯，长序列无 sparse 反慢、uniform pruning 退步。Ch21/49/54 已解释质量/真实驻留/完整执行预算；新的局部 recipe 和联合模拟只保留报告，不声称全文已有。

最终仅报告，不把“已有相关原则”冒充整篇新实验已在书中。具体对照为 [Ch21](../../../../books/part-02-model/21-moe.md) 的phase/capacity、[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的联合编译与 [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 的selection/驻留分账。 本次局部测量保留，不为制造diff重复机制。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_A.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [PolyCIM: Improving Data Reuse in Digital CIM Accelerators with Polyhedral-Based Compilation 2609.34351v1](https://arxiv.org/abs/2609.34351v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34351v1) §3/4 的必要证据与直接反侧：access-matrix nullspace 暴露 reuse；affine realignment/pre-tiling 将其变成阵列可映射结构，不把降低 macro traffic 当完整执行加速。CNN 模拟、微弱/退步收益、浮点非 bitwise、离线与成熟编译 fallback 保留。

与现有正文相比，新增的是“非轴向 reuse 先仿射 realignment，再映射有限 CIM/layout”而非同主题材料列表；已落实到 `INFER-TENSORRT-LLM` [Ch49 Nautilus→Persistent Executor](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_A.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Tool Waiting and Re-arrival in Compile-Time-Static LLM Serving: Cost Mechanisms and Configuration Selection 2609.34663v1](https://arxiv.org/abs/2609.34663v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34663v1) §II/III-A–C及评价反侧的必要证据：同一 batch/slot 配置改变逐步成本也改变重返时点，dummy/cache 共池与真实请求互相作用。先共同优化 bucket 与 active membership，而非独立最大 batch；有限静态 backend 的代理成本不等实际 occupancy/SLO，原动态策略共存。

与现有正文相比，新增的是“静态 bucket 与内生 tool re-arrival 联合决定 padding/驻留成本”而非同主题材料列表；已落实到 `INFER-CONTINUOUS-BATCHING` [Ch46 trade-off→工程判断](../../../../books/part-05-inference-system/46-continuous-batching.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_A.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Beyond Energy: When Sustainability Dimensions Reshape LLM Serving Decisions 2609.35569v1](https://arxiv.org/abs/2609.35569v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35569v1) §2 Eq2–6及实验边界 的必要证据与直接反侧：固定地域/时间/正强度时运营能量与排放排序相同；跨部署寿命/embodied 差额才可能改排序，pairwise crossover 不授全候选最优。sunk fleet 与新采购分账，固定系数/寿命假设、数据不确定及实际路由权限保留。

与现有正文相比，新增的是“固定部署运营排序与跨部署 embodied crossover 分账”而非同主题材料列表；已落实到 `PLATFORM-COST` [Ch70 Unit Economics 生命周期→需求反弹](../../../../books/part-06-ai-infrastructure/70-cost.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_A.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Beneath the Tokens: A Performance Engineering Study of Multi-Token Prediction in GPU-Accelerated LLM Inference 2609.35188v1](https://arxiv.org/abs/2609.35188v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35188v1) §3.1–3.5/4.3–4.4 的必要证据与直接反侧：Gemma4-E4B W4A16/assistant、depth2、单A10G单请求、9 prompts×20 repeats×2；AR先于MTP，profile与clean测量分开。GEMM单次不快但有效token摊销下降，是Ch48/49已有机制的局部验证，不构成新长期结论或生产SLO，故仅报告。

最终仅报告，不把“已有相关原则”冒充整篇新实验已在书中。具体对照为 [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的每target forward有效token及验证成本、[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的launch/graph分账。 本次局部测量保留，不为制造diff重复机制。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_A.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [DPS: Dual-Mode Precision LLM Serving with Semi-Unified Memory 2609.34380v1](https://arxiv.org/abs/2609.34380v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34380v1) IV-A–D/Alg1/V 的必要证据与直接反侧：residual 全部恢复后才提交 full，一个 forward 共用模式但请求历史可混精度；KV mapping 保留避免 inflight/free race。effective pass@1 含SLO而非纯质量，低压力/静态FP8反侧、host传输/graph成本保留。

与现有正文相比，新增的是“persistent weights/residual/KV 非对称共享与 forward 模式提交”而非同主题材料列表；已落实到 `INFER-GPU-MEMORY` [Ch54 双模式 Weight 与 KV](../../../../books/part-05-inference-system/54-gpu-memory.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_B.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Where Activation Sparsity and KV-Cache Sparsity Cross in LLM Decoding 2609.33889v1](https://arxiv.org/abs/2609.33889v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.33889v1) §3–7 的必要证据与直接反侧：full weights/KV 仍驻留，省读取不授容量；batch union/dtype 改 byte crossing，校准 kernel/selection 改 latency crossing。同高效 dense 对照、远距检索反侧、PPL不等任务等价与短输出摊销保留，不给固定context阈值。

与现有正文相比，新增的是“weight-read/KV-read 的 byte 交点还须质量和 kernel 成本校准”而非同主题材料列表；已落实到 `INFER-GPU-MEMORY` [Ch54 少读 Weight 与少读 KV 的交点](../../../../books/part-05-inference-system/54-gpu-memory.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_B.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Just Let Linear States Forget the Distant Past: Prefix Caching via SuffixReplay for Hybrid LLMs 2609.33477v1](https://arxiv.org/abs/2609.33477v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.33477v1) §4–7/9 的必要证据与直接反侧：group input sidecar 而非旧 exact state，完整attention KV 复用；页/transfer完成后发布，消费者wait各stream，缺失回full-prefill/live state直接复用。质量比不等token/state等价，OLMo/RULER及exact-hit性能退步、graphs/headroom成本保留。

与现有正文相比，新增的是“按 linear group 保存输入锚点，近似 replay 与发布边界分开”而非同主题材料列表；已落实到 `INFER-KV-CACHE` [Ch45 Group 输入锚点→Video cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_B.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [BEHAVE: Functional Behavior Modeling Enables Self-Improving Agents for Hardware Design and Verification 2609.34785v1](https://arxiv.org/abs/2609.34785v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34785v1) §3–4/B.4–5 的必要证据与直接反侧：输入/reset/输出mapping固定，顺序默认保留、仅spec授权重排，timing另验；agent自写RTL与BehaviorIR一致不授真值。有限stimulus pass、coverage和bounded/unknown分开，支持面窄、不采用曲线算法因果或真实芯片交付。

与现有正文相比，新增的是“允许 transaction timing 差异但双产物都须独立 hidden gold”而非同主题材料列表；已落实到 `PLATFORM-EVALUATION-SYSTEM` [Ch66 Transaction oracle→Dense Process](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_B.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Argus: Agentic, Reference-Calibrated, Tree-Guided, System-Software-Level Bottleneck Localization 2609.35508v1](https://arxiv.org/abs/2609.35508v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35508v1) §2–4 的必要证据与直接反侧：五victim×四perturber×三repeats的60干扰样本不授生产false-alarm；missing tree导致pf_cow abstain不等健康，微probe成本不等全服务无开销。Ch69已有reference/deviation只作候选和call-chain/干预分权；新工程矩阵仅报告，不说全文已覆盖。

最终仅报告，不把“已有相关原则”冒充整篇新实验已在书中。具体对照为 [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) 的同观测对象reference、deviation仅作候选与call-chain/干预验证。 本次局部测量保留，不为制造diff重复机制。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_B.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Hardware-Aware Features for CUTLASS Kernel Selection 2609.35587v1](https://arxiv.org/abs/2609.35587v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35587v1) §3–5/5.5 的必要证据与直接反侧：静态合法性筛选的有限catalog只提出选择，实际编译/执行须验收；布局同base shape留出，shortlist best不同近全量oracle。regret和execution coverage同报，FP8/fusion负侧、迁移目标测量成本保留，不把失败请求解释为全catalog空。

与现有正文相比，新增的是“candidate-induced 硬件代理排序、shape-group 留出与执行 coverage”而非同主题材料列表；已落实到 `INFER-TENSORRT-LLM` [Ch49 硬件行为代理→Tensor Core层级](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_TAIL_B.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Semantic Prefix Oracles 2609.35425v1](https://arxiv.org/abs/2609.35425v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35425v1) §2.2–4/6 的必要证据与直接反侧：稳定矛盾才安全剪枝，Live不提供completion witness；dead-end freedom/token lift另需productivity/type覆盖/拼写/词表。有限differential不等实现证明，STLC/tool反侧与syntax/compiler fallback保留，不授行为真值。

与现有正文相比，新增的是“语义 prefix 安全剪枝与可完成性是两份合同”而非同主题材料列表；已落实到 `INFER-SGLANG` [Ch51 Structured Generation→Adapter readiness](../../../../books/part-05-inference-system/51-sglang.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_TAIL.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Rubric-Calibrated Preferences 2609.35739v1](https://arxiv.org/abs/2609.35739v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35739v1) §3.1–3.4/4.1–4.5/6 的必要证据与直接反侧：共享2PL rubric下正affine尺度保持query内顺序，criterion概率提供gain不是真值。单doc不含冗余/互补，同源judge偏差不消失，近差额/独立标签fallback保留；不重复Ch31的RL信息预算。

与现有正文相比，新增的是“query内BT排序与跨query单位/原点分开校准”而非同主题材料列表；已落实到 `PLATFORM-EVALUATION-SYSTEM` [Ch66 Judge Ranking→Route/defer](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_TAIL.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [SpeakGR 2609.35430v1](https://arxiv.org/abs/2609.35430v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35430v1) §3–5/Appendix B 的必要证据与直接反侧：学生text-only rollout，原base同prefix给teacher→student KL，text subset重归一；teacher不生成suffix，adaptive只改下一步权重。有限检索/文本、recall退步及matched-weight限制，不授全能力或完整RAG。

与现有正文相比，新增的是“扩SID词表后分开检索正确与原文本条件分布保护”而非同主题材料列表；已落实到 `TRAIN-SFT` [Ch29 Occupancy→共享Trace](../../../../books/part-04-training-system/29-sft.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_TAIL.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [TRACE 2609.33517v1](https://arxiv.org/abs/2609.33517v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.33517v1) §3/4.2–4.6/6/C.4–5 的必要证据与直接反侧：departure checkpoint/absence delta绑定epoch，预算内缺critical obligations就reset/block，private experience需source再准入。authenticated view不认证事实；显式替换未稳定领先、长缺席/漏失效反侧和成本保留。

与现有正文相比，新增的是“return epoch 下逐项有效不等整组关键义务覆盖”而非同主题材料列表；已落实到 `AGENT-MEMORY` [Ch77 Memory Read Recency→累计披露](../../../../books/part-07-agent/77-memory.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_TAIL.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Revision, Not Restart: Revisable Visual Plans for Closed-Loop World–Action Models 2609.35439v1](https://arxiv.org/abs/2609.35439v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35439v1) §3–5 的必要证据与直接反侧：facts/旧proposal、root坐标和checkpoint分离，Bridge冻结velocity+residual修未执行prefix，所有模式按当前事实重解action。经验discrepancy不是安全，均值降伴p95升、消融归因有限及任务退步保留；独立controller拥有提交。

与现有正文相比，新增的是“保存visual solver路径，用真实feedback修订未执行计划再解动作”而非同主题材料列表；已落实到 `MULTIMODAL-EMBODIED-VLA` [Ch26 World-action→Future-to-Action](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_ROOT_PREP.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining 2609.35652v1](https://arxiv.org/abs/2609.35652v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35652v1) §3/4/6.1–6.3 的必要证据与直接反侧：输出parameterization不等objective/sampling空间；同网络/数据/noise/loss且no raw-input skip的低秩条件比较。synthetic allocation给定不等学会协调，有限机器人消融有退步，不授普遍head优势或物理安全。

与现有正文相比，新增的是“common endpoint loss下clean-head/velocity-head改变noise burden”而非同主题材料列表；已落实到 `MULTIMODAL-EMBODIED-VLA` [Ch26 固定点decoder→endpoint initialization](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_ROOT_PREP.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Rethinking Causal Action Tokenization with Conditional Annealing in Flow Matching 2609.35469v1](https://arxiv.org/abs/2609.35469v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35469v1) §3–5/Appendix C 的必要证据与直接反侧：noise起点全部codes可读，随后移前留后，早影响存在action state；decoder/tokenizer冻结而AR CE仍更新backbone。matched annealing和native swap支持阶段效应，不授唯一语义/物理因果，更多codes与具体任务退步保留。

与现有正文相比，新增的是“flow阶段绑定code可见性形成ordered increments而非物理因果”而非同主题材料列表；已落实到 `MULTIMODAL-EMBODIED-VLA` [Ch26 离散codec→粗planner/refiner](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_ROOT_PREP.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [Signal or Noise? Modality Contribution and Cooperation in Multimodal GraphRAG 2609.35304v1](https://arxiv.org/abs/2609.35304v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.35304v1) §3–6.2/7–8 的必要证据与直接反侧：只将允许subset支持的edge/chunks交reader，在固定图/排序下测贡献与合作。V∅是组内most-frequent gold predictor不是空context；负交互不独辨冗余/干扰，有限两模态DocVQA/CI切片不授固定淘汰或部署router。

与现有正文相比，新增的是“supporting-edge subset admission与明确baseline的模态交互诊断”而非同主题材料列表；已落实到 `AGENT-RAG` [Ch76 多模态admission→Escalation](../../../../books/part-07-agent/76-rag.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_ROOT_PREP.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

### [MASTraceBench: Diagnosing Collaboration Gains through Proposal Trajectories in LLM-Based Multi-Agent Systems 2609.34496v1](https://arxiv.org/abs/2609.34496v1)

采用 [精确v1 HTML](https://arxiv.org/html/2609.34496v1) Multi-Layer Metrics/Experiments/Ablation 的必要证据与直接反侧：与strongest initial、各proposer初终及strongest final分别比较，AL可负，dynamic episode和state decision分母不同。共同backbone/代理分数/不等tokens不授一般因果，CLEARS w/oCCE预算混杂仅报告；保equal-budget单agent与独立verifier。

与现有正文相比，新增的是“initial→final proposal→aggregate分三层质量账”而非同主题材料列表；已落实到 `AGENT-MULTI-AGENT` [Ch82 Evaluation成本表→条件分支](../../../../books/part-07-agent/82-multi-agent.md)，原论证与回退条件保留，实际写入经非作者POST通过。完整范围、评价条件及反证见 [必要审阅记录](../_sources/daily-20260929/V3_THEME_ROOT_PREP.md)。性能/质量结果是作者披露而非本项目复现；未披露的部署条件为 Not Disclosed，不据此授跨配置结论。

补充窗审阅自此开始，原始日期及修订对照见[补查证据](../_sources/daily-20260929/SUPPLEMENT_20261121.md)。未披露的部署精度、输入/输出、并发或 SLO 不据论文标题、产品默认值或推算补齐；实验结果为作者报告，不是这里的运行验证。

### [StarWM 2609.30667v1](https://arxiv.org/abs/2609.30667v1)

[精确 v1](https://arxiv.org/html/2609.30667v1) §3.2–3.3/§4.1–4.3：同一注意力图把候选状态位置交给动力学与双流解码，两个消费者取 stop-gradient 副本，使重建不训练路由。与 DreamerV3、DenoisedMDP、Iso-Dream++、R2-Dreamer 比较同观测分辨率和训练预算、三个随机种子；NoisyShape 可由容易重建的对象自然定位，DMC 随机与连续背景不能混为一组。默认分支在随机视频干扰有优势，连续背景下 R2-Dreamer 在多数任务更好；另用任务 reward 的分支不可与默认无 reward 路由混算。保被动对象、空间粒度及额外解码成本。具体缺口已写入 Ch25 的视频监督段与 Review notes，独立写后通过。

### [The KV Cache Is the New Memory Wall 2609.30854v1](https://arxiv.org/abs/2609.30854v1)

[精确 v1](https://arxiv.org/html/2609.30854v1) §3.2–3.5/Table 4–5/App. C.3–C.4：以每步读一次权重和一次每请求历史 KV 的假设，流量交点随 batch 增大而左移，交点和重量/历史能否在设备上同时驻留是不同判据。三种硬件链路是厂商规格和 placement 估算；B200 上 Llama-3-70B BF16 以 128k token 为代表工作量，多个批量情形的理想化流量对比不表示相应 full-resident 配置实际可放下。忽略解包/gather 的导出速度、跨论文作者报告的质量和实测服务不能串接。既有 [Ch54 的 Weight/KV 交点](../../../../books/part-05-inference-system/54-gpu-memory.md#少读-weight-与少读-kv-的交点)已先分流量/驻留再校准固定开销；本报告保留解析对照及边界，不加 Books。

### [MemProbe 2609.30558v1](https://arxiv.org/abs/2609.30558v1)

[精确 v1](https://arxiv.org/html/2609.30558v1) §3.2、§4.1–4.2、§5.2–5.5：干扰、错误消息、巩固强度和重激活窗口各自控制记忆何时更新或保留；56 个 episode、1,246 按序 sessions、224 问题、六个系统在同输入协议下另有 reader 更换消融。换较弱 reader 绝对分下降而多数排序保持，不能把源归因/更新失败都归给写者或采用某个系统。诊断需要构造干预历史、记录原始证据和单独评价 reader，非线上行为发生率。仅留报告的窄评价实例，不写为新记忆执行机制。

### [HybridInfer 2609.30270v1](https://arxiv.org/abs/2609.30270v1)

[精确 v1](https://arxiv.org/html/2609.30270v1) §III.A–G、IV.B–D、V.B–D：Android Snapdragon 设备的热余量与复杂度桶驱动三层选择（手机 Llama 3.2 3B、局域网 Llama 3.1 8B 检索增强、云 GPT-4o）。去掉本地性奖励，离线最优分支倾向全卸载，不等“热路由已自然做到隐私/成本最优”。目标题集 210，学习策略只取得部分完成样本（n=87），冷却后故障仍可出现，不能把长请求遗漏当低延迟，亦不能认定热本身导致这套 OpenCL 失败。成本含跨层数据与风险、画像、等待；维持热硬门及实际可行性核对。只报这项选层和冷态反例，不外推为通用调度器。

### [TalkMesh 2609.30578v1](https://arxiv.org/abs/2609.30578v1)

[精确 v1](https://arxiv.org/html/2609.30578v1) §3–5.2/§6：冻结基座，独立置信度头和消息/修订策略；与独立 self-consistency 和仅加权 rerank 对照，三 Agent 最多六个生成结果能匹配部分 32 样本投票，但生成数不是 token、墙钟、消息通信或统一预算。作者测 SmolLM3-3B/Qwen3 小模型的有限数学集，最大训练人数与评估扩展不同；重评分只作为有限防御观点，不提供攻击或复现路径，信号仍会失准。本次只报告“可交换可验证信息”相对重复采样的条件性收益，不给任意共享消息授可信或因果权。

### [RWTD 2609.30840v1](https://arxiv.org/abs/2609.30840v1)

[精确 v1 PDF](https://arxiv.org/pdf/2609.30840v1) §4–6/Proposition 5.1–5.2：先分别 reward-tilt 当前与参考分布，再混合并在特征空间把同输入生成结果连到 transport targets，执行固定点回归。需精确二次成本 OT、有限二阶矩与绝对连续等条件的 population 固定点不变性，不是有限采样、近似特征或参数训练的收敛证书。作者 SANA Sprint 1.6B 的 GenEval 从 0.73 到 0.80，独立 HPSv2 对齐时 GenEval 为 0.75；奖励任务、指标与采样重复不能合并为所有 reward 的净收益，预训练参考和 OT/reward 评分另计。分布推导及模型案例只报告。

### [LW2S 2609.30734v1](https://arxiv.org/abs/2609.30734v1)

[精确 v1](https://arxiv.org/html/2609.30734v1) §3.2–3.6、§4、§5.1–5.5：给同 prefix 执行不同的跳步干预，对不同 action 建模并用 held-out 来源校准，域内 guard 拒早跳后可能看到另一决策。受控适用性针对完整选定 continuation，而非把每个局部 gate 的改善相加。对照按同已记录轨迹、数据分割、reward parser 与 token 计账；同意不排除共享错误，实验代码 checker 也不是所有外部动作的可验证条件。离线生成反事实、训练校准与在线 guard 需要预算，未测生产长尾。本报告保留有限流程结果，不把选择器当跳过任意安全步骤的授权。

### [SPSD 2609.30936v1](https://arxiv.org/abs/2609.30936v1)

[精确 v1 PDF](https://arxiv.org/pdf/2609.30936v1) 方法与 Table 1、Fig. 3：MuZero 类专家生成状态、候选/回复与搜索价值，学生在自身前缀的决策处吸收结构信息。Qwen3-4B-Base 六数学集平均 24.1→36.6，规则专家蒸馏 33.9，搜索版在 OlympiadBench 不如规则版；Qwen3-8B 强思考设置数学接近饱和，幅度不复用。规则/搜索专家、on-policy 蒸馏与预算共同作用，保留专家先验和完整搜索成本，不能由跨集结果宣称所有领域或成本均提升。仅报告该合成监督实例。

### [Fast Plans, Faithful Actions 2609.30833v1](https://arxiv.org/abs/2609.30833v1)

[精确 v1](https://arxiv.org/html/2609.30833v1) §4.1–4.4/§6.2–6.4/Tables 3–4：完整 waypoint 一次前向、跨 block 仍因果；Rokae 双臂读实时观测再规划，与 LIBERO 中完成旧计划后启动的频率不同。相同 64 action segments、同噪声消除 waypoint endpoint，原后缀式执行器的动作改变量仅为重采样噪声时的 0.6%，说明这条数据配置可能没用好条件。Block-AR 与层内归一调制、phase gate、anti-shortcut 联合训练必须分开评价；真实三任务总体成功率相近，快计划不授物理安全或更可靠操控。原粗计划与连续细动作仍合理，局部诊断仅报告。

### [VLaRL 2609.30868v1](https://arxiv.org/abs/2609.30868v1)

[精确 v1](https://arxiv.org/html/2609.30868v1) §III–VI：冻结经实机示教微调的基座，在任务专用数字孪生中对齐到真实 latent 分布并训练 residual；留真实力、本体、基座 action 与对齐后的 latent 条件。Franka Research 3 四接触任务、两 backbone，Flower 对照中移除 mapper 的推块/叠杯各 40 次均失败，而 full 为 50%/70%；不做真实在线 RL 不等不需实机数据或闭环验证，错误对应的 sim/real 状态仍失配。只有局部实机证据，保守控制和原 VLA 的适用域不被替代。

### [Causeway 2609.30913v1](https://arxiv.org/abs/2609.30913v1)

[精确 v1](https://arxiv.org/html/2609.30913v1) §III–VII：先查已经改变的物体/本体是否落在新任务可启动范围，再使用从示教取得的重入姿态，限有资格的状态写动作流的表示；达到条件后才由原本策略继续，不换解码器、不恢复真实场景。71 个 LIBERO 跨物体任务对、三个时点和三种 architecture，不是独立环境安全认证；真机 xArm 6 的有限任务对依赖示教姿态、当前观测和模型拟合，物体已抓在手/环境显著变化可能失效。重新观察、额外梯度、状态确认与工程保护不能省；只作条件分支报告。

### [AgentWorld 2609.31590v1](https://arxiv.org/abs/2609.31590v1)

[精确 v1](https://arxiv.org/html/2609.31590v1) §3.1–3.5、§4.3–4.5、App. F：在 100 人标任务与 100 增广变体、每任务 3–20 个角色、50+ 轮仿真中，将任务 success 与 CCE 贡献率分开。CCE 从完成目标的动作向后，用评估模型推断哪些行动支撑它，不能替换固定条件下的去除/替换实验；同一分数也不直接等跨角色分工或可靠性。额外日志、依赖识别和人工复核有成本。报告保留“相同成功可伴随不同协作成本”的局部诊断，不当真实环境因果认证。

### [Prompt Format and Distillation Safety 2609.30802v1](https://arxiv.org/abs/2609.30802v1)

仅用精确 v1 的 §4 结果和 Limitations 做防御性发布审阅。作者在三个模型家族及多个自动判分协议中发现，用已知已对齐学生在良性任务蒸馏，也不能沿用原安全验收；模板本身是需要重新核验的训练条件。研究限 LoRA 与现有自动判分，真实用户风险、全参迁移和统一安全基线未证；拒绝代理不等实际伤害。防御上应把数据/模板/适配工件同实际发布路径作为一个版本回归，不给通过其它任务或旧版本评估自动继承批准；不采用削弱控制的设置、攻击流程或操作。现有 Ch72 独立安全门不变。

### [Claude Sonnet 5.5](https://platform.claude.com/docs/en/release-notes/overview#september-28-2026)

平台 09-28 发布合同：thinking blocks 的适用性受模型、对话及账户允许关联限制；请求可成功但无资格块未进入模型，区别于某些功能不再支持而报 400。当前[续做文档](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking)可补说明消费诊断和凭什么重放；不把当前诊断倒填发布日。AWS 同日公告只验证已发布渠道。收益是迁移时识别静默退化；增加账户路由、保持原历史、回退重推理和再次验收成本。无诊断仅可标未验证或按可见历史重开，不自动重放外部 effect。Ch84 原文只涵盖保持 ciphertext、顺序与版本；新增接受/消费对账与账户关联边界已写入，独立写后通过。

### [MiniMax Code 0.5.8](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.5.8)

GitHub published_at=09-28 11:01:41Z，npm 0.5.8=11:47:08.831Z，均落窗，[changelog](https://agent.minimax.io/docs/changelog.md)固定两层行为：用户明确停 session 要停止该会话后台任务并禁止结束通知重启；一般切换与 `/clear` 保留后台工作。发布作证其声明的生命周期，而 release archive 通过的 Linux/macOS 安装和离线 smoke 不覆盖本项目实测、Windows、全部运行中任务或外部执行回滚。从此只能推出通知也要受最新停止意图检查。[Ch81 Cancellation/Resume](../../../../books/part-07-agent/81-workflow.md#cancellation-必须由-scope-owner-发出)已有范围、显式中断意图及不可自动恢复，[Ch84](../../../../books/part-07-agent/84-agent-platform.md)已有会话、前台和受理后台的寿命分责；保版本案例，不另加一条一般机制。

### [Elastic Threshold Attention 2609.20888v2](https://arxiv.org/abs/2609.20888v2)

[精确 v2](https://arxiv.org/html/2609.20888v2#A12) §4.8/App. L/Table 20 补全的是 22 层 H100 float16、批 64 的单步总账；256K/16% union 对 dense FA2 约 2.15×，64K/51.2% union 只有 1.03×。计非注意力、阈值/metadata，另列 prefill 和训练成本；非线上请求端到端或等质量保证。原 [09-21](../21/README.md) 及 Ch14 对阈值、GQA union、概率上界及其适用域未因此推翻，本地硬件适用边界留报告。

### [SimpleMemVLA 2609.05533v2](https://arxiv.org/abs/2609.05533v2)

[精确 v2](https://arxiv.org/html/2609.05533v2#S4.SS3) §4.3/App. B 新增 Piper 双臂实机，固定头视历史／腕视当前，任务有真实示教微调。2 个任务的 10 种条件中，35/60 和 28/40 是真实闭环成功，不等同历史记忆机制独立赢过其他实机基线；失败抓取中识别正确也不是成功。保留实际输入、视觉窗口与推理开销，两种实验域不能合并，不更改一般记忆章节。

### [HaM-World 2605.05951v2](https://arxiv.org/abs/2605.05951v2)

[精确 v2](https://arxiv.org/html/2605.05951v2#A3) App. C 给出远处负面区间、固定 100k checkpoint 做 planner horizon 配对和同状态/同 64 候选诊断；k=20 时四任务预测误差都不再优于 TD-MPC2，长规划成本/回报并非单调，短期排序和首动作回报可仍改善。旧 owner [Ch25 Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout)已解释短 horizon、真实重新锚定和长时误差累积，不必改一般机制；不重计族分。

### [Scepsy 2604.15186v2](https://arxiv.org/abs/2604.15186v2)

[精确 v2](https://arxiv.org/html/2604.15186v2#S7.SS5) §5.2/§7.1/§7.5 新增可变到达率和结构的 test：基于模型共享统计更新资源配置并重启对应实例；4/8 GPU 单工作流 step 的 detection 29–61s 而新分配 138–183s 到位，重启会有约 100s 短时吞吐凹陷。联合工作流中未改负载的另一路可维持吞吐但时延上升；测的是 30 秒分桶均值，不是 tail、不中断热迁移或即刻完成。原 [04-18](../../04/18/README.md)的 ALP 分配代理不重评；本次保所测动态适用条件。

### [VLANeXt Family 2602.18532v5](https://arxiv.org/abs/2602.18532v5)

[精确 v5](https://arxiv.org/html/2602.18532v5) §V–VI/Tables V–IX 中，同组件的移除在不同规模、latent-action、JEPA、world-action 分支分别做，不把模型族排行差额当组件因果。LIBERO 多视图和 chunk 的去除跨配置多数显著退步，但幅度不同，低频或提高 proprioception 不总是头号约束；latent-action 还要匹配额外训练时长，world-action 对照同 WAN2.2-5B 且不保视频监督。实机 Table IV 是另一配置的任务样本，不覆盖全扩展版消融或安全。保验证条件，不把此组实验改作通用 VLA 固定 recipe。

## 5. 缺口与下一步

原滚动窗当时的 **7 组** 外部限制与独立验收保存在[原档](../_sources/daily-20260929/baseline-before-supplement-20261121.md#5-缺口与下一步)，不是补窗的完成声明。MiniMax 0.5.8 精确时间从官方 release 恢复；Sonnet 5.5 以同日上线家族在补窗纳入，AWS 渠道时刻不补写原 Anthropic 博客的确切时刻。主动回查完成于日频和具名修订，补窗已过独立终审，普通待办为零。

本窗终态保留项不用于正面证据、Books 或无遗漏断言，也不作性能或安全保证。定点重开条件如下：

1. [Google Research Publications](https://research.google/pubs/) 只有年度/标题排序，需带日期的官方窗口增量或分页快照，Blog/DeepMind 不代替。
2. [Meta Blog](https://ai.meta.com/blog/) 混排序；需官方日期有序历史列表或明确本窗的具名原文。限定检索不能推零。
3. [Qwen Research](https://qwen.ai/research) 缺官方窗口目录或可定日原文，不能从动态壳、旧 Blog 或 npm 推结论。
4. [Seed Blog](https://seed.bytedance.com/en/blog) 的补窗列表与日期仍缺。另 [Periodic Weak Spots 卡](https://seed.bytedance.com/en/public_papers/periodic-weak-spots-phase-sensitivity-from-chunked-kv-cache-compression)标 09-28 但只转后来 arXiv 正文；需证明早于 arXiv 公告的可读作者全文、独立包／快照及其可靠公开日期。否则 arXiv v1 归实际公告日，不把目录日期当首次公开。
5. [MiMo Blog](https://mimo.xiaomi.com/) 原 5 张具名卡仍需官方带日期的原文或快照，精确身份见原档；不要用网页更新时间、注册表版本或代码仓库停点代替模型技术发布。
6. 混元是明确停止限制，不复访、不换入口；仅获用户解除限制后恢复具名公开材料核验。

正式撤回 [2608.04408](https://arxiv.org/abs/2608.04408)、[2605.25375](https://arxiv.org/abs/2605.25375v2) 已按[共同撤回记录](../_sources/daily-20260929/WITHDRAWAL_20261121.md)去掉受影响旧日的活动采用链，独立核其余有效项目；后者 Ch38 的两条独立原始证据和论证衔接保留。当前四个撤回标记都不评分、不采用，不当外部“正文不可达”。

原窗 RiKFAD [2609.30342v2](https://arxiv.org/html/2609.30342v2) 未见改变 v1 选择的信号；[Google CustomAgents](https://antigravity.google/blog/custom-agents-in-google-plugins)为既有 roles/plugins 包装，不能据 Play 只读例子外推全体只读；CLI0.5.9 局部 UI、状态与计数修复维持原关闭。对应完整原判见原档，不把历史处置改成新增复审。

## 6. 复核

复核者：独立复核（非作者）

结论：通过

独立核对 13 个初版及 5 个重要修订的官方公告分组、2 个机构发布及代表性正反例。验证 StarWM 分离路由梯度与重建梯度并保留失败条件，Sonnet 账户关联和状态消费属于版本接口，Ch25/Ch84 实际写入及两肩复核通过。MiniMax 版本事实不外推任务回收保证，Scepsy 切换反侧保留为报告证据。原 43 条、原窗及旧证据未移动；外部限制与单项撤回更正不重复评分。

作者自检：V3 校验、284 处本地链接及锚点和限定 diff 空白检查通过；原 43 个候选行和整段原证据逐字相同，原档移动后的路径按目录还原核对一致。未 stage、commit 或 push。机器校验不代替语义复核。

原滚动窗独立复核者：sep29_four_pre（非报告作者）。原窗通过时间 2026-10-01T19:10:21+08:00；原 43 项、40 书稿写后链、14 来源/7 隔离及负侧抽样、链接和格式检查见[原独立日级验收](../_sources/daily-20260929/V3_FINAL_REVIEW.md)，不代替补窗终审。
