# Ch68 第二轮独立实质语义复核

- 唯一 owner：`PLATFORM-LOGGING` / `books/part-06-ai-infrastructure/68-logging.md`。只写本章和本收据，不写共享 State/index/todo/其他章，不派 agent、不恢复 Research、不 stage/commit/push。
- 本章 fresh 完整重读 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`；State 仅读顶部 Books 路由，不继承前章/旧收据通过。按 documentation-and-adrs 的 why/约束/责任分层方法，不建额外 ADR。
- 全文私有快照先于正文读取创建并与工作文件 SHA 核同：`/private/tmp/sem-ch68-20261117-u3W4fq/ch68-baseline.md`。
- Baseline SHA256：`e852d8fca31c9fbad5f795a93d2b47ab3200262c9f0c4548e9dae4b6baea19ff`（183 行）。
- Final SHA256：`240b35c7d5fba50ad239b7e347c071612f88799b6eae66482cf14005f03108cf`（187 行）。

## 实际读界与独立全文判断

全183行在一次无截断输出中实际读取；机制正文 L1–166，真正 Review notes 在 baseline L167（final L171）。证据尾只用于保全，不据旧审核过程授本轮结论。必要相邻只读 Ch67 小结与 Ch69 开篇 L1–45，核聚合告警→局部事件→跨组件因果路径交接。

原正文按事件结构/schema→operational/audit/interaction分层→最小内容与脱敏→correlation/阶段语义→传输背压/耐久→决策证据→模型辅助分析→participant-local collective历史推进。独立核的机制包括：

- 结构字段与schema版本用于可查询证据，不把自由文本相似或两条success当同一发布事实；request/trace/run/model ID各有作用域。
- Audit拒绝/政策事件与debug采样分开，interaction内容不默认全录；drop policy、磁盘buffer、retention与关键audit fail-closed有不同费用。
- deterministic查询拥有主键、权限和计数；模型算子只在有界语义字段提名，不能取代审计不可变事实。
- ReLog插桩/编译/critic不认证因果或无副作用，source-template/regex不证明静态路径可达，EnrichLog的raw normal门有不可由后级纠正的漏报人口。
- Collective timeout先冻结participant有界历史，group/sequence/metadata对齐，不让故障通信组承担自己的可靠汇总；watchdog症状不等culprit，sidechannel仍best effort。

这些有效细节全部保留；只新增两处与现有核心合同直接相关的边界，不重审全部旧paper。

## 具体两处修补

1. 原default层把hashes列为保守记录方式，却未解释hash不等匿名化。新增小输入空间可枚举比对、稳定摘要可关联的风险，说明无需关联则省略、必要指纹仍按用途/租户/访问/保留策略治理；内容隐私资格不由integrity digest代签。没有添加未验证的密码学实现或法律结论。
2. 原durable receipt只说明落盘资格，collector retry却没有去重合同。新增sink已写而ACK丢失的重复场景、OTLP逐跳而非多级端到端确认边界；关键audit/计费事件需重试间稳定event_id、幂等接收/内容核对与覆盖重放窗口的去重保留。request_id包含多事件，不能直接当event去重键；receipt也不把业务动作和日志写入变为原子事务。原耐久channel及成本说明完整保留。

## 定点 primary 与写后证据

- [OpenTelemetry Handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/)：实际读data minimization与hashing anonymization限制，特别是可预测小空间的hash可比对恢复。跨记录关联与租户/用途策略是据确定性指纹及本章隐私合同推导的工程边界。
- [OTLP specification / Duplicate Data](https://opentelemetry.io/docs/specs/otlp/#duplicate-data)：实际读逐client/server ACK、多级end-to-end保证out-of-scope，以及ACK不明重发可重复；event_id幂等/保留窗口为本章关键evidence的设计要求，不冒称OTLP已自动提供该exactly-once机制。
- 只用上述official primary，不采用检索到的第三方blog、issue或新增研究论文作本轮技术依据；未复现collector/runtime。
- 完整baseline→最终diff已实际读过；两插入区及双侧final L49–115实际读回；将重复措辞收紧为“可能”后又读L86–104及完整最终diff。脱敏→correlation、耐久→幂等/业务边界→决策证据过渡自然。
- 两个纯insert区，共新增4行（2自然段）；全部183条baseline原行按序保留。Review notes后1992 bytes、5个HTML markers、4个完整fenced blocks、8次旧URL逐字不变；原日志schema/图示/限制与证据尾无删除。
- 本地Markdown目标无缺失，围栏配对不变；限定本章 `git diff --check` 通过，本收据另做no-index空白检查。未改变其他ownership、共享文件或index。

结论仅为Ch68全文语义复核及两处隐私/投递语义补齐，不授生产可靠性、匿名化或exactly-once实现保证。Ch68 ownership已释放，等待root分配。
