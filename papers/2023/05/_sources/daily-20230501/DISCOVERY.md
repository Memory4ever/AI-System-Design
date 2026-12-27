# 2023-05-01 作者发现与校准包

检查窗口 2023-04-30 BJT，等价于 `[2023-04-29T16:00:00Z, 2023-04-30T16:00:00Z)`。以下仅是作者记录，未独立验收。

## arXiv 公告边界

- [官方 2023 版公告日程](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)的例行公告是周日到周四 20:00 ET；04-29、04-30 无列名特殊调度。EDT 下最近名义批次为 04-28 08:00 BJT（周四晚上 ET）和 05-01 08:00 BJT（周日晚上 ET）。不直接把提交时间或存档抓取时间当作公开时间。
- [04-30 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230430&to=20230430&output=json&filter=statuscode%3A200&collapse=digest)返回 200 并有多批捕获。实际读 [00:00:34Z](https://web.archive.org/web/20230430000034id_/https://arxiv.org/list/cs/new)和 [15:42:59Z](https://web.archive.org/web/20230430154259id_/https://arxiv.org/list/cs/new) 的批次头；两者均为 Fri 28 Apr、范围 1–517（New/Cross/Replace 综合页）。[05-01 02:27:46Z](https://web.archive.org/web/20230501022746id_/https://arxiv.org/list/cs/new)和 [02:37:09Z](https://web.archive.org/web/20230501023709id_/https://arxiv.org/list/cs/new)均为 Mon 1 May、范围 1–432（New/Cross/Replace）。不是在本窗把邻日 949 条送入逐项队列，也不把页标签当成周日 ET 的名义时刻。
- 主协调缓存 `20230430.datacite.json.gz`，取回时间 2026-12-25T09:16:58.088332+08:00。实际读 `total=0`，查询为 [arxiv.content 精确登记区间](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-29T16%3A00%3A00Z%20TO%2023-04-30T16%3A00%3A00Z%5D)。登记零不是证明无公告；这里只和日程、窗中及邻窗原页并列。重开条件是出现覆盖 04-30 BJT 的具名官方提前/延期公告或与这两个已读批次不同的同期 New/Cross/Replace 批次。
- 主题边界为 ROADMAP 的语言/多模态基础模型、训练、推理、GPU/编译、记忆/工具/Agent；此窗未见需要进入这一级题摘筛选的独立 arXiv 批次。没有展开邻日摘要或安全边界材料。

## 定日排除与覆盖边界

| 可独核样本 | 作者判断 |
| --- | --- |
| [DeepMind ICLR 2023](https://deepmind.google/blog/deepminds-latest-research-at-iclr-2023/) | 04-27 已发布的会议预告，不能按 04-30 或 05-01 会议时点重新收录，也不证明各论文同时公开。 |
| [Meta Diplomacy 论文卡](https://ai.meta.com/research/publications/mastering-the-game-of-no-press-diplomacy-via-human-regularized-reinforcement-learning-and-planning/) | 卡标 04-24，是此次日期相邻搜索线索；没有作为 04-30 公开事件。 |
| [OpenAI News RSS](https://openai.com/news/rss.xml) | 全部 1,492 个带 pubDate 节点做北京时间换算，只判本窗是否有 News 事件；最邻近 04-25 与 05-09。 |
| [Anthropic News 旧档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) | 本窗前后最近分别是 04-26（Scale 合作）和 05-04（Composition & Superposition）；不把后一项移入本窗。 |

定点检索只围绕 04-30 及索引时区可能相邻的一天：OpenAI Research／Anthropic Research 的语言模型训练、Agent、系统；Google Research／DeepMind 与 Meta FAIR 的模型、推理、训练、多模态；GLM/ERNIE 技术发布与版本。负面搜索结果不能代替注册历史目录。

- Seed：实际取 `GET /api/get_article_list_v2?article_type={1|2}&publish_year=2023&page_token=0&count=20&order_desc=true` 四次，`x-tt-locale` 分 US/CN（论文和博客各两个），响应 `total` 分别 11/0/0/0，`has_more=false`、`next_page_token=""`。论文记录的 11 个 `ArticleMeta.PublishDate` 毫秒日期邻近为 02-20（ID 22）、05-25（ID 18），无 04-30；不用 UpdateTime 归属。现行年筛不是同期全集。
- Moonshot：当前官方平台博客实际 HTML 可见日期最早是 2024-05-29，未用这个下界判断成立日。MiMo：小米业绩公告第 3 页将 MiMo 开源推理模型的项目首发明确记在 2025 年 4 月。

主协调在此日没有待排期 Books 改动；请独核无准入的日期边界、代表性排除及来源缺口。作者步骤在已取得范围内结束，尚不构成验收。
