# 2023-05-27：ParaDiGMS Books 写前独立复核

复核者：本轮主协调，非提案/日报/拟写章稿者。[精确 v1](https://arxiv.org/pdf/2305.16317v1#page=5) §§3–3.1 与 Fig.3/Alg.1、§4.2.1/Fig.4/Table 4 当次读回；同时定位 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#scheduling并行机会也需要被分配) 的所有者 `MULTIMODAL-GENERATIVE-PARADIGMS`、前节 StreamDiffusion 多请求与后继预算。未见同源或同一单样本扩散跨去噪 step 并行近似机制。仅此处窄范围 PRE 通过，需真实写后另复核。

- 多请求合批的每个样本仍等各自前步。ParaDiGMS 在同一条轨迹内先列未来状态草案，用上一轮状态并行求多时点的更新量，按顺序前缀和重建并仅推进通过误差门的前缀；随机噪声可预采样的假设有边界。保持原采样步格点不等每步独立，有限容差不等精确恢复原分布，论文的 TV 命题有额外收敛率假设。
- Table 4 是 Stable Diffusion v2、COCO2017 随机 1,000 captions、768×768（同节/Fig.4）、模型求值 1,000→2,040，44 轮并行，A100 上 50.0→16.2s；容差 0.1、CFG 7.5、同 CLIP 32.1 仅限这个质量代理。Fig.4 显示 batch 80 跨八卡的 >3×，不当等资源或把八卡写成 Table 4 明示列。LSUN 像素域/FID 是另一比较，不能混同。
- 写在 `Scheduling` 开头后、预算清单前，用暂不改变采样步下单样本串行代价串到 window、重复计算、尾延迟、跨卡和显存/吞吐机会成本；保独立请求合批、减少步数和原串行回退。不展开无关任务、复现或替任何图像质量保证。只允许这一小段，保留相邻论证。
