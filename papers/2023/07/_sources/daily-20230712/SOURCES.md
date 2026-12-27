# 2023-07-12 Daily 首批来源与停点

报告专属来源记录。北京时间 2023-07-11 自然日对应 UTC `[2023-07-10T16:00:00Z, 2023-07-11T16:00:00Z)`。本文件不作独立复核，不接续其他日报的候选。

## arXiv 同期公告

从 [Wayback CDX 有界查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230710160000&to=20230711155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Clength&output=json)取当窗原 `cs/new` 路径，留存 [CDX 返回](arxiv-cdx.json)及原 HTML 压缩件。只用当期公告，不使用 Catchup、提交日期扫描或现代列表倒推。

| 捕获时间 (UTC) | 原榜显示日期 | 实取范围 |
| --- | --- | --- |
| [07-11 00:53:19](https://web.archive.org/web/20230711005319id_/https://arxiv.org/list/cs/new) | Mon, 10 Jul 23 | [旧榜](ARXIV_CS_NEW_20230711005319.html.gz)，405 个不同 ID；不归本窗。 |
| [07-11 01:02:37](https://web.archive.org/web/20230711010237id_/https://arxiv.org/list/cs/new) | Tue, 11 Jul 23 | [新榜](ARXIV_CS_NEW_20230711010237.html.gz)，编号到 794；New 1–420、Cross 421–477、Replace 478–794。 |
| [07-11 02:18:35](https://web.archive.org/web/20230711021835id_/https://arxiv.org/list/cs/new) | Tue, 11 Jul 23 | 同一组序号与 ID，用于下述标题检索和定点题摘。 |
| [07-11 15:48:47](https://web.archive.org/web/20230711154847id_/https://arxiv.org/list/cs/new) | Tue, 11 Jul 23 | [窗口尾部新榜](ARXIV_CS_NEW_20230711154847.html.gz)，同样结束于 #794。 |

三份 07-11 新榜的 `序号<TAB>arXiv ID<LF>` 有序序列哈希一致（SHA-256 `3f72900132cba91ca96aac5a9c74331c48c2109b5d993dc617be64ba76a6d893`），794 个 ID 互不重复。前两份捕获约束切换区间，不是精确公开的时分秒；尾部捕获用于核对本期身份与停止位置。New 归属用原公告；Cross 与 Replace 不等首次公开或重要修订，仍要定点核首次发布和确版差额。

实际跑过的投影：subject 任一命中 `cs.CL, cs.LG, cs.DC, cs.AI, cs.CV, cs.RO, cs.AR, cs.PL, cs.OS, cs.PF, cs.IR, cs.MA`，New/Cross/Replace 各留 297/40/225 条标题。对标题查 foundation/language model、in-context/prompt、pretrain/instruction、attention/Transformer/long context、GPU/kernel/compiler/scheduling/parallel、audio/speech/vision-language/diffusion、retrieval/agent 等同义词，初始关键词标签 77/7/55；另定点浏览包含 credit、latency、sparse 等的系统和评估标题以弥补命名差异。其余只是宽榜可读范围，数字不是题摘已筛数、候选数或待逐项关闭数。首批实际进入完整题摘和精确 v1 正文定位：New #45 `2307.03864`、#253 `2307.04339`、#332 `2307.04532`、#406 `2307.04725`；证据位置见报告 §4。

## 机构来源

- **OpenAI：** [官方 RSS](https://openai.com/news/rss.xml)实取 1,487 个 item，以带时区的 `pubDate` 转 UTC。窗口前后一项为 07-07 07:00Z《Accurately analyzing large scale qualitative data》与 07-18 07:00Z《Partnership with American Journalism Project to support local news》。限制：现代 RSS 回填，未替代同期 Research。续查旧 Research 索引和具体 release 记录，不把滚动更新归给 07-11。
- **Anthropic：** [发布正文](https://www.anthropic.com/news/claude-2)和[旧 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)都标 07-11；日期字段默认午夜与时区有别，不能拿它们当实际发布小时。[同期公开报道](https://techcrunch.com/2023/07/11/anthropic-releases-claude-2-the-second-generation-of-its-ai-chatbot/)在 07-11 06:30 PDT = 13:30Z = 当日 21:30 北京时间，已公开报道该发布，用来佐证窗口，不作精确首发时刻或技术证据。[模型卡 §4.2/4.3](https://assets.claude.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226.pdf#page=9)用于技术判断。Research 同期索引仍待检查。
- **Google：** [Google Research 7 月档](https://research.google/blog/2023/07/)实读 07-10、07-11、07-13 三个相邻日期卡，分别为 ACL 2023 总览、ArchGym 技术博文、Symbol Tuning。ArchGym 已与较早版本比对见下。DeepMind 的 News 历史页已定位，下一步分别核该新闻页与 Google Research Publications、DeepMind Research，而非从 Google Blog 推断统合覆盖。
- **Meta：** [Newsroom WP API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-10T00:00:00&before=2023-07-12T23:59:59&per_page=100&_fields=title,date_gmt,link,categories)，回执 `X-WP-Total: 2`、`X-WP-TotalPages: 1`。在[原返回](meta-padded.json)上按 `date_gmt` 再裁窗，而非按链接中的美区日期：avatar calls 为 07-11 17:00:02Z，responsible business practices 为 07-12 16:00:45Z，均窗外。FAIR/Research 不是此接口覆盖对象。
- **Seed：** [官方英文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)，请求头 `x-tt-locale: US`。取 [论文 token 0](seed-1-0.json)、[token 10](seed-1-10.json)，10+1 条且末页 `has_more:false`；[博客 type 2, token 0](seed-2-0.json) 共 0 条且 `has_more:false`。北京日期按 `PublishDate` 毫秒转换，邻界为 06-13 PolyVoice 与 08-28 MagicEdit；不是对各论文首公开日期或旧目录的推断。
- **MiMo：** [发行人报告 PDF 第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确 2025-04 的首个开放推理模型，仅给具名模型线设时间边界。
- **其他来源：** Qwen、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 的同期确认未开始，具体入口和所缺证据在报告 §2。Tencent/Hunyuan 暂停且未访问。未扫 Weekly 来源或替代 Catchup。

## 首批代表性排除

| 材料 | 核过的深度 | 拟排除理由 |
| --- | --- | --- |
| #6 [Brain in a Vat v1](https://arxiv.org/abs/2307.03762v1) | 全题摘及 v1 的引言、评价/定义主张 | 评价可能高估能力属于相关线索，原件是 perspective 与任务观讨论；未给出可用新协议、实测纠偏或设计反证，暂不把能力主张当成已发生的评价改变。 |
| #11 [Context-aware Pedestrian Trajectory Prediction with Multimodal Transformer v1](https://arxiv.org/abs/2307.03786v1) | 全题摘 | 行人位置和自车速度输入，输出整条固定预测轨迹；单次预测速度是 PIE/JAAD 特定应用，非基础模型、通用多模态机制或共同的执行契约证据。 |
| #222 [ChatGPT in the Age of Generative AI and Large Language Models v1](https://arxiv.org/abs/2307.04251v1) | 全题摘及 v1 的正文结构与结论 | 简明调查整理范式、应用和限制，未提供改变已有设计或评价结论的新比较、纠错或实测机制。 |
| [Google Research ArchGym 博文](https://research.google/blog/an-open-source-gymnasium-for-machine-learning-assisted-computer-architecture-design/) | 07-11 正文关键说明对比 [2023-04-01 存档论文](https://zenodo.org/records/7791592) 与 [6 月 v1](https://arxiv.org/html/2306.08888v1) §§3/6/7 | 统一 Gym 接口、预算下算法对照与数据生成已在旧论文；07-11 原文是在介绍该工作，未识别新的协议、实现变化或对照实验，不重算既有家族。 |

## 下一停点

以下为首批交接时的历史停点，已处理的不给续跑队列重复加项。现行位置以[报告 §5](../../12/README.md#5-缺口与下一步)、[后批记录](FOLLOW_ON.md)和[机构补检](INSTITUTIONS.md)为准。

1. 首批请独立核对五个家族，尤其是 RL 中记忆与信用跨度的区分、Miriam 对 Sequential 的代价、TVQA 的可解性 vs. 模型屏蔽、AnimateDiff 的共享基座边界、Claude 2 到底是新评价证据还是历史例证。再抽检上表三个不同的排除理由（范围、贡献、旧事件）及其对应实际源；留待审阅的条目不是排除。
2. 当前具名 New 续查：#4 CODAG、#78 Rosko（GPU/数据搬移与稀疏硬件的迁移边界）、#104 low-confidence hallucination validation、#153 SVIT、#195 ASR error correction、#266 one-shot pruning、#282 TIM、#360 InPars、#376 TRAC、#404 pattern machines、#407 OOD offline diffusion policies、#410 RoCo。关联但不直接等于贡献；以完整题摘判断，仅在增量不清时继续定点。跨模态、数据和模型机制、运行时、Agent 与评估仍按注册主题收口。
3. Cross 先核 #432 `2307.03917` 的首公开；Replace 先核 #739 `2306.11197`、#743 `2306.14435`、#792 `2307.03493` 当次版本和前版差额。未核版次前不可把它们计作本窗候选；按实际相关主题补足后停止，不扩成 Cross/Replace 全榜审阅。
4. 机构按报告 §2 未完成行推进，先恢复 Google Publications/DeepMind、Meta FAIR/Research 与 Anthropic Research 的日期范围；OpenAI RSS 无本窗记录不能抵扣 Research。行业时序不清时要有当期目录、具日原发或经复核可隔离的保留项。任何 Books PRE 或写入均需在本线程授权范围外单独协调。
