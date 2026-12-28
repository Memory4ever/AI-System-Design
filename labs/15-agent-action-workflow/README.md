# Lab 15 — Agent Action & Workflow

**工单已经写入，回包却丢了，重试会不会再写一次？** 只读单步任务可以直接调用工具。写操作必须把模型建议、授权、服务端实际效果和工作流提交分开记录，才能在中断后查证。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `AGENT-TOOL-CALLING` / `AGENT-PLANNING` / `AGENT-REFLECTION` | Ch78～80 | Proposal、plan 与 diagnosis |
| `AGENT-WORKFLOW` | Ch81 | Durable transition/commit owner |
| `AGENT-MULTI-AGENT` | Ch82 | Bounded delegation owner |
| `AGENT-MCP` | Ch83 | Connectivity contract |
| `AGENT-PLATFORM` | Ch84 | Identity/policy/resource/evidence coordination |
| `PLATFORM-SECURITY` / `PLATFORM-EVALUATION-SYSTEM` | Ch72、66 | Authorization 与 completion evidence |

## Prerequisites

使用 [13A](../13-evidence-governance/README.md) 的授权与审计规则和 [14A](../14-agent-information-state/README.md) 限定范围的证据。只在本地可复位的测试服务中执行写操作。

## A 机制验证

1. 选一项可撤销的工单操作。先直接调用，再为同一操作加入类型检查、授权、操作 ID 和持久化日志。对照服务端回执与最终状态判定完成。
2. 分别注入执行前超时和写入后丢回包。重启后按原 ID 查证、重试或补偿，比较直接重试与恢复路径的实际写入次数。重复投递回执时核对工作流只提交一次。权限过期即暂停，反思只能提出次数受限的修正。
3. 固定任务、总预算和判据，比较单 Agent 与额外委派一个只读核验者。注入矛盾建议，追踪错误是否传至执行端，记录完成率、通信量、时延与额外调用。恢复正常输入后重放。

## Acceptance Criteria

- [ ] **A** 能从建议追到授权、实际效果、回执和提交。委派与重规划不扩大权限，已提交记录不可静默改写。
- [ ] **A** 回包丢失后先查证再恢复，重复请求不重复写入，效果未确认不能报完成。
- [ ] **A** 同一预算下比较单 Agent 与委派的正确性和代价。没有净收益时也可据证据保留单 Agent。

**选做**　接入真实协议客户端或增加多层委派。模拟消息可以验证状态机，不能证明实际模型质量或协议兼容性。

## Next Lab Handoff

向 [Lab 16](../16-capstone-ai-lifecycle/README.md) 交付带版本的 Agent 定义、上下文与记忆范围、工具类型与策略、工作流日志、操作回执、完成证据和恢复步骤。
