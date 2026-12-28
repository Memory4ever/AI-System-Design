# W04 周一 · W02、W03 原件核对

2026-12-28 核对了仓库里的学习记录、实验目录和面试首答。W02、W03 的实际工时和机器等待时间均未知。两周的共同缺口是 [01A](../../labs/01-learning-from-data/README.md) 尚缺实测，后续 Decoder 和 KV 实验还没有可重载的参照。

## W02 · 学习、梯度与 GPU

- [00A 同机复跑](../../labs/00-experiment-contract/cpu-baseline/clean-reproduction-2026-12-09/verification.txt)三组 seed 共 12 次，固定和换序输入均为 4/4，可复用[验收回执](../../labs/00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)。
- [Ch4 口述](2026-12-24-ch4-training-review.md)已到 L2，独立单步推导待补。[进度表](../progress.yaml)中 Ch5–13 未评。W04 验 Ch5–10，W05 验 Ch11–13 的输入表示链。
- [01A 预案](../../labs/01-learning-from-data/PREFLIGHT-2026-12-24.md)已有两套合成样本、切分和手算参考，证据为 E0。W04 先独立预测，再对齐 CPU autograd，注入错误归约并恢复重放。另用泛化样本重载分类器，只翻转捷径特征，保留逐条配对结果。
- [I02](../../interview/CHECKLIST.md#i02-gpu-与-cuda-基础) 缺可复读的目标 GPU 时间线和带宽对照。W04 核环境记录，缺失的实测随 W08–09 引擎实验补。CPU 实验可先做。

2026-12-28 本机预检通过。用 `/opt/homebrew/bin/python3.11 -IB` 启动 Python 3.11.18 和 PyTorch 2.13.0，CPU float64 标量在 3 处对平方函数反向求导得到 6。该检查只确认运行环境可用，01A 的两组实验仍待执行。

## W03 · Decoder、KV 与 MoE

| 核对项 | 已有材料与缺口 | 按[执行日历](../STUDY_PLAN.md#执行日历)补验 |
| --- | --- | --- |
| Ch14–22、[I03](../../interview/CHECKLIST.md#i03-模型机制与-runtime-state) | 章节未评。未找到 1500 入、50 出的上下文服务首答、KV 预算与追问记录 | W05 核 Ch14–18 和 I03，W06 核 Ch19–22 |
| [02A](../../labs/02-token-to-transformer/README.md) | [GDN 旧实验](../../labs/02-token-to-transformer/runs/2026-09-03-gdn-gdn2/reports/2026-09-03-reference.md)可借鉴前向递推对照方法。缺 Decoder 权重、词表、输入、掩码和逐层参考 | 01A 通过后有余量再启动，W05 验收重载与对齐 |
| [03A](../../labs/03-autoregressive-runtime/README.md) | 缺全重算与缓存逐步对照、采样和停止重放 | W05 接 02A 的同一份参照 |
| [04A](../../labs/04-conditional-capacity/README.md) | 缺固定双路路由、容量溢出、错误回填和恢复记录 | W12–13 核对分组输出与梯度 |

## 今天继续

按[周一安排](../STUDY_PLAN.md#每日安排)闭卷讲 Ch1–3，重点补 Ch2 的三处共存边界和 Ch3 的节点归属。仓库里有 [Top K 口述记录](../../interview/week-01/2026-12-24-top-k-design-review.md)，未找到 LRU 的独立限时代码和测试。若无其他原件，独立做一道 35 分钟新题，计入 W04 的四题。
