# 2026-08-14 Daily：补窗原字段切片

执行：2026-11-21 19:12–19:34 +08:00。下面是日期与发现入口的最小可复查切片，不是官方全文镜像，也不是最终候选表。

## arXiv 精确主题查询

所有查询从 start=0 至各返回页末。七组汇总 `147 / 127 / 127` 分别为原始返回行／跨组精确版本／去版本后身份；不算窗内候选、也不代表新论文。关键词只用于发现。实际查询入口如下：

- arxiv-query-agent.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.MA+OR+cat:cs.IR)))+AND+(ti:%22agentic%22+OR+(ti:%22LLM+agent%22+OR+(ti:%22multi-agent%22+OR+(ti:%22agent+memory%22+OR+(ti:%22tool+use%22+OR+(ti:%22tool+calling%22+OR+(ti:%22retrieval-augmented%22+OR+ti:%22model+context+protocol%22))))))))&start=0&max_results=100&id_list=>
- arxiv-query-architecture.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.LG+OR+(cat:cs.CL+OR+cat:cs.AI))+AND+(ti:%22language+model%22+OR+(ti:%22transformer%22+OR+(ti:%22mixture-of-experts%22+OR+(ti:%22long+context%22+OR+(ti:%22tokenization%22+OR+(ti:%22representation+learning%22+OR+(ti:%22hybrid+attention%22+OR+ti:%22diffusion+language+model%22))))))))&start=0&max_results=100&id_list=>
- arxiv-query-evaluation.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.LG+OR+cat:cs.MA)))+AND+(ti:%22LLM+evaluation%22+OR+(ti:%22agent+evaluation%22+OR+(ti:%22language+model+benchmark%22+OR+(ti:%22reasoning+benchmark%22+OR+(ti:%22agent+benchmark%22+OR+(ti:%22LLM+judge%22+OR+ti:%22evaluation+protocol%22)))))))&start=0&max_results=100&id_list=>
- arxiv-query-multimodal.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.CV+OR+(cat:cs.RO+OR+(cat:cs.LG+OR+cat:cs.AI)))+AND+(ti:%22world+model%22+OR+(ti:%22vision-language-action%22+OR+(ti:%22VLA%22+OR+(ti:%22multimodal+foundation%22+OR+(ti:%22multimodal+language+model%22+OR+(ti:%22video+generation%22+OR+ti:%22action-conditioned%22)))))))&start=0&max_results=100&id_list=>
- arxiv-query-runtime.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.OS+OR+(cat:cs.PF+OR+(cat:cs.PL+OR+(cat:cs.LG+OR+cat:cs.CL))))))+AND+(ti:%22KV+cache%22+OR+(ti:%22inference+serving%22+OR+(ti:%22speculative+decoding%22+OR+(ti:%22prefill%22+OR+(ti:%22GPU+kernel%22+OR+(ti:%22sparse+attention%22+OR+(ti:%22expert+parallel%22+OR+ti:%22disaggregated+inference%22))))))))&start=0&max_results=100&id_list=>
- arxiv-query-systems.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.OS+OR+(cat:cs.PF+OR+cat:cs.PL))))+AND+(ti:%22language+model%22+OR+(ti:%22LLM%22+OR+(ti:%22foundation+model%22+OR+(ti:%22mixture-of-experts%22+OR+(ti:%22accelerator%22+OR+(ti:%22model+serving%22+OR+(ti:%22distributed+training%22+OR+ti:%22quantization%22))))))))&start=0&max_results=100&id_list=>
- arxiv-query-training.xml: <https://export.arxiv.org/api/query?search_query=submittedDate:%22202608111800+TO+202608121759%22+AND+((cat:cs.LG+OR+(cat:cs.CL+OR+(cat:cs.DC+OR+cat:cs.AI)))+AND+(ti:%22pretraining%22+OR+(ti:%22post-training%22+OR+(ti:%22reinforcement+learning%22+OR+(ti:%22distillation%22+OR+(ti:%22distributed+training%22+OR+(ti:%22training+data%22+OR+(ti:%22rollout%22+OR+(ti:%22optimizer%22+OR+ti:%22RLoRA%22)))))))))&start=0&max_results=100&id_list=>

## arXiv 官方月列表标题补检

来源 `https://arxiv.org/list/<分类>/2026-08?skip=0&show=2000`。用 arXiv ID `2608.11200–2608.12300` 在返回的月列表中选择导航索引，仅对取出的相关标题作语义判断；未完整筛查其他区段。后部 cross-list ID 可不单调。0 基索引，最后一列为所覆盖的 50 条逻辑区段，不表示 de novo 请求了这些分页。

```tsv
raw_page	returned_rows	first_id_position	last_id_position	relevant_index_buckets
nav-cs.AI.html	2000	849	923	800,850,900
nav-cs.AR.html	206	59	176	50,150
nav-cs.CL.html	2000	561	617	550,600
nav-cs.CV.html	2000	1073	1171	1050,1100,1150
nav-cs.DC.html	381	93	298	50,250
nav-cs.IR.html	493	106	365	100,350
nav-cs.LG.html	2000	774	866	750,800,850
nav-cs.MA.html	333	47	205	0,150,200
nav-cs.OS.html	33	4	23	0
nav-cs.PF.html	94	10	55	0,50
nav-cs.PL.html	133	23	23	0
nav-cs.RO.html	1150	368	1013	350,1000
```

## 精确 DOI 登记字段抄录

DataCite 原始接口为 `https://api.datacite.org/dois/<doi>`，字段为 `data.id`、`relationships.client.data.id`、`attributes.state`、`attributes.publisher`、`dates` 中唯一 `Submitted/v1`、`registered`。日期组合按 [arXiv 公告发号规则](https://info.arxiv.org/help/availability.html)和 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)复算，非任一字段等同官方实际公开时刻。

```tsv
doi	client	state	publisher	submitted_v1_utc	registered_utc
10.48550/arxiv.2608.11246	arxiv.content	findable	arXiv	2026-08-03T09:19:38Z	2026-08-13T01:41:36.000Z
10.48550/arxiv.2608.11247	arxiv.content	findable	arXiv	2026-08-03T11:12:38Z	2026-08-13T01:41:38.000Z
10.48550/arxiv.2608.11248	arxiv.content	findable	arXiv	2026-08-03T12:35:44Z	2026-08-13T01:41:39.000Z
10.48550/arxiv.2608.11252	arxiv.content	findable	arXiv	2026-08-04T21:09:50Z	2026-08-13T01:41:45.000Z
10.48550/arxiv.2608.11292	arxiv.content	findable	arXiv	2026-08-11T17:14:06Z	2026-08-13T01:42:42.000Z
10.48550/arxiv.2608.11338	arxiv.content	findable	arXiv	2026-08-11T18:42:23Z	2026-08-13T01:43:48.000Z
10.48550/arxiv.2608.11342	arxiv.content	findable	arXiv	2026-08-11T18:49:03Z	2026-08-13T01:43:53.000Z
10.48550/arxiv.2608.11350	arxiv.content	findable	arXiv	2026-08-11T18:55:58Z	2026-08-13T01:44:05.000Z
10.48550/arxiv.2608.11363	arxiv.content	findable	arXiv	2026-08-11T19:15:26Z	2026-08-13T01:44:23.000Z
10.48550/arxiv.2608.11427	arxiv.content	findable	arXiv	2026-08-11T20:49:34Z	2026-08-13T01:45:52.000Z
10.48550/arxiv.2608.11434	arxiv.content	findable	arXiv	2026-08-11T21:00:46Z	2026-08-13T01:46:01.000Z
10.48550/arxiv.2608.11519	arxiv.content	findable	arXiv	2026-08-12T00:16:46Z	2026-08-13T01:47:59.000Z
10.48550/arxiv.2608.11521	arxiv.content	findable	arXiv	2026-08-12T00:17:30Z	2026-08-13T01:48:02.000Z
10.48550/arxiv.2608.11552	arxiv.content	findable	arXiv	2026-08-12T01:39:28Z	2026-08-13T01:48:45.000Z
10.48550/arxiv.2608.11560	arxiv.content	findable	arXiv	2026-08-12T01:53:21Z	2026-08-13T01:48:56.000Z
10.48550/arxiv.2608.11584	arxiv.content	findable	arXiv	2026-08-12T02:51:04Z	2026-08-13T01:49:30.000Z
10.48550/arxiv.2608.11588	arxiv.content	findable	arXiv	2026-08-12T02:55:50Z	2026-08-13T01:49:36.000Z
10.48550/arxiv.2608.11601	arxiv.content	findable	arXiv	2026-08-12T03:19:59Z	2026-08-13T01:49:55.000Z
10.48550/arxiv.2608.11631	arxiv.content	findable	arXiv	2026-08-12T04:27:45Z	2026-08-13T01:50:42.000Z
10.48550/arxiv.2608.11654	arxiv.content	findable	arXiv	2026-08-12T04:54:26Z	2026-08-13T01:51:14.000Z
10.48550/arxiv.2608.11671	arxiv.content	findable	arXiv	2026-08-12T05:30:53Z	2026-08-13T01:51:38.000Z
10.48550/arxiv.2608.11674	arxiv.content	findable	arXiv	2026-08-12T05:32:22Z	2026-08-13T01:51:47.000Z
10.48550/arxiv.2608.11676	arxiv.content	findable	arXiv	2026-08-12T05:32:33Z	2026-08-13T01:51:50.000Z
10.48550/arxiv.2608.11688	arxiv.content	findable	arXiv	2026-08-12T05:57:09Z	2026-08-13T01:52:07.000Z
10.48550/arxiv.2608.11693	arxiv.content	findable	arXiv	2026-08-12T06:04:30Z	2026-08-13T01:52:14.000Z
10.48550/arxiv.2608.11694	arxiv.content	findable	arXiv	2026-08-12T06:05:47Z	2026-08-13T01:52:16.000Z
10.48550/arxiv.2608.11698	arxiv.content	findable	arXiv	2026-08-12T06:15:33Z	2026-08-13T01:52:22.000Z
10.48550/arxiv.2608.11701	arxiv.content	findable	arXiv	2026-08-12T06:26:53Z	2026-08-13T01:52:26.000Z
10.48550/arxiv.2608.11715	arxiv.content	findable	arXiv	2026-08-12T06:55:04Z	2026-08-13T01:52:46.000Z
10.48550/arxiv.2608.11727	arxiv.content	findable	arXiv	2026-08-12T07:07:57Z	2026-08-13T01:53:03.000Z
10.48550/arxiv.2608.11735	arxiv.content	findable	arXiv	2026-08-12T07:18:31Z	2026-08-13T01:53:14.000Z
10.48550/arxiv.2608.11739	arxiv.content	findable	arXiv	2026-08-12T07:26:47Z	2026-08-13T01:53:20.000Z
10.48550/arxiv.2608.11742	arxiv.content	findable	arXiv	2026-08-12T07:32:29Z	2026-08-13T01:53:24.000Z
10.48550/arxiv.2608.11772	arxiv.content	findable	arXiv	2026-08-12T08:14:45Z	2026-08-13T01:54:06.000Z
10.48550/arxiv.2608.11786	arxiv.content	findable	arXiv	2026-08-12T08:28:03Z	2026-08-13T01:54:26.000Z
10.48550/arxiv.2608.11840	arxiv.content	findable	arXiv	2026-08-12T09:28:43Z	2026-08-13T01:55:43.000Z
10.48550/arxiv.2608.11843	arxiv.content	findable	arXiv	2026-08-12T09:33:59Z	2026-08-13T01:55:47.000Z
10.48550/arxiv.2608.11907	arxiv.content	findable	arXiv	2026-08-12T10:35:52Z	2026-08-13T01:57:16.000Z
10.48550/arxiv.2608.11947	arxiv.content	findable	arXiv	2026-08-12T11:34:45Z	2026-08-13T01:58:11.000Z
10.48550/arxiv.2608.11949	arxiv.content	findable	arXiv	2026-08-12T11:35:31Z	2026-08-13T01:58:13.000Z
10.48550/arxiv.2608.11967	arxiv.content	findable	arXiv	2026-08-12T11:56:03Z	2026-08-13T01:58:42.000Z
10.48550/arxiv.2608.11977	arxiv.content	findable	arXiv	2026-08-12T12:08:39Z	2026-08-13T01:58:56.000Z
10.48550/arxiv.2608.11994	arxiv.content	findable	arXiv	2026-08-12T12:33:05Z	2026-08-13T01:59:20.000Z
10.48550/arxiv.2608.12032	arxiv.content	findable	arXiv	2026-08-12T13:13:56Z	2026-08-13T02:00:15.000Z
10.48550/arxiv.2608.12078	arxiv.content	findable	arXiv	2026-08-12T14:02:36Z	2026-08-13T02:01:27.000Z
10.48550/arxiv.2608.12097	arxiv.content	findable	arXiv	2026-08-12T14:20:25Z	2026-08-13T02:01:53.000Z
10.48550/arxiv.2608.12121	arxiv.content	findable	arXiv	2026-08-12T14:40:43Z	2026-08-13T02:02:27.000Z
10.48550/arxiv.2608.12149	arxiv.content	findable	arXiv	2026-08-12T15:11:18Z	2026-08-13T02:03:06.000Z
10.48550/arxiv.2608.12158	arxiv.content	findable	arXiv	2026-08-12T15:20:29Z	2026-08-13T02:03:19.000Z
10.48550/arxiv.2608.12209	arxiv.content	findable	arXiv	2026-08-12T16:03:31Z	2026-08-13T02:04:31.000Z
10.48550/arxiv.2608.12276	arxiv.content	findable	arXiv	2026-08-12T17:15:42Z	2026-08-13T02:06:09.000Z
10.48550/arxiv.2608.12279	arxiv.content	findable	arXiv	2026-08-12T17:17:40Z	2026-08-13T02:06:13.000Z
10.48550/arxiv.2608.12282	arxiv.content	findable	arXiv	2026-08-12T17:27:27Z	2026-08-13T02:06:17.000Z
10.48550/arxiv.2608.12313	arxiv.content	findable	arXiv	2026-08-12T17:58:02Z	2026-08-13T02:07:01.000Z
10.48550/arxiv.2608.12419	arxiv.content	findable	arXiv	2026-08-12T07:45:11Z	2026-08-14T01:50:41.000Z
10.48550/arxiv.2608.14718	arxiv.content	findable	arXiv	2026-08-12T03:24:44Z	2026-08-18T02:58:43.000Z
10.48550/arxiv.2608.21414	arxiv.content	findable	arXiv	2026-08-12T02:52:04Z	2026-08-25T02:56:13.000Z
10.48550/arxiv.2608.28642	arxiv.content	findable	arXiv	2026-08-12T01:45:23Z	2026-09-01T03:38:14.000Z
10.48550/arxiv.2608.11215	arxiv.content	findable	arXiv	2026-07-19T08:44:38Z	2026-08-13T01:40:54.000Z
10.48550/arxiv.2608.11233	arxiv.content	findable	arXiv	2026-07-31T03:02:09Z	2026-08-13T01:41:18.000Z
10.48550/arxiv.2608.11236	arxiv.content	findable	arXiv	2026-07-31T07:35:59Z	2026-08-13T01:41:22.000Z
10.48550/arxiv.2608.11392	arxiv.content	findable	arXiv	2026-08-11T19:57:55Z	2026-08-13T01:45:03.000Z
10.48550/arxiv.2608.11403	arxiv.content	findable	arXiv	2026-08-11T20:08:51Z	2026-08-13T01:45:18.000Z
10.48550/arxiv.2608.11408	arxiv.content	findable	arXiv	2026-08-11T20:16:20Z	2026-08-13T01:45:25.000Z
10.48550/arxiv.2608.11465	arxiv.content	findable	arXiv	2026-08-11T22:09:17Z	2026-08-13T01:46:45.000Z
10.48550/arxiv.2608.11624	arxiv.content	findable	arXiv	2026-08-12T04:11:22Z	2026-08-13T01:50:32.000Z
10.48550/arxiv.2608.11660	arxiv.content	findable	arXiv	2026-08-12T05:06:39Z	2026-08-13T01:51:22.000Z
10.48550/arxiv.2608.11805	arxiv.content	findable	arXiv	2026-08-12T08:46:50Z	2026-08-13T01:54:52.000Z
10.48550/arxiv.2608.11922	arxiv.content	findable	arXiv	2026-08-12T11:06:45Z	2026-08-13T01:57:37.000Z
10.48550/arxiv.2608.12253	arxiv.content	findable	arXiv	2026-08-12T16:55:50Z	2026-08-13T02:05:37.000Z
10.48550/arxiv.2608.12428	arxiv.content	findable	arXiv	2026-08-12T11:29:49Z	2026-08-14T01:50:54.000Z
10.48550/arxiv.2608.12429	arxiv.content	findable	arXiv	2026-08-12T12:03:20Z	2026-08-14T01:50:55.000Z
10.48550/arxiv.2608.12440	arxiv.content	findable	arXiv	2026-08-12T15:35:48Z	2026-08-14T01:51:11.000Z
10.48550/arxiv.2608.12447	arxiv.content	findable	arXiv	2026-08-12T17:42:20Z	2026-08-14T01:51:22.000Z
10.48550/arxiv.2608.21415	arxiv.content	findable	arXiv	2026-08-12T08:25:29Z	2026-08-25T02:56:14.000Z
```

## 机构定点证据

- [OpenAI RSS](https://openai.com/news/rss.xml) 当次返回 1,421 个 item；转换到北京时间 08-13 仅 17:00 任命、18:00 [Ultrafast](https://openai.com/index/previewing-ultrafast/)、19:00 [Builder guide](https://openai.com/index/builders-guide-to-gpt-5-6/)。Builder guide 自引的 [ARC 干预原报告](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores/)显示 07-29；支持有限新服务级别的只有当日 Ultrafast 原公告与 [API 日期日志](https://developers.openai.com/api/docs/changelog)。
- [DeepSeek 中文 GA](https://api-docs.deepseek.com/zh-cn/news/news260813/)与 [变更记录](https://api-docs.deepseek.com/zh-cn/updates/)显示 08-13 当日 APP/Web/API 上线、旧模型名不变。定价文字明确 BJT 08-17 00:00 生效，不混作发布时间。
- [Qwen Code tag API](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.21.11)：`tag_name=v0.21.11`、`published_at=2026-08-13T05:25:04Z`。读取 [tag 所指 commit](https://api.github.com/repos/QwenLM/qwen-code/commits/v0.21.11) 为 `7a48b9278f6524925420bc60e6e33e4d9ff6c44d`；[#8732 API](https://api.github.com/repos/QwenLM/qwen-code/pulls/8732) merge 为 `05079297d26c9c42013c3699743350d1d272fac2`；[compare](https://api.github.com/repos/QwenLM/qwen-code/compare/05079297d26c9c42013c3699743350d1d272fac2...7a48b9278f6524925420bc60e6e33e4d9ff6c44d) 的 merge-base 即该 PR merge，`status=ahead, ahead_by=17, behind_by=0`。
- [Google Gemini 3.7 Flash 公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) meta `name=published_time` 与 JSON-LD `datePublished` 同是 `2026-08-13T17:00:00+00:00`，即北京时间 08-14 01:00；[卡片](https://deepmind.google/models/model-cards/gemini-3-7-flash/)日期级字段不定更早时间。
- [Anthropic Multiagent](https://www.anthropic.com/research/multiagent-systems) 展示 08-13，`article:published_time` 与 JSON-LD `datePublished` 均为 `2026-08-13T00:00:00.000Z`；无证据说明此午夜值是部署到可访问的操作事件，同页 `article:modified_time=2026-10-23T20:56:21.000Z`，不能把现页当历史逐字副本。只核书目与非操作性协调结果。
- [MiniMax 英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)中 Music 3.0 的时间元素同为 `2026-08-13T13:33:59.000Z`，对应原窗候选中的 `2026-08-13T21:33:59+08:00`。
