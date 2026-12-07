# Ch65 第二轮独立实质语义复核

- 唯一 owner：`PLATFORM-KAI-SCHEDULER` / `books/part-06-ai-infrastructure/65-kai-scheduler.md`，仅写本章和本收据；不写共享 State/todo/其他章，不恢复 Research、不子委派、不 stage/commit/push。
- 本章 fresh 完整重读 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`；State 只读顶部 Books 授权，不继承前章或旧收据结论。按 documentation-and-adrs 的 why/约束/责任边界方法，不新建 ADR。
- 私有全文快照先于正文读取创建并与工作文件 SHA 核同：`/private/tmp/sem-ch65-20261117-7wjMqW/ch65-baseline.md`。
- Baseline SHA256：`e069c5ba22c4b7bd67c1a0ca46641fc07e3400d9cee519eb79946da32a07885b`。
- Final SHA256：`4483aee73ed3fc1891cde680fa4d5f22973fe1b7ae51902b142877a94bb8b6f8`。

## 实际读界与独立判断

全章136行在一次无截断输出中实际读取；正文 L1–127，真正 `## Review notes` 在 L128，证据尾只用于保全。相邻仅读 Ch64 小结与 Ch66 开篇 L1–45，核 queue/gang 工程映射→有效能力评价交接。

本章从组织 queue hierarchy 出发，经过 fair share、placement/consolidation、sharing、gang/signatures、DRA，最终统一比较 API/公平/隔离/拓扑/规模/运维。独立论证：8GPU父预算与两个6GPU需求的例子能推出 leaf 不能独立承诺12，归还也不跳过在途工作；两个0.5GPU/各12GiB/设备20GiB的例子正确区分逻辑fraction与物理驻留；consolidation保干扰/blast radius，workload signatures不代资源/拓扑约束，DRA不代queue/gang/failure policy。没有发现应删除有效细节或扩写全部产品特性的必要证据。

## 具体修订

唯一修改 baseline/final L48 的自然段。原文把 Fair share 定义为在时间窗口内结合 guarantee、weight、demand、borrowing，混淆两层机制：基础层每 scheduling cycle 计算当前 deserved/over-quota 份额，time-based 分支额外消费历史使用与窗口/衰减。

替换段说明：先按需求计算 deserved quota，再按 priority/over-quota weight 分余量；低于 fair share 者优先，超额借用可能被 reclaim。历史分支才使用历史账本调整余量和回收，仍不越过 deserved quota。保留原“非每时刻平均”和在线 inference 最小可用 capacity 的有效边界，补明算出额度不认证节点/gang/runtime实际可用。后续原层级算例和物理容量例子完整保留，未扩写新API或算法最优保证。

## Primary 与写后验证

- [官方 fairness 文档](https://github.com/kai-scheduler/KAI-Scheduler/blob/main/docs/fairness/README.md)：实际读每周期计算、层级deserved、剩余priority/weight、低份额优先与reclaim资格。没有采用新 opt-in in-quota reclaim 配置或将全部当前main细节回填历史版本。
- [官方 time-based fairshare 文档](https://github.com/kai-scheduler/KAI-Scheduler/tree/main/docs/time-based-fairshare)：实际读历史资源使用、时间窗口、可配置衰减及不影响in-quota分配的说明。只吸收两种机制区别，不给历史测量数据库或参数recipe作稳定API保证。
- 官方仓库 README 定点核两者分别列出，也核原 DRA/ComputeResources、signatures 与 sharing 的范围。误试 `docs/README.md` raw 路径返回404后，改沿仓库已知公平文档链接取得正文；没有把失败入口当证据。
- 完整 baseline→final diff 已实际读取；保存后完整读回 L31–80，覆盖层级图、父/叶预算、唯一改段、原算例及placement/sharing衔接。没有用标题扫描或格式检查代替这次机制审读。
- 仅1行自然段替换，其余135原行保持。Review notes后448 bytes逐字不变；本章无HTML marker，1个完整代码围栏块逐字不变，3个旧URL均保留；新增2个official机制链接。本地Markdown目标无缺失，围栏配对不变；限定本章 `git diff --check` 通过，本收据另做no-index空白检查。

结论仅限本章全文语义复核及一处机制定义修正，不声称真实集群实现/性能验收或全部当前功能重审。Ch65 ownership已释放，等待root分配。
