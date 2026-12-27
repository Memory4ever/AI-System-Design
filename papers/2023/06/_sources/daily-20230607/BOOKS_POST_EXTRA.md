# 2023-06-07 Daily：Ch17 / Ch24 / Ch66 独立 Books POST

复核者：Wegener（非提案者、非 PRE 核准者、非写入者）。2026-12-21 +08:00。按 [BOOKS_PREP.md 尾段](./BOOKS_PREP.md#非作者写前核准与实际保存)回读已保存的正文、直接前后邻接、三个绑定标记及章末 Review notes，并与[日报 §4](../../07/README.md#4-证据与知识整合)和确版原件对照。本次只核这三个落盘段落，不是独立复现、Ch49 复核或整日 §6。

## Ch17：通过

`MODEL-TRANSFORMER-LAYER` [实际段落](../../../../../books/part-02-model/17-transformer-layer.md#dropoutprecision-与训练推理差异)带 `SF-2023-ARXIV-2306-02379`。直接前邻仍以固定深度的稳定性及不把有损 early exit 视作完整 target 验证收束；新增只说明冻结教师、训练可替换连续层组的模块后，在交付前组装多个固定图。直接后邻转到保留逻辑语义的算子融合，没有把静态装配写成服务时逐 token 跳层或等价的 fused kernel。

[精确 v1 §3](https://arxiv.org/pdf/2306.02379v1#page=4)与 [Table 2](https://arxiv.org/pdf/2306.02379v1#page=7)支持此界限：T5-large 24/6 的独立 KD 和装配图均为 WMT 30.3 BLEU，原 24/24 为 31.2；两种 24/6 的 CNN/DM ROUGE-L 38.94/39.25 并非所有输出等价。正文保版本、层顺序、各图回归和原图/独立蒸馏回退。章末 [Review notes](../../../../../books/part-02-model/17-transformer-layer.md#review-notes)标记及日报链接对上，未借原表速度比保证服务性能。

## Ch24：通过

`MULTIMODAL-GENERATIVE-PARADIGMS` [实际段落](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)带 `SF-2023-ARXIV-2306-02658`。直接前邻为 Wan2.2 的阶段专家、单步调用与驻留开销，直接后邻为同一次 backbone 求值内部的粗细 patch；新增独立解释训练投放，不重复定义阶段切换，不把并发训练、在线轨迹与单次前向混为一个机制。

[精确 v1 §4.2 Tables 3–4](https://arxiv.org/html/2306.02658v1#S4.SS2) 的 CIFAR-10：SA-DPM `1×72h`、TPSM0 `2×36h` 同为名义 72 GPU·h，后者只有设备并发到位才缩工期；TPSM2 `100×4.5h` 为名义 450 GPU·h。3.13/3.12 bits/dim 是密度，不是同生成质量；[App.B Table 10](https://arxiv.org/html/2306.02658v1#A2) 同列 SDE 生成 38.3/38.5 秒，不合并 ODE、似然或服务时延。正文仍按状态串行读完整采样，保资源不足和回退。章末 [Review notes](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#review-notes)标记、表号和证据边界正确。

## Ch66：需明确 HCA 的全叶级门

`PLATFORM-EVALUATION-SYSTEM` [实际段落](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)带 `SF-2023-ARXIV-2306-02240`。直接前邻分开局部属性、关系和最终集合，直接后邻以 OrderProbe 转到顺序重建与意义解释的分账；插入点及 [Review notes](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#review-notes)正确。保留树与映射、抽样规则、全部样本分母及关键细类不达标时的回退。

[精确 v1 §3 式 (4)–(6)](https://arxiv.org/html/2306.02240v1#S3)中，式 (5) 的每例同时要求**全叶标签集上的预测正确**和**真值祖先路径各级的预测正确**。实际「真值祖先路径各级均判对的样本比例」未写前一个独立判定，可能被照做成只乘路径门。建议仅改为「固定全叶标签集上的预测及真值路径各级预测均正确的样本比例」。分母仍为全部样本，不先滤叶级错误。[§5 Table 2](https://arxiv.org/html/2306.02240v1#S5) 的 ImageNet 16-shot CoOp 加 ProTeCt 后叶级 71.23→69.92、HCA 2.99→37.74，反向结论正确；MTA 仅为五档 dropout 各五个抽取切面的均值，Table 3 的派生域不证明换任意分类树。只待实际改句的定点回读，不需改结构、邻接或重做其它两章。

**结论：Ch17 / Ch24 通过；Ch66 一句待改。** 不代签 06-07 整日，不修改 Books 或旧 POST。

**最终尾签（Wegener，非作者）：Ch66 定点回读通过，三处 Books POST 均通过。** 实际正文已明确「全叶标签集上的预测及真值路径各级预测均正确的样本比例」，分母仍为全部样本，符合 ProTeCt v1 式 (5)。上面的唯一待改项已关闭；不代签 06-07 整日。
