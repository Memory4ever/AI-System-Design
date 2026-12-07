# Daily Research — 2024-01-28

**规范：** V3
**窗口：** 2024-01-27 ～ 2024-01-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:36:03+08:00

## 1. 结论

所查公告及机构档目没有可确认的本窗研究候选。arXiv 当窗两次回放都是 01-26 的旧榜；智谱实际存在 ChatGLM3 示例重组，回读原补丁后按贡献门槛排除。已独立复核，0 家族入选，无 Books 写入。未恢复的历史机构目录隔离在 §5，不宣称无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)逐条解析时间戳，前一可见为 01-25、后一为 01-31；本窗 0，社区转述不算 | 已检查 | 限 RSS 与可定位的官方正本 |
| SRC-ANTHROPIC | [01-23 News](https://web.archive.org/web/20240123004341id_/https://www.anthropic.com/news)、[01-28 Research](https://web.archive.org/web/20240128223818id_/https://www.anthropic.com/research)已恢复可读；最新研究 01-14，旧 API/条款不入窗 | 已检查 | 限可见目录 |
| SRC-GOOGLE-AI | [Research 01 月档](https://research.google/blog/2024/01/)和 [DeepMind Publications](https://deepmind.google/research/publications/page/6/)邻接跨窗，未找到目标日条目 | 已检查 | 限所列编辑档目 |
| SRC-META-AI | [01-29 Research](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/)是六项旧作精选；沿原页链接实读[02-09 Publications p1](https://web.archive.org/web/20240209055615/https://ai.meta.com/results/?content_types%5B0%5D=publication)，自 01-25 到 11-05，停止于目标日期以下 | 受阻 | 缺可核的同期按日期分页/专题目录；后续列表仅证可见范围，非完整当日覆盖 |
| SRC-QWEN | [01-30 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)实读，首两篇 01-25 和 01-23 | 已检查 | 限官方历史 Blog |
| SRC-DEEPSEEK | 01-13 主站只有导航，现代新闻未覆盖本窗；官方 Coder、LLM、MoE 默认分支各复查本窗 Git 记录 | 受阻 | 三个项目无当窗 commit；缺机构历史公告/同日版本原件 |
| SRC-MOONSHOT | [01-29 Kimi](https://web.archive.org/web/20240129143743id_/https://kimi.moonshot.cn/)已实读为产品壳；旧开发者文档仅在 03-27 恢复，现代 Blog 无本期索引 | 受阻 | 待同期可读公告或技术目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查询 | 不适用 | 授权范围排除 |
| SRC-ZAI | [ChatGLM3 01-27 提交](https://github.com/THUDM/ChatGLM3/commit/9484f8204f1536e338a5557138a65e31d2a3984d)及旧版做法回读；仅重组已有微调路径，GLM-4 发布文字不是本次差额 | 受阻 | 已处置唯一命名线索；缺同期 Research 带日期目录 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers)及 2024 API 切片 0/20/40；有总数与分页、无文章字段 | 受阻 | 待 2024 带文章和日期的目录或同日原稿 |
| SRC-BAIDU-ERNIE | [01-27 文心原站](https://web.archive.org/web/20240127053106/https://yiyan.baidu.com/)是产品壳；邻近机构稿不在窗内 | 受阻 | 待同期技术博客或作者稿 |
| SRC-XIAOMI-MIMO | [公司报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)显示 MiMo 首发于 2025-04 | 不适用 | 只限 MiMo 来源 |
| SRC-MINIMAX | [01-12 旧主站](https://web.archive.org/web/20240112065154/http://minimaxi.com/)仅备案页；旧平台近邻至六月，恢复的旧接口不带日期 | 受阻 | 待同期技术版本公告 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20240127050239id_/https://arxiv.org/list/cs/new)、[晚档](https://web.archive.org/web/20240127150246id_/https://arxiv.org/list/cs/new)的三段均标 01-26，后档为 01-29 | 已检查 | 未见本窗新榜，限官方公告通道 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无确认候选；§5 的保留项不是零命中或覆盖通过。

## 4. 证据与知识整合

没有已确认候选可评分或进入 Books。[当日发现记录](../_sources/daily-20240128/DISCOVERY.md)保留三段榜面、机构补查及代表排除，包括本窗实际出现但没有新增机制的 ChatGLM3 微调示例。它不是零活动，也不为全量机构历史覆盖签字。

## 5. 缺口与下一步

**本窗终态保留项：** 以下均不计候选，不用于正面证据、Books 或无遗漏断言。现有可执行检查已审结；新原件达到对应条件时只重开该来源行。

- Meta：精选页和晚近可见论文索引已读；若取得 01-27 同期有日期的完整分页/专题目录或当日带版本的 Meta 原发布，重开 §2 的 Meta 行。
- DeepSeek：三项官方仓库默认分支和主站替代入口已查；只有补到同期 Research/News 可读目录或具名当日技术稿/版本才重开。
- Moonshot：同周只恢复产品壳，旧开发者手册不在窗；补本窗时间可证的作者技术公告或可读的当时目录。
- 智谱：具名 Git 提交已处置，其余缺同期 Research 目录或当日同主题的作者原文；取得其一时只重开对应条目。
- Seed：年度接口只返回计数与分页，未交付日期和论文；补带条目与日期的 2024 列表（只查本窗）或当日具体稿。
- ERNIE：同日原件仅产品入口；补当日或相邻时段可读的技术目录、带日期的作者稿或版本事件。
- MiniMax：旧站/开发者文档未给当窗时间，补同期可读目录或带明确版本日期的发布。无需重下已经证实无技术目录的壳。

## 6. 复核

复核者：主协调者（非本日报作者）

结论：通过

[独立记录](../_sources/daily-20240128/INDEPENDENT.md)核对 14 条来源行、三份实际榜面、4 个分层代表排除和 7 个隔离的历史目录缺口；区分正式研究列表、精选与产品壳。0 家族入选，无 Books 写入。没有重扫旧榜全文或声称未知目录已覆盖。

机器校验：`python3 -B scripts/validate_research.py --report papers/2024/01/28/README.md`，通过；不替代上述语义复核。
