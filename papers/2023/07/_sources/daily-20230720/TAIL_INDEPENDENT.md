# 2023-07-20 Daily 末批 7 项独立复核

非作者复核[当前 §3/§4](../../20/README.md)列出的七项；对照 `/tmp/asd-0720-primary.mZyyvE/tail-*.pdf` 的确版原件、同期榜和具名早源。七项均可保留，限下列证据范围。现稿需修 #469 的附录定位，并给 #19 补记较早工件、收窄首公开说法。未改报告、Books 或状态，不代整日报 §6。

## 日期与版本

2023-07-19 北京时间自然日。CS [00:37:50Z 原榜](https://web.archive.org/web/20230719003750id_/https://arxiv.org/list/cs/new)和 [02:12:01Z 复本](https://web.archive.org/web/20230719021201id_/https://arxiv.org/list/cs/new)中的七个锚、New/Replace 分组一致；[00:02:46Z 前榜](https://web.archive.org/web/20230719000246id_/https://arxiv.org/list/cs/new)仍属上一榜日。所审七项不在本窗 eess 复本；[stat 同期榜](https://web.archive.org/web/20230719154519id_/https://arxiv.org/list/stat/new) #49/#55 对应 CS #425/#469，不另计。用原榜和版本史结合归属，未用提交时间冒充公布。#425 v3 早在 07-13 14:19:05Z 提交，但当日 Replace 的 Theorem 17 勘误说明唯一对应 v3；以榜日归属该修订。

## 作者需回修

- **#19 新正文可留，首公开仅覆盖论文对照。** [7 月 17 日的作者 README](https://github.com/vividitytech/math_lm_rl/blob/8e929dba5af4c18d3bcd543212e584895f4eef42/README.md)已列 GSM8K 的 CE、CE+RL、CE+RL+operators；[同日早版绘图工件](https://github.com/vividitytech/math_lm_rl/blob/58838e23aab87b180beae5a258aee4990d9dbdda/draw.py)已有 20 轮序列。末轮三个原始计数为 86/105/110，按共同分母 1319 转成百分比约为 6.52/7.96/8.34，与论文 Table 1 的 6.40/8.11/8.42 不同，不能把工件当同表或独立重复。提交记录不能证明当时仓库可见性的精确时间；已取同期原榜与后续带论文链接的 [07-19 17:26:03Z README 提交](https://github.com/vividitytech/math_lm_rl/commit/73e087056e0ae4763a44f3b23363d97904927eeb)，未见更早正文。建议日期不改，在发现账或 §4 补早工件，保留本窗确版新增的书面比较。
- **#469 定位必须改：App. A → App. B（PDF pp. 8–9）。** [v1](https://arxiv.org/pdf/2305.07617v1#page=8)与 [v2](https://arxiv.org/pdf/2305.07617v2#page=9) 的 A 都是 Hinge loss。B 的 v2 最终 NPLL 梯度在两个条件概率项上分别补上「另一端观测值与所微分成本条目的值匹配」的指示函数；不匹配时该项导数为零，确属公式纠错。v2 p. 3 的 Definition 2 是另一改动：澄清 E-NPLL 的概率记号是仅对未遮掩邻接代价和取负后做 softmax，不是声称对被遮掩变量做精确边缘化。只收两处勘误，不重收实验或推断端到端增益。

## 逐项证据与处置

| 原榜、确版 | 独立证据与边界 | 决定 |
| --- | --- | --- |
| New #19 [2307.08767v1](https://arxiv.org/pdf/2307.08767v1#page=5) | §§2–4 与 Table 1：124M GPT-2、GSM8K、20 epoch；6.40/8.11/8.42%。新增控制对 CE+RL 的差值仅 +0.31 个百分点，无跨题型或跨模型证明。早工件见上。 | 保留 5，仅报告；补早工件 |
| New #89 [2307.08924v1](https://arxiv.org/pdf/2307.08924v1#page=4) | §4 同一自适应 sampler **联合**输入任务散度、熵近似、support/query 梯度不一致定义的难度；建议用「联合使用三种特征重加权」，避免现稿「分别」被读成三套策略。Table 1 不支持普遍偏好多样性。Table 4 的 miniImageNet→CUB/Places one-shot，Baseline++ 自适应 38.99/42.23，均匀 39.29/42.24；只说这两列均值未提高。 | 保留 6，仅报告 |
| New #176 [2307.09120v1](https://arxiv.org/pdf/2307.09120v1#page=6) | §§II–III 原 PLG-ViT [13] 已有并联块；本版贡献是轻量重排和 A/R 配置，不是该结构首创。Table IV 同一 NuScenes/FCOS3D 对照：R 为 24.4 mAP/33.1 NDS/214G，A 为 28.1/36.3/232G，ResNet50 为 26.0/31.7/312G。R 的 mAP 回落但 NDS 上升，不把较低 FLOPs 报为同质或线上时延。正式 [ITSC 会议](https://ieee-itsc.org/2023/2023.ieee-itsc.org/wp-content/uploads/2023/05/IEEE_ITSC_2023_CFP_vdef.pdf#page=1)在 9 月，不抢占 7 月原榜。 | 保留 6，仅报告 |
| New #229 [2307.09249v1](https://arxiv.org/pdf/2307.09249v1#page=9) | §4.1、§6.1–6.3 与 Table 4：模拟整格缺失，DS 数值 MAE scratch/finetune/GPT-3 为 .83/.61/.69；同数据集文本 BLEU 是另一列，GPT-3 也做了微调而非零样本。只收输入和预训练对照，不把结果归因于单一遮掩，不换入 v2 或推至自然缺失。 | 保留 5，仅报告 |
| Replace #384 [2206.07082v3](https://arxiv.org/pdf/2206.07082v3#page=12) | v2 与更早的 [COLT 正式版](https://proceedings.mlr.press/v195/lei23a/lei23a.pdf#page=12)已有主定理及另一人口梯度界的步数约束，未见新 Remark 5.9 所述限制及 one-pass 对照。v3 新明说此处稳定性分析取非平凡界需 T=o(n)，有放回不等于严格 one-pass，T>n 的改进仍是开放问题；不当作通用训练上限或新速率。 | 保留重要修订，仅报告 |
| Replace #425 [2212.13556v3](https://arxiv.org/pdf/2212.13556v3#page=46) | v2 与 [ALT 正式 PDF](https://proceedings.mlr.press/v201/haghifam23a/haghifam23a.pdf#page=46)的 App. E.1 仍用旧条件熵步骤。v3 App. E.1 p. 46 注 4 认定事件 E 不是证明中实际观察量的函数，不能将其加入条件而保留原等式；pp. 46–47 改用只凭实际观测的估计及错误概率界。Thm. 17 p. 15 的陈述未改。仅核随机凸优化设定下 GD 的泛化证明纠错，不取其他应用。 | 保留重要修订，仅报告 |
| Replace #469 [2305.07617v2](https://arxiv.org/pdf/2305.07617v2#page=9) | App. B 实改梯度，Definition 2 补概率记号的精确解释，详见上。只评公式和定义，不审应用。 | 保留重要修订，仅报告；附录定位待作者修 |

停止点：七项的目标榜锚、版本、关键对照和主要反证已读；无 Books 提案，不重扫宽榜，不代机构来源覆盖、整日排除或最终签字。
