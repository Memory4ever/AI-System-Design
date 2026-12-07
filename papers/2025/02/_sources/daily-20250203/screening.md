# Daily 2025-02-03 来源与筛选

检查时间段（北京时间）：2026-12-02 13:30–13:34。唯一目标窗：北京时间 2025-02-02，等价 UTC `[2025-02-01 16:00, 2025-02-02 16:00)`。只处理 Daily 来源；本文记录的是查询范围和可复核判断，不是机构全量历史归档。

## 查询范围与停止点

- 机构线索限定 `February 2, 2025` / `2025-02-02` 和模型、训练、推理、生成、多模态、Agent 等主题，分别按官网域名收窄。已核的前后边界及仍存在的旧目录限制见报告 §2；搜索只发现线索，不证明某天没有发布。Anthropic 发布、安全事件仅作防护及日期定点核对，不整理绕过流程。用户明确排除腾讯混元整源及 `FDruZlKWUb` 单一家族，不获取其原件、镜像或重试；不扩大到其他 Google 材料。AI for Science 暂缓。
- 对公开仓库，只核必要的附带查漏记录。GitHub REST `commits?since=2025-02-01T16%3A00%3A00Z&until=2025-02-02T15%3A59%3A59Z&per_page=100` 首页：MoonshotAI/Kimi-k1.5 一条，QwenLM/Qwen2.5-VL、deepseek-ai/DeepSeek-R1、MiniMax-AI/MiniMax-01 为成功返回的空数组。提交时刻并不证明精确首公开；不能借这几个样本替代全机构。GLM-4 Releases 一页为空；ERNIE Releases 一页落在 2025 年 01–03 月的发布记录为零，不代表该项目没有源代码更新。
- arXiv 普通公告是中央排程，不需要逐类假造 02-02 列表。2025 归档的[官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给出的 Sunday `20:00 America/New_York` 是北京周一 09:00；Friday 和 Saturday 无正常公告，所列假期没有 02-02。本窗 `cs.CL`、`cs.LG`、`cs.DC`、`cs.AI`、`cs.CV`、`cs.RO`、`cs.AR`、`cs.PL`、`cs.OS`、`cs.PF`、`cs.IR`、`cs.MA` 的普通公告在日期层统一判定，未从存量分类拉题摘。定点恢复 [cs/new 01-31 22:59:31Z](https://web.archive.org/web/20250131225931id_/https://arxiv.org/list/cs/new)和 [cs.CL/new 02-01 10:28:01Z](https://web.archive.org/web/20250201102801id_/https://arxiv.org/list/cs.CL/new)的原 HTML，两份页头均为 `Showing new listings for Friday, 31 January 2025`。只用页头定位上一个发布批次，未核整榜题目。下一批次只检查下文所述具名项，未将宽榜变成逐篇筛选队列。

## 代表性排除与日期边界

### Moonshot Kimi k1.5：切除预览接入示例，不是新的接口契约

[精确提交的 GitHub 原始记录](https://api.github.com/repos/MoonshotAI/Kimi-k1.5/commits/613e53d43769601d2b74304d138f7a1873e67f41)显示作者与 committer 字段为 `2025-02-02T05:25:01Z`（北京时间 13:25:01）。这是目标窗限定查询返回的唯一 Kimi k1.5 提交。完整 `files` 数组仅 `README.md`，精确差分在 `## Citation` 之前删掉 `## Test Model by API`：包括旧预览申请说明和使用 `kimi-k1.5-preview` 的客户端示例。原有模型设计说明没有改，diff 不含模型/客户端/服务端实现。它改变读者能从 README 找到的接入信息，不证明鉴权规则、beta 资格、服务可用性或推理接口行为实际变化；[官方博客](https://platform.kimi.com/blog)从 2025-02-17 Kimi Latest 回到 2024-09-02，未找到给该文档动作定性为服务发布的原件。不入选；也不把撤下内容当成仍有效的操作说明。

### OpenAI Deep Research：发布事件在下一北京自然日

[产品原文](https://openai.com/index/introducing-deep-research/)显示 `February 2, 2025`，不附时区。官方账号[预告](https://twitter.com/OpenAI/status/1886149471249264675)的[平台原始字段](https://cdn.syndication.twimg.com/tweet-result?id=1886149471249264675&lang=en&token=1)为 `created_at=2025-02-02T20:27:31.000Z`，账号 `OpenAI`、ID `1886149471249264675`，给出直播时间 4pm PT / 9am JST。二者分别对应北京时间 02-03 04:27:31（预告发出）及 08:00（直播排程）。[官方直播回看](https://www.youtube.com/watch?v=YkCDVn3_wiw) watch HTML 的 `publishDate` 与 `uploadDate` 均为 `2025-02-02T16:26:51-08:00`，即北京 02-03 08:26:51，字段是录像发布、不是第一位用户开通时刻。把日期标签与有时区的第一方发布活动分开，排除本窗。不把前序 o3-mini API 事件或下旬 Deep Research System Card 算作同日新发布。

### Google DeepMind Decoding-based Regression：目录日期不是首版正文的公告日

[机构目录页](https://deepmind.google/research/publications/141785/)显示 `February 2, 2025`，未给可用于北京时间换算的时间字段；`View publication` 与 `Download` 分别指向 arXiv 的 `/abs/2501.19383`、`/pdf/2501.19383`，是同一家族，没有另一稿的公开依据。读完摘要，数值字符串的自回归建模能否以普通 next-token 目标承担条件分布表达有技术相关性；不把表格回归的摘要主张外推到通用 LLM。其[精确 v1](https://arxiv.org/abs/2501.19383v1)提交为 2025-01-31 18:37:42Z，按当时公告规则最早 Sunday 20:00 EST（北京 02-03 09:00）；[精确 DOI 元数据](https://api.datacite.org/dois/10.48550/arXiv.2501.19383)为 `arxiv.content` / `findable`、`registered=2025-02-03T02:51:41.000Z`。关键是独立于该组合推断的[同期 cs.AI 原榜](https://web.archive.org/web/20250203131144id_/https://arxiv.org/list/cs.AI/recent)：抓取时间为北京 02-03 21:11:44，`Mon, 3 Feb 2025` 区段列出 `2501.19383`，HTML 链接明确为 `2501.19383v1`；[另一份 cs 原榜](https://web.archive.org/web/20250207015110id_/https://arxiv.org/list/cs/recent?show=50&skip=1942)同一日期标题下复现该 ID。`2501` 编号不是北京时间日期证据；不以 DOI 注册字段冒称实际公告秒值。移交真窗口，不把目录标签当独立正文首发事件。
