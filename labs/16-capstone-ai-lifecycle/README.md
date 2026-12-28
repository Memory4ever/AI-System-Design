# Lab 16 — End-to-End AI Lifecycle Capstone

**评测批准的版本、请求实际使用的版本和回退目标能否逐一核对？** 手工串联脚本可以快速走通正常路径。组合发布时，一次错版就可能让流量跑在未经评测的制品上。这里复用现有实现，专门核对跨组件交接。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `TRAIN-DATA` / `TRAIN-CHECKPOINT` | Ch27、35 | Data→artifact lineage |
| `INFER-REQUEST-LIFECYCLE` / `INFER-SCHEDULING` | Ch42、56 | Serving execution/SLO |
| `PLATFORM-MODEL-REGISTRY` / `PLATFORM-KSERVE` | Ch59、61 | Artifact/service desired state |
| `PLATFORM-EVALUATION-SYSTEM` / `PLATFORM-PRODUCTION` | Ch66、73 | Evidence/release/rollback |
| `AGENT-WORKFLOW` / `AGENT-PLATFORM` | Ch81、84 | Governed action and lifecycle coordination |

## Prerequisites

按[实验索引](../README.md#lab-索引)逐项核对 00–15 的验收记录。基础、专题需要 A，核心需要 A 和 B。缺项可演练子链，记录阻塞点，完整验收待补。选做分支不作前置。

## 集成复验

1. 从已通过的版本清单选一条链。在干净环境按原命令加载数据、运行训练、保存检查点并登记制品。记录数据、训练运行、检查点和制品 ID，沿用 Lab 07、09 的状态清单。
2. 用 Lab 12 声明测试服务，按 Lab 10、11 绑定模型、词表、运行时和请求轨迹。沿 Lab 13 的评测规则做离线检查、灰度和放行判断。保存服务、评测、路由、策略版本及客户端实际响应。
3. 在 Lab 14、15 的授权范围内发起一次可逆测试操作。从 Agent 运行 ID 追溯上下文来源、授权、工具回执和工作流提交。**反馈只作为候选证据**，需重新评测和审批，不得直接覆盖模型、提示或记忆。
4. 首轮完成下表故障演练后，由未参与者按版本清单、输入和命令在干净环境独立重放，核对请求的实际效果、反馈去向与回退结果。缺证时记录首个断点。

## Failure Injection

在隔离环境逐项注入，恢复基线后再测下一类。每次保留触发点、预期、实际处置、影响请求和恢复时间。

| 类别 | 注入点 | 恢复与复验 |
| --- | --- | --- |
| 计算 | 候选计算超时，关键分组未达标 | 停止灰度，回退后重放失败组 |
| 进程 | worker 在请求执行中退出 | 恢复进程，核对在途请求、重试成本和唯一交付 |
| 状态 | 制品校验失败 | 拒绝加载，恢复已验证制品并核对响应版本 |
| 控制 | 路由指向过期版本 | 隔离错版，恢复完整组合，核对实际流量与决策记录 |
| 权限 | 来源撤权后仍命中派生记忆 | 阻止引用与执行，清除失效内容后重放授权查询 |

**选做**　单独断开关键遥测或丢弃工具回执，验证缺证暂停与查证恢复。联合故障要另存首个因果断点。

## Acceptance Criteria

- [ ] 00–15 的必做阶段全部通过。未参与者能独立复现从数据到受治理行动的链路，核对反馈只进入候选流程。
- [ ] 从一条请求追到训练制品、服务、评测、策略和实际效果。五类故障均有恢复证据，回退恢复已验证的完整组合。
- [ ] 区分本地、目标设备与模拟结果，保留合格交付率和单位成本的原始分母、限制及未验证项。

## Next Lab Handoff

交付版本与证据清单、发布及暂停、回滚、恢复、删除和人工审批步骤。沿计算、内存、通信、调度、状态五条轴复盘，未决问题按 [Stable Node](../../ROADMAP.md) 回到对应 Lab 验证。
