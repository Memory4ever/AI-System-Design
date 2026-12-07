# 2024-12-22 Daily｜来源与窗口证据

目标为北京时间 2024-12-21，不随查询时刻变化。每日来源的准确入口与边界见[报告 §2](../../22/README.md#2-来源覆盖)。另看以下具名排除和 arXiv 日界；未扫描每周组、Catchup、旧 Weekly 或用户暂停的来源及材料。

| 事项 | 原件与停止依据 |
| --- | --- |
| OpenAI o3/o3-mini 预览 | [官方 Day 12 回放](https://www.youtube.com/watch?v=SKBG1sqdyIU)包含 `startTimestamp=2024-12-20T17:50:11+00:00`、`publishDate=2024-12-20T10:35:52-08:00`，均为北京 12-21；[官方节目](https://openai.com/12-days/?day=12)写的是 preview。[安全准入计划](https://openai.com/index/early-access-for-safety-testing/)是给研究者申请的通道，不替代正式安全评估。首轮发现把同场技术证据判得过窄；独立复核从 ARC Prize 原发布补入一项已实施的能力评估，另无可采用的架构或安全试验正文。 |
| 表外按需：ARC Prize 同场评估 | [原技术文](https://arcprize.org/blog/oai-o3-pub-breakthrough)的 OpenAI o3 ARC-AGI Results 及 Note on tuned 给出两档配置和评估拆分；[评测方现场原帖](https://x.com/arcprize/status/1870169260850573333)由[原平台结构化返回](https://cdn.syndication.twimg.com/tweet-result?id=1870169260850573333&lang=en&token=0)确认 `user.screen_name=arcprize`、`created_at=2024-12-20T18:07:52.000Z`，单独支持当窗公开。原网页后来的价格及脚注不回填为早期证据；仅回看其明确对应该场的当初测试，不把评估协调方等同模型内部实现披露者。 |
| Deliberative Alignment | [官方 RSS](https://openai.com/news/rss.xml)条目 `Fri, 20 Dec 2024 10:00:00 GMT` 对应北京 12-20；[官方技术正文](https://openai.com/index/deliberative-alignment/)另有研究内容，Day 12 同名链接是再次呈现。[arXiv 摘要](https://arxiv.org/abs/2412.16339v1)标 v1 提交日，美东周五提交不成为周六北京时间论文公告；后出的仓储日期不替换已成立的作者公开。 |
| Google 图算法推理 | [12-20 官方解读](https://research.google/blog/understanding-transformer-reasoning-capabilities-via-graph-algorithms/)的 local/parallel/search 分类、小样本与全局可达性结论在[五月原稿](https://arxiv.org/pdf/2405.18512v1) §3、4、图 2 已有，正文链接同论文；不因时区或目录置顶重复评分。 |
| 智谱 CogAgent | [权重仓提交](https://huggingface.co/api/models/zai-org/cogagent-9b-20241220/commits/main?limit=40)只有 12-20 初始/test 和 12-24 `publish`、12-25 `finish` 相邻；[作者官方报道](https://www.zhipuai.cn/zh/news/76)页面标 12-30。《20241220》后缀、存在分支或内部上传的记录不证明 12-20/21 对外可见，本日不认定新发布。 |
| arXiv | [2024 年官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)常规公告为周日至周四 20:00 EST。抓取 [12-20 原榜](https://web.archive.org/web/20241220030524id_/https://arxiv.org/list/cs/new) 与 [12-23 原榜](https://web.archive.org/web/20241223030844id_/https://arxiv.org/list/cs/new)，原题头分别 Friday, 20 December 2024 和 Monday, 23 December 2024，对应北京时间周五、周一 09:00。这个结论只排除本窗官方定时批次，未把日间提交通通归入下一日。 |

Seed 论文与博客使用 `x-tt-locale: US` 的 `article_type=1/2`、`publish_year=2024`、`count=20`、`page_token=0`，页首均已早于本窗，不扩到后页。智谱、MiniMax 限本日期、语言模型/Agent/多模态机制与可复查的官方切片；缺目录已进入 §5，搜索空结果不视为成功覆盖。Anthropic 新闻回放最晚的 `publishedOn=2024-12-18T14:16:00.000Z` 仅属于可见新闻对象，不能替代研究目录。Meta 只使用能复看日期卡片的两个相邻页面及博客，不读全年列表。
