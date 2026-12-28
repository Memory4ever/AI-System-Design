# Lab 12 — AI Platform Control Plane

**控制器重启后，谁能证明流量真的切到了获准版本？** 一次性发布可以靠脚本串联。多个任务争用资源、就绪事件又可能迟到时，控制器需要持续核对期望与实际状态，客户端还要独立核实响应版本。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `PLATFORM-FOUNDATIONS` / `PLATFORM-KUBEFLOW` | Ch57～58 | Platform contract / composition |
| `PLATFORM-MODEL-REGISTRY` / `PLATFORM-TRAINING-OPERATOR` | Ch59～60 | Asset/workload control |
| `PLATFORM-KSERVE` / `PLATFORM-GATEWAY` | Ch61～62 | Service/traffic control |
| `PLATFORM-GPU-SCHEDULER` / `PLATFORM-VOLCANO` / `PLATFORM-KAI-SCHEDULER` | Ch63～65 | Resource/queue/fairness control |

## Prerequisites

A 读取 [07A](../07-training-lifecycle/README.md) 的制品清单、[09A](../09-distributed-training/README.md) 的进程与分片、[10A](../10-inference-serving-engine/README.md) 的请求记录、[11A](../11-distributed-inference/README.md) 的拓扑与路由。B 另需两个可启动的服务版本和隔离的测试路由。

## 双版本预检

同一份已验证可加载的权重可配两套执行配置，例如两种批大小上限。记录各服务版本对应的制品 ID、配置差异与实际生效值，无需另训模型。

在隔离测试路由上启动两版服务，手动按「现用 → 候选 → 现用」各发一次相同输入。用请求 ID 对齐客户端响应、实际处理请求的进程和生效配置。未能确认切回时先修复路由。此步骤只验证测试环境，控制器重启和资源争用另在 B 验收，发布决定另看 [Lab 13](../13-evidence-governance/README.md)。

## A 机制验证

1. 固定现用和候选服务各自的制品与配置。沿一次手工发布列出训练、制品、服务、路由、资源申请五类对象的版本，标明谁声明期望、谁读回状态、谁能切流。
2. 在同一组事件上对照手工切换与声明式协调。重复、乱序投递就绪事件，对照期望版本和实际观测版本。旧状态不能批准新版本，重复协调不能增加实例或流量。
3. 同一队列放入两个竞争任务，故意只满足整组申请的一部分，记录拒绝或排队原因。释放资源后重放，核对整组准入与资源余额。

## B 工程验证

1. 在本地隔离进程或测试集群运行控制器、两个版本的服务和路由。固定请求清单，对照正常与资源受限两档。沿指定版本的协调函数追踪事件、排队时间和实际响应版本。
2. 候选已创建但尚未就绪时重启控制器，重发旧事件。用客户端响应核对流量仍在旧版。恢复配额，等待候选就绪并按计划切流，核对实际响应。撤回候选，再查旧版路由与配额归还。

## Acceptance Criteria

- [ ] **A** 从事件重建五类对象的版本和归属。重复、乱序与部分资源满足均未导致错误放量。
- [ ] **B** 两档下均能从请求查到决策事件、响应版本和资源账。重启后无重复分配，撤回后旧版可用。报告等待与恢复代价，说明手工路径何时仍适用。

**选做**　跨集群或多调度器实测。进程配额只支持本地调度结论，KServe、GPU 拓扑和集群抢占分别需要对应环境的证据。

## Next Lab Handoff

12A 向 [Lab 13A](../13-evidence-governance/README.md) 交付版本、资源和决策事件，12B 向 13B 交付隔离服务、灰度入口和已验证的回退版本。12 验证如何执行切换，13 判断何时允许切换。
