# 补窗候选的 arXiv 日期包络

**独立复核发现日期冲突：以下 45 个版本均未通过补窗日期门。** 用本次实际取得的 DataCite 原件逐条运行 `scripts/arxiv_publication_date.py`，45 条均为 `unresolved / id_month_conflict`。下表仅保留提交及登记观察。编号月份按 [arXiv 官方规则](https://info.arxiv.org/help/availability.html#a-note-about-arxiv-id-assignments) 对应首次公告月份；这些编号开头 `2607`，但候选包络两端在 ET、UTC、北京时间均是 8 月。不能把 8 月 3 日 DOI 注册、第三方同日快照或题摘提交元数据转成当日首公开分母；也不据此猜测确切 7 月公开日。待取得官方日公告、原始通知或可验作者首公开证据再逐项处理。本页不列 20 个原候选或 18 个邻日已处理事件，也不把宽目录的 1,059 个 DOI 当作候选。

[`arxiv.content`](https://api.datacite.org/clients/arxiv.content) `findable` 条目，查询、分页和原时间口径见 [补查记录](SUPPLEMENT_20261121.md)。逐项核对 arXiv 精确 v1 题摘 `published` 是 v1 提交标记，与 DOI `dates[Submitted,v1]` 一致。下表 DOI 登记实际值来自公开 API；所有 v1 提交落在 Thu Jul30 14:00 ～ Fri Jul31 14:00 EDT。若只代入常规日程与登记，计算出 Sun Aug02 20:00 EDT（Aug03 00:00Z）到当日 `registered` 的试算包络；这正是与编号月冲突而不可用的包络，不是已成立的首次公告范围。

| arXiv 精确版 | v1 Submitted (UTC) | DataCite `registered` (UTC) |
| --- | --- | --- |
| [2607.28751v1](https://arxiv.org/abs/2607.28751v1) | 2026-07-30T18:18:03Z | [2026-08-03T01:43:20Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28751) |
| [2607.28829v1](https://arxiv.org/abs/2607.28829v1) | 2026-07-30T20:41:53Z | [2026-08-03T01:45:19Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28829) |
| [2607.28887v1](https://arxiv.org/abs/2607.28887v1) | 2026-07-30T23:07:51Z | [2026-08-03T01:46:38Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28887) |
| [2607.28896v1](https://arxiv.org/abs/2607.28896v1) | 2026-07-30T23:28:11Z | [2026-08-03T01:46:50Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28896) |
| [2607.28906v1](https://arxiv.org/abs/2607.28906v1) | 2026-07-31T00:05:36Z | [2026-08-03T01:47:03Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28906) |
| [2607.28908v1](https://arxiv.org/abs/2607.28908v1) | 2026-07-31T00:15:32Z | [2026-08-03T01:47:06Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28908) |
| [2607.28947v1](https://arxiv.org/abs/2607.28947v1) | 2026-07-31T02:05:45Z | [2026-08-03T01:47:59Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28947) |
| [2607.28966v1](https://arxiv.org/abs/2607.28966v1) | 2026-07-31T02:36:55Z | [2026-08-03T01:48:24Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28966) |
| [2607.28979v1](https://arxiv.org/abs/2607.28979v1) | 2026-07-31T03:07:31Z | [2026-08-03T01:48:42Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28979) |
| [2607.28982v1](https://arxiv.org/abs/2607.28982v1) | 2026-07-31T03:20:14Z | [2026-08-03T01:48:46Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28982) |
| [2607.28991v1](https://arxiv.org/abs/2607.28991v1) | 2026-07-31T03:38:12Z | [2026-08-03T01:48:58Z](https://api.datacite.org/dois/10.48550/arxiv.2607.28991) |
| [2607.29025v1](https://arxiv.org/abs/2607.29025v1) | 2026-07-31T04:54:20Z | [2026-08-03T01:49:44Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29025) |
| [2607.29031v1](https://arxiv.org/abs/2607.29031v1) | 2026-07-31T05:10:23Z | [2026-08-03T01:49:52Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29031) |
| [2607.29032v1](https://arxiv.org/abs/2607.29032v1) | 2026-07-31T05:11:04Z | [2026-08-03T01:49:54Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29032) |
| [2607.29052v1](https://arxiv.org/abs/2607.29052v1) | 2026-07-31T06:10:24Z | [2026-08-03T01:50:21Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29052) |
| [2607.29071v1](https://arxiv.org/abs/2607.29071v1) | 2026-07-31T06:45:56Z | [2026-08-03T01:50:47Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29071) |
| [2607.29078v1](https://arxiv.org/abs/2607.29078v1) | 2026-07-31T06:57:17Z | [2026-08-03T01:50:57Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29078) |
| [2607.29087v1](https://arxiv.org/abs/2607.29087v1) | 2026-07-31T07:13:59Z | [2026-08-03T01:51:11Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29087) |
| [2607.29122v1](https://arxiv.org/abs/2607.29122v1) | 2026-07-31T07:52:08Z | [2026-08-03T01:51:59Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29122) |
| [2607.29125v1](https://arxiv.org/abs/2607.29125v1) | 2026-07-31T07:56:25Z | [2026-08-03T01:52:04Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29125) |
| [2607.29190v1](https://arxiv.org/abs/2607.29190v1) | 2026-07-31T09:11:56Z | [2026-08-03T01:53:32Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29190) |
| [2607.29209v1](https://arxiv.org/abs/2607.29209v1) | 2026-07-31T09:28:16Z | [2026-08-03T01:53:58Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29209) |
| [2607.29211v1](https://arxiv.org/abs/2607.29211v1) | 2026-07-31T09:30:33Z | [2026-08-03T01:54:00Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29211) |
| [2607.29218v1](https://arxiv.org/abs/2607.29218v1) | 2026-07-31T09:43:54Z | [2026-08-03T01:54:10Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29218) |
| [2607.29252v1](https://arxiv.org/abs/2607.29252v1) | 2026-07-31T10:21:56Z | [2026-08-03T01:54:55Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29252) |
| [2607.29254v1](https://arxiv.org/abs/2607.29254v1) | 2026-07-31T10:25:04Z | [2026-08-03T01:54:58Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29254) |
| [2607.29274v1](https://arxiv.org/abs/2607.29274v1) | 2026-07-31T10:44:10Z | [2026-08-03T01:55:26Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29274) |
| [2607.29320v1](https://arxiv.org/abs/2607.29320v1) | 2026-07-31T11:51:04Z | [2026-08-03T01:56:28Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29320) |
| [2607.29377v1](https://arxiv.org/abs/2607.29377v1) | 2026-07-31T13:01:06Z | [2026-08-03T01:57:48Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29377) |
| [2607.29397v1](https://arxiv.org/abs/2607.29397v1) | 2026-07-31T13:15:11Z | [2026-08-03T01:58:15Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29397) |
| [2607.29402v1](https://arxiv.org/abs/2607.29402v1) | 2026-07-31T13:22:11Z | [2026-08-03T01:58:21Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29402) |
| [2607.29412v1](https://arxiv.org/abs/2607.29412v1) | 2026-07-31T13:33:51Z | [2026-08-03T01:58:35Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29412) |
| [2607.29431v1](https://arxiv.org/abs/2607.29431v1) | 2026-07-31T13:55:09Z | [2026-08-03T01:59:01Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29431) |
| [2607.29433v1](https://arxiv.org/abs/2607.29433v1) | 2026-07-31T13:57:21Z | [2026-08-03T01:59:04Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29433) |
| [2607.29440v1](https://arxiv.org/abs/2607.29440v1) | 2026-07-31T14:07:12Z | [2026-08-03T01:59:14Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29440) |
| [2607.29468v1](https://arxiv.org/abs/2607.29468v1) | 2026-07-31T14:32:52Z | [2026-08-03T01:59:54Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29468) |
| [2607.29484v1](https://arxiv.org/abs/2607.29484v1) | 2026-07-31T14:49:18Z | [2026-08-03T02:00:15Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29484) |
| [2607.29494v1](https://arxiv.org/abs/2607.29494v1) | 2026-07-31T15:02:53Z | [2026-08-03T02:00:29Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29494) |
| [2607.29545v1](https://arxiv.org/abs/2607.29545v1) | 2026-07-31T15:38:56Z | [2026-08-03T02:01:42Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29545) |
| [2607.29569v1](https://arxiv.org/abs/2607.29569v1) | 2026-07-31T15:56:19Z | [2026-08-03T02:02:15Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29569) |
| [2607.29596v1](https://arxiv.org/abs/2607.29596v1) | 2026-07-31T16:23:07Z | [2026-08-03T02:02:52Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29596) |
| [2607.29601v1](https://arxiv.org/abs/2607.29601v1) | 2026-07-31T16:33:18Z | [2026-08-03T02:02:59Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29601) |
| [2607.29613v1](https://arxiv.org/abs/2607.29613v1) | 2026-07-31T16:48:45Z | [2026-08-03T02:03:15Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29613) |
| [2607.29637v1](https://arxiv.org/abs/2607.29637v1) | 2026-07-31T17:15:51Z | [2026-08-03T02:03:47Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29637) |
| [2607.29677v1](https://arxiv.org/abs/2607.29677v1) | 2026-07-31T17:55:58Z | [2026-08-03T02:04:41Z](https://api.datacite.org/dois/10.48550/arxiv.2607.29677) |
