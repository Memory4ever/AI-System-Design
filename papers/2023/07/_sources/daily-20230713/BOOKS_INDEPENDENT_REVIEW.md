# 2023-07-13 Books 独立复核

复核者：当前协调对话，非 07-13 日报、提案和 Ch49 写入作者。只签下列处置，不代替整日 §6。

- **PowerFusion：写前和实际写后通过。** 独立比 [v1 §8.4](https://arxiv.org/html/2307.04995v1#S8.SS4) 的 SAR-DRN 厂商库限制、[单段拟稿](BOOKS_CANDIDATE_PRE.md#powerfusionch49单条拟稿)及 [Ch49 实际正文](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合决策与数据搬运可以分层表达)。作者在已获准位置写入一段，全段文字符合拟稿，来源标记唯一。左侧 LTO + manifest 保持是受接口约束的可组合路径；新段仅反证不透明 vendor kernel 不会因外部 IR 可见而允许内部融合；右侧 reduction 依赖修复仍须另算，与库边界不同。未采用硬件/全链路加速保证或第二 owner。
- **Emu：已有覆盖，不写。** 独立复核 [v1 §2/§3.3](https://arxiv.org/html/2307.05222v1)的文本 CE、视觉 L2 与独立条件去噪三路。Ch24 的[视觉草稿](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成-workflow-也可以被训练进-intermediate-state)已经将序列内连续潜态与单独成图分开，[DDT-LLaMA](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成目标怎样反过来塑造表示与解码器)分开了 AR 输出与扩散消费费用。GIVT 不替代此差异比较，具体 CE/L2 组合留作日报的历史确例；原 Table 2 不隔离该设计的增益。
