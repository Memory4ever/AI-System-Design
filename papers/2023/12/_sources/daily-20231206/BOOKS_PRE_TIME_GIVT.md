# 2023-12-06 TimeChat 与 GIVT 独立证据及写前核验

复核方：主对话（非日报作者）。本回执基于同一份日报的首批准入校准，限以下两项；不替代实际写后与整日 §6。

- [TimeChat exact v1 §§3.1.2–3.1.4、4.1、4.5–4.7，Figs. 2/6、T3/4](https://arxiv.org/html/2312.02051v1#S3.SS1.SSS2)：图像 Q-Former 抽帧表示时读取该帧的时间描述，第二个 Q-Former 的局部窗口不再接收时间描述，每窗口产生 `N_V` 个视觉 token。固定窗口与 stride `S` 时，数量近似 `(T/S)N_V`，随帧数增长；固定的是压缩比例而非上下文总量。T3/YouCook2 去滑窗时视觉 token 96→32，F1 19.5→16.5；去时间条件后正文和表注称 F1 少 2.3，但表内绝对值 19.5 与 14.2 不支持这一差值，且 14.2 也出现在 T4 的 Video-LLaMA，不能自行裁定哪项排版有误。不能把去滑窗的工作点当成同 token 预算对照，也不能从离线视频断言流式因果资格。报告应注明原文冲突，不确定的分量不用于 Books。
- [GIVT exact v1 §§3.1–3.3、4.1，T1/4、Fig. 4](https://arxiv.org/html/2312.02116v1#S3)：没有 VQ 码本，Transformer 预测连续 latent 的条件密度；训练可依因果前缀或双向可见的未掩码位置，顺序与密度族分别设定。T1 CA 256 个 cached steps、无引导 FID 12.6431，改方差温度并用 DB-CFG 为 4.2914；16 轮 GIVT MaskGIT 为 5.5739，离散 MaskGIT 的同表有 4.509。不能从它们单独归因码本删除或把 round 与每轮算量等同。提高混合容量在近 Gaussian latent 上未得到明确收益，全协方差小幅改善同时增加引导困难。

**唯一 owner 与落点。** `MULTIMODAL-REPRESENTATION` [Ch23 时间状态](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态)，现有「若一段视觉 token 与动作 token 相差 200 ms」之后、「时间对齐正确也不代表模型知道两个操作能否交换」之前补一个段落。该位置已定义采集/到达/交付，不重定义时钟，只补压缩早晚和每窗 budget。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 自产历史](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#真实前缀训练为何仍会遇到自产历史)，现有「链式损失规定的是在什么条件下预测目标」之后、进入 Ch23 codec 合同与自产前缀之前补一个段落，只补 categorical 与连续 density 不由生成顺序决定，不重讲 Ch23 重构、Ch24 后续完整 RAE 路径。
