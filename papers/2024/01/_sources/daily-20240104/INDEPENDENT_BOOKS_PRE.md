# 2024-01-04 Books 写前独立复核

复核者：主协调者（非日报作者、非本批两处正文写作者）。依据[首批准入](INDEPENDENT_FIRST.md)、[本日报 §4](../../04/README.md#4-证据与知识整合)和下面两份精确 v1。拟采用的长期机制加深至方法、受限结果和直接反证；不提高原评分，也不预签写后或整日结果。

- `MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)：[2401.01008v1 §3–5](https://arxiv.org/html/2401.01008v1#S3)明确缓存从 Q/K 得到的 attention map，复用步省去新 map 的生成；按 Attention 的定义，值读取仍用当前步 V，不能写成跳过该步或搬回旧 attention/block output。现有跨去噪步段落从旧 block residual 直接转向 predictor，缺少“保留当前步载荷、只借旧读取权重”这个选择。接在该段的替代对象分类中，不加论文目录。§5/Table 2 中 PHAST 与 13 步均弱于 20 步基线的 FID；相对原图轨迹的 PSNR 是另一指标。原工作分开量饱和每图时间和单图显存，有单图 map 驻留成本；不承诺减少显存、不把更短墙钟或原文晚复用启发写成普遍规律。接不上原配置、误差或费用不合时刷新 maps 或回到完整求值。
- `MODEL-LONG-CONTEXT` / [Ch22](../../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)：[2401.01325v1 §3.2/Fig.3](https://arxiv.org/html/2401.01325v1#S3.SS2)支持近邻原始相对距离、远端先分组并平移接缝，再在同一个 causal softmax 中竞争；不是内外两个已归一输出拼接，也不是删远 token。Ch13 的 LaMPE 已解释分段坐标校准，Ch22 此处已有位置和容量的界线，但未用两种位置精度说明保留同一读域时，近远共同的权重分配仍变了。限一段，连回原位置支持和完整 KV，而不复写 RoPE 推导。§4/Table 2 的同模型有限对照存在 Qasper 35.16→34.42，PG19 只用书的首句，v1 尚未报告 FlashAttention 实现的净收益。保相位、分组和边界参数的身份；不能称一般有效长度或服务容量增加。

允许按上述差额写入后再看实际 diff、正文邻接和报告 §3/§4 的采用边界。除这两项外未授权共享书稿写入。
