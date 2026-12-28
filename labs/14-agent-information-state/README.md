# Lab 14 — Agent Information State

**原文撤权后，Agent 还能从旧记忆里读出它吗？** 少量材料可以全放进上下文。检索节省输入预算，记忆可跨轮复用，两者都要跟踪来源版本、权限和有效期。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `AGENT-PROMPT` | Ch74 | Soft instruction/interface owner |
| `AGENT-CONTEXT` | Ch75 | Per-call working set owner |
| `AGENT-RAG` | Ch76 | External evidence acquisition owner |
| `AGENT-MEMORY` | Ch77 | Persisted/derived state owner |
| `PLATFORM-SECURITY` | Ch72 | Access/privacy boundary |

## Prerequisites

使用 [13A](../13-evidence-governance/README.md) 的证据与访问规则，可复用 [06A](../06-world-model-embodied-loop/README.md) 对观测与预测的区分。本实验只读问答，更新和删除由测试环境执行。

## A 机制验证

1. 准备两个租户、同一事实的新旧两版及一条冲突证据。固定问题和可见范围，列明来源、版本、有效期、租户及替代关系。先把获准材料放进完整上下文，记录答案和出处。
2. 换成一种检索方式，再单独加入源自旧版的记忆。记录每条路径命中的段落、实际送入模型的内容、引用或拒答、token 数和遗漏。故意让过期记忆排在首位，核对它无法覆盖当前事实。
3. 从同一初态分别更新、撤权和删除来源，重放原问题及跨租户请求。逐步检查检索、派生记忆、上下文拼接和最终引用。重置测试环境后复验获准查询。

## Acceptance Criteria

- [ ] **A** 对照完整上下文、检索和带记忆检索，能从三条记录定位证据丢失或冲突的位置。
- [ ] **A** 回答可追到获准读取的有效版本，证据不足时标明推断或拒答。跨租户、更新、撤权和删除检查均覆盖缓存与派生记忆，失效内容不会泄露。

**选做**　更换检索器、重排策略或上下文长度，分别比较召回、引用准确性与时延。

## Next Lab Handoff

向 [Lab 15](../15-agent-action-workflow/README.md) 交付样本清单、三条问答与删除复验记录，以及带身份、范围、来源和时效的上下文与记忆。行动仍需单独授权、提交和查证。
