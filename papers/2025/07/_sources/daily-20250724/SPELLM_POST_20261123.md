# 07-24 · SpeLLM 实际写后独立核验

复核者：主会话，非日报与 Ch11 段落作者。按 [Hume 的窄 PRE](REVIEW_HUME.md#books-实际-pre2026-11-23-1349-0800)对照 [Ch11 写后](../../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度)及 [精确 v1 §§2–5](https://arxiv.org/html/2507.16323v1#S2)。

通过。唯一 `SF-2025-ARXIV-2507-16323` 段在输出粒度改变监督与步数之后、CharBench 的语义识别之前。实际文字保输入 BPE 查表、同一 hidden state 对各字符位置并行输出、padding/可表示范围、无合法映射或高不确定退回原路径。有限候选评分与完整 token head 退路未被合并为等价分布；不声称多个完整 token 同时提交，也不借投影费用代端到端。原公式与邻段不改，未复制到别章。本签字仅为本项 Books POST，非全日验收。
