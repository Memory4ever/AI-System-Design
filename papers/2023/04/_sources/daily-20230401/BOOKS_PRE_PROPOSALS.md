# 2023-04-01：首批 Books 前置差异（作者提案）

这些是建议，不是独立 PRE 或已写入回执。精确证据、日期与限制见[当日日报 §4](../../01/README.md#4-证据与知识整合)。仅主线程可协调下列位置的写入及非写者 POST。

| 家族 | 唯一 Owner 与现有论点 | 建议的最小差异 |
| --- | --- | --- |
| DiffCollage v1 | `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 生成画布局部性](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)。先有 InfiniteDiffusion 的随机访问和 Any-Size-Diffusion 的跨步移位；已有段明确说移位“不等价于同一步的重叠合成”。 | 在该段附近补齐同一步边：共享重叠变量、局部 scores 相加并减重复边际，不是像素拼接；仅对局部条件可解释，峰值内存和跨图传播步数可能增加。等目标画布时同时验完整构图与显存，不持有“任意尺寸免费一致”结论。 |
| SparseViT v1 | `MULTIMODAL-REPRESENTATION` [Ch23 从主干表示到密集空间输出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)，当前 IdleViT 段说明每层保位置、可重选。 | 追加短对照：规则滑窗批里缩的是窗口批维，按 stage 复用排序并约束不复入；不同于每层 token 级重选，其 gather/scatter、适配、搜索、精度与真实端到端各有费用。MAC 更少的窄基线仍可更慢；不扩展到 LLM decode。 |
| Recognition/recall/retention v1 | `TRAIN-PRETRAINING` [Ch28 Unique Data 与 Repetition](../../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账)，已有曝光次数与 compute-optimal 的分账，未把记忆探针之间的非等价连到这一段。 | 加入相同训练曝光样本的两种读出与继续训练后的重复测量；比同分布 foil 的识别不等贪心精确提取，短程回忆下降不证明无先前曝光，支持范围是普通自回归训练与单模型主保留对照。不要作为数据删除承诺。 |
| ToMeSD v1 | `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 一次求值内部的压缩](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)，现已分层内人口和外部 sampler；HiT 段另有动态聚合与不可逆读回。 | 仅报告。保留 512² 同配方工程工作点和 CFG 两分支约束在日报；不为了一个既有机制的受限样例增加常规章节段落。 |
| OpinionsQA v1 | `PLATFORM-EVALUATION-SYSTEM` [Ch66 人口与行为维度](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)，当前 CLAIMSIM 段已明确人口直方图、个人答案、ordinal Wasserstein 与人口支持边界，另有拒答责任。 | 已有覆盖。将 2023 原始对照留在报告，避免复制新段；如复核认为把拒答单列的经典来源必要，只在原段补一次引证，不复制整个评价框架。 |

## 待独立 PRE 的实际文案

### Ch24 · MULTIMODAL-GENERATIVE-PARADIGMS

定位：在「下一步也可以是一层尺度，而不是下一个像素位置」下，紧接「若任务只是生成**同一幅有限画布**」的 Any-Size-Diffusion 段之后。该段刚区分跨步移位与同一步重叠合成；这里实化后者。不触及其他 Ch24 写入区。

> 如果要在**同一步**并行处理有限画布的相邻块，可在共享坐标上组合局部去噪得分，而不是各块生成完毕再拼像素。[DiffCollage v1](https://arxiv.org/html/2303.17076v1#S4)中，两块都包含重叠区域时，把两块的得分相加，再减去重复计算的重叠边际得分；同一个重叠区在下一步仍是一份共享状态。这样减的是串行逐块依赖，不是取消采样步之间的依赖。作者的 6:1 风景图对照以单图随机裁块比较质量，能暴露部分接缝，不能证明整幅图一致；并行增加峰值内存，较远区域仍需经多步传播，过少步数可见伪影。若局部信息不足以维持全局结构、显存不够或质量不合格，保留全局条件、更小的已验画布，或按顺序扩展的路径。<!-- source-family:SF-2023-ARXIV-2303-17076 -->

### Ch23 · MULTIMODAL-REPRESENTATION

定位：在「从主干表示到密集空间输出」下的「网格读出与直接像素接口」，紧接以「若瓶颈在视觉 encoder 内」开头的 IdleViT 段，后接「连续坐标读取还可以获得另一条传感支持」。

> 对已有窗口批处理的视觉主干，暂停更新的单位也可以是窗口，而不是散落的 token。[SparseViT v1](https://arxiv.org/html/2303.17605v1#S3.SS2)保留窗口内部的稠密运算，在同一阶段共用一次输入相关的窗口排序；被剪掉的窗口保留旁路特征，并不在同阶段重新加入计算。其 COCO 对照中，缩窄通道的基线可以用更少 MAC，却比保留宽度、减少窗口的配置更慢；测的是单 RTX A6000 上的 backbone，不是完整 detector 或服务尾时延。排序、聚散、稀疏适配、搜索与固定配置微调均有成本。先验同精度下的完整耗时，若窗口布局不规则、细节退化或净收益不足，保留密集窗口或较保守预算。<!-- source-family:SF-2023-ARXIV-2303-17605 -->

### Ch28 · TRAIN-PRETRAINING

定位：在「数据受限的 Scaling 必须把 Unique Data 与 Repetition 分账」下，紧接 `SF-SPARSE-REPEATED-TRAINING:end` 后，先于「跨规模比较重复率」段。避免插入现有 semantic binding 的起止注释内。

> 重复次数也不是一个已经观测到的记忆量。[同一批训练例的三种探针](https://arxiv.org/html/2303.17557v1#S3)先用与未见句子的似然比较测识别，再给前缀测贪心精确续写，最后在模型学习新句子时重复这两项。一次曝光可使识别很好，仍不容易精确复述；GPT-J-6B 的主保留对照中，精确复述先快速下降，识别往往更耐后续干扰。报告应绑定同一训练例、相近未见对照、句长、曝光与后续更新量，分别给出各探针结果。这组普通自回归模型的例子不能推成任意规模、后训练模型的记忆阈值，也不能用贪心复述失败替代检测训练接触或证明数据已经删除。<!-- source-family:SF-2023-ARXIV-2303-17557 -->
