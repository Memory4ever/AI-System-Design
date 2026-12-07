# Daily 2025-03-15：独立准入校准

复核者为主会话 Codex，非本日报作者。北京时间 2025-03-14 独立窗口；以下为首批校准，不签正式证据、实际 Books 或整日。不按报表数量反推准入。

从 [03-14 CS 原榜](https://web.archive.org/web/20250314032211id_/https://arxiv.org/list/cs/new)实际响应独立提取标题、原始 New 编号及 ID；可复算三分段 498、58、331，但不是已审数。逐读下列六份精确 v1 官方题摘：

| 条目 | 准入结果与后续证据约束 |
| --- | --- |
| #46 [MoE-Gen](https://arxiv.org/abs/2503.09716v1) | 3+2+2=7，通过。旧状态按请求以小批推进，所提改动是把 token 驻留在 host 按模块积累、在计算/传输间安排不同批规模；非通用 EP。核实际取批、模型与系统对照、完整传输及离线负载，不能将题摘倍数外推在线 SLO。 |
| #80 [Scaling Laws for DiLoCo](https://arxiv.org/abs/2503.09799v1) | 2+2+3=7，通过。不是重报低频同步算法，针对固定计算下副本和 token/超参改动如何改变可用训练点；分别核固定计算、固定 token 的比较以及拟合和网络实测分母。 |
| #246 [Gumiho](https://arxiv.org/abs/2503.10135v1) | 2+2+2=6，通过。目标验证截断赋予早 token 不同影响，有具体取舍：串行 Transformer 承担早位、并行小头承担晚位。标准核每段成本与总体速度、校验方式，不将多接受解释成随意改目标分布。 |
| #304 [Numerical Error Analysis](https://arxiv.org/abs/2503.10251v1) | 2+2+3=7，通过。前向舍入传播界及其可测试条件挑战把单算子误差直接视为模型风险的做法。读适用于拟采用结论的误差模型和实验，不由摘要导出训练不稳定的归因。 |
| #27 [Proprietary Accelerators 综述](https://arxiv.org/abs/2503.09650v1) | 排除成立，非因体裁；全题摘只有定性硬/软件归纳与下一代建议，没有可核的新设计不变量或推翻原判断的同口径对照。 |
| #279 [MouseGPT](https://arxiv.org/abs/2503.10212v1) | 排除成立，模型应用于动物行为的姿态／开放词汇标注和解释，暂缓的领域项目，题摘未提出足以改变项目主线的独立表示或系统机制。 |

附加两个彼此独立的 Anthropic 发布通过准入：早期 Research/News 实页原 `publishedOn` 分别为 `2025-03-13T16:00:00.000Z` 与 `2025-03-13T16:24:00.000Z`，北京 03-14 00:00 和 00:24；迁移后页面当地日标不否定。独立阅读 [审计正文](https://www.anthropic.com/research/auditing-hidden-objectives)的盲化评估与目的、[API 正文](https://www.anthropic.com/news/token-saving-updates)的三个更新范围：

- 审计 2+2+3=7。可核增量是已知失效机制、独立盲查、不同证据可见性的防御评估设计；检查根因与表象、团队可用访问权限、合成设定及小样本，绝不提供隐藏目标训练或规避审计方法。
- API 2+2+2=6。Claude 3.7 Sonnet 当时的直接 API 将缓存读取从 ITPM 中剥离、OTPM 不变，并让断点读取最长已缓存前缀；不要把不同云入口、写缓存与读取、限速与收费、同次介绍的工具 beta 算成同一适用域。定点核正式变更以及原 Books 是否已有这一限速口径，比起厂商声称的峰值倍数，优先保接口约束。

首批上述 6 个具名事件与 2 个代表排除可按原分档推进。具名时点、后续组、四项历史版本差分和实际来源边界仍分别复核，不把这里当本日终验。

## 首六项正式证据副读

复核者：独立 Codex，非日报作者。只核北京时间 2025-03-14 窗口 [日报 §4](../../15/README.md#4-证据与知识整合)首六项及下节三个具体拟段；复用上节六项准入和两排除，不重查日期、来源或原榜池。**首六项的必要证据通过。** MoE-Gen 与 DiLoCo 的 Books 处置见窄 PRE，其余四项维持「仅报告」。

- **#46 MoE-Gen，深入通过。** [v1 §§4.2–4.4、Fig. 6、§5 Tables 3/4/6](https://arxiv.org/html/2503.09716v1#S4)确认同层积累多个 attention 微批的结果再做 expert、依现有路由执行与前取；CPU 可分担 self-attention，不接手整层。C2 是单 A5000 24 GB、AMD 7453、512 GB host；Mixtral-8x22B 的 MMLU `23/18/18 h` 和 GSM8K `115/12/8 h` 比较按 DeepSpeed/G/H，含模型加载，`115 h` 等超 24 小时格为部分数据估计，星号基线是作者重实现。Table 6 是另一组固定长度离线 decode：512/256 下 Mixtral-8x7B G/H `195/469 token/s`，DeepSeek-V2-236B `31/31`、所用 CPU split 为零，不能把 H 标签当作实际 CPU 路径。Fig. 4 是取数流量反侧而非全链计时；小数据集/HBM 有余可保 GPU KV，不能由局部吞吐推线上尾延迟。
- **#80 Scaling Laws for DiLoCo，深入通过。** [v1 §§3–6、Tables 4/5、App. A](https://arxiv.org/html/2503.09799v1#S3)默认 `D=20N`，固定 N、D 时翻倍全局 batch 意味着串行 inner steps 减半。论文对 DP 和 DiLoCo 都做选优，`M=1` 不发生跨副本通信但仍有 outer 更新；它隔开通信是否存在，不能把选优后的所有 loss 差唯一归给 outer optimizer 或对 `M>1` 作通信因果估计。DP/M2/M4 的 2.4B `2.326/2.323/2.332` 与用预测超参实训 10B `2.090/2.086/2.096` 对得上；Figs. 3–5 的较大 batch 反侧不是同质量墙钟。§5.1 从原最优点固定 inner lr/batch 再扫 H/outer lr，§5.2 用 Dolma 训练仍 C4 验证；Figs. 6/12 的墙钟来自模型，不是 WAN 实测。
- **#246 Gumiho，标准通过，仅报告。** [v1 §§3.2–3.3、§4/Table 1/Fig. 4](https://arxiv.org/html/2503.10135v1#S3)的前位排序论证要求固定总接受概率等假设；同一个两层 Transformer 串行两次，再用五个并行 MLP，FTA 是额外成分，不能把主表收益全归给头布局。Vicuna-7B 单 MI250、T=1 六项平均相对 AR 加速 `2.37×→2.52×`、每轮接受 `4.16→4.23`；MT-Bench/T=0 的 2→3 层虽多接受却更慢，异构串行头也失去该实现的 KV 共享。[Ch48 候选覆盖与验证开销](../../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-结构必须同时优化-coverage-与-verification-waste)已有前缀存活、target 提交和实际验证全费，不采用固定头数或任意随机路径精确性。
- **#304 Numerical Error Analysis，深入通过，仅报告。** [v1 §§4.4–4.5，Remark 4.18、Lemma 4.29/Theorem 4.30、Figs. 3–4](https://arxiv.org/html/2503.10251v1#S4)保局部舍入与上游扰动的分账、逐分量条件及一阶小舍入模型；Fig. 4 的 `d=n=D=10`、随机 1,000 次不是部署 kernel 或训练 spike 对照。独立复算：`Wk=Wq=I` 时，`(1,1)` 与 `(1,-1)` 的点积 0、绝对值分子 2；后者改 `(1,-1+ε)` 时分母非零但比值为 `(2-ε)/ε`（`0<ε<1`），谱值没有变化。故不只正交零点，近零分数也否定该无条件简化；不要把此处疑点扩大成其他有条件组合界均无效。[Ch14 数值与实现](../../../../../books/part-02-model/14-self-attention.md#数值与实现边界)和 [Ch17 归一化](../../../../../books/part-02-model/17-transformer-layer.md#normalization-控制什么)已分算子与实际验收，不收谱界为生产门槛。
- **Anthropic 盲审计，深入通过，仅报告。** [官方技术 PDF §4.1–4.2/Table 1 与 §5、§7](https://assets.anthropic.com/m/317564659027fb33/original/Auditing-Language-Models-for-Hidden-Objectives.pdf#page=8)支持两阶段诊断、根因和超过 90% 同因预置行为的分指标评分；给资料的三队定位，Team 3 实际只用黑盒访问模型但可看训练资料；仅 API、无资料或权重的 Team 4 未定位且识别不足 15%。一次分组调整、不同人时与阶段时限、单一构造案例不支持权限/工具的因果优先级；事后验证部分证据可由数据检索复得不等盲检成功率。[Ch66 发布证据界线](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#发布验收要区分评估意识诊断与罕见风险证据)已有诊断与放行分责，只采防御评价，不复写训练隐藏目标、攻击或规避过程。
- **Anthropic Token-saving API 更新，标准通过，仅报告。** [当次官文](https://www.anthropic.com/news/token-saving-updates)把 Claude 3.7 Sonnet 直连 Anthropic API 的 cache read 不计 ITPM、OTPM 不变与另一个断点最长前缀改动分开；只有后者官文也明确写 Vertex AI。不限速不等免费、不覆盖 cache write、也不把现行模型矩阵回填。实读 [Ch62 入口预算](../../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)、[Ch45 前缀口径](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#可复用前缀的-admission-与命中口径)及 Ch70 的逻辑输入/实际重算/账单分账；此渠道政策不改一般机制或 SLO。

## 三处狭窄 Books PRE

比对 [BOOKS_HANDOFF 原拟文](BOOKS_HANDOFF.md)、ROADMAP owner 和磁盘两肩。下述为证据与拟采用范围的 PRE，**不授写权、不认整合、不是 POST**。

- **Ch56 `INFER-SCHEDULING`，PRE 通过。** 仅在 [Expert 就绪段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#expert就绪状态可以驱动层内请求调度) Bevy 的 `SF-2026-ARXIV-2611-04794` 之后、[跨层 Ready Set](../../../../../books/part-05-inference-system/56-inference-scheduling.md#ready-set-可以跨层也可以下沉到-device)标题之前，一段。左肩的小并发是尽早推进 ready 请求以暴露真实缺失，右肩跨层重叠；差额是离线先等多批、使同层 expert 达到不同于 attention 的批宽，不改路由或改为 EP。保离线、等待/驻留和装载、双向链路与整批清空；CPU 分担以避免搬运后的完整关键路径（含抢 PCIe、缓冲与 CPU 时间）为判断，所测 DeepSeek-V2 为零反侧。Fig. 4 的较小负载/容量反侧与在线 SLO 回退必须保留，不抄倍数。
- **Ch36 `TRAIN-DISTRIBUTED-TRAINING`，窄 PRE 通过，落笔收紧归因。** 仅在[局部更新与聚合](../../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)的 `SF-2025-ARXIV-2509-10439` 之后、[SparseLoCo 锚](../../../../../books/part-04-training-system/36-distributed-training.md#sparselo-co-outer-momentum)之前，一段。左肩已负责 inner/outer/H 联调与恢复，右肩是有损同步/外动量，新增的是 `M=1` 无跨副本通信的两层优化对照与同 token 的 batch/副本容量迁移。把拟文「检查外层更新本身」限为「检查无跨副本通信时的两层更新」，不把不同选优配置的差看成 outer-only 或通信净效应。保 M4 对 DP 的质量反侧、墙钟是模型、同质量调参和运行全费及原 DP 退路，不改 Ch7 或已在章中的公式。
- **Ch23 `MULTIMODAL-REPRESENTATION`，#587 证据与技术 PRE 通过；写入仍待协调。** 原榜 #587 直链 v3；[v2 §§2.1–3.4](https://arxiv.org/html/2402.14327v2#S2)已有单次 DirectSAM 边界预测、SeqAE 与框位置，Phi-2/CLEVR 下游实测用的是 MobileSAM-v2；不能把「一次边界预测」或「位置分开」本身当本版首创。[v3 §§3.2.3、5.1](https://arxiv.org/html/2402.14327v3#S3)、Table 1/Fig. 6/App. D 支持新增阈值种子+watershed 得到全图非重叠归属、mask 内内容特征池化与框/缩小框内形状。V100 32GB＋30 CPU 核、每进程 batch 10 的 `17.1 FPS / 9.0% GPU` 仅 tokenizer；CPU 分区占大头，小字/细丝及区内细节保不住，下游最大 1.7B；随机丢 patch 对比丢小区域不是同删除策略。仅在 Ch23 的 T-REN `SF-2026-ARXIV-2604-18573` 后、「高维视觉 teacher 能读出语义」前；左肩是 query 池化，右肩是 codec 监督位置，本段不改两侧也不移入 Ch24。以全覆盖仅为像素归属、内容质量和净成本另验为限。**Ch23 优先归 04/04 Slow-Fast 专属写权，03/15 不写；释放后须定点回读实际两肩、协调且再交 POST。**

本次只追加本日独立回执。当前主稿 V3 校验通过仅为格式；未改 README、STATE、Books 或 handoff，未复核其他正式候选、来源停点或整日，也未访问混元、使用 Catchup 或改 Git 索引。

## Ch36 与 Ch56 实际写后复核

复核者：主会话 Codex，非日报及这两段 Books 作者。核对工作树中本日两个 marker 的实际 hunk、左右全文、通过的 PRE 和两份精确 v1。下列两段 **实际写后通过**，与其他报告、其他改动或整日终验无关。

- **MoE-Gen · `INFER-SCHEDULING` [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#expert就绪状态可以驱动层内请求调度) 实际 1196 行。** 保留 Bevy 小并发 ready 路径和下一节跨层 ready set，只在原位置插入一段。实文用多批同层 expert 工作与较小 attention 微批分开，按 [v1 §§4.3–4.4 和 §5 Table 6](https://arxiv.org/html/2503.09716v1#S4)保原路由、搬权重与驻留费用；Table 6 的受测 DeepSeek-V2 路径 CPU 分摊为零，并非 H 模式总能省时。完整关键路径明确纳入 CPU、缓存及链路竞争，低负载仍可保 ready 路径；未引入倍数或线上 SLO 结论。
- **Scaling Laws for DiLoCo · `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) 实际 1957 行。** 在既有 `H`/inner/outer 联调段与 SparseLoCo 段之间只增一段。实际按 PRE 写一副本不发生跨副本通信，仍有两层更新；[v1 §2.2、§4 Tables 4–5 与 Appendix A](https://arxiv.org/html/2503.09799v1#S4)支持分开给质量/配置和模型估算墙钟。不同独立选优配置的差额没有被单归因给 outer 或通信，M=4 的质量反侧、设备调参全费与 DP 退路仍在。

未签 Ch23 的写后与其他候选、来源；不能从两段通过推断本日通过。

## Ch23 EPOC 实际写后复核

复核者：主会话 Codex，非本日及该段作者。**#587 的 [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 实际 POST 通过，只限第 916 行新增的一段。** 重新读盘：左侧为 T-REN 查询式区域池化及 marker，右侧为 codec 瓶颈的语义监督；实段插在两者之间，与 [BOOKS_HANDOFF](BOOKS_HANDOFF.md#ch23整图分区与区域内容分责) 原拟文本逐字相同且仅有一处。工作树整章 SHA-256 `89b3896659a858a4579e905e13d44ed91b19ff6e87f0595139fa4367c4f3f2f9`，在内存去掉实际段及紧随空行后为写前 `f0ed2994a26fed6612927e77563ca3f945fb1578f030f642245f2d1e72021588`；该次写入未改两肩或先前 Slow-Fast。

实际段与 [v3 §3.2.3](https://arxiv.org/html/2402.14327v3#S3)、[§5.1](https://arxiv.org/html/2402.14327v3#S5.SS1) 和 Table 1 的机制/成本边界匹配：全图分区解决每个像素归属，不证明边界正确或所有细节可恢复；同分区的内容、位置、形状分责，不与 query pooling 或 codec 监督合并。保分割及下游分验、CPU 分区和回读费用，以及小字、细线、内部结构失配时的原图/固定 patch 退路，不拿原速度数据作端到端保证。该处写权可释放；Gumiho 维持仅报告。本签收不代剩余候选、来源或整日。
