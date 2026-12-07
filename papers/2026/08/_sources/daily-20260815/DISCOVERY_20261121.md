# 2026-08-15 Daily：补窗发现与原字段记录

执行：2026-11-21，Asia/Shanghai。目标为北京时间 2026-08-14；[原滚动窗冻结稿](baseline-before-supplement-20261121.md)及相邻日报的旧候选仅作保护与去重。此记录不是正文证据审阅或候选完成的替代。

## arXiv 七组官方主题查询

查询范围 `submittedDate:[202608121800 TO 202608131759]` 是按常规公告日程推导的正常提交段，不是公开当天的唯一证明；arXiv API 可返回较晚收录或更新的条目，不能仅凭 Atom 返回/排序定日期。下列各页均从 start=0 查到各自返回页末，`max_results=100`。合计原始返回 140 行，去版本后 127 个身份，均不当作新论文或候选数。

- architecture：35 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.CL+OR+cat%3Acs.LG+OR+cat%3Acs.AI%29+AND+%28ti%3A%22language+model%22+OR+ti%3A%22transformer%22+OR+ti%3A%22mixture-of-experts%22+OR+ti%3A%22long+context%22+OR+ti%3A%22tokenization%22+OR+ti%3A%22hybrid+attention%22+OR+ti%3A%22representation+learning%22+OR+ti%3A%22diffusion+language+model%22%29&start=0&max_results=100>
- training：34 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.LG+OR+cat%3Acs.DC+OR+cat%3Acs.CL+OR+cat%3Acs.AI%29+AND+%28ti%3A%22pretraining%22+OR+ti%3A%22post-training%22+OR+ti%3A%22reinforcement+learning%22+OR+ti%3A%22distillation%22+OR+ti%3A%22distributed+training%22+OR+ti%3A%22training+data%22+OR+ti%3A%22rollout%22+OR+ti%3A%22optimizer%22%29&start=0&max_results=100>
- runtime：3 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.DC+OR+cat%3Acs.AR+OR+cat%3Acs.OS+OR+cat%3Acs.PF+OR+cat%3Acs.PL+OR+cat%3Acs.LG+OR+cat%3Acs.CL%29+AND+%28ti%3A%22KV+cache%22+OR+ti%3A%22speculative+decoding%22+OR+ti%3A%22sparse+attention%22+OR+ti%3A%22prefill%22+OR+ti%3A%22GPU+kernel%22+OR+ti%3A%22expert+parallel%22+OR+ti%3A%22disaggregated+inference%22+OR+ti%3A%22inference+serving%22%29&start=0&max_results=100>
- systems：5 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.DC+OR+cat%3Acs.AR+OR+cat%3Acs.OS+OR+cat%3Acs.PF+OR+cat%3Acs.PL%29+AND+%28ti%3A%22language+model%22+OR+ti%3A%22LLM%22+OR+ti%3A%22foundation+model%22+OR+ti%3A%22mixture-of-experts%22+OR+ti%3A%22model+serving%22+OR+ti%3A%22quantization%22+OR+ti%3A%22accelerator%22+OR+ti%3A%22distributed+training%22%29&start=0&max_results=100>
- agent：45 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.AI+OR+cat%3Acs.CL+OR+cat%3Acs.MA+OR+cat%3Acs.IR%29+AND+%28ti%3A%22agentic%22+OR+ti%3A%22LLM+agent%22+OR+ti%3A%22multi-agent%22+OR+ti%3A%22agent+memory%22+OR+ti%3A%22tool+use%22+OR+ti%3A%22tool+calling%22+OR+ti%3A%22retrieval-augmented%22+OR+ti%3A%22model+context+protocol%22%29&start=0&max_results=100>
- evaluation：0 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.AI+OR+cat%3Acs.CL+OR+cat%3Acs.LG+OR+cat%3Acs.MA%29+AND+%28ti%3A%22LLM+evaluation%22+OR+ti%3A%22agent+evaluation%22+OR+ti%3A%22reasoning+benchmark%22+OR+ti%3A%22language+model+benchmark%22+OR+ti%3A%22agent+benchmark%22+OR+ti%3A%22LLM+judge%22+OR+ti%3A%22evaluation+protocol%22%29&start=0&max_results=100>
- multimodal：18 条。<https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202608121800+TO+202608131759%5D+AND+%28cat%3Acs.CV+OR+cat%3Acs.RO+OR+cat%3Acs.LG+OR+cat%3Acs.AI%29+AND+%28ti%3A%22world+model%22+OR+ti%3A%22vision-language-action%22+OR+ti%3A%22VLA%22+OR+ti%3A%22multimodal+foundation%22+OR+ti%3A%22multimodal+language+model%22+OR+ti%3A%22video+generation%22+OR+ti%3A%22action-conditioned%22%29&start=0&max_results=100>

## 官方月列表有界标题补检

DataCite [arXiv DOI 注册窗口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-13T20%3A00%3A00Z%20TO%202026-08-14T15%3A59%3A59Z%5D&page%5Bsize%5D=250&page%5Bnumber%5D=1)，页 1–5 返回 250/250/250/250/242，去重 1242 个跨学科 DOI，连续 ID 带 `2608.12320–2608.13561`，注册字段 `2026-08-14T01:48:19Z–02:19:45Z`。该 ID 带只缩小月榜浏览，不把跨学科注册数列作筛选、全库召回或候选数。月榜路径 `https://arxiv.org/list/<分类>/2026-08?skip=0&show=2000`；逻辑段为原页中实际浏览的 0 基 50 条区段，不表示分别请求了每页。标题启动词只作查漏（模型、Agent、LLM、Transformer、推理/部署、通信/Kernel、量化、训练、world model、视频/VLA、记忆/RAG 等），然后按题摘要语义判断。两路并集 257 个标题线索；不同范围和检索结果不能相加计数。

| 分类 | 页面返回 | ID 带内原行 | 浏览逻辑段 | 相关标题线索（未跨类去重） |
| --- | ---: | ---: | --- | ---: |
| cs.CL | 2000 | 72 | 600, 650 | 51 |
| cs.LG | 2000 | 92 | 850, 900, 950 | 36 |
| cs.DC | 381 | 14 | 50, 100, 250, 300 | 8 |
| cs.AI | 2000 | 85 | 900, 950, 1000 | 58 |
| cs.CV | 2000 | 91 | 1150, 1200, 1250 | 42 |
| cs.RO | 1150 | 36 | 350, 400, 1000 | 16 |
| cs.AR | 206 | 11 | 50, 150 | 7 |
| cs.PL | 133 | 5 | 0, 50 | 1 |
| cs.OS | 33 | 2 | 0 | 1 |
| cs.PF | 94 | 4 | 0, 50 | 0 |
| cs.IR | 493 | 19 | 100, 350 | 14 |
| cs.MA | 333 | 13 | 50, 200 | 10 |

## 精确日期与跨窗复用

[arXiv 公告与发号规则](https://info.arxiv.org/help/availability.html)在目标日期周四 20:00 EDT 的最早公告下界为 8 月 14 日 00:00Z（08:00 BJT）。对确在周三截止后到周四截止前提交的精确 v1，注册方 `arxiv.content`、状态 `findable` 的同一 DOI 的 `registered` 在当天 02:19:45Z 及以前，可约束其最晚界到 08-14 日上午；以实际精度核对整个区间。见 [DataCite 字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。更早 v1 的最早公告不一定在 08-14：不得仅按同批注册字段或 ID 段宣布落窗；对已审同一精确事件只去重。该组合只证明条件性的 arXiv 公告日，不证明全球首次公开、不把字段改名为实际公告时刻。

- [相邻原稿 §3](../daily-20260814/baseline-before-supplement-20261121.md#3-候选与判断)：38 个 arXiv 同窗已审 v1 不再入选/计数：`2608.12331v1`、`2608.12476v1`、`2608.12645v1`、`2608.12654v1`、`2608.12629v1`、`2608.12700v1`、`2608.12761v1`、`2608.12880v1`、`2608.12895v1`、`2608.12915v1`、`2608.12939v1`、`2608.12959v1`、`2608.12932v1`、`2608.12996v1`、`2608.13010v1`、`2608.13040v1`、`2608.13043v1`、`2608.13057v1`、`2608.13156v1`、`2608.13179v1`、`2608.13263v1`、`2608.13326v1`、`2608.13416v1`、`2608.13417v1`、`2608.13438v1`、`2608.13492v1`、`2608.13515v1`、`2608.13522v1`、`2608.13524v1`、`2608.13547v1`、`2608.12321v1`、`2608.12365v1`、`2608.12385v1`、`2608.12426v1`、`2608.12574v1`、`2608.12851v1`、`2608.13030v1`、`2608.13404v1`。该稿的 MiniMax Music 3.0 是另一个材料，有独立厂商日期，不以该 arXiv ID 逻辑归属。
- 下表为进入必要日期核验的 104 个身份临界字段（含旧项交叉命中，不是候选表）。精确官方接口模板 `https://api.datacite.org/dois/10.48550/arxiv.2608.<编号>`；列 `DateInformation=v1` 及日期裁决与逐项证据另见正文或续记。

```tsv
id	client	state	unique_submitted_v1	registered
2608.12321	arxiv.content	findable	2026-05-29T01:42:07Z	2026-08-14T01:48:21.000Z
2608.12323	arxiv.content	findable	2026-05-29T15:03:34Z	2026-08-14T01:48:23.000Z
2608.12331	arxiv.content	findable	2026-06-01T23:47:00Z	2026-08-14T01:48:35.000Z
2608.12333	arxiv.content	findable	2026-06-02T19:59:11Z	2026-08-14T01:48:38.000Z
2608.12338	arxiv.content	findable	2026-06-03T04:23:44Z	2026-08-14T01:48:45.000Z
2608.12385	arxiv.content	findable	2026-07-31T17:18:36Z	2026-08-14T01:49:54.000Z
2608.12387	arxiv.content	findable	2026-08-01T03:23:52Z	2026-08-14T01:49:57.000Z
2608.12419	arxiv.content	findable	2026-08-12T07:45:11Z	2026-08-14T01:50:41.000Z
2608.12426	arxiv.content	findable	2026-08-12T10:57:06Z	2026-08-14T01:50:51.000Z
2608.12428	arxiv.content	findable	2026-08-12T11:29:49Z	2026-08-14T01:50:54.000Z
2608.12435	arxiv.content	findable	2026-08-12T13:45:01Z	2026-08-14T01:51:04.000Z
2608.12447	arxiv.content	findable	2026-08-12T17:42:20Z	2026-08-14T01:51:22.000Z
2608.12476	arxiv.content	findable	2026-08-12T18:00:42Z	2026-08-14T01:52:03.000Z
2608.12486	arxiv.content	findable	2026-08-12T18:06:41Z	2026-08-14T01:52:16.000Z
2608.12522	arxiv.content	findable	2026-08-12T18:56:31Z	2026-08-14T01:53:07.000Z
2608.12564	arxiv.content	findable	2026-08-12T20:11:25Z	2026-08-14T01:54:06.000Z
2608.12574	arxiv.content	findable	2026-08-12T20:38:51Z	2026-08-14T01:54:20.000Z
2608.12599	arxiv.content	findable	2026-08-12T21:12:32Z	2026-08-14T01:54:55.000Z
2608.12610	arxiv.content	findable	2026-08-12T21:49:00Z	2026-08-14T01:55:10.000Z
2608.12623	arxiv.content	findable	2026-08-12T22:11:47Z	2026-08-14T01:55:38.000Z
2608.12629	arxiv.content	findable	2026-08-12T22:31:32Z	2026-08-14T01:55:46.000Z
2608.12652	arxiv.content	findable	2026-08-12T23:27:20Z	2026-08-14T01:56:18.000Z
2608.12654	arxiv.content	findable	2026-08-12T23:34:17Z	2026-08-14T01:56:21.000Z
2608.12671	arxiv.content	findable	2026-08-13T00:12:15Z	2026-08-14T01:56:46.000Z
2608.12675	arxiv.content	findable	2026-08-13T00:23:56Z	2026-08-14T01:56:52.000Z
2608.12700	arxiv.content	findable	2026-08-13T01:25:56Z	2026-08-14T01:57:27.000Z
2608.12720	arxiv.content	findable	2026-08-13T02:06:01Z	2026-08-14T01:57:55.000Z
2608.12743	arxiv.content	findable	2026-08-13T02:42:35Z	2026-08-14T01:58:28.000Z
2608.12756	arxiv.content	findable	2026-08-13T03:08:40Z	2026-08-14T01:58:46.000Z
2608.12761	arxiv.content	findable	2026-08-13T03:12:13Z	2026-08-14T01:58:53.000Z
2608.12764	arxiv.content	findable	2026-08-13T03:13:18Z	2026-08-14T01:58:57.000Z
2608.12780	arxiv.content	findable	2026-08-13T03:43:31Z	2026-08-14T01:59:20.000Z
2608.12781	arxiv.content	findable	2026-08-13T03:44:45Z	2026-08-14T01:59:21.000Z
2608.12789	arxiv.content	findable	2026-08-13T03:49:00Z	2026-08-14T01:59:32.000Z
2608.12821	arxiv.content	findable	2026-08-13T04:49:51Z	2026-08-14T02:00:18.000Z
2608.12829	arxiv.content	findable	2026-08-13T05:05:45Z	2026-08-14T02:00:31.000Z
2608.12847	arxiv.content	findable	2026-08-13T05:39:49Z	2026-08-14T02:00:59.000Z
2608.12851	arxiv.content	findable	2026-08-13T05:47:43Z	2026-08-14T02:01:05.000Z
2608.12875	arxiv.content	findable	2026-08-13T06:39:45Z	2026-08-14T02:01:46.000Z
2608.12880	arxiv.content	findable	2026-08-13T06:44:40Z	2026-08-14T02:01:54.000Z
2608.12888	arxiv.content	findable	2026-08-13T07:10:22Z	2026-08-14T02:02:08.000Z
2608.12895	arxiv.content	findable	2026-08-13T07:25:05Z	2026-08-14T02:02:20.000Z
2608.12913	arxiv.content	findable	2026-08-13T07:56:16Z	2026-08-14T02:02:50.000Z
2608.12915	arxiv.content	findable	2026-08-13T07:57:22Z	2026-08-14T02:02:53.000Z
2608.12921	arxiv.content	findable	2026-08-13T08:03:02Z	2026-08-14T02:03:04.000Z
2608.12932	arxiv.content	findable	2026-08-13T08:10:54Z	2026-08-14T02:03:22.000Z
2608.12939	arxiv.content	findable	2026-08-13T08:18:41Z	2026-08-14T02:03:34.000Z
2608.12953	arxiv.content	findable	2026-08-13T08:32:18Z	2026-08-14T02:03:58.000Z
2608.12957	arxiv.content	findable	2026-08-13T08:37:24Z	2026-08-14T02:04:05.000Z
2608.12959	arxiv.content	findable	2026-08-13T08:43:54Z	2026-08-14T02:04:09.000Z
2608.12987	arxiv.content	findable	2026-08-13T09:10:09Z	2026-08-14T02:04:57.000Z
2608.12990	arxiv.content	findable	2026-08-13T09:13:15Z	2026-08-14T02:05:03.000Z
2608.13006	arxiv.content	findable	2026-08-13T09:25:39Z	2026-08-14T02:05:32.000Z
2608.13010	arxiv.content	findable	2026-08-13T09:29:48Z	2026-08-14T02:05:39.000Z
2608.13026	arxiv.content	findable	2026-08-13T09:54:14Z	2026-08-14T02:06:10.000Z
2608.13030	arxiv.content	findable	2026-08-13T10:00:13Z	2026-08-14T02:06:17.000Z
2608.13037	arxiv.content	findable	2026-08-13T10:05:16Z	2026-08-14T02:06:29.000Z
2608.13040	arxiv.content	findable	2026-08-13T10:05:51Z	2026-08-14T02:06:35.000Z
2608.13046	arxiv.content	findable	2026-08-13T10:11:13Z	2026-08-14T02:06:45.000Z
2608.13049	arxiv.content	findable	2026-08-13T10:14:33Z	2026-08-14T02:06:51.000Z
2608.13057	arxiv.content	findable	2026-08-13T10:21:11Z	2026-08-14T02:07:05.000Z
2608.13069	arxiv.content	findable	2026-08-13T10:33:00Z	2026-08-14T02:07:25.000Z
2608.13076	arxiv.content	findable	2026-08-13T10:43:57Z	2026-08-14T02:07:36.000Z
2608.13113	arxiv.content	findable	2026-08-13T11:40:56Z	2026-08-14T02:08:40.000Z
2608.13127	arxiv.content	findable	2026-08-13T11:57:41Z	2026-08-14T02:09:05.000Z
2608.13141	arxiv.content	findable	2026-08-13T12:15:10Z	2026-08-14T02:09:29.000Z
2608.13156	arxiv.content	findable	2026-08-13T12:24:30Z	2026-08-14T02:09:55.000Z
2608.13167	arxiv.content	findable	2026-08-13T12:32:13Z	2026-08-14T02:10:14.000Z
2608.13173	arxiv.content	findable	2026-08-13T12:41:03Z	2026-08-14T02:10:24.000Z
2608.13179	arxiv.content	findable	2026-08-13T12:44:37Z	2026-08-14T02:10:35.000Z
2608.13200	arxiv.content	findable	2026-08-13T13:03:49Z	2026-08-14T02:11:09.000Z
2608.13205	arxiv.content	findable	2026-08-13T13:08:27Z	2026-08-14T02:11:16.000Z
2608.13226	arxiv.content	findable	2026-08-13T13:29:15Z	2026-08-14T02:11:46.000Z
2608.13228	arxiv.content	findable	2026-08-13T13:31:09Z	2026-08-14T02:11:49.000Z
2608.13237	arxiv.content	findable	2026-08-13T13:42:48Z	2026-08-14T02:12:01.000Z
2608.13258	arxiv.content	findable	2026-08-13T13:58:26Z	2026-08-14T02:12:31.000Z
2608.13263	arxiv.content	findable	2026-08-13T14:01:21Z	2026-08-14T02:12:38.000Z
2608.13277	arxiv.content	findable	2026-08-13T14:13:46Z	2026-08-14T02:12:57.000Z
2608.13315	arxiv.content	findable	2026-08-13T14:39:48Z	2026-08-14T02:13:52.000Z
2608.13317	arxiv.content	findable	2026-08-13T14:40:59Z	2026-08-14T02:13:55.000Z
2608.13326	arxiv.content	findable	2026-08-13T14:49:47Z	2026-08-14T02:14:08.000Z
2608.13334	arxiv.content	findable	2026-08-13T15:05:01Z	2026-08-14T02:14:20.000Z
2608.13365	arxiv.content	findable	2026-08-13T15:31:01Z	2026-08-14T02:15:03.000Z
2608.13385	arxiv.content	findable	2026-08-13T15:46:50Z	2026-08-14T02:15:34.000Z
2608.13387	arxiv.content	findable	2026-08-13T15:48:16Z	2026-08-14T02:15:37.000Z
2608.13391	arxiv.content	findable	2026-08-13T15:51:31Z	2026-08-14T02:15:42.000Z
2608.13416	arxiv.content	findable	2026-08-13T16:10:33Z	2026-08-14T02:16:19.000Z
2608.13417	arxiv.content	findable	2026-08-13T16:11:22Z	2026-08-14T02:16:21.000Z
2608.13422	arxiv.content	findable	2026-08-13T16:14:07Z	2026-08-14T02:16:28.000Z
2608.13426	arxiv.content	findable	2026-08-13T16:16:04Z	2026-08-14T02:16:33.000Z
2608.13433	arxiv.content	findable	2026-08-13T16:20:56Z	2026-08-14T02:16:43.000Z
2608.13438	arxiv.content	findable	2026-08-13T16:25:54Z	2026-08-14T02:16:50.000Z
2608.13456	arxiv.content	findable	2026-08-13T16:40:35Z	2026-08-14T02:17:15.000Z
2608.13474	arxiv.content	findable	2026-08-13T16:58:29Z	2026-08-14T02:17:41.000Z
2608.13482	arxiv.content	findable	2026-08-13T17:12:04Z	2026-08-14T02:17:53.000Z
2608.13489	arxiv.content	findable	2026-08-13T17:18:09Z	2026-08-14T02:18:03.000Z
2608.13492	arxiv.content	findable	2026-08-13T17:21:03Z	2026-08-14T02:18:07.000Z
2608.13499	arxiv.content	findable	2026-08-13T17:28:54Z	2026-08-14T02:18:17.000Z
2608.13515	arxiv.content	findable	2026-08-13T17:36:49Z	2026-08-14T02:18:40.000Z
2608.13522	arxiv.content	findable	2026-08-13T17:41:27Z	2026-08-14T02:18:50.000Z
2608.13524	arxiv.content	findable	2026-08-13T17:43:44Z	2026-08-14T02:18:53.000Z
2608.13545	arxiv.content	findable	2026-08-13T17:56:12Z	2026-08-14T02:19:23.000Z
2608.13552	arxiv.content	findable	2026-08-13T17:59:30Z	2026-08-14T02:19:33.000Z
2608.13560	arxiv.content	findable	2026-08-13T17:59:57Z	2026-08-14T02:19:44.000Z
```

## 首轮后的定点漏检与跨日日期

同一七组主题页中补核了以下 exact DOI，未扩大主题/分类。字段按[同一公式](#精确日期与跨窗复用)复算；对带外号码不把晚登记倒推成 08-14，也不把较晚登记本身当实际公告时刻。

```tsv
id	client	state	unique_submitted_v1	registered
2608.12719	arxiv.content	findable	2026-08-13T02:04:26Z	2026-08-14T01:57:54.000Z
2608.13129	arxiv.content	findable	2026-08-13T12:01:58Z	2026-08-14T02:09:08.000Z
2608.13048	arxiv.content	findable	2026-08-13T10:13:50Z	2026-08-14T02:06:49.000Z
2608.12710	arxiv.content	findable	2026-08-13T01:46:26Z	2026-08-14T01:57:41.000Z
2608.12974	arxiv.content	findable	2026-08-13T08:54:06Z	2026-08-14T02:04:34.000Z
2608.13520	arxiv.content	findable	2026-08-13T17:40:17Z	2026-08-14T02:18:47.000Z
2608.13087	arxiv.content	findable	2026-08-13T10:53:48Z	2026-08-14T02:07:54.000Z
2608.12925	arxiv.content	findable	2026-08-13T08:04:38Z	2026-08-14T02:03:10.000Z
2608.12655	arxiv.content	findable	2026-08-12T23:37:57Z	2026-08-14T01:56:23.000Z
2608.12828	arxiv.content	findable	2026-08-13T05:00:59Z	2026-08-14T02:00:29.000Z
2608.12977	arxiv.content	findable	2026-08-13T08:57:04Z	2026-08-14T02:04:40.000Z
2608.12547	arxiv.content	findable	2026-08-12T19:36:53Z	2026-08-14T01:53:43.000Z
2608.12984	arxiv.content	findable	2026-08-13T09:09:28Z	2026-08-14T02:04:52.000Z
2608.13060	arxiv.content	findable	2026-08-13T10:23:11Z	2026-08-14T02:07:10.000Z
2608.12877	arxiv.content	findable	2026-08-13T06:41:56Z	2026-08-14T02:01:49.000Z
2608.13395	arxiv.content	findable	2026-08-13T15:53:24Z	2026-08-14T02:15:48.000Z
2608.13028	arxiv.content	findable	2026-08-13T09:55:59Z	2026-08-14T02:06:13.000Z
2608.13420	arxiv.content	findable	2026-08-13T16:12:52Z	2026-08-14T02:16:25.000Z
2608.14728	arxiv.content	findable	2026-08-12T20:31:49Z	2026-08-18T02:58:57.000Z
2608.21417	arxiv.content	findable	2026-08-13T15:57:06Z	2026-08-25T02:56:17.000Z
2608.28644	arxiv.content	findable	2026-08-13T16:19:01Z	2026-09-01T03:38:17.000Z
2608.13624	arxiv.content	findable	2026-08-13T03:24:49Z	2026-08-17T01:40:49.000Z
2608.13616	arxiv.content	findable	2026-08-12T20:35:02Z	2026-08-17T01:40:38.000Z
```

- `2608.13520v1` 归属确认：作者正文 PDF/HTML 题签有 08-24，但 exact [TeX source](https://arxiv.org/src/2608.13520v1) 中 `Final_Mask_Diffusion.tex:661` 明确是 `\today`，系排版日期。不是一处人工明示的更晚发布凭据。精确 [v1 提交](https://arxiv.org/abs/2608.13520v1) 与 [registered 原件](https://api.datacite.org/dois/10.48550/arxiv.2608.13520) 组合的完整窗口为 08-14 08:00～10:18:47 BJT；不宣称精确公共发布时刻。
- `2608.13624v1` 和 `2608.14728v1` 内容可能属于本项目，但最早公告与登记上界跨多个 BJT 日期。搜索收录时间、摘要页 submitted 或同月 ID 相邻不定归属；只在可恢复真实官方公告/作者首次公开正文时重开。 `2608.21417v1` 为特定机器人场景的工具集成线索；`2608.28644v1` 为同类模型群体语言行为线索，后出批次仅保日期/范围发现，无当窗使用。 `2608.13616v1` 明确为移动通信代理控制，不为词面命中追日期。13505 Intern-S2-Preview、13518 临床应用匹配日期范围亦不建立主线贡献，前者的主要科学用途按项目暂缓。
- `2608.12652` 的当前作者日期历史仅记录修订提交；对 v2 的唯一必要纠错核到 §8.4/Table 8，不重新计算家族或论文收录时间。v1 未撤回；8/14 初次公告日期以首发 v1 证据独立保留。
