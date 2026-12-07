# Daily Research — 2024-09-22

**规范：** V3
**窗口：** 2024-09-21 ～ 2024-09-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:10:05+08:00

## 1. 结论

本窗确认 DeepMind 更新了已公开研究的期刊目录，Qwen2-VL-72B 模型卡补入已发布技术报告的引用。前者缺本日刊方正文的精确版本证据，后者的 README 差分只有引用字段。没有本日准入候选，Books 无写入。

arXiv 09-21 实际回放与 09-20 的发布榜逐字相同，官方通知排期和 DOI 登记也支持该日没有新公告。各机构旧目录的保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Research News](https://openai.com/news/research/)现页，[API changelog](https://developers.openai.com/api/docs/changelog)旧段 09-12→09-26。 | 受阻 | 09-21 旧 Research 日级档未恢复；API 相邻版本之间无条。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)目录与窗前 [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)一方发布角色。 | 受阻 | 现目录为今期开口，未恢复当日完整研究切片。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 09-26→09-21→09-19，[Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog#09-19-24)的相邻 09-19/09-24 版本。 | 受阻 | 09-21 [Learned feature representations](https://deepmind.google/research/publications/90369/)提供摘要和 TMLR 链接，该日精确刊方正文未独立证实。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)精选、[AI Blog p9](https://ai.meta.com/blog/?page=9)、[Engineering 2024-09](https://engineering.fb.com/2024/09/)可见日期。 | 受阻 | 当前可见的工程档无法恢复当日 FAIR 研究档。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/)确认 Qwen2.5 09-19；[72B HF 09-21 历史](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)对比两份精确 README。 | 已检查 | 09-21 增 BibTeX 和链接，无该事件的新训练或权重证据。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API Updates](https://api-docs.deepseek.com/updates/)旧段 09-05 V2.5 → 12-10。 | 已检查 | 历史日志范围及具名身份之间无本日条。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)2024-09-02→2025-02-17、[组织](https://github.com/MoonshotAI)、[平台 changelog](https://platform.moonshot.cn/docs/changelog)相邻月份。 | 受阻 | 月度联网搜索缺首日和原技术正文。 |
| SRC-TENCENT-HUNYUAN | 维持用户整源和同身份停止。 | 受阻 | 未发请求，需用户明确恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)09-12→10-28、[组织](https://github.com/zai-org)、[发布日志](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 夹窗的新闻页不能填未恢复的 09-21 研究档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[公开论文](https://seed.bytedance.com/en/public_papers)及 2024 同源接口，两个分组各查 0/20/40。 | 受阻 | 实际条目和 total 不匹配，论文及技术博客的旧日目录不足。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle Releases](https://github.com/PaddlePaddle/ERNIE/releases)、[sitemap](https://ernie.baidu.com/sitemap-0.xml)历史切片。 | 受阻 | 未能恢复 09-21 旧研究目录。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)、[GitHub](https://github.com/XiaomiMiMo/MiMo)与[首期论文](https://arxiv.org/abs/2505.07608)。 | 不适用 | 首批 MiMo 技术在 2025 公开。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[GitHub](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、中英 news p9–10。 | 受阻 | 现导航和新闻不足以覆盖旧日研究声明。 |
| SRC-ARXIV | [09-21 实际回放](https://web.archive.org/web/20240921030129id_/https://arxiv.org/list/cs/new)与 [09-20 原榜](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new)逐字相同，[官方排期](https://info.arxiv.org/help/availability.html)及当日 DOI 查询补核。 | 已检查 | 09-21 无新公告；上一榜 317/61/243 均不算本日原始命中。 |
| SRC-OPENREVIEW | 本日由 DeepMind 期刊文献的版本比对触发。维持原停点，按厂商目录和作者已公开的精确 arXiv 版本核身份。 | 受阻 | 未向 TMLR/OpenReview 请求；需可读同身份刊方正文与本日发布字段。 |

[原始来源、日期与版本证据](../_sources/daily-20240922/SOURCE_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无本日准入材料。

## 4. 证据与知识整合

Qwen2-VL-72B 的本日模型卡差分只在 BibTeX 中补标题、作者和 09-19 已公开论文。DeepMind 目录的期刊身份独立于 arXiv 提交状态；本次可读摘要不支持把旧实验再次归入 09-21。Books 无改动。

## 5. 缺口与下一步

**本窗终态保留项。** DeepMind [期刊目录](https://deepmind.google/research/publications/90369/)有 09-21T00:00Z、TMLR 和可读摘要，唯一全文链接指向期刊端。[arXiv v2](https://arxiv.org/html/2405.05847v2)在 6 月已含特征复杂度、出现次序、出现率、输出位置及下游模型的对照，[v3](https://arxiv.org/html/2405.05847v3)交稿在 BJT 09-21，公开排期在窗外。可恢复材料为带本日正式发布时间的同身份、可访问刊方正文，或经授权的同版本原件与可比前版。取得后只重开 §2 的 Google/OpenReview 条目。

其余历史目录缺口各以原日可访问清单或带发布字段的原件恢复。Kimi 需要 2024-09 联网搜索的首次技术原件及日级依据。Hunyuan 维持整源和同身份停止，待用户明确授权恢复后定点核验。本窗保留项不用于正面证据、Books 或无遗漏断言，能取得原件时仅重开 §2 对应来源。

**窗外。** 2405.05847v3 的 09-20T23:11:44Z 交稿已过周五美东 14:00，按官方计划转周一晚一批，即 BJT 09-24。由 09-25 Daily 核原榜与实质差分。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立重算 09-20 与 09-21 两份原始回放 SHA-256，核对原榜内头、停发排期和 DataCite 空登记；没有把前日 621 条算作周六公告。逐项复核两条有贡献信号的线索。Qwen 精确 README 差分只变 BibTeX，DeepMind 有官方目录与摘要，但既有 arXiv v2 覆盖主体控制且 v3 提交不代表当日刊版公开，维持刊版保留项。抽核 OpenAI、Z.ai 相邻边界和 Seed 的字段冲突，未把残缺也未把搜索空白当作机构无发布。无准入家族，无需 Books 写入。V3、仓库内链接及 Git 空白检查通过。
