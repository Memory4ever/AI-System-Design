# Ch66 第二轮独立实质语义复核：分段 a

状态：仅 baseline L1–1000 已完成独立实读及局部修订；不代表全章通过。没有读取或继承本章旧作者/审阅收据的结论，没有启动 Research，没有修改共享 State/todo 或其他章节。

## 真实读界与快照

- 唯一知识 owner：`PLATFORM-EVALUATION-SYSTEM`；书稿 `books/part-06-ai-infrastructure/66-evaluation-system.md`。
- 已完整重读实际 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只以顶部 Books 授权为本轮依据。Ch65 只读尾部交接，未审其正文、未写入。
- 编辑前私有完整快照：`/private/tmp/ch66-a-review-gRiB03lf/baseline.md`，10579 行，SHA256 `54efe9d825f24a8732831e781666682f13cb6604fbbe967e0e257b02adf83e7a`。
- 连续实际实读 baseline L1–220、221–320、321–420、421–520、521–620、621–720、721–820、821–920、921–1000。最初 L221–420 合并输出截断，已以两个 100 行区间完整补读，不把截断当完成。
- 局部补读 baseline L1001–1035，仅用于判断下一节交接，不扩充本段语义验收范围。

## 独立语义判断与最小修订

前段以 intended use → EvalSpec → subject/distribution → measurement → decision 为主线，承接 Ch65 从资源分配转向有效结果的缺口。表示与消费者、相关代理与真实目标、共同尺度与决策效用、score producer 与授权的界限均有具体机制及限制；后续把输入资格、contract、reference coverage、形式规范和 witness 的证明范围接回五层成功事件。Artifact 与音频、跨视图分支仍围绕测量路径的信息权限展开，不需为产生差额重排或删除有效细节。

发现三处概念前置不足，分别作短补充，没有更改既有论文结论：

1. EvalSpec 后定义构念、population、slice 与系统行为筛出的条件人口；用纯分母算例区分 60/80 的条件正确率和 60/100 的完整交付率，并提醒两模型条件人口可能不同。
2. 首个 TP/FN 等计数公式前先说明正类、四格计数及 TPR/FPR/precision 的分母，明确 FPR 不是放行后的错误比例，防止后续 judge 误差推导被误读。
3. 排序/校准节补 ROC/AUROC、同分数人口校准与 ECE 的最小定义，说明总体区分度不直接认证低 FPR 工作点，分箱均值也不认证逐题或稀有切片。

对新增定义定点核验 primary source：scikit-learn 官方 Model Evaluation 的 precision/recall 与 ROC 小节，以及 Guo et al., *On Calibration of Modern Neural Networks* §2 / Eq.(1)–(3)，原件 `https://proceedings.mlr.press/v70/guo17a/guo17a.pdf`。这是定义核验，不是重审所有旧论文或历史 Report；100/80/60 是说明性独立算例，不是 benchmark。

## 保存后验证与保全

- 最终书稿：10587 行，SHA256 `21d7b67f949c0cb38f10b2de57ec5612f127b0521685af7a16eebce177b785d5`。
- 对私有快照的完整实际 diff 已逐项读完：仅 3 处插入、净增 8 行，0 行删除；所有 baseline 原行原序原字节保留，不以字符数/标题数代替保全证据。
- 保存后实际读回 current L92–140、L345–386、L399–433，覆盖全部改区及其双侧；移动计数定义至首次公式之前后，又完整读了最终 diff 和 L345–373。
- `cmp` 核同 baseline L1001–EOF 与 current L1009–EOF，范围外原字节完全相同；该后缀 SHA256 `ac05090cecab423eade376e1417b3e339b72f2c188afcf809eec63549fc16cad`。
- `cmp` 核同 baseline L7665–EOF 与 current L7673–EOF，Review notes 完整原字节未变；Notes SHA256 `dc1d926855a54811e47695c1dd2cde4beb98064753ee996b0bdd9b0db28a75a4`。
- 全部原代码围栏、source-family/semantic-body-binding 标记序列相同；原始代码、引用与链接因原行完整保留而未改。新增 3 个 Markdown 引用位置指向上述 2 份已实际打开的官方/论文原件。审读范围内唯一相对文件链接 `72-security.md` 已核实存在。
- 限定书稿的 working 与 cached `git diff --check` 均通过；未 stage、commit、push。运行前书稿已有 staged 修改，未覆盖或重置。
- 技能只用于范围纪律与改后验证；其 definition-of-done 引用文件在本机缺失，本任务是 prose 审阅，未据此冒称 build/runtime 通过。

## 精确后续起点

下一段必须从 baseline L1001 / 当前 L1009 的 `### 视频评估先确认模态与时间信息是否必要` 开始独立实读。L1001–1035 虽局部预读，不能据此跳过或当下一段已验。此分段释放 Ch66 ownership，不自动扩读后续，不把 Ch66 加入全章完成数。
