# Ch60 第二轮独立语义复核

## Ownership 与实际读界

本次仅负责 `books/part-06-ai-infrastructure/60-training-operator.md`（ROADMAP 的 `PLATFORM-TRAINING-OPERATOR`）及本收据。重新完整实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅实际读 1–9 行 Books 授权/路由。未沿用前章、旧作者或旧审读判断，不读旧收据。不写共享 State/todo/plan，不恢复 Research，不 stage/commit/push，不派子 agent。

全部机制正文实际按 1–70、71–147、148–229 连续读完，没有跳段或输出截断。文件共 249 行，真正 `Review notes` 从 230 行开始；230–249 证据尾仅机械保全，不读取其旧审读结论、不计机制审读。必要邻接实际读 Ch59 的 373–376 小结和 Ch61 的 1–32 开篇，分别确认资产身份与训练执行、有限训练与持续服务的责任交接。

## 独立语义判断：不改正文

没有发现需要具体最小修补的前置、原理或衔接问题，不为产生差额强行改写。

- 20–51 从 Deployment 的长期替换语义解释训练 world、角色、全局完成与 checkpoint 的不同要求，再拆一次运行的输入与可复用 Runtime。R1/R2 例子说明模板升级不能静默改写旧 attempt，执行身份与恢复语义在进入状态机前已具备。
- 53–69 先区分加工完成与输入可用，再连接 manifest、runtime、准备、实际读取与 checkpoint。URI 不证明不可变、初始化成功不证明所有 rank 见到同一字节，准备门与 gang admission 也不硬排成唯一物理调度顺序。
- 71–108 区分 desired state、管理字段、资源准入与运行状态；统一 CRD 不冒充统一 framework 行为，controller retry、进程重启、job attempt 与 checkpoint resume 分开，后续产物 lineage 有明确落点。
- 110–158 Operator 只映射 process topology，不接管 TP/PP/DP 等数学；world size 不是并行维度正确性的证明。Plugin 扩展受 runtime/产物边界限制。Gang 资源承诺、Pod 就绪、rendezvous/world 形成和 optimizer 推进分别观察，失败后的 c42→c87 例子将最终产物绑定到正确 attempt 与原子完成证据。
- 160–197 在线 RL 从单容器不可见的阶段状态推出版本化契约，rollout/更新/持久化/发布不是同一事实；角色随算法选择，trajectory 绑定 behavior policy，同步与异步的 policy lag、buffer 和恢复代价就地说明。Live control 先形成可审计 proposal，再由授权与确定性 controller 提交，未将 Agent 候选动作当已完成恢复。
- 199–229 回到版本化 runtime 与受控 patch 的取舍，保留实验 escape hatch；Operator 不决定 cluster fairness。下一章将同样 reconciliation 原理接到持续接流量的服务生命周期，与实际邻接正文一致。

本次没有新增或变化的技术断言，未扩大为全部历史论文或产品版本的重新核验，也未做运行时/benchmark 验证。结论限定为本章完整机制正文与必要交接的独立复核。

## 私有快照、完整差额与保全

写入前完整私有快照：`/private/tmp/ch60-review-l732va/60-before.md`。前后 SHA-256 一致：

`5b80da4110ef2b1b9d1ef33464e337b5e1d9daa155936c0d59fa8cb9c5079031`

完整实际检查私有快照 `diff -u` 和本章 working-tree `git diff`，均为空；没有正文改段。仍实际双侧读回快照/当前 71–108（状态机、字段 owner 与重试）和 211–229（知识树、自检、小结），验证机制和交接没有因检查过程变化。

整章及 `Review notes` 后缀逐字节相同，所有正文、代码与范围外内容完整保留。HTML markers 4、source-family markers 2、URL 序列 14、代码围栏 14 均相同，围栏成对。两条本地 Markdown 链接的文件均存在，其片段 `data-lineage-是训练可复现性的前提`、`registry-的逻辑模型` 均与当前目标标题 slug 对应。

Git index 内容仍与运行前快照逐字节相同，原有 staged `M ` 未变；本次唯一新增文件为此收据。Scoped working-tree/cached `git diff --check` 均通过。完成后释放 ownership，等待 root 分配，不写其他文件。
