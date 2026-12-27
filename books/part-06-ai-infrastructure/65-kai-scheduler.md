# 第65章 AI 集群公平共享与 GPU 调度：以 KAI Scheduler 为例

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-KAI-SCHEDULER`
**Legacy Chapter:** Ch61
**Status:** 本版定稿

**Roadmap Intent:** 把 queue hierarchy、fair share、GPU sharing 与 consolidation 组合成 AI-native policy。

## 本章要回答的问题

KAI Scheduler 与通用 kube-scheduler、Volcano 的差异应怎样理解？它为什么强调 queue hierarchy、fair share、GPU sharing 和 workload consolidation？选择 scheduler 时应该比较哪些不变量？

本章的核心判断是：**KAI Scheduler 是把 AI workload 的组织公平、GPU sharing 与 placement efficiency 放入一个 Kubernetes-native scheduler 的工程实现；它没有改变 gang、quota、topology 和 preemption 的基本矛盾。**

[第 64 章](64-volcano.md)从一次整组放置与回收观察调度组合。本章换到层级队列：如果生产要保住 `R1` 的容量并给 `R2` 小流量验证留位置，研究团队是否能把暂时空着的 GPU 当成自己的长期额度？先看[父子队列怎样分账](#queue-hierarchy-与-fair-share)，再看[设备共享怎样验收](#gpu-sharing-不是免费容量)；最后用[同一批负载比较实现](#如何与-volcano-做工程选择)。这条线不把组织允许提交、分得物理设备和共置后的性能混成一次批准。

> 时效边界：KAI Scheduler 在 2026 年已由独立 `kai-scheduler` GitHub organization 维护，能力演进较快。本章按 2026 年 7 月官方仓库描述，生产使用需锁定 release、CRD 与 GPU Operator/DRA 兼容矩阵。

## 为什么 AI Cluster 需要更强的 Queue 模型

共享集群常同时运行：

- 小型 interactive jobs；
- 可 checkpoint 的长训练；
- 多节点 gang；
- 长期 inference deployments；
- 可以共享 GPU 的低利用 workload。

在独占集群或组织关系稳定的少量平级队列里，静态配额和简单优先级容易解释，也少付回收与协调成本。若组织既要限制整个研究组的总占用，又希望同组团队分享闲置份额，只按 Pod priority 会把两层资源关系压缩成一个数字。KAI 用 hierarchical queues 表达 parent/leaf、quota、priority 和 fair sharing，让 workload 归属先成为明确输入。

## Queue Hierarchy 与 Fair Share

可以把组织结构映射为：

```text
root
├─ research
│  ├─ team-a
│  └─ team-b
└─ production
   ├─ training
   └─ inference
```

Parent queue 表达一组团队的总资源政策，leaf queue 接收 workload。空闲份额可被其他 queue 使用，提高 work conservation；当 owner 需要资源时，再按 reclaim/preemption policy 收回。

Fair share 不等于每个时刻绝对平均，也不天然意味着按历史时间窗口记账。KAI 的[基础公平机制](https://github.com/kai-scheduler/KAI-Scheduler/blob/main/docs/fairness/README.md)在每个 scheduling cycle 结合 demand 计算 deserved quota，再按 priority 与 over-quota weight 分配余量；低于 fair share 的队列优先取得资源，超额借用则可能成为 reclaim 对象。另一个 [time-based fairshare 分支](https://github.com/kai-scheduler/KAI-Scheduler/tree/main/docs/time-based-fairshare)才把历史资源使用、窗口及可配置衰减加入余量与回收决策，deserved quota 仍优先。前者处理当前资源关系，后者补偿过去的占用，不能混成同一个算法或承诺。对在线 inference，还应先满足最小可用 capacity，再讨论剩余公平；算出额度也不等于节点、gang 与运行时容量已经可用。

层级的作用是让子队列同时受父边界约束。假设 `research` 父队列当前可分 8 GPU，`team-a` 与 `team-b` 各需求 6 GPU，政策设等权且无额外优先级或保证；一种目标分配是 `4+4`，不能因两个 leaf 分别允许 6 就承诺 12。若 `team-b` 只需 2，可暂用 `6+2`；稍后它又需要 6 时，目标回到 `4+4`，需要从 `team-a` 归还的目标差额是 2，而不是把 `team-b` 的全部未满足需求 4 都当成必归额度。实际释放多少、何时可用，仍取决于 reclaim 范围、运行成员是否可拆及恢复成本。这是层级预算的小例，不是 KAI 所有版本的固定分配算法。

若研究借用的是生产侧为未来请求暂留的容量，还要回到两边父队列的政策检查：哪些资源允许借、哪些用于维持 `R1` 可用性、`R2` 需要设备时能否及时归还。不能用下级队列的空余额去覆盖父级边界。即使记账允许 `R2` 使用两张卡，scheduler 也要找到满足同节点和设备档位的空位；找不到就等待或请发布方更改计划，不能自行降低资源或放宽上线条件。

## Placement、Consolidation 与 Fragmentation

KAI 强调 GPU workload placement 和 consolidation，其目标通常是：

- 把可放在一起的 workload 聚合，释放完整节点；
- 为大 gang 保留更可用的 topology shape；
- 减少 cloud autoscaler 无法缩容的半空节点；
- 在 sharing workload 中提高设备利用率。

但 consolidation 可能增加同节点干扰和故障 blast radius。平台应按 workload class 设置 packing policy，而不是对所有任务最大化密度。

仍用 `4+4` 的目标份额，假设两队上小时各用了四卡时。现在两台机器各空两张卡，A 需要同机四张，B 的四个单卡任务可以分散。即使把下次选择权先交给 A，它也没有合法位置；若不断让 B 填洞，A 可能一直等下去。可以让一台上的小任务结束后不再补位，等它凑齐四张。这段时间的空卡和 B 的额外等待就是保留整机的代价。比较策略时，要把各类作业从入队到可运行的时间和累计卡时一起看。

## GPU Sharing 不是免费容量

KAI 支持 GPU sharing，但共享后的 capacity 必须按实际机制解释。逻辑 fractions 不等于物理隔离：

- 显存是否独立限制？
- kernel execution 是否互相干扰？
- 一个 workload fault 是否影响其他 workload？
- device metrics 能否归属到 tenant？
- scheduler request 是否与 runtime 可见设备一致？

对 production Serving，application batching 或 MIG 可能更可预测；对 notebook/开发任务，time-based sharing 可能更经济。选择来自 SLO 与隔离需求，而非“共享率越高越好”。

例如两个任务各申请0.5GPU，只能说明逻辑账上合计为一张卡。若实际共享模式没有独立显存上限，两者各需12GiB峰值而设备只有20GiB，份额之和为1仍不能让24GiB工作集同时驻留；若有显存门，也仍需另验kernel干扰和故障域。第63章拥有这些模式的机制，本章的queue与placement必须消费其已验证容量，而不是自行把fraction翻译成等比例带宽或隔离。

## Gang 与 Workload Signatures

多 Pod AI job 仍需要 gang/cohort semantics。KAI 的 workload signatures 等优化可以减少大批同构 Pod 的重复 scheduling work，但它是调度性能优化，不改变每个 workload 的资源与拓扑约束。

Scheduler explainability 同样重要：为什么 pending、为何选中某 node、为何被抢占，应该通过 Kubernetes Events 或其他 evidence 可查询。没有原因码，fairness 只能靠猜测。

## DRA 与设备能力

官方当前列出针对 NVIDIA ComputeResources 的 DRA 支持。DRA 可让 request 表达 device attributes 和 claim，而 scheduler 仍需解决：

- queue admission；
- gang atomicity；
- placement score；
- borrowing/reclaim；
- failure recovery。

因此 DRA 是 resource contract，不是完整 AI scheduling policy。

## 如何与 Volcano 做工程选择

不应问“哪个功能更多”，而应验证：

| 维度 | 要验证的问题 |
| --- | --- |
| API contract | 与现有 Operator/Kueue/CRD 如何集成 |
| Gang | admission、reservation、partial failure 语义 |
| Fairness | hierarchy、borrowing、reclaim 是否符合组织政策 |
| GPU modes | full/MIG/sharing/DRA 的真实隔离 |
| Topology | NVLink/RDMA/node group 是否可表达 |
| Scale | scheduler latency、throughput 与 failure behavior |
| Operations | upgrade、events、metrics、debug 与 rollback |

基准必须使用真实 workload distribution，而不是只测空集群每秒调度多少 Pods。例如在两种配置里重放同一批租户到达、训练 checkpoint 和 `R2` 启动要求：用实际分配记录检查借出与归还，用作业进度和服务探测确认资源变成了有效工作，把重算、冷启动和共置干扰都计入。若释放更快却把既有服务的尾延迟推过门限，不能只凭更高占用率判选型胜出。

## 本章在知识树中的位置

第 63 章给出问题，第 64～65 章给出两种 runtime mapping。Scheduler 只负责资源 admission/placement；第 66 章转向 Evaluation System，讨论如何把 workload、artifact、dataset/environment、scorer 与结果绑定，使“用了多少 GPU”能关联“产生了什么有效结果”。

## 自检问题

1. 为什么 Pod priority 不能表达完整组织公平？
2. Hierarchical queue 如何支持资源借用？
3. Consolidation 的收益和风险是什么？
4. GPU sharing 为什么必须说明隔离语义？
5. DRA 改善了什么，又没有解决什么？
6. 比较 Volcano 与 KAI 时应使用哪些稳定维度？

## 小结

KAI Scheduler 将 hierarchy、fair share、GPU placement 与 sharing 组合为 AI-oriented scheduler。正确选择不来自产品名，而来自 workload、隔离、拓扑和运营契约是否匹配。资源到位且任务完成，只说明这次执行有机会产出证据，不说明模型可发布。[第 66 章](66-evaluation-system.md)用另一个问答升级案例，从对象、数据、量尺与门禁追问：如果新版本平均多答对几道题，什么证据仍足以阻断发布？

## Review notes

本章不声称 KAI 在所有维度优于 Volcano，只映射其当前官方能力，并强调版本边界。第 64、65 章共享第 63 章的比较坐标。

官方入口：

- KAI Scheduler repository: https://github.com/kai-scheduler/KAI-Scheduler
- KAI quickstart and queues: https://github.com/kai-scheduler/KAI-Scheduler/tree/main/docs
- Kubernetes DRA: https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
