# 2025-07-16 Daily 作者交接 / 独审索引

[作者稿](../../16/README.md)。固定窗口 2025-07-15 北京自然日。主会话非作者重解析官方归档，首批核六篇精确题摘并保留，确认 07586 为 Replacement、09834 为不同 ID 的 Cross；第二批逐项核 08838、09424、10178 精确 v1 abs；第三批逐项核 08960、09075 精确 v1 题摘。三批只签准入及事件身份。原 14 项证据和三处实际写后沿用报告与[独立回执](./REVIEW_AVICENNA.md)既有结论。2026-11-23 仅续跑[普通排除三项](#普通排除局部重开)，不代签受影响日级范围。

## arXiv 窗口与筛选

- [用户给定的 Wayback availability 请求](https://archive.org/wayback/available?url=arxiv.org/list/cs/new&timestamp=20250715120000)返回无快照及 timeout；以同一入口的完整 HTTPS URL 查询拿到[定位响应](./arxiv-cs-wayback-availability.json)，随后取回[官方 CS 当日原页存档](https://web.archive.org/web/20250715120035id_/https://arxiv.org/list/cs/new)。这是本地 [HTML](./arxiv-cs-20250715-wayback.html) 的直接来源；HTTP 200，SHA-256 `4fe02b35a4189f9bfa1cfee28a0fe666ff758542fdca9e6b2a8b655bd8331a6c`。页面自身显示 Tuesday, 15 July 2025，原段为 New 1–796、Cross 797–904、Replacement 905–1444，同一榜内去重 1,444 个 ID。用的是公开通告日，不是处理日、提交日或版本更新日期。不使用 Catchup。
- 复算：以[已存在的 OfficialList 解析器](../daily-20250712/parse_official_day.py)读取本页、按 section 去重 ID，对 subjects 匹配清单的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 得 597/69/441；不使用旧日筛选数据。第一层发现词在这些记录标题上匹配（不区分大小写）：

  `KV cache|prefill|kernel|LLM inference|model serving|parallelism|collective communication|throughput|compiler|quantization|speculative|GPU|multi.?agent|tool call|tool learning|RAG|vision.language|speech foundation|language model|diffusion|world model|post.train|reinforcement learning|distill|reasoning|LoRA|multimodal`

  匹配 New/Cross/Replacement 为 166/10/121，是标题路由规模，不是全文初筛数。第二次对同分类的 New/Cross 加看 `flash attention/kernel/serving/multi-agent/tool call/speculative/policy optimization/quantization/training latency/memory bandwidth/evaluation`，读具名题摘，另按榜注的撤回、错误、修订说明和涉及的采用链定点核版本。收尾回核此前的 08960、09871、09075，以及命中纠错词的 09116、09331、2504.21018、2506.04526；不扩大到普通宽榜。最终在索引末尾给实际入/排/隔离人数。2026-11-22 对本表 11 个 New 的官方现行 abs 轻检，11/11 原页成功，无显示撤回或勘误提示；保留题中所有明确版本差和 v1 原证，没有用现行提交字段替代当日公告。页面到 1444 停；独审可抽查路由遗漏但不把全部题名当逐篇队列。
- 已逐项有结果的拟入项见下表；普通排除、实质修订与安全信号分开。未列出的主题命中未被宣称已解决。

## 校准后证据

| 家族 / 本地精确证据 | 独立复核应核的地点与边界 | 当前 owner 比对方向 |
| --- | --- | --- |
| [08833 v1](https://arxiv.org/html/2507.08833v1) | Table 1 A100 分项、Table 2 A6000 墙钟和质量。四个量分别核：trainable 参数、forward、backward、wall time。冻结权重不等于不传播激活梯度；上层 PaCA 与 LoRA 不是等算法比较。 | `TRAIN-LORA` [Ch30 实际正文](../../../../../books/part-04-training-system/30-lora.md#L149)；Avicenna POST 进行中。 |
| [09019 v1](https://arxiv.org/html/2507.09019v1) | §2 把一条请求的 TPOT 定义为 `T_d/N_d`，TBT 每个后续 token 观察一次。[图 3a](./09019-F3a-TBT.svg)不是请求比例，[图 3b](./09019-F3b-TPOT.svg) P50/P99 不是 token 间隔的分位。[图 3c](./09019-F3c-fluidity-TTFT.svg)确有 Fluidity Index 和 TTFT；图注是 0.25 QPS、ShareGPT4、Llama‑3 70B、4×H100。 | `INFER-REQUEST-LIFECYCLE` [Ch42 实际正文](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#L244)替代拟 Ch66；Avicenna POST 进行中，不在其他章重复。 |
| [09138 v1](https://arxiv.org/html/2507.09138v1) | §3–6，图 16 是独立检索调用的动态分块/流水测量，不是端到端速度；图 18 是高 CPU 压力下部分 GPU 索引和命中率。再核语料、拓扑、检索完整性与质量是否分开。 | `AGENT-RAG` Ch76，检索与生成之间的执行责任；不因架构类比给 Ch56 再写一次。 |
| [10069 v1](https://arxiv.org/html/2507.10069v1) | §3.2–3.3、§4.1、图 8/9 与附录一致性。比较视觉表示搬移、prefill→decode 的 KV/隐藏状态与弹性抢占的 KV 搬移。模型自称比特复制等价不等于给出成本或跨设备故障实测。区分 ms/token、请求延迟、吞吐与轻载派生 SLO。 | `INFER-SCHEDULING` Ch56，对照按模态分级与资源实测的现有论点；只取新增的实例调整与移交条件。 |
| [10532 v1](https://arxiv.org/html/2507.10532v1) | §4.2 图 1 是旧题和新基准的补全探针；§4.3 图 7 在新生成算术题比较奖励，核样本、对照、Max@16、模型切片及标签噪声。不能从结果识别原训练污染，不能说新任务等价旧题。 | `TRAIN-GRPO` Ch33，受控复测和到达预算；不是对训练谱系的修订。 |
| [09884 v1](https://arxiv.org/html/2507.09884v1) | §3–4/T1–3，只核通用数学验证协议和分母，核共用答卷、人工标签、final-only/full、8/4k、样本平衡和 precision/recall，不取其他学科操作或下游保证。 | `PLATFORM-EVALUATION-SYSTEM` Ch66，判分器看到了什么与判分成本。 |

第二批已准入，以下是给独立证据复核的精确定位。未取全附件或新版本。

- [08838 v1](https://arxiv.org/html/2507.08838v1) / [精确摘要](https://arxiv.org/abs/2507.08838v1)：§2.3 与 §3.1–3.2/Eq. 6–9、Alg. 1 区分 ratio 与新目标，且实际负权项不继承理想推导的单调保证；§4/Table 1–3 和 Appendix B.5 区分似然前向计数、短墙钟测试、FLOPs、SFT 与 rollout。主实验 `β=0` 不等一般算法无参考 proposal。 [07-10 日期缺口](../daily-20250710/DATE_GAPS_20261115.md)仅有上/下界，未列入其正文候选；原范围冻结，本日报使用实取榜单 7/15 New。拟唯一 `TRAIN-GRPO` Ch33，不重复写 Ch24；不采用当前页 wd1++。
- [09424 v1](https://arxiv.org/html/2507.09424v1) / [精确摘要](https://arxiv.org/abs/2507.09424v1)：§3 统一评分/选子集流水；§4.1/§5.1/Table 2/Fig.2 是选数据并训练后的任务指标和选择成本，§4.2/§5.2/Table 4/Fig.3 仅取混合过滤 AUPRC 与安全样本误判，§4.3/§5.3/Table 5/E.6/E.8 分开支持数据的检索和去除后再训练；参照数据、预算、标签均不跨任务共享。安全只看非操作性评价，不纳入题例。冻结[旧 W28 索引](../../weekly/README.md)的同 ID 条目，本地缺周正文、精确日期来源和旧采用段，未把索引当作实际来源或删改原归属；当日 7/15 New 仅签 arXiv 公开事件。[正式 NeurIPS 卷](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e1ebda145808ca45774993fb67314894-Abstract-Datasets_and_Benchmarks_Track.html)不倒填本窗。拟 `PLATFORM-EVALUATION-SYSTEM` Ch66。
- [10178 v1](https://arxiv.org/html/2507.10178v1) / [精确摘要](https://arxiv.org/abs/2507.10178v1)：§3.1/Fig.3 是现成 A100 的 workload 分析，§4/Fig.5–6 是容量、面积与量化反侧，§5.2/Fig.8 是两 bank 共享 SPU；§6.1/§6.2/Fig.12 与 Table 2–3 区分架构仿真、模型质量与 RTL 缩放，均不叫 Pimba 芯片实测。精确 abs 的 3.2× 与同 v1 HTML 摘要/§1/§6.2 Fig.12 的 4.1× 均声称 GPU 对照的吞吐上限；Fig.13 另有 3.2× 的 RetNet 时延结果，不是对摘要的勘误。只采用状态读写/共享单元机制，明确排除矛盾上限，若收到原口径只定点重开数字，不要求新版本或全附件。[后续 MICRO 版](https://doi.org/10.1145/3725843.3756121)不能替代 v1；拟唯一 `INFER-GPU-MEMORY` Ch54。
- 原第二批的 [10150 v1](https://arxiv.org/html/2507.10150v1)已移出拟入：同作者、同题、同一历史长度分布预测机制，ACM [同核出版社页](https://doi.org/10.1145/3676641.3716011)与 [Crossref 出版元数据](./10150-acm-metadata.json)均为 2025-03-30，优先于 repo 的月份公告；7/15 New 不等于首发。目前未发现论文当日增量，不改旧报告。

第三批准入通过，具名证据仍待独立复核：

- [08960 v1 PDF](./08960v1.pdf)：Seed 论文，证据使用 §3 的“只更新 leader / 冻结队友”和 §4.2/Fig.3–4 的“40 次总生成 / 独跑对照”两层。不把调用数等同 token 或墙钟，付全队训练期生成、SFT、RL 成本；若 retain 只核 `AGENT-MULTI-AGENT` Ch82。
- [09075 v1](https://arxiv.org/html/2507.09075v1)：§3、§5.1/Fig.3 的三个量分列：单次 `Pass@1`、候选覆盖 `Pass@k`、自评后单次选择 `Pass@1|select@k`。212/279=75.9% 是中/难题份额，不是直接统计的误判率；§4 一处把总题数写到 hard，不能据其复算误判。Table 4 逐题要求全体待判候选都判断正确，按模型、语言、题难分报；OCR-2-32B Python 92.5/53.9/17.1、C++ 80.6/44.9/15.5（易/中/难，百分比），不是 Appendix B 的单解外评、不是单份最终通过率。第三批校准限制已落实含饱和消融，保生成、自评和执行核验费用。[5 月数据卡](./nvidia-ocr2-may17.md)和[5 月 C++ 评测卡](./nvidia-livecodebench-cpp-may13.md)证明资产早公开，未显示 v1 选择消融；保留 [W28 年度索引](../../weekly/README.md)，不重计资产或改变旧日期。不收代码操作。

## 重要信号与代表排除

| 身份 / 原证 | 已查与停止原因 | 独审下一步 |
| --- | --- | --- |
| [07586 v2](https://arxiv.org/html/2507.07586v2)，Replacement | 正文 §4.1 的聚合范围变化；旧日 [v1 独核 R11/R39](../daily-20250712/REVIEW_20261115.md)和 Ch24 实际正文可复用，不回投 7/11。 | 在当前通告段和 Ch24 定点回核，区分提交日和公告日；不重复评分。 |
| [02620 v1](https://arxiv.org/html/2507.02620v1) → [v2](https://arxiv.org/html/2507.02620v2)，Replacement | §4.2 Table 1 多个基线及相对倍率改动，非文字修补。Vicuna-v1.3 13B、温度 0 的平均吞吐行：Naive PP 0.98→1.33、FlowSpec 1.67→2.18，相对 1.70×→1.64×；不要把两版本混算。旧 v1 已整合在 [07-05](../../05/README.md) 和 Ch48。 | 核表头温度、吞吐单位、正文摘要新范围与 Ch48 现有警示。确认是否仅补报告的测量版本，不把新倍率写进 Books 或篡改原记录。 |
| [07803 v1](https://arxiv.org/html/2507.07803v1) → [v2](https://arxiv.org/html/2507.07803v2)，Replacement | 解析后 133/133 个正文段、标题、表格行相同；当日说明增加公开代码及模型指针，现有采用命题不因此变化。未跑实现。 | 样核 §3 和评价表，确认引用链接证据不等于新机制。 |
| [07997 v1](https://arxiv.org/html/2507.07997v1) → [v2](https://arxiv.org/html/2507.07997v2)，Replacement | 123/123 个正文段、标题、表格行；去参考编号后，92 个标题、表格行、图注一致。定点核方法中的分组/掩码与重建段数值均不因新增引用而变。未见改变 Ch23 已采用的分组量化、容量与重建边界，不另列。 | 查新增引用与主对照，确认不是漏收评估协议变动；未做图像像素或代码差分。 |
| [2409.13748](https://arxiv.org/abs/2409.13748)、[2506.04526](https://arxiv.org/abs/2506.04526)，Replacement | 两项撤回：前者方法和结果重大错误、作者页已撤；后者作者榜注明确基线能耗估算错误，且领域不在主线。未查到本窗对两者结论的采用。 | 只核撤回/依赖链，不入表、不评分、不复述结论或操作。 |
| 2507.08862，New | v1 摘要与结论是 KG-RAG 风险证据，未有受控防御机制对照。只保留将外部检索证据按不可信输入评价的防护边界，不讨论复现。 | 安全信号关闭；独核是否有遗漏的具体防御贡献。 |
| [2502.07776 v1](https://arxiv.org/html/2502.07776v1#S6) → [v2](https://arxiv.org/html/2502.07776v2#S6)，Replacement | 精确 abs 相同；v1/v2 §6 三段防护建议与 §8 结论经规范化均相同，元数据增加 ICML Accepted。应用只保留用户/租户作用域、透明度及无共享缓存的防护边界；不採审计构造、计时或复现。 | 本窗无可证实的新防御约束，关闭修订；只复核上述安全边界及版本差额。 |
| [2507.07776 v1](https://arxiv.org/html/2507.07776v1#S3) → [v2](https://arxiv.org/html/2507.07776v2#S3)，Replacement | **不同家族。** 精确 HTML §3/§4.1 对人群、设备、等价区间、功效/样本等定向筛出 16/16 个相关文本单元，经去参考编号后全等；[Ch66 实际采用](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3530)不变。 | 只核人审协议差额，不取生成样例或操作，不重复评分/整合。 |
| [2504.21018 v1](https://arxiv.org/html/2504.21018v1) → [v2](https://arxiv.org/html/2504.21018v2)，Replacement | 榜注报勘字和 Table 4。实际核表头及 13 行：重新排序、统一模型名大小写；同一模型行的四列数值不变。 | 关闭无实质证据变化，不把改表标题当指标更新。 |
| [2506.04462 v2](https://arxiv.org/html/2506.04462v2) → [v3](https://arxiv.org/html/2506.04462v3)，Replacement | 7/15 榜注与 v3 元数据相符；v2、v3 题摘一致，段/标题/表/图注 213/213，唯一变化的正文段补了附录 B 引用，说明改为代码入口。对齐回归既有机制、图 3 分母与拒绝率警示未改变，不列为新的实质修订。 | 只复核版本事件和通用对齐测量，不能把拒绝增加当真实安全改善，不取风险样例。 |
| [08848](https://arxiv.org/abs/2507.08848)，New | 摘要是通用 CPS/RL 的分阶段保证论证框架，单车导航例；未展示基础模型或 Agent 执行的新失效防护，范围层拟排。 | 若此前导流过宽，按此类为范围样本，不默认排所有安全负结果。 |
| [09477](https://arxiv.org/abs/2507.09477)，New | 完整摘要是 RAG/推理 taxonomy 和开放问题，未提供新的对照或反证；早稿日期不影响处置，不继续追。 | 从综述/benchmark 术语归纳层抽一项核增量门槛。 |
| [09583](https://arxiv.org/abs/2507.09583)，New | 完整摘要是金融应用集成与迭代调试，未提供可迁移的新调度、状态或单位成本对照。 | 从领域应用层抽一项；不把所使用的模型 API 当研究贡献。 |
| [2507.09883](https://arxiv.org/abs/2507.09883v1)、[2507.09252](https://arxiv.org/abs/2507.09252v1)，New | 09883 有通用 eBPF 扩展的形式安全贡献，保留防御性结论但不迁作模型 kernel 验收；09252 有连续时间点过程的保分布采样设计，对象是事件过程，不是文本或多模态 token 服务。 | 点查官方档完整题摘后维持关闭。理由是消费者／分布契约不同，不是缺实机或缺场景分数；不取安全操作。 |
| [2507.09871](https://arxiv.org/html/2507.09871v1)，New | §3.4 与 §4.2 / Fig. 3 点查：后者在 mini-ImageNet 上用 EfficientNet-B5 定义标签先验，再对同一先验样本测多个视觉 encoder 的线性探针。 | 维持关闭：有可评估的数学代理，不是独立的目标任务分布；待有具体消费者或独立校准才重开。 |
| [09834 v1](https://arxiv.org/html/2507.09834v1)，Cross | 同核 PMLR 与 OpenReview PDF；[ICML 官方海报](./icml-09834-poster.html)已有同题、作者、核心摘要，结构化 `datePublished=2025-05-08`、`dateModified=2026-04-15`。窗前存档定位只给 2026 回放，不把现行元数据当窗前 PDF 的现场见证；论坛验证和元数据 API 403，不绕过。 | 不签本窗技术首发，隔离出表；仅带日历史原件/不可变正式全文到达才重开。不用 Cross 替代首发。 |
| [Kimi K2 Instruct 7/15](./kimi-k2-d1e2b19-commit.html)，重要修订 | [作者事件史](./moonshot-k2-card-history.json)核原始提交时间；[02de71c](./kimi-k2-02de71c-commit.html)只改 tokenizer 编码接口，[37a95d8](./kimi-k2-37a95d8-commit.html)修改多轮工具模板与参数序列化。均不是新权重或新 Agent 算法。 | 单独复核静态兼容性证据，不跑攻击、不批准任意隔离或运行回归；[旧 K2 首发](../../12/README.md)不动，本日仅报告。 |

## 普通排除局部重开

按[非作者抽检回执](./REVIEW_AVICENNA.md#普通排除分层抽检)只重开三项，从[原官方档](./arxiv-cs-20250715-wayback.html)按 New 内序重放 #373 / #238 / #139，三项仍为 2025-07-15 BJT 的 v1 通告，不用提交日或后续版本改归属。不把抽检建议算成本轮作者证据或独立验收。

| 原证与更正 | 作者评分与决定性对照 | 实际 owner／独核最小范围 |
| --- | --- | --- |
| [09616 v1](./09616v1.html#S4)；原排把「无实机推理收益」错当成权重存储设计无贡献 | **2 + 1 + 2 = 5，标准。** §4.1–4.2 层内按重构误差、权重占用筛 Pareto 候选，跨层按总权重预算及单层扰动 SQNR 作整数选择；部分代理用插值。[Fig. 9](./09616v1.html#A7.F9) / [附录 I](./09616v1.html#A9) 是 DeiT-B 等效 3-bit 权重预算，联合分配对比分步压缩。只收权重预算与质量，不读作实包字节、峰值显存或端到端收益。 | `INFER-TENSORRT-LLM` [Ch49 实际修正预算](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2900) 已有低秩修正 rank、主体/因子位宽、校准和执行分账。独核「层内备选表示→跨层同预算」是否值得加一处，不重复存储/执行分账，不迁 ViT 质量或内核性能。 |
| [09331 v1](./09331v1.html#S3.SS3)；原排把推荐数据限制当成训练目标没有迁移条件 | **3 + 1 + 2 = 6，纠错定点深入。** §3.3 看正例必到、`Q'` 排除正例、负例分母与 `sg(1-Pθ(p\|u))`，概率由样本再估而非有限样本给出无偏保证。[Table 1](./09331v1.html#S4.T1) 分开逐用户留一和全局时间测试；Steam 留一的 full softmax Recall@20 为 0.1856，优于改进混合的 0.1730；时间切分的混合改进 0.1609 仍低于均匀负例 0.1768，MovieLens-1M 时间切分相对标准混合亦有反退。 | `AGENT-RAG` [Ch76 批内负例](../../../../../books/part-07-agent/76-rag.md#L626) 已讲候选人口和标签，另有多正例目标。独核这一**单正例、分别形成正负项**的采样概率差额，不授通用召回、RAG 答案质量或未经验证的索引兼容。 |
| [09116 v1](./09116v1.html#S3)；原排只看到 ASR 领域指标，忽略低秩专家两路聚合 | **2 + 1 + 2 = 5，标准。** §III-B–D 输入级领域先验和层内 router 各自按阈值过滤后相加；同一专家两路都不过线才为零，`1/N` 只是初始化，不保证训练后总有激活。[Table V](./09116v1.html#S5.T5) 的同一多口音英语测试：Top-All 3.12%、单路 3.07% / 3.09%、两路共用阈值 2.73%、两独立阈值 2.49% WER。 | `TRAIN-LORA` [Ch30 已有条件容量及两级选路](../../../../../books/part-04-training-system/30-lora.md#从静态-adapter-到输入相关容量与专家) 对照顺序选候选再选分量。独核独立门并集、空选语义及专家驻留、router 与实际执行费用，不重复写通用 MoE、ASR 配方或净加速。 |

- 版本定界：现行 arXiv 原页 [09616](./09616-current-abs.html) 为 v1、[09331](./09331-current-abs.html) 有 7/26 UTC 的 v2 提交、[09116](./09116-current-abs.html) 有 7/15 02:03:44 UTC 的 v2 提交与 7/19 UTC 的 v3 提交，无显示撤回。09116 的 v2 提交时间不当作本窗公开事件；对照 [v2](https://arxiv.org/html/2507.09116v2) 和 v1 已拟采用的 §III、§V-D、Table V，共 61 个同锚段／表行／图注规范化一致（未做图片或全篇差分）。IEEE DOI 的 [注册元数据](https://api.crossref.org/works/10.1109/TASLPRO.2025.3589856)只给发行年、无在线日，7/16 UTC 是 DOI 创建字段，不推历史正文可见性。采用仍取当日榜单 v1；其它较晚版本不作为本窗证据。
- 同层只点查具名排除：09883、09252 见上；09583 官档题摘虽有事件驱动管道和低运行成本描述，但未把一项新的模型系统机制与对照分开；09871 已回读其先验和独立泛化缺口。均不以无硬件性能、仅领域标签或存在旧方法否决。08848、09477 复用独立原判，不打开其它普通项或第三批。
- 三个 Books 判据只是写前建议。下一步非作者按上表直接复核精确段、反侧与真实相邻正文，分别决定是否新增；当前没有对任何共享 Books 写入，也不重签既有写后。

## POLARIS 具名回执

- 来源事件：07-17 作者回传 Seed 英文 Blog 正常 `locale=en` p0 的具名命中；本日报未复跑该列表，直接取回并实际读 [Seed 英文原帖 §1–5](./polaris-seed-20250715.html)，正文明示 2025-07-15。原公开日期照录；Research/论文目录未取到可用日序不能平移成 Blog 无命中。
- 早证与仓内归属：作者[官方仓发布记录](./polaris-repo-readme.md)列 2025-06-20 的技术博客、4B/7B 权重/数据，以及 2025-07-10 的 1.7B 新 checkpoint。官方 [4B 模型卡提交记录](./polaris-4b-history.json)给 6/20 BJT 的 `339f7ec`，[该固定旧卡](./polaris-4b-card-339f7ec.md)已明列难度曲线、按 rollout 多样性设定并分阶段上调温度、推理长度外推、过短 stage 1 的风险，以及 4B AIME24/25 的 81.2/79.4（`avg@32`）；[7/10 固定卡](./polaris-4b-card-dcab747.md)仍列同一协议。模型仓更早的创建和上传字段不当作正文公开日。定点检索仓内 2025 年 6/7 月报告及相关训练章节，没有找到该项目自身的既有采用/独审；同名论文及后续用其数据集不算本家族已审。保留早期归属线索，不写旧日期。
- 技术比对：Seed §1 的逐题更新通过率、期末去易题，§2 以 distinct 4-gram 做模型/阶段调温，§3 的 60 题 × 32 次、按输出长度分组与 YaRN，§4 的 Qwen3-4B 起步 24K 后升 40K 未追回与直接 40K 的对照，均可在[港大项目博客现行 §1–4](./polaris-hku.html)对应到同一机制/对照；它还区分了 53K 公共数据集与 Qwen3-4B 再筛到约 30K。港大正文不是固定旧快照，不能据此断言所有图表已逐字见于 6/20；早卡直接证明核心方法和主要分数早于本窗。图中长回复组是观测子群而非总体，不能把调参、长度和采样成本省略；主分数也不能改报为单次运行。
- 本窗新增只给可证明的角色：这是 Seed 英文机构技术说明发布；原帖标题的 4B/235B 与 700 步叙述不授同模型能力、同解码预算或普遍提速，未确认有新的可比实验。当前不重算首发、不独立评分、不进 Books、不把 6 月早证写成已审重复项。若拿到原始曲线配置可证新增等预算对照、或更早版本能实证某项机制是 7/15 才加入，只重开该具名差额；GitHub 定点历史 API 返回 403，未绕过。

## EXAONE 4.0 具名回执

- **权重/模型卡在窗内。** [LG 原帖](./exaone-lg-20250715.html)和[官方仓 News](./exaone-github-news.md)写 2025.07.15；[LG 署名公告](./exaone-lg-release-prnewswire.html)有时区，7/15 10:00 ET = 14:00 UTC = 22:00 BJT，排除韩国日级标签的午夜歧义。HF [32B](./exaone-32b-hf-history.json)和[1.2B](./exaone-12b-hf-history.json)的首个在分支上的 `Initial commit` 分别是同日 00:59:12Z、00:59:32Z，取回对应[32B 初版卡](./exaone-32b-card-initial.md)、[1.2B 初版卡](./exaone-12b-card-initial.md)；结合作者公告证实模型发布事件。7/11 的 HF `createdAt` 是建仓字段，提交时间也不是确切变公开时刻。不触碰旧候选日期。
- **技术报告正文日期独立。** 初版卡已指向 LG 自托管 PDF，不只是现行链接；[7/16 06:23:35Z 的卡变更](./exaone-report-link-20250716.html)才把托管链接改为 arXiv。Wayback 实际取到的[最邻近原件](./exaone-lg-report-20250716.pdf)为 2025-07-16 01:52:44 UTC（09:52:44 BJT），HTTP 200，SHA-256 `82e6e2c5b80add2a669d739b964b6885f3a1bc49531f333bcdf1d86526fdc2a4`，与当前 LG 端返回同哈希。日期链限定了已见链接与后来可用原件，不能认证 7/15 服务器已提供该版正文，也不据此断言它当时不可用。只重开带窗内时间、能验证内容的 LG 历史 PDF 或同步公开快照。
- **本窗不加独立候选。** 初版两卡/对应配置确有同权重思考/非思考模式、32B 的 4K 局部+全局 `LLLG` 与 NoPE（1.2B 全局）、两尺寸 Q/K 后 RMSNorm 与重排块归一化。这是具体部署/架构配置，不只是应用宣传；但 [Cohere 同年 3 月的 Command A 原报告 §2.1](https://cohere.com/research/papers/command-a-technical-report.pdf)已披露同样的 3:1 SWA + local RoPE / global NoPE。发布卡的总榜不能隔离 QK 顺序、数据量、模型尺寸和推理模式的因果收益；训练与评估控制应等相应日期技术原件，不能由卡和配置授予新机制性能。TensorRT-LLM [PR #5696](./exaone-trtllm-pr5696.html)实际合入为 7/14 13:28:10Z（21:28:10 BJT），7/15 是 Day-0 兼容支持通知，不把当前支持矩阵回投，不另扫该引擎。此项只签原发行及现有机制适配，不进入 Books。CoT Monitorability 由发线索会话继续核精确发布日期，本日报不重复开项。

## 作者终点与续跑边界

- 当前作者表 **17 家族**：arXiv New 14（原 11 项独立准入结果复用；3 项为本轮作者新证据，待非作者复核；按实际表合计 7 项标准、7 项定点深入）；重要修订 3（07586、FlowSpec、Kimi K2，不重复评分）。具名 arXiv 非候选关闭 **16 项**：普通 6（08848、09477、09583、09883、09252、09871）；安全专核 1（08862）；撤回 2（2409.13748、2506.04526）；无实质修订 6（07803、07997、2506.04462、2502.07776、2507.07776、2504.21018）；同核早发 1（10150）。09834 是首发隔离项，不计关闭或候选。POLARIS、EXAONE 两个机构发布回执另计，不计 arXiv 关闭；后一项只有权重/模型卡日期已定界，论文时间不跟随。
- 14 日频结果：9 已检查（只限报告所列实际范围），5 有隔离的外部覆盖缺口。Meta 有真实 [7/14 FAIR](./meta-fair-20250714.html)、[7/21 FAIR](./meta-fair-20250721.html) 与[7/19 Blog](./meta-blog-20250719.html) 原件；[官方 p5](./meta-search-page5.html)由 7/21 合作新闻跨至 6/27 技术发布，已定界可见 Blog/索引段，不给 FAIR 全部发布做负面断言。DeepSeek 有 [7/17 首页存档](./deepseek-home-20250717.html)与[官方更新流](./deepseek-api-updates-index.html)；K2 有作者冻结 checkpoint 提交，不以 Github 403 签日零。
- 5 个外部来源缺口：Google 已有 [DeepMind 7/25](./deepmind-pubs-20250725.html)日期跨窗和 Google 博客；[Google Research 7/17 学术原页](./google-pubs-20250717.html)仅给首屏/出版年，待带具体日的同核原文或归档列表。Seed 英文 Blog 已实查 [p0](./seed-blog-en-2025-type2-p0.json) 至 7/15、[p20](./seed-blog-en-2025-type2-p20.json)从 7/14；技术论文正常 en/zh 查询只有总数/游标而无项目，待目标日期可读原件；不重复跑 Blog。Z.ai 已检查 Research、公开说明、前后作者卡，待日期化的正式历史技术列或具体原文；MiniMax 已查中英文目录、Agent Tech、新闻、M1 卡/7/14 原活动，待目标日带日期的官方技术目录；混元未访问，唯有用户明确恢复才重开。以上均不支撑全域无遗漏，不阻碍独审确定证据。
- 其他保留：09834 首稿的历史公开日期（官网字段与可读全文的历史时间不可混写）、EXAONE 的 7/15 LG PDF 可用性（已经证实链接与不晚于 7/16 09:52:44 BJT 的同版原件，缺窗口内原 PDF 可见性）、DATE-LM/09075 的 W28 索引旧证据（只在旧原件到达时复用、不重定日）、Pimba 矛盾峰值（需作者同版明确工作负载、基线和分母）；均已缩到具体字段，确定的证据继续使用。
- 本次增量的可执行非作者下一步：三项重新纳入的 §3／§4 证据、实际 Books 差额及受影响日级字段。原 14 项和三处 POST 的实际回执复用；日级结论仍未通过，不把作者续跑当独立签字。[07-19 停点](../daily-20250719/HANDOFF_AUTHOR_20261123.md#暂存停点)单独记录，切回本日后未取 07-19 新材料。
