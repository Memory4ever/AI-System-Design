# 2023-02-27 Daily：当窗来源与排除

北京时间 2023-02-26，UTC `[2023-02-25T16:00Z, 2023-02-26T16:00Z)`。只处理本 Daily，不扫描 Catchup、Weekly 或邻日报。

## arXiv 例行边界

- [CS 定窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230225160000&to=20230226155959&output=json&filter=statuscode%3A200)和 cs.CL 同型查询各实返空。Availability 分别在窗首 16:12Z、窗中 02:20Z 和窗尾 15:50Z 探测，最近均是 [02-27 23:12:26Z 回放](https://web.archive.org/web/20230227231226id_/https://arxiv.org/list/cs/new)。实际读该原件（SHA-256 `3c11a4bc4c1b09a18933e211cb3233ef07784db7068686be849bfdfc347ecf01`），标题为 Mon 27 Feb，#1–422，New/Cross/Replace 从 #1/#207/#249 到末页。只用来识别下一公告，不当成当窗论文本身，不扫宽列表。
- [历史公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)为 EST，上一场例行北京 02-24 09:00、下一场 02-27 09:00，均不落窗。[精确 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-25T16%3A00%3A00Z+TO+2023-02-26T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100)同一日切片的两种编码分别核验 `total=0,totalPages=0`，不是全部发布、修订或例外活动的覆盖保证。

## 机构检查与排除

- [OpenAI RSS](https://openai.com/news/rss.xml)实解析 1,492 条带日期元数据，精确窗 0；未将可见回填当历史全存档。Anthropic Research 本窗 CDX 空，最近 [03-09 17:15:57Z](https://archive.org/wayback/available?url=www.anthropic.com%2Fresearch&timestamp=20230226) 在窗外，具名 [Claude 发布](https://www.anthropic.com/news/introducing-claude) 03-14。
- [Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-25T16%3A00%3A00Z&published-max=2023-02-26T16%3A00%3A00Z&max-results=50)定界实返 0。Google Pubs 同窗 CDX 空，近邻 02-28 17:03:09Z；[DeepMind 旧 Blog 可用性](https://archive.org/wayback/available?url=www.deepmind.com%2Fblog&timestamp=20230226)最近 02-16 14:53:33Z，原 CDX TLS 失败，二者不由 Blog Atom 补齐。主题限定作者机构的语言模型、推理系统与 Agent，在当日范围补检未见具名新增证据。
- [Meta Newsroom 定窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-25T16%3A00%3A00Z&before=2023-02-26T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)实返空；[FAIR 目录可用性](https://archive.org/wayback/available?url=research.facebook.com%2Fpublications%2F&timestamp=20230226)落 02-28 05:57:31Z，不能当作本窗。对高相关的 [LLaMA 官方仓公开历史](https://github.com/meta-llama/llama/commits/main/?until=2023-02-26)进行定点恢复：API 403 不绕限额；官方浏览页公开主支历史唯一 root `1076b9c5`，没有本日的第二份主支制品。其公开化已在 [02-26 日报](../../26/README.md)另证。当窗未见具名新工程事件，不据主支否定未检查的分支；未获取权重、非官方权重、账号信息或受限附件。
- [GLM-130B 有界仓查询](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-25T16%3A00%3A00Z&until=2023-02-26T15%3A59%3A59Z&per_page=100)及 [ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-25T16%3A00%3A00Z&until=2023-02-26T15%3A59%3A59Z&per_page=100)均实返 403 限额，非空。Z.ai Research 同窗 CDX 空，ERNIE 技术 Blog [可用性](https://archive.org/wayback/available?url=ernie.baidu.com%2Fblog%2Fzh%2F&timestamp=20230226)只定位 2025；源留恢复条件。
- [Seed 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)可读 `en-US` 四类各 11/0/0/0 条，全部 `has_more=false`，实际裁窗零；最早为 02-20、次条 05-25，年档标签非首公开日。独立取中文类 1 为 0，未外推其它地区、语言或当年原始档。
- DeepSeek 官网精确 CDX 空；MiniMax 中文博客 [Availability](https://archive.org/wayback/available?url=www.minimaxi.com%2Fblog&timestamp=20230226)最近落 2026，当前可见页面与机构日期补检未找到本窗研究正文。[Qwen](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 具名官方发布，[Kimi 公开组织](https://api.github.com/orgs/MoonshotAI)建立于 03-28，[MiMo](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首发披露在 2025 年 4 月，均只限定项目路线。Hunyuan 保持暂停。

代表性排除：平台宽检索的普通医学问答案例按标题和领域排除，不读医学内容；LLaMA 旧工件进身份去重而不是本窗零证据；次日 arXiv 宽公告按公告头排除，不从捕获日期推标题。未发现其它符合本窗与项目贡献边界的具名材料，未触发其它按需来源。机构档案缺口不参加候选或 Books。拟零候选，待日级独立验证。
