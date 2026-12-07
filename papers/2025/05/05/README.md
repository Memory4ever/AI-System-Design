# Daily Research — 2025-05-05

**规范：** V3
**窗口：** 2025-05-04 ～ 2025-05-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:28:04+08:00

## 1. 结论

已检查的范围内，没有确认落在 5 月 4 日且达到贡献门槛的材料：入选 0 个材料家族、完成候选审阅 0 个、没有 Books 写入。arXiv 的常规公告日程在本窗没有公告槽；这不是根据提交量或空检索结果推得的。Moonshot 官方仓库有一条当日第三方复现报告，指出长文档评测结果不一致，但不足以作为同协议反证或勘误。部分历史目录未覆盖到本窗，腾讯混元沿用既有访问停止；这份日报不作全源无遗漏断言。

## 2. 来源覆盖

按日期与主题检索，未扫描每周来源；没有识别到本窗按需触发。实际查询、停止点及排除样本见[当日来源记录](../_sources/daily-20250505/RESEARCH.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 和 [官方 RSS](https://openai.com/news/rss.xml)；新旧 RSS 原始 `pubDate` 换算北京时间均无本窗条目，近邻为 5 月 2 日复盘和 5 月 5 日两条新闻 | 已检查 | 结论限于官方 RSS 收录；Research Index 没有独立的历史筛选结果。 |
| SRC-ANTHROPIC | Research 与 News 初始列表；另读[官方 Research 归档的原始日期字段](../_sources/daily-20250504/SUP_anthropic_20261011.raw)，近邻 4 月 28 日、5 月 29 日；[Integrations](https://www.anthropic.com/news/integrations) 5 月 1 日、[AI for Science 公告](https://www.anthropic.com/news/ai-for-science-program) 5 月 5 日均非本窗 | 已检查 | 仅覆盖 Research 返回的历史条目与具名公告，不保证全部发布或应用记录。 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 7 页](https://deepmind.google/blog/page/7/) 9 个 5 月条目的原文日；[Google Research 5 月归档](https://research.google/blog/2025/05/) 9 个条目；两处均无本窗条目 | 受阻 | 两个 Blog 切片有日期边界；独立 Publications 检索未形成日级首公开清册。 |
| SRC-META-AI | Meta Research → Publications；核[保存的官网 Blog 第 4 页](../_sources/daily-20250504/SUP_meta-page4_20261011.txt)（5 月 1 日至 5 月 13 日间无 5 月 4 日）及 [Publications 第 7 页](../_sources/daily-20250504/SUP_meta-publications-page7_20261011.txt)（4 月 28 日至 5 月 13 日间无 5 月 4 日） | 已检查 | 只覆盖两个官网历史分页切片及官方事件补检，不把目录标日当成论文首次公开。 |
| SRC-QWEN | [官方 Blog 第 2 页](https://qwenlm.github.io/blog/page/2/) 日期降序跨过窗口：Qwen3 4 月 29 日、Qwen3 Embedding 6 月 5 日 | 已检查 | 官方 Blog 可见日期目录无当日条目。 |
| SRC-DEEPSEEK | 官网 [研究索引](https://deepseek.com/news/)及 [官方 API Log](https://api-docs.deepseek.com/updates/)；研究索引可见最早到 5 月 14 日，Log 日期标题跨 3 月 24 日和 5 月 28 日 | 受阻 | API Log 已跨窗，网站研究索引初始可见切片未到当日。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 4 月 7 日与 5 月 6 日之间无条目；[MoonshotAI](https://github.com/MoonshotAI) 相关 GitHub issue 页与 BJT 一日限定搜索，唯一返回为 Kimi-VL #46 | 已检查 | #46 是未配平的用户复现，按 §5 隔离；搜索只覆盖所列主题及可索引字段。 |
| SRC-TENCENT-HUNYUAN | 既有访问停止继续适用；本日未访问、重试或换路 | 受阻 | 当日目录和原件未核，不能视作无事件。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 初始及其加载更多页参数；第 2/3 页同止 2025-12-07；[GLM-4 README](https://github.com/zai-org/GLM-4) News 跨 4 月 14 日与 7 月 2 日，另读官方 Release Notes 首屏 | 受阻 | 官方 Research 目录没有恢复 5 月 4 日切片；补充入口仅覆盖其列出的版本。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)及 [GitHub](https://github.com/ByteDance-Seed)；官网目录检索接口 `publish_year=2025` 浏览日期标题，Publication 5 段、Blog 3 段；相关近邻 MxMoE 官网 5 月 5 日 | 已检查 | 只确认官方可见目录的日期，不将索引日期作为全文首次公开证明。 |
| SRC-BAIDU-ERNIE | 原 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) → [官方研究目录](https://ernie.baidu.com/zh/research/)，止 ERNIE 4.5 开源 6 月 30 日；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 版本条目止 2025 年 6 月 | 受阻 | 当前研究目录未覆盖 5 月 4 日；日期主题补检未获当日官方原件。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)与 [XiaomiMiMo/MiMo](https://github.com/XiaomiMiMo/MiMo)；定点核 4 月 30 日已有 README、报告 v1 的 5 月 12 日提交及本窗唯一返回的 GitHub issue #20 | 已检查 | 本窗 issue 是无回复的社区询问，不是模型发布；仅覆盖已查的早期 MiMo-7B 官方轨迹。 |
| SRC-MINIMAX | 英文、中文 Research 列表，Agent Tech Blog 与官方 GitHub 入口；以 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 1 月 15 日和 [MiniMax-M1](https://www.minimax.io/news/minimaxm1) 6 月 16 日定界已知发布 | 受阻 | 现有中英文目录及 Agent Tech Blog 不是当日完整历史日清册。 |
| SRC-ARXIV | [2025 年适用的官方公告日程和假日表](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：本窗为美东周六中午至周日中午，下一常规槽为北京时间 5 月 5 日 08:00；无当日改期线索 | 已检查 | 结论仅限标准公告流；旧 `submittedDate` 结果及按月包不是本窗公告证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无通过日期和贡献筛选的材料家族。Kimi-VL 的复现差异为未配平的纠错线索，不作为候选评分。

## 4. 证据与知识整合

无可整合的本窗候选；未作 Books 改动。Kimi-VL #46 中的评测争议只记录在 §5，不据此改写现有评估或视觉语言模型章节。

## 5. 缺口与下一步

- 本窗终态保留项：[`Kimi-VL` #46](https://github.com/MoonshotAI/Kimi-VL/issues/46) 于 5 月 4 日 18:59（北京时间）提出 MMLongBench-Doc 评测差异。第三方使用不同答案抽取器，且未证实权重、图像处理及 prompt 协议配平；[原作者 v1](https://arxiv.org/html/2504.07491v1) 的 Table 3 与 §4.1.6 也并非同一数值。6 月 10 日的协作者建议并未给出配平重跑或勘误。只在取得同权重/数据版本、同图像预处理/提示和答案抽取器的逐题对照结果，或作者公开正式勘误后重开。当前不用于正面证据、Books、性能结论或无遗漏断言。
- 本窗终态保留项（来源）：腾讯混元源未覆盖；既有访问停止约束仍有效，不请求或改道。其余受阻来源所缺的官方日级切片和已查断面见 §2；这些保留项不用于正面证据、Books、性能结论或无遗漏断言。如获得列出当日项目相关发布与日期的官方历史切片，仅重开相应来源和事件。

窗外线索：ByteDance Seed 的 [MxMoE 官方目录项](https://seed.bytedance.com/en/public_papers/mxmoe-mixed-precision-quantization-for-moe-with-accuracy-and-performance-co-design)显示 5 月 5 日（北京时间），[arXiv v1](https://arxiv.org/abs/2505.05799v1) 是之后提交；供报告日 5 月 6 日定点核验该目录事件与全文首次公开是否同一事件。本窗不采用、不阻塞。

## 6. 复核

复核者：`/root`（非本日报作者）

结论：通过

独立复算了留存 RSS 的北京时间日期，核对 Qwen 与 Meta 目录的目标日边界、arXiv 下一常规公告槽，以及 Kimi-VL 工单原文、作者版表格和正文。第三方答案抽取器不同，且作者正文与表格不是同一数值，不能写为已配平的反证。复核要求作者补足实际目录切片、区分限查与未恢复后，隔离项均有重开条件；本窗无入选项、无 Books 改动，不主张全源无遗漏。
