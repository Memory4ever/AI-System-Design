# 2023-06-07 Daily：#863／#906／#1052 版差独立复核

复核者：Codex 本会话（未撰写这三项的实际版本比较及处置）。**结论：#863、#906 的主稿判断通过，保「仅报告」；#1052 的不重收通过。** 不覆盖其他候选、Books 写入、全部来源或整日。

## 当窗身份

重新取 [2023-06-06 13:05:59Z 的官方 cs/new 回放](https://web.archive.org/web/20230606130559id_/https://arxiv.org/list/cs/new)，HTTP 200。1,183 个 ID 的「编号、Tab、ID、LF」SHA-256 为 `d8193471a6f2e979c7eb25e57d09132f1ecd974a0a112b9d73f76549511e93b0`。#863/#906/#1052 都在 Replace 段。以下用榜与版史绑定北京时间 06-06 的公告，不从印刷日期推首公开，不迁移父版，也不用未来版：

| 榜位 | 版史绑定 |
| --- | --- |
| #863 `2210.04183` | [官方版史](https://arxiv.org/abs/2210.04183)：v2 提交 2023-06-05 14:35:59Z，v3 提交 06-14；当窗公告为 v2，不是 v1 首发或 SIGIR 发表日。 |
| #906 `2211.17091` | [官方版史](https://arxiv.org/abs/2211.17091)：v3 提交在 04-26，v4 在 06-04 22:19:27Z；当窗为 v4 修订公告。 |
| #1052 `2304.13567` | [官方版史](https://arxiv.org/abs/2304.13567)：v2 提交 06-04 09:11:03Z，下一 v3 至 2024-04；此处只比 v1/v2。 |

## 证据与处置

- **#863 MAMO：通过，仅报告。** 两个确版 HTTP 200。[v1 §3](https://arxiv.org/html/2210.04183v1#S3)已经以无掩码 EMA 教师和显式视觉/文字恢复构成目标；[v1 Table 1](https://arxiv.org/html/2210.04183v1#S4.T1)与 [v2 Table 2](https://arxiv.org/html/2210.04183v2#S4.T2)的 MSCOCO 5k 微调文本检索 R@1 是 77.1→79.1，图像检索 R@1 则为 60.3→62.4，不混读。两版 §4.2 的 BERT-base/ViT-B/16 不变，30→40 epochs、batch 1536→2048、16→32 张 A100 同时变化；v2 增 VLMo、METER-Swin、MaskVLM 等对照，不是等算力消融。v1 Table 4 与 v2 Table 5 的 RefCOCO+ MAMO 行仍是 61.90/72.30/48.50。采用已报告结果和训练口径的修订，不归因于新目标，不为此重写 Ch23。
- **#906 Discriminator Guidance：通过，仅报告。** 实取并渲染 [v3 Figure 5 SVG](https://arxiv.org/html/2211.17091v3/precision_recall_imagenet_256.svg)与 [v4 Figure 5 SVG](https://arxiv.org/html/2211.17091v4/fid_recall_imagenet_256.svg)。同为 DiT-XL-G++，父版横轴 `w=0–5`、precision/recall 同轴；子版 `w=0–3`、Recall-10k 左轴与 FID-10k 右轴。图读 v4 中间点 FID 较低（约 `w=1.3`，FID 约 4.9），到 3 反升约 5.8，Recall-10k 仍升；不是简单重画，也不是通用最优阈值。[v3 Table 5](https://arxiv.org/html/2211.17091v3#S5.T5)与 [v4 Table 5](https://arxiv.org/html/2211.17091v4#S5.T5) 95 个归一化表格单元相同，DiT-XL/2-G++ 主表 FID 1.83、recall 0.64 都不改；不把 Figure 5 当主表，也不复收旧指标或新增性能。判别器训练与采样时的额外前/反向仍单列。
- **#1052 Token Position Bias：通过，不重收。** [v1](https://arxiv.org/html/2304.13567v1#S4)到 [v2](https://arxiv.org/html/2304.13567v2#S4)标题改变，但 §3／§4／§5 归一化可见文本分别相同，覆盖模型行、结果与结论；精确版 Figure 8、9 的原始 SVG 均 HTTP 200，逐对 SHA-256 相同，不靠资源名字判断。此证据只覆盖相关主文及两图，不宣称整份文件逐字未变，也不从 2024 版反向补新证据。

## 交接

供主协调回收至日报 §6，和[既有三项回执](INCREMENT_REVIEW.md)并列。APA v1／Tutel v2 的作者证据由本会话撰写，仍须另一位复核者；#912／#1143 是本会话已有作者侧排除，也不在这次独核范围。
