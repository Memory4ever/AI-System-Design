# Daily Research — 2025-07-14

**规范：** V3
**窗口：** 2025-07-13 ～ 2025-07-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:42:00+08:00

## 1. 结论

对实际恢复的每日入口和按需边界核查后，未发现确认落窗且通过准入的材料。Kimi K2 的仓库/卡片维护与 ERNIE 4.5 的硬件示例改动没有可支撑的设计增量；arXiv 两侧公告正控为 7 月 11、14 日 BJT，不把 7 月 13 日提交的实质修订误记为当日公开。候选、已审阅候选、Books 写入均为 0。若干机构历史目录不能按日确认，详见 §5；不宣称全源无遗漏。

## 2. 来源覆盖

实际范围及已读信号见[本日来源笔记](../_sources/daily-20250714/COVERAGE.md)。日期均为 2025 年，除非另注。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 7 月 12 日快照](https://web.archive.org/web/20250712032558id_/https://openai.com/research/)及 [官方 RSS](https://openai.com/news/rss.xml) 7 月共 21 条，日期断点 07-11 欧盟行为准则、07-15 Intellectual Freedom；07-17 Agent 报告窗外。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research 07-13](https://web.archive.org/web/20250713034134id_/https://www.anthropic.com/research)、[07-16](https://web.archive.org/web/20250716033722id_/https://www.anthropic.com/research)及[同期 News](https://web.archive.org/web/20250717014542id_/https://www.anthropic.com/news)；日期断点为 07-09 Education 至 07-14 合作/Connectors，无窗内条目。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Research 回放](https://web.archive.org/web/20250713205421id_/https://deepmind.google/research/)最新列示 06-20；[Google Blog 回放](https://web.archive.org/web/20250715192811id_/https://research.google/blog/)最新 07-10 Graph foundation models。[Google Pubs 回放](https://web.archive.org/web/20250714034315id_/https://research.google/pubs/)实际读首屏，2025 facet 有 141 条但仅年/会议口径，无日期级枚举。 | 受阻 | Pubs 中非 Blog 记录的同期按日索引未恢复。 |
| SRC-META-AI | [Research 07-14 回放](https://web.archive.org/web/20250714063202id_/https://ai.meta.com/research/)与 [Blog 07-13](https://web.archive.org/web/20250713195044id_/https://ai.meta.com/blog/)、[07-19](https://web.archive.org/web/20250719225755id_/https://ai.meta.com/blog/)回放；06-27 Seamless Interaction 为可见最近技术博文。 | 受阻 | FAIR Publications 当前正文不可用，没有同期论文索引。 |
| SRC-QWEN | [中英文日期目录](https://qwenlm.github.io/en/sitemap.xml)核到 06-27 Qwen-TTS、07-22 Qwen3-Coder；Qwen3 releases、窗内 commits 与组织新仓查询无事件。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)及[官方 API 更新](https://api-docs.deepseek.com/updates/)，05-28 R1 与 08-21 V3.1 之间无条目；R1/V3 releases 与窗内 commits、组织新仓均无目标事件。 | 已检查 | 仅限官方更新与选定模型仓。 |
| SRC-MOONSHOT | [发布日志](https://platform.kimi.com/blog/posts/changelog) 07-11 K2 与 07-17 Playground 之间无发布；GitHub 窗内两 commit 同一 README 修改，HF 模型卡一笔链接维护。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)首查，官方 `publicList` 12/12、最早 2026-02；T1/A13B releases 与窗内 commits、组织新仓、A13B 卡片窗口无事件。 | 受阻 | Wayback 最近仅到 2026-02，未恢复 2025 年 Research 原目录。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首查，回查[官方新闻](https://www.zhipuai.cn/zh/news)、[发布说明](https://docs.z.ai/release-notes/new-released)、GLM-V 仓 07-01 与 07-16 锚点、GLM-4.1V 全部 12 条卡片记录及选定仓 releases/commits；未见窗内事件。 | 受阻 | Research 原目录最近可用回放为 2026-06，非同期。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)与[原论文目录快照](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)，核到 07-10 CoT 信息论、07-21 GR-3，中间无日期条目；Seed1.5-VL 窗内 commits/releases 及组织新仓无事。 | 已检查 | 目录快照不能证明未收录研究不存在。 |
| SRC-BAIDU-ERNIE | [历史技术博客](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)有 ERNIE 4.5 开源，核 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) release 与窗内提交，有一项 Iluvatar GPU 文档配置变更，排除理由见笔记。 | 已检查 | 无独立同配置对照，不提炼硬件性能结论。 |
| SRC-XIAOMI-MIMO | [官网 Paper 栏](https://mimo.xiaomi.com/)相邻 06-04 MiMo-VL、09-19 MiMo-Audio；[官方定时 commits 页](https://github.com/XiaomiMiMo/MiMo/commits/main/?since=2025-07-12&until=2025-07-14)替代 API 403，无记录；MiMo/MiMo-VL releases 与 MiMo-7B-RL 卡片窗口无事件。 | 已检查 | 不扩大至全部 commit。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术](https://agent.minimax.io/docs/techblog)；[M1](https://www.minimax.io/news/minimaxm1) 06-16、[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 06-18，[M1 官方网页 releases](https://github.com/MiniMax-AI/MiniMax-M1/releases)与窗内 commits、模型卡无事件。 | 受阻 | 未恢复 2025 年中完整技术日期索引。 |
| SRC-ARXIV | [公告日程、十二类非空月档与正控](../_sources/daily-20250714/COVERAGE.md#arxiv公告边界非空档案与正控)，两侧批次 07-11、07-14 BJT；[2507.07586v2](https://arxiv.org/abs/2507.07586v2)提交入窗、替换公告下界出窗。未用 Catchup。 | 已检查 | 不以月档或 Atom `published` 冒充日公告。 |
| SRC-OPENREVIEW | [Author Instructions](https://icml.cc/Conferences/2025/AuthorInstructions)区分私有提交与公开；[两条 public note 原页的 pdate](../_sources/daily-20250714/COVERAGE.md#按需icmlopenreview-日期定点核验)均为 05-01；[PMLR v267](https://proceedings.mlr.press/v267/)正式发布 10-06。未见本窗批次或具名事件；会期本身不触发。 | 未触发 | 样本不推定全会统一日期。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无确认落窗且通过准入的候选；边界和排除项不评分，保留在[本日来源笔记](../_sources/daily-20250714/COVERAGE.md)。

## 4. 证据与知识整合

已读的信号未新增书稿命题。Ch24 已区分 masked diffusion 的两种 Monte Carlo 聚合、所估条件量与生成似然，Doyle 的窗外修订不准许将 PPL 改善回投本窗。ERNIE 的单例配置未改变 Ch41/Ch38 激活重算与内存、步时的取舍；详见[具体比较](../_sources/daily-20250714/COVERAGE.md#已见信号与只读-books-判断)。

## 5. 缺口与下一步

以下五处历史目录缺口是本窗终态保留项。已经定点查过官方入口、同期或邻近存档及替代原件，仍缺能限定目标日的对应目录。它们不支持正面证据、Books 或无遗漏断言；只在取得下列替代材料时定点重开。

- Google Pubs 与 FAIR Publications：可接受 2025-07-13 BJT 当日按日期可追溯的官方列表、历史公开批次或有日期的机构作者正文；收到后只复开 Publications 中本窗主线主题，Blog 无需重扫。
- 腾讯混元、智谱与 MiniMax：当前原目录或最邻近回放覆盖不到该历史窗口。可接受同期官方 Research/技术博客索引、对应的有日期作者发布或公开 release/card 版本；只重开相应机构当日，不扩大日期。

窗外恢复线索：[2507.07586v2](https://arxiv.org/abs/2507.07586v2) 的 BJT 公告下界为 07-15，未恢复替换的公告原件；仅在处理真实归属时核验精确日期，不阻塞本窗，也不重计 v1。

## 6. 复核

复核者：主会话（独立于日报作者 Dalton）

结论：通过

- 核对 14 个每日来源的主题范围、搜索停止点及日期口径；9 个来源按所核范围检查，5 处目录缺口隔离。抽核小米官方项目目录及仓库时间段、Google 月底前的历史博客条目和 Anthropic 7 月 14 日 Connectors 原文。抽查不构成未恢复目录的完整性证明。
- 复核 arXiv 公告时区、窗口两侧公告正控及 [2507.07586v2](https://arxiv.org/abs/2507.07586v2) 的实际提交字段；其替换公告下界落在 07-15 BJT，不按提交日计。ICML 独立实读两个 OpenReview 回放的 05-01 公开日期、会议日程与 PMLR 卷出版日期；不据会期开幕触发论文全扫，也不将两个样本外推整会。
- 实读 K2 的 GitHub 拼写 diff、HF 模型卡链接 diff 和 ERNIE Iluvatar 配置 patch，均无新模型或算法机制。其中 ERNIE 改了示例的重算开关，则不足以证明新的硬件能力或生产默认。无候选、无 Books 改动。已校验 V3 结构和本地引文；工具不替代上述事实核验。
