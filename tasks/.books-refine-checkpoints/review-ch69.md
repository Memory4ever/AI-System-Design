# Ch69 第二轮独立语义复核

## Ownership 与实际读界

本次仅负责 `books/part-06-ai-infrastructure/69-trace.md`（`PLATFORM-TRACE`）及本收据。完整重新实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只实际读顶部 1–9 行 Books 授权/路由。不继承其他章、旧作者或旧审读结论，不读旧收据，不恢复 Research，不子委派，不写共享 State/todo/plan，不 stage/commit/push。

修改前全文 528 行，机制正文连续实际读取 1–87、88–154、155–221、222–283、284–343、344–412，没有输出截断或跳段；真正 `Review notes` 从 413 行开始。413–528 的证据尾不作机制审读，只机械保全。修改后全文 530 行，机制正文到 414，Notes 从 415 开始。必要邻接仅读 Ch68 的 163–166 小结、Ch70 的 1–35 开篇，核局部事件→跨系统等待与依赖→资源时间成本的交接。

## 唯一具体问题与最小修补

原 84 行说共享 batch 总 latency 不能直接复制给每个 request，并把分摊称为“边际资源份额”。这会把三个不同量混在一起：请求实际经历的 wall-clock、可加的共享时间会计份额、移除请求的因果边际效应。并发的两个请求可以真实经历同一段 iteration 时间，不能为了使份额可加就缩短各自 phase duration；相反，也不能把重叠 span duration 相加当独占 GPU 资源时间。

仅将原 84 行一个段落替换为当前 84–86 的两段：用明确假设的 10ms/两请求例子分开实际延迟与分摊，再把“边际资源份额”收窄成“可加的请求级时间份额”，说明可加分解不自动是移除请求的因果效应。原有 compute/memory regime、model/hardware/TP/kernel/execution-plan 版本绑定、校准条件、量化/PD 失配回退与不能反推独占 latency 的有效限制全部保留。

定点 primary 实读 [LLMVisor v1 §2 / §2.1](https://arxiv.org/html/2608.08382v1#S2)：problem formulation 将 batch 预测和非负请求归因分开，并要求请求份额之和等于 batch 预测；roofline 分段特征经 profiling 拟合。本文据此区分“可加会计”与“因果边际”，不把文中 batch-level profiler 精度当逐请求真实等待或反事实的证明。10ms 例子是解释性假设，不是 benchmark 或论文测量。本次没有全量重审旧论文或新增运行时结论。

## 全章其余机制的独立判断

- 18–83 从总延迟走到并行 critical path，先定义 span/links，再处理 metadata exposure 与异步 batching；字段缺失保 Unknown 而非零 usage，propagation 不能只靠统一 schema。
- 88–154 将 clock/依赖、采样人口、文本/身份恢复和证据安全各自限定。文本归属不是执行拓扑，收据 inclusion 不是集合穷尽性，签名不是副作用真值；normalized profile 不丢 raw bytes 与失败人口，旧显式记录与人工核查仍有位置。
- 155–202 由请求阶段下钻 GPU 时间线、kernel counters、二进制插桩、collective 进度及摘要诊断；API 提交与设备完成分开，时钟/角色/窗口对齐和未插桩 reference 都未被性能摘要替代。Taxonomy 的类型、单次 occurrence 和跨执行 issue 另有身份，分类命中不代诊断或修复验收。
- 203–283 dependency graph 只拥有派生诊断视图；attention/surprise、monitor score、过程信号均保留候选而非因果权。Promotion 历史单调不意味着结论永真，撤销与新 revision 后的重新检查已经就地说明；LoRA 对照也分开数值资格、执行路径和等资源效率。
- 284–388 将 hypothesis、repair authority、rerun evidence 分开，随机续跑要有 null baseline，单次恢复不反证原归因唯一正确。Route receipt、TraceCard、授权谱系、编译 lineage、资料影响与控制流污染各自解释原理/取舍，不以共同 provenance 代共同真值。
- 389–412 回到 evidence plane 与成本交接，细粒度 trace 的隐私、采样、clock/identity 代价仍保留；关键 action 的可靠 receipt 与普通高频 span 采样分工清楚，trace 缺口不靠 narrative 补齐。

上述是完整正文的独立语义复核，不代表逐一重跑全部研究或生产 tracing 验证。

## 快照、完整差额与保存后实际双侧读回

实质修改前完整私有快照：`/private/tmp/ch69-review-nvZQTH/69-before.md`。

- 修改前 SHA-256：`4dd6de8231690abad64271d1523bb7b6acb823e4e1bb65d149295ee1ec383da8`
- 修改后 SHA-256：`dcb0be07fc26498eb542f44c76bb576c49dfc61a56c3214478faf8b03ed7bd50`

完整实际查看快照 `diff -u` 和本章 working-tree `git diff`，仅原 84 行→现 84–86 的单一替换。保存后实际双侧读回快照 52–100、当前 52–102，覆盖 schema、异步边界、全部变化与后续 clock 前提；没有只看补丁。

逐字节验证原 1–83 前缀、原 85 至文件末尾后缀分别与当前对应范围完全相同，所有范围外内容保全；Notes 后缀逐字节相同。HTML markers 61、source-family markers 31 均原序相同；代码围栏 16 成对，全部 fenced code 字节相同。原 URL 序列 53 个全部原序保留，仅新增本段 primary §2 链接后共 54 个。四个本地 Markdown 文件目标均存在，三处带片段链接均匹配目标当前标题 slug；证据尾路径只作机械存在性核验，不读取其旧审读结论。

Git index 仍与运行前快照逐字节相同，本章已有 staged 修改被保护。本次仅写本章与新收据。Scoped working-tree/cached `git diff --check` 均通过；无共享文件、其他章、Research 或 Git 写入。完成后释放 ownership，等待 root 分配。
