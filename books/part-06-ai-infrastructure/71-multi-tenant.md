# 第71章 Multi Tenant

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-MULTI-TENANT`
**Legacy Chapter:** Ch67
**Status:** 本版定稿

**Roadmap Intent:** 多团队共享平台时的隔离、配额和权限。

## 本章要回答的问题

Tenant 是 namespace、团队、客户，还是预算与信任边界？为什么 RBAC 加 ResourceQuota 仍不足以隔离 AI workload？共享 GPU、模型、cache 与 observability 时，哪些状态会跨租户泄漏？

本章的核心判断是：**Multi-tenancy 是 tenant identity 在 control、data、resource 与 evidence planes 上的一致执行。Namespace 是重要机制，但不是完整租户模型。**

第70章能将资源消耗记到账上，但账本还需要知道“谁有权消耗、影响到谁”。本章先确定租户主体并传播可信身份，再检查对象、设备、服务状态和观测证据各自的隔离；效率优化只在这个共同边界内进行，不能由共享成功反推隔离已成立。

## 先定义 Tenant 与信任级别

Kubernetes 本身没有一等 `Tenant` 对象。平台需要定义：

```text
tenant identity
owner and principals
projects/namespaces
data and model scope
resource entitlement
network and runtime isolation
budget and retention
audit boundary
```

内部团队共享与不互信外部客户不是同一风险。所谓 soft/hard tenancy 是连续谱；若威胁模型要求强隔离，独立 cluster、virtual control plane、VM 或 dedicated hardware 可能比复杂共享策略更合适。

## Identity Propagation

外部用户经过 Gateway 后，应转为不可伪造的 workload principal：

```text
external identity
→ authenticated principal
→ tenant/project
→ authorization decision
→ workload/service account
→ resource/accounting labels
→ evidence and audit
```

不能信任用户自行填写 `tenant_id` label。Identity translation 与 policy decision 必须由可信控制面完成。

## 四个隔离平面

| 平面 | 典型控制 |
| --- | --- |
| Control | RBAC、admission、namespace/virtual control plane、CRD ownership |
| Data | object-store IAM、NetworkPolicy、secrets、encryption、sandbox |
| Resource | quota、queue、fair share、priority、node/device isolation |
| Evidence | metric/log/trace access、redaction、cost attribution、audit |

只隔离 Kubernetes objects 而共享 object-storage credentials，仍可读到其他租户数据；只做 data isolation 而没有 queue fairness，又会遭遇 noisy neighbor。

以 R2 小流量为例：只有被授予资格的租户甲可以进入候选版本。网关把认证主体与甲的实际 entitlement 绑定后，engine 仍须核前缀缓存的安全域，日志查询仍按证据访问策略过滤，消费回执也只能记到实际租户。即便租户乙发送相同 token，是否共享仍由已验证的信任与隔离合同决定；只有 namespace 或同一批成功不构成许可。要求不互信租户强隔离且缓存或资源观察无法封闭时，宁可改用独立进程、独立 worker 池或专属设备，接受利用率下降。

## Namespace 的能力与缺口

Namespace 提供 namespaced object 与 Role/RoleBinding 的边界，并承载 ResourceQuota、LimitRange 和 NetworkPolicy。缺口包括：

- cluster-scoped CRD、webhook、StorageClass 与 node；
- GPU queue 的组织公平；
- shared model server 内部的 request/cache；
- external object store 与 registry；
- shared observability backend；
- platform API 中非 Kubernetes 资源。

因此 tenant identity 必须跨系统传播，不能在进入 Kubernetes 后丢失。

## GPU 与 Queue Fairness

Quota 表示上限，Queue fair share 表示竞争时的长期分配，reservation/guarantee 表示最低承诺。三者不同：

```text
limit      do not exceed
guarantee  entitled minimum under policy
fair share allocation when demand competes
```

允许 borrowing 可提高利用率，但需要可解释 reclaim。Production inference 的最低 replicas/GPU 可能不可抢占，训练则可在 checkpoint boundary 抢占。公平必须结合 disruption cost。

例如一个16GPU池给A、B各设12GPU上限与4GPU最低承诺：A独占空闲期可用12张，并不意味竞争时仍独享12张；双方都有足够需求时，某个对称公平政策可分成8+8。这里上限、承诺和公平政策回答三个问题，8+8只是说明性策略。若借出的资源承载不可拆gang，权益改变后还须按可安全停止与释放的边界回收，而非直接减一个配额数字。

## Serving 与 Cache 隔离

多租户 model server 可能共享：

- weights 与 GPU；
- continuous batch；
- prefix/KV cache；
- adapter slots；
- request queue；
- tokenizer/service logs。

共享能提高效率，也带来 timing side channels、prefix collision、adapter mix-up 和资源干扰。Cache key 至少应包含 tenant policy domain、model/tokenizer/adapter identity；敏感租户可禁用跨租户 prefix reuse 或使用独立 pool。

Cache命中还要分成内容兼容与使用资格：相同token和模型说明这份计算结果可能可复用，不证明当前主体有权读取产生它的材料。授权检查、共享政策与命名空间必须先成立，再判断字节/执行身份是否兼容；把tenant字符串加入key只能参与隔离，不能替代可信身份或对象权限检查。

设 A、B 共用公开基座，同一段文字分别出现在 A 的受限材料和 B 的输入里。若政策只允许共享基座，B 可以用公共权重重新计算，不能借内容相同命中 A 的私有页。限流到每分钟一次也没有改变这一次读取的权限。撤销 A 的权限时先阻止新的未授权命中，再按在途任务的撤权规则处理已有引用；最后一个引用退出才归还物理页。反过来，页已回收也不能证明日志或派生摘要已撤权。

Provider 侧按 account 或 organization 隔离 cache，在用户直连时是合理边界；经过 gateway 后，共享 credential、默认
metadata 或退化的 identity translation 可能把多个外部用户压进同一个 provider cache domain。端到端 cache identity
因此要绑定 external principal、gateway principal、provider account/BYOK、model/revision 与 tenant sharing policy。
Gateway 负责可信的 identity translation，provider cache owner 执行 isolation key；tenant policy 决定是否共享，
timing 或 metadata probe 只能提示异常，不能证明缓存内容已被恢复。

完整 identity 可保留租户内复用并发现明显跨域现象，却会造成 namespace fragmentation、hit-rate 损失、测量噪声、
负载和时间漂移；provider 内部不透明时仍无法形成完备证明。敏感 workload 应禁用共享 cache、使用专用 credential/
pool 或完整重算，普通单租户调用继续使用 provider 原生 cache。exact-v1 的观察只覆盖论文披露的三个 provider、
随机 prompts 与检测阈值，不支持从 timing signal 推导具体内容泄露。

同一原则也适用于任何上游托管模型：credential 不只是计费凭据，还可能隐式决定 provider 侧 cache、rate limit 与日志域。本地禁用跨 principal 的状态复用，并不能阻止 provider 内部共享 cache。按[KeyPooling §VII 的边界合同](https://arxiv.org/html/2608.17485v1#S7)，上游最终每次 cache lookup/write 都须落入 provider 实际隔离的 principal domain，或由 provider 强制使用从可信租户身份派生的隔离 namespace；retry、fallback 与嵌套转发也不能丢失它。不同 key 字符串不自动证明不同隔离域，实际 credential/organization identity 仍须写入请求 evidence。独立凭据增加密钥治理和 cache fragmentation；上游无法确认隔离语义时，敏感租户应使用已验证独立的 endpoint，或由真正 cache owner 关闭相关复用，做不到就拒绝该敏感路由，而非只关闭本地 cache。<!-- semantic-body-binding:SF-2026-ARXIV-2608-17485 -->

<!-- source-family:SF-2026-ARXIV-2605-30613 -->

## Cache Replacement 与 Admission Responsibility 是两件事

共享 prefix cache 的 replacement policy 回答“现在保留哪个 block”，却不回答“哪个租户造成了新增压力”。如果污染请求结束后责任也消失，攻击者可以持续制造一次性 prefix，让其他租户承担 eviction。平台应按新生成 block 计量 admission debt，使责任跨请求持续，并在 promotion 或 eviction 时优先回收高债务来源。

这不是要取消 work-conserving sharing：空闲容量仍可被任何租户使用，只是共享收益不能抹掉资源责任。debt policy 会增加状态和治理复杂度，也不天然等于业务公平；replacement value、租户配额和 chargeback 仍是独立控制面。
<!-- source-family: arxiv:2608.01657v1; daily: 2026-08-04; semantic-body-binding: persistent-prefix-admission-responsibility -->

### 共享 Backbone、私有状态：多租户 VLA 后训练的隔离与复用边界

每个租户独占完整 model、rollout workers 和 optimizer state，隔离最清楚，也便于单租户恢复；当 backbone 相同而 action head、optimizer 和 environment 不同时，这种复制会浪费 resident weights 与 shared forward。可以把 immutable base revision 作为共享 owner，把 tenant-private action module、optimizer、policy version、rollout buffer 与 environment state 保持隔离，并只对 schema/shape 兼容的请求做 group batching。

共享的是可验证的 forward artifact，不是 mutable tenant state。batch key 至少绑定 base revision、processor/action schema、precision 和 compatible prefix；gradient、optimizer step、reward、checkpoint 与 rollout lineage 仍按 tenant 分账。任一租户失败或更新不能推进其他租户的 policy version，也不能让 private observation 进入共享 cache。

这条路线以更高调度与隔离复杂度换 aggregate utilization，并不保证每个租户 wall time、tail SLO 或公平性改善。租户模型差异大、隐私要求高、batch compatibility 低或故障域不能共享时，独占 worker 仍更合适。当前证据主要来自模拟和受控多租户 VLA pipeline，不是生产级 fault-isolation 证明。

## Noisy Neighbor 不只来自 GPU

前面保护了逻辑主体和共享模型状态，下面转向无法只靠namespace切开的共同资源。干扰既可来自软件队列，也可沿物理供电域传播；需要分别定义容量、观测与执行控制，不能用一项GPU quota覆盖全部。

共享平台还会争用：

- API server 与 controller queues；
- object-store bandwidth；
- network/RDMA；
- image/model download；
- registry/tracking database；
- logs/traces cardinality；
- Gateway connections。

每个共享组件都需要 tenant-aware limits、backpressure 和 observability，否则 GPU quota 正确仍会出现跨租户故障。

设备独占也不等于副作用隔离：两个租户即使不共享 GPU、进程或网络，仍可能位于同一 PDU、UPS 或上游供电域，合法 workload 的同步功率变化因而能越过逻辑资源边界。资源隔离合同应把租户到这些共享物理域的映射、瞬态/频谱观测与可信设施侧验收分开保存，不能用平均利用率、board power cap 或低采样遥测自签整个域安全。[受限 GPU—电力链实验](https://arxiv.org/html/2607.05993v1#S5)支持局部扰动经电源链衰减并重塑的风险路径，却没有实测千卡同步或大电网级联；器件、拓扑、控制模式与同步假设改变后必须重新验收，不能搬用仿真阈值。更细计量、跨租户负载协调及设施 buffer 会增加观测、调度、转换损耗和可用性成本，buffer/检测的完整防御效果在该研究中仍属待验。物理域或验收不可得时，保留可信本地硬限额、保守准入与设施明确允许的负载范围，必要时拒绝共享；专属 GPU、 namespace 和正常软件权限仍有用，但不提供供电故障域独立的证明。<!-- source-family:SF-2026-ARXIV-2607-05993 -->

### Agent Tool Call 需要可传播的 OS Resource Domain

只在 pod 或 agent process 层设置 quota，在每个 agent 生命周期短、工具单一且负载可预测时足够；一个 agent 并发调用 shell、browser、compiler 或数据处理工具后，CPU、memory 与 I/O 消耗属于不同 effect，却被聚合进同一容器，平台无法把 noisy neighbor 归因到具体 tool call。执行控制面应把 `(tenant, agent run, tool call, attempt)` 传播为 OS resource domain，由 cgroup/eBPF 等机制施加和观测有界资源；agent 只能提出工具调用，可信 runtime 才拥有 domain 创建、限额与回收。

细粒度隔离提高归因与自适应控制，却增加 hook/telemetry 开销、policy oscillation、初始化尖峰、镜像下载归属和 retry 累积问题；工具极短或 OS primitive 不完整时，per-process/pod limit 仍是可验证 fallback。`arXiv:2602.09345v1` 的 exact-v1 只支持 AgentCgroup 的 per-tool resource domain、eBPF 控制/遥测与作者 CPU/memory prototype，不证明 GPU、网络、所有工具或生产多租户安全均已闭合。

<!-- source-family:SF-2026-ARXIV-2602-09345 -->

## 本章在知识树中的位置

本章把 identity、queue、cost 与 evidence 组合成租户边界。下一章进一步按威胁模型检查数据、模型、runtime、API、Prompt 和工具供应链，说明 tenancy 是 security 的一部分而非全部。

## 从机制演进到系统设计

多租户从 Namespace 与 quota 隔离扩展到共享 resident backbone 后，兼容的 forward prefix 可以 group batch，但 action head、optimizer、rollout、policy version 与私有 loss/backward 必须在 tenant 边界前拆分。共享计算不等于共享训练状态或发布权限。

更高利用率换来侧信道、错误聚合、noisy neighbor 和 provenance 复杂度。prefix、policy 或 trust level 不兼容时，应回到独立 batch、独立 process 或专属 GPU；隔离强度必须随数据、状态和副作用风险提升。

## 自检问题

1. 为什么 Kubernetes 没有完整的一等 Tenant？
2. Namespace 提供什么，又缺少什么？
3. Limit、guarantee 与 fair share 有何区别？
4. 跨租户 prefix cache 有哪些风险？
5. 为什么不能信任用户提交的 tenant label？
6. 除 GPU 外还有哪些 noisy-neighbor 资源？

## 小结

Multi-tenancy 要让同一个 tenant identity 穿过 API、workload、data、GPU、serving 与 evidence。Namespace 是起点，不是终点。下一章把这些边界放入完整 security threat model。

## Review notes

- `SF-2026-ARXIV-2602-09345`（Status: Experimental）：exact-v1 支持 AgentCgroup 的 tool-call-level resource domain、eBPF control/telemetry 与自适应 policy prototype；证据主要覆盖 CPU/memory，并未闭合大镜像初始化、retry accumulation、GPU/network control 或生产隔离。https://arxiv.org/html/2602.09345v1

本章连接第 62 章 Gateway identity、第 63～65 章 queue、第 70 章 attribution，并为第 72 章 least privilege 与 supply-chain controls 提供资产/主体边界。

官方入口：

- Kubernetes multi-tenancy: https://kubernetes.io/docs/concepts/security/multi-tenancy/
- Kubernetes RBAC: https://kubernetes.io/docs/reference/access-authn-authz/rbac/
- Kubernetes NetworkPolicy: https://kubernetes.io/docs/concepts/services-networking/network-policies/
- JoyNexus（shared backbone / tenant-private post-training state；Status: Experimental）:
  https://arxiv.org/abs/2607.16074v1

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2607-16074:start -->
- `SF-2026-ARXIV-2607-16074` — Daily `2026-07-18`；primary `arXiv:2607.16074v1`；Books review `books-review:SF-2026-ARXIV-2607-16074`。

  **已吸收的语义增量：** 新增证据边界：A multi-tenant post-training service can share a resident VLM backbone while isolating tenant action heads, optimizers, rollout records and policy versions. Group batching is safe only across compatible forward prefixes and must split before private loss/backward/update. 该 delta 已进入 `books/part-06-ai-infrastructure/71-multi-tenant.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16074:end -->

- `SF-2026-ARXIV-2607-05993` — Daily2026-07-09补Jul08；exact-v1 §3–6/主表与直接限制，2+3+2=7，只采合法tenant workload→共享供电域及局部衰减/重塑的隔离差额。千卡/大电网为同步条件仿真，CPL/负功率控制式与量纲未闭不搬阈值；THD非发热比例/通用黑障、DoS曲线与EMI短序列非生产链路保证，防御未来工作。全设施测量/校准、协调、buffer损耗及正常服务回归计费；未核代码/全附图或复现，未执行任何GPU/电力攻击。PRE/root窄位/真实SAVE及同sole actualPOST以后到本日canonical记录为准，不预签。
