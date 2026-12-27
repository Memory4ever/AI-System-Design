# 第68章 Logging

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-LOGGING`
**Legacy Chapter:** Ch64
**Status:** 本版定稿

**Roadmap Intent:** 日志如何支持排障、审计和行为分析。

## 本章要回答的问题

Metrics 已能告警，为什么还需要 Logs？模型输入输出是否应该全部记录？Debug log、audit log 与 AI interaction record 为什么不能共用一套 retention 和访问策略？

本章的核心判断是：**Log 是带时间和上下文的离散事件证据。它能解释状态变化与决策原因，但只有结构、身份、隐私和生命周期都被设计后，才是可靠证据。**

第67章的聚合值能发现错误率升高，却通常不能恢复“哪个版本、哪个请求、哪次决策失败”。本章从一条有身份的事件开始，先决定记录和保护什么，再保证它到达应到的存储，最后讨论如何分析；下一章再把多个事件连接为因果路径。

## 文本行不是日志契约

自由文本便于临时阅读，却难以稳定查询。Structured log 至少应包含：

```text
timestamp
severity
event_name / reason_code
service and revision
tenant / principal (policy-safe form)
request_id / trace_id / span_id
model / artifact identity
operation state
duration / resource summary
error class
schema_version
```

Message 用于人类理解，字段用于机器聚合。若字段语义随代码版本漂移，dashboard 与 audit query 会静默失真，因此 schema 也需要 version。

## 三类日志不能混用

| 类型 | 目的 | 典型保留与访问 |
| --- | --- | --- |
| Operational log | 排障、容量、错误原因 | 中短期，工程团队 |
| Audit log | 谁在何时对什么执行了什么 | 防篡改、长保留、严格访问 |
| Interaction record | prompt/context/output/tool result | 高敏感，按用途最小化 |

Audit log 必须记录 denied actions 和 policy changes，不能只记录成功。Operational log 可以采样，audit log 通常不能随意采样。Interaction data 还可能受到用户同意、地域、删除和训练再利用政策约束。

## 为什么不能默认记录 Prompt 全文

Prompt、retrieved context 和 output 可能包含：

- PII、credentials 与商业秘密；
- copyrighted/proprietary data；
- system prompt 与安全策略；
- tool results 和内部 identifiers；
- 攻击 payload。

“为了调试先全量记录”会把生产 data plane 复制成更难治理的日志数据湖。更合理的层次是：

```text
default: hashes, sizes, token counts, policy outcomes
sampled debug: redacted payload under short retention
approved investigation: scoped temporary capture with audit
```

Redaction 必须发生在数据进入共享 collector/store 之前；事后 dashboard 隐藏并未消除泄露。

上面的 hashes 也不是匿名化许可。[OpenTelemetry 的敏感数据说明](https://opentelemetry.io/docs/security/handling-sensitive-data/)明确指出，小而可预测的输入空间可以被枚举后与 hash 对照；同一明文的稳定摘要还会暴露跨记录关联。无需内容关联时应直接省略，确需去重或关联时则按威胁模型选择受控指纹策略、限定租户与用途，并继续执行访问和保留限制。用于 artifact/event 完整性核对的 digest，与允许保存用户内容的隐私资格，是两份不同合同。

## Correlation 与因果边界

`request_id` 关联一次 API 交互，`trace_id` 关联分布式调用链，`run_id` 关联训练执行，`model_version` 关联行为资产。这些 ID 不可互相替代。

OpenTelemetry LogRecord 可以携带 TraceId/SpanId，使日志挂到具体 span；但时间接近不等于因果，真正 critical path 仍由 Trace 表达。

例如 controller 先记录 `desired=R2`，runtime 仍报告 `loaded=R1`，两行都叫“success”仍可能各自真实：前者只接受了期望，后者只证明旧版本仍被加载；是否仍在接请求要看入口与执行记录。当第67章发现异常，查询先按此次变更、请求 trace 和实际模型 revision 找日志，再用操作阶段分开已批准、已加载、已承接请求、已返回。

给每次尝试独立编号，由执行端在返回事件中绑定实际生效的版本与配置，入口再记录采用了哪次尝试。即使不保存提示原文，也能据此找出“分给 R2、实际由 R1 返回”的请求；只在入口超时的那一条则应记为没有确认执行版本。要进一步判断错误回答是否因为某段检索原文遗漏，版本号和内容指纹都不能还原那一段，须另有经授权保留的交互证据。即使这些事件齐全，也没说明哪个 `queue` 在等哪个依赖；把有身份的事件交给第69章，而不是把相邻日志拼成一条假因果链。

## 可靠传输与背压

日志 data path 也会失败。同步写远端存储会放大请求延迟；完全异步且无界 buffer 会耗尽内存。平台需要：

- bounded buffer 与 drop policy；
- severity/audit 优先级；
- collector retry 与 disk buffering；
- drop counters；
- clock synchronization；
- immutable audit sink；
- retention 与 deletion jobs。

当日志系统故障时，业务是否 fail-open 取决于类型：debug logs 可丢弃，关键安全 audit 可能要求阻断高风险操作。

同一次 R2 灰度会留下两个层次的日志。用户请求的排队事件可旁路采样，保留服务、阶段、耗时与请求 trace；改变流量的事件按 release/change ID 和 revision 关联，记录实际批准范围、责任人及审计收据。前一条丢了会让延迟原因待验证；后一条的持久收据只证明审计事件入库，不授予发布权，没有相应证据时也不能宣布流程已闭合。两条都不需要为了关联而复制用户 prompt。

异步 collector 返回“已接收”也不等于证据已经持久化。对会驱动 release、计费或安全追责的事件，producer 需要拿到绑定 event digest、schema、sink epoch 与 durable offset 的 acknowledgement；只有该 receipt 完成，workflow 才能把相应审计步骤视为提交。同步强一致会增加 critical-path latency，所有日志都等待它又会拖垮服务，因此 debug/metric path 仍可 best effort，只有不可替代的 audit evidence 使用 durable channel。<!-- semantic-body-binding:SF-2026-ARXIV-2608-17176 -->

耐久和去重还要分别验收：sink 已提交、ACK 却丢失时，producer 重发同一事件可能留下两份记录。[OTLP 的已知限制](https://opentelemetry.io/docs/specs/otlp/#duplicate-data)明确保留这种取舍，其逐跳 ACK 也不承诺多级 collector 的端到端落盘。关键 audit/计费事件因此需要重试间稳定的 `event_id`，sink 按它幂等接收并核对内容，不能拿包含多条事件的 `request_id` 直接去重；去重记录的保留期也须覆盖允许的重放窗口。这个 receipt 只证明日志提交，不会自动让业务动作与日志写入成为同一个原子事务。

假设工具发出一条「准备更新工单 T-42」的审计事件，随后业务写入超时。日志已落盘，工单却可能因为版本冲突根本没改。反过来，若工单系统已给出可核的提交回执，丢了调试日志也不能因此再写一次。**谁能确认，取决于要确认的是什么。** 这正是[端到端论证中关于交付确认的例子](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf#page=5)在这里的用法：逐跳重试能就近修复传输失败，日志的终点能确认事件入库，只有工单系统能确认那次业务提交。

单事件 receipt 也不能证明一段时间里没有事件。排障时可以把空查询当线索；发布或追责若要依赖它，就要先证明查询覆盖：按声明的时间、实体与 schema 核验相关批次签名、哈希链和序号连续性，并用独立保存的链头检查末尾没有被截断，再运行匹配该 schema 的精确谓词。[受限的状态差分账本](https://arxiv.org/html/2608.16178v1#S4.SS5)只证明在该观测范围内，可信采集路径已接受的记录中没有匹配；未插桩的动作、采集器未接受的事件及跨时钟边界的误差仍不能由空结果排除。签名、独立锚定、保留和范围核验都增加成本，适合关键审计而非所有调试流；范围无法核实时返回 `Unknown`，不让空值替发布或追责签字。<!-- source-family:SF-2026-ARXIV-2608-16178 -->

## 从错误字符串到决策证据

Scheduler、Gateway 和 controller 不应只打印“failed”。应记录：

```text
decision
candidate set summary
selected target
policy/rule version
reason code
rejected constraints
observed inputs and freshness
```

这使 fairness、routing 和 admission 可解释，也能与 counterfactual analysis 连接。

<!-- source-family:SF-2026-ARXIV-2605-27785 -->

Agent trace 只落成 JSON/文本对象，在单次故障排查时足够；规模扩大后，跨 run、tool、state transition 与 outcome 的问题会变成查询工作负载。此时可以把 trace schema 暴露为关系/列式 evidence plane，让普通过滤、join 与聚合保持 deterministic owner，只在需要语义归类的有界字段上调用 model operator，并保存 operator version、input set 与输出 provenance。

这种 client-native 查询层减少导出和手写分析脚本，却把模型调用成本、非确定性、隐私与 query plan 变成新的控制面。模型算子不能参与主键、权限、计数或审计不可变事实的计算；失败时必须退回纯结构化查询或明确标记 unsupported。数据量小、问题已知时，离线 notebook 仍更简单；只有 trace 规模与重复分析需求足够大时，才值得建设统一 evidence engine。

### 先保证证据链，再让模型辅助插桩和解析

有了可靠事件，仍可能缺诊断需要的字段，或积累大量旧格式文本。下面三条路径分别改善插桩位置、解析模板和异常提名；它们优化的是证据可用性，不会把“模型能解释一行日志”升级成系统根因已确认。

Schema 可查不等于日志足以诊断，像开发者原有日志也不等于更有用。一个离线插桩分支让模型只提议带插入行号的日志清单，重插原程序后先过编译，再让 critic 依据实际运行日志提出 traceability、state visibility 与 causal-linkage 的缺口，有界增删日志并重验；评价检查有源码时的定位/修复与无源码时的定位，而非只测日志文本相似度。[ReLog 的受限对照](https://arxiv.org/html/2603.29122v1)支持这个效用接口，critic 的“足够”仍非因果真值，原逻辑不被重生成也不保证插桩无副作用或时序扰动。五轮上限、复跑/编译、日志生成和诊断判分都付费；311/225个Java故障人口与语义等价判分不认证开放环境、等预算净收益或production安全。执行不可复现、代理未校准或日志暴露敏感信息时，保留原结构化日志、定点人工插桩与独立测试/排障，不由较高诊断F1批准在线自动改程序。<!-- source-family:SF-2026-ARXIV-2603-29122 -->

已有日志语句而runtime预算有限时，还可把模型分析前移到离线：从source跨函数提取候选，让LLM区分常量与变量、再验证/过滤，形成模板库；在线按regex匹配，未匹配再交统计parser。[受限source-to-template分支](https://arxiv.org/html/2512.04474v1#S3)减少常态模型调用，不证明静态枚举路径全部feasible，也不让模板成为真实失败原因或完整schema。第三方、异常内容和新版本仍会落到fallback。<!-- source-family:SF-2025-ARXIV-2512-04474 -->

Source/revision、候选路径、常变量规则、LLM/验证版本与在线匹配结果须共同保存，分别验coverage、模板正确和真正排障效用。二次LLM核验会共享错，生产相关观察不建立故障唯一因果；离线18–42分钟也须按模板复用人口摊销，所测在线并非所有parser最快。全部源码/模型分析、库维护、regex/fallback与独立新日志回归均付费。代码版本、异常或模板支持失配时，保原始受控日志、统计parser/显式schema与人工排障，不由更多模板、编译式称呼或较高F1批准路径可达、生产根因和实时SLO。

日志分析也可以把知识生产与在线推断分层，而不让每条消息都走同一检索路径：先从文档形成corpus摘要，再用带已知标签的历史样本生成解释并建立检索库；运行时先读raw分类器，只有未被高置信normal门放行的记录才进入知识增强推断。[EnrichLog的受限分支](https://arxiv.org/html/2512.11997v1#S3)因此不是无标签诊断，高置信误放行的异常也不会被后级RAG纠正。假设有 100 条真正异常，第一道门把 12 条当正常放行，后级又漏掉送来的 88 条中的 8 条。只看慢路径会报告约 91% 的召回，全链却只有 80%。哪怕把慢路径做到全对，也只能救到 88%。要判断该调早退阈值还是换检索器，就必须从已放行的记录里也抽样核实。

正常放行门、类别概率与温度的完整配方未齐时，不能把误分类样本上的true-label概率参考倒填成安全阈值；应保存每条记录实际走的分支，并分别验全人口漏报、进入slowpath的人口及净费用。只按event文字检索还会将不同SystemID下相同模板、不同severity的知识误合，解释和近邻均不是故障事实。局部测试有原分类器几乎失效、检索后反退或两阶段更慢，不能由平均F1或training-free名称取消这些条件。全部文档/带标签历史、解释与embedding/index制备、raw门、检索生成和独立漏报/新版本回归计费；schema、知识身份、阈值或净收益失配时，保原受控日志、确定规则/成熟parser和人工诊断，不由少模型调用、较高解释概率或局部标签分批准安全早退、唯一根因和实时SLO。<!-- source-family:SF-2025-ARXIV-2512-11997 -->

### Collective Timeout 需要冻结 Participant-local History

普通异步日志要求故障后仍能把事件送出；collective hang恰好可能破坏这个假设。因此下面先在各participant本地保留有界历史，再在失败通信组之外汇总，避免诊断还依赖已经卡死的同一条collective。

Watchdog timeout 能终止永久 hang，却通常只告诉我们哪个 rank 最先观察到症状；culprit 可能是更早发生的
CPU control-flow divergence、collective argument mismatch、GPU hang 或 fabric fault。大规模作业退出时再
向所有 ranks 请求同步状态，往往已经太晚。更可靠的 evidence path 是每个 participant 持续维护 bounded
ring buffer，记录 process-group identity、per-group sequence、collective type、tensor metadata、CPU call
stack 与 `missing / scheduled / started / completed` lifecycle；timeout 通过独立 side channel 触发 best-effort
local dump，作业退出后再离线按 protocol identity 对齐。

```text
watchdog detects symptom
→ freeze rank-local bounded histories
→ aggregate outside the failed process group
→ align by group / sequence / metadata
→ distinguish divergence, device and fabric hypotheses
```

这个 snapshot 机制补足 detection 到 diagnosis 的中间层，不替代 metrics、distributed trace、hardware
telemetry 或 deterministic collective tests。Ring buffer 有 overhead，timeout 时 side channel、monitor thread
或 teardown 仍可能丢数据，离线分析也增加反馈延迟。小作业或可稳定复现的错误可继续用普通日志和显式
assertion；官方 fleet 比例不能外推成任意集群的 root-cause 先验。

超时后的历史快照与运行中的健康查询回答不同问题。[NCCL 2.24.3 的 RAS](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/troubleshooting/ras.html)在通信初始化时为每个进程启动观测线程，通过 bootstrap 的带外网络交换存活信息，并在查询时汇总 communicator 状态；训练未退出时即可查看哪些进程没有响应。一次 collective 计数不一致可能只是采样时各 rank 未到同一位置；同一 communicator 的计数在多次查询间持续不前进，才是值得调查的停滞线索。该通道返回当前视图，不是各 rank 的因果历史；查询慢或缺项不证明根因或恢复成功。仍需按 group、sequence 和设备身份对齐 Flight Recorder、系统日志与网络观测，并分别验收重启及 checkpoint 恢复。

## 本章在知识树中的位置

Metrics 说明“多少、是否异常”，Logs 说明“发生了什么”。下一章 Trace 将这些局部事件组织成跨 Gateway、runtime、model 与 tool 的请求因果路径。

## 自检问题

1. Structured log 为什么需要 schema version？
2. Operational、audit 和 interaction logs 为什么不能共享同一策略？
3. 默认记录 prompt 全文有什么风险？
4. Redaction 为什么应在 collector/storage 之前？
5. 哪类日志可以采样，哪类通常不应采样？
6. 决策日志需要哪些字段才可解释？

## 小结

Logging 把系统状态转换、错误和政策决策保留下来。可靠日志不是输出更多文本，而是让事件结构、identity、隐私、传输和 retention 都可治理。下一章进入分布式因果链。

## Review notes

本章将 interaction data 视为高敏感证据而非普通 debug 文本，为第 72 章 security 与 Part VII context/tool governance 建立接口。

官方入口：

- OpenTelemetry Logs specification: https://opentelemetry.io/docs/specs/otel/logs/
- Kubernetes Auditing: https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PyTorch Flight Recorder（collective timeout 的 participant-local failure snapshot）:
  https://pytorch.org/blog/flight-recorder-debugging-tools-for-collectives/
- [2025-W02 NCCL 2.24.3 RAS](../../papers/2025/weekly/2025-W02/README.md#6-复核) — Principle of Operation、RAS Queries 和 Sample Output；采用在线聚合与 rank-local 冻结历史的分责。单次 MISMATCH 不判停滞，迟到或缺失的读数不判根因；未复现，不采用性能、安全或自动恢复主张。主执行者独立写前及写后复核通过。

- `SF-2025-ARXIV-2512-04474` — Daily2025-12-06补Dec05；R122 exact-v1§3–6/T1–6/源例标准充分层复用，2+1+2=5；仅离线source/LLM模板→在线regex/fallback gap深入。保uid固定0仍列startsWith分支非feasible证明、源码revision/第三方异常支持、Hadoop2.12s慢Drain.117/无BTE切片更好、生产相关非因果与全费；未核全prompt/production附件/代码复现，不扩AIOps应用。完整PRE/实际SAVE/selfread/solePOST以后到层。

- `SF-2026-ARXIV-2603-29122` — Daily2026-04-02补04-01；[ReLog exact-v1](https://arxiv.org/html/2603.29122v1)必要§3–5/7，2+1+2=5；developer-log gold与source-visible/indirect诊断效用分账，log-list/compiler/critic有界迭代。保311/225人口、5轮、修复equivalence判分未充分独立、删组件非等预算及全部日志/运行/判断费用，非production插桩安全或程序语义不变证明；未核代码或复现。

- `SF-2025-ARXIV-2512-11997` — Daily2025-12-17补Dec16，事前2+1+2=5；soleR115 exact-v1§3/4/5.1–5.2/T1/5.8T7–8/6标准复用，仅label-conditioned知识→rawnormalgate/slowRAG分人口gap深入。保四系统各2000测试/异常比例、1B失效/Thunderbird反退、INT4/FP16及two-stage更慢/阈值配方未齐、SystemID冲突与全部费；HW/全预算/SLO未披不补，未核代码复现，不采无标签或安全normal早退。PRE/SAVE/selfread/actualPOST依实际。

- `SF-2026-ARXIV-2608-16178` — [2026-08-19 Daily 增量](../../papers/2026/08/19/README.md)；[exact-v1](https://arxiv.org/html/2608.16178v1) §2.3–2.5、§3.1、§4.2/4.5；2+2+2=6，因单事件 ACK 与范围负证据的长期边界定点深入。采用观测合同内的空结果证明，不采用载荷/成本估算或原型性能、攻击结果；未复现实现。
