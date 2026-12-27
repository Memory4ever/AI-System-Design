# 2023-03-06 Daily：日级独立复核

复核者：Sartre，未撰写 [03-06 日报](../../06/README.md) 或 [发现记录](DISCOVERY.md)。

结论：通过。北京 2023-03-05 窗没有可确认的材料通过准入，没有 Books 写入。外部原件缺口保持隔离；未以 03-05 日报的结论替代本窗检查。

- 北京窗换算 UTC `[03-04 16:00, 03-05 16:00)`。按 [历史官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，下一例行公告是美东周日 20:00，即北京 03-06 09:00，已在窗外。实读 `/tmp/asd-20230306` 的分时探针和 `/tmp/asd-20230303-nearest.html`：后邻 [03-05 16:29:18Z 回放](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new) 的实际页头仍为 Fri 3 Mar、收件 03-01→03-02；核分界 #1/#310/#364、止 #598、原字节 SHA-256 与发现记录一致；不把它作新批或逐项任务。CS 精确 CDX 与独立重取的 cs.AI 精确 CDX 都实返 `[]`；DataCite 原件 `total=0`。这不排除未获具名原件的非例行事件。
- 从官方 OpenAI RSS 实取 1,492 个带发戳条目，按本窗裁得零。Google Atom 原件零 entry 且无下一页，Meta Newsroom 精确切片 `[]`，没有把外窗博客、旧公告或当前公开目录的年级记录移入。近邻回放是定位而非本窗覆盖：独立重查 FAIR 的 [精确 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2F&from=20230304160000&to=20230305155959&output=json&filter=statuscode%3A200) 返回空，新近邻为 [03-05 17:08:45Z](https://web.archive.org/web/20230305170845/https://research.facebook.com/publications/)，北京时间 03-06，不能补本窗；Google Pubs 近邻指向 03-06 03:37:20Z，DeepMind 重试外包 JSON 仍返回明确超时。建议作者在 §2 或发现记录补记上述重试，它们没有改变覆盖或候选判断。
- 分层还核了 Seed 只限现接口回填、具名后发项目只限项目自身、仓 API 响应限额不等于空结果及 Hunyuan 用户暂停。无待逐项验的窗内拟入选和实质更版信号；不打开无关学科或旧榜全文。终态保留只以同窗原发、正文或日期证据定点重开，不用于候选、主张或覆盖保证。

V3 校验通过。请作者移除 §5 已完成的独立复核待办、保留外部条件，写 §6 和状态；未改其日报、来源记录、Books 或游标。
