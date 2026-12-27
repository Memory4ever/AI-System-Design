# Jun27：三项评价材料的标准必要审阅

审阅者：root（非 Report 作者）；2026-11-06。仅处理已准入的 26422 / 26437 / 26449，均为 5 分；沿用 R107–109 已核题摘与日门，不重建日期。此次阅读用于支持和限制报告中的具体结论，不是默认深入审阅或 Books 整合许可。作者比较实际 owner 后可作具体已有覆盖或仅报告；若发现真正长期缺口，另指出缺口并仅加深拟采用命题。

## 2606.26422v1：嵌套样本中的评价区间

- 精确原件：[HTML](https://arxiv.org/html/2606.26422v1)，已保存 [`ROOT_BODY_2606.26422v1_20261106.html`](https://arxiv.org/html/2606.26422v1)，HTTP 200。实际读 §2.2、§3.1–3.2、§4.1–4.3、§5.1–5.2、§6–7；没有遍历附录或复现代码。
- 采用范围：分类指标的抽样不确定性，**不是单条答案为真的概率**。既有 Wald / 普通 percentile bootstrap 在小样本、高正确率或稀有正例时可能低覆盖；论文比较替代区间，并提出给样本或混淆矩阵添加伪计数的 bootstrap 正则化。F1 不是单一二项比例，不能直接套比例区间公式。评价 recall / precision 的相关样本数分别是人工正例 / 机器正例，不是笼统的总测试条数。
- 嵌套机制：同一人产生的多条文本不独立。应先明确外推对象是未见个体还是固定个体中的新文本，再匹配 train/test 划分与重采样单位。解析路径把 design effect、有效样本量和个体数决定的自由度带入区间；cluster bootstrap 抽个体并保留其文本，hierarchical bootstrap 再在个体内抽文本，估计的随机性不同。伪计数版本增加的是伪个体而不是把所有文本视为独立。
- 关键评价：独立 F1 模拟正例率 0.10，precision / recall 0.50–0.95，样本 30–500，每条件 1000 样本、每样本 2000 bootstrap；嵌套模拟为 2000 人×60 文本有限总体，均值正确率 0.9、个体间 SD 0.1（约 ICC 0.1），抽 5–50 人，平均每人约 3 或 30 文本，每配置 1000 样本、1000 bootstrap。有效样本量并加设计自由度的区间、正则化层级 bootstrap 在这些配置接近名义覆盖；不能写成所有数据的覆盖保证。层级方案可能更保守、更宽，少量人时仅多标注同一人的文本不等同增加独立个体。
- 边界：这里主要是统计模拟，不是训练某个 LLM 的生产 benchmark；模型、GPU、量化、生成长度和服务 SLO 不适用。真实聚类结构、ICC 估计与外推总体仍需另核；本文不解决标签偏差、污染、系统性 judge 错误或分布外失效。可复用的长期点是“评价单位与抽样设计一致”，不自动要求把每种区间公式写入书稿。
- 必要层结论：标准完成。建议定位评价 owner 的样本独立性、区间与外推总体实际段落，若已经承载则具体已有覆盖，不强造知识缺口。

## 2606.26437v1：ConflictScore

- 精确原件：[HTML](https://arxiv.org/html/2606.26437v1)，保存 [`ROOT_BODY_2606.26437v1_20261106.html`](https://arxiv.org/html/2606.26437v1)，HTTP 200。实际读 §3、§4.1–4.4、§5–6、结论后 Limitations；为核对判定口径只定点读 Appendix C 的 partial / strict support 小消融，没有泛读其他附件。
- 机制与可支持命题：将回答拆为 atomic claims，逐 claim×document 判 support / contradict / irrelevant；CS-C 计同时存在支持与反对文档的 claim 比例，CS-R 汇总文档支持/反对数量的相对比例。它测量**给定材料集合中的冲突信号**，不是事实正确率或可直接解释为真值概率的置信度。默认允许部分支持；同一来源内部反转、实体/时间歧义以及拆分粒度都会改变输出。没有证据的 claim、重复来源、来源可靠性不能靠这种计数自动解决。
- 关键评价：ConflictBench 合并五个已有数据切片共 2293 项（1280 conflict /1013 no-conflict），继承原标签，不是独立重标全部样本。Gemini-3.5-Flash 的检测评价与其他模型附表是各自的作者结果。作者抽查 50 个错误例，将 28 个归因于标签噪声、11 个来源内部不一致、6 个 NLI 错误、5 个实体问题；这是错误子集分析，不能外推全数据标签噪声率。§5 只在 ConflictingQA 的 100 个冲突例写三段报告，比对普通 / Balanced / Super-Balanced 提示，不能从此断言所有 RAG 提示无效。
- §6 TruthfulQA 为 binary-choice、固定 Google top10 材料，比较普通 RAG、仅证据指导 Control-RAG 与同模型冲突反馈后 regenerate。表4的四个模型各有局部改善，表5也有原正确答被改错；**正文“harm rates below 3%”与表5的 3.86% / 3.85% 不一致，不采用该概括**。不能写成开放式长答案防幻觉保证。模型列表和任务协议留原表，不拼跨协议排行榜。
- 成本/限制：claim×document 逐对 judge，规模随两者乘积增长；作者另给 claude-haiku-4.5 经 OpenRouter 跑 2293 项约6小时的 profile，**不是上面 Gemini 检测主表的同配置性能**。硬件、精度、输入输出长度、并发、服务 SLO 未披露，不能推线上延迟。来源等权、评价器错误与 claim 粒度仍是实际 failure mode；可靠性加权仅为受限初步扩展，不能当已校准可信度。
- 必要层结论：标准完成。Books 若已明确“支持不排除矛盾、冲突不等于真值、验证反馈可误翻及 judge 有成本”，应具体已有覆盖；本文不单凭一个新指标名构成长期缺口。

## 2606.26449v1：ProvenAI

- 精确原件：[HTML](https://arxiv.org/html/2606.26449v1)，保存 [`ROOT_BODY_2606.26449v1_20261106.html`](https://arxiv.org/html/2606.26449v1)，HTTP 200。实际读 §3 的定义/条件、§4–6 机制与评价、§8 限制。没有把可选代码、概率后端或 §7 的设想认作已验证实现，也未无差别读证明附录。
- 核心区分：answer correctness、引用标题对齐、删文档后的输出敏感性是三个不同测量对象。引用匹配用标题 token-set Jaccard 与预设阈值，不能证明具体句子被证据蕴含。删一个文档重新生成的答案/引用集合变化是 surface proxy，**不是测得的输出分布 KL、必要因果来源或事实真值**；多个冗余来源可能使单删不变，无关上下文也可能改写输出。
- 理论边界：§3.2 的单向说明针对同前缀、首次 greedy 分歧与原分布高置信的条件；不能从表面不变推分布不变，亦不能把加权 proxy 数值视为一般 KL 估计或可靠度。正文的 causal / natural-direct-effect 措辞不作为已识别的通用因果效应采用。
- 实现/评价条件：HotpotQA distractor 验证集 7405 项；all-MiniLM-L6-v2、FAISS IP+SQLite，检索 depth10，Qwen2.5-3B-Instruct / Apple Silicon MLX，每文档最多900字符、引用最多2、标题阈值0.34、proxy权重0.8/0.2。硬件具体型号、dtype、batch、并发、SLO 未披露。答案做轻量字符串归一，不是官方 HotpotQA leaderboard 指标；所谓 semantic threshold 仍是标题集合匹配，不是 NLI。
- 关键反侧：全验证集**关闭 ablation**，表中 aggregate influence=0 只表示未运行，不是零影响。完整 influence 只有定点个例，depth10 时每例约11次生成，不能把一个 citation–influence gap 个例推广为整数据的因果归因统计。全体验证答案分数与引用标题分数不等只能支持两者不等价，不能单靠两个边际均值推出逐例相关性。当前 MLX 路径不暴露所需 token 概率，真正概率估计仍未实现；MCP trace 只记录入管线资源，不证明模型内实际使用。
- 必要层结论：标准完成。建议优先比较现有 attribution / claim support / counterfactual evidence owner 的具体区分；有实际覆盖即可 NC。没有跨模型、开放域或端到端生产保证，也不应为新增管线名称独立扩章。

## 待写后核回

以上三项交 sole writer 作实际 owner 对照和最终处置。root 只对这三项的实际采用与相邻语义作一次核回；其余 reader 不重读这三份 Methods。未收到实际保存位置前，不宣称三项 Books Gate 已完成。

## 实际已有覆盖与 Report 采用核回

root 已实际读取 Ch66 的完整“平均值、切片与不确定性”相关论证（朴素SE→聚类/训练seed与生成→message/user estimand→credible interval不是真值）及 Attribution Contract 中 estimand、固定prefix与再生成分责；Ch76 的 claim/source/locator分母、DecompTune匹配与蕴含、动态support/contradiction共源、MACR派生规则、certainty与answer confidence、保留原正确回答和support span组。三项拟保留的长期命题均已有具体正文承载，NC分别为26422→`PLATFORM-EVALUATION-SYSTEM`、26437/26449→`AGENT-RAG`，Ch66归因合同只是26449的交接，不声称书中已实现其proxy。

三候选行及各自§4已实际保存并逐项读回，保原5分/Jun26、标准完成，无Books新增。核回发现 ConflictScore 初稿误将“100项ConflictingQA三段报告”写成binary，作者已真实修正为“100项ConflictingQA三段报告提示对照及TruthfulQA二元选择固定top10反馈”，root再次读回该句确认。其余限定与NC采用一致，三项实际采用通过。本节只闭三项缺层，不授整日DAY/FINAL或年度增计。
