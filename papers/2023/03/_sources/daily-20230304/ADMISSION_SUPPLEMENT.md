# 2023-03-04 Daily：两项补检独立准入

复核者：本对话协调者（非本日报作者）。北京时间 03-03；用[同日实际原榜](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)核 New #66 与 #111，和[首批准入](ADMISSION_COORDINATOR.md)是同一窗口，不凭后发博客改材料日期。

- [ParaFormer v1 §IV-D/Tables 3、5、7](https://arxiv.org/html/2303.00941v1#Sx4.SSx4)继续，限图像匹配中**预 Softmax**两向打分矩阵的一向复用，不能说真正两个投影族天然互为转置或归一化权重可直接转置。Table 5 用同模块的共享与非共享对照；Table 7 的混合变更不作单项延迟归因。改变精确注意力的选择须核损失目标和下游误配，不从图像匹配写成普适 LLM kernel。
- [Google USM v1 §§2.2–2.5、4.1–4.3、5.4](https://arxiv.org/html/2303.01037v1#S2)继续。无标签语音 BEST-RQ、MOST 对齐和分块注意是不同改动，2% adapter 和按 batch 输入任务加载是作者实现边界，不当所有服务的开销结论。原 YouTube 的 Whisper 比较限预选后 18 语言，FLEURS 的有域内量/无域内量另算，分块和 CTC/LAS 结果不互换；不能从标注少推总训练费小。Google 官方博客明确在北京时间 03-07，非本窗新条目，不用它给 v1 加证。

仅准入和局部必要原件。最终评分、Books 决定、§4 作者证据与整日独立验收另行回读。
