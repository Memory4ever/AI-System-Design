# 2023-12-08：CCM 与 FRDiff 实际 Books 写后复核

复核者：本对话（未写下列两处书稿）。对照[独立写前](EVIDENCE_REVIEW_HANDOFF.md)重新读取确版原件及实际工作树。

结论：两项通过。仅验两处正文、紧邻段和章末 Review notes，不代整日 §6，也不覆盖同一写前记录中的另外两篇。

## CCM｜Ch22

- 实际落点为 `MODEL-LONG-CONTEXT` [将原文改为压缩表示：先完成信息交接](../../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)。之前的段落分开 chunk 内的原文和跨 chunk 摘要，要求避免交接盲区；新增段说明由 `COMP` 写入与怎样保存记忆；下一段再分请求前已知文档的离线制备与在线历史的写入时机。未把这份训练过的压缩支路当成前后方法共享的算法或无损保证。
- [v1 §3.1/式 (1)–(4)、Figs. 3–5](https://arxiv.org/html/2312.03414v1#S3.SS1) 支持 `COMP` 从本块和前次记忆取信息、留下各层 KV，条件 LoRA 只在 `COMP` 激活，但读取相同权重不等读取相同状态。主实验的 merge 使用累计算术平均；concat 能读到分块槽，merge 不保有逐块读入口。T3 的 5.3/24.4/69.9 样本/s 对应 A100 PCIe 80GB 的 60/300/950 最大 batch；实际正文不移植倍率为同批延迟、无损读出或全任务保证，保额外训练、写入与原文回读。
- 正文 `SF-2023-ARXIV-2312-03414` 标记全 Books 唯一。该章 [Review notes](../../../../../books/part-02-model/22-long-context.md#review-notes) 的同 ID 条目指向 v1 和 12-08 日报，采用范围与正文一致，注明未复现。

## FRDiff｜Ch24

- 实际落点为 `MULTIMODAL-GENERATIVE-PARADIGMS` [Cache 误差是沿生成轨迹演化的状态](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)。之前的 Block Caching 仍保原时间表，只改块刷新并单列校正；新增段分开整份旧预测与基于缓存重算，再区分系数和真实跳算；下一段转向已有修正怎样改变后续轨迹。没有覆盖前一条独立回执。
- 重取 [v1 PDF](https://arxiv.org/pdf/2312.03517v1)（18 页），实际渲染第 5 页 Fig. 7，核式 (1)–(3) 与第 11 页附录 A/B、Alg. 1。非锚点的 FR 分支只有权重为零才能不算，锚点仍需完整刷新；小非零系数不是跳算。附录 A 在同一固定预测量下合并指定 DDIM 更新，不能替状态相关新预测或其它 solver 做等价证明。Fig. 7 的纹理/颜色反侧只限 CelebA-HQ 所示工作点；书稿不搬跨图倍率，保特征驻留、画质回归和保守刷新路径。
- 正文 `SF-2023-ARXIV-2312-03517` 标记全 Books 唯一。该章 [Review notes](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#review-notes) 的同 ID 条目指向 v1 PDF、附录和 12-08 日报，未宣称通用等价、加速或复现。

仅新增本回执，未改 Books、日报正文、共享索引或 §6。
