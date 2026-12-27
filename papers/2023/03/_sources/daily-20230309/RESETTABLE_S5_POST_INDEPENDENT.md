# 2023-03-09 Daily：Resettable S5 写后独立复核

复核者：主线程，非实际改书作者。读回 [Ch22 实际保存段](../../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行)、[写前边界](RESETTABLE_S5_PRE_INDEPENDENT.md)及 [v1 §3.1/Appendix B](https://arxiv.org/html/2303.03982v1#A2)。

段落实际在 state-independent 仿射归约与下一小节的状态表示之间。右侧含边界只续保其尾段，无边界保有序合成及早边界，和 §3.1 的算子及 Appendix B 的结合性一致。明写「不能重排」、adapter 需对齐 done 和第一条清空输入、初态不由 chunk 任意重置，因而不借模型内部训练机制发租户隔离许可。并行 scan 与仍串行采样分开；迁移反例、长序列对照缺失及显式分段回退保留。只新增目标单段，未把先行 GDN 或下节转移几何写成同技术谱系。

结论：通过，Books 仅 `MODEL-LONG-CONTEXT` 这处整合。
