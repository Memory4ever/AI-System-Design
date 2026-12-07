# 2026-12-01（北京时间）arXiv 系统与多模态入口

检查于 2026-12-02 09:11（北京时间）开始。覆盖范围是 12 月 1 日自然日。官方 `/new?show=1000` 各页标题均为 `Showing new listings for Tuesday, 1 December 2026`；这是可直接复核的公开列表日期，不是 abs 的提交时间。[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)区分公告和邮件：正常周一 20:00 EST 公告落在北京时间周二。不能按 `2611` 月份号或提交、收录时间重归属。对照例：[PrefixChain](https://api.datacite.org/dois/10.48550/arxiv.2611.40264)、[KVSeal](https://api.datacite.org/dois/10.48550/arxiv.2611.40469)、[Rewarding Success as Risk](https://api.datacite.org/dois/10.48550/arxiv.2611.39445) 的同一 DOI 均由 `arxiv.content` 登记且 `findable`，原始 `registered` 分别为 `2026-12-01T10:20:11.000Z`、`2026-12-01T10:25:27.000Z`、`2026-12-01T09:59:18.000Z`，均落北京时间 12 月 1 日，不把登记时刻当公告时刻。

| 分类入口 | 停止位置（New / Cross / Replacement） | 窄主题及补检边界 |
| --- | --- | --- |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=1000) | 19 / 16 / 15，三组均显示全部条目 | 并行训练、推理 KV/索引、混合分层、AI runtime |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=1000) | 30 / 8 / 11，同上 | FP4、低位宽执行、AI accelerator、片上内存 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=1000) | 7 / 8 / 8，同上 | kernel lowering 和执行合同，排除无 AI 设计关联的通用语言/证明工作 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=1000) | 0 / 2 / 1，两组显示全部条目 | Agent process、runtime 隔离与状态管理，主分类当日无首发不是全组零命中 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=1000) | 1 / 8 / 5，三组均显示全部条目 | GPU 性能与端到端测量，非一般排队界 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=1000) | 18 / 21 / 17，同上 | Agent 协作、运行时/evaluation、RAG 跨条线交接，不扫通用博弈或交通 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=1000) | 493 / 83 / 202，同上 | `world model / VLA / autoregressive (video, image) / streaming / foundation model / visual token / action chunk / KV / GUI` 及相邻题名补检 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=1000) | 224 / 50 / 85，同上 | `vision-language-action / policy / latent dynamics / closed loop / embodied / planner / rollout / action execution` 及相邻题名补检 |

小分类按主题定位并看相邻标题，CV/RO 用上述同义词和代表性标题补查。列表分母是入口停止证据，不是题摘审阅分母；未把宽列表逐篇建队。新稿/交叉同 arXiv ID 只查一次，重要修订只审变更命题；既往报告仅定点核家族、早稿或已采用结论。所有性能与实验数字来自作者原件，未运行模型、GPU、编译器或机器人。

## 首发：系统机制

### [2611.40264v1 — PrefixChain](https://arxiv.org/html/2611.40264v1)

2+2+2=6，标准，`INFER-KV-CACHE`。§§5.1–5.2、6.1–6.3、8.1–8.5、T2/F14：GDN/KDA 在 rollout 上覆盖旧状态，逐点缓存需复制大状态；低秩残差基于**已重建的**父状态而不是原始差分独立量化，定期 I-state 作锚，P-state 重建链受最大链深约束。每头秩按 readout error 离线选择；短卷积历史另外压缩，跨分支引用计数阻止提前淘汰锚。4×A800 80GiB、BF16，Qwen3.5-9B 单卡、Qwen3.8-27B/Kimi-Linear-48B-A3B TP4；SGLang/vLLM/Marconi 对照，ShareGPT、LooGLE、ToolMind、SWE-agent，同预算/同初始化方式，含 hit 重建成本：总体 checkpoint 压缩 31.3–55.7×，27B ToolMind 对最快对照平均 TTFT 最高改善 5.03×；长上下文质量只验证至 32K，非 exact 或全微批/负载收益。严格区别 recurrent state、卷积状态与 attention KV，先不把倍数写入 Books。

### [2611.40469v1 — KVSeal](https://arxiv.org/html/2611.40469v1)

2+2+2=6，标准，`INFER-PAGED-ATTENTION`。§§3.1–3.4、5.1–5.4、F9–12：BF16 KV 的常见指数用固定长度短码，非常见值进入页内有界 escape；一个页能独立恢复，溢出留 RAW，活动尾页可原样写入，decode 按 mixed-format 页直接恢复并消费，压缩池满时退至 RAW。单层 kernel 比较 RTX 4090/L40S、32/64/128K；PP=4、batch=4 的端到端对照在 4×RTX4090 或 4×L40S、4 个模型，KV 容量约 1.3×、decode 1.13–1.19×；1.27× 是 L40S 的 attention kernel，不是整请求。原 BF16 KV 位可恢复；不同 kernel 归约/推理输出不获逐位保证，也没有普适池规划或所有布局保序保证。报告保留这个“不换 KV 数值而换物理页”的分支；非 NVFP4 或 KV 淘汰。

### [2611.39543v1 — SplitVerify](https://arxiv.org/html/2611.39543v1)

2+2+2=6，标准，`INFER-SPECULATIVE-DECODING`。§§4–5、7.1–7.4、7.6、9/T2：验证的多 query 复用 host KV 读，CPU 对一段 KV 就地算，另一段走 PCIe 至 GPU；两段局部 softmax 有统计合并，不跳历史 token。A100/Gen4、H100/Gen5，BF16 greedy Llama-3.1-8B-Instruct，约 130K PG-19 输入、256 输出、同 23.8 GiB cap，配对吞吐与 t 区间；A100 在 24 核份额时比均调 streaming 1.53×、比 CPU-only 1.49×，全主机核时有时接近 CPU-only；最高 4.3× 的 TriForce 是其自己 Llama-2 系 LWM 设置且部分只一跑，不能跨基线归作同条件。动态 split/部分结果 BF16 则归约次序可折转 near-tie，也不是 bit-reproducible；RULER 是质量测试，不替代输出等价。保留近端带宽/计算与 verifier 的耦合，不混同近似 host pruning。

### [2611.41127v1 — IndexServe](https://arxiv.org/html/2611.41127v1)

2+2+2=6，标准，`INFER-PD-DISAGGREGATION`。§§3–5、App A–C/F4–6：把随上下文线性长大、每 sparse layer 仍需全扫的 key index 和 top-k 远端化；不是把依赖模型权重的 query 构建也移走，不改变选中 token 合同。PagedIndex 和长度调度回收远端 HBM，device-to-device 通信和 graph replay 避免逐层 host staging，远端 selector 仍在关键路径。Ascend A3（CloudMatrix384），DeepSeek-V3.2 INT8 和 GLM-5.1 INT4；保持工作负载配置与引擎最大批量对照，峰值倍率随是否 index 容量受限、模型与基线变动（2.46–10.35×）；ECHO 是作者移植重实现，GB200/B200 只有移植路径分析，不是实测。可报告为 P/D 之外的状态拆分，不能外推为任意网络有利或线上 P99 SLO。

### [2611.39032v1 — Reducing Memory Traffic in FP4 LLM Training](https://arxiv.org/html/2611.39032v1)

2+2+2=6，标准，`TRAIN-DISTRIBUTED-TRAINING` 的梯度累积执行边界。§§III–VI/F1–4、App A：NVFP4 全张量 scale 用此前统计提前确定、当前小组仍本地计算 block scale，生产者直接输出两种布局；scale 预测与改用更新规则不是 TE 数值合同的逐位等价。另把连续微批的 Wgrad GEMM 置于同一 kernel，以原顺序和各自 scale 做 FP32 寄存器归约，bitwise 只对相同运算序列参考。保住中间 accumulator 需延长 FP4 operand 生命周期；全投影两微批窗用约 1/3 的额外 operand storage 取得四微批方案 69% 的 step-time 节省。Llama 3.2 3B Blackwell CUDA Graph 相对 TE NVFP4 的 kernel time −9.28%、训练吞吐 +9.63%，20M tokens +9.7% 和近似验证困惑度；AMD MI210 +30.9% 是软件 emulated MXFP4 对自身参考，不是原生 FP4、长训练收敛或大规模 PP/DP 结果。

### [2611.41077v1 — Teal](https://arxiv.org/html/2611.41077v1)

2+2+2=6，标准，`INFER-TENSORRT-LLM` 的编译执行边界。§§2–5，尤其 §§3.3、4.1.2、4.2.3：硬件端以 dialect 声明指令 operand 位置/访问、processor scope、completion 协议；用户端明示 target-specific schedule，共享 lowering 验证 bound、位置、有序复用和 token completion。证明限定于机器声明忠实、输入满足符号条件、按约定顺序且完成的执行，不是任意指针、数据依赖控制流、终止性或万能 GPU 正确性。按 20 次 warmup、20×20 次计时和 vendor 校验测 B200、MI350X、Intel/Arm CPU 与 Tenstorrent 的目标专用 schedule；厂商 baseline/配置分平台，SMT 会在复杂流水线上变难。价值是共享编译器而非 schedule 可直接搬家；不为该工具新设知识 owner。

### [2611.41874v1 — Millie 2](https://arxiv.org/html/2611.41874v1)

2+2+2=6，标准，`INFER-GPU-MEMORY`；自 CL/LG 交接。§§3.1–3.5、4.4–4.7、T7–10：早层预测决定读盘提名，目的层只在实际驻留池选专家；对稀疏注意力同样将全史紧凑索引常驻、KV 块换入，评分加驻留偏置，因此会改选择，不是透明 prefetch。Q3 56.3 GB 权重、近 1M token KV 13.1 GB，12 GB RAM iPhone 18 Pro 的 14.1/9.9 tok/s 是表列最快 sampled decode，后者从约 989,693-token 已存前缀恢复并处理问题以后计时；不算 restore/prefill，且有散热/长度口径。64 个从约 990K 文档构造的配对问答在 GPU 模拟 residency；另有共同数值状态的 teacher-forced phone 对齐，不替代所有任务原机重跑。逐层 prefill 与 token-major decode 分成本，不能写“手机全驻留 177B”或普通新 1M 请求的端到端服务率。

### [2611.41324v1 — InfiX-V1 / InfiEPFlow](https://arxiv.org/html/2611.41324v1#S3.SS1.SSS1)

2+2+2=6，标准，`TRAIN-DISTRIBUTED-TRAINING`；CL/LG 与[同日官方报告](https://infix.io/research/InfiX-V1)同一家族，仅处理 §3.1.1/F7。dropless 同构 expert 和相同 per-rank replica budget 下，把 EP group 拆为各含完整 expert 集的两个通信域，在 exact compute-balance 约束下选 placement/token assignment，按瓶颈端点的 `bytes/bandwidth` 而不是全局字节优化；先算 master，另排 replica migration 和分块梯度归约。30–50% 是不同 EP/专家设定下估计的瓶颈通信成本相对均匀目的地 baseline，不是独立实测；作者称对 force balancing 的约 8% 训练效率改善，未见足以单独归因到拓扑划域的全套对照，不与 growth scaling 或成本营销数字混计。

## 首发：具名跨切片补查

[当日 CL](https://arxiv.org/list/cs.CL/new?show=1000) 定点核了下面七个 handoff 身份，其中 Undercurrent / SparseRepairer / FAS-KV 位于 New，TesseraKV / Joint KV+State / ZenMargin / NestMSQ 位于 Cross；每个读完整题摘并核精确 v1，以下是七个独立机制。另两项已在 DC/PF 窄主题入口对齐，无需重扫。

### [2611.37983v1 — Undercurrent](https://arxiv.org/html/2611.37983v1)

2+2+2=6，标准，`AGENT-PLATFORM`。§§VI–VII、IX–XI/T3/Alg 1：对 continuous batching 的动态物理行，按 scheduler 元数据绑定 request、prefill offset 和 token 位置，防错属；inline probe 可在下一 token 前拒绝并管理超时，async probe 在每请求有界队列上做可配置丢弃、回压或结束时 drain，不得拿 async 观察授权已发动作。L4/vLLM 0.28 的发布校验用 tiny 随机 Llama 和固定前缀验证抓的是对的张量；开销是 HF 124M GPT-2、CPU、16 prompts×64 outputs 的小基准，阻塞路径产生延迟，非 GPU 开销或线上 SLO。仅报告 request 身份和观测权边界，不采纳生产安全检测保证。

### [2611.38285v1 — SparseRepairer](https://arxiv.org/html/2611.38285v1)

2+2+2=6，标准，`INFER-KV-CACHE`。§§3.2–3.3、4.1、5.1–5.4/T1/T5、App F：同 token prefix 下分别改当前所见 KV 子集与过去生成的 KV；当前改回 dense attention 仍消费坏的历史 KV，不能单独修复。在高 sparse entropy 步用完整因果 attention replay 上次修复后的 token，重建该段 KV；已输出 token 不回滚，因此只对**当前既定前缀**得 dense 分布，不是整条生成等价。RTX PRO 6000/Qwen3-8B thinking 的 wall time 在 dense 轨迹本就 >8K 的 Math87 子集两遍，−23.6% 对 dense、比 periodic 快 7.9%；另有 Quest/TidalDecode 的同预算质量对照，不把筛过的长轨迹测速外推所有并发、低熵错误或超短任务。

### [2611.38220v1 — TesseraKV](https://arxiv.org/html/2611.38220v1)

2+2+2=6，标准，`INFER-PAGED-ATTENTION`。§§3.1–3.4、4.1–4.4、App F/G：用 per-head query covariance 度量 keys 的 logit 共变，使建页与“哪些 key 会一起取”对应；取页分数另校正页内 spread，而非只看中心。理论主要 NoPE，未来 query 未见，只能用 context/query 或下游指令近似，RoPE 是补实验。Muse-Glimmer-30B、131,072 context、155 个 Claw-Eval tasks×3，三次皆过才判成功；预算定于每 step 每 KV head 的 context keys，question、sink 和新生成仍完整可见。B200/PCIe5 的 offload 对照含页缓冲，等任务成功时不同选中预算的流量倍率不等同公平 kernel 速度，也不抹去重分区和 prefill 成本。区别物理 paging/无损保留与有损选择。

### [2611.38968v1 — Joint KV-Cache and Recurrent-State Quantization](https://arxiv.org/html/2611.38968v1)

2+2+2=6，标准，`INFER-KV-CACHE`。§§3.3–5、6.6、7.1/T1/F6：联合 store-time **fake quant** 后所有未来步读重建张量，KV 切片误差与每 token 递归写回状态不能同一默认位宽。Qwen3.5 GDN 的 state 目标小更新可被 RTN 吞掉，保 residual feedback 可修；Falcon-H1/Mamba2 对照证模型相关。4B GSM8K 单改 S8，0.600→0.345，带反馈恢复 0.600，但 32 题得失互换；KV4+S6+反馈估算 512-token footprint 约 BF16 的 32%，GSM8K 0.555，不写逐例无损。联合 S8/KV4 的 GSM8K 未直接跑，论文只结合单元结果推断，且未打包低比特、非吞吐实测。与 PrefixChain 不重叠：这里量化 active recurrent 更新状态，PrefixChain 压重复用 checkpoint。

### [2611.39144v1 — ZenMargin](https://arxiv.org/html/2611.39144v1)

2+2+2=6，标准，`INFER-TENSORRT-LLM`。§§3–5/App D/F：中心化/正交变换控 score error，写共同尺度主/残差两 NVFP4 limbs，在线 logit margin 只为部分 near-maximum blocks fetch residual；prefill 和 decode 直接消费同一历史布局，仍有 <64-token BF16 活动尾部，静态尺度支持增量 flush。RTX5090、Llama-3.1-8B 等，13-task RULER 到 67.6K/LongBench 与 BF16 配对质量有限；32-layer 固定 decode harness 的 2.1–2.9× 对 XQA BF16 部分来自能增大 batch，对同量级 FP8 的增量小得多，非多租户完整端到端。保留严格 token-causal 使用校准静态尺度的条件；不把作者的 gate 定理当整套量化、概率与 P/V 输出逐位等价。

### [2611.40486v1 — FAS-KV](https://arxiv.org/html/2611.40486v1)

2+2+2=6，标准，`INFER-KV-CACHE`。§§3–5、8/T3–4/F7：单未来 query 对 centered log-attention 精确投影，多未来 queries 汇总则是拟合，RoPE 在 eviction boundary 统一位置参考后，每模型/层/KV head 的 offline direction 可跨已测输入复用，不需 runtime attention matrix。Held-out 方向相关性和按同预算的选择对照是新增，不能称观测到了实际将来 query；也不等“一个方向已足够”。RTX5070 Ti/Qwen3-1.7B，重复 NarrativeQA contexts 至 batch4×32K、10 次、256 outputs 时 full OOM，FAS-KV+SSP 可跑；速度包含额外 span propagation、保留比例与新工作集，不单归方向。离线需要带真实 future 评价的 calibration，换 checkpoint 需重校准，反复淘汰实验证据仅一数学设置；录用标签未用作论文日期。

### [2611.39201v1 — NestMSQ](https://arxiv.org/html/2611.39201v1)

2+2+2=6，标准，`INFER-TENSORRT-LLM`。§§4.2–4.3、5.1–5.3、6–7/T1–4：同一部署 INT8 parent code 暴露 4/8-bit 子码，A4/A8/A16 对应模式但各用自身校准输入、Hessian/working weight 与误差补偿，只有 final code 联合选择。消融恢复相对 dedicated W4A4 perplexity 差距的 73%，非 73% 原错误；Llama 3.1-8B/Qwen3-8B 单 RTX4090、16-bit KV。单请求 W8A8 prefill/W4A16 decode 对 BF16 1.96–2.61× 且指定三任务差在 2.6pp 内；连续批 adaptive path 对固定 W4A4 吞吐 0.96–1.05×、仅测指定效果，不等任意 per-request 并存零调度费用。它的设计增量是共享 runtime asset 不强迫共享 calibration trajectory，不是“一个 PTQ 校准即可任意拆码”。

### [2611.41045v1 — AdaptShift](https://arxiv.org/html/2611.41045v1)

2+2+2=6，标准，`PLATFORM-COST`。§§II-B、III-C–F、V-A–D/T3–4/F3/F7：调频命令返回不等于 kernel 已在新频率运行；按 SLO 剩余预算预测可行频率，用历史频段驻留与实测生效时间分布拦截不值得做的降频，升频优先以护时延。A40/H20/GB200、SGLang Qwen3 BF16 和 GB200 DeepSeek-V4-Flash FP4/FP8；Azure/阿里 trace 前 2,000 请求按平台倍率重放（非原始流量），TPOT 50ms、TTFT 500/2000ms。Dense 相对 NVIDIA Default 省 GPU energy 20.0–40.2%、goodput 96.8–100%；P/D 与 EP 另有限样本，不是通用总能耗或 latency 硬保证，也不混同 Model Parking Tax 的 idle-residency 控制。

### [2611.40782v1 — No Decision Without a Record](https://arxiv.org/html/2611.40782v1)

3+2+2=7，深入，`AGENT-PLATFORM`。§§4.3–4.5、5.2–5.8、6.1–6.3、7.1–7.3/F2：链完整校验只证存活条目的连接，不能发现缺失尾；用客户端 operation identity 与同步持久化相交，先 persist 再答；提交成功但延迟/没收到仍可能不执行。单笔电 PostgreSQL 16.15/Oathpost dev、每租户串行、70 runs 155,946 requests，13 类良性故障下注入，已收到判定无缺失；对照 async 持久化五组丢 7 条已确认判定，链仍可验。SDK 端到端仅三个故障条件；287 无答和 4,548 迟答显示“判定日志≠副作用日志”；单租户 p99≤500ms 下 58.5 decisions/s 中位数，不能作为普遍容量、恶意篡改防护或所有实际执行恰一次。建议 Ch84 绑定可追溯 decision、client receipt 与独立执行回执，并说明未经过 PDP 的调用不在保证内。

## 首发：多模态、World Model 与 VLA

### [2611.38676v1 — Success Rates Are Not Model Properties](https://arxiv.org/html/2611.38676v1)

2+2+2=6，标准，`PLATFORM-EVALUATION-SYSTEM`。§§3–4、6/App A–C：把初始状态人口、实际指令和每次观测后执行的动作步数分别配对干预。LIBERO-Object 标准初始状态上 X-VLA 和 π0.5 约 98%，但在由第三模型能完成的另一个物体位置人口上 22.1% 与 89.5%，不是一般 OOD 人口。LIBERO-Plus 对 10,030 变体逐对删无关参数，两个 SmolVLA 最高 +51.7pp，另八种模型最多变化 8.2pp；中性填充可带回部分退步，不能全归咎参数语义。改变执行 horizon 在 LIBERO/SimplerEnv 的方向不同，亦可改变排名；执行 horizon 与模型预测长度须分写。保留对照协议，不拿仿真排名或选样人口给真实安全背书。

### [2611.40265v1 — Rethinking Planning Recovery in Quantized Latent World Models](https://arxiv.org/html/2611.40265v1)

2+2+2=6，标准，`MULTIMODAL-WORLD-MODELS`。§§3.2–4.3、5.1–5.4、T1/3/5、F3：W4A32 weight-only PTQ 分开局部 block 重建和冻结 FP world model 的 observation/goal、多步预测监督；主系 5 个模型，Push-T 留原生 observation/planner/cost。C-JEPA 37.7% (RTN)→71.3% (local)→85.0% (global)，DDP-WM 的 local 已近 FP。每次残差互换 300 episodes：相同 donor 的 latent 扰动下，直接 W4 较稳的 LeWM 82.3% 可降至 30.7%，直接 W4 较差的 DDP-WM 40.3% 在 FP+该 residual 时仍 87.0%；不是同操作两种精度对比。可迁移结论是区分误差的生成与下游决策对误差位置/形状的敏感性，不能用单一 MSE 排控制鲁棒性、用 W4 包体节约认证实际 kernel 吞吐、或把离线 Action Score 当闭环。

### [2611.41001v1 — Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/html/2611.41001v1)

2+2+2=6，标准，`MULTIMODAL-WORLD-MODELS`。§§2–6、T2/3：冻结 world model、cost、每 round 9,000 次 rollout 和重规划接口；训练使用按 block 变化的动作且模型逐块读取，默认每小步独立 CEM 采样使块均值的探索方差降为 1/5。把 search variable 换成每块一个决策，在 DINO-WM/DDP-WM/JEPA-WMs × Push-T/Wall/PointMaze 的九格均改进（前两者 3×50 episodes、后者 1×96）；合计失败 135→61／1,188 得 baseline 失败中至少 55% 可通过更换 planner 去掉，单侧 95% 下限 38%，不是剩余全归模型。部分另一个逐样执行 planner 反退与越出训练范围相关；不普推固定 chunk 或真实控制。

### [2611.41170v1 — Act on the Low Frequencies](https://arxiv.org/html/2611.41170v1)

2+2+2=6，标准，`MULTIMODAL-EMBODIED-VLA`。§§3.2–3.3、4.1–4.6、5.1–5.3：低频系数前缀传送并在消费端恢复**完整 horizon**，区别实际少执行动作再调用；量化前平方重建误差由丢掉的频带能量决定，闭环偏差界另需收缩稳定、Lipschitz 等条件。LIBERO 同初始状态配对 OpenVLA-OFT / π0.5，固定 half-horizon 增加调用且 LIBERO-10 成功下降；两/四系数的非劣结论依 suite 和 seed，部分量化 full code 自身也比 native 差。FAST+ 的 OpenVLA-OFT 二频系数码流 bits/call 相对 full 小 29%，不计头部、分段及行索引，不是全部 payload 或端侧整体时延。PairGap 证书来自模拟中保留状态的成对延续，不能证明未知状态、接触精细动作或实机安全。

### [2611.40787v1 — MOSAIC-VLA](https://arxiv.org/html/2611.40787v1)

2+2+2=6，标准，`MULTIMODAL-EMBODIED-VLA`。§§3.2–4.2、5.1–5.4、App B.3：合并 patch 后同视觉区从多 key 变一 key，非视觉分母项未变；对数 member count 补的是量的缺口，代表向量/组内 logit 差异仍有 residual。固定 token/位置、16/camera 的 π0.5，同 LIBERO 配对加 bias 12.0→67.5%；prefix-only 32.5%，action expert 每个 flow step 的读口也要验。RTX 5090 BF16 OpenVLA-OFT / RTX 5080 π0.5，64/camera 的大样本成功率距 native 0.8pp 内，约 1.7–1.8× 是 request replay 速度，不等总真实控制时间；R1 Lite 两任务共 100 试验/设置不是跨场景适航或安全结论。保留该 readout 失败机制，不把 log-count 归一当无损恢复。

### [2611.39445v1 — Rewarding Success as Risk](https://arxiv.org/html/2611.39445v1)

3+2+2=7，深入，`PLATFORM-EVALUATION-SYSTEM`。§§3–7/F2–3/App B：VLA-Arena 的旧 Fall evaluator 用失配参考，且仅完成任务后收费，可把成功混成风险。CPU 不动策略在八个 Fall cell 的五格触发系统性误报（旧静态对象 1,950/1,950；新 0/5,720 object-trials 是整个 probe 的分母）；新实现因 predicate 不再敏感，并非根本参考完整修复。固定同样动作/初态的 fresh-seed 样本（π0 500、SmolVLA 600）换 scorer，π0–SmolVLA gap +2.44 [1.79,3.08]→−14.22 [−16.22,−12.28]；旧 scorer 只删 Fall 后 −0.15 区间跨零。§6 的 26/30 是与旧代数指纹**相容**，非 26 条精确 commit 的证据。建议 Ch66 在评价器/评分数据契约加“不应触发的负控 + 冻结 rollout 换 scorer + evaluator 版本绑定”，只证明这些评测判据和对照，不证明物理安全或新榜所有 metric 正确。

## 实质修订与纠错

### [2611.30027v2 — Fast 4-bit KV-Cache Decoding on Hopper GPUs Without FP4 Hardware](https://arxiv.org/html/2611.30027v2)

重要修订，深入，不重复评分；[11 月 24 日原记录](../../../11/25/README.md)，`INFER-TENSORRT-LLM`。§1 Changes、§7、§8/App C/F：v1 标作 sustained 的 1.23–2.20× 实际是**空缓存开始的 600 秒到达窗口**，拥塞尾部尚未稳态；v2 在预先定好的稳态 design rates 未证明三个模型中任一个有优势，重测 5 个 v1 bracket 末点判断不成立，含事后扩测的区间不能当确认。条件：vLLM 0.33/H200，Poisson，主要 reasoning-like 1K 输入/8K 输出，TTFT≤2s/TPOT≤100ms；16K prefill-heavy 会反退。另加的 C1/C2 借 FP8 tensor core 消费四位 K/V，K 需重定 scale 一组 32，V 组沿 token 且上升 scale 需重编码旧码，E4M3 P 引入新近似，持久内存格式、计算精度、写成本是不同合同。同一 kernel job 最大 C2 1.76× 对最快 FP8，不是 serving capacity；C2 opt-in，非其余 vLLM 质量/稳态实验默认。建议 Ch49 保留原受限 kernel 设计，明确空载短 burst、稳态供给能力及延迟 SLO 各自的数据分母。

### [2611.38743v1 — SmartIntent](https://arxiv.org/html/2611.38743v1)

重要修订，深入，不重复评分；§1 明示[旧 CloudCom 论文](https://doi.org/10.1109/CloudCom67567.2025.11331321)（已有原型、架构、初始 LoRA），v1 新增 §§5.6–5.8/F8–10。每设用同 50 条串行中文 workload（单推理 slot），默认与更长 context 各跑 3–11 次，报告 run 级 t 区间；K3s/Knative，validity 只是 JSON schema + 当前库存和参数约束，不是意图语义/物理验证。Qwen3.5-4B+LoRA thinking 仅 +0.8/+1.6pp validity，均值响应时间 +58.2–118.2%、基线扣除能耗 +78.5–152.2%；基座部分退步，Gemma 不同，不能推出 thinking 总不值。仅报告新部署对照，不把原构架重新算首发，不推并发容量或安全。

### [2604.26256v3 — DORA](https://arxiv.org/html/2604.26256v3#S4.SS6)

重要修订，深入，不重复评分，`TRAIN-DISTRIBUTED-TRAINING`。对照 [v2](https://arxiv.org/html/2604.26256v2#S4) 的同私有 framework baseline，v3 §4.6/T2 增加 Slime v0.3.0 同列硬件/模型/训练配置的 sync 和 partial rollout，Qwen2.5-Dense-32B：DORA 34.0K vs 13.0K / 19.3K tok/s；§4.1/App B 是 16 节点×8 H800 的开源配置，非另述非 CUDA 生产集群。减少重预填与同版本 KV 迁移是作者解释，比较同时改变实现和 rollout 范式，不能单独归因于一个优化或推收敛/资源使用持平。现有 [DORA v1 报告](../../../04/30/README.md)已处理单版本 rollout、同版本迁移与持多个版本的机制，这次只扩张基线边界，仅报告。

### [2604.19503v4 — ReaLB](https://arxiv.org/html/2604.19503v4#S5)

重要修订，深入，不重复评分，`INFER-TENSORRT-LLM`。对照 [v3 §5](https://arxiv.org/html/2604.19503v3#S5) 的 RTX 5090 端到端 processed-token 协议，v4 §§5.1–5.3/T1–2/F9–11 用 RTX PRO 6000、vLLM 0.13、原 BF16 vs rank-wise NVFP4，增加 LPLB、UltraEP、计算模型中的 Ideal，并扩到 GLM-4.5V和九个质量基准。Kimi-VL 约 200 steps 的 MoE **compute** 1.79×，含 dispatch/combine/scheduling 的 MoE **layer latency** −22%，都不替换 v3 的整服务吞吐；Ideal 是按均分估出的 BF16 界，超它不违反等语义最优（此方法改 precision）。质量不同任务仍有降，不是无损；[既有 v1 审阅](../../../04/23/README.md)已分 layer 与借链路 profile 的估计，v4 保留新对照，不冒充线上 SLO。

### [2605.23918v2 — The Model Parking Tax](https://arxiv.org/html/2605.23918v2#S4.SS5)

重要修订，深入，不重复评分，`PLATFORM-COST`。与 [v1](https://arxiv.org/html/2605.23918v1) 的 keep-warm/evict 两选相比，v2 §§3.4、4.5–4.6、6/T5–10 附新增 driver 控制：保持 CUDA context 与参数 resident 同时让 idle clocks 落到 bare idle。580 系列上 H100/A100 用完整协议，L40S/B200 用较短 idle-only；Qwen2.5-7B FP16/vLLM，H100 128.6→73.1W、同 VRAM，50 个 warm 128+128 请求近似同延迟，但 60s idle 后首请求 546→683ms（下一请求恢复）。单机 4×H100 TP/DP/mixed 空闲每卡约 52W 基线增量，flag 后回落，非跨节点/任意型号保证。吞吐压测比较单跑；scheduler 是合成 traffic 仿真，且日变化表中固定 5min TTL 8.6% vs breakeven 8.2%，不采纳“普遍胜固定 TTL”。取舍从“多驻留还是重载”扩成“驻留可保持，但下一个请求支付升频时间”，不作为生产开关处方。

## 代表性早停与协调

- [2611.39101](https://arxiv.org/abs/2611.39101v1)：题名明确为分布式自稳定算法，Transformer 指抽象模型变换非基础模型；另有 2023 已发表线索，无需为范围外项补日期。
- [2611.39765](https://arxiv.org/abs/2611.39765v1)：科学数据压缩的领域专用路径，AI for Science 暂缓；不经由系统/压缩节点重新纳入。[2611.41387](https://arxiv.org/abs/2611.41387v1)：一般 edge-cloud simulator，未提出大模型运行语义；[2611.40841](https://arxiv.org/abs/2611.40841v1)：一般排队随机界，非 AI 端到端测量。小分类不因此没有实际检查。
- [2610.07098v2](https://arxiv.org/html/2610.07098v2) T-CCL §IV-D 仍是 vLLM Auto/NCCL/T-CCL、GH200 TP4、禁 CUDA Graph 的受限对照，同[原审阅](../../../10/08/README.md)已处理，workshop 标签不足以重入。[2611.32152v2](https://arxiv.org/abs/2611.32152v2) RoboProbe 的作者可见更新是图摆放；[2611.28256v2](https://arxiv.org/abs/2611.28256v2) FlowPAC 是录用说明，未将标签当机制新证据。没有声称逐图、逐字节相同。
- 跨切片同 ID：上面的 8 个系统首发、9 个具名补查、6 个 CV/RO 家族与 5 个实质修订由本切片贡献精确笔记（合计 28 个唯一家族）；其他切片不重复计数。定点核对 Millie/InfiX 同见[该日 CL 首发组](https://arxiv.org/list/cs.CL/new?show=1000)和[该日 LG Cross 组](https://arxiv.org/list/cs.LG/new?show=1000)，InfiX 官方文章并作同家族。已通知主报告。光学上下文压缩 `2611.30130`、向量准入 `2608.16043`、Muon-LoGo `2611.39929` 留给 CL/LG 方；在同批次看见的 shared-resource `2611.39149` 亦交 CL/LG Agent 线判断。
- 对相关主题中有执行限制的家族不进入精确原件、证据、Books 或完整覆盖断言；AI for Science 中其他免读项不另建工作队。按上表执行有界主题扫描，未宣称独立逐篇深审未纳入的其它领域标题。
