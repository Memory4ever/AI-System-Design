# FastServe Ch56 实际写后复核请求

收件：Popper，05-01～05-10 分片非作者。[独立 PRE](FASTSERVE_PRE_INDEPENDENT.md)之后主协调授权本日作者只写一段。实际插在 [Ch56 抢占与状态恢复](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)最后、Prefill 的 operator/Chunk 边界小节之前，以唯一 `SF-2023-ARXIV-2305-05920` 标记。

请独立读实际磁盘段落和前后段、对照 [v1 §4.1/算法 1](https://arxiv.org/pdf/2305.05920v1#page=5)，核首轮估计不等完整请求预测、耗尽量子用下一轮估计、等待晋升不授界，以及入队不改变 KV 恢复/执行粒度。在现有 2612.29477、Miriam、FaaSwap 两处旧 hunk 之外只应有这一段。请把实际通过/问题另写 `FASTSERVE_POST_INDEPENDENT.md`；本文件是作者的请求，不能代签 POST 或整日验收。
