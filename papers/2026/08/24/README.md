# Daily Research — 2026-08-24

**规范：** V3
**窗口：** 2026-08-23T09:00:00+08:00 ～ 2026-08-24T09:00:00+08:00
**窗口说明：** 用户于 2026-11-21 授权对既有日报做增量来源补查；保留原滚动窗、候选及有效证据，只按前一北京时间自然日纳入新增项。
**补充窗口：** 2026-08-23 ～ 2026-08-23
**冻结候选日期：** [补查前同日报告](../_sources/daily-20260824/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:34:10+08:00

## 1. 结论

补查新增 **1 个家族**：Qwen Code 精确夜版改变了两项可验证的执行合同——读取工作流元数据不再求值，被替代的评审运行也不应发布兜底评论。已对受影响范围深入审阅；现有 Ch81 已覆盖这两类边界，不改 Books。指定分类的 arXiv 08-23 公告回溯没有新告、交叉公告或替换小节；结论不扩张到独立作者渠道或未标日期的修订。腾讯混元 Research 保留平台访问停止，若干机构目录另有历史可见性限制。

原滚动窗的 26 个家族及其证据保留。以下两段是原窗结论，不是本次补窗的来源覆盖承诺。

本窗 14 个每日来源完成重检。arXiv official-announcement owner 清单包含 466 个身份（`2608.20341`～`2608.21360`）；全批次标题逐项语义筛选，对可能改变大模型/Infra 长期判断者阅读摘要，冻结 26 个材料家族。旧报告将实际属于 8 月 25/26 日的 SAEM、ClawProBench、NeuroPrefetcher、ToolRobustBench 错放本窗，本版全部移除；Action-JND 正确归属本窗。候选 exact-v1 均可取得，未发现 withdrawn。

本窗最重要的变化不是单项 benchmark，而是 state/identity contract 的扩展：RAG 在检索前就可能因 retention 失败；memory provenance 不能证明内容真实；模型、optimizer、quantized cell、KV、workspace artifact 与 provider effect 都有不同 commit/rollback 语义。12 项长期机制已经写入 Books，12 项已有覆盖，2 项仅保留日报。

## 2. 来源覆盖

下表仅记 08-23 补窗。原滚动窗覆盖见[补查前档案](../_sources/daily-20260824/baseline-before-supplement-20261121.md#2-来源覆盖)；本轮查询、字段与停点见[来源记录](../_sources/daily-20260824/DISCOVERY_20261121.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 News RSS 1,421 项按字段转北京时间；08-20 Intelligence Age 与 08-24 Kiro 夹逼，补窗无项 | 已检查 | 只覆盖 feed 中有日期的事件 |
| SRC-ANTHROPIC | Research Publications 08-26 → 08-18，读过补窗即停，无当日条目 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind Publications 首屏 08-26 → 08-05，News 8 月切片；Google Research 目录及 NLP／Machine Intelligence 主题定点补检，无可确认的补窗原件 | 受阻 | Google Research 公开目录未恢复日级首公开记录 |
| SRC-META-AI | Research／Blog 可见首屏和 Meta 官方域定点补检 | 受阻 | Publications 索引不可用；可见目录未覆盖 08-23 历史日 |
| SRC-QWEN | 旧博客迁移入口、新 Blog 定点补检；npm 前后日仅 1 个当日夜版，精确 release 及必要差分已核 | 受阻 | 新 Blog 未取得可读逐日索引；不影响已确认的独立 release 事件 |
| SRC-DEEPSEEK | 官网研究与官方 API News 日期 09-10 → 08-21，无当日条目 | 已检查 | 无 |
| SRC-MOONSHOT | Platform Blog 首条 2025-11-07，公开仓库与 Release 首屏、官方域定点补检 | 受阻 | 未恢复 08-23 日级历史 release 索引 |
| SRC-TENCENT-HUNYUAN | 动态 Research 已明确停止访问；本轮未复访或改道 | 受阻 | 缺当日官方 Research「全部」清单 |
| SRC-ZAI | 官方 Research「全部」08-26 → 08-14，Release Notes 08-26 → 08-18，无当日条目 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Research 选题页与 Publications 日期降序首屏 19 项；08-26 → 08-18 夹逼且末项 08-06，无落窗 | 已检查 | 只覆盖该公开切片 |
| SRC-BAIDU-ERNIE | 技术博客和 Research / All，11-05 → 05-09 跨过补窗；官方发布端点与域内定点补检 | 已检查 | 无具名当窗技术发布 |
| SRC-XIAOMI-MIMO | Paper／Blog 与官方仓库可见切片；定点回原 MiMo Code 故障报告，未提供机制或已发布的修复 | 已检查 | 非仓库全部提交的回溯 |
| SRC-MINIMAX | 中英 Research 日期 10-19 → 08-13，Code Tech Blog 历史到 09-19，官方仓库日期定点补检 | 已检查 | 不用仓库更新时间判发布日期 |
| SRC-ARXIV | 12 分类 08-23 官方日回溯无新告/交叉/替换；08-24 的 cs.CL 与 DataCite 邻日登记作正对照 | 已检查 | 仅指定分类与官方公告路径，不排除作者其它渠道或无日期修订 |

没有按需来源被触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [XPerf](https://arxiv.org/html/2608.20370v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | trace replay 稳定复现 nondeterministic Agent serving workload；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Nexus](https://arxiv.org/html/2608.20397v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | tool routing 与 schema-prefill/KV splicing 解耦；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Prerequisite Eviction](https://arxiv.org/html/2608.20400v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 检索前的 retention 已可能删除语义弱相关但结构必要的前置证据；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Optimizer-State Trait Transfer](https://arxiv.org/html/2608.20442v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | state surgery 指出 first moment 可携带后续行为偏置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限模型的因果结果 |
| [Diagnosing Long-Horizon Security Agents](https://arxiv.org/html/2608.20563v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | capability exposure 前后 checkpoint 分离 upstream failure；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Open-Weight Masked Introspection](https://arxiv.org/html/2608.20569v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 八个模型对受控内部干预的自我报告不优于 chance；2 + 1 + 3 = 6 | 标准完成 | 仅报告：负结果，不赋予模型自证权 |
| [ACES](https://arxiv.org/html/2608.20614v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | paired live trials 验证 skill package 是否真实改善同一 Agent；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [AgenticRAG-FP](https://arxiv.org/html/2608.20627v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 指定 hop 注入可认证 retrieval fault 并重放 suffix 做因果归因；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Unauthorized Context Disclosure](https://arxiv.org/html/2608.20658v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 合法读取不等于可向当前 tool destination 传输；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [DreamBench-SWE](https://arxiv.org/html/2608.20664v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | hidden oracle 评价跨 session memory hygiene 与 successor validity；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Temporal Validity on Software Histories](https://arxiv.org/html/2608.20685v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | supersession relation 使 code memory 区分旧事实与当前事实；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [AsmEvo](https://arxiv.org/html/2608.20711v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 以已部署 AMDGPU binary 为 oracle 优化 assembly 并检查 functional equivalence；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [CacheTracer](https://arxiv.org/html/2608.20732v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | prefix-cache side channel 推断 LLM reseller 的隐藏 upstream dependency；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-MULTI-TENANT，[Ch71](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md) |
| [ForeTime-VLA](https://arxiv.org/html/2608.20735v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 将未来 world-action latent 蒸馏进 causal VLA 表示；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Multi-Turn Certified Robustness](https://arxiv.org/html/2608.20820v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 将 jailbreak robustness 表为带 safety persistence 的 state-adversarial composition；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [RAG Deserves an Index](https://arxiv.org/html/2608.20845v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 将 query-time 解释改为 ingest-time compilation 与可维护 index；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-RAG，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [In-Cell Learning](https://arxiv.org/html/2608.20873v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 在 quantization cell 内更新高精度权重，重量化后整数 artifact 不变；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-LORA，[Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [UpgradeBench](https://arxiv.org/html/2608.20918v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 跨 base release 比较 retain/port/refresh/retrain specialist；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MODEL-REGISTRY，[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) |
| [Quantization-Aware Healing](https://arxiv.org/html/2608.20953v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 压缩+4bit 后 recovery 必须使用 teacher behavior 而非只拟合 hard label；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-LORA，[Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Comparison-Only Tiny Advisor](https://arxiv.org/html/2608.21027v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | 小 advisor 只比较恢复方向，不承担完整任务求解；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-REFLECTION，[Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [AID-Guard](https://arxiv.org/html/2608.21159v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | authorization 从 admission 延伸到 provider effect commit/retry/recovery；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Exact Reference Caching for Diffusion Transformers](https://arxiv.org/html/2608.21229v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | mask 结构使 reference K/V 与 denoising target 独立，可精确缓存；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Utility Under Attack](https://arxiv.org/html/2608.21230v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | content screening/provenance ranking 无法证明持久记忆的事实真实；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [SPICE](https://arxiv.org/html/2608.21240v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | low-rank expert surrogate 预测并以 confidence 调度 CPU-GPU prefetch；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Action-JND](https://arxiv.org/html/2608.21247v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | token compression budget 由 action deviation 而非视觉相似度约束；3 + 3 + 3 = 9 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Artic](https://arxiv.org/html/2608.21341v1) | 2026-08-24T08:00:00+08:00 ～ 2026-08-24T09:00:00+08:00 | natural-language workflow 编译为显式 read/write artifacts 与 constraints；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Qwen Code v0.22.0-nightly.20260823.1007bcacfc](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0-nightly.20260823.1007bcacfc) | 2026-08-23 | workflow 声明读取不再求值；评审的外部评论依运行生命周期和本次 diff 证据；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) 的受控物化、取消作用域与验证证据绑定 |

## 4. 证据与知识整合

### [XPerf](https://arxiv.org/html/2608.20370v1)

XPerf 记录真实 Agent trace，再回放 LLM/control-flow/hardware profile 以压低 nondeterminism；回放仍不能代表未记录分支。Ch66 已要求 workload trace、replay 和 SLO identity。

### [Nexus](https://arxiv.org/html/2608.20397v1)

INT8 lookaside + margin gate 先选 tool，再用短 signature 生成参数，KV splice 仅用于适用深度。Ch78 已把 semantic routing、schema identity 与 argument validation 分开，已有覆盖。

### [Prerequisite Eviction](https://arxiv.org/html/2608.20400v1)

固定预算下，query 语义弱相关的 upstream block 可能在 retrieval 前被删，使下游永远无法恢复。**已整合：** Ch77 将 retention correctness 与 retrieval quality 分开；eviction 必须保留 dependency closure，graph heuristic 不确定时回退原证据。

### [Optimizer-State Trait Transfer](https://arxiv.org/html/2608.20442v1)

state surgery 在受测模型中把 first moment 识别为偏置载体，说明 trainer state 不只参数；规模与行为 readout 很窄，暂不改变 Books。

### [Diagnosing Long-Horizon Security Agents](https://arxiv.org/html/2608.20563v1)

checkpoint 标记 capability exposure，以 controlled intervention 区分上游未到达与能力失败。Ch66 已有 stage-local diagnosis、counterfactual intervention 与 end-to-end gate。

### [Open-Weight Masked Introspection](https://arxiv.org/html/2608.20569v1)

对 residual/head/SAE feature 做 masked intervention，八个模型自报不高于 chance。它只证明受测自我报告不可靠，支持但不新增“模型不能自证内部状态”的边界。

### [ACES](https://arxiv.org/html/2608.20614v1)

同 model/sandbox/grader 下比较装载与未装载 skill 的 live trials，并检查失败 slice。Ch66 已把 package evaluation 与 Agent/model identity、paired control、security gate 绑定。

### [AgenticRAG-FP](https://arxiv.org/html/2608.20627v1)

指定 hop 注入 certified fault，再重跑改变后的 suffix，评价诊断器能否识别真正 causal hop。Ch66 已覆盖 intervention-grounded diagnosis，已有覆盖。

### [Unauthorized Context Disclosure](https://arxiv.org/html/2608.20658v1)

Agent 对信息有读取权，却可能无权把它写入特定 tool arguments/destination。**已整合：** Ch72 将 read、use、transmit 分权；tool proposal 必须对字段、目的、受众和用途重新授权。

### [DreamBench-SWE](https://arxiv.org/html/2608.20664v1)

跨 session 软件任务用 hidden executable oracle 区分 retained evidence、stale carryover 与 hygiene。Ch77 已有 supersession、commit 与 protected-slice evaluation。

### [Temporal Validity on Software Histories](https://arxiv.org/html/2608.20685v1)

真实 GitHub fixes 给出 subject-relation-object supersession；相似度 retrieval 无法区分旧新。**已整合：** Ch77 将 valid-time、transaction-time 与 supersedes edge 纳入 memory identity，冲突时返回版本链而非最高相似度。

### [AsmEvo](https://arxiv.org/html/2608.20711v1)

agent 重建 AMDGPU binary 的可汇编表示并生成优化，以 deployed code object 作唯一 behavior oracle。Ch49 已规定 lower-level artifact optimization 必须有 functional/numerical equivalence gate。

### [CacheTracer](https://arxiv.org/html/2608.20732v1)

prefix-cache reuse side channel 测 reseller 间 dependency；只能说明可观测 cache reach，不能证明所有数据流。Ch71 已通过 KeyPooling 写入 upstream principal/cache namespace 与 relay supply-chain 风险。

### [ForeTime-VLA](https://arxiv.org/html/2608.20735v1)

离线 world-action teacher 将 future latent 蒸馏到 causal policy，部署不生成未来帧。Ch26 已覆盖 teacher imagination→policy representation 的蒸馏与 distribution-shift 边界。

### [Multi-Turn Certified Robustness](https://arxiv.org/html/2608.20820v1)

State-Adversarial MDP 与 safety persistence 避免 naive turn-wise bound 指数退化；保证依 embedding threat model。Ch72 已要求多轮 stateful guarantee 和 assumption ledger。

### [RAG Deserves an Index](https://arxiv.org/html/2608.20845v1)

把可预知 read pattern 在 ingest 时编译成维护结构，避免每个 query 重做语义解释。**已整合：** Ch76 增加 ingest compiler/index lifecycle：写放大和 freshness 换低读成本，query pattern 未知或 corpus 小时 query-time 解释仍合理。

### [In-Cell Learning](https://arxiv.org/html/2608.20873v1)

更新被限制在 4-bit quantization cell，重数量化保持 integer codes/scales 完全相同，delta 作为可撤销文件。**已整合：** Ch30 区分 served integer artifact 与 cell-internal adapter；同码不等于同行为，仍需完整 evaluation/rollback。

### [UpgradeBench](https://arxiv.org/html/2608.20918v1)

跨连续 base releases 比较保留、移植、行为刷新和重训 adapter。**已整合：** Ch59 将 model upgrade 变为 lineage-aware decision；artifact compatibility、preserved behavior 与 target evaluation 分开。

### [Quantization-Aware Healing](https://arxiv.org/html/2608.20953v1)

结构压缩+4bit 后用 teacher behavior 恢复，避免 hard-label QAT 过峰坍缩；结果依模型、数据和 recipe。Ch30 已覆盖量化后 adapter recovery、teacher distillation 与 rollback。

### [Comparison-Only Tiny Advisor](https://arxiv.org/html/2608.21027v1)

advisor 不生成完整解，只在候选恢复方向间比较，降低 critic capacity。**已整合：** Ch80 分离 detector、direction comparator 与 actor；小 comparator 的收益依候选质量，不能独自保证恢复。

### [AID-Guard](https://arxiv.org/html/2608.21159v1)

在 provider commit 前重验 request/state，response ambiguity 时保留 reservation，只有 terminal result 或 certified no-effect 才释放/建 successor。**已整合：** Ch72 把 authorization 延伸到 effect lifecycle，delivery fence 防止 retry 产生双重副作用。

### [Exact Reference Caching for Diffusion Transformers](https://arxiv.org/html/2608.21229v1)

structured mask 使 reference K/V 不依 denoising target，可一次计算并精确复用。**已整合：** Ch45 将 cacheability 归因于依赖图；identity 包含 reference、instruction、mask、position 与 layer，mask 改变即失效。

### [Utility Under Attack](https://arxiv.org/html/2608.21230v1)

少量朴素假事实即可污染未来 session，content-only detector 即使能识别 injection 也不识别事实真假。**已整合：** Ch77 将 provenance/authorization 与 epistemic verification 分开；未验证内容只能隔离、询问或带不确定性使用。

### [SPICE](https://arxiv.org/html/2608.21240v1)

low-rank surrogate 预测未来 experts，confidence 决定 CPU/GPU prefetch；错预测浪费 PCIe/slots。Ch54 已有预测式 expert residency、confidence fallback 与 immutable weight identity。

### [Action-JND](https://arxiv.org/html/2608.21247v1)

压缩按 token removal 对 action distribution/trajectory 的可感知影响分配，而非只看视觉 redundancy。**已整合：** Ch26 把 compression evaluation 从视觉质量提升为 closed-loop action deviation，并绑定 latency/control frequency/safety envelope。

### [Artic](https://arxiv.org/html/2608.21341v1)

compiler 将自然语言步骤改成显式 artifact reads/writes，constraints 在每步产物发布前检查。**已整合：** Ch81 区分 prose intent 与 executable workflow IR；编译结果需类型、dependency、version、approval 与 failure transition。

### [Qwen Code v0.22.0-nightly.20260823.1007bcacfc](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0-nightly.20260823.1007bcacfc)

明确采用 08-23 的精确夜版发布，非 PR 的首次公开或后续稳定版。受实际安全与正确性约束变化触发，6 分仍深入受影响范围。[#9325](https://github.com/QwenLM/qwen-code/pull/9325) 将 workflow metadata 从求值改为受限字面量解析；作者的 42 个旧新对照片段中，19 相同、13 同拒、10 只被新解析器拒绝，没有双方均接受却取不同值的例子。它用旧写法兼容性换取无求值的声明读取，不证明整个执行环境安全。

[#9716](https://github.com/QwenLM/qwen-code/pull/9716) 的修前案例中，两次运行共用同一代码 head，旧运行仍能发布错误的兜底评论。修复将整条运行取消与单评审超时分开，后者仍保留提示；作者提供修前实例、场景矩阵与静态校验，无修后在线对照。[#9634](https://github.com/QwenLM/qwen-code/pull/9634) 则在 Aone 写路径按本次抓取的 diff 验证评论定位，缺少 diff 时拒绝发布。代价是保留并验证证据；局部夹具与 scratch 合并请求不证明所有评审平台或并发情形都受保护。未运行包或复现。

**已有覆盖：** Ch81 已在 “Governed Materialization” 将无需执行的静态表示与受控物化分开，在 “Cancellation 必须由 Scope Owner 发出” 区分子步骤和整个运行的取消，在 “Verifier Evidence 必须绑定生成它的 exact code state” 将证据与具体代码版本及操作阶段绑定。夜版给出这些边界的局部实证，不改变长期设计判断。[日期、对照与原件位置](../_sources/daily-20260824/DISCOVERY_20261121.md#准入与证据qwen-code-精确夜版)。

## 5. 缺口与下一步

本窗外部终态保留项不用于正面证据、Books 或无遗漏断言：

- **腾讯混元 [Research](https://hunyuan.tencent.com/research)**：动态平台已明确停止访问，不能核 08-23 官方「全部」清单；不复访、不绕开。平台主动恢复并允许查看原目录，或用户提供当日官方目录原件时，只定点重开该来源。
- **目录日粒度**：[Meta FAIR Publications](https://ai.meta.com/research/publications/) 未恢复当日列表；Google Research、Qwen 新 Blog 与 Moonshot 的可见切片不足以断言该历史日全部发布。未发现可提出本窗正面主张的候选。取得含官方日期的 08-23 列表快照、明确的精确公告或版本记录后，只重开对应来源／事件。

当前无尚可执行的本日待办。不改原 12 项 Books 整合，不扩到后续自然日。

## 6. 复核

复核者：`/root`（独立于补查作者 `/root/aug24_author`）
结论：通过

独立核对 1/1 新候选与当日发行、上一实际发行边界、三个 PR 的适用范围；比较字面量解析的作者夹具、整次取消和单步超时的差异、Aone 绑定捕获 diff 的行为。后两项不外推到全部评审平台；Ch81 的静态表示、取消作用域、证据版本绑定已经承载该机制，未新写 Books。官方 cs.CL 08-23 无三个公告分组、08-24 有阳性对照，另核其他日频源的实际检查和保留边界；没有把月度列表或旧事件作当日新增。与索引原件对照，26 个原候选行、原滚动窗口和整段 §4 证据不变；V3 与 `git diff --check` 通过。[原滚动窗复核](../_sources/daily-20260824/baseline-before-supplement-20261121.md#6-复核)不代替本次验收。
