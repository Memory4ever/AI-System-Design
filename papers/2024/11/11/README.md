# Daily Research — 2024-11-11

**规范：** V3
**窗口：** 2024-11-10 ～ 2024-11-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:40:49+08:00

## 1. 结论

本窗核实入选 **0 个材料家族**，证据审阅完成 **0 个家族**。11 月 10 日是北京时间周日；arXiv 的美东周日晚公告已经是北京 11 月 11 日。机构目录里最容易误收的一项是 Meta 的 HOI-Swap：目录显示 11 月 10 日，但原始论文已在 6 月公开，且未发现落在本窗的重要修订或独立发布。Books 在本次范围内；没有可采用的本窗发现，不改书稿。

仅对实际恢复的入口和日期范围作判断；退出或未恢复的来源不计作零命中，也不支持无遗漏断言。各入口的日期原值、停止点和排除依据见[发现记录](../_sources/daily-20241111/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) → [官方 News RSS](https://openai.com/news/rss.xml)；换算北京时间后前后界为 10-31、11-13；[模型发布史](https://help.openai.com/en/articles/9624314-model-release-notes) 另夹于 11-05、11-20 | 已检查 | 已查索引切片无本日记录；不覆盖未入索引的历史原件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与[其 11-11 存档](https://web.archive.org/web/20241111125637/https://www.anthropic.com/research)；[11-15 新闻历史快照](https://web.archive.org/web/20241115021342/https://www.anthropic.com/news) 的相邻发布日为 10-31 与 11-14 | 受阻 | 新闻可见切片无本日命中；Research 快照未恢复可判日级条目，见 §5 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) 的近邻快照及域限主题补检；[Gemini API 发布史](https://aistudio.google.com/docs/changelog#11-08-24) 条目夹于 11-08、11-14 | 受阻 | API 核到日期边界；研究目录未恢复日级历史切片；另有单件按边界隔离，见 §5 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) → [Publication 第 12 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12&sort_by=relevance)，目标日期标签上下界 11-14、11-06；核 HOI-Swap 原页、论文版本、作者仓库 | 已检查 | 目录与原页日期冲突，不能当首公开；本切片无入选 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/) → [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)，+0800 日期夹于 09-19、11-12 | 已检查 | 已查作者 feed 无本日记录 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)、[Updates](https://api-docs.deepseek.com/updates)；历史序列无 11-10，[R1-Lite-Preview](https://api-docs.deepseek.com/news/news1120) 为 11-20 | 已检查 | 已查作者模型和 API 发布序列无本日记录 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 与[发布记录](https://platform.kimi.com/blog/posts/changelog)（2024-11-04、12-02 是相邻小节），[GitHub](https://github.com/MoonshotAI) 的相邻 UTC 日创建检索 | 已检查 | 已查官方入口无本日记录；仓库创建不是发布证明 |
| SRC-TENCENT-HUNYUAN | 按授权和安全边界暂停整个来源及不可分内容；未扫替代入口 | 受阻 | 未扫描，不作零命中判断 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布记录](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4) 与 [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) | 受阻 | 当日旧智谱 Research 档未恢复；现代公告和仓库索引不能替代 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers) 的 2024 英文目录；论文日期越过 11-11 与 11-06 到 10-02，技术博客分页到 `has_more=false`；核 [ByteDance-Seed](https://github.com/ByteDance-Seed) | 已检查 | 已查目录日期无命中；2024 英文可见返回与总数口径不同，不可据此断言全部历史发布 |
| SRC-BAIDU-ERNIE | 旧[技术博客](https://ernie.baidu.com/blog/zh/) 返回现行主页；[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 与[千帆发布历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)；真 2024 年 11 月段夹于 11-07、11-12 | 受阻 | 千帆已查无本日 API 记录；旧 ERNIE 研究/技术博客的本日档未恢复 |
| SRC-XIAOMI-MIMO | [MiMo 首版作者记录](https://github.com/XiaomiMiMo/MiMo) 和[小米官方披露](https://ir.mi.com/static-files/a8632d5c-a670-4539-a881-90219b6109b2#page=3) 将首个公开 MiMo 模型置于 2025-04 | 不适用 | 2024-11 未有该公开来源 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[MiniMax-AI](https://github.com/MiniMax-AI) 与本日邻界的域限检索 | 受阻 | 当前目录和公开仓库没有本日历史技术发布档；见 §5 |
| SRC-ARXIV | [2024 年官方日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 与 [11-08 存档](https://web.archive.org/web/20241108024618id_/https://arxiv.org/list/cs/new)、[11-11 存档](https://web.archive.org/web/20241111023832id_/https://arxiv.org/list/cs/new) 夹无本窗公告；DataCite 作对照 | 已检查 | 官方发布批次判空，不把周末投稿、邻日条目、登记时间或截屏抓取时间当公告 |
| 表外：[ACL Anthology](https://aclanthology.org/2024.emnlp-main.0/) | 定点查 EMNLP 2024 记录，初次导入 [#3991](https://github.com/acl-org/acl-anthology/pull/3991)、修正 [#4024](https://github.com/acl-org/acl-anthology/pull/4024) 和[官网会期](https://2024.emnlp.org/) | 已检查 | 月级出版元数据不作日级凭证；初导入及修正合入不在本窗，修正 PR 的当窗说明不构成模型/系统增量 |

除表内 ACL 定点核查及已有原件的日期/证据核对外，未发现仍需要开启的本窗按需会议批次、RFC 或重要发布；未扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。只写已核实在窗内且通过贡献筛选的家族；当前目录的历史缺口和已隔离的来源不当作已完成审阅。

## 4. 证据与知识整合

无入选项，无 Books 写入。两类容易误判的依据是公告时区和重收录：[arXiv 实际公告跨日验证](../_sources/daily-20241111/DISCOVERY.md#arxiv-公告边界)与[机构附录的事件身份排除](../_sources/daily-20241111/DISCOVERY.md#定点身份与排除)均保留原件和局限，不从窗口外材料提炼书稿结论。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应的可核历史分片、原始发布材料或授权安全条件实际变化时定点重开：

- **授权/安全隔离：** 腾讯混元整源及不可分内容、另行界定的单件 Google/OpenReview 材料没有访问、镜像补查或采用。只有授权和安全边界允许时才考虑重开受影响的单项；不以替代渠道填补。
- **研究历史归档：** [Anthropic Research](https://www.anthropic.com/research)、[DeepMind](https://deepmind.google/research/)/[Google Research](https://research.google/pubs/)、[智谱 Research](https://www.zhipuai.cn/zh/research)、[旧 ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[MiniMax 技术博客](https://www.minimax.io/blog) 的 2024-11-10 日期分片未恢复。现行入口、可读发布史及窄查询不能证明完整历史。当前留作终态覆盖保留；收到各机构该日历史索引、已存档的原始发布页，或可约束北京时间归属的作者版本记录时，只重开对应来源与该材料。Seed 目录的可见语言切片也不外推到未返回条目；取得本日具名原始发布才定点复查。

窗外记录不阻塞本窗：11-11（北京）的 arXiv 批次和 SeedEdit 目录日期、11-12 的 Qwen Coder 官方发布与 HOI-Swap v2 的最早可能 arXiv 公告均不搬入本日；前者的目录日期或提交时间不替代其正式发布证据。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）。

结论：通过

复核美东公告日程与北京时间换算，重查 DataCite 当窗 0、下一日控制 780（只作登记旁证），核对目录中 SeedEdit 记录恰在右端点、Meta 条目正文与已有 HOI-Swap 原论文归并、ACL #4024 修正内容及跨日合入。逐项核对固定来源状态和终态理由；零候选仅指可核资料，不把不可恢复的历史目录当作零发布。无可整合项，不改 Books。
