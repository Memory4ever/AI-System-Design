# 2023-12-15 SwitchHead 独立写后核验

复核者：Codex（未写该书稿段落或本日报正文）。仅复核 [PRE](BOOKS_PRE_SWITCHHEAD.md) 授权的实际写入，不重做[论文证据](EVIDENCE_PERFORMANCE_THREE.md)，不代日报 §6。

结论：通过

- `MODEL-MULTI-HEAD-ATTENTION` [Ch15 实际相邻小节](../../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子)工作树有唯一 `SF-2023-ARXIV-2312-07987` 标记。实际目标文件 diff 只新增一段置于 GTA 后、CHAI 前，两侧文字、引用与原约束未改。
- 新段按 [精确 v1 §2.2](https://arxiv.org/html/2312.07987v1#S2.SS2) 的主配置表述：每个保留 head 有自己固定的一对 Q/K 投影及单张评分图，不是所有 heads 共享 Q/K；按源 token 的 V 路由与按目标 token 的 O 路由各在正确一侧。与上一段 GTA 的共享评分、公共值 latent 和读出后 gate 有区分，与下一段 CHAI 的既有 checkpoint 请求内近似也有区分，不将训练式投影专家化写成无损运行时转换。
- 段落不将内容选择当位置选择，不删掉现存 dense head 的二次项；保参数匹配的质量反退、路由和布局费用、原 MHA/GQA 退路。未写推理倍率或普遍提速。`git diff --check -- books/part-02-model/15-multi-head-attention.md` 无输出。没有修改 Books、索引、Learning State 或日报验收状态。
