# 2023-06-11 Daily 独立复核

复核者：Codex 本会话（非本日主稿或来源账本作者）

检查时间：2026-12-21T16:28:42+08:00

结论：通过。只签此回执，不改[主稿](../../11/README.md)及其状态字段。

## 公告与换版正例

北京时间 2023-06-10 对应 UTC `[2023-06-09T16:00:00Z, 2023-06-10T16:00:00Z)`。重放[首份](https://web.archive.org/web/20230609160637id_/https://arxiv.org/list/cs/new)、[中间](https://web.archive.org/web/20230610011734id_/https://arxiv.org/list/cs/new)和[末份](https://web.archive.org/web/20230610154229id_/https://arxiv.org/list/cs/new)，均是 Fri 9 Jun 的旧榜。从 `dt` 项内配对 `itemN` 与摘要 ID，New / Cross / Replace 为 358 / 67 / 209，共 634 个连续编号、634 个不同 ID；三个按序哈希前缀为 `7bfb46f498c4bb58`、`c35f2fe77784aae7`、`eef6ac7fceac3d3f`。重新查[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230609160000&to=20230610155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=200)得到 91 次捕获、三种 archive digest（76 / 10 / 5 次）；额外回放另两种 digest 的[代表一](https://web.archive.org/web/20230609173456id_/https://arxiv.org/list/cs/new)和[代表二](https://web.archive.org/web/20230609214957id_/https://arxiv.org/list/cs/new)，标题、三组计数和有序 ID 哈希仍相同。既不把 91 次回放当 91 批公告，也不声称抽检了所有正文。

[窗外换榜正例](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new)实为 Mon 12 Jun，计数变为 281 / 49 / 197，哈希为 `7b3d8f09f2a4fb15`、`b2d9a8fa61fcd206`、`a9da1b737b3a5bc9`。复跑 [DataCite 的 `arxiv.content` 窗口](./DISCOVERY.md#同期公告)，北京 06-09/10/11/12 分别为 788/0/0/675。它只旁证首次 DOI 注册，不证明无修订；结论以同期新稿、交叉和修订三段实际延续为依据，不以周末推零。未用 Catchup，未重跑相邻日，不把旧榜交给全文队列。

## 具名排除与机构边界

- **Meta/EACL：** [Meta 卡片](https://ai.meta.com/research/publications/efficiently-upgrading-multilingual-machine-translation-models-to-support-more-languages/)标 June 10, 2023，未给时区；[ACL Anthology 论文](https://aclanthology.org/2023.eacl-main.111/)的 `citation_publication_date` 为 `2023/5`，[会刊](https://aclanthology.org/volumes/2023.eacl-main/)同为 2023-05，[Crossref](https://api.crossref.org/works/10.18653/v1/2023.eacl-main.111)只给发表年和 5 月会议、不提供 `published-online`，不能造一个五月日号。[作者稿 v1](https://arxiv.org/abs/2302.03528v1)的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2302.03528)仅见该一版，提交 02-07 15:20:13Z，注册 02-08 01:59:51Z。对读题名、作者、卡片摘要与 [EACL 正文](https://aclanthology.org/2023.eacl-main.111.pdf)的方法和表 2 的消融，词表/权重初始化、学习率调整和低资源重采样已在原文；卡片没有另发技术制品或新版本证据。不以卡片日重新收录。
- **Google 与 FAIR 可执行的补查已做：** Google 月档仍以 06-09 / 06-13 夹住目标日；同期 Publications 后端的 [03:34:30Z JSON](https://web.archive.org/web/20230610033430id_/https://research.google/static/data/publications-e34cd0db2d9ae9dde66db5352ebc90a95104ce436738c4defda06e81292d8415.json)与另一种 CDX digest 的 [06:51:18Z JSON](https://web.archive.org/web/20230610065118id_/https://research.google/static/data/publications-e34cd0db2d9ae9dde66db5352ebc90a95104ce436738c4defda06e81292d8415.json)实际内容一致，均 14,974 条、2023 年 261 条，未见可裁切日级首公开的字段或 BibTeX 线索；DeepMind 窗前回放的 AlphaDev 不重计。另从 FAIR Publications 精确 URL 实读 [04:08:13Z](https://web.archive.org/web/20230610040813id_/https://research.facebook.com/publications/)和 [06:18:21Z](https://web.archive.org/web/20230610061821id_/https://research.facebook.com/publications/)两份目录，提取 59 个同序 publications 路径，无可复演日筛或 next 链接；日期混有 6 月下旬及 8 月出版标签，不是目标日首公开清单。两源仍只能等同期日级目录或带可核公开时间的具名原件。
- **其余分层回核：** OpenAI RSS 1,481 条，目标窗 0，近邻 06-01 / 06-13；同读 06-09 Research 回放只见窗前具日条目。Anthropic 旧 News 相邻 05-24 / 06-13，另取两份近窗 Research 原始回放，SHA-256 前缀均 `9516fc19643cab7c`。按[账本查询](./DISCOVERY.md#机构来源)重取 Qwen、DeepSeek、Moonshot、Z.ai、百度、MiniMax 六个作者仓的默认分支目标窗记录，均为 HTTP 200 空数组，只证明该查询，未再扫全年或遍历机构域。Seed 英文两页与旧单页独立复取均为同序 11 个 ID，旧响应报 12 但 `has_more=false`、空 token，英文技术博客 0；未识别条目仍不能归窗。未把中文零项、公司／模型线历史边界或暂停来源当作首发覆盖；未访问任何腾讯入口。

未发现仍可执行且会改变本窗判断的来源动作。§5 隔离项须按现有条件定点重开，不支持候选、Books、完整覆盖或性能／安全保证。无确认候选，因此无应写 Books 的条目或待验的 Books 改动。主稿 V3 校验通过，不代替本回执的语义判断。
