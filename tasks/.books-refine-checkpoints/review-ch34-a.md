# Ch34 第二轮独立语义复核

- 日期：2026-11-17；知识 owner：`TRAIN-DPO`；仅写 Ch34 与本收据。
- 换章后独立重读 `AGENTS.md`、完整 `ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，以及 `docs/LEARNING_STATE.md` 顶部 1–8 行 Books 授权。未带入上一章论证或审读结论，未读旧 review/作者收据/todo，未恢复 Research。
- 邻接定点实读：Ch33 `33-grpo.md` 3905–3946（正文收尾到 DPO 分支的交接）；Ch35 `35-checkpoint.md` 1–68（由目标/参数更新到一致恢复的开篇）。不授邻章通过。
- 使用 `using-agent-skills` 的限定范围、最小变更与有证据验证纪律；本次是书稿语义阅读，不套代码实现流程或统一章节模板。

## 实读范围与独立判断

完整从头连续实读本章 1–754 行机制正文，准确停在第 755 行 `## Review notes` 前。755–952 行旧 notes 不作语义阅读/验收，只在保全检查中作字节比较。实际有界批次：1–109、110–237、238–310、311–398、399–467、468–532、533–626、627–717、718–754，未发生输出截断。

主链由在线 RLHF 的状态成本切入，完成固定 reward/KL 最优分布、BT reward difference、DPO logit/loss、单 pair 梯度与 teacher-forced response 求和，再处理 reference/cache/beta。后续先审 pair 标签/来源/coverage/比较结构，随后区分约束映射、choice model、loss、margin/噪声/局部反馈，最后把两侧概率、生成代理、执行图与多轮 lineage 接到 Checkpoint。推导与工程问题之间已有具体桥接；大量分支也已有假设、反侧、费用与回退，无理由为制造差额删减或统一改写。

手工核对本章归一化分布反例与梯度逻辑；只读算术复算：`sigmoid(.6)=.6456563062`、pair loss `.4374879505`；三候选反例 loss `.5108256238→.3150810466`，与所印近似一致。脚本仅支持可判定算术/保全，不替代语义阅读。

## 唯一问题与最小修补

原 599 行流程图由 `gated rejected-gradient magnitude` 直接指向 `bounded optimizer update`。这把被门控的一侧 score-gradient 系数扩大成了全参数 optimizer 位移硬界，和附近“任意 optimizer 不保证”的边界不一致。共享参数 Jacobian、chosen 项、batch 与 optimizer 都仍参与真实位移；一侧系数在 (0,1) 不直接给出这些量的硬界。

仅修改 590、593、599 三行：补可定位 primary 链接；增加一句门控系数不推出全参数梯度范数/实际位移硬界；图中改为 `optimizer applies the gated gradient`。不改其余目标、推导、实验边界或有效细节。

定点 primary：[Gradient-Gated DPO v1 §4.1–4.3、Eq. (10)–(15)](https://arxiv.org/html/2605.02626v1#S4)。只核当前问题的 gate、detach、gated logit 与 score 偏导：它们描述的是被门控的 rejected 贡献，不是任意 optimizer 的参数位移硬界。没有沿用后续 v2，也没有通读旧论文全集或把 v1 的更强梯度不变口径移入正文。

## 写前快照、写后读回与保全

- 写前全章快照：`/private/tmp/books-ch34-independent-z7TtIp/34-before.md`，185616 bytes / 952 行；目标与快照 SHA 核同后修改。
- baseline SHA256：`48454907b21bb9eeca8361a3bd04e6d0bd86e26a0d37075b98757336ae19432c`。
- 保存后实际完整读取快照→当前 `diff -u` 两侧，实际读回 565–611 行的两侧论证与流程图；差额恰为三行 replacement。
- final SHA256：`a4fe010307a02fd0e8da42719b7ff77cd9010f3b41e0cd6fa8b9855dd0d60b5d`；185786 bytes / 952 行，+170 bytes。
- 差额块逆替换可逐字节重构原快照，故除上述明确三处外全部既有字节原样保全。
- 全部 116 个 HTML comments/markers 顺序/字节相同；fence markers 34→34；原 URL 131 次全部保留，只新增 primary URL 一次（132 次）。
- 旧 `## Review notes` 起 49292 bytes 完全相同，边界仍在 755 行。正文 2 个相对 Markdown 链接目标均存在。
- `git diff --check -- books/part-04-training-system/34-dpo.md` exit 0；收据保存后再对章+收据复核。进入时正文为已有 staged `M `，本次以私有快照隔离自身差额，不改既有 index，不 stage/commit/push、不改共享文件或其他章。

结论：Ch34 全机制正文的本轮独立连续语义复核完成，修补一处流程图硬界过度推论；不宣称旧 notes、所有旧论文或相邻章节已通过。
