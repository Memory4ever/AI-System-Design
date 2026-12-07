# 2026-11-30（北京时间）arXiv 系统与多模态入口记录

检查日：2026-12-01（北京时间）。[arXiv 节假日公告原件](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)明确把感恩节受影响的批次安排到 11-29 20:00 EST（北京时间 11-30 09:00）；[公告与发号规则](https://info.arxiv.org/help/availability.html#announcement-schedule)区分公开、邮件日与提交日。下列 `/new` 页面实际标题均是 Monday, 30 November 2026；统计只用于复查停止点，不表示整类论文都经过题摘筛选。日期交叉校验例：[2611.37869 v1](https://arxiv.org/abs/2611.37869v1)提交 11-27 18:24:53 UTC，同一 [arXiv DOI](https://api.datacite.org/dois/10.48550/arxiv.2611.37869) 的 findable 登记是 11-30 08:57:33 UTC，与公开规则组合的可能区间均落在北京时间 11-30；登记时间不等于公开时间。

| 分类入口（`show=1000`） | 官方分组截至 New / Cross / Replacement | 本次主题切片 |
| --- | --- | --- |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=1000) | 28 / 13 / 9 | 大模型的 rollout/trainer、并行、推理调度、KV、性能模型与训练数据流 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=1000) | 14 / 6 / 6 | accelerator、NPU/GPU kernel、低位宽、CXL、端侧推理 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=1000) | 7 / 4 / 9 | 编译调度、内核与生成约束，不泛扫通用类型或形式化 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=1000) | 2 / 3 / 0 | Agent sandbox、执行资源与状态生命周期 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=1000) | 2 / 3 / 3 | 推理性能建模、缓存与实测边界 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=1000) | 7 / 10 / 11 | LLM Agent 的协调、证据可信性与实际动作观测 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=1000) | 342 / 68 / 194 | 基础多模态、流式视频、生成执行、视觉状态、世界模型 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=1000) | 143 / 34 / 69 | VLA、world/action model、动作生成和控制时钟 |

检索方式：从当批次标题用上述同义主题定位，窄目录用相邻标题补检；宽目录围绕 VLA/world model、video generation/MLLM、memory/cache、compression/quantization/low-bit、control/inference 等词及邻接标题回查。完整题摘只读可能落入主线的条目。跨分类重合按 arXiv ID 只计一次；New/Cross 确认批次身份，Replacement 只看可辨认的实质增量或纠错信号，不按版本号准入。下述数字都是作者测量或估计，未独立运行代码、模型、GPU/NPU 或机器人。

## 精确原件证据

### [2611.37869v1 — Unimatch](https://arxiv.org/html/2611.37869v1)

3+2+2=7，深入；拟整合 `TRAIN-RLHF`。§4–5 分离两种改写：TP 给每台 GPU 完整输出 tile 后 gather，消去跨 rank 加法；CP/split-KV 在绝对 key 位置固定 128-key 网格，以 query 所在 block 最大可见分数作局部 anchor，在块内浮点、跨块 64-bit 定点归并；EP 在 expert GEMM 后，以 dispatch 前共同可知的 bound 做整数规约及稀疏 carry。剩余逐元素、归一化与 batch-invariant kernel 仍需一致。§7/T1/F7–10：8×8 H20，Qwen3-30B-A3B 与有 GDN 的 Qwen3.6-35B-A3B；固定 response replay 比较运行时，step time 约为 native 的 0.98–1.04×。只在前者/64 卡上用 DAPO-Math-17k、512 prompts×16 responses、最多 20,480 tokens、每完整 arm 一次跑 300 steps：native 和 native+TIS collapse，Unimatch 继续改善。EP bound 过松在少量 token-layer pair 损失精度，EP=8 有 0.03% rows 超过 native 最大误差；bitwise 相等不是 FP64 精确或普适训练成功。现有 Ch31 已拆出 TIM，但把“对齐牺牲执行自由和吞吐”写成一般倾向；可用这个受限反例补上“消掉非结合规约与锁相同执行配置是两条路线”。

### [2611.36233v1 — Barter](https://arxiv.org/html/2611.36233v1)

2+2+2=6，标准。§III–V/F6–7/TII：不只给 retained KV 前缀打分，而是对每个 admission 联合估算推进 workflow 的价值与完整 suffix-reclamation 代价；别的请求或继续当前批都有可能获选。单 RTX 3090、BF16 Llama-3.1-8B-Instruct，匹配 vLLM 0.16 与 Continuum 的容量/限额，固定被缩短的 SWE 轨迹 token 和工具反馈；四种等待分布 × 五档匹配 Poisson arrival（.02–.125 workflows/s），等工具反馈再启动下个请求。中、长或变动等待全 15 个条件 P90 JCT 降 3.8–19.5%；短等待四个到达率 mean JCT 反增 5.1–23.8%，前三档的 P90 也较差。中等待 .10 条件每次 schedule CPU 3.055 ms vs Continuum .483 ms，mean JCT +12.8%/P90 −6.1%。不是开放联合工具 DAG、实际生成质量、全负载吞吐或延迟改善；Ch56 的持久增量是把准入和 reclaim 放同一代价模型，并检查短等待下均值与尾延迟相反。

### [2611.36722v1 — Headway](https://arxiv.org/html/2611.36722v1)

2+2+2=6，标准。§3–6/F2–5：stage、microbatch、memory、P/D handoff 的空洞共享控制变量；离线分层，在线联调 prefill chunk 与 draft length，P/D 再用 admission 和 prefill microbatch 控制交接。单机 8× RTX PRO 6000 Blackwell Server Edition 96GB/PCIe 5，BF16 Qwen3.8-27B（每实例 PP=2）与 Qwen3.5-122B-A10B（PP=4），原生 MTP，重放 OpenSWE 顺序多轮、保留可复用前缀。相对 vLLM 共置输出吞吐 +19.4/+32.6%，增强 vLLM+离线分层后仍 +15.9/+21.3%；不同瓶颈下增量不同（P/D 叠加 prefill microbatch 对 27B +8.0%、122B +0.7%）。27B 最低基线均值 TTFT 8.23s 对 Headway 8.56s；122B 最低 3.34s 对 3.57s；不写作最小 TTFT 或普适硬 SLO。与 Ch55 和 Ch56 相邻，拟主 owner Ch56（调度耦合），不是 TRAIN-PIPELINE-PARALLEL 的训练调度。

### [2611.37166v1 — Pacemaker](https://arxiv.org/html/2611.37166v1)

2+2+2=6，标准；如果 Ch33 尚无完整组进度反馈/segmented overlap 才作窄整合。§2–5/F9–12/T2：GRPO 慢轨迹卡整组、整组交付延迟卡 trainer，改用可交付的 complete Groups/s；释放槽位但按物理 KV 水位放行，优先让接近完成的组消除 barrier，并共保 KV/KDA/Mamba 状态；预测剩余 rollout 能否被已到齐组的训练阶段覆盖，才切资源。64×H200，124B Ling-3.0-Flash hybrid MoE，作者报告对 QwenGyre/AReaL/veRL 的 E2E 吞吐 1.30–1.84×。F12/T2 另是受控 200-step、128K SWE-Agent、B=64/K=8、同 GRPO 与同 1.0 步 staleness 上限对 veRL 的对照，35.4 vs 46.4 小时；不是跨模型普遍收敛结论，也不由最高短窗数替代长期比较。

### [2611.35212v1 — Ambar](https://arxiv.org/html/2611.35212v1)

2+2+2=6，标准；拟 owner `AGENT-PLATFORM`，不是 LLM KV。§3–5/F20–23/29：工具只短时用 CPU，等模型/用户却持有主机页；驱逐/压缩和恢复都得放进可预测 idle window，热页提前恢复，冷页由缺页取回；容量、CPU 负担和尾恢复一起算。96 核 AMD Turin、128GB local DRAM、128GB CXL、2.7TB NVMe；LLM 路径是从 Qwen3-235B-A22B-Instruct 记录的回复和时延重放，sandbox 实际执行 mini-SWE-agent 和 DABStep 的工具，实验 2 小时/965 次到达、每 agent 默认 800MB 预留。相对全生命周期预留基线，峰值比较约 5.9× agent/server、5.0× useful CPU utilization、P99 额外至 6.3%；DABStep 高频短工具使 CPU 利用本身依旧低。IAA 在 AMD+CXL 同机是模拟（另机实测 ratio/latency，在 AMD 上复现读写和排队成本）；不是对真实混合硬件、任意负载、数据隔离安全或线上 SLA 的证明。

### [2611.35314v1 — ZenAttention](https://arxiv.org/html/2611.35314v1)

2+2+2=6，标准。§3–5/7、T1–5、Appendix D–F：用 teacher-forced cache 和自由滚动拆每次失真及跨 chunk 累积；NVFP4 cache 一次量化保存、attention 直接读取，在 score 上校正系统偏差，最近帧保一个 8-bit tier。RTX 5090 作者测八个 1.3B–5B streaming video/world models、自注意力较 BF16 2.6–3.5×、去噪至多 1.89×，缓存记录占 BF16 33–35%；只在其中五个模型 8-bit 对照的 latent-detail 差异 bootstrap 区间含零。Self-Forcing 11s 用 946 prompts，LongLive 60s 质量人数较少，且质量切片和速度不是任意生成设置。compiled kernel 仅 Blackwell CC12.0/head dim 128；缓存短、attention 占比小则端到端收益有限。Ch24/Ch45 的稳态知识不是 NVFP4 统一替代 BF16，而是误差可能回写未来条件，按状态的后续用途选精度。

### [2611.36267v1 — SmolVLA 跨层时延](https://arxiv.org/html/2611.36267v1)

2+2+2=6，标准；拟 `MULTIMODAL-EMBODIED-VLA`。§3–5/T3–4/F3–5：分别量 component、policy-only、remote request、完整模拟 episode。PC-local (N,E,H)=(2,20,20) 相对 released setting 90.8→28.5 秒，成功点估计 72→78%，Wilson 区间重叠；PC 优化不能代签 Jetson。单 Jetson Orin Nano 托管策略+PC 模拟、十个 LIBERO Spatial 任务五次（每设置 50 episode）；weight-only PTQ 最多节省 35.3% 参数存储与 25.0% peak allocation，但 HIL policy 平均时延无一快于 FP16（TensorRT connector 部署 854.2ms 仍慢于 FP16 825.1ms）。policy 占平均请求耗时的 96.1–96.8%，但所有请求耗时合计只占 18.7–22.7% episode；剩余未被细分。假设 E=20、20Hz 的 1s 重放门槛 FP16 395/395、混合 4/8-bit 0/423；没有异步执行、实体机器人、实测控制频率、持续功耗或安全证据。

### [2611.35587v1 — 固定图 NPU tree speculative decoding](https://arxiv.org/html/2611.35587v1)

3+2+2=7，深入；`INFER-SPECULATIVE-DECODING` 只保留正式对照作报告证据。§3–7/T2/F4：ATOM+、SDK 0.10.2 的静态 query 图固定 32 行、物理 KV 由 runtime 所有；把 tree rows 与修复行同装，rotary 表和祖先 mask 表达树，exact-watermark 对上轮已接收但物理次序不规范的 token 在下一调用内重打分。先去 chunk 边界回放把线性基线 59.3→92.3 tokens/s。冻结 FP16 DFlash/artifacts，Greedy、串行、最多 2048 tokens，预注册 120 未用 GSM8K、每 arm 3 个进程重复。对更快 Direct-Start 16-row linear，Qwen3-4B/8B 吞吐 +12.2/13.2%，占用卡 gross J/token −10.0/11.1%。树相对基线输出文本变 55/120 与 9/120；4B 唯一丢题在共同前缀后，只用 32-row 线性图也可复现，不能把漂移归咎 mask 或 KV，更不能把算法等价直接写成 bitwise 保证。需要研究 wrapper 绕过 SDK 的高层 shape check，不是开箱路径，非开源复现或通用加速结果。

### [2611.37419v1 — Visual KV pruning 的行为漂移](https://arxiv.org/html/2611.37419v1)

2+2+2=6，标准，**仅报告**。§3–4/T1–3：LLaVA-NeXT-Video-7B，8 帧/1152 个 visual tokens，prefill 后对比 uniform random、FastV-like 与 STD-like score，各保留 1/2 至 1/16，greedy。NExT-QA 1000 个样本的 accuracy 相对 full cache 均在 2.5pp 内，仍有 121–269 个答案发生 correct↔wrong 等变化；两方向净抵消。对单独生成的描述使用 full-cache trace teacher forcing，共同 token 前缀区分实现导致的 top-1 分歧与后续输入已不同；不把 VDR 当自由滚动漂移或人类误差。998 个 MSR-VTT captions 降到 1/16 时 TF–IDF 视频反检索 R@1 33.0%→15.4%，截短 dense caption 至同长度仍约 30%；原生 STD 有 dense verifier，此实验只借了 selector，未证原生 STD 有损。Ch45 已要求同输入/前缀的配对与独立质量验收；新增是特定视觉任务反例，不泛推模型大小、生成温度、硬件时延或所有压缩。

### [2611.36304v1 — Memory-Aware Scheduling of Large Task Graphs](https://arxiv.org/html/2611.36304v1)

2+2+2=6，标准，**仅报告**。§3.1–3.2/§4.2/T13–19：算子按已知 DAG 做 greedy list scheduling；输出从 producer 启动起占位，直到最后 consumer 完成；以 launch order + synchronization events 强制运行时满足计划的次序，即使实际 task cost 有波动。若返回 schedule 则在给定共享内存/生命周期模型内不超预算，但不是可行解一定能被找到、增大预算必定更好或真实 allocator 无碎片。C++ MindSpore 2.6.0 后端在 8×Ascend 910B1（64GB/卡）上用 Llama3.1-8B/TeleChat2-7B，在不同 DP/MP / 编译优化开关实测中最高 1.10× step（峰值内存 +3.62%），另一 TeleChat 配置内存 −18.05% 且约 ≥1.04×；40-step median。大图 Python 和 341 个科学 DAG 测量的是排程/预测，不是执行训练吞吐。能迁移的是 liveness 加执行顺序的约束，设备支持、异步 runtime 及 allocator 才决定部署边界；此处不新设编译 owner。

### [2611.35270v1 — Multi-LoRA 验证口径](https://arxiv.org/html/2611.35270v1)

2+2+2=6，标准，**仅报告**。§3–5/F1/T2：62 个系统按共同 25 字段编码，52 个复查，24 个查到自己的 artifact 记录；27 篇使用名为“vLLM”的 baseline 分成 native multi-LoRA（17）、merge-into-base（6）、bare backbone（3）、独立训练与推理管道（3）和 model swapping（1），合计 30 是因为三篇各用了两种。所谓对 vLLM 最高 57.9× 不能跨这些比较重新排名。47 个提供主实验 adapter 数的系统中位数是 20；没有找到含语言模型 adapter ID 的可用公开 request trace，下载量不是生产流量。Ch66 的可比性判断不需要重写；新增为 multi-adapter 的基线分类和采样局限。作者编码/选择含预印本，未重跑性能，硬件与评价配置按各单项原论文，统计不是全球穷尽或性能统一计算。

## 窄版 Books 处置建议

- Unimatch 支持修改 Ch31 的一般性判断，其他证据首先进入日报，不因主题相似批量改书。
- Barter 对照聚焦请求准入/状态处置的均值与尾部相反。Ch56 已在“调度对象从 request 变成 token state”下说明 retain/restore/recompute 联合消费 latency budget，并在会话拥塞处说明工具间隙、KV 工作集与排队相互驱动；本次报告提供受限量化边界。
- Headway 是特定单机 PCIe 配置中的组合实证；Ch55/56 已分开解释 handoff、admission、微批与排队阶段，不将固定旋钮或吞吐比写成长久规则。
- Pacemaker 涉及完整组、优先闭组、分段训练与资源变化。Ch33 已在“同步更新并不要求把所有梯度计算都推迟…”连续三段拥有 materialized complete group、FIFO、跨 rollout/training overlap 和 frontier-group admission。此次增量是单个 hybrid MoE 的水位与覆盖预测实现，不改原处。
- Ambar 的活页迁移/压缩是种 host memory manager 实现；Ch84 已有“冻结进程能保住现场…”说明 logical lifetime、residency 和执行资格分离。本次没有新真实生产、隔离或 snapshot 接口保证，因此仅报告。
- ZenAttention 的反馈累积对照与最近帧精度 tier 是有价值的具体核设计，但仅报告当前 Blackwell 固定头尺寸与作者控制的流式模型；不改通用 dtype 建议。
- SmolVLA 只作为系统测量案例：Ch26 已以 perception/trajectory/low-level controller/feedback 分时钟，并将 chunk 的摊销与新观测/真实闭环 deadline 分开。不拿同协议反例再造一套控制概念。

## 本窗 replacement 有界核查

- [2604.11947v2 — ResBM](https://arxiv.org/html/2604.11947v2)：**重要修订，不重复评分**。此前[同家族 v1 审阅](../../../04/15/README.md)用 2→1→2 连乘只得 diag(1,0)、不等端点 I₂ 隔离旧式子的普遍 identity。v2 §3.3 显式定义 rank-k rectangular identity：k 是**整条路径的最小宽度**，H→h→H 在工作空间只有 rank-h projector，identity 只在 communicated h 维子空间完整。上述反例成为 v2 的一致例；不授其余方向梯度、学习信号全保或任意收敛。§4/F1–4/App C–F 更新跨 optimizer/2B→3.5B/context 2048/PP 阶段、parameter-matched SM-M 与实际基础设施形状对照（v1 已有 Muon 与带宽扫描，非本次首次新增）。H100、GPipe/NCCL，受控 low-bandwidth 链路（80Mbps、额外 26ms）；2B AdamW、128× bottleneck 的 App D.1 8MiB→64KiB/方向/序列，10Gbps 时 36.8k vs 21.7k tok/s，80Mbps 时约 98× 的分母是同样被限速的 uncompressed；+3.4% 估算训练 FLOPs/每中间 stage 约 135MB 额外训练状态。SM-M 参数匹配到 0.25% 并不匹配 FLOPs（+13.3–14.3%）；7-stage/11B tokens/同字节的 Agora-8B 配置，ResBM vs SM 与未压缩 baseline 的 loss gap 为约 0.15 vs 0.19 nats，8.4k vs 8.1k tok/s；此预算未重现 2B 的 SM gap 随训练扩大，memory 表排除 activations。主实验单 seed；支持不同方案在相同限速下比较而非端到端普遍等质量/公网保证。Ch38 `TRAIN-PIPELINE-PARALLEL` 是唯一相关 owner；v2 的形式纠错与经验扩展不可回写成 v1 已证明。
- [2508.10111v2 — Constrained Decoding of Diffusion LLMs](https://arxiv.org/html/2508.10111v2)：§4 新加 DINGO 正则约束对照（相同句法能力与相近功能正确性；论文给出测试条件下 <0.3ms 的 constraint overhead、无需 DINGO 的预处理），不是新增 context-free 算法。[旧审阅](../../../../2025/08/16/README.md)已在 Ch20 整合多个固定片段同时约束及生成预算失败边界；保留该评价比较作报告证据，不重复评分，不把开销解作所有约束下的完整 decode 或 timeout-free 保证。
- [2611.10240v2 — PACE](https://arxiv.org/html/2611.10240v2)：正文实质变化位于摘要与 §3.5/Code availability；原实验基于 pinned SparseEngine overlay，作者称 upstream 只有 plan-aware retention 和 bounded positions，session 用 chain cache，tiered rehydration 未合入。不重述[v1 审阅](../../../11/11/README.md)的实验为新结果，也不代表 independently verified release；有明确 implementation scope 变化，不重复评分。
- [2607.21224v2](https://arxiv.org/html/2607.21224v2) 的 accepted manuscript：v1 已写明 WAN/本地对照不同学习率及 batch、三 seed、K=4 的约 20.5s vs DDP 40.0s exposed synchronization，也有 SlowMo 敏感性；当前版本澄清 optimizer 与扩充文献，未发现改变机制/适用边界的新对照。本窗不重复入选。
- [2611.34010v2](https://arxiv.org/abs/2611.34010v2) 作者明示 affiliation typo；[2511.13751v2](https://arxiv.org/abs/2511.13751v2) 列 CC 2026 publication note；[2611.09964v3](https://arxiv.org/html/2611.09964v3) 的可见正文变化是相关工作三段；[2611.34327v2](https://arxiv.org/html/2611.34327v2) 标准正文比较未见改写核心段。分别不把更正署名、发表、文献或新版本号当研究增量。这里没有声称逐图及 PDF 字节相同。

## 代表性排除

- [2611.37760](https://arxiv.org/abs/2611.37760v1)：机器人格点探索是传统分布式算法，不涉及基础模型、VLA 或 Agent runtime，标题足够排除。
- [2611.35236](https://arxiv.org/abs/2611.35236v1)：完整题摘显示自然语言 Ceph 管理嵌入已有确定性确认、dry run、限速、审计，摘要未给足以改变通用 Agent 权限或可靠性设计的新增边界；不把 112 工具或 122 prompts 本身当机制。
- [2611.37397](https://arxiv.org/abs/2611.37397v1)：面向大图图学习的 full-graph Transformer，预算化邻域注意力和内存机制依赖其图 workload，未显示对当前 foundation-model 路径的可迁移设计增量。
- [2611.35429](https://arxiv.org/abs/2611.35429v1)：Linux idle-time accounting 的纠错应与 AI workload 因果链分别判断；其结论不是基础模型调度或内核同步语义纠错，纯操作系统案例在主题窗外。
- [2611.35490](https://arxiv.org/abs/2611.35490v1)：自动化空战应用标题明确，与此处所选通用模型/系统增量无关，不进一步审阅。
- PocketRL、RebaseKV、因果 MXFP8、cuDNN Linear Attention 在本切片八类未命中，但都在 [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-30) 或 [cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-30) 的当日首发组。跨切片归并和独立复核后补入[本日正文](../../01/README.md)，当日 DOI 登记作辅证，不拿搜索命中或产品名确认日期。
