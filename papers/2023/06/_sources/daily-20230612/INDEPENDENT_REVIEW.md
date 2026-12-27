# 2023-06-12 Daily 独立复核

复核者：Codex 本会话（未撰写本日主稿或其来源账本）

结论：通过。检查于 2026-12-21 16:34 +08:00；只签本回执，不改[主稿](../../12/README.md)状态。

## 公告与换版对照

目标窗北京 2023-06-11 自然日，即 UTC `[2023-06-10T16:00:00Z,2023-06-11T16:00:00Z)`。[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230610160000&to=20230611155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=180)实得 105 条、三种 archive digest（80 / 9 / 16 条）。独立重放[最早](https://web.archive.org/web/20230610164009id_/https://arxiv.org/list/cs/new)、[中间](https://web.archive.org/web/20230611043807id_/https://arxiv.org/list/cs/new)、[最末](https://web.archive.org/web/20230611155824id_/https://arxiv.org/list/cs/new)，补读另两种 digest 的 [06-10 16:45:13Z](https://web.archive.org/web/20230610164513id_/https://arxiv.org/list/cs/new)和 [06-10 17:36:48Z](https://web.archive.org/web/20230610173648id_/https://arxiv.org/list/cs/new)。五份均为 Fri 9 Jun，三组 358 / 67 / 209、634 个连续编号及不同 ID；从 `dt` 内 `itemN` 配对 `/abs/ID`，按组有序拼接，SHA-256 前缀一致：`7bfb46f498c4bb58`、`c35f2fe77784aae7`、`eef6ac7fceac3d3f`。最后回放距窗末 96 秒。

[Mon 12 Jun 窗外对照](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new)实见换榜，281 / 49 / 197、527 个不同 ID，三个哈希都改变。[DataCite 目标窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-10T16%3A00%3A00.000Z+TO+2023-06-11T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)独立复取为 0；本轮窗后 DataCite 重试未取得有效 JSON，换榜仍由原始榜正例支持。注册只作旁证，不顶替修订段，也不由周末、存档次数或重复旧榜推作品数；未用 Catchup，未读相邻日报或重扫旧榜题摘。

## 机构抽核与恢复边界

- **Google/DeepMind。** [Google Research 月档](https://research.google/blog/2023/06/)实读目标日前后相邻卡 06-09 和 06-13；按 UTC 半开窗重查 Publications 及旧 DeepMind Blog 的带/不带 `www` 精确旧键，四个均为 HTTP 200 空结果，不是空论文集。[DeepMind 06-12 综述贴](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems/)公布的是已开展工作的回顾，[RoboCat](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)官方标 06-20，未带来本窗候选。保留论文及作者发布的日级证据缺口，不把 Research Blog 夹界外推到论文索引。
- **Meta FAIR。** 独立重放[窗内 Research 门户](https://web.archive.org/web/20230611065910id_/https://ai.facebook.com/research/)，只见专题选编和 6 个可辨 publications 链接路径，非按日首发目录。补查旧 Publications 根页、新 Meta Research/Publications 根页和旧 Blog 根页的目标窗精确 CDX 均为 HTTP 200 空。检索到的具名 [多语翻译书目](https://ai.meta.com/research/publications/efficiently-upgrading-multilingual-machine-translation-models-to-support-more-languages/)标 June 10 且对应此前已发布的 [ACL 原件](https://aclanthology.org/2023.eacl-main.111/)，不当本窗增量。没有证据将余下缺口改判为已覆盖。
- **Seed。** 本次复取英文 token 0 → 10 → 空，实列 10+1，`total=11`；近邻 `PublishDate` 换算为北京 05-25、06-13，不作论文首公开。独立重放[旧单页](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)，原始响应 `total=12`，仍是同序 11 个 ID，`has_more=false`、空 token；英文博客及中文论文/博客的年度窄查询返回 0，均不代表首发覆盖。缺条只有拿到确切身份及首公开材料才重开。
- **其他每日源。** OpenAI RSS 1,481 条，当窗 0，近邻 06-01 / 06-13；旧 Research 精确键 200 空，[API 更新原件](https://openai.com/index/function-calling-and-other-api-updates/)标 06-13。Anthropic 窗后 Research 回放重算哈希 `9516fc19643cab7c`，最近日期 05-24。六个作者仓默认分支当轮复取均收到 API 限流，不能冒充独立得到空数组；核主稿只将它们记为局部切片且各源仍受阻，不用来排除当时全部活动。未因限流重跑机构全档，不访问腾讯主线或备用入口。

未发现影响零候选判断的可执行遗留项。§5 仍只在取得同期目录、具名发布或用户解除特定暂停时定点重开，不用于正面证据、Books、完整覆盖或性能／安全保证。无候选或实际 Books 写入待验；V3 结构校验已复跑通过。
