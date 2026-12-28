# Lab 13 — Evidence & Governance

**总体达标时，什么证据仍应阻止发布？** 均值适合快速排查，却可能掩盖少数请求持续失败。评测器解释证据，发布控制器依据事先冻结的规则决定放行、拒绝或暂停。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `PLATFORM-EVALUATION-SYSTEM` | Ch66 | Claim/EvalSpec/decision owner |
| `PLATFORM-MONITORING` / `PLATFORM-LOGGING` / `PLATFORM-TRACE` | Ch67～69 | Evidence planes |
| `PLATFORM-COST` / `PLATFORM-MULTI-TENANT` / `PLATFORM-SECURITY` | Ch70～72 | Governance constraints |
| `PLATFORM-PRODUCTION` | Ch73 | Release/recovery feedback loop |

## Prerequisites

A 复用 [00A](../00-experiment-contract/README.md) 的请求分母和故障样例，读取 [12A](../12-ai-platform-control-plane/README.md) 的版本与发布事件。B 使用 12B 的实际测试路由与可回退版本。

## A 机制验证

1. 固定输入清单、评测器版本、关键分组、时限与拒绝规则。列明租户、访问范围、预算和审计字段。对同一批逐请求记录分别按总体和分组判定，先重放全通过样例。
2. 只让关键组超时。可用 20 条合成请求，其中 1 条属关键组，总体和关键组都要求按时正确率至少 95%。手算两种决策，核对发布控制器拒绝放量。该样例只验证规则。
3. 恢复原样本，再分别移除关键记录、替换评测器版本。证据缺失或身份不符均应暂停，恢复后复验。

## B 工程验证

1. 在 12B 隔离服务上正常灰度。沿同一请求 ID 核对网关与执行端日志、trace 和实际响应版本，定位发布控制器的判定入口。用同窗指标复算合格交付率及单位合格交付成本，计入失败与重试开销。
2. 固定输入，仅向候选注入关键组超时。跟踪控制器暂停、停流与回退，记录检测、停流、恢复时点及影响请求数。重放失败组，核对服务、权重、策略和路由恢复到已验证的组合。
3. 用无权限测试身份请求审计记录，确认拒绝访问。再以获准身份核验脱敏。缺证或安全失败均不得自动放行。

## Acceptance Criteria

- [ ] **A** 能从同一输入复算通过、拒绝、暂停三种判定，指出总体指标隐藏的失败。
- [ ] **B** 两次灰度可追溯到原始请求、评测器和组合版本，回退后原失败组复验通过。交付成本与恢复时间可复算，审计可定位且权限检查通过。

**选做**　对照影子流量、不同采样率或多租户争用，分别测量采集成本与遗漏。

## Next Lab Handoff

向 [Lab 14](../14-agent-information-state/README.md) 和 [Lab 15](../15-agent-action-workflow/README.md) 交付 13A 的租户身份、证据来源、预算、授权与审计规则。13B 的发布和回滚记录供 Lab 16 复验。
