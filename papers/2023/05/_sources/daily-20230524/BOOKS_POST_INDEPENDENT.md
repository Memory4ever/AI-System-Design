# 2023-05-24 两项 Books 写后独立复核

复核者：主协调（未写两处书稿）
结论：两项实际写入通过，不代整日报复核。

- [Ch28 Dropout Schedule](../../../../../books/part-04-training-system/28-pretraining.md#dropout-schedule-也是-training-state)：实际标记 `SF-2023-ARXIV-2305-13230` 唯一，在原前强后弱及其限制之后、样本相关扰动之前。核 [v1 §4/Figs. 10–11](https://arxiv.org/html/2305.13230v1#S4)：Large 对照是限制唯一数据的重复训练、先关后开与从起点开比较；XL 是固定率，不误称验证延后。保断点、重复次数、固定率与无 dropout，未把观察改成通用触发。
- [Ch23 表示生产者](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)：实际标记 `SF-2023-ARXIV-2305-12223` 唯一，确在 Web-DINO 前项之后、数据配对后项之前。[v1 Table 1](https://arxiv.org/html/2305.12223v1#S2.T1)的 52.2→47.7、42.5→45.5 同 CLIP ViT-B 的两类任务及两个更新协议，保具体人口。§3.2 未掩码 patch 蒸馏和后续冻结仅为另一路径，不被混作同变量。保分项回归、不从冻结推无损；无需在其它章重复。
