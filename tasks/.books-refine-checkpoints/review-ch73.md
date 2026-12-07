# Ch73 第二轮独立语义复核

## Ownership、独立上下文与完整读界

ROADMAP 确认唯一目标 `books/part-06-ai-infrastructure/73-production-best-practice.md`（`PLATFORM-PRODUCTION`）。本次只写该章及本收据，不写共享 State/todo/plan，不写 index，不恢复 Research，不再派 agent，不 stage/commit/push。完整重新实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅实际读顶部 1–9 行 Books 授权/路由，不继承 Ch71、旧作者或旧收据判断。

本章原全文 342 行，机制正文并未超过 1000 行，故完成整章而非分段授全章通过。修改前连续实读 1–85、86–169、170–247、248–300，无跳段或输出截断。真正 `Review notes` 从 301 行开始，303 的同名三级标题属于证据尾而非新机制；301–342 只机械保全，不读旧审读结论。修改后全文 344 行，机制正文到 302，Notes 起点 303。必要邻接实际读 Ch72 的 4972–4975 小结和 Ch74 的 1–31 开篇，核安全信任转换→生产资格→Prompt 外部执行边界的交接。

## 一个发布边界问题及关联最小修补

原 90 行把 shadow 概括为不影响用户结果，原 282/284 又在资格不明、blast radius 不可控或 rollback 未演练时建议停在 `shadow/canary`。但 canary 已将候选暴露给真实用户；shadow 只不返回新响应，镜像请求仍会执行、占资源，写入/外送与共享依赖不因丢弃响应自动隔离。原 fallback 因而可能在缺乏最低发布资格时反而批准生产试验，与本章先 gate、后放量的主线相冲突。

仅作四处关联小差额：

- 90 行将 shadow 的不返回响应与没有副作用分开，不删行为比较及额外费用。
- 新 94–95 行加入副作用/共享依赖隔离和额外负载限额，并说明 canary 需最低预发布资格、影响面、停止阈值及已验证恢复路径。
- 原 282→现 284 只改末句，资格不明时按前述准入边界补证/交人工，不自动进入 canary；受限自改实验的全部原机制、版本、成本和不可逆 effect 限制保留。
- 原 284→现 286 收紧回退：停止生产放量，转已隔离副作用的 shadow/离线验证或人工升级，不把少量真实流量当无风险补证。

技术变化仅定点核 primary：

- [Istio Mirroring](https://istio.io/latest/docs/tasks/traffic-management/mirroring/) 实际读取镜像到目标服务、响应丢弃以及两侧 access logs 的语义。这里据请求确实到达目标这一机制说明，响应丢弃不构成写入/外送隔离证明；未引入具体版本 YAML 或测试结论。
- [Google SRE Workbook — Canarying Releases](https://sre.google/workbook/canarying-releases/) 实际读取真实生产子人口、监测/停止回退、Dependencies and Isolation 及 Traffic Teeing；其共享故障域、状态相互影响与真实流量风险支持此准入边界。没有声称 canary 能消除所有风险，也不将人工审批当技术证据替代物。

未扩为所有旧论文/产品版本审计，没有新 benchmark 或部署验证。

## 全机制正文独立判断

18–83 从 PoC 假设和 proof obligations 推到组合发布身份与分阶段 gates，明确 digest、冷启动、ready 和质量不是一个事实。86–116 的迁移分支保留特征 fading 版本、可逆边界与 base/adapter 兼容恢复，不拿新方案静默替代整模型重训/蓝绿。

117–195 将在线与离线恢复、durable frontier、原子产物、负载搜索、软件回归与硬件 silent corruption 分开；reference、注入故障与测量人口限制就地解释。器件 variation 分支是特定模拟/混合信号路径的跨层合同，不外推所有 GPU，原静态校准和数字 fallback 保留。

197–247 由 error budget、runbook 演练回到线上反馈的 consent/quality/privacy/version；HPC 执行域共存不由统一 UI 推生产 HA，组合 proof 也不冒充实现、canary 或运行时 invariant。248–300 用可追踪、可恢复的责任链而非工具数量衡量成熟度，最后把受治理 capability substrate 交给 Agent/Prompt，邻接开尾自然一致。上述只验收完整正文的推理，不代表已重跑各研究或完成生产认证。

## 快照、完整 diff 与保存后双侧实读

实质修改前完整私有快照：`/private/tmp/ch73-review-bJzfJN/73-before.md`。

- 修改前 SHA-256：`02463a47c6615d5deb244642a9fb6eb7fe9d46bc7f0d8bd1a4d2d4b569c405fa`
- 修改后 SHA-256：`7a3fe52226d1280b7796eb50845ee52f43c84d352926e2654f21f946a8854266`

完整实际查看私有快照 `diff -u` 和本章 working-tree `git diff`，只有上述三次句子替换和一次段落插入。保存后实际双侧读回快照 86–116 / 当前 86–118，以及快照 278–285 / 当前 280–287，覆盖所有改动、迁移承接与章末 gate 结论，不只阅读补丁。

只读字节验证当前全文恰等于三次精确替换加一段插入；范围外字节全部保全。一项初始中段比较用错了插入后的行切片，随后按实际 offset 重核原 91–93、94–281、283 以及完整精确变换，均一致，未据错误切片宣称内容变动。Notes 后缀逐字节相同，HTML markers 18、source-family markers 12 原序相同，围栏 14 成对且全部 fenced code 字节相同。原 URL 序列 15 个全部原序保留，新增两项 primary 后共 17 个；本章无本地 Markdown 文件链接（0 个）。

Git index 仍与运行前快照逐字节一致，保护已有 staged 修改，仅新增 unstaged 本章差额与本收据。Scoped working-tree/cached `git diff --check` 均通过。未写共享文件或其他章。整章完成后释放 ownership，等待 root 分配。
