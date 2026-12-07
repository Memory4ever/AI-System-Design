# 2025-01-05 Daily：2025-01-04 北京时间来源记录

执行：2026-12-02 09:36 起 `Asia/Shanghai`，从原始渠道独立重建。窗口为 `2025-01-03T16:00:00Z <= t < 2025-01-04T16:00:00Z`（`America/New_York` 为 01-03 11:00 至 01-04 11:00 EST）。文中显示的窗口边界只用于查询；不为日期级来源补时刻。不使用其他日报或周报的候选、评分、结论。

## arXiv 与补检

- [历史 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)由[固定提交的原文](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)核验。官方规则按美东周日到周四 20:00 公告，新稿、replacement、withdrawal、cross-list 进入该流程，周五、周六无常规批次。前后两个常规时点为 `2025-01-02 20:00 EST = 01-03 09:00 BJT` 与 `2025-01-05 20:00 EST = 01-06 09:00 BJT`。固定文档列 1 月 1 日及 20 日假日，不能从常规规律推断所有例外。官方 [2025-01 CS 归档](https://arxiv.org/list/cs/2025-01?skip=0&show=25)首屏为月度目录（显示 9,603），未把它当作日公告或逐项待筛清单。
- [DataCite 原始查询](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2025-01-03T16%3A00%3A00Z%20TO%202025-01-04T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100)：`prefix:10.48550 AND registered:[2025-01-03T16:00:00Z TO 2025-01-04T15:59:59.999Z]`，首请求 `page[size]=100`。实际 `meta={"total":0,"totalPages":0,"page":1}`、`data=[]`、`links.self` 存在且无下一页。`registered` 是[登记字段](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，并非出版日期；没有供逐条做公告时点联合限定的登记行。它也不证明修订或第三方首发为空。
- [arXiv OAI](https://arxiv.org/oai2?verb=ListRecords&from=2025-01-04&until=2025-01-04&metadataPrefix=arXivRaw&set=cs)初次请求未跟随 302；用 `curl -L` 取回 OAI XML：`responseDate=2026-12-02T01:37:02Z`，`ListRecords=1`，无 `resumptionToken`。唯一记录 `oai:arXiv.org:2402.16253`，`datestamp=2025-01-04`，分类 `math.NA cs.NA stat.CO`，`version=v1`、`date=Mon, 26 Feb 2024 02:34:41 GMT`。核对[当前原始事件页](https://arxiv.org/abs/2402.16253)：仅 v1，没有识别出撤回、纠错或变更版本的标识；题名和主问题为用伪随机生成检验无限猴子打字的数值实验，不是学习型基础模型、推理基础设施或 Agent 执行机制。本窗 datestamp 不构成论文公开或版本事件；仅保留本条作为修订补检排除证据。
- 主题补检：以 `"January 4, 2025" AI research model technical paper release foundation model inference Agent January 4 preprint blog` 起查，再按 `"January 4, 2025" OR "Jan 4, 2025"` 与 `"2025年1月4日"`，限域 OpenAI/Anthropic/Google/Meta、Qwen/DeepSeek/Kimi/Z.ai/Seed/ERNIE/MiniMax 检查模型语言及多模态、训练优化和评测、分布式/KV/Agent 执行。补查各机构 `after:2025-01-02 before:2025-01-06`，仅检查返回页中有相近日期的可识别题名及相关机构线索；搜索工具也给出大量日期条件之外的结果，未拿其作空窗证明。未提交全分类逐项审阅任务：常规批次和登记为空，OAI 汇总 CS 变更仅一条，不把 `cs.CL` 当替代；多模态/视觉/机器人、硬件/编译/性能、检索/多智能体同样只围绕本窗入选信号补检。
- 搜索排除样本：*Integrating multiple single-cell multi-omics samples with Smmit* 的 01-04 版本属于本项目暂缓的科学应用；*Storagent* 的白皮书首页版本日期是 01-04，题摘核心是区块链存储及代币激励，未指出在项目主线内改变 Agent 可靠性、执行或资源机制的证据；*Refuel*（Robotics and Automation Letters 作者稿）日期为期刊修回，并非公开，机制为特定约束的传统图搜索，不是 foundation-model/VLA 行动闭环。均不进入贡献队列和 Books，不继续追精确首次公开日。这些搜索命中不代表约定源中存在对应的本窗公开事件。

## 机构入口

| 来源 | 可复查的入口、原始日期和停止位置 | 限制 / 定点重开材料 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 指向 [RSS](https://openai.com/news/rss.xml)。最初 RSS 请求中途超时；续次完整解析 1,434 个 `<item>` 至 2015-12-11 且 XML 正常结束。按 `pubDate` 排序后，本窗前后一项分别为 `Fri, 27 Dec 2024 00:00:00 GMT`（组织结构说明）和 `Tue, 14 Jan 2025 09:00:00 GMT`（董事委任）；按 UTC 半开窗口过滤 `[]`。 | 是 feed 现存范围的负结果，不把 feed 以外的历史附件算已查。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[sitemap](https://www.anthropic.com/sitemap.xml)；当前 Research 可见条目和 News 页未给出可复查的本窗日期切片，通用 RSS 与 News RSS 均 404。官方域限日检索检查返回页，未命中可确认的本窗条目。 | 缺近目标日带发布日的 Research/News 原始档案分段；可接受官方历史快照或作者在窗内的原始发布。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[DeepMind Blog](https://deepmind.google/blog/) 当前 Blog 可见近月时间；[Google Research Publications 2025 年筛选入口](https://research.google/pubs/?year=2025)显示 `name="year" value="2025"` 等控件，但初始响应没有目标日的公开日期切片。另外检索官方域目标日前后中英文日期；未得到可作本窗独立正面证据的原件。 | 缺非停止范围内的 DeepMind Blog/Google Research 带日粒度的官方档案或独立的窗内原始发布。遵守已有停止范围，不打开该家族及替代路由。 |
| SRC-META-AI | [AI Research](https://ai.meta.com/research/)、[AI Blog](https://ai.meta.com/blog/)、[FAIR Publications](https://research.facebook.com/publications/) 可达。Publications 初始 HTML 暴露 `loadMoreURI=/mcresearch/async/publicationsloadmore/`，未恢复有日期的目标年切片；官方域限日结果只定位到近窗之外的报告（例如 [FAIR 更新 2025-02-07](https://ai.meta.com/blog/machine-intelligence-research-new-models)）。 | 缺带发布日期且覆盖 2025-01-04 的官方出版档案或官方快照。不能用 02-07 更新作为 01-04 为空的证据。 |
| SRC-QWEN | 官方 Blog [第 4 页](https://qwenlm.github.io/blog/page/4/) 与 [第 5 页](https://qwenlm.github.io/blog/page/5/) 邻接，页 4 最旧 `2025-01-14 00:00:03 +0800` [Qwen2.5-Math-PRM](https://qwenlm.github.io/blog/qwen2.5-math-prm/)，页 5 最新 `2024-12-25 00:00:03 +0800` [QVQ-72B-Preview](https://qwenlm.github.io/blog/qvq-72b-preview/)。页 3 已为 2025-02-25 或更新，页 6 已为 2024-09-19 或更早；停在夹界。 | 官方 Blog 分页证据；没有额外已知的本窗模型报告/卡片需要核对。 |
| SRC-DEEPSEEK | 官方 [V3 发布页](https://api-docs.deepseek.com/news/news1226/) 的 Release Notes 侧栏中，`2024/12/26` 后首项为 [2025/01/15 App](https://api-docs.deepseek.com/news/news250115/)，下一项 [2025/01/20 R1](https://api-docs.deepseek.com/news/news250120/)；核对 [V3 官方仓库](https://github.com/deepseek-ai/DeepSeek-V3)首发说明的 `2024-12-26`。`/news/` 根接口 404，使用文章页面实有侧栏，而非拿 404 作结果；GitHub Release API 403。 | 只核对到可见官方发布说明；未遍历普通提交。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 的有序条目在 `2025-02-17` kimi-latest 后直接到 `2024-09-02` UE5 Agent；停于两侧近窗项。另核 [官方 Kimi k1.5](https://github.com/MoonshotAI/Kimi-k1.5) `createdAt=2025-01-19T15:42:57Z` 及 [arXiv 作者稿](https://arxiv.org/abs/2501.12599) v1 提交为 01-22；创建、提交均不等同于公开时刻。MoonshotAI 组织 API 403。 | 技术博客与具名项目日期均未给本窗候选，但组织项目发布总索引未获。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止：不请求该来源，不追它的任一替代。 | 不把未查写成空窗。遵守用户停止，不在此任务定点恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查，页面内嵌 `blogsItems` 和文章 `createAt` 抽取见到 16 个不同日期，最早 UTC `2025-12-08`，只是条目创建字段；[官方发布说明](https://docs.z.ai/release-notes/new-released) 此次可见 2025 日期为 09-30、12-22；[GLM-4 仓库](https://github.com/zai-org/GLM-4) 具名记录跨到 2024-06 与 2025-04/07，不当作完整目录。 | 缺清单指定 Research 来源的目标日记录或历史快照；可接受具名原始发布。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 与[官方 Research](https://seed.bytedance.com/en/research)；读取页面 JS 实际调用 `/api/get_article_list_v2`。详见下方原始边界。 | 仅覆盖出版目录开放的排序范围，不从模型家族页推断所有项目。 |
| SRC-BAIDU-ERNIE | [文心千帆官方更新日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025%E5%B9%B41%E6%9C%88) 从 `h2 id="2025年1月"` 读到下一月标题前，共 18 条数据行（不计表头），日期夹界为 01-03 SDK 支持与 01-07 SDK 更新。01-03 条目明记 Qianfan-Agent-Speed-32K 是 01-02 发布，都不落本窗；日期分组内没有 01-04。另查[官方中文技术博客](https://ernie.baidu.com/blog/zh/) 和 `/blog/zh/posts/`，响应中可见 `<time>` 为 2026-04-15 至 2026-11-11；`/blog/zh/index.xml` 404，[仓库 Release API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100) 403。[官方一季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)写明 ERNIE 4.5 与 X1 在 2025 年 3 月发布，[开源技术公告](https://ernie.baidu.com/blog/zh/posts/ernie4.5/) 日期为 2025-06-30。 | 千帆日志的负结果不覆盖论文、旧模型技术博客；缺 2025-01-04 原始技术目录或可核实的具名官方发布。 |
| SRC-XIAOMI-MIMO | [MiMo 官方主页](https://mimo.xiaomi.com/)和 [官方 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo) 可见 `createdAt=2025-04-26T09:31:17Z`，仓库链接的 [MiMo 作者报告](https://arxiv.org/abs/2505.07608) v1 提交 `2025-05-12`。 | 本清单中的 MiMo 项目在窗内尚未成立公开入口；不对同机构其他研究外推。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 当前可见日期；中文索引定位的 [MiniMax-01 官方发布](https://www.minimaxi.com/blog/minimax-01-%E7%B3%BB%E5%88%97)文章标注 `2025-01-15`，页面 `datePublished=2025-01-15T00:00:00.000Z`；Agent Tech Blog 本次解析可见日期为 2026-09-19 及以后。 | 缺 2025-01-04 的历史技术博客档案或带日期官网发布；不能将 MiniMax-01 日期用作全机构覆盖。 |

### Seed API 边界

查询模板：`GET https://seed.bytedance.com/api/get_article_list_v2?article_type=<1|2>&publish_year=<2024|2025>&page_token=0&count=20&order_desc=<true|false>`，header `x-tt-locale: US`；其中 `1` 论文、`2` 博客，2024 降序、2025 升序。下面为 `sub_article_list` 实返行数和第一项 `ArticleMeta.{ID,PublishDate}`；年度 `total` 不是本窗结果，`next_page_token=20`、`has_more=true`。读首屏验证排序，再按年度两侧夹界停止，不翻远离本窗的页。

| US 年度 / 类型 | total / 实返 | 首项 ID | PublishDate（ms） | 北京时间日期 |
| --- | ---: | ---: | ---: | --- |
| 2024 / 论文降序 | 52 / 19 | 274、241（同日） | 1734537600000 | 2024-12-19 |
| 2025 / 论文升序 | 94 / 19 | 178 | 1736784000000 | 2025-01-14 |
| 2024 / 博客降序 | 31 / 2 | 2450 | 1733932800000 | 2024-12-12 |
| 2025 / 博客升序 | 45 / 17 | 2458 | 1736092800000 | 2025-01-06 |

中文 `x-tt-locale: CN` 同法，博客两侧首项为 ID 2425（总 43、首屏实返 2、2024-12-12）和 ID 2424（总 49、首屏实返 17、2025-01-06）。中文论文响应有年度 `total` 与下一页，但没有条目；其中 2025 响应仅有 `BaseResp`、`has_more`、`next_page_token`、`total` 四个键，不能据此声称独立中文论文目录为空。

## 按需与处置

在上列授权范围内未识别到需定点打开的会议批次、新协议、关键 release 或候选证据。没有扫描每周来源，也未打开用户停止项。无拟入选家族，未进入评分、全文审阅或 Books 写入。对历史目录受限的机构，范围限定、尚缺材料及重开条件见上表；不以这些缺口作为覆盖完成凭据。
