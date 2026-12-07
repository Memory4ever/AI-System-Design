# 08-29 · 首批独立证据复核

归档说明：此前 CLI 的过程记录，不是 Linnaeus 回执；验收以 [Linnaeus 直接读回](INDEPENDENT_READBACK_20261124.md) 的实查范围为准。

复核者：独立只读 Codex CLI（2026-11-24 BJT，首批证据进程，非报告作者或 Gibbs）。以下为作者转录其返回的检查意见，不是作者自签。该进程复读适用合同、当日 State、磁盘 [README](../../29/README.md)、[准入](INDEPENDENT_ENTRY_20261123.md)、9 份固定 v1 正文和版本记录；9 个 ID 及本地原榜 SHA 均与准入相符。HAP 和 Spotlight 图形资产未单独取回，图相关依据限正文、图注和可读表。无源码复现、Books 或日级验收；RLTR 与 Memory-R1 限良性聚合。

返回结论：**当前稿未通过，需局部修订**。9 项准入及深度不变；3 项核心表述通过、6 项有具体改动。如下是原稿发现，不预签修订稿。

| 固定 v1 | 独立判断 |
| --- | --- |
| [MultiPL-MoE](https://arxiv.org/html/2508.19268v1#S4) | 通过。Table 2 两路消融都会影响高、低资源组；GShard 与本模型虽同为 3.5B 激活参数，Qwen1.5-MoE 为 2.7B，不据共享数据或激活参数称训练 FLOPs 等同。 |
| [HAP](https://arxiv.org/html/2508.19373v1#S3) | 补 Fig. 8 两套输出长度：1.29× 是 8×A100、2048/128，1.57× 是 8×V100、2048/64，不能交叉归因给硬件；保留短输入长输出不超过 TP 和峰值归属冲突。Eq. 4 联合求解、INT4 备份代价及 Table I 非无损有效。 |
| [Functional Consistency](https://arxiv.org/html/2508.19558v1#S4) | §4.2 称 3:1，Table 6 合计 6203/2432，约 2.55:1；原程序家族是否隔离未知。Table 7 的 BGE-M3 与下游 HumanEval-Evl/xCodeEval 的 bge-en-icl 要分开。 |
| [Context-faithful Experts](https://arxiv.org/html/2508.19594v1#S3) | Fig. 3 是调路由后屏蔽相同数目的两类专家；CEFT 是后续微调。Table 3 的 OLMoE NQ-Swap EM：CEFT 90.5、FFT 88.3、ESFT 91.4，不能说逐项胜过 ESFT。可训练参数不等总工时。 |
| [RLTR](https://arxiv.org/html/2508.19598v1#S4) | 通过，仅良性聚合。Table 3 的 925 条人工标签支持该样本的评分一致性；端到端架构与评分均变，不证实独立过程可靠性、同预算收益或净验证成本。 |
| [Vision-SR1](https://arxiv.org/html/2508.19652v1#S3) | 7B 均分 58.8/57.4 是同 47K 数据的 Vision-R1 对照，保结构只去奖励的是 58.8/57.7；MM-Vet 的 LSR 可反升 7.0→8.0。Table 5 的 7B MATH-500 73.4→70.8，3B 65.2→68.6。只支持答题充分性，不签像素忠实度。 |
| [Spotlight Attention](https://arxiv.org/html/2508.19740v1#S4) | 通过。Table 1 PG19 首样本、同 top-2% 支持 trained linear LSH→trained MLP 的 IoU 0.18→0.34；B.5/B.6 受限消融，LongBench 候选预算不同。完整 KV 保留，单 A100 512K 微基准和八卡 8-token 吞吐边界正确。 |
| [Memory-R1](https://arxiv.org/html/2508.19828v1#S4) | 扩至 Tables 2–4 的 F1/B1 表文列序冲突。Table 3 单独选读的 GRPO Judge 是 52.87，正文引联合 62.74；Table 4 的一致 Judge 60.14→62.74 可用于良性选读消融。 |
| [Demonstration Selection](https://arxiv.org/html/2508.19999v1#S5) | §3 近似的是锚点模型输出；§4 才计算子集损失并取包含样例的随机子集均值评分，不是直接近似损失。Table 3 的 Coin-Flip 19.7× 是 FLOPs 比；Table 4 SST-2 下 GradRE 91.6 < GradFS 94.2，小代理误差不证排序或线上时延。 |

作者对以上六项的修订落在 README §4。修订稿是否通过须由新的独立读回确认。
