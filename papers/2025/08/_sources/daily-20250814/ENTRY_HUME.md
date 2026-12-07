# 08-14 首批准入独立校准：Hume

执行：2026-11-23 15:22 +08:00。非日报作者。只核 2025-08-13 北京自然日（UTC [08-12 16:00, 08-13 16:00)），按换日后的根合同及 [ENTRY](ENTRY.md) 明示范围，不接后批、机构覆盖或 Books。

## 日期与入口

独立重算实存 [arXiv 官方 CS 回放正文](arxiv-cs-20250813-official.html)，SHA-256 `89b70e160e85abc5792091cf290c6516f4eaec407973e9b496ca5c0da4e00356`；[定位响应](arxiv-availability.json) 对应 2025-08-13 12:03:11 UTC。实际页头为 Wednesday, 13 August 2025，New 415、Cross 50、Replacement 270，735 个唯一 ID。逐位置读六项、两项漏选对照和三项代表排除：10 个完整题摘、1 个明确范围外题名与类别。六项及两条漏选对照都在 New，精确 v1 的提交字段为 08-11 或 08-12，不用提交日代公告日，不拿新版回填当窗。复算全榜结构不等逐项筛查：作者首轮标题探针只用于发现；未给剩余 724 个位置签结论。

## 六项均通过首批准入

| New 位置／原文 | 独立取舍与后续证据边界 |
| --- | --- |
| #54 [Adapter Caching v1](https://arxiv.org/abs/2508.08343v1) | **准入，`INFER-SCHEDULING`。** [v1 §§IV–V](https://arxiv.org/html/2508.08343v1#S4) 明确联立 adapter 数、长度/到达率和 GPU slot；全驻留不一定是可用配置，CPU↔GPU 交换也是成本。作者的 starvation 是落后于到达 token 负载的吞吐阈值，不是逐租户不饥饿或尾延迟证明；实测校准模拟误差与部署收益分开，不能以单节点推多副本。 |
| #74 [Rich Morphology Tokenization v1](https://arxiv.org/abs/2508.08424v1) | **准入，`MODEL-TOKENIZER`。** 不是换语言跑同套方法：三语设定同时区分 BPE/Unigram 与形态分割；形态对齐和语法任务只有受测相关，形态 hybrid 可改善 BPE，但多数受测设定的原生 Unigram 更强。后续厘清语料、词表、训练预算与 task 切片，不推任何形态丰富语言都该切词素或选 Unigram。 |
| #86 [Packing–Prefetch v1](https://arxiv.org/abs/2508.08457v1) | **准入，`INFER-KV-CACHE` 的搬运/驻留问题。** [v1 Table I 及仿真方法](https://arxiv.org/html/2508.08457v1) 区分 packing-only 和附加预取空间的 TPU-like 配置，Timeloop 将计算、搬运与片上容量显式联动。可核多请求时带宽/时延条件；与串行基线的倍率不等预取独占收益，更不是 TPU 实机或已落地 BEOL。 |
| #123 [Apple Silicon Quantization v1](https://arxiv.org/abs/2508.08531v1) | **准入，`INFER-GPU-MEMORY` 容量与带宽边界。** [v1 §§3–5](https://arxiv.org/html/2508.08531v1#S3) 用 llama.cpp 全模型时间和 Apple profiler 分解阶段，能分清装得下与低位更快；对相同模型/格式检验解码与 prefill，不能把 profile 指标当因果分解或跨平台性价比保证。方法列 26 个量化变体，§5 指明 profile 是子集，Fig. 13–14 明确 14 个；不要把摘要 14 当所有试验格的统一分母。 |
| #298 [ASPD v1](https://arxiv.org/abs/2508.08895v1) | **准入，`INFER-DECODE`。** [v1 §§3.2–3.3](https://arxiv.org/html/2508.08895v1#S3.SS3) 分支内仍串行，分支之间并行；训练提供分支结构，推理维护分支可见域、位置和汇合后主序列 KV。是生成结构改变而非无损 speculative 验证，不证明可任意并行、去掉适配、消除汇合等待或保持串行输出分布。 |
| #351 [RetroAttention v1](https://arxiv.org/abs/2508.09001v1) | **准入，`INFER-KV-CACHE`。** [v1 §§3.3–3.4/Figs. 3–4](https://arxiv.org/html/2508.09001v1#S3.SS3) 复用后续步骤已取出的、此前未覆盖的 KV 页，补有限窗的历史 attention 输出，并重投影覆盖后层缓存条目。回写的是中间状态，不是已经发出的 token；不能据此声称与原逐位置因果计算等价，也不等免费。后续核页面历史、窗大小、额外算量与后续读取受益。 |

## 三项代表排除

- **#268 [WaveTS-M v1](https://arxiv.org/abs/2508.08825v1)：范围／迁移证据不足。** 完整题摘确有小波域表征、通道聚类与专家 gating 的核心模型改动；主要证据仍是八个时序预测数据集，未隔离可移植的 LLM 专家路由或运行时权衡。不写成没有创新。
- **#359 [Training-free Alignment Survey v1](https://arxiv.org/abs/2508.09016v1)：贡献层不收。** 完整题摘分类了生成前、中、后的现有做法及限制，未给独立机制、实证反驳或可换设计的比较，作为发现线索而非当窗候选。
- **#358 [2508.09014v1](https://arxiv.org/abs/2508.09014v1)：明确范围外。** 官方榜题名与 `cs.CV` 元数据已表明是半监督医学影像分割，未开摘要/正文，不把医学任务指标移到多模态基础系统主线。

## 两条漏选对照：建议作者各加入标准证据审阅

- **#98 [Beyond Ordinal Preferences v1](https://arxiv.org/html/2508.08486v1#S4)，`TRAIN-RLHF`。** Theorem 4.1 有具体反例：题内二元次序相同也能对应不同跨题强度，最偏好的可行模型可随之相反。是监督的可识别性问题，不是更大的偏好数据集；只在论文的模型偏好、可行集合和观测限定下成立，不否定所有序数训练效果。申报支付意愿只是一个带假设的测量工具，不是用户效用真值。保留该理论与实证切片分别核验。
- **#114 [Steerable Pluralism v1](https://arxiv.org/html/2508.08509v1#S4.SS1)，`PLATFORM-EVALUATION-SYSTEM`。** §4.1 先给同组候选按属性作相对评分，再把分数映射到显式目标向量；§5.3 Table 1 有独立评分/相对评分与 few-shot 的受限消融。改变的是用户目标如何进入评价与选择，不只是给现有偏好打标签；§5.1 的正确性分母是靠近构造的目标、排除同距项，不证明真实偏好或泛化，附录 Table 9 的每场景开销也不能省。v1 自注 AIES 收录；出版方文章页访问明确拒绝，停止且未绕取。日期依据是官方 New #114 和精确 arXiv v1，不借出版日期；本轮不声称期刊/会议记录已核。

校准终点：**原首批 6 项准入通过，3 项明确不收，2 项原列待判者建议补入**。后续只按对应机制与边界推进，不把本文算证据审阅、机构覆盖或写书许可；未签 DAY/FINAL。混元全渠道零请求；不用 Catchup，不重试出版方 denial，不取风险操作。只写本回执。
