# 2023-03-31 Daily：相邻版本独立准入

复核角色：当前对话主执行，非当日报告作者。窗口仅北京 2023-03-30。对同期 Replace 位置与确版 PDF 的必要方法、表和附件做对照。这是准入回执，不是终审。

| 位置 | 相邻版本实差及处置 |
| --- | --- |
| #368 | [SmallCap v1](https://arxiv.org/pdf/2209.15323v1) 已有检索与 cross-attention 维度机制；[v2 Table 6](https://arxiv.org/pdf/2209.15323v2#page=7) 新增冻结读者置换的可比切片。`d=16`，同为约 7M 训练参数的 GPT2-Base / OPT-125M 的 COCO test CIDEr 为 119.7 / 122.0；不同冻结底座、token 化和预训不可当成控制变量。仅收新比较。 |
| #369 | [HARE v1](https://arxiv.org/pdf/2209.15469v1) 主实验及查询迭代已在；[v2 Appendix A.1](https://arxiv.org/pdf/2209.15469v2#page=14) 新增子系统分段秒数。作者加总所得 0.51 是一次 MonoT5 对 BM25 top-1000 重排，与 HARE 的 BM25、GTR、重排加四轮之比；排除全库索引，非 P99、线上并发或同质量实测。仅收新计量。 |
| #377 | [Asyrp v1](https://arxiv.org/pdf/2210.10960v1) 已给编辑间隔敏感性和经验 LPIPS=.33；[v2 §G / Fig. 22、§N.1](https://arxiv.org/pdf/2210.10960v2#page=32) 新增阈值消融及 ImageNet 同类橙子潜变量不统一的定性反例。作者按更相似图像取方向，不是给出通用按类划区规则或保存率。仅收新边界，不取图像实例。 |
| #420 | [CLIP Bind v1](https://arxiv.org/pdf/2212.10537v1) 已作准确率分组；[v2 §5 Tables 2/4/6](https://arxiv.org/pdf/2212.10537v2#page=5) 新拆错误组成，如单物颜色 generalization 的 CLIP 错例内属性/名词/两者为 83.47% / 14.87% / 1.65%。微调必须分别比较总准确率和条件错误构成，不拿后者作无条件准确率。仅收新读数。 |
| #496 | [Diffusion Classifier v1](https://arxiv.org/pdf/2303.16203v1#page=6) 同一方法九组表有 MNIST（方法 17.4；用目标数据训练分类器的扩散特征 98.1）和 CLIP ViT-L/14；[v2 Table 1](https://arxiv.org/pdf/2303.16203v2#page=6) 删除该列，以 CLIP ResNet-50 作一行比较且 ObjectNet 方法值 38.56 改 38.3。仅收为影响采用判断的口径修订；不重报原机制、不改变原日报的 v1 归属。 |
| #418/#422/#485 | [Self-Verification v1](https://arxiv.org/pdf/2212.09561v1) 与 [v2](https://arxiv.org/pdf/2212.09561v2) 提取全文文本仅首页版本/日期行不同；[低精度搜索 v2](https://arxiv.org/pdf/2212.10878v2) 和 [v3](https://arxiv.org/pdf/2212.10878v3) 的 Table 1 W2A2 对照和 §5.1 两个 warm-up/search 预算均旧有；[HOICLIP v1](https://arxiv.org/pdf/2303.15786v1) 与 [v2](https://arxiv.org/pdf/2303.15786v2) 的局部特征式和 Table 10 分量/消融均旧有。均不因排版、会名、措词或页码变化重报。 |
