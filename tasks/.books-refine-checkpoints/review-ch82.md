# Ch82 Multi-Agent：第二轮独立实质语义复核

## Fresh 入口与 ownership

仅负责 `books/part-07-agent/82-multi-agent.md` 和本收据；ROADMAP 核定 owner 为 `AGENT-MULTI-AGENT`。重新完整读取实际 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；State 仅顶部 L1–8 的 Books 路由与 Research 暂停状态。没有继承前章、旧作者或旧审核通过结论。

实际读正文前私有完整快照：`/private/tmp/sem-ch82-20261117-YrM208/ch82-baseline.md`。Baseline 2357 行、504495 bytes，SHA-256 `f5e8dc5b032fdab39ef3b9eb55c1532e65bf3db10a8b77bf99c906cc17a49770`。起始章路径已有 staged `M `，index blob `3cade28035cea218f550798ab4019006a3f0fe3a`；保留原 index。

## 连续实际读界

按 baseline 连续实读 L1–130、131–250、251–340、341–430、431–520、521–610、611–700、701–790、791–880、881–970、971–1060、1061–1150、1151–1240、1241–1330、1331–1420、1421–1510、1511–1600、1601–1690、1691–1730，所有工具返回均未截断。真正 `## Review notes` 为 baseline L1730，只读到该标题；全部机制正文 L1–1729 实际覆盖。后尾仅字节保全，不读取其旧审阅结论作依据。

相邻仅核 Ch81 L1535–1570 closing、Ch83 L1–42 opening：可恢复单 Agent Workflow 是基线，多 Agent 接手责任分工；MCP/A2A 后章接手连接/远端任务协议，不接管本章的协作与委派策略。

## 实质判断与必要最小差额

全章从单 Agent baseline 与信息上界，推进角色/实例/参数拓扑、coordination tax、成员和视图、资源与运行期修图、通信载荷/latent、authoritative state、逐跳身份/权限、伙伴行为及协作学习，再回完整任务评估。不是论文标题扫描：

1. 角色提示与真实独立信息已分开；centralized Bayes 上界不被当固定预算单体可模拟任意 DAG 的证明。各研究的同预算、额外信息与更强模型边界保留。
2. 拓扑不只画边：成员生命周期、round/outbox 可见性、Fork/Join、等待/取消与共享工具均有消费接口；通信图、依赖图和参数共享图不是同一图。下述资源前提缺口需要补清。
3. 通信先定义接收任务再压缩。短二元消息的共享先验和本地重建费、提前打断的后续对话代价、连续状态的坐标/位置/模型身份均有具体解释。对齐、重建、消费者适配与“该样例确实传来信息”的干预分开，不用少文本等同少计算或安全。
4. 配置发布贯穿消息与状态：旧 revision 的 worker 通过不能提交新版 Checked。Observed read-set、可逆写入前提、唯一 arbiter、时钟/receipt 和共享仓提交都保留；签名、锁和 ledger 不被当内容真值。
5. Delegation 分开能力产物、runtime principal、task scope、参与权与工具权。来源字段和 provider role 不互签授权，root goal 连续不等 effect scope 连续，关停权仍属于外部控制面。
6. 伙伴 belief、群体行为、共享参数和训练时钟有不同消费者。局部 reward、低 KL、共同回报或平均能力提升不自动获得个体迁移/均衡或生产保证。原有效例子、公式与反侧保留。
7. 聚合末尾的同根 Gaussian 模型说明提取噪声可减少但原来源误差留下上限，契合前文“讨论不造新证据”；却也说明不能把有相关性简单写成聚合无效。因此补清下述聚合条件，使前后推理一致。

### 差额一：资源随机性与预算资格

Baseline L443–444 → final L443–445。旧句把工具/采样成本随机直接写成“证书只能给出期望或高概率界”，漏掉两项前提：期望预算不自动是逐 run 硬界，高概率界需要另外统计条件；随机量也可能有可信逐次上界和有限总次数。

定点核 [arXiv:2605.05657v1](https://arxiv.org/html/2605.05657v1) §4 A1–A3 与 Appendix H.3：主要守恒声明采用 deterministic cost；期望成本分支与 bounded per-call cap 的尾界另述。修改保留作者的受限静态结论，并说明硬上限路线可保守准入。这里的最坏情况结论是基本上界推导：若最多 n 次、每次真实成本不超过 M_i，则任何一次实现的总费不超过 ΣM_i，不声称论文已部署该新路线或其全部尾界证明已重新验收。原 runtime accounting、限额、中止、单体 fallback 和非生产最优限制原样保留。

### 差额二：聚合不由独立性单独决定

Baseline L1398 → final L1399。旧句“只在错误具有一定独立性时有效”将聚合收益压到单一条件；改为由单体质量、共同偏差、错误相关性与规则共同决定，独立性不是一切获益的必要条件，也不单独保证正确。后面的 rubric/test、候选与评估隔离、异源证据、分歧记录和 best-single 对照全部保留。

定点核 [arXiv:2609.31563v1](https://arxiv.org/html/2609.31563v1) Appendix B.2.1–B.2.2 与 B.3：多数/众数选择取决于正确项与错误 mode 的关系；等相关均值方差为 σ²/N+(N−1)ρσ²/N，ρ<1 时仍可降低部分噪声，而共同 bias 不随人数消失。这支持修正必要条件而非宣布相关聚合普遍可靠。未扩大为全章旧论文或所有 benchmark 核查。

## 保存后实际读回与保全

- 完整私有 baseline→final `diff -u` 实际读回，仅上述两处，净增 1 行。保存后两侧上下文均实际读回：baseline L435–457 / final L435–458；baseline L1390–1422 / final L1391–1423。前后任务压力、机制、有效限制和研究尾完整。
- 程序逐字核对两改区外全部正文与后尾：baseline L1–442、445–1397、1399–EOF 分别等于 final L1–442、446–1398、1400–EOF。Notes 全尾、所有 HTML markers、全部 fenced code blocks 和 URL 序列严格相同；没有删改有效代码、公式、研究证据或新增主张来源尾。
- 围栏 40 个边界配对，7 个本地 Markdown 目标存在，`git diff --check -- books/part-07-agent/82-multi-agent.md` 通过。Index blob 仍 `3cade28035cea218f550798ab4019006a3f0fe3a`；章路径为已有 staged 加本轮 unstaged 的 `MM`，未 stage/commit/push。
- Final 2358 行、504853 bytes，SHA-256 `0e52ee969093c8363ccad8ba0ee46d95a44b154ab11e9747f2cbe1d081659621`。真正 Review notes 移到 L1731，正文末为 final L1730；没有未读机制正文。

仅写本章和本收据，不写共享 State/todo/index/其他章，不派子 Agent、不恢复 Research。没有运行真实攻防、训练或性能实验，也不声称已复核全部旧事实。Ch82 全章实质审读闭环完成，释放 ownership，等 root 验收分配。
