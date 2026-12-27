# Daily Research — 2023-07-06

**规范：** V3
**窗口：** 2023-07-05 ～ 2023-07-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T15:54:36+08:00

## 1. 结论

本窗未确认有足够日期和技术证据的候选，完成候选审阅 0，Books 无改动。美国独立日不是零公告的前提：窗内三次同期 arXiv CS 官方榜回放仍是上一批，窗后的对照已经换榜，且两侧 DOI 登记均非空。另核三条易因日期误入的预印本或修订线索，均不能归入本窗。OpenAI 的 Superalignment 是研究计划，不是已交付的方法或评价。机构历史目录不齐，此结论是“未确认入选”，不是“全网零发布”；不跨窗凑足 5～8 项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)、现行 RSS 和[历史原帖](https://web.archive.org/web/20230705170451id_/https://openai.com/blog/introducing-superalignment)；读 Our approach、The new team 与脚注，研究计划未过贡献门槛 | 已检查 | 现行 RSS 无该旧条目；原帖只给美国站点日期，首个已见存档在窗外，不能反推首公开 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [2024-01-17 Newsroom 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)；旧目录相邻日期为 06-29、07-11，核 [Claude 2](https://www.anthropic.com/news/claude-2) 原文日期 | 已检查 | 只覆盖已归入官方旧目录的文章 |
| SRC-GOOGLE-AI | [Research Blog 7 月档](https://research.google/blog/2023/07/)最早为 07-06，共 9 个不同日期，`?page=2` 返回同一组；[DeepMind 第 11 页](https://deepmind.google/blog/page/11/)月卡展开原帖，最靠近 07-05 的已核原帖为 07-11 | 受阻 | 博客有明确读点；论文索引未建立 07-05 日级首发终点，见 §5 |
| SRC-META-AI | [AI at Meta](https://ai.meta.com/research/)、[Publications](https://research.facebook.com/publications/)、Blog 第 12–16 页及旧域 CDX；[Threads](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/) 是产品而非模型系统报告，Llama 2 的官方公告在 07-18 | 受阻 | 旧 CDX 是抓取集合，不是首发索引；当前列表又有专题插入，不能封闭 FAIR 窗口；见 §5 |
| SRC-QWEN | [Qwen 博客](https://qwenlm.github.io/blog/qwen/)及[作者年表](https://github.com/QwenLM/Qwen)；开源 Qwen-7B/Chat 记录为 08-03 | 已检查 | 年表说明该开源模型线日期，不追认未记录的同期技术报告 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)及[作者 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)历史节点；现代官方入口未产生目标窗项目 | 受阻 | 缺 2023-07 日期可筛的官方发布索引；见 §5 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)、[官方站](https://www.moonshot.cn/)及[作者组织](https://github.com/MoonshotAI)；现存入口未定位当日原件 | 受阻 | 当前列表未提供目标窗的可复演日级历史；见 §5 |
| SRC-TENCENT-HUNYUAN | 注册每日来源；本次依用户指令暂停，未访问主站、备用入口或聚合检索 | 受阻 | 未查，不判零；待明确授权恢复本日该来源，见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、ChatGLM 与 ChatGLM2 默认分支窗内查询均空；ChatGLM2 微调脚本的[合入](https://github.com/zai-org/ChatGLM2-6B/commit/b99e3d74c965d3f3d24cb420d6690c870b25d8ca)为 07-04 04:07:01Z | 受阻 | 分支提交记录不等于官网发布，当前官网未建立当日旧目录证据；见 §5 |
| SRC-BYTEDANCE-SEED | [Research / Blog](https://seed.bytedance.com/en/research)同站年度数据；2023 论文分页 0 → 10 → 结束，11 个 ID，无 7 月日期，年度博客返回 0；对读旧响应 12/11 | 受阻 | 旧计数多 1 但无可翻页，缺具名身份和首公开；见 §5 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 作者仓](https://github.com/PaddlePaddle/ERNIE)的窗内 commit API（空）及官方 Q2 报告入口 | 受阻 | 季报入口返回 403，当前博客无目标日旧目录；默认分支只是局部检查，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/)及[首代作者稿 v1](https://arxiv.org/abs/2505.07608v1)，属于 2025 的 MiMo 模型线 | 不适用 | 只判断注册的 MiMo 模型线，不外推到其他小米团队 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 和[作者组织](https://github.com/MiniMax-AI)均已查；现存入口未给当日原件 | 受阻 | 历史产品时间表不能替代 2023-07-05 技术首发索引；见 §5 |
| SRC-ARXIV | [同期官方榜与 DataCite 正对照](../_sources/daily-20230706/DISCOVERY.md#arxiv)：窗内名义公告前一次、之后两次和窗外正对照；CS 新稿/交叉/修订 497/73/389 留在 07-04 榜，窗后对照已改为 07-06 榜 | 已检查 | DOI 登记仅旁证，不给修订定日；不把非同期抓取或少数分类索引的空响应当零 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/publication/longnet-scaling-transformers-to-1000000000-tokens/) | 定点辨 LongNet v1 官网月份与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2307.02486) 的投稿、更新、登记三时钟 | 已检查 | 未找到 07-05 北京窗内的独立作者发布 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本窗无已确认入选家族；具名排除见[来源账本](../_sources/daily-20230706/DISCOVERY.md#exclusions)。

## 4. 证据与知识整合

无已确认的窗内新机制或重要修订可用于 Books。OpenAI 计划分别提出扩展监督、验证及端到端检验三个工作方向，但没有确定训练信号的构造、评价条件、基线或测量结果，不能当成验证过的后训练或评价机制。LongNet 的稀疏 Attention 设计和训练系统证据可能值得在真实归属日审阅，不能为本窗预支任何 Books 判断。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- **本窗外部终态保留：腾讯混元（`SRC-TENCENT-HUNYUAN`）。** 用户暂停阻止查证该源，当前无可执行的来源动作。这不是覆盖通过或零发布：不用于正面证据、候选、Books、无遗漏断言或任何性能／安全保证，也不阻塞其他来源的独立复核。仅在用户明确解除 `SRC-TENCENT-HUNYUAN` 暂停并授权补查本日后，定点重开本报告 §2 的腾讯行与本项 §5；按注册官方 Research「全部」入口查北京时间 2023-07-05 00:00 至 2023-07-06 00:00（不含），核具名原件、精确版本和首公开，确需备用入口时才按清单使用。不重开其他来源或日期；未获授权前不通过备用入口绕行。
- **本窗外部保留，不能支持覆盖结论：Google / DeepMind 和 Meta。** Google Research 博客月档已检查；仍缺日期可筛的 Google/DeepMind 出版或作者发布索引。Meta 旧域捕获只给抓取时刻，丢失 FAIR 发布首日覆盖。恢复时取得能跨 07-05 的机构日期分页、同期索引或带可核验发布时间的原件，再按题名定点初筛；入口、停止点和已知排除见[账本](../_sources/daily-20230706/DISCOVERY.md#institutions)。
- **本窗外部保留：Seed 2023 年少一个旧目录身份。** 现行两页和旧单页返回同一 11 个 ID，旧 `total=12` 但无 token。只有补到可绑定作者稿身份与公开日期的第十二条旧记录才重开[Seed](../_sources/daily-20230706/DISCOVERY.md#seed)；不猜它落在 7 月，也不另发跨日重复请求。
- **本窗外部保留：DeepSeek、Moonshot、Z.ai、百度和 MiniMax。** 现行目录和能够取得的作者仓日期过滤已查，但各自未留可界定当日首发的历史目录；不得宣称没有发布。只在取得受影响机构 2023-07 官方归档、具名项目带戳作者原稿，或百度可在同窗口核对的旧版站点时，按[账本](../_sources/daily-20230706/DISCOVERY.md#institutions)逐源重开。
- **窗外事实，不影响本窗收录：** LongNet v1、`2307.02477v1` 与 `2305.02301v2` 的 arXiv 投稿时钟已经晚于 UTC 16:00 的本窗上界，后续登记或版本处理又更晚。只在真实归属日按官方公告或可核验的独立作者首发处理。未编辑任何相邻日报。

## 6. 复核

复核者：主协调（非报告作者）
结论：通过

[非作者回执](../_sources/daily-20230706/INDEPENDENT_REVIEW.md)包括四次窗内榜单复演（最晚补到北京时间 23:48）与换榜正对照、首次 DOI 登记的边界、具名日期及贡献排除、不同机构的分层抽检、外部缺口和无 Books 修改。通过的是本窗按合同达到可验收状态；§5 受阻来源不作完整覆盖证明。V3 校验不替代此语义复核。
