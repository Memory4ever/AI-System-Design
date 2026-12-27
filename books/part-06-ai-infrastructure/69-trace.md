# 第69章 Trace

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-TRACE`
**Legacy Chapter:** Ch65
**Status:** 本版定稿

**Roadmap Intent:** 链路追踪如何定位请求在复杂系统中的耗时。

## 本章要回答的问题

为什么有 Metrics 和 Logs 仍难以解释一次慢请求？Trace 如何表达并行、排队、重试、异步 handoff 和 token streaming？采集更多 spans 为什么不一定获得更好因果证据？

本章的核心判断是：**Trace 通过传播 context，将一次分布式操作拆成有父子或 link 关系的 spans，结合实际依赖重建 critical path；其价值取决于边界、语义和采样是否保留真正决策点。**

第68章留下了局部事件，本章要回答它们怎样相互等待。先建立span、异步连接、时钟与采样的基础，再下钻GPU和复杂Agent轨迹；性能归因、授权来源与语义正确性是不同问题，不能仅因它们出现在同一条trace中就共用一种证明。

## 从总延迟到 Critical Path

Gateway 看到 request latency 10 秒，可能包含：

```text
auth
→ gateway queue
→ endpoint selection
→ backend queue
→ prefill
→ first token
→ repeated decode
→ stream close
```

各组件日志都正常，仍无法知道哪些步骤串行、哪些并行，以及真正阻塞在哪里。Trace 用 span 的 start/end 与关系表达这条路径。

用一个抽象例子区分累计工作量与关键路径：共同前置10ms后，两条独立且同时开始的分支分别耗时30ms和50ms，join后还有5ms，完整wall-clock为65ms，而不是95ms。若“50ms分支”中有20ms其实在等前一服务，必须保留这条依赖，不能再把同一等待算成两个瓶颈。树形展示便于导航，真正的关键路径仍来自已知执行边与时间区间。

用这个例子追 R2 的一条慢请求：假设两项前置工作分别是选定就绪端点和准备此请求可复用的状态，二者完成才能开始最后一段执行。把 `30 ms` 一支缩至 `15 ms`，只要另一支仍是 `50 ms`，请求还是 `65 ms`；哪支必须先于哪支，要看可核的依赖，不应由 happen-to-be 相邻的日志推断。它仍未说明这两支各占哪类 GPU、网络或存储费用，[第70章](./70-cost.md)会另算资源时间。

若两支各用 60 ms，第二支晚 10 ms 开始，共同前置和收尾不变，则并行段横跨 70 ms，整次是 85 ms；两支累计占用的 120 ms 不能当成用户等待。若第二支的 span 丢失，入口仍可量到 85 ms，却不能断定第一支结束到汇合间的 10 ms 一定在排队，更不能据此推断丢失分支只跑了 10 ms。

## Span 的最小语义

一个 span 通常包含：

- trace/span identity；
- parent 或 links；
- operation name/kind；
- start/end；
- status；
- attributes；
- events；
- resource/service identity。

Span 不应等于每一行函数调用。边界应落在网络调用、queue wait、scheduler decision、model phase、artifact load、tool call 等能解释系统行为的节点。

## LLM Trace 的阶段设计

一次在线生成可拆成：

```text
inference.request
├─ gateway.auth
├─ route.select
├─ runtime.queue
├─ model.prefill
│  └─ first-token sample if the prompt just finished
├─ model.decode
│  └─ token progress events or aggregates
├─ stream.write
│  └─ first token written on the server
└─ client.receive/render (if instrumented)
   └─ first visible token event
```

树的顺序不是时序。首 token 在 Prefill 后可以写出，不必等下一轮 Decode；服务器写出也不等客户端收到或完成呈现。只有实际取得客户端信号，且明确使用接收还是渲染边界，才应报对应的可见时间，否则保留服务端写出时钟。

不应为每个 token 固定创建 span：长输出会造成海量数据。可使用 span events、分段聚合或仅记录关键 token milestones，并用 metrics 保存整体分布。

但统一 span schema 只规定字段如何表达，不保证字段真的穿过了调用栈。Provider 可能以不同 response metadata 返回 usage，streaming 与 non-streaming 的交付路径不同，generation 与 embedding 调用也可能经过不同 framework hooks；某层内部消费了 metadata 后，应用层即使使用同一套 telemetry wrapper，仍可能只看到部分信息。因此采集合同还要绑定 backend/API、transport、调用类型与 framework revision，明确哪些 usage、termination reason 和 payload-size 字段应被保留、转换与转发，并用对应路径的测试确认 exposure，而不能由“接入统一 schema”推定观测等价。

字段缺失应记为 unknown 及缺失位置，不能补成零 usage 或据此判定低成本。必要时增加 backend-aware hook，或回退 provider 原始 accounting evidence；这会增加适配、版本回归与采集开销，无法恢复的部分仍需保留缺口。Trace owner 负责字段身份与传递证据，实际计价和结果成本归因交给[下一章 Cost](./70-cost.md#资源时间是共同底座)。这些要求不把 call graph 的相似度升级为因果证据，也不保证任意 framework 或生产 SLO。

<!-- source-family: arxiv:2601.00481v1; semantic-body-binding: telemetry-field-exposure-contract -->

当业务代码不能改动、阶段标签又未显式暴露时，可把采集对象从 wrapper 扩展到正在运行的解释器 frame 生命周期：一条[受限实现报告](https://arxiv.org/html/2601.09258v1)在可附着的 CPython 进程上读取函数与调用上下文，再发出 semantic range 关联 GPU API/kernel；分布式通信还需保存 logical communicator/rank 到 node/device 的映射，不能仅靠一张 call graph 推定慢通信在哪两张卡之间。这增加运行时 hook、参考计数与内容暴露、拓扑映射维护的压力，工程支持域必须绑定解释器、framework/backend 和权限；未覆盖的 native/non-Python 路径应保留 unknown 或退回显式 range。时钟与关联边仍按下节独立校验，纳秒字段不是精度保证，trace/residual 只提供定位线索，不认证因果瓶颈或请求 SLO。<!-- source-family:SF-2026-ARXIV-2601-09258 -->

模型交互有时只在模型边界可见，实际动作却只在主机侧有记录。可以分开保留两路原始事件，再按可核的进程、会话及时间依据关联；缺字段或同时有多个符合条件的动作时，关联应保 `Unknown`，不能拿时间近邻替代因果或副作用回执。[AgentSight 的有限 Linux 观察](https://arxiv.org/html/2508.02736v1#S3)支持两路采集，但不能保证无漏样、跨应用归属或生产开销。采集、敏感字段保护、关联与存储都要计费；有可信应用 span 时仍优先使用显式上下文链。<!-- source-family:SF-2025-ARXIV-2508-02736 -->

## Context Propagation 与异步边界

HTTP headers 可传播 trace context；queue、batch、PD handoff 和 tool workflow 需要显式复制 context。Continuous batching 中多个 requests 共享一次 GPU iteration，无法简单用一个 parent-child tree 表达。

可以让 runtime iteration span 通过 links 关联多个 request spans，同时把 request-level queue/phase durations记录在各自 span。Links 表达相关性，不应伪装成唯一父子因果。

共享 batch 要分开记录请求实际经历的 latency 与共享 iteration 的时间归因份额。若两个请求共同经历同一个10ms iteration，各自 phase 都可能包含这10ms；不能把两份10ms相加当作独占GPU用时，也不能因各分摊5ms就把实际等待改写成5ms。

可按 compute-bound 与 memory-bound regime 建模可加的请求级时间份额。[LLMVisor §2](https://arxiv.org/html/2608.08382v1#S2)要求这些份额之和等于模型预测的 batch latency；这种会计分解不自动等于移除某请求的因果边际效应。Attribution model 仍须与 model、hardware、TP、kernel/execution-plan revision 一起版本化；它提供需校准的分摊估计，不是仅由span关系证明的因果量或跨 backend 的常数。模型失配、量化或 PD 路径变化时，应回退 batch-level 观测并重新校准，而不能由分摊值反推单请求独占 latency。

<!-- source-family: arxiv:2608.08382v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: dynamic-batch-request-level-causal-latency-share -->

### 跨节点时间戳不是天然的因果顺序

单机或时钟误差远小于阶段间隔时，按 wall-clock timestamp 排序最简单，也足以定位大多数延迟问题。流水线跨越多个节点后，系统可以在吞吐与输出都正常的同时，让 clock skew 把后发生的事件排到前面；此时 trace 仍“看起来完整”，因果解释却已经错误。

同一原则也适用于跨 profiler 归因：framework operator、compiler fusion、kernel invocation 与 hardware counter 应由稳定 semantic region 和 invocation order 连接，而不是事后按近似 timestamp 拼接。互相干扰的 sensors 可以分轮采集，但必须保存 measurement-plan provenance；无法归属的 library 区间是一等证据，不能平均摊给附近算子。收益是可解释 join，代价是多轮执行与 instrumentation drift，必须保留 reference run。

<!-- source-family:SF-2026-ARXIV-2609-11938 -->
<!-- source-family:SF-2026-ARXIV-2609-12299 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-21361:start -->
因此 span 不能只保存时间值，还要保存 clock domain、同步方式、误差/新鲜度界限以及可验证的依赖边。用同一执行流的程序顺序（如按实际执行次序记录的 request sequence）、能按 message ID 配对的收发和 queue handoff 重建 happens-before，用逻辑时钟检查先后约束；无法证明顺序的事件要明确标为不可排序，而不是强制拼成时间线。这样把可观测状态从“一个 timestamp”扩展为“时间读数 + 因果约束”，代价是更多 metadata、同步开销与不完全排序。受控多节点实验只显示作者流水线在数毫秒级偏移下出现因果违例，不提供生产通用阈值；在单机、已验证同步或只关心聚合吞吐时，普通 timestamp trace 仍是合理旧路径。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-21361:end -->

这里的方向很重要。[Lamport 的时钟条件](https://lamport.azurewebsites.net/pubs/time-clocks.pdf#page=3)要求：若 A 先于 B 发生并沿依赖链传到 B，则标量逻辑时钟满足 `C(A) < C(B)`。反过来，执行器发出工单审计事件后，若不等落盘确认便继续提交，异步日志端的落盘与执行器的超时就可能并发。即便前者的逻辑时钟是 5、后者是 8，也推不出执行器等过日志端。相差 3 不是耗时；丢了消息记录，又没有其他依赖证据，就把顺序留作未知。

## Sampling 的偏差

Head sampling 在请求开始时决定，成本低，却可能错过后来变慢或出错的 trace；tail sampling 在看到完整结果后选择，更能保留错误和 tail，但 collector 需要暂存更多状态。

采样策略可结合：

- errors 与 policy denies；
- high TTFT/TPOT；
- rare model/adapter revision；
- tenant debug window；
- random baseline；
- cost/privacy limits。

只保留慢请求会失去正常基线；只随机采样又可能错过稀有安全事件。

[Dapper](https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/)把插桩集中在少数公共库，并用采样控制开销。对工单调用，这能让许多服务沿同一位置记录收发，却不能保证某次调用的两端都留下记录。排障时找不到调用方收到响应的记录，先区分「响应没到」和「遥测没留下」；前者要查这次操作的结果，后者要查采集路径。

首次顺读可以进入[三种信号怎样拼接](#metricslogs-与-traces-的互补)与小结。若问题已从「近似定位阶段」上升为「确认某个改动导致的退化」，回到[依赖与反事实](#跨层-trace-只能提出因果候选不能自动证明根因)继续查，不把样本是否足够和 trace 是否完整合成同一个判断。

从公开仓库恢复 Agent 轨迹时，采样之前还存在观察资格：配置文件、commit coauthor、branch 名称与 PR label 是不同通道，出现标记不等于已执行，没有标记也不等于未使用。配置可能被忽略，coauthor 取决工具设置，完整交互可能需要认证；共享约定文件更不能唯一识别某个模型。因此 trace population 必须同时保存通道、可见权限、缺失状态和提取规则，区分执行事实与身份推断，不把跨通道缺失补成零活动。<!-- source-family:SF-2026-ARXIV-2601-18345 -->

观察资格改变后，结果排名也可能变化。[一项 coding-trace 方法报告](https://arxiv.org/html/2601.18345v1)引用的 PR 切片在排除 draft 后出现排名逆转，只支持该过滤人口下的证据警示，不能冒充本文重新复现的完整 Agent 能力或人类监督因果。跨通道恢复、权限审计和失败/draft 样本保留都增加采集成本；公开记录不足时应标 Unknown，保留原观测和不同分母，而非用可见成功比例给真实部署签发可靠性。短且显式 instrumentation 完整的流程仍可用普通 trace，仓库标记只作恢复线索。

当运行环境和显式metadata都未随文本保存时，采集路径还可前移到合作模型的生成过程：每个agent以自己的key和token上下文派生置换/扰动，轻量改变logits后采样；离线auditor持有agent-key-tokenizer验证registry，再对最终token序列作窗口评分和变点检测，估计片段来源。这不是任意文本的无条件身份识别，更不是不可伪造签名；key、tokenizer与生成分支未绑定时应保留Unknown，不能由风格相似度补造执行事实。它恢复的是线性文本片段及其相邻转移，隐藏通信、并发happens-before、工具副作用和原wall-clock仍须显式trace承担。<!-- source-family:SF-2026-ARXIV-2603-17445 -->

[合作式文本归因的受限证据](https://arxiv.org/html/2603.17445v5)仍有身份/边界误差，重写或替换生成会侵蚀信号；恢复speaker不等识别失败的因果责任，保留turn骨架的边界扰动也不认证完全metadata丢失。原v1检测式与只观察文本的接口未闭合，当前稿收窄到registry下的token统计与诱导转移图，不能倒写为完整执行拓扑复原。生成质量、片段归因、转移结构与下游失败诊断须各验收，生成扰动、key管理、全候选评分和复跑均计费；抗伪造、任意语义改写和生产SLO未获证明。高风险执行、无法合作instrument或身份不稳定时，保留原显式span/日志与人工审计，不让文本归因替代权限或发布gate。<!-- source-family:SF-2026-ARXIV-2603-17445 -->

### 从局部结果到可执行的系统边界

<!-- body-source:SF-2026-ARXIV-2606-22698 -->
没有显式身份时，black-box agent forensics可以从固定probe transcript提名模型或配置，但不能恢复真实执行日志。[受限方法](https://arxiv.org/html/2606.22698v1#S4)分别做闭集合模型归属与固定基座后两份对话是否共用系统提示的判别，后者可联合编码对话、在留出样本上校准阈值；匹配topic是为了避免把话题相似误当配置相同。必须保留system-prompt/topic、sampling与probe条件，不能把分类器fingerprint当密码学身份真值。 例如固定话题但把系统提示换成同义改写，分类器难以分辨并不表示部署没有变化。受控合成对话里的结果只能缩小排查范围，确认执行版本仍要回到本次执行绑定的实际版本回执。

这些实验依赖受控生成的transcript及所测配置范围，provider更新、prompt或话题漂移会使判断失准；额外对话、标签和分类也有成本。显式身份可用时仍先用真实metadata，证据不足时保留Unknown，而不是用推断身份补造原trace。

## Metrics、Logs 与 Traces 的互补

```text
Metrics: aggregate health and alert
Logs: discrete event evidence
Traces: per-operation causal path
```

Exemplar 可从 histogram bucket 跳转到代表性 trace；TraceId/SpanId 可把 logs 挂到 span。三者共享 resource identity 与 semantic conventions 才能关联。

OpenTelemetry GenAI semantic conventions 当前仍在演进。平台应固定内部 schema/version，通过 translation layer 对接标准，避免 dashboard 直接依赖实验字段。

## 安全与成本

Span attributes 同样不能默认包含 prompt/context/output。Trace backend 常被广泛访问，高基数和敏感字段还会同时造成成本与泄露。

Instrumentation overhead 应被度量：serialization、context propagation、collector queue、export failures 与 storage cost。Trace 系统故障不应阻塞普通请求，但高风险 action 的 audit 要另有可靠路径。

可靠传输仍默认producer值得信任；当Agent与operator本身可能改写telemetry时，可让被调用service成为另一证据producer：先验证授权token中签名绑定的owner加密公钥，再把action及输入输出摘要加密给owner，由service独立key签名并提交witnessed Merkle log，owner按token reference发现并逐份验证。这样把“Agent自报做了什么”与“接收方声明看到了什么”分开，却不使签名等于真实副作用；服务串谋、key compromise或网外调用仍越出保证，摘要也不能恢复未另保存的原内容。

单份收据可验还不等于集合完整：log或indexer少返回匹配项时，每份已返回收据仍能通过inclusion和签名检查。Notarized Agents v0.1的discovery adapter不提供穷尽性证明，空集也不能区分没行动与绕过参与服务；完整查询承诺、全log核对或多log补证仍须另验。合法service仍可重签旧事件，秒级tuple去重不提供强freshness保证。公开header还会泄露服务/token关联，owner key丢失会失去旧内容访问；加密签名、身份维护、提交保留与检索全部付费。本机mock-log的crypto成本不是线上SLO，异步返回也不是审计已提交。需要完整追责而证据不齐时，保留原trace、独立durable audit与Unknown，不以receipt数量或合法签名批准effect。<!-- source-family:SF-2026-ARXIV-2606-04193 -->

字段可见后，资源轨迹的形状仍不能代替容量和失败验收。把内存曲线减去baseline、取累计最大值、再按峰值归一化，便于比较相对分配阶段，却会隐藏释放与绝对bytes；用DTW对齐还能比较阶段形状，却不保留原wall-clock间隔。因此normalized profile必须与raw bytes、实际peak、runtime和测量scope并列保存，OOM、timeout、instrumentation error也要留在原运行人口，不能从成功运行的形状相近推断容量风险降低。仅覆盖Python对象或按filename归属的instrument不能默认为native/device全部内存；少量重复的平均形状也不能认证tail安全。采集、重复执行及对齐增加开销，scope或clock不可恢复时应退回带unknown的原测量证据，再由资源与Cost owner判断容量和代价，而非由单位峰值曲线宣称优化成功。<!-- source-family:SF-2026-ARXIV-2601-01215 -->

<a id="从请求阶段走到gpu执行证据"></a>

### 从请求阶段走到 GPU 执行证据

请求 span 能指出慢在 Prefill 或 Decode，却不能独自说明时间花在主机提交、GPU 计算、搬运还是同步。系统级 profiler 先把 CPU 线程、CUDA API、device kernel、memory copy 与 stream 放在可关联的时间线上；NVTX range 提供语义标签，不是额外的执行完成凭证。CPU API duration 不等于异步 GPU execution duration，多 stream、多 rank 的 kernel 累计时间也不能相加当作请求 wall-clock。应先找真正延长依赖路径的区间，再对可疑 kernel 采集计算、访存与 occupancy 等计数器；更多 kernel 或较低 occupancy 本身不是根因。

这里存在两种不同的控制边界：采集路径如何接入目标进程，以及已经接入后何时开始记录。延迟采集、NVTX range 或 `cudaProfilerStart/Stop` 可以排除初始化与预热，但不能据此推定工具能给任意已运行进程补齐 CUDA tracing。Nsight Systems 官方的 stopped-state attach 示例让进程在应用代码执行前等待；其 system-wide CUDA trace 也限定 eligible、采集开始后启动的进程，不是对任意存活 PID 的无条件追踪。多进程 serving 还须核实真正 GPU worker/rank 的覆盖，不能只看到 API server 就宣告 device trace 完整。[采集窗口与入口约束](https://docs.nvidia.com/nsight-systems/UserGuide/index.html#preparing-your-application-for-profiling)应绑定工具版本、平台、权限与实际 collector；不具备接入条件时，保留现有日志/metrics 的有限证据，或在获授权的测试副本启动时建立采集路径。

系统时间线与 kernel counters 是两份互补证据，不应一次打开全部 sensors。Nsight Compute 的某些计数器组合需要多 pass replay，可能保存/恢复内存或重跑应用；重放条件及并发行为与正常 serving 不同。因此先用短时间线定位候选，再在可复现、隔离的范围内采集必要 counters，正式吞吐与尾延迟则由无 profiler 的 reference run 验收。[Replay 与采集开销](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html#replay)增加时间、内存与调试成本；不支持重放、权限不足或扰动不可接受时，回退较粗观测并保留 unknown。采集停止、报告导出与目标进程终止还须分别确认，不能把诊断操作变成未经授权的服务停止。

若目的是从训练 trace 构造可反复运行的基准，复现算子序列也未必复现瓶颈。[一个 PyTorch 回放方案](https://arxiv.org/html/2301.04122v1)按执行图恢复算子与张量依赖，却还要从另一份 profiler 时间线补齐 kernel 与 stream 的关系，才能尝试复现通信和计算的重叠。即使形状、类型相同，把 embedding 查表索引随机化也会改变访存局部性；访问分布和每次聚合的条数需要另存或估计。一次采样只覆盖实际走过的路径，不代表其他控制分支。验收时并列比较完整原迭代、扣除不支持算子的原迭代与回放时间，才能看出误差来自覆盖缺口还是已覆盖部分。采集、关联、输入重建和多次回放都有成本，流关系或数据分布不可信时应回到有代表性的原负载测量。<!-- source-family:SF-2023-ARXIV-2301-04122 -->

当kernel把搬运、矩阵计算与等待分给不同warp，源码级时间线还可能漏掉编译后新增的同步。可以从已编译binary恢复warp路径与barrier关系，只在静态规则确认适用的地方复用动态观测，再直接插入有界记录点。[一条受限二进制观测分支](https://arxiv.org/html/2611.04331v1#S3)通过合并记录和审计寄存器使用降低扰动，但保留原指令顺序不保证原时序完全不变；异步issue或commit的时间戳只证明提交，不能命名成执行完成。原始binary、launch配置、插桩计划、buffer覆盖和未插桩reference应共同保存。

不同run的硬件采样即使能拟合到这条时间线，也仍是带对齐假设的关联，不自动证明同一次执行的因果。由此提出的源码、IR或PTX优化只拥有候选资格，尤其删除同步仍须回到实际依赖与独立正确性/性能回归；少量输入通过不认证所有形状与并发。二进制分析、探针、额外采样、离线关联和Agent搜索都付费，局部低平均开销不代服务尾延迟。路径不可恢复、采集有缺失或扰动过大时，保留原kernel、较粗时间线和人工诊断，不让更详细的可视化直接批准生产修改。 <!-- source-family:SF-2026-ARXIV-2611-04331 -->

Collective的kernel同时变慢时，还须观察运行中的数据进度，而不只等所有rank留下结束时间：可按operation、group、rank、channel/QP绑定GPU备好、交给传输和传输完成的累计状态，再沿跨rank及跨group的数据/控制依赖回溯，区分最早停止推进的分支与被它阻塞的下游。[Mycroft的受限训练诊断](https://arxiv.org/html/2509.03018v1)将completion记录与周期进度配对，支持缩小可疑flow或设备范围，不使单一计数差成为本地/远端硬件根因或自动替换许可。少量rank触发依赖异常传播和拓扑覆盖，正常计算重叠、异构流量或日志缺失仍需框架执行语义及补充trace，不能把缺endlog或所有rank同慢直接判成网络故障。采集补丁、共享buffer、上传/保留、全局查询和人工核验都有费用，检测与归因也使用不同起点的时钟；有限注入及未完整标因的生产统计不授任意拓扑的固定误报率或实时保证。支持、日志身份或因果边不足时，保留multiple candidates与原kernel/框架stack、网络和硬件检查，以独立确认决定修复，不由启发式归因提交生产变更。
<!-- source-family:SF-2025-ARXIV-2509-03018 -->

若完整trace的持续采集过重，可先对同一logical step收集各rank按共同顺序记录的、非重叠且能加回step总时长的CPU阶段向量。对每个阶段取“各rank截至此处累计时长”的最大值，再相邻相减，所得frontier增量恰好加回最大rank-local总时长，避免把上游停顿与下游同步等待重复收费；它不需要同步host时钟，却仍需要step、schema与阶段语义对齐。[StageFrontier的受限分解](https://arxiv.org/html/2606.06751v1)把这份精确会计用于选择重profiler的窗口、阶段与rank，而不是把最大增量直接认成起因。

同一粗计时矩阵仍可能对应不同因果路径：两rank分别记录(10,0)与(0,10)，既可能是后者等待前者，也可能是两条独立co-critical路径；公式只能证明所记时间怎样分账。异步GPU工作在后阶段才被host观察、混合并行角色、run-ahead或prefetch未对齐时，应保留候选集合或降级证据，再用device事件、依赖trace与物理rank映射确认。窗口维护、gather、可选采样和后续核验都有费用，有限DDP注入的top-2命中或将profiler降成相同阶段后的排名一致不认证普遍根因或生产误报率；无法满足测量合同、开销不合适时，原聚合指标与按需完整trace仍是合理路径。<!-- source-family:SF-2026-ARXIV-2606-06751 -->

持续kernel观察也可以把“供全rank比较的摘要”与“供局部确认的事件”分开保留，而不把完整trace全量搬到在线分析。一条[受限训练诊断分支](https://arxiv.org/html/2606.20374v1#S5)将CPU采样、框架stream事件和CUPTI活动交给独立processor，按kernel/stream/rank在窗口内找duration modes，以count/p50/p99构造近似分布供同parallel-role比较，原事件另存供人工定位。两个percentile不是任意真实分布的充分统计，shape、group或mode对齐失配时，摘要差异只提出嫌疑；长communication也可能是等待先前compute慢点，而非网络自己退化。

Iteration/phase/kernel自动检测并行缩小范围，不要求所有异常先过同一道门；作者pipeline-bubble案例三层自动都未报，最终仍靠人工trace与补充测试确认。CUPTI buffer/后台队列有预算，超载允许丢部分数据，不能由“现场未观察drop”推出永不丢或无扰动；原trace、采集覆盖/丢失状态与人工确认均计费。受测8/32GPU千step的低overhead不能当万卡统一SLO，生产个案与容量外推也不等全fleet误报率。摘要、时钟/stream或费用失配时，保Unknown、原metrics与有界完整trace，再核CPU/kernel/collective依赖，不让压缩分布或基础设施告警独自批准换节点、降采样策略或生产修复。

GPU直接发起RDMA时，host API span可能根本没有对应提交点；观测可下移到GPU必须写入的NIC doorbell。把device可见UAR页替换成CPU可监视的pinned proxy页，先记录producer index再转发，并异步取回相应WQE，能将QP、方向与bytes接回时间线。[受限SigmaTrace机制](https://arxiv.org/html/2610.24328v1#S5)恢复的是硬件队列提交，不是传输完成或上层因果责任：合并doorbell可由index恢复工作量，不补回已消失的独立时刻。批量解析须满足queue wrap及可见性前提，threshold处仍会等待，CPU polling、D2H、关联与日志均有扰动。支持域限已接入的driver/NIC/动态符号，host-NCCL的MoE观察也不自动验证GPU发起路径。无法完整映射或扰动过大时保原host/API、aggregate counters与Unknown，正式吞吐/尾延迟回无插桩对照，不以队列不平衡独自批准根因和生产变更。
<!-- source-family:SF-2026-ARXIV-2610-24328 -->

当所需证据只是每个 kernel 访问过哪些 memory objects，而不是每个访问地址的因果序列时，collector 还可把分析位置移到 device：在 GPU 上按对象计数，kernel 结束只回传聚合 map，避免 raw trace buffer 满后反复传 CPU、停顿和逐事件分析。这个 summary 能回答特定 working-set 问题，却已丢掉原事件次序，不能冒充完整 trace、并发 live-memory peak 或根因证明。[受限 device-summary 对照](https://arxiv.org/html/2602.22103v1)在 A100/RTX3060 与若干 DNN/语言模型上比较完整 profiling 过程，但 CPU 对照常单线程，NVBit 还包含 SASS 解析；倍数不能只归因 placement 或当作原任务吞吐。额外 helper、计数、驻留和 instrumentation 仍会扰动执行，开销随事件类型/数量改变，4MB 示例也不是通用上界。应绑定 capture scope、object identity、丢弃字段，并按相同事件/evaluator计收集、传输、分析及原 workload 的费用；需要完整时序、范围未覆盖或扰动不可接受时保留 raw trace/CPU分析、较粗采样与明确 unknown，不因 passive 未改程序数据就宣称零干扰。<!-- source-family:SF-2026-ARXIV-2602-22103 -->

调查对象变成整个人口时，还应把“在哪些trace里发现模式”和“用哪些trace检验模式”分开：先由样本提出可反驳假设，再通过结构化提取与cohort比较返回支持、反驳或未决，并让每项结论能映回原trace身份。Schema统计与短ID降低上下文和引用负担，却不使缺失值、提取结果或成功/失败标签变成无偏真值；同一corpus里的再次检验也不是独立外部验证。[有限群体诊断系统](https://arxiv.org/html/2605.21347v1)采用这种发现与调查分工，而不是用读过更多轨迹或生成更长报告证明根因。

诊断报告还须接受两种不同验收：证据与覆盖评价检查它是否说对，独立下游任务检查它是否帮助人或patcher改善系统。把各分析器输出汇成union参考能比较相对覆盖，却不能恢复所有未发现模式；LLMjudge偏好、人类评分与实际修复收益也可能不一致。有限专家干预的收益仍受小人口、任务域与固定时间预算限制，自动patcher的终点接近也不证明某种角色分解全面更好。抽样、提取、全部模型调用、验证、存储与修复回归均计费；证据不足、population漂移或净效用不合时保留人工抽检、固定cohort与原scaffold，不由分析器自行标记confirmed批准生产修改。<!-- source-family:SF-2026-ARXIV-2605-21347 -->

把trace交给人验收时，还可以先抽取直接支撑最终回答的page与片段，再在界面中恢复筛选、排序等可检查条件，而不是只展示长日志或一组来源链接。该视图由最终回答和轨迹共同派生，不能代替原observation/action记录：抽掉废弃分支可能同时漏掉反证，当前网页重放也不是历史页面的不可变快照。让用户直接检查或修订filter，是新的交互与执行，不会倒改原run做过什么；涉及副作用的重放仍须独立权限与隔离。

[HANSEL的受限人评](https://arxiv.org/html/2606.18671v1#S6)支持交互证据降低核查负担的可能，但准确率差异未显著，时间收益只在提交正确的子人口统计，错误回答仍会被部分用户信任。高亮及模型摘要只是定位线索，不是最小充分证据证书，也不让更高主观信心成为正确验收。原trace存储、证据抽取、页面重建/网络、人工修订与独立答案核验均付费；页面漂移、关键分支漏选或权限不合时，保原快照/full trace、人工外部核查与Unknown，不由更易浏览的证据批准原回答或自动重执行。

<!-- source-family:SF-2026-ARXIV-2606-18671 -->

### Trace 需要行为 Taxonomy，不能只有自由文本摘要

运行时日志若只保存 tool call 和自然语言说明，很难跨任务比较 Agent 如何探索、恢复和提交。Grounded behavior taxonomy 可以把行动分类、上下文、前后依赖和结果编码成可聚合 trace，使 evaluation 与 incident analysis 共享同一行为坐标。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13625 -->

Taxonomy 会压平边界行为，自动分类器也可能错标；现有大规模描述分析不能证明分类完备。未覆盖行为应保留原始事件并允许 taxonomy 演进，分类不确定时回退 raw trace 而非强行归类。

Taxonomy确定问题类型后，还应将一次execution、其中的单个occurrence与跨execution持续存在的engineering issue分开。一个[受限分阶段诊断流程](https://arxiv.org/html/2611.04507v1#S3)先为每个finding绑定要求、组件与原始证据，再按需修复的问题聚合并随新execution续证或修订；相同type不自动证明同一根因或可合为同一次修复。实际defect、可达但未观察harm的risk与没有可支持收益的waste也须分账，严重度不能代替诊断置信度，session重复计数不能代替distinct受影响人口。

这份issue生命周期仍需自己的验收，不能由分类匹配成绩代签：原研究的component/type匹配不核诊断文字、证据跨度、occurrence成员重合或修复是否有效，重复运行的binaryfinding一致也不证明稳定issue身份。一次无再现、一个新成功run或较少调用都不足关闭原issue，应另验受影响case、原成功case与相关版本。所有trace读取、分阶段模型调用、聚合/人审和修复后回归计费；证据或归并不可靠时保独立occurrences、rawtrace与人工triage，不由taxonomy数量、较高F1或severity分数批准根因已定位、修复完成或生产节费。<!-- source-family:SF-2026-ARXIV-2611-04507 -->

## 从 Linear Trace 到 Root-cause Graph

分布式请求与 Agent workflow 往往包含并行 branch、共享 tool、retry 和异步回调。按时间读取完整 trace 能恢复
“发生过什么”，却容易把靠近失败的 span 误认成原因；只让 LLM 总结所有日志又会把噪声、Prompt 长度和不可
复算判断一起扩大。诊断层可以在 immutable trace 上构建一个派生 dependency graph：

```text
versioned spans, logs and artifacts
+ harness / code / tool / prompt dependency priors
→ failure-node identification
→ backward causal slice over corrupted data/control flow
→ candidate responsible module and evidence subgraph
→ reproduce, patch, regression-test or abstain
```

Graph owner 只拥有诊断 view，不得改写原 trace；candidate root cause 也不能直接授权自动 patch。Dependency prior
错误会漏掉真实边或制造伪因果，并行 branch 的时间相关不等于控制依赖，black-box tool 还可能没有足够结构。
因此输出必须保留被排除/保留 span、规则/模型版本、置信与复现实验。Full-trace manual review 在高风险事故、
依赖图不完整或低频新故障中仍是正确旧方案；结构化 slicing 适合重复 pipeline 和可见度足够的系统。STRACE
提供了 structure-guided attribution 的实验性证据，不证明 observational trace 本身已经识别真实因果。

原trace暂缺可靠dependency graph时，诊断也可以先用两次prefill提出待检查的step：第一遍给每step保有界prefix，以NLL异常找symptom、attention提名上游候选；第二遍恢复这些候选与症状的完整内容，重算信号并按多症状一致性排序。这避免先生成长诊断文本，却不把“不解码”变成零推理费用，也不让attention或surprise成为因果估计器。[MASPrism的受限失败trace对照](https://arxiv.org/html/2605.07509v1)只支持该诊断view，短trace另法更好，混合成功/失败人口的误报校准仍缺；本地SLM与hosted API的时延差不能单归算法。Openweight信号访问、prefix遗漏、attention驻留、两遍完整计算与人工复原都付费；关键内容漏选、内部信号或校准不可得时保留fulltrace/显式graph和人工调查，候选rank不取得修复执行权，真实原因仍需受控重放与独立outcome验证。<!-- source-family:SF-2026-ARXIV-2605-07509 -->

Root-cause graph 之外还有一类更直接的审计问题：Agent 是否明知 system instruction 或 task rule，却在后续决策中
违背它。只检查最终 outcome 会把“偶然成功但过程越权”和“合规执行但环境失败”混在一起；只对单个 span 打分又
看不到 rule 如何跨对话、规划与 tool event 传播。一个受限的 trace auditor 可以先从版本化 instruction 中抽取
可检查规则，再以整条 trace 为 evidence 对每条规则作判断：

```text
versioned prompt / system policy
→ extracted behavioral rules with provenance
→ dialogue + decision + tool-event trace
→ rule-conditioned process judgment
→ deterministic effect receipt / human review for consequential actions
```

这样 outcome 与 process evidence 被分离，规则违反可以定位到具体 transition；代价是 rule extraction、judge
一致性、trace 隐私和存储成本。模型 judge 只能作为 sensor，不能替代确定性 authorizer 或真实 side-effect receipt；
规则抽错、instruction 冲突或 trace 缺失时必须输出 Unknown，而不是“未发现违规”。短且确定性的 workflow 仍应
优先使用状态机断言；语义 trace auditor 适合规则难以完全形式化、但所有关键事件均可见的路径。作者评估只支持
所测 Agent traces 的检测能力，不构成生产合规率。<!-- source-family:SF-2026-ARXIV-2603-23806 -->

### 从单一 Monitor Score 到多维、分权的运行证据

单一安全分数在 observer 可信、风险维度相关且只需粗粒度 gate 时便于部署；monitor 与 Agent 同源、可能共享盲点甚至串谋后，一个 scalar 会隐藏“目标一致但违反约束”或“推理看似连贯但 action trace 不一致”的结构。Trace owner 应保留 goal alignment、constraint adherence、reasoning coherence、safety awareness 与 action-trace consistency 等分维 observation，以及每个 observer 的身份和分歧。

这些 signal 可以由不同模型与 deterministic heuristic 分权产生，最终 gate 只组合有 provenance 的证据。分权降低单一 observer 控制全部判断的风险，却增加调用、阈值校准和相关失败；维度也不是安全真值。观察者意见不一致、输入超出校准域或高副作用 action 到来时，应回退最小权限、隔离执行和人工升级。

该结构为后续 root-cause graph 提供可追溯 observation，而不是直接宣称因果。作者 519 样本只属于 heuristic、intent analyzer 与多维评分组合的 attack/honest 实验；separation-of-duties 的结果来自另一次小样本运行，两个阈值仅有 20 和 7 个样本，不能合并成同一规模的分权安全证据。这些结果不证明开放生产环境的安全率，也不能证明模型调用彼此不存在共同盲点。

<!-- source-family:SF-2026-ARXIV-2604-03968 -->

过程进展还应与输出可用性和grounding分层：重复action、低信息增益、工具错误或成功空输出可发出早期warning，evidence存在却不保证答案受支持。[受限GAIA轨迹诊断](https://arxiv.org/html/2606.01365v1)将cheap online信号与离线语义/少量judge审计分开；warned run仍可恢复，相关性和相似度proxy不证明因果、正确性或应立即停止。额外记录、编码、judge与存储均计费，token/call也不等美元或能耗。信号失配时保留原trace、独立任务验收与受控预算，由Workflow决定干预；不能把诊断层直接升级为已验证的节费策略。<!-- source-family:SF-2026-ARXIV-2606-01365 -->

### 验证状态必须是带授权者的单调 Promotion

在单一可信 reviewer、低风险 artifact 中，给 claim 维护一个可覆写的 `verified=true/false` 足够直接；当作者、AI auditor、工具和人工共同参与时，同一个布尔值会抹掉“谁依据什么把状态提高到哪里”，也允许后来的低权限动作静默覆盖更严格的判断。Trace 因而不只记录 claim 与 source，还应把每次验证提升保存为不可变事件：

```text
claim + generating activity
→ evidence/access state
→ promotion event(grantor, authority, policy revision, evidence pointer)
→ current verification level
```

Promotion 必须单调并受 authority ceiling 约束。例如，AI 可以完成结构检查、来源定位或给出待审判断，却不能自行授予 human-confirmed 状态；vendor/source 被保存、artifact hash 匹配，也只证明字节身份和可访问性，不证明内容真的支持 claim。Validator 应拒绝没有生成 activity 的 claim、越权 promotion 和缺少 evidence pointer 的高等级状态，而不是在 dashboard 上补一个看似完整的标签。

这里单调的是不能被低权限覆写的提升历史，不是“结论一经验证永远为真”。证据撤回、版本变化或后续反例应追加失效/撤销事件，并使派生状态重新待审；旧事件仍真实记录当时谁依据什么作过判断。否则不可变ledger反而会把过期结论永久放行。

这种状态机提高了 provenance 的可追责性，却增加 schema、身份/密钥、CI、存储和人工 promotion 成本；它仍依赖 producer 如实记录，无法从图结构本身得到真值。缺少独立 reviewer、provider-signed witness 或可复核 source 时，应保留未验证 gap，并回退人工审阅或更低验证等级。单人、短生命周期且不触发发布决策的草稿可以继续使用简单状态，但不能把它复用于高风险 release gate。Exact-v1 的单仓库自举案例只证明其 schema/validator 能执行这些结构与权限不变量，不证明遥测诚实、跨团队适用或 claim 为真。

<!-- source-family:SF-2026-ARXIV-2607-25637 -->

一条检查记录晚于最后一次修改，能证明它检查了新版吗？假设测试启动后只读第 7 版的快照，运行途中第 8 版写入，随后测试才返回成功。按结束时间排序，读者会看到「修改、检查通过、宣布完成」；按实际读取的制品回查，这张回执只能给第 7 版作证。旧版通过的记录应保留，新版却仍缺一次针对自己的检查。

所以要先确认改动已落地，而不只看到工具启动或修改提议；再绑定检查实际读取的版本，才允许完成声明引用这份证据。[Soei的受限轨迹审计](https://arxiv.org/pdf/2610.39468v1)暴露last-edit/check、claim/proof与handoff遗漏的分歧，时间接近也不是同一依赖lineage；bounded history/tail cursor应显式留恢复缺额，不由hash chain推原事件真实、未漏或内容正确。单developer/单Copilot的45 sessions及规则classifier、小样first-author审查只限定观测，UI/smoke/probe均可算check，Verified读数不是代码正确概率。当前pilot主要path级，digest/H2、跨adapter与安全API多属规划，to-do粒度/覆盖不可见的人类check和覆盖写也限制分母；credential-pattern零残留不授任意PII已排除。采集/adapter、脱敏、ledger、人审与真正回归均付费，版本/ack/后验check或恢复范围不清时保Unknown、原始记录和独立重查，不让完成标签或时近span批准发布。<!-- source-family:SF-2026-ARXIV-2610-39468 -->

## 跨层 Trace 只能提出因果候选，不能自动证明根因

大模型服务的请求会依次穿过 host queue、runtime、CUDA launch、Kernel 与通信层；任何单层 trace 都可能把上游等待误判为本层瓶颈。系统应让同一 request identity 贯穿 NVTX/CUPTI/日志事件，先重建 call-chain tree 和时间有向关系，再通过重放、配置干预或受控对照验证 causal slice。这样用更高采集成本与时钟同步复杂度换取可操作根因；层间关联缺失、采样过稀或没有干预时，只能报告 correlation。`arXiv:2608.01975v1` 仅在作者环境中支持该诊断流程，不证明自动搜索得到的路径就是生产事故唯一根因。<!-- source-family:SF-2026-ARXIV-2608-01975 -->

受控对照必须先声明所隔离的变量。例如排查[动态 LoRA 的 runtime 路径](../part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么)，先确认 merge 后的有效权重与数值/质量边界，再比较同一 adapter 的 merged 与 dynamic 执行；之后在相同总负载下比较单 adapter 与混合 adapter，才能区分增量算子成本和混合调度影响。每组保存输入、实际输出长度、到达顺序、cache 预热/命中人口、precision、runtime/kernel revision 与 GPU 拓扑；换 TP 时设备集合和通信路径也进入对照合同。固定单实例 TP 的比较回答执行路径差额，固定总 GPU 预算的比较才可交给[Cost](./70-cost.md#推理成本)评估资源效率，不能把两份独立 merged 实例的吞吐直接与资源更少的共享实例比较。离线 kernel trace 只解释局部，在线队列、streaming 与 SLO 仍要独立测量；单变量改善后须回到原 workload 重验，不能由一张更整齐的时间线宣布性能问题已经解决。

### 从 Root-cause Hypothesis 到受限 Repair

Root-cause graph 缩小调查范围后，还不能把诊断直接提升为修改生产行为的权威。多轮 Agent 的下游症状可能由上游 tool error、环境漂移或模型判断共同造成，因此应把四类状态分开版本化：trace evidence 记录实际发生的 span 与 artifact；diagnoser 只提交带依据的 causal hypothesis；repair controller 根据 side-effect class、权限和回滚条件决定是否允许 patch/rerun；rerun result 再成为新的 evidence。

一次 rerun 成功会提高该修复路径的实用置信度，却可能来自随机采样或环境恢复，不能反向证明原 attribution 必然正确。这个分层获得可审计的 recovery loop，也新增 trace 隐私、schema coupling、诊断误归因和 repair authority 风险。短、确定、规则清晰的 workflow 仍适合人工或固定规则诊断；高副作用动作必须要求人工批准、独立 regression evidence 或 abstain。

因此，归因实验不能把独立重试当作对原 trace 的检验。应保存候选错误点之前的执行 prefix，只在其附近施加 diagnosis-specific intervention，再验证新的 outcome。Faithfulness gate 检查第一步重生成是否遵守修复计划：soft 模式仅记录判断，hard 模式拒绝偏离并有界重试。即使任务恢复，若靠无关改动绕开失败，也不能据此支持原诊断。

通过这种受控重放，outcome 从错到对只说明该 intervention 足以恢复结果，不证明它是唯一、最小的原因或最早因果起点。它增加重执行、判断器和环境恢复成本；oracle answer 不可得时，proxy verifier 的证据更弱。不可逆副作用、环境缺失或多处共同错误，应保留多个假设、人工审计或停止，而非强行产出单一归因。`arXiv:2606.09071v1` 的 §3–4、Appendix R 支持这一受限机制，不提供生产因果保证。

<!-- source-family:SF-2026-ARXIV-2606-09071 -->

同一个action内部也可能有互相补偿的错误，不能把失败简单分摊给所有字段。若修复能拆成target集合与数值update，可从同一状态执行原配对、各单项换reference及双换四组，固定loss观察交互；[受限component-replacement对照](https://arxiv.org/html/2610.26650v1#S3)中，误选了正常记录时，较温和的错误update反可少伤旁支，单独换成reference update会更坏。这个reference来自已知故障，不是唯一因果或在线可得答案。重组候选还需独立selection/evaluation观察，增加实际试执行；同fault的多次生成和换panel不等独立故障。恢复、四组执行、候选选择及未受影响记录回归均计费；reference缺失、动作不可分或效果不可逆时保多个假设、有限sandbox与人工检查，不凭单字段更正确或一次preview改善批准生产修复。<!-- source-family:SF-2026-ARXIV-2610-26650 -->

随机 policy 还留下另一层归因问题：即使不修复任何内容，只重新采样一个 action，也会重滚全部下游决策。因而单次“重跑成功”没有稳定比较基线。可以固定 factual prefix，以同一 policy 的重采样作为 null intervention，再分别改变 action、observation、context 或 policy，执行有界的多次 continuation，比较 outcome 分布及其不确定性；provider 在 temperature=0 时仍可能变化，应记录 replay action-match，而非声明精确重放。诊断层拥有比较与假设，不取得外部 effect 的重执行权限。

这一比较估计的是随机续跑中的总效应，不是当前步骤的直接效应：早期无关步骤也可能因重新采样后面的关键决定而显得有效。选择最后一个仍具有可辨效应的重决策点，或用有预算的 coalition/Shapley 估计拆分交互，是不同归因分支，不能宣称已找到普遍唯一原因。[Causal Agent Replay 的受控 SCM 验证](https://arxiv.org/html/2606.08275v1)只覆盖 planted cause 与 mocked tools；有限样本区间、judge 噪声、多个步骤及额外 rollout 成本都会限制判断，matched continuation randomness 仍未被其实现解决。真实不可逆动作、环境无法重建或预算不足时，应保留多个原因与 unknown，回退人工调查；确定性的短流程仍先用状态机断言和固定重放。<!-- source-family:SF-2026-ARXIV-2606-08275 -->

当系统尚未拥有可靠 dependency graph 时，还可以先从 raw trace 中检索相似成功/失败记录，由 judge 生成受限
标签，再学习“当前执行偏离成功轨迹分布的哪里”。这形成另一条诊断演进：

```text
raw trace search
→ versioned judge labels
→ success-manifold / deviation model
→ suspicious span or transition
→ reproduction and root-cause confirmation
```

它比固定阈值能利用跨 span 模式，却把 retrieval corpus、judge、embedding、成功定义和 distribution drift 都
写入诊断状态。Deviation 只定位异常，不证明因果；新版本产生的合法路径也可能被旧 manifold 误报。因而结果
只能缩小调查范围，必须回到日志、artifact、复现和 regression test。低频新故障或 judge 无法校准时，规则与
人工 full-trace review 仍是正确基线。

### 动态模型路由需要独立 Route Receipt

只记录最终模型名，在静态单模型服务中足够；动态路由会让候选集、策略版本、预算、租户约束和健康状态共同决定选择。每次路由应生成 receipt，保存候选快照、约束、策略 revision、选择结果、fallback 与可披露 provenance。Router 拥有选择动作，receipt 只记录事实，release/cost owner 决定是否接受该路径。

完整 receipt 增加存储、隐私与延迟，并不能证明被选模型最好；低风险固定路由可保留简化日志。字段缺失或策略不可重放时，只能诊断最终调用，不能声称重构了决策。现有 exact-v1 只支持作者的动态路由设定。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01710 -->

当结论会驱动真实 action 时，线性 trace 还要升级为 claim-centered evidence graph：每个 claim 指向所用 observation、变换和 policy revision，再连接 action proposal、实际 artifact 与独立 validation。Trace owner 保存“发生了什么”，graph view 表达“哪个证据支持哪个决定”，validator 只确认声明的后置条件；任一边缺失都不能由最终成功反推补齐。它增加 lineage 与 join 成本，却使局部证据撤销可以精确失效下游决定。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18398 -->

### Trace Optimization 必须把成本与规则决策写入同一证据对象

完整保存原始 trajectory 在规则少、成本低或审计风险高时最可靠；当 Agent run 变长后，仅凭最终成功与总成本去删除步骤，会混淆“补回缺失依赖的必要 repair”和“对结果无影响的昂贵绕路”。一种受限演进是把 child trace、逐步 billed cost 与 rule type 固化为同一 TraceCard，再让 preserve、prune 与 repair rule 对这个版本化对象提出变换：

```text
immutable parent trajectory
-> child trace + per-step cost + rule type
-> preserve | prune | repair proposal
-> replayed task outcome and cost receipt
-> accept rule revision or retain parent
```

这让成本优化拥有可回滚 lineage，但 rule 命中不是因果证明。现有实验只有 30+30 tasks、单一 model/seed；在 17 个 baseline-success held-out tasks 中，只有 2 个匹配两条 learned prune rules，preserve rules 还出现 3 个跨 benchmark 回归，部分 heuristics 没有得到验证。没有稳定 child trace 或 cost attribution 时，不应自动蒸馏、剪枝或把失败归因给某一步，而应回退原 trajectory 与人工 rule review。低成本 preserve path 与 cost-aware prune 因此是并存分支，不是后者对前者的替代。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-23853:start -->
TraceCard 只有在变换前后同时保存行为与成本 receipt 时，才足以承载可审计的 trajectory optimization。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-23853:end -->

### 条件化机制分支与共存边界

最后检查三种容易被一张执行图混淆的关系：动作由谁授权、编译改写后怎样关联原算子、答案与资料究竟有什么关系。它们都需要provenance，却不共享一种真值；有了这些身份边界，才谈得上为replay分配预算和追踪污染传播。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-09692:start -->
agent telemetry 必须把 authority graph 与 causal execution graph 分离，并在调用时绑定 durable delegation_id、re-delegation lineage、normalized action/resource semantics。

原因是一次授权可以覆盖多个互不相干的调用，一条调用链也可以跨越重新委派后的不同授权。[委派观测模型](https://arxiv.org/html/2606.09692v1#S2)因此在执行时绑定授权成员关系，再沿重新委派关系闭包查询；不是从trace_id或相邻时间倒推权限。还须保存谁可签发ID、principal绑定与跨工具动作/资源词义，仅把字符串放进baggage不够。它补可追责结构，不推断意图、不替代执行时authorizer；缺少捕获或一致性时保留未覆盖范围。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-09692:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-10937:start -->
Compiler rewrite provenance面对另一种身份丢失：融合会把多个原算子映成一个节点，最终输出相同并不能反推出消失的中间节点。[Covan原型](https://arxiv.org/html/2606.10937v1#S4)从前端operator anchor形成行为span，在融合时汇集、拆分时复制，并以可观察动作关系解释lineage；这不是只凭最终tensor值逆推出唯一编译历史。它与显式ID是分层补充，代价是改写边界与metadata维护；其原型支持域不构成任意编译栈的保证，映射不齐时保留原IR和未知关系，而非制造一一对应。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-10937:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-14805:start -->
#### 预测器只能分配 Replay Budget，不能确认因果

长 Multi-Agent trace 中，逐条重放所有 branch 最可靠，却会让 counterfactual replay 成本随参与者和分支数增长。诊断层可以先把 immutable events 编译成保留数据/控制依赖、agent/tool identity 与 commit boundary 的 knowledge graph，再用经过校准的 predictor 为最可能改变归因的节点分配 replay budget。Graph 与 predictor 只拥有证据排序权，真实 replay、环境回执或人工调查仍拥有因果确认权。

这种两阶段路径降低平均重放成本，却可能因图缺边、训练分布漂移或 predictor 过度自信错过根因；“预测 replay 会失败”不是零重放证明。作者结果只覆盖其 trace 与 oracle 设置，关键安全事故、低置信候选或依赖不可见时应回退 full replay/人工审计，并保留未检查 branch，而不能把预算优化写成因果结论。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-14805:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-26449:start -->
生产者写下本次检索返回的文档版本，读者才能把一次回答的引用沿链追到原文。设两份文档都写了相同日期，回答只引第一份。拿掉第一份后答案不变，可能只是第二份接替了它；反之，删掉一份误导材料也可能让答案大变。影响大和内容正确不是一回事。

生成式答案还须分开“取回了什么、声称引用什么、去掉哪份材料会改变输出”。[ProvenAI的受限审计](https://arxiv.org/html/2606.26449v1#S3)保存三类身份并逐资料消融，用答案/引用集合的表面变化近似影响；这个proxy不是逐token分布，也不证明句子被资料支持。没有表面变化可能是冗余证据或argmax未变，低proxy不能直接叫无影响或幻造引用；应保留原上下文、生成设置和重跑费用。显式citation与人工支持核查仍是基线，不能被影响分数替代。 无法按原版本重放时，只报告可核的检索、引用和逐句支持关系，把消融影响留为未知；原文也不可得时，连支持关系都不能签。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-26449:end -->

### Contamination 先表现为 Control-flow Divergence

不确定或被污染的 evidence 未必直接出现在最终答案，它可能先改变 decomposition、routing、tool choice 或 retry path。因而 provenance 不能只跟随文本片段，还要穿过 artifact transformation 与 workflow edge，记录相同输入下控制流何处首次分叉。该图能定位传播链，却受 synthetic corruption model 与 trace completeness 限制；缺少因果 intervention 时只能报告关联，不能把 divergence 自动解释成根因。

<!-- source-family:SF-2026-ARXIV-2604-27586 -->

### Failure Attribution 必须从阶段定位升级到可证伪的因果候选

终局 task failure 只说明某处出错，不能指出是 perception、planning、tool、environment 还是 recovery。先把 trajectory 分解为带输入、状态、动作、observation 与 commit 的 stages，可以定位最早异常阶段；但“与失败同时出现”仍只是相关。

当失败标签稀缺时，可以只用成功轨迹拟合连续时间 reference flow，再以失败轨迹偏离该流的位置生成 anomaly candidates。这个 one-class 路径避免先编造失败 taxonomy，却依赖成功样本覆盖、表征与时间对齐；conformal threshold 只校准检测率，不证明偏离步骤是根因。高风险诊断必须用 replay、干预或 counterfactual 验证，证据不足时保留 multiple candidates。

CLI coding-agent 与受控 benchmark 的结果只支持各自轨迹和模型，不能外推为通用 failure prevalence。低成本 final-only metric 仍适合回归总览，但不能承担修复归因。

<!-- source-family:SF-2026-ARXIV-2607-09510 -->
<!-- source-family:SF-2026-ARXIV-2607-12747 -->

## 本章在知识树中的位置

本章完成 Evidence Plane 的三种信号。下一章使用这些 evidence 回答经济问题：资源时间如何转成一次训练、一次成功请求和一个满足 SLO 的 token 的真实成本。

## 从机制演进到系统设计

Trace 从请求 spans 演进到跨 model、tool、workflow 和 environment 的语义因果链后，必须同时记录执行顺序、数据/状态依赖、版本与外部 effect。只有这样，终局 failure 才能回溯到首次有害 commitment，而不是把相关步骤误当原因。

更细 trace 提高 replay 和 attribution，却带来数据量、隐私、采样偏差和跨系统 clock/identity 问题。关键 action 与 state transition 需要不可丢的 receipt，普通高频 span 可以采样；trace 缺口存在时只能缩小 claim，不能由流畅 narrative 补全不存在的事件。

## 自检问题

1. Trace 比分散日志多提供了什么信息？
2. 为什么不应给每个 token 创建 span？
3. Continuous batching 为什么需要 span links？
4. Head 与 tail sampling 的偏差分别是什么？
5. Metrics、Logs、Traces 如何通过 identity 关联？
6. 为什么 GenAI semantic conventions 需要版本边界？

## 小结

Trace 让请求经过多个控制面和数据面时仍保留 causal context。好的 tracing 记录关键边界与决策，而不是最大化 span 数量。下一章将可观测事实转换为成本归因与优化约束。


## Review notes

- `SF-2026-ARXIV-2610-39468` — Daily2026-10-31/Oct30，1+2+2=5；root R57实际读exact-v1采用核心/评价/直接反侧，currentnotice/Fri30及当窗v1核；作者复用有效必要，仅actualowner具体差额深入。正文保权限/数值/人口与全费，不授通用安全、完整实现或生产SLO；未核代码/复现。root窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2606-20374` — Jun20补Jun19；v1 §3–10/A/C/D必要见A122，原2+3+2=7。只双路径摘要/原事件与分层嫌疑→人工确认，保KDE/lognormal假设/同role非同workload、auto漏报、partialdrop和<2%受测域；不授自动修复/全fleetSLO，未核部署/代码/复现，PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-06751` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06751v1) §2–6关键会计/直接反例与有限评价，2+2+3=7。只max-prefix分账与heavy-profiler路由，保aligned/residual-closed阶段、rank-local而非跨host span、(10,0)/(0,10)不可识别、forward/device下游暴露与role/prefetch边界；不授因果根因、自动修复或生产误报保证。root已实际必要源/当前Mycroft与SigmaTrace完整两侧核并授本两段+自身末注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §5唯一非writer实际POST已通过，指定窄位已释放，不预DAY。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2606-04193` — Daily2026-06-05补Jun04，[Notarized Agents exact-v1](https://arxiv.org/html/2606.04193v1) §3–8必要域，2+2+2=6；安全与owner缺口深入。只采用receiver evidence producer、token绑定owner加密及单份验真/检索集合完整性分责；保informal信任假设、discovery-only、service replay/秒级去重无强freshness、metadata/key与mock非SLO/异步非提交限制。reader R21必要Source/actual-owner/PRE通过，root明确新窄授原两段加唯一replay句；作者已实际保存并完整自读，reader R23唯一非writer actualPOST通过，整合生效且窄位释放；本次仅同步既成事实，不重写正文/第三POST、不授DAY。未运行代码、核密码实现或复现实验。

- `SF-2026-ARXIV-2606-01365`：2+1+2=5；exact-v1 III–VIII/TI–II必要；progress/output/grounding分层，保warn后恢复、相似度proxy和10/30选样audit，不采在线节费干预。 未核实现或复现。独立Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2610-26650` — Daily2026-10-21，exact-v1 §3–7/Limitations必要域，2+1+2=5。仅reference-relative component交互与配对修复，保已知故障reference/双panel、故障cluster与4次对2次执行费用及不可逆退路；未核代码或复现。root R-A22、独立R146必要Source/实际owner/完整PRE通过，root已原样保存并完整自读直接两侧/本人注，待一次非writer实际POST，不预日级验收。

- `SF-2026-ARXIV-2610-24328` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.24328v1) III/IV-B–D/V/VI-A/E/VIII必要，2+2+2=6。仅GPUdoorbell proxy/deferredWQE观测责任；保producerdelta非原timestamp、queue/fence、host/GPU证据与有限硬件支持、全部采集扰动。root R-A17/独立R115必要Source/actualowner/完整PRE通过，已原样真实保存并完整自读新增/直接两侧/本人注，非writer实际写后复核R117已通过并生效释放，仅行政同步；未核代码/复现，不预日级。

- `SF-2026-ARXIV-2605-21347`：Daily2026-05-22补查，Insights Generator exact-v1 §3.1–3.6/Alg1、§4.1–4.4/T1–2、§5，2+2+3=7。只采用样本提假设与corpus调查、报告grounding与独立修复效用分层；union-gold不独立、LLMjudge和专家评分不一、小n/SSB专域及额外分析费用近正文，不授confirmed因果真值或生产修改权。root已实际必要Source/date/Ch69具体差额与A14逐字PRE通过，本两段保存待一次真实非writer POST；未核artifact或复现。 保存态完整新增、完整直接两侧与本人注已由root真实非writer POST通过（本日SUP_REVIEW R17），指定窄位释放；前述待POST仅历史过程时态。本次仅同步既成事实，不重开Source/正文或预授DAY。

- `SF-2026-ARXIV-2605-07509` — Daily2026-05-12补May11，MASPrism exact-v1必要§3/4/T1–5/5，2+2+2=6。只采双prefill选择性恢复与diagnostic routing，保failed-only误报校准缺口、prefix遗漏、AG反退、OOM混杂和local5090/hosted API不同协议，全部模型访问/驻留/人工费用；未核代码/复现。reader必要Source/actual owner/逐字PRE通过，root单段窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- Work“AI Engineering”首次对话审计（2026-10-13）：采用 GPU 时间线/counter/reference-run 分层、采集入口与采集窗口分离、multi-LoRA/TP 对照身份。Primary evidence：[Nsight Systems User Guide](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) 的 Focused Profiling、CUDA Trace、CLI lifecycle 与 Launch Processes in Stopped State；[Nsight Compute Profiling Guide](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html) 的 Sections/Replay；[vLLM v0.11.0 Profiling](https://docs.vllm.ai/en/v0.11.0/contributing/profiling.html) 的 worker/launch、离线与 server 示例。正文对照设计属于工程推导，不是官方 benchmark 或故障定位结果；未在 GPU 上采集、运行命令或验证生产 PID attach，不授特定硬件/TP 性能、通用热附着或生产 SLO 保证。功能目录与版本化 CLI 不逐项搬入长期正文。

- `SF-2026-ARXIV-2601-18345` — Daily `2026-01-28` 增量；[exact-v1](https://arxiv.org/html/2601.18345v1) §4/5.2–5.3，repo 观察 channels 与 draft population 的测量差额，3+1+2=6；本文引用切片不是独立重现，标记不唯一识别 model/human oversight。jan28_review 实际必要原源/owner/PRE通过，root先授窄锁；jan28_review 实际完整局部邻接、新两段与自身末注POST通过，不授DAY；未核artifact或复现实验。

- `SF-2026-ARXIV-2601-01215` — Daily `2026-01-07`；[MemoryDynamics exact-v1](https://arxiv.org/html/2601.01215v1) §3.2/3.3/3.5、4.1–4.3、5.3–5.5及必要language/budget/aggregate补段。3+1+2=6，shape-normalization/DTW与capacity风险的测量反证缺口深入；保baseline/cummax/unit-peak/clock损失、tracemalloc scope和已排除的OOM/timeout/instrument错误，不授N5/r10的tail保障。root实际必要源与Ch69 owner写前及实际一段、邻接与末注非作者POST通过；未运行代码或复现。

- MAESTRO（`arXiv:2601.00481v1`）：实际审阅 §3.1.1/3.1.2、§4.1/4.3、§5.1 与 A.2.2，采用统一 schema 与 provider/transport/framework 字段 exposure 的区别；12 个 predefined instances 的有限运行与 Jaccard/LCS 不证明生产可移植性或因果归因，hardware/precision 为 Not Disclosed。root 非作者必要源→owner 及实际写后复核通过。https://arxiv.org/html/2601.00481v1

- `SF-2026-ARXIV-2604-21361`（Status: Experimental）：exact-v1 支持“功能与吞吐正常而 timestamp 因果顺序已错误”的受控多节点案例；作者观察到的具体 skew 转折绑定其 pipeline、同步与 instrumentation，不是生产告警常数。https://arxiv.org/abs/2604.21361v1

- `SF-2026-ARXIV-2604-23853`（Status: Experimental）：exact-v1 支持 child trace、逐步成本与 rule type 组成 TraceCard，并在作者 30+30 task contract 中评估 preserve/prune/repair；不证明启发式规则具有跨模型、跨 benchmark 的稳定因果有效性。https://arxiv.org/abs/2604.23853v1

- **TraceGuard（arXiv:2604.03968v1；Status: Experimental）**：exact-v1 Table 2 的 519 样本属于组合 detector；Table 5 的 separation-of-duties 来自 earlier run，两阈值样本量分别为 20/7，不能混作同一规模证据；不证明 observer 独立、攻击覆盖完备或生产安全率。https://arxiv.org/abs/2604.03968v1

- `SF-2026-ARXIV-2606-22698` — primary `arXiv:2606.22698v1`；Method=`arXiv:2606.22698v1 §3 Approach`；Evaluation=`arXiv:2606.22698v1 §4 Experiments; §4.3 Evaluation`；Non-proof=`arXiv:2606.22698v1 §7 Limitations`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- Trace success-manifold deviation diagnosis（Status: Experimental）:
  https://arxiv.org/abs/2607.12747v1

本章承接 Part V 请求状态机，并为 Part VII tool/workflow trace 留出扩展：Agent trace 会增加 context retrieval、planning、tool side effects 与 human approval，但沿用相同 propagation 原理。

官方入口：

- OpenTelemetry signals: https://opentelemetry.io/docs/concepts/signals/
- OpenTelemetry tracing: https://opentelemetry.io/docs/concepts/signals/traces/
- OpenTelemetry semantic conventions: https://opentelemetry.io/docs/specs/semconv/
- STRACE / From Noisy Traces to Root Causes（structure-guided root-cause attribution；Status: Experimental）:
  https://arxiv.org/abs/2607.07702
- AgentDebugX（exact v1 + event-time commit；Status: Experimental）：https://arxiv.org/html/2607.18754v1
  - 证据边界：184 localization traces、73 个 initially failed GAIA tasks；strict exact-step attribution 仍低，一次 rerun 不能证明因果归因或跨框架安全性。

### Daily integration evidence trace

<!-- daily-books-trace:SF-2026-ARXIV-2607-25637:start -->
- `SF-2026-ARXIV-2607-25637` — Daily [2026-07-29](../../papers/2026/07/29/README.md)；primary `arXiv:2607.25637v1`；正文锚点“验证状态必须是带授权者的单调 Promotion”。本章吸收 grantor、authority ceiling、单调 promotion event 与“artifact 可访问性不等于 claim truth”的边界；单仓库自举案例不证明跨组织 truth verification。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25637:end -->

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24626: `arXiv:2606.24626v1`; exact-v1 URL=`https://arxiv.org/html/2606.24626v1`; Method=`https://arxiv.org/html/2606.24626v1 — §2 Methodology: SAFARI`; Evaluation=`https://arxiv.org/html/2606.24626v1 — §3 Experimental Setup; 4 Results; A/B/C appendices`; Non-proof=`Who&When/TRAIL GAIA、1M/25K token budget 与给定 toolbox 不证明生产 trace schema、并发因果或根因真实性；缺证据时返回 unknown 并交给人工 trace drill-down。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26449**：Primary `arXiv:2606.26449v1`；Method `https://arxiv.org/html/2606.26449v1 — §ProvenAI provenance-native trace schema and evidence links`；Evaluation `https://arxiv.org/html/2606.26449v1 — §Generated-answer trace/evidence evaluation`；未证明边界 `https://arxiv.org/html/2606.26449v1 — §Trace completeness depends on instrumented producers; provenance does not imply source truth`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-09692:start -->
- `SF-2026-ARXIV-2606-09692` — Daily `2026-06-09`；primary `arXiv:2606.09692v1`；Books review `books-review:SF-2026-ARXIV-2606-09692`。

  **已吸收的语义增量：** agent telemetry 必须把 authority graph 与 causal execution graph 分离，并在调用时绑定 durable delegation_id、re-delegation lineage、normalized action/resource semantics。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09692:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-10937:start -->
- `SF-2026-ARXIV-2606-10937` — Daily `2026-06-10`；primary `arXiv:2606.10937v1`；Books review `books-review:SF-2026-ARXIV-2606-10937`。

  **已吸收的语义增量：** 在 Trace 章节补一段 compiler rewrite provenance：non-injective transform 后由 observable behavior 重建 lineage；显式 ID 仍与其共存。
<!-- daily-books-trace:SF-2026-ARXIV-2606-10937:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14805:start -->
- `SF-2026-ARXIV-2606-14805` — Daily `2026-06-12`；primary `arXiv:2606.14805v1`；Books review `books-review:SF-2026-ARXIV-2606-14805`。

  **已吸收的语义增量：** 长Multi-Agent trace应编译成event knowledge graph，并用校准predictor分配稀缺counterfactual replay budget；预测只排序证据，不替代replay oracle
<!-- daily-books-trace:SF-2026-ARXIV-2606-14805:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20374:start -->
- `SF-2026-ARXIV-2606-20374` — Daily `2026-06-19`；primary `arXiv:2606.20374v1`；Books review `books-review:SF-2026-ARXIV-2606-20374`。

  **已吸收的语义增量：** ARGUS以CPUstack/框架stream事件/CUPTI三通道、perhost processor、count/p50/p99近似摘要与原Perfetto双路径收窄同角色rank/time，L4/L5人工和定点测试确认；不授network/storage统一因果图、自动修复或“降采样保关键span”已实现。允许预算不足partialdrop，保有界采集扰动、模型配置/8–32GPU量测与万卡case/外推不同证据权限。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20374:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-12747:start -->
- `SF-2026-ARXIV-2607-12747` — Daily `2026-07-15`；primary `arXiv:2607.12747v1`；Books review `books-review:SF-2026-ARXIV-2607-12747`。

  **已吸收的语义增量：** 新增证据边界：A latent continuous-time trajectory model learns normal flow from successful traces; deviations on failed traces yield step attribution, with conformal detection controlling thresholds. 该 delta 已进入 `books/part-06-ai-infrastructure/69-trace.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-12747:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-18754:start -->
- `SF-2026-ARXIV-2607-18754` — Daily `2026-07-22`；primary `arXiv:2607.18754v1`；Books review `books-review:SF-2026-ARXIV-2607-18754`。

  **已吸收的语义增量：** 新增证据边界：Typed trace capture feeds a multi-turn debugger that narrows agent, step and failure class; the diagnosis is converted into a bounded repair and evaluated by a single rerun. Failure taxonomy and framework integrations are extensible surfaces rather than model truth. 该 delta 已进入 `books/part-06-ai-infrastructure/69-trace.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-18754:end -->

- `SF-2026-ARXIV-2601-09258` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09258v1) §4.1.1–4.1.3、§4.2/5–6/8。6分具体采集接口gap深入，采用 CPython frame→semantic GPU range/API 及 logical rank→physical device 关联；支持域/隐私维护与 unknown fallback 是工程推导，不冒称全解释器、framework、权限或 native 路径实测。scheduler 未进 predictor，normal-baseline warmup/阈值及 suspicion 非 cause；不采用零开销、request SLO 或生产诊断保证。root 已实际必要源/目标 owner 写前核通过，实际新增一段、前后衔接及末注非作者 POST通过；未运行 artifact 或复现实验。

- `SF-2026-ARXIV-2602-22103` — Daily `2026-02-27`；[PASTA exact-v1](https://arxiv.org/html/2602.22103v1) §3/§5.3/§7，blocks34–35/102–104/127。2+2+2=6，device-summary collector位置差额深入；仅kernel访问对象聚合，非完整时序/live峰值/causaltruth；CPU单线程与SASS解析混杂、capture scope/扰动/全profile费用及rawtrace回退近文。root必要源/actual owner PRE通过并授单段窄锁；作者正文/完整邻接/自身末注已实际顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放；未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2603-17445` — [IET v1](https://arxiv.org/html/2603.17445v1)必要方法/评价/直接限制；[current v5](https://arxiv.org/html/2603.17445v5)仅受影响registry/观察token/segment与诱导转移、关键评价和非对抗反侧。采用合作式文本来源恢复接口，不采完整execution/通信拓扑、因果责任、抗伪造、无损或生产SLO；保人口/quality回归与全费，未核代码/复现。

- `SF-2025-ARXIV-2509-03018` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.03018v1)S3–S9/Alg1–2/T1–5/必要caption，2+2+2=6。只运行中CCL多阶段进度与阻塞传播的trace证据；保有限rank触发/不对称语义、可疑非根因、时钟分母/生产FPR未知及collector全费。未核NCCL补丁/日志/像素/复现，不授自动修复或生产SLO；root57必要Source/具体owner/79.1原逐字PRE及本精确位通过，本一段/独立marker/本人注已真实保存并自读完整两侧，root61一次实际完整新增/完整两侧/本人注非writer POST已通过，精确位即时生效释放；本注仅同步既成事实，不预DAY。

- `SF-2026-ARXIV-2606-18671` — exact-v1 §4–9/T2/studyprotocol必要域，2+2+2=6深入；仅trace→interactive evidence派生view与live-replay/历史事实分责，保选成功人口/准确率不显著/88correct时间/错误仍信与全费，未核软件实现或复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2611-04331` — Daily2026-11-05窗Nov04，2+2+2=6；消费root R56唯一必要/actualowner/完整两段PRE，[exact-v1](https://arxiv.org/html/2611.04331v1)。作者实际读当前完整双肩及相关交接接受；仅compiledbinary/probe与issue-commit非完成、跨runcounter对齐、低扰动非零/独立reference和正确性回归、工具硬件身份/Agent搜索全费，不抄同步修改recipe。未核实现或本人复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04507` — Daily2026-11-05窗Nov04；2+1+2=5；exactv1/currentv2仅notice；S123 §3–7必要及S124 actualgap深入/完整两段PRE；session/occurrence/跨executionissue与taxonomy匹配分责，保evidence/member/fix未验、binary稳定非identity、selected cohort与全费。消费唯一非writer必要/actualowner/完整PRE，作者亲读实际完整双肩接受；未核实现或复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。
