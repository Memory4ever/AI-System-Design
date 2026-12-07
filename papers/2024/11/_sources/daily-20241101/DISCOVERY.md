# 2024-11-01 Daily：来源、首公开与初筛边界

首次检查 2026-12-02 17:25 CST。只处理北京时间 2024-10-31（UTC `[2024-10-30T16:00, 2024-10-31T16:00)`）。本文件记录原件检查与作者判断，不是独立验收。未查 arXiv Catchup、Weekly 或暂停材料。

## arXiv 公告与停止位置

- [Internet Archive CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20241031&to=20241031&output=json&filter=statuscode:200&collapse=digest) 定位原站页面。[20241031161237id_ 原榜](https://web.archive.org/web/20241031161237id_/https://arxiv.org/list/cs/new) 的页面标题为 `Showing new listings for Thursday, 31 October 2024`，解码字节 SHA-256 `6195ccc9b81016915027ecc8812f699c8246b73c0ec038f0516211cd3a89b91c`。页眉及页脚均给 882，实际解析得到 882 个唯一 ID：New #1–395、Cross #396–464、Replacement #465–882。三个分段均在同页结束。
- [同站前一回放 20241031005816](https://web.archive.org/web/20241031005816id_/https://arxiv.org/list/cs/new) 仍显示 Wednesday, 30 October 2024（905 项），并非目标榜；不要用回放时间替代公告日期。[公告的 2024 适用规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)加两个 date controls 可区分：原榜 `2410.22335` 精确 [DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2410.22335) `2024-10-31T02:03:14.000Z`、前一榜 `2410.21277` [登记](https://api.datacite.org/dois/10.48550/arXiv.2410.21277) `2024-10-30T02:03:59.000Z`；两记录当次均为 `findable`。`registered` 不是实际公开时刻；这里用作独立的目标/前一榜日期校准。原提交时钟不作为候选发布日期，具体早件按同核原件另核。
- 用 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 与四组标题种子做有界路由（系统：training/GPU/inference/quantization/compiler/scheduling；模型：language model/Transformer/token/attention/pretrain/in-context；多模态：vision-language/world-model/diffusion/generation/action；Agent/评价：agent/RL/retrieval/reasoning）。再看主题内标题上下文和完整题摘。关键词交并集只用于定位标题，不能决定贡献。没有把 882 项、各类命中或所有修订变成逐个待审的队列。

| 榜位 | 主线分类交集 | 系统/基础模型/多模态/Agent 标题线索（重叠） | 并集 |
| --- | ---: | --- | ---: |
| New #1–395 | 324 | 31 / 80 / 48 / 35 | 149 |
| Cross #396–464 | 48 | 5 / 4 / 7 / 0 | 15 |
| Replacement #465–882 | 351 | 27 / 97 / 41 / 29 | 154 |

从各路由按机制读题摘，留下 #9/25/30/39/50/103/130/293/307/323/359/363/366/380/382/387/392 这 17 项精确 v1 证据；#347 和 #381 的早件另隔离。Cross 标记只是跨分类收录，未把它算成首公开或独立事件。Replacement 优先看确切勘误、撤回、安全、机制或评价变更信号，例如 #495、#503、#538、#599、#613、#660、#691 的 Comments 只显示 ICLR/NeurIPS 出版身份，未将身份重收；#809 显示版面数与代码开放，不能单凭代码标签归为修订增量。剩余非指定材料不作全量逐版本收据，不宣称全部历史正文逐字相等。

### 代表性排除与路由

| 原榜号 / 来源 | 判断与保留边界 |
| --- | --- |
| #1 [BiLSTM MT](https://arxiv.org/abs/2410.22335v1) | 原榜完整题摘为 BiLSTM 与 attention 的翻译组合；没有给出对通用生成/注意力选择的新机制或比较条件。当前题录有 v2，亦不把版本号自身视为修订贡献。 |
| #2 [DAWN](https://arxiv.org/abs/2410.22339v1) | 完整题摘的 Gateway discovery、Principal role、确定性/辅助/自动三模式均为框架职责，安全层只作断言；未给新增可辨别的执行/身份边界或可比较结果，不将角色命名当机制增量。 |
| #16 [Project MPG](https://arxiv.org/abs/2410.22368v1) | 摘要将聚合准确率与成本/QPS 压成两个分数，并以和 Arena 的相关性展示；未见能独立改变跨配置可比性或能力判断的具体约束。 |
| #36、#38、#397 | 心理咨询、扩散 MRI 脑龄、医疗图像分割是领域研究，未用作底座机制或医疗建议证据。 |
| #101、#402 | 地球遥感分割/遥感数据集，不因 foundation model 或多模态字样自动纳入。 |
| #369 [连续深度的均匀球面模型](https://arxiv.org/abs/2410.23228v1) | 证明特定 mean-field 流的亚稳簇结构，未给训练后的离散、有因果掩码模型可检验的设计边界；不因此改写 KV 或训练决策。 |
| #124、#198、#551、#635、#668、#706、#792 | 原榜安全信号分层样例。只保留范围分类，不收操作方法、攻击配方、目标、载荷或复现；其中允许的防御设计另与风险条件隔离。不得把不复现当成漏洞不存在。 |
| #250、#275、#346、#407、#460、#848、#852、#855 | 命中生物、量子/物理、分子或科研应用语义；AI for Science 暂缓，不打开相关详细材料或将其移入通用章节。 |
| #764、#828 | 官方原榜 Replacement 明示撤回；不入选、不计分、不作证据。 |

### 有明确早件信号的候选归属

- **#450 容量与球面码。** [v1 §2.2](https://arxiv.org/html/2410.23126v1)限归一化存储模式、特征空间及分离条件，不能把联想记忆界当作训练后注意力的 KV 容量。作者[固定代码快照](https://github.com/MAGICS-LAB/Optimal-Hopfield-Memory/tree/6058fb73837979530f8d7ee0db80cadef3d808ea)已含 `feature_map.py` 分离损失与 `bound_simulation.py` 的上下界实验；同一公开仓[G​​H Archive](https://www.gharchive.org/)的末次相关推送为 `2024-10-16T00:32:19Z`，[GitHub 历史](https://github.com/MAGICS-LAB/Optimal-Hopfield-Memory/commits/main/)固定提交为 `2024-10-16T00:32:18Z`。不重复计同机制及实验的首发；代码不等完整证明。若恢复原始 OpenReview 正文的明确公开界及相较已见工件的新命题，只复查这一家族。

- **#347 Tokenformer。** [当窗 arXiv v1](https://arxiv.org/html/2410.23168v1) 是真正的 10-31 公告，但作者**公开项目页源文件已给同核心技术说明**。公开事件索引在 `Haiyang-W/tokenformer.github.io` 给 2024-10-28 13:54:20Z `PublicEvent`、10-29 17:47:39Z `PushEvent`；对应 [固定 `0c894039…` commit](https://github.com/Haiyang-W/tokenformer.github.io/commit/0c894039c8da5166b52dd478cea46cd8a2fd0ca6) 的 `index.html` 含参数 K/V、Pattention 公式、模型结构与增量扩容结果，已不是项目标题壳。[Pages 部署记录](https://api.github.com/repos/Haiyang-W/tokenformer.github.io/deployments)同 SHA 标 10-29 17:48:04Z；10-30 13:26:00Z 的较新替代仍早于窗口。另一 [官方主仓固定 README `c925b6f…`](https://github.com/Haiyang-W/TokenFormer/blob/c925b6f0cf8f7f6261b04cb44657633d44333201/README.md) 在 10-30 14:02:33Z 的 PushEvent 后拥有可见代码说明和同核图，论文链接仍是 placeholder；它支撑独立制品行为，不能伪装成当时已经链接完整 PDF。现有足够早件不宜将当窗载体作为第一次公开贡献重收；若要核实正式论文相对于早页的实质性新事件，只比较精确早页/版本，不搬移日报。PuRe 目录 `item_3620816` 2024-11-12 创建且附件说明同日取自 arXiv，不是额外的十月早稿。[OpenReview](https://openreview.net/forum?id=oQ4igHyh3N)具体历史接口受验证挑战。
- **#347 技术证据保留，但不进入本日报正面结论或 Books。** 精确 v1 §3.2–3.3 把容量伸缩轴改成 learned K/V 槽位数。附录 B Eq.27–32 需 L² 分母非零与新增零 key，且保原缩放，才给出单层初始输出不变；正文 Eq.5 默认 `τ=√n`，新增槽位时改变 `τ`，通常改变原列 GeLU activation，附录省略该量，不能证明默认无损。§4 的 TPUv4 OpenWebText/EnWik8 局部比较不证明优化器继续轨迹或 wall time。这里仅保留排除前读到的特定反证，以便后续定点恢复。
- **#366 COMAL。** [更早官仓初版 `ef48e85…`](https://github.com/yale-nlp/COMAL/blob/ef48e85c584dcc0dc5127a159f8903fc03ccee99/README.md) 是 2024-10-29 17:12:14Z CreateEvent 的仓库壳，只含标题 `COMAL`。第一次定位到的实质 `PushEvent` 2024-10-30 23:32:03Z，落北京时间 10-31；[当时提交的 README](https://github.com/yale-nlp/COMAL/blob/cfa5462dda8e93ab4ae3ecc9e31a331a24afc499/README.md)与 [arXiv v1](https://arxiv.org/html/2410.23223v1)是同一材料而非两次首发。无具体早稿证据；[OpenReview](https://openreview.net/forum?id=ZPPLKEnrPf)当前接口 403，未用出版页反推匿名投稿的公开日。
- **公开事件复算。** [GH Archive](https://www.gharchive.org/) 公共 GitHub 事件的 [ClickHouse 查询入口](https://play.clickhouse.com/play) `github_events`，按 `repo_name`、`created_at` 精确过滤，以 `toString(created_at,'UTC')` 输出；核 `CreateEvent/PushEvent/PublicEvent/ForkEvent` 等与固定原仓提交/部署相配。索引事件与 commit 时间角色不同：无实质正文的空仓、私有提交时钟、Deploy create 状态之一都不能独自认定早件。

## 机构日期与邻界

- **OpenAI。** [原站 News RSS](https://openai.com/news/rss.xml) 筛出 `2024-10-29`～`2024-11-03` UTC 近界：10-31 10:00 GMT ChatGPT Search（Product），10-31 08:00 GMT Promega（Story，业务采用，不是新机制），10-31 00:00 GMT 营销 webinar（不收）；10-30 10:00 GMT SimpleQA 位于目标窗前。不把网页后附的 12 月/次年 2 月可用范围改写成首日架构变化。
- **Anthropic。** [2024-11-02 官方 News 回放](https://web.archive.org/web/20241102224151id_/https://www.anthropic.com/news)中 `swe-bench-sonnet` 对应 `publishedOn=2024-10-30T23:25:00.000Z`，后邻 targeted regulation `2024-10-31T19:30:00Z` 已是北京 11-01。用精确路由 [CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch%2Fswe-bench-sonnet&from=20241029&to=20250107&output=json&collapse=digest) 找到 [`20241030190919` 正文](https://web.archive.org/web/20241030190919id_/https://www.anthropic.com/research/swe-bench-sonnet) 的早一些可见界；正文机器哈希 `e303125a7952e7202ffa2d8aafb983848e789daeae873ed0a07386c26d7984b7`，页内为 Oct 30。两 UTC 原始记录均转换为北京 Oct 31；将较早回放作为已见正文而非发布时间，目录字段不是该页首见。现行同路径标 2025-01-06，不用于 2024 评价。Research 当前档及 Interpretability 的 [10-25 公告](https://www.anthropic.com/research/evaluating-feature-steering) 确认窗前旧件；不将两条可用路径当成完整历史研究总目录。
- **Google。** [Google Research 10 月 Blog](https://research.google/blog/2024/10/) 可见 10-28、10-24、10-23 等，公开列表末日为 10-28，仅覆盖 Blog。Waymo EMMA 家族在官方榜 #381；[Waymo 主站](https://waymo.com/blog/2024/10/introducing-emma/) `datePublished=2024-10-30`（日期级、无时区），[同期回放索引](https://archive.org/wayback/available?url=https%3A%2F%2Fwaymo.com%2Fblog%2F2024%2F10%2Fintroducing-emma%2F&timestamp=20241030171400) `20241030171437` 抓取落在本窗，但抓取只给最晚已可见；[同品牌 careers 版本](https://careers.withwaymo.com/blogs/89e712be-5d4a-48b3-a945-b60090823408/introducing-waymo-s-research-on-an-end-to-end-multimodal-model-for-autonomous-driving) 显示 Oct 29，`datePublished=2024-10-30T00:00:00Z`。这个现行迁移页面的字段不能证明当时原网页与全文 PDF 发布是否同步，但是真正窗前线索，不能无视。未恢复带区当时原件或分离的重要新差额；隔离为外部保留项。Google/OpenReview 的用户指定项未访问。
- **Meta。** [10-31 FAIR 博客](https://ai.meta.com/blog/fair-robotics-open-source/)及 [FAIR 历史 publication 切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12&sort_by=relevance)定位 Sparsh、PARTNR、Digit 360 及 Digit Plexus。官方博客最邻近找到的抓取在 11-03；[官方视频](https://www.youtube.com/watch?v=eyUZX-lCj4M) `datePublished=2024-10-31T09:08:47-07:00`（北京 `11-01 00:08:47`）只给视频日期。GH Archive 定点查询 `facebookresearch/partnr-planner` 和 `facebookresearch/sparsh` 最早观测的 WatchEvent 是 16:08:44Z / 16:08:47Z，PublicEvent 为 17:05:27Z / 17:05:35Z；全在本窗以后，不能证明日期级博客的时钟。Sparsh 官方 [arXiv v1](https://arxiv.org/abs/2410.24090v1) 的提交亦已在本窗之后。保留具体史料缺口，需落自然日的早期博客/公开制品正文或可用时间边界才复核。
- **Qwen。** 旧 Blog 首页有迁移跳转；[p5](https://qwenlm.github.io/blog/page/5/)恢复到 2024-11-28、11-15、11-12、09-19 日期段。[Qwen2.5 模型家族公告](https://qwenlm.github.io/blog/qwen2.5/)与 [完整 Coder 系列发布](https://qwenlm.github.io/blog/qwen2.5-coder-family/) 是该页目标窗两侧相邻事件，不主张别处无材料。
- **DeepSeek。** [API 更新历史](https://api-docs.deepseek.com/updates/) 从 09-05 v2.5 跳到 12-10 v2.5-1210；[v2.5 原告](https://www.deepseek.com/en/news/deepseek-v2-5/) 属 09-05，不将后来同步/新闻收藏当成十月新发布。
- **Moonshot、智谱、百度、MiniMax。** Kimi Blog 的目标邻近可用性只回传 2026-03 记录，当前 HTML 内可见历史项跨过 2024-09-02 到 2025-02-17，未得到目标日旧研究档；Z.ai 旧 Research 只回传 2026-06，现行 p2 最早 2025-12-07，官仓的 [GLM-4 旧历史](https://github.com/zai-org/GLM-4/blob/main/README_20240605.md) 定明 Voice 10-25 已开源。百度文心目标最近回放 2025-06，不能替代 2024 日档，[千帆 FAQ](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Ym1908cg6)所述 10-31 搜索额外计费生效只记出账接口，不转成模型/检索贡献。MiniMax [Video-01 公告](https://www.minimax.io/news/video-01) 标 2024-08-31；12-07 中文站回放未抽出目标期技术日档，英文/中文现站也未给当日完整覆盖。四处只在旧官方日期切片或同期同核原件到来时定点重开。
- **Seed。** 官网论文/Blog [年度后端](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)，请求语言 `x-tt-locale: US`，使用 `ArticleMeta.PublishDate` UTC 毫秒。论文 `article_type=1` offset 0/20/40 返回 19/18/10，`has_more=true/true/缺省`，`total=52` 不是实际条数。首屏越过当窗的 `2024-11-03T16:00Z`（视频生成评测）和 `2024-10-26T16:00Z`（AutoKaggle，科研/竞赛主题窗外）。Blog `article_type=2` offset 0 返回 2 条（2024-12-11T16:00Z、2024-10-10T16:00Z），offset20 空尾；不宣称目录的未返回槽位代表作品或零作品。
- **MiMo。** [官仓 README](https://github.com/XiaomiMiMo/MiMo/blob/main/README.md) 的首个 MiMo-7B 发布在 2025-04；当时不存在本注册来源下的公开项目，不从此推断小米没有其他 2024 研究。

## 复核交接

首批与后批准入经根任务独立校准；#347 后续依原件日期改判。COMAL 实际写入由另一方比对 Ch31 两段与邻侧 GBPM/HRC，具体支持与不支持内容见日报 §4。这里不把校准写成日级证据验收；日级由非作者在 README §6 签署。
