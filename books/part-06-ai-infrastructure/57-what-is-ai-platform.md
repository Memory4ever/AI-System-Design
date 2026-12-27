# 第57章 什么是 AI Platform

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-FOUNDATIONS`
**Legacy Chapter:** Ch53
**Status:** 本版定稿

**Roadmap Intent:** 平台不是工具集合，而是统一资源、任务、模型、服务和治理能力。

## 本章要回答的问题

为什么有了训练框架、推理引擎和 Kubernetes，团队仍然需要 AI Platform？平台究竟是在统一 UI、统一 API，还是在统一生命周期中的责任与约束？

本章的核心判断是：**AI Platform 是围绕 AI 资产与昂贵计算建立的一组稳定契约和控制闭环。它把异构工具转化为可复用、自助、可治理的能力，但不掩盖底层模型与资源约束。**

[上一章](../part-05-inference-system/56-inference-scheduling.md)讨论的是服务执行域：如何依据 token progress、KV 状态与 SLO 决定下一步计算。本章把视角移到组织边界：谁有权发布这个模型，哪次训练和评估支持这次发布，服务失效后又由谁恢复。平台不是再造一个更大的推理调度器，而是让这些跨系统问题具有可追踪的对象、责任和反馈。

设想内部问答服务要从 `R1` 升级到 `R2`。候选 adapter 已通过约定用途的离线评估，但批准的动作仅是小流量验证。若新实例始终加载不了权重，发布还应停在 `R1`；若实例加载了正确版本，入口也未必已经开始转发。顺着[四类对象](#平台化的第一性原理)、[三类责任](#control-planedata-plane-与-evidence-plane)读到[平台取舍](#paved-road-与-escape-hatch)，就能判断故障在哪一层以及谁能恢复。想设计这些责任的实现，再读控制权迁移、状态分片和不同执行环境的分支。`R1/R2` 是教学用版本，与[第 66 章](66-evaluation-system.md)未获发布的候选 `B` 无关。

## 从单点成功到组织级失败

一个工程师可以手工完成一次训练和部署：

```text
prepare data
→ run training
→ upload checkpoint
→ build runtime
→ expose endpoint
```

在单团队、低频更新和可人工恢复的条件下，这条脚本路径很合理：状态由同一个人掌握，异常可以就地判断，也不必维护额外的控制器与元数据服务。平台化的压力不是脚本突然失效，而是同一套隐含知识开始跨人、跨团队、跨运行环境传递。

当模型、团队和环境增多，真正的问题变成：

- 谁可以使用哪类数据、模型和 GPU？
- 一次实验如何复现，产物如何被识别和批准？
- 训练失败后从哪里恢复，服务异常后回滚到什么版本？
- 在线 SLO、资源消耗和业务效果由谁负责？
- 同一个策略如何作用于 notebook、pipeline、training 和 serving？

把更多工具链接放进门户只能改善发现成本，不能回答这些问题。工具集合缺少共享 identity、state、policy 和 feedback，最终仍靠人肉传递上下文。

## 平台化的第一性原理

平台首先要稳定四类对象：

| 对象 | 关键身份 | 主要状态 |
| --- | --- | --- |
| Workload | job/run/service/revision | desired、admitted、running、terminal |
| Artifact | dataset、checkpoint、adapter、engine | immutable identity、lineage、approval |
| Resource | GPU、CPU、memory、network、storage | allocatable、reserved、allocated、healthy |
| Tenant | user、team、project、service account | role、quota、budget、policy |

四类对象不是四张互不关联的清单。Workload 由某个 Tenant 提交，消费确定版本的 Artifact，并申请有类型与容量的 Resource；执行后又产生新的 Artifact 和观测记录。稳定身份让这些引用在重试、升级和回滚之后仍能对上。否则，平台即使知道“任务成功”，也无法确定成功的是哪份输入、哪次执行，以及产物是否已被线上服务实际消费。

然后围绕这四类对象建立控制闭环：

```text
intent → admission → reconciliation → observation → policy adjustment
```

`intent` 描述用户希望得到什么，`admission` 判断是否允许与是否有容量，
`reconciliation` 把声明变成运行状态，`observation` 收集事实，
`policy adjustment` 根据 SLO、成本和风险改变后续决策。

这解释了为什么 Kubernetes 常成为底座：它提供声明式 API、controller 和资源模型。但 Kubernetes 不认识 checkpoint 是否通过评估、Tokenizer 是否匹配、KV Cache 是否属于某个模型身份。这些是 AI Platform 必须增加的 domain contracts。

### Adapter Fleet 需要统一的训练—注册—服务对象

手工脚本管理少量 LoRA 时简单直接；当 adapter 数量和租户增长，训练产物、兼容 backbone、placement 与 serving revision 分散在不同系统，会导致“存在一个文件”却无法安全上线。统一控制面应把 adapter artifact、tenant、training lineage、资源放置和服务绑定作为同一版本化对象，并让 controller 负责 reconcile。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13779 -->

可以沿一次 adapter 上线理解这个契约。训练任务先绑定租户、输入版本、代码与基础模型身份，完成后提交 adapter 产物；注册阶段记录该产物的身份、兼容条件和评估引用；服务声明再引用这个版本，而不是依赖一个可被覆盖的文件路径。这里的“同一版本化对象”指逻辑上可关联的交付契约，不要求所有字段都存进一个 CRD，更不要求各系统共享一次数据库事务。[第 59 章](59-model-registry.md)拥有资产身份，[第 60 章](60-training-operator.md)拥有训练执行，[第 61 章](61-kserve.md)拥有服务生命周期；本章只连接它们的责任。

这条链上，“训练进程结束”“产物可读取”“质量被接受”“服务实际加载完成”是不同事实。Controller 只能根据各 owner 返回的状态和证据推进下一步，不能把其中一个成功状态复制成其余系统的成功。评估尚未通过时可以保留候选产物而不发布；新 revision 加载失败时，可以继续使用已验证的旧 revision，而不是让一次上传覆盖现有服务。回滚也不只是改一个版本名：仍需检查旧产物可读取、runtime 兼容以及恢复所需容量是否存在。

平台化增加 metadata、控制器和共享服务故障域，论文中的大规模管理结果也不代表所有组织都需要同样架构。规模较小、更新低频或隔离要求极高时，独立 adapter 服务仍可能更合理；控制面失效时必须能回退已知稳定 revision。

把这个例子缩到一个团队、一个服务。只要发布很少，人工核对一份随版本保存的清单，再跑一次回退演练，可能比维护一组控制器更合算。试着只把底座换一版：适配器文件的摘要没变，原来的评估却未必覆盖新组合。此时可以不建共享注册服务，却不能省掉“测的是哪一对、现在加载的是哪一对、失败退回哪一对”的记录。当第二个团队开始独立更新底座，手工清单最先失效的往往是变更通知；这时才值得让发布动作主动检查这些引用。

## Control Plane、Data Plane 与 Evidence Plane

平台可以按责任而非产品拆成三层：

```text
Control Plane
  identity / metadata / policy / desired state / orchestration

Data Plane
  data movement / training / inference / request execution

Evidence Plane
  metrics / logs / traces / evaluations / lineage / audit
```

这里是责任划分，不是三套必须分别部署的产品，也不是数据只能单向经过的流水线。Control Plane 保存意图、策略与编排状态，Data Plane 执行实际计算和搬运，Evidence Plane 把执行事实与评估结论关联回同一身份。以刚才的例子说，批准发布是控制决策，加载 adapter 并处理请求是执行，加载回执、在线延迟和质量评估则是不同种类的证据。

因此排查 `R2` 时，要按同一版本链逐个问：发布方**要求**部署什么？服务控制器把哪条声明**应用**到了哪个环境？运行时**观察到**哪个 revision 加载了哪个 digest？入口**实际转发**到哪里？离线通过的证据只支持约定用途，允许扩流或回滚的**权限**仍来自政策指定的负责人或获授权的自动控制器。任何一项缺失，都不能用上一项的成功补位；例如入口没有应用新路由，就不能把旧实例的低延迟记成 `R2` 的上线成绩。

同一个 Data Plane 也可以给不同消费者两个入口。共享存储用普通文件 I/O 接入已有应用最简单；如果瓶颈是大量小块读产生的拷贝与排队，消费者可以另接原生异步批量接口。[3FS 当日公开制品](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/docs/design_notes.md#asynchronous-zero-copy-api)仍让原生接口通过 FUSE 处理 open、close 等元数据操作，快的是特定数据路径，并没有更换整套文件语义。

两个入口共享后端，也必须分别验收。一组聚合读压测回答存储能搬多少数据，排序作业回答整个任务何时完成，在线取数还要看指定并发下的尾延迟与资源争用，三者不能互相代签。快路径增加客户端改造、队列和缓冲区管理，即使本身更快也可能挤占训练或服务的网络预算。负载不匹配或隔离未验证时，保留通用文件路径；数据能读到也不意味着训练 checkpoint 已提交或服务端缓存已可复用。

Control Plane 不应进入每个 token 的毫秒级调度循环；Data Plane 也不应自行决定跨租户审批策略。Evidence Plane 不是附属报表，它为 admission、回滚、扩缩容和成本治理提供 evidence。第 66 章的 Evaluation 判断行为是否满足目标，第 67～69 章的 Metrics、Logs、Traces 记录运行中发生了什么；二者共享 identity，但不能把 observed state 与质量判断混为一谈。

第 56 章的推理 scheduler 属于服务执行域，调度 token work。Part VI 的平台控制面负责把模型、SLO、租户和 cluster capacity 连接起来。两者通过资源声明、指标和策略交互，而不是共享一个巨大的全局调度循环。

### 控制权迁移：共享库何时不再是平台边界

在单一产品、少量调用方且协议稳定时，把路由、鉴权和重试封装在共享 client library 里是合理的：请求少一次网络跳转，团队也可以直接随业务扩展接口。问题不在“client 太旧”，而在规模变化后控制权仍被复制到每个进程。调用方和服务数量增加，区域路由、数据驻留、访问控制、流量整形与协议迁移便需要所有 client 协同升级；一次无关回滚甚至可能重新带回已修复的策略，使发布 fan-out 本身成为故障源。

这时可以把共享策略迁移到独立服务，让它成为统一的路由、授权、审计和灰度控制点，client 则退化为稳定、轻量的接入层。演进的关键不是先换实现语言，而是先把 API、状态 owner、发布和回滚边界集中起来：

```text
embedded client policy
→ duplicated rollout and rollback state
→ centrally deployed service contract
→ thin client + shared control and evidence point
```

集中化会新增网络 hop、核心服务成本和更大的 blast radius，因此小规模、低风险或对额外跳转极敏感的路径仍可保留 client-only 方案。中央服务也会暴露新的运行时反馈环：没有 jitter 的周期任务可能让 worker 同步停顿；偏向复用最近连接的 client pool 可能持续把新请求送给已经变慢的后端，形成亚稳态过载；过度进程扩展又会把下游连接数放大。平台因而不能只观察平均 CPU 和吞吐，还要观察 event-loop delay、队列、连接分布、下游饱和度和 circuit-breaker 状态。FIFO 或负载感知分配可以打断反馈，但会付出更多活跃连接与调度状态；复杂查询则应通过隔离的二级视图提供 escape hatch，避免破坏主路径的可预测性。

这条路线把平台化的判断从“是否已有公共 SDK”推进为“策略和恢复状态由谁拥有”。只有当控制权、观测证据和回滚责任随服务边界一起迁移，集中部署才真正降低组织级协调成本。

### Control Plane 扩展：验证边界与状态分片必须分开设计

声明式 API 变大后，两个压力经常被混成“扩容 apiserver”。第一类是 bootstrap trust：动态 policy 尚未创建、
存储损坏或控制面正在恢复时，哪些安全不变量仍必须成立？不可变的 manifest/schema validation 可以提供最小
trust anchor，动态 admission policy 再承担可更新规则；前者不能替代后者，后者也不能保护自己的全部启动路径。

第二类是高基数对象分发。让每个 controller replica 接收、反序列化并 cache 全量 List/Watch，再在客户端过滤，
会让水平扩容近似放大 network、memory 和 API cost。把 hash/range selector 前移到 server 可以减少 data-plane
复制，但它只提供 server-acknowledged partition，不拥有 work assignment：

```text
replica lease / shard map
→ server-acknowledged list-watch range
→ local reconciliation
→ rebalance / gap-overlap detection / resync
```

因此 replica identity、coverage、failover 与 hot-shard policy 仍由 controller/workload owner 管理。小集群、每个
replica 必须拥有完整视图或版本不兼容时，full watch 仍最简单。这条演进说明平台控制面不仅要声明 desired
state，还要明确谁验证状态、谁分配状态视图，以及恢复时怎样证明没有 gap、overlap 或静默漏事件。

### 统一契约不要求统一执行环境

前两节讨论控制权如何集中、控制状态如何扩展；执行域却不必随之合并。统一的是任务身份、输入输出和状态交接，不是强制所有计算换成同一种 runtime。这也是平台与底座的分层关系，而不是 Kubernetes 必然替代其他系统的演进关系。

平台边界还可横跨两套执行域，而不必先把成熟HPC训练栈全部搬进Kubernetes：持久VM保存控制与服务配置，diskless GPU节点按需注册进集群、重启后重新enroll；训练继续交Slurm/既有fabric调优，Kubernetes提供用户入口和推理路径，由受限API/脚本交接作业。这种分工复用旧优化，却使端点可用性、控制状态和计算节点生命周期分开；控制VM持续运行，不表示维护期间GPU请求仍可用。

[HPC foundation-model平台的有限运行记录](https://arxiv.org/html/2604.12599v1)仍有共享存储、弹性、身份迁移与managed fine-tuning未完成项，namespace或Git配置不自动构成成熟安全/HA。节点重新配置、RAMdisk与持久存储、权重搬运及网络接口/NCCL选择都付费，容器能加入集群也不等fabric性能已追平原生训练；多节点推理还出现timeout与精度/架构支持失败。

恢复、SLO或完整费用未满足时，保留Slurm训练与显式维护窗口，隔离未成熟服务，不用统一UI或存活controlplane签发整个平台生产能力。<!-- source-family:SF-2026-ARXIV-2604-12599 -->

执行环境内部还有另一层取舍：若多个实例反复读取相同基础文件，完全私有的文件系统路径容易重复保存相同内容；共享不可变内容可以节省这部分驻留，但实例写入必须继续有明确归属。可写状态、进程会话与安全权限不会因底层文件共享而自动隔离，因此“共享什么”必须比“启动了多少实例”更早进入平台契约。

执行环境的复用还要分清共享基底与实例私有写入，而不把一次恢复成功当作租户状态已隔离：[一个重要VM扩展](https://arxiv.org/html/2509.09525v1#S6)将公共文件放入共享只读virtio-pmem基底，绕过guest页缓存并在host保留一份缓存；每VM另有以O_DIRECT打开的私有可写设备，再由guest联合文件系统组合，避免把所有缓存层都复制给每个实例。

基底版本、模板/VM镜像、写层归属和清理完成须共同绑定，O_DIRECT本身不授写入持久性或故障原子性。若进一步让多个Agent共享browser进程，各自tabs也不是跨租户安全边界，只能在另验权限和会话状态的同可信域提出资源方案。

有限评价使用记录的LLM输出/时延重放，超配争用仍可延长执行；峰值页缓存、资源时间积与实际账单不是同一收益。模板制备、内核与恢复路径维护、CoW/搬运、写层和browser驻留/reset、并发与安全回归均付费；共享条件、完成状态或净效用未通过时，保独立VM/browser、普通文件缓存和冷启动，不由少一份缓存或较低P99签发隔离与生产可靠性。

<!-- source-family:SF-2025-ARXIV-2509-09525 -->

## 平台的价值不能用功能数衡量

平台的目标不是“覆盖更多工具”，而是降低从可信变更到生产反馈的总成本。可以观察：

```text
lead_time
= queue_time + execution_time + validation_time + release_time

successful_change_rate
= changes meeting quality, SLO, security and cost gates / attempted changes

platform_goodput
= successful governed outcomes / constrained resource-time
```

上式的 lead time 以各段串行为简化，阶段重叠时按实际起止时间或关键路径计，不把同一段墙钟时间加两次。成功率要先固定统计窗口与尝试的口径，例如按发布变更去重，而不是把同一变更的控制器重试都算成新发布。它们共同约束平台：只降低提交步骤而增加失败率，不是有效 self-service；只追求 GPU 利用率而让关键任务长期排队，也不是有效平台。

## Paved Road 与 Escape Hatch

平台应提供经过验证的 `paved road`：默认 runtime、artifact contract、观测字段、安全策略和发布流程。默认路径减少选择成本并沉淀组织经验。

但 AI 技术变化快，完全封闭的平台会阻止新模型、新并行策略和新硬件进入。因而还需要受约束的 escape hatch：

- 自定义 image/runtime，但必须满足 provenance 与扫描要求。
- 自定义资源拓扑，但必须声明容量和失败语义。
- 自定义指标或评估，但必须接入统一 identity。
- 实验性能力先限定 tenant、budget 和 blast radius。

平台的抽象应隐藏偶然复杂度，而不是隐藏物理约束。

## 常见失败方式

**Portal-first。** 先做统一页面，底层对象仍没有共同身份和状态机。

**Pipeline-first。** 把所有流程固化成 DAG，交互式实验、在线服务和持续状态无法自然表达。

**Kubernetes passthrough。** 让用户直接填写大量 Pod 字段，平台只完成 YAML 转发。

**One-size-fits-all。** 用同一队列、发布策略和 SLO 服务探索实验、分布式训练与在线推理。

**平台替代专业系统。** 重新实现训练框架或推理引擎，导致平台控制面进入高频数据路径。

## 本章在知识树中的位置

```text
Part IV capability production
          ↓ artifacts
Part V capability delivery
          ↓ runtime state and SLO
Part VI platform contracts and governance
          ↓ trusted execution substrate
Part VII Agent runtime and action governance
```

Part VI 将逐步展开平台的具体控制面：Kubeflow 展示生命周期组件如何组合，Registry 管理资产，Operator 管理 workload，KServe 与 Gateway 管理服务入口，GPU Scheduler 管理稀缺资源，Evaluation 把目标转化为发布证据，最后由 observability、cost、tenancy 和 security 闭合治理。

## 从机制演进到系统设计

AI Platform 的演进起点是共享脚本和集群资源；随着 artifact、训练、Serving、Evaluation 与 Agent 状态相互依赖，平台必须分离 declarative desired state、runtime observed state 和 evidence-backed release decision。Controller 可以协调生命周期，却不能把资源就绪冒充模型质量或业务完成。

统一控制面提高复用和治理能力，也增加 schema、migration、reconciliation 与 blast radius。小团队或一次性实验仍可使用更薄的脚本路径；进入多租户和生产后，所有自动动作都应有 identity、policy、receipt 与 rollback。

## 自检问题

1. 为什么统一 UI 不等于 AI Platform？
2. 平台需要稳定哪四类对象？
3. Control Plane 为什么不应直接参与每个 token 的调度？
4. Evidence Plane 为什么是控制闭环的一部分？
5. Paved road 与 escape hatch 分别解决什么问题？
6. 怎样判断一个平台抽象隐藏的是偶然复杂度而不是物理约束？

## 小结

AI Platform 的本质是统一 identity、state、policy 和 feedback，使模型生命周期从个人操作变成组织能力。接下来，[第 58 章以 Kubeflow 为例](58-kubeflow.md)回答第一个落地问题：同一条发布链上的任务、资产与服务分属不同组件时，怎样用 Kubernetes reconciliation 兑现各自的声明，又不把一处成功当成整条链已提交？

## Review notes

- [3FS Day 5](https://github.com/deepseek-ai/open-infra-index#day-5---3fs-thruster-for-all-deepseek-data-access)，固定 `c450ee0` 的 Design Notes/README；只采用通用与原生读路径的接口边界，以及聚合读、批任务、在线尾延迟各自的验收责任，不宣称生产部署或复现。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)。

本章负责冻结 Part VI 的总抽象，不列产品功能清单。它承接第 56 章的 runtime/SLO contract，并把平台拆成 control、data 与 evidence planes；具体组件、调度算法和治理机制分别交给后续章节。

Kubernetes 1.36 的 manifest-based admission 与 server-side sharded List/Watch 只作为上述 trust-anchor 和
state-partition contract 的版本化案例；Alpha/GA 标签不被外推为所有 controller、CRD 或 production workload
已经具备相同恢复语义。

Primary-source 与官方入口：

- Kubeflow architecture: https://www.kubeflow.org/docs/started/architecture/
- Kubernetes controllers: https://kubernetes.io/docs/concepts/architecture/controller/
- Team Topologies, platform as a product: https://teamtopologies.com/key-concepts
- OpenAI Habitat engineering report: https://openai.com/index/scaling-storage-one-billion-users-part-one/

OpenAI Habitat 的 2026-09-11 工程报告支持共享 Python library 向集中服务迁移时的 rollout/rollback 故障、event-loop delay、周期任务同步停顿、连接复用反馈环和受限 API 等机制。它是厂商对自身系统的原始工程证据，不是独立 benchmark：`70M+ requests/s`、`1B+ weekly users`、`500PB` 以及 Rust 相对 Python 的 CPU/内存数字只适用于文中披露的 OpenAI 栈；hardware、请求长度、并发、SLO 和 evaluator 未完整公开，不能据此推出通用语言或架构排序。

### Daily integration evidence trace

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25532**：Primary `arXiv:2606.25532v1`；Method `https://arxiv.org/html/2606.25532v1 — §Physically constrained multi-agent discovery engine; Evolutionary Knowledge Graph and algorithmic chain of thought`；Evaluation `https://arxiv.org/html/2606.25532v1 — §Hardware-compliance evaluation and discovered-system validation`；未证明边界 `https://arxiv.org/html/2606.25532v1 — §Exact-v1 research-prototype and evaluated hardware-design boundary`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

- `SF-2026-ARXIV-2604-12599` — Daily2026-04-16补Apr15；[exact-v1](https://arxiv.org/html/2604.12599v1) §4.1–4.4/5.1–5.3/6.1–6.5，2+2+2=6。只2026实际运行接口/恢复成熟度，不将2025genericarchitecture重归新；disklessGPU/持久VM、Slurm/K8s分责、NCCL/存储/多节点失败与全费近文。R108Source/R86date与resume_apr16_review实际A48逐字PRE有效，root授本窄位置，resume_apr16_review实际真实正文/完整邻接/本人注POST通过；作者仅同步此注并实际读回，不授部署复现/HA/安全或DAY。

- `SF-2025-ARXIV-2509-09525` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09525v1)§2/4–8必要接口与§9.1/9.6，Zeno168首Source/Carson R112一次必要采用，正式2+2+2=6，仅同题SOSP2024后的重要VM/browser/pagecache扩展，唯一Ch57，不重计旧mm-template/CoW。只共享readonlybase/私有write与同可信域资源接口；保O_DIRECT非持久原子、tabs非tenant隔离、LLMtrace重放/不同收益分母、超配反侧及全费，不授安全/账单或SLO保证。未核原代码/硬件或复现；Zeno176原三项PRE/root本次fresh新授已过，作者按R112原稿真实保存，Zeno181唯一actual完整非writer POST通过，I36生效/窄位释放，未DAY。
