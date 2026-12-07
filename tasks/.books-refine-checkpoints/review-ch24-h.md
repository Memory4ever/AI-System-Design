# Ch24 独立语义复核 H

## 范围与授权

- 唯一正文 owner：`MULTIMODAL-GENERATIVE-PARADIGMS`，文件 `books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md`；另只写本收据。
- 本轮完整重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，以及 LEARNING_STATE 顶部当前 Books 授权。未读取旧作者、其他 review、todo/plan 的结论；未加载或恢复 Research 队列。
- 相邻实际交接：Ch23 原5023–5055（perception 与 action use、representation identity、Ch24/25/26 分责）；Ch25 原1–75（video/predictive/controllable contract、三类 channel、显式 simulator 与杯子闭环）。入口直接上下文实际读至 Ch24 原3065–3080，覆盖 head 蒸馏、global/local action 分工及动作提交交接。
- 连续正文实读：写前快照原3081–3589；写后对应3081–3591。从「自产历史把少步误差变成下一块的条件误差」起，逐段读到 MultiBD 段结束，无中间跳段，不以标题扫描代替正文。
- 下一真实未审标题：当前3592「### 可复用的历史必须先排除标签与未完成状态」。曾读取该标题及紧随少量上下文以确认交接，但未完成该自然单元，故不计入覆盖。尚未到真正 Review notes，不授余章或全章通过。

## 实际语义判断

1. 自产历史、历史生产者与梯度路径：读完 Salt、直接 residual/credit、exit-step noisy KV、双向 reference、teacher-state/query 选择、稀疏历史及尾窗口统计。分别核训练条件人口、真实读取集合、detach/VJP 与完整 BPTT 的区别；原限制、运动退步和回退分支保留。
2. 计算近似与条件写入：读完 feature predictor、分簇预测、浅层 probe/warp、沿 chunk residual 与 clean-commit 修复。近似中间 feature 不等于可把近似状态当环境真值；clean-refresh 在不同训练分支中是有条件合同，而非跨方案一条普遍规则。没有将它们合并或静默互相覆盖。
3. 分布与表征修整：读完全导数目标、real/fake estimator、drift 可积性、teacher/RAE metric、关系监督、双向 tracker、shortcut/增强、manifold 与几何更新。区分单点 conditional 回归和 Jacobian/covariance 进入全导数平方后的目标，以及局部几何、原分布和最终输出的不同验收责任；不为统一叙述删除原反例。
4. 声学消费链：读完 CTC 候选/逐位置分布、RNNT lattice、一主干双 task、分离/增强、双工/转述/伪目标、情绪检索、时间 chunk 与帧内 RVQ、Qwen/MiMo 的三时钟、空间音频及落窗配音。核时间帧、码层、主干 patch、波形与不可回滚播放并非同一时钟；原codec/rate、lookahead、代理与完整费用边界保留。
5. 少步训练与多样性：读完 motion critic、privacy/provenance、同 noisy state 不同监督、teacher/critic 人口、step 条件、历史修正、continuous coverage、any-step/geometric map、一步恢复以及 PCA/DC/ReSeed。发现并修正下列多步随机性过度概括及 PCA 运行时成本漏项。
6. 修订、workflow 与块生成：读完可见错误训练、视觉条件保留、跨模态重掩码、永久 lock/stale KV、两视图 diagonal 校正、可变长度/安全修订、计划/图像/潜状态、thinker-performer，以及 set/span/变长块、暂存与正式 commit、OCR block-causal、迁移训练与 MultiBD frontier。区分内部可修改状态、持久条件副本、可缓存 hidden 与外部承诺；保留 block-causal 可见性和训练支持，不以 confidence 批准 cache 或输出正确。

## 窄修与 primary 定点核验

- 原3409把少步代价解释为丢失多步「反复注入随机性」接口，误把所有多步 sampler 当作逐步再注噪。现限定为沿轨迹调整 guidance/条件/优化的机会减少，并用确定性 DDIM 说明随机初态与逐步随机性不是同一个对象，不再由注噪次数单独解释 diversity 退化。定点核 [DDIM v4 §4.1 Eq12 与零 sigma 分支](https://arxiv.org/html/2010.02502v4#S4.SS1)：多步 generative update 的随机项可为零。
- 同段原费用只写方向校准、存储和层选择，容易被读作离线一次性 PCA basis。现明确逐样本 PCA、噪声投影、临时状态及注入层/时刻选择，不能按跨样本复用的离线方向库计费。定点核 [STRIDE exact-v1 §3](https://arxiv.org/html/2605.11494v1#S3)与 §6 limitation：PCA computed per image，online PCA 有 wall-clock 开销，prompt dependence 阻止简单预计算 basis。未扩大作者模型/指标的结论域。
- `SF-2026-ARXIV-2604-03118` 原在跨 chunk residual 缓存段之后，现只搬回它实际对应的 Salt 段之后。原 Salt、20289 residual/KV、MaineCoon 正文及其限制逐字保留，不新增或删除 source-family。
- 无其他事实、公式、benchmark、版本或实验结论变更；未进行全旧论文或全版本审计，未宣称复现。

## 写后读回、保全与 QA

- 写前完整快照：`/private/tmp/books-ch24-h-20261117-X6vvEw/ch24-before.md`，2320246 bytes，SHA256 `0953c89f9588c0c400a6376e1d5e0b64f45c1ff56b109b4edc4ecd63f5a78f74`。
- 正文写后：2320625 bytes，SHA256 `796be4509483b20c288954424c910a89fb3b1b84a1bad65a3c4d6d495c042655`。
- 实际读回所有改点与双侧上下文：Salt/直接 field 交接、residual→MaineCoon→分布修整交接，以及一步恢复→diversity→DC/ReSeed→Self-revision。核 snapshot-relative diff 恰为一枚 marker 搬位和原一段 diversity 改成两段，无第三处正文改写。
- Ruby 字节/归一检查：入口前 prefix 与下一未审标题起 suffix 均逐字相等；只屏蔽已说明的 diversity 段替换、移除两边同一枚 marker 后，整文件完全相等；全部 source-family marker 多重集相等。旧有效机制、边界、数值、回退、后续未读正文及全部 Review notes 未删除或改写。
- 未改 prefix SHA256 `c0ca0a0d45b6b9fea24409b643dcbc8d94d18fb84284dae2d7f51d5c50f39f08`；未改 suffix SHA256 `3691259701fbe955e98861c960976cfa20bb571bb86fa14076bc8b5c279afb94`。这仅证明相对本轮写前快照的限定保全，不冒充首轮之前缺失基线的无损证明。
- 限定目标正文及本收据的 working/cached `git diff --check` 均通过；新增链接只为上述两个已实际访问的 primary 页面。原 index blob `2440f34e76659a82e2320738259f9b73a3c4cad4` 未写入 index；目标原有 MM 状态保留，不宣称全仓干净。
- 本任务是纯 Books prose 复核，无代码/CI/运行实验交付。没有 stage、commit、push，没有修改共享 State、其他 Books、研究资料或其他人的收据。
