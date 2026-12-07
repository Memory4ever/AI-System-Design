# Ch31 第二轮独立语义复核

- 日期：2026-11-17；owner：`TRAIN-RLHF`；本次仅写 `books/part-04-training-system/31-rlhf.md` 与本收据。
- 独立上下文：切换章节后重新完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，读取 `docs/LEARNING_STATE.md` 顶部 1–8 行 Books 授权；不沿用上一章论证，不读作者收据、todo 或旧 Review notes，不恢复 Research。
- 邻接实读：Ch30 `30-lora.md` 1452–1489（正文结尾，参数化/资产与偏好目标接缝）；Ch32 `32-ppo.md` 1–82（token MDP、score-function/baseline、GAE 开始与 clipping 边界）。不据此授邻章通过。

## 实读范围与判断

本章从 1 行完整连续实读至 1915 行正文末尾，准确停在第 1916 行 `## Review notes` 之前；尾部 1916–2540 不作语义阅读或验收。范围包括偏好来源/比较身份与人群、多目标聚合、奖励识别/解释/输入证据、RLVR/课程、目标/参考分布/多样性、Goodhart、终局到过程信用、权重/运行时 actuator、policy-relative RM 与反馈采样、实际访问状态/蒸馏、课程/环境闭环、系统成本/数值/异步身份，以及独立 Evaluation、纠错恢复和小结。不是用标题、脚本或旧结论替代阅读。

连续有界批次为 1–190、191–300、301–431、432–503、504–609、610–673、674–775、776–893、894–944、945–1048、1049–1115、1116–1196、1197–1286、1287–1373、1374–1458、1459–1539、1540–1616、1617–1701、1702–1774、1775–1856、1857–1915；输出截断处另实读 376–391、836–845、1002–1009 补齐。一条 836–845/894–980 合并调用因上下文限制未提供可见正文，不记阅读覆盖，之后已分别重读补齐。

内部主链将偏好标签的权限/人口与 reward 识别分开，再把 policy-induced distribution、代理搜索风险和 credit 粒度接到版本化执行与独立验收；有限论文分支多数已有机制、假设、反侧和保守回退，不为制造差额重排或删减。唯一最小修补如下。

## 具体问题与最小修补

原 133/135 行把相对冻结 SFT reference 的 KL penalty 说成限制离开分布的“速度”及“更新幅度控制”，947 行又复述“速度”。在已给出的 reward-minus-KL 目标中，这是一项相对固定 reference 的软分布惩罚，不是相邻新旧 policy 的逐步硬 trust region、参数位移界或变化速率界；此处易使读者在第 32 章 PPO 前混同两个对象。

只改 133、135、947 三个现有段落：明确软惩罚对象与不保证阈值；把 beta 的判断置于相同 reward 尺度下；将单步更新控制留给第 32 章；同步后文“速度”措辞。保留全部目标公式、理想 Gibbs 推导、数值例子、已有研究机制及安全/事实性边界。

定点 primary：仅核 [InstructGPT v1 §3.5、Eq. (2)](https://arxiv.org/html/2203.02155v1#S3.SS5) 的 RL 段（网页 280–286 行）：SFT log-ratio 纳入 reward 期望，beta 控制 penalty 强度。软惩罚不自动提供硬界是本章已给目标的直接数学解释；没有扩大为新实验结论，没有通读旧论文全集。正文新增同一 primary 链接一次。

## 写前快照、实际读回与保全证据

- 写前全章快照：`/private/tmp/books-ch31-independent-m8nIlb/31-before.md`，609655 bytes，2540 行；修改前重新 SHA 比较确认与当时目标完全一致。
- baseline SHA256：`b66cffec030dfbf99ac269bb7aa1fc9d3ff5a34887e18fc7975c715ecf4f49e8`。
- 保存后实际读回 115–146、939–952 双侧上下文，实际读取快照→当前 `diff -u` 的两侧；仅上述三行 replacement，未新增/删除段落。
- final SHA256：`d2657b687a067b4d19e798d5860ef1897bde807b484ccf8df080972be91c7961`；610062 bytes，2540 行（+407 bytes）。
- 用差额块逆替换后逐字节重构 baseline 成功：除三处明确措辞外，所有既有字节原样保全；不是仅按行数宣称保全。
- 全章 HTML comments/markers 顺序及字节完全相同：387 个；fence marker 52→52；原 URL 415 次全部保留，仅增加上述 primary URL 一次（总 416）。
- 未语义阅读的 `## Review notes` 起尾部 168106 bytes 完全相同；正文/notes 边界仍为 1916 行。
- 正文 5 个相对 Markdown 链接目标均存在；`git diff --check -- books/part-04-training-system/31-rlhf.md` exit 0。一次 zsh 未匹配 receipt glob 的只读 status 调用 exit 1，随后改 exact path 查询正常；不影响正文或检查结果。
- 进入时本章已有 `MM`，本次用私有快照隔离自身增量，不触及已有 staged/unstaged 内容，不 stage/commit/push，不改共享 State/todo/plan 或其他章。

结论：本章 Review notes 前机制正文的本轮独立连续语义复核完成，修补一个 KL 对象/控制边界歧义；不宣称尾部旧 Review notes、全部旧论文或其他章节已通过。
