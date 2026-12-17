# 2023-12-12 Daily：Books 独立写后核验

复核者：12-06～12-09 日期隔离作者，非 12-12 日报作者、非本次 Books 写入者。2026-12-09 北京时间。对照[首批独立证据与 PRE](EVIDENCE_REVIEW_FIRST_BATCH.md)和[实际采用范围](BOOKS_ADOPTION.md)，读取书稿、实际 diff、相邻段和对应初版原件。

结论：通过

| 处置 | 实际位置 | 写后核验 |
| --- | --- | --- |
| Zoology，整合 | `MODEL-LONG-CONTEXT` [Ch22:105](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) | 实际新增位于单针限制和后续长度训练例之间。[v1 §3、表 2](https://arxiv.org/html/2312.04927v1#S3)支持固定序列内交错多查询，以及自然 Pile 的 AR hits/其他 token 分账。正文保留标签是代理、不可认证内部状态、近 FLOPs 非等参数/墙钟；没有重写前后的单针与现实任务论证。 |
| SparQ，整合 | `INFER-KV-CACHE` [Ch45:636](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么) | 接在已知当前 query 的读取和未知未来 query 的保留区分后，与后文补算/写回不混。[v1 §3、附 C/E](https://arxiv.org/html/2312.04985v1#S3)支持按当前 query 幅度选 K 的少数列给全历史粗排、取高分/保底近邻的完整 K/V，再以全历史 V 的运行均值近似未读部分的贡献；不是未读集合的精确均值。正文只承诺受限近似与读带宽取舍，双存 K 的驻留/写入与真实时延另计。 |
| EE-LLM，整合 | `INFER-KV-CACHE` [Ch45:2189](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#改变执行深度也必须补齐未来可读状态) | 位于轻量补齐/重算和固定深度论证之后，作相邻而非替代路径。[v1 §5.2、§7.2](https://arxiv.org/html/2312.04916v1#S5.SS2)支持浅层提交下一 token，而当前 token 继续执行真实后段；后继层仍等正确前序 KV，浅层输出不经深层重选。正文不承诺 FLOPs 减少、同分布或线上吞吐，不与下一节的双向状态更新混合。 |
| DeltaZip，整合 | `INFER-CONTINUOUS-BATCHING` [Ch46:188](../../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制) | 独立段承接异权重按 adapter 拆批，不引入请求内可写权重。[v1 §4.3、图 10](https://arxiv.org/html/2312.05215v1#S4.SS3)支持公共基座合批、逐模型压缩全参差值计算，与提前展开后生成的分支；长输出曲线收敛不是普遍优势。正文分摊解包、组批、驻留与质量回归，不把同基座或合批当成可复用 KV 的资格。 |
| TENPLEX，已有覆盖 | `TRAIN-CHECKPOINT` [Ch35 Resharding](../../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难)及现书第 507、512 行 | [TENPLEX v1 §4.3、§6](https://arxiv.org/html/2312.05181v1#S4.SS3)的逻辑切片、点对点与幸存状态/持久恢复边界，在现章的既有三个段分别覆盖。第 512 行的 Send/Recv/Refer 是另一制品的计划迁移，不当作 TENPLEX 实现；第 507 行另要求完整同一步 optimizer、RNG、cursor、collective 身份，状态不全须退可信持久 checkpoint。实际 Ch35 的工作树与 index 均无 diff，不新增 TENPLEX 家族标记。 |

落盘核对：三个章节实际 diff 合计四个正文段、八行新增、无删行；四个 `SF-2023-ARXIV` family 在 Books 各只出现一次，均落在正确 owner。所涉四章 `git diff --check` 通过，所涉章节没有 staged diff。[本日 V3](../../12/README.md)机器校验通过，不能替代本次语义核验。未运行原文实现、未复现实验、未改书或索引。本回执只关闭本轮四处写后与 TENPLEX 不写判断，不代其它来源、候选或整日报 §6。
