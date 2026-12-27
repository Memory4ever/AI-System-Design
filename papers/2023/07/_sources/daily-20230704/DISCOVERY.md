# 2023-07-03 北京日窗：公告原件、准入校准与续跑点

对应 [2023-07-04 Daily](../../04/README.md)。北京时间自然日：`[2023-07-02T16:00:00Z,2023-07-03T16:00:00Z)`。以下是本日生产证据及尚未完成的检查，不是整日验收收据。

## 公告与窗口

按 [2023 日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L41)，07-02 美东周日晚 20:00 EDT 即北京 07-03 08:00，适用 06-29～30 的常规收稿批次，不把 07-04 美国假日提前应用。覆盖窗 [CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230702160000&to=20230703155959&output=json&filter=statuscode:200)实际返回 134 个 HTTP-200 捕获，8 个摘要值；它包含换榜之前的旧版，不能把 134 个捕获相加。

| 捕获（UTC） | 北京时间 | 原始回放与版头 |
| --- | --- | --- |
| 07-03 00:19:53 | 07-03 08:19:53 | [旧版边界回放](https://web.archive.org/web/20230703001953id_/https://arxiv.org/list/cs/new)，仍为 Fri 30 Jun；不将其当作没有 07-03 批次。 |
| 07-03 00:32:55 | 07-03 08:32:55 | [新榜边界](https://web.archive.org/web/20230703003255id_/https://arxiv.org/list/cs/new)，Mon 3 Jul。 |
| 07-03 01:02:22 | 07-03 09:02:22 | [用来解析题摘的主回放](https://web.archive.org/web/20230703010222id_/https://arxiv.org/list/cs/new)，Mon 3 Jul。 |
| 07-03 08:22:14 | 07-03 16:22:14 | [中段](https://web.archive.org/web/20230703082214id_/https://arxiv.org/list/cs/new)，Mon 3 Jul。 |
| 07-03 15:47:57 | 07-03 23:47:57 | [晚端](https://web.archive.org/web/20230703154757id_/https://arxiv.org/list/cs/new)，Mon 3 Jul。 |

四份新榜按 `<dt>` 的 `itemN` 及之后首个 `/abs/ID` 逐对完全相同；原版头写明 06-29～06-30 收稿，07-03 公告。分页上限 2,000，实际连续到 423，New 1–244，Cross 245–284，Replace 285–423。标准化的每行 `N<TAB>ID<LF>` SHA-256 为 `8bed3974e3814de0f763e9317499d6761c6c1923f906c62682daa14b6f8ea0e8`。这是已实查四份的结果，不声称打开了全部 134 份或确定了公告精确分钟。

[DataCite 窗内登记](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2023-07-02T16%3A00%3A00Z%20TO%202023-07-03T15%3A59%3A59Z%5D&page%5Bsize%5D=1000)返回 682 个 DOI、一页读完；[OAI arXivRaw CS 07-03 UTC](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-07-03&until=2023-07-03&set=cs)实际 253 条，无续页。两者登记/更新语义均不能覆盖同一公告页的全部旧 DOI 修订；不把 682 和 253 算成 CS 新论文。没有使用 Catchup。

## 主题筛选

按 Subjects 中全部分类取 CL、LG、DC、AI、CV、RO、AR、PL、OS、PF、IR、MA，共 297 行（185 New、20 Cross、92 Replace）。在该范围匹配题摘的语言模型、预训练/适配、偏好/评估、视觉/音频跨模态、生成、world model/模仿学习、GPU/编译/分布式训练、检索与工具使用等表达，得宽口径 84 行（71 New、4 Cross、9 Replace）。这是导航计数不是准入，安全范围和领域应用另行甄别。用未命中的标题按训练状态、量化、连续状态、检索和模型系统补检，实见三值量化（#100）、多语 Agent 数据（#189）、优化器跨 RL 阶段重置（#238）和训练数值 Replace（#336）。同一有相关身份只读需要的精确版本，不将余下所有 297 行推到逐件深审。

密码分析、进攻性网络、双用途生物与有害武器化不在范围内；筛选发现的这些范围外线索不保留题名、机制、原件摘录或操作路径。单独的领域应用依 ROADMAP 判断；不因某条摘要在不同段提及领域就剔除可独立审查的通用机制。

## 首批精确原件

下列 8 项已读论文方法或评价，具体证据在[日报 §4](../../04/README.md#4-证据与知识整合)。窗口字段来自 arXiv 07-03 当版，以下另列同窗的 DOI 原登记字段（均为 `findable`、`arxiv.content`，不改称公告时刻）。

| 当版位置 | 确切家族 | DOI 登记（UTC） | 拟议 owner 与独核要点 |
| --- | --- | --- | --- |
| New #121 | [2306.17492v1 PRO](https://arxiv.org/abs/2306.17492v1) | 07-03 01:02:52 | `TRAIN-RLHF`，次序监督的增量及 proxy 分数混杂。 |
| New #144 | [2306.17563v1 PRP](https://arxiv.org/abs/2306.17563v1) | 07-03 01:04:33 | `AGENT-RAG`，聚合对 tie/nontransitivity 的处理不等于独立样本或真实延迟。Google [官方论文卡](https://research.google/pubs/large-language-models-are-effective-text-rankers-with-pairwise-ranking-prompting/)用来核同一作者家族，不按正式出版改归属。 |
| New #210 | [2306.17757v1 tokenization](https://arxiv.org/abs/2306.17757v1) | 07-03 01:09:19 | `MODEL-TOKENIZER`，概率测量目标、截断 proposal 与误差尾部。 |
| New #241 | [2306.17842v1 SPAE](https://arxiv.org/abs/2306.17842v1) | 07-03 01:11:21 | `MULTIMODAL-REPRESENTATION`，核词表/预算与重建、生成指标分账；另连 [Google 官方卡](https://research.google/pubs/spae-semantic-pyramid-autoencoder-for-multimodal-generation-with-frozen-llms/)。 |
| New #240 | [2306.17840v1 Statler](https://arxiv.org/abs/2306.17840v1) | 07-03 01:11:18 | `AGENT-MEMORY`，核作者手工概念状态/成功执行假设和配对截断。 |
| New #226 | [2306.17806v1 CFG](https://arxiv.org/abs/2306.17806v1) | 07-03 01:10:28 | `MODEL-SAMPLING`，同 FLOP 拟合不等于实际性能或统计等效，只处理良性解码机制。 |
| New #23 | [2306.17203v1 Diff-Foley](https://arxiv.org/abs/2306.17203v1) | 07-03 00:55:52 | `MULTIMODAL-GENERATIVE-PARADIGMS`，表 5 classifier guidance 单独无改善，勿推广双路收益。 |
| Cross #280 | [2306.17759v1 Shaped Transformer](https://arxiv.org/abs/2306.17759v1) | 07-03 01:09:22 | `MODEL-TRANSFORMER-LAYER`，缩放/初始化假设与训练结论分离；同 DOI 登记不另计交叉类别。 |

**有实际依据的排除。**

- New #154 [ChatGPT for Robotics](https://arxiv.org/abs/2306.17582)：相同题名、作者和核心工作见 [Microsoft 原报告](https://www.microsoft.com/en-us/research/publication/chatgpt-for-robotics-design-principles-and-model-abilities/)及[作者首发文章](https://www.microsoft.com/en-us/research/articles/chatgpt-for-robotics/)（02-20）。当前只排除“arXiv 新榜＝首次公开”，若有先前 MSR 报告与当版的实质差额则另列修订，不采这里未比较过的运行方案。
- New #39 [SUSHI](https://arxiv.org/abs/2306.17266v1)：[当期 MLSys 接受论文和海报目录](https://mlsys.org/Conferences/2023/AcceptedPapers)与[正式原稿](https://proceedings.mlsys.org/paper_files/paper/2023/hash/b7e4b7eaab62baab3b2513c28d1c6ee7-Abstract-mlsys2023.html)、[作者院系记录](https://faculty.cc.gatech.edu/~atumanov/index.html)证明核心代码/硬件设计已在 6 月会议披露，摘要中三项结果也重复，不拿 07-03 arXiv 收录当首次创新。不是为排除而弱化该机制；只在出现具名 arXiv 技术新增时重开差额。
- New #34 [AdaCache](https://arxiv.org/abs/2306.17254v1)：题名可能和 LLM 缓存混淆，原摘要却明确对象为云块存储的 disaggregated NVMe SSD cache，切块与淘汰用于 I/O trace，不含模型推理、训练数据或权重/KV 管理的直接设计证据。普通范围排除。
- New #110 [CausalVLR](https://arxiv.org/abs/2306.17462v1)：原摘要重点为打包既有视觉语言因果方法、代码与权重；未说明新增评价控制或能改变一个系统结论的反证。名称、覆盖任务数和工具包齐全不足以入表。

## 复核与续跑停点

主协调已实读并通过 PRO、PRP、tokenization 边缘化三项首批准入，并核 Microsoft Research 02-20 核心首发排除；具体读口和 Books 边界见[日报 §6](../../04/README.md#6-复核)。不领取未报告的逐版本结论或整日回执。其余复核不用遍历 423 项，应抽 New/Cross/Replace 边界、全部拟入选及具名纠错/重要修订，外加早发和主题排除样本。

具名队列作者侧已经处置；依赖与下一步如下：

- [具名 19 项主题处置](REMAINING.md)：15 项入表（其中 SSAM 是一个旧家族的系统差额）、3 项普通排除、1 项范围外不留细节。其余普通题摘只按可影响准入的内容点检，不扩成逐条深审。
- [9 项具名 Replace](REVISIONS.md#arxiv-replace)：三项未见可读技术差额，二项因范围不入，三项可收重要差额；另保留 #383 的逐实验数值归因，等待作者的两版样本和分母或公开勘误。制度上不因该材料外部保留暂停其他来源和独立核验。
- [机构/制品有界联查](INSTITUTIONS.md)：已读取 Google/DeepMind、Meta、Seed、Z.ai 具体入口和对照；#54、#244 补发现的[作者标准审阅](EVIDENCE.md#2-个补发现候选)已归入 §3，待独立准入与结论核验。可执行的机构点检已跑完；同期目录及文章缺失不作零结果，用同文件的定点条件重开。
- [MSR 定点早稿对照](REVISIONS.md#msr-早稿的限定对读)已对作者 02-20 PDF 和 arXiv v1 的三个通用部分；独核原回执仍只覆盖核心先发。OpenVINO 文章本体保持外部保留；[Aquila 制品](REVISIONS.md#aquilachat-7b-可定位的制品更新)的窗内 merge 与前后差额可独立复核。
- 任何 Books owner 比较与写入先交主会话协调；这些工作没有写入其他日、共享章或 Learning State。
