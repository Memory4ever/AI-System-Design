# 日期恢复：实际查询与停止依据

本文件补存本日已执行查询，不是重新扩大搜索或补造官方公告。时间来自本writer任务原始调用；UTC转BJT加8小时。搜索摘要仅作线索，未采用其中二手日期或后来版本作为公告。

## 发现晚登记身份的原始主题入口

2026-11-14T20:07:34.914Z执行arXiv API：`submittedDate:[202507071800 TO 202507081800] AND (all:"large language" OR all:LLM OR all:transformer OR all:"mixture of experts" OR all:"foundation model" OR all:"world model" OR all:"vision language" OR all:"diffusion model" OR all:"diffusion policy" OR all:"GPU training" OR all:"neural compiler" OR all:"language agent")`，start0/max_results300，原始[Atom](./arxiv-api-topics.xml)保留self完整查询、totalResults220/startIndex0/itemsPerPage300，实际220entries，无第二页。SubmittedDate在这里只用于发现，不代替公告日，不使用catchup。

该原件已含06274、06282、06804、07061、07120、08017、08018、08020、08021、08838、08843、10446、13366、21105。后续同DOI逐个DataCite响应只核登记上界；其中四个明确不准入者停在题摘，其余十项跨BJT日留DATE_GAPS，不因搜索后来命中回填日期。

## 已执行的有限恢复

1. 2026-11-14T20:12:08.960Z：打开`https://arxiv.org/list/cs.CL/250709`、`.../cs.LG/250709`、`.../cs.DC/250709`，均Cache miss；另存curl日目录尝试为404（见DATE_GAPS）。同次搜索`"Helix Parallelism" "July" 2025`、`"LoRA-Augmented Generation" "July" 2025`、`"Llama Nemoretriever Colembed" June 2025`、`"TokenShapley" June July 2025`。返回[TokenShapley官方abs](https://arxiv.org/abs/2507.05261)、[Colembed官方abs](https://arxiv.org/abs/2507.05513)、[TokenShapley作者repo](https://github.com/daoa0601/tokenshapley)、[ACL正文](https://aclanthology.org/2025.findings-acl.200.pdf)、[Helix官方CI](https://github.com/NVIDIA/TensorRT-LLM/actions/runs/16050891195)，以及ResearchGate/StorageReview等二手结果；没有这些精确v1的直接首公告。Colembed另有真实HF早card/core恢复，见EVIDENCE，不由搜索日期裁定全球first。
2. 2026-11-14T22:00:13.127Z：`"2507.05261" "Jul" Shapley`、`"2507.05269" "July" CORE`、`"2507.05328" "July" HEPO`、`"2507.07120" "July" Helix`。返回[TokenShapley alphaXiv](https://www.alphaxiv.org/abs/2507.05261)、[CoRe alphaXiv](https://www.alphaxiv.org/audio/2507.05269)、[CoRe ResearchGate](https://www.researchgate.net/publication/393512452_CORE_Benchmarking_LLMs_Code_Reasoning_Capabilities_through_Static_Analysis_Tasks)、[HEPO ResearchGate](https://www.researchgate.net/publication/393511300_Going_Beyond_Heuristics_by_Imposing_Policy_Improvement_as_a_Constraint)、[Helix ResearchGate](https://www.researchgate.net/publication/393587124_Helix_Parallelism_Rethinking_Sharding_Strategies_for_Interactive_Multi-Million-Token_LLM_Decoding)，以及晚年论文引用/Scirate滚动列表。后者混当前版本/月份/二手发表日期，均不构成目标v1首公告，未扩大到全部引用材料。
3. 2026-11-14T22:10:53.556Z：`site:arxiv.org "2507.05261" announcement`、同式05266、05269、05281，实际Empty search results。不证明未公开，只说明该有限恢复没有可用直接原件。
4. 2026-11-14T22:19:02.823Z：`"2507.05300" OR "2507.05307" OR "2507.05309" "July"`；`"2507.05316" OR "2507.05328" OR "2507.05331" "July"`；`"2507.06274" OR "2507.06282" OR "2507.06804" "July"`；`"2507.07061" OR "2507.07120" OR "2507.08018" "July"`。返回仅Scirate滚动窗口：[Jul11/range7/page37](https://scirate.com/?date=2025-07-11&page=37&range=7)、[Jul17/range56/page153](https://scirate.com/?date=2025-07-17&page=153&range=56)、[Jul15/range182/page193](https://scirate.com/?date=2025-07-15&page=193&range=182)、[Jul10/range7/page20](https://scirate.com/?date=2025-07-10&page=20&range=7)。滚动截止日不等精确论文首公告，没有把它们当新Methods队列。
5. 2026-11-14T22:19:21.698Z：`"2507.08020" OR "2507.08021" OR "2507.08838" announcement`、`"2507.10446" arxiv "July"`。返回[10446 ResearchGate](https://www.researchgate.net/publication/393684963_Acquiring_and_Adapting_Priors_for_Novel_Tasks_via_Neural_Meta-Architectures)、[二手论述](https://lacuna.tiptreesystems.com/work/acquiring-and-adapting-priors-for-novel-tasks)及无关后来引用；搜索还含冒充arXiv的非官方代理URL，未打开/采用。均不能限定目标公告日。
6. F有界题名补检后另执行`site:arxiv.org "2507.05272" "announced"`、`site:arxiv.org "2507.05286" "announced"`，实际Empty search results；无直接日期原件，分别保精确跨界，不先混入候选。

### 两个已返回primary形状入口的定点校正（07:24–07:26 BJT）

上文把daoa0601仓库称“作者repo”不成立：实际取得[全部可见提交响应](./tokenshapley-commits.json)及[响应头](./tokenshapley-commits.headers)，per_page100只一项、无next，唯一commit e08fed713c05b1f5f33b891bd3ad9c8b7195ffeb为2026-01-28T16:02:56Z、message `Replication init`。其[初始README](./tokenshapley-initial-readme.md)明确为TokenShapley implementation/replication，不能确认是论文原作者，也不是2025旧core。题名相同不赋作者身份；此线索不限制2025首公开日期，不据此证明没有其他早稿。

Helix旧[CI API](./helix-ci-run.json)实际404，页面curl为9字节Not Found，浏览器检索工具直接open同URL也404。搜索标题里的短sha恢复为[完整commit原件](./helix-ci-commit.json)f91379b7e86b6d60c1c7de1f0267ec693599c524，2025-07-03T12:47:26Z，实际改tests列表、message `delete duplicate eagle3 and ngram tests (#5711)`，不是Helix机制core；不能将搜索标题挂到不符内容。精确补检`site:github.com/NVIDIA/TensorRT-LLM "5966" "Helix"`只回同失效CI，GitHub官方commit search（精确title、该repo、per_page10）[原返回](./helix-exact-commit-search.json)total_count0。TRTLLM-5966不能猜成PR号；实际[PR5966](./helix-pr5966.json)为Jul11修MoE benchmark，非该机制，未扩Methods。旧CI正文/其真实commit对应仍缺，可接受明确原run归档或同机制历史core；不拿不存在/不符身份的原件裁早公开，也不扩大整个repo/issue池。

到此停止：精确v1/版本史、同DOI原字段、适用官方日程、日目录尝试与以上逐身份辅助查询及两具名primary形状线索均已执行。没有可采用的直接首公告，不截取跨日区间中的Jul9。22项各自恢复需求见[DATE_GAPS](./DATE_GAPS_20261115.md)；真实原件到达才仅重开该身份。搜索没有命中不支撑全渠道无遗漏，也不否定已成立126项有效联合日证。
