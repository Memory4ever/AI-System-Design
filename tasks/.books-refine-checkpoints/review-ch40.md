# Ch40 第二轮独立语义复核

- 日期：2026-11-17；知识 owner：`TRAIN-MEGATRON`；仅写本章与本收据。
- 换章后完整重读 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，读取 `docs/LEARNING_STATE.md` 顶部 1–8 行 Books 授权。从本章重建论证，不继承前章或旧作者/审阅收据，不读 todo/旧 Review notes，不恢复 Research。
- 必要邻接重新实读：Ch39 `39-zero.md` 398–431 正文收尾、Ch41 `41-deepspeed.md` 1–74 开篇。前者交出状态 owner/lifecycle，后者收束可执行 state policy；不授邻章通过。
- 不改共享 State/todo 或其他章，不 stage/commit/push，不派新 agent。

## 连续实读范围与独立判断

原章从第 1 行连续完整实读至第 394 行机制正文末尾，停在原第 395 行 `## Review notes` 前。实际有界批次：1–141、142–250、251–346、347–394，均无输出截断。修改后正文延长为 1–396，notes 从 397 开始；新增段及两处改动上下文已经实际读回。旧 notes 原 395–413（现 397–415）未作语义阅读/验收，仅作字节保全比较。

本章从纯 DP 何时合理切入，再由局部正确的 TP/PP/state sharding 推到统一 rank 坐标、collective ordering、buffer lifetime 与拓扑。64-rank 与 32-sample global-batch 两个示例的计数对象不同，原 batch 算术正确。后续用 pipeline 时间线、SP/CP、dummy/metadata producer 及 distributed optimizer/checkpoint 把空间与时间状态连接起来；低精度 scale 转置例子也明确了 consumer 格式边界，time–energy 目标保留了时间、静态项和测量成本。未为制造差额重排或删减这些有效细节。

本轮发现一个缺失前置：CP 不增加独立样本，却仍为同一复制参数产生不同序列块的 weight-gradient。原 64-GPU 示例只展示固定 `cp_id` 的 DP replicas，后文又简写成仅 DP domain 复制/分片；若按这条描述直接接更新，容易漏掉 CP 梯度归约，或把实际 DP×CP 通信组大小误当 batch degree。

## 最小修补与定点证据

1. 原 64 行后新增一个自然段：CP 切序列不切权重；固定 pp/tp 的本例四个 dp/cp 坐标持有同一参数片，须合并各 CP 序列块贡献。说明 sum/mean、loss 分母与 optimizer 分片要配套，通信域四个成员不把独立样本 `DP=2` 改成四，global batch 仍为 32。
2. 原 229–230 两行状态示意改成 parameter-specific replication domain，再在该域内分配 optimizer/FSDP states，避免把 state 分片域无条件等同于纯 DP 坐标。其余说明、数值例子、围栏及限制保留。

定点 primary：只核 [NVIDIA Megatron Core 0.15.0 `core.parallel_state` 的 `context_parallel_size` 说明](https://docs.nvidia.com/megatron-core/developer-guide/0.15.0/apidocs/core/core.parallel_state.html)（网页 857–861）：CP 成员复制权重，因此 backward 需要合并其 weight gradients，官方将其成员并入 DP 的同步域。未引入新 API 配方或 nightly 支持矩阵，未重审所有旧论文。

只读枚举也确认固定 `pp_id=1,tp_id=2` 的本例成员为 `(0,1,0,2)`、`(0,1,1,2)`、`(1,1,0,2)`、`(1,1,1,2)`；完整 grid 是 64 个坐标，独立样本数仍 `2×8×2=32`。该枚举只核计数，不冒充 GPU runtime 或数值训练验证。

## 快照、实际双侧读回与保全

- 写前完整私有快照：`/private/tmp/books-ch40-independent-FEoCak/40-before.md`；24550 bytes / 413 行，与当时目标 SHA 核同。
- baseline SHA256：`106f97a3b75aa436f1bb86b3c4741be1895293288438da4a67055654e321f045`。
- actual final SHA256：`6ebdb1a5d98ae693a325cc6e1ef69bd36b72a80de4834cd9b289d2b5d11d3f45`；25308 bytes / 415 行（+758 bytes、+2 行）。
- 实际完整读取快照→当前 `diff -u` 两侧，仅一段 addition 与两行 replacement；实际读回当前 44–83、144–174、225–251，核 rank-grid、未改的 global batch 与 state-sharding 接缝。
- 差额块逆替换逐字节还原快照成功；除上述明确 addition/replacement 外所有原有字节保全。
- 全部 3 个 HTML comments/markers 顺序/字节相同；fence markers 34→34；原 URL 8 次全部保留，仅新增上述 versioned primary URL 一次（共 9）。
- 旧 notes 尾部 1979 bytes 完全相同，边界仅由 395 平移至 397；正文 3 个相对 Markdown 链接目标均存在。
- `git diff --check -- books/part-04-training-system/40-megatron.md` exit 0；收据保存后再次对章+收据检查并实际读回本收据。
- 进入时本章已有 staged `M `；仅以私有快照核自身差额，保留原 index 和既有内容，未 stage/commit/push。

结论：Ch40 Review notes 前全机制正文的本轮独立连续语义复核完成，修补一个 CP 参数复制/梯度归约域与独立样本 DP degree 的前置缺口；不授旧 notes、全部旧论文、邻章或全书通过。
