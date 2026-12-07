# 2024 年 8 月：arXiv 历史公告恢复入口

仅保存预检找到的入口，供对应自然日独立恢复。表中是**公告日**，日报归次日；原始榜条数不是候选数。CDX 抓取时刻不是实际公告时刻。还未完成候选筛选、Books 判断或独立验收。

| 北京公告日 | 原始快照 | 已核范围 |
| --- | --- | --- |
| 08-15 | [CS](https://web.archive.org/web/20240815013652id_/https://arxiv.org/list/cs/new) | 正文三段 272 / 42 / 230，`LMVQAXTSYSN3NGE6STFJJGKF3JO2VEKJ`；另一抓取返回重定向，勿误记整日不可访问。 |
| 08-21 | [cs.LG](https://web.archive.org/web/20240821072401id_/https://www.arxiv.org/list/cs.LG/new)、[CS recent](https://web.archive.org/web/20240821072542id_/https://www.arxiv.org/list/cs/recent) | LG 三段 72 / 48 / 84，`LU4LTSTKDYVBLKHLFYPSZVPEB5OJ6SB2`；CS recent 正文明确只显示本日 455 个条目中的前 25 个，`SDH6LTDC7PQ3N6VPEVTNK4FT3RGUC232`，不代替三段整榜。 |
| 08-22 | [cs.CL](https://web.archive.org/web/20240822112143id_/https://arxiv.org/list/cs.CL/new)、[cs.LG](https://web.archive.org/web/20240822101129id_/https://arxiv.org/list/cs.LG/new)、[cs.AI](https://web.archive.org/web/20240822110123id_/https://arxiv.org/list/cs.AI/new)、[CS recent](https://web.archive.org/web/20240822091530id_/http://arxiv.org/list/cs/recent) | 分榜 40 / 18 / 50、52 / 47 / 83、32 / 76 / 74，须跨类去重。CS recent 只显示 401 个条目中的前 25，`5ASLSDD6CV7H2SAT67KS3YRJC3JILOUM`。按 CDX 未找到续页，不能将部分条目作全部。 |
| 08-23 | [CS](https://web.archive.org/web/20240825063032id_/https://arxiv.org/list/cs/new) | 周末回放仍显示 Friday 23，363 / 54 / 222；`W64YZOZAWJPWQW4IRIJNNK2Q72AELETR`。 |
| 08-26 | [cs.AI](https://web.archive.org/web/20240826131631id_/http://arxiv.org/list/cs.AI/new) | 34 / 84 / 52，`WWNIE6ESGYKWVGGDXXZCCRD4ARNNZPDE`；仅 AI 切片。 |
| 08-29 | [CS](https://web.archive.org/web/20240829014811id_/https://arxiv.org/list/cs/new) | 325 / 47 / 214，`FXW45EBTUQIPW7MH5EN6Y67RUV6PUIHP`。 |
| 08-30 | [CS](https://web.archive.org/web/20240830021402id_/https://arxiv.org/list/cs/new) | 333 / 55 / 198，`RNN7TKKFBOYFUWWZ5RNHVHY6FPWGMZKB`。 |

日期缺整份原榜时，只以已经核实的官方分榜支持该部分替换；旧月总表或注册元数据不能证明未恢复的替换为零。新稿可用同 ID 的 v1 提交、当年官方公告规则和 DataCite 可发现登记组成有界日期证明；须再按当日报告语义判断，两个月不共用候选。

补检 [CS recent 的日期范围 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Frecent%2A&from=20240821&to=20240826&filter=statuscode%3A200&collapse=digest&fl=timestamp%2Coriginal%2Cdigest&output=json)只找到上面两个首屏；同段 `cs/new*`、`cs/pastweek`、`arxiv.org/rss/cs` 及 RSS 子域入口没有返回可恢复条目。发现替代入口不等候选关闭，更不为其登记数建立审阅队列。

在 [DataCite 登记接口](https://api.datacite.org/dois)用 `client-id=arxiv.content` 和 `registered:[前一 UTC 日 16:00Z TO 当日 15:59:59Z]` 预检首结果：08-21、08-22、08-26 分别返回总计 851、761、656 条。仅证明各窗口存在该登记方的记录，未读取全部页或按学科筛选；不是既定的论文全量或追加待办数。

定点试验也确认，登记入口可把恢复范围收窄：在相同日期条件后加 `subjects.subject` 的四个精确分类短语（`Computation and Language (cs.CL)`、`Machine Learning (cs.LG)`、`Distributed, Parallel, and Cluster Computing (cs.DC)`、`Artificial Intelligence (cs.AI)`），分别测试 08-21、08-26 的第一页，共得到 270、196 个**登记检索命中**。响应可给题名、学科、摘要和带版本号的 `Submitted`/`Updated` 字段；使用时只以相关主题的命中指向精确 v1，仍须独立核对日期组合、原版摘要、撤回和家族，不把当前元数据的 `Updated` 当正式修订公告。其余覆盖分类、同义词和分榜按对应日补检；没有对这两组命中建立逐条审阅队列，也未完成语义筛选。

## 周末公告旁证

以下是各自北京时间**来源日**，其日报为次日。按 2024 时代公告排程及 [DataCite 原登记](https://api.datacite.org/dois)的 `client-id=arxiv.content`、`query=registered:[前一 UTC 日 16:00:00.000Z TO 当日 15:59:59.999Z]` 实取，八个日期均为 `total=0`，仅是无常规 v1 新批次的旁证，不是论文/机构/事件零命中或验收。当天作者稿和具名触发须由对应日报各自核查。

| 来源日 | 当窗 CS 原回放及边界 |
| --- | --- |
| 08-03、08-04 | [08-03](https://web.archive.org/web/20240802161822id_/https://arxiv.org/list/cs/new)、[08-04](https://web.archive.org/web/20240803160048id_/https://arxiv.org/list/cs/new)均同 Friday 08-02 的 `5EFQOSV5FBFFVTPRTMHB7S3PUKRXOQQW`。`www` 另一个 digest 回包截于 1 MiB，只显示相同日期的 New/Cross 和部分后段，不是额外公告。 |
| 08-10、08-11 | [08-10](https://web.archive.org/web/20240809160548id_/https://arxiv.org/list/cs/new)、[08-11](https://web.archive.org/web/20240810161914id_/https://arxiv.org/list/cs/new)均同 Friday 08-09 的 `AOT3MDUNSRLUJMPRYSK5ODRCRXUES2HR`。 |
| 08-17、08-18 | [08-17](https://web.archive.org/web/20240816160308id_/https://arxiv.org/list/cs/new)与 Friday 08-16 原件同 digest；[08-17 第二抓取](https://web.archive.org/web/20240816161120id_/https://arxiv.org/list/cs/new)、[08-18](https://web.archive.org/web/20240817161421id_/https://arxiv.org/list/cs/new)均 `FUS7WCPQI33BSO4TWR6536FCAY327HR4`，仍全部标 Friday 08-16 且为相同 275 / 33 / 189，不能因 digest 改变即在周末重计。 |
| 08-24、08-25 | 08-24 未取得当窗 CS 原快照；以前述时代排程和该日登记旁证及相邻公告交叉核；[08-25 抓取](https://web.archive.org/web/20240825063032id_/https://arxiv.org/list/cs/new)仍为 Friday 08-23 完整榜。不要把相邻抓取说成 08-24 直接原榜。 |
