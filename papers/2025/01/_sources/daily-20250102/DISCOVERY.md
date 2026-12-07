# 2025-01-02 Daily：发现与排除依据

检查日期：2026-12-02，约 09:26～09:35（北京时间）。本窗：2025-01-01（北京时间）。只处理每日来源与实际触发入口；不从历史 Weekly 反推。

## arXiv：公告暂停与元数据并不矛盾

- [arXiv 当期 availability.md](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，GitHub [commit 元数据](https://api.github.com/repos/arXiv/arxiv-docs/commits/20e652c581c6248077c25b80bcc54fadbb30c09b)时间 2024-08-28T19:27:47Z。日程采用美东时间；当时的 2024 假期条目包含周二 12 月 31 日，而 2025 假期条目另包含周三 1 月 1 日。前者取消的常规 20:00 EST 批次对应本窗 09:00 BJT；后者对应 1 月 2 日 BJT，不用于证明 1 月 1 日本窗。官方规则同一批次处理新稿、替换、撤回、交叉列表及 journal reference 更新（最后一种不进入 mailing）。这是本窗没有常规分类批次的正面依据，非由历史列表空或不存在推断。
- 日程统一作用于模型体系（`cs.CL`/`cs.LG`/`cs.AI`）、训练推理/GPU/编译/调度（`cs.DC`/`cs.AR`/`cs.PL`/`cs.OS`/`cs.PF`）、多模态/生成/World Model/VLA（`cs.CV`/`cs.RO`）以及检索/Agent（`cs.IR`/`cs.MA`）。无本窗正常批次，不从提交或当前月份清单造一批逐项筛选材料；已知可能线索按身份定点核对。
- DataCite `prefix=10.48550`，`query=registered:[2024-12-31T16:00:00Z TO 2025-01-01T15:59:59.999Z]`，`page[size]=5`，[查询](https://api.datacite.org/dois?prefix=10.48550&query=registered%3A%5B2024-12-31T16%3A00%3A00Z%20TO%202025-01-01T15%3A59%3A59.999Z%5D&page%5Bsize%5D=5) 返回 `meta.total=0`。独立读回 [2501.00001](https://api.datacite.org/dois/10.48550/arXiv.2501.00001) 为 `findable` 且 `registered=2025-01-03T03:25:25.000Z`。范围查询是可索引 DOI 登记的辅助交叉检查，既不覆盖版本修订，也不单独证明本窗无公告。
- [OAI-PMH 查询](https://arxiv.org/oai2?verb=ListRecords&from=2025-01-01&until=2025-01-01&metadataPrefix=arXivRaw&set=cs) 返回 6 条 `datestamp=2025-01-01`（UTC 日期查询），无 `resumptionToken`，单页停止。[官方字段说明](https://info.arxiv.org/help/oa/index.html)指出 `datestamp` 是元数据记录最后更改，不是提交或公开日期。原始 6 身份的时间/范围见下；不将该集合当作本日历史发布全集。

| OAI 标识尾部 | 原始版本/理由 | 本窗处置 |
| --- | --- | --- |
| 2306.07008 | Quantum Phase Estimation by Compressed Sensing，v5 提交 2024-12-23；量子测量，不是本项目模型或计算运行时 | 标题明确范围外；不追该版公告日期 |
| 2309.01261 | Worst-Case Input Generation for Concurrent Programs under Non-Monotone Resource Metrics，v4 提交 2024-12-21；通用并发程序资源分析 | 标题明确范围外；不追该版公告日期 |
| 2406.09769 | Approximate Contraction of Arbitrary Tensor Networks with a Flexible and Efficient Density Matrix Algorithm，v3 提交 2024-12-22，分类 `quant-ph cs.NA math.NA`；量子张量网络收缩，不是大模型张量并行/编译执行 | 范围外；不追该版公告日期 |
| 2406.19914 | Yet another best approximation isotropic elasticity tensor in plane strain，v1 提交 2024-06-28；弹性张量近似 | 标题明确范围外；不追公告日期 |
| [2412.20756v1](https://arxiv.org/abs/2412.20756v1) | OAI 的唯一 v1 提交 Mon, 30 Dec 2024 07:01:34 GMT；按当期日程最早 12-31 09:00 BJT；[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2412.20756) 为 `arxiv.content`/`findable`，登记 2024-12-31T03:46:47.000Z，最晚 12-31 11:46 BJT | arXiv v1 窗外；不以 OAI Jan1 迁移日期 |
| [2412.20964](https://arxiv.org/abs/2412.20964) | OAI 与 arXiv Submission History 一致：唯一 v1 提交 Mon, 30 Dec 2024 14:09:15 GMT；按当期日程最早 12-31 09:00 BJT；[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2412.20964) 为 `arxiv.content`/`findable`，登记 2024-12-31T03:52:00.000Z，最晚 12-31 11:52 BJT | arXiv v1 窗外；不以 OAI Jan1 迁移日期 |

有限补检 [SciRate 一页](https://scirate.com/?date=2025-01-01&page=4&range=3)把 [2412.21123v3](https://arxiv.org/abs/2412.21123v3)展示在 2024-12-31，不能判版本事件：官方 Submission History 给的是 v3 2025-12-16 提交，不能在 2025-01-01 公开；v1 2024-12-30 17:52:02 UTC 提交，官方日程最早 12-31 09:00 BJT，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2412.21123)由 `arxiv.content` 登记为 `findable`，`registered=2024-12-31T03:55:59.000Z`，两界同为 12-31 BJT。只核日期分歧，不采用其技术主张，也不遍历该辅助站的其它页。

## 机构：本窗可见的停止点

边界补检用 2024-12-28 至 2025-01-05 附近和明示日期词，按官方域名找回原件，主题限定语言/多模态模型、Agent、训练、推理、平台与评价。搜索索引有大量不守历史日期限制的结果，只用来定位，不作零命中证据。以下为可复查的官方入口或直接字段检查：

| 来源 | 请求、停止范围及日级依据 |
| --- | --- |
| OpenAI | [Research Index](https://openai.com/research/index/)最新可见页未及本窗，转 [官方 RSS](https://openai.com/news/rss.xml)，解析全部 1434 个 `item/pubDate`，从 2015-12-11 至 2026-12-01 UTC。前后新闻为公司结构（12-27T00:00:00Z）及董事任命（01-14T09:00:00Z）；Deliberative Alignment（12-20T10:00:00Z）也早于本窗。未把全 RSS 条数当日级命中。 |
| Anthropic | [Research 官方 HTML](https://www.anthropic.com/research)中按 `slug.current / articleType / publishedOn` 提取 107 处、归并为 63 个日期元组，在 2024-12-01 至 2025-02-20 的可提取区间只有 [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)（12-19）和 [Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index)（02-10）。News 页尝试 `?page=12…15` 未把可见新闻页推进到窗，本稿不以该尝试扩充覆盖。 |
| Google | [DeepMind News p8](https://deepmind.google/blog/page/8/)可见月序 April 2025 → February 2025 → December 2024 → September 2024，未见 Jan 2025 卡；[Research Blog 2024 首屏](https://research.google/blog/2024/)日期最新 12-20，[2025 的 ?page=9](https://research.google/blog/2025/?page=9)页面禁用 next、标 last page 9，8 个显示日最早 01-16，此外 [DeepMind Publications](https://deepmind.google/research/publications/)与 [Google Pubs](https://research.google/pubs/)为独立目录，未恢复本窗日级清单。不进入已暂停家族的原记录、同稿或替代入口。 |
| Meta / FAIR | [Blog p11](https://ai.meta.com/blog/?page=11)末日 12-20，[p12](https://ai.meta.com/blog/?page=12)首日 01-08，覆盖该 Blog 本窗。官方 [Publications](https://ai.meta.com/research/publications/)读取未恢复历史条目，不把 Blog 无项外推到所有论文。 |
| Qwen | [Blog p4](https://qwenlm.github.io/page/4/)最后一项是 [Towards Effective Process Supervision in Mathematical Reasoning](https://qwenlm.github.io/blog/qwen2.5-math-prm/)，日期属性 `2025-01-14 00:00:03 +0800`；页面分页导航下一页为 [p5](https://qwenlm.github.io/page/5/)，首项 QVQ 12-25。该相邻边界间无本窗帖子。 |
| DeepSeek | [官网](https://www.deepseek.com/)当代导航转 [官方 Changelog](https://api-docs.deepseek.com/updates/) 12-26 V3、01-20 R1。另查 [DeepSeek-V3 技术报告](https://arxiv.org/abs/2412.19437) v1 2024-12-27T04:03:16Z，以当期日程最早 12-30 09:00 BJT，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2412.19437)由 `arxiv.content` 登记 2024-12-30T03:31:27.000Z，日期上界也是 12-30 BJT；v2 的提交为 2025-02-18。区分模型上线、论文及之后修订，均未列为本窗。 |
| Moonshot | [官方 Kimi Platform Blog](https://platform.kimi.com/blog)可见目录 2024-09-02 与 2025-02-17 相邻，[Mooncake Releases](https://api.github.com/repos/kvcache-ai/Mooncake/releases?per_page=100)返回 37 条，末项 v0.2.0 2025-01-20T12:09:09Z。目录和 release 只确定可见发布，不以现行 org repo 清单恢复删去的历史记录。 |
| Z.ai | [Research p1](https://www.zhipuai.cn/zh/research)原始 HTML 可见最早 2025-12-08；[p2](https://www.zhipuai.cn/zh/research?page=2)元数据 `nextPage=3,hasMore=false` 可见 2025-12-07，停止。[Release Notes](https://docs.z.ai/release-notes/new-released)与[GLM-4](https://github.com/zai-org/GLM-4)可用现行入口未提供目标日日级记录。 |
| Seed | [论文目录](https://seed.bytedance.com/en/public_papers)初始 SSR 未及本窗。官方 `GET /api/get_article_list_v2?article_type={1,2}&publish_year={2024,2025}&page_token=0&count=20&order_desc={true,false}` 用 `x-tt-locale: US`，读取 `sub_article_list[].ArticleMeta.PublishDate`（毫秒 epoch 转 BJT）。以 2024 降序查最新、2025 升序查最早：type 1 两端各返回 19 行，边界 2024-12-19（ID 274、241，`1734537600000`）→ 2025-01-14（ID 178，`1736784000000`）；type 2 两端返回 2/17 行，边界 2024-12-12（ID 2450，`1733932800000`）→ 2025-01-06（ID 2458，`1736092800000`）。四个首屏均返回 `next_page_token=20`，实际日期向窗口两侧排序，故停止，不查远离窗口的后续页。无该头的 type 1 曾返回有 total、无条目，已用具名有效响应排除该限制造成的假空；仍只证该地区目录。 |
| Baidu | [当前 Blog](https://ernie.baidu.com/blog/zh/)首屏日期只到 2026；[千帆历史变更原文](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)检查 2024-12、2025-01 月标题下时间。12 月日期为 31/30/26/19/13/12/10/9/5/4 日，1 月为 23/21/20/16/13/10/9/7/3/2 日，且 Qianfan-Agent-Speed-32K 描述明确写 1 月 2 日发布。只证该历史变更记录。 |
| Xiaomi | [MiMo Paper](https://mimo.xiaomi.com/)中第一代报告卡是 2025-05-12；[公司季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)直接说 2025-04 首次推出开源 MiMo 推理模型；[项目 API](https://api.github.com/repos/XiaomiMiMo/MiMo)的 `created_at=2025-04-26T09:31:17Z` 不是发布日期，仅旁证项目入口晚于窗口。 |
| MiniMax | [英文 Blog](https://www.minimax.io/blog)与[简中 Blog](https://www.minimax.cn/blog)可见初始列表；简中含 MiniMax-01 2025-01-15 开源；[官方 repo API](https://api.github.com/repos/MiniMax-AI/MiniMax-01) `created_at=2025-01-14T15:43:28Z`；[Agent Tech](https://agent.minimax.io/docs/techblog)重定向到新 Code 技术博客，没有达到本窗。只证明具名事件晚，不证明早期目录完整。 |

明确暂停范围不请求、不借旁路恢复，不纳入统计。没有确定候选，未写 Books。
