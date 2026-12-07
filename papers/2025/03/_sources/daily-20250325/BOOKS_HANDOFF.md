# 03-25 Books 窄 PRE：Sparse Logit Sampling

作者 Harvey。原始拟文留作对照。[独立 PRE](INDEPENDENT.md#sparse-logit-sampling-的-ch28-窄写前复核)授权两处术语修正后单段写入；[独立 POST](INDEPENDENT.md#sparse-logit-sampling-实际写后复核)回读实稿与双肩通过，本处窄写权已释放。本文件不是另一份独立收据。

## 唯一落点

TRAIN-PRETRAINING / [Ch28「Distillation 要分开 Prefix Provenance 与 KL Direction」](../../../../../books/part-04-training-system/28-pretraining.md#distillation-要分开-prefix-provenance-与-kl-direction)。上肩是现行“训练合同因此要冻结 prefix provenance、teacher/student revision、KL direction、sampling 与长度 curriculum”一段及随后的现有 `SF-2026-ARXIV-2605-16826` 归属标记；下肩直接是“表示蒸馏还可匹配token之间的自关系分布”段。拟插入其间，原两段及现有标记原样保留。现工作树约 L425–426，按标题及双锚定位，不按行号写入。

这一节已定义固定 prefix、词表事件和 KL 方向；新增的是在这些条件不变时，离线缓存对 teacher 目标的估计如何改变梯度。Ch29 的 on-policy、student 权重下补尾或跨 tokenizer 支持都不是此接口。本次不动 Ch29，不与现有 Ch28 其他 hunks 合并。

## 完整拟文

固定 prefix 和词表后，离线 teacher 缓存还决定了 forward KL 用什么估计目标：只存 Top-K 再归一化会把尾部概率置零并抬高保留项的质量，即使 student 仍对完整词表归一，训练的也已不是原目标。[Sparse Logit Sampling v1 的受限分支](https://arxiv.org/html/2503.16870v1#S3.SS4)从冻结的 teacher 分布抽取少量 token，以出现频率构造稀疏目标；在固定 student logits 处，跨缓存抽样的期望梯度与完整 teacher 目标一致，但一份有限缓存反复读不会消掉抽样误差。若改用不同 proposal，即使它覆盖 teacher 支持，也不能把有限样本中按 (P/R) 重加权再自归一化称为一般无偏：只抽一次时权重归一为 1，期望随 proposal (R)，不随 teacher (P)。因此要固定 teacher、prefix、词表、采样律、样本预算及缓存身份，分验目标偏差、方差与下游质量。teacher 前向、抽样、落盘、读取及 student 的全词表归一都计入总成本；局部训练吞吐不等全链净收益。方差、目标支持或摊销不合时，保更大的缓存预算、全分布蒸馏或已验普通 CE，而不把梯度期望相同当成有限训练等价。
<!-- source-family:SF-2025-ARXIV-2503-16870 -->

核验锚：[v1 §2.2](https://arxiv.org/html/2503.16870v1#S2.SS2) 固定支持与尾部，[§3.4](https://arxiv.org/html/2503.16870v1#S3.SS4) 抽样及自归一，[App. A.6](https://arxiv.org/html/2503.16870v1#A1.SS6) 是有条件的梯度期望，[§§4.2–4.4](https://arxiv.org/html/2503.16870v1#S4) 单 batch 梯度、方差反侧和局部吞吐。不写固定 K、普适最优温度、loss 等值、train trajectory 等价或实测整链收益。

## 实际落盘交 POST

- [Ch28 新段](../../../../../books/part-04-training-system/28-pretraining.md#L426)在 L426，来源标记 L427。“抬高保留项的概率质量”和“若改用不同的提议分布 `R`”两处之外，正文和标记与上列完整拟文逐字一致。
- 上肩 [L422](../../../../../books/part-04-training-system/28-pretraining.md#L422)「训练合同因此要冻结 prefix provenance…」及 L424 的现有来源标记；下肩 [L429](../../../../../books/part-04-training-system/28-pretraining.md#L429)「表示蒸馏还可匹配token之间的自关系分布…」。完整实稿 SHA-256 `0d807ce21f829c69d6dde7c1fd64a3fc40986fd716cd54d5196649b56f4eff92`；新增段加来源标记（不含末尾换行）的 SHA-256 `7a76fcd2093bea0929d691838fb3d8e0f16cac7cf1289cefa3f3b25268a44563`。从实稿只剥离新增段、标记及其分隔空行，SHA-256 恢复为 PRE 的 `e582447031e1f085cf0a2aa0a8dc67a94f915a3e99e062ccbd6e61cd33349879`，现有工作树其它字节未动。作者自读和 `git diff --check` 通过，不预签 POST。

## 其余暂定项的实际 Owner 比对

以下九项是作者核过现有正文后的决定，供批次独立复核；不表示否定论文的新证据，也不请求共享书稿写入。

| 事件 | Books 决定及具体使用边界 |
| --- | --- |
| EDiT | **仅报告。** [Ch24 图内空间预算](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L542)按去噪细节给不同 patch 预算，[条件读域](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2453)另验跨流耦合。EDiT 的卷积和线性近似只改图内边，不是相同算法，但不改变已有空间计算与跨模态读取分账；特定手机单 forward 和联合蒸馏不足以给新的端侧规则。 |
| SamuLLM | **已有覆盖。** [Ch56 L636](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L636)分多模型离线共置搜索与在线分配，[L1757](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1757)要求迭代模拟消费状态、与实际运行对账。经验长度采样只是其单机离线校准实例；保 makespan、无收益负载和误差，不能为在线尾时延新增结论。 |
| Token Dynamics | **仅报告。** [Ch23 L4697](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4697)把静态与动态载荷分责，[L4713 附近](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4713)区分省消费 token 与仍须原帧编码。map 在下游读入前经 cross-attention 消费是该版差额，但两项长视频回退、无全链成本，不把该压缩率写成稳定选择阈值。 |
| Halton Scheduler | **仅报告。** [Ch24 Masked generation](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置)已有位置、token 值、不可逆提交与同轮依赖分别验收；固定低差异次序只改变覆盖代理，不取消依赖，且 IS 与 precision 有回退。暂无理由升为默认位序。 |
| UniCon | **已有覆盖。** [Ch30 L149](../../../../../books/part-04-training-system/30-lora.md#L149)明确「冻结不等于不反传」，依赖可训练路径决定何处截断并保前向。UniCon 让 adapter 自己读底座特征后直接输出是实现该合同的一种条件分支，与 [Ch24 条件接口](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1379)的冻结先验不免条件求值相容。预计算测时与 SR/Canny 反侧留报。 |
| iFlame | **仅报告。** [Ch24 L100](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L100)把 vertex/face 的序列化与访问状态分开，[Ch22 Hybrid](../../../../../books/part-02-model/22-long-context.md#L1250)区分固定状态与完整历史。不是同一缓存法；iFlame 的分级更新是 mesh 坐标组织的局部组合，消融不能将其提升为独立线性 attention 加速原则。 |
| DyWA | **仅报告。** [Ch25 L272/L276](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L272)已把训练特权、学生可观测状态和 dynamics 条件分开，[Ch26 闭环](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)另验感知、动作和实机后果。DyWA 提供单视角补条件的配置级真机数据；不能用固定对象试验反推 latent 等于可观测物性或产生通用硬件结论。 |
| NSVD | **仅报告。** [Ch49 L1138](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1138)要求 rank 带目标和输入度量，[L2925](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2925)另结算低秩分支中间量。NSVD 在同总 rank 分给 activation 主项与原权重残差不同于高精度补量化残差；单移域代理改善、标定域略退和缺执行量证不足以把这一分配写成选型准则。 |
| OpenVLThinker | **仅报告。** [Ch29 L503](../../../../../books/part-04-training-system/29-sft.md#L503)区分 trace、答案与目标，[L1792](../../../../../books/part-04-training-system/29-sft.md#L1792)已有模态初始化、闭环自采和下一轮筛选分工的实例。caption 种子到原图 rollout 的次序保为局部经验，初始大幅掉点，不能用最终分数宣布阶段转换的独立收益或默认顺序。 |
