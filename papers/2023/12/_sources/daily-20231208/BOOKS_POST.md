# 2023-12-08 Daily：Block Caching 独立写后复核

复核者：Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`，未写该 Books 段或本日报正文。只复核 [写前](BOOKS_PRE.md) 授权的 Block Caching 窄改动，不代 §6。

结论：通过

- 实读 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24：Cache 误差是沿生成轨迹演化的状态](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态) 工作树。目标 marker 唯一，实际 diff 在小节开头新增一段；上方逐属性 commitment 与后接 trajectory-consistent calibration 原段均保留。新段先将少走 solver 步、按层减少刷新、训练校正分开，承接后段继续讲误差如何沿自产历史累积；没有把保留时间表写成状态路径不变，也未重新归属缓存方法。
- 对照 [精确 v1 §§3.2–3.4](https://arxiv.org/html/2312.03209v1#S3) 和 [§4/Table 1](https://arxiv.org/html/2312.03209v1#S4.T1)：DPM/LDM-512、COCO 去人脸、单 A100/BF16/CFG 5。30 步无缓存 `17.21 FID / 1.46 img/s`，50 步仅缓存 `17.23 / 1.61`，50 步缓存加校正 `15.18 / 1.59`。段中“才”仅限这组三行，不能推广到同表 DDIM（其中只缓存也可测得更低 FID）；近似工作点并非严格同延迟，微小 FID 差也未被认作显著质量退步。未借用 EMU 人评或另一模型结果。
- 确认逐通道 scale/shift 依时间、其他权重冻结，教师用学生中间状态做对应监督而不是另滚原轨迹。段落明确计额外训练和缓存驻留，保少步采样与更密刷新作为退路。作者报告校正训练为 8×A100、15k iterations、12–48h；不作普遍提速、生产 SLO 或复现声明。其它书稿改动不在此次复核范围；`git diff --check` 通过，未动共享书稿、索引或日报 §6。
