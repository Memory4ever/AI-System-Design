# 2023-10-04 发现记录

窗口为北京时间 2023-10-03。执行开始 2026-12-12 11:13 +08；状态随本日工作增量更新。

## 机构首批与排除

| 家族或事件 | 实际查看与处理边界 |
| --- | --- |
| [DALL·E 3 系统卡](https://openai.com/index/dall-e-3-system-card/) | 官页与原 PDF 标 10-03；原作者 [09-20 产品预告](https://www.youtube.com/watch?v=sqQrN0iZBs0) 与 [10-19 上线说明](https://openai.com/index/dall-e-3-is-now-available-in-chatgpt-plus-and-enterprise/) 是不同事件；均不把同期卡的发布变为旧事件。索引只作找 PDF 用，防护边界回到原卡 §1/1.1、§2.2–2.3 相关说明和 §2.4.5。 |
| [DeepMind 的 RT-X 官公告](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types/) | 公告 10-03，说数据和 RT-1-X checkpoint 当时已开放；[作者项目页](https://robotics-transformer-x.github.io/) 现链接 arXiv 同家族，不能把后续维护的当前论文链接当作 10-03 的同版全文。公告的五实验室平均值和 later v1 Fig. 3 / §V-A 局部反侧见报告 §4；不审查模型 artifact。 |
| [Anthropic 解释性研究](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components) | 官方域 10-03 日期关键词查询命中；官页为 10-05，窗外样本，不能代查同期目录。 |
| [GPT-4V Dawn v1](https://arxiv.org/abs/2309.17421v1) | 同期相关新闻导致定点检查。官方 v1 提交 09-29 17:34:51Z；按 14:00 EDT 截止后对应较早公告的实际日程，最早界为 10-02 00:00Z；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2309.17421) `arxiv.content / findable` 的 `registered` 为 10-02 01:37:52.000Z。整个区间落在北京时间 10-02，不属于本窗。 |
| [RT-X arXiv v1](https://arxiv.org/abs/2310.08864v1) | v1 提交 10-13 05:20:40Z；最早界 10-16 00:00Z；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.08864) `arxiv.content / findable` 的登记为 10-16 01:10:55.000Z；公告区间落北京时间 10-16。此仅为 arXiv 事件，不排除同家族 10-03 的已验证发布；未据此认定作者正文的全球首公开。 |

[OpenAI News RSS](https://openai.com/news/rss.xml) 实际解析 1,459 个 item，按本窗对应 UTC 10-02 16:00 到 10-03 16:00（右开）；核邻近 UTC 10-02 至 10-04，唯一条目原字段 `Tue, 03 Oct 2023 07:00:00 GMT` 为 DALL·E 3 系统卡。RSS 当窗切片已查，不能替代 Research 旧站原目录。Google Research Blog 2023-10 月档第 1 页止于 10-09 SANPO，[第 2 页](https://research.google/blog/2023/10/?page=2) 到相邻的 10-04 球面 CNN 领域应用及 [10-02 ICCV 导览](https://research.google/blog/google-at-iccv-2023/)（会议导航不是所列论文的首次发布）。Meta 官方索引同时见 09-27 Llama Connect 和 10-06 Stable Signature；[Meta 作者页](https://ai.meta.com/people/791994286528464/victoria-lin/) 的 RA-DIT 与 arXiv 同家族，不把当前作者目录的收录当独立发布事件。Qwen 与智谱的当日 GitHub commit API 返回限流；后取 [Qwen 官方 Blog 末页](https://qwenlm.github.io/blog/page/9/) 跨过本窗，[旧项目 README](https://github.com/QwenLM/Qwen) 日期邻近条为 09-25 与 10-17，不把限流说成零条提交。

DeepMind 机构研究题录的 [Cannot Self-Correct](https://deepmind.google/research/publications/48252/) 与 [Analogical Reasoners](https://deepmind.google/research/publications/51283/) 均显示 10-03、Venue arXiv；并非另给本窗可核的作者全文。前者 [2310.01798v1](https://arxiv.org/abs/2310.01798v1) 提交 10-03 04:56:12Z，[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2310.01798) 10-04 01:26:51.000Z；后者 [2310.01714v1](https://arxiv.org/abs/2310.01714v1) 提交 10-03 00:57:26Z，[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2310.01714) 10-04 01:24:51.000Z。两记录均 `arxiv.content / findable`，最早界 10-04 00:00Z；arXiv 公告均落北京时间 10-04。该核验不推 DeepMind 当前题录首次上线日期；独立同期全文须另证。

## 当日 arXiv 公告与主题切片

- [Computer Science 原日回放](https://web.archive.org/web/20231003070141id_/https://arxiv.org/list/cs/new) 实际 HTTP 200，正好 1,048,576 bytes。抬头 New submissions for Tue, 3 Oct 23；正文说明接收期 Fri 29 Sep 23 至 Mon 2 Oct 23；页面自报 1,206 条（New #1–698、Cross #699–781、Replacements #782–1206）。已取得 #1–432 完整条目和 #433 arXiv:2310.00856 的标题及不完整摘要；数字是源位置，不是已判贡献数。Range 后转 09-30 与 10-03 重定向循环；`skip=400&show=400` 显式尝试 TLS 失败；`archive.org/wayback/available` 对 `skip=500&show=500` 返回无快照。单分类近邻回放中 cs.CL 归到 10-09；cs.LG、cs.RO 未取当日正文，不能作无条目证据。
- 官方 API `cat:cs.CL AND submittedDate:[202309291800 TO 202310021759] AND (all:"large language model" OR all:"prompt tuning")`；`start=0,max_results=100,sortBy=submittedDate,sortOrder=ascending`，实际 Atom `totalResults=63`（足以容纳一页）；当前 API 返回以原提交时间找线索，并非公告、也非当前精确 v1 内容。已回精确 v1 题摘定点检查下表；其余仍须先主题/题摘筛选，不能将 63 解释为当日合格论文数。
- 日期组合沿 [arXiv 公开日程与最终 ID](https://info.arxiv.org/help/availability.html)（目标时段的 [官方历史规则版](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)）和 [DataCite 登记定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。以下四个精确 v1 的官方提交记录位于 9/29 18:00Z 至 10/02 18:00Z 之间，最早公告界为 10/03 00:00Z；与 DOI 登记上界共同落在 10/03 北京自然日。未把 `registered` 当实际发布时间，未见用于这批条目的具体早稿线索，准入审阅仍按确版进行。

| 精确版本 | v1 提交 UTC | DOI 原件，登记上界 UTC（均为 `arxiv.content / findable`） | 已读 v1 题摘的拟准入理由（待此批独立校准） |
| --- | --- | --- | --- |
| [GrowLength v1](https://arxiv.org/abs/2310.00576v1) | 10-01 05:25:24Z | [2310.00576](https://api.datacite.org/dois/10.48550/arXiv.2310.00576), 10-03 03:01:54.000Z | 固定长序列每批成本高，短到长的训练长度日程可分离早期 token 效率与最后阶段位置/上下文覆盖；应看等 token 与等时间的直接对照、跨度反侧而非摘要的泛化宣称。 |
| [P3O v1](https://arxiv.org/abs/2310.00212v1) | 09-30 01:23:22Z | [2310.00212](https://api.datacite.org/dois/10.48550/arXiv.2310.00212), 10-03 02:53:23.000Z | pairwise 奖励仅确定同 prompt 内差分；已核 exact-v1 的成对权重、联合裁剪与固定样本的加性偏移边界，见日报 §4。 |
| [FELM v1](https://arxiv.org/abs/2310.00741v1) | 10-01 17:37:31Z | [2310.00741](https://api.datacite.org/dois/10.48550/arXiv.2310.00741), 10-03 03:05:46.000Z | 回答级聚合能掩盖漏判片段，FELM 把标注粒度、支持/反驳依据及 detector 的 retrieval 条件拆开，需查不同 domain 以及对照是否保持同一评价对象。已知 [v2](https://arxiv.org/html/2310.00741v2) 后续有部分表项更正；用 v1 及与拟用命题相关修订核边界，不复列 v2 事件。 |
| [MEET v1](https://arxiv.org/abs/2310.00819v1) | 10-01 23:27:14Z | [2310.00819](https://api.datacite.org/dois/10.48550/arXiv.2310.00819), 10-03 03:07:35.000Z | 把偏好控制 token 的 PEFT 优化先于完整 controllable SFT，可能帮助避免小控制输入在联合优化中失效；需用保持数据/任务和条件可切换的对照来验。 |

具名早稿复核：[OpenReview 字段定义](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public) 的 `odate` 是公开日，`pdate` 是被 venue 标记录用的日期。直读 `notes?id` 返回人机验证，官方 `notes/search` 以精确标题、`content=title&limit=10` 取回对应的 note。P3O 识别两个同题早期投稿：[FMDM](https://openreview.net/forum?id=yQT406rH72) `odate=1699412659514`（北京 11-08），[ICLR](https://openreview.net/forum?id=JzAuFCKiov) `odate=1697213872796`（北京 10-14），均晚于 arXiv 公告；[作者 BAIR 博客](https://bair.berkeley.edu/blog/2023/10/16/p3o/) 为 10-16，COLM/EECS 版为 2024。稿件收件时间或日期更早的匿名投稿不作公开事实。

同一方法核 [GrowLength ICLR](https://openreview.net/forum?id=vmlwllg7DJ) 与 [MEET ICLR](https://openreview.net/forum?id=MJXqei2uy7)：两者 `odate=1697213872796`，迟于本窗。MEET 的 ICLR note 标为 Withdrawn Submission，该版不采用；仍可复核的 arXiv 精确 v1 本身未标撤回，不能把不同稿件状态合并。FELM 的 [NeurIPS Datasets and Benchmarks note](https://openreview.net/forum?id=jSO7Vgolc6) `pdate=1695696107140`（录用标记 09-26），`odate=1698953818819`（北京 11-03），只以后者判断 OpenReview 正文公开。[作者 10-01 短公告](https://shiqichen17.github.io/about/me2023/10/01/felm.html) 说论文将在 arXiv 发布，并给数据集链接，不含正文。[作者数据集卡 10-01 版本](https://huggingface.co/datasets/hkust-nlp/felm/commit/253d0bc468690994781d2ee7f565993b2bceadd0) 已有数据与标注说明，没有 v1 的检测器结果对照；[历史上传记录](https://huggingface.co/datasets/hkust-nlp/felm/commits/3401854e97e8f0e4837bb18d54aba9127a52a384) 有 09-17 数据提交，commit 日期不是公开时间。故 10-03 仅采用 v1 检测器评估证据，不把制品或标注方案当新公开，不用早期卡的 847 替换论文 v1 Table 2 的 817。

## 四组主题查询与扩展日期样本

四条均为 `export.arxiv.org/api/query` 的 `(cat:<分类> OR ...) AND submittedDate:[202309291800 TO 202310021759] AND (all:"<术语>" OR ...)`；统一 `start=0,max_results=200,sortBy=submittedDate,sortOrder=ascending`。四份均 HTTP 200，`totalResults` 均低于 200，未请求空的下一页；以下计数是各查询的原始结果，不能相加当成唯一命中或合格论文数。

| 分类组合 | 用于发现的实际词组 | 原始条目 |
| --- | --- | --- |
| cs.CL / cs.LG | large language model; foundation model; in-context learning; long context; language model; mixture of experts; reinforcement learning from human feedback; preference optimization | 101 |
| cs.AI / cs.IR / cs.MA | large language model; retrieval augmented; language agents; tool use; multi-agent collaboration | 52 |
| cs.CV / cs.RO | vision language model; multimodal foundation; text to image; diffusion model; world model; robot learning; vision language action | 24 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | large language model; deep learning training; neural network inference; distributed training; tensor parallel; attention kernel; gpu memory | 3 |

下表仍是题摘判别或待补的具名队列，不代表所有返回项已经筛过。每项已回精确 v1 与 DataCite 原件，所列 `registered` 均为 `2023-10-03T<时刻>.000Z`，登记客户端 `arxiv.content`、状态 `findable`；同上，公告最早界 10-03 00:00Z。

| 精确版本 | v1 提交 UTC | DOI 登记上限 UTC | 具体待核的增量 |
| --- | --- | --- | --- |
| [PixArt-α v1](https://arxiv.org/abs/2310.00426v1) | 09-30 16:18:00Z | [02:58:22](https://api.datacite.org/dois/10.48550/arXiv.2310.00426) | arXiv 10-03 可核；作者公开分支至迟北京时间 09-29 已含同核心全文，不入当窗候选。 |
| [RA-DIT v1](https://arxiv.org/abs/2310.01352v1) | 10-02 17:16:26Z | [03:20:14](https://api.datacite.org/dois/10.48550/arXiv.2310.01352) | 已入本窗并通过单项独立审阅；LM 与检索器分别适配，后者冻结文档侧。详见日报 §4；Meta 作者目录同家族，不另计。 |
| [SparseMixer v1](https://arxiv.org/abs/2310.00811v1) | 10-01 22:43:57Z | [03:07:23](https://api.datacite.org/dois/10.48550/arXiv.2310.00811) | 确版列入日报，完成单项标准审阅和 Books 判断；只保 Top-1 路由近似及实验边界。 |
| [BTR v1](https://arxiv.org/abs/2310.01329v1) | 10-02 16:48:47Z | [03:19:39](https://api.datacite.org/dois/10.48550/arXiv.2310.01329) | [确版 PDF](https://arxiv.org/pdf/2310.01329v1)已完成标准审阅，复用仅限查出的段侧 reader 状态；二值主要省存储，在线合并另改变成本与可保留位置。见日报 §4。 |
| [M-SMoE v1](https://arxiv.org/abs/2310.01334v1) | 10-02 16:51:32Z | [03:19:46](https://api.datacite.org/dois/10.48550/arXiv.2310.01334) | 确版已审：先对齐后合并；较少专家参数与在线路由开销不是同一成本。见日报 §4 及下方确版归属。 |
| [UltraFeedback v1](https://arxiv.org/abs/2310.01377v1) | 10-02 17:40:01Z | [03:20:49](https://api.datacite.org/dois/10.48550/arXiv.2310.01377) | 仅核本窗论文新增的 Overall 对照与混杂；多维制品及已发布模型早于本窗，不重计。 |
| [DataInf v1](https://arxiv.org/abs/2310.00902v1) | 10-02 04:59:19Z | [03:09:35](https://api.datacite.org/dois/10.48550/arXiv.2310.00902) | 低秩参数空间下简化影响函数的近似计算；核阻尼与比较对象，相关度不当删样本的真实反事实。 |
| [SIMD Dataflow v1](https://arxiv.org/abs/2310.00574v1) | 10-01 05:11:54Z | [03:01:51](https://api.datacite.org/dois/10.48550/arXiv.2310.00574) | 系统代表样本：当前 API 题名为 YFlows，不是 v1 题名；查实际 kernel/负载和评价，判断寄存器驻留与调度复用能否迁移至本项目主线，不能用数字或关键词孤证。 |

## BTR 确版与归属

- [arXiv v1](https://arxiv.org/abs/2310.01329v1)提交 `2023-10-02T16:48:47Z`，最早可能公告 `2023-10-03T00:00:00Z`；[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2310.01329) `arxiv.content / findable` 的登记为 `2023-10-03T03:19:39.000Z`，整个区间在北京 10-03，不把登记时刻写成实际发布时刻。v1 无撤回标记。[OpenReview 作者条目的官方题名查询](https://api2.openreview.net/notes/search?term=Binary%20Token%20Representations&content=title&limit=15)返回 `3TO3TtnOFl`、`odate=1697213872796`（北京 10-14）；较早 `cdate` 非公开字段。[作者提交公开列表](https://github.com/csarron/BTR/commits/main.atom)中 09-29 的[确切 README](https://raw.githubusercontent.com/csarron/BTR/e4ebf573c4abd933323191eed18862030f5255ae/README.md)只有标题和之后发布代码的通知，无正文或方法；提交时钟也不证明当时公开。实际代码 init 属 2024，未发现更早公开同核心正文。2024-05-07 日报里的 v2 是较晚的新增比较，不移动或重审。
- 精确 v1 §3、§4.2–4.4、表1–3：固定段库及同系 reader 的五任务实验，区分保留离线段表示的储存开销、实时融合中的 token 合并和训练恢复损失。仅在报告保留适用域，不以预计算替 decoder KV，不将 ICLR 终稿数字回填。

## M-SMoE 确版与归属

- [arXiv v1](https://arxiv.org/abs/2310.01334v1)未标撤回，提交为 `2023-10-02T16:51:32Z`；按官方公告排程最早界 `2023-10-03T00:00:00Z`，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.01334) 由 `arxiv.content` 登记为 `findable` 的上界是 `2023-10-03T03:19:46.000Z`。区间在北京 10-03，不把该登记秒当作发布时刻。
- [官方题名查询](https://api2.openreview.net/notes/search?term=Demystify%20Efficient%20SMoE&content=title&limit=12)中 [ICLR note](https://openreview.net/forum?id=eFWG9Cy3WK)的公开字段 `odate=1697213872796`（北京 10-14）；同题导入的 CoRR 2023 只链接同 DOI 和 arXiv v2，没有 `odate`，年度占位不证更早发布。[仓库初始 README](https://raw.githubusercontent.com/UNITES-Lab/MC-SMoE/826f9b51a1dfe73315c4500b53a0099af05bfcb3/README.md)仅有标题；[实质 init](https://github.com/UNITES-Lab/MC-SMoE/commit/8a69c6849af8c4b82256cf2bc40ae907b447d6bb.patch)提交时钟为北京 10-03 01:13，与论文同族但提交时钟不等公开时间。未见这些原件证明更早自然日公开同核心全文，不回填 2024 终稿证据。下一题摘为扩展表 UltraFeedback v1。

## UltraFeedback 确版与作者制品

- [arXiv v1](https://arxiv.org/abs/2310.01377v1)未标撤回，提交 `2023-10-02T17:40:01Z`，在当日美东 14:00 截点前；按公告排程，最早界 `2023-10-03T00:00:00Z`。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.01377) `arxiv.content / findable` 的登记最晚界 `2023-10-03T03:20:49.000Z`；整个区间落北京时间 10-03，非实际公开时分秒。[OpenReview 精确题名](https://api2.openreview.net/notes/search?term=UltraFeedback&content=title&limit=15)的 [ICLR note](https://openreview.net/forum?id=pNkOx3IVWI) 为 `odate=1697213872796`（北京 10-14）；匿名提交、CoRR 年度占位和 2024 改题终稿不决定本窗。
- [09-26 数据卡快照](https://huggingface.co/datasets/openbmb/UltraFeedback/raw/82a1b5f06633108ec50925afb158b499f7a79448/README.md)已经有四维与文字评价；[作者 09-26 发布快照](https://raw.githubusercontent.com/OpenBMB/UltraFeedback/563e8f2d8e3105f5fe7afa9b6fcfff4a657facae/README.md)还包含 UltraRM/UltraCM、单用/混用数据和已披露的 Best-of-n。故不计数据、权重及粗略效果首发。确版论文表 2 则把 UltraRM-Overall 单列成对照，原卡未给这一路的相同实验。
- [后来的维护说明](https://github.com/OpenBMB/UltraFeedback#update)确认最初制品的 `overall_score` 有极值误读并于 12-29 更正；不把后见的勘误当 10-03 发布事件，也不能据它重算或宣布推翻 v1 对照。本窗只用该记录解释不能把 WebGPT 差额纯粹归因于更细的 rubric。下个扩展题摘为 DataInf v1。

## PixArt-α 的早稿归属核验

- arXiv 官方 v1 提交为 `2023-09-30T16:18:00Z`，最早公告界 `2023-10-03T00:00:00Z`；[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2310.00426) 的 `arxiv.content / findable` 登记 `2023-10-03T02:58:22Z` 同在北京 10-03。结论只覆盖 arXiv 的公告归属。另查 [ICLR note](https://openreview.net/forum?id=eAKmQPe3m1) 的[官方题名 API](https://api2.openreview.net/notes/search?term=PixArt&content=title&limit=15)：`odate=1697213872796` 是北京 10-14，较早 `cdate` 是投稿记录，不是公开全文。
- [GH Archive 09-28 18Z](https://data.gharchive.org/2023-09-28-18.json.gz)保存的 GitHub `PushEvent` `32182741960` 为 `public:true`，`created_at=2023-09-28T18:44:12Z`（北京 09-29 02:44:12）；作者仓库 head `3b0fcc4c8f3286ecfd916e65179ee46f936e08ac` 树中实有[同题全文](https://raw.githubusercontent.com/PixArt-alpha/pixart-alpha.github.io/3b0fcc4c8f3286ecfd916e65179ee46f936e08ac/static/pdfs/paper.pdf)。独立实读 §2.2–2.4、§3.3 已含三阶段、零输出投影的交叉注意力、共享时间调制加每层偏移、选定时刻重参数化及比较结果。[下一版的公开事件](https://data.gharchive.org/2023-09-29-17.json.gz) `32208048649`（北京 09-30 01:30:09）绑定[另一确版 PDF](https://raw.githubusercontent.com/PixArt-alpha/pixart-alpha.github.io/2f8849cdcd3dff36800268ffb2e5a0596009a5bb/static/pdfs/paper.pdf)，亦含所用机制；[10-02 03Z](https://data.gharchive.org/2023-10-02-3.json.gz)的后续公开 master push 仍指向该 PDF。以上是仓库公开的正面证据，不证明 Pages 部署时间或全球最早瞬间。后来[换 arXiv 链接](https://github.com/PixArt-alpha/pixart-alpha.github.io/commit/f130d8f1056dcd8ec654787c29dc98a5e46dd8ba)不是机制首公开。
- [确版 v1](https://arxiv.org/html/2310.00426v1) §2.2–2.4、§3.1–3.3 和附录 A.5：先复用类条件图像分布的初始化，再学图文对齐，再做高分辨率/审美适配。新增文本交叉注意力残差的输出投影零初始化；时间调制共享一个 MLP、另加每层可学习偏移，对旧去类调制只在选定时刻对齐，不是全时间等价。图 6 保留原每层 adaLN 的 FID 反侧，且 FID 比较样本口径在图注与正文不一致，只采用参数/显存与局部质量的取舍方向。参数、阶段数据、外部编码器/标注及预算同时变化；用 V100 换算 A100、异源基线与不同 FID 都不能给普遍成本比例。前三阶段与两条条件路径已见较早同题稿，不能作为 10-03 首次采用的增量；本窗不改 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。

## RA-DIT 的日期与去重核验

- [v1 提交](https://arxiv.org/abs/2310.01352v1)是 `2023-10-02T17:16:26Z`；适用 arXiv 当地截止和公告表，最早界 `2023-10-03T00:00:00Z`。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.01352) `arxiv.content / findable` 最晚界 `2023-10-03T03:20:14.000Z`。两个界落北京 10-03；登记不是具体上线时刻。
- [ICLR note](https://openreview.net/forum?id=22OTbutug9)的[官方题名查询](https://api2.openreview.net/notes/search?term=Retrieval-Augmented%20Dual%20Instruction%20Tuning&content=title&limit=15)返回公开字段 `odate=1697213872796`（北京 10-14），早期的 `cdate=1695427853444` 不证明公开。Meta 作者目录仅链接同材料，现有[作者制品库](https://github.com/facebookresearch/RA-DIT)仓库在 2024 年才创建；未见具名的更早同核心公开正文。后续 arXiv 修订与正式版均不回填本窗。

## SparseMixer 确版与较早线索

- [arXiv v1](https://arxiv.org/abs/2310.00811v1) 提交 `2023-10-01T22:43:57Z`，按当年美东夏令时采用周一 20:00 的最早公告界 `2023-10-03T00:00:00Z`。同 DOI 的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.00811) 为 `arxiv.content`、`findable`、`registered=2023-10-03T03:07:23.000Z`。可行区间全部落北京 10-03；未把 `registered` 称为实际公告时刻。
- [OpenReview 官方题名接口](https://api2.openreview.net/notes/search?term=Sparse%20Backpropagation%20for%20MoE%20Training&content=title&limit=15) 显示 [ICLR note](https://openreview.net/forum?id=1XDG1Z5Nhk) `odate=1697213872796`（北京 10-14）、[WANT note](https://openreview.net/forum?id=d1KZv5aVqn) `odate=1698494382823`（北京 10-28），不将早于公开的 `cdate` 当全文发布。核同作者；模糊命中 SparseProp 是另一篇。[NeurIPS 讲稿页](https://neurips.cc/virtual/2023/80702)是同家族后续会议信号。
- Microsoft [初始模板](https://github.com/microsoft/SparseMixer/blob/2b229a5e638d407e210598115361e4a1b0a4106d/README.md)尚无该机制；[首个工作代码提交](https://github.com/microsoft/SparseMixer/commit/9695a6b61b02c6b7aecd0d3fc9273a25dc614d61)标 `10-02T15:36:02Z`，但提交时钟不等公开可见时钟，也不是带 WMT/ELECTRA 对照的全文。该早期 README 链到 [2304.08612v1](https://arxiv.org/html/2304.08612v1)，实为 ReinMax 的一般离散梯度研究（Heun，而非本稿的 Top-1 MoE 中点机制加指定实证），不能继承其日期。仅有更早带实际全文或同一证据的可验证公开事件时，定点重开日期。
- 独立复核访问 [10-02 15Z GitHub 公开事件镜像](https://data.gharchive.org/2023-10-02-15.json.gz)时只取得约 62／113 MB 压缩字节后超时；已得部分未见该 repo 的实质公开事件，不能用部分负结果为全时段作证。

## arXiv 续查位置

接续首批四项与扩展表的校准，补各组高信号（如 2310.00194 模块化规划、2310.00297 重复 ICL、2310.00785 长书摘要评价、2310.00867 压缩知识退化、2310.01218 多模态 tokenizer）的题摘、首公开和具体增量判断，不把过滤关键词当贡献判决。优先尝试相关同日分类原榜、同日主榜 #433 后段尤其是 Replacement，以覆盖新稿之外的实质事件。目录缺损归原覆盖路径，不能用新增稿 API 宣称已查修订。不用 arXiv Catchup，不日扫 Weekly；混元按本次暂停。

## 12-19 原榜和具名材料续查

来源窗仍为北京时间 2023-10-03。主榜 [10-03 回放](https://web.archive.org/web/20231003070141id_/https://arxiv.org/list/cs/new)尝试 `Range: bytes=1048576-2097151`，服务在 09-30 与 10-03 的回放之间重定向，未返回可用 `206`，不冒称主榜后段已取。[CL 10-07 recent](https://web.archive.org/web/20231007141220id_/https://arxiv.org/list/cs.CL/recent)实得 10-06 首 25/44；10-03 只在导航，原链接为 `/list/cs.CL/pastweek?skip=167&show=25`。[CV 10-03 recent](https://web.archive.org/web/20231003170542id_/https://arxiv.org/list/cs.CV/recent/)直接实得 10-03 首 25/167，含 `2310.01218` 和 `2307.08041` 两个不同根号，分栏尚不可据此还原。CL 和 LG 的 `new` Availability 最近分别为 10-09 `144125`、`053540`，DC `recent` 的 10-03 查询最近为 09-30 `134155`，均不作当日报告内容。12 个登记分类已按本日作档案查询，其中本轮 `recent` 实取见上述两类；其余回放失败或超时，后续优先 CV 首屏的范围相关题摘、CL 具名分页及 AI/LG/DC 的同日或后续快照，不把客户端失败报作无公告。

| 本轮具名线索 | 事实与处置边界 |
| --- | --- |
| [DataInf v1](https://arxiv.org/html/2310.00902v1) | [精确登记](https://api.datacite.org/dois/10.48550/arXiv.2310.00902)核 `arxiv.content / findable` 与 `03:09:35.000Z`，取此前的 10-03 `00:00Z` 下界。作者仓库对象 `created_at=10-02 04:54:24Z`；[主支确版 README](https://raw.githubusercontent.com/ykwon0407/DataInf/130284d9d1ea72ae3e0fb348f0708d97087639fe/README.md)的 10-02 05:01:28Z Git 时间明确指向部分实现及一个运行示例，没有论文 Fig.1–2 或 Table 2 的对照，不能按代码日期宣称论文已公开。ICLR [9m02ib92Wz](https://openreview.net/forum?id=9m02ib92Wz) 的 `odate=1697213872796`。作者侧已核 §3–4；见正文，不把 LoRA 子空间曲率近似当删数因果。 |
| [SIMD Dataflow v1](https://arxiv.org/html/2310.00574v1) | 具名体系结构抽检。§§IV–VI 的定量主线是 CPU SIMD 的 ResNet/VGG INT8、二值卷积等；Transformer 在 §VII 是相关工作和未来可组合判断，并无相关矩阵布局或端到端 Transformer 反例。当前知识树的 GPU/模型内核约束不由这些数字改变，按范围排除，不引用加速倍率。 |
| [LLM-PFC v1](https://arxiv.org/html/2310.00194v1) | §2、§§3.2–4.1：外部编排模块监控、预测和择优；Valuepath 有树搜索，Steppath 不用；三盘 Hanoi 的 Monitor 消融改变非法动作比例，四盘只有单跑。直接 GPT-4/ICL 对照没有配平模块调用或证明独立外部验证所不能达到的能力。已读图与对照，保留计划验证分工的局部证据，需继续核最早作者发布及具体 Ch79 对照。 |
| [ICL Repetitions v1](https://arxiv.org/html/2310.00297v1) | §3、§4.2 Table 1，固定语义的有效选项重排及无信息标记均可改变按答案槽拆开的准确率，不是参数更新或普适的 ICL 内部机制。arXiv v1 09-30 `08:13:49Z`、匹配 DOI `10-03T02:55:22.000Z`，[ICLR](https://openreview.net/forum?id=bGGYcvw8mp) `odate=1697213872796`。下一步核作者仓早发、Ch8/Ch75 owner 和独立证据。 |
| [BooookScore v1](https://arxiv.org/html/2310.00785v1) | §5 Table 2、附录评估：GPT-4 的 2,048 token 块是分层 89.1 对滚动 82.5；Claude 2 的 88,000 块出现方向翻转 90.3 对 90.9。这是内部连贯性分数，正文有一句与表反向，不能把它当事实忠实或无条件优选。4 人按 100 对比较时，滚动在细节维度更常获选，结构、逻辑和总偏好不同。`registered=10-03T03:06:46.000Z`，[ICLR](https://openreview.net/forum?id=7Ttk3RzDeu) `odate=1697213872796`；待独立核最早正文、评价口径与 Books 归属。 |
| [动态 Prompt 修复压缩模型 v1](https://arxiv.org/pdf/2310.00867v1) | §3.2 从多套已训练 soft prompt 的注意力响应选一条，未选 prompt 被 mask；不是不训练 prompt，也不等于选择成本为零。§3.3 Tables 1–3：3-bit GPTQ Llama-7B 九任务均分 57.55→58.79，不能外推到稀疏模型、完整运行时或“知识从未丢失”。`registered=10-03T03:08:46.000Z`，[ICLR](https://openreview.net/forum?id=SyuQKk7sX2) `odate=1697213872796`；继续核作者侧早稿与独立 Books 评估。 |
| [SEED-LLaMA v1](https://arxiv.org/html/2310.01218v1) | 同期 CV 首屏直接列当窗，DataCite `registered=10-03T03:17:03.000Z`，作者 README 的 10-02 明言指向 arXiv 而不是另外提供的确版，当月 20 日是另一事件。需在新增处置前划清与 [7 月根稿](https://arxiv.org/html/2307.08041v1#S2)的共同机制：早稿已用因果 Q-Former、离散码和反向生成读取；当前重点只看新增训练与实证，不能把整套 tokenizer 报为新。v1 Table 1 离散码 Recall@mean 在两个人口均低于自身连续表示，Table 2 的 CLIP 相似度不等像素保真。待独立核创新边界和 owner。 |

机构同窗复核：[DeepMind 论文目录 p9](https://deepmind.google/research/publications/page/9/)实取 10-05 与 10-02 夹窗，当前 10-03 可见仅 [Cannot Self-Correct](https://deepmind.google/research/publications/48252/) 与 [Analogical Reasoners](https://deepmind.google/research/publications/51283/)；二者只链 arXiv，不提供该日独立确版，已有上下界复算仍不变。[OpenAI 10-26 回顾](https://openai.com/global-affairs/our-approach-to-frontier-risk/)明确回指 10-03 公告，与 RSS 和卡原件一致。[Anthropic 10-05 作者页](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)复核具名窗外事件，不代同期全 Research 页。仅记录实际可见范围。

[AI 10-03 recent](https://web.archive.org/web/20231003170539id_/https://arxiv.org/list/cs.AI/recent/)随后实取目标日首屏 `25/171`；首屏的新高信号题名有 Conditional Diffusion Distillation、CLIPSelf、LEGO-Prover、Corex、Motif、Representation Engineering。已读完整确版摘要，有意义的问题分别在条件注入和蒸馏联合、全局／局部特征域差、经过验证的持久引理、协作调用预算、外置奖励与环境分数、方向可读和干预效果不能代签。下一步按这些有限主张核必要对照、源族和 Books；不能张贴为已完成，也不把两张宽榜余项悉数列为深读队列。GPT-Driver 与 DriveGPT4 摘要已区分坐标轨迹和直接低层控制，需核真实对照及有效性，外推到实际安全不成立。已尝试 CL 导航的精确回放，返回 404。

机构原始接口定点续查（10-02 16:00Z 至 10-03 15:59:59Z）：

- [Seed 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)原件带 locale `US`，组内实取 11/11、`has_more=false`，以 `ArticleMeta.PublishDate` 解码，10-03 夹在 09-09 AudioLDM 2 与 10-20 SALMONN 间。不同机构的原稿 SEED-LLaMA 不归入这个现行目录。现有目录的可枚举历史切片已处理；仍不能证明所有旧 AI Lab 技术材料已迁入。
- [PaddleNLP develop 定点 API](https://api.github.com/repos/PaddlePaddle/PaddleNLP/commits?per_page=100&since=2023-10-02T16%3A00%3A00Z&until=2023-10-03T15%3A59%3A59Z&sha=develop)返回 HTTP 200 空数组，仅限这条分支；Paddle/ERNIE、ChatGLM2、Moonshot 旧站默认分支的同窗 GitHub API 返回 403 限流，不用空结果代替。百度 [2025 迁移通知](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/im88gs8p4)只追述 2023 年 10 月 V2 推理接口，缺具体日和当时确版技术说明，不入本窗。
- [DeepSeek Coder 原仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)给出对象创建 10-20；[当前 Kimi 官方介绍](https://kimi.moonshot.cn/download/app)为产品页面、不载早期技术发稿日期。两家均只关闭所见具名边界，缺 10-03 同期原件不能报零。[MiMo 原仓](https://api.github.com/repos/XiaomiMiMo/MiMo)创建于 2025-04-26，现官方研究序列首批原件也在 2025；仅 MiMo 这条研究线不适用，不延伸到小米其它团队。[MiniMax 官方组织元数据](https://api.github.com/orgs/MiniMax-AI)是 2025 年建对象，历史公司[公开里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100324.pdf#page=6)使该源仍适用；日期需同期技术原件，备案、对象创建或年度回顾均不能替代。

## 确版数据与早稿的第二轮核对

继同期 CV/AI 首屏，不用 arXiv 提交日期当公开。以下精确根号的原始注册均落在 10-03 02:52～03:22Z；适用 10-03 00:00Z 的公告下界且上下界都在同一北京时间自然日。逐题比较返回的公开 ICLR note，使用 `odate` 而非出版年占位或录用时间；下列 ICLR note 均为 10-14 BJT，不代公告或证明一切早稿均不存在。

| 确版 | 可核时间与同族边界 |
| --- | --- |
| Conditional Diffusion Distillation | [10-03 03:21:31Z](https://api.datacite.org/dois/10.48550/arXiv.2310.01407)；[FG9x4k2WZP](https://openreview.net/forum?id=FG9x4k2WZP)确认为同题会议版本；[CoDi 作者仓](https://api.github.com/repos/fast-codi/CoDi)2024-02 创建，CVPR 版亦后出；只核 v1，其中表 1 不支持正文所称全面超越较慢模型，保留有限少步差额。 |
| LEGO-Prover | [10-03 03:03:45Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00656)；[3f5PALef5B](https://openreview.net/forum?id=3f5PALef5B)是具名后公开同稿；当前代码链接未恢复，论文中承诺交付不记当时实际开放；仅取 50 次有效验证集对照，不混 100 次不同输入。 |
| Motif | [10-03 02:52:19Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00166)；[tmBKIecDE9](https://openreview.net/forum?id=tmBKIecDE9)与其他可查同题论坛较晚；[作者仓](https://api.github.com/repos/facebookresearch/motif)创建时间 10-24 17:45Z，只能排除该对象更早已作为代码参考，不能据此确定全部作者渠道。只取原稿游戏行为和评价边界。 |
| CLIPSelf | [10-03 03:21:25Z](https://api.datacite.org/dois/10.48550/arXiv.2310.01403)，[DjzvJCRsVf](https://openreview.net/forum?id=DjzvJCRsVf)为后来记录。作者仓 [b1b12c](https://raw.githubusercontent.com/wusize/CLIPSelf/b1b12c1c82ba4b8ae11f7954ca52b33520505e33/README.md)提交时间换算为 BJT 10-02 23:19:45，早 README 有算法名、两种裁剪策略、脚本与权重链接，误链另一 arXiv；当前文件可读不证明当日可见。已核 v1 §3.2 与 Tables 1–2：同分辨率图级监督盒分类 52.1%，区域监督 72.1%；改用建议区后 74.0%，背景分割类反降 46.8→36.8。暂不重复收机制；定点只查原仓是否已公开相同受控对照及本窗独有差额。 |
| Corex | [10-03 02:54:59Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00280)及 [GDdxmymrwL](https://openreview.net/forum?id=GDdxmymrwL)已核。v1 App C.1 固定 GPT-3.5-Turbo-16k，Table 6 三项平均 Retrieve 略高于 self-consistency，但 TAT-QA 反向，且成本是另一些图上的输入输出 tokens 计量；待核同作者早期制品，以及主实验 §5.3 某一匹配负载的成本/质量差额，不用附录平均直接写成净省。 |

## 主榜回放、旁路与早稿差额

- [Tue, 3 Oct 23 主榜](https://web.archive.org/web/20231003070141id_/https://arxiv.org/list/cs/new)原样回放 1,048,576 字节，普通回放有 Wayback 外壳但同止于 #433 残条；#1–432 可读。页面分组为 New #1–698、Cross #699–781、Replacement #782–1206。准确未取的是 New #433–698、Cross #699–781、Replacement #782–1206。查相邻 10-03 至 10-05 captures 只见同一目标 `cs/new` capture；按缺失区分页和按字节续取未得到不同正文。CV/AI 两张历史首屏分别为 25/167、25/171（见上）；CL 的目标日精确分页 404。这些旁证不能补成原榜全覆盖。
- [DataCite 全类时间查询第 1 页](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A+AND+registered%3A%5B2023-10-02T16%3A00%3A00Z+TO+2023-10-03T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)和[第 2 页](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A+AND+registered%3A%5B2023-10-02T16%3A00%3A00Z+TO+2023-10-03T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=2)实际返回 1,000+415 个不重复登记对象。全类 DOI 登记不等 New 分组，不枚举无新 DOI 的 Replacement；具体归属仍以确版/原分组核验。
- [arXiv OAI Raw cs 日切片](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-10-03&until=2023-10-03&set=cs)实际取 624 条、无续页；[CL 切片](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-10-03&until=2023-10-03&set=cs%3Acs%3ACL)取 67 条。按 Raw 的版本内部时钟筛 09-29 18:00Z 至 10-02 18:00Z（不含），在 cs 得 203 个有后续版本的对象，其中 167 与本日报十二类名单相交。OAI 当日 datestamp 可随元数据更新，不是历史公告，且版本内部时钟不是公开时刻；只用于恢复具名版本，不能填原榜 position 或分段计数。
- 交验前复查 10-02～10-05 的 exact 200 CDX：以 [HTTP 原址为检索键](https://web.archive.org/cdx/search/cdx?url=http%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20231002&to=20231005&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Clength)仍只有同一个 HTTPS capture `20231003070141`（CDX `length=276344` 是归档记录字段，不是回放正文长度）。`cs.CL/new`、`cs.CV/new` 与 `cs/new?skip=781&show=500` 的 exact 200 查询均返回空数组，`export.arxiv.org/list/cs/new` 查询未完成 TLS；不改已有 `recent` 首屏收据。没有可拼接的新分段，仍只按上面的缺失区间或具名版本定点重开。

| 新审确版 | 日界与较早材料；仅计本次采用的增量 |
| --- | --- |
| [Corex v1](https://arxiv.org/abs/2310.00280v1) | 主榜 New #141。v1 提交 09-30 07:11:39Z，DOI 上界见上。作者 [09-15 Git 对象的 README](https://raw.githubusercontent.com/QiushiSun/Corex/b3355e7950e2c48d72102c2fa4f4b7c907f2ed82/README.md)有命名和介绍框架，引言及基线未填，不含 Tables 5–6 或 Fig. 10；树中有初始化 prompts/数据对象，提交时间不证明当时公开。报告只采用 v1 的同任务对照、TAT-QA 反向及费用量尺，不复收早期制品。 |
| [CLIPSelf v1](https://arxiv.org/abs/2310.01403v1) | 同日 CV/AI 列出，v1 提交 10-02 17:58:52Z，DOI 上界见上。旧 [F-ViT README](https://raw.githubusercontent.com/wusize/CLIPSelf/b1b12c1c82ba4b8ae11f7954ca52b33520505e33/F-ViT/README.md)的 AP50novel/mAPr 是下游检测指标，没有 v1 52.1/72.1/74.0 的区域比较。按独立实取的 [05Z](https://data.gharchive.org/2023-10-03-5.json.gz) 公共事件，main 推送 `32266649700` 为 05:14:19Z（head `9f5f8cf…`），`32266672287` 为 05:15:51Z（[head e49aacc](https://github.com/wusize/CLIPSelf/tree/e49aacc7c93146d2410188905152bd8763d9fda0)）；[06Z](https://data.gharchive.org/2023-10-03-6.json.gz) 的 `32267492540` 是 06:08:49Z PublicEvent、无 head，[09Z](https://data.gharchive.org/2023-10-03-9.json.gz)另有两笔后续 push（[具名树 d056894](https://github.com/wusize/CLIPSelf/tree/d0568949a8190db59295bff8dd0538f5a768fb11)）。已查公开树链同 arXiv，公开推送与 PublicEvent 不是同一事件，不能汇成首次代码公开钟；这些实取替换早先两次请求 403 的停点。只收论文确版成对实验。 |
| [GPT-Driver v1](https://arxiv.org/abs/2310.01415v1) | 同期 AI/CV，v1 提交 10-02 17:59:57Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01415)上界 10-03 03:21:42Z。[ICLR](https://openreview.net/forum?id=SXMTK2eltf)公开时钟 10-14 BJT、[工作坊](https://openreview.net/forum?id=Pvjk9lxLJK) 11-08；[作者仓对象](https://api.github.com/repos/PointsCoder/GPT-Driver)于 10-16 创建，三者不构成本窗前同正文。 |
| [DriveGPT4 v1](https://arxiv.org/abs/2310.01412v1) | 同期 CV，v1 提交 10-02 17:59:52Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01412)上界 10-03 03:21:38Z，[ICLR](https://openreview.net/forum?id=DUkYDXqxKp)公开时钟 10-14 BJT；作者[项目页](https://tonyxuqaq.github.io/projects/DriveGPT4/)核到同稿，所见网页不提供早于当窗的确切公开时钟，不混后续闭环版本。 |
| [LLM-KICK v1](https://arxiv.org/abs/2310.01382v1) | v1 提交 10-02 17:42:37Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01382)上界 10-03 03:20:56Z。确版证据保留任务、稀疏样式和闭卷/给证据条件的区别，不收重复的压缩总览。 |
| [GenSim v1](https://arxiv.org/abs/2310.01361v1) | v1 提交 10-02 17:23:48Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01361)上界 10-03 03:20:26Z。[早期 Git README](https://raw.githubusercontent.com/liruiw/GenSim/bcff3964ad7c0bb6b92ed5df688ed98de12c1290/README.md)有仿真说明，arXiv 链未填。实际 [02Z 公共小时包](https://data.gharchive.org/2023-10-03-2.json.gz)中的 main PushEvent `32264709793` 为 02:46:46Z（北京 10:46:46），不是补丁本身的 02:46:43Z；固定 [ecaf111 README](https://raw.githubusercontent.com/liruiw/GenSim/ecaf111fa05544a02de30a3f6536134b4de3ab80/README.md)已链同一 arXiv 根号，独立实看的树和 README 不含实机 Table 1 数字。这是同族公开制品佐证，不当论文实际发布时分或第二个候选。只收 v1 的实机对照，不声称仿真流程首次发布。 |

上述 DOI 原件分别核 `arxiv.content / findable`；除直接有分组证据的条目外，将 10-03 00:00Z 名义公告下界与登记上界配对，不将提交、创建或 DOI 登记本身当首公开时刻。

## 机构同期证据和恢复边界

| 范围 | 实取证据与剩余范围 |
| --- | --- |
| OpenAI | 本轮 [News RSS](https://openai.com/news/rss.xml)实取 1,481 项，按 UTC 自然窗仍只命中系统卡；[10-01 13:31Z Research 回放](https://web.archive.org/web/20231001133100id_/https://openai.com/research)读到同期索引，但在目标日前。RSS 窗已检查；Research-only 发布仍须本窗同期索引/原页，不把 RSS 当全站。 |
| Anthropic | [10-01](https://web.archive.org/web/20231001014752id_/https://www.anthropic.com/research)与[10-12](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research)的 Research 原件可读。后者顶部是两条 10-05 解释性研究，再是 [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems)，原文日期和页面元数据均为 10-04（`2023-10-04T00:00:00.000Z`），不在本窗；只排具名。需本窗目录或有原始日期的具名正文才复开遗漏范围。 |
| Google / DeepMind | [Google 论文现行年筛](https://research.google/pubs/?year=2023)有年份筛选和分页；[10-01 古站回放](https://web.archive.org/web/20231001193915id_/http://research.google/pubs/)实际是 Publication database 入口和主题分类，不是这一天的发稿索引。[09-25 DeepMind Research](https://web.archive.org/web/20230925064504id_/https://www.deepmind.com/research)为精选项目；确能夹窗的是上文记录的官方月博客和 DeepMind Publications p9。分别保留已读范围；需同期的论文列表/具名作者正文和独立公开时钟。 |
| Meta FAIR | [10-04 09:40Z Research 回放](https://web.archive.org/web/20231004094049id_/https://ai.meta.com/research/)是近邻官方快照，显示 NLLB、LLaMA、ArchRepair 等精选，不按 10-03 首公开完整排列；RA-DIT 作者原件仍然成立且不重计。只在取得同期排序索引或另有具名第一方原件时重开未覆盖范围。 |
| Qwen / Moonshot | 通过 GitHub 网页默认分支响应核到 `QwenLM/Qwen:master`、`QwenLM/Qwen-VL:master`、`MoonshotAI/MoonshotAI-Cookbook:master` 的目标 UTC 查询均无 commit groups，限所查分支和提交时钟。Qwen [现行题录](https://qwenlm.github.io/publication/)是精选，博客 exact 200 CDX（10-02～10-05）返回 `[]`，主页与题录的 CDX 请求出现 TLS 错误，不称档案无收录。Qwen 和 Moonshot 均只按同期官方正文或具名有时钟的制品重开，不由现行页面反推。 |
| Z.ai / CogVLM | 网页 `ChatGLM2-6B:main` 日切片无组；`CogVLM:main` 有 [524dd4f 确版补丁](https://github.com/zai-org/CogVLM/commit/524dd4f8224371c7f1aafdbf09a89247a37cb0f4.patch)（10-03 10:53:17Z Git 时钟），增 CLI、模型代码、语言辅助和模板。[10Z](https://data.gharchive.org/2023-10-03-10.json.gz) 旧 403 已恢复，完整 101,157,517 bytes；[11Z](https://data.gharchive.org/2023-10-03-11.json.gz) 亦实取。按 `THUDM/CogVLM`、`zai-org/CogVLM`、仓对象 692935244 及目标 head 检索，两小时未匹配；全窗二级事件索引也无对应记录，但不作一手全窗证明。[现行发布记录](https://github.com/zai-org/CogVLM)的 10-05 17B 不证明此前可见。无本窗正证，不列候选；只在取得绑定公开 PushEvent、同期可定日下载或第一方正文时重开。 |
| ERNIE | `PaddlePaddle/ERNIE:release/v1.5` 网页分支切片无组，与已核 PaddleNLP 分支各自独立；百度 4.0 具名首发在 10-17，与 2025 迁移文档的 2023-10 V2 月级记录不同。缺 V2 同期原说明或历史发布目录；没有 10-03 可证发布，不能报零。 |
| Seed / DeepSeek / MiniMax | Seed 原记录为当次现行年筛 US 11/11、无续页，另查活动 0；本轮同 [公开 API 入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 的默认请求、地区／语言头、locale cookie 或公开查询参数均返回 HTTP 200、`total:0`，未复现 11/11。保留观测差，不报零发布或完整覆盖；恢复需原请求及响应、可枚举旧目录或同期具名件。DeepSeek Coder 的 10-20 原仓对象继续作具名反侧；MiniMax 旧英文博客回放未返回目标页，中文现行档近邻只到 2026。各自仅在获得 10-03 旧机构档或同期具名产出时恢复。 |

## 原榜首段语义补筛及具名复查

重新解析主榜 432 个完整 `dt/dd`，以题名触发词补扫，广义题名有 54 个触发项；另沿已有候选/分组检查无触发的系列。题名命中不是准入，未恢复部分也不因按标题扫描而记无命中。本次采用 v1 的登记已逐项查 `arxiv.content`、`findable`，窗口按当日原榜/分类页，或有日期下界和下列上界的具名证据判；同题 OpenReview 无 `odate` 的索引记录不据 `pdate` 年初占位做归属。

| 具名确版 | DOI 上界（UTC） | 分组/作者材料与取舍 |
| --- | --- | --- |
| [PB-LLM v1](https://arxiv.org/abs/2310.00034v1) | [10-03 02:49:12Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00034) | 主榜 New #19；v1 提交 09-29 14:35:27Z，故不用 10-03 名义下界替代原榜。 [ICLR BifeBRhikU](https://openreview.net/forum?id=BifeBRhikU) 10-14 BJT；作者默认分支按窗终点截取的网页无 commit group，不等证明从未更早发布。 |
| [LoRA ensembles v1](https://arxiv.org/abs/2310.00035v1) | [10-03 02:49:13Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00035) | 主榜 New #20；v1 提交 09-29 16:38:38Z，直接以原榜归日。后续 arXiv v2 提交 10-04 19:13:35Z，v1 Table 1 的有限证据不混新版；同检索返回的近题 adapter ensemble 并非同论文。 |
| [Daemon v1](https://arxiv.org/abs/2310.01041v1) | [10-03 03:12:51Z](https://api.datacite.org/dois/10.48550/arXiv.2310.01041) | [ICLR 488A64eOf6](https://openreview.net/forum?id=488A64eOf6)明确 10-14 BJT；仅计序列期望约束与有限重采样，不重算一般 BoN。 |
| [Muffin / UniMM-Chat v1](https://arxiv.org/abs/2310.00653v1) | [10-03 03:03:41Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00653) | 主榜 New #320；OpenReview 同题 D6Nc9DtTZD 为出版索引，无公开时钟，不能按年占位推为较早正文；只收同图片标签合成消融。 |
| [LURE v1](https://arxiv.org/abs/2310.00754v1) | [10-03 03:06:04Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00754) | 主榜 New #377；具名 [ICLR oZDJKTlOUe](https://openreview.net/forum?id=oZDJKTlOUe) 为 10-14 BJT，[czQZ4aLUb6](https://openreview.net/forum?id=czQZ4aLUb6)公开时钟更晚；数据/代码未复现。 |
| [D²Controller v1](https://arxiv.org/abs/2310.00385v1) | [10-03 02:57:24Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00385) | [ICLR qH8ADnIVII](https://openreview.net/forum?id=qH8ADnIVII) 10-14 BJT；论文已比较各类别固定 k，保留可重复测试反例，不加入时间不明的代码事件。 |
| [Resolving Knowledge Conflicts v1](https://arxiv.org/abs/2310.00935v1) | [10-03 03:10:22Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00935) | [ICLR S7T0slMrTD](https://openreview.net/forum?id=S7T0slMrTD) 10-14 BJT；较晚的同题 note ptvV5HGTNN 属后续，不混任务结果。 |
| [PIT v1](https://arxiv.org/abs/2310.00898v1) | [10-03 03:09:30Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00898) | [ICLR 2tVHNRZuCs](https://openreview.net/forum?id=2tVHNRZuCs) 10-14 BJT；同题索引无早期公开时钟，使用精确 v1 的评价分歧。 |
| [EvALign-ICL v1](https://arxiv.org/abs/2310.00647v1) | [10-03 03:03:32Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00647) | 主榜 New #317；从确版 PDF 读取图表，当前近题论坛检索未提供早于本窗的同材料。 |
| [ZeroI2V v1](https://arxiv.org/abs/2310.01324v1) | [10-03 03:19:32Z](https://api.datacite.org/dois/10.48550/arXiv.2310.01324) | 本窗 CV 首屏；[ICLR RN2lIjrtSR](https://openreview.net/forum?id=RN2lIjrtSR) 10-14 BJT，不与现行项目词条混归。 |
| [DITO v1](https://arxiv.org/abs/2310.00161v1) | [10-03 02:52:12Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00161) | 主榜 New #71；[ICLR wHlYlC2TCM](https://openreview.net/forum?id=wHlYlC2TCM) 10-14 BJT；不与 CLIPSelf 或整套检测数据集重复计作同成果。 |
| [Representation Engineering v1：只取防御监测](https://arxiv.org/abs/2310.01405v1) | [10-03 03:21:28Z](https://api.datacite.org/dois/10.48550/arXiv.2310.01405) | 同期 AI 首屏；同题检索的 DIxWxogqg8 未提供早于本窗的公开时钟。只读有授权的防御监测结果，非发行/行为控制或绕过配方。 |

[GenSim 的具名 ICLR 原稿](https://openreview.net/forum?id=OI3RoHoWAN)实际公开 10-14 BJT；同题 14YqPG4cm0 又较晚。已有早代码边界不由两个较晚 note 推翻。

## 修订旁路的有限差额

下表对象由 OAI/分类旁证具名。确版差额和是否出现在 10-03 的 Replacement 是两项判断；未取得源榜位置的非平凡差额不计 §3，不更动原稿日期。恢复条件为同日分栏页、带日期的确版原文捕获或同期公开事件能够绑定对应版本；提交或当前元数据回填不足。

| 修订 | 对照结果与停止点 |
| --- | --- |
| [MiniGPT-4 v1](https://arxiv.org/html/2304.10592v1) → [v2 §4.2](https://arxiv.org/html/2304.10592v2#S4.SS2) | v1 已有双阶段适配与定性例；没找到 v2 Tables 1–3 所列的一百题人工请求、5,000 个 COCO captions 的 ChatGPT 覆盖评分和 stage-2 生成失败率。仅新对照有再审价值；ChatGPT 覆盖不等视觉保真。v2 提交 10-02 16:38:35Z，[同题 ICLR](https://openreview.net/forum?id=1tZbq88f27) 10-14 BJT；需具体公开事件才补正文候选，不重收四月机制。 |
| [Speech-LLaMA v2 原 PDF](https://arxiv.org/pdf/2307.03917v2) → [v3 §4–5](https://arxiv.org/html/2307.03917v3#S5) | Table 1 报告人口 12→13 个源语言，并引入 E6 将 non-causal prefix + LoRA 放进补全后的配对；在 v3 内 E6 对 E5 平均 BLEU +1.6、与 E4 的 mask 对照 +0.8。v2 已有 CTC、适配和非因果前缀，不能把异人口均值作因果时间增量；不授流式音频提前可见。v3 提交 10-02 06:57:19Z；缺 v3 当窗公告正文或确版公开绑定。 |
| [L2CEval v1 §4/B.1](https://arxiv.org/html/2309.17446v1#S4) → [v2 §4/B.1](https://arxiv.org/html/2309.17446v2#S4) | 引言及 §4 是 48→54 个模型、11→13 个组织；附录 B.1 另说明 few-shot 人口 29→54。主文 MWR 的“五任务”狭于整套七任务，不能把 few-shot 人口差 25 当具名新增模型数或把主排名跨版归因。重开需要 10-03 Replacement/公开事件及对新增模型和表格逐列绑定。 |
| [RCoT v1 §§3–4](https://arxiv.org/pdf/2305.11499v1) → [v2 §4](https://arxiv.org/html/2305.11499v2#S4) | 五月重构、细粒度反馈、回退及 Double-Check 不重收。v2 Table 1 增 LLaMA-13B-Chat 行，§4.5/Table 4 增 Self-Refine 基线和定量对照：SC 30 次为 83.5/5,615.0 tokens，RCoT 3 次为 84.5/5,453.3，1 次为 79.4/1,831.0；不同试次数及工具条件不是单轮自修消融。另实取 [作者实验室 PDF](https://blender.cs.illinois.edu/paper/reversecot2023.pdf)，可核旧重构与反馈，但未见 Self-Refine 或 LLaMA-13B 两个目标信号，其同期 CDX 请求未完成 TLS，不能用该现可读 PDF 给 v2 定日。仍缺 10-03 Replacement 或等效的有时点 v2 确版，暂不入表。 |
| [Diff-Pruning v2](https://arxiv.org/html/2305.10924v2#S4) → [v3](https://arxiv.org/html/2305.10924v3#S4) | 应对的是 09-27 v2 到 09-30 提交的 v3，不能用 05-18 v1 对 v2 的差额充数。受测时步筛选、Tables 1 所用 CIFAR/CelebA 及 §5.3 的高分辨率分支两版均有，未找到拟用命题的 v3 实质更新。 |
| [Admin v2](https://arxiv.org/html/2004.08249v2) → [v3](https://arxiv.org/html/2004.08249v3) | 文本比较在相关处见 Post-LN 编解码注意力推导及 IWSLT De-En 的最大 batch 4000→4096；后者不代表新实验，旧风险/初始化机制不重收。 |
| [HELM v1](https://arxiv.org/html/2211.09110v1) → [v2](https://arxiv.org/html/2211.09110v2)，[早期同题出版全文](https://openreview.net/forum?id=iO4LZibEqW) | 篇幅结构和公式编号变化已见；两版 §1/主实验仍以原 30 个模型、16 个 core scenarios 和七类目标为主；不得将换版等同新的评测规模或全新量尺。无绑定 10-03 的具名新增。 |
| [多模态神经元 v1](https://arxiv.org/html/2308.01544v1) → [v2](https://arxiv.org/html/2308.01544v2)；[代码训练阶段 v1](https://arxiv.org/html/2309.16298v1) → [v2](https://arxiv.org/html/2309.16298v2) | 前者单 LiMBeR-BEIT 限制、§3.3 top-scoring 对随机消融及补充表在两版都能对应；后者核心正文段/表对比未见变动。都不重新计旧机制；如恢复替换榜，只复核能定位到的新证据。 |

## 剩余可见材料的处置

主榜第 #199、#287、#308、#348、#156、#245 均有 10-03 New 原栏。以下 DOI 原件核过 findable 和 arxiv.content；ICLR 同题公开时钟均是 10-14 BJT，不用出版索引的 `pdate` 倒推。

| 具名确版 | 日界和同族 | 采用范围 |
| --- | --- | --- |
| [InstructCV v1](https://arxiv.org/html/2310.00390v1) #199 | [02:57:31Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00390)，[Nu9mOSq7eH](https://openreview.net/forum?id=Nu9mOSq7eH) | 主站确版 PDF/HTML 均实际 HTTP 200；只采用 Table 3 措辞人口与 Appendix A.3 后处理，不由后出会议版本填 v1。 |
| [Pink v1](https://arxiv.org/html/2310.00582v1) #287 | [03:02:03Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00582)，[uI2xBHjgr0](https://openreview.net/forum?id=uI2xBHjgr0) | 以 v1 Table 1 的受测位置和任务组合反向为限；较晚同题索引非更早证据。 |
| [Win-Win v1](https://arxiv.org/html/2310.00632v1) #308 | [03:03:12Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00632)，[N23A4ybMJr](https://openreview.net/forum?id=N23A4ybMJr) | Tables 1–2 保留窗口形状、未完全匹配 token 与全图测试。 |
| [UniAudio v1](https://arxiv.org/pdf/2310.00704v1) #348 | [03:04:52Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00704)，[nhgTmx1TZJ](https://openreview.net/forum?id=nhgTmx1TZJ) | 只计 v1 §2.3、§4 的帧级与码内开销比较。现行 [Microsoft Research 题录](https://www.microsoft.com/en-us/research/publication/uniaudio-an-audio-foundation-model-toward-universal-audio-generation/)映射到 ICML 2024 又标 2023-09，不给日级首公开；该题录 2023 CDX 查询为空，原稿和现行组织所链两个 GitHub 主支在本窗结束前的定点历史均无组。现行 [ICML 确版](https://proceedings.mlr.press/v235/yang24x.html)不用来填原表，若出现 09 月的带时钟原文，只重核同一对照是否先公开。 |
| [LatentDiffuser v1](https://arxiv.org/html/2310.00311v1) #156 | [02:55:42Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00311)，[btpgDo4u4j](https://openreview.net/forum?id=btpgDo4u4j) | 仿真约束与实际执行分开，不沿用后来版本给 v1 写性能。 |
| [Instruction-tuning behavior shift v1](https://arxiv.org/html/2310.00492v1) #245 | [02:59:54Z](https://api.datacite.org/dois/10.48550/arXiv.2310.00492)，[4rCDEEnTvX](https://openreview.net/forum?id=4rCDEEnTvX) | 保留案内归因诊断，不给指令机制或知识不变背书。 |

代表性排除与边界：

- [LightKernel v1 §§II–III](https://arxiv.org/html/2310.01212v1) 是 GTX980 来回握手的早期 GPU 机制样本，不是 ML/LLM 执行。单 SM 只报 host 周期，触发 239 对 CUDA Spawn 3.9k，Wait 却 190k 对 175k；20k 次纯计算循环不含 Copyin/Copyout，且作者需重发完整 mailbox 才消除所见停顿。不能由触发段外推端到端、现代持久 kernel、SLO 或生产能力。未找到同家族新的模型执行证据，按范围排除。
- [RegBN v1 Tables 2–3](https://arxiv.org/html/2310.00641v1#S4)的跨模态去相关比较作用在任务分类器/视频解析，并非共享生成主干或 VLM 融合；MM-IMDb 有改善而 LLP segment event 55.4→55.2，未证稳定改变本项目的融合/校准路线。[冻结模型对话 v1 §IV](https://arxiv.org/html/2310.00845v1) 的编排对照用整套 LENS 对 MATE；Table II 的相关性 3.56 对 3.30 未隔离字幕转换或 prompt，失败例仅说明上游视觉描述可能丢失信息，未找到不同于已有表示瓶颈的受控设计差额。
- [UniTabPT v1 Tables 2–3](https://arxiv.org/html/2310.00789v1#S4)须分两层：WikiTQ 54.21→61.35 是 PFT 后直接在 dev 评估，SQA 52.83→60.95 才使用 30% 下游样本微调。不能写成相同预算，也不能从整体表格序列数据延续训练中识别序列标记、生成目标或多轮任务约束的单独作用。未见改变平台接口或放行约束的成对证据，维持排除。[SELF v1 §4.3/Table 2](https://arxiv.org/html/2310.00533v1#S4.SS3)的两任务累积添加阶段分出训练和推断自纠错，但训练代次同时加数据和计算，后几轮非匹配单轮预算；保留局部正例，不收普适循环增益或机制自发形成。PIT 单独收的是条件改进目标和独立裁判冲突，不并收这组训练轮数。
- [JoMA v1 §§4–6](https://arxiv.org/html/2310.00535v1#S5)限假设下的注意力/MLP 动力学与 HBLT 合成层次验证，未核到可改变标准模型训练选择的对照。[Task Hinting v1](https://arxiv.org/html/2310.00726v1) 的 Table 1 是合成任务、无 hints 的 softmax 工作点，长度 50 与 100 的收益不同；不将窄分布的训练提示或温度外推实际长文本。二者留作代表性范围判断，不从局部演示宣布真实训练机理。
- [TADP v1 §4/Table 1](https://arxiv.org/html/2310.00031v1#S4)是扩散 latent 的下游分割/深度读取，额外的 caption 语义、text adapter 和 latent scaling 对评价条件有影响；不是统一生产标签接口，也无独立原图语义验收。同日保留 InstructCV 的受控措辞人口，不把本套下游组合重写成主线新条件。[新闻核查 v1 §4/Table 2](https://arxiv.org/html/2310.00305v1#S4)比较的外部搜索和 gold fact-check 不是同证据权限，任务特定标签与组装不提供新的独立审查机制；同日报 FELM、冲突检测分别保留已隔离的证据粒度和 precision/recall 反例。
- [WASA v1 §4.1](https://arxiv.org/html/2310.00646v1#S4.SS1)只看授权来源标签的受控识别：Table 1 的 ArXiv/GPT2 top-1 74.84% 与 top-5 98.56% 是不同的候选集合判准，不是证据链认证；来源真实性、所有权及未知提供者的拒绝不由候选排名支持。本次没有适合重复写入的来源验收差额，未读/不复述攻击、去除或规避实现。原榜 #37 与以攻击、漏洞复现或规避为目标的条目不展开；只保条目身份与范围判断。
