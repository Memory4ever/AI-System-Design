# 2023-07-13 Books：写前比较与写后交接

独立证据依据见 [首批回执](FIRST_BATCH_INDEPENDENT.md)。[Books 独立复核](BOOKS_INDEPENDENT_REVIEW.md)已签 Ch49 下列原文的 PRE 与实际 POST，也独立确认 Emu 已有覆盖、不写。作者已释放 Ch49 写入权；本文件只保留原拟稿与比较。

## PowerFusion：Ch49 单条拟稿

唯一 owner：`INFER-TENSORRT-LLM` [Ch49 融合决策与数据搬运可以分层表达](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合决策与数据搬运可以分层表达)。位置：紧接现有有 manifest 的 LTO 合同链接例之后、跨 reduction repair 段之前，不另立小节。

现有文字已区分可链接组件的内部 schedule 和连接器安排的资源，也已在「搜索 Candidate 之前，先选择 Implementation Space」交代 vendor library 与 custom CUDA 的取舍。只补一个可检验的边界：若厂商计算核实际只以不透明库调用出现，哪怕外部 IR 看到了搬运和数据依赖，它仍不能把搬运纳入该计算核；不能拿 manifest 路径的能力借给普通调用。证据为 [v1 §8.4](https://arxiv.org/html/2307.04995v1#S8.SS4) 的 SAR-DRN；限定作者对照，不推导库总慢、TVM 一概更快或服务时延。

实际拟稿（单条）：

> 如果厂商计算核只暴露不透明的库调用，不是可协同链接的组件，外部 IR 即使能表达搬运和数据依赖，也不能因此把搬运并入核内。[PowerFusion v1 的 SAR-DRN 对照](https://arxiv.org/html/2307.04995v1#S8.SS4)中，TVM 能把访存核并入计算核，而 PowerFusion 复用的厂商核不开放这一变换；应比较保留库调用后的实际搬运与完整执行时间，不能由外部 IR 更细就认定整图融合更深。

## Emu：Ch24 已有覆盖，不提 PRE

唯一 owner：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。结合 [Emu v1 §2、§3.3、Table 2](https://arxiv.org/html/2307.05222v1#S3.SS3) 检查，不仅以 GIVT 代证。

| 已有正文 | 与 Emu 的重叠或差异 |
| --- | --- |
| [GIVT：真实前缀训练](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#真实前缀训练为何仍会遇到自产历史) | 已分开连续密度和预测顺序；它不单独覆盖后接扩散。 |
| [视觉草稿：Intermediate State](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成-workflow-也可以被训练进-intermediate-state) | 连续视觉 latent 自回归生成并进入后续语言 history；独立 decoder 成图，不要求外部像素回读。与 Emu 目的和何时调用不同，但最接近候选的预测状态与媒体消费边界。 |
| [Omni123：Any-to-any AR](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#any-to-any-ar-把-modality-type-移入同一生成序列)、[Show-o：共享主干与分目标](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不同模态可以共同去噪但先声明各自的条件读域) | 同一因果前缀不抹去模态独立 output heads、codec 或输出分布；Show-o 另证共享权重不授予同一预测目标。 |
| [DDT-LLaMA 与 feature-only tokenizer](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成目标怎样反过来塑造表示与解码器)、[视觉 embedding/RISE-T2V 的条件 producer](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#运行期控制量进入哪条计算路径) | DDT-LLaMA 已单列 AR 条件与扩散像素成本（视觉码离散）；后者已覆盖连续条件映射到单独扩散消费、适配与部署条件分布要匹配。Emu 将这一选择落在 LLM 预测的连续 embedding 上并单训 U-Net，但原文没有隔离这项选择相对其他分工的净效应。 |

Emu 保留在日报作为早期具体实现；没有可独立新增的设计规则。不要把 FID 的跨系统对比改写成更换 decoder 条件的因果消融。
