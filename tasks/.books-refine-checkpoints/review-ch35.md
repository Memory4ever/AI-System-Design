# Ch35 第二轮独立语义复核

## 范围与上下文

- Owner：`TRAIN-CHECKPOINT`，仅修改 `books/part-04-training-system/35-checkpoint.md` 与本收据。未写共享进度、Research、其他章节，未 stage、commit、push。
- 换章后完整重读 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，读取 `docs/LEARNING_STATE.md` 顶部 Books 授权（1–9）。不沿用前章论证作本章结论。
- 实际连续阅读目标原稿 1–738：分段 1–145、146–270、271–390、391–515、516–633、634–738，覆盖全部机制正文、自检与总结。当前行数未改变。精确停点为 739 `## Review notes`，该节及其后内容未作为语义复核材料阅读，未读取旧 review 或作者收据。
- 邻接仅定点实读 Ch34 718–754 的总结与 checkpoint 交接、Ch36 1–38 的单卡约束与通信语义开头。不授予相邻章节完整通过。

## 语义判断与最小修补

正文的主链成立：weights-only 的合理场景先于完整训练状态；Adam 历史例子把数学更新连到 optimizer/RNG/data 状态；共同 logical step 先于事务提交与 shard manifest；全局坐标、游标与随机性约束先于 reshard 和多模型/环境恢复；异步快照、增量与 state provider 的成本先于 interval、在线修复和故障域；最后区分 restore、权重候选变换、格式交付与 deployment graph/kernel。没有以现代恢复机制静默替代持久快照，也没有把 load 成功等同训练连续性。

仅修改三段：

1. 303：原稿把严格相同执行布局表述为 bitwise resume 的必要条件。改为逐位可复现的随机数映射、数值运算与归约结果才是合同；固定布局与 deterministic kernels 是控制路径而非充分保证，换布局须另证，不自动承诺等价。
2. 309：保留全部对称、moment 与超参数缩放公式，补足该 AdamW 关系的适用条件：数据梯度入矩、无额外裁剪或参数惩罚，`decay` 是解耦衰减系数，不能直接套给耦合 L2 或改变了梯度历史的处理。
3. 715：收束段原来只点名不可重建 optimizer/model，容易漏掉前文恢复合同要求的 RNG/data cursor。改为可重建状态不必另复制，所有其余恢复必需状态须有受保护恢复材料；保留 shard 接管、corruption 与持久快照边界。

### 定点 primary 核验

- [Same Function, Different Trajectory，§3.2、式 3–4](https://arxiv.org/html/2610.18085v1#S3.SS2)：实际读到 AdamW 更新、未裁剪数据梯度和无附加参数惩罚的条件，以及学习率、epsilon、解耦 decay 的坐标变换。未扩展为全章旧论文审计。
- [PyTorch Reproducibility](https://docs.pytorch.org/docs/2.15/notes/randomness.html)：实际读到环境/版本间不保证复现、控制随机源与确定性操作仍须配合的说明。本文关于物理布局不是逻辑必要条件是恢复合同层面的推论，不声称该文档保证跨拓扑 bitwise resume。首次页面仅 redirect，后续实际打开重定向目标读取正文；没有把 redirect 当成内容证据。
- 只读数值 sanity check：`c=3, θ=2, m=.4, v=.25, η=.1, ε=.01, decay=.03`，同时转换状态与超参数后的一步 AdamW 为 `5.746705882352941`，等于原一步结果的三倍。仅验证该代数关系，不是分布式恢复实验或 benchmark。

## 快照、差额读回与保全

- 修改前完整快照：`/private/tmp/ch35-review-MLCtDe/35-before.md`。
- 修改前 SHA-256：`25e7474ce5fba678168771ac0667bfdeaf1b5a64d2d6f21168bee6f944825825`。
- 修改后 SHA-256：`94b181ec48bad4dd456e42d6179571b68ec9e1d9c775b52612cfe47ed93bd814`。
- 已实际完整阅读快照到当前的 `diff -u`，共三行替换；随后分别实际读回修改前后 289–317、709–719 双侧正文。不是只看脚本退出码或格式。
- 只读逐行 byte 比较：前后均 816 行，仅 303、309、715 不同，所有其余行字节相同；739 起 Review notes 尾部字节相同。
- Source-family marker 序列 36、HTTP(S) URL 序列 55、代码围栏行序列 42 全部原样保留；本章两个本地 Markdown 链接目标存在。没有删除原有公式、论文段、实验条件、反例或旧方案。
- 本章 scoped `git diff --check` 与 `git diff --cached --check` 均通过。开始时已有 staged 修改（`M `）；结束为 `MM`，本次未改变 index，三处改动留在 unstaged。未把既有 staged 差额归为本次工作。

## 结论与交接

全机制正文独立语义复核完成；三处合同/适用条件澄清已落盘并完成差额与保全验收。无正文未读停点；未读取 Review notes 及其后既有审阅内容。该结论不等同全章所有来源逐篇复查，不包含实际集群 restore 验证。Ch35 ownership 可释放，等待 root 验收与后续分配。
