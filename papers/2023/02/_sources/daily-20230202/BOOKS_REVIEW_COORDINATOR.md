# 2023-02-02：Ch49 写前与 Ch29 写后独立复核

复核者：总协调（非 02-02 日报及下述两段作者）。范围仅为 [本日两处提案](BOOKS_PRE_PROPOSALS.md)、精确 v1 和实物上下文，不是本日报终审。

- **A2Q / Ch49：PRE 通过，需一处明确限定。** [§5.1–5.2、§6.1–6.2](https://arxiv.org/html/2301.13376v1#S5.SS2)对实际整数乘数使用三角不等式；输入绝对上界乘每输出通道的整数量化权重 L1 范数，界住最终及每个部分和。取有符号累加器的正端上界是保守充分条件，不是必要宽度。正式落笔应明确原权重整数以零点 0 量化，界针对进入该累加器的点积项；若输入实际做零点校正，范围须按校正后的操作数，而非从标称 dtype 抄。偏置、跨组后加及中间 requantization 不自动继承同一证明。§7.3–7.6 图像任务和 FINN LUT 的 5–8 bit 搜索是原型证据，不是 NPU/LLM 加速。实际 [Ch49 integer-only 段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#npu-static-quantization-需要把-integer-only-boundary-编进-artifact)的静态图、转换与异常通道分支是邻接；需注明这个范围约束补充硬件消费者设计，并不是前段 NPU runtime 的已存在实现。实际写入后再查。
- **Flan / Ch29：实物 POST 通过。** [§3.2/Fig. 3](https://arxiv.org/html/2301.13688v1#S3.SS2)把有无示范与措辞选择分开；§3.3 另研究训练任务来源配比，Table 1 的无 few-shot 消融在部分零样本项反而较高。原文受测 T5-XL，本文没有把实验中的任一混合比当通用最优。实读 [Ch29 可见段落](../../../../../books/part-04-training-system/29-sft.md#同一目标的多模板梯度与反馈条件)：先保留监督答案责任，再分部署提示型态与训练配比，之后接同一示例的逐模板梯度；文字已计示范长度和完整验证，不把较好总分替代旧任务、held-out 或预算。未编辑实物。

- **A2Q / Ch49：最终实物 POST 通过。** 最初写后发现偏置、零点和跨组重验在已有 QAT/A2Q+ 段已讲，建议去除重复推导。再读写入人修订后的 [静态整数产物段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#npu-static-quantization-需要把-integer-only-boundary-编进-artifact)和相应 Git hunk：仅留下导出器在可执行子图标示实际进入点积的操作数、零点校正位置和证明边界，链接回 [已有 QAT 部分和](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)。较晚 A2Q 同三位作者且主机制相同，正文不再将两者当作两套算法；FINN/图像原型不证明所邻 NPU 采用它，也无 LLM 性能外推。改动承接静态整数图交付，再让下文讨论异常通道的另一设计，不新增 owner。

复核者未改日报或 Books；整日验收仍需与其他候选、覆盖和独立终审累计。
