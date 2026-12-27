# 2023-04-16：整日独立复核

复核者：主协调，非本日报作者。结论：通过限定来源覆盖、具名排除和无 Books 写入处置。

- 重新解压[当窗 arXiv 原榜](20230415.arxiv.20230415013237.html.gz)，在 `dt` 逐项取主 ID 共 496，New/Cross/Replace 三个栏头都为 Fri 14 Apr 23；有序 ID 的 SHA-256 为 `c32cd5667739b9e031e14cd9c3b720705fc69058d84f32be846bff4ea1cf8a44`。联合[适用日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)与当日零 DOI 登记旁证，未把相邻批次或全部宽表当本窗队列。
- 原始 [c34ad40](https://github.com/zai-org/ChatGLM-6B/commit/c34ad400929ffed96599054b11527343e634993d.patch)只增加 train.sh 指向本地基座的文字说明；[e182e13](https://github.com/zai-org/ChatGLM-6B/commit/e182e13cf51474b5f5a445a5f024a144a941d701.patch)仅调整列表、词句、输出提示和量化选项注释。新旧 checkpoint 分支、载入调用及 quantize 实际语句在旧版已经存在。二者没有可采用的兼容性/量化机制差额，不把 commit 字段当发布时间，不把文档话术写进 Ch30/35。
- 检查日级 RSS/Atom、历史 CDX 的来源范围及暂停隔离；独立取 Seed US/CN 的论文/博客共四个切片，返回 11/0/0/0、各无续页，原日期换算后本窗无命中。补查不替代历史目录，失败项按 §5 留独立重开条件。无待审候选与书稿写入。对具名排除和实际公布规则已核全，没有逐项重判旧榜。
