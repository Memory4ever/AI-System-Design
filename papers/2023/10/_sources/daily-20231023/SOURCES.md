# 2023-10-23 日报来源记录

本日作者按同一执行合同处理北京时间 2023-10-22，UTC `[2023-10-21T16:00:00Z, 2023-10-22T16:00:00Z)`。不领邻日，不使用 Catchup，不扫 Weekly，不访问暂停源。

## arXiv 同期正文

[历史日历原件](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)表列美东周日晚 20:00。用 `America/New_York`（当时 EDT, UTC−04:00）换算是 UTC 10-23 00:00，即北京 10-23 08:00，超出本窗。日历仅界定计划；以下是实际 Wayback 回放的正文，不把捕获时刻当发布钟。

| UTC 捕获 | 页内三组日期与位置 |
| --- | --- |
| [10-22 00:03:34](https://web.archive.org/web/20231022000334id_/https://arxiv.org/list/cs/new) | Fri, 20 Oct 23；New 1–334、Cross 335–382、Replacement 383–638 |
| [10-22 11:32:47](https://web.archive.org/web/20231022113247id_/https://arxiv.org/list/cs/new) | HTTP 200，文档标题 `Computer Science authors/titles "new"`，三组均 Fri, 20 Oct 23。New 1–334（2310.12155→2310.12982）；Cross 335–382（2305.04934→2310.12964）；Replacement 383–638（1604.03049→2310.12142） |
| [10-22 16:02:37](https://web.archive.org/web/20231022160237id_/https://arxiv.org/list/cs/new) | 同一 Fri 日及三段边界，此次已在北京时间 10-23（出窗 2:37） |
| [10-23 01:35:49](https://web.archive.org/web/20231023013549id_/https://arxiv.org/list/cs/new) 与 [15:33:42](https://web.archive.org/web/20231023153342id_/https://arxiv.org/list/cs/new) | Mon, 23 Oct 23；New 1–328、Cross 329–372、Replacement 373–608，两个时点同榜 |
| [10-24 04:58:13](https://web.archive.org/web/20231024045813id_/https://arxiv.org/list/cs/new) | Tue, 24 Oct 23；New 1–723、Cross 724–795、Replacement 796–1324；不把这是某日期的混合批当作获证事实 |

按三类标题确认没有本窗常规公告面：不把周五 638 条或周一 608 条发给周日的主题筛选，也不以 arXiv 投递日、今日 Atom 或单篇注册日期覆写实际列表日期。注册 CS 主题及补充分类均按此例行公告时钟；查到某分类异常发布记录或窗内固定版原件时只开该切片。

## 机构实取与停止范围

- [OpenAI RSS](https://openai.com/news/rss.xml)解析全部 1,481 个 `pubDate`。最近窗前 10-19 07:00 UTC DALL·E 3，窗后 10-25 07:00 UTC Frontier Model Forum；无窗内条。Anthropic 的 [10-20](https://web.archive.org/web/20231020121307id_/https://www.anthropic.com/research) 和 [10-23](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research) 回放实际读到同一个 10-17 首条研究卡，另有固定旧特色卡，不把特色卡排序认成发布日期。
- DeepMind 书目 p8 不含该月日期项，p9 有 10-26、10-20、10-18 等。Google Research [十月博客](https://research.google/blog/2023/10/)按该月全页相邻 10-20 / 10-25；另查现行 [2023 Pubs](https://research.google/pubs/?category=2023)，现有筛选不是日期精度的同期目录。未把 10-20 的系统文章、10-18 的社会技术条目任意改作周日。
- Meta Blog p13–15 与 Research 实取；另对原站按日期字面加 model/training/benchmark/FAIR 和模型表示语义定点搜索，得到 [DinoSR 正式卡片](https://ai.meta.com/research/publications/dinosr-self-distillation-and-online-clustering-for-self-supervised-speech-representation-learning/)。当前卡链接的 17 页机构 PDF 已取得，首页明示 NeurIPS 2023，非有独立 10-22 版本钟的附件；与固定五月 [v1](https://arxiv.org/pdf/2305.10005v1) 同读 §§3.2–3.3 及表 1，DinoSR 第 5 层 ABX 均分均为 3.59，教师聚类/学生离散目标已在五月正文。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2305.10005)登记 `2023-05-18T01:01:02.000Z` 且 Available 指五月；这和版史及五月固定正文一起反驳首次，但不排除未留存的 10-22 额外公开事件。
- 仓库实际用网页 `commitsRefRoute.commitGroups` 结构化数据，`since=2023-10-21T16:00:00Z&until=2023-10-22T16:00:00Z`，逐条再截成半开区间并查无后页。Qwen/Qwen-VL/Qwen-Audio 为 1/0/0；DeepSeek-Coder/DeepSeek-LLM、MoonshotAI-Cookbook master、ChatGLM2/3 与 CogVLM、ERNIE develop 与 release/v1.5 均空。仅这些分支可见历史，不是组织所有公开事件。
- Qwen 的 [GitHub Archive 00Z](https://data.gharchive.org/2023-10-22-0.json.gz) 三条带此仓的事件：`32746502139` review 于 00:30:21Z，`32746502837` closed/merged PR 507 于 00:30:27Z，`32746502892` 同秒 push 到 `10c3ceee394449f7db87eb09e5a4c10c7ace0990`。该 [合并补丁](https://github.com/QwenLM/Qwen/commit/10c3ceee394449f7db87eb09e5a4c10c7ace0990.patch)只新增 `model.print_trainable_parameters()`。补丁内作者钟是 10-20 17:38:47 +08:00；用已记录的公开事件判合并日，不用作者钟补首发。HF 用官方每仓 `/api/models/Qwen/<repo>/commits/main`，7B/7B-Chat/7B-Chat-Int8/14B/14B-Chat/14B-Chat-Int4/14B-Chat-Int8/VL/VL-Chat 各 30/36/18/30/34/36/18/33/58 条；最后一仓 50+8，其余无下一页；日期窗均 0。
- Seed [官方题录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)使用 `x-tt-locale: US`；`total=11,has_more=false`。最邻日期字段转北京为 10-20 SALMONN 与 11-18 Make Pixels Dance。它们是回填目录的日期证据，不由它决定论文或制品首次公开钟。
- MiniMax 的英、中文博客、Agent Blog 与官方仓均实取；[公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=204)在 2023 给出 5 月、6 月、9 月、11 月节点，不含可枚举的早期 Research 账，不以里程碑缺项代无发布。DeepSeek 11-07 的旧官网为定点佐证、不是 10-22 原件；Kimi、Z.ai、ERNIE 同期目录也未恢复。各缺口的可接受恢复来源见 [日报 §2](../../23/README.md#2-来源覆盖)。
