# 04-13 Daily：原榜日期边界与首批校准

## 原榜与日期边界

窗口为北京 2025-04-12 00:00 至 04-13 00:00，等于 UTC `2025-04-11T16:00Z` 至 `2025-04-12T16:00Z`（右开）。只用于将原件日期归档。[适用期官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)证成纽约周五/周六无常规公告，但单独不能证明实际无榜。

- [exact CS CDX 2025-04-11 15Z 至 04-14 03Z](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=202504111500&to=202504140300&output=json&fl=timestamp%2Coriginal%2Cstatuscode%2Cdigest%2Clength&filter=statuscode%3A200)在北京目标窗内返回 88 条，UTC 04-11 16:04:28 至 04-12 15:49:45，只有一个存档 digest `PYBY4G3ZBBGDXMCCL4BAFVLL4KMVWFYU`。CDX 只定位，实际原榜实取如下。
- 窗前 [04-11 15:49:16Z](https://web.archive.org/web/20250411154916id_/https://arxiv.org/list/cs/new)、窗中 [04-12 04:11:41Z](https://web.archive.org/web/20250412041141id_/https://arxiv.org/list/cs/new)、收窗后 [04-12 16:04:39Z](https://web.archive.org/web/20250412160439id_/https://arxiv.org/list/cs/new)，三次均取原始 HTML、2,078,465 bytes、SHA-256 `527106076a4448d50ccd633403052db6aca9cf547e5a981b639621e3de1ae0b0`。正文为 Friday, 11 April 2025，New 399/Cross 50/Replacement 257，首 New `2504.07099`。这些条目属于前一公告，不因 04-12 重放而入本窗。
- 日后 [04-14 02:03:00Z](https://web.archive.org/web/20250414020300id_/https://arxiv.org/list/cs/new)实页为 Monday, 14 April 2025，1,906,769 bytes、SHA-256 `1ccb44e7d822f9187d58a686662692cf30ba71418cdeb1a7d12b2469eac5dee3`，New 335/Cross 51/Replacement 261，首 New `2504.07969`。CDX 04-14 01:31:34Z 尚是旧 digest，下一记录 02:03:00Z 为新 digest；这是重放所能夹住的日期，不声称精确切榜时钟。
- 具名交叉：周五 New 第 2 项 [EnDive v1](https://arxiv.org/abs/2504.07100v1)的 [DataCite 原记录](https://api.datacite.org/dois/10.48550/arXiv.2504.07100)为 `arxiv.content/findable`，registered `2025-04-11T01:42:15.000Z`；周一 New 第 3 项 [ScreenSpot-Pro v1](https://arxiv.org/abs/2504.07981v1)同样 [官方登记](https://api.datacite.org/dois/10.48550/arXiv.2504.07981) `2025-04-14T01:41:19.000Z`。这里只交叉公告身份与上界；不从提交、登记、数据集已使用或站外线索推出全球首次公开，不开相邻日。
- 入口覆盖：聚合 CS 原榜统一承载 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的 New/Cross/Replacement；周末实际没有新增榜可按训练/推理/系统/多模态/Agent 主题筛选。两份宽榜合计 1,353 条仅用于日期边界与具名抽点，不逐条审，不用 Catchup。机构 release、站外预印或独立实质修订另看官文。

## 首批代表排除

实读题名与核心正文，日期以 HTML 的原字段转换为北京；日期进窗不意味着贡献通过。

| 官方原件 | 日期与排除理由 |
| --- | --- |
| [Next '25 Developer Keynote Recap](https://cloud.google.com/blog/topics/google-cloud-next/next25-developer-keynote-recap) | 现官页 `published_time=2025-04-11T18:08:57-0700` → 北京 04-12 09:08:57，不能冒精确首公开；[04-11 22:50:24Z 当窗原档](https://web.archive.org/web/20250411225024id_/https://cloud.google.com/blog/topics/google-cloud-next/next25-developer-keynote-recap) 234,529 bytes、SHA-256 `ac6c7bc9aac22d5f68311b9ba3a0d20e38bc51dde923263511d0501c6ba74c20`，已先于现字段时刻公开，归属日相同。实档 ADK、A2A、Firebase Studio 等演示不改变 SDK、协议或模型机制；回顾型排除。 |
| [9 business leaders on what's possible with Google AI](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/business-leaders-building-with-ai/) | 原 JSON-LD `2025-04-11T20:00:00+00:00` → 北京 04-12 04:00。案例说明已有产品如何在零售、金融等业务采用，不报告可比较系统机制或新模型；作为应用型排除。 |
| [6 highlights from Google Cloud Next 25](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-25-recap/) | 原 JSON-LD `2025-04-11T16:00:00+00:00` 正在北京窗口左界；Ironwood、Hypercomputer、Vertex 多媒体是已经公开的发布汇总，不建立新能力日期。 |
| [229 things we announced at Google Cloud Next '25](https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2025-wrap-up) | [04-11 22:07:59Z 原档](https://web.archive.org/web/20250411220759id_/https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2025-wrap-up) 490,446 bytes、SHA-256 `51339136cad03f960a8e7a2c78b3f7982cffffb2eb625a94c09c7286d7659d3c`，早于现页 `published_time=2025-04-11T21:44:29-0700`，二者均落北京 04-12。以历史正文实读 ADK/A2A、Vertex 与相关基础设施归并段，不把整个大会公告表当新材料。该档没有现页末尾 #230 的 Cloud Run GPU GA；[04-12 04:38:57Z](https://web.archive.org/web/20250412043857id_/https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2025-wrap-up) 与[北京收窗之后 04-13 08:32:44Z](https://web.archive.org/web/20250413083244id_/https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2025-wrap-up)的实页也没有。后补没有绑定当窗日期，另有 [06-02 产品 GA 原文](https://cloud.google.com/blog/products/serverless/cloud-run-gpus-are-now-generally-available)；不以现页倒填 04-12 发布。 |

**按需 A2A：** [Google Developers Blog 原首宣](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)及 [公开规范源](https://github.com/a2aproject/A2A)。Cloud Next 回顾使同族需要定点核对；[同实体既有归属](../../10/README.md#3-候选与判断)为北京 04-09。上述回顾没有可固定的新版本、任务或权限契约差额。只按这组原件停止，不顺带跑所有框架 release。

## 首批独立校准交接

未确认正候选。请独立核窗口两个边界、周五正文是否跨窗延续、周一确实换榜、具名 DataCite 日期区别；机构代表排除用 Developer Keynote Recap 与 Business Leaders 两条，前者有当窗实档，后者有原字段；Wrap-up 的现版 GA 补段须与三个无该段的历史实档分开。此为首批校准，不签其余机构、不签整日。

## 日级作者停点

[每个每日来源和本次触发 A2A 的实际切片](SOURCES.md)均有具体处理范围，尚无通过日期与贡献筛选的候选。剩下是独立核实际边界、确认没有共同误排，并验收 Google Publications 日级、Meta FAIR 日级、智谱/百度/MiniMax 旧技术入口等缺片是否已妥当隔离。不要为凑数回审窗外榜单或将周末日程、宽表、索引空响应当整日零命中；现阶段仍进行中。
