# Daily Research — 2023-02-12

**规范：** V3
**窗口：** 2023-02-11 ～ 2023-02-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:39:38+08:00

## 1. 结论

已查来源中没有确认落窗且达贡献门槛的候选。实际 arXiv 日榜的临近页头分别标 02-10、02-13，周六无例行公告；同期登记零条只作辅助。Google Research 有一份确实落窗的算法回顾，但未给相关机制新增实验、实现或边界。非作者已核验上述边界及具名排除；零候选不是机构全量覆盖声明，本窗未改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 核 1,492 项，按原时区换算本窗 0；同期 Research CDX 空；[Plus 地区扩展注记](https://openai.com/index/chatgpt-plus/)非机制材料。 | 已检查 | 限 RSS 与具名产品公开切片，不能代历史全题录。 |
| SRC-ANTHROPIC | Research/News 当窗 CDX 无成功快照；[最近 Research](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research) 与[具名 Claude 发布](https://www.anthropic.com/news/introducing-claude)在 3 月。 | 受阻 | 需同期目录或可证 02-11 的官方技术原件。 |
| SRC-GOOGLE-AI | [当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-10T16%3A00%3A00Z&published-max=2023-02-11T16%3A00%3A00Z&max-results=50)一项、无下一页，已核为回顾；Pubs 最近 02-06 的年级题录、DeepMind 最近 02-16 页面均窗外。 | 受阻 | Atom 已收口；Pubs/DeepMind 无可用的日级目录，不据补检页推零。 |
| SRC-META-AI | [公开 Newsroom 精确 UTC 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-10T16%3A00%3A00Z&before=2023-02-11T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle)空；[FAIR 原回放](https://web.archive.org/web/20230211081559/https://research.facebook.com/publications/)核十张卡片，标签不支持落窗首发布。 | 受阻 | 后续动态分页与具名研究原发不由 Newsroom 或卷会日期替代。 |
| SRC-QWEN | [Tongyi 官方公开](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 04-11；官方 Qwen 模型开放路线也晚于本窗。 | 不适用 | 只限此 Qwen 路线，不外推 Alibaba 全部研究。 |
| SRC-DEEPSEEK | Research 当窗 CDX 空，[具名 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)晚于本窗。 | 受阻 | 当前入口和后发项目不能代同期题录。 |
| SRC-MOONSHOT | Kimi Platform Blog 同期 CDX 空，[现有官方帮助](https://www.kimi.com/en/help/new-user-guide/overview)仅为后发资料。 | 受阻 | 缺可裁同期公开的官方目录、初始日期或具名原件。 |
| SRC-TENCENT-HUNYUAN | 用户要求保持暂停，未访问。 | 受阻 | 仅用户明确解除后重开，不能作覆盖断言。 |
| SRC-ZAI | Research 同期 CDX 空，GLM-130B 仓直接查询限额，公共连接器返回迁移地址且原查询未取到记录。 | 受阻 | 不绕服务限制、不按空记录计；需要实际同期题录或具名原发。 |
| SRC-BYTEDANCE-SEED | [官方年度接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四个类型各第一页 `total=0/has_more=false`，独立查询。 | 已检查 | 仅当前年档回填；官方成立信息只精确到 2023 年，不能记不适用。 |
| SRC-BAIDU-ERNIE | [ERNIE 原仓当窗默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-02-10T16%3A00%3A00Z&until=2023-02-11T15%3A59%3A59Z&per_page=100) 匿名 403，官方授权连接器为 `[]`；技术 Blog 同期 CDX 空。 | 受阻 | 默认分支窗无条目不能代技术目录，亦不证明没有公开研究。 |
| SRC-XIAOMI-MIMO | [官方首代项目披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)为 2025-04。 | 不适用 | 限 MiMo 指定路线。 |
| SRC-MINIMAX | 中英文 Blog 同期 CDX 空，[公司披露](https://ir.minimax.io/corporate-information/company-profile)只确认窗前已经成立。 | 受阻 | 缺同期研究/产品论文目录，不把 API 零或后发条目当作无命中。 |
| SRC-ARXIV | [CDX、实际临近公告页头及 DataCite](../_sources/daily-20230212/DISCOVERY.md#周六-arxiv)，核定的旧榜/次榜均在窗外；北京窗对应 EST 周五 11:00 至周六 11:00，没有例行公告。 | 已检查 | 无具名非例行命中，不排除未发现的独立公开事件。 |

原始查询、时间边界与停点见[当日发现记录](../_sources/daily-20230212/DISCOVERY.md)。

## 3. 候选与判断

无。Google 回顾稿为本窗已查原发，但引用的模型训练与调参相关核心证据早有原件，不另列家族候选；窗外公告只作日期排除。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有确认的当窗采用命题，不写 Books。Google 博文的带时区发布时间与 Vizier/DP-FTRL 原件是两个事件日期，不把回顾当独立机制证据；无法核验的机构材料不参与候选、覆核或无遗漏判断。

## 5. 缺口与下一步

- 本窗终态保留项：Anthropic Research/News、Google Pubs/DeepMind、FAIR 后续列表、DeepSeek、Kimi、Z.ai、ERNIE、MiniMax 需要可读同期官方目录，或能独立核对当窗公开日期和版本的具名原件。只定点重开相应来源或材料；缺页和 403 不充零，隔离项不支持正面证据、Books 或无遗漏断言。Hunyuan 仅在用户解除暂停后重开。
- 将来若出现 arXiv 非例行公告线索，需该项原公告或可复核的日期原件，仅复查有关事件；不把无捕获当作无事件证明。

## 6. 复核

复核者：总协调（非本日报作者）

结论：通过

[日级独立复核回执](../_sources/daily-20230212/FINAL_INDEPENDENT.md)复核了两端实际 arXiv 榜和周末边界、Google Atom 回顾及既有原文、FAIR 十张卡片和四项具名排除，以及零 Books 写入与来源缺口的隔离。
