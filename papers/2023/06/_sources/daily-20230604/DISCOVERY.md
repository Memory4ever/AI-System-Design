# 2023-06-04 日报发现记录

本次窗口为北京时间 2023-06-03，UTC 从 06-02 16:00（含）到 06-03 16:00（不含）。执行日为北京时间 2026-12-12。

- [2023 年适用的 arXiv 公告说明](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)限制通常的公告日在美东周日至周四晚，北京对应周一至周五。[当日索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230603&to=20230603&output=json&filter=statuscode%3A200)定点回放的 [01:13:16 UTC 原件](ARXIV_CS_PRIOR_20230603011316.html.gz)以及 11:18:41 UTC 同一 URL 原响应均保留 `announced Fri, 2 Jun 23` 和 817 项。原榜中的主题检索属于实际公告日，不在此重复计数。
- [arXiv OAI-PMH CS 单日 arXivRaw 回应](ARXIV_OAI_20230603.xml.gz)返回 `noRecordsMatch`。[DataCite 的精确北京日窗 DOI 登记询问](DATACITE_REGISTERED_20230603.json.gz)首末同一页，计数 0。这些是辅助交叉印证，OAI 以记录更新状态为查询字段，DataCite 只覆盖 DOI 登记。
- [Google 官方 Atom](GOOGLE_RESEARCH_BLOG_ATOM_20230603.xml.gz)按 UTC 界调用 `published-min=2023-06-02T16:00:00Z`、`published-max=2023-06-03T16:00:00Z`、每页上限 50。`totalResults=1`，读取全文与链接的 03 月 v1，处置见日报 §4。
