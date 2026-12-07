# Weekly Research — 2026-W02

**规范：** V3
**窗口：** 2026-01-04 ～ 2026-01-10
**窗口说明：** 2026-11-22 增量恢复：保留旧 ISO 周 01-05～01-11 的原条目、日期、评分和有效证据；当前周按 01-04～01-10 七个北京时间自然日做差额，不移动旧条目。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:09:48+08:00

## 1. 结论

[旧 W02 原文](./_sources/LEGACY_2040758.txt)按 Git 原始对象 `0c8e60bb2a9f6c326bb7eea7516d5d7b039281d5` 逐字节恢复；旧档自记 Books 5/5、Discovery 未闭，均只指原账。本周复用 [7 份已通过 Daily 的 209 行](./_sources/DAILY_REUSE.md)，不是本周新增分母。当前差额为 11 个候选家族：6 项标准、4 项深入、1 项中心保证争议。重点差额是 RelayGR 把提前计算的 KV 与晚定的消费实例对齐，并按生命周期限制额外工作；T3C 的组合压缩有实证线索，但漏覆盖的经验估计不能当误差证书。Books 1 项整合、1 项已有具体覆盖、8 项仅报告、1 项保证暂缓。周级复核与书稿独立写后回读均通过；§5 隔离的限制不支撑无遗漏断言。未运行训练、部署或性能测试。

## 2. 来源覆盖

已核 01-05～01-11 七份日报原小时窗、对应前一自然日补窗、§3 实际记录和各源状态，见[逐源复用](./_sources/DAILY_REUSE.md)。周源只查实际范围，以[原件、页码与停止点](./_sources/SUPPLEMENT_20261122.md#已核周频入口与停止点)为准；Hunyuan、Physical Intelligence 全程未访问或绕行。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 07→08 的原记录与七份 RSS/Research 近窗切片 | 受阻 | 01-08 的原目录缺段不以相邻页补证 |
| SRC-ANTHROPIC | 七份原日记录；CC++ 英文短文与已验同家族去重 | 已检查 | 仅实际源切片，不重复候选 |
| SRC-GOOGLE-AI | Google Research/DeepMind 索引、Blog 与相邻可读事件 | 受阻 | 01-04～08 的同窗 Publications 日级层部分缺失 |
| SRC-META-AI | 七份 Daily 的 Research 与官方历史 Blog 可读分段 | 受阻 | 日期混排或目录未恢复，不授覆盖全站 |
| SRC-QWEN | 日志、官方嵌入配置及具名一手结果 | 已检查 | 仅给原日日志窗口；不从空响应宣称零 |
| SRC-DEEPSEEK | 官方 Research/News 和事件级日证 | 已检查 | 仅可读公开切片 |
| SRC-MOONSHOT | 平台 Blog、Kimi 具名项目和 tag 日期界 | 已检查 | 发布与普通仓库活动分开 |
| SRC-TENCENT-HUNYUAN | 仅复用本地既有记录；全源 Stop，无访问、重试或委派 | 受阻 | 不从历史可见条目授本轮增量覆盖 |
| SRC-ZAI | Research/release 原日有限条目与证据 | 已检查 | 以原日独立结果为准 |
| SRC-BYTEDANCE-SEED | 原研究目录、论文 API 和限界动态 Blog | 受阻 | 01-08 与 01-10 的原局部层不足 |
| SRC-BAIDU-ERNIE | 每日官方技术 Blog 和少量精确发布 | 已检查 | 保留日记边界 |
| SRC-XIAOMI-MIMO | 官方 paper/Blog 日期切片和有限具名检查 | 已检查 | 仅保可见切片，不从可读推全量 |
| SRC-MINIMAX | 中英文目录/Agent 技术目录及重要发布事件 | 受阻 | 01-10 的原 CN/Agent 局部日级范围缺失 |
| SRC-ARXIV | 七天原题摘和时间边界；01-06 七项具名 v1 日期由公告、登记原件限定 | 受阻 | 三个具名日期与早 ID 修订范围仍隔离；七项恢复不授其他范围覆盖 |
| SRC-OPENREVIEW | 01-08 Daily 已触发 `M9SgtgvF7l` 的更早正文；仅复用原停点 | 受阻 | 平台验证/API 403，未重试、绕行或声称更早正文已证 |
| SRC-MISTRAL | News 可见 Jan21→Dec17 2025 | 已检查 | 仅作者研究日期段 |
| SRC-AI2 | Latest 第 6 页（46–54）Jan21 HiRO-ACE→Dec15 Bolmo；Papers 为精选、年标 | 受阻 | Latest 有界跨窗；只缺 Papers 的当窗相关日期切片 |
| SRC-BLACK-FOREST-LABS | Research Mar2026→Nov2025；Blog Jan15→Dec01 | 已检查 | 当前各自跨窗可见日期切片 |
| SRC-PHYSICAL-INTELLIGENCE | 继承原访问停止；本轮未访问 URL、替代路径或委派 | 受阻 | 无本轮覆盖；须正常公开入口恢复或收到合法原件 |
| SRC-WORLD-LABS | Blog 研究栏 Jan21 World API→Nov12 Marble | 已检查 | 机构其他活动与技术窗分开 |
| SRC-SSI | Updates 可见 2026 夏季→2025→2024 | 已检查 | 不由愿景推机制 |
| SRC-REFLECTION-AI | Blog Oct 2026→Aug 2025；Newsroom 首屏 9/14，最早 May18 | 受阻 | 有 Load more，浏览器会话被停止，未取得余项 |
| SRC-AMI-LABS | 官方 Updates 已确认 Mar10 2026 启动 | 不适用 | 组织公开启动窗后，不推断个人 |
| SRC-THINKING-MACHINES | Connectionism May→Oct 2025、News Mar→Dec 2025 | 已检查 | 有界原发布与活动分栏 |
| SRC-PRIME-INTELLECT | 官方 Blog Feb10→Jan01→Nov26 2025 | 已检查 | 01-01 RLM 属窗外，不复制事件 |
| SRC-SAKANA-AI | 官方日期 Jan12→Jan08→Jan05→Dec23；两项相邻活动有界初筛 | 已检查 | Jan05 同事件英译；Jan08 游戏报告仅作项目范围判断 |
| SRC-RECURSIVE | Updates 06-11 可见文章；出潜公告 05 月 | 已检查 | 仅已公开目录 |
| SRC-MIND-LAB | Updates Jan24→Jan01 MinT→Dec21 | 已检查 | 不重复计 LoRA/普通更新 |
| SRC-SAND-AI | MAGI-1 release 空、MagiAttention 10 项跨至 Nov19 2025 | 已检查 | 只核原 Release，普通提交不评分 |
| SRC-EVERMIND | Jan05 文章链接 exact v1；EverOS Releases 第3页止 Jun06 v1.0.0 | 已检查 | 原始研究与后续正式 release 分开，不作开发库存结论 |
| SRC-METR | Research Jan22→Nov19 2025、Notes Jan22→Oct06 2025、Updates Feb17→Dec09 2025 | 已检查 | 分栏核相邻日期，未打开窗外正文 |
| SRC-PYTORCH | releases 第1页 10 项，Jan22 v2.10.0 在窗外 | 已检查 | release 入口，不代表所有 PR |
| SRC-MEGATRON-LM | 第2/3页接合；Jan08 Core v0.15.1/.2，精确发布页核身份 | 受阻 | 两个 tag 缺说明实质变化的可读更新记录，比较页未取回；不以版本号入选 |
| SRC-DEEPSPEED | release 第1/2页；Jan08 v0.18.4 的 #7724 | 已检查 | 已完成最主要具名训练正确性纠正；未把所有长列表变待办 |
| SRC-VERL | releases 10 项跨窗；Jan05 v0.7.0 与维护者发布文的 Model Engine | 已检查 | 只采用 nested TensorDict dispatch；不推断所有改动或吞吐 |
| SRC-VLLM | 第3/4页；Jan20 v0.14.0→Dec19 v0.13.0 | 已检查 | 只授有界正式发布名单 |
| SRC-SGLANG | 第2/3页；Jan09 gateway-v0.3.1 与窗外 Jan01 engine；核 #15933/#16093 | 已检查 | 仅 gateway radix 路由状态，微基准不作端到端或安全保证 |
| SRC-TRITON-LANGUAGE | 第1页8项；Jan22 v3.6.0 | 已检查 | 不混 SGLang 或推理服务器 |
| SRC-FLASHINFER | Jan08 v0.6.0 精确 GitHub release、PyPI 同版制品、#2140 与 #2132 具名变更 | 已检查 | 有界正式版本事件；相邻夜构不作已覆盖断言，制品不重复计 |
| SRC-NCCL | 第2页8项跨目标窗；Dec24 v2.29.2-1 在窗外 | 已检查 | 只核已发布版本 |
| SRC-HF-TRANSFORMERS | 第5/6页；Jan08 同系列 rc1/rc2；两个原发布核心已读 | 受阻 | RC 默认值可记录；#42894 的具体实现和回归证据未取得，429 后停止 |
| SRC-KSERVE | 第1/2页各10，公开 release 日期跨窗无窗内项 | 已检查 | 不将 assets 上传当发版 |
| SRC-RAY | 第1/2页各10；相邻 Dec20 ray-2.53.0 | 已检查 | 不按主支提交补版本 |
| SRC-MCP | Specification 第1页9项至 2024，跨窗无已发布协议 | 已检查 | 不扫 SDK / 普通草案 |

## 3. 候选与判断

原五项日期和旧分数以原档为准，本轮不重新评分。下列是 W02 可确认的差额审阅；发布行指正式版本发布事件，不把更早的开发合并日期改为本周。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Does Memory Need Graphs?](https://arxiv.org/html/2601.01280v1) | 2026-01-06 | 分开 key/value 粒度、索引和检索流程；图召回与答分反转否定从索引类型直接归因。3 + 1 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md#先分解-memory-组件再判断-graph-是否值得) |
| [DiT-HC](https://arxiv.org/html/2601.01500v1) | 2026-01-06 | 单 die 共享地址空间跨 CPU cluster 按算子切分；跨 die 仍全局同步，OPM/DDR 迁移另计。2 + 2 + 2 = 6 | 标准完成 | 仅报告：LX2 的局部内存与并行组合，不改通用分布式论证 |
| [EverMemOS 作者技术公布](https://evermind.ai/blogs/everos-sota-results-across-four-memory-benchmarks-and-what-it-means-for-llm-agents) | 2026-01-05 | 把 episode／原子事实、在线场景合并与两级检索分开；画像和带时效推断不冒充原始证据。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限文本实验作为既有 memory 分层的例证 |
| [DeepSpeed v0.18.4：梯度缩放开关](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.4) | 2026-01-08 | 当上层选择自己管理归一，backward 路径不得无条件再按累积步数缩放。2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确 engine 纠错，不以默认 flag 取代全局目标分母 |
| [verl v0.7.0：变长样本传送](https://github.com/verl-project/verl/releases/tag/v0.7.0) | 2026-01-05 | Model Engine 由 padded DataProto 改用 nested TensorDict dispatch，批内长度不再强制绑定传送时的矩形张量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：版本化的数据边界，不改变 loss 或各 backend 的执行约束 |
| [SGLang gateway-v0.3.1：部分前缀匹配](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.1) | 2026-01-09 | 共享边内的部分匹配不能借用不对应的节点作路由选择；release 包含具名纠正。1 + 2 + 2 = 5 | 深入完成 | 仅报告：gateway 路由元数据的局部纠错，不改变引擎 KV 的重用合同 |
| [FlashInfer v0.6.0：自动调优配置生命周期](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0) | 2026-01-08 | 按调用创建的配置闭包不应被较长寿命的 AutoTuner 缓存反复保留；该版使用稳定的共享配置。2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体 LRU 生命周期纠正，不是 tactic 选择或通用内存保证 |
| [How Does Prefix Matter in Reasoning Model Tuning?](https://arxiv.org/html/2601.01624v1) | 2026-01-06 | 固定改写样本后改变前缀条件，受测任务响应方向不同；统一清除或保留前缀不能代替逐任务回归。2 + 1 + 2 = 5 | 标准完成 | 仅报告：前缀位置的叙述与公式需分开；不采用梯度因果或安全配方 |
| [RelayGR](https://arxiv.org/html/2601.01712v1) | 2026-01-06 | 排序输入的稳定前缀先算、晚定的消费者靠亲和同位；缓存需存活至消费且提前计算不能挤占预算。2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#workflow-critical-path-与-prefix-residency-必须联合决策) |
| [T3C](https://arxiv.org/html/2601.01299v1) | 2026-01-06 | 单次训练的弹性因子与量化允许在 rank × bit 中选配并映射硬件菜单；实际限制是近似误差检查能否当硬约束。2 + 1 + 2 = 5 | 争议 | 暂缓：经验谱估计不构成所称上界证书，不进 Books |
| [KV-Embedding](https://arxiv.org/html/2601.01046v1) | 2026-01-06 | 完整文本已知时，把末 token 的 K/V 作为所选层的额外可见状态，让较早位置在该层读全局摘要。2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线表征机制，不可当严格因果生成、推理吞吐或通用层选择结论 |

## 4. 证据与知识整合

先复用已验收日报和原有效处置。两项具名日期复用[原 arXiv 规则及同 DOI 的注册上界](../_sources/W01_LEGACY_DELTA_20261122.md)，另五项按[同一规则定点恢复](./_sources/SUPPLEMENT_20261122.md#已具名的-arxiv-日期恢复)，整体落到 01-06；未将注册或提交字段当公开时刻。五项新恢复日期中四项进入本周候选，一项在防御评价范围内排除采用。均不回写 01-07 Daily 或移入旧 W01 集合。

### [Does Memory Need Graphs?](https://arxiv.org/html/2601.01280v1)

精确 v1 §3 拆 extraction／key-value 表示、索引、维护、检索与回答；§4.5 的比较中最佳重排设置的一跳扩展收益很小，较弱重排会出现负侧。§4.6 表 7–8 在 LongMemEval-S/M 的受测模型中图索引召回较强，值为 session 时答分可升，值为 key 则反退；HaluMem-medium 不直接测召回，其短值答分亦非图一律更高。作者分别调优两套强配置，key 的抽取与粒度不同，固定取 20 个 key 不等信息或 token 预算相同；不能归因于图这个因素。§4.7 的同抽取模型和嵌入、16 workers 下，分类比较还要计实体抽取/图聚合、构建和检索成本。只支持切层做控制，不能推断任意图或扁平方案的默认优越；[Ch77](../../../../books/part-07-agent/77-memory.md#先分解-memory-组件再判断-graph-是否值得) 已承载该具体论点及原引用，不改书。

### [DiT-HC](https://arxiv.org/html/2601.01500v1)

精确 v1 §4.1–4.2、图 3–5：LX2 一 die 一进程，在共享地址空间内为该算子选择 cluster 切分，避免多 rank 持有并发送每份中间结果；不能消除内存访问、屏障或跨 die 的 MPI 梯度归约。AutoMem 用初始化依赖追踪、pinned DDR 与 OPM 在计算前后预取/回收，费用包括内存数据流、缓冲和专用通信核。§5.3 的同类 DP/DP+TP 对照中小模型纯 DP 可以更快。§5.4 节点优化对照已含 CFTP，不能把叠加 GEMM 与 MPI 后的改善全归 CFTP。§5.7 的 256 节点数据固定每节点 112 batch，强扩展固定全局 batch 时效率下降；§5.6 特定 H100 对照的 CPU 每步反而更慢。保留为硬件与运行时共同设计的局部例证，不外推 GPU 替代、达到相同质量的训练总成本或普遍扩展效率。

### [EverMemOS 作者技术公布](https://evermind.ai/blogs/everos-sota-results-across-four-memory-benchmarks-and-what-it-means-for-llm-agents)

01-05 指作者技术文公开三段机制的日期，不是 arXiv 公告日期。博客、论文、后来同项目 release 不重复计日。[精确论文 v1](https://arxiv.org/html/2601.02163v1) §3 把回合归并为含 episode、原子事实、生成的有效期推断的 MemCell；新单元按嵌入和阈值归入场景或新建场景，再由场景摘要形成画像。检索先混合匹配 facts，再取场景及重排 episode；聊天分支另外过滤有效期、注入画像。§4 的 LoCoMo／LongMemEval 对照固定基座与 prompt，移除 scenes 或 cells 也改表示与检索，不能把整套分差只归聚类。画像与预测有效期例证是定性，未验证任意超长期、图像或生产保障；抽取、聚合、潜在归错、重排及维护都付费。[Ch77](../../../../books/part-07-agent/77-memory.md) 已有源事实/派生表示、长期整合和回读分责；仅记这套实例和受限对照。

### [DeepSpeed v0.18.4：梯度缩放开关](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.4)

官方发布元数据 `2026-01-07T22:58:26Z` 转北京时间 01-08。深入仅核纠正：[#7724 的原说明及回归讨论](https://github.com/deepspeedai/DeepSpeed/pull/7724)把 `_backward_prologue_per_tensor` 的按 gradient-accumulation steps 缩放显式受 `scale_wrt_gas` 控制，并补禁用缩放的测试。已有外部调用者负责归一、在该处请求不缩放时，忽略参数会改变梯度；修复不是更改默认目标、样本权重或跨 rank 分母，也不证明所有后端训练结果相同。核发布及具名测试改动，未运行 GPU 或完整训练。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 已有“累积不恢复丢失的全局分母”及 optimizer owner 边界，本次不重写。

### [verl v0.7.0：变长样本传送](https://github.com/verl-project/verl/releases/tag/v0.7.0)

精确发布 `f9c855f` 的 Model Engine 对比旧 padded DataProto，改为在 worker dispatch 传送含 nested tensor 的 TensorDict；[维护者发布文的 Model Engine](https://verl.readthedocs.io/en/latest/blog/v0.7.html)给出 TrainingWorker 的 TensorDict 输入。旧矩形表示便于统一批处理，但样本短于批内上界时会把 padding 一并传送；变长表示可在这条传送边界不携带该 padding，不等于接收端不再需要长度、mask、样本顺序或 backend-specific batching。未找到隔离改动后、同模型和 rollout 长度分布的端到端对照；不将省传送当作所有 backend 的零拷贝、峰值内存下降或训练加速。SPMD 改 server 默认与权重同步优化是同版不同边界，未作同一收益的证据。它是后训练 worker 接口实例；不靠该变更重写 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的梯度权重、同步或全局目标。

### [SGLang gateway-v0.3.1：部分前缀匹配](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.1)

[#15933 作者变更说明](https://github.com/sgl-project/sglang/pull/15933)把部分匹配时可能使用不对应节点作为路由选择的纠正，与切片遍历减少分配、返回字符计数分开。节点身份纠正属于 gateway 的缓存感知路由，不是 engine 端物理 KV 归属、访问控制或跨租户隔离证明。[#16093](https://github.com/sgl-project/sglang/pull/16093)另说明只更新匹配节点的时间戳：这一版本的 LRU 看叶节点，更新祖先不改变该淘汰判断；不将其外推至祖先时间戳有读者的策略。作者 microbench 不足以支撑服务吞吐、尾延迟或生产正确性。只保留该版本具体失配的纠正，不改变 [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 对路由目录为提示、实际复用需由目标验证的分工。

### [FlashInfer v0.6.0：自动调优配置生命周期](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0)

发布 `4230a48` 纳入 [#2140](https://github.com/flashinfer-ai/flashinfer/pull/2140) 说明的 AutoTuner LRU 与动态 lambda 配置相互作用：把该路径的临时配置改为稳定的共享 TuningConfig，消除所述因配置对象不断创建与被缓存保留的路径。这个修正不约束所有其他缓存的容量，也不是调优 winner 的身份或适用条件变更。另 [#2132](https://github.com/flashinfer-ai/flashinfer/pull/2132) 在同一版为采样传入 seed/offset 支持 CUDA Graph；仅记录调用者显式携带随机状态的接口，不保证任意多算子 replay 可复现。GitHub 与 PyPI 同版制品不另计。未实测 GPU、capture/replay、进程持续内存或性能；只记版本事实与局部修正，[Ch49 的调优资产判断](../../../../books/part-05-inference-system/49-tensorrt-llm.md#调优结果也是带执行条件的可复用资产)继续拥有可比测量、执行身份与缓存有效性的长期论证。

### [How Does Prefix Matter in Reasoning Model Tuning?](https://arxiv.org/html/2601.01624v1)

v1 §4.1–4.3 在三个 R1-Distill 模型上用同一任务分布和改写目标进行 LoRA 对照，改变加入前缀的样本比例。值得保留一个位置歧义：§4.2 的式子把前缀拼在任务输入、目标响应不变，而开头措辞会让读者以为在保留 assistant 目标的开场句。未核最小实现或 label mask 前，只能说改变了论文定义的前缀条件，不能写成保留某类监督 token 的因果对照。表 3–6 中部分数学得分向好，代码结果不稳定、事实任务出现退步；评估受三个基座、单一数据改写器和自动 judge 限定。表 7 实际汇报选定 token 的平均交叉熵，不是该 token 对 LoRA 参数更新的因果归因，也没测后续 RL 可否省略验证。只报告「去除或保留前缀都应做逐任务回归」的受限证据；[Ch29](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) 不因本研究新增安全策略或通用语料配方。

### [RelayGR](https://arxiv.org/html/2601.01712v1)

精确 v1 §2.3、§3.1–3.4：稳定的用户历史在 retrieval 已可取得，且不依赖过滤后的候选，因此提前计算这段 KV，把其余特征与候选留到排序。消费者在中间过滤后才定，提前算不等于缓存可读：按预期生命周期限制同时驻留的 KV 与额外计算率，再将两次工作亲和到同一实例；请求错序、逐出或实例变化时，按实际可用状态进行本机恢复或原路径重算，不把跨机取回放进排序关键路径。本机 DRAM 是另一个短期复用层，仍要计 reload、串行等待和 H2D；只用用户键定位也不等于能确认更新后的历史、模型版本及状态有效期。

§4.1–4.4 的真实查询来自作者镜像环境，主要实例为 Ascend 910C，pipeline 的 P99 约束是 135 ms；用内联完整排序、仅 HBM 及附加本机 DRAM 对比，检查时延分解、并发与实际 DRAM 命中变化。零 DRAM 命中仍多了提前工作，越高并发越易竞争；极高命中情形不能替代实际请求分布或成本对照。命题仅是「晚绑定的消费约束下，提前工作、缓存存活和放置要联合准入」，不是所有请求都会更快、任意迁移安全或生产 SLO 保证。[Ch56 工作流的前缀驻留](../../../../books/part-05-inference-system/56-inference-scheduling.md#workflow-critical-path-与-prefix-residency-必须联合决策) 已新增这一段，位于 Chimera 的模型持续放置与静态 DAG 前缀预填之间：前者决定沿用哪个模型分配，后者决定如何消费依赖已就绪的输入，都不直接解释提前产生的状态怎样等到晚定的消费者。标准分不变，仅为这一交接差异加深检查。

### [T3C](https://arxiv.org/html/2601.01299v1)

精确 v1 §3 与 §4.1–4.2 联合选择可复用低秩参数与量化位宽，再把选择吸附到硬件支持的 rank/bit 菜单；改变弹性压缩的可选空间，不表示每个组合都等成本或已获得可部署的预算最优性。式 (7)–(8) 与 App. C 的分解在各混合路径的因子确为安全上界时才能组成上界；少数步 power iteration 对代理量的估计、或残差的一步估计，本身不能认证谱范数上界。App. F.3 所报经验阈值诊断仍漏覆盖，不能拿它与式 (7) 的条件数学保证互换。保留联合候选的有限证据，与「可认证误差预算」分开；后者有中心争议，既不进 Books，也不把所有压缩实测判为无效。

### [KV-Embedding](https://arxiv.org/html/2601.01046v1)

精确 v1 §3.2：完整文本在离线编码时已给定，所选块可先算本层输入的 K/V，再把末 token 每头的 K/V 接成该层额外可读前缀；在第一个选中块，末位置的输入来自前面因果层，不必再做第二次全模型前向。它仍改变了早位置的可见集合，不能移植到依赖「未来 token 尚未知」的严格逐 token 生成。§4–5 使用 intrinsic dimension 的低值作为选层启发，Llama 可放到多个低点；MTEB／LoCo 的静态全文表征评价约束的是质量，不证执行吞吐、缓存收益或唯一选层。只报告这条受限替代，[Ch12](../../../../books/part-02-model/12-embedding.md) 的表示任务与运行模式无需据此改写。

## 5. 缺口与下一步

无尚可执行的本窗待办。查阅范围、发布处置和恢复条件见[续核证据](./_sources/SUPPLEMENT_20261122.md#续核处置与恢复条件)。

本窗终态保留项不支持准入、Books 或无遗漏断言：

- Hunyuan 全源 Stop：用户明确解除后才按授权范围定点；Physical Intelligence 继承原访问停止，须正常公开访问恢复或收到可核一手原件。在此之前均不访问、绕行或委派。
- Reflection Newsroom 余 5 项：首屏未跨窗，浏览器会话被停止；接受可靠的当窗官方日期切片或具名原始发布，当前不再试访问。Ai2 Papers 年标不能证明日期，接受官方当窗日期目录或具名论文原件；Latest 日期已单独核清。
- Megatron Core `v0.15.1/.2`：原 Release 仅能证实身份和日期，缺相对前版、受影响路径的官方 changelog 或精确版本差异，暂不纳入。Transformers `#42894` 的 429 和 OpenReview `M9SgtgvF7l` 的验证/API 403 保留原停止；只有正常限制解除或收到用户提供的可核原件时重开具名材料，不另路径。
- T3C `2601.01299v1`：等待对实际混合路径有效的、可验证的上界计算或修正后的保证/明确反证；当前不能把近似谱估计用于认证，不给正面 Books 结论。另 `2601.06100/06103` 的 01-06～01-13 跨窗；`2601.04301` 虽全区间在周内，仍未能分清 01-08 与 01-09，仅按[具名日期证据](./_sources/SUPPLEMENT_20261122.md#已具名的-arxiv-日期恢复)重开。
- 每日源的 OpenAI、Google、Meta、Seed、MiniMax 和 arXiv 缺段仍按[各日确切停点](./_sources/DAILY_REUSE.md)隔离。接受同入口的当窗目录、同身份官方可定日期材料或必要版本原件，按原缺段局部恢复。MoEBlaze 01-09～01-12、Crystal-KV 01-06～01-27 的 arXiv 边界皆跨窗；只接受原 ID 的同正文公告切片或可定自然日的作者源。AIConfigurator 原账 01-09 原样保留，官方时限＋登记界表明其 arXiv v1 公告在 01-13 BJT，故不计本轮新增，也不冒认工具从此日首次公开。[逐项原字段](./_sources/SUPPLEMENT_20261122.md)。

## 6. 复核

复核者：`/root`（独立于报告研究作者）。

结论：通过

按 14 个每日、29 个每周及 1 个具名触发源复核实际目录边界，区分相邻日报证据、原始发布、登记上界和平台停止；用旧档五条边界及新增五个 DOI 检验日期恢复，三项未能定一日的线索没有进入候选表。逐项检查 11 个候选的精确版本、最小原证、审阅深度及 Books 处置；额外深入集中于具名正确性纠正、RelayGR 的章内差额和 T3C 的主张反证。分层补验 Sakana 英译去重和游戏范围排除、`01584` 的防御证据范围、rc1/rc2 的已披露版本事实与兼容性限制；复用已验日报的未变化判断，不重新审所有负例和旧附件。格式、引用、原档哈希和改动范围另行校验。

RelayGR 的 [Ch56 实际正文及 Review notes](../../../../books/part-05-inference-system/56-inference-scheduling.md#review-notes) 由 `/root` 写入；非写入者 `/root/w02_resume` 回读两处变更与正文两侧的 Chimera、静态 DAG 段，按 exact v1 §2.3、§3.1–3.4、§4 核实生命周期、局部试验及原路径回退，写后复核通过。
