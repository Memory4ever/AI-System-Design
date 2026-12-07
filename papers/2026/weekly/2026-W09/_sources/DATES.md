# W09 · 具名日期差额复算

检查 2026-11-22 16:36～16:48 +08:00。以本周 Daily 已记录的具体题名、潜力和实际失败方式及 Ai2/Sakana 周频具名命中定点；无每日源重抓、大列表题摘或全版本清扫。核对原记录的提交字段、[官方发号／公告规则](https://info.arxiv.org/help/availability.html)与 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。不把仓库题摘关键词当机制判断。确切 DOI 逐条读 `state=findable`，`publisher=arXiv`，`relationships.client.data.id=arxiv.content`，唯一 `Submitted` v1，无身份不一致；以精确原件核对该版题名及版本。下表原值为 UTC。路径 `scripts/arxiv_publication_date.py` 按同一天、ID 月份兼容和单独边界复算；独立较早正文、撤回及修订仍人工定点核，不以 DOI 代替。

相关 UTC 自然日最早界均是 `01:00:00Z`（冬季纽约前一普通公告日 20:00），不是该论文实际秒级发布时间。有效闭合只写同一个北京时间自然日。`created` 可独立早于登记，只作校验不作上界；本次快照中台账的压缩列表未保留 `client/state`，因此实际用各 DOI 单条原响应核这个元数据，不补造列表缺字段。

| 精确 DataCite 资源 | v1 Submitted (UTC) | 公告最早界 (UTC) | registered 上界 (UTC) | 判断 |
| --- | --- | --- | --- | --- |
| [2602.20197 CalibRL](https://api.datacite.org/dois/10.48550/arxiv.2602.20197) | 02-22 07:23:36Z | 02-24 01:00Z | 02-25 02:44:22.000Z | 跨北京时间自然日；不为确认一个候选取后一天 |
| [2602.20204 MLIR](https://api.datacite.org/dois/10.48550/arxiv.2602.20204) | 02-22 19:14:23Z | 02-24 01:00Z | 02-25 02:44:32.000Z | 同上；仍缺单日公开证据 |
| [2602.20569 AIForge-Doc](https://api.datacite.org/dois/10.48550/arxiv.2602.20569) | 02-24 05:37:35Z | 02-25 01:00Z | 02-25 02:53:20.000Z | 02-25 BJT |
| [2602.20610 SpecMind](https://api.datacite.org/dois/10.48550/arxiv.2602.20610) | 02-24 07:01:17Z | 02-25 01:00Z | 02-25 02:54:19.000Z | 02-25 BJT；不因后续提交通用版本号展开 v2/v3 |
| [2602.20826 GPU DAG](https://api.datacite.org/dois/10.48550/arxiv.2602.20826) | 02-24 12:01:57Z | 02-25 01:00Z | 02-25 02:59:28.000Z | 02-25 BJT |
| [2602.21552 GPOcc](https://api.datacite.org/dois/10.48550/arxiv.2602.21552) | 02-25 04:16:54Z | 02-26 01:00Z | 02-26 03:00:04.000Z | 02-26 BJT |
| [2602.21553 MIGRASCOPE](https://api.datacite.org/dois/10.48550/arxiv.2602.21553) | 02-25 04:19:06Z | 02-26 01:00Z | 02-26 03:00:05.000Z | 02-26 BJT |
| [2602.21765 RLHF KL](https://api.datacite.org/dois/10.48550/arxiv.2602.21765) | 02-25 10:36:17Z | 02-26 01:00Z | 02-26 03:05:38.000Z | 02-26 BJT |
| [2602.21858 ProactiveMobile](https://api.datacite.org/dois/10.48550/arxiv.2602.21858) | 02-25 12:32:37Z | 02-26 01:00Z | 02-26 03:07:55.000Z | 02-26 BJT，仅 v1；v2 实质变动未立 |
| [2602.21967 Dream-SLAM](https://api.datacite.org/dois/10.48550/arxiv.2602.21967) | 02-25 14:48:49Z | 02-26 01:00Z | 02-26 03:10:35.000Z | 02-26 BJT |
| [2602.22268 AutoQRA](https://api.datacite.org/dois/10.48550/arxiv.2602.22268) | 02-25 07:18:08Z | 02-26 01:00Z | 02-27 02:42:28.000Z | 跨北京时间日，冻结原日隔离；不恢复已撤的该事件专属书稿 |
| [2602.23057 Affine-Scaled Attention](https://api.datacite.org/dois/10.48550/arxiv.2602.23057) | 02-26 14:42:16Z | 02-27 01:00Z | 02-27 03:01:26.000Z | 02-27；同一版本已有 02-28 Daily 审阅、实际 Ch14，对照原行后去重 |
| [2602.23295 ManifoldGD](https://api.datacite.org/dois/10.48550/arxiv.2602.23295) | 02-26 18:07:10Z | 02-27 01:00Z | 02-27 03:07:23.000Z | 02-27 BJT |
| [2602.23335 Asta Interaction Dataset](https://api.datacite.org/dois/10.48550/arxiv.2602.23335) | 02-26 18:40:28Z | 02-27 01:00Z | 02-27 03:08:21.000Z | 02-27 BJT；从周频 Ai2 官网明确 02-27 发布命中定点核，论文与数据公告只计同一材料家族 |
| [2602.24286 CUDA Agent](https://api.datacite.org/dois/10.48550/arxiv.2602.24286) | 02-27 18:58:05Z | 03-02 01:00Z | 03-02 02:59:33.000Z | 两界都在 03-02 但与官方 ID 月份不兼容，不能用组合证实际 arXiv 公告日；不替代 Seed 02-27 目录所链接首版的日期。保留旧档日不授新认定。 |

其它具名区别：

- [Anthropic 防御声明](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)的 `datePublished` 与 `article:published_time` 均来自[已验日报原响应](../../../02/_sources/daily-20260224/V3_NATIVE_supp-20261008-distillation.txt) `2026-02-23T18:00:00Z` → BJT 02-24，虽网页显示 Feb 23。只查厂商防御段、归属和既有行，不从事件声明推归因或准确率。
- [Seed World Guidance](https://arxiv.org/abs/2602.22010v1) 的 arXiv v1 已在 02-27 日报核定 02-26，02-25 日报留下的目录回填身份问题不能用后者补；[FlowPortrait](https://arxiv.org/abs/2603.00159v1)现有日报明确关闭本项目贡献，不追同类目录日期。CUDA Agent 的 Seed 同版身份/公开日期问题保留，不重审冻结旧档。
- 02-27 已查明 PAHF 的官方 OAI `Feb19` 是本周前上界。V-SONAR 的 Meta 页标题日期与 arXiv 更晚注册不能刻画先前正文；MoFit 旧稿时间同样仍缺，两个既知 OpenReview 拒绝停点未触达。03-01 的 45 个正式记录多为下月 ID，月号不能单独给日期；既有提交时刻、实际公开列表缺段与首版身份请求按本日原记录，不扩大日期扫。
