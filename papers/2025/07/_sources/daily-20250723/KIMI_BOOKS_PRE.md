# 07-23 · Kimi K2 权重交接写前提议

复用 [Gibbs 的原证与 owner 判断](TAIL_TRIAGE_20261123.md#kimi-k2-33--ch36-拟判断)，仅供独立 PRE，不算 Books 已写。唯一 owner 为 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 通信对象](../../../../../books/part-04-training-system/36-distributed-training.md#通信对象从无类型字节演进为有版本的训练状态)。位置在 WeightBridge 的实际限制/marker `SF-2026-ARXIV-2609-25442` 之后、NIXL loader replay 之前；既有 canonical 发送、接收布局与发布校验均不重写。本次证据固定 [首份 PDF](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/776a8c9afefa83429412a0f8fcea402f284bab6c/tech_report.pdf) §§3.3.1–3.3.3 和 Appendix G / Fig. 13。

> 即使两端分片布局与传输路线已确定，重叠搬运也要看通信路径是否真正独立。仍走全量广播时，可以按参数逐次发出、由接收端只装自己的分片，代价是传输量大于按目标分片直送。[Kimi K2 报告描述的共置 H800 路径](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/776a8c9afefa83429412a0f8fcea402f284bab6c/tech_report.pdf#page=32)中，主机到 GPU 的复制与 GPU 广播争用同一 PCIe 路径；作者因此先完成同步 H2D，再重叠广播与装载。应按实际链路、暂存及等待计完整换权时间，并与已验直送或显式同步比较；多一个流水阶段不一定缩短关键路径，搬完也不代表可以发布或恢复这版权重。 <!-- source-family:SF-2025-MOONSHOT-KIMI-K2 -->

书稿不采小于 30 秒的系统级比较，不补论文未说明的原子激活与重启，不由共置拓扑批准任意训练、设备或业务收益。

## 独立窄 PRE 回执

复核者：Gibbs，非本拟文作者。结论：**PASS，仅限上引当前一段。** 已复读两处实改、固定首份 PDF §§3.3.1–3.3.3 / Appendix G Fig. 13 与 Ch36 实际两侧：两端布局已确定，不等于相同；在报告描述的共置 H800 路径上，H2D 与广播争用共享 PCIe，故先同步 H2D，再重叠广播与装载。整套参数在中转 worker 间广播、推理端只装自己的分片，不等于每卡常驻完整模型。

唯一写入点为 `TRAIN-DISTRIBUTED-TRAINING` Ch36 中 `SF-2026-ARXIV-2609-25442` 之后、`SF-2026-PRIME-NIXL-LOADER-REPLAY` 之前，保留拟文唯一标记 `SF-2025-MOONSHOT-KIMI-K2`。不把此分支当成通用净速、原子发布或可恢复 checkpoint 的证据。本回执不代表 Books 已写、实际 POST 或整日通过；落盘后仍需实际独立 POST。
