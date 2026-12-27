# 2023-02-06 Daily：来源发现与首批范围

北京时间来源窗 2023-02-05；UTC `[2023-02-04T16:00:00Z, 2023-02-05T16:00:00Z)`。从模型/多模态、训练、推理执行、评价、检索及 Agent 项目范围找候选；旧榜、目录年级和版本提交不作本窗分母。

## arXiv New、Cross、Replace

- [窗起约三分钟真回放](https://web.archive.org/web/20230204160303/https://arxiv.org/list/cs/new)与[窗中的最后可定位回放](https://web.archive.org/web/20230205045345/https://arxiv.org/list/cs/new)页头均为 `announced Fri, 3 Feb 23`，有序 ID 一致到 #456。三个分段是旧 New #1–269、Cross #270–309、Replace #310–456。两个响应的 SHA-256 为 `9ea8987dbefbf0489c7b19c649fc402dcf323d5717d0717117ad8cd00f7425a4` 和 `d22fbc8be7e88378155646e2c84de7cebbf87e30123883c186d2af6753a3a2e0`；包装不同，不是不同公告。精确 CDX 从后份时间查到 UTC 16:00，仅后份本身；近邻 API 也只返该份，不能假装读了窗口末时刻实体。
- [历史官方规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)下窗口是美东周六 11:00 至周日 11:00；下一例行公告周日 20:00 EST，即北京时间 02-06 09:00，在窗外。它与真实旧榜的时间一致。只关闭该旧榜的三个事件分段，允许非例行线索用具名公告重开。不用 Catchup。
- [DataCite 精确登记窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-04T16%3A00%3A00Z+TO+2023-02-05T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)返回 HTTP 200，`total=0,totalPages=0,data=[]`；限登记侧补检，不覆盖替换、撤回及其它首发。

## 机构及分层样本

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)1,492 个发布时间裁本窗零；不外推内部 Research 目录。[Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-04T16%3A00%3A00Z&published-max=2023-02-05T16%3A00%3A00Z&max-results=50) `totalResults=0`；[Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-04T16%3A00%3A00Z&before=2023-02-05T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)实返空。Google Publications、DeepMind 旧 Blog 和 Meta FAIR Publications 的精确 UTC 同窗 CDX 均返空，近邻检索 UTC 08:00 和窗口右端均返回后端超时。前一窗有界回放仅作首公开去重与检查档案的选择，不移材料归属；该档案级 Google 索引没日字段，02-04 的 FAIR 首屏夹于 02-01/02-07，不证明 02-05 没有其它页。
- [Anthropic 可定位的 Research 近邻实体](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research)已核窗外；官方具名 [Superposition](https://www.anthropic.com/research/superposition-memorization-and-double-descent)为 01-05。不是同期覆盖；单一阳性时间只关闭该事件。
- [智谱 GLM-130B](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-04T16%3A00%3A00Z&until=2023-02-05T15%3A59%3A59Z&per_page=100)与 [ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-04T16%3A00%3A00Z&until=2023-02-05T15%3A59%3A59Z&per_page=100)均回 HTTP 403 rate limit；现行智谱 Research 与百度 Blog 不能补该同期目录，不换身份。MiniMax 中文 Blog 历史定点仅给 2026-06-03 近邻捕获，非本窗。DeepSeek 官方仓后发不替代其当窗网站研究。
- Qwen、Moonshot 与 MiMo 的具名线路只按官方来源存在范围裁定：[通义千问发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明示 04-11；[Moonshot 项目组织公开记录](https://api.github.com/orgs/MoonshotAI)为 03-28，非公司成立日；[MiMo 首代文件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)晚两年。不据具名公告外推整个机构或前身；腾讯混元暂停未访问。
- [Seed 当前公开 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的源数据可按官方字段做窗口过滤；默认为四类型各一空页，另有使用页面公开地区的英语论文档可达结果（在本窗对年档实际日期再次定位），不以响应随入口变化当全机构空。今年档原件含已知非本窗主题条目，避免跨日报道冒充本日结果。

待独立校准的分层样本：原榜三个事件段日期排除；Anthropic 具名窗外；活跃的公共 Blog/News 无条目但研究目录不能互代；后发项目原件与访问受阻机构分开。候选初案 0；如有具名普通研究/发布待定，应先核实公开日，不以先写空表结束。实际回复和缓存 `/tmp/asd-20230206/`。
