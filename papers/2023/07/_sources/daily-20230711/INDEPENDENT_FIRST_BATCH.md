# 2023-07-11：独立首批准入校准

复核者：主协调者（非本日报作者）。本回执只覆盖定点原榜、以下三个已入选和两个示例排除，不签机构来源或整日报。

- 从[窗内末档](https://web.archive.org/web/20230710155454id_/https://arxiv.org/list/cs/new)独立取 HTML，榜头 `announced Mon, 10 Jul 23`；三个分段分别按 `<dt>` 中的主 ID 得 207/30/168 个唯一条目，有序 ID 的 SHA-256 前缀分别为 `c32c845f19febce5`、`9d3ceb891b16641b`、`947cf23aaed689c7`。#75/#150/#203 均为当版 New；不拿作者提交日或回放时刻作为公开时刻。
- **#75 [Teaching Arithmetic to Small Transformers v1](https://arxiv.org/html/2307.03381v1#S12)：通过。** §4 的倒序输出和 §6 的额外监督是不同干预。Table 8 每条三位示例的 prompt+completion 为 13/15/64/281 token（原序、倒序、简短、详细草稿），不等同训练总预算。§12 Fig. 19 确认从 10,000 条中移除两位得 7,655 条、各长度测 100 条，两位和四位均未可靠外推；右图另用普通输出格式，从最多七位到八位亦失败。不能照录原文 §11 对单次前向复杂度的立方泛化，也不能证明学到或未学到唯一内部算法。认可 [Ch8](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md)的训练支持、实际推理与跨长度分别验收；仅报告。
- **#150 [One Step of Gradient Descent v1](https://arxiv.org/html/2307.03576v1#S3)：通过。** §2 的期望平方误差和单层线性自注意力读出是证明条件；Theorem 1 是给定各向同性线性回归人口时所有全局最优解的预测等价，不声称学习实际已达到最小值、网络参数在推理中更新或一般 softmax Transformer 同机制。§4 的非各向同性条件需另限定目标权重分布，不能只换一个输入协方差就通用。仅报告。
- **#203 [QIGen v1](https://arxiv.org/html/2307.03738v1#S4)：通过。** §3 算法 4 先按向量寄存器选内层微块，再按缓存及整除约束选外层块；§4 的 EPYC 7742/64 线程/AVX2 主吞吐对照取 4 bit，但 GPTQ 与 llama.cpp q4_0 量化及实现仍不匹配，不能说吞吐主对照是 3/4 bit 对 q4_0。图 4 的 LLaMA-30B group 16/32 可劣于 llama.cpp；Table 3 的 LLaMA-13B 间产生 128 token 的总内存是 FP32 50,712 MiB 与 4 bit group 128 的 16,483 MiB，不是显存或等质量 SLO。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)承载体积和执行路径不等价；仅报告历史实现差价。
- **普通排除抽样：** #46 针对数字天线的信号带宽回归，不是大模型计算设备的带宽优化；#103 是 GPU 上针对颗粒 DEM 的数值模拟，非训练或 Serving 运行时机制。题名能明确限域，不把这两项或 405 条原榜说成完整筛选。其他相关、含糊条目及版本信号继续按[当日发现记录](./DISCOVERY.md#初筛与停点)核查。
