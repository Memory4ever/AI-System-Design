# 2023-04-06：两处 Books 实际写后复核

复核者：本轮主协调，非日报、拟稿或实际写入作者。两处通过，未签整日。

- [Ch23 网格到密集输出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)对照 [当窗发布版本的源码](https://api.github.com/repos/facebookresearch/segment-anything/contents/segment_anything/predictor.py?ref=b47d02d68c308672751be29742fcef02a86e2f02)的 `set_torch_image`、`mask_input`、`multimask_output` 和 `reset_image`。新增段落承接保空间对应的主干表示，再转入各种密集读出；只将图像编码摊销给多次提示，原低分辨率掩码是可选新条件，不是实测 IoU 或新观测。保重置和坐标身份、逐轮真实费用及独立验收，不需补模型无关正确性或跨任务承诺。
- [Ch76 多向量检索数据面](../../../../../books/part-07-agent/76-rag.md#多向量检索的数据面要避免搬运高精度向量)对照 [XTR 确版 §3、§5.2/Table 7](https://arxiv.org/html/2304.01982v1#S5.SS2)。共享的阈值来自同一查询 token 的全库第 `k'` 个返回匹配，不是文档内第 `k'` 个位置；27.7、37.4、22.6 保留各自评分器／估补口径。它改变候选已有匹配怎样被消费，不是后段 TileMaxSim 的全配对精确归约，也不救未入围文档或签端到端收益。

两个 source-family 各在唯一 owner 处，实际段落均留相邻职责和回退条件。相关写权释放。
