# 2023-03-20 Daily：来源物证与排除

独立窗口：北京时间 2023-03-19，UTC 半开边界 `[2023-03-18T16:00Z, 2023-03-19T16:00Z)`。本记录只覆盖当日 Daily。

## arXiv

- 实际查看[原始榜回放](https://web.archive.org/web/20230319150012id_/https://arxiv.org/list/cs/new)公告明标 Fri 17 Mar，New/Cross/Replace 从 #1/#323/#380 开始，止于 #597；597 个榜项、按 Abstract 链接去重也是 597。宽榜只核刊首与事件段，未变成窗内逐项审阅队列。CDX 请求 TLS 失败；另由 Availability 定位回放两份窗内实际榜，原字节完全一致。
- 实际窗内 03-18 19:07:53Z、03-19 01:58:17Z、03-19 15:00:12Z 三份 id_ 原件同 SHA-256 `1970ab2d4f321e5004ff2e3fc655196dfce64c207ea908a7e67785f2795b9f13`。另一个 04:00:06Z 定位不可回放，不用其占位充覆盖。
- [历史公告规律](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)在 EDT 仍无美东周五/周六例行公告；上一轮北京 03-17 08:00，下一轮时段北京 03-20 08:00，都不落本窗。日历只支持例行事件判断。[精确 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-18T16%3A00%3A00Z+TO+2023-03-19T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=1)实返 total=0，不替代公告或非例行版本账。

## 机构入口

- OpenAI RSS 实际 1,492 条，原发布戳转换北京时间后本窗无条；Meta Newsroom 当窗实物 `[]`。Anthropic、Google Pubs、DeepMind、FAIR 的同窗 CDX 重试在 TLS 层失败；用公开 Availability API 各取近邻定位，实际正文仅能用于已知具名线索。
- [Anthropic Claude 原发](https://www.anthropic.com/news/introducing-claude)03-14 界于本窗之前；Research 最邻近定位 20230320182750，实际回放 TLS 失败。FAIR 定位 03-16 22:25:22Z、Google Pubs 03-21 08:20:17Z，回放 TLS 失败，仅用于登记停点，不用作内容覆盖。DeepMind 旧 Blog 缺本窗可读原件。
- Google 定窗 Atom 当窗 0，未把 03-17 美西发布移入；近邻 Google Pubs 只提供恢复入口，不作正文。
- Qwen、Kimi、MiMo 按日报所据目标项目路径；DeepSeek 后建现名仓不能判断同期官网全量。MiniMax 现行技术 Blog 没有足以确定本窗的原始题录。
- Seed 2023 公开英语论文切片有 11 个日期标签，早端两条 02-20/05-25，本窗其间无行；目录标签并非发表日期，渠道外不外推。GLM-130B、ChatGLM-6B、ERNIE 官方仓之历史日端点实返 403 限额；按原协议到此，不要求绕过；腾讯混元确实未查。
- 只按各源恢复条件重开。上述有界窗口、旧榜和两个机构的已读切片不证明不存在其它可发布事件。
