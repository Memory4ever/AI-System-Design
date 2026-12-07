# 2026-08-22 Daily：补窗来源定位（未验收）

只补北京时间 08-21 自然日。08-22 原滚动窗、无候选的历史结论与旧证据保留；前一日报的 20 个已审 exact-v1 只用于去重，不变更归属。原滚动窗无常规 arXiv 公告不能用来推断 08-21 自然日。

## arXiv 官方主题入口

围绕模型架构、训练、执行/推理、应用于大模型的系统、Agent、评价、多模态发起下面七组首屏，日期界 `202608191800 TO 202608201759` 是纽约周三/周四截点的提交线索，不是公告日。七组均收到 HTTP 429；停止重试该端点，不把错误写成零。稍后根据实际可用的官方分类期段与 DataCite 记录定点恢复，避免宽索引转成全文队列。

- agent：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.MA+OR+cat:cs.IR)))+AND+(ti:%22agentic%22+OR+(ti:%22LLM+agent%22+OR+(ti:%22multi-agent%22+OR+(ti:%22agent+memory%22+OR+(ti:%22tool+use%22+OR+(ti:%22tool+calling%22+OR+(ti:%22retrieval-augmented%22+OR+ti:%22model+context+protocol%22))))))))&start=0&max_results=100&id_list=>
- architecture：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.LG+OR+(cat:cs.CL+OR+cat:cs.AI))+AND+(ti:%22language+model%22+OR+(ti:%22transformer%22+OR+(ti:%22mixture-of-experts%22+OR+(ti:%22long+context%22+OR+(ti:%22tokenization%22+OR+(ti:%22representation+learning%22+OR+(ti:%22hybrid+attention%22+OR+ti:%22diffusion+language+model%22))))))))&start=0&max_results=100&id_list=>
- evaluation：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.LG+OR+cat:cs.MA)))+AND+(ti:%22LLM+evaluation%22+OR+(ti:%22agent+evaluation%22+OR+(ti:%22language+model+benchmark%22+OR+(ti:%22reasoning+benchmark%22+OR+(ti:%22agent+benchmark%22+OR+(ti:%22LLM+judge%22+OR+ti:%22evaluation+protocol%22)))))))&start=0&max_results=100&id_list=>
- multimodal：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.CV+OR+(cat:cs.RO+OR+(cat:cs.LG+OR+cat:cs.AI)))+AND+(ti:%22world+model%22+OR+(ti:%22vision-language-action%22+OR+(ti:%22VLA%22+OR+(ti:%22multimodal+foundation%22+OR+(ti:%22multimodal+language+model%22+OR+(ti:%22video+generation%22+OR+ti:%22action-conditioned%22)))))))&start=0&max_results=100&id_list=>
- runtime：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.OS+OR+(cat:cs.PF+OR+(cat:cs.PL+OR+(cat:cs.LG+OR+cat:cs.CL))))))+AND+(ti:%22KV+cache%22+OR+(ti:%22inference+serving%22+OR+(ti:%22speculative+decoding%22+OR+(ti:%22prefill%22+OR+(ti:%22GPU+kernel%22+OR+(ti:%22sparse+attention%22+OR+(ti:%22expert+parallel%22+OR+ti:%22disaggregated+inference%22))))))))&start=0&max_results=100&id_list=>
- systems：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.OS+OR+(cat:cs.PF+OR+cat:cs.PL))))+AND+(ti:%22language+model%22+OR+(ti:%22LLM%22+OR+(ti:%22foundation+model%22+OR+(ti:%22mixture-of-experts%22+OR+(ti:%22accelerator%22+OR+(ti:%22model+serving%22+OR+(ti:%22distributed+training%22+OR+ti:%22quantization%22))))))))&start=0&max_results=100&id_list=>
- training：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608191800+TO+202608201759%22+AND+((cat:cs.LG+OR+(cat:cs.CL+OR+(cat:cs.DC+OR+cat:cs.AI)))+AND+(ti:%22pretraining%22+OR+(ti:%22post-training%22+OR+(ti:%22reinforcement+learning%22+OR+(ti:%22distillation%22+OR+(ti:%22distributed+training%22+OR+(ti:%22training+data%22+OR+(ti:%22rollout%22+OR+(ti:%22optimizer%22+OR+ti:%22RLoRA%22)))))))))&start=0&max_results=100&id_list=>

[DataCite 官方查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D&page%5Bsize%5D=3) 返回总量 1,142；本次仅验首 3 行验证登记批次存在。字段举例 [19582](https://api.datacite.org/dois/10.48550/arxiv.2608.19582) `registered=2026-08-21T01:55:42Z`，[19442](https://api.datacite.org/dois/10.48550/arxiv.2608.19442) `01:51:50Z`，[20309](https://api.datacite.org/dois/10.48550/arxiv.2608.20309) `02:16:53Z`。未在这里确认三项具体题摘、版本或联合日期。不得把 1,142 登记当候选，只有符合完整题摘与具体贡献的材料进入精确证据核验。

另用 DataCite 的独立登记原件数据、`titles.title` 主题查询进行有界恢复，不重试 arXiv API 的 429；以下均为在 `page[size]=100` 首屏收完的日期限定标题线索，多模态较长查询首次 502 后用下列具体较窄主题单页恢复，不等于整分类覆盖。待实际作者按主题读完整题摘并使用版本原件，不按关键词判入选。

- architecture：21 条，<https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D%20AND%20(titles.title%3A%22language%20model%22%20OR%20titles.title%3A%22transformer%22%20OR%20titles.title%3A%22mixture%20of%20experts%22%20OR%20titles.title%3A%22representation%20learning%22%20OR%20titles.title%3A%22tokenization%22%20OR%20titles.title%3A%22long%20context%22%20OR%20titles.title%3A%22attention%22)&page%5Bsize%5D=100>
- training：18 条，<https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D%20AND%20(titles.title%3A%22pretraining%22%20OR%20titles.title%3A%22post-training%22%20OR%20titles.title%3A%22reinforcement%20learning%22%20OR%20titles.title%3A%22distillation%22%20OR%20titles.title%3A%22optimizer%22%20OR%20titles.title%3A%22rollout%22)&page%5Bsize%5D=100>
- systems：36 条，<https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D%20AND%20(titles.title%3A%22serving%22%20OR%20titles.title%3A%22inference%22%20OR%20titles.title%3A%22kernel%22%20OR%20titles.title%3A%22quantization%22%20OR%20titles.title%3A%22KV%20cache%22%20OR%20titles.title%3A%22scheduling%22%20OR%20titles.title%3A%22accelerator%22)&page%5Bsize%5D=100>
- agent：16 条，<https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D%20AND%20(titles.title%3A%22agentic%22%20OR%20titles.title%3A%22agent%20memory%22%20OR%20titles.title%3A%22tool%20use%22%20OR%20titles.title%3A%22multi-agent%22%20OR%20titles.title%3A%22retrieval%20augmented%22)&page%5Bsize%5D=100>
- eval：39 条，<https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D%20AND%20(titles.title%3A%22evaluation%22%20OR%20titles.title%3A%22benchmark%22%20OR%20titles.title%3A%22calibration%22%20OR%20titles.title%3A%22causal%20intervention%22%20OR%20titles.title%3A%22alignment%22)&page%5Bsize%5D=100>
- multi：19 条，<https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-20T16%3A00%3A00Z%20TO%202026-08-21T15%3A59%3A59.999Z%5D%20AND%20(titles.title%3A%22world%20model%22%20OR%20titles.title%3A%22vision%20language%20action%22%20OR%20titles.title%3A%22multimodal%22)&page%5Bsize%5D=100>

## 逐条原字段：首批有意义的发现线索

16 个精确 DOI 原件仅用于日期校准，语义/精确正文仍待核验。前 4 个 v1 提交远早于预期提交段，登记不等公开：需要直接公告或其他可靠的日期组合，不预列候选。其余 12 个的最早常规公告界为 `2026-08-21T00:00:00Z`，与表中登记同属 08-21 BJT；若有早公开、撤回或重要修订信号另查。不用首批字段冒充当日分母。

```tsv
doi	client	state	publisher	submitted_v1_utc	registered_utc
10.48550/arxiv.2608.19202	arxiv.content	findable	arXiv	2026-06-08T02:47:35Z	2026-08-21T01:45:18.000Z
10.48550/arxiv.2608.19204	arxiv.content	findable	arXiv	2026-06-10T17:41:30Z	2026-08-21T01:45:21.000Z
10.48550/arxiv.2608.19207	arxiv.content	findable	arXiv	2026-06-12T01:20:40Z	2026-08-21T01:45:26.000Z
10.48550/arxiv.2608.19208	arxiv.content	findable	arXiv	2026-06-12T02:49:01Z	2026-08-21T01:45:28.000Z
10.48550/arxiv.2608.19395	arxiv.content	findable	arXiv	2026-08-19T19:26:21Z	2026-08-21T01:50:34.000Z
10.48550/arxiv.2608.19475	arxiv.content	findable	arXiv	2026-08-19T22:17:31Z	2026-08-21T01:52:45.000Z
10.48550/arxiv.2608.19492	arxiv.content	findable	arXiv	2026-08-19T23:04:53Z	2026-08-21T01:53:13.000Z
10.48550/arxiv.2608.19652	arxiv.content	findable	arXiv	2026-08-20T05:41:23Z	2026-08-21T01:57:36.000Z
10.48550/arxiv.2608.19669	arxiv.content	findable	arXiv	2026-08-20T06:04:28Z	2026-08-21T01:58:04.000Z
10.48550/arxiv.2608.19701	arxiv.content	findable	arXiv	2026-08-20T06:50:23Z	2026-08-21T01:58:58.000Z
10.48550/arxiv.2608.19803	arxiv.content	findable	arXiv	2026-08-20T08:58:27Z	2026-08-21T02:01:53.000Z
10.48550/arxiv.2608.19842	arxiv.content	findable	arXiv	2026-08-20T09:43:47Z	2026-08-21T02:03:03.000Z
10.48550/arxiv.2608.20054	arxiv.content	findable	arXiv	2026-08-20T13:51:45Z	2026-08-21T02:09:14.000Z
10.48550/arxiv.2608.20099	arxiv.content	findable	arXiv	2026-08-20T14:32:01Z	2026-08-21T02:10:34.000Z
10.48550/arxiv.2608.20210	arxiv.content	findable	arXiv	2026-08-20T16:09:43Z	2026-08-21T02:13:50.000Z
10.48550/arxiv.2608.20317	arxiv.content	findable	arXiv	2026-08-20T17:54:48Z	2026-08-21T02:17:07.000Z
```

## 机构定位

- OpenAI [News RSS](https://openai.com/news/rss.xml)实际读 1,421 条并按 `pubDate` 归北京时间，08-21 日 0 条；可见 RSS 不是无遗漏承诺。
- Qwen [npm 公共制品时间](https://registry.npmjs.org/@qwen-code%2Fqwen-code)：08-21 BJT 稳定 `0.21.15` 01:36:46、nightly `0.21.14-nightly.20260821.9f2342d323` 09:15:06。[稳定 tag](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.15)具名线索有 #9153「PR head 未动才允许续作」及 #9331 rewind 纠错；需按精确实现，以及该日直接版本的实际增量，避免不同制品轨同族反复计分。界面/产品内容不当系统机制。
- DeepSeek [官方 API 发版说明](https://api-docs.deepseek.com/news/news260821/)：Vision-Exp 是独立 Base 模型兼容／输入事件候选线索。现仅证实官方日期级发布公告可读取；要区分本次视觉输入 API 及制品能力与原模型已公开架构，不把公告作运行时实测。
- 其余到期机构、实际触发源及学术证据未验；混元动态 Research 已有明确访问停止，不复访或改道。本文是交接用线索，不是结论或已完成的 Gate。
