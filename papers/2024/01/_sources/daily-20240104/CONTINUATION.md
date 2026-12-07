# 2024-01-04 作者续核

本日是北京时间 **2024-01-03**，即 UTC `[2024-01-02T16:00:00Z, 2024-01-03T16:00:00Z)`。以下为作者证据与边界，不是首批准入回执。未使用 Catchup，未访问暂停的混元。

## 原榜实读与范围

- 左界 [2024-01-02 16:04:19Z](https://web.archive.org/web/20240102160419id_/https://arxiv.org/list/cs/new) 实见 **Tue 2 Jan**，305/55/223；其捕获时刻已在本窗，但内页不是本日新榜。新的 [02:03:05Z](https://web.archive.org/web/20240103020305id_/https://arxiv.org/list/cs/new)、[02:17:19Z](https://web.archive.org/web/20240103021719id_/https://arxiv.org/list/cs/new) 与日窗右缘 [15:32:25Z](https://web.archive.org/web/20240103153225id_/https://arxiv.org/list/cs/new) 实见 **Wed 3 Jan**，208/25/131。02:03 原件 725280 bytes、SHA-256 `1289fb4cdeb332dcb57533a73feaf310e52c407762d76926a42a31c4cd18864f`；后两份 725279 bytes、SHA-256 `5eadda5ac82179809f50a7f511ebbaec4d6e0b35b5512fa7547bff3cca329365`，与共享 `/private/tmp/asd240101-archive-jan03` 一致。夹窗只用于归到这个北京时间自然日，不以 02:03 为公告时刻。
- 从各栏 `h3 + dl` 读 `dt`：New 首尾 `2401.00857`、`2401.01339`；Cross 首尾 `2401.00735`、`2401.01329`；Replace 首尾 `1405.6503`、`2401.00744`。三栏合计 364 个唯一 ID。本窗主题重读到末项，不把宽榜变成 364 项证据队列；按[当日初筛](DISCOVERY.md#arxiv-原榜与止点)继续做主题、版本和日期差分。
- 首批精确 v1 摘要页在线返回成功。保留原来的 14 个 New 加 1 个 Cross，不将 Cross 自动视作重复；Group Masked LM 日窗与 `2401.00880v1` 的早期学位论文已在下文定点。评估类 `2401.01262v1` 待区分有限人口的统计置信界与认证；两类攻击评估题目不展开放大、利用、绕过或复现，只在有明确防御证据时记录安全层面的边界。其它范围外/含糊项保留初筛说明。

## 六项 Replace 的当窗版本

下表的时间为 arXiv **提交**时间；实际公开日采用当日版榜。比较精确 HTML 的 article 内正文段落、表格及图注，不把格式差等同新技术。Memory Gym v3、Jina v3 的同日稍后提交时间均晚于本窗首次已见新榜，它们不能替代本窗的版本。未完成较大实质差分，供下一轮非作者判题。

| 对象 | 本窗精确版本与定点证据 |
| --- | --- |
| Chiplet Cloud | [v2](https://arxiv.org/html/2307.02666v2)→[v3](https://arxiv.org/html/2307.02666v3)，v3 提交 01-02 01:47:50Z；93→94 个非空内容项，只加一段基金致谢，无段落、表或图注被移除。可见范围不支持新硬件/费用证据。 |
| SayCanPay | [v1](https://arxiv.org/html/2308.12682v1)→[v2](https://arxiv.org/html/2308.12682v2)，v2 提交 01-01 19:28:22Z。逐单元格比较 Tables 1–5（各 11/5/10/10/10 行）一致；v2 图注补成功与专家等长成功的分母。v1 Table 7→v2 Table 6 是同一推理超参（动作候选默认 6、宽度 3）；旧 Table 11→Table 7 同一 Vicuna/Oracle 对照（Ravens-Hanoi 的 SayCanPay 50/92）；旧 Tables 6/9/10 的三个 beam-size 视角改为 Fig.3，VirtualHome 泛化用百分数而不是原 3/20、4/20、5/20。旧训练超参表不再单列。未见新的机制或主对照，图的重新表达不能当作重跑；不声称已逐像素核曲线。作者排除，留非作者核其是否改变评价解释。 |
| Memory Gym | [v1](https://arxiv.org/html/2309.17207v1)→[v2](https://arxiv.org/html/2309.17207v2)，v2 提交 01-02 10:13:18Z。核心 endless tasks 与 GRU/TrXL 比较已有；v2 Fig.9 给位置编码对照，Table 1 新加 Searing Spotlights 全可观测消融（五次运行，来自训练时的数据，非标准评价协议）。作者下一步只需核这是“观测不足”还是训练配置的局部反证，不以训练分数替标准测试。 |
| Jina Embeddings 2 | [v1](https://arxiv.org/html/2310.19923v1)→[v2](https://arxiv.org/html/2310.19923v2)，v2 提交 01-02 10:01:51Z。v2 Table 1 新列 large 为 24 层、hidden 1024、455M，GLUE Table 2 新列 Large 却标 435M；两处标签不齐，不自行统一参数量。MTEB 两种已报型号的数值调整含补尾零，不能归为长上下文 embedding 的新机制。 |
| FuseMix | [v1](https://arxiv.org/html/2312.10144v1)→[v2](https://arxiv.org/html/2312.10144v2)，v2 提交 01-02 15:16:36Z。两版 74 项正文/图注/表节点，只两张表次序变。Table 1 的 COCO 5K 列头仍 text→image / image→text，FuseMix(D,B) R@1 从 v1 62.7/46.3 换成 v2 46.3/62.7（对应方向成组调整）；增广消融 (c) 的两列连标题及数值一起重排（FuseMix 84.8/71.2 按 i→t/t→i，变成 71.2/84.8 按 t→i/i→t）。只核方向归因的纠错，不把调列当作同协议重跑或真实净提升。 |
| SPLiCe | [v1](https://arxiv.org/html/2312.17296v1)→[v2](https://arxiv.org/html/2312.17296v2)，v2 提交 01-02 14:48:56Z。两版各 96 项有序内容完全相同；这只说明该 **Replace** 没找到新研究方法或表值，不裁定 v1 的其它宿主首次公开，不回写 01-02。 |

## 机构来源起步

- OpenAI [官方新闻 RSS](https://openai.com/news/rss.xml) 的 1441 个 `pubDate` 转换到 +08:00，01-03 为零，前后 BJT 按 12-14、01-04 16:00 分开；此口径仅给可见 RSS。Research 精确源 URL 的 01-02～04 CDX 为 HTTP 200 空列表，不证明本窗没有任何 Research 原件。
- [Anthropic Research](https://www.anthropic.com/research)、[Meta FAIR Research](https://ai.meta.com/research/)、[百度 ERNIE 博客](https://ernie.baidu.com/blog/zh/)、[Kimi 早期站点](https://kimi.moonshot.cn/)和 [MiniMax 旧新闻入口](https://minimaxi.com/news)的精确原址 01-02～04 CDX 分别查询。Anthropic、百度、Kimi、MiniMax 无索引条目；Meta 唯一返回 01-02 02:16:02Z，位于本窗前。空 CDX 与不匹配时段不能代替机构的历史正文。查询参数一律 `matchType=exact,from=20240102,to=20240104,filter=statuscode:200,output=json`。
- GitHub HTML 的 `commitsRefRoute`：对 Qwen/Qwen-VL、DeepSeek-LLM/DeepSeek-Coder、ChatGLM3、PaddlePaddle/ERNIE 的 main 采用 `since=2024-01-02T16:00:00.000Z&until=2024-01-03T15:59:59.999Z`，复核响应内 filters 与分页。除 ChatGLM3 外均无 commit group，仅说明这些 main 分支窗内未列提交。ChatGLM3 六条历史记录并非六次发布；包括 #686、#692 及内部/合并提交，后者需按实际合入和代码/权重分开判题。
- [ChatGLM3 当窗 main](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-02T16%3A00%3A00.000Z&until=2024-01-03T15%3A59%3A59.999Z)中，[#692 Files changed](https://github.com/zai-org/ChatGLM3/pull/692/files)只列根 `LICENSE`、`README.md`，合入 `5e7ebff9cfe03c2cc0d39639032ead9becdfa7a8` 为 01-03 17:52:58 +08:00。根 `LICENSE` 的变更是 Apache-2.0 文本；同一提交的 [README](https://raw.githubusercontent.com/zai-org/ChatGLM3/5e7ebff9cfe03c2cc0d39639032ead9becdfa7a8/README.md) 仍把模型使用和[独立 MODEL_LICENSE](https://raw.githubusercontent.com/zai-org/ChatGLM3/5e7ebff9cfe03c2cc0d39639032ead9becdfa7a8/MODEL_LICENSE)分列。由此只记仓库许可/文档变更，不推模型权重重新许可、架构改动或新模型发布。#686 在 10:15:01 +08:00 的标题为链接补充；Files 页有响应但未提取到路径，不以此作路径层面的排除凭据。
- 对 [Google Research 一月博客](https://research.google/blog/2024/01/)与 [DeepMind 论文目录第 7 页](https://deepmind.google/research/publications/page/7/)单独筛 01-03：博客最早 01-08；论文页实读 30 个可见日期，跨 01-04、12-25 到 12-10，无 01-03。限可见注册目录。
- 对 Seed [论文目录](https://seed.bytedance.com/en/public_papers)的[同源 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)，用 `x-tt-locale: US`，`article_type=1,publish_year=2024,order_desc=true,count=20,page_token=0/20/40`。按 `ArticleID` 去重后独立用此次精确 UTC 左闭右开窗筛 `PublishDate` 毫秒，47 个可见实体、零命中，最早 `2024-01-18T16:00:00Z`（BJT 01-19）；不是 API 宣称的 52 个实体全量。博客与平台模型公告另见[机构有界续核](#机构有界续核)。

## 当窗日期定点

- **Group Masked LM `2401.01099`：** [唯一 v1](https://arxiv.org/abs/2401.01099v1)提交 `2024-01-02T08:42:48Z`，主类 `eess.AS`，交叉 `cs.AI`、`cs.LG`。[旧内页](https://web.archive.org/web/20240102160419id_/https://arxiv.org/list/cs/new)未见此 ID，[当窗 02:03:05Z 回放](https://web.archive.org/web/20240103020305id_/https://arxiv.org/list/cs/new)已见 Cross `#221`。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2401.01099)的 `arxiv.content`、`findable`、`registered=2024-01-03T02:19:25.000Z` 晚于已见原榜，是旁证而非公开时刻。`eess.AS/new` 的 01-02～04 精确 CDX（HTTP 200）无可用回放；主榜未实见，不妨碍把同一 v1 的可见 CS Cross 事件定位到 01-03 北京时间。没有据此证明所有宿主首发或直接准入。
- **机器人博士论文 `2401.00880`：** [arXiv DataCite](https://api.datacite.org/dois/10.48550/arXiv.2401.00880)显式 `IsVersionOf` [RWTH DOI](https://api.datacite.org/dois/10.18154/RWTH-2023-10508)；后者出自 `rwth.publications`，`findable`，`registered=2023-12-07T11:29:20Z`，另有 `Available=2023-09-20` 日期级字段，不把答辩日期当精确首次公开时刻。[RWTH 公开馆藏](https://publications.rwth-aachen.de/record/972976)确认作者、学位论文、开放 PDF；直取在本端给挑战 HTML，另从可读[校方 PDF 原件](https://publications.rwth-aachen.de/record/972976/files/972976.pdf)与 [arXiv v1](https://arxiv.org/pdf/2401.00880v1)定位到同样的 263 页、题名页、自动机控制器/可达性变体和第 7 章 refinement mapping / 双模拟。当前定点未见可另计增量，作为窗外已有论文的排除样本；不声称两份 PDF 逐字或二进制相同，不要求补 2023 日报。

## 机构有界续核

- [Meta Engineering 一月归档](https://engineering.fb.com/2024/01/)按 article 取唯一正文链接，只三篇：01-29、01-18、01-11；另三篇为 2023 年推荐项，不计入当月结果，无下一页。FAIR 当期研究目录仍未恢复，与 Engineering 可见归档分开记。
- [Qwen 博客最末页](https://qwenlm.github.io/page/9/)实见四个 `entry-footer` 时间：最近邻 01-23 22:13:29 +08:00，另三篇均为 2022 年，仅有回 p8 的翻页链接。结合此前两个仓的本窗 main 空结果，未见注册入口里属于本窗的可见研究、代码变化。
- [DeepSeek LLM v1](https://arxiv.org/abs/2401.02954v1)、[DeepSeek-Coder v1](https://arxiv.org/abs/2401.14196v1)分别在 01-05 18:59:13Z、01-25 14:17:53Z 提交，已晚于本窗；不据此猜测全部站外历史，也不把技术报告和较早模型/代码工件合称一个事件。
- [Kimi 平台更新记录](https://platform.kimi.com/blog/posts/changelog)最早更新标题 04-30，另见[官方回顾](https://platform.kimi.com/blog/posts/kimi-latest)标平台公测 01-31。当窗早期研究目录没有恢复；获可读官方历史说明只重开 Moonshot 行。
- [ChatGLM3 #686 官方 patch](https://github.com/zai-org/ChatGLM3/pull/686.patch)已返回 `80410180c29f9f6b8ef961fdfef0bf79192bfe14` 的单一 `README.md` diff，仅给已列的 6B、6B-Base、6B-32K 加 WiseModel 链接。不是新权重内容证据，不能从链接新增推知外站首次公开日。此前 #692 的代码/模型许可原件判断不变。
- Seed [Research / Blog](https://seed.bytedance.com/en/research)同一公开 API 改 `article_type=2`，US/CN 各跑 0/20/40（20/40 无可见实体），各得到 2 个唯一对象，最早皆是 BJT 10-11（US `00:00:00`、CN `18:04:28`）；各自用本窗 UTC 筛为零，不合并 locale 冒充覆盖量。[方舟模型发布公告](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)从 `window._ROUTER_DATA` 取同标题 DocumentID `1866361` 的 `MDContent`，272 行、28 个八位日期标题（`20241224` 至 `20230628`）；本窗标题无 `20240103`，近邻是 `20240102` 和 `20240112`。`20240102` 的 Skylark2-pro-character-4k v1.0 是独立模型发布事件，按官方日期不搬来本窗，不因这页的编辑/发布元数据较晚而重新归档。

## 剩余来源的恢复边界

- **Anthropic：** [现 News](https://www.anthropic.com/news)返回近年的动态列表，非当期目录。补 `www.anthropic.com/news` 与 `anthropic.com/news` 在 01-02～04 的精确 CDX，均 HTTP 200 空。[官方 Alignment 回顾索引](https://alignment.anthropic.com/)2024 一月仅一项，对应[正式稿 01-14](https://www.anthropic.com/news/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training)；[12-19 公告](https://www.anthropic.com/news/expanded-legal-protections-api-improvements)内 01-01/02 是 Claude API / Bedrock 商用条款生效，不是 01-03 技术发布。仍缺全范围同期 Research/News，不用选集、空 CDX 或后来会议材料证明零发布；只有当期官方可读目录或带可验证公开日期的具名技术正文才重开。
- **智谱：** [当窗主历史](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-02T16%3A00%3A00.000Z&until=2024-01-03T15%3A59%3A59.999Z)的四条其余记录已按 GitHub `commitRoute` 的父提交与 `diffEntryData` 实读。[`f10bbed`](https://github.com/zai-org/ChatGLM3/commit/f10bbedfb47fc26848686e15600b63332680d5c6) 是 README，[`3936934`](https://github.com/zai-org/ChatGLM3/commit/3936934b6a1c863f64f5948b14f705b16097d429) 与 [`6dc056c`](https://github.com/zai-org/ChatGLM3/commit/6dc056cff0eca694afcb46a4907c7024d113fc05) 只改 LICENSE，都属于 #692 合入链。[`0b68b6c`](https://github.com/zai-org/ChatGLM3/commit/0b68b6cd0cc3f3393b2a0104da7f00041090e5dc) 的 first-parent 变更只有 README，第二父为 #686；其邮件 patch 会带出 `affb594` / #677 的旧 Gradio/demo 更新（内页 01-01 提交），不能从这个合并对象倒算为本窗另一次制品发布。已证协议、说明和镜像链接差异，不从它们推模型权重许可或新架构。现 [Research](https://www.zhipuai.cn/zh/research)首屏静态日期最早 2025-12-09，仍有查看更多；[发布说明](https://docs.z.ai/release-notes/new-released)当前列到 2025-09-30。二者不代当期目录，取得有效官方原档才重开机构覆盖。
- **ERNIE：** [英文历史入口](https://ernie.baidu.com/blog/en/)回 HTTP 200，但读到的是当前首页型内容（六个可见日期，最早 2026-04-15）。中文技术博客、英文变体和官网根地址分开跑同窗精确 CDX，均为空。main 日期过滤已核；尚需 01-03 当期技术目录或具名官方正文，当前入口不支持零发布。
- **MiniMax：** [中文技术博客](https://www.minimaxi.com/blog)跳 `www.minimax.cn/blog`，可见带 `time` 条目止于 2025-01-15；[英文技术博客](https://www.minimax.io/blog)可见带 `time` 条目止于 2025-10-27，这些日期只限返回页面。Agent 入口跳转到现行 Code Research；[可定日官方回顾](https://www.minimax.io/news/3-billion-interactions)为 2024-08-31。`minimaxi.com/news`、`www.minimaxi.com/news`、`www.minimax.cn/news` 的 01-02～04 精确 CDX 全为空。可接受恢复是同期技术公告、原 release 或注明公开日期的官方原件，不继续反复拉同一现页或空索引。

## 补主题与补核修订

### 原榜定点分流

- 以原榜三栏实际首尾为上限，按「训练目标/持续学习、分组与位置、生成状态、关系表示/执行、评价与防御」回看了前轮含糊题和近邻。首批之外取精确版 [ScatterFormer](https://arxiv.org/html/2401.00912v1)、[EMGD](https://arxiv.org/html/2401.01054v1)、[Relational DeepSym](https://arxiv.org/html/2401.01123v1)、[Large Legal Fictions](https://arxiv.org/html/2401.01301v1) 与 [CCSR](https://arxiv.org/html/2401.00877v1)；ICCV 2023 的 [MaxDO 原件](https://openaccess.thecvf.com/content/ICCV2023/papers/Lyu_Measuring_Asymmetric_Gradient_Discrepancy_in_Parallel_Continual_Learning_ICCV_2023_paper.pdf)已覆盖并行到达及共享梯度不对称，EMGD 只收新增弹性与重放编辑差额，不计第二次 PCL 起点。其余具名原候选与本轮补判见[报告 §3–4](../../04/README.md#3-候选与判断)。
- 排除样本覆盖：`2401.00897` 前轮独立已核的综述；`2401.01313` 问题分类与既有缓解综述未给新的独立评价；`2401.01312` 基于 CAMEL 的多 persona 对话，题摘未建立角色以外的权限、状态或协议增量；`2401.01280` 是分析引擎的查询等价复用，未提供 LLM 运行时负载证据；`2401.01262` 精确 [v1](https://arxiv.org/html/2401.01262v1) §3–4 是文献/访谈编码和六类建议，不是此前假设的有限人口统计置信界，未给实际 NLP 认证有效性或新可复核定量界；`2401.01089` 科学领域应用保持在暂停范围。此前三层排除保留。以上以身份、完整题摘或必要节判断，不据宽榜样本宣称全网无漏。
- 防御与安全边界：`2401.00870` 的黑箱行为测量不验证持久化日志清除、模型权重遗忘或服务隐私边界；`2401.00991` 与 `2401.00994` 的题摘仅支持有限自设测试的聚合评估线索，未形成可采用的独立运行边界。对应 IEEE DOI `10.1109/csde59766.2023.10487667` / `10.1109/csde59766.2023.10487759` 的出版字段给会议日 2023-12-04，无 online 日期；IEEE 详情未取得，不拿会议/题摘当年证明早正文，也不因日期未知补攻击方法。`2401.01269`、`2312.04469` 与攻击/规避路径不进入复现或操作审阅；只将身份与采用隔离交独立复核。

### 第三栏补判结果

以下以版史确认当窗榜之前可对应的最后提交，上传时刻不作公告时刻。比较对象是确切版本的公开文本、表格和图注，不把同一版重排或未比对的像素算作同图证明。

| 影响范围 | 处理与可核位置 |
| --- | --- |
| AST adapters `2302.14314v1→v2`；ArtGPT-4 `2305.07490v4→v5` | AST 四表内容在受影响计量上不变，Table 2 仅方法引用编号/有无变化，卷积 adapter 及任务身份前提已有；ArtGPT-4 123 个正文/图注项与 13 表均未变。排除版本噪声，不称媒体二进制完全一致。 |
| Multimodality and Attention `2308.06035v2→v3`；InstructAny2Pix `2312.06738v1→v2` | 新的读出/人口对照、逐主体 refinement 分别保留为重要修订；证据位置和反例见 §4，不读更晚终稿。 |
| VGDiffZero `2309.01141v2→v3`；Reward-Augmented Decoding `2310.09520v3→v4` | 前者三表无值变化，方法核心、三个 benchmark 和效果对照保留，正文修改及致谢不二次入选；后者八表相同，84 个正文/图注项只有 related work 的一个段落变化，不见解码机制或成本增量。 |
| Gaining Wisdom `2310.10477v3→v4`；Large Search Model `2310.14587v1→v2` | Gaining Wisdom 八表无变化，摘要与说明改写不据此推出新增防御实验；不提取训练样例或使模型产生有害结果的程序。Large Search Model 新增致谢，四表不变，不是新的线上检索架构或测量。 |
| LLaRA `2312.02445v1→v2`；Rational Sensibility `2312.08702v2→v3` | 前者 156 个正文/图注项与三表相同；后者五表只见 Table 1 指标表头若干箭头省去且所有数字不变，未见新的共情机制或专门反证。 |
| SayCanPay、Jina、Memory Gym、FuseMix、Chiplet Cloud、SPLiCe | 精确前后版见[上文](#六项-replace-的当窗版本)；Jina/Memory Gym/FuseMix 在 §4，SayCanPay 主表和 Oracle 不变，后两项不另计。 |
