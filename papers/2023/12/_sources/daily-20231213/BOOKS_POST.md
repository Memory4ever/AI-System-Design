# 2023-12-13 三项独立 Books 写后核验

复核者：Codex（未写 12-13 日报正文或三处目标段）。消费 [PRE](BOOKS_PRE.md)，只核实际保存段、相邻文字和支持其判断的确版位置。不重做完整论文审阅，不代 §6。

结论：通过

- **Apparate，`INFER-SCHEDULING` [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#tp-degreepd-split-与-deadline-risk-是联合控制面)。** 实际新增段在边缘多模型调度后、DP↔TP 转换前，两者原文未改；`SF-2023-ARXIV-2312-05385` 唯一。与 [v1 §3、§3.2](https://arxiv.org/html/2312.05385v1#S3.SS2) 一致：先交浅层结果但当前输入继续到末层，末层是同请求一致性参照而非外部标签；回包钟不等资源释放钟。新增段保额外早出头和监控费用，也保不能接受不一致或要求真正节省算力时的退路，未把分类分支外推为生成式提前停止。
- **Pensieve，`INFER-KV-CACHE` [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload)。** 实际段置于 transfer/recompute 取舍与统一内存/磁盘前例之间，邻接未改；`SF-2023-ARXIV-2312-05516` 唯一。按 [v1 §§4.3–4.4.1](https://arxiv.org/html/2312.05516v1#S4.SS4)，要点是回迁后沿 slot 映射读散置历史，省中间连续化拷贝；同请求多个新 query 位置，不是多个 attention 头共用 KV 的 MQA。章内保每层数据就绪、缺失历史重算和原因果可见性，不抄正文有歧义的因果方向句，也不假定原文验证了输出质量。低负荷 GPU-only 可接近，未引用通用延迟倍数。Ch45 同文件其它 SparQ/EE-LLM 改动不属此 POST。
- **ReST-EM，`TRAIN-SFT` [Ch29](../../../../../books/part-04-training-system/29-sft.md#demonstration-schedule-也是-objective-的一部分)。** 实际段在既有样本调度说明与下一组分步信息示教正文之间，未改邻接段或其标记；`SF-2023-ARXIV-2312-06585` 唯一。[v1 §3 Generate/Improve、§5.1](https://arxiv.org/html/2312.06585v1#S3)支持当前 policy 采样与始终从预训练权重重做本轮 SFT 是两个状态；通过样本为二元验证结果，APPS/HumanEval 后续反退，不能由此承诺单调或一般在线 RL 等价。未照录原文符号不一致处，保数据/检查/重训成本、留出停止门与回退旧版本。

三个目标段及相邻工作树已实读；目标文件 `git diff --check` 无输出。未更改 Books、共享游标或日报验收状态。
