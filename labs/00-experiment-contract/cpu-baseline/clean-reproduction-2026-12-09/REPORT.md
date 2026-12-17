# Lab 00 · 多 seed 与干净环境复跑（2026-12-09）

- 对照环境：项目目录，Python 3.15.2，隔离模式。
- 干净环境：同一台 Mac 的全新临时目录，不从项目 checkout 运行。仅复制 runner、fixture、两个故障脚本及合成回放所需的一份参考输入证据。使用 Python 3.11.18 创建不带 pip 的 venv，不共享系统或用户包；空 HOME、最小 PATH、隔离模式，不安装依赖。见 [环境记录](environment.json)。
- 用 seed 7、42、2026，在两边分别各跑两遍：共 12 次。每次固定输入 4/4、换序输入 4/4。三个 seed 产生三种不同的输入排列。同一 seed 在两边的实际输入与输出逐条相同；跨环境验证了 fixture/runner 哈希、请求 ID、独立手算答案与完整性，没有拿耗时做相等比较。
- [子进程实测](isolated-process-fault.json)在干净环境重现了正常、迟到、超时、异常退出四种归类。对应「正确数／按时且正确数」仍为 4/4、4/3、3/3、3/3，分母各为 4。各次耗时不是相等要求。
- [合成故障回放](isolated-synthetic-fault.json)与保存的回放输出逐字节相同，仍可区分超时与缺失。所有验证摘要见 [verification.txt](verification.txt)，本目录保留全部 12 次基线 JSON。

复跑要点：以未变更的脚本/fixture 为输入，从空目录用 `python3.11 -I -m venv --without-pip venv` 建立环境；按原相对结构复制文件。通过 `env -i HOME=<空目录> PATH=/usr/bin:/bin <venv/python> -I run.py --seed <7/42/2026> --revision <项目基础 Git revision>` 每个 seed 跑两遍，再以同样环境执行 `process-fault/run_process_fault.py` 与 `fault-replay/replay.py`。

证据边界：这是同机跨 Python 版本和干净依赖环境的复现，不是换机器或操作系统。故障实测控制的是子进程行为，不覆盖整个 runner 被中断后的恢复。
