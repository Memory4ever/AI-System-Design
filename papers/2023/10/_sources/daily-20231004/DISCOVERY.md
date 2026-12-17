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
| [M-SMoE v1](https://arxiv.org/abs/2310.01334v1) | 10-02 16:51:32Z | [03:19:46](https://api.datacite.org/dois/10.48550/arXiv.2310.01334) | 先消专家神经元置换差，再按路由统计合并，约束来自校准流量而非结构可折叠就无损；看稀有 expert 与再压缩对照。 |
| [UltraFeedback v1](https://arxiv.org/abs/2310.01377v1) | 10-02 17:40:01Z | [03:20:49](https://api.datacite.org/dois/10.48550/arXiv.2310.01377) | 待判准入：多模型响应与结构化 AI 数字/文字反馈何时能产生可复用训练信号；查不同维度、数据重叠与人评校准，不能把规模/高分当长期增量。 |
| [DataInf v1](https://arxiv.org/abs/2310.00902v1) | 10-02 04:59:19Z | [03:09:35](https://api.datacite.org/dois/10.48550/arXiv.2310.00902) | 低秩参数空间下简化影响函数的近似计算；核阻尼与比较对象，相关度不当删样本的真实反事实。 |
| [SIMD Dataflow v1](https://arxiv.org/abs/2310.00574v1) | 10-01 05:11:54Z | [03:01:51](https://api.datacite.org/dois/10.48550/arXiv.2310.00574) | 系统代表样本：当前 API 题名为 YFlows，不是 v1 题名；查实际 kernel/负载和评价，判断寄存器驻留与调度复用能否迁移至本项目主线，不能用数字或关键词孤证。 |

## BTR 确版与归属

- [arXiv v1](https://arxiv.org/abs/2310.01329v1)提交 `2023-10-02T16:48:47Z`，最早可能公告 `2023-10-03T00:00:00Z`；[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2310.01329) `arxiv.content / findable` 的登记为 `2023-10-03T03:19:39.000Z`，整个区间在北京 10-03，不把登记时刻写成实际发布时刻。v1 无撤回标记。[OpenReview 作者条目的官方题名查询](https://api2.openreview.net/notes/search?term=Binary%20Token%20Representations&content=title&limit=15)返回 `3TO3TtnOFl`、`odate=1697213872796`（北京 10-14）；较早 `cdate` 非公开字段。[作者提交公开列表](https://github.com/csarron/BTR/commits/main.atom)中 09-29 的[确切 README](https://raw.githubusercontent.com/csarron/BTR/e4ebf573c4abd933323191eed18862030f5255ae/README.md)只有标题和之后发布代码的通知，无正文或方法；提交时钟也不证明当时公开。实际代码 init 属 2024，未发现更早公开同核心正文。2024-05-07 日报里的 v2 是较晚的新增比较，不移动或重审。
- 精确 v1 §3、§4.2–4.4、表1–3：固定段库及同系 reader 的五任务实验，区分保留离线段表示的储存开销、实时融合中的 token 合并和训练恢复损失。仅在报告保留适用域，不以预计算替 decoder KV，不将 ICLR 终稿数字回填。下一题摘从 M-SMoE v1 继续。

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
