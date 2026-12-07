# 2024-08-31 arXiv 公告核对

## 历史规则和北京时间窗口

北京时间 2024-08-31 的半开窗口对应美东夏令时 08-30（周五）12:00 至 08-31（周六）12:00。按 [08-28 已生效的官方日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，常规发榜是美东周日至周四 20:00。目标窗内的唯一 20:00 槽在美东周五，官方日程无该槽。美东 09-02 Labor Day 属后续边界。此判断覆盖常规 New、Cross、Replacement 和撤回公告，不推断异步管理动作或出版方活动。

## 同期原榜

根据[具体回放索引](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20240831073000)读取原 `cs/new`，使用内页标题和分栏条数，未用抓取时刻给论文定日。08-31 和 09-01 捕获仍是 08-30 原榜，三个分栏计数相同，文件字节不同。

| 实际入口 | 内页日期；New / Cross / Replacement | 字节数 | SHA-256 |
| --- | --- | ---: | --- |
| [08-30 捕获](https://web.archive.org/web/20240830072154id_/https://arxiv.org/list/cs/new) | 08-30；333 / 55 / 198 | 1703131 | `9fc385c9e22155aaccfb446ce244f181c9792215555c2a89be336673676cd85a` |
| [08-31 捕获](https://web.archive.org/web/20240831073159id_/https://arxiv.org/list/cs/new) | 08-30；333 / 55 / 198 | 1702967 | `cce94fab198cba99675725bd42c148450676b32e6858529194e0b4a3fdff9301` |
| [09-01 捕获](https://web.archive.org/web/20240901073824id_/https://arxiv.org/list/cs/new) | 08-30；333 / 55 / 198 | 1358450 | `e9d0fbed89ea3aed2540395452a0379e45620fcbf80d8d70c27da46aa33f83b5` |
| [09-02 捕获](https://web.archive.org/web/20240902072750id_/https://arxiv.org/list/cs/new) | 09-02；288 / 40 / 205 | 1555556 | `7d519791b1db1de0e9ea72fa400a4821bc5a231a1c424d44734e9a0fb152a0f5` |

## DOI 登记对照

用 DataCite 的 `client-id=arxiv.content` 参数限制登记方，查询各北京时间自然日对应的 UTC 左闭右开登记区间，页长 5。前一自然日是正控，核对了实际首五条注册时间，不逐条读取其余登记。先前将 client 和 provider 写入自由查询表达式的试验连正控也为零，未用作证据。

| 北京时间自然日 | 实际查询 | 总记录数 | 停点 |
| --- | --- | ---: | --- |
| 08-30 | [前日正控](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-08-29T16%3A00%3A00Z+TO+2024-08-30T16%3A00%3A00Z%7D&page%5Bsize%5D=5) | 771 | 核首页五项，UTC 08-30 01:35～01:52，止于对照所需范围。 |
| 08-31 | [目标半开区间](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-08-30T16%3A00%3A00Z+TO+2024-08-31T16%3A00%3A00Z%7D&page%5Bsize%5D=5) | 0 | HTTP 200，空数组，响应 SHA-256 `45706046cbc5c2b1441c66db0d0485bb009399c21777fc4595a9f51bfda8d086`。 |
| 09-01 | [周末对照](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-08-31T16%3A00%3A00Z+TO+2024-09-01T16%3A00%3A00Z%7D&page%5Bsize%5D=5) | 0 | HTTP 200，空数组。 |

三个分栏轮次均没有当窗页，因此语言模型、训练优化、GPU 推理、部署、工具调用、多模态、编译与检索主题不扩入 08-30 的宽列表。上述登记结果只校准日程与回放，独立首发及非 arXiv 原件按实际身份处理。
