# 2023-07-21 Daily：作者 Books 定点比较与一项 PRE 提案

保留作者比较和写前提案，并在文末记录实际单段写入。首批复用[独立准入](FIRST_BATCH_INDEPENDENT.md)，后批与 FABRIC 写前复用[独立定点回执](FOLLOW_ON_INDEPENDENT.md)；不将写前回执代实际写后复核。

| 对象 | 现有正文与拟处置 |
| --- | --- |
| #79 Efficient Guided Generation | **已有覆盖：`INFER-SGLANG`。** [Ch51 Structured Generation 也是 Runtime State](../../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 已把 `A(s)`、完整 token 推进和语法状态的回滚写成运行时契约；[偏好探索与约束执行开销](../../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销) 次段直接区分逐步全词表尝试、可预先缓存判定、必须在线验的少量 token，及 tokenizer/grammar、CPU、mask 的开销。Outlines 的有限状态索引是本窗的确版历史实例，不另加用同一规则的段落，也不把通用 CFG 写成纯有限状态。 |
| #122 ZeroQuant-FP | **仅报告。** [Ch49 先定义低比特表示，再讨论 Kernel](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel) 与相邻[粒度与校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)已分开格式、权重/激活尺度、组元数据与真实消费者；[数值合同段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#容差逐位确定性与依赖隔离是三份合同)另有收紧尺度约束须重编码以及质量与吞吐分开验。此次 Table 2–3 增加具体模型的 PPL 证据，没有独立 FP4/H100 路径、端到端对照或普适尺度结果；保在日报，不增写 Ch49。 |
| #270 Exploring Transformer Extrapolation | **已有覆盖：`MODEL-POSITION-ENCODING`。** [Ch13 选择位置接口还要固定任务与训练史](../../../../../books/part-02-model/13-position-encoding.md#选择位置接口还要固定任务与训练史) 中首句「位置bias的外推还要检查归一化后保留了多少局部读取质量」一段已明确写有界内容分数、可和尾部、有限长度上的容忍度，以及必须分测局部质量、loss 和远距检索；本论文只为 Eq. 9 的近邻近似提供这条早期证据，不能用 PPL 替远距行为空间。无需另写 Ch22。 |
| #121 Text2Layer | **建议已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`。** [Ch24 从基线路径出发](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)「内部计算人口之外，输出也可以从一个平面成品扩展为可分别编辑的层」以下已明确有共同去噪、逐层 RGBA、合成辅助预测与实际合成相分离；「当用户需要指定哪些区域成为哪些层」以下单列辅助 composite 的监督不等 alpha/mask 正确与局部 IoU 不改善的反侧。两项相反读数是同一取舍的历史点证据，不新增技术分支。 |
| #46、#82、#200、#256 和补检材料 | **仅报告。** 保留其明确的模拟/数据、拒答、候选/硬件、随机掩码、二元独立或受控任务边界；没有足以改已有出版命题的对照，不另求共有写权。#64 见[五月早源排除](FOLLOW_ON.md#首轮后批五项与早源纠正)，不属于本窗 Books 候选。 |

## 唯一拟写段：FABRIC

拟 owner：`MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24。仅一个段间隙：段「负条件还可以在完整候选之间被搜索」和随后 `SF-2025-ARXIV-2512-07702` 正文标签之后、段「若文字与图像共同去噪，外部verifier还要先面对」之前；该处已有 verifier 产出负文字和候选次序，也有不稳定预览的排序限制，没有将本轮完整图像按喜欢/不喜欢存为下一轮冻结生成器的 self-attention 参考。不同于章末的去噪权重偏好更新，不把会话反馈等同于训练。拟段原件：[v1 §3–§6](https://arxiv.org/pdf/2307.10159v1#page=4)。

> 完整候选的反馈也可直接成为下一轮图像条件，不必先翻译成负文字或更新去噪器。选中的喜欢与不喜欢图像分开保留；[FABRIC 的受限分支](https://arxiv.org/pdf/2307.10159v1#page=4)把参考潜变量加噪至本步时刻，另行提取各层 K/V 供该轮 self-attention 读取，按正负角色分开消费。这改变的是一次会话的采样条件，冻结去噪器不免参考前向、额外 K/V 和每轮重采样。偏好模型和目标相似度模拟的有限对照有目标接近而候选多样性下降的反侧；叠加 HPS LoRA 的底座已另行训练，不能据此保证真实用户偏好、范围可扩张或无需训练的通用净收益。应绑定参考来源和正负角色、底座/适配器、噪声时刻和刷新轮次，分验文本条件、目标接近和候选多样性；代理或成本不合时，保原文本采样或有限参考条件与独立最终选择。<!-- source-family:SF-2023-ARXIV-2307-10159 -->

## 实际写入与作者读回

[非作者 PRE](FOLLOW_ON_INDEPENDENT.md#fabric-写前判断)通过后，按协调者窄授权在 [Ch24 原节](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) 第 2343 行写入单段。实际段只写“相应 self-attention 层”，保留正负参考分用、额外前向/K/V/重采样、模拟反馈与多样性边界，source ID `SF-2023-ARXIV-2307-10159` 唯一。删除插入段及其后分隔空行，章文件 SHA-256 恢复到写前的 `daf648a356e9362c2c4046987dd2e511ead01f6758d40bc02aed97b75f15025b`，确认两侧及其他段未改。作者读回已完成；非作者实际 POST 待回执。
