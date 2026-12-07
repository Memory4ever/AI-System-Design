# Ch63 第二轮独立实质语义复核

- 唯一 owner：`PLATFORM-GPU-SCHEDULER` / `books/part-06-ai-infrastructure/63-gpu-scheduler.md`，只写本章与本收据。无共享 State/todo、其他章、Research 或子 agent 工作。
- 本章 fresh 完整重读 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`；State 只读顶部 Books 授权，不继承旧章或既有审核通过。按 documentation-and-adrs 的 why/条件/责任边界原则，不新建 ADR。
- 全章私有快照先于正文读取创建并与工作文件 SHA 核同：`/private/tmp/sem-ch63-20261117-I7YSyr/ch63-baseline.md`。
- Baseline SHA256：`b7eb59f61f04f640ac074197196a1cedfac327e995919dbff5ac97c9e7c15d22`（469 行）。
- Final SHA256：`2fe7951f2a4d02b5d591b1d7bfa74e83907844d075afa189aba998e7fbbef385`（471 行）。

## 实际读界与全文语义判断

正文按 baseline L1–160、L161–320、L321–394 连续实际读至真正 `## Review notes` 前；baseline Review notes 在 L395（final L397）。第三次有界输出亦覆盖证据尾，只用于保全，不按旧通过结论验收。相邻只读 Ch62 小结与 Ch64 开篇 L1–45，核 endpoint selection→device placement→具体 gang/queue 控制对象的交接。

本章以硬约束可行性收缩 installed→healthy→topology→policy→useful capacity，再用 Filter/Score/Bind、碎片例子、gang/queue/DRF 建立基础；随后把 sharing、预测/快照、DRA、power、lease 与等待界依次放进同一资源合同。逐段核的主要机制与边界：

- 两台8GPU/四个2GPU任务的形状碎片例、TP/DP/PP 通信组、DRF 的 GPU/CPU dominant share 算例均服务于“卡数非可行形状”，不替硬拓扑与长期公平保证。
- MIG 合法起点/重排、time-slicing、MPS、application batching 不互换；host-spill、功率、L2/HBM、同SM profile 与联合模型误差都未从分区名称推出硬 SLO。
- HBM bitmap/gate、driver/device 受限 policy、kernel split/有限 launch 队列、SM profile 校准、fault barrier/standby 与跨 API address/scheduling domain 有独立执行与恢复资格；旧独占/MIG/保守路径保留。
- 异构性能预测、anchor compaction、age/restart、常驻context/小批、spot gang 迁移、workload snapshot/portfolio、quality variant 与 predictor binary 逐项支付 profile、状态迁移、发布和失败成本，不让 Score 越过 Filter。
- DRA inventory/claim/allocation/node prepare 与 core/扩展稳定级别分开；推理 iteration 与 cluster placement 层次明确。
- Power cap/frequency、站点/流量、board/facility meter、grid dispatch、phase coupling、lease/reclaim 与 ETA 的稳定/矩条件分别验收，没有从均值利用率推出 deadline 或设施履约。

除下面一个贯穿前后的语义问题外，未发现需要删除有效机制或调整 owner 的具体证据；没有为制造 diff 重排这些内容。

## 具名问题与最小修订

原开篇把 gang 写成多个 Pod“必须同时启动”，后面的 snapshot 图与段落又写 atomic commit 避免 partial placement，却没有说明原子性止于哪一层。读者容易把组级调度决定扩大成所有节点的启动/driver准备/训练world一次性就绪，进而误判部分失败恢复。

本轮仅将开篇一句改成“最小成员共同取得可运行资源”，并在 workload snapshot 节新增一个自然段：按目标 1.36 的 `minCount` 放行语义，可调度成员进入 binding，额外成员仍可能 pending；新尝试失败不自动撤销既有绑定。Binding 可并发且会失败，后续 runtime readiness 与 workload controller 的超时/重试/恢复仍是另一份合同。原 single snapshot、atomic scheduling decision、reservation/fairness、实验性和搜索限制全部保留；没有把原有效原子调度设计说成不存在。

## Primary 定点核验

- [Kubernetes 1.36 workload-aware scheduling 官方说明](https://kubernetes.io/blog/2026/05/13/kubernetes-v1-36-advancing-workload-aware-scheduling/)：实际读 PodGroup cycle、单一 snapshot、整体 scheduling decision、成功移至 binding、minCount 和已绑定成员不撤销的说明，以及异构/依赖组算法不完备的限制。只核本次原子性作用域，不升级为全部当前版本实现。
- [Scheduling Framework](https://kubernetes.io/docs/concepts/scheduling-eviction/scheduling-framework/)：实际读 scheduling/binding cycle 区分、binding 可并发/失败重试，以及 Reserve/Unreserve/Permit。Node prepare/训练 world readiness 与调度承诺不同，是由上述分层推导的工程边界，不是声称 scheduler 提供新的启动事务 API。
- 未重新全文审阅所有旧 paper/driver，未运行集群或 fault injection；不以静态书稿检查授 runtime/生产保证。

## 保存后检查与保全

- 完整 baseline→final diff 已实际读过；开篇更正与双侧 final L17–37，新增段与双侧 L223–263 已实际读回；另完整读回 snapshot 节 L210–246，确认前置图/整段限制→新增作用域→portfolio 衔接自然。
- Delta 仅 baseline L28 一行替换和 final L233–234 纯 insert；其余原行保留。Review notes 后16877 bytes、37个 HTML markers、7个完整 fenced blocks、52次旧URL逐字相同；原容量/优化/DRF例子、代码图示、限制与引用尾未删。
- 本地 Markdown 目标无缺失；围栏数量/配对保持；限定本章 `git diff --check` 通过。本收据另做 no-index 空白检查。未 stage/commit/push、未改其他 ownership 或恢复 Research。

结论仅覆盖 Ch63 全文独立语义审读及这个原子性/就绪边界修正。Ch63 ownership 已释放，等待 root 分配。
