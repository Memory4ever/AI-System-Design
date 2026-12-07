# 2026-08-19 Daily：补查来源定位（未验收）

只补北京时间 2026-08-18 完整自然日。原报告窗口与既有候选日期、评分、链接、有效证据不改。同一精确事件在 08-18 原稿已有有效审阅则去重；不根据发现日搬移。尚未完成首批独立校准、全部到期来源及证据处置，不是正式报告结论。

## arXiv 的实际发现范围

按 ROADMAP 七类主题使用官方 API：提交范围 `202608141800 TO 202608171759` 对应纽约周五截点至周一截点，查询仅用于发现，不等于公开日期。均从 start=0 到实际返回末页：agent total=92 returned=92；architecture total=68 returned=68；evaluation total=2 returned=2；multimodal total=36 returned=36；runtime total=7 returned=7；systems total=13 returned=13；training total=63 returned=63。返回含修订、跨组重复、延迟登记和旧已审身份。DOI 过滤 `client-id=arxiv.content`、`registered:[2026-08-17T16:00:00Z TO 2026-08-18T15:59:59.999Z]` 的 DataCite 元字段返回 total=2340（读取首 3 行作批次指示，不是候选，也不要求逐项）。派生范围不能代替标题、摘要与精确原文。

- agent：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.MA+OR+cat:cs.IR)))+AND+(ti:%22agentic%22+OR+(ti:%22LLM+agent%22+OR+(ti:%22multi-agent%22+OR+(ti:%22agent+memory%22+OR+(ti:%22tool+use%22+OR+(ti:%22tool+calling%22+OR+(ti:%22retrieval-augmented%22+OR+ti:%22model+context+protocol%22))))))))&start=0&max_results=100&id_list=>
- architecture：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.LG+OR+(cat:cs.CL+OR+cat:cs.AI))+AND+(ti:%22language+model%22+OR+(ti:%22transformer%22+OR+(ti:%22mixture-of-experts%22+OR+(ti:%22long+context%22+OR+(ti:%22tokenization%22+OR+(ti:%22representation+learning%22+OR+(ti:%22hybrid+attention%22+OR+ti:%22diffusion+language+model%22))))))))&start=0&max_results=100&id_list=>
- evaluation：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.LG+OR+cat:cs.MA)))+AND+(ti:%22LLM+evaluation%22+OR+(ti:%22agent+evaluation%22+OR+(ti:%22language+model+benchmark%22+OR+(ti:%22reasoning+benchmark%22+OR+(ti:%22agent+benchmark%22+OR+(ti:%22LLM+judge%22+OR+ti:%22evaluation+protocol%22)))))))&start=0&max_results=100&id_list=>
- multimodal：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.CV+OR+(cat:cs.RO+OR+(cat:cs.LG+OR+cat:cs.AI)))+AND+(ti:%22world+model%22+OR+(ti:%22vision-language-action%22+OR+(ti:%22VLA%22+OR+(ti:%22multimodal+foundation%22+OR+(ti:%22multimodal+language+model%22+OR+(ti:%22video+generation%22+OR+ti:%22action-conditioned%22)))))))&start=0&max_results=100&id_list=>
- runtime：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.OS+OR+(cat:cs.PF+OR+(cat:cs.PL+OR+(cat:cs.LG+OR+cat:cs.CL))))))+AND+(ti:%22KV+cache%22+OR+(ti:%22inference+serving%22+OR+(ti:%22speculative+decoding%22+OR+(ti:%22prefill%22+OR+(ti:%22GPU+kernel%22+OR+(ti:%22sparse+attention%22+OR+(ti:%22expert+parallel%22+OR+ti:%22disaggregated+inference%22))))))))&start=0&max_results=100&id_list=>
- systems：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.OS+OR+(cat:cs.PF+OR+cat:cs.PL))))+AND+(ti:%22language+model%22+OR+(ti:%22LLM%22+OR+(ti:%22foundation+model%22+OR+(ti:%22mixture-of-experts%22+OR+(ti:%22accelerator%22+OR+(ti:%22model+serving%22+OR+(ti:%22distributed+training%22+OR+ti:%22quantization%22))))))))&start=0&max_results=100&id_list=>
- training：<https://export.arxiv.org/api/query?search_query=submittedDate:%22202608141800+TO+202608171759%22+AND+((cat:cs.LG+OR+(cat:cs.CL+OR+(cat:cs.DC+OR+cat:cs.AI)))+AND+(ti:%22pretraining%22+OR+(ti:%22post-training%22+OR+(ti:%22reinforcement+learning%22+OR+(ti:%22distillation%22+OR+(ti:%22distributed+training%22+OR+(ti:%22training+data%22+OR+(ti:%22rollout%22+OR+(ti:%22optimizer%22+OR+ti:%22RLoRA%22)))))))))&start=0&max_results=100&id_list=>

## 首批日期字段

取自每个 DOI 的 DataCite 原件，`relationships.client.data.id`、`state`、`publisher`、唯一 `Submitted/v1`、`registered`。按 [arXiv 官方公告与发号规则](https://info.arxiv.org/help/availability.html)、当前研究合同取联合日期，以下 28 个组合均指向 08-18 北京时间的 arXiv 公告，仅作待筛线索；既非选取结果，也不证明全球首次公开。官方精确版本、撤回或较早发布另核。

```tsv
doi	client	state	publisher	submitted_v1_utc	registered_utc
10.48550/arxiv.2608.14822	arxiv.content	findable	arXiv	2026-08-14T18:49:46Z	2026-08-18T03:01:08.000Z
10.48550/arxiv.2608.14870	arxiv.content	findable	arXiv	2026-08-14T20:17:24Z	2026-08-18T03:02:25.000Z
10.48550/arxiv.2608.14943	arxiv.content	findable	arXiv	2026-08-14T23:48:09Z	2026-08-18T03:04:27.000Z
10.48550/arxiv.2608.14945	arxiv.content	findable	arXiv	2026-08-14T23:56:38Z	2026-08-18T03:04:30.000Z
10.48550/arxiv.2608.14950	arxiv.content	findable	arXiv	2026-08-15T00:29:25Z	2026-08-18T03:04:38.000Z
10.48550/arxiv.2608.15046	arxiv.content	findable	arXiv	2026-08-15T05:15:35Z	2026-08-18T03:07:21.000Z
10.48550/arxiv.2608.15117	arxiv.content	findable	arXiv	2026-08-15T08:39:43Z	2026-08-18T03:09:16.000Z
10.48550/arxiv.2608.15127	arxiv.content	findable	arXiv	2026-08-15T09:02:16Z	2026-08-18T03:09:33.000Z
10.48550/arxiv.2608.15215	arxiv.content	findable	arXiv	2026-08-15T13:03:31Z	2026-08-18T03:11:39.000Z
10.48550/arxiv.2608.15286	arxiv.content	findable	arXiv	2026-08-15T15:33:32Z	2026-08-18T03:13:15.000Z
10.48550/arxiv.2608.15323	arxiv.content	findable	arXiv	2026-08-15T16:59:57Z	2026-08-18T03:14:06.000Z
10.48550/arxiv.2608.15445	arxiv.content	findable	arXiv	2026-08-15T23:13:57Z	2026-08-18T03:16:53.000Z
10.48550/arxiv.2608.15448	arxiv.content	findable	arXiv	2026-08-15T23:22:01Z	2026-08-18T03:16:57.000Z
10.48550/arxiv.2608.15567	arxiv.content	findable	arXiv	2026-08-16T06:29:10Z	2026-08-18T03:19:40.000Z
10.48550/arxiv.2608.15787	arxiv.content	findable	arXiv	2026-08-16T15:07:17Z	2026-08-18T03:24:38.000Z
10.48550/arxiv.2608.15975	arxiv.content	findable	arXiv	2026-08-17T00:02:25Z	2026-08-18T03:28:56.000Z
10.48550/arxiv.2608.16055	arxiv.content	findable	arXiv	2026-08-17T03:31:59Z	2026-08-18T03:30:48.000Z
10.48550/arxiv.2608.16178	arxiv.content	findable	arXiv	2026-08-17T06:50:12Z	2026-08-18T03:33:40.000Z
10.48550/arxiv.2608.16210	arxiv.content	findable	arXiv	2026-08-17T07:44:22Z	2026-08-18T03:34:23.000Z
10.48550/arxiv.2608.16333	arxiv.content	findable	arXiv	2026-08-17T09:37:39Z	2026-08-18T03:37:17.000Z
10.48550/arxiv.2608.16336	arxiv.content	findable	arXiv	2026-08-17T09:43:51Z	2026-08-18T03:37:21.000Z
10.48550/arxiv.2608.16357	arxiv.content	findable	arXiv	2026-08-17T10:09:06Z	2026-08-18T03:37:50.000Z
10.48550/arxiv.2608.16370	arxiv.content	findable	arXiv	2026-08-17T10:21:36Z	2026-08-18T03:38:08.000Z
10.48550/arxiv.2608.16402	arxiv.content	findable	arXiv	2026-08-17T10:59:15Z	2026-08-18T03:38:52.000Z
10.48550/arxiv.2608.16585	arxiv.content	findable	arXiv	2026-08-17T13:47:44Z	2026-08-18T03:43:00.000Z
10.48550/arxiv.2608.16739	arxiv.content	findable	arXiv	2026-08-17T15:49:36Z	2026-08-18T03:46:35.000Z
10.48550/arxiv.2608.16760	arxiv.content	findable	arXiv	2026-08-17T16:07:25Z	2026-08-18T03:47:04.000Z
10.48550/arxiv.2608.16801	arxiv.content	findable	arXiv	2026-08-17T16:57:38Z	2026-08-18T03:47:59.000Z
```

## 机构先行检查

- OpenAI [官方 RSS](https://openai.com/news/rss.xml)：读取 1,421 条 item，以其 `pubDate` 转北京时间；当日 5 条。19:00 为 CodeAI 合作、前沿训练防护政策和 Teens 发布，08:00 NVIDIA 客户实践，15:00 Asana 客户实践。合作和案例不自动成为系统证据。候选线索：[训练流程和防护措施的政策变更](https://openai.com/index/pacing-model-development-cyber-capabilities/)仅限隔离、阶段验收与人工权限，不收可操作攻法，也不认未发布模型能力为已验证；[Teens](https://openai.com/index/chatgpt-for-teens/)、[08-18 精确 Model Spec](https://model-spec.openai.com/2026-08-18.html)先按同家族核新内容，拟录必须落到具体系统权限或评价契约，不因营销或版本号入选。
- Anthropic [Research](https://www.anthropic.com/research)：可见 Publications 夹 08-13 与 08-26；08-18 时段仅发现已暂停的 AI for Science 栏目，不读方法或扩出项目范围。
- Google / Meta 官方限定日期与 LLM 主线主题查询：只有其它年份/相邻日记录，不能代替历史目录；待独立作者使用实际官方目录和该日制品收尾。
- Google [Research RSS](https://research.google/blog/rss/) 可见 08-17 的领域健康应用及 08-21 条目，无 08-18 RSS 项；DeepMind [新闻第 2 页](https://deepmind.google/blog/page/2/) 未匹配相同日期，不等于全历史论文目录。Meta [实际出版入口](https://ai.meta.com/results/?content_types%5B0%5D=publication) 可读但存在 2019 交错结果；[Newsroom 八月页](https://about.fb.com/news/2026/08/) 的 08-18 可见发布是技能教育，另有 08-12 内容于 08-18 `updated`，均非此窗 AI System 新机制。
- Qwen：官方 npm registry 的 `time` 中本日一个 CLI 制品 `0.21.11-nightly.20260818.259951c53e`，北京时间 09:11:22；[正式 tag](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260818.259951c53e) 标识 pre-release 和 `264f827`，与前一稳定 tag 的比较有直播会话注册、会话能力事件与断线恢复等。待挑选真正有机制增量的具体变更核验，不遍历整个 release 或把同一制品拆分计数。
- Z.ai：[官方 API 变更页](https://docs.z.ai/release-notes/new-released#2026-08-18) 的 08-18 GLM-5.3 条目主要重写能力摘要，首次 [GLM-5.3 研究公告](https://z.ai/blog/glm-5.3) 实际日期 08-14。只有资料能区分新 API 合约和同一能力公告重录时才入选，不重计具名模型，不读攻击细节。
- Seed：[作者论文目录](https://seed.bytedance.com/en/public_papers) 首屏（20/278）日期已夹住，08-18 项是 Chain-of-Experience；[arXiv v1](https://arxiv.org/abs/2608.18027v1) 的 Aug18 17:22:54 UTC 是提交，不可据此说已落北京时间该日；较早 OpenReview 同题稿 PDF 只提供去重线索，需正式公开日及相关增量才采用本日事件。08-26 领域预训练与 08-12 Harness-IF 均不作为本自然日命中。
- Kimi：[当日两个 CLI 制品的官方变更记录](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-37-0-2026-08-18) 分列 0.37.0 多 skill、忙时排队、Gemini 后续轮修复与 0.37.1 图/视频传输纠正。若入选只取能由实际 tag/实现核验的授权、队列与兼容性改变，不用 UI 更新或“修复”字样代替长期贡献；08-19/20 的 0.37.2/0.38.0 不归此窗。
