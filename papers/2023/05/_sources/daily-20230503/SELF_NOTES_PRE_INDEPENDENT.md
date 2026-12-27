# 2023-05-03 Self-Notes 写前独立复核

复核者：主协调（非提案或拟写入者）
结论：通过 Ch8 单一窄段，实际保存后复核，不是本日报整体验收。

- [v1 §4.4/Fig. 5/Table 6](https://arxiv.org/html/2305.00833v1#S4.SS4)用合成 Toy-Story 对比相同数量的末尾与原有关系出现处的 dummy tokens；前置位置表现更好，同一中途位置的真实 notes 又明显强于 dummy。不是动态地产生“最优位置”，位置实现已使用合成任务关系结构；notes 训练也引入中间 QA，不能把完整增益归语义、不把等 token 数当同过程监督、相同截断或同墙钟。
- Table 6 的 chess >80 moves，棋子类型 vanilla/dummy/notes 82.9/84.8/94.8，而下一步 39.8/40.4/41.8，不能把类型改善当下法等幅更好；WikiText-103 没有相同 notes 设置，不补该对照。保合成任务、预算与遗留不确定性。
- 实读 [Ch8 working memory 段](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度)及后邻函数复合下界。只补“有多少计算位置、放在哪里、写入什么”三个独立问题，解释先于后邻容量构造，不需要另一份模型层章节。
