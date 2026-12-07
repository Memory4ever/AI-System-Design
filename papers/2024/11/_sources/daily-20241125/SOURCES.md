# 2024-11-25 Daily：原始来源定位与筛选

仅核查北京时间 2024-11-24 自然日。技术主题限定为模型能力与架构、学习与后训练、多模态/生成/VLA、训练与推理系统、模型平台和 Agent；遇到明示窗外条目只核日期，不为本日读全文或评分。AI for Science 暂缓。

## arXiv

[2024 版官方日程原文](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)把周五、周六美东列为无公告；当年 11 月列出的延后假日为 11-28，不在此处。北京窗口 `[2024-11-24T00:00:00+08:00, 2024-11-25T00:00:00+08:00)` 即 `[2024-11-23T16:00:00Z, 2024-11-24T16:00:00Z)`，相当于美东 EST 周六 11:00 到周日 11:00。

| 官方 CS new 存档 | 核到的原始页眉 | 日程所对应的北京时间 |
| --- | --- | --- |
| [20241122025103](https://web.archive.org/web/20241122025103id_/https://arxiv.org/list/cs/new) | Showing new listings for Friday, 22 November 2024 | 美东 11-21 20:00（EST）→ 11-22 09:00（+08） |
| [20241125023439](https://web.archive.org/web/20241125023439id_/https://arxiv.org/list/cs/new) | Showing new listings for Monday, 25 November 2024 | 美东 11-24 20:00（EST）→ 11-25 09:00（+08） |

两行时刻均为日程换算，不是对每项实际公开时刻的测量；归档抓取时刻也不作为发刊时间。周日美东的例行公告落在次日北京。该日程同样覆盖拟调研的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 主线主题的例行公告，故不构造分类提交队列，也不进入相邻批次标题、摘要或替换列表。

[DataCite 查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-11-23T16%3A00%3A00Z%20TO%202024-11-24T16%3A00%3A00Z%5D&page%5Bsize%5D=10) 通用 GET 参数为 `client-id=arxiv.content`、`query=registered:[2024-11-23T16:00:00Z TO 2024-11-24T16:00:00Z]`、`page[size]=10`，成功响应 `meta.total=0`、`meta.totalPages=0`、`data=[]`。查询边界含右端且为空，故无需剔除严格落在上界的一项。仅作本窗没有观察到 DOI 登记的旁证，不代表所有异常发布时间均已证明或完整覆盖替换事件。

## Seed

从[官方论文目录](https://seed.bytedance.com/en/public_papers)和[博客](https://seed.bytedance.com/en/research)核对[原始目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)。请求参数 `publish_year=2024&count=20&order_desc=true`，`article_type=1` 为论文，`2` 为博客；`PublishDate` 为 Unix 毫秒，先转北京时间，再判断日期。

- `x-tt-locale: US`：论文第 0 页 `total=52`、19 个可见记录、`next_page_token=20`；其相邻时间 `2024-11-19T16:00Z` 与 `2024-11-25T16:00Z` 转为北京时间 11-20、11-26，对应 [DSTC](https://seed.bytedance.com/en/public_papers/dstc-direct-preference-learning-with-only-self-generated-tests-and-code-to-improve-code-lms) 与 [DiG](https://seed.bytedance.com/en/public_papers/dig-scalable-and-efficient-diffusion-models-with-gated-linear-attention) 目录标签。已越过窗口；页 20 可见记录均从 UTC 10-01 向更早，不续到页 40。同一目录上的记录只证目录日期，不在本日认作作者最早公开。
- 同一英文头的博客第 0 页 `total=31`、2 个可见记录，分别是 `2024-12-11T16:00Z` 和 `2024-10-10T16:00Z`。页 20 无返回记录且 `has_more=false`。总数与可见记录并不等同。
- `x-tt-locale: CN` 或 `zh-CN`：博客第 0 页 `total=43`，只见 `2024-12-11T16:00Z` 和 `2024-10-11T10:04Z` 两行；论文第 0 页 `total=52`、`has_more=true`，无可读论文行。核对[中文入口](https://seed.bytedance.com/zh/public_papers)与团队原始发布，不能将这个返回记为中文论文零命中。

## 代表性边界排除

| 事件或入口 | 本日判断 |
| --- | --- |
| OpenAI RSS | 读取 1,434 个 feed 项的日期字段用于窗口切片。可见近邻 11-21 18:30+08 与 12-04 18:00+08；窗口没有 feed 项，不计近邻为初筛材料。 |
| [Anthropic MCP](https://www.anthropic.com/news/model-context-protocol) | 官方可见发布日期 11-25；明显窗外，不在本日评估协议贡献。邻近 [11-22 News 原件](https://web.archive.org/web/20241122192428id_/https://www.anthropic.com/news) 含 `publishedOn=2024-11-22T13:00:00.000Z`，换算亦为 11-22。 |
| [Qwen QwQ](https://qwenlm.github.io/blog/qwq-32b-preview/) | 官方 feed 为 11-28 00:00:03+08；前侧最近条目 11-15 00:00:03+08，不能拿发现日期移窗。 |
| Google Research 11-25 Blog 条目 | 年度原始目录在 11-21 与 11-25 之间无 11-24 条目。11-25 日期属目录所述的新博客事件，不据此改其论文的首公开，也不触及另行暂停的材料。 |
| 百度千帆 11-25 SDK 事件 | [官方变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的正确 2024 年 11 月小节，11-22、11-25、11-26 三行围住窗口；SDK 支持日期不是模型发布日。 |

官方日期列表优先；辅助查漏仅用日期和固定机构域（前后邻近日期加模型、训练、推理、Agent 等主线词）。只查看首批结果的原始线索，不从索引返回时间反推首发。GitHub 组织/commit API 在相关尝试中返回 HTTP 403；仍以可见官方仓库、Release 或公告为准，未将 API 失败记录为无命中。
