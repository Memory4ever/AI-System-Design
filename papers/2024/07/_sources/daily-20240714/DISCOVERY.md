# 2024-07-14 Daily：来源停点与筛选记录

实际证据窗是北京时间 2024-07-13，等价于 UTC `[2024-07-12T16:00:00Z, 2024-07-13T16:00:00Z)`。执行时间和结果见[日报](../../14/README.md)。只检查每日源与由实际公开事件线索引出的按需入口，不扫每周源；AI for Science、暂停的腾讯混元整源及不可分材料、指定 OpenReview 单项均不纳入发现。

## arXiv 原榜与公告日界

- [2024 年适用公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)：当窗包含美东周五 20:00（北京时间周六 08:00），但周五无常规发布；上一公告为美东 07-11 20:00（北京 07-12 08:00），下一次为美东 07-14 20:00（北京 07-15 08:00）。规则明确把新稿、替换、撤回和交叉列入公告流程，不能用提交时间推批次。
- [CS 原站的精确 UTC 窗 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240712160000&to=20240713155959&filter=statuscode%3A200&output=json)返回 100 条记录，摘要均为 `FA2ALHVCMQ5U2R3J47MGE3YKMOVCVXWM`，首末返回记录为 `20240712160628` / `20240713150830`。打开[窗内 00:05:11Z 回放](https://web.archive.org/web/20240713000511id_/https://arxiv.org/list/cs/new)，其 New（374）、Cross（41）、Replacement（294）全部属于 `Friday, 12 July 2024`，与[前批原榜](https://web.archive.org/web/20240712015921id_/https://arxiv.org/list/cs/new)一致。三项数字是前批原榜的条目统计，不是本窗候选池。
- [对照 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240712&to=20240715&filter=statuscode%3A200&output=json)中，07-14 `07:25:12Z` 的不同摘要 `U3FP56UAPBZSWQPHQUGD4Q77YXKBAX23` [回放正文](https://web.archive.org/web/20240714072512id_/https://arxiv.org/list/cs/new)标题是 `arXiv reCAPTCHA`，不是公告。紧邻的 [07:32:01Z](https://web.archive.org/web/20240714073201id_/https://arxiv.org/list/cs/new)仍是 Fri 12 三段；[07-15 原榜](https://web.archive.org/web/20240715013713id_/https://arxiv.org/list/cs/new)才显示 `Monday, 15 July 2024`（324/47/255）。检索止于前后批次及精确窗，不把临近日宽榜展开为筛选任务。
- [DataCite 原始登记方查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-12T16%3A00%3A00Z+TO+2024-07-13T15%3A59%3A59Z%5D&page%5Bsize%5D=1)返回 `{"total":0,"totalPages":0,"page":1}`（`meta`）；一次超时后用同端点同语义 URL 返回原件。它只是新标识符登记旁证，不证明该窗没有任何版本变化或作者另发。
- 这个检查面覆盖 CS 的 Daily 主线切片：语言/模型训练（CL、LG、AI），推理并行和系统（DC、AR、PL、OS、PF），多模态与机器人（CV、RO），检索及 Agent（IR、MA）。原榜日界没有窗内常规批次，不人为扩大到别日或其他不相关分类；不是以无关键词命中判零。

## 机构源与停止位置

辅助结果仅用于定位官方原文。按源定点组合 `after:2024-07-11 before:2024-07-16` 或 `2024-07-13 / July 13, 2024 / 2024年7月13日` 与语言模型、训练、推理、长上下文、多模态、评估或 Agent，停止在邻界和具名线索；没有把搜索摘要日期当成原始发布日期。历史目录近窗 CDX 精确路径用 `from=20240711&to=20240715&filter=statuscode:200`，按下表记录有无可用文本及局限，不声称该 CDX 检索穷尽其他域名或改版路径。

| 切片 | 记录与停止位置 |
| --- | --- |
| OpenAI、Qwen | 两 RSS 原始发布时间经时区转为北京时间。OpenAI 窗前 `Wed, 10 Jul 2024 06:30:00 GMT`、窗后 `[17 Jul 10:00 GMT]`；Qwen 两侧为 `Fri, 07 Jun 2024 00:00:00 +0800`、`Thu, 08 Aug 2024 00:00:00 +0800`。在第一条窗后日期停止，0 条只是各自订阅面。 |
| Anthropic | [原 Research 近窗快照](https://web.archive.org/web/20240713183538id_/https://www.anthropic.com/research)在 UTC 07-13 `18:35:38`，已是北京时间次日；原始页面可回放到 Research 正文开头，但未从回放中取得可闭合本窗的条目切片。官方域模型、训练、评估、Agent 窄查的具名排除：[第三方评估资助](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)为 07-01 的资助公告，[Circuits Updates – July 2024](https://www.anthropic.com/research/circuits-updates-july-2024)为 07-31；不因同月或搜索返回而纳入。 |
| Google、Meta | Google Research July Blog 直接夹到 07-09 → 07-16；[Google Publications 快照](https://web.archive.org/web/20240714040838id_/https://research.google/pubs/)可读到目录页，但未给能闭合目标日的论文首公开切片。DeepMind Publications 精确路径近窗 CDX 未返回，现存 News p9 的 [ICML 活动文](https://deepmind.google/blog/google-deepmind-at-icml-2024/) 07-19、[Gemma Scope](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/) 07-31，均非本窗。Meta Blog p9 从 06-20 到下一条 07-23（Llama 3.1）；Research Publications 路径近窗 CDX 未返回，不由博客断言论文面为空。 |
| DeepSeek、Moonshot | DeepSeek API 标签 `date-2024-06-28` 后到 `date-2024-07-24`，具名项目见日报 §2；Kimi changelog `2024年7月10日` 后到 `2024年7月31日`，交叉作者组织检查长上下文/缓存。已有缓存版本或下一次更新未迁入本窗。 |
| Z.ai、MiniMax | Z.ai 现存 Research 返回新目录、开发者 release notes 为现阶段模型，2024-07-05 CodeGeeX4 论坛发行由[作者 07-10 回顾](https://www.zhipuai.cn/en/news/108)确定，非本窗。MiniMax 中文 News p9 返回 5 条，底端 `2024-10-23T09:11:47.380Z`；中文迁入的“30 亿次交互”字段为 `2024-10-30T06:21:19.452Z`，但[英文官方页](https://www.minimax.io/news/3-billion-interactions)标 08-31，不用迁入日期代替原事件。MiniMax 英 Blog、Z.ai 研究目录的上述 CDX 窗无可用记录；不将现存网站内容当成 2024 年 7 月全集。 |
| Seed | 2024 年 Paper 和 Blog 以 `publish_year=2024, count=20, order_desc=true`，按 `next_page_token` 分别核 US/CN 两个 `x-tt-locale` 至 `has_more=false`。返回条目的 `ArticleMeta.PublishDate` 从 Unix 毫秒换算北京时间；Paper 返回的 07-10 Seed-ASR、LLaVA-NeXT-Interleave、IDA-VLM 只作目录邻界，不以该字段判断其论文首公开。官方[方舟台账](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)相邻 07-11 退役预告与 07-15 嵌入版本，后者不提前报道。详见下表。 |
| ERNIE、MiMo | 千帆日志 **2024 年 7 月** 段先到 07-12 SDK 才新增调用一项已有预览端点与 `run_status` 字段，再到 07-15 增加 Java SDK 支持和 TPM 配额参数，不把 SDK 支持写成模型结构发布。官方项目及技术博客无本窗具名机制线索。MiMo 仓库和小米财报第 3 页标 2025 年 4 月首个 MiMo 开源推理模型，按该系列暂不适用。 |

| Seed 队列 | 页标：实际返回条目数（末页 `has_more=false`） | 声明总数 |
| --- | --- | ---: |
| Paper US | `0:19 → 20:18 → 40:10` | 52 |
| Paper CN | `0:0 → 20:0 → 40:0` | 52 |
| Blog US | `0:2 → 20:0` | 31 |
| Blog CN | `0:2 → 20:0 → 40:0` | 43 |

## 按需：USENIX 当窗演讲与原发布分离

- [OSDI](https://www.usenix.org/conference/osdi24/technical-sessions)与 [ATC](https://www.usenix.org/conference/atc24/technical-sessions)在 Santa Clara（PDT, UTC−7）举行。07-12 当地 09:00 之后进入本窗；OSDI 15:40–17:20 的 `ML Scheduling` 对应北京时间 07-13 06:40–08:20。按议程先定点查模型资源主题，而非逐项扫描会议：OSDI `Analysis of Correctness` 下的 Performance Interfaces、`ML Scheduling` 的 dLoRA / Parrot / USHER / Fairness in Serving LLMs / MonoNN；ATC `Storage 2` 的 StreamCache / SmartANNS 与 `Hardware` 的 Centimani。
- 两正文明示作者论文、全文集已自当地 07-10 向所有人开放。即使只有当地日期而无具体时点，也只可能落在北京时间 07-10/07-11，不可能是 07-13。排除的是本窗的**重复演讲线索**，并非称这些设计没有贡献，也不假定所有对应历史归属日均已入选。官方会后页面说明视频在会后数周内发布；当前页的资料按钮不提供本窗独立发布时间。ATC 挂出的两项勘误仅涉及普通网络论文的作者机构与另一篇 Rust-for-Linux 的驱动名称/致谢，未向当窗模型、训练或推理系统论文提供新事件。
- [ICML 2024 官方日期表](https://icml.cc/Conferences/2024/Dates)：07-12 10:00 UTC 是 workshop 日程确定，海报元数据截止为 07-13 21:59 UTC，两者均不在本窗，也不是公开正文。正会从 07-21 开始。停止在日期表，不扩扫 OpenReview 的会议投审；暂停单项保持不访问。

本窗候选：0；没有在报告或 Books 采用外部保留内容。后续只按日报 §5 取得新原件后定点重开。
