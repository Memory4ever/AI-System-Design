# 2023-11-26 Daily｜发现与恢复

## 时钟与 arXiv

- 北京时间 2023-11-25 00:00 至 2023-11-26 00:00（右开），等价于 UTC `[2023-11-24T16:00:00Z, 2023-11-25T16:00:00Z)`。美东当时为 EST，假设周五 20:00 公告会落在北京时间周六 09:00；[2023 年官方历史版](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md#L17-L40) 的规则明确把周四 14:00 至周五 14:00 来稿排到周日 20:00，周五 14:00 之后归下一常规批次。本窗没有常规批次；感恩节历史表是旁证，不用来扩大本窗公告结论。
- [原路径 CDX，严格 UTC 秒范围](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20231124160000&to=20231125155959&output=json&filter=statuscode%3A200&fl=timestamp%2Cdigest) 返回 84 个 200 索引记录（摘要分布 56 / 19 / 9），不是 84 个公告。窗前 [11-24 15:49:02Z](https://web.archive.org/web/20231124154902id_/https://arxiv.org/list/cs/new) 和窗末 [11-25 15:48:04Z](https://web.archive.org/web/20231125154804id_/https://arxiv.org/list/cs/new) 实取原榜，均为 1,166,806 字节，SHA-256 `cfb75e2c669432e0d9e8147661f11fa1b222647cb67ed5f60dd7edb9a18b52fe`。见 Thu 23 Nov 公告、Tue 21–Wed 22 来稿，New #1–332、Cross #333–392、Replacement #393–567，末项 2311.12764，HTML 正常闭合。
- 对另两种存档摘要实取 [窗初 16:06:40Z](https://web.archive.org/web/20231124160640id_/https://arxiv.org/list/cs/new)（`NATU4...`）与 [21:07:23Z](https://web.archive.org/web/20231124210723id_/https://arxiv.org/list/cs/new)（`LSNFD...`）：传输只到 #61 / #58；页头仍标相同的 Thu 23 Nov，已取的排序/ID 与末端完整榜逐项相同。不能把两个部分回放当作独立全榜或声称已比对其尾部。用历史时钟加完整与部分回放联合判定，不根据 CDX 空结果或只查提交时间计算单日零。
- 分类覆盖理由是常规公告时钟跨类别适用，cs 总榜原件用于印证，没有本窗新批次可按架构、训练、推理/Attention/KV/系统、数据评价、Agent、多模态等主题展开。未用 Catchup，未重跑旧榜 567 条，未开启 Weekly 或暂停来源。未发现另行触发来源的合格材料。

## 具名线索与机构恢复条件

| 来源 | 定点证据与处置 | 恢复条件 |
| --- | --- | --- |
| OpenAI | 在官方 Research/发布说明与域名限定查询检索训练、模型、推理、Agent；产品发布说明的语音条目是 11-21，社区帖子/转载不是原件。同期 Research 路径 CDX 未给可读回放。 | 能读到日期、条目和正文的同期 OpenAI Research 列表或具名原始公告；产品更新不替代研究列表。 |
| Anthropic | 检索 Research、News 的模型、长上下文、可靠性与 Agent；Claude 2.1 官方日期 11-21，晚近同月日检索结果不属于 2023。同期 Research 路径 CDX 未给可读回放。 | 取得 2023-11-24/25 原始 Research/News 条目与首公开，或相应历史索引。 |
| Google / DeepMind | Research 11 月博客档案没有 25 日条目。DeepMind 具名争议 [Doubly-Efficient Debate](https://deepmind.google/research/publications/34920/) 现目录标 11-23；[arXiv v1](https://arxiv.org/abs/2311.14125v1) 的提交是 11-23 17:46:30Z，即 BJT 11-24 01:46:30，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2311.14125) 注册是 11-27 02:51:48Z、可用字段只标月份。三条证据都不证明 11-25，未把机构目录日、提交和 DOI 当公告；不列当窗。[11-26Z 目录](https://web.archive.org/web/20231126022028id_/https://research.google/pubs/) 所指向的[同路径 JSON 原件](https://web.archive.org/web/20231128054533id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json) 实取 200，完整解析 15,115 条（2023 年 522），字段含 `year`、`venue_html` 等，无公开日，2023 行的 venue 无可匹配的 11 月自然语言日期，也未命中 Debate 具名条目。 | 具名项仅凭 11-25 的独立公开版本及其具体增量重开；常规覆盖须有同期逐日清单或能把年度条目定点关联到首公开日期的原始来源。不能用博客零项或 JSON 归档时刻代替。 |
| Meta | 对官方 Research 的语言、生成、学习系统、语音做限定补查；[Emu 原公告](https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/) 与 [Seamless 原发布资料](https://ai.meta.com/resources/models-and-libraries/seamless-downloads) 分别是 11-16 与 11-30，日期不合。11-26Z 的历史研究页可解码，提供 Research 门户而非 11-25 日完整条目。 | 取得门户对应的日期可筛选数据快照或同期组内论文公告正文。 |
| Qwen | 官方 Publication 与 Qwen/Qwen-VL/Qwen-Audio 的已知版本历史用于语言/多模态筛选。Qwen-Audio 11-15 技术报告、11-30 权重，两种事件均不在窗内；Qwen-VL 不把现代目录更新回推给旧事件。 | 若发现新的本窗原件，仅核原始家族与事件，不重开现有窗外版本。 |
| DeepSeek | Coder 和 LLM 两个官方 GitHub 仓的 Releases API 均为 `[]`；Coder 本窗默认分支 commits 为 `[]`；LLM 官方仓 creation 是 11-29T11:07:49Z。仓库创建与提交不是第一份技术材料的公开日期。 | 有当时的 DeepSeek 研究/公告切片、原模型卡或具名项目正文，能独立还原公开日。Coder 项目可能有示例代码，这里只做时序/报告发现，不做任何攻防操作。 |
| Kimi | 平台博客和官方组织范围内补查 Kimi、长上下文和 Agent；旧 `www.moonshot.cn/` 的 11-24～26 CDX 未给合适回放；今天的产品页与无精确日期的回顾均不足。 | 当日 Kimi 产品技术说明、早期官网正文、官方账号原帖档案，任一可核事件时间与版本。 |
| 智谱 | [11-24T17:52:41Z 主页](https://web.archive.org/web/20231124175241id_/https://www.zhipuai.cn/) 为 2,190 字节的 Umi 壳，`root` 为空，实际脚本 `/umi.3d6c818a.js` 的同期回放重定向后超时；ChatGLM3 官方仓本窗 commits API 为 `[]`，公开版本说明没有该当日条目。 | 取得同期绑定脚本和它读取的研究/公告数据，或能定时的 GLM 技术原发；不能用空 root 或空项目提交替代。 |
| Seed | 主题为基础模型、生成、后训练、推理、Agent、系统。先前未带 locale 的请求只有计数；补带 `x-tt-locale: US` 成功取回 11 个不同条目，见下表。没有可见条目的目录日期落在本窗；第 2 类型仍为现行查询 `total=0`，不能当作历史博客不存在。指定论文目录 CDX 未给日档。 | 11 条已处理。只对另列的计数差额、确切当窗的 Seed 原始技术文档，或提供其身份和日期的历史列表重开。 |
| 百度 | 11 月官方更新区在 11-24/30 有记录、没有 25 项；核的是这一公开更新渠道。 | 如其它百度技术渠道有新原件，仅核具名事件与首公开，不邻日移入。 |
| 小米 MiMo | 小米官方发布历程和 MiMo 模型系列原仓均将该研究线指向 2025。 | 无本窗待项；如得 2023 年原件，先核它是否实际上属于 MiMo 研究线。 |
| MiniMax | 官方中英文博客、Agent 技术博客及官方组织未恢复 2023-11-25 切片；speech-01 后来官方回顾称“自 2023 年 11 月”，不是可用的首公开日或同期正文。目录上最接近的检索结果不足以定时。 | 确认为同一 speech-01 版本的同期官方技术公告、模型卡或可验证原始公开号；或完整可读的本窗机构研究切片。 |
| 腾讯混元 | 用户持续暂停，本次未请求源。 | 仅在用户明确授权下恢复。 |

## Seed 逐条日期筛选与缺项

[论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 加请求头 `x-tt-locale: US`，HTTP 200、`sub_article_list` 长度 11、`total=12`、`has_more=false`、`next_page_token=""`。以 `ArticleMeta.ArticleID` 去重，按 `ArticleMeta.PublishDate`（epoch 毫秒）换算 UTC 与北京时间。实筛半开区间 `[1700841600000, 1700928000000)`，没有目录日期命中。以下日期只是 Seed 的目录标签，不是独立首公开证明；原始论文链接用于识别家族，不用提交日替换目录标签。

| ArticleID | 原始家族 | 原始 PublishDate | 北京时间目录日期 | 日期筛选 |
| --- | --- | ---: | --- | --- |
| 52 | [Vista-LLaMA](https://arxiv.org/abs/2312.08870) | 1702310400000 | 2023-12-12 | 窗后 |
| 51 | [PixelLM](https://arxiv.org/abs/2312.02228) | 1701619200000 | 2023-12-04 | 窗后 |
| 13 | [Diffusion Glancing Transformer](https://arxiv.org/abs/2212.10240) | 1701187200000 | 2023-11-29 | 窗后 |
| 27 | [MagicAnimate](https://arxiv.org/abs/2311.16498) | 1701014400000 | 2023-11-27 | 窗后 |
| 24 | [Make Pixels Dance](https://arxiv.org/abs/2311.10982) | 1700236800000 | 2023-11-18 | 窗前 |
| 16 | [SALMONN](https://arxiv.org/abs/2310.13289) | 1697731200000 | 2023-10-20 | 窗前 |
| 17 | [AudioLDM 2](https://arxiv.org/abs/2308.05734) | 1694188800000 | 2023-09-09 | 窗前 |
| 29 | [MagicEdit](https://arxiv.org/abs/2308.14749) | 1693152000000 | 2023-08-28 | 窗前 |
| 15 | [PolyVoice](https://arxiv.org/abs/2306.02982) | 1686585600000 | 2023-06-13 | 窗前 |
| 18 | [Efficient Neural Music Generation](https://arxiv.org/abs/2305.15719) | 1684944000000 | 2023-05-25 | 窗前 |
| 22 | [ByteTransformer](https://arxiv.org/abs/2210.03052) | 1676822400000 | 2023-02-20 | 窗前 |

**单列差额：** 同一 Header 和排序按 `count=5` 跟随服务端 token `0 → 5 → 10 → 停止`，实得 4 + 5 + 2，和长页 11 项同序，无重复。将首段缩到 `count=1`，token 0 返回空明细但 `has_more=true`、下一 token 为 1；token 1–4 分别返回 52、51、13、27。只证计数差额落在首个分页位置、没有可核标题/ID/日期，不断言确有一篇被隐藏或其日期。恢复条件：该位置提供可验证明细和时间，或取得当年该条对应的官方正文/目录标记，或官方提供可核的计数口径解释与清单。这个缺口不进入候选或 Books，也不把 11 条已查记录作废。

没有本窗具名项需要与上一 vN 作机制差分，也没有可进 Books 的证据。独立复核应重点反查时间、不同存档摘要时的推断边界、DeepMind 和 MiniMax 日期证据、以及 Google 目录与 Seed 的单条差额。作者未签 §6。
