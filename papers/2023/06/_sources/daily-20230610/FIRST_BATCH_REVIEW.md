# 2023-06-10 Daily：首批四项独立回执

复核者：Codex 本会话（非主稿及来源账本作者）

结论：首批四项准入与已写证据通过，保留下述限制；**不签整日**。只写本回执，保留候选日期和主稿状态。

北京时间 2023-06-09 自然日为 UTC `[2023-06-08T16:00:00Z,2023-06-09T16:00:00Z)`。独立取[00:33:46Z](https://web.archive.org/web/20230609003346id_/https://arxiv.org/list/cs/new)、[01:02:09Z](https://web.archive.org/web/20230609010209id_/https://arxiv.org/list/cs/new)、[15:18:16Z](https://web.archive.org/web/20230609151816id_/https://arxiv.org/list/cs/new)，编号、Tab、摘要 ID、末尾 LF 拼接的哈希均为 `dd2ec942e8cc6dce92934a7a275d0347239f3d4190f2a0654cce1216d7dfe2e3`，均 634 个不同 ID。以下四项均在 New 段，不以投稿日或代码仓创建日判首公开。

| 榜位和精确版 | 独立证据及处置 |
| --- | --- |
| #290 [MusicGen v1](https://arxiv.org/html/2306.05284v1#S2.SS2) | §2.2 式 (7) 和 §2.4 验证同帧低编号码本更早生成，同一步并行的是不同时间帧；不是全串行的等价重排。§4.3 表 3 四码本、30 秒对照：Delay / Flattening / Parallel 为 1500 / 6000 / 1500 步、FAD(VGG) 0.96 / 0.86 / 2.58。Delay 与全展开的总体听评分接近，但不是每项指标相同，也不作墙钟、普适最优或立体声结论。Ch24 已有同一位置局部 head 先后预测，跨帧交错可能是独立差额；本回执不授写前或写入。 |
| #19 [Organic Feedback v1](https://arxiv.org/html/2306.04707v1#S5) | §§4–5 分开原始稀疏反馈、分类器打标及正负训练目标。表 5 首轮 3B 对照为打分器 83.3→90.4%、Bot Gold F1 16.52→17.48；后者是与专家参考回复的重合，不是独立真人偏好。原始点赞/踩只用未显著改善；文段与表对第二轮打分器数值不同，不采该行。只报告，不推通用奖励设计。 |
| #296 [ToolAlpaca v1](https://arxiv.org/html/2306.05301v1#S5) | §§3–4 的模拟执行与真实文档输入不能互认。§5 的 100 条、10 个未见工具仍来自同一模拟框架；表 4 的 Vicuna-13B Overall 32→80，但表 3 的虚构输入错误 7→10。Overall 要先通过 Procedure；结果不授真实 API 状态、回执或权限。保留仅报告。 |
| #15 [Exposing flaws v1](https://arxiv.org/html/2306.04675v1#S4.SS2) | §3、图 2、表 1 和 §4.2 图 4 支持按评估器表征和域解释排名。人评是单图真假二选一，不测记忆、多样性或普适偏好；FFHQ 表 1 的 GAN、扩散和 Transformer 未达显著差异，不是等效证据。不推广通用默认 encoder，仅报告。 |

具名机构边界：[Google 06-09 博文](https://research.google/blog/imagen-editor-and-editbench-advancing-and-evaluating-text-guided-image-inpainting/)说完整公开的是 EditBench，不是 Imagen Editor；[02-03 项目页回放](https://web.archive.org/web/20230203143528id_/https://imagen.research.google/editor/)已经展示同一数据下载入口；[现行同名对象](https://storage.googleapis.com/editbench/editbench.tar.gz)匿名 HEAD 200、Last-Modified 为 2023-01-29。捕获证明下载**入口**已公开，不证明当时的匿名对象读权限；没有把 06-09 博文改判为已确定的独立制品首发。主稿 §2 仍有待执行来源及公告筛选，不赋整日覆盖、验收或 Books 写后。
