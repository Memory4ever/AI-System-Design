# Ch26 第二轮独立语义复核 E

## 实际范围与停点

- Owner：`MULTIMODAL-EMBODIED-VLA`；唯一正文写入文件为 `books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md`。
- 连续实读修改前 1370–1522 行：完整「Online RL 应通过受限 Action Interface 接入 VLA」与紧邻完整「Online Correction 可以把 Counterfactual Proxy 与真实 Residual 分开」。修改后对应 1370–1526 行。
- 前侧实际读 1350–1369 行的课程/reward/解释监督交接；目标章 1–64 行确认 proposal、command、真实后果与控制权限。相邻 Ch25 2423–2446 行、Ch27 1–37 行仅核 owner 与章节交接。
- 后侧读至修改前 1553 行，仅用于确认 BC/Q gate 与后续价值接口的主题边界，**没有完成下一自然节的连续语义复核**。下一正式续读点为修改后 1527 行「BC Baseline Q 与 RL Q 必须由逐状态 Gate 仲裁」起；本收据不授 Ch26 全章通过。
- 完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，以及 LEARNING_STATE 顶部 Books 授权；未读取 todo、plan、author 或其他 review 结论。不启动 Research 或子 agent。

## 具体判断与最小修补

1. 原开头把冻结 backbone 写成 controller「更安全，却可能丢失任务语义」，混淆了参数更新范围、语义读出接口与物理执行安全。改为：冻结缩小更新面，语义是否保留取决于读出，小参数量不认证探索安全；同时将「重写任意表征」限为允许调整更广表征。
2. 节标题提出 VLA 的受限 RL 接口，正文却先经过三个普通视觉 RL 旁支才解释 compact RL token。将原 compact token 两段及完整 binding 原样前置，先讲语义 prior—局部 actor–critic—controller—human handoff 主机制，再给读出、经验与反馈的条件分支；新增正文路由，明确这些机制可组合，不是普通视觉 RL 到 VLA 的必经升级链。没有删掉原分支或限制。
3. 紧邻节从策略 residual 更新切到冻结 policy 的推理候选搜索时，原文仅靠「也可以」连接。补明两者分别改变策略权重与本次动作选择，后者减少参数漂移却增加决策计算及估值风险，不将二者混成同一种 online learning。

原有各分支对真实/模拟状态、reward proxy、已执行 chunk、policy ratio 与 action marginal、critic/teacher 权限、数据与计算费用的区分保留。未改论文公式、版本、实验数值或结论；没有把局部机制解释当实验复现。

定点 primary 核验：[RL Token exact-v1](https://arxiv.org/html/2604.23073v1)，重点为 Introduction 与方法入口关于 frozen VLA 提供语义/动作 prior、小 actor–critic 消费 compact readout 的分工；用于核开头与前置顺序，不重审本节全部历史论文。模型/控制权限的新增过渡为本次教学归纳，不冒称新增作者实验。

## 写后验证与保全

- 写前全章快照：`/private/tmp/ch26-e-review-R57RZK/26-before.md`；SHA-256 `1bfe062415828c910263e5a36e38f8fcd49d66417509dd4202776b3dd8999d94`。
- 写后 SHA-256：`6d03892e61fd0a0fcea91ee07734ee9dc55e69611c4626e3e58a4c94d881463b`；行数 5763 → 5767。
- 完整阅读相对本轮快照的三处 diff；写后实际读回 1364–1408 与 1496–1533 行，覆盖前置处、移出后的衔接、推理搜索转接及两侧正文。
- 范围前（Online RL 标题前）与范围后（BC Baseline Q 标题后）逐字节一致；移动的 compact RL token binding 完整块逐字节一致。
- 全章非空行 multiset：仅移除预期旧开头一行，新增改写开头与两段过渡三行，其余原非空行全部保留。此检查与实际顺读共同使用，不把数量相同当语义通过。
- source-family / semantic-body-binding marker multiset：972 → 972，完全相同；URL multiset：1216 → 1216，完全相同。未新增正文链接/路径，fence 数量不变。
- 目标章 working 与 cached `git diff --check` 均通过；cached 原有修改不动。未 stage、commit 或 push，未写共享 State/todo/plan。

结论仅覆盖上述两个完整自然节：三处概念/递进问题已最小修补并读回；本轮之前和 BC/Q gate 之后未由本收据独立验收。
