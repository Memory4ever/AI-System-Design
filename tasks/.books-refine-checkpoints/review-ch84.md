# Ch84 第二轮独立实质语义复核

- Owner：`AGENT-PLATFORM`；目标 `books/part-07-agent/84-agent-platform.md` 与本私有收据。独立新章上下文，不继承Ch66或旧作者/收据的通过结论。
- 开始完整重读实际 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；State只读Books路由顶部L1–7，未修改共享状态/todo或恢复Research。
- 私有全文快照 `/private/tmp/ch84-review-wIqy6sjl/baseline.md`，1624行，SHA256 `6523e2415193c92dc467d11d72ab583bb066911c245b84f90e05b85bf4a13edf`。运行前章为已有staged修改，index为`100644 ad7e14a252db503076d3983e96fdfed786bf8764 0`；不重置、不覆盖、不stage。
- 连续实际实读机制正文L1–1343。窗口L1–155、156–275、276–395、396–515、516–635、636–755、756–875、876–995、996–1115、1116–1235、1236–1344全部完整返回，无截断/跳段。L1344仅用于确认`## Review notes`边界，其后尾部只做字节保全，不作为机制正文或实质通过证据。
- 邻章只定点实读Ch83开篇L1–30与结尾L430–456：连接协议/信任边界→完整Agent生命周期治理，与本章开篇一致。全书最后一章无下一章，正文末尾明确收束七Part与五横轴，未另造后继。

## 独立语义判断：无必要正文修改

本章中心问题与推理顺序成立：先以request与run寿命差推导Agent definition/run identity，再分开control/execution/evidence plane；接着说明状态机、intermediate artifact和观察时钟为何不能只靠transcript承载。长任务恢复从日志顺序推进到lease、外部effect对账、旧incarnation与generation资格，未把内部恢复或ID相同当exactly-once。

Scheduling先引入ready-step、等待与多个资源时间尺度，再说明动态依赖、tool/instance/cache边界和stop controller；权限段把预算/可发现性与真实授权分开，人工与UI也不拥有任务完成权。Evaluation/observability/release复用平台证据与版本合同，未另立竞争owner。

后半章沿Skill定义→provenance/admission→实际装载→competence/组合→真实边际效用→受治理compilation→fresh执行/独立acceptor自然推进。Harness、protocol与credit保留model共同演进和组合回归；feedback再接drift retirement、双时间尺度、供应链revision和旧能力保留。具体系统分支包含机制、有限证据、成本与失败回退，未把论文名代替原理，也未要求简单无副作用任务使用完整平台。

没有发现需修补的具体因果、概念前置或原理解释缺口，因此保留原文，不为制造diff扩写或重排。不新增技术事实或修改技术结论，故未额外开展旧论文/历史Report全审或Research。

## 验收

- 当前章与私有全文基线`cmp`一致；完整`diff -u`为空，无正文改区，因此无改区双侧读回漏项。全文同字节同时覆盖Notes L1344–1624、代码/fenced内容、source-family/semantic/其他markers、引用/旧URL、脚注与段外已有内容保全。
- 机制正文只有两个本地链接：`./78-tool-calling.md#retryidempotency-与-exactly-once-幻觉`、`./81-workflow.md#durable-execution-与-replay`；目标文件存在，分别核标题Ch78 L827、Ch81 L106，锚点与现有标题一致。未变动远端URL，不声称逐一刷新所有远端来源。
- scoped working/cached `git diff --check`均通过；index仍`ad7e14a252db503076d3983e96fdfed786bf8764`。未stage/commit/push，未改其他章/共享文件/Reports。
- 最终章仍1624行，SHA256 `6523e2415193c92dc467d11d72ab583bb066911c245b84f90e05b85bf4a13edf`。
- **正文复核已完成，下一正文起点无。** L1344起为受保护Notes，不自动扩读；本章闭环后释放ownership，等root验收，不自行追加任务。
