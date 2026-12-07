# 2024-01-15 Daily｜发现与首批排除

本日为接力 `ASD-DAILY-2024-0102-RELAY` 的独立执行单位，窗口是北京时间 2024-01-14。

## 日期边界

共享 CDX 缓存仅用于定位，直接验证了三个原榜快照的档案正文：

| 快照 | 北京时段与榜头 | New / Cross / Replace | 原件 SHA-256 |
| --- | --- | --- | --- |
| [20240114050310](https://web.archive.org/web/20240114050310id_/https://arxiv.org/list/cs/new) | 本窗 13:03:10，Fri, 12 Jan 24 | 310 / 74 / 192 | `eef5ca3f6aed69e1572ade7a5609b1dcb4705f5e25cc0a9acfb3580e3bbc8ddc` |
| [20240114234931](https://web.archive.org/web/20240114234931id_/https://arxiv.org/list/cs/new) | 次日 07:49，Fri, 12 Jan 24 | 310 / 74 / 192 | `17d0be0022fc18e6b24a60794c9580c261bd21699f5a43954ff74a55e63ab490` |
| [20240115050223](https://web.archive.org/web/20240115050223id_/https://arxiv.org/list/cs/new) | 次日 13:02，Mon, 15 Jan 24 | 260 / 46 / 160 | `c73a112fe98b85f5ed58bdae819f4f648efb417367876134e16ec5e89527fa13` |

按 [同期 arXiv 公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)，ET 周六无常规公告；上述实际快照确认本窗没有新的综合 cs 榜，不把 ET 01-15 延期当作北京时间 01-15 榜不存在的证据。旧榜不逐篇再审，不用 Catchup。

复算按正文榜头及各栏 `dt` 的材料 ID（不计正文引用）。三份榜各自 576、576、466 条，页内去重后不变；均低于页面 2,000 条上限且 HTML 完整结束。旧榜各栏末条为 `2401.06129`、`2401.06098`、`2401.05254`；后榜为 `2401.06769`、`2401.06755`、`2401.06102`。复核本机镜像依次为 `/private/tmp/asd-0114-cs-20240114050310.html`、`/private/tmp/asd-0115-cs-20240114234931.html`、`/private/tmp/asd240102-boards/20240115-20240115050223.html`。

## 首批机构原件和代表排除

- [Anthropic 官方介绍页](https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training) 显示 01-14，现页 HTML 为 `datePublished=2024-01-14T00:00:00.000Z`、`dateModified=2026-10-13T17:54:40.000Z`；但 [01-19 研究目录原档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 中同一 slug 的 `publishedOn=2024-01-14T22:10:00.000Z` 落北京 01-15 06:10（本机原件 `/private/tmp/asd-0114-anthresearch-20240119234101.html`）。不把任一字段当无争议的实际公开时间。旧 arXiv [01-12 原档第 77 条](https://web.archive.org/web/20240112115518id_/https://arxiv.org/list/cs/new#item77) 已挂同家族 [2401.05566v1](https://arxiv.org/abs/2401.05566v1)。作者简介未增加防御实验或机制；仅保留防御评价边界：常见后训练指标不能单独证明未见条件下无风险。日期冲突不改变贡献处置，不重复入候选，也不提取攻击构造、触发或规避。
- [OpenAI RSS](https://openai.com/news/rss.xml) 中北京 01-12 Digital Green 和 01-15 elections 条目间无 01-14 记录；范围限 feed。[Google Research 2024-01 月档](https://research.google/blog/2024/01/) 的日期邻项为 01-12 AMIE 和 01-18 ASPIRE；没有本窗博客，不替代正式论文或 DeepMind 目录。

## 其他每日入口及停止位置

- 用 [Qwen 博客第 8 页](https://qwenlm.github.io/blog/page/8/)至[最后第 9 页](https://qwenlm.github.io/blog/page/9/)夹当日，最近 2024 条目为 01-23；[官方 Qwen 主分支的北京窗口查询](https://github.com/QwenLM/Qwen/commits/main/?since=2024-01-13T16%3A00%3A00Z&until=2024-01-14T15%3A59%3A59Z)的嵌入 JSON `commitGroups=[]` 且无下一页。不是所有仓库无发布。
- GitHub 无认证 API 的 6 个项目查询返回 403 rate limit，改查官网同窗口网页状态。[DeepSeek-MoE](https://github.com/deepseek-ai/DeepSeek-MoE/commits/main/?since=2024-01-13T16%3A00%3A00Z&until=2024-01-14T15%3A59%3A59Z)、[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-01-13T16%3A00%3A00Z&until=2024-01-14T15%3A59%3A59Z)为空且无下一页，缺当日独立旧发布目录。[ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-13T16%3A00%3A00Z&until=2024-01-14T15%3A59%3A59Z)网页实际多返回 `f17ec026`，原 `committedDate=2024-01-13T20:56:25+08:00`，手工按时区排除，不由 URL 参数保证切片准确。ERNIE 的网页查询 `currentCommit.oid` 为空是分支查询不足，不作零命中。
- Google 两个现行 Publications 入口无历史按日段；DeepMind News [第 9](https://deepmind.google/blog/page/9/)和[第 10 页](https://deepmind.google/blog/page/10/)邻项在目标日前后，但不填正式出版物缺口。[Meta 01-19 近邻](https://web.archive.org/web/20240119022346id_/https://ai.meta.com/research/)是策展而非按日档；[Kimi 01-18 近邻](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)是前端入口；[MiniMax 01-12 原样档](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)是占位首页。百度 [目标日近邻原样档](https://web.archive.org/web/20240114134503id_/https://yiyan.baidu.com/)仅 1812 字节 JS 壳，未恢复日列表。当前智谱 Research 无本日条目日期分页。以上须有真正历史目录或具名可核原件再定点重开。
- Seed 的官方公开 [2024 升序论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false)与 [博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=false)缓存单独按本日日期判定。US 论文三页 18/17/12，最早 01-19 北京，声明 52；博客 US 两页 1/1，声明 31。CN 论文三页空、博客 0/2/0（声明 43）。末页均 `has_more=false`；未返实体不支撑正面证据或无遗漏断言。

对月/周末历史入口只在本日有真实触发时补查；本次实际发现未触发。混元维持暂停。作者侧目前无可列的当日新候选，待非作者复核边界与 Anthropic 同家族排除。
