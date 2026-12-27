# 2023-06-12 日报：来源停点

北京时间 2023-06-11 自然日，UTC `[2023-06-10T16:00:00Z,2023-06-11T16:00:00Z)`。只查本日报的归属与近邻证据，不回跑前一天。

## 公告原件

CDX 精确 `arxiv.org/list/cs/new` 目标窗读 `statuscode=200` 共 105 个捕获，重放最早 [06-10 16:40:09Z](https://web.archive.org/web/20230610164009id_/https://arxiv.org/list/cs/new)、中部 [06-11 04:38:07Z](https://web.archive.org/web/20230611043807id_/https://arxiv.org/list/cs/new) 和最后 [06-11 15:58:24Z](https://web.archive.org/web/20230611155824id_/https://arxiv.org/list/cs/new)。实读均为 Fri 9 Jun；解析实际 `itemN` 和 `/abs/ID` 的三组分别 358/67/209，634 个不同 ID。三段 ordered ID 的 SHA-256 前缀（LF 连接、无末尾 LF）依次 `7bfb46f498c4bb58`、`c35f2fe77784aae7`、`eef6ac7fceac3d3f`。[窗外正对照](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new)为 Mon 12 Jun，281/49/197、527 个不同 ID，哈希前缀 `7b3d8f09f2a4fb15`、`b2d9a8fa61fcd206`、`a9da1b737b3a5bc9`。捕获数不当作新公告次数，不重复读旧题摘，不用 Catchup。

精确 [DataCite 窗口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-10T16%3A00%3A00.000Z+TO+2023-06-11T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) 在 `arxiv.content` 返回 `meta.total=0`，对照北京 06-12 的 `675`。这是全站 DOI 注册，不能代替原始修订公告或独立作者公开物。没有按周末直接赋零。

## 机构切片

- OpenAI [RSS](https://openai.com/news/rss.xml)保留日期的 1,481 项重剪本窗，邻接北京时间 06-01 与 06-13；对读 06-13 官网原件确认窗外。旧 Research 精确 CDX `from=20230611&to=20230612` 无 200 回放。Anthropic [News 旧存本](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)具日卡夹界 05-24/06-13；读取 [Research 回放](https://web.archive.org/web/20230611220240id_/https://www.anthropic.com/research) 校验 SHA-256 前缀 `9516fc19643cab7c`，本页最近具日卡 05-24；回放是标记停点，不给它倒标公开日。
- Google [6 月月档](https://research.google/blog/2023/06/)相邻 06-09/13，旧 `research.google/pubs/`、`deepmind.com/blog` 在 06-11～12 的精确 200 CDX 查询无命中；当前 DeepMind 第 11 页的 [RoboCat 06-20](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)是已查相邻样本。Meta 实读 [06-11 06:59:10Z FAIR 页面](https://web.archive.org/web/20230611065910id_/https://ai.facebook.com/research/)的 research 主题和预选 publication 路径，不是同期新发目录。窄补 `June 11 2023 research release Meta FAIR Google DeepMind LLM` 加官方域名者，多为错窗或后来资料，无本窗可核原件。未把搜索结果当证明。
- 作者仓本窗查询 `commits?since=2023-06-10T16:00:00Z&until=2023-06-11T15:59:59Z&per_page=100`：`zai-org/ChatGLM-6B`, `PaddlePaddle/ERNIE`, `QwenLM/Qwen`, `deepseek-ai/DeepSeek-Coder`, `MoonshotAI/Kimi-K2`, `MiniMax-AI/MiniMax-01` 均返回 JSON `[]`。各注册旧官网路径在 `20230611–20230612` 的精确 200 CDX 均为空；少数 TLS 失败的三项已重取为有效空结果。只限声明的查询及现存主支，不声称机构当时没有任何活动。MiniMax 发行人披露的月节点不赋精确日。
- Seed 英文 locale 年度论文 `count=10` 第一页 token=0 返 10、next=10，第二页 1、无续页；近邻 `PublishDate` 毫秒 `1684944000000` 和 `1686585600000` 配到北京 05-25/06-13。经[已核旧原件](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)的同一有序列表与 12 声明计数已经具名核验，复用的是来源身份缺口，不是别日报的日期结论；本窗需取得多出的真实身份及原件才重开。博客与中文清单按归档原字段只作当期覆盖辅助，不代文章真实公开日。
- MiMo 只据当前注册模型线的开始年份判不适用；Tencent 用户暂停，未查主、备用或聚合入口。
