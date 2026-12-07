# 04-10 Books 狭窄 PRE 申请

**只申请审阅一个自然段，不申请先写。** #438 Hogwild! Inference，唯一 owner `INFER-DECODE`：[Ch44 §Decode-only Compute Branch](../../../../../books/part-05-inference-system/44-decode.md#decode-only-compute-branch-仍必须尊重单一-kv-owner)。当前书稿 SHA-256 `6c63511fe3d7a2ffab2900c5659251c701646dc626685a71343e6fddfd0ebd02`。在下列前肩的段与其现有 marker **之后**，后肩标题 **之前** 插入，仅此一处。不要动两肩、另加标题、Notes 或扩至 Ch45/56。请主控核本段之外是否有同章或跨日报写权冲突；在实际 PRE 和锁确认前不写。

**前肩（原样）：**

> 某些额外计算只在 decode 阶段有价值，可以绕开 prefill 以降低总成本；但它不能暗中维护第二份不一致的历史状态。主模型 KV 或等价 recurrent state 应有唯一 owner，decode branch 只读取版本化快照并产出可验证的增量。这样保留 phase-specific 优化，同时避免 prefill/decode 分叉后出现无法解释的状态漂移。

该段之后保留现有 `<!-- source-family: arxiv:2608.12385v1; semantic-body-binding: decode-only-branch-single-state-owner -->`。

**完整拟段（含行末来源标记，仅一段）：**

若同一任务允许多个推理分支协作，已有前缀不必复制，但各分支随后生成的状态也不再只是彼此隔离的私有历史。[Hogwild! Inference v1](https://arxiv.org/html/2504.06261v1#S3)让解码分支直接读取同伴已发布的 KV，并按该分支读到的位置重旋 Key；这只校正位置，不会重算旧表示。逐 token 可见更及时，也会读到未完成思路；等一个推理步骤再发布可减少干扰，却会把协作推迟。两种读视图都改变下一 token 的条件，不是相同 prefix 的缓存命中，也不继承原串行采样或确定性。QwQ-32B 的初步对照里，短预算下仅按步骤发布较弱，长推理里仅按 token 共享的效率又会掉；比较还要计所有分支的 forward、KV 读写和最后答案汇总，不从预算轴宣布墙钟或资源都更省。任务强依赖串行、可见性不稳定或全成本未过门时，保留单分支，或让独立采样只在答案层汇合。<!-- source-family:SF-2025-ARXIV-2504-06261 -->

**后肩（原样）：**

`### 持续输入先维护同一份增量历史`

> 持续输入若每次把全历史重新 Prefill，query latency 随 session 增长。Stateful session 可让 runtime 持久推进 KV，只对
> 新 observation 和 query 执行增量 attention；这要求 session identity、model revision、position、expiry、tenant 与
> recovery 全部显式化。它减少重复 Prefill，却增加长寿命显存、stale state 和跨 turn 隔离风险；短会话、更新模型或
> 无法证明 cache lineage 时仍应重新 Prefill。

后肩标记保持原样。实际依据 [v1 §3.1–3.3 / §4–5 / Appendix B](https://arxiv.org/html/2504.06261v1)，审阅投影见 [EVIDENCE](EVIDENCE.md)。Ch45 的 prefix/COW、Ch56 的时间预算不能承担这一“改变条件分布的协作可见性”差额；本段不接管其机制。

## 作者 SAVE 与独立 POST 交接

[独立 PRE 回执](INDEPENDENT.md#首批八项正式证据与一处-books-写前复核)限定只替换拟段首句，实际采用“若同一任务允许多个推理分支协作，它们可以共读原前缀、各自追加生成状态；只有明确发布并进入另一分支的可见历史后，状态才影响对方。”其余正文和行末标记逐字不变。

实际落在 [Ch44 第 186 行](../../../../../books/part-05-inference-system/44-decode.md#L186)。作者已回读段和两肩；移除恰好该段及其后空行，复算 SHA-256 为写前 `6c63511fe3d7a2ffab2900c5659251c701646dc626685a71343e6fddfd0ebd02`。写后全文件 SHA-256 为 `fda37f4c598f83c09b9bd5645ac71232c2669481782f8428ada44eec49e21ac2`；该文件 `git diff --check` 通过。

请非作者只读实际新段与完整两肩，核逐字替换及范围，再在 INDEPENDENT 落 POST。作者不预签，不将 SAVE 投影成整合。若检查时全文件 SHA 已因另一处经协调改动变化，先核实并保留独立差额，不覆盖其他写入。

[非作者实际 POST](INDEPENDENT.md#hogwild-实际写后复核)已通过，写后 SHA 相同，主稿已投影；本段专属写权释放。
