# Daily Research — 2025-04-27

**规范：** V3
**窗口：** 2025-04-26 ～ 2025-04-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:13:24+08:00

## 1. 结论

北京时间 04-26 周六的 arXiv 原榜仍显示完整的 04-25 周五榜；周日回放仍相同，04-28 周一另有一榜。本窗没有例行 arXiv 公告，这不等于机构没有发新材料。

本窗确认候选 0 项。Kimi-Audio 有实质技术内容，但 [Moonshot Research](https://www.kimi.com/en/blog/) 标 04-26，初始仓库将同一报告及 Instruct 组件记作 04-25（无时区）；[同期 PDF](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf) 只证明北京时间 04-26 00:45:01 前已经可读。经独立定点核实，首公开日不能收敛，且周末图标／链接改动和后来 arXiv 传播都没有独立技术差额。Kimi 作为日期保留项，不评分、不进入 Books；这不等于所有来源都零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research index](https://web.archive.org/web/20250426115836id_/https://openai.com/research/index/) 与 [官方 RSS](https://openai.com/news/rss.xml) 夹窗（04-24 商业更新至 04-30 北京时间 postmortem）；[ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 的 04-25 GPT-4o 产品条目另查。 | 已检查 | 04-25 release note 未给可单独落在北京时间 04-26 的技术正文或小时；不回填 04-30 作者复盘。 |
| SRC-ANTHROPIC | [Research 周六档](https://web.archive.org/web/20250426043343id_/https://www.anthropic.com/research)、[News 周六档](https://web.archive.org/web/20250426043344id_/https://www.anthropic.com/news)、[Engineering 周五档](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering)，并读三个当前入口的相邻历史切片。 | 已检查 | 当窗无具名录入；不把日期以前的治理新闻或工程教程回填。 |
| SRC-GOOGLE-AI | 已筛 [DeepMind Research](https://web.archive.org/web/20250426182702id_/https://deepmind.google/research/)、[DeepMind Publications](https://web.archive.org/web/20250426182702id_/https://deepmind.google/research/publications/) 和 [Google Research 四月 Blog](https://research.google/blog/2025/04/) 的相邻切片，具名核 QuestBench；另读 [Google Research Pubs](https://web.archive.org/web/20250425214620id_/https://research.google/pubs/) 首页与 From Few to Many 的更早同核心。 | 受阻 | 独立缺口只在 Google Research Pubs：可读首页及年份字段不能恢复按具体公开日排列的历史目录；不把已查的其他入口回退为未查，也不据此宣称论文目录无命中。 |
| SRC-META-AI | [FAIR Research 04-25 回放](https://web.archive.org/web/20250425180117id_/https://ai.meta.com/research/)、[AI Blog 04-25 回放](https://web.archive.org/web/20250425162024id_/https://ai.meta.com/blog/) 和 [04-17 官方 FAIR 公布](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)；核既有卡而非按抓取日重计。 | 受阻 | Research 回放是研究专题，Blog 回放能读首屏；还原不了当时按日的全部底层刊卡。只隔离该目录覆盖上限。 |
| SRC-QWEN | [04-29 Qwen 首页回放](https://web.archive.org/web/20250429124527id_/https://qwenlm.github.io/) 的 QVQ-Max 至 Qwen3，及 [Qwen3 英文官文](https://qwenlm.github.io/blog/qwen3/)、[中文版](https://qwenlm.github.io/zh/blog/qwen3/) 核公开日。 | 已检查 | 无本窗官网文章，不迁移 Qwen3 或更早的 QVQ-Max。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[API News 有序邻居 V3-0324／R1-0528](https://api-docs.deepseek.com/news/news250325/)、[V3](https://github.com/deepseek-ai/DeepSeek-V3/releases) 与 [R1](https://github.com/deepseek-ai/DeepSeek-R1/releases) release 入口。 | 已检查 | 覆盖官网技术公告和有版本的发布；无具名工程变更触发。 |
| SRC-MOONSHOT | 已筛 [Research](https://www.kimi.com/en/blog/) 04-26 Kimi-Audio 卡、[平台 Blog](https://platform.kimi.com/blog) 的 04-07 至 05-06 邻居、[GitHub 历史](https://github.com/MoonshotAI/Kimi-Audio/commits/master/?until=2025-04-27)、[HF 模型提交](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct/commits/main) 和 [同期 PDF](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf)。 | 受阻 | 仅 Kimi-Audio 首公开日期保留：04-25／04-26 两个一手日期不能收敛；本窗可达证据不是首次公开日。版本差额已关闭，不待普通复跑。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；只登记清单项，不访问，不使用替代入口。 | 受阻 | 用户明确恢复后才重开，不计入已覆盖。 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org)、[Release Notes](https://docs.z.ai/release-notes/new-released) 与 [04-30 当时首页](https://web.archive.org/web/20250430095414id_/https://www.zhipuai.cn/)；日期筛选限能定点的历史对象。 | 受阻 | 当时 Research 目录没有可读夹窗回放；现在的页面及后期存档不能证明原窗口零命中。 |
| SRC-BYTEDANCE-SEED | 官方 2025 升序目录：[论文 token40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=40) 实收 19 条，04-25 ShadowKV 后直达 05-02；[博客 token0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0) 实收 17 条，04-23 后直达 05-12。另核 [同期精选](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research/) 与 [官方 GitHub](https://github.com/ByteDance-Seed)。 | 已检查 | 两个实收分页按 `PublishDate` 夹过 04-26，无当日刊卡；仅限这两个可复查切片，不将精选或首页 `lastmod` 当作全库证据。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) 与 [历史 Blog](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)、[历史 Publications](https://web.archive.org/web/20251104180229id_/https://ernie.baidu.com/blog/zh/publication/)、[PaddlePaddle/ERNIE 历史](https://github.com/PaddlePaddle/ERNIE/commits/develop/?until=2025-04-26)；旧 X1 路径当前回通用首页。 | 受阻 | 缺当时技术原目录或具名文章的实际回放，不能用后来的 ERNIE 4.5 Technical Report 向前填。 |
| SRC-XIAOMI-MIMO | [MiMo 论文站](https://mimo.xiaomi.com/)、[项目组织](https://github.com/XiaomiMiMo)、[官方仓库首批历史](https://github.com/XiaomiMiMo/MiMo/commits/main/?until=2025-04-30)；04-26 是 GitHub 创建字段，现可读最早主线提交在 04-30。 | 已检查 | 04-26 没有由仓库创建字段支持的技术公开。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[04-30 中文首页回放](https://web.archive.org/web/20250430064253id_/https://www.minimaxi.com/)；具名核 [MiniMax MCP 历史](https://github.com/MiniMax-AI/MiniMax-MCP/commits/main/?until=2025-04-30) 04-25 至 04-28 夹窗。 | 受阻 | 官网在世切片和具名 MCP 排除已核；当时可排序的完整技术目录不可得。 |
| SRC-ARXIV | [CS 周五](https://web.archive.org/web/20250425050241id_/https://arxiv.org/list/cs/new)、[周六](https://web.archive.org/web/20250426045459id_/https://arxiv.org/list/cs/new)、[周日](https://web.archive.org/web/20250427110336id_/https://arxiv.org/list/cs/new) 的序列同为 377 New + 42 Cross + 244 Replacement；[周一](https://web.archive.org/web/20250428050542id_/https://arxiv.org/list/cs/new) 实换榜。用适用于各分类的当年公告规则与 stat.ML 夹档作对照。 | 已检查 | 不扫描周五或周一正文，不把提交、后来的编号或 HF 推荐日当公告；其余专门分类没有逐站回放。 |
| SRC-OPENREVIEW | ICLR 触发：[2025 官方组](https://openreview.net/group?id=ICLR.cc%2F2025%2FConference)、[官方日程](https://iclr.cc/virtual/2025/calendar)、[目标窗 pdate API](https://api2.openreview.net/notes?domain=ICLR.cc%2F2025%2FConference&minpdate=1745596800000&maxpdate=1745683199999&limit=100)；核主会 From Few to Many 与两个贴近主线 workshop 的合计四条代表题名和版本。 | 受阻 | API 及四个 forum 入口给验证关而非零条目；会期不等于正文公开日。限定在该时间切片，不把整会变逐篇队列。 |
| 补检：[HF Papers](https://huggingface.co/papers/date/2025-04-26) | 04-26 请求实际重定向 04-25；Kimi 同篇仅入 [04-28 Daily Papers](https://huggingface.co/papers/date/2025-04-28)，与 arXiv 再确认。 | 已检查 | 属推荐发现入口，不产生论文首发事件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无确认候选。Kimi-Audio 日期保留及代表排除见[来源记录](../_sources/daily-20250427/DISCOVERY.md#kimi-audio-首公开日期保留)。

## 4. 证据与知识整合

无确认候选的证据投影或 Books 改动。[Kimi-Audio 固定作者 PDF](https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/ecd710b69060868fb0d9018239211708451eeba4/assets/kimia_report.pdf) 保留作日期与版本核验，不作本窗正面证据。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言。仅按各点的明确条件定点重开。

- Kimi-Audio 日期终态：[同期回放](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf) 与[固定作者原件](https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/ecd710b69060868fb0d9018239211708451eeba4/assets/kimia_report.pdf) 的 SHA-256 同为 `8928bbfc59d21811a2ecdbaabe277763973aa3ff761682efb8c614bc6fc77666`，仍不能消除两处作者日期冲突。仅在取得同族同期正式发帖、可信官方时标或成功公开档，且足以排除或确证北京时间 04-25 时，只重开该项日期；不作本窗正面证据、不改既有日期归属。
- Google Research Pubs 独立历史缺口：本次只恢复首页与年份级字段；只有能覆盖目标窗并带可核公开日期的历史原目录或其官方分页，才重开该入口。已查的 DeepMind、Google Research Blog 与具名排除不受影响。
- 当前外部边界：Meta FAIR 底层刊卡、Z.ai 与 ERNIE 当时原目录、MiniMax 当时技术目录，以及 OpenReview 无法读取的目标窗公开时间结果。只接受相关历史原入口或具名正文与可靠发布日期，分别重开受影响项；不用于候选或 Books，也不支持无遗漏的断言。腾讯混元是用户停查条件，不用其他入口替代。
- 窗外不混入：04-25 原榜，04-28 原榜，及晚披露的 GPT-4o 复盘。保留现有候选归属，不改其他期。

## 6. 复核

复核者：主会话（非作者；[整日独立验收](../_sources/daily-20250427/INDEPENDENT.md#整日独立验收)）

结论：通过

实核周末原榜、Kimi 同核 PDF 与日期反证、Google Research Pubs 历史缺口、Seed 实际分页及代表排除。V3 和 diff 空白检查通过，不替代独立语义验收。
