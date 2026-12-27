# 2023-05-11 Daily 作者接力：首批准入

窗口为北京时间 2023-05-10；不代表独立复核。主线程可先校准本节，作者继续其余来源。

## 日期和原件

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230509&to=20230511&filter=statuscode:200&output=json) 返回实际抓取。[合并 `cs/new` 原件](https://web.archive.org/web/20230510012230id_/https://arxiv.org/list/cs/new) 回放 HTTP 200，页内 New、Cross-lists、Replacements 三段均标 `Wed, 10 May 23`，`show=2000`；目标为 5 月 9 日周二晚 EDT 名义公告、北京时间 5 月 10 日。直接目录日期不是当前摘要的提交史。读取范围为规定分类内模型、推理成本、训练、Agent 和多模态主题；全 CS 目录只作标题补检，不逐项关闭。
- 原作者缓存与重抓 `20230510012230id_` 的完整回放均为 1,111,190 字节，SHA-256 `4412d1d54a607052b0f8903c5e2f4890fad4712202572740a995b153ea49ffa3`。Replace 栏 `#502` 是 `2303.17564`，New / Cross / Replace 为 314 / 50 / 213，到 item577。请求 `20230510011918id_` 重定向到 01:22:30 回放且本次下载未完整，不把它作为另一份独立原榜。
- Google [Introducing PaLM 2](https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/) HTML `datePublished=2023-05-10T18:02:00+00:00`，落北京时间 5 月 11 日；不得计入本窗。同一报告家族的 [Google 技术报告](https://ai.google/static/documents/palm2techreport.pdf) 是下一日的首公开线索，待下一日独立复查，不用后来 arXiv 日期替代。
- ImageBind [CDX](https://web.archive.org/cdx/search/cdx?url=ai.facebook.com/blog/imagebind-six-modalities-binding-ai/&from=20230509&to=20230510&filter=statuscode:200&fl=timestamp,original&limit=15) 的 [20230509152101 原公告](https://web.archive.org/web/20230509152101id_/https://ai.facebook.com/blog/imagebind-six-modalities-binding-ai/) 实际 HTTP 200 gzip；解压正文为作者技术说明，图像为配对枢纽、其他模态不需要两两配对，并提供通向同家族论文的作者链接。该回放北京时间 05-09 23:21:01，给公开机制提供上界，不等首次发布时刻或当时 PDF 下载证明。[arXiv 精确 v1](https://arxiv.org/abs/2305.05665v1) 完整摘要已读，当窗原榜 New `#313`，精确 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2305.05665) 为 `arxiv.content/findable`，`registered=2023-05-10T01:07:21.000Z`。首版摘要证实同一枢纽机制；除非某组没在前日原文公开的实验对设计决定有实质改变，不以本窗 arXiv 收录重列。

## 首批准入建议：已读同期题摘，精确版本审阅待校准

| 材料 | 为什么值得核验 | 拟评分与 owner |
| --- | --- | --- |
| [FrugalGPT](https://arxiv.org/abs/2305.05176v1) | 固定路由把简单和难样本送给同一模型；用逐样本响应质量门控决定是否升级，并在预算下选择级联；改变网关的路由单位和成本核算。 | 2+3+2=7；`PLATFORM-GATEWAY`（Ch62），`PLATFORM-COST` 仅为成本交叉参考。拟 PRE：比较 Ch62 现有动态路由是否已说明逐请求结果门控、升级成本与同一预算/质量目标；不先请求写入数字。 |
| [MoT](https://arxiv.org/abs/2305.05181v1) | 不更新权重，把对无标签题目预推理得到的高置信轨迹持久化，到在线查询才检索；核验与随机/直接检索 demo 的差异及离线开销。 | 2+2+2=6；`AGENT-MEMORY`（Ch77）。 |
| [Comparing Foundation Models using Data Kernels](https://arxiv.org/abs/2305.05126v1) | 下游标签/指标未知时，用共同探针集合的嵌入关系比较模型；核验距离对选择/诊断的增量，并区分相关性与替代任务评测。 | 2+1+2=5；`PLATFORM-EVALUATION-SYSTEM`（Ch66）。 |
| [TidyBot](https://arxiv.org/abs/2305.05658v1) | 从少数归位示例先生成语言偏好，再在未见物品上复用，把用户适配与固定执行器划开；核验泛化与真实机器人差距。 | 2+2+2=6；`MULTIMODAL-EMBODIED-VLA`（Ch26），不是新控制器。 |
| [Large Language Model Programs](https://arxiv.org/abs/2305.05364v1) | 与单条 CoT 对照，将有证据的 QA 拆为多次 LLM 调用和程序控制；核验收益是否来自程序结构还是额外调用/证据。 | 2+2+2=6；`AGENT-WORKFLOW`（Ch81）。 |
| [SUR-adapter](https://arxiv.org/abs/2305.05189v1) | 短叙述 prompt 与高质量关键词 prompt 的语义错位，用配对语料和 LLM 蒸馏对齐扩散模型的文本条件；核验文本忠实度是否以图像质量为代价。 | 2+1+2=5；`MULTIMODAL-REPRESENTATION`（Ch23）。 |
| [Distilling Script Knowledge](https://arxiv.org/abs/2305.05252v1) | 分开“输出一组合理计划”和“按多项约束筛掉不忠实计划”，再蒸馏给小模型；核验约束忠实度和普通任务质量之间的关系。 | 2+1+2=5；`AGENT-PLANNING`（Ch79）。 |

## 代表性排除

- [A Framework for Designing Foundation Model based Systems](https://arxiv.org/abs/2305.05352v1)：同期摘要的新增是对预训练/微调、系统架构和负责任 AI 设计的 taxonomy；未揭示新机制或能改变取舍的对照，不能因贴合全书主题入选。
- [Revisiting Relation Extraction](https://arxiv.org/abs/2305.05003v1)：生成式实体关系的人工匹配优于简单 exact match 是该任务的具体评测问题；GPT-3 few-shot 和蒸馏到 Flan-T5 专用于标准 RE，没有足以改变项目核心机制的比较。
- [WikiWeb2M](https://arxiv.org/abs/2305.05432v1)：初筛排除已撤回，见下方定点补读；不要将初筛意见当成无对照。

## 第二批：重新划定准入，待独立校准

- [WikiWeb2M v1](https://arxiv.org/pdf/2305.05432v1#page=3)，`MULTIMODAL-REPRESENTATION`，2+1+2=5。相同 T5/ViT 基础栈下，对照 target section only 与额外整页文本/图像上下文：摘要 ROUGE-L 27.82→29.43，图像标题 CIDEr 148.53→158.19（表 2）；增量是上下文视图支持的两项条件生成，不是单独验证树结构字段。三个页面已读；v1 页眉 Wiki Workshop May 11 不改变 5 月 10 日 `cs/new` New 首公开。
- [Code Execution with Pre-trained Language Models v1](https://arxiv.org/pdf/2305.05383v1)，`TRAIN-PRETRAINING`，2+1+2=5。代码静态预训练看不到状态变化，改用良性 Python 程序的结果/执行轨迹作为监督；§6 表 3 的 curriculum 对照及长程序退化说明它是学习执行语义的训练任务，不替代真实解释器或沙箱。
- [Self-supervised Pre-training with Masked Shape Prediction v1](https://arxiv.org/pdf/2305.05026v1)，`MULTIMODAL-REPRESENTATION`，2+1+2=5。点坐标仍可泄露被遮盖的局部几何；改变 decoder 可读的邻域，才能区分重建容易与下游表示有用。§4.4 表 8/10 有相关细粒度条件；不批准所有 3D encoder 或下游任务泛化。
- [Style-A-Video v1](https://arxiv.org/pdf/2305.05464v1)，`MULTIMODAL-GENERATIVE-PARADIGMS`，2+1+2=5。原视频结构、目标风格、跨帧一致性是彼此竞争的条件；把相应约束作用到扩散采样，而不等价于逐帧风格化。§4.3–4.5 的相邻帧/输入帧/文本分别评估，局部消融含定性结果；不推生成效率通用结论。
- [A Case for CXL-Centric Server Processors](https://arxiv.org/abs/2305.05033v1)（代表性排除）：pin bandwidth/queueing 的机制有效，但具体对照为通用多核 CPU 服务器与 DRAM channel，不测加速器 HBM、LLM KV、模型调度或跨设备 spill，不能把此论文的倍率移到推理系统。一般并行容器 [CPMA](https://arxiv.org/abs/2305.05055v1) 的图负载也没有此桥梁。

## Books PRE 请求：FrugalGPT

`PLATFORM-GATEWAY` Ch62 [学习式路由](../../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用) 已有真实正文：紧邻 AutoMix v2 段落包含固定顺序与跳级、额外核验和全账/尾延迟；前面的 [请求预算](../../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设) 已区别预测与硬上限。不要另加级联总论。只评估在 AutoMix 段前补一个推理过渡：v1 §3 学习候选**顺序及各级停止阈值**，并在收到每级答案后评分；优化的是请求总体**期望**账单，不能代替每次请求/租户的硬 cap；对新流量需重验 scorer 和覆盖，首可用回复若已对外 stream 不作透明替换。后两句属于工程边界，非论文部署实证。v1 §4 表 2/图 3/表 3/图 5 与 §5 仅支持同数据任务上 API 标价的离线准确率—费用比较；不把 98.3%、训练成本或延迟当生产结果。若相邻正文已通过更直接命题给出上述同一层级区别，可改为已有覆盖；主线程决定 PRE、实际写入与独立 POST，作者不写 Books。

建议正文（插在 AutoMix v2 段紧前，供 PRE）：

> 对已具备资格的固定级联，还可以先离线分配哪里值得继续购买计算：[FrugalGPT v1 §3](https://arxiv.org/pdf/2305.05176v1#page=6)在请求总体的期望 API 费用约束下联合选择端点顺序和各级停止阈值；线上先收到候选答案，再用问题和答复的分数决定是否继续。低分只产生升级提议。在发出下一次付费调用前，入口仍须核当前租户及本请求剩余额度和 deadline，余量不足走预先约定的合资格回退或终止；离线平均达标不提供任一请求的硬预算保证。原对照只测固定任务和当时报价下的质量与离线 API 账单，不代表 scorer 在新流量上仍然校准，也不代签串行尾延迟。这里学的是固定路径上何时停，下面的联合路由则改变仍可选择哪些下一跳。

## v1 日期辅证和当前页信号

`20230510.datacite.json.gz` 的 [登记窗口](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-09T16%3A00%3A00Z+TO+2023-05-10T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 三页共 741 条全学科登记命中（不是当天论文总数），取得时刻 `2026-12-25T09:17:09.948748+08:00`。十个拟候选已在官方同期 New 去重；登记端多一份辅助身份核对，不借它推 Replace 或漏项不存在。FrugalGPT `Submitted v1=2023-05-09T05:11:02Z`，`registered=2023-05-10T00:55:53Z`；MoT `05-09T05:25:05Z`、`05-10T00:56:00Z`；TidyBot `05-09T17:52:59Z`、`05-10T01:07:11Z`（三者年份均为 2023）。CodeExecutor 的 v1 提交 `2023-05-08T10:00:05Z` 和登记 `2023-05-10T01:00:49Z` 跨可能公告日，不能用组合确立本窗，采用实际 New 原件。

当前未见首批精确 ID 的撤回标记。MoT v2、SUR-adapter v2+、CoScript v2+、TidyBot v2、Data Kernels v2+ 不替代首发 v1 审阅；版本号本身不证明重要或证明当天原件内容变化。

## 作者恢复点

首批七篇、第二批四篇已由主线程消息完成独立准入校准；全日报证据与 Books 仍需独立复核。继续检查相关 Replace 的精确版本与机构来源缺口；不把此接力稿作为 Coverage 或独立复核通过。

## Replace 定点核对与第三批

- **拟入选重要修订：[BloombergGPT v2](https://arxiv.org/pdf/2303.17564v2)**，同期 Replace 项；精确 v2 提交 Tue May 9 16:06:35 UTC，在官方同期列表中是 05-10 BJT 的替换，不把提交当公告。对照 [v1](https://arxiv.org/pdf/2303.17564v1)，v2 新增 Appendix C 训练编年（C.0–C.3，不重复评分模型家族）。C.0 严格未来验证切片在时间排序课程早期不能提供足够可行动的诊断信号；C.1 回到若干 step 但单独更改若干条件仍难消除 norm 上升；C.2 组合了 FP32 head、减 LR、重新 shuffle、不同 seed、warmup/rescale 等，约 42 天平稳但没有隔离哪项决定；C.3 平台时限导致重启和优化干预是不同事件，后者使用回滚、重排未见数据及改变 LR，并补 valpast 和下游对照。拟 owner `TRAIN-PRETRAINING`，不要把组合证据当单因子纠错、把 valpast 说成 held-out 时间段或改写 Ch35 的完整 checkpoint 恢复。待独立校准：重点只取“训练指标失效时保持可诊断验证信号”这个新增负面案例，并与 Ch28 的 [Gradient Clipping](../../../../../books/part-04-training-system/28-pretraining.md#gradient-clipping) 已有异常监控、学习率与重跑条件核是否有新的可采用差异。
- [MultiModal-GPT v1→v2](https://arxiv.org/abs/2305.04790v2) 与 [PreCog v1→v2](https://arxiv.org/abs/2305.04673v2) 精确 PDF 文本比较：前者只把项目入口描述扩为 code、dataset、demo，未披露新模型机制；后者只变作者脚注/联系行。两者不重列为首次公开。MultiModal-GPT artifact 本次并未验证新增发布事件；只有找到同期数据 release 才定点重开，不从论文链接文案补造 release。
- [Distinguishability Calibration v1→v2](https://arxiv.org/abs/2302.06198v2) 文本去版本行后相同；[Vision Language Pre-training by Cross-Modal Similarity Regulation v1→v2](https://arxiv.org/abs/2305.04474v2) 只改标题拼写。不是重要替换。
- [SeqDiffuSeq v3→v4](https://arxiv.org/abs/2212.10325v4) 的 §6.2–6.3、表 2–3 对照与推理条件没有显示新设计；QQP/一张 V100、batch 50、两边 2,000 steps 的 317s/89s 已在 v3。方法和附录文字重排不重列。
- [ReLM v1→v2](https://arxiv.org/abs/2211.15458v2)：仅比较良性评价方法的对应文字，v1 A.3 已有规范化的路径采样动机，v2 App C 的单独标题/图没有发明新方法；当前不据其他主题扩读。 [SLIM v1→v2](https://arxiv.org/abs/2302.06587v2) 的两阶段界融合、后续重排与 1800→500 ms/查询的市售 CPU 上相同失真区间在 v1 已有，不把写法重组归为本窗新算法。
- [Adaptive Machine Translation v2→v3](https://arxiv.org/abs/2301.13294v3)：BLOOM/BLOOMZ 与 GPT-3.5 的对照在 v2 已有，v3 补 prompt 样例与展开说明。 [ParroT v3→v4](https://arxiv.org/abs/2304.02426v4) 的抽取差异为四个被补的表格数值，未见重定义机制或主比较翻转；不把表格补齐当新训练事件。 [PATRON v1→v2](https://arxiv.org/abs/2209.06995v2) 的鲁棒性节与机制在 v1 已有，v2 的细分数据选择分析不作为新主张。 [GanLM v1→v2](https://arxiv.org/abs/2212.10218v2) 新增对比和附录，原方法、WMT16 的数据量曲线及 XSum 消融已见 v1；若新模型 baseline 改变适用性判断再定点重开。
- 未比较修订行为的边缘项不冒充证据；同样不从宽表或少数样本断言整数替换项都作了全文核对。按 §2 的主题限制，明确范围外应用、主题暂缓或用户要求避开的双用途题材不深入。

## Approved write readback: FrugalGPT

主协调已写[独立 PRE](BOOKS_PRE_INDEPENDENT.md)；在后续单点授权下，作者仅向 [Ch62](../../../../../books/part-06-ai-infrastructure/62-gateway.md#学习式路由先限制候选再优化效用) 插入批准段，单个 `SF-2023-ARXIV-2305-05176` 标记，在 AutoMix 段之上；保留原来已有的相邻改动。[非写作者独立 POST](BOOKS_POST_INDEPENDENT.md)已通过。

## Books PRE 请求：BloombergGPT v2

非作者已单独确认同期 `Replace #502` 与 v1 缺失的 Appendix C。`TRAIN-PRETRAINING` Ch28 [“训练仍在运行”](../../../../../books/part-04-training-system/28-pretraining.md#训练仍在运行与会得到好模型之间隔着多层证据) 当前先分 objective、data、update、system 等观测，再要求用 `run / checkpoint / step / data batch / rank` 对齐，然后推进到 continuation gate。现有段没有说明同为 loss 的近分布诊断和未来窗口择点不承担同一职责；拟在对齐段后、continuation gates 前嵌入一段，不改 Ch35。**待独立 PRE 明确批准和确认 Ch28 无其他 writer 后才写。**

> 对齐 step 还不够，验证样本与这次训练已经消费的数据相隔多远，也决定了 loss 能诊断什么。[BloombergGPT v2 的训练记录](https://arxiv.org/pdf/2303.17564v2#page=67)中，按时间排序的课程早段只见旧资料，严格未来的验证集仍适合检查面向未来的质量，但训练与验证曲线的间隙迟迟不能区分时间分布差异与优化停滞。团队保留未来切片，又在争议 checkpoint 上加测当时尚未消费的打乱语料尾段，并以更贵的 BBH 子集与 MMLU 检查能力趋势。该尾段来自训练人口，不是独立的未来留出；用于择点或干预的信号也不能兼作最终验收。这个案例说明应分开训练诊断、checkpoint 选择与独立终验，不证明回滚、降学习率或重排数据中的哪一步单独有效。

确版细读索引：C.0 [p.67](https://arxiv.org/pdf/2303.17564v2#page=67)，C.2 的多处联合改动与 C.3 切换理由/表 19 [pp.72–75](https://arxiv.org/pdf/2303.17564v2#page=74)；运行时 28 天限时重启不是优化干预的因果证据。

### BloombergGPT v2 实际写入与 POST 请求

主协调在对话中批准上述 Ch28 段及独占写入。已只添加批准段至 [Ch28 训练证据节](../../../../../books/part-04-training-system/28-pretraining.md#训练仍在运行与会得到好模型之间隔着多层证据) 第 2367 行，在信号对齐后、续训 gates 前；未改 Ch35 或相邻段。单个 `SF-2023-ARXIV-2303-17564`；`rg -l` 仅返回该章节，`git diff --check` 通过。原 C.3 段落以 115,500 附近的停滞为中心：固定约 105M tokens 的 2022 年 7 月验证与打乱训练总体的末约 105M 用途不同，后者只作为被测 checkpoint 的离线诊断。请非写作者对实际正文做 POST；没有自签或推定全日通过。

[主协调独立 PRE / POST](BLOOMBERGGPT_BOOKS_INDEPENDENT.md)均通过，Ch28 写入权已释放。此收据不代替整日复核。
