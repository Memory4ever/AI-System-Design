# Lab 00 · 整轮中断与独立重跑（2026-12-09）

使用 [相同的固定输入与手算参考值](../fixture.json)。预先规定：测试协调进程只向自己启动的实验 runner 发 SIGTERM，并在 runner 确认前两条 JSONL 记录已经 flush、fsync 后才终止。runner 在该点暂停，尚未执行 r3、r4。不是随机时刻中断，也不影响其他应用。

| 尝试 | 正确 / 预登记 | 无结果 | 状态 |
| --- | ---: | --- | --- |
| 首轮 | 2/4 | r3、r4（在这个受控实验中尚未执行） | SIGTERM，中断 |
| 新 run ID，完整重跑 | 4/4 | 无 | 完成 |

原始文件分开保留：[中断记录](evidence-2026-12-09/interrupted.jsonl)、[重跑记录](evidence-2026-12-09/rerun.jsonl)、[校验摘要](evidence-2026-12-09/summary.json)。已按请求 ID 对照独立参考值，确认重跑没有改动首轮字节。不把两次结果合到一起冒充首轮 4/4，也不把未开始的请求叫作超时。此处 4 是预登记的计划数，不是已发给下游的请求数；若两者都用于真实压测，应分开记录。

复跑（本目录）：`python3 -I verify_interruption.py <新的空输出目录名>`。本次证明在指定落盘点终止可以读回部分结果、识别未完成、用独立 run ID 重跑。未验证写到半行、操作系统崩溃、断电、故障后自动续跑或有副作用请求的安全重试。此前已验证 [多 seed / 干净 Python 环境](../clean-reproduction-2026-12-09/REPORT.md)、[真实子进程故障](../process-fault/REPORT.md) 和 [统计反例](../fault-replay/REPORT.md)。
