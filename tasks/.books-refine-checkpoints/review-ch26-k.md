# Ch26 第二轮独立语义复核 K：剩余正文完成

## 实际范围

连续实际读完当前3429–3845：完整协同控制、典型failure modes、Edge/云、工程实践与runtime assurance、接触passivity、状态提交、latent action/适配、关系表示、动作敏感压缩、cache/gate/early-exit、grounded language/快慢感知，以及系统收束、自检、Outlook、Reflection与知识树/Ch27交接。3846是本章真正的`Review notes`，其后来源/追踪没有作为机制正文验收或改写。

本次续跑从F批的1527起，已无间断覆盖至正文末尾3845；不是抽标题或只看格式。结合本人此前E批，独立连续覆盖1370–3845。**这不授本章1–1369的独立通过，更不授全章或全书通过**；parent另行汇总前段真实证据。不读取其他review/author/todo/plan，不启动Research或子agent。

## 三处具体修补

1. 章末安全层综述把demonstration/经验safe set直接用于control invariance，再将保证说成best-known task success。改明动作准入须绑定声明集合、动力学与误差界，经验集合本身不带不变性证书；即使条件化不变性成立，也不等任务成功。保留actor—monitor—controller分工及有权限的投影/recovery。
2. Test-time适配失效后原文无条件要求执行冻结policy；但当前观察污染或OOD同样可能使旧policy不适用。改为撤销未获准适配状态，仅在当前状态仍处已验范围内回冻结policy，否则停机/降级/人工接管，不以旧权重取得自动动作权限。
3. 收束把proposal→表示→chunk→controller→环境→反馈写作「演进路径」，混淆分层/依赖与技术替代。保留完整链，明确为数据与控制流，不是后一技术替代前一技术的历史谱系。

其他正文原样。没有改变论文数学、版本、实验数值或结论，没有把工程fallback、source限定证书或部署建议冒称已实现。跨模态owner、world prediction与物理action、训练/运行态、真实outcome与commit的正文交接保持一致。

## 保存、实际读回与保全

- 写前全章快照：`/private/tmp/ch26-k-review-WQqnnY/26-before.md`；SHA `4d72505834b97e606e6397be4b956f43148400419c29ea7ddd270887ff2657ab`。
- 最终写后SHA：`52b797e03478f838680a770f664f23360ca2288b56d6719e008c1d7f9f40fabe`；5769行，正文终点3845、Review notes起点3846。
- 实际读完整K三处diff，再读3614–3628、3669–3689、3809–3822双侧；安全综述最后定词为「动作准入」后再次实际读3614–3622，避免把所有monitor一律描述为恢复分析器。
- 3429协同控制前与3846 Review notes后逐字节一致，完整K只三行替换；原章节与notes未删内容。
- 又完整读F–K累计差额：仅13个预期旧非空行被14个新非空行替代（包含共存图两箭头转并列及新增一段解释），其余原非空行全部保留。F前的BC标题前、以及整个Review notes之后，逐字节无改动。
- 累计source-family/semantic-body-binding marker multiset 972→972，URL multiset1216→1216完全相同；32个fence数量不变。无新增正文链接/路径，所有原链接保留。格式检查不替代上述实际语义顺读。
- 目标章working/cached diffcheck通过；所有本轮receipt另核空白/结束换行。只写本章和E–K本人分段收据，未stage/commit/push，未写共享State/todo/plan。

分段路由：F1527–2030、G2031–2281、H2282–2663、I2664–3004、J3005–3428、K3429–3845。无剩余本次授权正文停点；Review notes不在本次正文语义复核范围。写位交回parent。
