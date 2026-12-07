# 2026-08-06｜8 月 5 日自然日补漏

2026-11-21 17:25–17:34（UTC+08）。只处理增量，不重跑原窗、不重判相邻日报。原报告完整原样保存在[补查前档案](./baseline-before-supplement-20261121.md)，补前 SHA-256：`5d5b43ac922f84c758bd7965f1c5013199c7a466cea692d7d110ee04ed0ec6bd`。

## arXiv 入口与止点

按 [arXiv 公告规则](https://info.arxiv.org/help/availability.html)，工作日截止用纽约夏令时；8 月 5 日北京时间晨间公告在纽约时间 8 月 4 日晚，区别于原窗的北京时间 8 月 6 日晨间公告。用官方月列表只导航差额；首公开逐项确认。查询模板：`https://arxiv.org/list/{category}/2026-08?skip=0&show=1000`。该页身份按月内 ID 排列而非历史公告；相关题名止于 `2608.02570–2608.04040` 导航包络，包络不能为任何单篇定日，也不是公告全量分母。

| 标签切片 | 主题与入口 | 第一页实际止点 |
| --- | --- | --- |
| cs.CL / cs.LG / cs.AI | [CL](https://arxiv.org/list/cs.CL/2026-08?skip=0&show=1000)、[LG](https://arxiv.org/list/cs.LG/2026-08?skip=0&show=1000)、[AI](https://arxiv.org/list/cs.AI/2026-08?skip=0&show=1000)：context/cache、pre/post-training、distillation、tool use、Agent evaluation | 1000/1000/1000；末 ID 20359/14102/13409 均越过导航包络，未翻下一页 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | [DC](https://arxiv.org/list/cs.DC/2026-08?skip=0&show=1000)、[AR](https://arxiv.org/list/cs.AR/2026-08?skip=0&show=1000)、[PL](https://arxiv.org/list/cs.PL/2026-08?skip=0&show=1000)、[OS](https://arxiv.org/list/cs.OS/2026-08?skip=0&show=1000)、[PF](https://arxiv.org/list/cs.PF/2026-08?skip=0&show=1000)：MoE、GPU compiler、近存、训练功耗代理 | 381/206/133/33/94，首屏含各自包络，未把整页变成题摘队列 |
| cs.CV / cs.RO | [CV](https://arxiv.org/list/cs.CV/2026-08?skip=0&show=1000)、[RO](https://arxiv.org/list/cs.RO/2026-08?skip=0&show=1000)：多模态压缩/编辑、World Model、VLA 条件/后训练 | 1000/1000；末 ID 10588/09730 越过包络；通用视觉、普通控制与领域应用未扩池 |
| cs.IR / cs.MA | [IR](https://arxiv.org/list/cs.IR/2026-08?skip=0&show=1000)、[MA](https://arxiv.org/list/cs.MA/2026-08?skip=0&show=1000)：RAG、检索、memory/协作与证据谱系 | 493/333，首屏已包含包络 |

交叉出现只读一次；按标题语义查 query-/task-conditioned cache、draft/verification、expert、post-training、DLM、GPU/kernel、token compression、experience/state、retrieval/grounding，另对 OmniPack、CALVER、Buffalo 和延迟 arXiv 注册条目具名恢复。搜索和 [HF Aug 5](https://huggingface.co/papers/date/2026-08-05) 不作为日期或性能证明。无关题名不变成逐项关闭的工作，也不宣称互联网全量召回。

### 已处理事件与代表性排除

- [8 月 5 日日报](../../05/README.md) 只点查具名身份，包括 SeedRealtime、Muse、AnchorKV `2608.02901`、OPTD `2608.02942`、AcceptMoE `2608.02989`、dedup `2608.03089`、LLaDA MoE v2 `2608.03457`、Disaggregation Pay? `2608.03741`、Oilbird `2608.03839`、跨模型 KV `2608.03893`、Resume Means Resume `2608.03836`；正面证据留原归档。KARAT `2608.03555` 另有 [Ch54 的既有采用记录](../../../../../books/part-05-inference-system/54-gpu-memory.md)写 `Daily 2026-08-05`，但未找到对应日报入选行；不改旧书注，不以此阻止补录。对应书稿正文的下推机制实际存在，故处置为已有覆盖。TAOT 同理：Ch21 有正文，但未找到对应日报入选项。
- [WorldExam `2608.02603`](https://arxiv.org/abs/2608.02603)：同样核 DataCite 结果为北京时间 08-04，且有 [08-04 已有候选](../../04/README.md)。
- [Quo Vadis `2608.02713`](https://arxiv.org/abs/2608.02713)：完整题摘显示主要重命名/分类 proxy，未提供新执行机制或足以纠正旧边界的对照。
- [BBOWP-Bench `2608.02612`](https://arxiv.org/abs/2608.02612)：完整题摘为自然语言黑盒优化建模任务基准，领域任务结果未改变本项目的模型/系统选择。
- [Sequential game memory `2608.03420`](https://arxiv.org/abs/2608.03420)：表面改写有助诊断策略记忆，但反思规则改善只在井字棋展示，不建立新的记忆执行或验收边界。
- [Mobile RAG selection `2608.03148`](https://arxiv.org/html/2608.03148v1)：§3–6 / 表 1–3。组合 hidden/routing/chunk 特征与小 MLP；局部证据标签有效，但未提供足以改变端上完整运行判断的结果。
- [WorldCup Arena `2608.04008`](https://arxiv.org/abs/2608.04008)：提前冻结预测提供已知的时间隔离，热门队基线与模型错误相关性只支撑该体育任务，不写成一般无泄漏或模型比较能力。
- `2608.02711`、`2608.02958`、`2608.03092`、`2608.03276`、`2608.03421`、`2608.03447` 当前 abs 有较晚提交，查看 v1/current 题摘及版本提示；不把后来修订数字或措辞回投。入选评价严格固定 v1，明示纠错或撤回影响采用时才定点重开。

## 机构差额与按需触发

按每日主题核原档案 §2 官方入口及 Aug 05 的具名线索。检索锚点为 `2026-08-05` / `August 5, 2026` / `2026/08/05`；站点限定、近邻日期用于定位，不把搜索无返回当成无发布。

- OpenAI：[Economic Research Exchange](https://openai.com/index/introducing-the-openai-economic-research-exchange/) 的 Aug 05 更新是 cohort，不是模型训练研究。[官方事故时间线](https://openai.com/hugging-face-incident-and-misalignment/)提到美国 Aug 05 的 Black Hat 会谈；不把会谈日期当成本日新公开研究正文，只核身份/日期，未采集操作性案例细节。
- Anthropic：[Research](https://www.anthropic.com/research) 的原近邻 Jul 28/Aug 10 复用；[Claude model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations#2026-06-05-claude-opus-41-model) 明确 Opus 4.1 是 6 月 5 日通知、8 月 5 日既定退役，不是本窗新增设计。旧 eval 跑法不能直接换模型。
- DeepMind/Google：[道德图灵测试](https://deepmind.google/research/publications/118955/) 测参与者对来源的感知与认同；查 [Google Research pubs](https://research.google/pubs/) Aug 05 主线命中，未增加技术原件。Meta [Muse](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) 和 Seed [SeedRealtime](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction) 定点归并，留原日报。
- Qwen：[Qwen3.8](https://github.com/QwenLM/Qwen3.8) 官方公告 27B 权重 Aug 14 开放，HF repo 创建日不能代替发布。[QwenCloud news](https://www.qwencloud.com/news) 的 Max、Image-3.0-Pro 分别有 Aug 03、Aug 11 的发布公告；[模型变更日志](https://docs.qwencloud.com/changelog/models) 的 Image-3.0 接口日期是 Aug 04，不认定为 8 月 5 日新增技术正文。
- DeepSeek：[官方卡片与报告目录](https://deepseek.com/en/transparency/)，Moonshot：[Kimi Blog](https://platform.kimi.com/blog) / [MoonshotAI](https://github.com/MoonshotAI)。按日期与模型/Agent 题材未新增具名原件；搜索不证明所有仓库历史无变动，保留旧窗证据。
- 腾讯混元：旧目录 Jul 21→Aug 11 邻接是原窗记录；不重试此前已停止的目录会话，不以任何替代路径补目录证明。本日独立发现的 [Buffalo 论文](https://arxiv.org/abs/2608.02711) 和[作者机构发布记录](https://github.com/Tencent-Hunyuan/Hunyuan3D-Buffalo1.0) 明确标记 `2026.08.05` 发布 paper 和 project page；只支持该事件。arXiv 组合界跨日，不能单独定日。
- Z.ai：[Research](https://www.zhipuai.cn/zh/research) 的相邻 GLM-5.2 Jun 16 / GLM-5.3 Aug 14，[官方版本入口](https://docs.z.ai/release-notes/new-released) 未发现 Aug 05 的具名新机制。百度 [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、小米 [MiMo](https://mimo.xiaomi.com/)、[MiniMax Blog](https://www.minimax.io/blog) 只查主线/日期差额；MiniMax 邻接 Jul 31 H3 / Aug 13 Music 3.0，另两处未发现具名新原件。
- 按需：没有定位到确切在本窗新发布的 MLSys/USENIX 论文批次或重要版本接口；OpenReview 只按 MemArena 日期恢复触发，详见缺口，不扩大扫描。

## 独立终审

`root` 非本日作者。用同一 [DataCite 登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-04T16%3A00%3A00Z%20TO%202026-08-05T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) 实取两页 1000 + 407，登记序列 `02604–04010`，01:53:38Z～02:26:06Z，独立约束作者所用 12 类官方题目导航停止点。1407 是日期导航不是候选表。20 个新增事件的 v1 界服从本月发号及同日规则；[Buffalo 正文的作者发布记录](https://github.com/Tencent-Hunyuan/Hunyuan3D-Buffalo1.0)独立标 08-05，不能硬将该 arXiv 跨日包络写为证明。另三条具名较早提交日期不凑批次，明确保留。

复核 §3/§4 新增 21 条的实际全部必要命题及对照。KARAT 与 TAOT 分别回读 Ch54 异构近存和 Ch21 专家副本计划正文，非仅附注；ASD 区分弱验证容差与实际提交前缀、OmniPack 仅固定模型的两级选择而 所报 FLOPs 不等普适服务延迟，CALVER 核同候选池下结构谓词与自洽投票分责。MFU 的低 batch 反例不作其它 GPU 功率模型；`GDPevo` 只支持预先定义的规则重组评估，不以公司任务名证明线上 Agent 自演进。领域排除抽检含 on-device RAG、体育预测和单一玩具记忆，不以主题词代替技术判断。复读原有和新表，原 15 行及 §4 原块原样保留。未新增 Books；修正两处证据不够支持日级目录已查的结果，明确 Hunyuan 与日级日期的保留条件。V3 与范围内差异检查通过。

终审期间补点查导航最后一条 [ParVL 2608.04010v1](https://arxiv.org/html/2608.04010v1)：§3 与 Tables 1–2 在同一 SFT 配方中让 vision/LLM 分支复用参数，实验维持小参数增量但没有等 FLOPs 隔离视觉与语言算力分配；若干通用任务退化，主要差额来自增加分支的已知质量／预算曲线。等预算下的归因仍未闭，不作为能变更当前架构选择的入选材料。其 DOI 日期界落在 08-05 BJT；不改变原报告或跨日归属。

## arXiv 公开日期原始字段

下表 DOI 均回到原始 DataCite API，登记方 `arxiv.content`，publisher `arXiv`，状态 `findable`，`Submitted` 和 `dateInformation=v1` 与 arXiv 版本记录核对。除另述外，`Submitted` 经公告规则得到最早界 2026-08-05 00:00 UTC，`registered` 为最晚界，两界均换算至北京时间 08-05。按[字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)不用 `created` 当登记或发布时间。本次复算不证明全球首次公开或代替具名早稿核查。

| DOI 原件 | 唯一 Submitted v1 (UTC) | registered (UTC) | 北京自然日 / 处置 |
| --- | --- | --- | --- |
| [2608.02603](https://api.datacite.org/dois/10.48550/arXiv.2608.02603) | `2026-08-03T17:59:54Z` | `2026-08-04T04:29:27Z` | 08-04：已有归属 |
| [2608.02611](https://api.datacite.org/dois/10.48550/arXiv.2608.02611) | `2026-05-19T17:29:51Z` | `2026-08-05T01:53:48Z` | 跨日：未定 |
| [2608.02613](https://api.datacite.org/dois/10.48550/arXiv.2608.02613) | `2026-05-20T17:07:32Z` | `2026-08-05T01:53:50Z` | 跨日：查作者早期正文 |
| [2608.02625](https://api.datacite.org/dois/10.48550/arXiv.2608.02625) | `2026-07-21T17:58:10Z` | `2026-08-05T01:54:07Z` | 跨日：未定 |
| [2608.02711](https://api.datacite.org/dois/10.48550/arXiv.2608.02711) | `2026-08-03T17:57:11Z` | `2026-08-05T01:56:06Z` | 作者官方发布 08-05；不据此判 arXiv 公告 |
| [2608.02958](https://api.datacite.org/dois/10.48550/arXiv.2608.02958) | `2026-08-03T23:46:39Z` | `2026-08-05T02:01:52Z` | 2026-08-05 |
| [2608.03052](https://api.datacite.org/dois/10.48550/arXiv.2608.03052) | `2026-08-04T03:05:47Z` | `2026-08-05T02:04:00Z` | 2026-08-05 |
| [2608.03071](https://api.datacite.org/dois/10.48550/arXiv.2608.03071) | `2026-08-04T03:36:41Z` | `2026-08-05T02:04:25Z` | 2026-08-05 |
| [2608.03092](https://api.datacite.org/dois/10.48550/arXiv.2608.03092) | `2026-08-04T04:08:08Z` | `2026-08-05T02:04:54Z` | 2026-08-05 |
| [2608.03148](https://api.datacite.org/dois/10.48550/arXiv.2608.03148) | `2026-08-04T05:26:25Z` | `2026-08-05T02:06:14Z` | 08-05：未过贡献门 |
| [2608.03276](https://api.datacite.org/dois/10.48550/arXiv.2608.03276) | `2026-08-04T07:51:37Z` | `2026-08-05T02:09:09Z` | 2026-08-05 |
| [2608.03316](https://api.datacite.org/dois/10.48550/arXiv.2608.03316) | `2026-08-04T08:23:57Z` | `2026-08-05T02:10:04Z` | 2026-08-05 |
| [2608.03421](https://api.datacite.org/dois/10.48550/arXiv.2608.03421) | `2026-08-04T10:12:54Z` | `2026-08-05T02:12:30Z` | 2026-08-05 |
| [2608.03447](https://api.datacite.org/dois/10.48550/arXiv.2608.03447) | `2026-08-04T10:45:24Z` | `2026-08-05T02:13:05Z` | 2026-08-05 |
| [2608.03506](https://api.datacite.org/dois/10.48550/arXiv.2608.03506) | `2026-08-04T11:45:46Z` | `2026-08-05T02:14:33Z` | 2026-08-05 |
| [2608.03537](https://api.datacite.org/dois/10.48550/arXiv.2608.03537) | `2026-08-04T12:15:28Z` | `2026-08-05T02:15:15Z` | 2026-08-05 |
| [2608.03555](https://api.datacite.org/dois/10.48550/arXiv.2608.03555) | `2026-08-04T12:25:45Z` | `2026-08-05T02:15:40Z` | 08-05：补录日报，Books 已有覆盖 |
| [2608.03632](https://api.datacite.org/dois/10.48550/arXiv.2608.03632) | `2026-08-04T13:17:30Z` | `2026-08-05T02:17:25Z` | 2026-08-05 |
| [2608.03660](https://api.datacite.org/dois/10.48550/arXiv.2608.03660) | `2026-08-04T13:40:03Z` | `2026-08-05T02:18:03Z` | 2026-08-05 |
| [2608.03676](https://api.datacite.org/dois/10.48550/arXiv.2608.03676) | `2026-08-04T13:50:22Z` | `2026-08-05T02:18:25Z` | 2026-08-05 |
| [2608.03764](https://api.datacite.org/dois/10.48550/arXiv.2608.03764) | `2026-08-04T14:51:56Z` | `2026-08-05T02:20:25Z` | 2026-08-05 |
| [2608.03796](https://api.datacite.org/dois/10.48550/arXiv.2608.03796) | `2026-08-04T15:11:45Z` | `2026-08-05T02:21:12Z` | 2026-08-05 |
| [2608.03812](https://api.datacite.org/dois/10.48550/arXiv.2608.03812) | `2026-08-04T15:23:42Z` | `2026-08-05T02:21:34Z` | 2026-08-05 |
| [2608.03880](https://api.datacite.org/dois/10.48550/arXiv.2608.03880) | `2026-08-04T16:17:53Z` | `2026-08-05T02:23:08Z` | 2026-08-05 |
| [2608.03930](https://api.datacite.org/dois/10.48550/arXiv.2608.03930) | `2026-08-04T17:02:34Z` | `2026-08-05T02:24:16Z` | 2026-08-05 |
| [2608.04007](https://api.datacite.org/dois/10.48550/arXiv.2608.04007) | `2026-08-04T17:59:21Z` | `2026-08-05T02:26:02Z` | 2026-08-05 |
| [2608.04008](https://api.datacite.org/dois/10.48550/arXiv.2608.04008) | `2026-08-04T17:59:55Z` | `2026-08-05T02:26:04Z` | 08-05：未过贡献门 |
