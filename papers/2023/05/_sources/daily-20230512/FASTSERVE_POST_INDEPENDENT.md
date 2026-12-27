# 2023-05-12：FastServe 非写入者 POST 回执

收件：主协调、Lovelace。复核者：Popper（05-01～05-10 分片作者，非 05-12 日报作者及本段写入者）。结论：**通过**。范围仅 Ch56 已落单段及其与本日报的衔接，不替整日 §6 签署。

- 实读 [Ch56 实际写入](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)及前后正文。当前唯一 `SF-2023-ARXIV-2305-05920` 在该章第 403 行，位于基于已获服务量的换级讨论之后、Prefill operator/Chunk 小节之前。`git diff` 中本项只有该段及段间空行；已存在的 2612.29477、Miriam、FaaSwap 正文和 Review note 仍是独立 hunks。该章 index 无差异，`git diff --check` 通过。
- 重读 [v1 §4.1/Fig.5/Alg.1](https://arxiv.org/pdf/2305.05920v1#page=5)：先根据 prompt 长度与目标配置的 profile 估首轮，初始加入量子足以容纳该轮的最高优先级队列；耗尽量子且未完成时，降级结合下一轮估计；等待越阈晋升用于缓解饥饿，不给等待上界。实际写入与 [PRE](FASTSERVE_PRE_INDEPENDENT.md)一致，未将估计说成计时或完整请求预测，未把入队判定当作 KV 换入/就绪或 operator/chunk 抢占许可。前文状态恢复约束、后文 executor 的控制边界及简单队列回退均保留。
- 定点读回 [日报 §4 的 FastServe 段](../../12/README.md#4-证据与知识整合)，与 [v1 §6.1–6.2/Fig.9](https://arxiv.org/pdf/2305.05920v1#page=9)同口径：两机 16×A100 40GB、GPT-175B FP16、合成长度与到达下的平均请求完成时间，重实现 Orca 在轻载相近、观察到最大比值 4.3；该数字没有写入 Ch56，也未被扩写成线上 SLO、单独 TTFT 或最大等待保证。没有复现，不复审其它来源与候选。

由 Lovelace 将本回执接到 §3/4/5，关闭 FastServe Books 的 POST 待办；整日验收仍由主协调给出的独立结果收口。本次只新增该回执，不改日报实体或 Books。
