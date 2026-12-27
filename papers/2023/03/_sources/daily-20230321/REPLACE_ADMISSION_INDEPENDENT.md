# 2023-03-21 Daily：Replace 独立准入

复核者：当前对话主执行，非本日报作者。只查北京 2023-03-20 原榜已定点的八项；复用本窗直接父版相邻文件，核实际章节、表和与时间有关的边界。不是日级验收。

- **#328 [Temporal Attention v2](https://arxiv.org/html/2206.12126v2#S4.T6)**：入新增分支消融。原 v1 完整/去 DDR 已有，v2 新增去 SA、DA：Moving MNIST 的 19.8/23.2/22.4；对应去 DA FLOPs 15.96G 与全模型相同。TaxiBJ 换名不重算，FLOPs 不能代延时。
- **#335 [Treeformer v2](https://arxiv.org/html/2208.09015v2#S4.T4)**：入新增 wall time。TF-A 单独模块在 1024 长度 113/108 ms（方法/标准），4096 是 549/1830 ms；限定单线程 Xeon P-8136、batch 1、8 heads、宽 768 的刻度，不由理论复杂度或乘除数推出 GPU/整服务结论。
- **#359 [TabLLM v2](https://arxiv.org/html/2210.10723v2#S7.T11)**：只收普通 Bank/California 的多 prompt 表。五种提示的每个均值各由五 seed 得到，括号离散度跨 prompt，非同一 prompt 跨 seed；Bank 0.63 对均值 0.64，California 0.61 对 0.59。不要把重设提示当改变底座或覆盖其它任务；不采用医学切片。
- **#390 [RGBD2 v2](https://arxiv.org/html/2212.05993v2#S5.T3)**：入新的稀疏率×引导对照。5% 时引导 1→2，色彩 PSNR 14.6→14.5、mesh CD 1058→1562；50% mesh CD 100→87.2。尺度和条件可见量各是必要前提，不宣称普适 β 或三维真值。
- **#398 [Tune-A-Video v2](https://arxiv.org/html/2212.11565v2#S5.T1)**：收 v2 新的 CLIP/人评在相同问题上的差分。PnP→本法的文本 CLIP 27.56→27.58 与人类 23.57%/76.43% 二择偏好分账，时序一致性人评另问；140 prompts、42 原视频，不是 140 个独立真实轨迹。不下载素材或据此签通用动力学。
- **#452 [Erasing Concepts v2](https://arxiv.org/html/2303.07345v2#A4.T1)**：只收 App. D 的普通风格聚合测量新增切分，拟改变和意外改变的 LPIPS 是两群不同比较，其中 0.37/0.21 不是识别成功率；不采用其它内容、图片或操作方法，不能据距离非零或较小认证真正移除/无影响。
- **#375/#481 不收。** [DETRDistill v3](https://arxiv.org/html/2211.10156v3) 对 [v4](https://arxiv.org/html/2211.10156v4)，实际比较 145 个段、表行、图注及节标题的规范化文本均一致。[FateZero v1](https://arxiv.org/html/2303.09535v1) 对 [v2](https://arxiv.org/html/2303.09535v2)，同一方式 109 块一致。抽查主要表定位/对照，未见可重报的改动；不承诺比较无关附件或所有图像像素。
