# 84 章学习深度矩阵

首轮逐章核验 L2。表中的 Target 是长期目标，和进度表的 target_level 对应。只有满足本行证据和累积要求才升级。T 表示[学习模块](CHECKLIST.md)，排期见[执行日历](STUDY_PLAN.md#执行日历)，当前等级与证据见 [progress.yaml](progress.yaml)。

[Lab 阶段](../labs/LAB_CONTRACT.md#完成门禁)按实验问题验收。基础 A 可作为机制证据，不能替代工程实测。仅为章节升级所需的变体、分支和框架专项，本轮登记缺口，评定目标等级时补验。完整计划仍须通过各模块必做项与 Gate、所有必做 Lab 阶段和[四项 L6](#四个-l6-anchor)。

## 首轮优先级

按 Serving / Inference 主投安排。优先级决定补证顺序，章节仍按下表的 Stable Node 归属。前置实验和安全、恢复要求优先于章节排序。

| 顺序 | 章节 | 首轮怎样学与验 |
| --- | --- | --- |
| P0 核心系统 · 32 章 | Ch4、14–22、30、33、35–39、42–50、52、54–56、69–70 | 先闭卷，再围绕训练和推理各追一条真实路径。拿数值预测、原始事件与失败恢复解释取舍。四个 L6 另验 |
| P1 系统衔接 · 35 章 | Ch1、3、5–9、11–13、27–29、31–32、34、40–41、51、53、57–68、71–73 | 用已有制品或一次请求讲清上下游、状态归属与失效条件。框架部署或源码证据不足就保留长期差距 |
| P2 扩展机制 · 17 章 | Ch2、10、23–26、74–84 | 先用一个反例闭卷验 L2。05A、06A、14A、15A 按各自合同做完，额外变体和协议专项按需补 |

同一张图或同一份实验可供多章引用，每章单独回答约束、旧方案、失效条件、改进与新代价。未评先做闭卷诊断，能证明的级别直接按[累积标准](README.md#章节验收)核验。首轮、四柱和完整计划分别见[阶段门禁](STUDY_PLAN.md#阶段门禁)。

## Part I 世界观

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch1 `WORLDVIEW-WHY-AI-SYSTEM` | 模型部署、能力交付与完整 AI System 的边界 | L3 | 为一个优秀 Demo 写出 production gap、状态流和能力发布门禁 | T01 |
| Ch2 `WORLDVIEW-AI-HISTORY` | 能力范式如何随数据、算力和系统约束演化 | L2 | 闭卷重建设计演化时间线，并解释三处旧方案共存边界 | T01 |
| Ch3 `WORLDVIEW-KNOWLEDGE-TREE` | capability production、delivery、governance 与 Agent loop | L3 | 将五项陌生技术定位到 Stable Node，并解释 owner 冲突 | T01 |
| Ch4 `WORLDVIEW-WHY-MODELS-LEARN` | objective、gradient、optimization 与泛化的不同职责 | L5 | 01A 梯度与错误归约、配对偏移，区分过拟合与优化失败还需哪些证据 | T02 |
| Ch5 `WORLDVIEW-REPRESENTATION` | 分布式表示、inductive bias 与可解释性边界 | L4 | 对小模型 activation/embedding 做 probe，并给出不能证明的结论 | T02 |
| Ch6 `WORLDVIEW-TRANSFORMER` | content-dependent routing、短依赖路径与并行训练 | L3 | 比较 RNN、Conv、Attention 的依赖路径、并行度和新瓶颈 | T02 |
| Ch7 `WORLDVIEW-SCALING-LAW` | 经验幂律、compute-optimal allocation 与外推边界 | L3 | 从小规模数据拟合 log-log 关系并展示一次错误外推 | T02 |
| Ch8 `WORLDVIEW-LLM-INTELLIGENCE` | operational capability、emergence、可靠性与意识边界 | L3 | 设计 capability/reliability 分层评估并解释 aggregate 失真 | T02 |
| Ch9 `WORLDVIEW-SYSTEM-EVOLUTION` | Pipeline、Serving、平台与 Agent runtime 的瓶颈迁移 | L3 | 从单机训练到 Agent 画出 artifact、state 和 control handoff | T03 |
| Ch10 `WORLDVIEW-FUTURE` | 约束驱动情景分析而非产品预测 | L2 | 为两个未来方向写驱动力、新瓶颈、不确定性和证伪信号 | T03 |

## Part II 模型基础

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch11 `MODEL-TOKENIZER` | 文本到 token ids 的离散接口与压缩权衡 | L4 | 手工完成一次 BPE merge，比较多语言长度与 byte fallback | T03 |
| Ch12 `MODEL-EMBEDDING` | lookup、连续表示、output projection 与 weight tying | L4 | 用 one-hot 等价验证 lookup，追踪 `[B,T]→[B,T,d]` | T03 |
| Ch13 `MODEL-POSITION-ENCODING` | 顺序注入、relative position 与 RoPE 旋转 | L4 | 数值验证 RoPE dot product 的相对位置性质和长度边界 | T03 |
| Ch14 `MODEL-SELF-ATTENTION` | Q/K/V routing、mask、softmax 与 shape | L5 | 02A 手写 attention 对齐参考，mask 与 scale 负例被识别 | T04 |
| Ch15 `MODEL-MULTI-HEAD-ATTENTION` | head split、子空间与 MHA/GQA/MQA | L4 | 推导三种 KV shape、参数量和容量差异，验证 layout 转换 | T04 |
| Ch16 `MODEL-FFN` | token-wise nonlinear transform、SwiGLU 与 GEMM shape | L5 | 复用 02A 输入，对照 MLP/GLU/SwiGLU 的参数、FLOPs 和执行形状 | T04、T19 |
| Ch17 `MODEL-TRANSFORMER-LAYER` | residual、normalization 与可堆叠梯度路径 | L5 | 复用 02A 权重与样本，分别验证 Pre/Post-Norm 的激活、梯度对齐与负例 | T04、T19 |
| Ch18 `MODEL-DECODER-ONLY` | causal objective、shifted targets 与生成接口 | L4 | 从 `[B,T,V]` loss 推到逐 token loop，并完成 reference parity | T04 |
| Ch19 `MODEL-KV-CACHE` | 模型级 K/V state 来源和缓存前后计算 | L5 | 03A 逐步对齐 cached/full logits，核对有效长度、回滚与 KV 字节 | T05 |
| Ch20 `MODEL-SAMPLING` | logits、temperature、top-k/top-p 与随机状态 | L4 | 固定 logits 比较采样策略，验证重新归一化和 RNG replay | T05 |
| Ch21 `MODEL-MOE` | router、conditional capacity、load balance 与 dispatch | L5 | 04A 固定路由，核对分组执行、热点、溢出与错误回填 | T05、T19、T20 |
| Ch22 `MODEL-LONG-CONTEXT` | accepted length、position、利用率与系统容量 | L5 | 03A 验输入和计算等价，07A 重载后按同一位置组回测，区分接收长度、有效利用与容量。未学会任务时保留利用率缺口 | T05、T22 |

## Part III 多模态、生成与世界模型

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch23 `MULTIMODAL-REPRESENTATION` | modality、time、alignment 与 provenance identity | L3 | 注入模态/时间错配并解释 fusion 输出为何仍可能看似合理 | T06 |
| Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` | AR、Diffusion、masked generation 的 commit contract | L4 | 05A 对照两种生成轨迹的可编辑状态、提交与逻辑工作量 | T06 |
| Ch25 `MULTIMODAL-WORLD-MODELS` | action-conditioned transition、latent rollout 与事实状态 | L3 | 06A 用同一初态的两种动作区分预测、观察与已提交动作 | T06 |
| Ch26 `MULTIMODAL-EMBODIED-VLA` | perception、action chunk、controller 与环境反馈 | L3 | 06A 在障碍与过期观测下验证暂停、修正和恢复 | T06 |

## Part IV Training System

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch27 `TRAIN-DATA` | 数据身份、分布、质量、synthetic data 与 lineage | L5 | 07A 记录切分与污染拒绝，用 01A 的分布变化样本解释质量边界 | T07、T21 |
| Ch28 `TRAIN-PRETRAINING` | next-token objective、batch、信号与能力 prior | L4 | 实现最小 objective，区分 loss、gradient、数据和系统信号 | T07 |
| Ch29 `TRAIN-SFT` | chat template、loss mask 与 demonstration distribution | L5 | 对同一数据比较 mask/template 变化和 held-out 行为 | T07、T21 |
| Ch30 `TRAIN-LORA` | low-rank update、adapter identity、merge 与部署 | L5 | 08A 复核已有 LoRA 记录，同底座验增量合并、卸载与错误版本拒绝 | T07、T21 |
| Ch31 `TRAIN-RLHF` | 偏好信号、能力/行为分布变化与评估切片 | L5 | 构造平均 KL 相近但 slice regression 不同的反例 | T08、T21 |
| Ch32 `TRAIN-PPO` | rollout、reward、advantage、clip/KL 与多状态训练 | L5 | toy PPO 追踪 policy/reference/value/optimizer state 和 instability | T08、T21 |
| Ch33 `TRAIN-GRPO` | group-relative estimator、DAPO 分支与 RL runtime | L6 | 实测 GRPO 恒奖组或长度偏差，完成 rollout 诊断挑战。若 08B 选其他分支须另补 | T08、T21 |
| Ch34 `TRAIN-DPO` | offline preference objective、reference 与 beta | L5 | 同一 preference set 比较 DPO/SFT，并检查 rejected slice | T08、T21 |
| Ch35 `TRAIN-CHECKPOINT` | 可恢复、可转换、可部署的完整模型资产 | L5 | 07B 两处中断恢复、损坏拒载与 07A 版本追溯 | T09、T20 |
| Ch36 `TRAIN-DISTRIBUTED-TRAINING` | process group、collective、global batch 与 failure | L6 | 09A/B 核对全局分母、逐卡轨迹与恢复，T20 补拓扑实测和跨布局重载，完成慢 rank 诊断与并行预算挑战 | T09、T20 |
| Ch37 `TRAIN-TENSOR-PARALLEL` | 单层 operator shard、collective 与 GEMM shape | L5 | TP/reference 数学对齐，扫描 shard shape 与通信 break-even | T09、T19、T20 |
| Ch38 `TRAIN-PIPELINE-PARALLEL` | stage partition、microbatch、bubble 与 schedule | L5 | 模拟 GPipe/1F1B timeline，测 bubble、activation 和 failure | T10、T20 |
| Ch39 `TRAIN-ZERO` | model-state redundancy、shard 与通信/恢复成本 | L5 | 计算并验证 stage 1/2/3 memory ledger 和 collective 差异 | T10、T20 |
| Ch40 `TRAIN-MEGATRON` | 多维并行组合与 Megatron runtime owner | L4 | 绑定版本追踪 TP/PP/EP/CP 配置到核心源码和 checkpoint | T10、T20 |
| Ch41 `TRAIN-DEEPSPEED` | ZeRO/runtime 组合、offload 与生命周期 | L4 | 追踪配置到 state partition/communication 路径，比较 Megatron 边界 | T10、T20 |

## Part V Inference System

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch42 `INFER-REQUEST-LIFECYCLE` | admission、Prefill、Decode、stream 与完成状态 | L4 | 为一次请求生成可回放状态 trace 和 TTFT/TPOT 边界 | T11、T22 |
| Ch43 `INFER-PREFILL` | prompt parallel compute、初始 KV 与 TTFT 干扰 | L5 | 03B 固定生成步数改变提示长度，再按负载与执行批形状核算 TTFT 和合格吞吐，分块另验 | T11、T19、T22 |
| Ch44 `INFER-DECODE` | 严格时间依赖、访存、batch shape 与 TPOT | L5 | 03B 固定提示改变生成步数，用 GPU 轨迹区分计算、权重/KV 访存与启动开销，列出未排除的解释 | T11、T19、T22 |
| Ch45 `INFER-KV-CACHE` | runtime cache 生命周期、reuse、eviction 与一致性 | L5 | 03A/10A 复验身份、损坏与共享，03B 实测容量压力、回收与恢复 | T11、T22 |
| Ch46 `INFER-CONTINUOUS-BATCHING` | iteration membership、admission、fairness 与 preemption | L5 | 10A 对照静态和逐轮补位，10B 或 T22 单改调度，检验吞吐与尾部、公平性是否冲突 | T12、T22 |
| Ch47 `INFER-PAGED-ATTENTION` | logical blocks、physical placement、sharing 与 CoW | L5 | 10A 核对分页、引用与写时复制，实测页大小对碎片和容量的影响 | T12、T22 |
| Ch48 `INFER-SPECULATIVE-DECODING` | draft、target verification、commit 与 exactness | L5 | 10A 对照目标独跑，验证接受、拒绝、残差分布和有效前缀回滚 | T12、T22 |
| Ch49 `INFER-TENSORRT-LLM` | kernel/fusion/quantization 到 execution plan | L6 | 追踪 TensorRT-LLM 实际构建、执行与 kernel，对照 shape，复验故障与恢复，完成性能诊断挑战 | T12、T19 |
| Ch50 `INFER-VLLM` | scheduler、KV manager、workers 与 engine state | L6 | 追踪 vLLM 请求与资源回收，按 [T22](CHECKLIST.md#t22-inference-runtime-l6-track) 的竞争假设要求诊断未知尾延迟或 KV 场景 | T12、T22 |
| Ch51 `INFER-SGLANG` | prefix reuse、structured generation 与 program runtime | L5 | 对同一 workload 比较 prefix/structured path 与 plain generation | T13、T22 |
| Ch52 `INFER-DYNAMO` | 分布式 request/control/KV paths 与 placement | L5 | 11A/B 验状态感知路由、远端 KV 接管与故障恢复 | T13、T20、T22 |
| Ch53 `INFER-KSERVE-TOPOLOGY` | 声明式 LLM topology、EPP 与 worker groups | L4 | 追踪 CRD 到 Gateway/EPP/worker desired-state handoff | T13、T20 |
| Ch54 `INFER-GPU-MEMORY` | weights、KV、workspace、communication 与 reserve | L5 | 建立容量计算器并用实测峰值解释预算误差 | T13、T19、T22 |
| Ch55 `INFER-PD-DISAGGREGATION` | phase split、KV transfer、独立扩缩容与 break-even | L5 | 11B 双进程实际传输，对照重算，另推演 PD 排队、传输与 SLO 持平条件 | T13、T20、T22 |
| Ch56 `INFER-SCHEDULING` | phase、token progress、KV ownership 与 SLO 调度 | L5 | 11A 回放负载、局部性与截止时间策略，注入热点、过期状态并复核饥饿风险 | T13、T20、T22 |

## Part VI AI Infrastructure

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch57 `PLATFORM-FOUNDATIONS` | capability lifecycle、control/data/evidence planes | L3 | 为一个 Demo 写出平台化对象、owner、Gate 和 rollback | T14 |
| Ch58 `PLATFORM-KUBEFLOW` | 组合式 ML platform 与组件边界 | L3 | 画出当前本地 Kubeflow desired/observed state 和最小保留路径 | T14 |
| Ch59 `PLATFORM-MODEL-REGISTRY` | artifact identity、lineage、stage 与 release evidence | L4 | 从 dataset/checkpoint 追踪到 deployable revision 和 rollback | T14 |
| Ch60 `PLATFORM-TRAINING-OPERATOR` | 声明式训练 workload、rank lifecycle 与恢复 | L4 | 追踪 CRD reconcile、Pod/rank identity、failure 和 status | T14 |
| Ch61 `PLATFORM-KSERVE` | model service desired state、revision 与 rollout | L4 | 部署小模型并追踪 controller 到 endpoint/canary/rollback | T14 |
| Ch62 `PLATFORM-GATEWAY` | traffic policy、model routing、auth 与 data path | L4 | 验证 route、timeout/retry、identity 和 failure attribution | T14 |
| Ch63 `PLATFORM-GPU-SCHEDULER` | useful capacity、topology、queue、fairness 与 gang | L5 | Lab 12 测 starvation/preemption/locality，解释 GPU 利用率误导 | T15、T20 |
| Ch64 `PLATFORM-VOLCANO` | queue/gang/priority 的具体实现映射 | L4 | 绑定版本追踪一次调度 decision 和 unschedulable reason | T15、T20 |
| Ch65 `PLATFORM-KAI-SCHEDULER` | topology-aware scheduling 与实现边界 | L4 | 与 Volcano 在同一 workload/constraint 下做机制对照 | T15、T20 |
| Ch66 `PLATFORM-EVALUATION-SYSTEM` | EvalSpec、slice、judge、release Gate 与证据 | L5 | 13A 构造总体通过但关键组失败的负控，核对拒绝和缺证暂停 | T15、T21 |
| Ch67 `PLATFORM-MONITORING` | metrics、SLO、aggregation 与 detection boundary | L4 | 为训练/推理各定义信号、分位数、标签和不能证明的结论 | T15 |
| Ch68 `PLATFORM-LOGGING` | event identity、diagnostic context 与审计边界 | L4 | 设计结构化事件并从失败恢复链验证完整性 | T15 |
| Ch69 `PLATFORM-TRACE` | 跨 gateway/runtime/GPU/tool 的 causal path | L4 | 串联一次端到端 trace，定位缺失 span 和错误归因 | T16 |
| Ch70 `PLATFORM-COST` | workload、capacity、goodput 与单位经济性 | L4 | 用实测 workload 建立容量/成本模型和 sensitivity | T16 |
| Ch71 `PLATFORM-MULTI-TENANT` | identity、quota、isolation、fairness 与 noisy neighbor | L4 | 注入资源竞争并验证 quota、隔离和归因 | T16 |
| Ch72 `PLATFORM-SECURITY` | data/model/tool/supply-chain threat 与 authority | L5 | 完成 threat model，注入一条越权或污染路径并 fail closed | T16 |
| Ch73 `PLATFORM-PRODUCTION` | readiness、canary、rollback、incident 与 evidence loop | L5 | 13B 在真实隔离路由上复验灰度、可追溯回退与恢复 | T16 |

## Part VII Agent

| Ch / Stable Node | 核心学习内容 | Target | 最低验收证据 | 学习模块 |
| --- | --- | ---: | --- | ---: |
| Ch74 `AGENT-PROMPT` | soft instruction、interface 与不可执行保证 | L3 | 构造 prompt variation，区分行为引导和 authority contract | T17 |
| Ch75 `AGENT-CONTEXT` | per-call working set、assembly、budget 与 provenance | L4 | 对相同任务比较 full/bounded context 和 evidence loss | T17 |
| Ch76 `AGENT-RAG` | retrieval、evidence identity、ranking 与生成边界 | L4 | 构造 stale/conflicting corpus，测 retrieval 和 answer attribution | T17 |
| Ch77 `AGENT-MEMORY` | persisted derived state、retention、supersession 与删除 | L4 | 14A 验证过期记忆、撤权、删除与租户范围 | T17 |
| Ch78 `AGENT-TOOL-CALLING` | typed proposal、authorization、effect 与 receipt | L5 | 15A 注入超时和重复回执，核验实际效果与唯一提交 | T17 |
| Ch79 `AGENT-PLANNING` | proposal decomposition、search 与环境事实边界 | L4 | 比较静态/动态 plan，在 tool failure 下追踪 replan | T18 |
| Ch80 `AGENT-REFLECTION` | diagnosis、bounded retry 与 verifier 失效 | L4 | 复现 self-critique 改写正确答案或放大错误的反例 | T18 |
| Ch81 `AGENT-WORKFLOW` | durable transition、idempotency、commit 与 recovery | L5 | 15A 丢回包后查证再恢复，核对持久化工作流状态 | T18 |
| Ch82 `AGENT-MULTI-AGENT` | delegation、typed handoff、shared truth 与 coordination tax | L5 | 15A 同预算比较单 Agent 与一次委派的质量、代价与错误传播 | T18 |
| Ch83 `AGENT-MCP` | protocol、capability discovery、transport 与 security | L4 | 追踪一次 MCP request/response/error 和 trust boundary | T18 |
| Ch84 `AGENT-PLATFORM` | identity、policy、resource、evidence 与运行时编排 | L5 | 将 Lab 15 接入平台 Gate，完成 governed action design | T18、T23 |

## 四个 L6 Anchor

T19–T22 各自先核对累积证据、执行轨迹或 profiler、故障及恢复复验，再约独立挑战。相邻节点用于解释跨层取舍，各章按自己的证据定级。四项全部通过才通过[四柱验收](STUDY_PLAN.md#t22-gate四柱纵深)。

| Track | L6 Anchor | 必须串联的邻接节点 |
| --- | --- | --- |
| GPU / CUDA | Ch49 `INFER-TENSORRT-LLM` | Ch14、16～17、21、37、43～44、54 |
| Distributed AI | Ch36 `TRAIN-DISTRIBUTED-TRAINING` | Ch35、37～41、52、55～56、63～65 |
| RL Infrastructure | Ch33 `TRAIN-GRPO` | Ch27～32、34～35、66 |
| Inference Runtime | Ch50 `INFER-VLLM` | Ch19～22、42～49、51～56 |

未参与者临场给出陌生负载、故障或约束变化。按[最终答辩](plan.md#最终答辩)限时诊断，用[章节证据卡](templates/CHAPTER_EVIDENCE.md#l6-design--debug-challenge)记录首答、揭示信号后的修正与复核结果。
