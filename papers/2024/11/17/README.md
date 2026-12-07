# Daily Research — 2024-11-17

**规范：** V3
**窗口：** 2024-11-16 ～ 2024-11-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:01:00+08:00

## 1. 结论

北京周六无 arXiv 例行公告。在可核的固定机构发布与研究片段中，未见落在本窗、足以改变本项目设计判断的原始材料。无候选，无 Books 修改；历史目录缺口不等于零发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 到[官方 RSS](https://openai.com/news/rss.xml)，按 `pubDate` 换算北京时间；相邻 11-15 08:00 法国业务公告，下一项在 11-19。 | 已检查 | 未见本窗技术条目，未追公司新闻。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news) 定点检索 11-16；[Claude 平台发布史](https://platform.claude.com/docs/en/release-notes/overview#november-13-2024) 的 11-13 PDF 支持和 11-20 API 更新包夹。 | 受阻 | 此发布史不替代 2024 年逐日研究原索引；见 §5。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/) 的目标日域限搜索；[Gemini 模型变更日志](https://ai.google.dev/gemini-api/docs/changelog#11-14-24) 只有 11-14 的 `gemini-exp-1114` 与后续 11-21 条目；[官方十一月回顾](https://blog.google/innovation-and-ai/products/google-ai-updates-november-2024/) 只作线索。 | 受阻 | 无对应日全量研究快照；另有单材料隔离，见 §5。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) → [Publication 第 12 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12&sort_by=relevance) 的可见 2024 记录 11-20、11-19、11-14、11-10、11-06；再对 11-16 题目与日期作定点查找。 | 已检查 | 可见切片未命中；不声称 Meta 所有论文都在此目录。 |
| SRC-QWEN | [Qwen 官网](https://qwenlm.github.io/)与[官方 RSS](https://qwenlm.github.io/blog/index.xml)，[Turbo 1M](https://qwenlm.github.io/blog/qwen2.5-turbo/)的 RSS 时间 11-15 00:00:03 +08，明确不在窗。 | 已检查 | 没有把 API 发布挪到 11-16。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/) 、[官方更新](https://api-docs.deepseek.com/updates)及模型定点切片；[R1-Lite-Preview](https://api-docs.deepseek.com/news/news1120)标记 11-20。 | 已检查 | 可见相关发布未见 11-16。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)与[历史变更](https://platform.kimi.com/blog/posts/changelog)；2024 年小节 11-04→12-02，另查[MoonshotAI](https://github.com/MoonshotAI)的相关公开入口。 | 已检查 | 没有定位本日系统发布记录，不把 Git commit 日期设为论文日期。 |
| SRC-TENCENT-HUNYUAN | 按授权暂停整源及不可分内容，未访问、未换路。 | 受阻 | 不作零命中，以 §5 为准。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、[官方更新](https://docs.z.ai/release-notes/new-released)定点查 11-16；[GLM-4](https://github.com/zai-org/GLM-4)、[GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) 作者库 commit 查询按 UTC `11-15T16:00Z` 至 `11-16T15:59:59Z` 均空。 | 受阻 | 仓库查询不替代历史研究页；未恢复本日历史切片。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文列表](https://seed.bytedance.com/en/public_papers)与[2024 官方目录 GET](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)：英文论文倒序第 0 页请求 `count=20`，实际返回 19 条；相邻 ID 157/166 的 `PublishDate` 转北京为 11-13/11-20，中间无 11-16。英文 `article_type=2` 的第 0 页返回 2 条，token 20 无返回条目且 `has_more=false`。[中文论文列表的 2024 切片](https://seed.bytedance.com/zh/public_papers?publish_year=2024)内置数据同为上述 19 条。 | 已检查 | 只覆盖实际返回的英文记录，不外推到未返回的语言条目。 |
| SRC-BAIDU-ERNIE | [旧博客](https://ernie.baidu.com/blog/zh/)返回现行站，[作者库](https://github.com/PaddlePaddle/ERNIE)定点查模型发布，[千帆原始历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 精确提取 2024 年 11 月 `h2` 至下一月标题，邻项 11-14/11-20，无 11-16。 | 受阻 | 千帆产品史不能替代 ERNIE 研究历史。 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓库](https://github.com/XiaomiMiMo/MiMo)与[小米披露](https://ir.mi.com/static-files/a8632d5c-a670-4539-a881-90219b6109b2#page=3)将首个公开 MiMo 模型定位在 2025-04。 | 不适用 | 该系列公开源在目标日期尚不存在。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)及具日期的定点主题查询。 | 受阻 | 2024-11-16 的历史技术分片未恢复。 |
| SRC-ARXIV | [2024 年原公告日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 当时美东 20:00 对应次日北京 09:00；前后存档页眉确为 [周五 11-15](https://web.archive.org/web/20241115023719id_/https://arxiv.org/list/cs/new) 及 [周一 11-18](https://web.archive.org/web/20241118023455id_/https://arxiv.org/list/cs/new)，只取页眉止。辅助 [DataCite DOI 登记](https://api.datacite.org/dois?query=client_id%3Aarxiv.content%20AND%20registered%3A%5B2024-11-15T16%3A00%3A00Z%20TO%202024-11-16T16%3A00%3A00Z%7D&page%5Bsize%5D=1) 本窗 `meta.total=0`，仅为登记旁证。 | 已检查 | 时间先判空；没有用提交时刻、宽榜或后续抓取时刻制造候选。 |

只查当日固定源的项目主题。没有具体线索触发额外会议或工程发布，不扫每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。Qwen Turbo 1M、Gemini 实验 API 版本均不因周末重收而进窗；现有新闻和目录缺口不作候选。

## 4. 证据与知识整合

无。日期依据区分美东公告、北京时间归档与 DOI 登记；版本事实仅用于判断窗口，未搬入 11-16 作 Books 结论。

## 5. 缺口与下一步

本窗无剩余可执行待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在以下条件变化后定点重开：

- Anthropic Research、Google 研究索引、Z.ai、ERNIE 和 MiniMax 的当日完整历史发布分片未恢复；§2 已给实际有限出口和可见时间边界。取得具 11-16 日期的归档目录或作者原始发布即可复查该源当天的模型/训练/推理/Agent/Multi-modal 范围，不补查整个机构。Seed 仅据实际返回的英文目录，具名缺口照此恢复。
- 腾讯混元整源及不可分内容、另行界定的 Google/OpenReview 单件继续按授权隔离，不访问或另找镜像。只有授权与安全边界允许时，按对应单项重开。

## 6. 复核

复核者：独立日级复核代理 `audit20241117`（非报告作者）。

结论：通过

已核对全部 14 个每日来源的记录与状态；按来源和排除理由抽查 8 个来源的原始证据，未将未恢复分片当作零命中。未启动无具体线索的按需源，也未扩查每周来源。

- 日期门槛：直接取 arXiv 两份存档的正文页眉，分别为 11-15（周五）与 11-18（周一）；按 2024 年官方日程，美东 11-14（周四）与 11-17（周日）20:00 分别对应北京 11-15 与 11-18 的 09:00。北京 11-16 09:00 对应的美东周五 20:00 无例行公告；同窗 DataCite 登记数为 0，仅作旁证，未把提交时间当公开日。
- 分层抽查：按北京时间重算 OpenAI、Qwen 两份官方 RSS；OpenAI 的 11-15 法国业务公告既在窗外也不提供训练或系统机制，Qwen Turbo 1M 的发布时间在 11-15。核对 Gemini 官方日志的 11-14 与 11-21 两个模型版本、Meta Publication 第 12 页可见的 5 个邻近日期、Kimi 11-04 至 12-02 的更新及千帆 11-14/11-20 两侧原列表。Seed 复算论文日期并核对博客游标，纠正页容量与返回量的混写；中文列表内置数据未提供新增中文材料，仍保留语言缺口。
- 无拟入选项，不需逐篇评分或 Books 整合；无 Books 写入。未验证上述抽样之外的原始目录、未恢复历史切片或授权隔离材料；未访问暂停的腾讯混元及不可分内容、另行隔离的 Google/OpenReview 单件。可执行工作已收束，外部保留项按 §5 定点重开。

机器校验：单文件 V3 结构与一致性校验通过；新文件的 `git diff --no-index --check /dev/null` 无空白诊断。机器校验不替代上述语义验收。
