# 第64章 Gang 与队列调度：以 Volcano 为例

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-VOLCANO`
**Legacy Chapter:** Ch60
**Status:** 本版定稿

**Roadmap Intent:** 把 PodGroup、Queue、actions 与 plugins 组合成 batch/AI workload 调度。

## 本章要回答的问题

Volcano 为什么在 kube-scheduler 之外引入 PodGroup、Queue、actions 和 plugins？Gang scheduling 只是“多个 Pod 一起启动”吗？如何理解 enqueue、allocate、preempt 与 reclaim 的组合？

本章的核心判断是：**Volcano 把 job/gang 与 queue 作为一等调度对象，用 session 中的 actions 驱动状态转换、plugins 提供具体决策，从而补足默认逐 Pod scheduling 对 batch/AI workload 的表达。**

[第 63 章](63-gpu-scheduler.md)留下一个具体问题：同一个集群里，新训练任务的 8 个成员各自能找到候选，但 `4+4` 空卡并不满足它的单节点约束。逐 Pod 调度适合独立成员，到了这种 job 就要先描述[共同的最小集合](#为什么需要-podgroup)。本章先让这组资源可被统一检验，再看[队列如何归还资源](#一个资源借用例子)。中间的 actions 和 plugins 解释谁推进决策、在哪一处执行约束，而不是一套所有集群都应采用的配置。

> 时效边界：Volcano release 与文档版本并不总同步，本章描述稳定概念。具体 action/plugin 字段必须以目标 release 的官方文档和 CRD 为准。

## 为什么需要 PodGroup

一个分布式任务包含多个强关联 Pods。若逐个调度，可能产生：

```text
3 / 8 workers running
5 / 8 workers pending
GPU occupied, training progress = 0
```

`PodGroup` 用 `minMember` 和可选 `minResources` 声明最小可运行集合。资源不满足时，整个 group 保持 pending；满足后才进入可调度状态。

本例的 group 只有 8 个 GPU worker，各需一张兼容卡，训练 world 不可缩小，所以最小集合就是 8 个成员。`minMember=8` 只表达成员数，不表达卡型、每个成员的资源请求或节点内互联条件；这些约束还要由对应的 workload 和放置规则表达。即使预估 cluster 容量够、`enqueue` 允许它参与调度，`allocate` 也不能把两个节点的 `4+4` 当成该 job 的合法放置。

Gang 并不总要求所有 Pods。`minMember` 可以低于总成员数，但只有训练框架真正支持该最小拓扑时才安全。错误配置会让 workload 在“已调度”后仍无法建立 world。

把两台各空四卡改成一台空八卡，再让两个同样的作业竞争。若各占四张且谁都不退，设备已分完，却没有一个八人组能开始训练。先给一组完整的八张，至少有机会让它跑完、释放，再轮到另一组；绑定后若有一个进程没有加入，仍须由运行时报告建组失败。反过来，若两组都验证过四卡起跑、扩容时可重新分片，`4+4` 就能让两组同时取得进展。继续坚持等八张会让一组白等；是否值得并跑，还要扣掉重分片的停顿。

## Queue 是长期资源关系

Volcano Queue 收纳 PodGroups，并表达：

- capability：可使用上限；
- guarantee：为本队列预留、不能被其他队列借用的资源；
- deserved：应得份额，空闲时可被其他队列借用；
- weight/priority：共享与排序；
- reclaimable：本队列超额占用的资源能否被其他队列回收；
- hierarchy：组织层级。

Queue 不是简单 FIFO 列表。它把 tenant policy、资源借用和归还带入调度决策。Job priority 与 queue priority 也不是同一层：前者比较队列内/跨队列 workload，后者表达组织资源关系。

按[官方 Queue 字段语义](https://volcano.sh/docs/v1.12.0/keyfeatures/queueresourcemanagement/)，`reclaimable` 配在可能被回收资源的队列上：A 想收回 B 超额占用的份额时，要检查的是 B 是否允许回收，而不是把 A 的 `reclaimable` 当成追索开关。`guarantee` 与 `deserved` 也不能混用；若 A 的 8 GPU 全是不可出借的预留，后面的“B 借用 A 的空闲份额”就不是同一个合法配置。

## Actions 是调度状态机

可以用以下流程理解主要 actions：

```text
enqueue
  decide whether a PodGroup may enter scheduling

allocate
  assign currently available resources

backfill
  place BestEffort Pods without explicit resource requests

preempt
  resolve priority conflicts within one queue or job

reclaim
  a queue takes back resources borrowed by another queue
```

`preempt` 与 `reclaim` 常被混用。Preemption 关注 workload priority；reclaim 关注 queue entitlement。实际 victim selection 还要考虑 checkpoint、service availability 和 disruption cost。

## Plugins 提供决策规则

Volcano scheduler 在 session 中按 actions 调用 plugins。常见职责包括：

- `gang`：PodGroup 最小成员约束；
- `predicates`：node feasibility；
- `priority`：优先级；
- `drf` / `proportion`：公平份额；
- `binpack`：减少碎片；
- topology/nodegroup related plugins：位置约束。

配置不是把插件名字越多越好。多个 plugin 可能同时影响 order、victim 或 node score；若没有明确 policy precedence，结果难以解释。

可以把action理解为“现在要作什么决定”，plugin理解为“按什么条件决定”：allocate阶段即使给某node很高的bin-pack分，也不能越过gang最小成员或设备不兼容的硬门；preempt阶段即使找到低优先级victim，也要满足适用的队列与抢占限制。这是规则分层的解释，不把前面的抽象顺序当作所有版本的默认配置。验收时应能从事件追到究竟哪条门阻止了决策，而不只看到最终score。

## 一个资源借用例子

再换一个用量快照看借用：仍是 16 卡集群，队列 A 与 B 各应得 8 GPU，A 当前使用 4，B 使用 12。这里只把可借出的份额记作 `deserved`，不把它当成不可借的 `guarantee`。A 新来一个 4-GPU job。先核对它是否进入调度路径：[官方 Actions 说明](https://volcano.sh/docs/scheduler/actions/)指出，若 `enqueue` 拒绝入队，控制器可能尚未创建等待的 Pod，`preempt` 或 `reclaim` 也就可能没有触发机会。显式申请四卡的任务不能指望此处的 `backfill` 填空。假设它已经进入可触发回收的路径，再比较：

- 没有 reclaim：A 可能继续等待，虽然 B 借用了 A 的份额；
- 立即 reclaim：B 的 job 被抢占，利用率公平但造成重算；
- grace period + checkpoint-aware reclaim：降低损失，但增加实现与等待。

`reclaim` 的理由是 B 超占了 4 卡且允许回收，不需要先证明 A 新 job 的 Pod priority 比 B 的高；能不能选中具体 victim 仍取决于有效策略和运行状态。例如若受保护的在线服务容量中含有 `R2` 的灰度副本，就不能只因 B 超额而默认它是可中断的 victim。策略要综合 SLA、checkpoint interval 和 workload class；Volcano 提供机制，平台仍需定义政策。

“应归还4GPU”也不等于“能安全释放恰好4GPU”。若B的最小可恢复单位是一个8-worker job，平台不能任意删除其中4个worker再声称剩余一半仍在有效训练；要么框架支持经过验收的弹性收缩，要么保存状态后按整组恢复。发出抢占决定、checkpoint可恢复、进程停止与设备真正可再分配又是四个时点。等待归还期间，A的应得份额并没有变成已可用容量；立即回收与给宽限期因此分别交换等待成本和重算成本。

## 与 Training Operator 的连接

[第 60 章](60-training-operator.md)的 Operator 在此集成中创建或关联 PodGroup，并汇总 training job status；Volcano 在配置的调度策略下决定 group 何时具备参与调度的资格、能否形成 gang 以及如何放置。

```text
TrainJob desired topology
→ Operator builds workload / PodGroup
→ Volcano admits and places
→ Pods run training framework
→ checkpoint and terminal status
```

任何一层都不能假设其他层已验证全部条件。Scheduler 不懂 TP degree，Operator 也不拥有集群公平策略。

## 可观测性与可解释性

至少应记录：

- PodGroup pending reason 与等待时间；
- enqueue/unschedulable condition；
- queue allocated/deserved/borrowed；
- gang reservation 成功率；
- preempt/reclaim victim 与原因；
- scheduling latency 与 fragmentation；
- job completion time 和 GPU useful time。

只看 GPU utilization 可能把“部分 gang 空转”误判为高效。

## 本章在知识树中的位置

Volcano 是第 63 章通用机制的一种实现：以 batch job、PodGroup、Queue 和可插拔 pipeline 为中心。这里的排队准入、组放置与训练进度各从自己的记录取证，不能从某个阶段的成功倒推上下游都已完成。

## 自检问题

1. `minMember` 为什么不一定等于全部 Pods？
2. Queue 与 FIFO 请求队列有何不同？
3. `preempt` 与 `reclaim` 的政策对象分别是什么？
4. Actions 与 plugins 如何分工？
5. Volcano 为什么不能验证训练并行布局正确？
6. 哪些指标能发现“GPU 已占用但 job 无进展”？

## 小结

Volcano 将 batch/AI workload 的 job、gang 和 queue 关系显式化。它提供资源状态转换与可插拔政策，但平台仍需决定公平、抢占和恢复的业务含义。A、B 若不只是平级队列，而是分别属于生产与研究，下级应得份额还要经过父队列的约束；[第 65 章](65-kai-scheduler.md)以 KAI 为例，用同样的资源与恢复问题比较层级公平和 GPU 共享，而不把它当作 Volcano 的后继版本。

## Review notes

本章按 mechanism-to-runtime 组织，不做安装或参数手册。与第 60 章 Operator、第 63 章通用 GPU scheduling 和第 71 章 multi-tenancy 保持清楚边界。

官方入口：

- Volcano PodGroup: https://volcano.sh/docs/concepts/podgroup/
- Volcano Queue: https://volcano.sh/docs/concepts/queue/
- Scheduler actions: https://volcano.sh/docs/scheduler/actions/
- Queue resource management: https://volcano.sh/docs/keyfeatures/queueresourcemanagement/
