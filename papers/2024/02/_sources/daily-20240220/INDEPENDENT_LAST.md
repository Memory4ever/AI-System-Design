# 2024-02-20 Daily：末批 8 项独立准入与证据复核

复核者：Nash（非此日报作者）。仅核[报告 §3](../../20/README.md#3-候选与判断)当时稿序 15–22 及其 §4、§5，读取相应 Books 正文判断差额；未重核首批 14 项、全部来源或排除抽检，不签整日。**七个 v1 可保留准入：三项深入、四项标准。R407 的 v2→v3 技术差额已深入实核，但出现同切片可能窗前公开的具体线索，建议单独隔离其本窗重要修订资格，不移日期、不改写为母事件首发。八项均无 Books 写入要求。**

## 窗口与确版

源窗为 2024-02-19 北京时间，UTC `[2024-02-18T16:00Z, 2024-02-19T16:00Z)`。实读共享 [06:23:03Z 公告原件](https://web.archive.org/web/20240219062303id_/https://arxiv.org/list/cs/new)，SHA-256 `f08432b9c4609eddea17c315f879a427c52aaa5cbdae8af4df73d7ad6ca0a76f`，New/Cross/Replace 均标 `Mon, 19 Feb 24`，604 个位置止于 #604。仅复算八个 ID。版史链接下列均为 02-16 提交 UTC，不作为公告时间。没有从栏位推断全球首发。

| 原榜 | 精确版史 | 提交 UTC |
| --- | --- | --- |
| N128 | [2402.10517v1](https://arxiv.org/abs/2402.10517v1) | 09:06:06 |
| N179 | [2402.10631v1](https://arxiv.org/abs/2402.10631v1) | 12:27:15 |
| N243 | [2402.10770v1](https://arxiv.org/abs/2402.10770v1) | 15:48:33 |
| N252 | [2402.10787v1](https://arxiv.org/abs/2402.10787v1) | 16:10:38 |
| N254 | [2402.10790v1](https://arxiv.org/abs/2402.10790v1) | 16:15:01 |
| N301 | [2402.10890v1](https://arxiv.org/abs/2402.10890v1) | 18:45:58 |
| N306 | [2402.10896v1](https://arxiv.org/abs/2402.10896v1) | 18:54:47 |
| R407 | [2305.11738v3](https://arxiv.org/abs/2305.11738v3) | 08:17:39 |

## 逐项结论

### N128 Any-Precision LLM：保留，深入完成

[确版 §§4–6、Tables 1–2/4、Apps. D/F](https://arxiv.org/html/2402.10517v1) 的关键不是从任意已有低位产物临时重算，而是离线把非均匀种子聚类逐级细分，为每档确定重构值；父索引高位可选读，但还须用该档码本和匹配的位平面 kernel。Table 1 是 Llama-2-7B 同时承载 3–8 bit 六档的 8.4/29.9 GB，对手是分开部署六份，不是单档显存或完整服务状态。Table 2 的 4-bit AWQ 增位尝试从原生 5.59 PPL 退为 `INF`；App. D.3 的 3/4-bit 小 batch 低位例外不能抹平，且 kernel 与整模型吞吐分账。[Ch49 共同 Anchor 的逐格式验收](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#一个-anchor-artifact-支撑多格式不等于一次验收覆盖所有格式)和正文的「受限 input-graded 分支」实有分档、布局/consumer、实际读量及各档质量边界。建议按稳定判断标 `INFER-TENSORRT-LLM` 已有覆盖；本论文的非均匀层级码本和表值只作历史佐证，不外推原生硬件或生产 SLO。

### N179 BitDistiller：保留，标准完成，精确图注

[确版 §3/Alg. 1、§§4.2–4.5/Tables 1、3–6/Figs. 6–7、App. A.2](https://arxiv.org/html/2402.10631v1) 在低位 QAT 先改非对称分组裁剪，再以高精度同源 teacher 蒸馏。混合两方向 KL 的置信权重取少量训练批次的 teacher token 概率均值预计算，不是线上逐 token gate。g128 两位 LLaMA-2-7B WikiText-2 PPL 为 8.08，对 LLM-QAT 9.30、BF16 5.47；Table 4 的两位 MetaMath-7B GSM8K 51.02 低于 QuIP# 60.00，Table 5 换 13B teacher 未改善。Fig. 6 是多损失比较；Fig. 7 **确有保持其余配置仅将 CAKLD 换为 TSLD 的配对**，并展示 PPL/推理结果，不能用它概括全部损失对照。Table 6 单 A100 的估算/测量配置使用 2K 对 100K 训练数据，包含制样，不能当等数据、同精度的 kernel 性能比。[Ch49「训练、恢复与导出必须保留同一数值身份」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#训练恢复与导出必须保留同一数值身份)已有非对称 QAT 与目标产物验收；保留具体蒸馏反侧，仅报告。

### N243 自动评判可靠性：保留，标准完成，明确指标归属

[确版 §§3–4.3/Figs. 1–3、Apps. C.2–C.4](https://arxiv.org/html/2402.10770v1) 在英/瑞典语同一输出上比较人评、词面和有/无参考的 GPT-4。§4.2 的 0.60/0.52 是 **英语/瑞典语 ROUGE-L 对人评的 Spearman ρ**，不是 GPT-4 有/无参考之差。§4.3 带参考的 GPT-4 英语短/长答分别 0.93/0.52，瑞典语 0.92/0.57；开放生成中参考可能压低合理不同表述，改写任务也有判分偏宽。原文英语总体在本节先报 0.83，去参考段回引 0.84，不把两处硬拼成精确的统一下降值。正确性分析非三维人评认证。`PLATFORM-EVALUATION-SYSTEM` [Judge Agreement](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)已要求绑定人口及切片，[Reference 节](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-的来源与支持关系必须先被审查)已要求同项检验有无参考、合法替代答与人审；建议稳定判断已有覆盖，具体语种结果仅作报告证据。

### N252 EdgeQAT：保留，标准完成

[确版 §§4–5.4、Tables 2–3、Fig. 5](https://arxiv.org/html/2402.10787v1) 把低位 attention 中间行为纳入训练约束，再按 token 重要性选 4/8-bit activation；质量表的固定位宽与 Fig. 5 的动态分配不是同次测量。Table 3 LLaMA-58M W4A4 同微调配方，(Super)GLUE 平均 68.6/67.0/71.0（本法/LSQ/FP16），RTE 53.5 反低于 LSQ 57.5。§5.2 的 OnePlus 11、RPi 5 llama.cpp 与 U280 预载 HBM 的 FPGA 测量，线程、预载、非线性浮点路径与计时口径不同；不能把动态档位质量表和硬件时间合成「同口径端到端提速」。[Ch49 数值身份](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#训练恢复与导出必须保留同一数值身份)已拆训练、位宽、实际后端精度和回退；本次不支持把代理阈值或端侧局部数字写成通用配方，仅报告。

### N254 BABILong：保留，深入完成

[确版 §§2–5/Figs. 8–10、App. A/Table 2](https://arxiv.org/html/2402.10790v1) 把多条支持事实插进书籍噪声，要求区分读进、定位、组合和资源。RMT 逐 512-token 段更新 16 个记忆 token；RMT-R 另保存过去段的全部记忆状态，以查询回读，存量随段数增长，不是常数总状态。GPT-2 137M 逐任务课程训练；1M 及以下用整测试，10M 只用前 100 样例。App. A/Table 2 的单 A100 80GB 的 1,000 样例 4k/1M 为 4/315 分钟、含输入处理，是 **RMT**，不能移到 RMT-R 或实时 SLA；GPT-4、Mistral/RAG 与专训模型也不是等训练、检索及延迟条件。`MODEL-LONG-CONTEXT` [四种能力](../../../../../books/part-02-model/22-long-context.md#先拆开四种能力)与「长上下文容量必须同时声明计算、状态与读取合同」已明确容量、组合任务和显式历史分开，建议已有覆盖；只保留有限长噪声反例，不写通用 10M 能力。

### N301 规划树搜索与判别器：保留，深入完成

[确版 §5/Fig. 3、§7/Tables 3–4、App. B](https://arxiv.org/html/2402.10890v1) 的准入是判别质量和打平对复杂搜索的条件反例，不是新增树搜索。模拟 oracle 的 `τ` 控制扰动，不是真实 judge 的上线准确率；其 10–20 倍耗时仅属这一搜索实现。Bird、`τ=1` 的 25 个仅迭代纠错成功、树搜索未成功的例子中，12 个出现前缀评分相同，不能报作总体错误率。实测同观测增强 CodeLlama-13B-FT 的树搜索/重排是 Spider 67.5/70.3、Bird 21.7/23.7，不能说观察增强后就保证树搜索赢；数学 oracle 的收益亦未稳定达到显著。可执行性只是一项诊断，不等语义正确或生产权限。`AGENT-PLANNING` Ch79 [「反馈复用与 incumbent 接受权」](../../../../../books/part-07-agent/79-planning.md#反馈复用与-incumbent-接受权)已有 verifier 弱/成本高时的固定单路径退路、分支预算和外部证据剪枝；局部打平的数据不支持可复用的门槛，仍仅报告，不纳外部执行或复现流程。

### N306 PaLM2-VAdapter：保留，标准完成

[确版 PDF §§3.3、4.2–4.5/Fig. 2/Tables 2–4](https://arxiv.org/pdf/2402.10896v1) 实取 200，并对读[同确版 HTML](https://arxiv.org/html/2402.10896v1)。约 108M 的小 PaLM2 先在图文对齐阶段作直接受监督解码器，再加一层 perceiver resampler 成为冻结视觉端与更大 LM 之间的 adapter。Table 2 同 ViT-B 观察第二阶段收敛 60k/250k 步、COCO CIDEr 83.0/81.4；不能扣除第一阶段、既有预训练、不同每步计算和参数组。Tables 3–4 分开同 adapter 架构的初始化与阶段性监督、再看 resampler 类型/深度；六层并不单调更好。[Ch23「modality-specific encoder + projector」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 现文已拆 encoder 保留、connector 交付、语言端消费与监督；小模型角色转换是具体历史方案，所测收益不具通用成本边界，仅报告。

### R407 CRITIC v3：技术差分深入完成，本窗重要修订资格暂缓

[v2 PDF](https://arxiv.org/pdf/2305.11738v2)已有工具反馈和误改个例；[v3 App. D.2/Tables 6–7](https://arxiv.org/pdf/2305.11738v3#page=24) 新增的是两组错误诊断的量化。Table 6 是 HotpotQA 100 个抽样案例的人工分析，自动 F1 的漏判和改坏初答与真实推理错误不同；49% 是作者在 CRITIC 错误样本中的三类标签问题，不是全库比例。Table 7 GSM8K 1,319 例、非 oracle：初错 363 → 仍错 246，修回 117/363 ≈ 32.2%；初对 956 → 改坏 41/956 ≈ 4.3%；14.3% 是 41/287（最后仍错人口），不能代初对分母。`AGENT-REFLECTION` [继续反思的干预净值](../../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值)已逐项写修对率、误改率、初答分母和额外调用预算。即使归窗差额成立也没有必要 Books 写入；仅保留限定评价，不采用执行或复现流程。

**归窗保留点：** 02-19 的 arXiv Replace #407 确认，不重评母事件。同切片亦实见于 [ICLR 现存附件](https://openreview.net/notes/edits/attachment?id=2obldDZSzy&name=pdf)，但 [02-24 ICLR 论坛回放](https://web.archive.org/web/20240224161122id_/https://openreview.net/forum?id=Sx038qxjek)只证明窗后页面状态：`odate` 为 2023-10-13T16:17:52.796Z、`pdate` 为 2024-01-16T13:15:03.614Z、`tmdate` 为 2024-02-23T08:01:21.440Z，不能用公开旧 note 的时间给当前 PDF 定时。另实读 [2023-12-28 的公开 ALOE 论坛回放](https://web.archive.org/web/20231228173557id_/https://openreview.net/forum?id=WSrRF5Wy6v)：`readers=[everyone]`，该快照的 note 在 12-07 修改，载固定附件 `/pdf/b6bd6648a16db970efd6aba61321936c1fde6fa2.pdf`。搜索索引对可变的 `pdf?id=WSrRF5Wy6v` 展示了同一 Table 7 数字，足以形成具体早稿复议线索，**不能**证明这些字节就是 12-28 的固定附件；固定附件直取 403，按该快照 URL 回放 404，当前查询 API 403。暂不将 D.2 投影为本窗正向新增。只有恢复固定 ALOE 附件、当窗前同论坛可定日附件或可定位同切片的同期公开作者回应时，才重查 Tables 6–7：已见同切片则去重；确证窗前版本无此差额且无其它具体早稿冲突，则恢复本窗重要修订，不重评分。

## 交接

七项保留原公开日期及现有分数；作者优先同步 BitDistiller Fig. 6/7 的区分、N243 的 ROUGE-L 指标归属，以及 R407 的定点归属保留。只写本回执，未改日报、Books、其它复核回执、候选日期或共享状态。未执行实验或复现，不替代首批及日级复核。
