# W04 · Daily 复用及旧档差额

## 日报覆盖和身份归并

本次只读七份既有日报的窗口、§2、§3 身份及相关停点／证据。补充自然日连续覆盖 01-18～24（北京时间），旧 09:00 窗口和材料日期原样保留。用日报 §3 原始链接作身份键，arXiv `abs/html/pdf` 的精确 ID 统一到家族（版本另追），非 arXiv 事件按官方来源与实质命题去重。334 条中 334 个不同家族；检查了其日期列，两端有范围的日期没有跨北京时间自然日。不是新周级候选数，也不把尚有中心争议的历史行称为 Evidence 通过。

| 补充日 | 已验收 Daily、候选身份数 | 有效结果复用及边界 |
| --- | --- | --- |
| 01-18 | [01-19](../../../01/19/README.md)，0 | 原生 Anthropic 发布时间字段、相邻 GLM release 线索、局部 Google/机构/arXiv 的停点分开；Jan18 无新增候选，不代表作者提前公开不存在。 |
| 01-19 | [01-20](../../../01/20/README.md)，86 | 66 原行、20 补查；PruneRAG、GeminiProbes 争议及 XChoice 未获准子命题隔离，不回写原日报。 |
| 01-20 | [01-21](../../../01/21/README.md)，0 | MLK 延期，常规公告改至 01-21 BJT；仍保独立作者发布及各站缺段范围。 |
| 01-21 | [01-22](../../../01/22/README.md)，110 | 67 原行、43 补查；复用 MLK 公告有界日期及 HeteroCache/Jet-RL；保留 5 项中心争议和具名子命题隔离。 |
| 01-22 | [01-23](../../../01/23/README.md)，55 | 50 原行、5 补查；Qwen3-TTS artifact 与 paper 分账；RayRoPE 部分理论、STEAD 更早会议稿及原历史日期缺口不被本周的正面结论覆盖。 |
| 01-23 | [01-24](../../../01/24/README.md)，83 | 74 原行、9 补查；复用 Fission-GRPO、KD、Codex agent loop 等，保留各有界子命题反侧；VibeTensor 和 Qwen 正文问题不因 artifact 或后续版本闭合。 |
| 01-24 | [01-25](../../../01/25/README.md)，0 | 常规公告窗口与独立机构发布分开；FUDLR、Status Hierarchies、Qwen 日期冲突及部分历史目录受限仍是具名停点。 |

按 [周报合同](../../../../../docs/REPORT_CONTRACTS.md#2-时间与归档) 避免重跑七份 Daily。以下旧档独有或冲突身份是有明确一手证据线索的定点差额；没有把旧宽分类、hits 或每日终态保留自动升为待审库存。

## 旧档的精确归档和 23 项差额

运行前的原文是 Git 对象 `20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W04/README.md`，blob `db6c16416a102532c5b7f5fc5a036445bbe276e0`。可用 `git show 20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W04/README.md` 还原原文；保留原窗口 `01-19～25`、全部 23 个评分行、原日期和原证据，不以本周默认 `01-18～24` 覆盖旧归属，也不把旧 30 分制转换成 V3 分数。下表只说明本周重新归并结果。论文 DOI 日期字段取 2026-11-22 的 [DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2601.12784)（末段为表内实际 ID），日期推断采用 [官方公告及发号规则](https://info.arxiv.org/help/availability.html)、[MLK 批次](https://blog.arxiv.org/2026/01/14/attention-authors-temporary-change-to-announcement-schedule-due-to-mlk-jr-holiday-3/) 和 [研究合同](../../../../../docs/RESEARCH_CONTRACT.md#2-收集与日期去重)。下表 submitted／registered 为 UTC；周归属使用 BJT。

| 旧身份（旧稿公开日保留在右列括号） | 本周处理 |
| --- | --- |
| Anthropic Assistant Axis（01-19） | [01-19 Daily](../../../01/19/README.md#2-来源覆盖) 原生公告 Jan19 17:00Z，实属 Jan20 BJT；日报仅检查时窗，无同事件候选，本周处理。 |
| Claude Constitution（01-22） | [01-22 Daily](../../../01/22/README.md#2-来源覆盖) 和 [01-23 Daily](../../../01/23/README.md#2-来源覆盖) 已以官方说明关闭：披露训练所用的政策表达，不提供目标/数据/执行路径的对照机制，不依旧档入选。 |
| Google GIST（01-23） | [01-24](../../../01/24/README.md#2-来源覆盖) 与 [01-25](../../../01/25/README.md#6-复核) 已复核 Jan23 博客与 [2405.18754v3](https://arxiv.org/abs/2405.18754v3) 同一核心，无新机制/对照，保留原算法的早期研究价值，不重复计。 |
| StaleFlow `2601.12784`（01-19） | v1 submitted `01-19 07:31:32`；registered `01-21 05:11:22`；经 MLK 共同下界 `01-21 01:00:00` 限 Jan21 BJT。无日报候选同身份，本周保留其已读 v1 证据。 |
| Sutradhara `2601.12967`（01-19） | submitted `01-19 11:26:49`；registered `01-21 05:15:44`；共同下界限 Jan21 BJT，周级新处理。 |
| HeteroCache `2601.13684`（01-20） | [01-22 Daily §4](../../../01/22/README.md#4-证据与知识整合) exact-v1 的 Jan21 归属和受限标准审阅复用，不沿旧档把作者实现授为稳定回收契约。 |
| DataStates-LLM `2601.16956`（01-23） | submitted `01-23 18:26:14`；registered `01-26 02:41:57`。当地 Fri 14:00 ET 截止前，下界 Jan26 01:00Z，arXiv v1 为 Jan26 BJT；2024 同名先例与本稿不是同事件，当前不搬进 W04。 |
| Scaling All-to-all `2601.17606`（01-24 arXiv） | [SC25 Workshop 正文记录](https://sc25.supercomputing.org/proceedings/workshops/workshop_pages/ws_exampi109.html) 同一稿更早，arXiv 提交 `01-24 21:55:05`；registered `01-27 03:53:33`，arXiv 合理公开界限 Jan27 BJT，不构成当窗首次公开或具体不同机制。 |
| Kareus `2601.17654`（01-25） | submitted `01-25 02:17:05`；registered `01-27 03:54:38`，按 Fri 14:00→Mon 14:00 EST 的公告批次与登记上界，限 Jan27 BJT，窗外。 |
| Faramesh `2601.17744`（01-25） | submitted `01-25 08:27:27`；registered `01-27 03:56:41`，周末提交→周一 20:00 EST 公告，合登记上界限 Jan27 BJT，窗外；旧安全结论不继承。 |
| LLM-42 `2601.17768`（01-25） | submitted `01-25 09:58:57`；registered `01-27 03:57:14`，周末提交→周一 20:00 EST 公告，合登记上界限 Jan27 BJT，非 W04；后续 artifact 不反证 v1 的更早归属。 |
| Universal Load Balancing `2601.17855`（01-25） | submitted `01-25 14:27:46`（周日 09:27 EST）；registered `01-27 03:59:14`，常规公告 Jan27 BJT，不能拿后续 revision 或旧仿真冒充本窗。 |
| CooperBench `2601.13295`（01-19） | submitted `01-19 18:48:37`；registered `01-21 05:23:17`；MLK 共同下界限 Jan21 BJT，周级新处理。 |
| Jet-RL `2601.14243`（01-20） | [01-22 Daily §4](../../../01/22/README.md#4-证据与知识整合) exact-v1 的 Jan21 归属和业已限定的精度图一致性结论复用；不重复评分/改书。 |
| LongCat-Flash-Thinking-2601 `2601.16725`（01-23） | submitted `01-23 13:20:09`；registered `01-26 02:36:34`，论文按同一规则 Jan26 BJT；[API release](https://longcat.chat/platform/docs/ChangeLog.html) 对应 Jan14，[厂商 Jan16 新闻](https://www.meituan.com/zh-HK/news/NN260116211001625) 与 [Jan20 技术团队文章](https://tech.meituan.com/2026/01/20/LongCat-Flash-Thinking-2601.html) 同模型。仅比较后者公开的环境扩展、课程和多路径结果是否相对前者新增；不替代后来技术报告。 |
| SWE-Pruner `2601.16746`（01-23） | submitted `01-23 13:51:59`；registered `01-26 02:37:03`；arXiv v1 为 Jan26 BJT，提交日期、索引的 Jan23 不是独立原始公开。 |
| Endless Terminals `2601.16443`（01-23） | submitted `01-23 04:39:55`；registered `01-26 02:30:01`，arXiv v1 为 Jan26 BJT。 |
| Least-Loaded Expert Parallelism `2601.17111`（01-23） | submitted `01-23 18:19:15`；registered `01-27 03:42:16`，当地 Fri 13:19 EST 截止前，公告界仍跨 Jan26～27 BJT，两天均窗外。 |
| Agentic Search in the Wild `2601.17617`（01-24） | submitted `01-24 22:42:43`；registered `01-27 03:53:48`，周末提交→周一 20:00 EST 公告，合登记上界限 Jan27 BJT，窗外。 |
| Fast KVzip `2601.17668`（01-25） | submitted `01-25 03:07:54`；registered `01-27 03:54:57`，周末提交→周一 20:00 EST 公告，合登记上界限 Jan27 BJT，窗外。 |
| RM-RF `2601.13097`（01-19） | submitted `01-19 14:37:50`；registered `01-21 05:18:43`；MLK 共同下界限 Jan21 BJT，周级新处理。 |
| KD Memorization `2601.15394`（01-21） | [01-24 Daily §4](../../../01/24/README.md#4-证据与知识整合) exact-v1 归 Jan23、现有 owner `TRAIN-PRETRAINING` Ch28，不用旧 Ch29 的定位当作再写授权。 |
| Fission-GRPO `2601.15625`（01-22） | [01-24 Daily §4](../../../01/24/README.md#4-证据与知识整合) exact-v1 归 Jan23，`TRAIN-GRPO` Ch33 的失败反馈分支已落实，周级复用不计新写。 |

对 arXiv 表中处置，只说明该 exact v1 可能公告边界及实际已知原发布，不推断全球首次公开时刻。对旧日期窗外条目，已知作者更早根源或具名不同事件另行界定；仅原始正文或可靠作者发布的新反证才定点重开。旧证据与旧 Books 的有效段落不会由周级日期纠正静默删除。
