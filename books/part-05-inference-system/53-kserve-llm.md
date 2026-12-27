# 第53章 LLM Serving 声明式拓扑：以 KServe 为例

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-KSERVE-TOPOLOGY`
**Legacy Chapter:** Ch49
**Status:** 本版定稿

**Roadmap Intent:** 在 Kubernetes 上表达多节点、PD pools、智能路由与 worker lifecycle。

## 本章要回答的问题

Kubernetes 已经有 Deployment、Service、Gateway，为什么大模型还需要 KServe `LLMInferenceService`？一个声明式资源怎样表达单节点、多节点、Prefill/Decode pools、KV-aware routing 与模型加载？它与 Part VI 的通用 KServe 平台章节如何分工？

本章的核心判断是：**`LLMInferenceService` 将 LLM-specific serving topology 与生命周期声明为 desired state，再由 controller、Gateway、InferencePool/EPP 和 worker resources 协调实现；它不是新的推理 kernel，而是连接 inference runtime 与 Kubernetes control plane 的契约。**

本章以 2026 年 7 月 KServe 官方文档为核验边界。CRD version、字段与依赖版本仍可能变化，机制理解不能依赖复制某段 YAML。

## Deployment 加 Service 为什么不够

```text
Deployment
-> Pod running model server
-> Service
-> Gateway / Ingress
```

它适合单 Pod、均质 replicas 和普通负载均衡，却很难表达：

- 一个 replica 由多个 Pods/GPU nodes 共同组成。
- Prefill 和 Decode 使用不同 worker pools。
- Endpoint selection 需要 queue、KV locality 或 adapter 信息。
- 模型加载、runtime config 与 readiness 有独立生命周期。
- 一个 LLM service 需要多个关联 Kubernetes resources。

若全部交给手写 YAML 与外部脚本，谁负责扩缩、route、worker-group readiness 和删除清理都会缺少统一 reconciliation boundary。

## 声明式控制

Controller 持续比较：

```text
desired state in CR
vs
observed cluster state
```

然后 reconcile，直到子资源和状态收敛。LLM desired state 不只是 replicas，还包括 model/runtime identity、worker topology、router/gateway、scheduler 与 storage 关系。

声明式系统的价值是可重试与收敛，不是自动保证性能。一个语法合法的 CR 仍可能选择错误 GPU shape、KV budget 或 PD ratio。

例如目标是两个分布式replica，控制器已创建两组worker，但第二组的模型还没加载完。此时“子资源已创建”和“有两个可接流量的endpoint”必须分别报告。下一轮reconcile可以补做未完成动作，而不是再创建第三组；本轮发出的加载命令也不能提前更新ready事实。这是desired state与observed state分离的直接用途，具体condition名称由目标版本决定。

## LLMInferenceService 的角色

按本章核验的 KServe 0.18 architecture，`LLMInferenceService` 是 generative inference 专用 CRD，典型职责包括：

- Model/runtime template 与 workload configuration。
- Router/Gateway 暴露。
- Intelligent scheduler / Endpoint Picker。
- 单节点或多节点 worker topology。
- Prefill/Decode separation。
- Model storage initialization。
- Status、conditions 与生命周期。

CRD 是 control-plane API，不参与每个 token 的 GPU forward。真正的 Prefill/Decode 仍由 vLLM 等 model server 执行。

## 组件与 Ownership

| 组件 | 稳定职责 |
| --- | --- |
| KServe controller | 观察 CR，协调关联资源并汇总 status |
| Gateway / HTTPRoute | 接收外部流量并选择 model/pool |
| InferencePool | 表示具有共同 serving identity 的 endpoints |
| EPP | 基于 request 与 endpoint state 选择 endpoint |
| LeaderWorkerSet 等 workload | 管理多 Pod 分布式 replica 的协同生命周期 |
| Model server | 执行 Prefill、Decode、KV management 与 stream |
| Storage initializer / model cache | 准备 runtime 可加载的模型资产 |

Controller 负责 desired state，EPP 负责 request-time endpoint selection，engine scheduler 负责 worker 内 token iterations。它们都涉及“调度”，但时间尺度和对象不同。

## 一次请求路径

```text
client
-> Gateway / HTTPRoute
-> InferencePool
-> Endpoint Picker (EPP)
-> selected model-server endpoint
-> engine scheduler
-> Prefill / Decode
-> streamed response
```

Gateway 先完成 route-level selection；若后端是 InferencePool，则 inference gateway 向 EPP 请求 endpoint decision。EPP 可以考虑 queue、KV cache、model/adapter 与其他 metrics。

Engine 内部仍会执行 Continuous Batching。EPP 选择 Pod 不等于 request 立即获得 GPU iteration。

## KV Events 与 KV Data Transfer

上述架构区分两类通信。

### KV Event Tracking

Model server 发布 block stored/removed 等事件，scheduler/EPP 建立“哪个 endpoint 可能持有哪些 blocks”的索引，用于 prefix-aware routing。

### KV Data Transfer

PD separation 时，真正 KV bytes 需要从 Prefill worker 移到 Decode worker，可通过兼容 connector 和 RDMA-capable path 完成。

```text
event: metadata visibility
transfer: data availability
```

只收到 event 就开始 Decode 会违反状态一致性。Endpoint decision、transfer contract 和 engine readiness 必须对齐。

## 三类 Serving Topology

### 单节点

一个 Pod/replica 内加载模型并完成 Prefill/Decode。它简单、故障域小，适合模型可装入单节点且不需要复杂分离的场景。

### 多节点分布式 Replica

一个逻辑 replica 由 leader 与 workers 共同组成，使用 TP/PP/EP 等并行。它要求 group readiness、稳定网络身份和协同失败处理；不能把每个 worker 当作独立可路由 endpoint。

### PD 分离

Prefill 与 Decode 由不同 pools 承担，EPP/router 协调 request path，KV connector 负责 state handoff。它允许独立扩缩容，也引入 transfer、topology 和跨池 failure。

CRD 能表达 topology，不证明某一种适合当前 workload。第55章负责 break-even 推导。

## 一个控制面小例子

在总共4 GPUs的预算内，若模型本身可在单GPU运行，就可以比较两种语义完全不同的部署：

- 4 个独立单 GPU replicas，可分别接收请求。
- 1 个由 4 GPU workers 组成的分布式 replica，只提供一个逻辑 endpoint。

若 controller、autoscaler 或 gateway 混淆这两个单位，就会错误计算 capacity 与 readiness。平台必须明确 replica、worker、Pod、GPU 和 endpoint 的映射。

若模型必须依赖4 GPUs才装得下，第一种方案就不是可行候选；不能为了比较扩展策略先忽略容量约束。下面只说明计数单位的差别，不断言两种布局具有相同质量、吞吐或成本。

后一种部署若少了一个必需rank，不是还剩“75%的可接请求副本”；它可能根本无法完成该模型的collective。增加独立replica通常扩大请求级容量，增加一个replica内部的并行rank则改变执行形状，两者不能用同一个replica计数互相替换。

用后一种部署逐项排查：控制器即使已创建四个 Pod，也应等完整 replica 的加载和 ready；EPP 只能在有资格接流量的 endpoints 里选择，不能替它补齐最后一个 rank；请求来到 endpoint 后，还要等 engine 取得 token 与 KV 预算。相反，在四个合格的独立 replicas 中坏掉一个，并不自动取消其他三个的资格。这个差异决定了[状态与错误如何汇报](#status-与-failure)，而不是由 `replicas` 一项推断业务容量。

### 拓扑候选与运行中切换是两件事

模型 stage 的切点也可与设备放置共同提出，而不先固定 partition 再各自选机器：按候选切点、计算/传输估计及资源和信任约束比较 keep、remap 与 resplit，另用 cooldown 限制频繁动作。这个优化对象不同于增加完整 replicas，也不同于 Prefill/Decode 分离；改变 stage 后，执行侧还须明确在途请求、hidden/KV 与版本怎样交接，声明一个候选拓扑不表示这些状态已经安全迁移。<!-- source-family:SF-2025-ARXIV-2512-01039 -->

[一项受限联合设计](https://arxiv.org/html/2512.01039v1#S3)提出这条控制接口，其 Expected 表不是三卡实测，也没有给定求解与在线迁移实现。将输入留在可信首段不能认证后续 activation 不泄漏；链路传输本身超过时限的配置也不能同时承诺全部负载达标。估计/求解、重分配、状态暂存与完整迁移、隐私和请求回归都计费，cooldown 又交换适应速度。成本、信任或交接协议未闭时，保固定 stage/原 placement、完整可信副本或拒绝不合条件的部署，不由可行标签、预期区间或更少设备批准已兑现 QoS 与隐私。

水平扩展之前，还要先证明本次输入能拆成哪些独立服务单位，而不只数可创建的replicas。对局部消息传递的图模型，可围绕中心节点保留其实际层数所需的依赖闭包，再按容量把若干闭包打包；例如消息只沿 A→B→C 传递，每层走一条边。只求 C 在一层后的结果，需要 B 的输入；求两层后的结果，就要先得到 B 在第一层读过 A 的状态。只把 B、C 的原始特征交给第二个实例，模型副本再多也补不出 A 的影响。若算子还按全图的度归一化，就连截取子图后直接重算度也可能改变结果。文本特征则可按实际长度形成包。

[一条受限图推理分支](https://arxiv.org/html/2511.10554v1)改变的是输入工作单位，不是把模型workers改名为独立endpoints；边方向、归一统计、重叠节点、更新范围和结果归并都必须保持原operator语义，频率过滤或相同参数本身不证明输出等价。最小闭包仍超容量时，增加更多同规格实例不能再把它无条件切小，应转较大资源、已验分布式执行或明确拒绝。单位大小阈值也不是完成时限：全部单位数量、并发配额、启动与排队、重复闭包和传输/合并共同决定整请求延迟。构图、制包与所有调度/启动、执行和输出回归均计费；依赖支持、资源或净质量不合时，保完整图/静态部署与已核输出，不由serverless名称、较小单位或局部均值签发无损、全负载deadline和免费伸缩。

<!-- source-family:SF-2025-ARXIV-2511-10554 -->

## 从固定模型副本到共享主干与复合执行图

当LLM Serving topology 从固定 model Pod 扩展到 base-plus-extension 与复合 model graph 时，控制面还需要表达共享 base、按请求装载的 adapter/extension、named walks、loop/stream 与 component placement。声明式 topology 拥有 desired state，runtime 才拥有实际 cache、walk 与执行状态；这是一组抽象如何扩展的比较，不把研究接口倒写成上面的CRD已经支持全部字段。

### 共享权重，不合并任务身份

各任务独立部署在版本、隔离和故障恢复上最直接，但同一主干的多个定制任务会重复装入大部分权重。[FMplex §3～5](https://arxiv.org/html/2606.09643v1#S3)将每个任务的虚拟模型视图拆成独立队列、扩展与计费状态，再绑定共享物理主干；控制器决定绑定，运行时才按兼容性组batch并结算实际服务时间。逻辑私有不等于物理独占或任意安全隔离；共享节省权重，仍增加干扰、扩展切换和调度成本，不认证KServe已经实现该抽象或所有负载SLO。

把这项原则用于本章的小例子：两个任务共享一份主干，不表示它们共享同一adapter、请求队列或prefix cache identity。平台必须能单独撤销一个任务，而不误删仍被另一任务使用的主干；第50、51章的adapter readiness与状态兼容条件仍然成立。

### 图描述模型，Walk描述请求走哪条路

固定stage DAG适合阶段和路径稳定的模型；遇到循环或不同模态走不同组件时，把循环藏在stage内部会限制放置与调度粒度。[M* §3](https://arxiv.org/html/2606.12688v1#S3)把模型表达为组件图与有限named Walk集合，由模型状态机选择下一Walk，runtime执行串行、并行、固定/动态循环；streaming edge另以chunk policy决定消费者何时有足够输入。部署者映射组件到GPU，不把逻辑边当成已完成传输。它是受限研究实现，不是KServe CRD功能声明；新增循环状态、buffer和同步仍需验收，不能由图可表达推出最优placement或生产收益。

因此同一张模型图中，图像理解请求与图像生成请求可以选不同Walk，后者还可能多次经过同一组件。组件只部署一次并不能让每个请求执行相同次数；扩缩容需要看到真实调用频率和中间状态寿命，而不只数图上有几个节点。模型语义由Part III拥有，本章只接它如何成为部署对象，运行中的数据与推进边界由第50～52章负责。

更灵活的 graph 提高复用，却增加 extension compatibility、placement、冷启动和动态循环治理。graph 无法冻结、extension 身份不明或 controller 不支持恢复时，应回到固定 stage DAG 或独立 deployment；第 61 章继续拥有通用服务资源生命周期。

## Status 与 Failure

声明式资源应把失败暴露为 conditions，而不是让用户从 Pod 日志猜测：

- Model artifact 是否可访问和校验。
- Worker group 是否全部 ready。
- Gateway/route 是否已编程。
- Scheduler/EPP 是否可用。
- Model server 是否已加载并通过 readiness。
- PD connector 与网络依赖是否就绪。

现在把四张卡改排为两个 Prefill 副本 P1、P2 和两个 Decode 副本 D1、D2，假定每个副本只用一卡。让它们都通过本地探针，单独断开 P1 到 D2 的传输路径。四个进程仍能各自应答，P1 也可能刚发过命中事件；只有让一次测试请求确实走过 P1→D2，检查目标端读到对应版本的 KV 并继续生成，才能验证这条路径。若放任路由器改送 D1，一次成功响应就会掩盖故障。

因此应分别报告副本是否就绪、哪些配对可用、失败请求是否经其他路径恢复。先绕开失效配对；若没有可行路径，再按已验证的方案重算或拒绝请求。给 P1 增加一个本地探针，不能代替跨池验证。

Scale-down 应先 drain active streams 和 stateful requests；直接删除仍在 Decode 的 Pod 会让已输出部分 token 的请求中断。Controller reconciliation 与 request draining 必须有清晰边界。

## 安全与多租户

平台至少考虑 Gateway auth/rate limit、Namespace/RBAC、model source credentials、NetworkPolicy、RDMA/KV transfer path、prefix cache 租户隔离，以及 logs/traces/prompts 脱敏。

Prefix-aware routing 提升 reuse，却不能跨越不允许共享的安全域。

## 与第 61 章模型服务声明式控制面的边界

本章属于 Part V，重点是 LLM capability-delivery path：`LLMInferenceService` 怎样表达 model-server topology、intelligent routing、multi-node 和 PD。

第61章属于 Part VI，负责 KServe 作为平台能力的通用视角：InferenceService/Runtime abstractions、组织治理、版本发布、流量管理和平台 ownership。

## 本章在知识树中的位置

```text
vLLM / SGLang / TensorRT-LLM
-> distributed inference topology
-> LLMInferenceService desired state
-> Gateway + InferencePool/EPP
-> worker groups and model servers
-> Part VI AI Platform governance
```

第52章从 distributed runtime 内部观察 request/state/control paths，本章从 Kubernetes control plane 观察同一能力如何声明和收敛。第54章回到所有 topology 共享的硬约束：GPU memory budget。

## 自检问题

1. Deployment + Service 为什么不足以表达所有 LLM topology？
2. `LLMInferenceService` 是 execution engine 还是 control-plane contract？
3. Controller、EPP 和 engine scheduler 各调度什么？
4. InferencePool 与普通 Service 的目标差异是什么？
5. KV event 与 KV data transfer 为什么必须区分？
6. 多节点 replica 为什么不能把每个 worker 当独立 endpoint？
7. CRD 能表达 PD 为什么不等于 PD 一定更优？
8. 本章与第 61 章模型服务声明式控制面的边界是什么？

## 小结

KServe LLM 将模型 runtime、worker topology、Gateway、intelligent routing 和生命周期收束为声明式对象。它让 Kubernetes controller 持续协调 LLM Serving，而不是用一次性脚本拼装资源。

但 control plane 只能管理显式契约。模型是否装得下、KV 能容纳多少并发、workspace 是否导致 OOM，仍由底层 memory budget 决定。下一章将统一这些显存竞争者。

## Review notes

本章基于 2026 年 7 月官方 KServe 与 Gateway API Inference Extension 文档从初始占位稿完整撰写。API version、字段和 provider 行为属于时效性细节；本章保留 CRD reconciliation、InferencePool/EPP、worker topology、KV event/data separation 等架构职责。

时效性边界：本次核验对应 KServe `0.18` 架构页。Gateway、HTTPRoute、
InferencePool/EPP 与 PD flow 是该版本的实现边界；长期结论仅是声明式
topology/control contract，不是字段或依赖版本承诺。

Official entry points：

- KServe LLMInferenceService overview: https://kserve.github.io/website/docs/model-serving/generative-inference/llmisvc/llmisvc-overview
- KServe LLMInferenceService architecture: https://kserve.github.io/website/docs/concepts/architecture/control-plane-llmisvc
- KServe dependencies: https://kserve.github.io/website/docs/model-serving/generative-inference/llmisvc/llmisvc-dependencies
- Gateway API Inference Extension: https://gateway-api-inference-extension.sigs.k8s.io/
- InferencePool API: https://gateway-api-inference-extension.sigs.k8s.io/api-types/inferencepool/

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-09643:start -->
- `SF-2026-ARXIV-2606-09643` — Daily `2026-06-09`；primary `arXiv:2606.09643v1`；Books review `books-review:SF-2026-ARXIV-2606-09643`。

  **已吸收的语义增量：** extensible foundation model serving 需要把 base weights 与 extension state 虚拟化：共享公共层、按请求装载/组合扩展，并由 placement/cache 控制其生命周期。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09643:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-12688:start -->
- `SF-2026-ARXIV-2606-12688` — Daily `2026-06-12`；primary `arXiv:2606.12688v1`；Books review `books-review:SF-2026-ARXIV-2606-12688`。

  **已吸收的语义增量：** 复合多模态模型的 serving contract 应从固定 stage DAG 演进为 model graph + named walks，显式支持 seq/parallel/loop/dynamic-loop/stream 与 component placement。
<!-- daily-books-trace:SF-2026-ARXIV-2606-12688:end -->

- `SF-2025-ARXIV-2511-10554` — Daily2025-11-15补Nov14；same sole R115首次exact-v1 pipeline/partition/Algorithm1/评价/反侧必要由writer全文消费，2+1+2=5，仅输入依赖闭包服务单位与最小可分容量下界gap深入。保active2K/operator资格、rare过滤未证等价、BestFit-v-firstfit与超大bin未闭、STD/CV矛盾、有限静态对照与全费，不采完整packing/固定deadline/检测安全或净省。联合日界仅arXiv公告；workshop精确PDFpathDec19、OR历史publicdate/core未恢复，不授全球first/历史逐字同稿。未核像素/源码或复现；完整PRE/窄SAVE/fullselfread/same sole实际POST只后到事实，不预签。

- `SF-2025-ARXIV-2512-01039` — Daily2025-12-03补Dec02；exact-v1III–V及旧有效II–III，2+2+2=6/sole R7，stagecut/placement-vactualhandoff具体gap深入。保Expected非实测/solver未实现、20Mbps200ms反150ms、trustedinput非activationprivacy及全费；只条件proposal不授运行保证，不因未实现排设计研究，未核代码复现，PRE/SAVE/POST以后到实际记录。
