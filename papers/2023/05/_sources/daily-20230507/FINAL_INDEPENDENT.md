# 2023-05-07：整日独立复核

复核者：主协调，非本日报作者。结论：通过当窗限定来源覆盖及无候选／无书稿写入处置。

- 独立解析[窗首](https://web.archive.org/web/20230505160927id_/https://arxiv.org/list/cs/new)、[窗末](https://web.archive.org/web/20230506155902id_/https://arxiv.org/list/cs/new)实际原件，三个栏头均是 Fri 5 May。523 个有序主 ID 的换行分隔 SHA-256 均为 `03878862a0b6b1fed5195b6eb44d86ab5b076412aa1811003c19d0262406dbb7`。[窗后](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)才是 Mon 8 May、456 个主 ID，哈希 `60e0d3a5142671dfc8180884637b66bbf299b935580cdef956b4d543eef095c7`。分别限定为边界证据，不重扫相邻榜单，不把登记查询零条当唯一判据。
- [MPT-7B 原文](https://www.databricks.com/blog/mpt-7b)的 `datePublished` 为 05-05 11:57:41 UTC，换算仍是前一北京日，不在本日报重复导入。[ChatGLM PR #934](https://github.com/zai-org/ChatGLM-6B/pull/934)可见页上真实 merge 时间 05-06 08:20:31Z；用 Git 首父差分独立核实仅给 CLI 添加一行 `import readline`，不是推理机制修订。检查 ERNIE 抓取实际存在的五个 legacy refs，以半开 UTC 时间戳区间筛选无同窗提交，不作为机构无研究公告的证据。
- 抽核 Google 精确 Atom 为零、OpenAI 归档 Research/News 不是相同人口、Seed 11/0/0/0 现行年档限度及到期入口。§5 已隔离不可得目录与保持暂停的来源；MPT 属窗外待办，不阻本窗。无应入选的材料，无 Books 写入。
