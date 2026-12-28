# Lab 00 — Experiment Contract

**同一批请求，正确响应的平均耗时下降了，服务真的变好了吗？** 单次均值便于调试。一旦慢请求超时，参与平均的样本也会改变。先核对分母，再解释性能。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `WORLDVIEW-KNOWLEDGE-TREE` | Ch3 | 定义证据在知识树中的位置 |
| `PLATFORM-EVALUATION-SYSTEM` | Ch66 | Claim、EvalSpec 与 decision owner |
| `PLATFORM-MONITORING` / `PLATFORM-LOGGING` / `PLATFORM-TRACE` | Ch67～69 | 三类观测证据的边界 |

## Prerequisites

读[实验合同](../LAB_CONTRACT.md)。本轮直接复用 [2026-12-16 验收回执](cpu-baseline/ACCEPTANCE-2026-12-16.md)，同机干净环境已通过 E2，无需重写 runner。

## A 机制验证

1. 对照[四条固定输入](cpu-baseline/fixture.json)和[逐条结果](cpu-baseline/process-fault/results.json)，只改变 r4 的返回行为。按请求 ID 核对发起数、正确数和 250 ms 内正确数。
2. 只对返回正确答案的请求取均值，再用全部发起请求算按时正确率。对照[故障报告](cpu-baseline/process-fault/REPORT.md)复核迟到与超时两组。漏一条记录应触发完整性检查，超时等待不能计为成功响应耗时。

## Acceptance Criteria

- 能从原始数据重算两组分母。历史记录中，迟到改成超时后正确响应均值从 147.62 降至 42.01 ms，正确数从 4/4 降至 3/4，按时正确数均为 3/4。
- [同机复跑](cpu-baseline/clean-reproduction-2026-12-09/REPORT.md)核对输入和结果，[故障回放](cpu-baseline/fault-replay/REPORT.md)可识别缺失样本。毫秒值只描述当次运行。

**选做**　跨机器复现时另记环境和计时差异。现有回执只覆盖同机 CPU。

## Next Lab Handoff

[Lab 01](../01-learning-from-data/README.md) 沿用运行身份、seed、参考值与原始记录格式，另取训练数据。Lab 10 和 13 复用全量请求分母。
