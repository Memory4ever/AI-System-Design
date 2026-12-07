# Ch58 第二轮独立语义复核

## 独立范围与实读边界

本轮由 root 授权独占 Ch58 与本收据。先重新完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；`docs/LEARNING_STATE.md` 仅顶部 1–8 行 Books 授权/Research 暂停路由。由 ROADMAP 确认 owner 为 `PLATFORM-KUBEFLOW`，路径为 `books/part-06-ai-infrastructure/58-kubeflow.md`。没有继承其它章节的论证或原作者/旧审阅结论，没有阅读旧收据。

读取正文前，完整复制本章至私有快照 `/private/tmp/books-ch58-independent-XBn909/58-before.md`。随后一次完整可见地连续实读正文 1–145；没有截断或缺口。真正 `## Review notes` 从 146 行开始，146–163 未作语义阅读，只检查后缀字节保全。相邻仅定点实际读取 Ch57 `57-what-is-ai-platform.md` 198–230 和 Ch59 `59-model-registry.md` 1–54，不扩大为邻章复核。

## 本章独立语义判断

没有发现需要修改的具体问题，因此不强造章文件差额。

开篇承接 Ch57 的资产/执行/证据职责，先说明直接提交 Pod 在小规模运行中的基础能力，再说明多角色、实验与产物关联为何需要 domain intent。组件表提供组合位置，紧接着明确它们不是共享内部状态机，避免把生态名单当成自动贯通的完整平台。

协调机制不是停留在“controller 会重试”：正文先区分 spec/status 与训练副作用，再以 `pending,v7` 的竞争例子解释条件提交、attempt 与状态重现，随后补上启动前崩溃、旧执行者迟到、lease 与 fencing/幂等/补偿的责任。它没有把一次条件写入当成通用 exactly-once；示例数字也明确不是实际 Kubeflow 字段。这一段的因果链和工程失效边界闭合。

Profile 段没有把 namespace 等同完整租户隔离。端到端链又将共享 identity 解释为可核对关联，而非强制单一全局 ID，并用“评价 A、可变路径上线 B”具体展示为什么各步成功不等于证据属于线上对象。Notebook 分支先保留短时交互训练的合理性，再从 GPU 占用、进程存续与输入交接推导独立 TrainJob；PVC 持久文件、kernel 内存和环境兼容性也分开解释。最后由组合成本引出 distribution contract，回到本章不是 scheduler、存储或质量裁决者的 owner 边界。

Ch57 收尾交出的 Kubernetes reconciliation/生态组合问题在本章得到展开；Ch58 收尾交给 Registry 的稳定身份问题，与 Ch59 开篇的“文件路径不等于模型身份”及 immutable version/mutable alias 区分自然衔接。没有发现需要为了接缝而添加另一层模板或重复推导。

本轮没有新增或改变近期组件/API/性能断言，故未扩大到旧论文或所有外部官方文档的重新审计；上述判断限于正文机制、前提、因果及交接完整性，不宣称部署兼容性、端到端运行或所有历史外部事实已复现。

## 差额与保全证据

- 原/现章均为 163 行、12311 bytes，完整 `diff -u` 无输出且 exit 0，`cmp` 等价的逐字节读取比较为真；没有改段，因此没有可供双侧读回的修改段，完整正文已实际读取。
- 写前/写后 SHA-256 相同：`dc214e63ed20c6654df7c652e7b908ddbc557ee7f84df2969f08c071c18afa0f`。
- Review notes 后缀 1827 bytes，SHA-256 `8a2545a2a72ca62d5dbb67bee3489a4c61b9cb08773b525d00229655c4558445`，全文字节相同保证其完全保留。
- 全文 HTML 注释 0、URL 出现项 10、fenced-code 标记 4（2 个闭合代码块），均由全文逐字节相同保证内容、顺序及数量保留。
- 两个相对 Markdown 链接 `60-training-operator.md`、`63-gpu-scheduler.md` 的目标都存在。
- 章文件初始及完成均为已有 staged 的 `M `；当前 index 逐字节等于私有快照，SHA 同上。本轮不触碰 index、不 stage/commit/push。
- 目标章 `git diff --check` exit 0；收据保存后对两文件再次限定检查亦 exit 0，完整收据已实际读回。检查结果只作格式/保全证据，不替代上述语义实读。

## 完成与释放

Ch58 全机制正文 1–145 独立复核完成，无章文件修改；准确停点是 Review notes 之前。仅新增本收据，不写共享 State/todo、其它章或 Research，不派 agent。释放本章 ownership，交 root 实读验收并等待下一分配。
