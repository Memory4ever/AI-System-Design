# 2023-05-02：Ch17、Ch66 独立写后复核

复核者：主协调，非书稿写入者。两处实际写入均通过；不代整日验收。

- [MODEL-TRANSFORMER-LAYER](../../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)：读回 Keel 的单路比例、ResiDual 双状态和随后深入 Norm 方差约束的三段。原有分支未被替换，同一子层增量只算一次，主路/累积路的 Norm 位置和末端合并清楚，限定初始化和受测翻译而不是泛化到全部 LLM。
- [PLATFORM-EVALUATION-SYSTEM](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)：读回入口与后续三组模型比较，实际段落已区分页级独立和模板族独立，列出重划同时改变的人口、重跑代价和不可由分差证明的预训练污染。没有跳出当前主题把 F1 差值当普适因果。

各精确 v1 源标记各一次，内容和范围与 [PRE](BOOKS_PRE_INDEPENDENT.md)一致。
