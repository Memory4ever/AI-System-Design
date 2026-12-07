# 2025-03-01 Daily：机构 A 独立停止点复核

复核者：本次 Codex 独立复核会话（非报告作者；不代签 Linnaeus）。
窗口：北京时间 2025-02-28，自 UTC 02-27 16:00（含）至 02-28 16:00（不含）。复核执行：2026-12-02，+08:00。

**结论：分项签收，不签机构 A 整组覆盖或日级完成。** 通读 [SOURCES_A](./SOURCES_A.md) 全文及七来源行，对照当前研究合同、来源清单、Report 合同、Prompt、ROADMAP 与当日游标。沿用 Linnaeus 在 [INDEPENDENT](./INDEPENDENT.md#机构-a-首批校准) 的 GPT-4.5、3FS、Moonlight 基础复核，以及 [3FS 后续回执](./INDEPENDENT.md#asymloramixtera-与-3fs-定点处置)；本次只检查增量和停止范围。不扩读 5～6 分候选全文，不验收报告、Books 或其他来源组。

## 七来源范围与停止点

| 来源 | 独立判定与边界 |
| --- | --- |
| SRC-OPENAI | **签已明确的发布事件及有界收集口径，不签 RSS 原件独立复取。** 交接是对 News RSS 查日期切片，再结合模型/API/客户端更新，而非逐项看 1434 篇研究或以 News feed 等同 Research Index。旧应用案例、AI Jam 活动公告和一般客户端更新的排除不扩大到其他技术发布。卡片日期分账见下。 |
| SRC-ANTHROPIC | **签已核具名项及 Interpretability 官方列表断面；其余 Research 历史断面不签。** Newsroom Feb 24～Mar 3 的所见结果只供定点定位，不能补齐 Engineering、Alignment 等。3.7 Sonnet/Claude Code 和 extended thinking 为此前发布；已复核的 Transparency Hub 是治理披露，AI Jam 是活动计划，不从二者推出模型、Agent 或系统机制。 |
| SRC-GOOGLE-AI | **签精选列表和 Blog 档的有界停止；Google Research Pubs 不签日级覆盖。** DeepMind Publications p3 和 Blog p8 的相邻日期只界定其目录；HCI for AGI 的愿景不等新执行机制，GAP 的 VR 显示几何不等基础模型或 learned world dynamics。Google Research 按年/主题的入口与 Blog 月档不能互相替代。 |
| SRC-META-AI | **签已见条目处置，不签目录连续覆盖。** global_search p8～10 按实际标签切片，混排不构成年月日分页；Blog p6 也不能覆盖 FAIR Publications。Reliability 的 Meta 题头不足以推翻较早同题 v2，本站 PDF 未逐字核同；Sevilla 是既有 Llama 的领域应用。 |
| SRC-QWEN | **签旧 Blog 目标区间。** 独立打开 [p3](https://qwenlm.github.io/blog/page/3/)：03-06 QwQ-32B 与 02-25 QwQ-Max-Preview 相邻；[p4](https://qwenlm.github.io/blog/page/4/) 所见更早（从 01-28 起）。Publication 和 Model Studio 的邻界仅作补检；不把 Wan2.1 部署条目记作 Qwen 新机制，也不外推全部代码或模型制品零命中。 |
| SRC-DEEPSEEK | **签 Day 5 来源停止与 smallpond 不双计。** 复用 Day 5 发布日签收；只看 Day 5 的两个制品，Day 4/6 当边界。独立复见 [API Change Log](https://api-docs.deepseek.com/updates/) 03-24 V3 与 01-20 R1 相邻，只界定 API 日志。X/REST 403 不重试。 |
| SRC-MOONSHOT | **签 Blog 区间，有界 repo 检查不等组织级日期完备。** 独立复见 [Kimi Blog](https://platform.kimi.com/blog) 03-03 Muon 与 02-19 MoBA 相邻；MoBA/Moonlight 具名仓是交接的定点检查，不逐库回扫。Moonlight 精确 PDF 公开日期另保留。 |

上述抽检单位是七个来源的已记范围、停止点与具名代表项；不是所有排除项、所有机构目录条目或附件的全量独立重读。

## OpenAI RSS、网页题头与实际发布

- [System Card](https://openai.com/index/gpt-4-5-system-card/) 网页题头独立复见 February 27, 2025，不含时区。SOURCES_A 记录的 [News RSS](https://openai.com/news/rss.xml) 条目是卡片 URL，`pubDate=Thu, 27 Feb 2025 12:00:00 GMT`，即北京时间 02-27 20:00，窗外；该条不是发布博文。题头和这个 RSS 字段在字面上并不矛盾，两者的对象/精度都与发布直播不同。本轮 Web 读取不支持 XML、直接请求 RSS 返回 403，未绕行；交接的原字段及「该份 feed 未含发布博文」未独立重验，不能宣称已确认 feed 完整性。
- [Linnaeus 已核](./INDEPENDENT.md#机构-a-首批校准)的官方直播原字段锁定的是 GPT-4.5 研究预览公开介绍的北京时间 02-28，不是卡片网页、PDF 或发布博文的上线时间。仍为一个入选家族，可引用卡片为同家族证据，但不把 RSS 字段改作 PST、不给卡片另算当窗 publication。若需独立签 RSS 字段，恢复本次抓取的官方 XML 原件并按各 link 核对 item/pubDate 与日期边界；若需判卡片独立首公开，须同期官方发布记录或可约束其公开日的快照，不必追秒。

## smallpond 计数

**不单列候选，不计为独立复现。** 对读已有临时官方 Git 快照中的 [smallpond ed112db README](https://github.com/deepseek-ai/smallpond/blob/ed112db42af4d006a80861d1305a1c22cabdd359/README.md#performance)、[同版 GraySort 脚本](https://github.com/deepseek-ai/smallpond/blob/ed112db42af4d006a80861d1305a1c22cabdd359/benchmarks/gray_sort_benchmark.py)和 [3FS c450ee0 README 的 GraySort](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/README.md#2-graysort)，仅用只读 `git show`。smallpond README 直接回链 3FS 的实测；两边同为 50 计算/25 存储节点、110.5 TiB、30 分 14 秒、3.66 TiB/min。脚本确有前缀分桶后的 `ShuffleNode` 和分区内 `sort_records`，且函数默认引擎与 CLI 默认不同，不能以任何默认值补写运行配置。smallpond 是另一个公开制品，不是重复仓库；这次仅为 3FS 联合作业的执行路径证据，现有披露没有足以独立改变设计选择的执行引擎/存储对照或新边界。若获得这样的原始证据，再单独重开 smallpond 的贡献，不重复计同次 GraySort。

## 已知目录缺口的定点补查

只看 UTC 邻界可能对应的 02-27/28、已识别栏位和具名命中，不滚动扫描全年。Wayback CDX 各试一个精确入口（`www.anthropic.com/research`、`research.google/pubs/`、`ai.meta.com/research/publications/`；2025-02-27～03-03，HTTP 200），工具均未能访问 CDX 响应，未得到捕获清单；这不是存档零命中，也不经替代代理绕行。

- **Anthropic：缩小缺口。** [Interpretability 分栏](https://www.anthropic.com/research/team/interpretability)在同一已返回列表中连续显示 [03-13 Auditing language models for hidden objectives](https://www.anthropic.com/research/auditing-hidden-objectives) 与 [02-20 Insights on crosscoder model diffing](https://www.anthropic.com/research/crosscoder-model-diffing)，两个日期都在具名页 Published 字段核对；只签该栏所见的跨窗区间。当前 [Engineering](https://www.anthropic.com/engineering) 与 [Alignment](https://www.anthropic.com/research/team/alignment) 的可读首段分别止于 2025-06 附近，随后为 See more，未取得下一批（本次内置浏览器不可用）；[Newsroom 入口](https://www.anthropic.com/news?subjects=alignment)也未复现目标历史段。恢复条件：Engineering、Alignment 及仍缺的在范围 Research 子栏可读取的官方分页、按日导出或同期快照，须带日期、原件链接和目标窗两端边界；只恢复缺的栏位，不重开 Interpretability 已签断面。
- **Google：不扩大 Pubs。** 独立复见 [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 的 03-05 KiVA → 02-27 HCI → 02-26 Partition Tree Weighting，以及 [DeepMind News p8](https://deepmind.google/blog/page/8/) 的 3 月与 2 月邻界。[Google Research 2 月](https://research.google/blog/2025/02/) 02-28 GAP 与 02-19 条目相邻，[3 月](https://research.google/blog/2025/03/)最早的所见题头为 03-04。官方 [Pubs](https://research.google/pubs/) 可读的筛选器为 Year、Team、Research Area；补查仅限该域 `/pubs/` 加两日字面日期和 language model / inference / multimodal，未见可恢复日档的原件。恢复条件：官方 Pubs 当日日档/同期 RSS 或可验证的目录快照，含相关切片的标题、日期、原件链接和分页/返回边界。只对具名新材料再核首公开，不能把目录日或年标签当首发日期。
- **Meta：新增一个已排除的目录命中，仍无连续日档。** [Blog p6](https://ai.meta.com/blog/?page=6)复见 Sevilla 和混序；global_search p8/p9 的正文补取超时。仅限官方 `/research/publications/` 加 02-27/28 和 model / training / system 的查询，复见 [Reliability 题头及摘要](https://ai.meta.com/research/publications/revisiting-reliability-in-large-scale-machine-learning-research-clusters/)，另命中 [Logic.py](https://ai.meta.com/research/publications/logic-py-bridging-the-gap-between-llms-and-constraint-solvers/)（题头 02-27，标签 Theory / Integrity，说明不能只凭目录标签排除）。读其完整摘要，对上 [arXiv 2502.15776](https://arxiv.org/abs/2502.15776) 的同题、作者、DSL/约束求解核心和唯一 v1；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.15776) 的 client 为 `arxiv.content`、`findable`、`registered=2025-02-25T04:13:12.000Z`，按公告时发号规则足以给出**窗外的公开上界**，不把 v1 提交日或登记日期直接称为首公开日。Meta 页仅证目录题头，未见该窗内新增机制或重要修订证据，不另入池，不主张所链接 PDF 与 v1 逐字相同。恢复条件：FAIR/Meta Publications 或 Blog 可验证的 02-27/28 官方日期档或同期分页快照；若有 Reliability 或 Logic.py 的准确同期版本和实质差异，仅重开该事件。

## Moonlight 同日公开时界

**日期仍保留，不计为确定当窗候选。** 本轮未重读 PDF 或实验，只查作者的公开日期入口：[GitHub Releases](https://github.com/MoonshotAI/Moonlight/releases) 当前明确无 release；[Activity](https://github.com/MoonshotAI/Moonlight/activity) 可读响应只有导航，没有目标日活动明细，不能据此否定当时 push。按仓库、文件名与 02-27/28 定点查作者发布，无命中可证同日。官方 [03-03 Muon 博文](https://platform.kimi.com/blog/posts/moonlight) 的「中间检查点」确指向 `blob/master/Moonlight_intermediate_checkpoints.pdf`，但文日窗外，且是可变分支，不足以给固定 SHA 在窗内的公开上界；其所链两篇作者文直取 403，停止，不以摘要或镜像替代。

重开只需能落在北京时间 02-28 的公开证据：目标仓带日期的公开事件，其 head/提交列表匹配 `9c7a5a9ac65a6436ece3e9dcabc5ad48383ed0de`，或作者同期公开记录/存档固定该 SHA 或同一 PDF 本体并能界定当日可见。若只有已读的生成和提交时间、晚到的可变链接、普通 issue、当前 Drive 列表或原论文提到中间点，不解除保留，也不改称权重首发。GH Archive 由根进程负责，尤其 02-28 UTC 12 点未发请求、未重试；本轮不替其报告阳性或阴性，不追发布时间的秒数。

未闭目录、RSS 复取和 Moonlight 日期各保留在对应停点；它们不支撑无遗漏、正面证据或 Books。未查 Catchup 或混元，未续跑其他日报，不改报告、书稿、原始交接或 State，不写 Git。
