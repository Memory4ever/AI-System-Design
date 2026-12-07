# 2024-01-25 Daily｜发现与首批准入

接力 `ASD-DAILY-2024-0102-RELAY`。来源窗北京时间 2024-01-24。

[20240124051702 原榜](https://web.archive.org/web/20240124051702id_/https://arxiv.org/list/cs/new) H1 Computer Science、dateline 和段头 Wed, 24 Jan 24，New 1–306、Cross 307–347、Replace 348–562，562 个唯一 ID，无剩余页。SHA-256 `6236d6bc5ba8bfc8c880d0fbdb13ac1722a6d0e5f2753aef8b969584f187f4fc`。按模型训练、推理、媒体生成、工具与能力测量主题筛题名补漏，并读相关题摘；不以榜大小当已处理材料量。

| 记录 | 初判及采用边界 |
| --- | --- |
| [N5 DataComp 过滤组合](https://arxiv.org/abs/2401.12225v1) | 拟入选；把对象级信号与多个弱过滤独立组合，对照单过滤、数据尺度和数据留存；不只拿名次。 |
| [N17 扩散后训练](https://arxiv.org/abs/2401.12244v1) | 拟入选，深入；多类奖励的更新改变原生成分布，分开普通图像的偏好、构图和多样性以及收集/更新预算。 |
| [N125 BiTA](https://arxiv.org/abs/2401.12522v1) | 拟入选，深入；双向 adapter 对多个空位并行产生候选，树复核；精确改写是否等价必须限定贪婪路径，并核实际批量和 token 费用。 |
| [N232 不确定性排名](https://arxiv.org/abs/2401.12794v1) | 拟入选；准确率类似模型排序可因置信度而变，须分开原分数、校准与合成指标的选择性。 |
| [N242 Dynamic Layer Tying](https://arxiv.org/abs/2401.12819v1) | 拟入选；训练时动态重做层是否共享，不是静态减少深度，核保留 forward、优化器状态和搜索成本。 |
| [N287 Lumiere](https://arxiv.org/abs/2401.12945v1) | 拟入选，深入；每次 denoiser 对全时域作分层处理，不等整段视频一步取样。与关键帧插值对照时分离运动一致性、过渡、低分辨率生成和后级放大成本。 |
| [N289 结构递归](https://arxiv.org/abs/2401.12947v1) | 拟入选；同任务在加深嵌套和刻意改变训练支撑时检验“学到递归”与拟合捷径，范围限实验语法。 |
| [N296 Chatterbox](https://arxiv.org/abs/2401.12961v1) | 拟入选；生成节奏与传输节奏不同，在同模拟网络比较 token 用户可见停顿及冗余；不作网络攻击或现实复现。 |
| [N298 AutoRT](https://arxiv.org/abs/2401.12963v1) | 只待重要差分：DeepMind [01-04 作者介绍](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/)及[原论文入口](https://deepmind.google/research/publications/48151/)已有公开记录，不能重报首发。两摘要所述部署/数据结果口径不全同，须取同期正文定位差额后再判断，不用当站后更新摘要替代同稿。 |
| N4/N16/N145/N266 | 代表排除；EDA 和可解释性综述未给首批新增通用机制，不因分类入选；攻击材料不展开。 |
| R407/R414/R438/R459 | 待精确替换。须定位哪个版本于本日出现、前后核心证据差，分别关心树验证数值合同、量化 outlier、语音码本职责与检索对长上下文的边界。 |

机构项仍只保已知原件：OpenAI [RSS](https://openai.com/news/rss.xml)所载 Embeddings/API 公告为 01-25，不导入 01-24。Google 此窗作者稿 Lumiere 与项目页应按同家族去重，不重复评分。未完成其它机构、实际按需触发、余项与非作者校准；混元继续暂停。

## 作者续查与首批交接

2026-12-04T09:16:09+08:00 续查。来源窗为北京时间 2024-01-24，UTC `[2024-01-23 16:00, 2024-01-24 16:00)`。复算缓存正文而非文件名：H1 为 Computer Science，dateline 明写 announced Wed, 24 Jan 24，页首、页尾均为 1–562，页容量 2000、没有更后一页；562 个位置与 562 个 arXiv ID 均唯一，SHA-256 与上一段一致。

| 段 | 实数和首尾锚点 |
| --- | --- |
| New | 306；#1 2401.12220 → #306 2401.12979 |
| Cross | 41；#307 2401.12064 → #347 2401.12974 |
| Replace | 215；#348 1411.3603 → #562 2401.12094 |

最小送审批为 N5/N17/N125/N232/N242/N287/N289/N296 八个 v1，均从上述 New 逐条读完整题摘，按榜公告日，不拿提交日替代。另读 N4/N16/N145/N266 完整题摘供分层排除校准：N4、N266 是领域 EDA/解释机制归纳，尚无独立新对照；N145 不保留操纵方法，只核原作所讨论的推荐场景是否有可转移防御结论；N16 有明确的防御失败信号，单独定点核对，不按普通排除关闭。N298 不是首发，四个 Replace 亦未进首批准入。

### 首批准入回执与冻结缓存

主会话（非本日报作者）已在同期官方原榜逐项读完 N5/N17/N125/N232/N242/N287/N289/N296 的完整题摘，八项贡献准入通过；N4/N266 的排除经主会话确认。N145 不再展开；N16 只核防御失败是否出现本窗有据增量，不提供任何利用或复现。深读边界：BiTA 只核同路径 greedy；Lumiere 的整段时域是每次 backbone 前向，不是整个采样一步；传输端 token gap 不等同模型 TPOT。此回执只覆盖准入与这些边界，N242 日期去重仍单独判。

主会话（非本日报作者）随后独立从确版复核首批归窗的六个 New（N17/N125/N232/N287/N289/N296）及六个 Replace（R392/R407/R414/R438/R459/R461）的必要原文，同意证据边界。随后已点核第二批当前正文并指出 R506 表 8 串列和 DDMI 的潜空间表述；作者据缓存确版修正。这里记录主会话的分批回执，不是人工用户复核、Books 独立总验收或 §6 日签。

本机缓存目录 `/private/tmp/asd0125-source.4hI2c0/`：冻结榜名 `20240124-20240124051702.html`、SHA-256 `6236d6bc5ba8bfc8c880d0fbdb13ac1722a6d0e5f2753aef8b969584f187f4fc`，与共享源文件相同。首批确版为 `2401.12225v1.html`、`2401.12244v1.html`、`2401.12522v1.html`、`2401.12794v1.html`、`2401.12819v1.html`、`2401.12945v1.html`、`2401.12947v1.html`、`2401.12961v1.html`。上述六组已投影修订也保留父子版 HTML；`llama-5100.patch` 精确提交同 §4；同目录有实际可取的机构回放、AutoRT 两份 PDF 及 N242 早发判断依赖的论坛快照 `dlt.html`。保留 URL 和确版身份，不把临时目录当持久原件依赖。

可先复核的作者证据锚点（不代替独立准入或证据验收）：

- **N125 BiTA** [确版 §3–4、Table 1/2](https://arxiv.org/html/2401.12522v1#S4.T1)：表 1 是 greedy chat 堆栈，MT-Bench 的 70B 作者结果为 2.72×。表 2 在 7B 并无两项外部 draft 对照，Medusa 跨设置图也不当受控因果；须核同前缀 greedy 验证、底座执行与草稿费用，不推随机采样等价或并发 SLO。
- **N287 Lumiere** [确版 §3、§5.2/Table 1](https://arxiv.org/html/2401.12945v1#S5)：全时域指低分辨率去噪 backbone 每次遍历整段，不是一步采样，也仍有 spatial super-resolution。作者用 80 帧/16 fps；UCF101 FVD/IS 协议只用 16 帧，不直接验证长程运动，SVD 的 FVD 242.02 低于本作 332.49。用户偏好与 FVD 不同分母；只核普通物体/场景，不取仿冒样例。[作者项目页](https://lumiere-video.github.io/)指回同稿，页本身未标可核日期，不另计。
- **N296 Chatterbox** [确版 §3.3、§4.2–4.3/Figs. 5–7](https://arxiv.org/html/2401.12961v1#S4)：用户侧 inter-token gap 超 200 ms 的等待占比不是模型 decode 或 TPOT。默认 400 ms RTT 模拟中分别较 TCP 和包重复降低 71.0%/31.6%；由仿真平台抓取到达轨迹驱动的另组模拟为 27.4%/18.0%，不是生产干预。较长 RTT 增加冗余，长损失窗口可能装不下待确认 token；不外推网络、字节或 SLO 保证。

## 机构原件与按需触发

- OpenAI 实读 [01-21 回放](https://web.archive.org/web/20240121032655id_/https://openai.com/research)和 [01-31 回放](https://web.archive.org/web/20240131194027id_/https://openai.com/research)的 Research Papers 段，后者实取原样响应为 gzip、解压后是 Research index，排序首项分别为 2023-12-14 与 2024-01-31；后者下两条为 12-14，无当窗可见条目。不把选列等同当月历史全档。[官方 RSS](https://openai.com/news/rss.xml) 实读 1,444 个可解析的 `pubDate`，用 UTC 左闭右开边界查为 0；[产品公告原文](https://openai.com/index/new-embedding-models-and-api-updates/)是 01-25。
- Anthropic 实读 [01-19](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)及[01-28](https://web.archive.org/web/20240128223818id_/https://www.anthropic.com/research) Research，实际各 200，可见研究卡最新日期同为 01-14；页内占位“无结果”不是证据。同窗技术主题定点未恢复其他具名原件；重开需同期 News 可读列表/单篇。Meta [01-19](https://web.archive.org/web/20240119190824id_/https://ai.meta.com/research/)与[01-29](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/) 只见精选板块，首尾为 NLLB 与图像检索 backfilling，中间无日级发行顺序；重开需同期按日原件或具名披露。
- Google [Blog 月档](https://research.google/blog/2024/01/)可见日期集合 01-08、11、12、18、23、26、31，至月档末，不能据此覆盖 Research Publications。Lumiere 指回同一 arXiv 家族。第二轮确认 [N230 ASR](https://arxiv.org/html/2401.12789v1) 是普通语音识别受测条件；[Google 会议入口](https://research.google/conferences-and-events/google-at-icassp-2024/)是后来同稿报告，不另作本窗事件。
- Qwen 旧博客第 8 页末项 01-25、第 9 页首项 01-23；[Introducing Qwen](https://qwenlm.github.io/blog/qwen/)的 `datePublished` 为 `2024-01-23T22:13:29+08:00`，不是本窗。DeepSeek [01-13 回放](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)只有官网入口；[DeepSeek-Coder v1](https://arxiv.org/abs/2401.14196v1)在今窗后才提交，见[2024-01-26 原榜 #215](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new#item215)。独立权重或报告另取其准确释放记录，不由提交/仓库存在反推。Kimi 01-29 回放仅产品页、现[平台发布记录](https://platform.kimi.com/blog/posts/changelog)无可见 2024 段；复开要同期独立技术目录或具名原文。
- Z.ai 现 [Research](https://www.zhipuai.cn/zh/research) 200，目标日最近 Wayback 定位 2026-06-28；[ChatGLM3 作者仓](https://github.com/zai-org/ChatGLM3)未定位 01-24 同名发布，系列[技术报告](https://arxiv.org/abs/2406.12793v1)是六月。ERNIE [现站](https://ernie.baidu.com/blog/zh/)非 2024 日级目录，千帆记录限产品，尚未见窗内原始技术披露。MiniMax 中文 API p9 `hasMore=false`、最早 2024-10-23T09:11:47.380Z；英文/具名 abab6 检索未得到同期带日期官方报告。分别需要同期 Research、技术博客切片或具名原文才补齐，不借邻近官方入口判零。
- Seed 2024 论文升序 US 0/20/40 页实返 18/17/12，末页 false、声明 52；首个实返为 01-19，第二个为 02-23，均不入窗，且缺少一部分目录对象。CN 同 token 直到 40 无对象；博客 US 到 20 结束、CN 到 40 结束，各实返两条（10/12 月）。只记目录公开字段，等补齐对象或恢复到具名同期正文。
- llama.cpp [主线日期页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-23&until=2024-01-25)的应用数据含 16 个不同 commit，起止游标为 0/15，两个分页标记均 false；按 commit 时间转 UTC 后本窗 3 个。上一窗近邻为 01-23 13:50:56Z 的 Metal 支持变动，下一为 01-24 22:18:15Z 的 AMD HIP 纠错，均窗外。两条 01-24 12:39:29Z 的 Nix 构建环境调整只改开发套件配置。唯一实质候选 [#5100](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5100) `merged_at=2024-01-24T11:48:15Z`，精确 SHA `1387ea21178f9f154944013d4dd9764b54c69deb`；只核[补丁](https://github.com/ggml-org/llama.cpp/commit/1387ea21178f9f154944013d4dd9764b54c69deb.patch)，不核整个项目历史或宣称有发布包。

## 首公开与排除的定点处置

- **AutoRT N298**：[01-06 00:16:14Z 原样回放 PDF](https://web.archive.org/web/20240106001614id_/https://auto-rt.github.io/static/pdf/AutoRT.pdf) 200，SHA-256 `2f48f548983cba88293fa8b6dd08d354dc901af916dbf18758f0220f38ade7b3`；[arXiv v1](https://arxiv.org/pdf/2401.12963v1) SHA-256 `27573a494e4f8a6456edd01a2b77cb9d7e44edf1a6329cc659fff30c73136e4b`。两份均 26 页，逐页可提取文字 pp.2–26 一致，p.1 只见 arXiv 页边标记。原稿已含 77k 规模和主要评价，连同 01-04 作者说明足以否定本窗首发，当前没有可见关键文字差额，不断言图像像素/附件相同。若有具名新增图表或实验差异，只复核该位置。
- **DataComp N5**：贡献准入不变，归窗在深读中改判。v1 脚注明载 2023 ICCV TNGCV 工作坊公开记录，[作者索引](https://ch-shin.github.io/)与[作者旧稿](https://pages.cs.wisc.edu/~fredsala/DataSelection.pdf#page=5)相符，也取 [arXiv 确版 PDF](https://arxiv.org/pdf/2401.12225v1)。同题同作者；旧稿已写对象检测、弱监督过滤组合、T1/T2 和 medium 结果。固定 3.84M 的 CLIP vs 对象组合为 ImageNet .051/.054、mean .173/.164；T2 全 OD 组合 .169、部分 OD + 原规则 .180，子集量不同；medium .305/.342 也保持。当前正文/附录可见差额为排版、引文和阐述，不重列为本窗证据事件。复开仅针对能定位的本窗实质实验或机制差分；不把 PDF 创建日期当公开时刻。旧稿、作者另一镜像及 arXiv 版已缓存为 `datacomp-univ.pdf`、`datacomp-workshop.pdf`、`datacomp-v1.pdf`。
- **Dynamic Layer Tying N242**：[精确论坛 02-27 原样回放](https://web.archive.org/web/20240227062816id_/https://openreview.net/forum?id=d4uL2MSe0z) 实取 200，SHA-256 `426be4d99895085e770a77492f10a9f3e2038a17f482b87ed761eb0ef01a68ab`。同题同作者，主 note `readers=["everyone"]`、`odate=1697213872796`（2023-10-13 16:17:52.796Z），`pdate=1705411017440`（2024-01-16 13:16:57.440Z），页面显示 02-18 后改。否定本窗首发；晚期 PDF 不替代早版精确差分。现论坛挑战、公开 notes 查询 HTTP 403，停止重复请求。仅以可取的本窗前附件与当窗 arXiv 关键差分再判断。
- **BadChain N16**：作者团队[研究记录](https://sites.google.com/view/safeaicpslab)记 2023-12 工作坊发表，[较早工作坊原件](https://openreview.net/pdf/4762e16f497fca912d6bd80761a76eeeb44d3353.pdf)已报告两类防御总体不足。当前 v1 的防御结果还明确要求看正常任务准确率的损失，不能由单侧下降批准部署。已否定本窗首发；未取得可复查的旧版防御表逐格差额，不断言数值或人口相同，不以防御局部结果支撑新增候选。只以旧版确切防御结果加可归窗的重要差额重开，不提供攻击、复现、数据或操作。
- **CoAVT C315**：原类 eess.AS；[确版](https://arxiv.org/abs/2401.12264v1)唯一 v1 提交为 01-22 08:16:48Z，按[同期官方日历](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)早界为 01-23 01:00Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2401.12264) `arxiv.content/findable/registered=2024-01-24T02:32:45.000Z`，可能区间跨两个 BJT 日。Wayback availability 对原类 01-23/24 都仅指 02-27，前一 CS 榜缺其 ID 也不能证原类。只在恢复同期 eess.AS 公告或等价公告证据时定点重开，不纳当前候选。潜在贡献仅为同步表示和中间 query 的普通跨模态读出。
- **Orion-14B N18**：[作者官页](https://jp.orionstar.com/blog-product/227.html)回溯 01-21 模型公开；[作者仓内精确 PDF](https://raw.githubusercontent.com/OrionStarAI/Orion/787aa0f54f9490737c48a1b9129f8c27d0c5c4a1/doc/Orion14B_v3.pdf)源自 01-20 的版本记录，不能仅凭 commit 证明该字节版本当时已公开。它与 [arXiv v1](https://arxiv.org/pdf/2401.12246v1)都为 19 页；规范化空白后 14 页可提取文字相同，余 5 页仅页边身份和四种 0.1 分改值，无新增可见机制/协议；2.5T、4-bit、LongBench 已在旧稿。不重复模型发布，除非有具名重要差分才重开。两份缓存为 `orion-prior.pdf`、`orion-v1.pdf`。
- **HAZARD N303**：[作者所链接论坛的 02-27 原样回放](https://web.archive.org/web/20240227075755id_/https://openreview.net/forum?id=n6mLhaBahJ)主 note 为 `readers=["everyone"]`、`odate=2023-10-13T16:17:52.796Z`、`pdate=2024-01-16T13:15:15.368Z`，后于 02-11 修改。现论坛返回浏览器验证，不重复尝试。[匿名附件实际回放](https://web.archive.org/web/20240124212943id_/https://openreview.net/pdf?id=n6mLhaBahJ)成功，但捕获为 01-24 21:29:43Z（01-25 北京时间），不是确切的窗前附件。与 [arXiv v1](https://arxiv.org/pdf/2401.12975v1)同 17 页；三表抽取的数字序列一致，作者署名/仓库链接、分页及定性图的陈述有变化；不把具名发表当新实验，不用仿真作现实部署论据。更早论坛已证，只有可核的窗前附件加重要差分才重开。缓存 `hazard-forum.html`、`hazard-near.pdf`、`hazard-v1.pdf`。
- **Structural Recursion N289**：[同题论坛原样回放](https://web.archive.org/web/20240911111232id_/https://openreview.net/forum?id=Ry5CXXm1sf)主 note 公开时间 2024-03-17T17:44:48.687Z，晚于本窗；不让后续论坛覆盖 arXiv v1 的公开事件。缓存 `structural-forum.html`。
- **Fast INR C330**：原类 eess.IV，[v1](https://arxiv.org/abs/2401.12587v1)提交 01-23 09:37:58Z；同期普通日程下界 01-24 01:00Z，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2401.12587)内容登记 `arxiv.content/findable/registered=2024-01-24T02:40:36.000Z` 为可用上界，两个界都在本窗。只用联合证据判日期，不声称登记就是精确公告时刻。C315 无同样的单日夹逼。

## 第二批主题筛选与确版差分停点

从单页三个段落做第二次主题定位（形成能力及后训练、推理运行时/GPU、跨模态及生成、评估/检索/Agent），定点读 29 个具名完整题摘，不将标题检索信号数当候选数。以下 15 个 New 的 v1 身份已取官方事件页，可先交非作者按主题抽核（不是已通过准入或证据审阅）：

| 位置 | 看得见的增量与复核止点 |
| --- | --- |
| N33 [GRATH](https://arxiv.org/html/2401.12292v1)、N265 [QE reward](https://arxiv.org/html/2401.12873v1) | 前者分清自生成偏好、迭代更新与外部真值；后者奖励上升而译文质量退步是要核的反例，不能以奖励代人评。 |
| N53 [ACS](https://arxiv.org/abs/2401.12377v1) | 不规则动态图依赖随输入变，有限窗口运行时检查与硬件协作分开，核独立 kernel 池、同步成本、真实 GPU vs simulator；不外推密集 LLM kernel。 |
| N64 [LinC](https://arxiv.org/html/2401.12406v1)、N196 [MDE](https://arxiv.org/html/2401.12689v1) | 少量真标签拟合输出校准，不能把 label budget 写成无监督；无目标标签的性能估计另查训练过的元分布、数据漂移与实际误差。 |
| N77 [Neglected Tails](https://arxiv.org/html/2401.12425v1) | 语料词义消歧后频数和识别长尾相关，分别比较提示同义词与重建训练样本，不能将文本频数直接当视觉因果。 |
| N116 [Vary-toy](https://arxiv.org/html/2401.12503v1)、N120 [Convolutional Initialization](https://arxiv.org/html/2401.12511v1)、N122 [DDMI](https://arxiv.org/html/2401.12517v1) | 依次核视觉词表正负样本更换、初始化 vs 永久卷积归纳偏置、INR 生成权重 vs 条件表示；只普通数据，并查是否同时更换底座/模型规模。 |
| N131 [DREditor](https://arxiv.org/html/2401.12540v1) | 固定底座改单线性表示映射，能缩短适配而非免重建/迁移索引；核 query/doc 两侧和总计算。 |
| N230 [Google ASR](https://arxiv.org/html/2401.12789v1#S4.T1) | 分段重评分不等流式生成带来确定提速。T1 同行区分无 LM 14.48 WER、128M 13.98、340B 13.76；增益小于规模倍数，需核运行成本。只普通转写。 |
| N276 [RTVLM](https://arxiv.org/abs/2401.12915v1)、N300 [Raidar](https://arxiv.org/abs/2401.12970v1) | 限防御评价；普通多模态忠实度和良性基线分报，不纳越权复现；文本检测的误报与正常用途需要独立证据，不作作者身份归因或绕过指南。 |
| N292 [Meta-Prompting](https://arxiv.org/html/2401.12954v1)、N302 [ICLL](https://arxiv.org/html/2401.12973v1) | 前者只比较普通离线题的编排、额外调用和预算，不采自主工具工作流；后者用有限状态语言、跨架构反侧和插入 n-gram head 的小模型对照，不从正规语言推任意 ICL 能力。 |

普通排除与近邻：N8 为计算范式观点，摘要未给新受控设计；N99 组合冻结视频和语言模型、N100 应用已有对比蒸馏，先排仅给具体任务榜单者，N99 若发现可定位模块消融再重开；N143 是常规多智能体 RL，不将其自动等同 LLM Agent；N260 用旧模块解决单一 ScienceQA 组合，未见可转移对照；N145 的专域推荐操纵不记录技术手序。N46/N79/N136/N144/N157/N169/N303 仍有可定位择取问题，例如真实编译成本、只改解析器的固定证据对照、仿真平台是否早发，先不判零或把它们当已准入。

Replace 后段只选高信号对比父子版。同日榜 R466=2310.08535v2、R472=2310.14037v2，两家的 v3 在次日原榜 #439/#446。R499 [2312.07294v2](https://arxiv.org/abs/2312.07294v2) 明示作者撤回且标不完整，不入选、不评分。R439/R514/R550/R555 的父子版可见节题、表、段和题注无变化；R521、R539 的所核正文差异为致谢，所核表与题注不变。不把文字一致扩到图像或整个产物，也不以 R539 的后续版本回填。

R392 v1→v2 的 16 个表、50 个题注、33 个节题相同，不能把最新 abs 的 ECE 修复标记先归当窗，需核实际修复落版本；R461 v4→v5 表与题注保持，距离定义附近正文实变，需核公式和命题。R403 v3 展开人评与下游分项、R466 v2 展开生成/校验/纠正的合约及普通离线消融、R472 v2 增图表与评估切片、R506 v2 改普通离线聚合和消融、R512 v2 有新图与正文而旧五表保持、R513 v3 的表身有差异：只对已见的差额定点审，不重报母机制。R458、R500 只留防御或评价边界，不重现伤害或规避手序。精确四项首批的证据已在同日 §4。

### 第二批证据锚点与改判

- DeepSeek [Base 作者存储库](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-7b-base-v1.5/commits/main)的初始提交为 01-25 15:39:50Z，但实际上传为 `f1f593e671a69f417641099d53bcd7bec0d29a9c`、01-25 16:06:20Z；[Instruct 作者存储库](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-7b-instruct-v1.5/commits/main)实际上传为 `e66d398f7a1536339fbcac5f45d5828ffa5a337b`、01-25 16:44:52Z，都是 01-26 北京时间，不能取 initial commit 当权重释放，不影响本窗候选归属。
- R392 和 R461 已定点判到可送审的当窗差额，见[日报 §3–4](../../25/README.md#4-证据与知识整合)：R392 v2 新写的是实验 ECE/MCE 对全部类别的算法口径，表值没改；R461 v5 将定义距离的输出头嵌入从固定改为随训练更新，公式形状不变，不从旧表推出重跑收益。
- R466 [v2 §5/T2](https://arxiv.org/html/2310.08535v2#S5.T2)有 v1 未见的无总结器消融：普通离线 HotpotQA 从 25.7 到 34.7，而 GSM8K 是 53.8 对 53.2，不能一律增益，不由输出格式验证代替任务正确或权限。R472 [v2 §5.4/T5](https://arxiv.org/html/2310.14037v2#S5.T5)的最近邻/随机替换是母版已出现的对照，不写成首次；MARVEL-ANCE 对应 MRR@10 的原视觉/随机读数从 v1 的 64.66/51.49 到 v2 的 65.15/44.22，须核评价数据、变更与重测分母，仅保可见差额，不用次数填充证据。
- R506 [v2 §4.5](https://arxiv.org/html/2312.13010v2#S4.SS5)的人造测试正确率 87.8/89.9 在 v1 已出现；v2 新的 [T8 行覆盖](https://arxiv.org/html/2312.13010v2#S4.T8)对照要与旧 pass@1 与测试预言可靠性分开。HumanEval 前五/全部：单 agent 68.5/72.5，多 agent 84.7/87.5；75.9 是 MBPP 单 agent 全量列值。不采任何执行流程。
- N64 [§4/T1](https://arxiv.org/html/2401.12406v1#S4)：LinC 的 10 个额外标签用于拟合；对照把相同十例塞进 prompt，4/8-shot 实成 14/18-shot 参照，不能把小样本工作点称无标签。N77 [T1/T3](https://arxiv.org/html/2401.12425v1#S4)：REAL-Prompt 与检索平衡图片后训练的 REAL-Linear 分测；500/10k 是每概念采样量，不是存储或重训壁钟。N131 [T1](https://arxiv.org/html/2401.12540v1#S4.T1)：SBERT SciFact 较全微调和 FiQA 较全微调的检索指标一胜一负；报适配时间并不把重建索引、向量变换和上线成本算成零。
- N120 [T1/T2](https://arxiv.org/html/2401.12511v1#S4)的训练与冻结 Q/K 处理不能合成一个“初始化收益”，CIFAR-10 未增强且只在受测小模型分辨；N265 [Fig. 1](https://arxiv.org/html/2401.12873v1#S2.F1)是开发集 checkpoint 聚合，奖励和 BLEURT 反向不等于独立人评已随每个 checkpoint 下降。N300 [§4/T1–2](https://arxiv.org/html/2401.12970v1#S4)的域内与迁移 F1 不是误报率或来源鉴定，不采用对抗操作。其余所列 New 的下一步仍是对应确版证据和非作者准入。
- 早先近邻中，N46 [§§4–5](https://arxiv.org/html/2401.12350v1#S5)新增分块量化搜索及 LUT/训练的预算对照，17.6% 是 INT8 选后 i.MX8M Plus，33% 是另一个混合位宽报告口径；留待按小模型端侧选型准入。N157 [§3/T3](https://arxiv.org/html/2401.12599v1#S3)的 302 道问题按提取/综合分开人评，受测系统 143 胜、115 平、44 负；有表标题和上下页错误拼接的反例，可查 parser 选择，但不能从系统 A/B 将所有差额归到单个解析变量。

## 作者投影冻结与来源终点

- 原榜按条目序号和链接重新解析，仍为 306 New（#1 2401.12220 至 #306 2401.12979）、41 Cross（#307 2401.12064 至 #347 2401.12974）、215 Replace（#348 1411.3603 至 #562 2401.12094），562 个不同 ID，同页到尾。作者按训练/对齐、模型/多模态、推理/硬件、评估/检索/Agent 定点读到具名题摘、原类公告或确版差分，不把原榜作逐项全文待办。
- 上面第二批留的可执行队列已消费：N46/N79/N136/N144/N157 已入 §3/4；N169 [§V 受测条件](https://arxiv.org/html/2401.12630v1)有 CAM 编译重用及稀疏权重取舍，但比较依赖 RTM/TCAM 及 RRAM/NeuroSim 的不等硬件模型，最大受测仅 ResNet-18、另有小 VGG；缺固定存储装置/执行等成本对照，不能从模拟外推到通用运行时，作代表排除。N303 已按上节论坛和确版对照隔离。其余普通近邻不作为未读正面候选。
- R512 已按重要修订仅报告：父版 [T3](https://arxiv.org/html/2401.01520v1#A1.T3)已有数据，v2 [Fig. 5](https://arxiv.org/html/2401.01520v2#S4.F5)新增训练收费和采样收益的并列证据；主会话已独立对读。R513 父子版复算全部 `figure.ltx_table`：仅 S1.T1 介绍表新增/改列参考视频与无参考视频分类、样本数，S4.T2 主结果一致，排除。R499 撤回；R458/R500 不使用可复现攻击或规避手序。
- §3 与 §4 现有 44 项（31 New、1 Cross、11 Replace、1 工程），包含主会话指出并复算的 R506 和 DDMI、补录的 R512。照同一 URL 身份和顺序交回；43 份 arXiv 确版 HTML 用 URL 末段作缓存文件名，工程项用 `llama-5100.patch`，11 个 Replace 对应父子版齐备。原榜 SHA-256 和目录见上，补充确版 R512 父/子版哈希分别为 `12410bb374b7a45cc0165fd6250fc3d2aca755ee500e8a279c6eeb2c836eb060` / `ef488254eaa9b4c212e949ef80d4c0c80d7132363bb4a72b7fcce50867b57645`。缓存便于核对，正文链接才是持久引用。
- 作者侧已处理当前识别的可执行原榜点；未恢复的机构历史入口、N242/N303/N16 确版差额、C315 日归属各按 §2/§5 隔离。未改 Books。主会话是非作者复核者，未代签日级 §6。
