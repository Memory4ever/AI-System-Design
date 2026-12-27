# 2023-06-07 具名漏项：实际 Books 写入及非写入者交接

实际写入者：Codex `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261`，2026-12-22 +08:00。主协调在本次会话对[首批五段](BOOKS_PRE_NAMED_MISSES.md)确版、更新稿和两侧正文给出独立 PRE PASS；对[后批三段](BOOKS_PRE_REMAINING_NAMED_MISSES.md)逐项缩定表述与位置后授权。此回执只记录授权范围内的实际写入与作者自查，**首批五段的[独立 POST](NAMED_BOOKS_REVIEW.md#首批精确写前与实际写后均通过)通过，写入范围已释放；后批三段的[实际 POST](NAMED_BOOKS_REVIEW.md#后批三项实际写后通过)也由非写入者通过，三处写入范围已释放。两批均不代日级 §6**。#1091 已有覆盖的无写入决定不变，不加 marker，不改 Ch66 的归因段。

| 条目 | 落盘位置、两侧与 exact source-family |
| --- | --- |
| #149 | [Ch62 学习式路由](../../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用)，AutoMix v2 后、Cache & Distil 前；`SF-2023-ARXIV-2306-02003`。入稿保留理想精确命中、等容量、零命中成本、静态分布与有限请求集，不授生产全局最优。 |
| #535 | [Ch21 路由条件与打分几何](../../../../../books/part-02-model/21-moe.md#路由条件与打分几何改变匹配依据)，ClusIR marker 后、关联 expert 的 `Router行` 前；`SF-2023-ARXIV-2306-02824`。共同硬置换和各树硬叶同时成立才签至多 `k`，不是恰 `k` 或软阶段保证。 |
| #57 | [Ch25 Next-observation generation](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#next-observation-generation)，`SF-2026-ARXIV-2611-19822` 后、不给定外部 action 前；`SF-2023-ARXIV-2306-01828`。前帧示踪与后帧共动不混，拥挤/模糊只是响应边界，不是环境动作。 |
| #938 | [Ch76 Reranking 与 Context Packing](../../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing)，LAIT marker 后、Retriever 优化前；`SF-2023-ARXIV-2301-10448`。主实验冻结 memory encoder、加载 passage 逐 token 表示及按 passage 拼问题，MQA 计时不混入主结果。 |
| #1019 | [Ch36 Training Memory Contract](../../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)，组合策略/OOM 段后、同一时刻活对象与缓存分配段前；`SF-2023-ARXIV-2303-14633`。4 对 8 A100 是逐步费用，扫描档位不签固定质量。 |
| #80 | [Ch66 Calibration 隐藏 Regime](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#calibration-必须寻找隐藏-regime)，`SF-2026-ARXIV-2604-22822` 后、CRG 论证起始段前；`SF-2023-ARXIV-2306-01879`。实际稿写「每张图都要各自选对字幕（Text Score）」，说明不含反向；写「不随图变的排序不能满足同组互换的严格条件」，不声称所有 text-only 变体都为零。 |
| #178 | [Ch24 终点偏好与逐步反馈](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标)，AdaSDE marker 后、Gaussian posterior 段前；`SF-2023-ARXIV-2306-02063`。实际稿限「强扩散在受测反例中会放大末段失配」，不把上界当普遍变坏；采用「有可核参考时定点做分段扰动，否则检验结果对各段的敏感性」。 |
| #295 | [Ch17 停止器的训练与部署边界](../../../../../books/part-02-model/17-transformer-layer.md#停止器需要训练与部署两份信息边界)，停止先验讨论及回退段后、深路径学习与部署停止分工段前；`SF-2023-ARXIV-2306-02307`。原授权稿保留不跨先前出口反传、深出口反退与经过层数代理。 |

作者实际读回：各 chapter 中对应段落和 exact marker 均恰好出现一次；六段逐字匹配草案，#80/#178 只收上述评审限定。逐文件撤去本轮单段后与写前快照 SHA-256 相同，未改两侧或章节其他文本。候选证据复核从[日报 §3](../../07/README.md#3-候选与判断)、[§4](../../07/README.md#4-证据与知识整合)、[两批榜位及明确排除](DISCOVERY.md#首批具名续稿)进入；不要重扫原榜或把写入自查当成通过。
