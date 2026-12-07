# 2024-10-20 BJT arXiv 公告和日期角色

本次 Daily 的单日查询半开窗为 `[2024-10-19T16:00:00Z, 2024-10-20T16:00:00Z)`。对 New、Cross、Replacement、撤回信号保持相同的北京时间窗。

| 入口 | 实际切片与停止 | 作用 |
| --- | --- | --- |
| [CDX 原榜返回](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20241019&to=20241021&output=json&filter=statuscode:200) | 132 条存档记录（不含字段头），UTC 10-19 无，10-20 29 条同 digest，第一条 10-20 16:00:56，已在本窗末界之后 56 秒。10-21 有 103 条索引记录作为下一日期的可见性边界。 | CDX 的时间是抓取时间。多个存档项不是多个公开事件。 |
| cs 原榜三次请求 [01:30Z](https://web.archive.org/web/20241020013000id_/https://arxiv.org/list/cs/new) / [08:00Z](https://web.archive.org/web/20241020080000id_/https://arxiv.org/list/cs/new) / [15:00Z](https://web.archive.org/web/20241020150000id_/https://arxiv.org/list/cs/new) | 都重定向到 [20241020160056 的实际正文](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new)，字节数均 2,831,943，SHA-256 `5dba8f802d03f7ac39ae0258e52a7249dc8a54adf7d54c213007d8983093c377`。正文标题 Friday, 18 October 2024，959 个榜位（571 New、67 Cross、321 Replacement）。 | 证实可取得的近邻是同一份周五榜。没有逐篇重读或计为 10-20 的 959 个命中。 |
| [DataCite 本窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-19T16%3A00%3A00Z+TO+2024-10-20T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10&sort=name) / [后一个北京时间日](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-20T16%3A00%3A00Z+TO+2024-10-21T15%3A59%3A59.999Z%5D&page%5Bsize%5D=10&sort=name) | 本窗 `arxiv.content` findable 登记页 1 空、total 0。相邻后窗仅验证分页开头 10 条及 total 813，停止在页 1，未将后窗记录引入本报告。 | 登记补检针对首次发号，不代表各旧版本的登记或全文覆盖。 |
| [arXiv OAI 10-19 UTC](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-19&until=2024-10-19&set=cs) / [10-20 UTC](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-20&until=2024-10-20&set=cs) | 10-19 `noRecordsMatch`。10-20 完整一条、无续页 token，`2406.12701` 只有 06-18 v1，10-20 datestamp 是 OAI 元数据标记。题摘是 ALE 流固耦合与降阶求解，不属本项目大模型系统，也无本日替换。 | 行政更新和实际版本发行分开。整个 UTC 日的枚举仅做 BJT 窗口边界校验。 |

[官方公告日程](https://info.arxiv.org/help/availability.html)与[保存日程与发号规则的 2025-01-06 文档版本](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)在此次周末的切分相同。该表说明新稿、Replacement、Cross 与撤回公告都按计划公开。周日晚 20:00 EDT 是 10-21T00:00:00Z，即北京时间 10-21 08:00。合读直接原榜、注册补检与 OAI 行政过滤，本日没有取得合约定义内的 arXiv 当日公告候选。这一结论范围是正式公告机制和已查入口。如后来得到同一北京时间星期日的官方具名特发或更正，就定点重开该 ID 和版本。
