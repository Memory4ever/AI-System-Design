# Daily Research — 2023-02-13

**规范：** V3
**窗口：** 2023-02-12 ～ 2023-02-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:41:34+08:00

## 1. 结论

没有确认落窗且达项目贡献门槛的候选。北京时间 02-12 截止于美东周日 11:00，不含周日晚的例行公告；非作者实取两份临近原榜确认边界，精确 CDX 与 DataCite 各自返回零项，仅作补证。OpenAI News RSS、Google Blog Atom、Meta Newsroom 各自已按当窗检查，不代表研究机构全历史目录。日级独立复核通过，未作 Books 改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实查 1,492 项，时区裁窗后为 0；仅此可见历史发布切片。 | 已检查 | Research 的同期 CDX 检索失败，不能将 RSS 等同完整研究目录。 |
| SRC-ANTHROPIC | [03-09 最近可读 Research](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research)与[03-14 Claude 原发](https://www.anthropic.com/news/introducing-claude)核为窗外。 | 受阻 | 无当窗可读研究目录或具名窗内稿。 |
| SRC-GOOGLE-AI | [Google Blog 精确 Atom 窗](https://blog.research.google/feeds/posts/default?published-min=2023-02-11T16%3A00%3A00Z&published-max=2023-02-12T16%3A00%3A00Z&max-results=50) 0 项无下一页；Google Pubs/DeepMind 最近实物分别在 02-06、02-16。 | 受阻 | Blog 已查；Google Pubs 仅年级题录，DeepMind 无本日目录，均不记零。 |
| SRC-META-AI | [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-11T16%3A00%3A00Z&before=2023-02-12T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle)为 0；[本窗 FAIR Publications 回放](https://web.archive.org/web/20230212090042/https://research.facebook.com/publications/)首十卡，日期标签未见 02-12。 | 受阻 | FAIR 动态后续分页与逐篇首发不能由首屏或 Newsroom 补足。 |
| SRC-QWEN | [Alibaba Cloud 公开 Tongyi](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11，具名 Qwen 开放路线亦窗外。 | 不适用 | 不外推集团其它 AI 项目。 |
| SRC-DEEPSEEK | Research 同窗 CDX 失败，[DeepSeek-Coder 官方公开路线](https://github.com/deepseek-ai/DeepSeek-Coder)晚于时段。 | 受阻 | 需同期目录/具名原件，后发技术不能代当年。 |
| SRC-MOONSHOT | Kimi Blog 同窗 CDX 未取到内容，[当前官方网站帮助入口](https://www.kimi.com/en/help/new-user-guide/overview)不证同期。 | 受阻 | 缺正式历史入口日级佐证。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问。 | 受阻 | 只在明确解除时重开。 |
| SRC-ZAI | [GLM-130B 当窗提交 API](https://api.github.com/repos/zai-org/GLM-130B/commits?since=2023-02-11T16%3A00%3A00Z&until=2023-02-12T15%3A59%3A59Z&per_page=100) 403 限额，Research 同期 CDX 失败。 | 受阻 | 缺实际同期题录，不规避访问限制。 |
| SRC-BYTEDANCE-SEED | [年度官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四个文章类型各一页均 `total=0 / has_more=false`。 | 已检查 | 只限当前年档回填，不代表历史全部来源。 |
| SRC-BAIDU-ERNIE | [原仓默认分支当窗 API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-02-11T16%3A00%3A00Z&until=2023-02-12T15%3A59%3A59Z&per_page=100) 403，ERNIE Blog 未取到当窗目录。 | 受阻 | 缺同期研究原件，访问失败不等于没有发布。 |
| SRC-XIAOMI-MIMO | [官方项目首代披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)确认首个开源推理语言模型 MiMo 发布于 2025-04。 | 不适用 | 只限具名 MiMo 项目。 |
| SRC-MINIMAX | 中英技术 Blog 同窗 CDX 未取到；[公司公开沿革](https://ir.minimax.io/corporate-information/company-profile)仅确认窗前已存在。 | 受阻 | 缺同期可读研究目录或具名原发。 |
| SRC-ARXIV | [边界回放与登记查询](../_sources/daily-20230213/DISCOVERY.md#arxiv-公告边界)：精确 CS CDX 经非作者复取为 HTTP 200 `[]`，两份实际临近榜均为 HTTP 200，页头为 02-10/02-13（#440/#443）；DataCite 零项。 | 已检查 | 只支持例行公告边界与可读切片；个别非例行事件仍须具名日期证据。 |

入口、范围和失败类型见[发现记录](../_sources/daily-20230213/DISCOVERY.md)。

## 3. 候选与判断

无。窗外旧榜只作日期排除；未发现当窗口的正式研究候选，不给访问失败来源评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有新命题进入 Books。来源切片和日程只支持用途限定的日期排除，不能作为未取得候选内容的正面证据。

## 5. 缺口与下一步

- 本窗终态保留项：OpenAI Research、Anthropic、Google Pubs/DeepMind、FAIR 后续分页、DeepSeek、Kimi、Z.ai、ERNIE 与 MiniMax 的同期研究目录不全。需可核本日公开日期和版本的机构原始目录、对应技术正文或具名作者发布，才定点重开；TLS、403 或缺页不充零，隔离项不支持正面证据、Books 或无遗漏断言。Hunyuan 仅在用户解除暂停后重开。
- 如有具名非例行 arXiv 事件，只重开精确版本与日期核验，不用现有空登记或旧回放替证。

## 6. 复核

复核者：主线程（非本日报作者）

结论：通过

[日级独立复核回执](../_sources/daily-20230213/FINAL_INDEPENDENT.md)核实际前后公告榜与日期边界，复取精确 CS CDX，并核登记、机构切片、具名排除、终态缺口及零 Books 写入。
