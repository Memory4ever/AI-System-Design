# 2023-09-10 Daily：发现与续做

北京时间来源日 2023-09-09；UTC `[2023-09-08T16:00:00Z, 2023-09-09T16:00:00Z)`。检查时间 2026-12-16T10:26:12+08:00。只处理本日工作，不用 Catchup，不访问暂停来源。

## 日期与实际入口

- [适用的同期 arXiv 日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)。如使用首发组合依据，只对具名 v1 核投稿、日历和对应 DOI 的 `findable/arxiv.content` 登记。正文原公告优先；不将登记时刻改称实际公开时刻。
- [本窗 DataCite 登记入口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-08T16:00:00Z%20TO%202023-09-09T15:59:59Z%5D&page%5Bsize%5D=10)。已执行的宽检索只是标题/主题查漏；非题摘证据，不枚举无关领域或拟造候选数。
- 周末窗口 EDT 周五 12:00 至周六 12:00，北京 09-09。前一常规批为周四 20:00 EDT → 北京 09-08；Availability 查询时点 09-09 01:00Z/10:00Z 均指向 09-08 12:52:16Z 抓取，复取原 HTML 为 526 项旧批。DataCite 登记查询返回空，只作补检。
- [Seed目录记录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)在 09-09 标 AudioLDM 2；[v1 根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.05734)登记在 08-11 01:15:46Z，[版本记录](https://arxiv.org/abs/2308.05734) v2 投稿 09-09 15:33:19Z。该时刻是周六投稿，常规最早为周日夜的北京 09-11 批，不把机构目录标日当 v2 全文公开。只重开有明确公开时间的官方 v2 主稿或实际新制品。
- [AudioLDM 2 作者项目页](https://audioldm.github.io/audioldm2/)确认同一论文及代码入口，没有证明 v2 或新制品在本窗公开的日期字段。
- [llama.cpp 主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-08T16%3A00%3A00Z&until=2023-09-09T16%3A00%3A00Z)内嵌 `commitGroups` 13 条、`hasNextPage=false`。时区筛后 5 条：[#3078 API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3078)合入 09-09 09:12:10Z（开帖 09-08 05:41:01Z）；[#3089 API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3089)合入 09-09 08:46:04Z（开帖 09-08 23:16:25Z）；[#2995 API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2995)合入 09-08 16:01:05Z（开帖 09-03 19:12:42Z，网页提交秒级字段比 API 合入早 1 秒但同一北京时间日）；另 [ec2a24](https://github.com/ggml-org/llama.cpp/commit/ec2a24.patch) Nix 纳入既有 train 示例和 [7d99](https://github.com/ggml-org/llama.cpp/commit/7d99.patch)拼写，不另作机制。其余 8 条在窗前。`master-21ac3a1`、`master-4fd5477` 发布对象未恢复；只报主线。#3084 在本窗开帖、北京 09-11 才合入，作为主线变更见 [09-12](../../12/README.md)。
- [Qwen-7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[Qwen-7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)与 [Qwen-VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)返回 30、36、50 条，UTC 窗筛无修订；只限可见修订切片和三件制品。

## 停止范围

本窗为北京时间 09-09。以下为官方入口和 [Wayback Availability](https://archive.org/wayback/available) 的定点停止记录（按该日 08:00Z 请求）；返回的是抓取时间，不是原文发布时间。另对 Google Publications、Anthropic Research、DeepSeek、Moonshot、智谱的 exact CDX 本窗查询，HTTP 200 返回 []，是未见索引命中，不是未发布。

| 来源 | 当窗和替代路径停止点 | 恢复条件（均须确认是本窗） |
| --- | --- | --- |
| Google Research | [月档](https://research.google/blog/2023/09/)与 [DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)已按目录标日核题；现行 [Publications](https://research.google/pubs/)不是可按该日回放的目录，另按具体日期及 language model / reasoning 官方域名补检；[最近抓取](https://web.archive.org/web/20230910200922id_/https://research.google/pubs/)可回放 Publications 页面及长期分类链接，不能覆盖当窗上架变化 | 带公开日期的当窗 Publications 切片，或可核具体条目的官方原论文及发布说明 |
| Anthropic | [现行新闻](https://www.anthropic.com/news?subjects=alignment)邻项 [Claude Pro](https://www.anthropic.com/news/claude-pro)是 09-07；[最近 Research 抓取](https://web.archive.org/web/20230907212413id_/https://www.anthropic.com/research)可回放主题和筛选框，但不是本窗逐日目录 | 当期 Research 日期切片或直接作者正文 |
| DeepSeek | 作者 DeepSeek-Coder 仅返回后来工程；Availability 的官网近邻 20231107151928，晚于本窗 | 可核本窗公开时间的官方技术正文/制品 |
| Moonshot | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-08T16%3A00%3A00Z&until=2023-09-09T16%3A00%3A00Z)的 `refInfo.currentOid=4501715f7ca55f891990701e91a8bc58b37a7656`，`commitGroups=[]`；现行 Kimi Blog 无该历史日，官网近邻 20231210230844。早期误填的 `main` 无 `currentOid`，不作为证据 | 早期部署站点存档或当窗作者发布 |
| 智谱 | ChatGLM2 主线定界 09-04 与 09-11；首查 Research 路径最近抓取 20260628180638，不等同当年 Research | 当期 Research/平台带时间的正式技术记录 |
| Seed | 2023 英文论文接口 11/11、技术博客 type 2 英文返回空；Research 近邻 20250427134132 | 可核本窗的技术博客正文或发布制品；不从空 API 推断无发布 |
| ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-08T16%3A00%3A00Z&until=2023-09-09T16%3A00%3A00Z)的 `refInfo.currentOid=c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`，`commitGroups=[]`；千帆无该历史日，研究博客近邻 20250630092452。不用 `main` 空路由作证 | 当窗官方研究页或平台发布正文 |
| MiniMax | 官方 Blog 返回现代条目；Availability 请求超时；同期同 URL 的邻日查询返回的是 2026 年抓取，不读取为 2023 目录 | 当期官方技术正文、作者版本或制品 |

不把外部缺口当日覆盖通过，不用于正面证据、Books、性能或无遗漏断言；定点重开 [日报 §2](../../10/README.md#2-来源覆盖)对应行。腾讯混元不访问。
