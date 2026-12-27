# 2023-03-27 Daily：来源实物与作者初筛

本窗北京 2023-03-26 00:00 至 03-27 00:00，UTC `[03-25 16:00,03-26 16:00)`。作者记录，不是独立签。

## 实际公告边界

- [CDX UTC 03-26 首段](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230326&to=20230326&output=json&filter=statuscode:200&limit=8)定位八个可尝试条目，停止在 01:38:00Z；其中 01:02:24Z digest 不同，实际回放单独检查，不以 digest 等价假定。
- 以公开 Availability 定位，再实际回放窗首附近 [03-25 16:03:02Z](https://web.archive.org/web/20230325160302id_/https://arxiv.org/list/cs/new)、窗中 [03-26 04:06:13Z](https://web.archive.org/web/20230326040613id_/https://arxiv.org/list/cs/new)、窗末前 [03-26 15:53:08Z](https://web.archive.org/web/20230326155308id_/https://arxiv.org/list/cs/new)。三个 `id_` 原件 SHA-256 为 `557036e9d1e4736eb04a896fcdf041bf9b19024cda6db46d3bd9674f13cfeb31`，主公告头和 New/Cross/Replace 三段都标 Fri 24 Mar。不同 digest 的 [01:02:24Z 回放](https://web.archive.org/web/20230326010224id_/https://arxiv.org/list/cs/new) SHA-256 `ee48bdb07ad4eefee69969df4c653283ce6624ce37588df4355113d174eeb05d`，也标同一旧公告，不能只靠索引把它当新榜；未逐项读宽榜。
- [同期例行公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)：窗为 EDT 周六中午至周日中午，上一批北京 03-24 08:00，下一批北京 03-27 08:00，均窗外。[精确 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-25T16%3A00%3A00Z+TO+2023-03-26T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100)原件 0/0。本窗仅例行边界闭合，不从预约时刻、旧榜或 DOI 登记排除非例行首发与更版。

## 机构路线与排除范围

- [OpenAI RSS](https://openai.com/news/rss.xml)全源 1492 条按 UTC 本窗裁为 0；[Research 实际最近回放](https://web.archive.org/web/20230325040643/https://openai.com/research)在窗外，不能证明同期完整目录。Anthropic Research 只定位 UTC 03-26 17:45:30，已过右端，不作覆盖。
- [Google 旧博客精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-25T16%3A00%3A00Z&published-max=2023-03-26T16%3A00%3A00Z&max-results=50)实返 0。[Pubs 03-26 06:59:55Z 回放](https://web.archive.org/web/20230326065955id_/https://research.google/pubs)实际定位 [同一存档的 catalog JSON](https://web.archive.org/web/20230326065955id_/https://research.google/static/data/publications-2b4bfd637b70cd84e9df75d5851707d4f2bbda8db1fadf03588d0356335ce812.json)，解压读取 15,103 条，其中年字段 2023 为 135 条。结构化记录没有日字段，不能当日题录、不能为每条造公开日；仅查这一快照入口，不扩到全年资料。未恢复同窗 DeepMind 旧 Blog 目录。
- [FAIR 03-25 22:19:45Z 实际旧 Research](https://web.archive.org/web/20230325221945id_/https://ai.facebook.com/research/)有 Notable Papers 和 Publications 导航与面板，无可定位本窗日期的目录；[Meta 新闻精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-25T16:00:00&before=2023-03-26T15:59:59&per_page=100&_fields=link,date_gmt,title)空数组，只关新闻。
- Seed [2023 回填接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)实查 `x-tt-locale` US/CN × 类 1–4；US 11/0/0/0，CN 0/0/0/0，均无下一页。US 类 1 标签北京 02-20 后到 05-25，本日无行；只限现可见地区年档，不当研究首公开或其它历史全集。
- 智谱 [历史 GLM](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-25T16:00:00Z&until=2023-03-26T15:59:59Z&per_page=100)、[ERNIE 旧仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-25T16:00:00Z&until=2023-03-26T15:59:59Z&per_page=100)首轮限额；非作者[恢复原件](ADMISSION_COORDINATOR.md)为 200，分别五条提交和默认支空数组。智谱官网近邻在 2026，ERNIE 博客无同期目录。DeepSeek 只定位 UTC 02-01 域名；MiniMax 中英文两近邻在 2026。Qwen 04-11、Moonshot 2023-04、MiMo 2025 不适用只限实际具名路线。腾讯混元未访问。

首轮可读切片未见合格事件；随后有界仓复取改变判断。[ChatGLM PR #241](https://github.com/zai-org/ChatGLM-6B/pull/241)同族三份机制提交 `dc1a3df`、`4ee042a`、`8826b94` 与 GH Archive 的同期 opened head `8101d75` 已定点读回；描述和拼写样本不独立立项。作者核对当日 head 与 `8826b94` 的 `utils.py` 装载/分配逻辑相同，相关变化只是 helper 拼写。PR 工件已收为北京 03-26 的一个公开提案，不把后来合并或当前 head 纳入。不与 03-25 窗的 demo PR #235 合并。其余旧榜、已读切片和外部缺口不作历史全覆盖；只在取得同期带日期题录或同版原发时重开对应事件。
