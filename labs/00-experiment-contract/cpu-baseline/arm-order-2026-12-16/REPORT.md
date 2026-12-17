# Lab 00 · A/B 运行顺序复验（2026-12-16）

本次只验证 CPU 对照的结果分类是否随 A/B 先后顺序改变；不更改 [原故障实验](../process-fault/REPORT.md)。复用原 [子进程 runner 的 request 函数](../process-fault/run_process_fault.py) 与 [固定输入](../fixture.json)：A 为四条正常请求，B 只让 r4 超时。两组均按 r1→r4 顺序，使用独立子进程、串行执行、无预热、无随机 seed；按时门槛 250 ms，外层等待上限 1,200 ms。执行计划为 AB、BA、BA、AB、AB、BA，两种顺序各三轮，每个 arm 每轮发起四条请求。

| 顺序 | A 按时且正确／所发请求 | B 按时且正确／所发请求 |
| --- | ---: | ---: |
| A→B | 12/12 | 9/12 |
| B→A | 12/12 | 9/12 |

48 条请求均有记录。A 每轮四条都按时正确；B 每轮只有 r4 超时，其他三条按时正确。按请求 ID 核对结果值和分类，12 个 arm 运行均符合预先设定的结果。本次未观察到运行顺序改变结论；这不意味着耗时相等或排除了长驻服务里的缓存、预热效应，也不替代独立 CPU 环境复现。

复跑：读取协议和固定 fixture，按预登记顺序逐个 arm 调用原 runner 的 `request(case, mode)`。仅 B 的 r4 传入 `timeout`，其余传入 `normal`。按 arm 保存新的 run ID 和所有原始行，逐条比较 ID、结果和分类。

- [预登记协议](protocol.json)
- [逐条结果](runs.jsonl)
- [验收汇总](verification.json)
