# 2023-07-29 Daily：公告、筛选与首批交接

窗口是北京时间 2023-07-28，UTC `[2023-07-27 16:00Z, 2023-07-28 16:00Z)`。本轮作者只持 07-29 日报和本目录。复用已取回的官方 `/new` 原始 HTML 和确版 PDF，不用 Catchup，不访问暂停源，不回写其他日期、学习进度或 Books。

## 原始榜和实际筛选范围

- [CS 的 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230727160000&to=20230728155959&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200&collapse=digest&output=json) 用同一当窗、200 捕获、保留 timestamp/original/digest。作者实取 [00:32:52Z 前榜](https://web.archive.org/web/20230728003252id_/https://arxiv.org/list/cs/new) 为 `Thu, 27 Jul 23`，SHA-256 `5865f3da567fc2d5f0e95ee60a4253afc3de78be36912cbe2f807df364ef0db8`；[00:53:15Z 当期原榜](https://web.archive.org/web/20230728005315id_/https://arxiv.org/list/cs/new) 三头均 `Fri, 28 Jul 23`，SHA-256 `8a210d6c2d4013e23dcebebe886f24107daa4a1e157b7790510bb3e71412a7ae`。同一北京时间自然日内夹住切换，不写成具体论文的发布秒。[14:48:07Z 同期晚榜](https://web.archive.org/web/20230728144807id_/https://arxiv.org/list/cs/new) 作者实取仍为 07-28。
- 原榜重新解析到末项：CS 273 New、48 Cross、169 Replace，共 490 槽；[eess 15:34:47Z](https://web.archive.org/web/20230728153447id_/https://arxiv.org/list/eess/new) 31/24/13，共 68，SHA-256 `b229c27230f3721cd5fe17590a234557521f5970d55216c4fae7ec45d92a5b2a`；[stat 13:35:41Z](https://web.archive.org/web/20230728133541id_/https://arxiv.org/list/stat/new) 10/8/19，共 37，SHA-256 `2b13dd2fbe504d10e232b6a10c75d0e7e88ceaf7cda9356d5692b5f29c34175c`。两副榜三头也是 `Fri, 28 Jul 23`；stat 全页 #18 与 CS #239 为同 ID，不重复计。记录数是槽位不是候选，副榜只按实际主题补检。
- [DataCite 窗口登记](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=1000&page%5Bnumber%5D=1&query=registered%3A%5B2023-07-27T16%3A00%3A00.000Z%20TO%202023-07-28T15%3A59%3A59.999Z%5D) 实取 `total=721,totalPages=1,page=1`。CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 标签并集 231 个 ID，其中 230 个在三榜；唯一额外 [2307.14442](https://arxiv.org/abs/2307.14442v1) 题名明确是胶体自组装控制，按暂缓的专域科学应用排除，不为不影响排除的条目追定日。登记不代真实公告、所有 Replace 或全文覆盖。
- 首轮在 CS 主题投影检查训练数据/后训练、低资源多模态学习、动态输入推理复用、条件序列生成，并定点看检索、评价、视觉与机器人题名；以领域和机制判断，不按整版或词命中送审核。当前只关闭已读对象，初筛结果不是全天候选清单。

## 首批独立校准请求

以下五项读完整同期题摘、取确版 PDF 并读关键段。请非作者优先校准差异、反例、实验人口和可采用范围，不要求额外全文。

| CS 榜位 / 精确版 | 拟采用技术增量与需定点核的证据 |
| --- | --- |
| New #32 [Skill-it! v1](https://arxiv.org/pdf/2307.14430v1#page=6) | 旧做法按数据源固定配比；§3.3/Algorithm 1 用指定目标技能的验证损失及技能联系调整采样，选择本轮学什么，而非重写模型。RedPajama Fig. 7 是同一作者 3B 模型在延续预训练下，1B 追加 token 的曲线高于均匀数据源在 3B token 的点；不是从头训练、三倍墙钟或所有任务的因果证明。技能划分、图估计和验证数据调用另有成本；等预算效应应看相同切片。 |
| New #137 [Pre-training ViTs with Very Limited Synthesized Images v1](https://arxiv.org/pdf/2307.14710v1#page=5) | 先分开数据中的类别原型和训练时的增强/变化，再试公式生成的形状先验能否以每类一个预生成实例支撑预训练。Table 2 的 ViT-T 在 21k 配置 2D-OFDB→ImageNet-1k 为 73.8，真 ImageNet-21k 74.1；ViT-B 比较方向可反。类别、实际训练适配和图像来源不能混同，图像库存少不等训练算量相同比例下降，不从下游微调外推零样本或泛视觉能力。 |
| New #225 [PanGu-Coder2 v1](https://arxiv.org/pdf/2307.14936v1#page=8) | 只核常规代码生成与单测评价。§3 的 RRTF 把单测/教师对多个回答的排序交给训练，区别直接把单一得分当优化目标。Table 2 同设置的采样 HumanEval pass@1 为 61.64，Table 3 贪心是 62.20；摘要 62.20 与贪心列相合，不和 n=200 的采样列合并。底座、任务数据和目标一起变，跨论文结果也不是严格配对，不把这份结果当排序损失的纯因果或安全能力。 |
| New #239 [Incrementally-Computable Neural Networks v1](https://arxiv.org/pdf/2307.14988v1#page=6) | §3 将中间向量量化为可复用码，改动输入后只在状态实际改变时传播或复算，不是普通追加式 KV。Table 1 OPT-125M 的 IMDB accuracy 94.4，VQ-OPT h=2 为 90.3、h=4 为 91.6；Table 2 的 `12.1×` 是 500 个维基编辑切片上的理论算术量比，不是硬件墙钟。码逻辑、变更传播、排布、重算和 refit 都有费用，长输入/深模型/生成任务还需独立验。 |
| New #260 [TEDi v1](https://arxiv.org/pdf/2307.15042v1#page=8) | §3 在动作缓冲中的不同帧位置维持不同扩散噪声，干净端提交后把新噪声补在末端；这是跨帧进度的分工，不是每生成一帧都把噪声完整去掉。Table 1 55 人的感知选择：多样性本法/MDM 34/12、质量 33/17，质量栏没有 MVAE；这是投票不是轨迹真值或墙钟。§5 仍明确从纯噪声到干净帧要走去噪链，不作机器人控制、无限有效因果状态或实时 SLA 证据。 |

代表性排除：#284 [领域医疗任务](https://arxiv.org/abs/2307.14398v1)题名明确、只做范围筛选；#28 [数据受限生成综述](https://arxiv.org/abs/2307.14397v1)读完题摘，仅分类与缺口梳理，未提供本窗新系统机制或反证；#189 [ArcGPT](https://arxiv.org/abs/2307.14852v1)读完题摘，为档案语料适配和专域榜，未见可迁移的新训练/运行时机制。另请抽验 #239 的跨榜去重，不把重复槽当独立结果。暂不提前关闭 #156/#251/#263 的相关命题。

## 已查机构入口及续跑

- [OpenAI News RSS](https://openai.com/news/rss.xml) 实取并解析 UTC `pubDate`，本窗 0；近邻为 07-26 07:00Z [Frontier Model Forum](https://openai.com/index/frontier-model-forum)和 08-01 07:00Z [workshop proceedings](https://openai.com/index/confidence-building-measures-for-artificial-intelligence)。Research 独立旧目录精确窗 200 CDX 无返回；RSS 不代该目录。
- [Meta Newsroom 原查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-27T16:00:00&before=2023-07-28T16:00:00&per_page=100&_fields=link,date_gmt,title)实际 `[]`；旧 FAIR `research.facebook.com/publications/` CDX 为空，不能据新闻切片判 FAIR 全无发布。另实跑 Anthropic、Qwen、DeepSeek、Moonshot、ERNIE 博客、MiniMax 现列旧域精确窗 200 CDX，均空；需用各自可读作者入口补证，不以空响应作来源终态。
- 当前停点：[首批独立回执](FIRST_BATCH_INDEPENDENT.md)五项已回写；[后批确版证据](FOLLOW_ON.md)收束 #62、#156、#251、#263 及 #339/#374/#387/#429/#460，分开四项后批纳入和明确排除，待非作者验。eess #42 是 CS New #114，stat #18 是 CS New #239；副榜不重复计。机构实际分页、时间线与可恢复条件在 [SOURCE_STOPS](SOURCE_STOPS.md)，不沿宽榜派新正文队列。仅 [Skill-it! 的 Ch27 单段](BOOKS_AUTHOR.md#唯一拟增段skill-it)拟送独立 PRE，作者未触 Books。
