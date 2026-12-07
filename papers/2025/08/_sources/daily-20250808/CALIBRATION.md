# 2025-08-08 Daily 首批采证与准入校准

本报告只处理 2025-08-07 北京自然日，执行于 2026-11-22 晚（+08:00）。此文件是作者采证与送审，不是日级复核。未用 Catchup，不请求混元。

## arXiv 原始窗

[Wayback Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250807120000)列到 2025-08-07 12:06:50 UTC 的 [arXiv 官方 CS 历史列表](https://web.archive.org/web/20250807120650id_/https://arxiv.org/list/cs/new)；实取 HTTP 200。页头为 Thursday, 7 August 2025，HTML 解析为 515 New、69 Cross、343 Replacement，三栏均显示无分页余项。按 [2025 适用的公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)核月/日归属；抓取时刻不是公告时刻。此总量为宽名单，不逐条升级为候选或正文阅读。首批用推理／执行、训练／安全评价提示词定位，下批按模型与长上下文、系统、Agent、多模态相关标题有界查漏；完整题摘决定准入。

| 身份 | 初判与审阅边界 |
| --- | --- |
| [CARD 2508.04462v1](https://arxiv.org/abs/2508.04462v1) | New。顺序 propose→verify 形成等待，改为共享候选缓存并并行纠偏；若成立影响推理计划与 draft idle。拟收。必须核候选身份、共享缓存一致性、目标提交规则、对比硬件和已有异步基线；不先采最高加速或精确分布保证。 |
| [HVT 2508.03726v1](https://arxiv.org/abs/2508.03726v1) | New；提交 07-30 与本窗公告不混。优先检验及剪枝若改变实际 verification work，是拟收而非已经证明。原件标早于 arXiv 的会议口头报告，须先定点核有无同核心公开正文；会议日不等正文公开日。 |
| [CRA 2508.04216v1](https://arxiv.org/abs/2508.04216v1) | New。PRM 可能给错解高分，尝试用模型特征重标评分，不改 policy；原文的混杂与可识别性是必要反证，不把命名为因果当证明。拟收仅为评价与训练信号边界，不作通用因果认证。 |
| [T3Time 2508.04251v1](https://arxiv.org/abs/2508.04251v1) | New，完整题摘主张时间/频谱/提示分支与 horizon-specific 门。贡献评价限预测领域分数；未给 LLM 机制或普适跨模态控制的独立证据，普通排除，不因提到 attention 收入。 |

## 非 arXiv 首批样本

- OpenAI [GPT-5 官方发布](https://openai.com/index/introducing-gpt-5/)、[开发者说明](https://openai.com/index/introducing-gpt-5-for-developers/)与 [System Card 入口](https://openai.com/index/gpt-5-system-card/)显示 August 7，直接 HTML 未取得足以逐件转时区的发布字段。[同源官方直播](https://www.youtube.com/watch?v=0Uu_VJeVVfo)的结构化值为 `startTimestamp=2025-08-07T16:50:42+00:00`、`publishDate=2025-08-07T11:36:07-07:00`，都在 08-08 BJT；这证明该直播而非网页首公开时刻。先不把直播并入本窗，也不依据它移正文。对作者更早具名发布与 API 制品只查足以影响归属的原证；安全仅看防护处置边界，不采攻防路径。
- MiniMax [Speech 2.5 官方正文](https://www.minimax.io/news/minimax-speech-25)页面显示 08-07，`datePublished` 显示 00:00Z，不据此猜实际人工发布秒。原文给新增语言与语音例子，但未给设计机制、授权边界的新控制或可比评估条件；按贡献普通排除，先不为不影响处置的精确时分增工作量。若本日原始 release note 有具体可用边界增量，只复核这一事件。

**原停点**：独立校准 3 个 arXiv 拟收、两类普通排除和 GPT-5 发布日期正控；补查 14 日频来源及实际触发范围，再逐批审精确正文与 Books，不以此文件当来源或验收终点。以下独立回执已接替此停点。

## 主会话非作者独立首批准入回执

来源为用户在本日交接中的实际回读回执，原文保留如下。它解决首批和具名抽样的准入，不是全部候选的证据复核、Books PRE 或整日签字。

> 08-08 首批准入由主会话非作者实际回读通过：CARD/CRA/T3Time 各精确 v1 abs；CARD 按 7 读目标提交与真实可比异步，CRA 6 按标准、只在未识别混杂时收窄到不改 policy 的评分器接口；T3Time 维持只通用预测指标。不因主题抄范围。HVT 实核作者 7/9 公开讲稿与 v1 PDF XSum T3，逐列连 HVT 12.0 ROUGE-2 和 73.8 接受／61.5 减验证均相同，且早稿明确 ROUGE-2 反退；早公开同核心关闭，不用会议日。MiniMax 8/7 官方原产品正文只有语言、语音样本和宣传，缺独立边界，维持排除。GPT5 官方直播的 BJT 8/8 与网页日字段分开，网页时间不足保本窗日期缺口，不移旧候选。Google 正文 Curation/Metric/Experiments 支持按 6 入：两种模型、专家内部/模型专家 Kappa 和近邻抽样；文中 400 vs 450 的简单任务训练量口径不齐，专家阈值/均值、类别重新配比、未见生产万倍对照，务必保不确定，也验具体 owner。附抽样 03934、04017、04405 各实读官方题摘，以实验区分记忆/临时估计、显式与独立验证、INT6 序列与真实 binary kernel，拟收通过（03934 保 Gretsi 具名日期线索）；04307 完整题摘目标与比较人口错位、04192 仅特定领域合成代理无通用证明，维持排除不深读风险材料。XSpecMesh 版本事件建议保原有限比较，若有制品真发布线索另查。请将原回执落盘并继续按约束证据与 Books。Seed 2025 论文/Blog 有站方 get_article_list_v2 locale=en 正常可读日期入口，补原子流（仍未停查它）。不得改 Books，提出精确差额由主会话 PRE/落盘。
