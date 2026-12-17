# 2023-12-16 Weak-to-Strong：独立 Books 写后核验

复核者：相邻日期作者，非本段写者。2026-12-10 BJT。结论：**本项实际写后通过**。此回执不签日报 §6，不重验本日 PolyGRAD/ZeroQuant。

- 实读 `TRAIN-RLHF` [Ch31「Weak-to-Strong 不能只用 Capacity Mismatch 解释」](../../../../../books/part-04-training-system/31-rlhf.md#weak-to-strong-不能只用-capacity-mismatch-解释) 与同章 [Review notes](../../../../../books/part-04-training-system/31-rlhf.md#review-notes)。工作树相对 HEAD 在目标位置增加一个正文段、一个 source-family 注释和一条末注。正文标记 `SF-2023-ARXIV-2312-09390` 唯一；末注指向同期 PDF、精确正文及 [本日](../../16/README.md)。局部 diff 保留前一节阅读行为与显式偏好校验、后续 capacity mismatch 的理论反例、latent-feature 的假设限制和错误切片/当前策略评价；没有借新增段替换这些反侧或侵入 PPO 更新规则。共享章别处改动不属本回执。
- 对照[写前回执](BOOKS_PRE_WEAK_STRONG.md)和[精确 v1 §§3、4.2、5.1.1](https://arxiv.org/html/2312.09390v1#S3)：弱教师、弱标签训练的强学生及同一强底座真标签训练，确是不同参考；最后一条是该任务协议的对照，不是能力上限。默认 RM 的 PGR 通常约 10%，较大差距出现一轮内先升后降；Fig.7 的最佳值确实事后使用真实测试标签选步，不能当部署停点。章节未把棋题首着、分类和偏好准确度合一，未把 RM 训练写成验证了策略 RL；保留未适配与真标签对照、独立评价以及重训费用，也未作生产安全保证。
- 归属只复用当期原件链：本次 [12-14 18:07:54Z 抓取](https://web.archive.org/web/20231214180754id_/https://openai.com/research/weak-to-strong-generalization) HTTP 200，解压后 99,385 bytes，正文标题正确，属于 BJT 12-15。[旧 PDF 12-14 19:12:22Z](https://web.archive.org/web/20231214191222id_/https://cdn.openai.com/papers/weak-to-strong-generalization.pdf) 本轮重放 429，沿用写前已实取的匹配 SHA-256；本次现行 CDN PDF 虽为 200，其哈希不同，没有拿它替代历史件或再定首发。技术口径用本次重读的 exact-v1，未运行模型或复现原实验。

目标章节 `git diff --check` 无输出。未更改 Books 正文、共享状态、索引或日报。
