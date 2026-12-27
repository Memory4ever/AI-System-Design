# 2023-05-02：Books 实际写入，待独立 POST

作者按主协调已核的 v1 PRE 和两处限定写权落实；本文只指认磁盘改动，绝非独立 POST 签署。

- `MODEL-TRANSFORMER-LAYER`，[Ch17](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)，marker `SF-2023-ARXIV-2304-14802`。在原 Keel/Direct Evolution 边界之后、训练途中状态方差扩张之前，新增一段“主路归一并继续计算，独立路径累加并末端归一后合并”。核 [ResiDual v1 p.4](https://arxiv.org/pdf/2304.14802v1#page=4) 同一个分支增量、额外状态/加法、所测训练与假设；不 claim 任意 decoder-only、训练阶段、梯度谱或净加速。
- `PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)，marker `SF-2023-ARXIV-2304-14936`。在三份证据的入口段之后、MMStar 负控之前，新增一段“页级独立不等模板族独立；按目标任务分别评价”。核 [KIE 原稿 v1 §§3.2、4](https://arxiv.org/pdf/2304.14936v1#page=5) 的两种归组与重训/人口变化、报告口径及不能认证预训练污染。

未修改其他章节、Learning State、共享索引或脚本；其余既有工作树变动保留。随后主协调完成[实际独立 POST](BOOKS_POST_INDEPENDENT.md)，检查了新增整段、相邻段与 marker 的唯一性；只通过两处写入，不代报告整日验收。
