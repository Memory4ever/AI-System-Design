# 08-19 · 三项后批准入后的独立 Evidence 读回

复核人 Popper。仅复核 2025-08-18 BJT 的 [实际日报 §3／§4](../../19/README.md#3-候选与判断) 已落盘的 BeyondWeb、EMLIO、EVCtrl。复用[同日榜位与准入](INDEPENDENT_TAIL_20261123.md)，实际对读固定 v1 必要段、关键表与 Books owner 正文。不复跑其他已签项目，不签 DAY。

## BeyondWeb · 通过，仅报告

[v1 §3，Table 1](https://arxiv.org/html/2508.10975v1#S3.T1) 与 [§4.1–4.2](https://arxiv.org/html/2508.10975v1#S4.SS1)支持主稿的两个分母。§3 的合成比较臂是 60% RPJ＋40% 合成，RPJ 自身是纯网页的参照；Cosmopedia-v2 规模不足处重复。§3 报 8B 的 BeyondWeb 曲线约在 23.2B／66.2B **训练 tokens** 到达 8B 的 RPJ／Nemotron-Synth 各 180B 表现，不是绝对耗时、I/O 或含生成语料的总费用。Table 1 的 **3B BeyondWeb 60.8** 是 180B tokens 的另一行；同预算 8B 的 Cosmopedia 为 58.6、Nemotron-Synth 为 61.1、BeyondWeb 为 63.7。不能把 60.8 移到 8B 曲线，也不能从超过 8B Cosmopedia 写成超过所有 8B 对照。§4 的 1B/20B 消融是另一配置：复用 10B 网页两遍、简单总结、BeyondWeb 的 45.5／46.7／50.4 按这组协议读，不证明任一改写因素独立因果。主稿未混人口，也没有把同日作者博客计第二家族。

**Books：** TRAIN-DATA [Ch27 的重复与真实新信息分责](../../../../../books/part-04-training-system/27-data.md#L53)与[合成配方及 lineage/真实回归](../../../../../books/part-04-training-system/27-data.md#L327)承载原原则。BeyondWeb 新增的是局部比较与达到目标的 token 证据；规模、教师、配比和重写成本未提供足以替换这个原则的统一决策。实际「仅报告」合适，无需书稿。

## EMLIO · 通过，仅报告

[v1 §3](https://arxiv.org/html/2508.11035v1#S3)、[§4 架构](https://arxiv.org/html/2508.11035v1#S4.SS1)、[§5.1 Fig. 9 与邻近消融](https://arxiv.org/html/2508.11035v1#S5.SS1)支持存储端预成批、异步交付、客户端预处理及训练的分账。10 GB ImageNet、VGG-19，0.1 ms RTT 的每 epoch DALI 142.6 s、EMLIO 141.1 s；10 ms 行为 660.9 s 和 140.0 s，是注入延迟下的同视觉台架，不是 WAN 结果。§5.1 的“集中远端仓”下，DALI 是 NFSv4 基线，EMLIO 用自己的预成批 push；主稿的“NFSv4 组”只应理解为这个对照场景，不宜写成两个 loader 使用同一数据通道。2 MB 合成记录的单流在短 RTT 反慢；增加并发是变更配置。CPU/DRAM/GPU 以采样窗口分账，不代网卡、全机插座、完整训练到同质量的电量；未测 LLM 数据面。原稿的限定成立，建议把“NFSv4 组”写成“集中存储组，DALI 为 NFSv4 基线”以去歧义。

**Books：** TRAIN-DATA [Ch27 输入流水的吞吐与顺序](../../../../../books/part-04-training-system/27-data.md#L2055)已分离异步准备、邻接负载和样本交付，并要求搬运/等待计费。EMLIO 的受测能耗交叉点是报告证据，不能替换当前输入流水约束或规定 LLM 的远端摆放。实际「仅报告」合适，无需书稿。

## EVCtrl · 通过，仅报告

[固定 v1 §§3.2–3.3](https://arxiv.org/html/2508.10963v1#S3.SS2)是 ControlNet 支路的局部刷新与跨步特征复用，保留关键步完整计算，不等 sampler 减步。[§4 Table 3](https://arxiv.org/html/2508.10963v1#S4.T3)完整组 **39.2 s／0.81 SSIM／0.15 LPIPS**，仅时间 DSS **35.8 s／0.66／0.27**；这是条件视频消融，不是加了分支反而更快，也不等对未缓存全模型的无损证明。[Table 1](https://arxiv.org/html/2508.10963v1#S3.T1)的 CogVideoX 480p、6 s、48 帧与 Flux 图像、Table 2 的 Wan 视频分开，受测 GPU 为 A800 80 GB。原稿未采摘要倍率；不从近似参考指标推整图语义保真，profile、缓存驻留和恢复原支路均保留为实际约束。

**Books：** MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 条件与历史缓存责任](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1096)已有“条件支路缓存同样会退化”的反侧，[单次求值与采样轨迹](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3124)已有费用与计算对象分账。EVCtrl 给特定支路策略的质量—时延点，不提供普适刷新阈值，也不需追加章内通用机制。实际「仅报告」通过。

三项 Evidence 与仅报告判断已核；#66 及其余具名尾项仍待独立收口，DAY 未签。不改日报、Books、索引或 State。
