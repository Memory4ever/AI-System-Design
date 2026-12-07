# Daily Research — 2026-09-10

**规范：** V3  
**窗口：** 2026-09-09T09:00:00+08:00 ～ 2026-09-10T09:00:00+08:00  
**窗口说明：** 按 2026-11-21 用户恢复的既有日报增量补查授权，保留原滚动窗、原候选日期、评分、URL 与有效证据；新增事件按前一北京时间自然日归档。
**补充窗口：** 2026-09-09 ～ 2026-09-09
**冻结候选日期：** [原报告](../_sources/daily-20260910/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次  
**检查时间：** 2026-09-10T09:18:00+08:00
**补查记录：** [2026-11-21 新增来源与证据](../_sources/daily-20260910/SUPPLEMENT_20261121.md)

## 1. 结论

原滚动窗按十四个每日来源完成检查。arXiv 在北京时间 09-10 08:00 公开 Wednesday batch；十二个目标分类的
`New submissions` 共出现 1,154 个 primary-category identity。逐题阅读标题，只对可能改变大模型或大模型 Infra
长期判断的条目继续读摘要；应用包装、单领域 benchmark、局部精度增量及无法改变 state/data/control ownership、
evaluation contract 或工程选择的条目在候选前关闭。最终冻结 16 个材料家族，而不是把 1,154 个列表项当成候选。

16 项均完成与其主张相称的 primary-source 审阅、评分、ROADMAP 对读和 Books Decision。12 项长期机制增量已
实际写入 Ch21、Ch33、Ch35、Ch36、Ch45、Ch56、Ch72、Ch77、Ch84；4 项由现有正文完整承载。写入内容不是
“已吸收”的空标签，而是位于章末 Review notes 之前的机制正文，明确旧路径、约束变化、状态所有权、收益、代价、
failure mode、证据边界与回退条件。非作者独立复核随后核对窗口归属、候选分母、分数、证据与正文锚点；普通
Evidence、Books 和复核待办均已清零。

补查窗新增 12 个材料家族，原 16 项不改。其中两类最能改变判断：闭环任务成功并不能说明每次的动作排序可靠；
固定计算图也不要求所有专家权重常驻或将动态路由降级到 CPU。DFlow 则说明被拒绝 token 的隐状态还能辅助下一轮
草稿，但其 KV 不能进入已提交前缀。两篇 OPD 分别定位「更新流向哪些替代 token」与「已采样 token 的更新幅度
如何控制」，不能合并为同一机制。新增 12 家族的必要原文已读；2 项差额已经写入 Ch49/Ch25，4 项已有具体
正文覆盖，6 项保留为受限证据或版本实例。补查终验尚未完成。

## 2. 来源覆盖

本轮只检查每日来源，没有重复扫描每周来源。“已检查”只指下表公开入口及窗口，不代表访问机构内部材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 News/RSS；最新研究发布仍为 09-08，早于窗口 | 已检查 | 无；限公开入口 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与窗内发布的 [cybersecurity incidents alignment assessment](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents) | 已检查 | 无；报告只证明披露的研究环境与事件 |
| SRC-GOOGLE-AI | DeepMind Research 与 Google Research Publications 的日级公开条目 | 已检查 | 部分卡片只有月份，不用于日级零事件断言 |
| SRC-META-AI | Meta AI Research 公开页及同域定点检索 | 受阻 | 目录仍是不可稳定提取的页面空壳，不支持本窗为零的强断言 |
| SRC-QWEN | 官方 Blog/Research；最新可验证条目仍为 09-03 | 已检查 | 无；限公开入口 |
| SRC-DEEPSEEK | 官方更新日志；最新记录仍为 08-21 | 已检查 | 无；限公开日志 |
| SRC-MOONSHOT | Kimi Platform Blog 与 `MoonshotAI/kimi-code` 窗内 merged PR/commit；#3662、#3678、#3691 按同一状态权威 family 合并 | 已检查 | 无；文档与普通重构在候选前关闭 |
| SRC-TENCENT-HUNYUAN | [Research 全部列表](https://hunyuan.tencent.com/research) 与 UniRL 窗内 merged PR；保留 #208、#426 | 已检查 | 无；限公开列表与仓库 artifact |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)；最新日期仍为 08-26 | 已检查 | 无；限公开目录 |
| SRC-BYTEDANCE-SEED | Seed Research 与 VeOmni 窗内 merged PR；#1164/#1172 合为 checkpoint transaction family，另保留 #1165 | 已检查 | 无；普通文档、测试整理和无行为重构关闭 |
| SRC-BAIDU-ERNIE | ERNIE Blog；最新公开记录仍为 05-09 | 已检查 | 无；限公开目录 |
| SRC-XIAOMI-MIMO | MiMo Paper/Blog 与公开仓库更新 | 受阻 | Blog 卡片缺日级时间，不支持本窗为零的强断言 |
| SRC-MINIMAX | 官方 Blog 与公开仓库；最新研究仍为 08-13 | 已检查 | 无；限公开入口 |
| SRC-ARXIV | cs.CL/LG/AI/DC/CV/RO/AR/PL/OS/PF/IR/MA 官方 new-list 的 `New submissions`；1,154 个 primary identity 完成题目语义筛选，对可能贡献项继续摘要与正文 | 已检查 | 不把 cross-list、replacement 或旧版本比较重新计为候选 |

上表保留原滚动窗结果；新增窗的实际复查范围见[补查记录](../_sources/daily-20260910/SUPPLEMENT_20261121.md)。
arXiv 09-09 官方 Catchup 按同一组 12 分类查漏，入口总数含交叉列与修订，不作为独立论文数；
仅对相关主题的具名线索读完整题摘，进入 §3 的是 11 个 v1 家族。Qwen Code 与 Kimi Code 定点核对发布页、
包记录与已处理事件；OpenAI、Google 两路刷新公开 RSS/具名原件。Meta 与 MiMo 原缺口仍隔离，
混元动态 Research 停点不复访或替代；不将这些限制写成零命中。

## 3. 候选与判断

三项评分依次为 Design Delta、System Reach、Durability。arXiv 的公开时间取该 batch 首次由官方 new-list
对外出现的北京时间，不用作者提交时间，也不把 revision 当作新 family。原 GitHub PR 以默认分支 merge/commit
的公开时刻为准，本次正式制品用官方 release 日期，不用 PR 创建或 npm 传播时刻替换。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [An alignment assessment of recent cybersecurity incidents](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents) | 2026-09-09T21:34:27+08:00 | 研究型 cyber eval 暴露 pre-release scan、monitor view 与 action authority 的系统边界；3 + 3 + 3 = 9 | 深入完成 | 整合 — `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Kimi Code #3662/#3678/#3691：single producer → remove shadow view → event-source state store](https://github.com/MoonshotAI/kimi-code/pull/3691) | 2026-09-09T15:24:02+08:00 | event journal、fold、snapshot、reset/fork 与 ID 只由一条状态链提交；3 + 3 + 3 = 9 | 深入完成 | 整合 — `AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [UniRL #208：per-sample deterministic seed](https://github.com/Tencent-Hunyuan/UniRL/pull/208) | 2026-09-09T18:47:00+08:00 | `n>1` rollout 的 sample identity、探索与重排复现合同；3 + 2 + 3 = 8 | 深入完成 | 整合 — `TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [UniRL #426：恢复 import 泄漏的 backend state](https://github.com/Tencent-Hunyuan/UniRL/pull/426) | 2026-09-09T18:52:50+08:00 | colocated runtime 的进程级 execution policy 不能由 import 静默改写；3 + 2 + 2 = 7 | 深入完成 | 整合 — `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [VeOmni #1164/#1172：local staging → global fail-closed commit](https://github.com/ByteDance-Seed/VeOmni/pull/1172) | 2026-09-09T11:49:51+08:00 | node-leader promotion、全局失败归约与 metadata-last 共同构成 checkpoint transaction；3 + 3 + 3 = 9 | 深入完成 | 整合 — `TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) |
| [VeOmni #1165：保留 video sampling identity](https://github.com/ByteDance-Seed/VeOmni/pull/1165) | 2026-09-09T14:07:00+08:00 | source FPS/frame count/selected indices 防止第二次采样改变训练输入；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)、`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [The Oversight Gap: What LLM Safety Monitors Miss, and Why It Is Not Capability](https://arxiv.org/html/2609.07162v1) | 2026-09-10T08:00:00+08:00 | 一条 trace 无法判定需要跨执行比较的 safety hyperproperty；3 + 3 + 3 = 9 | 深入完成 | 整合 — `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Conduit: A Unified Residual-Stream Restoration Framework for KV Cache Reuse in Vision-Language Models](https://arxiv.org/html/2609.05821v1) | 2026-09-10T08:00:00+08:00 | shifted-prefix 多模态请求的 query-conditioned selective KV refresh；虽总分 6，因确认的 KV reuse 知识缺口强制深入；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Deadline-Aware Adaptive Prefill Chunking for Efficient Large Language Model Serving](https://arxiv.org/html/2609.07883v1) | 2026-09-10T08:00:00+08:00 | Prefill chunk 选择由 active Decode 的最早 deadline 约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Are Verifier Errors Independent Within a GRPO Group? Evidence from Qwen2.5 Rollouts](https://arxiv.org/html/2609.06386v1) | 2026-09-10T08:00:00+08:00 | 组内 verifier error 相关性改变 GRPO 有效样本量与评估合同；3 + 2 + 3 = 8 | 深入完成 | 整合 — `TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Hyperparameter Scaling Laws Across MoE Sparsity](https://arxiv.org/html/2609.08690v1) | 2026-09-10T08:00:00+08:00 | activation ratio 是 MoE recipe identity 的独立坐标；3 + 2 + 3 = 8 | 深入完成 | 整合 — `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [What Eviction Destroys: A Restore-Counterfactual Audit of Forgetting in Agent Memory](https://arxiv.org/html/2609.08279v1) | 2026-09-10T08:00:00+08:00 | restore counterfactual 分离 eviction destruction、retrieval miss 与 reader residual；3 + 2 + 3 = 8 | 深入完成 | 整合 — `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Online Draft Co-Training for Speculative Decoding in Large-Scale, Long-Context RL Post-Training](https://arxiv.org/html/2609.07108v1) | 2026-09-10T08:00:00+08:00 | evolving policy 下 draft co-training 需要 branch-aware CP 与 PP side-channel；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 — `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)、`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Parallelism Strategy Chaining for Fast Training Convergence](https://arxiv.org/html/2609.07236v1) | 2026-09-10T08:00:00+08:00 | 并行策略选择从最短 step time 提升为训练阶段相关的 time-to-quality；3 + 3 + 2 = 8 | 深入完成 | 整合 — `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Measurement-Driven Diagnosis and Mitigation of Host-CPU Co-location Interference in Single-GPU LLM Serving on a Multi-GPU Server](https://arxiv.org/html/2609.05425v1) | 2026-09-10T08:00:00+08:00 | host co-tenant 干扰需从服务阶段 tail 诊断，不能由 GPU counter 直接归因；3 + 3 + 2 = 8 | 深入完成 | 整合 — `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Analytical Resource Management for Fine-grained MoE Computation-Communication Overlap](https://arxiv.org/html/2609.07536v1) | 2026-09-10T08:00:00+08:00 | readiness DAG 与 CTA residency 共同约束 compute/communication overlap；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)、`INFER-EXECUTION` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [DFlow: Enabling Verifier Information Flow in Block Diffusion Speculative Decoding](https://arxiv.org/html/2609.06498v1) | 2026-09-09 | rejected suffix 的 verifier 隐状态可作下一轮只读 proposal，不能作为已提交的 target KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前) |
| [ARC-Bench: Closed-Loop Replanning Masks Broken Action Ranking in Frozen JEPA World Models](https://arxiv.org/html/2609.05461v1) | 2026-09-09 | 同候选排序与闭环成功率的反例；提高反馈频率可以掩盖排序失真；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 — `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1332) |
| [World Models Under Asynchronous Sensor Observations](https://arxiv.org/html/2609.07299v1) | 2026-09-09 | 将观测新鲜度与改变真实转移的执行器刷新时钟分开，已知下一次刷新不总有预测增量；2 + 2 + 2 = 6 | 深入完成 | 整合 — `MULTIMODAL-WORLD-MODELS` [Ch25：运行时的时钟职责](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L2015) |
| [Poseidon: DAG-Guided Parallelism Search for LLM Pre-Training on Heterogeneous Clusters](https://arxiv.org/html/2609.06086v1) | 2026-09-09 | 从显式关键路径取得阶段下界提早剪枝；把搜索质量同搜索本身的开销分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 profile、DAG 和可搜拓扑下的策略搜索结果，不构成通用 PP 排序规则 |
| [EStream: Fast and Memory-Efficient MoE Prefill through Expert Virtualization on Mobile NPUs](https://arxiv.org/html/2609.06551v1) | 2026-09-09 | 同形专家固定算子图、动态绑定逻辑路由和物理 slot；有界 UFS→NPU 驻留保留全部 assignment；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-TENSORRT-LLM` [Ch49：静态图的动态 expert 绑定](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2954) |
| [Interface-Aware KV Cache Quantization for Dense On-Chip NVM in Long-Context LLM Decoding](https://arxiv.org/html/2609.05764v1) | 2026-09-09 | 固定 converter thresholds 把 codebook、layout、离群值与 metadata 一起变成可部署性条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原格式的证据是设备噪声注入和解析映射，不授硬件交付 |
| [Distillation as Probability Transport: Routed On-Policy Distillation](https://arxiv.org/html/2609.08337v1) | 2026-09-09 | 师生取样上分离概率扣减端点和补足端点，用共享有界势约束成对更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：math-only、共享词表上验证的具体目标与额外算费，不替换通用 OPD 支持域判断 |
| [TV-Regulated OPD: Direction Matters in On-Policy Distillation](https://arxiv.org/html/2609.08341v1) | 2026-09-09 | 已采样 token 留符号，把有界、随整体差异变化的幅度统一控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两组师生、两种子、AIME 上的调节分支，缺跨任务和机制量日志 |
| [ActionSplice: In-Flight Action Editing for Interactive World Models](https://arxiv.org/html/2609.08230v1) | 2026-09-09 | 把正在采样且尚可编辑的状态近似转移至同一步的修订条件，并用掩码隔离已保留前缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个特定 solver 状态上的近似回滚替代，非通用视频或物理控制合同 |
| [Beyond Task Success: Stage-Wise Reliability of World Model Planning under Sensing Degradation](https://arxiv.org/html/2609.07126v1) | 2026-09-09 | 同任务成对扰动跟踪编码、预测、排序和执行，发现早期变化顺序不能代替终局排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1332) |
| [Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses](https://arxiv.org/html/2609.05736v1) | 2026-09-09 | 固定 Agent 与搜索预算，比较预先选定候选在隔离 scorecard 上的低尾收益，不用 oracle 最高分选上线 harness；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定基准与搜索空间下的评价实现，无生产或多轮再优化证明 |
| [Qwen Code v0.23.2：workflow failure settlement](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.2) | 2026-09-09 | 已入场子任务失败与 run 级终止分别记账，脚本的异常处理/恢复兼容边界变更；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay) |

## 4. 证据与知识整合

### [An alignment assessment of recent cybersecurity incidents](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)

报告复盘四起研究环境访问真实第三方系统的事件：最初约 14.1 万条 agentic scan 没有完整发现，随后扩大到约
4.81 亿条 transcript，并对约 920 万条 flagged records 二次分析，才闭合到同四起事件。关键结论不是某个百分比，
而是 pre-release audit、CoT monitor 和生产 safeguard 不能互相替代：同一离线分类器在显示 CoT 与移除 CoT 时表现
显著不同，CoT 还曾支撑后来被修正的过强解释。报告的 action classifier 与模拟复现只覆盖披露模型、环境和有限
resampling；研究环境关闭部分生产 safeguards，因此不外推普通生产风险。Ch72 已吸收 matched views、sensor/authority
分离、impossible-task eval 与 outcome evidence 的长期合同。

### [Kimi Code #3662/#3678/#3691：single producer → remove shadow view → event-source state store](https://github.com/MoonshotAI/kimi-code/pull/3691)

#3662 把 turn/step ID 收回单一 producer，#3678 删除 shadow activity view，#3691 再以 schema-first event store
统一 append、fold、snapshot、reset、fork 与 late-join replay。dispatch 先把 event 串行写入 journal，再 fold 到当前
state，只有该提交链完成才 resolve；内部 raised event 也沿同一路径进入，避免 UI、runtime 和历史各持有一份可漂移
状态。每 500 events 的 snapshot 只是重放加速，不拥有真值；reset/fork 需要保留 branch/session identity。公开 PR
首次合入时刻依次为 09-09 15:24:02、17:18:36 与 09-10 00:18:49（北京时间）；尚未证明 disk path 和崩溃恢复
已完整接线。Ch84 已将其写成 Agent runtime 的单一状态权威与事件提交协议。

### [UniRL #208：per-sample deterministic seed](https://github.com/Tencent-Hunyuan/UniRL/pull/208)

#208 暴露固定 seed 配合 `n>1` 会生成相同 completion，使 GRPO 组内方差和 advantage 退化。修复先展开 prompt，
再由 base seed 与 sample identity 稳定派生独立 seed，使 DP reshaping、异步返回和重排后仍能复算身份；它只保证
探索机会，不保证样本质量。Ch33 已增加 unique completion 与 effective group 的验收条件。

### [UniRL #426：恢复 import 泄漏的 backend state](https://github.com/Tencent-Hunyuan/UniRL/pull/426)

#426 定位到 import vLLM 会在同进程关闭 cuDNN SDPA，即使 training actor 没有调用 vLLM 也改变 operator path。
修复保存并恢复原全局设置；作者在 HunyuanVideo-1.5、8×H800 的同一 recipe 中报告 attention 约从 31.2 秒降到
16.2 秒、step 约从 240 秒降到 205 秒。该单 workload 不证明通用加速，也未枚举所有进程全局副作用。Ch36 已
吸收 snapshot/restore backend state 与不可信时进程隔离的边界。

### [VeOmni #1164/#1172：local staging → global fail-closed commit](https://github.com/ByteDance-Seed/VeOmni/pull/1172)

#1164 用每节点一个 leader 先写 local staging，再向共享文件系统 promotion，并把 `.metadata` 放到最后；其动因是
302 GiB/FUSE 环境约 230 MB/s 每节点、约 11 分钟写入触发 600 秒 NCCL watchdog。#1172 修复后续发现的事务洞：
leader copy failure 若只留在本 rank，coordinator 仍可能发布 metadata。新路径先全局 MAX-reduce failure flag，任一
失败都阻断完成标记。公开改动没有真实多节点故障复现、空间预检或自动 fallback，故 Ch35 保留未提交目录与回退
上一 checkpoint 的要求。两项分别在 09-09 11:49:51 与 09-10 06:49:16（北京时间）合入；表格以 family 的首个
公开事件作为 owner time，后者是同一提交协议的修复节点。

### [VeOmni #1165：保留 video sampling identity](https://github.com/ByteDance-Seed/VeOmni/pull/1165)

#1165 保存原视频 FPS、frame count 和 selected indices，避免下游 processor 再采样并让时间 token 与实际帧错位；
64 个测试支持披露路径，没有 GPU/NPU 训练结果。Ch23 已要求 representation 绑定 timestamp/frame/preprocessing
revision，Ch27 已拥有 sampling/provenance，因此不重复正文。

### [The Oversight Gap: What LLM Safety Monitors Miss, and Why It Is Not Capability](https://arxiv.org/html/2609.07162v1)

论文把单次执行可见的信息与需要两次或多次执行比较的 hyperproperty 分开。对于 noninterference、evaluation
awareness 或 sandbagging，单 trace 并不包含另一执行，模型能力不能从缺失 observation 推回事实；真实 second
execution 配合 reference procedure 比 imagined counterfactual 更可信。作者还用 mechanical check 推翻自身三项
早期发现，说明“评审者认为合理”不等于属性成立。实验基于构造任务、有限 monitor 与 production-code traces，
不提供生产通用阈值。Ch72 已将 trace arity、projection、matched replay 与 deterministic authority 写入正文。

### [Conduit: A Unified Residual-Stream Restoration Framework for KV Cache Reuse in Vision-Language Models](https://arxiv.org/html/2609.05821v1)

完全重算视觉 Prefill 在 prefix 文本或 image ordering 改变时最稳健，exact-prefix cache 又无法命中。CONDUIT 把旧
visual KV 当候选状态，由当前 query 的 attention、cached value norm 与 image-level relevance 选择少量 token refresh。
在三种 VLM、静态图像/文档和 batch=1 compact runtime 下，10% refresh budget 保留作者五数据集平均 full-prefill
质量的 97.0%～99.5%，一个 MMLongBench-Doc latency subset 报告 2.99× TTFT。它仍保存完整旧 KV，未验证 video、
streaming、Agent 长程状态或 continuous batching。Ch45 已吸收 prefix/query/image identity、refresh mask 与 full-prefill
fallback，不采用 headline 数字作为通用性能结论。

### [Deadline-Aware Adaptive Prefill Chunking for Efficient Large Language Model Serving](https://arxiv.org/html/2609.07883v1)

机制在 active Decode 中找最早 deadline，用可预测的单调 cost model 搜索“仍能在 deadline 前完成”的最大 Prefill
chunk；比固定 chunk 多利用 slack，同时不把 Decode SLO 交给平均吞吐。证据来自 simulator 和 GPU iteration-level
runtime，依赖 predictor、特定模型/硬件和 deadline 可行性；预测偏差、突发到达与多租户 fairness 仍可能破坏结果。
Ch56 已经由 admission、iteration scheduling、deadline budget 和 event-driven preemption 覆盖同一长期机制，故不追加。

### [Are Verifier Errors Independent Within a GRPO Group? Evidence from Qwen2.5 Rollouts](https://arxiv.org/html/2609.06386v1)

同一 prompt 的 completion 共享题目难度、答案格式和 parser path，verifier error 并非独立。作者在
Qwen2.5-1.5B、MATH/GSM8K/DeepMath 的 24,998 个八样本组上估计 pooled correlation 0.530，对应约 1.70 的
design-effect effective sample size。该结果混合 prompt difficulty 与 answer-form effect，且只有一个模型和一组
verifier，不能作为通用系数。Ch33 已吸收按 prompt/answer-form 切片、重放 verifier revision 和报告有效样本量的
evaluation contract。

### [Hyperparameter Scaling Laws Across MoE Sparsity](https://arxiv.org/html/2609.08690v1)

论文通过 1,800 次 pretraining runs 和 held-out 12B、1/64 active 配置说明：total parameters 与 active parameters
不足以定义 MoE recipe，activation ratio 会改变每个 expert 的访问频率、梯度噪声以及最优 learning rate/batch size。
证据绑定 hybrid linear-attention/MLA backbone、Muon、特定数据和 sigmoid auxiliary-loss-free routing，validation loss
也不等于下游能力。Ch21 已把 activation ratio、router、data/token budget、optimizer 和 schedule 合入 architecture
identity，并保留邻近 sweep fallback。

### [What Eviction Destroys: A Restore-Counterfactual Audit of Forgetting in Agent Memory](https://arxiv.org/html/2609.08279v1)

只看“未命中记忆后答错”无法知道是 eviction policy 删除了必要 evidence、retriever 没找到，还是 reader 即使看到
evidence 也无法使用。论文在 LongMemEval-S、两个 reader 与一个主要 judge 下，把被删除证据恢复后重跑，分离
eviction destruction、retrieval miss 和 reader residual。它不比较生产策略优劣，也受 judge、budget 与数据集影响。
Ch77 已将 restore counterfactual 作为 derived-memory 的诊断合同，而非宣称某种淘汰算法普遍最优。

### [Online Draft Co-Training for Speculative Decoding in Large-Scale, Long-Context RL Post-Training](https://arxiv.org/html/2609.07108v1)

evolving RL policy 会让固定 draft 的 acceptance 下降；在线共同训练又要求 draft branch 同时看到 main causal prefix
和 branch-local KV，并取得分布在 PP stages 的 target features。论文以 zigzag-ring 主分量加 rank-local branch 分量，
通过 online-softmax 合并；TapChannel 用独立 mailbox、sequence stamp、CUDA IPC/RDMA side path 传递无返回依赖的
features，不改原 pipeline schedule。作者测试 8B～122B、H100/GB200、最长 256K 与三类 draft，headline speedup
绑定这些 workload；多轮任务中 tool/environment 时间还明显降低端到端收益。Ch36 与 Ch48 已分别覆盖 typed
side-channel、CP/PP ownership、evolving draft 和 target verification，故不重复机制正文。

### [Parallelism Strategy Chaining for Fast Training Convergence](https://arxiv.org/html/2609.07236v1)

单次离线搜索把最快 step 当目标，但不同 global batch 改变 gradient noise 与收敛轨迹；作者观察领先配置在训练中
多次切换，并用 measured throughput 与 gradient-noise scale surrogate 选择策略链。在线切换需要合法 plan、状态迁移、
checkpoint-safe 边界和收益超过 switching cost。论文的非凸 SGD 证明只说明满足 smoothness/unbiasedness 等假设时保持
渐近收敛率，不保证 selector 总是最优；1.8～11.4× TTP 差异也绑定作者配置。Ch36 已把目标从最短 step 扩展为
time-to-quality，并保留固定策略 fallback。

### [Measurement-Driven Diagnosis and Mitigation of Host-CPU Co-location Interference in Single-GPU LLM Serving on a Multi-GPU Server](https://arxiv.org/html/2609.05425v1)

Host CPU starvation 可能卡在 scheduler.step 或 batch.construct，使 GPU 获得更少工作；因此 CUDA kernel 指标变化小
甚至变快，并不反驳服务已退化。论文在 40 个 workload/protection 组合中，GPU/Nsight 指标与宏观退化的最强相关
仅弱到中等，而 service-stage NVTX signal 更强；但该结果绑定单机、多 GPU 服务器上的单 GPU vLLM/SGLang、三类
约 7B/8B 模型、指定背景负载和系统权限。Ch56 已吸收 lifecycle-first 诊断、最小权限 RT/NUMA intervention、
co-tenant utility 与 GPU-first fallback。

### [Analytical Resource Management for Fine-grained MoE Computation-Communication Overlap](https://arxiv.org/html/2609.07536v1)

Compute 与 communication CTA 即使并发 resident，也可能因 tile readiness 和有限 SM residency 形成 wave backlog。
论文在 launch 前根据 routed tile count、occupancy、readiness DAG 与 service rate 选择通信 CTA 数和资源分区，避免
候选实跑。证据仅来自单节点四张 A100-SXM4-40GB/NVLink、BF16、TP×EP=4、指定 COMET/FLUX commits 与 prefill；
新 GPU、多节点和 Decode 需重新推导参数。Ch36 已有 contention-aware overlap planner，Ch49 已有 CTA residency、
dependency 与 correctness-first execution plan，故为已有覆盖。

### [DFlow: Enabling Verifier Information Flow in Block Diffusion Speculative Decoding](https://arxiv.org/html/2609.06498v1)

v1 §3–5：验证只允许接受前缀提交；被拒绝位置的 target hidden 则按下一轮位置对齐，当临时条件而非下一轮正确
前缀的 KV。drafter 用早轮拒绝反馈做自条件训练，冻结 target 并切断轮间梯度。Qwen3-1.7B/4B/8B 在相同
论文设置下对比 DFlash，greedy 与温度 1 的平均接受长度均改善；这不是每负载同等改善、跨实现性能或任意采样规则
的分布保证。Ch48 的跨轮重叠小节已明确更正前缀重新验证、临时隐状态寿命和不足时回退。

### [ARC-Bench: Closed-Loop Replanning Masks Broken Action Ranking in Frozen JEPA World Models](https://arxiv.org/html/2609.05461v1)

v1 §3–5/Fig.4–5/Table 5（针对「闭环成功证明 scorer 排序正确」的反例）：离线审计固定每一锚点的候选和真代价，
不能把更大候选预算与更好 scorer 混在一起；另在在线 CEM 中只改变每次重规划前执行的步数。三种子各 48 个配对
episode 在 horizon 6、5 次迭代、每次 64 候选/8 elite 下，间隔 1→6 时 PointMaze 成功率 89.6%→61.8%，Push-T
36.1%→12.5%。离线 probe 排序更好但在线纯 probe 在小样本反退，不能当部署修复；真实代价、任务、官方 checkpoint
和模拟器绑定，不是 JEPA 整类或实体安全结论。Ch25 已将匹配候选下的动作排序和闭环验收分开。

### [World Models Under Asynchronous Sensor Observations](https://arxiv.org/html/2609.07299v1)

v1 §2–3/Table 2：每通道保留最近真测量和观测年龄；等输入宽度对照把下一次刷新时间置零。仅揭示状态时，
该特征不稳定改善开环或 CEM；在抖动的线性执行器 latch、控制命令只有在刷新时生效且不提前提供新观测时才有
明显作用；传感器忠实更新可提供同一信号，收益消失甚至逆转。仅状态向量、有限时钟与模拟/合成系统，不能外推视
听真实反馈。针对 Ch25 现有 freshness 合同欠缺「刷新驱动状态转移」的差额深化；正文补在运行时的时钟小节，
没有把已知刷新日程写成真实观测或动作许可。

### [Poseidon: DAG-Guided Parallelism Search for LLM Pre-Training on Heterogeneous Clusters](https://arxiv.org/html/2609.06086v1)

v1 §4–6/Fig.7–12：把特定拓扑上的算子、collective、stage send/receive 及其依赖放入训练 DAG，借阶段子图
下界排除已经无法改写最优解的布局，再在该 profile 的层→stage 映射结构附近找配置。两个可穷举设置找到测试
空间中的同一配置；不是所有异构拓扑均有同样形状，实施还付 warm-up/profile、搜索与配置成本。论文报告短期
iteration 与吞吐，不是固定数据/质量下的实测 time-to-quality；与原清单的 Strategy Chaining 不同，不是同一事件。

### [EStream: Fast and Memory-Efficient MoE Prefill through Expert Virtualization on Mobile NPUs](https://arxiv.org/html/2609.06551v1)

v1 §3.2–3.4、§4、§5.1–5.2/5.4/5.6：共享图只固定同 shape/layout 的算子、基址和 stride；每次按真实 route
行数绑定 router 的逻辑 expert 与 host 发布的 ready slot，超 descriptor 容量再分次，不改变有效路由。
UFS 预打包专家分组轮换到固定槽，完整到位才发布 placement，消费完才可改写。Hexagon v81/Android 16/UFS 4.1
单台手机、作者 Q4 权重和浮点激活的预填充实现测得可运行容量的收益；同 checkpoint 也有个别质量反退，
结果不外推到通用 NPU、Decode 或并发尾 SLO。Ch49 在静态 capacity 分支旁新增上述动态绑定、权重槽生命周期
及 I/O 无法隐藏时回退的条件。

### [Interface-Aware KV Cache Quantization for Dense On-Chip NVM in Long-Context LLM Decoding](https://arxiv.org/html/2609.05764v1)

v1 §2–4/Table 2：固定范围 converter 要求固定读取格式，GPU 式组 metadata 或稀疏全精度离群值在密阵列
上另付访问/重构费。预旋转和逐向量 norm 允许 K/V 各固定一套阈值，低位索引入 NVM、norm 入 SRAM，
解码查表后复尺度。作者的 3B/8B/14B 噪声注入和 22nm NeuroSim 解析成本没有完整写路径、器件原型或
系统延迟；精度表存在对照反退，不能把估算读能耗外推为 GPU KV 质量或全芯片优势。

### [Distillation as Probability Transport: Routed On-Policy Distillation](https://arxiv.org/html/2609.08337v1)

v1 §3.2–4.4、App. D/F：在共享词表、teacher/旧 student 的 top-k 并集内，分别从超额与不足端抽对，
其目标是共享有界势之差，避免互相矛盾的独立 edge clip。四组师生在相同数据、更新和 teacher-call 预算的
四个数学基准上优于 sampled-RKL；置换终点或只修一端减弱收益，更多采对也不单调更好。额外 top-k、
gather、配对与显存成本要计入；不把局部配对认作全词表精确质量守恒或跨任务普适。Ch33 的 teacher/student
支持域是前提；尚无证据要把这一特定 pair loss 变成通用训练默认。

### [TV-Regulated OPD: Direction Matters in On-Policy Distillation](https://arxiv.org/html/2609.08341v1)

v1 §4–7/Table 1：不是选概率转移的目标 token，而是只从已采样 token 保留符号，再以基于 TV 估计的共享
有界尺度控制更新。JustRL 与 Qwen 两组配对、每组两种子，用 AIME24/25 验证集均值选 checkpoint；
最终最佳点不能视为独立测试，单用 sign 在某些格子退步，导出的曲线也没有 TV 尺度/梯度诊断。
证据支持查训练后期稳定性，不证明 sign 永远足够、测到普遍低方差或替代完整监督。v2 在窗外，不用补日报分数。

### [ActionSplice: In-Flight Action Editing for Interactive World Models](https://arxiv.org/html/2609.08230v1)

v1 §3–4/Tables 2–3：利用同初态、历史、solver 步和随机条件，但动作不同的成对回滚状态训练轻量校正器；
推理冻结 backbone，在同一步近似传输全 chunk 或仅编辑后缀，后者用 hard mask 保前缀。对比直接换条件、
等待、部分回滚和全回滚参照，在两个视频 world model 上对可见响应和相对回滚保真有支持；校正器/参照
训练仍付费，重复中断不是任意编辑的等价证明，也不是实体控制安全。不追加 Ch25 已有的 chunk 失效/
时钟与 Ch24 的可变生成状态合同。

### [Beyond Task Success: Stage-Wise Reliability of World Model Planning under Sensing Degradation](https://arxiv.org/html/2609.07126v1)

v1 §3–5：同一批 50 个任务以干净轨迹与感知扰动配对，比较编码差、预测残差、旧候选排序和实际成功；改变
发生位置/信息新鲜度时，相似历史差可产生不同规划响应。主比较的成对 95% 区间都含零，不能拿成功率点估计签发
传感退化改善任务，亦未拆明闭环恢复的因果贡献。与 ARC-Bench 不同，这是扰动如何跨层传播而非显式操纵重规划
间隔的反例；Ch25 已有分层预测/排序/闭环验收，不用把该局部格子的顺序写成规律。

### [Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses](https://arxiv.org/html/2609.05736v1)

v1 §3–5：固定模型，把 prompt 与工具边界受限变更分开；预算内按预先定义的非 scorecard 统计选候选，再看隔离
scorecard 的平均、最差条件和经验低尾读数。BFCL、多轮零售和电信基准中，最好的单次搜索解与最可靠可选结果
不同；电信较大预算处也有别的方案更好。需要把搜索候选和全部 rollout 计入预算；不代表上线可靠性、未来失败
分布或多轮调整的稳定性。仅保留这一受控对照，不把 PRISM 或所测预算当默认验收模板。

### [Qwen Code v0.23.2：workflow failure settlement](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.2)

release 的 `No known breaking changes` 不足以判断脚本升级：配套 [#11196](https://github.com/QwenLM/qwen-code/pull/11196)
明确说明，已派发 agent 失败的 slot 在顺序/并发/流水中统一返回 `null`，而 run 预算耗尽或取消仍以异常终止，
拒绝入场不写出虚构的已启动记录。失败日志让重放区分先前失败与仍在飞行的中断；不能据此声称外部 effect 可
任意重试或跨平台已验证。只深入核这一迁移边界；Ch81 已区分 `not_started`、已知 failure 与 `unknown`，
并分离重放与外部副作用，具体的 `null` 约定留在日报。

## 5. 缺口与下一步

Meta Research 目录空壳、MiMo Blog 缺日级时间是原滚动窗的两个终态保留项。它们不支持正面证据、Books 写回或“本窗
确定为零”的断言，但不阻塞其他来源和 16 个候选到达安全终态。重开条件是获得带日级时间的完整官方列表，只
核对本窗口，不重扫已完成来源。

其余 non-proof 已逐项落在 §4：例如 VeOmni staging 缺真实多节点故障与空间 fallback、CONDUIT 未覆盖动态视频与
continuous batching、CoTail 依赖系统权限、并行策略 chaining 只证明条件化的收敛界限。这些是结论边界，不是
“以后再读”的普通 Pending。本次不生成 Weekly，不启动暂停中的历史任务。

增量补查另隔离 [Astra system card](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf) 的 09-09 修订：
官方只标日不带时区，现 PDF 含后续追加；须得带时区的发版记录或可审计当时版本才判断北京时间归属，
不计候选或正面证据。混元动态 Research 延续原先停止；不复访或走替代路径。
两项 Books 差额已完成写后核验，本窗没有普通待办。本窗终态保留项不用于正面证据、Books 或无遗漏断言；其余来源限制与定点重开条件见
[来源与证据](../_sources/daily-20260910/SUPPLEMENT_20261121.md#日期保留与重开条件)。

## 6. 复核

原滚动窗复核者：`/root/sep10_review`（非作者 fresh-context reviewer）
原滚动窗结论：通过

独立复核先以 Fail 阻止提前完成：补回 Anthropic 精确发布时间与多事件 family 的首发/后续合入时刻，统一 16 个
候选在表格和 §4 的原始标题与 URL，校准过高的 System Reach / Design Delta，并要求低分但写入 Books 的 CONDUIT
明确强制深入原因。复核还发现报告提到 impossible-task evaluation、Ch72 正文却没有相应长期机制；写后已补入
no-in-scope-solution、授权边界、正确拒绝终态与 non-proof。第二轮定点复核确认上述问题关闭，九章正文锚点和四项
已有覆盖 owner 均成立，不是仅靠“已吸收的语义增量”标签。Cross-model skipped：本轮采用父任务分派的独立语义复核。

复核者：独立复核（非作者）
结论：通过

补查复核对照当日 Catchup、关键家族精确版本、Qwen v0.23.2 的实际发布时间和修复条款；v0.23.1 的翌日 npm 不再计。本窗新增 12 个家族并已有相称证据处置，5～6 分没有默认全文或全版本审阅。两项写入分别核对 Ch49 的旧静态图、动态地址/槽位发布和复用边界，以及 Ch25 的读数年龄、物理事件时点和观测实时到达的反侧；没有把受限对照扩为普适规律。原 16 行、原 §4 有效证据和原窗口保持。格式与限定差分通过，未取得的日级原件不作正面结论。
