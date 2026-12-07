# Daily Research — 2024-12-01

**规范：** V3
**窗口：** 2024-11-30 ～ 2024-11-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:47:00+08:00

## 1. 结论

在已核验的北京时间窗口内，没有材料家族进入候选，审阅完成 0 项，无 Books 改动。arXiv 当日无公告批次，与近窗提交、次日目录抓取是三件不同的事；其他来源仍单独检查。未恢复的日级目录和暂停来源不计为零命中。

## 2. 来源覆盖

入口、原始日期边界和停止位置见[当日发现记录](../_sources/daily-20241201/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 逐项解析 `pubDate` 后按北京时间筛选；相邻日期为 11-21 与 12-04，窗内无条目。 | 已检查 | 无 |
| SRC-ANTHROPIC | 两份当期 News 抓取均读到正文 `publishedOn` 边界，最新为 11-26 16:00 UTC；12-01 的 Research 正文最新为 11-19，均无本窗发布日期。 | 已检查 | 无 |
| SRC-GOOGLE-AI | 当期 DeepMind Blog 存档的日字段可回溯，Google Research Blog 抓取最新为 11-25；[Google Research 发表目录](https://research.google/pubs/?category=2024) 粒度为年，定日检索未恢复本窗目录切片。 | 受阻 | 博客已检查；独立的论文目录日级覆盖不可确认。 |
| SRC-META-AI | 12-02 抓取的官方 Blog 正文最新为 11-22；官方全局目录第 11、12 页跨 11-20 与 12-09，所见模型、训练与多模态条目没有本窗日期。 | 已检查 | 无；目录条目时间不代替首公开。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 的相邻 `pubDate` 为 11-28 的 QwQ 与 12-25 的 QVQ；窗内无条目。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方 API 更新](https://api-docs.deepseek.com/updates/) 的版本记录从 09-05 到 12-10；[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 发布记录与组织新建仓库补检无窗内该类事件。 | 已检查 | 按可见版本、仓库和官方日期索引判断，不外推为历史社媒完整。 |
| SRC-MOONSHOT | [Kimi 平台发布记录](https://platform.kimi.com/docs/changelog) 现版的 11、12 月条目与旧版日期节 11-04、12-02 的对应内容一致；MoonshotAI 组织仓库日期检索和 Kimi-k1.5 release 列表无本窗事件。 | 已检查 | 平台更新和可见仓库事件边界，不代表未收录的社媒。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及不可分材料；本窗未访问。 | 受阻 | 按授权隔离，不计零命中。 |
| SRC-ZAI | 先查[官方 Research](https://www.zhipuai.cn/zh/research)、[开放平台发布](https://docs.z.ai/release-notes/new-released)、GLM-4 仓库发布与组织日期检索；官网 AutoGLM/GLM-PC 一手正文日字段为 11-28，不在本窗。 | 受阻 | 当前 Research 和发布说明没有可验证的 2024-11-30 历史切片；单篇旧稿可恢复不等于目录完整。 |
| SRC-BYTEDANCE-SEED | 按官方 API 的 2024 年、US locale、日期倒序分别查论文与博客。两类首批末端均已早于本窗，且相邻 `PublishDate` 跨过本窗；未命中。 | 已检查 | `PublishDate` 为 Seed 目录日期，有具体条目时需核首公开。 |
| SRC-BAIDU-ERNIE | [千帆中文历史公告](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 11、12 月 `h2` 与日期列确证 11-29 后接 12-04；另查 ERNIE 博客可见历史与官方仓库 release，未见窗口事件。 | 已检查 | 仅覆盖有据的官方目录/公告切片。 |
| SRC-XIAOMI-MIMO | [MiMo 原始发布仓库](https://github.com/XiaomiMiMo/MiMo) 创建于 2025-04-26 UTC，[首代技术报告](https://arxiv.org/abs/2505.07608) 属 2025-05；该研究系列在本窗尚未出现。 | 不适用 | 无 |
| SRC-MINIMAX | 查英/中文 Blog、Agent Tech Blog、News、GitHub 组织日期查询；恢复到 2024-08-31 Video-01 官方单篇，但未恢复跨本窗的 2024 日级目录。 | 受阻 | 不将现代列表或单篇旧公告外推为本窗无发布。 |
| SRC-ARXIV | [当期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 与[当年节日公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/) 界定本窗无公告；DataCite 精确窗口 `registered` 为 0，邻近正控制非零。12 个分类本窗无批次可查。 | 已检查 | 不把提交时间、目录收录或 DOI 空响应单独作为时间证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无本窗拟入选材料，因而没有需要审阅或比较 Books 具体论点的材料。窗外原件只用于约束日期；受阻项不参与正面证据或 Books 决定。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [Google Research 2024 Publications](https://research.google/pubs/?category=2024)：年级目录与当期博客都不能证明论文首公开日是否落窗；当期目录可用的恢复结果没有给出日级切片。取得按日的官方索引，或研究条目的原始发布/版本带可核公开日时，仅重开 §2 `SRC-GOOGLE-AI` 的论文目录分支。
- [智谱 Research](https://www.zhipuai.cn/zh/research) / [发布说明](https://docs.z.ai/release-notes/new-released)：现有列表、仓库和可定位旧稿不能恢复目标日技术目录。取得当期 Research/News 目录或具体 GLM、Agent 模型/系统的原始发布记录且能确定日期时，仅重开 §2 `SRC-ZAI`；不改写已查的窗外日期。
- [MiniMax 技术博客](https://www.minimax.io/blog) / [News](https://www.minimax.io/news)：当前入口、可见旧帖和可恢复 News 存档不能确认本窗；需要有发布日期的当期目录或具名模型、系统变更的官方原件，届时仅重开 §2 `SRC-MINIMAX`。
- `SRC-TENCENT-HUNYUAN` 及不可分材料由用户暂停，只有明确授权恢复后才重开。用户暂停的特定 OpenReview 材料和 AI for Science 不在本窗范围；没有其他会议、版本或协议线索触发按需扫描。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

对照正式节日公告、日期转换与期刊下一份实际列表，确认 11-30 北京无 arXiv 公告，不使用登记零结果代替日程。抽核当期 Anthropic News/Research、Meta 官方 Blog、Seed 可读目录两侧日期、API 的 Kimi 现版月级与旧版日级区分、千帆相邻 h2。对 MCP、Genie 2、AutoGLM 原件作窗外控制；Google 年级目录与其余缺档/暂停项未记作零命中。无候选或 Books 写入；V3、42 项窗口测试、链接与空白检查通过。
