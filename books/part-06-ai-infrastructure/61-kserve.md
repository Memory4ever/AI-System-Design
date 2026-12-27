# 第61章 模型服务声明式控制面：以 KServe 为例

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-KSERVE`
**Legacy Chapter:** Ch57
**Status:** 本版定稿

**Roadmap Intent:** 管理 desired state、Runtime compatibility、网络、扩缩容与 revision lifecycle。

## 本章要回答的问题

推理引擎已经能启动 HTTP server，为什么还需要 KServe？`InferenceService`、`ServingRuntime` 与实际 model server 分别负责什么？它与第 53 章的 KServe LLM 有何边界？

本章的核心判断是：**KServe 将模型服务的 desired state、runtime compatibility、网络、扩缩容与 revision lifecycle 声明化；它管理服务，不重新实现模型推理。**

[第 60 章](60-training-operator.md)协调的是有终态的训练任务，本章协调的是要持续接请求的服务。假设问答服务 `R2` 已获小流量验证的授权，提交了新服务声明，UI 却只显示一个绿色的 `Ready`。它对应的是旧服务 `R1`、已启动的 `R2` 进程，还是已经验证可接流量的 `R2`？沿[服务与执行模板](#三个核心对象)、[分阶段就绪](#readiness-不是进程存活)、[按 revision 对账](#desiredapplied-与-observed-不能压成一个-ready)读到[发布与回滚](#发布流量与回滚)，就能定位这个绿灯的含义。

> 时效边界：本章主线依据 2026 年 7 月 KServe 0.18 官方文档。后文版本分支另标。该版 control plane 明确区分标准 `InferenceService` 与面向高级 LLM topology 的 `LLMInferenceService`；部署模式和 CRD 字段必须按实际版本核验。

## 从容器到服务契约

若只有一个模型、一个 runtime，流量稳定且维护时允许短暂停服，直接运行服务器通常已经够用。到了需要新旧版本共存、可以回滚并持续验收的服务，一个运行中的容器不能回答：

- 加载的是哪个不可变模型版本？
- runtime 是否支持该 model format 与 protocol？
- 新 revision 如何接流量与回滚？
- readiness 是否表示模型真正可服务？
- 零副本、冷启动和 autoscaling 如何处理？
- tenant、Gateway 和 observability 如何接入？

KServe 在容器之上增加声明式服务控制面。

## 三个核心对象

```text
InferenceService
  what model/service is desired

ServingRuntime / ClusterServingRuntime
  how a model format is executed

Kubernetes / Knative resources
  where the resulting workload runs
```

`ServingRuntime` 是 namespaced 模板，`ClusterServingRuntime` 是 cluster-wide 模板。它们声明 image、supported model formats、protocol 与 Pod template。`InferenceService` 引用模型 URI、format、runtime、resources 和服务策略。

Runtime 自动选择可减少配置，但生产环境需要冻结 runtime name/version/image digest；“兼容某格式”不等于任意版本行为一致。

## Control Plane 与 Data Plane

KServe controller 读取 CRD 并创建 Deployment、Service、Gateway API/Ingress、HPA/KEDA 或 Knative resources。真正的请求仍由 model server 和网络 data plane 执行。

```text
Registry model version
→ InferenceService spec
→ validation / reconciliation
→ runtime workload + network
→ ready endpoint
→ traffic and observations
```

Controller 健康不等于某份desired state已经收敛，更不证明模型logits正确。需要先核对该service revision的协调结果，再由发布gate检查artifact digest、tokenizer/config、runtime conversion与golden-input regression；控制进程健康、服务可达和模型行为是三层证据。

当模型文件专供一个服务使用时，随服务回收持久卷能减少残留。若多个 InferenceService 共用一个预热缓存，最后一个服务暂时消失只是消费者变化。KServe v0.15.1 的 [#4390](https://github.com/kserve/kserve/pull/4390)移除了控制器根据这条信号删除共享 PVC／PV 的分支。缓存由独立的生命周期管理承担留存、容量和回收义务，服务仍须在接入时验证自己引用的资产。

共享卷先要匹配正确的源资产。[KServe v0.15.0](https://github.com/kserve/kserve/blob/v0.15.0/pkg/apis/serving/v1alpha1/local_model_cache_types.go#L67-L82) 把 rc1 的裸字符串前缀改成路径边界判断：双方各去掉一个尾斜杠后，只接受相同 URI 或由 `/` 分隔的子路径，不会把相邻名称当成同一源。匹配只决定能否引用该缓存；实际挂载和制品版本仍须独立核验。

[#4398](https://github.com/kserve/kserve/pull/4398)在存储 URI 匹配后继续检查显式指定的节点组是否属于该 ModelCache，未指定时取缓存的首个节点组。测试验证未匹配时不注入缓存标签和 PVC 注解。上线还要核实际挂载和模型版本。共享卷增长需要容量上限与回收策略，节点组或版本对不上时，可回到已经验证的专用模型加载路径，重新走存储到发布的验收。

## Readiness 不是进程存活

模型服务的 readiness 至少应区分：

```text
process alive
→ artifact reference resolved
→ filesystem mounted
→ required bytes materialized or deferred-read budget admitted
→ model loaded
→ kernels/runtime initialized
→ warmup passed
→ representative datapath verified
→ route eligible
```

若在 model load 前接流量，会制造冷启动失败；若永远等到所有 cache warm up 才 ready，又可能拖慢恢复。平台需要按
workload 选择 readiness contract，并让 Gateway 只路由到 eligible revision。

例如 `R2` 的“端口已监听” probe 可能在权重仍加载时就通过；换成只验证一条短 prompt，也未必覆盖尚未读取的远端文件或之后要提供的另一个 adapter。Readiness 应声明 probe 覆盖了哪些模型与数据路径，以及剩余延迟读取是否在预算内，而不是追求无边界的“全部可能请求都已预热”。[第 66 章](66-evaluation-system.md)判断任务质量；这里核实的是实例在声明范围内具备服务条件，不代表已经有入口请求命中。

对固定 endpoint、可预先物化的 `R2`，可以跳到[按 revision 对账](#desiredapplied-与-observed-不能压成一个-ready)。下面两条分支分别回答：batch job 怎样成为可注册端点，以及延迟拉取怎样改变可读性和节点缓存的责任。

底层若由批调度器启动模型，作业接受、服务注册与可接流量又是三个事件：控制面提交job，启动脚本回报job identity、node和模型能力，端点registry再以健康观察决定是否路由。[一个Slurm桥接分支](https://arxiv.org/html/2511.21413v1#S3)展示这种生命周期适配，不要求调度器本身理解每个token；但提交成功后才建立内部job记录并非原子事务，配置同步和延迟也不能证明并发注册、端口分配或重试无竞态。例如第一轮启动超时，控制器建立了第二轮，第一轮的注册消息却迟到。两轮若只按同一个服务名登记，旧端点就可能覆盖当前端点，甚至通过只检查存活的探针。应让注册消息带上作业与端点的代次，只接纳当前仍有效且符合预期模型版本的那一轮；迟到的旧作业另行核实和清理。

因此实现需要绑定认证主体、作业与端点代次及模型版本，分开已提交未注册、已注册未就绪、失效与清理；HTTP健康200只证明probe覆盖路径，仍须上述模型和代表性datapath验收。轮询、启动超时、registry读取、扩缩容等待及完整服务费用均保留，异构GPU实验也不能单独归因控制面倍速。身份或恢复无法闭合时保静态端点/显式注册与人工协调，不由作业RUNNING批准路由、幂等恢复或生产SLO。<!-- source-family:SF-2025-ARXIV-2511-21413 -->

Lazy artifact delivery 进一步打破了“mounted 就等于 fetched”的旧假设。Eager pull 在容器启动前物化全部 bytes，成本
清楚地出现在启动路径；front-loaded lazy prefetch 仍在 Ready 前支付大部分传输；真正 deferred 的 remote snapshotter
可以先挂载文件系统，再把 first-touch I/O、解压与 cache 写入推迟到模型加载甚至服务期。它改善的是时间位置，不是
消灭 data movement：

```text
eager materialization       pay before container start; simple readiness semantics
front-loaded lazy prefetch  overlap startup and transfer; Ready after most bytes arrive
deferred lazy mount         fast mount; first read and node-cache pressure move after mount
```

选择应由模型实际读取比例、artifact size、registry/network、snapshotter overhead、node-wide cache capacity 与恢复 SLO
共同决定。只读取少量文件的 workload 可能真正受益；通常完整扫描 dense weights 的 runtime 可能只是把启动账单搬到
first read，并增加 FUSE、cache eviction 与 daemon lifecycle failure。此时 `Ready=True` 只说明 probe 触达的路径可用，
不能证明所有尚未物化的 model files 可读。

因此 node artifact cache 不是 kubelet imagefs 的同义词，而是独立的共享状态 owner。平台至少需要记录 snapshotter、
mount generation、materialized/read fraction、cache occupancy/ENOSPC、daemon revision 和 datapath probe coverage；容量
耗尽时应停止新的 lazy placement、drain 受影响节点并按 snapshotter 语义恢复，而不能假设重启 daemon 一定安全。
这些约束来自特定 stargz/SOCI 版本、单节点 KServe testbed 与部分单次 recovery controls，证明了 failure mode 和
observability gap，却不证明所有 lazy snapshotter 都具有同一故障或相同性能曲线。

即使已把 cache 压力暴露给控制面，现有 actuator 也未必能回收这份 bytes：若 image GC 只认识 runtime image store，驱逐未写缓存的 Pod 不会释放 snapshotter 的独立缓存。一个可选修正是在真正拥有 bytes 的组件内执行 budget，并把 cache 的可选持久化与 caller 的必要读取拆开：已从 registry 获取的完整数据不因缓存写入 ENOSPC 而被否决，未完整的 staging 不提交，下一次读取仍可重新获取。真正的 fetch、源内容或网络失败仍须保留失败语义，不能用“pass-through”掩盖为成功。

[受限 lazy-pulling 修正](https://arxiv.org/html/2611.11739v1)还把非阻塞、可能丢更新的 advisory chunk index 与容量压力分责：index 选择可回收对象，filesystem usage、丢更新估计及必要重扫决定是否继续回收；重启时再接管旧 cache，而不是另开一份账。它增加索引、重扫、refetch、registry egress 与恢复验证成本；所测水位保持依赖专用分区和 headroom，未测到达速率上限，不是任意并发的瞬时硬界。Sentinel 只能诊断所覆盖路径，静态跨实现审计也不等运行时验证；预算或恢复无法闭合时，保 eager/显式物化、较保守 placement 与按组件语义恢复，不由一次 Ready、采样绿灯或更好的 cache 策略签发全模型可读、租户隔离和 SLO。<!-- source-family:SF-2026-ARXIV-2611-11739 -->

## Desired、Applied 与 Observed 不能压成一个 Ready

复杂 LLM topology 中，用户声明的 spec、controller 实际采用的配置、当前 routing/workload topology 与
traffic eligibility 可能处于不同 revision。只保存 desired spec 和一个 Ready boolean，会让 migration、cache、
adapter 或 termination 卡住时无法回答“控制面已经做了什么”。更完整的 reconciliation ledger 是：

```text
desired service / topology revision
→ selected and applied configuration
→ observed workloads, routes and artifact references
→ component conditions and route eligibility
→ drain / terminate / migrate outcome
```

回到 `R1/R2`：`R2` 是 desired revision，正在接请求的 `R1` 仍 Ready。若状态不绑定 generation，就会把“旧服务健康”误认成“升级已完成”。平台应能分别给出控制器采用了哪版配置、哪些 worker 实际加载了 `R2`、入口是否已按新版本转发、`R1` 是否仍有 stream 在途。这些是同一次升级中不同步到达的事实，不是四个互斥的全局状态；具体字段由实现定义。若新实例的 digest 或代表性探测还未通过，控制器已应用 `R2` 也不能让入口把新流量送过去。

即便两版都能接流，也不能事后查一次 `production` 别名来给响应标版本。假设请求先到旧副本，超时后改投新副本，恰在两次之间别名切向 `R2`。把每次尝试的路由目标、服务修订与运行时实际装载的制品清单（含权重、适配器摘要）和生效生成配置对齐，再查客户端拿到哪次输出，才知道这条回答该归给谁。若第一段流已经发出，还得逐段追来源，这不授权入口自动改投或拼接两份输出；缺少执行回执，就只能说流量计划指向哪里。

Controller 拥有 desired→applied reconciliation，LocalModel subsystem 拥有 node artifact cache，adapter
reconciler 拥有 base/LoRA compatibility，Gateway/router 拥有 traffic path；token/KV execution 仍由 runtime
拥有。增加 observed state 能提高 explainability，也带来 status write amplification、stale observation、
schema upgrade 与 garbage-collection 问题。Precise-prefix hash 只能证明 canonical input identity，不能证明
semantic equivalence；cache hit、adapter readiness 和 route eligibility 必须分别验证。

KServe v0.19.0 的 signed release 为 applied/observed topology、LocalModel、static LoRA、migration、readiness
与 graceful termination 提供版本化实现证据；它不证明所有 runtime、Gateway、accelerator 与 failure path 已在
统一生产 SLO 下成立。普通 `InferenceService` 在 topology 简单时仍是低复杂度分支。

在 v0.21.0 所涉及的退出路径上，终止清理还不能依赖无关 peer 的 desired state 已经有效。正常运行时按完整配置重建路由是合理路径，但删除一个 group member 需要存活 peer 先从自己控制的 route 中移除该 backend；若 peer 因缺少 preset 进入 terminal 配置错误，复用正常 reconcile 就可能让 finalizer 永远等待。更窄的生命周期分支先根据观察到的成员与路由状态清理 terminating backend，再继续正常协调。它只修改自身控制的 group route；资源不存在与无权读取必须分开，不能把授权失败当作无需清理的证明。

顺序独立还不够，错误的重试分类也要独立：清理错误可以与配置错误共同记录，但不能把需要重试的清理失败与 terminal 配置错误合并返回，否则 retry 可能被抑制。路由 patch、冲突重试与 applied membership 修复增加控制面成本，状态提交也不表示所有用户规则已经收敛；原 spec 重渲染仍可能重新加入被清理的 peer。因此这是一条按 ownership 隔离退出工作与正常协调的分支，不证明所有 finalizer 都可靠终止，也不改变 runtime 的 token/KV 权力。下面的发布与回滚只有结合这种可观察的退出结果，才不至于把“新 revision 已上线”误当作“旧 revision 已完全退出”。

<!-- source-family:SF-2026-KSERVE-V0-21-0 -->

## 发布、流量与回滚

KServe 可以把 service revision 与底层网络能力结合，但生产发布仍要明确：

- immutable model/runtime revision；
- canary 或 shadow 的流量语义；
- old/new revisions 是否同时占 GPU；
- rollback 是否需要重新拉取大模型；
- schema/protocol 与 response behavior 是否兼容；
- autoscaling signal 是否与 SLO 对齐。

对 LLM，简单 CPU utilization 常不能代表负载。queue、KV pressure、TTFT/TPOT 和 request mix 更有意义，但这些 runtime signals 需要通过 Gateway、EPP 或 autoscaling adapter 进入 control loop。

装载顺序直接决定了发布期间的内存峰值。假设为请求状态和装载时的临时空间留足余量后，单个实例可供模型驻留的内存还有 10 个单位。`R1`、`R2` 各占 6，彼此不共享。单独装哪版都够，但保留 `R1` 时只剩 `10 − 6 = 4`；把预算加到 12，才刚好容得下两版，并不表示入口已把任何请求送到 `R2`。[TensorFlow-Serving（2017，§2.1.1–2.1.2）](https://arxiv.org/pdf/1712.06139v2#page=4)比较了节省内存与保持可用性两种装卸策略。这里借用的是同一个容量约束，不假定 KServe 沿用了它的版本管理器。

如果维护窗口允许短暂停服，且另获整版替换的批准，就可以先卸后装。Gateway 先停止接入新请求，等在途请求排空，model server 卸下 `R1` 再装 `R2`，验证就绪后才恢复入口。这样 10 个单位就够了，但若新版本装载失败，恢复旧版就得再走一次装载和验证，这段时间也要算进停机预算。

回到问答服务的灰度发布。如果只有一个实例且服务不能中断，就得保留 `R1`，先装 `R2`。本地只有 10 个单位时，要在别处找到能装下完整副本的资源，否则就得暂缓发布。等 model server 装好 `R2`、通过就绪检查，Gateway 才能按授权把匹配的请求分过去。`R1` 继续处理其余请求，还要有余量在回退时接回灰度流量。两条路径中，都由发布策略指定的负责人或获授权的自动控制器决定是否回退；能装卸模型或修改路由，本身不构成发布授权。

即使 `R2` 已通过就绪检查，这次授权也只允许小流量验证。先核对 `R1` 和 `R2` 重叠期间能否都保有必要容量；若 `R2` 在线异常，撤去其入口资格、核对实际生效的路由，再按约定排空或取消在途请求，才可回收实例。若 `R1` 已被回收，还要支付拉取与预热成本；切回路由的意图不等于立刻恢复原来的服务能力。

## 多模型依赖还需要一份可发布的计算图契约

少量预测模型在同一进程里按固定顺序调用，能避免网络往返，调试也直接；当下游模型的某个输入依赖多个上游输出时，“注册了全部模型”却不能决定调用顺序、字段映射或失败后怎样继续。这里的图不是对多个预测取平均，而是把模型输出作为另一模型输入的确定数据依赖。发布身份应同时固化图 revision、各节点的 model/runtime revision，以及边的输入输出 schema 和转换版本；Registry 保存引用与证据，执行器按依赖准备输入，KServe control plane 仍只协调所声明的服务资源。

[InferenceGraph 的官方接口](https://kserve.github.io/website/docs/model-serving/inferencegraph/overview)提供顺序、条件、并行组合与流量分配等构件。但“并行执行并组合响应”不等于自动实现任意多父节点特征 join；前一步响应或原请求怎样成为后一步输入，必须按目标版本明确验证。超出原生传值能力时，应由受控转换节点或专门执行器拥有字段拼接，而不是假设一个通用 Runtime 模板会自动生成新的 controller 或消费任意 DAG。

同一逻辑图用于离线跑批与在线请求时，还要分别定义执行合同：离线结果按稳定 sample identity 对齐、分块提交并记录已完成节点；在线请求则需要端到端 deadline、节点级失败与取消规则，不能让一个迟到输出写进另一次请求的输入。独立分支可以并行，共享上游可以在同一执行身份内复用，但可变的全局 DataFrame 不是隔离或幂等性的证明。拆分服务增加序列化、数据搬运、部分失败和版本协调成本；低延迟的小图仍可同进程封装，长跑批仍应交给有持久任务状态的执行器。这类预定预测图不要求 Agent 自主规划，[第81章](../part-07-agent/81-workflow.md)的外部行动与重试语义也不能被普通模型 DAG 的完成条件替代。

## 与第 53 章 LLM Serving 声明式拓扑的边界

标准 `InferenceService` 面向 predictive models 与常规 GenAI 服务，重点是 model/runtime abstraction 和 service lifecycle。

`LLMInferenceService` 面向 prefix-aware routing、multi-node、fine-grained GPU scheduling 和 disaggregated serving 等高级 LLM topology。第 53 章已讲它的 Gateway、EPP、worker groups 与 LLM data/control path。

两者关系不是“新 API 完全替代旧 API”，而是 workload contract 不同。平台应按需要选择，不能把 predictive serving 强行塞入 LLM-specific topology，也不能用通用 Deployment 丢失 LLM runtime state。

## 常见误区

**KServe 等于推理引擎。** KServe 编排 vLLM、Triton、MLServer 等 runtime，不拥有其 kernel 与 iteration scheduler。

**CRD 创建成功等于模型上线成功。** 还需要 readiness、流量、质量和 SLO evidence。

**自动扩缩容等于容量规划。** 大模型启动慢、最小并行组大，scale-out 可能来不及吸收突发。

**Storage URI 等于模型版本。** 部署必须固化 Registry version 与 digest。

## 本章在知识树中的位置

```text
Model Registry: what artifact
→ KServe: what service state
→ Runtime: how requests execute
→ Gateway: which traffic may enter
→ Observability: whether the contract holds
```

图中是职责分工，不是请求时序；实际请求先经过入口的身份、协议和策略判断，再由后端 runtime 执行。

## 自检问题

1. `InferenceService` 与 `ServingRuntime` 分别回答什么问题？
2. 为什么 controller healthy 不等于 model behavior correct？
3. 模型 readiness 为什么应分阶段？
4. KServe 与推理引擎的边界在哪里？
5. `InferenceService` 与 `LLMInferenceService` 的选择依据是什么？
6. 为什么 autoscaling 不能只看 CPU utilization？

## 小结

KServe 把模型服务从手工容器变成可协调、可版本化的 desired state，并通过 Runtime 抽象连接异构 model servers。服务控制面能提供 `R2` 的端点资格，却不决定某个租户的请求应不应该命中它；[第 62 章](62-gateway.md)接手入口的身份、预算和灰度匹配，再把合资格的请求交给运行时。

## Review notes

本章与第 53 章做了明确分工：第 53 章拥有 LLMInferenceService topology 与 EPP 路径，本章拥有通用 serving lifecycle、Runtime abstraction 和发布契约。

- W14：[#4326](https://github.com/kserve/kserve/pull/4326) 定点核对 v0.15.0-rc1、稳定版 `MatchStorageURI` 与测试；只采用缓存路径判据，不外推为 URI 正规化、认证、租户隔离或就绪。未运行集群。

历史归档审计（2026-10-13）：依赖预测图只补服务组合与发布身份的论证。官方 InferenceGraph overview（页面版本 0.20）核验 Sequence/Switch/Ensemble/Splitter、原输入与 `$response` 的传值边界；不声称支持任意 DAG join、自动版本固化或离线 exactly-once。样本对齐、节点 commit、deadline 与版本化映射为工程设计要求，未实现或部署图执行器。

官方入口：

- KServe control plane: https://kserve.github.io/website/docs/concepts/architecture/control-plane
- KServe resources: https://kserve.github.io/website/docs/concepts/resources
- KServe InferenceGraph: https://kserve.github.io/website/docs/model-serving/inferencegraph/overview
- ServingRuntime: https://kserve.github.io/website/docs/concepts/resources/servingruntime
- Installation concepts and component split: https://kserve.github.io/website/docs/install/overview
- KServe v0.19.0 release（version-sensitive control-plane evidence）:
  https://github.com/kserve/kserve/releases/tag/v0.19.0
- The Lazy Pod That Lies（lazy model delivery、deferred cost 与 snapshotter failure semantics；
  Status: Experimental）: https://arxiv.org/abs/2608.19412
- `SF-2026-KSERVE-V0-21-0`：[v0.21.0 release](https://github.com/kserve/kserve/releases/tag/v0.21.0)，commit `d1482554fc4f66dd41aee70e01f5174e24f265bd`；必要 [PR #6156](https://github.com/kserve/kserve/pull/6156)、该版本 `controller.go` / `router_group_cleanup.go`。09/08 PR先公开，09/26正式release是本窗发布事件。采用范围仅controller-owned group route；cleanup与desired-state error仅日志合并，返回清理错误保持retry。作者manager/envtest与fault-injection支持该边界，但user-authored规则重渲染仍可能重加terminating peer；未在本项目集群复现，不保证所有删除完成。

- `SF-2026-ARXIV-2611-11739` — Daily2026-11-11；2+2+2=6，exact-v1 I–VI/VIII。只采cachepersist与callerread隔离、advisoryindex与filesystempressure分责；经验反例非普遍不可能性、同AZ专区/headroom及未测rateceiling，不授任意hardcap、fetch无故障或租户隔离。保旧Ready/恢复约束与全费；未核完整代码/复现。root必要/完整PRE R18已过，actualPOST以本日REVIEW后到真实记录为准，不预签日级。


- `SF-2025-ARXIV-2511-21413` — Daily2025-11-28补Nov27，2+2+2=6；消费R19必要，作者补读exact-v1 §3.2实际job-entry顺序/registration/healthworker，只batch job到endpoint eligibility桥接gap深入。保15s轮询/30min启动timeout、L40S-v-H100异构、host96GB不是H100显存、vLLM.10.2/MistralSmall3.2及全gateway/registry费；未核实现/复现，提交后建记录不授原子性。
