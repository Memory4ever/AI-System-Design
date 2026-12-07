# Weekly Research — 2026-W19

**规范：** V3
**窗口：** 2026-05-03 ～ 2026-05-09
**窗口说明：** 按 2026-11-22 缺周和仅补遗漏授权，新增按北京时间七个自然日检查。[冻结旧档](./_sources/REUSE.md#旧-iso-周报原件)原窗是 2026-05-04～05-10；其身份、日期、评分和有效证据原地保留，不搬移或换算。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:25:27+08:00

## 1. 结论

跨阶段复用的第一步不是搬 bytes，而是约定这些 bytes 代表哪份状态。SGLang 在异构 Prefill/Decode 张量并行的 NIXL 交接中，不能把 GQA 的跨 rank 副本当作不同 head；递归状态也不能用同一套 KV head 布局。这个差额已写入 Ch55 并由非书稿作者回读。测量也有同样的身份问题：对部署前、部署后的两套任务分别量节时，并不等于允许换任务后总价值增加多少；METR 的三种估计口径已写入 Ch66，并经非书稿作者回读。

本轮审阅 17 个新增周级家族：7 个周频家族（6 深入、1 标准），另 10 个 NSDI 正式发表差额（均标准，按原论文限制）。2 项已整合 Books，其余或已覆盖、或仅作为受限实现和对照保留。[七份已验 Daily 与各日限制](./_sources/REUSE.md#七个日窗)不加总成新候选，旧档 35 条评分不改。发行证据支持精确版本的正确性、制品和功能边界；NSDI 出版证据支持指定版本而不是互联网首发或实机复现。

## 2. 来源覆盖

[日频旧证据与停点](./_sources/REUSE.md#七个日窗)和[周频原始入口、日期、排除](./_sources/WEEKLY_SCAN.md)是复查入口。已检查只表示该实际切片，非历史全集。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 Daily Research/具名原文和实际历史止点；GPT-5.5 Instant 与 voice 事件不重列 | 受阻 | 个别目标日 Research 历史段不全 |
| SRC-ANTHROPIC | 复用 Research 的具名日期、NLA/Teaching Claude why 及实际条目 stop | 受阻 | 05-03 等历史 publication 段保原审限制，不以相邻两日或具名博客补齐 |
| SRC-GOOGLE-AI | 复用 DeepMind 与独立 Research Publications 实际片段和具名证据 | 受阻 | 独立 Publications 日级历史段、部分仅月级机构页 |
| SRC-META-AI | 复用 Research/Publications 实取、具名原文及定点查询 stop | 受阻 | 动态历史目录未获有界段，非零命中 |
| SRC-QWEN | 复用官方新 Blog/API 语言切片、具名原文及各日边界 | 受阻 | 能复得的 API 有限；05-03 等时段旧 Blog 动态目录不全 |
| SRC-DEEPSEEK | 复用官网 News、API changelog 和具名材料各日止点 | 受阻 | 05-03 历史日级 Research 索引等不以更新流水替代 |
| SRC-MOONSHOT | 复用 Kimi Blog、组织页、具名 API 原件；#178 日期按实证 | 受阻 | 2026-05 日级 Blog/组织研究历史目录不全 |
| SRC-TENCENT-HUNYUAN | 只复用日级已有状态与范围，当前整源明确停止 | 受阻 | 不请求、不重试、不替代、不委派 |
| SRC-ZAI | 复用 Research 实际夹窗、发布说明和具名事件 | 已检查 | 限各日报已见媒体，非全历史 |
| SRC-BYTEDANCE-SEED | 复用每日 Research 与 Papers 实际分页、已得 date/DOI 界和版本；1667 不另评级 | 受阻 | 个别日级历史目录与具名首正文资格依日级保留 |
| SRC-BAIDU-ERNIE | 复用正式技术 Blog；ERNIE 5.1 05-09 真实事件与 05-09 日报同件去重 | 已检查 | 不把具名正式发布外推到仓库全部历史 |
| SRC-XIAOMI-MIMO | 日级 Paper、组织页与 Blog 实际响应，设备新闻只作线索 | 受阻 | 可读的历史 Blog 日期和停止点不足 |
| SRC-MINIMAX | 复用中英文 Blog 及 Agent Tech 各日已有范围 | 受阻 | Agent Tech 个别日期历史子入口仍缺 |
| SRC-ARXIV | 复用七日实际主题、官方日公告或联合证据；只定点去重旧档与周源具名论文 | 受阻 | 不补造日期或填平原 §5 的公告/早稿/精确版本缺口 |
| SRC-MISTRAL | News 05-22 Studio/Medium 3.5 条目→04-27 Workflows；核官方 changelog 邻段和本页壳日期 | 已检查 | 确切日期见原件，不以 CMS 发布日当论文或模型首发 |
| SRC-AI2 | Papers 精选；Latest 05-13→05-08 EMO→05-05 MolmoAct2→04-30；OMAI 旧档具名 | 受阻 | Latest 及具名原件不代替完整历史 Papers 主题切片 |
| SRC-BLACK-FOREST-LABS | Research 当前公开卡；Blog 05-14→05-07 FDE，读核心正文 | 已检查 | 客户部署经验不推断模型算法或可比性能 |
| SRC-PHYSICAL-INTELLIGENCE | 用户授权停止，未检查也未替代 | 受阻 | 只在获得合法原始材料或明确解除时定点重开 |
| SRC-WORLD-LABS | Research 06-03→04-14 Spark→03-03 邻段 | 已检查 | 限公开有日期目录 |
| SRC-SSI | Updates 可见三卡，2026-07→2025-07 | 已检查 | 公开 Updates 范围 |
| SRC-REFLECTION-AI | 独立 Blog 2026-10-05→2025-08-09 的发布分页 | 受阻 | Newsroom 明确停止，已见 Blog 不用作该子源替代 |
| SRC-AMI-LABS | Updates 公开发布为 03-10 launch，未将构建时间计入研究 | 已检查 | 限公开列表 |
| SRC-THINKING-MACHINES | Connectionism 05-11→2025-10-27；后出的交互模型事件不移动 | 已检查 | 仅已见研究卡 |
| SRC-PRIME-INTELLECT | Blog 05-12 renderers→05-07 Lab/Ramp→04-20；核两份在窗核心 | 已检查 | GA 和单客户验证不证明统一平台的新机制或收益归因 |
| SRC-SAKANA-AI | Blog 05-11→05-09→04-30；twell 的正式博客、技术页和精确 arXiv 身份 | 已检查 | 早稿与投稿时间不转称在窗修订公开或新代码发布 |
| SRC-RECURSIVE | Recent Stories 首屏 05-13/14 公司线索→06-11 技术稿 | 已检查 | 不据此推断未公开内部研发 |
| SRC-MIND-LAB | Updates 05-29→04-30→04-23；不打开既有受限跳链 | 已检查 | 只限可见有日期 Updates 与已具名原历史条目 |
| SRC-SAND-AI | Sand.ai 组织/MAGI-1 Releases 空卡；MagiAttention 05-21 v1.1.1→02-28 v1.1.0 | 已检查 | 只证明正式发行，不排除普通提交 |
| SRC-EVERMIND | EverMind Blog 06-08→04-27；EverOS 公开稳定软件随后 06-06 | 已检查 | 未见本期同正件新事，不用后来的标签代说明首发 |
| SRC-METR | Research 05-11→05-08→04-10、Updates 05-08 风险评估复核、Notes 邻段 | 已检查 | 技术命题与调查、自报告、评估代理分开 |
| SRC-PYTORCH | Releases p1 v2.12.0→v2.11.0，以 release 时间查断面 | 已检查 | 不扫普通合入 |
| SRC-MEGATRON-LM | Releases p2 `core_v0.17.1`→`26.04-alpha.rc2`→`26.04-alpha.rc1`，核 RC 变更 | 已检查 | Alpha 与稳定 Core 同列不等同版本或兼容保证 |
| SRC-DEEPSPEED | Releases p1/2 v0.19.1→v0.19.0→v0.18.9，定位 ZeRO 两处纠错 | 已检查 | 未运行上游测试或实测吞吐 |
| SRC-VERL | Releases p1 v0.8.0→v0.7.1 | 已检查 | 不将相邻 rollouts 底层库的新发版计入 verl |
| SRC-VLLM | Releases p2 0.20.2→0.20.1→0.20.0；确认 0.20.1 原件同旧档 | 已检查 | 0.20.2 是北京时间 05-10，不能把其重新启用移入本窗 |
| SRC-SGLANG | Releases p2 v0.5.12→0.5.11→0.5.10.post1；核 0.5.11 同号 PyPI、NIXL 修正 | 已检查 | 软件上传与 GitHub 说明相差一日，不重复计数 |
| SRC-TRITON-LANGUAGE | Releases p1 v3.7.1→3.7.0→3.6.0；核 Blackwell 描述符及 MMA verifier | 已检查 | 仅 Triton language，不是推理服务器 |
| SRC-FLASHINFER | PyPI 0.6.10rc1→0.6.10／post1→0.6.11／rc1→0.6.11.post1；核三个精确 tag | 已检查 | 不把整份发行、编译组合或性能当全部验证 |
| SRC-NCCL | Releases p2 2.30.4-1→2.30.3-1；Inspector 05-07 同旧档事实 | 已检查 | 博客是插件观测说明，不代表当周 core release 或网络根因 |
| SRC-HF-TRANSFORMERS | Releases p3/4 5.8.1→5.8.0→5.7.0；精确 tag 与 package 核 Gemma Assistant | 已检查 | 官方软件入口不替代被拒 HF Papers 页 |
| SRC-KSERVE | Releases p1/2 v0.17.1→v0.18.0 | 已检查 | 05-22 新维护发布不看提交签名提前归属 |
| SRC-RAY | Releases p1尾/p2 2.56.0→2.55.1 | 已检查 | 限正式项目 release，不将 contrib 提交纳入 |
| SRC-MCP | 规范 Releases p1：`2026-07-28-RC` 实际 05-29，向前到 `2025-11-25` | 已检查 | 规范公布不等各 SDK/当期普通 PR；不轮询版本史 |
| SRC-USENIX | NSDI 05-04–06 正式程序、按主题查定位与论文证据，[证据和停止](./_sources/NSDI.md) | 已检查 | 公开会议事件不替代首公开；只处理与七个 Part 主线直接相连的正式文章，不全扫其他论文或海报 |
| SRC-OPENREVIEW | 仅复用日报和旧档精确限制，不触达被拒项 | 受阻 | 需要具名同版本原始公开材料或明确解除访问停止，不扫会议全集 |
| 表外：[Kubernetes 1.36](https://kubernetes.io/blog/2026/05/07/kubernetes-v1-36-dra-136-updates/) | 旧档四篇原博客与具体变更已查，按同事件去重 | 已检查 | 不用当前文档默认状态篡改当期 feature stage |

## 3. 候选与判断

只列本轮确证需要处理的差额。一次制品发布、说明和同范围明确修订按同家族计，重要修订不重复评分。NSDI 日期为正式 proceedings 发布事件，不是给前稿重定日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [JITServe，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/zhang-wei) | 2026-05-04 | 在请求长度与依赖未知时先保留时限余量，再用实际进展修订，分账多种 SLO；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 人口/SLO 与可观察信息限受评场景 |
| [Libra，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/ruan-libra) | 2026-05-04 | 动态选择切点，分开全局请求分段、本地 batch 与 KV 传输；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 具体带宽、基线及工作负载下的多分段实现 |
| [SwiftEP，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/li-xingyi) | 2026-05-04 | MoE prefill 的 staging 与节点内搬运可分别以 buffer fusion、TMA 下沉；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 当前拓扑、硬件与受测路径的实现 |
| [EROICA，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/guan-yu) | 2026-05-04 | 训练线上以运行行为的跨实例差异缩小 drill-down，再做验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 单一诊断流程和特定历史案例，不作通用检出承诺 |
| [FLARE，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/cui) | 2026-05-04 | 统一训练 trace 时序后分派失效/退化检查，区别于仅加 GPU 或通信指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 该诊断/插装的部署证据 |
| [FAST All-to-all scheduler，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/lei-yiran) | 2026-05-04 | 将动态 skew 分成节点内换位与跨节点无 incast 的撮合；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 有界 scale-up/out 拓扑假设与已测 MoE 流量 |
| [HeteCCL，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/hei) | 2026-05-04 | 反例迭代求解异构路径/容量约束，将传输 schedule 变成可执行产物；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 离线合成成本和具体测试拓扑 |
| [SYMPHONY，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/agarwal) | 2026-05-04 | advisory 先启动 KV 预取，但以请求/资源优先级管理投机与已承诺访问；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 提示可靠性与同引擎基线条件 |
| [Cortex，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/ruan-cortex) | 2026-05-04 | 远端数据 cache 的 embedding 候选必须由语义 judge 再确认，候选命中不等同知识可用；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 单项语义读取组件，非整个 Agent 工作流或知识正确性保证 |
| [Di-PS，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/li-shengwei) | 2026-05-04 | 异构跨集群的局部训练与外层陈旧更新分离，并加异步惩罚/恢复机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 作者拓扑与收敛/恢复对照不外推 |
| [SGLang v0.5.11](https://github.com/sgl-project/sglang/releases/tag/v0.5.11) | 2026-05-05 | 目标形状相同仍可能合并错 replicated GQA 与 per-tensor recurrent state，异构 PD 需显式逻辑身份；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-PD-DISAGGREGATION`，[Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |
| [Transformers v5.8.0](https://github.com/huggingface/transformers/releases/tag/v5.8.0) | 2026-05-06 | Gemma 4 助手由 target 已验证历史供 KV，并以最后验收 hidden 起草而不驻留独立 KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [DeepSpeed v0.19.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.0) | 2026-05-07 | 跨 stream 暂存区生命期与 CPU offload 梯度累积各有独立正确性条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `TRAIN-DEEPSPEED`，[Ch41](../../../../books/part-04-training-system/41-deepspeed.md#offload-的工作集问题)，局部实现纠错仅报告 |
| [FlashInfer v0.6.10.post1／v0.6.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.10.post1) | 2026-05-07 | DCP workspace 通信资格与 MoE tactic 的数值资格不是同一个开关；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM`，[Ch49 执行路径与数值身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)，版本限定仅报告 |
| [Megatron-LM 26.04-alpha.rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.04-alpha.rc2) | 2026-05-07 | 低精度权重附属状态应跟已完成的参数收集一起发布，不能沿用上个更新的缓存；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — alpha 分支的参数跨 rank 视图、兼容/生命周期证据，不升级为稳定 Core 合同 |
| [Triton v3.7.0](https://github.com/triton-lang/triton/releases/tag/v3.7.0) | 2026-05-08 | FP4 padded descriptor 的形状和 lowering 支持边界必须分开表示，不能依靠后端静默生成；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM`，[Ch49 compile/ABI](../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path) |
| [METR: Task Substitution and Uplift](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/) | 2026-05-08 | 固定部署前任务、固定部署后任务和允许换任务后的总价值是三个不同的估计对象；2 + 2 + 2 = 6 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM`，[Ch66 识别与证明边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界) |

## 4. 证据与知识整合

### [SGLang v0.5.11](https://github.com/sgl-project/sglang/releases/tag/v0.5.11)

同号首先于 05-05 UTC 上传 PyPI，GitHub release 在 05-05 21:28:56 UTC，即 05-06 北京时间才公开。采用精确 tag 的 [KV head 映射](https://github.com/sgl-project/sglang/blob/v0.5.11/python/sglang/srt/disaggregation/nixl/conn.py#L519-L570) 与 [Mamba 切片](https://github.com/sgl-project/sglang/blob/v0.5.11/python/sglang/srt/disaggregation/nixl/conn.py#L742-L787)：在 KV heads 少于 prefill TP ranks 的 GQA 实例，同样的 per-rank shape 可以代表复制而非分片；只有总逻辑 heads 才能分辨这一点。递归和卷积状态用各张量自己的逻辑分片轴和本地字节宽度。涉及两个方向的 rank/区域映射，不用本地 shape、payload 到站或某个 stream ACK 推断全部逻辑区域完整。兼容 fallback 不是元数据不足时仍支持异构 TP 的证明。这里只核 NIXL/non-MLA 与所列 recurrent-state 路径，不推广到任意比例、模型、dtype、后端或性能。Ch55 在 layout 和无损传输两段之间已实际写入，非书稿作者与 tag 回读通过。

### [FlashInfer v0.6.10.post1／v0.6.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.10.post1)

05-05 稳定版保留此前 RC 已交付、已审的 [#3097](https://github.com/flashinfer-ai/flashinfer/pull/3097) FA2 NVFP4 KV 读口，只作背景，不给同变更新分。05-07 的 0.6.10.post1 [实际 tag 对比](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.10...v0.6.10.post1)让 DCP all-to-all 明确要求 MNNVL workspace，撤掉坏的普通内存模式，并含 SGL allreduce hang 修正；不能拿 PyPI 版本号推出 fabric 支持。05-09 的 [v0.6.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.11) [#3227](https://github.com/flashinfer-ai/flashinfer/pull/3227)滤掉 `clusterDimZ > 1` 的错误 fused-MoE tactic，回归对照参考数值和可接受候选，不让最快输出自行证明正确。此为同家族新修订，不重复评分；SM、FP4/FP8、shape 与 tolerance 仍限上游测试，不借单一 tactic 保证通用正确或加速。Ch49 已覆盖表示/scale 和实际 kernel 路径分责以及持久 tactic 的版本/正确性验收，保留精确版本证据，不重复写入。

### [Transformers v5.8.0](https://github.com/huggingface/transformers/releases/tag/v5.8.0)

精确 tag 的 [assistant 前向](https://github.com/huggingface/transformers/blob/v5.8.0/src/transformers/models/gemma4_assistant/modeling_gemma4_assistant.py#L135-L192)要求 `shared_kv_states` 及 embeddings；[candidate generator](https://github.com/huggingface/transformers/blob/v5.8.0/src/transformers/generation/candidate_generator.py#L1347-L1393)从 target 取有效长度 KV、最后已验证的 hidden 与 token embedding，以固定位置和 `use_cache=False` 起草后续候选。不做独立 drafter prefill，并不节省 target 的历史计算，也不给 draft 最终提交权。相对于 5.5.2 的层间 donor KV 修复，这是另一个模型边界；从发行实现不能推断任意目标模型可共用历史，不拿上游兼容或部署性能作实跑。Ch48 的 target KV 只读、拒绝尾部身份和训练/执行成本已承载该论点。

### [DeepSpeed v0.19.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.0)

[重叠归约修正 #7965](https://github.com/deepspeedai/DeepSpeed/pull/7965.patch)对 reduction stream 消费的结果和本地相关 buffer 挂 `record_stream`，保留异步消费的内存生命期；这不是把任意跨流依赖都隐式同步。[CPU offload 修正 #7981](https://github.com/deepspeedai/DeepSpeed/pull/7981.patch)处理一个 step 内多次 backward、即使配置的梯度累积步为一时也有此前梯度；真正单次 backward 的快路不必分配 CPU accumulator。回归以 ZeRO-1/2 对比开关 offload、多步与单次，没有测所有优化器、平台或吞吐。Ch41 将 state owner、异步 overlap 和 backward/step 正确性分账；有 CPU tensor 并不代表它已包含整个 step，具体版本错误只作报告证据。

### [Megatron-LM 26.04-alpha.rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.04-alpha.rc2)

[上个 alpha 的精确比较](https://github.com/NVIDIA/Megatron-LM/compare/26.04-alpha.rc1...26.04-alpha.rc2)区分 post-all-gather 更新 colwise 数据、eval 的 MXFP8 参数处理和 proj GEMM weight quant cache；这些不是把主参数本身简单当作所有后续消费者的数值资产。采用仅限这次预发布里不同参数表示有同步/发布次序；压缩表示复用不能忽略 optimizer 更新、gather 完成和 eval 路径。没有可比配置或稳定 Core 版本行为，Segfault fix/revert 不签发所有 FSDP 或 FusedAdam 组合兼容，未运行代码。

### [Triton v3.7.0](https://github.com/triton-lang/triton/releases/tag/v3.7.0)

[FP4 descriptor 改动 #9012](https://github.com/triton-lang/triton/pull/9012.patch)对 Blackwell Padded FP4 保留调用端可见 shape，后端 materialize tensor map 时再展开最后维；`b4x16_p64` 的 swizzle 合法性单独检查。上游测试读 `desc.shape` 对照传入形状，不验证任意 padding 的数值等价。[MMA #8915](https://github.com/triton-lang/triton/pull/8915.patch)把指定 `tcgen05.mma` 超大 N/双 CTA lowering 问题从静默错编译收窄成 verifier 拒绝；`tl.make_block_ptr` 只新增迁移警告，不是本版移除。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#semantic-portability-不等于-kernel-portability)已有可表示语义与后端实际资格的分离，不用 API 迁移作新结论，不报告内核或端到端速度。

### [METR: Task Substitution and Uplift](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/)

原文 **Three Measures**、**Ranking** 和脚注把三个估计对象分开：冻结旧任务、冻结现任务，各比较相同任务清单完成时间；价值则允许换任务，在同等投入下独立量。文中软件工程师例为解释性构造，不是劳动群体实验。其排序依赖参与者对收益的准确预期和按同一目标最优化，预期错误、学习或代价未计时不可靠；宏观任务类别也不保证组内个体任务具有相同节时，更不能从选用工具的任务日志推通用因果效应。Ch66 接在原 METR 选择偏差段后，增加第三个价值估计对象并保留原两类固定任务口径；未采用估计量、不发布生产收益保证，非写入者与原文回读通过。

### [JITServe，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/zhang-wei)

§4.2 和 §6：先为未知长度保守分配 token rate，再随进展收紧，而不是用同一尾延时代理全部请求。实际 SLO 源于对照 API 与场景标签，不是对部署合同的验证；[配置和对照](./_sources/NSDI.md#jitserve)。

### [Libra，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/ruan-libra)

§4.1–4.4、§6.1：在统一池里选择分段边界，分别启用全局调度、局部 batching 和 chunked KV 交接，验证仍要计跨池传输和尾延时；[两代设备与基线边界](./_sources/NSDI.md#libra)。

### [SwiftEP，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/li-xingyi)

§5、§8–9：把可省的 staging copy、节点内 TMA 和节点外 RDMA 分开；局部占用率、通信带宽、服务容量并非同一指标；[拓扑和试验口径](./_sources/NSDI.md#swiftep)。

### [EROICA，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/guan-yu)

§4.2、§6：以行为概要跨实例对照定位值得钻取的路径，根因仍由后续现场证据支持。Table 2 是旧工具未能定位的严重案例；[选择和观测开销边界](./_sources/NSDI.md#eroica)。

### [FLARE，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/cui)

§5.2、§6–8：先用跨 rank 的时间/事件匹配归并，再让不同类型的诊断器消费对应 trace；关闭简单吞吐报警不等识别根因；[对照和受限诊断症状](./_sources/NSDI.md#flare)。

### [FAST All-to-all scheduler，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/lei-yiran)

§3–5：用较快的节点内重排将跨节点 skew 变成多轮一对一可调度传输，两个成本必须合计；[两类网络和对照](./_sources/NSDI.md#fast-all-to-all-scheduler)。

### [HeteCCL，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/hei)

§4–7：有容量的图抽象、逐层求解、实际 lowering 是独立阶段，解的模型约束不替代真实网络验证；[求解和训练切片](./_sources/NSDI.md#heteccl)。

### [SYMPHONY，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/agarwal)

§3.2–3.6、§4：advisory 触发推测预取与实际请求可读条件分账；失误仍会付缓存、排队和重算费用；[条件、对照和观测](./_sources/NSDI.md#symphony)。

### [Cortex，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/ruan-cortex)

§4、§6：语义候选、judge 资格和真实数据源按访问契约分开，受控测试的 answer accuracy 不是通用时效证明；[两任务/跨区对照](./_sources/NSDI.md#cortex)。

### [Di-PS，NSDI 正式稿](https://www.usenix.org/conference/nsdi26/presentation/li-shengwei)

§4、§5：跨集群参数服务的异步陈旧惩罚、故障恢复、同步基线训练结果各有边界，不合并真实、注入与生产配置；[角色与配置](./_sources/NSDI.md#di-ps)。

## 5. 缺口与下一步

本窗终态保留项，**不用于正面证据、Books 或无遗漏判断**；只在取得具名原始材料后定点重开：

- [七份 Daily §5 的精确限制](./_sources/REUSE.md#七个日窗)仍按已验日窗处理。机构历史段只在官方目标日历史分页、原始发布或具名正文到达后重开；arXiv 精确公开日、已知早稿、正文争议或撤回只重开对应身份与依赖命题。日频已验范围不重跑。
- Ai2 的 [Papers](https://allenai.org/papers) 为当前精选，没有连续当期 Papers 主题序列；拿到官方历史页或确切当期未列原件时才重开，不能用 Latest 旁证代全目录。
- 腾讯混元全源、Physical Intelligence、Reflection Newsroom、既有精确受限 OpenReview 和 HF #42894 不请求、不重试、不替代、不委派。只接受合法一手原件或限制明确变化；独立 Reflection Blog 不代 Newsroom。

窗外不扩查：vLLM v0.20.2 实际 05-10、FlashInfer 0.6.11.post1 为 05-13、Transformers 5.8.1 为 05-13；原历史候选不迁移。Sakana `2603.23198v2` 05-08 是提交而非本周既证公开；只遇确切公开日与实质修订方在其所属窗定点处理。

## 6. 复核

复核者：`root`（非周报作者）；Ch55／Ch66 写后复核：`w19_recover`（非书稿写入者）。

结论：通过

实核七个 Daily、35 条旧档和 29 个当窗周频。确认七个工程／研究家族的日期、原证据、审阅和 Books 处置：SGLang 的 PyPI 先于 GitHub release；FlashInfer 05-05 不重新评分 W18 已审的 RC 差额、两个后发修正各有实际版本身份；DeepSpeed 与 Megatron 只证实际异步生命周期和数值缓存条件，Triton 不把警告当移除，Gemma Assistant 的已验历史不授提交权。METR 的三个估计对象和附带假设另核。非写入者 `w19_recover` 对读 Ch55 真实新增和布局／后续 codec、Ch66 实际新增和任务选择／日志估计，均通过。

对照 NSDI 官方程序与 CFP 公开日规则，核十项精确正式稿的选取、必要机制和对照边界；其中两项的覆盖面仅为局部流程，分别回调为 5 分，未用统一分或升级深审。去重抽查具名预出版稿，另核 DistVS 通用 ANN 与范围排除、Sakana 旧稿和日期未证的 v2、早版本停点与外部目录。保留正式公开日而不强判全球首发，不改旧候选。不把抽检当穷尽；V3 格式一致性、局部链接、空白检查单独通过。
