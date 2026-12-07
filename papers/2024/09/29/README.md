# Daily Research — 2024-09-29

**规范：** V3
**窗口：** 2024-09-28 ～ 2024-09-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:43:32+08:00

## 1. 结论

北京时间 09-28 的线上回放仍是周五旧榜。窗口内外比对的旧榜有 482 New、55 Cross、273 Replacement，均属前日。日期化登记补查没有新命中，因此本日未重筛旧榜。

本窗所见 CogVideoX 分支同步和既有训练器副本均未达到准入，候选 0 项。训练器原型与随后纠错按各自公开事件保留。此次无 Books 整合；各固定来源可读的时段和仍缺的历史材料见 §2 和 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [前窗末](https://web.archive.org/web/20240927155948id_/https://arxiv.org/list/cs/new)、[窗内早](https://web.archive.org/web/20240928033053id_/https://arxiv.org/list/cs/new)和[窗内末](https://web.archive.org/web/20240928155855id_/https://arxiv.org/list/cs/new)为同一完整周五榜。CDX 70 个周六抓取一个 digest，周一榜才更换。 | 已检查 | [BJT 当日注册](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-27T16%3A00%3A00Z+TO+2024-09-28T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10&sort=name)0；登记用作公告佐证。 |
| SRC-OPENAI | [Research](https://openai.com/research/)、[09-30 Research 历史快照](https://web.archive.org/web/20240930151446id_/https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 09-26→09-30 和 [API log](https://developers.openai.com/api/docs/changelog) 09-26→10-01。 | 受阻 | 新闻/API 日期切片未见新候选，Research 仅有周末前后入口快照，缺当日专门研究目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[09-29 历史 News](https://web.archive.org/web/20240929185514id_/https://www.anthropic.com/news)及 [API Changelog](https://platform.claude.com/docs/en/release-notes/overview)；两份历史 News 最近项目可见 09-19 Contextual Retrieval。 | 受阻 | 主 News 当日快照未回出，材料以实际可读邻日和近年日志为界。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 09-26→10-09、[Google Research 2024](https://research.google/pubs/?category=2024)、[Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 09-25→09-30、[Gemini changelog](https://ai.google.dev/gemini-api/docs/changelog)。 | 受阻 | [窗内研究档](https://web.archive.org/web/20240927162832id_/https://research.google/pubs/) 可读 15 张卡和 2024 年总量，缺可核逐条日期和完整本窗切片。已停止的 Google/OpenReview 身份只据原停止范围重开。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[AI News p10](https://ai.meta.com/blog/?page=10) 09-24→09-30、p9 后续和[工程月档](https://engineering.fb.com/2024/09/)。 | 受阻 | 当日 FAIR Publications 日期清单不可得；已可读邻点不等 FAIR 全档。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/) 与 [p6](https://qwenlm.github.io/page/6/)，Qwen2.5 09-19 至后续；[VL AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)、[Qwen2.5 72B](https://huggingface.co/api/models/Qwen/Qwen2.5-72B-Instruct/commits/main) 主支历史，Qwen/QwenVL 精确日期 PR。 | 已检查 | 样本官方工件最新相关 09-25；定点主支和 PR 本窗无记录。 |
| SRC-DEEPSEEK | [站点](https://www.deepseek.com/)、[正式版本日志](https://api-docs.deepseek.com/updates/) 09-05→12-10、[V2.5 主支](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) 八条带时历史。 | 已检查 | 版本日志和可见 V2.5 工件都无当窗新事件。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)、[日期日志](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30 与当前 [组织仓](https://github.com/orgs/MoonshotAI/repositories) 的当期项目定位。 | 已检查 | 可核平台记录跨窗，09-30 工具变化在窗外。 |
| SRC-TENCENT-HUNYUAN | 按既有用户指示保留全源及同身份停止。 | 受阻 | 仅经用户明确允许且原始入径可用时恢复相应范围。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏与 [p2](https://www.zhipuai.cn/zh/research?page=2)、[官方版本说明](https://docs.z.ai/release-notes/new-released)、Cog/GLM 日期化 GitHub PR 及 commits。#376 和 d9e75ce 已逐具名处置。 | 受阻 | 当日 Cog/GLM 的可见切片已核，智谱旧研究目录与原技术事件日期历史缺失。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、2024 论文请求 19/18/10/0，博客 2/0/0/0；对应列表和 [项目组织](https://github.com/orgs/ByteDance-Seed/repositories)定点。 | 受阻 | 两个分页统计仍为论文 52、博客 31，缺行无身份，已回出分段不能代替完整历史覆盖。 |
| SRC-BAIDU-ERNIE | [当前技术博客](https://ernie.baidu.com/blog/zh/)、[官方 release](https://github.com/PaddlePaddle/ERNIE/releases)、有限日期 [commit 页](https://github.com/PaddlePaddle/ERNIE/commits/main?since=2024-09-27T16%3A00%3A00Z&until=2024-09-28T15%3A59%3A59Z)。 | 受阻 | 限日仓历史未见匹配。博客近档 2025-06，缺本日技术或版本原件。 |
| SRC-XIAOMI-MIMO | [项目站](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo) 与 [MiMo v1](https://arxiv.org/abs/2505.07608v1) 的 2025 首段。 | 不适用 | 此来源所述项目当时尚不存在。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Tech Blog](https://agent.minimax.io/docs/techblog)、组织仓和双语 news API 的 p8–10。 | 受阻 | 页项 6/5/0，最早英文 2025-02、中文 2024-10-23，目标日专题目录缺失。 |
| 表外：[Diffusers](https://github.com/huggingface/diffusers) | 由 CogVideoX d9e75ce 的训练器原件触发。定点 [#9482](https://github.com/huggingface/diffusers/pull/9482)、[精确补丁链](https://github.com/huggingface/diffusers/pull/9482.patch)、开头与 09-21 两个树、v0.30.3/v0.31.0 文件。 | 已检查 | 所核差分为已有工件身份和静态语义，未执行训练。 |

[实际查询、原榜与停止](../_sources/daily-20240929/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无达到准入的当窗材料。

## 4. 证据与知识整合

无。

## 5. 缺口与下一步

**本窗终态保留项。** OpenAI Research、Anthropic Research/News、Google Research、FAIR、智谱旧目录、Seed 未返回条目、ERNIE 与 MiniMax 按 §2 的具体缺段保留。仅接受当期官方目录、具名工件的可核公开日期或相同入口的原始回放，得到后只重开对应行。混元和已知 Google/OpenReview 验证停止保持原边界。本窗保留项不用于正面证据、Books 或无遗漏断言。

**具名排除和窗外移交。** [CogVideoX #376](https://github.com/zai-org/CogVideo/pull/376) 是 09-28 可验证的分支同步，不把既有 xDiT、Replicate 或 V2V 修订重计。[d9e75ce](https://github.com/zai-org/CogVideo/commit/d9e75ce3f5013c05c796aa573ccb719d6146ce9d) 的训练文件与 Diffusers 早期同工件仅差两处空行，当前可见 Git 时刻不授予本窗首公开。分清 09-20 的 #9482 初次原型、09-21 的分支稿、[CogVideoX #389](https://github.com/zai-org/CogVideo/pull/389) 的 10-05 BJT 公开及合并，以及 Diffusers 后来的纠错合并和正式版本。未借此改变既有日期。

## 6. 复核

复核者：/root/weekly_org（非作者）

结论：通过

独立重算跨窗四份周五原榜的相同 SHA，核 70 个周六 CDX 回放、星期、半开日界及 DataCite 零登记与邻窗新榜。读到 #376 的公开 UTC 字段、完整净差分与实际双父，核 d9e75ce 的 1,623 行和 Diffusers 前稿 1,625 行只差两空行，同时复核更早的同一训练器草稿。没有当窗新增机制或 Books 写入。抽核 Google 历史列表、Seed 分段与 Anthropic 近档，没有把目录缺段当零条。V3、仓库内链接及 Git 空白检查通过。
