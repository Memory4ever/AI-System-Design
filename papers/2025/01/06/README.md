# Daily Research — 2025-01-06

**规范：** V3
**窗口：** 2025-01-05 ～ 2025-01-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:41:32+08:00

## 1. 结论

已检查的来源未确认任何窗内候选，尚无证据审阅或 Books 改动。arXiv 当时按美东时间排公告：美东周日 20:00 的批次属于北京时间周一上午，即 1 月 6 日，不属于本窗。1 月 5 日北京时间的四组主题登记查询无条目；另补查 OAI 的 1 月 5 日 UTC 元数据最近修改，也无返回记录。后者不是北京时间整窗或修订事件列表；均不排除无历史快照的特殊发布或其他来源的遗漏。

机构日期边界中，Seed 博客的首条 2025 年记录是 1 月 6 日，百度千帆变更表跨过本窗的两行是 1 月 3 日与 1 月 7 日。可见条目不前移；停查范围与历史目录缺口不作零命中判断。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)及[官方 RSS](https://openai.com/news/rss.xml)；解析 1,434 条条目的 `pubDate` 并转北京时间，最近相邻为 12-27 和 01-14。 | 已检查 | RSS 之外未挂目录的正文不由此排除。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[News](https://www.anthropic.com/news)；读取页面所附 `publishedOn`，研究日期边界为 12-19/02-10，新闻边界为 10-22/02-14。 | 已检查 | 仅限当前公开目录携带的编年条目；不是该机构历史文档全集。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)跨 12-31 到 01-08；[Google Research 1 月博客](https://research.google/blog/2025/01/)三条，最早 01-16；[Pubs](https://research.google/pubs/?year=2025)只提供当前年度目录切片。 | 受阻 | 已查切片未见本窗；Google Research 论文日级目录未恢复，用户指定的 Google/OpenReview 家族及替代入口未查，不推定该家族的日期。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及官方 Blog [第 11 页](https://ai.meta.com/blog/?page=11)末 12-20、[第 12 页](https://ai.meta.com/blog/?page=12)首 01-08；检查两页日期及另列更新条目。 | 已检查 | 限可见的官方博客和研究索引切片，不把非严格排序的卡片当成论文发行流水。 |
| SRC-QWEN | 官方博客[第 4 页](https://qwenlm.github.io/page/4/)末 01-14、[第 5 页](https://qwenlm.github.io/page/5/)首 12-25，两页首尾跨窗。 | 已检查 | 两页未见本窗条目。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)及[官方变更序列](https://api-docs.deepseek.com/updates/)；靠近窗口的条目为 12-26 DeepSeek-V3、01-20 DeepSeek-R1，官方仓库身份一致。 | 已检查 | 限公开变更和具名模型家族；不以仓库创建代替对应发布。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)与[官方变更记录](https://platform.kimi.com/blog/posts/changelog)；相邻变更 12-02 / 01-13，定窗查 MoonshotAI 新建公开仓库仅命中窗外的 Kimi-k1.5。 | 已检查 | 区分平台上线、仓库创建和报告首公开，不合并成同一时间。 |
| SRC-TENCENT-HUNYUAN | 按用户要求停查，未访问该来源、镜像或替代入口。 | 受阻 | 不作覆盖、零命中或技术结论。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[里程碑](https://www.zhipuai.cn/zh/about)、[发布说明](https://docs.z.ai/release-notes/new-released)与限时 zai-org 检索。 | 受阻 | 当前研究和发布目录均未到 1 月；里程碑只有月粒度，不能用窗外的 ComplexFuncBench 仓库证明本窗目录完整。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)和公开年筛接口；2024 末与 2025 初首个排序页跨窗：论文 12-19/01-14，博客 12-12/01-06。 | 已检查 | [原始时间与分页](../_sources/daily-20250106/DISCOVERY.md#seed-年筛边界)；目录日期不代替论文首公开。 |
| SRC-BAIDU-ERNIE | [中文研究博客](https://ernie.baidu.com/zh/research/)、[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)与[千帆 2025-01 官方变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)；读完 1 月章节，01-03 SDK 与 01-07 SDK 两行跨窗。 | 已检查 | 没有目标日变更行；不从 SDK 变更推断模型机制。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[首代仓库](https://github.com/XiaomiMiMo/MiMo)；[小米官方报告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)标首个公开 MiMo 推理模型为 2025 年 4 月。 | 不适用 | 仅指 MiMo 具名研究来源，不代表小米此前无大模型研究。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文 Research](https://www.minimax.cn/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及定点原文；[S2V-01](https://www.minimax.io/news/s2v-01-release) 01-10、[I2V-01-live](https://www.minimax.io/news/i2v-01-live-release) 01-12、[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15。 | 受阻 | 具名原文均在窗外，现行目录未恢复覆盖 01-05 的官方历史日切片。 |
| SRC-ARXIV | [当期公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、大模型四组主题的 12 分类登记查询、[官方 OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2025-01-05&until=2025-01-05&metadataPrefix=arXivRaw&set=cs) 仅补查 01-05 UTC datestamp；[查询和相邻日对照](../_sources/daily-20250106/DISCOVERY.md#arxiv-公告与检索边界)。 | 已检查 | 无排程内公告、登记命中或该 UTC 元数据日的补查条目；历史公告原件未恢复，不能排除排程外事件、或已被后续更新覆盖的历史修订。 |
| SRC-OPENREVIEW | 用户指定的材料家族停查；未访问正文、评审、镜像或替代入口。其余实际发现未触发会议或论文补查。 | 受阻 | 不对停查家族的身份关联、日期或贡献作推定。 |

除上述停查线索，没有在本窗发现其他具名会议公布、影响系统机制的版本/协议变更或候选证据需求，没有触发额外按需扫描。未使用 Weekly 反向找候选。

## 3. 候选与判断

无已核实落窗且达到贡献门槛的候选。相邻日期和不能证明覆盖的记录见[发现记录](../_sources/daily-20250106/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有可进入证据审阅的窗内材料，不修改 Books。arXiv 对照用于核对日期和查询路径，不作为技术正面证据；机构目录与版本记录也不支持模型性能或系统收益判断。

## 5. 缺口与下一步

本窗终态保留项：以下限制不用于正面证据、Books 或无遗漏断言；满足所列条件后才定点重开。

- **停查项**：腾讯混元源及 Google/OpenReview 指定家族不访问、不使用替代入口；只有用户明确变更停查范围后，才重开被允许的目标材料。
- **机构历史切片**：Google Research Pubs、Z.ai Research 与 MiniMax 缺覆盖目标日的历史论文/技术公告原列表。若取得直接可核查的原页、保留原始日期的机构快照或具名作者发布，仅重开该源在 1 月 5 日的相应记录。
- **arXiv 非常规事件**：常规排程判断已有依据，现存元数据不是历史归档。若出现带具体 ID/版本的当日公告原件、保留实际公告日期的历史快照或可独立核定公开日期的作者正文，只重开该事件，不整月复扫。

## 6. 复核

复核者：`/root/jan06_independent`（非日报作者）。

结论：通过

核对 13 个机构来源与 arXiv 的全部每日处置，以及按需项；复算公告时钟并复现登记查询、邻日正对照和 OAI 边界，抽查 Qwen、DeepSeek、Seed、百度、MiniMax 与 Meta 日期样本。复读修订后的 OAI UTC 单日补查口径与登记字段原值；不把元数据空结果作历史发布全覆盖。未全量重抓机构且未访问两处停查对象。未发现窗内候选，不涉及书稿写入。V3 结构及 `git diff --check` 通过。
