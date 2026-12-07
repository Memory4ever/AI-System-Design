# Ch64 第二轮独立语义复核

## Ownership 与实际连续读界

本次仅负责 `books/part-06-ai-infrastructure/64-volcano.md`（`PLATFORM-VOLCANO`）及本收据。重新完整实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅实际读顶部 1–9 行 Books 授权/路由。不继承前章、旧作者或旧审读结论，不读旧收据，不恢复 Research，不派子 agent，不写共享 State/todo/plan，不 stage/commit/push。

修改前全文 150 行，机制正文实际按 1–83、84–140 连续完整读完，真正 `Review notes` 从 141 行开始；证据尾 141–150 不作语义审读，只机械保全。修改后全文 153 行，机制正文至 143、Notes 从 144 开始。必要邻接仅读 Ch63 的 393–396 小结及 Ch65 的 1–31 开篇，核 typed feasibility/gang/fairness → Volcano 对象/动作/插件 → 层级公平与共享的交接。没有以标题扫描或脚本代替语义阅读。

## 具体问题与最小修补

原 41 行把 `reclaimable` 定义为“借出资源能否被回收”，容易把开关放到出借方，实际方向相反：它控制本队列超额占用的资源是否允许被其他队列回收。原 39 行又将 `guarantee/deserved` 合写，未点明不可出借预留和可借用应得份额的差别，会让后面的 A/B 借用例子被错误套进 guarantee 配置。

仅在 Queue 一节作三处关联最小差额：拆开 `guarantee` 与 `deserved` 两个要点，纠正 `reclaimable` 的受回收方方向，并增加一段绑定 A/B 例子的字段解释。A 收回 B 超额占用份额时要核 B 的 reclaimable，不是用 A 的字段开启追索；若 A 的 8 GPU 全是 guarantee，不能同时假设这份预留已被 B 借用。没有改变后文借用、抢占与 checkpoint 的既有效条件。

技术变化定点核验 primary：

- [Volcano v1.12.0 Queue / Key Fields](https://volcano.sh/docs/v1.12.0/keyfeatures/queueresourcemanagement/) 实际读取字段定义（页面 79–105 行）：guarantee 是他队不可使用的预留；deserved 是应得资源；reclaimable 允许他队回收本队列额外占用资源。正文加入此固定版本链接。
- [Volcano v1.13.0 Queue Resource Management](https://volcano.sh/docs/v1.13.0/keyfeatures/queueresourcemanagement/) 实际读取 Core Features / Queue Scheduling Implementation，交叉确认预留、可借用份额和回收的分工。没有把版本说明或队列可回收资格夸大为任意 victim 都可安全终止。

未扩大为所有历史论文或 Volcano 全功能审计，没有运行时/benchmark 结论。

## 其余正文独立判断

20–32 用部分 gang 空转引出最小成员，且不把 minMember 低于总成员数当作训练框架天然弹性。Actions 与 plugins 分别回答何时决策和按何规则决策，高 node score 不能绕过硬约束；文中明确抽象流程不等于各版本默认配置。资源借用例子保留 4-GPU 应得份额与 8-worker 最小恢复单位的冲突，发出决定、可恢复 checkpoint、进程停止和实际容量释放分别观察；宽限与立即回收都有成本。Operator 负责 workload 生命周期，scheduler 不验证训练并行数学；观测也没有把 GPU occupied 当 useful time。开篇与邻接小结、章末与下一章开篇自然连续。

## 完整差额、保存后双侧读回与保全

实质编辑前完整私有快照：`/private/tmp/ch64-review-Ox06VY/64-before.md`。

- 修改前 SHA-256：`eab7e890b983b31d01012380274a89b5b1c3ee64c56aea0658185086bf8b169a`
- 修改后 SHA-256：`b1c77df0383a62843ae01202c8627ee09e0ead1a0fc45a28cf5d37d67fc244a6`

实际查看完整快照 `diff -u` 和本章 working-tree `git diff`：仅原 39/41 行替换及原 45 行前增一段。保存后实际双侧读回快照 20–95、当前 20–98，覆盖 PodGroup 前提、所有 Queue 改动、actions/plugins 与整个 A/B 例子，未只读补丁。

只读字节验证当前全文恰等于上述两次精确替换和一次插入，范围外字节完整保留；Notes 后缀逐字节相同。HTML markers 原/现均 0，代码围栏均 6、成对，全部 fenced code 内容逐字节相同。原 URL 序列 4 个全部原序保留，新增 1 个 primary 字段链接后共 5 个；没有本地 Markdown 文件链接（0 个）。Git index 仍与修改前快照逐字节一致，保护运行前已有 staged 修改，本次只有 unstaged 本章差额与新收据。

Scoped working-tree/cached `git diff --check` 均通过。未写共享文件或其他章节。完成后释放 ownership，等待 root 分配。
