# 第67章 Monitoring

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-MONITORING`
**Legacy Chapter:** Ch63
**Status:** 本版定稿

**Roadmap Intent:** Metrics 如何回答系统是否健康。

## 本章要回答的问题

Metrics 能回答哪些平台问题，又会丢失什么？为什么“GPU utilization 很高”不能证明系统健康？如何把 Part V 的 TTFT、TPOT、goodput 与平台 SLO 连接起来？

本章的核心判断是：**Monitoring 用低成本聚合 measurements 描述系统在时间窗口内的 observed health 与 SLI/SLO state。它适合趋势、告警和控制环，不负责定义业务质量，也不负责还原单次请求的完整因果链。**

第 66 章已经区分了“记录事实”与“判断是否满足用途”：Evaluation 定义 subject、distribution、scorer 与 decision；Monitoring 持续采集低成本 observed state，并可承载 evaluation result 的聚合趋势，但不重新定义质量标准。

本章先建立目标、测量人口和聚合方法，再讨论怎样采集更细的信号、付出多大观察成本，最后把告警交给诊断与处置。这样可以区分三件事：某个值变了、它意味着什么、系统有权采取什么动作；前一件成立，并不会自动证明后两件。

先看[用户契约怎样变成可测量信号](#先定义目标再选择可测信号)，再看[平均值为什么危险](#平均值为什么危险)和[维度成本](#cardinality-是资源预算)，最后用 [SLO 小例](#slo-与-error-budget)判断哪些现象需要调查。中间的硬件、隐私和轨迹传感改进，按这个基准诊断出缺口后再回读。

## 先定义目标，再选择可测信号

容易采集的指标不一定重要。应从用户与平台契约反推：

```text
user objective
→ SLI definition
→ measurement and aggregation
→ SLO target and window
→ alert / control action
```

例如聊天服务的 SLI 可包含成功率、TTFT、TPOT 和正确 model revision；batch training 则更关心 queue time、job completion、checkpoint progress 与有效 GPU time。两者不能共享一个“平均 latency”解释。

## 四层指标

| 层次 | 示例 | 回答的问题 |
| --- | --- | --- |
| Model/quality | evaluation score、fallback、safety violation | 能力是否仍符合用途 |
| Service/runtime | TTFT、TPOT、queue、KV、tokens/s | 请求执行是否达标 |
| Resource | GPU/CPU/HBM/network/storage | 资源哪里饱和 |
| Platform/business | lead time、goodput、cost、SLO attainment | 系统是否产生有效结果 |

只观察最底层会产生错觉：GPU busy 可能在 recompute、部分 gang 等待或无效请求上消耗。

### 从 GPU Busy 到 Counter-derived Progress Sensor

先区分活动量、进度和有效结果：一秒内设备持续执行只能证明busy；完成多少训练step或输出token描述进度；这些工作是否满足质量和SLO才决定效用。下面的counter、能耗与压力信号分别补一个观察面，不能压成同一个“健康分”。

GPU busy 适合回答设备是否在执行，却无法区分有用训练、recompute、padding 或失控 kernel。硬件 counter 可以构造 precision-agnostic 的 FLOP-progress sensor，但 metric owner 必须版本化 counter mapping、clock、kernel coverage 与 calibration revision，避免换架构或 kernel 后沿用同一数值含义。

它提高对执行进度的可见性，却增加采样开销、跨设备校准和未覆盖 kernel 的盲区；counter 不完整时应回退到 device time、step/token progress 与端到端 SLO 的联合判断。`arXiv:2605.20799v1` 的 §III 与 §IV 只支持作者计数器映射和实验；§VI 不证明该指标等于 useful work、模型质量或 SLO 达成。

<!-- source-family:SF-2026-ARXIV-2605-20799 -->

MoE路由热图还须先回答“记录了哪次实际选择、哪些rank和哪个phase”。只在router输出处挂hook，在top-k实际位于下游MoE block时可能根本没采到选择；应从执行真正消费的indices记录，而不是在监控器另算一遍路由。假设两片输入分别产生了 `(3,1)` 和 `(1,3)` 次专家指派，且每片又各有两份副本看到相同的选择。直接相加得到 `(8,8)`，去重后是 `(4,4)`。归一化的颜色完全一样，推断出的工作量却差一倍。若只有一片多算一次，连冷热排序也会被带偏。

归并时先从实际并行布局辨认哪些切片处理了不同的 token。一个实现把DP+SP计数求和，却排除持有相同gate输入的EP副本，否则重复计数会伪装成更大的工作量；不能把这一group名称直接照搬到其它布局。Rollout、update与重算是否计入也必须声明，pause/resume接口本身不证明调用方已经接好phase隔离。采样、collective、host transfer和绘图都付费；全rank参与、冷层、重复挂hook与未识别router还须单独验收，空图不等负载均衡。无法确认采样覆盖或population一致时，保留missing状态、定点已知输入检查及原step/token指标，不由归一热图签发训练质量或自动负载调整。<!-- source-family:SF-2026-GITHUB-VEOMNI-PR787 -->

在端侧闭源GPU栈中，先不必修改kernel本体：可在native runtime标记embedding、prefill、逐token decode等语义阶段，再为每个kernel保留queue身份和queued、submit、start、end事件，把排队/提交、设备等待与真正执行分开。[受限移动端测量](https://arxiv.org/html/2510.06126v1#S3)采用这两层观测，避免把应用外壳总耗时直接归给模型计算；host单调时钟与device事件仍需分别验证，不能只凭同名timestamp相减就得到跨时钟因果链。总耗时吻合也不批准短sampling等每段同精度；用重复kernel扩大测量窗口得到的是受改写执行人口的差分平均，cache、频率与launch状态未必等于原单次。事件收集、phase标签、存储/回传与独立校准均付费，必须比较profiler on/off及不同governor的完整请求表现；低开销不等零扰动，latency hook也不表示能量测量或自适应控制已实现。时钟、phase边界或开销资格不足时，保留明确unknown、较长region与离线定点校准，不由一个设备的细粒度trace签发全平台SLO。
<!-- source-family:SF-2025-ARXIV-2510-06126 -->

硬件计数器与真实时间线不能直接拼成同一次执行：某些计数器采集会串行化原本重叠的kernel，因此可保留一份较少扰动的runtime trace，再在独立采样中取得counter，按kernel、算子、层与训练phase的稳定身份对齐。[Chopper的受限训练测量](https://arxiv.org/html/2512.08242v1)提供这种跨粒度诊断分支；对齐恢复的是对应关系，不会把串行化运行的时间戳变回原生overlap。必须同时保留run、配置、计数器组、重复次数与未匹配事件，不能把多轮结果当一个原始sample。

时间损失还应分开有效指令、频率、通信重叠与launch空档：以cycles除峰值clock构造的频率差额是近似诊断，除以overlap比例也不证明唯一因果。八卡MI300X上的FSDP局部对照提出更确定的内存分配与更高clock相关，但没有隔离证明分配策略就是频率变化的原因；全机CPU利用率低也不排除某个关键线程受阻。采集、序列化重跑与端到端无探针复测均付费；身份不齐、clock漂移或重叠近似失效时，保留原trace、粗粒度phase耗时和多种瓶颈假说，不由counter分解批准自动调频、功率重分配或普遍训练净速。<!-- source-family:SF-2025-ARXIV-2512-08242 -->

当瓶颈已进入融合 GPU kernel 内部，计数器或端到端耗时又不足以定位 pipeline wait 时，可以升级到细粒度 trace。但 **trace 不能改变自己声称在观测的对象**：若在源码或 IR 插入探针后重新编译，寄存器分配和指令调度可能变化，低采样开销也不能证明被测二进制仍与生产执行相同。一个更保真的条件分支在已编译的指令流中插入探针，借寄存器活跃性寻找死区，并显式解决数据/结构 hazard；这样保留更多原指令，却仍会引入探针执行开销、架构专用 hazard 表和部署维护成本。

诊断因此至少同时记录原/被测 binary identity、基本块与指令保留率、探针自身等待、原 kernel 与带探针 kernel 的耗时，以及真实请求级性能。若无法证明足够的观测保真度，应退回 counters、定点 microbenchmark 和最终未插桩 kernel 的端到端复测，不能把 trace 的等待分解直接升级成调度或发布事实。[二进制级探针研究](https://arxiv.org/html/2609.28769v1)在 FA-3/FA-4 等六个受测 LLM kernel、H100/B300/MI300X 及指定 NVIDIA/AMD 工具对照中支持“插桩时机改变被测对象”这一反例；它不证明所有 GPU 架构都有可复用寄存器，也不证明作者的 Agent 优化迭代数会在其他 workload 中重现。<!-- source-family:SF-2026-ARXIV-2609-28769 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-26383:start -->
性能监控可用 speed-of-light model 将硬件峰值、数据移动和 workload 参数分解成可校准上界，再用 observed gap 定位瓶颈。上界是诊断基线，不是生产承诺；模型参数或运行条件未披露、校准失效时回到直接 profile 与端到端 SLO。

这里的“上界”指性能上界；相应时间是乐观下界，例如`max(FLOPs/peak_FLOPs_per_s, bytes/bandwidth)`。融合、cache容量和中间结果是否落HBM会改变bytes，必须先固定所分析的执行图。[SOLAR的分支](https://arxiv.org/html/2606.26383v1#S3)将模型辅助的程序转写与确定性图分析分开，用输出对照检查转写；有限输入吻合不是语义等价证明，observed与下界的差距也不等于可全部回收的优化收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-26383:end -->

<!-- source-family:SF-2026-ARXIV-2605-27599 -->

### 能量是有测量边界的累计量

GPU utilization、瞬时 board power 或进程运行时间都容易取得，因此常被用来估算每个进程的能耗；但这些 proxy 没有共同的可观测能量 denominator，也没有回答共享 CPU、memory、fan 与电源损耗如何归属。要让 process-level energy 成为可审计 metric，monitoring contract 至少需要设备/系统边界上的能量计数、同一时间窗内的进程活动 identity，以及明确的 attribution rule 与 residual/unattributed bucket。没有 denominator 时只能标为 estimate，不能把利用率比例包装成直接测量。

外部功率计可以补充设备未暴露的接口，却把采样频率、时钟对齐、共享部件拆分和运维成本引入证据链；它适合校准或实验审计，不必成为每个在线请求的常驻路径。现有 exact-v1 审计只覆盖一台 GX10 的标准接口，支持“该栈当时无法直接提供进程级能量归因”这一边界，不证明所有 NVIDIA 设备或后续固件都如此。若硬件计数器不可用，平台应保留 coarse node/job accounting 与 uncertainty，而不是伪造细粒度精度。

组件执行短于计数器可分辨窗口时，还可先保存真实forward的输入，再隔离重复同一组件，用累计能量差除重复数得到该重放人口的平均值。[受限组件重放测量](https://arxiv.org/html/2510.02810v1)扩大的是观察窗口，不是恢复某次原始kernel的瞬时能耗或因果贡献；重复也改变cache、热状态、launch与idle基线，较小跨trial标准差不证明传感器准确。输入/模块版本、设备与precision、重复数、warmup、同步、计数窗口和无效读数须共同保存，分别比较真实链与重放总量，不能让异常返回零或相加超过总量变成物理归因证书。捕获/驻留、全部重复、独立校准与端到端复测都付费，单token或单GPU结果不授长decode、整机与碳排。窗口、同步或误差预算不足时，保留较长region和粗粒度device/job计量，把组件读数标为局部估计，不用高capture比例直接批准优化或成本分摊。<!-- source-family:SF-2025-ARXIV-2510-02810 -->

有了能量读数，还须决定比较的两份工作是否等价。同一模型功能可由不同算子、layout或融合方式实现，直接比较API名称会漏掉对应；可先按tensor/dataflow和图的共同支配关系提出等价子图，再比较相同输入下的能量，沿实际GPU调用路径回溯kernel或参数分歧。[Magneton的受限差分诊断](https://arxiv.org/html/2512.08365v1#S4)将能耗热点与可修改配置区分开，却不让tensor谱相同变成语义证明：不同tensor可以有相同奇异值，有限输入的匹配F1也不覆盖所有输入。对应关系、输出容差、真实任务与性能约束必须共同保存，低能耗但改变质量或更慢的实现不能直接叫浪费修复。

重复执行算子能扩大功率观察窗口，仍不恢复原生并发下的能量归属；调用路径分歧只是根因候选，须通过实际改配置及完整无探针任务重新核验。作者九个系统中的issue样本、GPU计量和开发者确认不代表所有问题都能检出，CPU polling几乎不改变GPU能耗时就可能漏掉。图匹配、trace、重放、独立功率校准与修复后回归全部计费；等价性、能量边界或输出质量不足时，保留原实现、粗粒度计量和人工诊断，不由更低局部Joule或已报issue签发通用节能、生产SLO与自动修复。<!-- source-family:SF-2025-ARXIV-2512-08365 -->

### 压力与故障提名不能替代健康判决

Resource utilization 还不能表达“有多少时间在等资源”。CPU、memory 与 I/O 的 Pressure Stall Information
把 runnable work 因 contention 无法推进的时间暴露为 pressure evidence，使平台能区分 idle、busy-but-progressing
与 busy-and-stalled。Unsupported platform 必须省略该 signal，不能报告零；`missing` 与 `no pressure` 是不同状态。
Pressure 仍不等于 root cause，也不能单独触发 eviction：sampling window、cgroup/node scope、workload phase、
throttling 与 application goodput 必须联合解释。

无法给guest或模型进程插桩时，operator仍可从host可见的CPU、GPU、memory、network与storage信号提出异常候选：先按校准workload的相关性保留代表指标并取覆盖并集，再在重叠窗口提取统计与时间特征。动态信号用于窗内变化，静态配置还可用于跨host偏离；保原counter、window/clock、metric-feature与detector身份，才能从告警回到原观察。这改变的是在有限观测权限下的采集与提名路径，不恢复guest执行语义，也不由相关性剪枝证明罕见故障信息仍完整。

[Reveal的受限host-telemetry研究](https://arxiv.org/html/2510.26008v1#S4)用workload内的分位尾部/无监督detector组合定位可疑子系统，不能把固定尾部人口、多detector同意或跨counter同现当真实故障率和唯一根因。其修复仍由人执行，告警减少亦可不伴随总runtime显著改善；allocated但闲置的HugePages更可能只是计量语义问题。采样、feature/存储、分布拟合、人工调查、配置变更与无探针端到端重验都计费，局部低采集CPU占用不授整pipeline在线容量。权限、counter语义、时间/人口或质量预算失配时，保missing与多个嫌疑、较粗SLI和定点trace/可信注入核验，不让monitor自行批准自动修复、迁移或生产健康。<!-- source-family:SF-2025-ARXIV-2510-26008 -->

类似地，telemetry、health verdict 与 attestation 是三层证据。Agent/exporter 可以报告 sensor state，health service
可按 policy 聚合判断，attestation 只证明指定 software/boundary 的身份与完整性；任何一层都不能自动证明设备
会故障、模型结果正确或 workload 应迁移。NVIDIA Fleet Intelligence 作为版本化实现案例支持这类分层，不支持
把厂商 predictive-failure 效果外推为通用因果结论。

设备故障的相关性也不能只用一种拓扑坐标表示：机柜在机房相邻，未必在网络fabric上相邻，两种邻接混成一张距离表会使相关长度失去明确含义。一条[受限删失寿命模型分支](https://arxiv.org/html/2509.05444v1#S2)把log lifetime写成固定效应与两个独立Gaussian空间随机项之和，分别按机房row/column和fabric重标后的环距离建相关矩阵，再由各自location mapping映回同一设备观测；机柜内cage/slot/node作为固定covariates，failure与censoring记录随设备身份保存。两套support及其Z映射不能不经重排直接相加，重复location使映射后的空间项可仅为半正定，完整观测covariance的严格正定还依赖非退化noise等条件；torus可分离kernel的支持/指数限制也不能推广成任意fabric图的保证。这里物理距离是索引而非温度或米数，logical是旧Titan机柜级folded-torus抽象；两个场独立、条件样本和删失机制均是模型前提，不由“散热/调度”名称识别真实原因。原v1的column环长及raw-time/log-time似然口径未闭，不能静默修公式后发布原posterior参数、Bayes factor或设备故障概率；模型内偏好也不等独立预测、提前检出或迁移效用。OTB单故障类型/竞争DBE右删失的历史数据与同kernel模拟只支持该结构接口，不授现代LLM集群泛化或自动驱逐。原logs/拓扑inventory、两映射与kernel、prior/全部拟合诊断和敏感性、独立真实预测核验均付费；设备、拓扑、删失支持或模型验证失配时，保留原始telemetry与明确unknown，回到独立故障调查及已验health策略，不让相关模型代health owner提交迁移或设备安全结论。
<!-- source-family:SF-2025-ARXIV-2509-05444 -->

### 缓存探针必须绑定可比较的前缀

客户端 prompt-cache 探针还要先定义什么本来可以命中。把不可复用的新尾部也放进分母，或把客户端改写的 prefix 当作原请求，会把正常差异误报成服务端 reuse 失败。可以在同步复制消息时一起捕获 revision，消费探针时再检查 revision、model namespace 与 tool/system 身份，并以父请求的已知 usage 建立可比较基线；缺少父请求数据应记 unknown，而不是零命中。只截去尾部、仍保留严格前缀的 undo，不必机械丢弃基线。

[Kimi 的受限实现](https://github.com/MoonshotAI/kimi-code/pull/4179)支持这种诊断分账，不认证真正的服务端 miss：tool/system 相同仍不保证完整序列化或 thinking 设置相同，从流式结束计的 gap 也不等于 cache 写入年龄，长输出会系统性低估这一间隔。快照、身份核验、比较与重放均有成本；身份不足时保留 provider 的实际 usage 和受控重放，把失配交给诊断，不以客户端 probe 签发缓存有效性、输出质量或端到端收益。作者定向测试未在本项目复现。<!-- source-family:SF-2026-GITHUB-KIMI-CODE-PR4179 -->

## Rate、Errors、Duration 与 Saturation

服务侧可用 RED：Rate、Errors、Duration；资源侧可用 USE：Utilization、Saturation、Errors。LLM 需要再加状态信号：

- request/token rate 与 workload distribution；
- TTFT/TPOT 的 p50/p95/p99；
- active/pending requests；
- KV allocation、reuse、eviction、offload；
- Prefill/Decode work 与 batch occupancy；
- admission reject/preemption；
- model/adapter/revision identity。

指标必须带单位、类型和 workload conditions。`tokens/s` 未说明 input/output mix、模型、硬件与 SLO 时没有可比性。

把指标交给学习模型时，标准化feature也不能覆盖原量纲与时钟：同形的局部波动在不同绝对scale、业务活动和采集条件下，可能分别是正常burst与故障提案；原值、单位、变换参数及时间对齐应保为可回读证据。[TelecomTS的受限数据接口](https://arxiv.org/html/2510.06063v1#S3)另区分真实受控注入与按KPI规则合成的异常，后者的类型标签和生成ticket不等生产根因或执行过的修复。异常已知人口的分段高分也不替全流量下的检测precision，平稳段主导的forecast均值可能漏掉峰时失败。不同backbone的scale-aware收益不是绝对scale唯一因果证明，单位/原始支持仍须独立回归。全部采集/同步、量纲和synthetic/专家标签、模型训练/推理及独立incident核验均付费；时钟、标注或支持不合时，保原序列/单位、可信注入记录与传统阈值/人工调查，不由模型告警或synthetic rootcause批准生产诊断、自动修复或系统健康保证。
<!-- source-family:SF-2025-ARXIV-2510-06063 -->

这里的 `Errors` 必须声明语义。`transport_error_rate` 可以由状态码、timeout、OOM 和 dependency failure 直接聚合；`contract_failure_rate` 可以来自 schema validator 或 tool protocol；但 hallucination、instruction failure 与 business outcome 通常需要第 66 章定义的 scorer、抽样和延迟标签。一个请求可以同时是 `runtime_success = true` 和 `quality_success = false`。

Monitoring 可以把已经校准的 evaluation results 聚合为时间序列，用于观察 slice drift、burn rate 和触发调查；它不能从 `HTTP 200`、低 latency 或 token 正常结束自动推导内容正确。否则 dashboard 会把“系统稳定地产生错误答案”显示成健康。

### 从 Error Counter 到 Layer × Detectability Failure Coordinate

按 transport status、timeout、OOM 和 dependency error 统计失败，在请求语义与 transport outcome 高度一致时最直接；但多 provider gateway、流式协议、tool call 和 session failover 把“成功返回”与“状态连续”拆开了。一个请求可能得到 `2xx`、完整结束 SSE stream，却已经发生 tool index collision、跨 provider state 丢失或 retry storm。此时继续把 Errors 定义成单个 counter，会让系统只看见容易检测的症状，看不见 silent contract failure。

更可维护的做法不是不断追加 error code，而是给每个 failure evidence 同时记录两个坐标：

```text
origin layer: client / gateway / provider adapter / model runtime / dependency / session state
detectability: explicit signal / invariant violation / cross-signal correlation / silent semantic failure
```

一次 incident 随后沿同一 evidence object 连接 `symptom → suspected root cause → detection signal → reproduction → recovery`。origin layer 决定谁拥有修复，detectability 决定需要 metrics、trace、schema validator、fault injection 还是第 66 章的 quality evaluator。这样 `runtime_success = true` 与 `contract_success = false` 可以同时成立，也不会把质量失败伪装成 transport error。

这条路线的代价是 failure schema、跨层 correlation 和复现 harness 都需要版本化维护；taxonomy 也永远可能漏掉未知组合。因此它不能替代 SLO、trace sampling、canary 与 incident investigation。系统规模小、协议单一时，RED 指标仍是合理起点；只有 silent failure 已影响恢复责任或 error budget 时，才值得承担二维分类与复现成本。

诊断者会调用工具改变可见信息时，故障真值还须与当次环境状态配对，而不只给整条trajectory一个成功标签：将incident分为是否检测到异常、定位到哪个设备/组件、原因是否吻合，并为每次网络工具调用保存拓扑、注入事件与实际输入输出快照。[受限网络仿真诊断](https://arxiv.org/html/2512.16381v1)用这条接口区分检测强而定位/根因弱的情况，低tool-error率不等语义诊断正确，更多节点也会使结果退步。可配置故障数不是全部已测人口，900条轨迹来自有限拓扑、150种场景与所选Agent/model；VM中的延迟/资源注入不认证真实高速网络，诊断正确亦未授权或验证修复。拓扑/注入版本、检测/定位/原因标签、工具权限与调用时点应共同留档，支付仿真、标签制备、全部模型/工具与独立复现实验费用。真实环境漂移、状态快照缺失或原因不能独核时，保明确suspected/Unknown、原telemetry/trace和人工调查，不由高告警检出或一次正确解释批准自动缓解、网络健康与生产恢复。<!-- source-family:SF-2025-ARXIV-2512-16381 -->

### 从 Thread State 下钻到带资源身份的依赖图

线程在 runnable、blocked 或 I/O wait 中的时间占比只能说明“停在哪里”，不能说明“被谁阻塞”。诊断可以从 request entry thread 反向追踪 futex、pipe、socket、VFS 与 block-I/O，并把每条边绑定实际 backing resource，形成 contention propagation graph。收益是把症状连接到锁、磁盘或远端服务，代价是 eBPF/内核版本依赖、图开销和 entry propagation 假设；无法稳定识别入口或 GPU collective 时，传统 profile 仍是 fallback。作者结果只覆盖单机 Linux 与披露应用，不能外推到所有容器、kernel 或训练拓扑。

<!-- source-family:SF-2026-ARXIV-2605-25298 -->

## 平均值为什么危险

对于延迟分布：

```text
mean = sum(x_i) / N
```

均值可以被大量短请求掩盖，无法描述少量严重超时。分位数更接近 tail，但不能对不同实例的预计算 quantiles 直接求平均。

例如一个实例只有1个100ms请求，另一个有99个10ms请求：全体均值为10.9ms，两个实例均值的简单平均却是55ms。分位数还会丢掉更多人口信息，不能靠为实例p99加权恢复全局p99。应先合并具有一致边界的bucket计数，再从累计人口估计分位数；bucket过宽时只能定位一个区间，不能伪造精确tail。

Histogram 记录 bucket/count/sum，可在聚合后估计 quantile；Summary 通常在 client 端计算 quantiles，跨实例不易聚合。具体选择要结合精度、成本和 backend 支持。

把分支调用的直方图合起来，能估计一次调用的延迟分布，但用户发起的一条请求可能要等多次调用。假设一次检索同时查 100 个分片，必须等齐结果，暂不计合并开销。每个分片在同一截止时间前返回的概率都是 99%。若各自独立，请求按时完成就要同时满足 100 个条件，超时概率是 `1 − 0.99¹⁰⁰ ≈ 63.4%`。若每次慢都来自一次让所有分片同步停顿的事件，各支仍各有 1% 的超时率，整条请求的超时率却只有 1%。

[The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) 提出了这种规模放大局部延迟的问题。上面是两种假设，不是对线上相关性的估计。若把 100 个分片换成结果可互换的副本，任一合格结果返回即可，超时就要求全部慢；独立时概率变成 `0.01¹⁰⁰`，同时停顿时仍是 1%。分片各持有不同数据时，不能这样改等待条件而仍声称结果完整。

所以要在请求边界直接统计达标率。想知道哪几支一起慢、调用方实际等了谁，去看[第69章的关键路径](69-trace.md#从总延迟到-critical-path)，不必把每个请求的身份都塞进指标标签。

## Cardinality 是资源预算

Metric system 为每组 label values 维护 time series。若把 `request_id`、`user_id` 或原始 prompt 放入 labels：

```text
series_count
≈ product(cardinality of each label dimension)
```

存储、内存和 query cost 会迅速失控。只有确需关联且获准的高基数字段才在最小化后进入 logs/traces，metrics 只保留可聚合维度，如 tenant class、model revision、status/reason。OpenTelemetry 当前 metrics SDK 还定义 cardinality limit 与 overflow behavior，说明该约束已进入 instrumentation contract。

## 隐私约束会改变可观测性的数据平面

传统 telemetry 默认后端能看见每条原始事件，再在查询时聚合。对跨设备或高敏数据，这个
前提本身可能不可接受。演进路径可以写成：

```text
central raw-event collection
→ client-side minimization / redaction
→ secure aggregation
→ attested zero-trust aggregation
→ only policy-approved aggregates leave the boundary
```

这不是给现有 dashboard 增加一个加密开关，而是改变 **谁拥有原始状态**。在 secure
aggregation 与受 attestation 约束的执行环境中，单条输入不应被后端重建，查询者只得到满足
阈值和策略的聚合结果。收益是降低平台对中央服务和运维人员的信任；代价是 ad-hoc query、
单请求 debugging、低频 slice 和数据纠错能力受限，密钥、证明、dropout 与查询预算又成为
新的控制面状态。

这类机制与 redaction 是 `Layering / Dependency`，不是替代关系：入口过滤减少敏感字段，
聚合协议限制后端能恢复什么，retention 与 access policy 再约束聚合物。Google 2026 年
Zero-Trust Aggregation 是这一设计分支的官方案例，但其安全结论只在声明的密码学协议、
TEE/attestation、客户端和查询威胁模型下成立。

若还不知道该为哪些使用模式设指标，固定 taxonomy 虽然易计数、易审计，却看不见未定义的主题；把每条原始会话直接交给分析者又放宽了信任边界。[Clio 的受限实现](https://www.anthropic.com/research/clio)在受限处理域内从样本抽取主题等属性，按语义聚类，再生成群组摘要。只有达到独立账户与会话数量门槛、并经隐私筛查的聚合描述才交给普通分析者；原始记录仍由受管环境处理，特定授权人员可按制度回读，聚类结果不直接触发处置。

这条路径用固定计数器没有的语义探索能力交换可见性与可重复性：主题遗漏、错误合并、模型摘要与样本偏置都会改变观察，抑制小群组也会隐藏低频故障。合成语料和抽样隐私审计只能验证受测观察路径，不证明未知主题的召回、匿名性或差分隐私。保留样本口径、聚类版本、摘要审核和访问成本；稀有事故仍需独立的受控日志或专用指标。若发布的指标需要可计算的隐私预算，就须换到下面的明确定义发布机制，不能用语义阈值代签。<!-- source-family:SF-2024-ARXIV-2412-13678 -->

### Differential Privacy 必须覆盖事件发布与告警语义

只对存储后的 dashboard 数值加噪，在离线报表、固定查询和单次发布时容易理解；runtime monitor 会持续观察事件、
维护 temporal state，并在条件满足时选择是否发出 alert。事件何时被释放、规则被评估多少次、哪些窗口共享个体数据，
都会共同消耗 privacy budget。若 instrumentation、budget accountant 和 alert engine 各自计算，单次输出看似合规，
组合后的时序发布仍可能泄露信息。

因此 DP monitoring 的最小合同需要把 output-stream 依赖与发布串成同一状态机：specification analysis 根据时间依赖
识别 event-level adjacency 与 sensitivity，privacy barrier 决定在哪里注入噪声，tree-based aggregation 与 composition
记录跨时间预算。告警若消费这些输出，只能作为后处理，并另行校准噪声下的 false positive、false negative 与
abstention；论文并未证明任意 alert policy 的正确性。

```text
protected event identity + temporal specification
→ event-level adjacency and sensitivity
→ privacy barrier + calibrated noisy output stream
→ tree aggregation / composition accounting
→ downstream alert or analysis as post-processing
```

它获得持续监控下可审计的隐私边界，却会降低稀有故障可见性并增加预算枯竭、时间相关性假设、噪声累积和告警校准
成本。需要逐事件 debugging、低频安全事故调查或 threat model 不允许聚合时，应在受控权限下保留原始证据通道，
而不是把 DP 告警当作唯一真值。现有 exact-v1 只证明其声明的 stream-based monitoring specifications，不证明任意
telemetry、攻击模型或生产 SLO 下均可用。

<!-- source-family:SF-DP-RUNTIME-MONITORING -->

## SLO 与 Error Budget

SLO 应说明事件、有效请求、目标和窗口。例如：

```text
SLI = requests meeting success, TTFT and TPOT conditions
      / eligible requests

error_budget = 1 - SLO_target
```

沿用[第42章的计量口径](../part-05-inference-system/42-what-happens-during-inference.md#throughput-与-goodput)，先报窗口内每秒完成多少个满足 SLO 的请求；若比较不同 GPU 预算，再报达标请求数除以该窗口投入的 GPU·秒。两者都不替代质量、安全和成本指标，但能识别吞吐升高、达标交付却变少的情形。

Alert 应指向可执行动作。单个瞬时阈值容易抖动；多窗口 burn-rate 更适合判断 error budget 是否快速消耗。

以同一合资格人口的99.9%请求达标目标为例，允许失败比例是0.1%；某窗口实际失败1%时，burn rate为10，而不是“只差0.9个百分点所以问题不大”。如果后续保持相同流量和失败率，预算会按允许速率的10倍消耗；短窗负责及时发现，长窗检查持续性，低流量时还需看实际样本量。这是比例解释，不是所有部署共用的告警阈值。

把这个算例放回 R2 小流量发布。若同一窗口有 `100` 个合资格请求被分配给灰度，其中一个在到达模型前超时、其余 99 个实际在 R2 执行并满足 SLO，端到端达标率是 `99/100`，不是按模型执行记录算出的 `99/99`。前者衡量灰度路径，后者只能说明已触达 R2 的请求；单凭这次超时不能归因于模型。若 R2 指标整段缺失，应记为观测缺口，不能把「没有告警」当零超时。[第 73 章](73-production-best-practice.md#progressive-delivery)用这两种口径决定是否放量；这里先看[监测自身造成的观测缺口](#monitoring-也会改变系统)和[小结](#小结)。

## Monitoring 也会改变系统

高频 scrape、过细 histogram、昂贵 GPU exporter 和大量 labels 都有成本。控制环消费 metrics 时还要考虑：

- freshness 与 scrape delay；
- aggregation window；
- missing data；
- counter reset；
- autoscaling feedback oscillation。

缺指标与“指标为零”必须区分，否则 exporter 故障会被解释成负载消失。

监测调用若和被监测进度占用同一条关键路径，还可能制造它本来要抓的故障。比如 [Ray Data 的挂起检测](https://github.com/ray-project/ray/pull/61895)曾在调度循环里同步访问 State API；一旦这次查询阻塞，调度推进本身就会停下来。补丁版先在默认配置中停用检测器，并未交付新的非阻塞实现。在该检测器停用时，“没有挂起告警”不能说明流水线没有挂起。采样足够便宜时，简单同步取数仍容易验证；如果它要跨服务等待，应考虑独立进程或异步采样、明确超时和样本过期，并用独立的执行进度信号核对，避免让诊断占住调度器。<!-- source-family:SF-2026-RAY-2-54-1 -->

把分析移出 hot path 还不够：监测的反馈方式也会改变被监测的训练人口。直接扣除触发告警样本的 reward，可能教模型隐藏可见证据；同步等待调查又可能让较慢的样本处于调度劣势。[一种已披露的训练监测设计](https://openai.com/index/how-we-detect-frontier-model-misalignment/)因此异步调查，不因单样本触警而改 reward 或删除该样本。严重事件仍可触发[run 级暂停或回退](./72-security.md#safety-evaluation-的单位是-run不只是-prompt)，所以这不是消除了所有隐匿激励；调查、保留、重放与响应也仍消耗资源。无可靠隔离或及时响应时，应缩小运行范围或暂停，而不是为了保留研究可见性放任危险动作。<!-- source-family:SF-2026-OPENAI-MISALIGNMENT-MONITORING -->

分层筛查也须分别声明观察面与响应权：同窗 reviewer 只能看到当时的上下文或摘要，跨窗调查依赖完整记录，外部 telemetry 又是另一份证据。抽检未标记流量有助于发现盲区，却不证明未知总体漏检率；覆盖某类请求也不等于告警已送达、有人值守或能够中断后续请求。厂商当前披露仍有 paging 关闭和 conversation tracking 限制，[独立红队的本窗状态更新](https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/)也未复验后续整改；不能把旧系统测试或已知事件回放变成新系统安全保证。记录 sensor、实际检查、升级与处置各自的版本和覆盖，缺证时保留未知及独立人工核查，不以“已接入监测”批准放行。

## 专用 Sensor：先固定观察对象，再解释分数

请求级指标不能直接暴露模型身份、内部表示或风险状态时，才需要下面的专用观察面。固定probe、文本、activation和水印分别测不同对象；它们可以互补，但没有一个分数天然拥有发布或安全裁决权。

<!-- daily-20260621:platform-monitoring:start -->
### Context generator 是 pre-failure sensor identity 的一部分

固定 probe 的作用是让不同观测时点先回答同一组问题，而不是用不断变化的用户请求直接比较模型。一个受限 agent identity monitor 分别统计首 token 与短前缀的经验分布，再用 `sqrt(JSD)` 衡量分布差异；同一 probe 在有/无身份设定下的距离测 conditioning effect，不同 probe 之间的距离则描述响应空间的结构，两者不能混作同一个漂移量。[该研究](https://arxiv.org/html/2606.21843v1#S5)再以 magnitude 汇总距离结构、以 magnitude homology 检查路径中能否出现满足距离可加关系的中间点；这是一条几何诊断分支，不把“身份”变成内部状态真值，也不能仅凭一个汇总量恢复所有形状变化。

但距离变化首先可能来自测试本身：该研究换用 diverse padding 后，原 repetitive-padding 下的收缩没有重现，因而原 drift trajectory 不能归因为 Context 长度导致的真实身份漂移。Context generator、probe、采样和参考分布都属于 sensor identity；换了一种填充方式，就是换了部分测量条件，必须重新比较，而不能直接沿用旧告警阈值。

怎样判断该查模型还是查探针？先在相同上下文长度下固定模型、身份设定、问题和采样，只换填充材料；再固定各自的生成方式，分别比较长短输入。若收缩只跟着重复填充走，先停用这条长度告警，保留直接任务表现和失败记录。若问题集或参考分布也已更换，应在共同样本上并行采一段新旧基线；无法配对就从新基线起报，不把曲线接成一次退化。这样的对照要多付采样成本，且只能排查测量混杂。原研究是作者自评、单模型单 agent、单日采集且无 reconstitution control，尚未证明能预警真实的纵向漂移。

<!-- daily-20260621:platform-monitoring:end -->

只有输出 token 可见、却缺少可靠 provider revision 时，还可把 sensor 分成初始化与检测。初始化在低温下重复采样 first token，筛出会产生多个 token 的边界 prompt，另采 reference 分布；检测再用这些固定 prompt 比较经验 support 或 TV 分数。它把预算放在输出决策边界附近，而不要求整段 response。prompt、temperature、端点、reference 样本与检测规则都是 sensor identity；有限非退化 support 的理论与实际连续 TV 的 ROC 是不同证据，不能合并成任意更新必被检出的保证。<!-- source-family:SF-2026-ARXIV-2602-11083 -->

[有限 API 与受控小变化结果](https://arxiv.org/html/2602.11083v1)只支持这一告警分支。provider 的 T=0 实现不必等于低温极限，隐藏 reasoning 或空输出会使 first-token sensor 不可用，prompt 初始化和 reference 也有费用；token 变化可能来自 system prompt、routing 或硬件/负载，而非唯一的权重变化，未告警同样不证明模型没变。输出不可观测、reference 漂移或误报无法校准时，保留显式版本/changelog 证据与常规任务 canary，把变化告警交给诊断和 evaluation，不由 monitor 认证底层身份或质量。

内部可观测时，还可把 circuit 相对参考输入的边排序或权重变化作为质量漂移 proxy，而不是把 activation 看成真实能力。跨模型的浅/深层 divergence 与固定模型相对 ID circuit 的 structural similarity 是两个不同 sensor，不能共享一个适用性声明。[ViT 的受限测量](https://arxiv.org/html/2604.08192v1)中，固定模型 CSS 的 threshold 由39个有 gold 结果的 corruption surrogate 校准；目标切片不再读 label，并不意味着整条方法无标签或无需目标分布假设。Circuit discovery、近似 edge attribution、参考数据与校准本身都有费用，CSS 与准确率相关也不解释内部因果或内在 truth；revision、输入域或阈值失配时，应退回带标签 canary 和独立 evaluation，监控只报变化及校准边界，不直接认证 release 质量。<!-- source-family:SF-2026-ARXIV-2604-08192 -->

如果生产模型在请求之间还会在线适配，监控对象就是一路变化的模型，而不是每次拿最新模型重评整段历史。等一批人工标签最直接，但可能来不及发现退化；每批用同一个代理阈值反复告警，又不能把单次误报水平当整段运行的保证。[受限的序贯监测方案](https://arxiv.org/html/2507.08721v1#S3)用带标签的源域样本估计源风险上界和代理的错标基线，再从各时点实际模型的代理信号构造运行风险下界。下界超过源上界加允许增量时发出告警；要引用零假设下任一时点误报的控制，必须让目标流每个前缀的平均代理错阳性联合概率，不超过源域错阳性联合概率加上该前缀的平均代理漏阳性联合概率。告警规则本身不能验证这个条件。

没有即时目标标签不等于可以免验代理。分类头适配可能压窄模型置信度的分布，即使实际风险已升，代理下界仍太松而未告警；原文针对 ImageNet-C 高强度噪声的 T3A/STAD 分支，换原型距离后改善，但不支持任意模型或流量。监控应记录模型版本、代理与源域校准，保留到达的目标标签做抽验，并分报漏判、告警延迟和采样成本。假设不再可信时退回带标签 canary 和原版本；未触发只表示未越过这条证据阈值，不证明模型未退化。<!-- source-family:SF-2025-ARXIV-2507-08721 -->

白盒 monitor 随 model 换代时，还可能先更换输入坐标，而不是每次用 target 标签重训 probe：固定一组带 identity/order 的 anchor prompts，让每个 model 各自编码它们，把待测 activation 写成到这些 anchors 的 angular-distance profile，再交冻结的 source reader。一个[有限 global-anchoring 分支](https://arxiv.org/html/2610.28366v1#S3)先拼接全部 block 的 residual，再算固定维度的 anchor 坐标，避开 native 宽度、basis 和对应层选择；这仍需要 target 的 anchor setup 与完整白盒 activation，source 标签、选择和 normalization 也没有消失。换模型的接口兼容是经验可检验条件，不是任意 layer 缩放或 prompt 变化下的不变量。

应分别验原 model 可读性、跨 model 判别与实际告警阈值：有限平均 AUROC 保留会掩盖个别 target 近 chance，而 target 专门训练的 probe 仍很强，故迁移失败不能解释成该性质不存在；Guard 标签蒸馏也不成为真实安全 gold。AUROC 与用 target ROC 评价的 10% FPR recall，不证明部署可无标签沿用同一 threshold；更新实验还只覆盖小规模 refusal-SFT/量化，重编码 anchors 并非总能改善。Anchor/position 与 model 版本、source reader/scaler 和适用数据范围须一同验收，采集全部层/生成 tokens、cache/I-O 与所有判分均付费；迁移、误报或完整预算不支持时，保留原 model-specific probe、带真实标签 canary 和独立行为 evaluation，不由可移植读数签发 release 质量、低 FPR 或执行安全。<!-- source-family:SF-2026-ARXIV-2610-28366 -->

有些 runtime 已经为 speculative decoding 训练了 MTP/draft head。与其另跑完整 guard model，一条受限分支可把 draft hidden states 送入轻量 context-aware probe，使同一 speculative work 同时产生 token proposal 与风险信号。这样降低边际监控成本，却让 sensor quality 依赖 draft 的训练预算、层选择和当前 model revision；它仍不拥有阻断或输出 commit 权。没有原生 draft head、风险分布漂移或 probe 置信不足时，应回退独立 guard/evaluator。`arXiv:2608.28099v1` 只证明其受测 MTP 架构与分类任务中的准确率—成本关系，不证明近零成本、开放攻击覆盖或生产安全保证。

<!-- source-family:SF-2026-ARXIV-2608-28099 -->

若原生激活不能直接表达待监测任务，还可把已产生的对话重排为文本、附上任务提示，对同一模型另做一次forward，再在所得激活上拟合或读取probe；这不是复用policy原请求的hidden state，而是另一个有template、model和任务身份的观测调用。任务只在suffix出现时，各类别可共享重排后长prefix的一次forward，再分别计算suffix；任务进入prefix后，早层表示已随类别改变，不能沿用同一份共享费用。选择raw probe、SAE特征或prompted读出时，应同时比较目标标签数量、离线表示训练和额外推理预算，SAE未用目标标签不等上游训练免费。[受限activation-monitor对照](https://arxiv.org/html/2504.20271v1#S3)只支持所测模型与人口下的选择，SAE的分布外表现和组合收益并非一致改善；原请求激活与重排调用必须分别校准、记录捕获和特征处理费用。调用预算不足、模板或风险人口漂移时，保留原生probe、独立带标签evaluator与原monitor配对，不由内部可读或低风险score授予安全放行。<!-- source-family:SF-2025-ARXIV-2504-20271 -->

### 输出 Watermark 与 Hidden State 都只是受限 Sensor

<!-- semantic-body-binding:SF-WATERMARKING-SHOULD-BE-TREATED-AS-A-MONITORING-PRIMITIVE:start -->
Watermark 不只回答单条输出是否命中；观察者可以跨输出、key 和时间聚合信号，形成 entity-level attribution。因此
watermark identity、key scope、observer capability、aggregation window 与 false-positive budget 必须进入 monitoring
contract，并接受隐私与滥用审查。它提供来源线索，不证明内容真实性或唯一作者；高隐私场景可能选择更短窗口、轮换
key 或不部署。多 key 实验只支持该观察面存在，不给出任意部署的识别率。
<!-- semantic-body-binding:SF-WATERMARKING-SHOULD-BE-TREATED-AS-A-MONITORING-PRIMITIVE:end -->

<!-- semantic-body-binding:SF-AERIC-ANTICIPATORY-HIDDEN-STATE-MONITORING-FOR-IMPLICIT-HARMFUL-DIALOGUE:start -->
只在文本生成后分类会错过逐步形成的隐式危害；same-pass monitor 可以读取普通 decode 已产生的 hidden state，利用
时间聚合提前产生 hazard signal，而不再调用 base model。它降低额外 forward cost，却依赖 white-box access、layer/
model revision 和阈值校准，也可能在 domain shift 下误报。EMA 或 probe 只触发 defer、review 或 stop proposal，最终
authority 仍属于独立 policy；无法取得内部状态时回退 output/trajectory monitor。
<!-- semantic-body-binding:SF-AERIC-ANTICIPATORY-HIDDEN-STATE-MONITORING-FOR-IMPLICIT-HARMFUL-DIALOGUE:end -->

当一个hazard分数不足以说明“读出了哪些约束”时，还可把生成位置的activation window投影成soft prefix，再由共享base weights的LoRA interpreter解码多条instruction报告。[PRISM的受限分支](https://arxiv.org/html/2606.09563v1#S4)不向reporter传原prompt或自然语言probe，但仍要额外前向和自回归生成，并非上面的same-pass scalar监测。报告须分别测reference覆盖、unsupported bullets和安全相关子集，不能用低幻增或总体覆盖替代关键约束找回；prompt/response支持的合理解释也不证明该指令实际因果驱动了动作。其单checkpoint、固定layer/window和oracle/judge标签只支持受控set-retrieval，未验证任意长trajectory或真实intent。Activation capture、projection/adapter训练、报告生成及独立校准均付费；模型/窗口、标签或费用失配时，保原hazard/output sensor与人工调查，reporter只提可复查候选，不能直接触发权限变更。<!-- source-family:SF-2026-ARXIV-2606-09563 -->

### Model-internal Sensor 必须从 Inference Hot Path 解耦

内部观测有两种不同费用：训练诊断要额外求导或维护表示快照；推理诊断要捕获运行中的tensor并安排分析。先看训练侧信号能测什么，再看推理侧如何隔离采集与消费，不能把“复用已有状态”读成没有额外资源成本。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25674:start -->
训练侧也需要比 loss/gradient norm 更细的健康信号。一个受限 sensor 用一次全参数 Hessian-vector product 配合 Hutchinson probes，无偏估计每层 Hessian trace；存在 weight sharing 时，必须先按 layer 装配目标 Hessian 再求导，否则共享参数会被重复或错误归属。Probe 数和 mini-batch 重采样共同决定随机投影方差与数据噪声，曲率读数只能触发诊断，不能直接拥有停训权。

HVP、多个 probes 与重采样增加训练开销，probe 方差、batch noise 或 shared-weight 处理错误还会伪造异常。估计不稳时应增加 probes、转离线高精度审计，或回退 loss/gradient norm 和人工判断。作者规模与 memorisation setting 只证明所测 detector，不构成大模型训练的通用阈值。

这里不必先形成整个Hessian：取满足`E[zzᵀ]=I`的随机向量，`E[zᵀHz]=tr(H)`；一次HVP给出`Hz`，再做内积即可得到一个估计样本。更多probe降低随机投影噪声，但数据batch本身的噪声仍在，因此“无偏”不等于单次读数可靠，也不把曲率变化变成训练失败真值。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25674:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-24119:start -->
撤销把 denoising top-1 concentration 当 PEFT collapse alarm 的旧路径；monitor 改读 max LoRA gradient norm，并由每个 DLM family 的 held-out calibration 拥有告警阈值。

原理在于信号是否还有区分力：若优化前argmax已集中在少数token，稳定与不稳定的短程LoRA运行都会触发同一集中度规则，告警就没有筛查价值。[该受限对照](https://arxiv.org/html/2606.24119v1#S4)转而记录LoRA参数的裁剪前梯度范数及早期窗口最大值，在同一family内用训练侧选阈值、held-out运行检验高最终loss的提名能力。高loss提名不等于已经collapse，阈值也不能跨family直接复制；denoising集中度作为生成诊断仍可保留，但不能兼任未经校准的训练报警器。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-24119:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-28116:start -->
从 attention/router 的故障机理导出 pre-loss training-instability sensors，而非等待 loss collapse。

一个[机制驱动分支](https://arxiv.org/html/2606.28116v1#S3)观察两个参数快照间的更新，而非只读含初始化背景的原权重：低精度误差若沿相近方向持续积累，更新的奇异值能量可能集中，谱熵因而提供早于总体loss的异常线索。Router侧则同时看选择轴的相似/条件化和完整softmax熵，避免仅用离散top-k计数遗漏变化。它们依赖窗口、模型与注错条件，不保证任意训练故障都先出现同一种信号；保存loss、梯度和任务canary，异常只触发定点诊断。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-28116:end -->

表示变化还可由增量拓扑提出诊断信号：在固定邻域尺度下，只刷新位移最大的部分点及邻接星，局部修复Morse matching并重新约化受影响列，结合critical-cell churn、cycle fragility与touched-column footprint构成监测量。精确Betti只针对这份edited complex，不保证等于每轮全量重建的当前embedding图；footprint也只是更新工作量代理，不是最坏时延证书。[受限训练对照](https://arxiv.org/html/2604.26984v1#S4)的语言实验是BERT/SBERT/MiniLM的STS-B、30epochs/3seeds，部分BERT设定的预警方向不稳定，不能称LLM全域collapse detector或已证明可用干预避免退化。Embedding snapshots、邻域/匹配维护与阈值搜索仍付费；信号或费用失配时保留loss、任务canary、谱统计和离线重建核对，监测只触发诊断，不直接停训。<!-- source-family:SF-2026-ARXIV-2604-26984 -->

只采集请求级 metrics 成本最低，却看不到 activation、attention、router 或 hidden-state 异常；在每个 kernel 上同步
复制完整 tensor 最直接，又会让诊断本身改变 latency、显存与调度。内部可观测性因此需要从“是否插桩”演进为一条
受 policy 控制的数据路径。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11093:start -->
runtime 在选定 graph point 生成带 model/request/layer/tensor revision 的 capture descriptor，将 bounded tensor slice
或派生 statistic 先写入 GPU staging buffer，再异步搬到 CPU queue 供 probe 消费；admission policy 限制采样率、
bytes、保留期与敏感字段。Inference owner 只负责安全 capture point 和 buffer lifetime，Monitoring owner 负责 sensor
policy，probe 负责派生判断，Logging/Trace 保存 provenance；probe 不能回写执行状态或冒充模型 truth。

异步 staging 把多数分析移出 hot path，却仍会争用 GPU memory、copy engine、PCIe 与 host queue，并引入 dropped
sample、时序错位和敏感 activation 泄漏。队列过载、descriptor/version 不匹配或开销预算被突破时，应先降低采样、
退化为 aggregate，再关闭内部 capture，回到请求级 metrics 与按 incident 的离线 profiler。作者实验只覆盖公开的
模型、runtime 与 probes，不证明所有 tensor 或生产 tail 都能低开销采集。[受限证据：arXiv:2605.11093v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-11093:end -->

## Collective Telemetry：先聚合定位，再短时展开

训练 collective 的单次 event trace 最适合 forensic analysis，却会随 communicator、rank 和 operation 快速增长；
只观察 application throughput 又无法判断问题位于 compute、collective algorithm、protocol 还是 network path。
更可操作的演进是把两种证据分层：

```text
participant-local collective events
→ per-GPU / rank periodic aggregates by op, size bucket, algorithm and protocol
→ fleet dashboard and anomaly trigger
→ temporary verbose trace for the affected slice
```

Metrics owner 只保存低基数 aggregate；communicator/rank identity、GPU UUID、NCCL/plugin revision、dump interval
与 exporter freshness 必须可追溯到 Logging/Trace 的细粒度证据。聚合能降低存储和 dashboard 成本，却丢失单次
operation lineage；verbose 模式会迅速放大 cardinality 与 profiler overhead，只应按 incident window 开启。
Collective bandwidth 与网络异常同期出现只提供相关性，仍需结合 participant-local logs、network counters、
topology 和 application goodput 才能定位 root cause。NCCL Inspector 的 Prometheus mode 是这条机制的官方案例，
其“低开销”主张不能脱离 profiler-on/off、模型、拓扑、并发和 tail SLO contract 外推。

找到慢 rank 还不是找到根因。同步训练中，一个 GPU/NCCL 晚到可能起于 CPU 调度、NIC softirq、文件系统锁或数据摄取；只把异常归到最后显露等待的 collective，会把症状当原因。可从同一通信组的健康与异常 rank 建立时间对齐的差分，依次比较 GPU kernel、NCCL、CPU 与 OS 事件；各层只有在栈帧可正确 unwind、符号能按 binary Build-ID 对齐时才可用于归因。常驻轻量采样支持捕捉间歇问题，定点深采样和中心化符号解析补足证据，却增加内核/驱动兼容性、采样遗漏、存储与分析成本；跨层证据不足时仍应维持“待定位”，而不是由监控器自动修复作业。`arXiv:2603.29235v1` 的低开销与诊断时长只在作者披露的生产部署和单独 overhead 测试中成立，不是任意训练集群的保证。

<!-- source-family:SF-2026-ARXIV-2603-29235 -->

### 无法插桩时，网络流只能充当旁路传感器

显式 framework instrumentation 能直接携带 job、rank、phase 与 operation identity，因果边界最清楚；但托管框架、封闭镜像或遗留训练任务可能无法修改代码。此时交换机与 host 已有的 flow sequence 可以作为退化观测面：用时间、大小、方向和通信周期提出 job、parallelism 与 phase 的候选解释，再由 workload registry、拓扑和少量显式证据交叉确认。

<!-- semantic-body-binding:SF-2025-LLMPRISM:start -->
旁路 sensor 只拥有 observation proposal，不拥有 workload truth。共享流量、加密/聚合、拓扑变化、框架版本和数据并行规模都会改变 signature；分类结果必须携带 sensor revision、训练分布、置信区间与 unknown 状态。它以零代码侵入换取间接性和 drift 风险，适合发现隐藏任务或触发进一步诊断；需要精确 root cause、计费或发布判断时应回退显式 instrumentation。LLMPrism 的生产部署描述只证明其平台合同内的可行性，不能把作者识别率或时间误差外推到任意集群。
<!-- semantic-body-binding:SF-2025-LLMPRISM:end -->

### 条件化机制分支与共存边界

训练与服务会随时间改变，固定阈值因此还需要两个补充条件：参考人口可比较，告警节奏与实际动作节奏一致。下面依次讨论变点、长期老化与模型更新；每项证据的适用限制随机制保留，来源审阅记录另见章末。

分布变化也可以先通过一个学得的误差传感器提出，而不只对固定统计量设阈值：将surrogate相对误差窗口的多项统计与环境context编码成tokens，经全局/context-query attention读出候选变点，再交给优化器决定是否归档、检索与复用旧知识。[TRACE的受限在线优化分支](https://arxiv.org/html/2512.07082v1)把误差观察、检测提案与状态迁移分开；误差变大也可能来自目标近零、单位变化或surrogate自身失配，不是概念漂移真值，训练时知道环境label也不等线上有同样oracle。窗口/误差分母、采样与surrogate版本、context/label来源、阈值和archive策略应共同保存，分别验误漏报与迁移后的任务代价；聚类指标不能替真实用途质量。全部目标求值/拟合、统计与attention、旧知识检索/重优化和失败回归均费，不能将有限迁移收益全部归detector或当作无开销告警。支持、尺度或告警资格不足时，保固定统计/较窄窗口、原优化器与Unknown，由独立策略核验后决定重拟或迁移，不让学得的变点自动取得安全放行和事实更新权。

<!-- source-family:SF-2025-ARXIV-2512-07082 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-11916:start -->
#### Software Aging 需要长时、多观察面的 Release Campaign

分钟级压测适合验证峰值容量，却看不见 allocator、cache、queue 与连接状态在数小时或数天内累积的 software aging。Serving release 应在 host、device 与 client-perceived 三个观察面运行长时 campaign，保存 workload regime、版本与重启边界，并用考虑 autocorrelation 的统计方法区分持续泄漏、周期性 runtime 行为和输入分布变化。Monitor 只能报告趋势与变点；是否 drain、restart 或 rollback 仍由运维策略根据 SLO 与证据决定。

长时观测提高慢性故障可见性，却耗费资源并可能把负载漂移误判为 aging。作者方法只支持其受测 serving stack 与 campaign，不能给出通用告警斜率；观测窗口不足、版本改变或客户端信号缺失时，应保留 Unknown，并用隔离复现、heap/device profile 或 canary 对照确认。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-11916:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-11949:start -->
#### Shift Alarm 与安全放行权必须分离

已部署 safety classifier 的静态阈值在 reference distribution 稳定时简单有效；prompt、攻击策略与 reasoning budget 漂移后，同一 raw score 不再对应同一风险。Monitoring 应冻结 reference window 和 classifier revision，使用 sequential alarm 与 multiplicity control 检测 shift，并在告警后触发经过校准的 conformal abstention 或更强复核。Shift detector 只拥有升级提议，确定性 policy、人工或独立 verifier 才拥有放行/拒绝 authority。

在线适应缩短漂移暴露期，却新增 false alarm、延迟检测、标注滞后和覆盖假设失效。论文保证只属于其 exchangeability/校准条件和受测分类器；条件破坏、关键 action 或告警通道受攻击时，应回退保守拒绝、隔离执行或人工复核，而不是自动重设安全阈值。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-11949:end -->

单时点校准通过，并不表示把多个时点的证据连乘就能控制持续监控的虚警。即使每个时点的 p 值单独都服从均匀分布，它们仍可能携带同一份历史信息。[WATCH 的作者纠错](https://arxiv.org/html/2505.04608v6#S3.SS2)给出仅三个观察的反例；更正后的加权 conformal 结果要求，在原假设下给定既往观察的无序多重集后，下一观察不再依赖过去的排列顺序，还要求所用权重与该原假设下的 oracle 权重一致。属于其特定协变量漂移原假设的实验不因此失效；条件既不适用于任意漂移，也不是所有顺序检验的通用前提。线上无法核实这些条件时，保留逐时的诊断读数，或改用已在相应时序依赖下独立验收的告警规则；不要把边际校准充作任意时刻的虚警保证，更不能自动授权放行。<!-- source-family:SF-2025-ARXIV-2505-04608 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-14589:start -->
#### Silent Failure 必须保留可行动的外部回执

Long-lived Agent 的失败常被自然语言解释掩盖：environment quirk、assumption mismatch、error swallowing、看似合理的失败叙述和 operational omission 都可能让任务继续推进却没有交付真实 effect。监控链应把这些 failure class 映射到具体 stage、expected receipt 与 escalation owner，要求错误穿过组件边界后仍以可行动 evidence 到达人；“模型说已完成”不能关闭缺失的外部回执。

分类提高定位和告警路由，却依赖完整 trace 与可定义的 expected effect；未知故障会落入旧 taxonomy 之外。作者纵向案例不能证明各类故障的普遍发生率，因此低风险、确定性 workflow 仍可用固定断言，高副作用或证据缺失路径则必须停在 Unknown/needs-review，而不是生成补偿性 narrative。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-14589:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15980:start -->
#### Model Revision 必须触发 Activation Monitor 复验

Activation monitor 依赖模型内部表征，模型更新即使保持外部 benchmark，也可能让 sensor feature 与原标签关系失效。每个 model revision 因此应默认触发 monitor revalidation：先用版本差异和未标注流量预测 staleness，再把 label-free realignment 作为低成本候选，只有独立 labeled gate 通过才晋级；失败时回退旧模型/旧 monitor 配对或外部行为传感器。Monitor artifact 必须绑定 model、layer/hook、feature transform 与 calibration set。

自动 realignment 降低重标成本，却可能在真实风险一起漂移时维持虚假稳定；staleness predictor 也只是 sensor。作者评估不证明跨架构、跨任务修复，因此没有标签、hook 不兼容或 release 风险高时，应重训和重新校准，而不是继承旧阈值。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-15980:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19386:start -->
#### Wall-clock Decay 的校准必须绑定 Action Cadence

固定半衰期的累积告警在采样节奏稳定时容易校准；Agent 的工具执行、长推理或人工批准改变动作间隔后，同一事件序列中的衰减相对于事件注入量也会改变。wall-clock leaky accumulator 配合 level threshold，可能在快节奏下持续报警、慢节奏下几乎静默；这不等于真实风险已经改变，更不是同一 transition 的两个相位解释。Monitoring 应保存事件、elapsed time 与 calibration identity，并先选择统计量究竟按每次观测还是按经过时间更新。

改用 rising-edge trigger 与 hysteresis 可以压低重复 level 告警，但不因此恢复人类应干预的时刻或风险真值；sample-time CUSUM 在保持事件顺序而改变动作间隔时不变，也不表示两种时间语义可互换。该对照限论文给定20条轨迹、事件映射和参数，不能升级为任意监控器的普遍定理。部署节奏或事件映射变化时应重新校准，并保留外部风险证据与人工升级路径。[证据：精确v1 §§4、6、7、9、11](https://arxiv.org/html/2606.19386v1)；当前v2纠正live cadence来源为scriptable loop，不据旧hook描述或跨instrument相关性宣称因果验证。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-19386:end -->

## 从随机 Fault Injection 到可定位的 Accelerator Sensor

随机 bit flip 能快速验证“系统是否会坏”，却不保存 processing element 的结构身份，也不能区分错误发生在何处。对规则矩阵阵列，可用带代数结构的测试向量让输出 syndrome 保留 PE 行/列线索；单轮概率定位不确定时，再升级为比值型两轮检查，而不是把猜测直接交给 recovery controller。

这种 sensor 以额外测试执行、带宽和诊断延迟换更细 fault localization；它依赖算子、阵列映射与数值误差模型，不能把受控注错成功外推成现场故障覆盖率。结构不匹配、性能预算不足或 syndrome 不稳定时，仍需 checksum、冗余执行、checkpoint rollback 与人工硬件诊断。[受限证据：arXiv:2605.08594v1]

<!-- source-family:SF-2026-ARXIV-2605-08594 -->

### Fail-slow Detection 需要在线信号与离线资格复验分权

训练 job 内的 step time、collective latency 和 peer comparison 能低成本发现正在拖慢同步边界的节点，却容易把 workload phase、数据倾斜或短暂抖动误判为硬件故障。在线 monitor 应只拥有“提出 suspect”的权限；离线 node sweep 在隔离环境中复测计算、通信和设备健康，再由 cluster controller 决定 quarantine、return-to-service 或 replacement。

这条双路径缩短发现时间并降低无依据驱逐，但增加基线维护、复测容量和状态交接；在线漏报与离线环境不一致仍会造成错误结论。小规模或无同步放大的 workload 可继续使用简单阈值，证据冲突时保持节点隔离并升级人工诊断。exact-v1 只覆盖其披露训练集群、fail-slow 注入、false-positive 与监控开销，不证明所有硬件退化或生产故障分布都可被捕获。

<!-- source-family:SF-2026-ARXIV-2605-17879 -->

诊断规则的生产也可由模型辅助，但规则生成、现场隔离与资格复验仍须分权：先比较节点的空间peer与时间历史，让分析代码为故障假设提取特征，再用重复outlier与反思缩小suspect；隔离后性能恢复只支持该环境中的干预效果，不唯一识别物理root cause。另一条离线路径把行为相似而故障标注相反的历史实例交给规则生成器，经schema执行/repair、反复holdout不退才提交failure signature。[SIGMA的受限分支](https://arxiv.org/html/2512.13488v1#A2.SS2)补的是可执行监测规则如何产生，不让syntax通过或同一holdout反复改善代签未知故障召回。应保存telemetry/节点与作业阶段、规则和分析代码版本、历史标注与复测人口、隔离权限及效果回执，并另验误隔离、漏报和恢复副作用。原AI模块尚未在线部署，只offline辅助工程师；两例2048卡故障不证明全期生产SLO，平台多月EU/恢复改善也不能独归LLM，EU更非MFU。所有采集、LLM/代码执行、反复规则筛选、隔离备卡/回滚、人工诊断与独立完整训练回归均费；新phase、签名漂移或证据冲突时，保既有阈值、离线sweep与人工升级，不由自动生成代码批准自主生产隔离、唯一根因或净效率保证。<!-- source-family:SF-2025-ARXIV-2512-13488 -->

### Silent Data Corruption 需要真实 Fault Model

训练系统常用随机 bit flip 验证容错，因为它便宜且可重复；但真实 GPU silent corruption 与 operation type、数值位置和传播拓扑相关，均匀随机模型可能高估或低估保护效果。Monitoring 应把硬件错误指纹、受影响算子、跨 rank 传播和最终模型偏差连接起来，再据此设计校验、冗余与重算策略。更真实的 fault injection 提升证据质量，也增加硬件依赖与实验成本；无法取得现场故障分布时，应把随机注入明确标成 stress test，而非生产故障率或恢复能力的证明。[受限证据：arXiv:2605.04213v1]

<!-- source-family:SF-2026-ARXIV-2605-04213 -->

即使已有真实故障样本，训练损失相近也不能让监控结束。[真实设备对照 v1 §3–7、§9](https://arxiv.org/html/2502.12340v1#S3)在正常节点与因静默损坏下线的节点上使用可确定性执行的 XLA 路径，把同一计算的差异拆为子模块输出、一次优化器更新和一段训练的轨迹。局部扰动可以很小，最终仍可能走向不同权重、出现 loss 尖峰或造成下游预测分歧。因此在线 loss 和吞吐只能提出异常线索；定点诊断还需要在隔离环境中复测，以匹配输入和执行配置的健康节点为对照，并分别检查算子、更新及模型行为。对非确定性运行要先量化正常波动，不能简单套用逐位一致；下线样本不能估算全舰队故障率，复测也不能替代节点恢复资格或已受影响 checkpoint 的独立判断。<!-- source-family:SF-2025-ARXIV-2502-12340 -->

### 跨管理域网络需要可校验的 Ground Truth Loop

当校园、机房或合作方网络由不同管理域维护时，拓扑 inventory 很快失真，黑盒二层段也无法靠应用指标反推。监控面应先通过确定性的 L2 探测建立受版本控制的 ground truth，再用 integrity loop 比对观测与期望，只有通过 human-in-the-loop admission 的变更才进入正式拓扑。收益是让告警有可追责的资产身份，代价是探测权限、变更延迟和人工审核成本；单域且拓扑由控制器独占时，声明式 inventory 仍更简单。该案例证明闭环结构的价值，不保证某组探针适用于所有网络。

<!-- source-family:SF-2026-ARXIV-2605-24683 -->

## 从请求 Trace 演进到 Agent Trajectory

传统 serving observability 以 request、token 和 GPU kernel 为边界，因为一次请求通常就是一次可结算执行。Agent workload 改变了这个前提：一次任务会跨越多个模型调用、tool effect、sandbox lease 与环境观测，单个请求成功不能证明 trajectory 完成，token throughput 也无法解释工具等待、突发资源占用或 harness failure。

因此平台需要一个贯穿全过程的 trajectory identity。model intent、实际 tool payload、外部 effect、sandbox revision 与返回 observation 都应挂在同一条因果链上；request trace 仍负责局部性能，trajectory trace 才拥有任务级 continuity 与 recovery。代价是高基数、跨域时钟对齐和隐私面扩大，所以默认保留摘要 span，只在异常窗口展开原始证据。
<!-- source-family: arxiv:2607.29069v1; daily: 2026-08-03; semantic-body-binding: agent-trajectory-resource-observability -->

### Autonomy 不是一个纯模型指标

生产 Agent 的连续运行时长、tool-call 数、用户中断率和任务完成率可以形成 autonomy telemetry，
但这些观测共同受到模型能力、产品 UX、用户信任、任务分布、权限和 timeout policy 影响：

```text
observed autonomy
= model behavior
× task opportunity
× tool and permission surface
× user intervention policy
× product/runtime limits
```

因此，Anthropic 2026 年基于大规模产品交互的 autonomy measurement 更适合作为
`deployment-system observation`，不能被解释为模型固有的单一 autonomy level。session
长度和 tool calls 是 proxy；采样、单厂商流量、classifier 误差和产品变化都必须进入版本与
不确定性说明。若要用于 release decision，还需由第 66 章把这些在线观测与受控 task
evaluation、风险 slice 和业务 outcome 联合起来。

### 从单次 Query 指标到 Session-level Search Trajectory Sensor

单次 retrieval latency、document count 与 hit rate 适合观察 backend health，却看不见 Agent 是否反复查询、
持续缩窄、切换 facet，或把先前 evidence 带入下一步。Multi-step search 因此需要一个绑定 sessionization
规则的 trajectory view：

```text
timestamped query and retrieval parameters
→ versioned sessionization / continuity classifier
→ intent and reformulation labels
→ repetition / exploration / specialization distributions
→ evidence-traceability proxy across steps
→ budget, stop or investigation signal
```

例如可以统计新 query terms 有多少能在累计 retrieved evidence 中做 lexical trace。这个指标可解释、便宜，
却只说明字符串来源可能相关，不证明 Agent 理解、正确使用或引用了证据；repetition 也可能是合理 retry，
不是自动失败。Session cutoff、classifier/judge、retrieval replay corpus 和 tokenization 都必须版本化，原始
query/evidence 属于高敏高基数 trace，不能塞入 metrics labels。

这类 sensor 可为 repetition-aware stop、intent-adaptive retrieval budget 和 evaluation sampling 提供输入，
但不得独立驱动高风险终止或发布结论。单一 API/provider population、缺失 underlying agent identity、LLM
taxonomy 与 lexical proxy 都构成 selection/measurement boundary；日志去标识也不自动消除 sequence-level
隐私风险。固定 retrieval budget 在短任务、缺少可靠 classifier 或可预测性优先时仍是合理基线。

同样的原则也适用于 heterogeneous attention state。KV、latent cache、稀疏 selector 与 recurrent state 可能使用不同误差度量；不能把它们的平均值直接相加成一个“健康分”。每层 telemetry 必须携带 state identity、metric type 和证据等级，无法转换时就保持不可比较，组合风险继承最弱 tier。这样提高了 fail-closed 的概率，却避免 slot reuse 或 state mismatch 被均值掩盖。
<!-- source-family: arxiv:2608.05863v1; daily: 2026-08-07; semantic-body-binding: typed-attention-state-risk-ledger -->

### 长轨迹 Profiling 需要稳定的 Semantic Operation Stack

逐 span trace 能回看单次运行已记录的路径，单靠它不能重放执行，也难以跨 prompt、工具参数和重试方式聚合“规划、检索、验证、写入”等同类操作。Semantic profiler 可以把低层 events 映射为带版本的 operation stack，再按 operation、资源和失败点聚合；映射器只拥有归类 proposal，原始 trace、effect log 与 correctness evidence 仍是最终事实。<!-- source-family:SF-2026-ARXIV-2609-20301 -->

语义聚合改善跨 run diagnosis，却会因 taxonomy 漂移、嵌套操作和错误归类隐藏细节。作者评测只支持披露 agents、任务和 profiler；coverage 低、分类不确定或高风险 incident 时，应回到原始 spans/logs 和工具 side effects，不以聚合标签替代因果调查。

## Monitor 也需要独立的 Red-team Loop

### 被观测者会适应 Monitor，固定暴露策略会产生共同盲区

直接把完整推理轨迹暴露给单一 monitor，在开发期容易定位问题；一旦生成模型知道告警边界，可能通过压缩、改写或把危险意图分散到多步来规避检测。防御需要把 exposure policy、monitor identity 与外部行为信号显式版本化，并用异构监测器检查共同失败：

```text
trajectory + tool/environment signals
→ versioned exposure views
→ heterogeneous monitors
→ correlation and disagreement audit
→ independent stop / escalation policy
```

多 monitor 可以降低单点盲区，却不能把相关模型的同源偏差当作独立证据；更多暴露还会增加隐私、计算和攻击面。低风险、行为可由确定性规则完全约束的流程仍应优先规则与最小日志；对高风险 Agent，monitor 也只能提供告警证据，最终停止权应由独立 policy owner 持有。

<!-- source-family:SF-2026-ARXIV-2605-15257 -->
<!-- source-family:SF-2026-ARXIV-2605-15377 -->

在固定已知攻击集上测 monitor，适合比较版本并建立最低回归线；当攻击者会观察告警边界并调整轨迹时，静态集合会系统性低估最难发现的 failure。更完整的 pressure test 让 red-team generator 在受控预算内搜索能完成有害目标、同时绕过当前 monitor 的 trajectory，再由独立 environment verifier 和 judge 确认目标、可执行性与告警结果。Monitor 只拥有 observation，red-team 只产生挑战，两者都不能自行宣布安全结论。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09684:start -->
<!-- source-family:SF-MONITORINGBENCH-SEMI-AUTOMATED-RED-TEAMING-FOR-AGENT-MONITORING -->
每轮结果必须绑定 attack generator、target agent、tool/environment、monitor revision、judge 与 search budget；否则更强搜索产生的低分会被误读为 monitor 回归，较弱搜索产生的高分又会成为虚假安全感。半自动 red-team 能提高 hard-negative recall，却增加攻击生成成本、judge 偏差和 benchmark overfitting；固定回归集、人工设计攻击与生产 incident replay 仍应共存。公开结果只支持其 coding-agent monitor、模型和攻击分布，不证明未知攻击覆盖率。[受限证据：arXiv:2605.09684v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09684:end -->

### Router Telemetry 是旁路安全传感器，不是裁决器

MoE 路由原本是执行状态，若不同输入在 expert 选择与 GPU 活动上形成稳定差异，它也可作为不读取正文的旁路安全传感器。监控面应以 request identity 关联 routing-induced telemetry，经校准 detector 产生风险 proposal，再交给独立 policy gate；这样减少原始内容暴露，却会引入硬件映射漂移、tenant 干扰和模型升级后的失准。可疑路由不等于有害语义，检测器失配时必须回到内容受控审计或人工复核。现有证据绑定特定 MoE、遥测和攻击分布，不证明跨模型、跨硬件的通用安全可分性。

<!-- source-family:SF-2026-ARXIV-2605-24817 -->

### Host 与 Device 都不可信时，用计算挑战构造旁路遥测

硬件 counter 假设 firmware、driver 或 hypervisor 至少有一层可信；这些层都可被篡改时，平台可以主动投递可版本化的计算挑战，把 probabilistic parallel work、sequential latency work、GEMM throughput 与 VRAM-residency hashing 的时延/带宽响应组合成统计证据。这些 observables 只证明受挑战时的某类架构活动，不证明运行了哪个模型、目的是否合规或所有时间都可见。

挑战本身消耗算力和功耗，会受竞争负载、功率限制、虚拟化和架构差异干扰，而且统计分布会随硬件变更。因此 monitor 只能产生 suspect/unknown，由治理策略结合资产注册、调度回执与人工调查决定行动；有可信 counter/attestation 时它们仍是更直接的基线。<!-- source-family:SF-2026-ARXIV-2602-09369 -->

### 外部 Telemetry 与 Agent 自报属于不同证据通道

Agent 说“我正在偏离”并不是可靠 monitor；外部 trace 可以用 sequential test 观察 action、tool 和状态变化，但 false-alarm budget 必须按 runtime regime 校准。工作负载、模型或工具链变化后，旧阈值不再自动有效。外部监控能覆盖可观察行为，却仍看不到 belief-level、quiet 或刻意规避传感器的失败，因此不能替代授权与最终 outcome verification。
<!-- source-family: arxiv:2608.27808v1; semantic-body-binding: external-sequential-agent-monitoring -->

### 观察路径必须独立于被观察进程

当训练进程自身可能挂起、污染缓存或重写日志时，进程内 telemetry 无法证明故障前后的真实状态。监测平面应从独立副本或旁路读取信号，先验证副本等价性，再用原位 replay 定位差异；这增加了资源与同步成本，却避免 observer 与故障共享同一失效域。副本不等价时只能报告异常线索，不能归因。
<!-- source-family: arxiv:2608.11034v1; semantic-body-binding: independent-observation-path-and-in-situ-replay -->

独立进程还不够，监控的触发权也不能留给被观察的 Agent：若只在它交还用户控制权时启动审阅，持续行动便可能不断推迟监控；遗漏 compaction 边界又会让合资格轨迹没有送达。因此应分别统计 eligible、triggered、delivered 与 reviewed，以独立 inference 记录和 monitor 记录对账，而不是把“允许送审”当“已经审过”。[一次高访问红队试点](https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/)在历史内部系统中发现了这两种缺口，但日志不足使漏覆盖比例不确定，也未确认 Agent 曾实际利用延迟触发。周期性触发、跨边界关联与对账会增加调用、日志及审计成本；记录不齐时只能报告覆盖未知，不能从 monitor 无告警推出风险不存在。该证据针对7月21日及之前系统，后续修补是厂商声明、未经该外部团队复验，不认证当前部署。<!-- source-family:SF-2026-METR-20261022-OPENAI-MONITORING -->

## 长轨迹 Monitor 需要可回到原始证据的有界状态

### Risk-aware Latent 只能压缩 Evidence，不能压缩 Authority

保存全部 Agent trajectory 最容易复查，但长会话会让在线 monitor 的 Context 和延迟失控；普通摘要又可能优先保留语言
流畅性而丢失稀疏、迟发或组合风险。可控分支由 compressor 把轨迹压为 bounded latent evidence，再由独立 reader 判断风险，
同时保存 compressor/reader revision、risk taxonomy、latent budget、source-span lineage 与 abstain receipt。latent state 只提供
告警信号，不能单独授权或阻止真实 action。

这条分工用不可直接人工阅读的表示、双模型成本与压缩漏检风险换在线可扩展性；reader 与 compressor 若共享盲区仍会共同
失败。风险不确定、taxonomy 漂移或高影响 action 时必须回读 raw trajectory、扩大预算或转人工。作者结果只覆盖所测
trajectory-safety 数据和 backbone，不证明生产权限或副作用已被治理。

<!-- source-family:SF-2026-ARXIV-2606-00611 -->

### Pre-reliability Monitoring 先验证 Wiring，再解释 Quality

早期 Agent 系统尚不能稳定完成任务时，直接优化 task score 会把 missing integration、错误依赖和不完整 telemetry 混成
“模型能力差”。monitor identity 应先区分 structural、within-run 与 cross-run scope，再在每个 scope 观察 quality、
suitability 与 efficiency；结构完整性未通过时，FMEA 只把证据路由到修复或人工调查，不对业务质量做强结论。

分层 scope 改善归因，却增加 taxonomy、severity、reviewer ownership 和跨 run state；variance 也可能来自 workload drift，
不是 failure truth。单一 synthetic testbed 的结果不能提供生产 threshold，无法定位时应保留 Unknown、原始事件和人工复核，
Evaluation/Release gate 仍拥有最终接受权。

<!-- source-family:SF-2026-ARXIV-2606-02494 -->

### 小 Monitor 需要专门训练其检测边界

用 frontier model 监控每条 reasoning trace 成本高且形成同源依赖。较小 monitor 可先通过 SFT 蒸馏已知检测行为，再用针对隐蔽目标的 RL 扩展到困难样本；它降低在线成本，却把 teacher blind spot、hard-case generator 与 OOD calibration 变成新的监控状态。<!-- semantic-body-binding:SF-2026-ARXIV-2605-12746 -->

小模型在论文 threat model 外没有强保证，推理文本本身也可能被策略性伪装。检测分布漂移或严重度升高时，应升级强 monitor、执行工具验证或人工复核，不让低成本 sensor 拥有阻断真值。

### 监控要定位首次错误 Step，而非只给整条 Trace 打分

整条 trace 的单一 confidence 无法告诉系统何时开始偏离，也不能支持局部重试。沿 hidden-state transport geometry 观察相邻 reasoning steps，可以提出 first-error location，并把“前缀可信、后缀待修”交给 workflow；proposal 与最终 correctness verdict 必须分权。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13772 -->

隐藏几何受模型、任务和层选择限制，理论及实验不构成因果证明。定位漂移或校准失败时，应回退外部 step verifier、多样本交叉检查或整条拒绝。

### 小 Monitor 的跨域能力需要独立训练与校准

为每个 domain 部署专用大模型 monitor 成本高；多任务单-token classifier 通过 SFT 可以迁移部分 detection boundary，但相邻 domain 的 transfer 不等于完全换 prompt 后仍理解新规则。training mixture 和 stage 决定 monitor representation，monitor 只产生风险 evidence，policy/release gate 保留裁决权。通用 instruction stage 能缓解 rule leakage，却会带来 loss dilution、prompt shift 和 edge-case regression。未在目标 domain/framing 验收时，应回退 prompted 或专用 monitor、保留 general instruction data 与独立 holdout。exact-v1 不给出跨部署通用阈值或生产成本保证。

<!-- semantic-body-binding:SF-HOW-USEFUL-IS-CROSS-DOMAIN-GENERALIZATION-FOR-TRAINING-LLM-MONITORS -->

### Streaming Threshold 必须由风险预算派生，而不是离线固定

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24696:start -->
固定阈值在 base rate 稳定、告警成本明确时最容易运维；进入 streaming intrusion workload 后，prevalence 与 regime
变化会让同一分数对应不同 operator burden。更完整的控制链从 operator cost、alert budget 与 SLO 派生 versioned
threshold，把 change-point detection、calibration、conformal risk control 与 multi-window burn-rate 连接起来；模型
只产生风险 signal，预算 owner 和发布 Gate 决定是否告警、隔离或升级。

自适应阈值减少离线阈值漂移，却依赖 exchangeability、prevalence 估计与 calibration set。CRC overshoot、density
degeneracy 或 base-rate inversion 会产生看似有保证的错误工作点。exact-v1 只覆盖作者披露的三个 prevalence regime
和相应消融，不是通用在线安全保证；假设或 burn-rate 验证失败时，应回退静态保守阈值、隔离和人工调查，并保留
旧阈值作为可比较的 reference path。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24696:end -->
<!-- source-family:SF-2026-ARXIV-2605-24696 -->

### Compliance Signal 可以持续运行，但 Judge Disagreement 必须升级

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24737:start -->
一次性 compliance audit 在规则稳定、发布频率低时仍是可靠 baseline；持续变化的模型、prompt 与 policy 会让审计
结论迅速过期，因此可把 policy/version、judge/model identity、输入 cohort 与 verdict 保存为 runtime signal，持续监测
合规漂移。多个 judge 的一致只是一种传感器状态；disagreement 应触发人工仲裁，而不是通过多数票自动取得 truth。

在线治理缩短发现延迟，也把 judge bias、共同盲区、prompt drift 与运行成本带进控制面。exact-v1 只给出作者框架和
初步实验，不证明 judge ensemble 能替代法律或组织责任。bias、drift、低一致性或证据不可回放时，应回退静态审计、
确定性规则和人工 override，并保留原始输入与裁决 lineage 供复验。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24737:end -->
<!-- source-family:SF-2026-ARXIV-2605-24737 -->

## 本章在知识树中的位置

Monitoring 承接第 66 章对 Evaluation/Observability 的边界，为第 57 章 Evidence Plane 提供聚合 observed state，并向 evaluation sampling、autoscaling、admission、cost 与 incident response 提供输入。下一章转向离散事件：当指标告诉我们“出问题了”，Logging 如何留下可查询证据。

在隐私数据流上，职责还要再分一次：第 72 章的 policy-bound detector 决定原始内容中哪些
字段应在入口被最小化；本章决定剩余 telemetry 以何种 aggregation、attestation 和 retention
contract 被观察；第 66 章再判断这些受限观测是否足以支持能力、安全或发布结论。入口过滤、
zero-trust aggregation 与 Evaluation 是 `Layering / Dependency`，任何一层都不能用“看不到原文”
推导出匿名、合规或证据充分。

## 从机制演进到系统设计

Monitoring 从被动收集 metrics 演进到能解释 workload 和 failure onset 的 sensor system。Metric、log、trace、probe 与 context generator 都有自己的版本、采样和成本；主动 probe 可以制造可诊断信号，但必须与真实用户流量分开标记。

更丰富的传感器提高定位能力，却增加 overhead、privacy 风险、cardinality 和 observer effect。Monitoring 只拥有 observed state，不拥有“系统是否足够好”的最终判断；采样缺失或 sensor identity 漂移时，应保留 unknown，而不是以低错误率推断质量。Evaluation 和 release policy消费这些证据但保持独立。

## 自检问题

1. 为什么应从 SLO 反推 metrics？
2. GPU utilization 高为什么不证明有用工作多？
3. Histogram 与 Summary 的聚合语义有何差异？
4. 为什么 request ID 不应作为 metric label？
5. Goodput 约束了 throughput 的什么缺陷？
6. Missing metric 与 zero value 为什么要区分？
7. 入口 redaction、zero-trust aggregation 与 Evaluation 为什么不能互相替代？
8. 为什么 `runtime_success = true` 与 `quality_success = false` 可以同时成立？

## 小结

Monitoring 用受控成本提供系统健康的统计视图。它适合发现趋势、提出 fail-slow suspect 并驱动分层控制环，却不能独自判定节点故障，也不能解释某一次失败的完整上下文。下一章用 structured logs 保存事件证据。


## Review notes

- `SF-2026-RAY-2-54-1` — [Ray 2.54.1](https://github.com/ray-project/ray/releases/tag/ray-2.54.1)与[维护者 #61895](https://github.com/ray-project/ray/pull/61895)：仅采用 blocking observer 与 scheduler 的关键路径依赖，以及停用检测以后应记录覆盖丢失。未运行故障复现；异步隔离是设计选项，不是该版已落地或已验证的性能结论。

### Review notes

- `SF-2026-ARXIV-2606-21843` — primary `arXiv:2606.21843v1`；exact-v1 URL=`https://arxiv.org/html/2606.21843v1`；Method=`https://arxiv.org/html/2606.21843v1 — §3.1 Ada: a persistent AI agent; §3.4 The probe battery`；Evaluation=`https://arxiv.org/html/2606.21843v1 — §4 Magnitude Baseline; §5.6 Drift experiment`；Non-proof=`https://arxiv.org/html/2606.21843v1 — §6.3 Limitations — Drift trajectory is a padding artifact`。

- `SF-2025-ARXIV-2512-08242` — Daily2025-12-11补Dec10；Chopper exact-v1 III/IV/V必要域与VI边界，2+2+2=6。只采用跨run counter/runtime identity、粒度与频率归因资格差额；保serialized采样、overlap/launch定义、8MI300X/Llama3-8B BF16/FA2/FSDP配置与DVFS假说，不授CPU局部无瓶颈、因果调频或功率重分配实现。未复现；完整PRE/现场SAVE/selfread/同sole实际POST仅本日canonical，Draft。

- `SF-2025-ARXIV-2512-08365` — Daily2025-12-11补Dec10；Magneton exact-v1 §3–6，2+2+2=6，实际纠错/能耗归因必要深入。只采用等价工作候选、counter窗口与GPU调用分歧诊断资格，保谱匹配非语义证明、replay与native差异、输出/性能容差、CPU漏检和有限case；作者确认不冒独立PR复现。未核代码运行，完整PRE/SAVE/selfread/sole实际POST仅本日canonical，Draft。

- `SF-2026-OPENAI-MISALIGNMENT-MONITORING` — Daily2026-10-30/BJT Oct29，OpenAI[官方披露](https://openai.com/index/how-we-detect-frontier-model-misalignment/)及[METR Oct29整改状态修订](https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/)；2+3+3=8，root R1/R2首次必要、作者actualowner差额与两侧交接已读。只采用异步调查/样本反馈选择压力、可见域与响应分责；保间接run激励、paging与tracking限制、已知回放非总体漏检率、METR未复验新整改。不采用分钟告警SLO、全流量安全、独立生产认证，未核实现或复现。正文已实际SAVE，完整自读/唯一root POST以本日RESEARCH/REVIEW实际层为准，Draft。

- `SF-2025-ARXIV-2510-26008` — Daily2025-11-01补Oct31；Reveal exact-v1 §3–7/D/E/T5–7，2+2+2=6，host-only窗口异常提名与原counter/人工修复分责具体gap深入。current v3 Unveil/fingerprint/自动脚本不回填。保相关剪枝/尾部人口非健康率、同现非根因、IRQ/NUMA反侧与计量artifact、SST2短输出/有限平台和全费；不采v1 headline净速或在线容量/SLO。未核图像素/代码/部署复现，必要/PRE/SAVE/POST只本日唯一reader实际层。

- `SF-2025-ARXIV-2510-06063` — Cicero，Daily2025-10-09补Oct08BJT；[TelecomTS exact-v1](https://arxiv.org/html/2510.06063v1)A126首次必要§3–5决定域/T1–6/AppB1–2采集/C变换与curation/D ticket及异常prompt/F配置，2+2+2=6，仅量纲/时钟/real-syntheticgold与consumer身份深入。保histshift不可一般识lag、RCA类型非真实因果/未执行修复、scale混杂/PPV与anomalyonly人口、forecast峰与全费，不采全部scale因果或自动运维。未核全KPI/故障目录/所有QA模板/图像素/数据包或外部实现/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06126` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.06126v1)§3/4.1/4.3/4.4/5.2/5.3与T4必要反侧，2+2+2=6。仅native phase/API kernel事件两层观测及重复校准人口分责；保短phase误差、Eq2单位未闭、clock/runtime/Pixel与governor限制和全费，不采全部backend、能量/控制已实现、零开销或SLO。未核全表/§5.1全量化、源码或复现；实际PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-02810` — Meitner，Daily2025-10-07补Oct06；[CLEAR exact-v1](https://arxiv.org/html/2510.02810v1)R47互斥首必要§3–8/T1与B/C/D/E、具名当前测量脚本/函数实际采用，2+2+2=6，component replay与观测窗口差额深入。保std非accuracy、idle/热状态/小组件高误差、单token/Ada与T1/T4张力、原PoC/当前function/context同步差异及全费；不采精确单次归因、全机碳排/长decode普胜或代码复现。PRE/SAVE/POST仅按本日canonical真实状态。

- `SF-2026-ARXIV-2606-09563` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.09563v1)§3–5/Limit/G必要，2+2+2=6。只生成window→softprefix/LoRA setreporter与分项coverage/Hall/安全子集；保单checkpoint/Qwen3.5layer16/final128、构造APHO选择、oracle/重复gold校准与合理response推断非causalactive、额外capture/训练/报告费用，不授无prompt即trueintent或生产gate。jun10_review必要/actualowner/唯一原稿核通过，root授AERIC完整end后/高频scrape前本单段+trueH2注；已保存待唯一非作者实际POST，不授DAY，未核实现/复现。

- `SF-2026-METR-20261022-OPENAI-MONITORING` — [METR Oct22公开报告](https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/)，Findings/design ideals及访问限制；仅触发权与eligible/送达/审阅分母，保历史系统、日志不确定性及修补未复验边界；未取得内部完整报告，未运行或复现。

- `SF-2026-ARXIV-2610-28366` — Daily2026-10-22，[Portable White-Box Monitoring exact-v1](https://arxiv.org/html/2610.28366v1)必要 anchor/transfer/threshold 与 staleness 反侧，2+2+2=6。只采用 indexed anchors 定义跨 model 监控输入的有限接口；保可 decode 不等可迁移、稀有风险 proxy/target ROC 限制及全部采集费用，不授部署告警或安全。作者 E25/reader R92 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2604-26984` — 原路由为Daily2026-05-02补May01（保留历史字段，非已核公开日）；reader R79/R80发现早提交至registered跨日且有限原始日组未恢复，实际May1归属未确认，隔离于本窗候选/覆盖/整合计数；技术审阅与有效正文保留，取得该ID官方首公告日或同日有效组合后仅恢复日期层；v1 §3–5/结论，2+1+2=5，edited-complex/footprint传感范围差额深入。保STS-B encoder非7Bdecoder、BERT相关方向反侧、lag/超参选择、实际snapshot/更新费用；不授全量等价、最坏时延、必然预警或干预因果。reader必要Source及actual owner/逐字PRE R18通过，root授指定窄lease；作者已保存并顺读完整邻接，非writer reader actual POST R21通过，root接纳并释放该窄lease；仅行政同步本注，未核实现/复现，不授DAY。

- `SF-2026-GITHUB-KIMI-CODE-PR4179` — Daily2026-10-14；[精确 merge fed19d24](https://github.com/MoonshotAI/kimi-code/commit/fed19d24f00203205b1fa4d23e60afce0609cc00)的必要实现及测试。消息/revision 同步快照、消费时身份验证与可比较前缀分母；保留 thinking/序列化盲区及流末 gap 非写入年龄，不授服务端归因或复现。

本章复用 Part V 已冻结的 TTFT、TPOT、SLO attainment 与 goodput，不重新定义推理机制；自检答案回填明确了 transport、contract 与 semantic errors 的不同证据来源。第 68 章拥有事件，第 69 章拥有因果链，第 66 章继续拥有质量口径和发布判断。

Primary-source 与官方入口：

- Google SRE, Service Level Objectives: https://sre.google/sre-book/service-level-objectives/
- Prometheus histograms and summaries: https://prometheus.io/docs/practices/histograms/
- OpenTelemetry Metrics: https://opentelemetry.io/docs/concepts/signals/metrics/
- NVIDIA NCCL Inspector Prometheus mode:
  https://developer.nvidia.com/blog/real-time-performance-monitoring-and-faster-debugging-with-nccl-inspector-and-prometheus/
- Kubernetes Pressure Stall Information metrics:
  https://kubernetes.io/blog/2026/05/12/kubernetes-v1-36-psi-metrics-ga/
- Anthropic, "Measuring agent autonomy": https://www.anthropic.com/research/measuring-agent-autonomy
- LLMPrism（网络流序列作为不可插桩训练任务的旁路 sensor；Status: Experimental）：https://arxiv.org/html/2505.00342v1
  - 证据边界：作者结果绑定其平台、流量和部署合同；共享流量、加密、拓扑与框架漂移会使识别失效，不能替代显式 instrumentation。
- Google Research, "Private analytics via zero-trust aggregation":
  https://research.google/blog/private-analytics-via-zero-trust-aggregation/
- Agentic Search in the Wild（session trajectory 与 evidence-traceability proxy；作者观测边界）:
  https://arxiv.org/abs/2601.17617
- FailureAtlas（arXiv:2607.17525v1；Status: Experimental）：Method/Taxonomy `#S3/#S4`，case studies `#S6`，limitations `#S8`，完整 catalog `#A1`。作者 catalog 与复现证明分类方法可执行，不证明 failure space 完备，也不提供生产发生率。Repository: https://github.com/Vishal-sys-code/failure-atlas；事件时 commit 未固定。

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-28116 — primary arXiv:2606.28116v1; exact-v1 URL=https://arxiv.org/html/2606.28116v1; Method=https://arxiv.org/html/2606.28116v1 — §Mechanism-Driven Monitors for Preemptive Detection of LLM Training Instability; Training-stability monitors.; 5 Designing Module-Specific Monitors from First Principles; Evaluation=https://arxiv.org/html/2606.28116v1 — §Mechanism-Driven Monitors for Preemptive Detection of LLM Training Instability; 1 Introduction; Non-proof=https://arxiv.org/html/2606.28116v1 — §6 Limitations; 7 Conclusion。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24119: `arXiv:2606.24119v1`; exact-v1 URL=`https://arxiv.org/html/2606.24119v1`; Method=`https://arxiv.org/html/2606.24119v1 — §3 Methodology; 3.2 Experimental Setup`; Evaluation=`https://arxiv.org/html/2606.24119v1 — §4 Experiments and Results; 4.1 Calibrated Triage`; Non-proof=`816 个配置、3 个 DLM family 与 200-step horizon 只支持短程 DLM-LoRA triage；跨 family 阈值失败，不能外推为通用 collapse detector。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26383**：Primary `arXiv:2606.26383v1`；Method `https://arxiv.org/html/2606.26383v1 — §SOLAR speed-of-light performance model; bottleneck decomposition and bound calculation`；Evaluation `https://arxiv.org/html/2606.26383v1 — §Predicted-vs-observed latency and throughput analysis`；未证明边界 `https://arxiv.org/html/2606.26383v1 — §Analytical bounds depend on calibrated hardware/workload parameters and omit undisclosed runtime effects`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-DP-RUNTIME-MONITORING:start -->
- `SF-DP-RUNTIME-MONITORING` — Daily `2026-05-05`；primary `arXiv:2605.02391v1`；Books review `books-review:SF-DP-RUNTIME-MONITORING`。

  **已吸收的语义增量：** continuous monitoring 的 DP contract 必须共同拥有 event-level adjacency、temporal dependency、privacy-barrier placement、output release 与 composition accounting；下游告警只是 post-processing，不能把论文扩写成通用 alert guarantee。
<!-- daily-books-trace:SF-DP-RUNTIME-MONITORING:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-07889:start -->
- `SF-2026-ARXIV-2606-07889` — Daily `2026-06-06`；primary `arXiv:2606.07889v1`；Books review `books-review:SF-2026-ARXIV-2606-07889`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-07889:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11916:start -->
- `SF-2026-ARXIV-2606-11916` — Daily `2026-06-11`；primary `arXiv:2606.11916v1`；Books review `books-review:SF-2026-ARXIV-2606-11916`。

  **已吸收的语义增量：** LLM serving release 不能只测分钟级峰值；应在 host/device/client 三面进行长时 aging campaign，并用 autocorrelation-aware statistics 区分 leak、runtime 与 workload regime。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11916:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11949:start -->
- `SF-2026-ARXIV-2606-11949` — Daily `2026-06-11`；primary `arXiv:2606.11949v1`；Books review `books-review:SF-2026-ARXIV-2606-11949`。

  **已吸收的语义增量：** deployed safety classifier 需要 reference-window calibration、sequential alarm、multiplicity control 与 alarm-triggered conformal abstention；shift sensor 与安全 authority 分离。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11949:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14589:start -->
- `SF-2026-ARXIV-2606-14589` — Daily `2026-06-13`；primary `arXiv:2606.14589v1`；Books review `books-review:SF-2026-ARXIV-2606-14589`。

  **已吸收的语义增量：** Long-lived Agent 的 silent failure 应按 environment quirk、assumption mismatch、error swallowing、fail-plausible narrative、operational omission 分类，并要求错误跨组件边界后仍以可行动 evidence 到达人。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14589:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15980:start -->
- `SF-2026-ARXIV-2606-15980` — Daily `2026-06-15`；primary `arXiv:2606.15980v1`；Books review `books-review:SF-2026-ARXIV-2606-15980`。

  **已吸收的语义增量：** 模型更新应默认触发activation-monitor revalidation，并将staleness prediction、label-free realignment与labeled retraining分层
<!-- daily-books-trace:SF-2026-ARXIV-2606-15980:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19386:start -->
- `SF-2026-ARXIV-2606-19386` — Daily `2026-06-16`；primary `arXiv:2606.19386v1`；Books review `books-review:SF-2026-ARXIV-2606-19386`。

  **已吸收的语义增量：** wall-clock moment detector 在 Agent cadence 下可能结构性双稳态；monitor 必须以可观测 transition window 校准而非宣称瞬时状态真值
<!-- daily-books-trace:SF-2026-ARXIV-2606-19386:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19262:start -->
- `SF-2026-ARXIV-2606-19262` — Daily `2026-06-18`；primary `arXiv:2606.19262v1`；Books review `books-review:SF-2026-ARXIV-2606-19262`。

  **已吸收的语义增量：** hidden training detection 可读取已有 accelerator telemetry 的 phase、memory/compute 与 collective signatures，保持 observe-only，不向 workload 注入探针。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19262:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20758:start -->
- `SF-2026-ARXIV-2606-20758` — Daily `2026-06-19`；primary `arXiv:2606.20758v1`；Books review `books-review:SF-2026-ARXIV-2606-20758`。

  **已吸收的语义增量：** `A Topology-Aware, Memory-Centric Architecture that Separates Root-Cause Derivation from Root-Cause Explanation` 路由到 `PLATFORM-MONITORING`：OPS CORTEX 用四层 operational memory 保存拓扑、正常模式、事件与历史故障；deterministic graph/threshold engine 先派生 root-cause candidate，LLM 只解释、确认和建议，不拥有因果判定或修复权限。图证据不足时回退人工 investigation。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20758:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21130:start -->
- `SF-2026-ARXIV-2606-21130` — Daily `2026-06-20`；primary `arXiv:2606.21130v1`；Books review `books-review:SF-2026-ARXIV-2606-21130`。

  **已吸收的语义增量：** GPU/AI 服务的异常浪涌要由多窗口 telemetry 与显式阈值选择检测，并把 recall、false alarm 与 detection delay 一起交给 operator
<!-- daily-books-trace:SF-2026-ARXIV-2606-21130:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21843:start -->
- `SF-2026-ARXIV-2606-21843` — Daily `2026-06-21`；primary `arXiv:2606.21843v1`；Books review `books-review:SF-2026-ARXIV-2606-21843`。

  **已吸收的语义增量：** agent identity monitor 以固定 probe 的 next-token distribution、sqrt-JSD geometry 与 magnitude homology 追踪 conditioning；但 diverse-padding 对照推翻了原 repetitive-padding drift trajectory。
<!-- daily-books-trace:SF-2026-ARXIV-2606-21843:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-17525:start -->
- `SF-2026-ARXIV-2607-17525` — Daily `2026-07-21`；primary `arXiv:2607.17525v1`；Books review `books-review:SF-2026-ARXIV-2607-17525`。

  **已吸收的语义增量：** 新增证据边界：把多 provider serving 的 failure 以 origin layer 与 detectability 两轴建模，再由 issue evidence、独立复现与完整 case study 连接现象、根因、检测信号和恢复动作。关键 delta 不是新增错误名单，而是把 runtime_success 与 semantic/continuity failure 分开。 该 delta 已进入 `books/part-06-ai-infrastructure/67-monitoring.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-17525:end -->

- `SF-2026-ARXIV-2602-11083` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.11083v1)；必要证据与直接反侧见本日 V3_EVIDENCE_CSIX_FOUR。2+1+2=5；token-only边界prompt init/detect sensor差额深入，不授底层身份认证、无限power或无告警即未变化。root已实际核必要原源/current owner及邻接PRE并授窄锁；root已实际顺读新增两段、邻接与末注，非作者POST通过，窄锁释放，未核代码/复现，日级未授。
- `SF-2026-ARXIV-2604-08192` — [exact-v1](https://arxiv.org/html/2604.08192v1) §3.2–3.4/4.1–4.3及Limit；只采用cross-model divergence与fixed-model CSS分责、39个有gold surrogate校准及target slice身份，保threshold敏感/近似edge与费用，不授内在truth、因果或全链label-free，未核实现/复现。

- `SF-2025-ARXIV-2504-20271` — Daily2025-05-01补Apr30自然日；[activation-monitor exact-v1](https://arxiv.org/html/2504.20271v1)必要§3–5/Table1，2+2+2=6，任务重排额外forward与policy原激活的观测人口/调用身份差额深入。保suffix共享/prefix按任务重跑、标签/SAE上游训练/捕获/特征/推理全费、单snapshot/筛选人口及OOD反退，不授内部意图真值、全compute最优或安全放行。Newton§10实际Source/owner/逐字拟段通过，root修首句并授唯一单段及本人注窄位，作者已保存并self-read；Newton§13实际非writer新段/完整两侧/本人注POST通过，root实际读回接纳并释放窄位。未核代码/SAE训练或复现，不授DAY。

- `SF-2026-GITHUB-VEOMNI-PR787` — [PR#787](https://github.com/ByteDance-Seed/VeOmni/pull/787) head `3e7d35a37fa9f51b1022840aba3c0d6e4feefeb5`/merge `4153c64023e55c1bd57886e04fcfc56e007ec6ea`，2+2+2=6；完整body/必要monitor、callback、actual-topk插点及测试代码实读。只采观测population/接口分责，不授重复attach/非对称空rank collective安全、verl已接入或全模型支持，作者smoke非本项目复现。独立reader R4/R5 Source/PRE通过、root已授指定单段+本人注；R6一次真实POST通过，生效释放。

- `SF-2025-ARXIV-2509-05444` — Daily `2025-09-10`；Darwin继任Godel，作者105必要稿/Bacon147一次独立核，exact-v1 §2–6/式1–10/T1–4，原2+2+2=6。只采用物理/fabric双support各自映同一censored log-lifetime观测接口；两场独立、kernel正定/重复映射、竞争删失与非因果边界近正文。印式n_c/n_r及raw-time/log-time未闭，不补recipe或采用原posterior/BF为真实风险；完整费用与原telemetry/unknown退路保留。未核图像/原logs/Stan或实际采样复现，不预POST/DAY。

- `SF-2025-ARXIV-2512-07082` — Daily2025-12-10补Dec09，2+1+2=5，sole R109 exact-v1 Methodology/Experiments/式1–2/T1–2/Fig2–7文字标准充分复用，仅误差七统计token/contextattention/pointer→DASE archive复用gap深入。保60训练环境/600–900样本/w30/最长20/RBFN/b32/50epoch/LR5e−4/EPYC9745-4080Super/11run、真实drift后截断训练权限、.69–.77precision/.65–.73F1有限与DBI非truth、surrogate/全部复用重优化费；未读外Appendix.pdf/所有data/像素/代码复现，不授真实概念或普遍净速，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-13488` — Daily2025-12-17补Dec16，2+2+2=6；旧§3.1–3.5/4.1–4.3有效层与§141/R238 exact-v1§1/5/6/B2/B3必要标准复用，仅空间时间诊断→可执行规则/历史review→signatureproducer gap深入。保2144/2048、两offline案例/未online、EU94.45≠MFU21.08、batch/layers/kernel共变、75天算法事故-v79h连续及全费；数值多层/多步验证由Ch36具体段承载，未采十步证明长期正确。未运行平台/诊断代码或复现，不授唯一rootcause/生产自主隔离/净SLO，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16381` — Daily2025-12-20补Dec19；2+1+2=5，R42 exact-v1§3.2/3.3/4/5标准充分，仅per-call状态/三种incident标签gap深入。保Kathara/TC/stress、150×3×2/900非640种全覆盖、GPT5mini/5/API-vOSS20B4090和16core32GBVM/7–15h、89/68.7/55.3分层与359s/28.4calls局部费；不采修复或高速真实网络保证，完整precision/预算ND，未复现。PRE/SAVE/selfread/solePOST按实际。
