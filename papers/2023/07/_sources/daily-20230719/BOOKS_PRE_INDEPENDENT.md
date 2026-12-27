# 2023-07-19：Books 写前独立复核

复核者：主协调（非 07-19 报告作者）；2026-12-22。本记录仅确认下述两个位置和差额，不替代写后复核或整日报验收。

| 来源 | 写前结论与允许范围 | 写前 SHA-256 |
| --- | --- | --- |
| [CPET v1 §3.3–3.4、Tables 2–4](https://arxiv.org/pdf/2307.07705v1#page=4) | `TRAIN-LORA`。已比对 [Ch30 的 QLoRA/QST](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储) 和后文的跨底座 GIFT。只补「在未压缩的冻结底座上训练同任务 adapter，在目标更新坐标与形状兼容时，用它初始化压缩后的继续适配；恢复模块与蒸馏应分开消融」。T5-3B 的 SQuAD 混合压缩样例 EM 提升而 F1 90.6→90.5；非结构剪枝对照增加教师项后 F1 88.1→87.6。不是更新全量底座，不证明任意旧 adapter 可用，不从压缩比推出速度。插入位置限定在 QST 段后、Rank 小节前。 | `8d6120b2cd6a34d406ead72fc28fbe0968678dd25cbac08fb5e9ac6c8b8aa5a5` |
| [FlashAttention-2 v1 §3.2.2、算法 2](https://arxiv.org/pdf/2307.08691v1#page=8) | `INFER-TENSORRT-LLM`。已比对 [Ch49 的工作划分和相邻相对位置梯度](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分)，不重写已有前向独占输出行或相对位置梯度。只补列块分工下，同一 Q 行的 `dQ` 含多个 `dS_ij K_j` 项，此版本以原子加归并；不能扩展到所有梯度或所有实现，不将论文端到端数字归因于该步骤。插入位置限定在工作划分引入段后、相对位置例前。 | `047f81ad26f73c0d6e253dcc11e902aa893e53917237f4b933c3843bfe7ae2b6` |

[RetNet v1](https://arxiv.org/pdf/2307.08621v1) 暂不修改 Books：[Ch22 的固定状态与块内并行](../../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用) 已解释所需的状态跨块递推和训练/单步生成分工；保留为日报历史实例。
