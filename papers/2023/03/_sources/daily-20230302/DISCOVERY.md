# 2023-03-02 Daily：原始来源与首批准入

本窗北京时间 2023-03-01，UTC `[02-28 16:00, 03-01 16:00)`。仅 Daily，未用 Catchup。原件缓存 `/tmp/asd-0302.cc9rdzya`。

## 实取来源与边界

- 全 CS/cs.CL 同窗精确 CDX TLS 失败；Availability 的 03-01 01:10Z 实报超时，09:10Z 和 15:40Z 只定位 [02-27 23:12:26Z 的实际旧榜](https://web.archive.org/web/20230227231226/https://arxiv.org/list/cs/new)，页头 Mon 27 Feb、Thu 23→Fri 24 收件，不是本窗 Wed 1 Mar。不能用这份老榜替当日 New/Cross/Replace 或断言缺失类别零项；仍需当日实际原始公告、原邮件或同等真实名单。
- 精确 CDX 后续重试已返回：[全 CS](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230228160000&to=20230301155959&output=json&filter=statuscode%3A200)、`cs.CL`、`cs.LG`、`cs.CV` 同一 UTC 时窗均 HTTP 200、`[]`。这是索引空，消除了最新响应的不确定性，不是当天原榜存在或缺失的证明。未扩扫其它天。
- [DataCite 定窗字段投影](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-02-28T16%3A00%3A00Z+TO+2023-03-01T15%3A59%3A59Z%5D&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cregistered%2Cstate&page%5Bsize%5D=650&page%5Bnumber%5D=1)两页 650/161，唯一 811 DOI；不把登记全量转变成逐篇审阅。按本项目训练、条件生成、多模态推断、Agent 提示接口、推理数据流和评价看标题/近义邻域；逐项读入围完整 v1 题摘。下表 arXiv 日期只限可核精确版本，v1 唯一提交按 [官方历史 EST 规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)最早为 03-01 01:00Z，再与同日 `arxiv.content/findable` 的 exact DOI 登记界组合，整段落在北京 03-01。登记不替代实际公布时刻、先前正式/非正式出版、或重要 Replace。
- OpenAI 官方 News RSS 1,492 条按原发戳裁本窗零；Meta Newsroom 窗口空，FAIR 精确 CDX TLS，实际近邻还不能代本日。Google Atom 有 [Search 的 dataset 展现](https://research.google/blog/datasets-at-your-fingertips-in-google-search/)和 [research community 回顾](https://research.google/blog/google-research-2022-beyond-research-community-engagement/)，发戳分别为 02-28 14:13 / 11:40 PST，均在本窗；前者是搜寻已有数据与 Schema 生态展示、后者是机构年度交流，不给定模型训练或基础设施的新控制/兼容证据。Google Pubs 和 DeepMind 精确历史入口 TLS；Anthropic 近邻是 03-09。具名 GLM 与 ERNIE 接口为 403，不作零条。Hunyuan 继续用户暂停未访问。
- Pubs 用正向 Availability 的 [02-28 17:03:09Z 同窗位置](https://web.archive.org/web/20230228170309/https://research.google/pubs/) 实取 200，网页声明 `publicationsJsonPath` 指向 `publications-b048c9e16b6c4366c0466718c2ef3db93a3fbc91c883eb6a387b89317273a951.json`。[该原数据路径回放](https://web.archive.org/web/20230228170309id_/https://research.google/static/data/publications-b048c9e16b6c4366c0466718c2ef3db93a3fbc91c883eb6a387b89317273a951.json)和现站原同路径都 404，Availability `archived_snapshots={}`。因此网页真实在窗但目录未读；恢复要求同哈希数据、同窗可读题录，或有日期的具名原发。DeepMind 最近为 03-12 05:38:03Z，FAIR 为 02-28 05:57:31Z（北京 02-28），均在窗外。

## 首批拟入选与边界

以下 UTC 登记统一为 03-01。

| 原件 | 精确 v1 提交 → DOI 登记 | 贡献与定点证明 |
| --- | --- | --- |
| [Vid2Seq v1](https://arxiv.org/abs/2302.14115v1) | 02-27 19:53:49 → 01:54:04 | 将叙述句边界转伪时间标签，视频定位与描述通过共享自回归序列一起学习；须把伪时间偏差、实数据有监督基线和跨任务开销分开。只讨论模型机制，不接触受保护影音。 |
| [DSSformer v1](https://arxiv.org/abs/2302.14120v1) | 02-27 20:08:36 → 01:54:11 | 用对角状态空间替 Conformer 的 depthwise 时域卷积；可比较有限局部核与长距离状态展开，核等模型预算、受测英文语音集及实时成本是否一致。 |
| [Weighted Sampling for MLM v1](https://arxiv.org/abs/2302.14225v1) | 02-28 01:07:39 → 01:56:47 | 控制被遮监督的位置分布而非只调语料比例；频率和训练 loss 作为两个采样变量，须核罕见词、迁移指标及增加重算的代价。 |
| [Linear Spaces of Meanings v1](https://arxiv.org/abs/2302.14383v1) | 02-28 08:11:56 → 02:00:39 | 在冻结 VLM 的概念空间里学习少量“理想词”方向替代分词代数；比较合成与真实类别何时线性可复用，不证明此空间是真实因果结构。 |
| [CoDraw-iCR v1](https://arxiv.org/abs/2302.14406v1) | 02-28 08:41:53 → 02:01:12 | 把协作画图中何时需澄清和是否认出澄清拆为两个测量问题，补不确定性不能从任务指令自动判全的证据；留自然询问分布、对话上下文和独立结果置信。 |
| [GEMBA v1](https://arxiv.org/abs/2302.14520v1) | 02-28 12:23:48 → 02:03:58 | 比较有/无参考的零样本译质打分、端点规模及 MQM；只采系统层与特定语言对，不从系统排名签逐句偏好或事实可靠性。 |
| [In-Context Instruction Learning v1](https://arxiv.org/abs/2302.14691v1) | 02-28 16:06:35 → 02:08:08 | 固定的跨任务示例拼接是否对不同未见任务另有价值，不能以 task-specific 上下文替代；考察早期端点、训练侧指令调优与输入成本，不引申到权限。 |
| [AccelTran v1](https://arxiv.org/abs/2302.14705v1) | 02-28 16:17:23 → 02:08:28 | 把运行时数值稀疏选择、分块数据复用与能执行该表示的硬件结合；核硬件模拟、难例质量和动态压缩开销，不把芯片能效预测当 GPU SLO。 |
| [DepthGen v1](https://arxiv.org/abs/2302.14816v1) | 02-28 18:08:21 → 02:11:08 | 用扩散后验表达单目几何歧义，训练须处理缺深和递推时分布不匹配；对照只测可用深度/域、生成样本的开销，不作物理闭环保证。 |
| [EvoPrompting v1](https://arxiv.org/abs/2302.14838v1) | 02-28 18:37:25 → 02:11:39 | LLM 仅作为普通 NAS 的提案变异；算训练/验证预算区分搜索候选数量、真实架构质量和人类调参基线，仅取 MNIST-1D/算法学习模型结构，不采用代码执行流程。 |
| [Mask3D v1](https://arxiv.org/abs/2302.14746v1) | 02-28 16:45:21 → 02:09:27 | 从单幅 RGB-D 帧学几何先验，避免多视角配准和相机姿态输入，但仍需配对 RGB-D。核 2D backbone 与预训练数据是否匹配；后续 [CVPR 2023 正式稿](https://openaccess.thecvf.com/content/CVPR2023/papers/Hou_Mask3D_Pre-Training_2D_Vision_Transformers_by_Learning_Masked_3D_Priors_CVPR_2023_paper.pdf) 不替代本窗 v1 或推早。 |
| [Adapter Incremental Continual Learning v1](https://arxiv.org/abs/2302.14314v1) | 02-28 05:11:40 → 01:58:56 | 在任务增量协议同时分开可训练参数预算和频率/时间轴注意力计算；核是否依赖已知任务身份、遗忘指标与被省掉的注意力部分，只取分类实验不访问影音资产。 |
| [SMoA v1](https://arxiv.org/abs/2302.14413v1) | 02-28 08:47:20 → 02:01:23 | 把单偏差监督适配器换成共享输入、稀疏路由的多适配器，检验能否同时处理多种数据集捷径；专门看同训练集对照、域内代价与所谓 adapter 专门化证据，不外推稳健性保证。 |

日期保留：[meta-mapper v1](https://arxiv.org/abs/2302.14794v1) 的唯一提交 02-28 17:46:18Z、`findable` 登记 03-01 02:10:37Z 在本窗公告限界。作者 [官方仓](https://github.com/ivonajdenkoska/multimodal-meta-learn) 链到 [ICLR 2023 原论坛](https://openreview.net/forum?id=3oWo92cQyxL)，固定稿摘要是同一 frozen encoder + episode 更新 mapper；不能由接收年份或搜索索引推确切早日，OpenReview notes API 与固定 PDF 请求均 HTTP 403。需可验证的同核心原版公开时钟；若早于本窗，仅核本窗 v1 相同协议有无控制增量，不记首次和不改邻日。

日期/确版准备：上述具名 OpenReview 论坛和作者仓的 CDX 精确查询自 2022-09-01 至窗尾均 HTTP 200 空，仍无更早可核的同版日期。其它十二份拟入选 exact v1 HTML 已按原 ID 取到；EvoPrompting 仅保确版题摘，待获准才定点看允许的普通 NAS 比较，不提取执行流程。此处不把获得正文当审阅完毕。

其它分层：提示知觉匹配的单一数据集调参不自动进入候选。纯长文或图蒸馏综述按已有内容分类排除；医学等暂停领域仅标题分类、未访问正文。

待首批准入独立校准、进一步原件判断及有界证据；没有 Books 写入。
