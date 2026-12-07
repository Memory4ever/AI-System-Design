# Ch24-g：第二轮独立连续语义复核

## 范围与停点

- Owner：`MULTIMODAL-GENERATIVE-PARADIGMS`。
- 唯一正文写位：`books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md`；另写本收据，不改共享状态、邻章、研究队列或索引。
- 本轮连续逐段实读：修改前 **2699–3070**；修改后 **2699–3080**。从“训练反向核也可以引入共享 Route Latent”至“组合一致提供路径约束，分布目标仍有独立职责”整个自然单元结束。
- 下一未复核正文：修改后 **3081** `#### 自产历史把少步误差变成下一块的条件误差`。入口后第一段只作双侧交接上下文，不授后续单元完成。
- 真正 `## Review notes` 当前在 **5380**；本轮没有到达机制正文尾，也没有审阅来源 notes，不授全章或全部论文通过。
- 研究保持暂停；不 stage、commit、push；未启动子 agent。

## 独立判断输入

完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 顶部当前 Books 授权用于路由。没有加载旧作者收据、todo、plan 或其他 reviewer 结论来形成判断。

补读本章开篇、入口前 2660–2698；Ch23 开篇及机制收尾 5038–5075；Ch25 开篇至 latent dynamics，核 owner 和相邻交接。最初工具批量输出存在截断，相关正文已用较小连续块重新读取，不把被截断输出算实读。

当前问题链：共享随机条件为何可表达同轮依赖 → corruption 与训练人口 → 条件局部更新/反向过程 → AR 权重与 attention 兼容 → 内部递归深度 → 外部 commit → 区域更新、条件影响与表示载体 → 单次求值成本与少步 map → 视频因果导数与组合目标。逐段核查概念前置、数学和执行职责、反侧及回退，而非以标题或 source marker 数代读。

使用文档技能保留设计的 why、约束和局限；未产生需要 ADR 的结构或公共合同决策。

## 三处必要修补

1. **共享 Route Latent 缺少“混合为何产生相关”的可执行解释。** 原稿已有路线和成本，但从条件并行直接跳到联合依赖。增补 `sum_z rho(z|x_t) product_i p(x_s^i|x_t,z)`，先定义状态与路由配置，再用只允许 `00/11` 的两位思想实验对比独立边际；明确不是实验结论、不是全序列单专家编号，也不是显式枚举全部配置。澄清 prior/posterior 为同一 router 在两份输入下的分布。原成本、top-2 训练/top-1 推断和低 NFE/小模型反侧完整保留。
2. **Glauber 段混淆了局部链的平稳目标与论文实际的 reverse generation。** 修明单坐标条件更新保持目标所需的联合相容性、收敛另需遍历，以及批量独立更新不自动保持目标。补出 UL2 驱动的非均匀 forward corruption → 终端近似初始化 → 另训 time-conditioned score-entropy reverse 的链；不再让读者误以为直接运行 infilling 链到 stationary 就是所引生成模型，或复用权重即可免训练。旧 NFE、训练、mutable cache、streaming/SLO 限制与 causal AR 回退仍保留。
3. **双向 attention 被误写为自动让 observed prompt 可修改。** 改为 prompt hidden state 可能读取 mutable target、因而破坏 causal cache 前提；token 改写权另由 sampler 更新集合决定。补全 hybrid 四区可见性中 prompt 不读 target、target 可读 prompt 的关键关系；不改原比较结果与反侧。

## 定点 primary 核验

仅核新增/纠正结论，不重新审计所有既有论文、版本和 benchmark。

- [E-MoE exact-v1 §3.1–3.2，Eq5、路由配置及同 router 两种输入](https://arxiv.org/html/2609.37533v1#S3)：支持混合公式、token/layer 配置、noisy prior 与 clean-visible posterior；两位例子为显式标注的解释性思想实验。
- [Glauber-UL2 exact-v1 §3–3.1](https://arxiv.org/html/2605.04291v1#S3) 及 Appendix A：支持单位置更新、预设轮内顺序、forward 链、时间条件、score-entropy、终端 causal 生成近似及冻结副本训练路径。没有照搬原文把 acceptance 写成 conditional 的有疑问公式；不补唯一执行 recipe。
- [PreDiff-LM exact-v1 §3.2 Eq3](https://arxiv.org/html/2607.25157v1#S3.SS2)：四区 mask 明确 prompt causal、prompt 不读 target、target 读 prompt/target；cache 失效为该依赖图的工程推论，不冒充作者的实测 cache benchmark。

## 修改后实际读回与保全

已完整读回所有改动及双侧：当前 2690–2731、2765–2822；最后将“保持平稳目标”与“遍历收敛”分开后，又实际读回 2768–2791。其余连续覆盖段落保持原文，没有用机械格式结果替代语义判断。

写前 snapshot：`/private/tmp/books-ch24-g-lNudZ6/ch24-before.md`。

- Before SHA-256：`f5d6e37c2ddabcc4763feeb32379fbe158740dee91898d0720f3c1c4c4cb4fa8`。
- After SHA-256：`0953c89f9588c0c400a6376e1d5e0b64f45c1ff56b109b4edc4ecd63f5a78f74`。
- 正文字节：2,318,165 → 2,320,246，净 **+2,081 bytes**；行数 7,784 → 7,794，净 **+10 行**。
- 实际相对 snapshot diff：仅三个 hunks，原 2699 处插入 8 行、原 2761 处两段修订及插入 2 行、原 2771 处单段替换。没有其他差额。
- 整个入口标题以前 prefix **逐字节相同**；从下一标题“自产历史把少步误差变成下一块的条件误差”至 EOF 的 suffix **逐字节相同**，包括真正 Review notes 的全部内容。由此限定范围外及旧来源尾保全，不将净字数增加冒充全书无损证明。
- 全文件 source-family / semantic-body-binding 标记序列完全相同；原 URL 无丢失。覆盖段无相对本地链接，新 primary URL 已实际打开。
- 覆盖段代码 fence 2 个、独立数学 fence 2 个，配对；新增公式变量前置说明。
- 限定正文的 `git diff --check` 与 `git diff --cached --check` 均 exit 0；未改 index。运行前/后 index blob 均为 `2440f34e76659a82e2320738259f9b73a3c4cad4`。

以上只接受本连续范围的语义修补与当前保存，不授剩余机制正文、来源 notes、独立论文复现或全章完成。
