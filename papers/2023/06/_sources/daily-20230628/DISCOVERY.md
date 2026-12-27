# 2023-06-28 Daily：来源与准入停点

本对话只负责 06-28 日报和本目录的作者工作；不接手 06-27，不写共享 Books/索引/游标。北京时间 2023-06-27 对应 UTC `[2023-06-26T16:00:00Z, 2023-06-27T16:00:00Z)`。不使用 Catchup，不访问暂停来源，不扫描每周组。

## arXiv 公告边界

[CDX 精确索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230627000000&to=20230627155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest)用当窗内 UTC 午夜起的有界切片寻找换榜。两份完整正文分别是 [00:36:11Z](https://web.archive.org/web/20230627003611id_/https://arxiv.org/list/cs/new)（北京 08:36，Mon 26 Jun，New/Cross/Replace = 180/45/135）与 [01:18:57Z](https://web.archive.org/web/20230627011857id_/https://arxiv.org/list/cs/new)（北京 09:18，Tue 27 Jun，545/75/338）。两份同端点捕获夹住换榜；不把榜名、提交或捕获时刻当精确公告时刻。原 HTML 哈希分别为 `f3fb65bda699b518d988cb51b79474037df6fcd685b767f517b3da5a4dd3f72b`、`4af312898d0d3215155e3136827c9a61731562796479705bb49b43815684cad8`。00:08:14Z 含 06-26 期标题但下载超时、仅部分内容；14:21:43Z 请求超时无正文，不计完整样本。

榜面用于确认日期、跨类去重及有界补检，958 是三个榜段的原始榜位数，不是逐篇评审队列。首批只定点检索长输出推理的 KV eviction/heavy hitters、视觉语言的 grounding/location tokens 与 compositionality/benchmark bias，并核两个排除样本。后续仍按注册分类和主线逐组做窄检。

两份原件在本目录的 `ARXIV_CS_NEW_20230627003611.html.gz`、`ARXIV_CS_NEW_20230627011857.html.gz`，上段为解压后哈希。精确 DataCite DOI 的 `registered` 状态旁证（不是公告秒值）为 [H2O](https://api.datacite.org/dois/10.48550/arXiv.2306.14048) 02:00:37Z、[SugarCrepe](https://api.datacite.org/dois/10.48550/arXiv.2306.14610) 02:14:34Z、[Kosmos-2](https://api.datacite.org/dois/10.48550/arXiv.2306.14824) 02:20:03Z，均为 2023-06-27 且 `findable`。公告定日依原榜及确版，不用登记取代直接证据。

## 首批准入交接

下表保留首次提交时的拟议与理由，便于追踪校准。New 榜链接指同一份 01:18:57Z 原榜；用确版官方题摘，不用搜索摘要代替。

**已接回[首批独立准入](FIRST_BATCH_REVIEW.md)。** 通过 Kosmos-2、SugarCrepe，以及 Sous Chefs、Prefix Conditioning 的排除理由；Google 博客的测试时转换与分布移位反侧在早期 [v2 Tables 4–5](https://arxiv.org/html/2206.01125v2#S4.SS3)已存在。下表 H2O 的首次机制拟议已撤回：收到早公开线索后复取[公开 push、旧 README、确版实现和日志](H2O_DELTA.md)。保留 New #180 的 arXiv 日期，只重新校准同预算质量的论文增量，不把旧机制或性能标题列成本日新贡献。

| 材料 | 公开事件与拟议处置 | 需要复核 |
| --- | --- | --- |
| [H2O v1](https://arxiv.org/abs/2306.14048v1) | [New #180](https://web.archive.org/web/20230627011857id_/https://arxiv.org/list/cs/new#item180)，v1 提交 06-24，非公告日。初拟理由：用高累计注意力及近期位置共同决定有限 KV 的淘汰。**该首发拟议因 06-21 公开制品撤回。** | [论文增量对照](H2O_DELTA.md)只提交 v1 同预算质量对照作窄准入复核；主要吞吐已在旧制品，条件理论不作为保证。 |
| [Kosmos-2 v1](https://arxiv.org/abs/2306.14824v1) | [New #514](https://web.archive.org/web/20230627011857id_/https://arxiv.org/list/cs/new#item514)，v1 提交 06-26 16:32:47Z，v2 提交 06-27 09:11:34Z，在所核榜单捕获之后；不以 v2 提交推公开归属。拟入选：纯文本回答不标明指向，短语和位置 token 的显式联系与 GrIT 监督让模型生成可交给下游解析的 grounding，而非只描述场景。 | 只核定位表示，不将检测框等同 3D/world/action；[Microsoft 发布卡](https://www.microsoft.com/en-us/research/publication/kosmos-2-grounding-multimodal-large-language-models-to-the-world/)只给六月，不代首日。拟 owner `MULTIMODAL-REPRESENTATION`。 |
| [SugarCrepe v1](https://arxiv.org/abs/2306.14610v1) | [New #430](https://web.archive.org/web/20230627011857id_/https://arxiv.org/list/cs/new#item430)，v1 提交 06-26 11:35:22Z。拟入选：无图基线在既有组合评测可领先，说明文本干扰项的可辨别性混淆了视觉能力；用更流畅的难负样本与去偏筛选重验改进。 | 验收增量是协议反证，不是新榜单或任何系统漏洞；不能由无图基线的改善断言数据无偏。拟 owner `PLATFORM-EVALUATION-SYSTEM`。 |
| [Sous Chefs v1](https://arxiv.org/abs/2306.13986v1) | [New #150](https://web.archive.org/web/20230627011857id_/https://arxiv.org/list/cs/new#item150)，读完整题摘。拟排除：以原食谱和配料约束提示、让人偏好比较改写，是明确的应用局部结果；未新增通用运行时或足以修正评价协议的对照。 | 范围／贡献代表性排除；不以领域数据本身作否定理由。 |
| [Google Research：Prefix Conditioning 博客](https://www.research.google/blog/unifying-image-caption-and-image-classification-datasets-with-prefix-conditioning/) | [官方六月档](https://research.google/blog/2023/06/)标 06-27，夹在 06-29 与 06-23 条目之间；前缀标识真实 caption 与类别 prompt 的做法已见 [2206.01125v1](https://arxiv.org/abs/2206.01125v1)，另有 [v2](https://arxiv.org/abs/2206.01125v2)。初拟按解说而非新机制处理。 | 核博客是否包含超出旧稿的可采用数据或反证；确认前不以早稿存在自动排除博客中的全部证据。 |

首批之外，后续只扩本日各分类主题和已触发原始事件。首批通过项的作者证据见[日报 §4](../../28/README.md#4-证据与知识整合)，不把准入升级为独立证据验收，不执行 Books 修改。

## 分类主题的实际检索

对注册 12 分类 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 逐个查询精确 `arxiv.org/list/cs.<类>/new` 的 CDX：`20230627000000` 至 `20230627155959`、HTTP 200 过滤，12 个均 HTTP 200 空记录。它只证该索引切片未命中，不能证明各分类没有文章。故以已恢复综合榜中的主或交叉 Subjects 做分类替代，保留真实榜位。实际解析为 958 个唯一 ID、620 有摘要（New/Cross）、338 Replace 仅有题名/元数据；Replace 只在具体版差值得追踪时打开精确版本。

在各分类子集中对 title 和可得 abstract 大小写不敏感检索，以下是初轮实际表达（正则选择，不作准入标准）：

| 主题分组 | 查询 | 命中 |
| --- | --- | ---: |
| CL/LG/AI | `large[- ]language[- ]models?\|\bLLMs?\b\|foundation model\|in.context (learn\|reinforcement)\|large.scale pre.train\|chain.of.thought\|language models? as\|parameter.efficient tuning\|Transformer (architect\|inference\|training)\|mixture.of.experts\|text.to.SQL\|retrieval.augmented\|knowledge.intensive\|structured compression\|language model compression` | 47 |
| DC/AR/PL/OS/PF | `large language model\|\bLLMs?\b\|GPU cluster\|GPU.?(kernel\|accelerator\|serving)\|tensor compiler\|distributed (training\|inference)\|collective communication\|parallel inference\|memory bandwidth\|tensor (core\|parallel)\|kernel fusion\|model (serving\|training)` | 4 |
| CV/RO | `vision.language\|multimodal\|text.to.image\|diffusion model\|visual navigation\|foundation model\|world model\|robotic manipulation\|3D object manipulation\|language.conditioned\|condition misalignment\|zero.shot spatial` | 33 |
| IR/MA | `retriev.{0,15}language model\|large language model\|retrieval.augmented\|semantic search\|agent collaboration\|LLM.agent\|multi.agent (communication\|collaboration)` | 2 |

合计 86 个组内命中，跨组去重 80 个 ID（64 New、1 Cross、15 Replace）。做了一轮命中标题判断和 29 个 New 的完整题摘定点补读（榜位 32/45/55/80/82/181/186/197/201/207/239/252/296/308/338/349/358/403/414/440/501/517/520/530/533/540/541/543/544）；此数不含先前已单列的首批。下列样本为可继续核的具体增量，未经准入校准，不能当审毕或最终清单：

- **推理、调度、压缩。** [#80 Computron](https://arxiv.org/abs/2306.13835v1)以模型并行分片同时使用多路 CPU–GPU 链路换入权重；需与 KV offload 分开并核换入/首请求代价。 [#201 Mirage](https://arxiv.org/abs/2306.14086v1)将 GPU 批处理队列中 wall-time 到期的服务重提问题转为提前申请任务的决策；核 trace 回放对真实资源和费用的限制。#239 `2306.14152` 将重要性剪枝产生的低秩模式用于分解初始化，待核精确正文是否支持压缩率之外的执行收益。 [#541 LongCoder](https://arxiv.org/abs/2306.14893v1)以规则 bridge 和语义 memory tokens 区分全局聚合与特定代码提示，需要核准确的 mask、方向与代价。
- **生成与具身。** [#533 Restart](https://arxiv.org/abs/2306.14878v1)用噪声重启换取累计误差收缩，再用 ODE 推进，核相同 NFE 与视觉质量/多样性条件；[#520 ViNT](https://arxiv.org/abs/2306.14846v1)和 [#543 RVT](https://arxiv.org/abs/2306.14896v1)分别改变跨本体的目标表示与感知到动作的视角归纳偏置，不能合成同一道缩放结论。#32/45/349/358/403/440 是不同的生成机制或条件控制切片，待分别核边界，不凭共同 diffusion 标签合并。#517 题摘是研究计划，未提供实机闭环或新机制证据，作排除样本。
- **在上下文适配与反馈。** [#540 DPT](https://arxiv.org/abs/2306.14892v1)用带监督最优动作的预训练使 Transformer 从历史交互推断下一动作，待核 Bayesian posterior sampling 的数据假设与实验边界；#55 将生成答案并入检索再要求自验，需核错误答案污染检索的实际对照，不能把获得证据当正确性保证。#181/186/197/207/308/414/530/544 是具体机制或反证线索，续查实际受控条件和更早正文后决策。
- **明确待办。** 对 80 条其余线索完成有界标题/题摘筛选及追加的同义情况；对 15 条 Replace 按具名信号找 exact 子/父版和当期依据，区分已知机制、实质增量与纯日期线索。题名检索可能漏掉只在旧版摘要中出现的术语，补查有风险信号的条目，但不把其余 878 个宽榜 ID 改为审阅队列。

## 机构切片与保留

- **OpenAI / Anthropic：** [官方 RSS](https://openai.com/news/rss.xml)读取 `//item[pubDate]` 共 1,487，转换到北京时间再选择日期；窗内 0。 [Anthropic 旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)实际取回正文，六月仅 06-13 与 06-29 两日期。只保留各入口限定。
- **Google / DeepMind 与 FAIR：** Google [六月第一页](https://research.google/blog/2023/06/)和[第二页](https://research.google/blog/2023/06/?page=2)读到 06-01。对 `research.google/pubs/`、`www.deepmind.com/research/publications`、`ai.facebook.com/research/publications/` 用 `20230626160000`～`20230627155959` UTC 的精确 CDX、200 过滤，三者 HTTP 200 零字节，不是目录已覆盖。[Meta SIE](https://ai.meta.com/research/publications/self-supervised-learning-of-split-invariant-equivariant-representations/)当日卡描述的拆分表示与 hypernetwork 已在 [2302.10283v1](https://arxiv.org/abs/2302.10283v1)；[v2](https://arxiv.org/abs/2302.10283v2)提交 06-19，不能由机构标签推实质新版本。
- **Seed：** `get_article_list_v2` 的 `publish_year=2023, page_token=0, count=20`，`article_type=1` 用 US/CN，`article_type=2` 用 US/CN；US 论文 11 条（`total=11, has_more=false`、空 token），机构毫秒日期无 06-27，邻近 06-13（ID 15）和 08-28（ID 29），其余三次为 0。只覆盖现行年筛；重开需旧日期目录、分页记录或具名作者原件。
- **其他日源：** 同 Google 历史窗口及 CDX 过滤，精确查询 `qwenlm.github.io/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog`、`www.minimaxi.com/blog`，七个 HTTP 200 零字节。不从空响应推这些机构当日无材料。[Baidu 6-K](https://ir.baidu.com/static-files/57040d53-594b-43af-b885-8362db120c05#page=6)是确切模型线原件（5 月），[6 月 27 日转述](https://news.bloomberglaw.com/artificial-intelligence/baidu-claims-its-ernie-bot-now-beats-chatgpt-on-key-measures)只定位后来的评测声明；需见当日声明或测试方原文与比较协议，不能按二手排名收录。

## 具名 Replace 的初轮版差

只核以下六个窄检线索，用 06-27 原榜 Replace 和版本史锁定子版；未用最新版本倒填。实际取了五对 HTML（均 HTTP 200），解析 article 内容、规范化空白后比较文本，另看所列具体差额。LoSparse v1 HTML 404，使用精确 PDF。此处是作者筛选记录，不是所有附件或整日的独核。

| 榜位 | 实读父版、子版 | 初步边界与下一步 |
| --- | --- | --- |
| #836 Search-in-the-Chain | [v4](https://arxiv.org/html/2304.14732v4) → [v5](https://arxiv.org/html/2304.14732v5) | 归一化正文唯一实质差额为加作者仓链接；没有新的检索／回溯算法正文。主协调独核[默认 `master` 分支历史](https://github.com/xsc1234/Search-in-the-Chain/commits/master/)见标为 06-11 的 `acbec7bd3edc`（代码）和 `4dc9d4f8a0d6`（README）、此后为 2024；旧 `main` 的 06-11 记录仅 README。提交历史不含 `pushedDate` 或公开送达，不能定实际公开日。未证本窗独立执行增量，不随 v5 重收。 |
| #847 跨语 ICL | [v2](https://arxiv.org/html/2305.05940v2) → [v3](https://arxiv.org/html/2305.05940v3) | 版差主要为作者分工、描述/标点、machine translation 相关工作及附录数字排版；任务与语义 aligner 的方法已见 v2。暂不重收；保留主要表与确版差额复核，不把措辞当新理论。 |
| #885 SQL-PaLM | [v2](https://arxiv.org/html/2306.00739v2) → [v3](https://arxiv.org/html/2306.00739v3) | 保留旧机制，v3 新指向 few-shot 输出表格，另有正文措辞订正。只有恢复同窗、可比较的原始表格快照并确认含新评价材料才重开；现行表格可能改动，不用动态链接替代日期或机制。 |
| #898 Pave the Way to Grasp Anything | [v1](https://arxiv.org/html/2306.05716v1) → [v2](https://arxiv.org/html/2306.05716v2) | 增加与 grasp pose detection 不同的 related-work 定位，引文重编号；视觉语言到连续动作的路径已见 v1。正文机械比较不是运行结果或原图认证。 |
| #916 Energy-Based Cross Attention | [v1](https://arxiv.org/html/2306.09869v1) → [v2](https://arxiv.org/html/2306.09869v2) | 规范化后的 article 文本 14,155 词相同，14 个图引用 basename 同；不声称图像字节或制品完全相同。未见需重收的正文机制信号。 |
| #925 LoSparse | [v1 PDF](https://arxiv.org/pdf/2306.11222v1#page=10) → [v2 PDF](https://arxiv.org/pdf/2306.11222v2#page=10) | 两版题摘都有低秩加稀疏矩阵；Table 2 的 10% 权重 BERT-base 和 Table 3 的 SQuAD 对照读数一致（如 BERT-base 10% LoSparse 65.2/76.8）。仅完成这些切片；再比较其余特定章节或实验，不能从部分数字断言整版无实质变化。 |

## 作者续跑停点（2026-12-22，北京时间）

- **LoSparse #925。** 补对 [v1 §§4.5–4.6](https://arxiv.org/pdf/2306.11222v1#page=14) 与 [v2 同位置](https://arxiv.org/pdf/2306.11222v2#page=14) 的蒸馏与 CoFi 组合。Table 5 的 20% DeBERTaV3-base 蒸馏对照（如 LoSparse SQuAD 81.0/89.8）、Table 6 的 25%/50% BERT-base 蒸馏行和 Table 7 的 10% CoFi+LoSparse 行均见于 v1，不能将其算作 v2 新证据，也不能把剩余权重比例换算成部署提速。不以所读切片断言全版一致；仅在找到具体新方法或可比运行对照时重开该差额。
- **Computron #80 待准入校准。** 实读 [v1 §§3、5.1](https://arxiv.org/pdf/2306.13835v1#page=4)：CPU 与 GPU 之间以 TP/PP 已分好的权重分片走独立 PCIe 链路，并发换出与换入；不是 KV offload，也不假定共享链路同样扩容。OPT-13B 双模型交替阻塞强制每次换模，量到的是这种条件下的 swap 和执行，不是冷启动或生产 TTFT 的普遍改善。下一步核 Fig. 5–8 的基线及更早公开证据。
- **Mirage #201 待准入校准。** 实读 [v1 §§4–5](https://arxiv.org/pdf/2306.14086v1#page=8)：提前递交后继作业，成本在中断与重叠之间；训练和验证分别走同一集群的不同时间 trace，以 Slurm 模拟而非策略上线。下一步核 Fig. 8/9 的负载、基线、重叠代价与首公开，不把实际生产 trace 当生产部署验证。

本日继续由 06-28 作者推进；上列是精读停点，不是候选表变更或 §6 复核。下一批从 #80/#201 校准及本页未决主题接续；H2O 仍限论文独有证据，Books 无共享写入。

### 可交非作者准入：#80 与 #201

从本目录同期原榜解压复读：New #80 为 `2306.13835`、New #201 为 `2306.14086`，均归北京时间 06-27 公告。题名、确版与公开索引相符；定点查作者与 v1 指向的 [Computron](https://github.com/dlzou/computron)、[Mirage](https://github.com/zhaozhang/Mirage) 官方仓，能定位同一制品，仓 REST 元数据返回 403，现行页面不能给代码首公开定日。未找到更早的同贡献正文，不声称仓与论文同日发布。若发现早版，须核确版是否已披露下列增量，而非挪动本日报日期。

| 对象 | 拟准入的可证差额与反例 |
| --- | --- |
| #80 [Computron v1 §§5.1–5.2 / Fig. 5–9](https://arxiv.org/pdf/2306.13835v1#page=4) | **拟准入。** 模型并行不仅令模型放得下，还可把已分好的权重装载分布到多条独立 CPU–GPU 链路；但相同张量数带来逐消息固定开销，强制换模时 swap 仍主导延时。Fig. 5/6 的 TP/PP 强缩放固定 OPT-13B，Fig. 7 是混合并行，Fig. 8/9 是合成到达下的服务时延分布而非生产对照。转变的是「切分如何影响恢复驻留」，不是所有拓扑、TTFT 或 KV 管理的推论。 |
| #201 [Mirage v1 §§6.1–6.3 / Fig. 8–10](https://arxiv.org/pdf/2306.14086v1#page=9) | **拟准入。** 后继作业不必等前驱结束才排队；等待较长时可以用适时重叠换连续性，低负载时提早过多会抢占额外资源。Fig. 8/9 比较单节点与八节点的成对 48h 作业、不同负载，含 reactive 和均值排队时间启发式；Fig. 10 保留低负载重叠反侧，作者最终用 MoE+DQN 而非只看最低中断。对三个集群历史轨迹的仿真不能替代上线实测，也未证明对共享队列其他作业没有挤占。 |

此表只交准入；独核前不写 §3。同期继续其余主题和具名 Replace；既有 H2O 只交 [v1 p.9 Table 4](https://arxiv.org/pdf/2306.14048v1#page=9) OPT-30B 5-shot 的同为 20% KV 预算的 Local/H2O 质量增量，Full 仅作不同预算参照。Kosmos-2/SugarCrepe 的证据与书稿判断待非作者。Ch66 若判确有缺口，先由协调方确认 owner 与 PRE，再等写入授权和独立 POST；未获授权不改书。机构资料的精确恢复条件仍以日报 §2、§5 及本页「机构切片」为准。

### 生成与长上下文续查：#533 与 #541

从同期原榜原件复核 New #533 `2306.14878`、#541 `2306.14893`，均为北京时间 06-27 公告；不以当天提交代公告日，也不移动其他候选日期。

- **#533 [Restart Sampling v1](https://arxiv.org/html/2306.14878v1)，拟准入。** 审阅 §§3–5 与附录 D：把噪声集中加在一个回退区间，再用 ODE 重走；加噪不调用模型，重走仍消耗 NFE。改变的是如何在离散误差与先前误差收缩间分配采样预算，不需重训。同为 CIFAR-10/EDM-VP，Table 1 以 43 NFE 得 FID 1.90，Heun 35/63 NFE 均为 1.97；这不是严格等 NFE 或实测时延。Fig. 3 是固定预训练模型下的 NFE–FID 曲线；FID 不单独证明多样性，结论不外推所有求解器或数据。暂未见早于榜单的同贡献正文；待非作者校准后入表。
- **#541 [LongCoder v1](https://arxiv.org/html/2306.14893v1)，机制已读，待精确先公开。** 滑窗之外，bridge 周期插入并从前序块聚合，后续 token 可访问；memory 则用 AST 给 import/定义所在语句的换行位置全局访问资格，不是任意语义检索。长代码比较同为 512 局部窗口、稀疏模型最多输入 4096、配置保留最多 592 个 past KV；Table 6 是无预训练消融，区别移除 bridge、移除 memory 与等间距 memory，而非通用吞吐实测。[Microsoft Research](https://www.microsoft.com/en-us/research/publication/longcoder-a-long-range-pre-trained-language-model-for-code-completion/)有正文入口但只显示 `June 2023`，[PMLR](https://proceedings.mlr.press/v202/guo23j.html)是 7 月会议版本；月级标签不能排除更早公开。下一步只核该微软正文的首个可证公开日期与 [CodeBERT/LongCoder](https://github.com/microsoft/CodeBERT/tree/master/LongCoder) 的同期制品；核得早稿时只比较 bridge/memory 与消融是否已披露，核不到则不补造日期或扩扫机构。
  - 最新先公开线索：[微软 Hugging Face 仓元数据](https://huggingface.co/api/models/microsoft/longcoder-base)实取 `createdAt=2023-06-08T08:56:26.000Z`、`lastModified=2023-06-08T08:58:42.000Z`、现态 `private=false`；[精确树](https://huggingface.co/api/models/microsoft/longcoder-base/tree/d7ce2671b43b69abca215495dc8d1f7b573d23ea)含权重、配置与词表而无 README，不能证明 06-08 即公开、也无论文消融。对仓主页 [06-08～06-26 CDX](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2Fmicrosoft%2Flongcoder-base&from=20230608&to=20230626&fl=timestamp%2Coriginal%2Cstatuscode%2Cdigest&filter=statuscode%3A200&collapse=digest)实际 HTTP 200 空记录；不能作为反证。重开要有当时可公开访问的确版模型/代码快照、官方公告或可定日正文；若只是先公开了权重，不自动排除论文新报告的机制与消融。

### 具身批次：#520 与 #543

从本目录同期原榜原件复核 New #520 `2306.14846`、New #543 `2306.14896`，两篇 arXiv 公告均为北京时间 06-27。另实取两段作者视频页面的 `ownerChannelName`、`publishDate`/`uploadDate` 和 `datePublished`，按原偏移换时区；用它们界定具名视频，不代论文公告、整日或任意仓发布。两项不得合并作同一个跨本体结论。

- **#520 [ViNT v1 §§3–6](https://arxiv.org/html/2306.14846v1)，拟准入。** GNM 已用归一化相对航路点跨本体；ViNT 的具体差额是把目标图与当前图配成独立目标 token，再与观测历史一起预测距离及局部动作，另以拓扑图和子目标接长时规划。Table 3 的 Go 1 对照是未见本体上无人工干预的最大位移（ViNT 45 m、GNM 8 m），不是任务成功率、全本体推广或控制安全；§6.3 少量目标任务数据的整模微调与 §6.2 零样本分开，不能把 Table 1/2 规划改动全归 Transformer。[RAIL 作者视频](https://www.youtube.com/watch?v=6kNex5dJ5sQ)原 `2023-06-26T18:00:02-07:00` = 北京时间 06-27 09:00:02，同窗同家族，不因网页只显 06-26 而提前。待非作者准入，不进 §3。
- **#543 [RVT v1 §§3–5](https://arxiv.org/html/2306.14896v1)，机制已读，较早公开范围待拆。** 先把已标定的 RGB-D 观测重新投到任务相关的虚拟视角，再跨视角融合和反投影预测位置；不等同不要 3D 几何或无须外参。Tables 1–2：18 个 RLBench 任务（每项同样的 25 个变体、五次评估）综合成功率 62.9 对 PerAct 49.4，但不是全部任务都进步；8 V100 训练、同 RTX 3090 输入预测计时与物理动作闭环分开。另实见[第一作者概览视频](https://www.youtube.com/watch?v=mIQN4f3KSA8)原 `2023-06-26T06:00:42-07:00` = 北京时间 06-26 21:00:42，已证视频早于本窗；页面描述仅定位项目，不足以断言它已公开每项证据。暂不按首次机制拟入，也不倒填相邻日报；定点比较原视频实际讲到的虚拟视角与 Table 2 消融，寻找当窗真正新增的对照后再校准。
