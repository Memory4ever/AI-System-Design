# Ch53 第二轮独立语义复核

## Ownership 与实际读界

本次仅负责 `books/part-05-inference-system/53-kserve-llm.md`（`INFER-KSERVE-TOPOLOGY`）及本收据；不写共享 State/todo/plan，不恢复 Research，不 stage/commit/push，不再派 agent。重新完整实读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅读 1–9 行的 Books 授权与路由，没有继承其他章节或旧审读结论。一次合并上下文输出被截断后重新分批读取，未用截断输出充当已读证据。

正文按 1–97、98–173、174–228 连续完整实读，没有正文跳段。全文共 261 行，真正 `Review notes` 从 229 行开始；229–261 的证据尾不作语义审读，不读取旧作者/审读结论。本章所有机制正文已读完，未把检查脚本或标题扫描当作语义验收。相邻仅实际读取 Ch52 的 465–483（自检与小结交接），Ch54 的 1–32（开篇显存约束与 hierarchy）。

## 独立判断：保持正文原样

未发现需要最小修补的具体前置、推导或机制衔接缺口，不为制造差额而改写。

- 18–51 先保留 Deployment/Service 对单 Pod、均质副本的合理性，再从多 Pod replica、PD pools 与生命周期的关联资源压力引出 reconciliation。第二组 worker 未加载完的例子把“已创建”和“可接流量”分开，不把命令发出当作 ready 事实。
- 53–115 将 CRD/controller、request-time EPP 与 engine token scheduler 按对象和时间尺度拆开；请求图后文说明 EPP 返回 endpoint decision，不把 CRD 当逐 token 执行器。KV event 建索引与 KV bytes 真正可用分别解释，未由 locality hint 推出可立即 Decode。
- 117–155 先比较单节点、多节点逻辑 replica 与 PD，再用固定 4 GPU 预算区别独立副本数和内部 rank 数；容量不可行、缺 rank 导致 collective 不可执行、拓扑候选不等于安全在线迁移都有就地边界。输入闭包制包与 worker endpoint 不是一个单位，单位阈值也不冒充请求 deadline。
- 156–172 的共享主干和复合图先指出独立部署/固定 DAG 的适用性，再分别解释任务身份、兼容 batch、named Walk、streaming edge 与 placement；研究抽象没有倒写成当前 KServe CRD 功能，循环状态、兼容性与恢复不足时保留静态/独立部署。
- 174–228 将 readiness、drain、租户隔离放回前述生命周期，明确与 Ch61 平台控制面的 owner 边界；从可声明拓扑收束到 Ch54 的物理 HBM budget，与两侧实际开尾衔接一致。

本次没有变化的技术断言，不新增近期事实，也没有扩大为全部旧论文或产品版本的重新审计；未执行运行时或 benchmark 验证。

## 快照、实际差额与保全

写收据前已完整私有快照：`/private/tmp/ch53-review-8OcJrA/53-before.md`。修改前后正文 SHA-256 均为：

`3d94af0ca3ee9476e453f6e48661c5fcdcdda5182a849ec52a8b2b70f030c139`

实际执行并检查完整 `diff -u` 与本章 working-tree `git diff`，两者均为空；没有正文编辑，因此不存在改段。仍实际双侧读回快照/当前 133–155 的控制面例子与切换边界，以及 199–228 的知识树/自检/小结，不用空差额替代交接语义复看。

只读验证结果：整章字节相同，Review notes 后缀字节相同，所有范围外字节自然保全；HTML markers 6、source-family markers 2、URL 序列 9、代码围栏 10 均原样保留，围栏成对。本章没有相对 Markdown 文件链接（0 个），没有本地链接失效项。当前 Git index 内容与快照逐字节相同，运行前本章已有 staged `M ` 被完整保留。

本章 scoped working-tree/cached `git diff --check` 均无输出；本次唯一新增文件为本收据。未写共享文件或其他章节。完成本章后释放 ownership，等 root 分配。
