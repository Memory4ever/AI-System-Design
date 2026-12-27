# 2023-02-03 Daily：官方公告与来源停点

北京时间 2023-02-02，UTC `[2023-02-01T16:00:00Z, 2023-02-02T16:00:00Z)`。本文件是作者原件记录，尚未过准入。

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230202010000&to=20230203005959&output=json&filter=statuscode:200&fl=timestamp,length,original,digest&collapse=digest&limit=18) 后取得同期 [03:23:00 UTC 原页](https://web.archive.org/web/20230202032300id_/https://arxiv.org/list/cs/new)：页头 `announced Thu,  2 Feb 23`，列全 `1-477`，New 1–277 / Cross 278–316 / Replace 317–477。早件 [01:09:54 UTC](https://web.archive.org/web/20230202010954id_/https://arxiv.org/list/cs/new) 仍显示 02-01 榜，不拿捕获时间代公告。正确原页临时存 `/tmp/asd-daily-20230203/cs-20230202032300.html`，SHA-256 `28a3a043ceb1afcd075112a02e744ad2a7c9b1714b9d8697e8eedb3ac9d4875c`。
- 当日待在原榜内按模型机制与训练、视觉语言生成、推理/硬件、Agent/检索与评价定位主题和有实质信号的更版。尚未声称进入逐项审阅、完成来源覆盖或日级验收；不扫宽榜全文。
- [Google 当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-01T16%3A00%3A00Z&published-max=2023-02-02T16%3A00%3A00Z&max-results=50)一页只有 [The Flan Collection 官方博客](https://research.google/blog/the-flan-collection-advancing-open-source-methods-for-instruction-tuning/)，原 `published=2023-02-01T10:16:00.003-08:00`，北京 02-02 02:16。原文确指公开任务、模板和方法，并链接 [FLAN 的 flan/v2 目录](https://github.com/google-research/FLAN/tree/main/flan/v2)；机制、任务对照及提示混合已在前一天的 [精确 v1](https://arxiv.org/html/2301.13688v1)，不要当新论文／新性能。另核 artifact 自身何时公开，不用 Blog 日期直接改其首次公开。
- Hunyuan 用户暂停，本日不访问。其余每日机构和 DataCite 补检待处理。

## 首批准入请求

已从该日原件按清单分类过滤标题、保留 New/Cross/Replace 身份，再定点读下面的完整题摘。四个主题为语言训练与使用、多模态表示、模型系统和评价；标题命中数不作关闭分母。未请求安全范围外的正文。

| 原件 | 作者拟裁与日期注意点 |
| --- | --- |
| New #27 [In-Context RALM v1](https://arxiv.org/abs/2302.00083v1) | 冻结 reader 可把 grounding 改成输入条件，不需修改 LM 架构；除通用检索还比较 reader-aware ranking。与 01-31 RePlug 的分文档概率混合是不同输入／融合接口，不混两文的成本与评价。 |
| New #30 [Distracted by Irrelevant Context v1](https://arxiv.org/abs/2302.00093v1) | 在同一数学问题控制无关上下文，发现更多输入可能损害问题求解；比较明确忽略指令及多样本推理时须保模型、样本构造和生成预算。 |
| New #108 [TAP v1](https://arxiv.org/abs/2302.00247v1) | 对训练 DAG 识别重复子图并折叠数据／张量并行搜索；比较的是 planer 费用与所得计划质量，不能把搜索倍率当训练 speedup。待轻核首次公开是否更早。 |
| New #170 [mPLUG-2 v1](https://arxiv.org/abs/2302.00402v1) | 将跨模态共享模块和模态专属处理拆开，以不同组合消费图文视频目标；须核多任务共享是否有隔离模态干扰的直接对照，而非只将 30 多任务成绩归给模块化。 |
| New #185 [Feed-Forward Blocks and Contextualization v1](https://arxiv.org/abs/2302.00456v1) | 不是只用 attention 权重解释上下文混合；追踪 FFN、残差和归一化如何改变上下文化度量，且变化可相抵。只查所测 masked LM 和成对输入，不先写为所有 decoder 机制。 |
| New #249 [Synthetic Prompting v1](https://arxiv.org/abs/2302.00618v1) | 以稀缺人工示范为种子，反向构造问题、正向重写推理链再筛选；示范生产与在线选择各有成本，不将自生链当真值。 |
| New #273 [Stable Target Field v1](https://arxiv.org/abs/2302.00670v1) | 以参考 batch 对中间噪声尺度的目标作条件加权，明确引入有限 batch 的偏差与预算。已标 ICLR 2023 接收，先查是否有更早原稿；确认范围前只作日期待定，不列为落窗候选。 |

分层排除/待核样本：New #46 [2302.00117](https://arxiv.org/abs/2302.00117v1) 是已有视觉模型加结构特征做地产估值，未表明表示接口新增；New #165 [2302.00389](https://arxiv.org/abs/2302.00389v1) 是文献/数据指南，未提出新比较；New #228 [2302.00561](https://arxiv.org/abs/2302.00561v1) 是现成图像生成器对雕塑设计的用户研究，未改模型生成/部署机制。New #158 [2302.00378](https://arxiv.org/abs/2302.00378v1) 已标 EMNLP 2022，具备参数选择实证但待去 ACL 原始日期确认，不以 arXiv v1 自动收录。New #2 [2302.00003](https://arxiv.org/abs/2302.00003v1) 的公告注记明确和 02-02 AltUp 大幅重叠；只比外部表比较是否新增对照，不重复收 AltUp 机制。Replace #466/#473/#474 保留本窗精确修订待比较，初版不移窗。

## 原件续核和尾批线索

- [OpenAI RSS](https://openai.com/news/rss.xml)取到 1,492 条，解析各 `pubDate` 并按北京时间 02-02 过滤后为 0；仅指该官方 RSS，不扩张为所有论文。
- [DataCite 原入口](https://api.datacite.org/dois)按 `prefix:10.48550 AND registered:[2023-02-01T16:00:00Z TO 2023-02-02T15:59:59.999Z]`、language model/diffusion model/vision-language/model quantization/inference scheduling 标题组合及 `page[size]=100`，总 1 页 1 项：`10.48550/arxiv.2302.00070`，同期 New #22。核完整题摘：用文本嵌入投影缩小给定偏差方向，影响基础模型在不改视觉主干下的分类/生成消费边界。拟入后验不同数据/偏差定义、主任务性能和投影范围，不写普遍公平；DataCite 只补身份，公告仍由正页判定。
- #158 同名 [ACL 正式记录及原论文](https://aclanthology.org/2022.emnlp-main.726/) 给出 2022-12 论文集（[PDF](https://aclanthology.org/2022.emnlp-main.726.pdf#page=1) 首页列 12 月 7–11 日），与本日 arXiv v1 同作者、同 BERT 模块子集和 LayerNorm 核心结论；没有具名新贡献信号，排除本窗首发。不将另篇 Hidden State Variability 当该论文。
- #273 STF 取得 [OpenReview 匿名原参考稿首页](https://openreview.net/references/pdf?id=fN0F8cWG4#page=1)，同参考 batch、目标加权和有限偏差；[官方论坛](https://openreview.net/forum?id=WmIwYTd0YTF)与该参考 PDF 的窗前精确 CDX 均空。匿名身份及搜索标签不能单独定公开日；暂无可核前时点，不以 arXiv 榜抹掉早稿信号，继续定点寻找有时间的原论坛或当时公开索引。
- #466 的本窗是 REPLUG v2（提交 02-01 00:15:18Z），#473 是 Visual ICL v2（08:38:14Z），#474 是 DisDiff v2（03:44:24Z）；这些是仅供关联公告的提交时刻，均只核 v1→v2 的必要差额。
- #466 [REPLUG v2](https://arxiv.org/html/2301.12652v2) 与 v1 的正文、图表制表文字定点对照，差异集中于摘要语法、介绍和相关工作引用，冻结 reader、分文档概率与检索器训练对照未变；#474 [DisDiff v2](https://arxiv.org/html/2301.13721v2) 与 v1 抽取的全部正文段、图表标题及制表值一致，未发现本窗实质修订，不拿后期 v3 的附录量级覆盖它。
- #473 **重要更正**：[v1](https://arxiv.org/pdf/2301.13670v1#page=6) 与 [v2](https://arxiv.org/pdf/2301.13670v2#page=6) 的文字和主表相同，但从 PDF 实物渲染的图 3 数值和图形不是同一件。按[独立确版放大核对](ADMISSION_COORDINATOR.md)，示例 (a) UnsupPR/SupPR 从 29.34/92.32 改为 74.44/91.69，(k) 从 23.21/49.87 改为 42.10/49.03；这些是展示单例，不是总体统计，汇总表未变，不推断作者重跑方式。对照图像只从原 PDF 渲染，未复现实验。
- FLAN 官方仓 `flan/v2` 远端 main 历史已从 GitHub 仓克隆；[任务和 mixture 确切提交](https://github.com/google-research/FLAN/commit/2c79a315c9855fde5e4dc966448bbe56b13a97f7) committer 为 `2023-01-10T22:26:03-08:00`，本窗无该目录新提交。Git 提交时间不单独判最早公网可见；博客是本窗可证官方发布说明，未见同窗新增机制、数据证据或确切新 artifact 内容，作同家族发行渠道记录而不重列论文。
- STF 的 [作者仓](https://github.com/Newbeeer/stf)由 v1 引出，但 GitHub API 限额，未取得明确 public event 或 release；[ICLR 2023 Call for Papers](https://iclr.cc/Conferences/2023/CallForPapers)及 [Dates](https://iclr.cc/Conferences/2023/Dates)至多说明公开评审及会议决定流程。不同层级边界不可补成该稿的公开钟点；没有具名时段线索，不扫 GH Archive，保持外部日期保留。
- Seed 用原始 US/CN × 论文/博客四份响应按 `[1675267200000,1675353600000)` 过滤 `PublishDate`，原总量 11/0/0/0、无 next，精确本窗均无条目。Meta Newsroom 的当窗一项为地区选举治理动态，排除技术贡献；[FAIR 02-02 首屏](https://web.archive.org/web/20230202091820id_/https://research.facebook.com/publications/)实际 HTML 含后续分页 `/publications/page/1/?s`，Availability 对该 URL 的最近捕获是 02-06 11:52:15Z，不能替代本窗。首屏也显示较晚标签，只按具名原始日期判断。GLM-130B 和 ERNIE 日切片本次是 403 限额，不借用前一天的空结果。
- #2 [External Memory v1](https://arxiv.org/html/2302.00003v1#S6.SS4)分开同族内容：§6.2 的 T5 交替更新参数及训练吞吐已见 [02-02 AltUp](../../02/README.md#altup-v1)，不重列其机制或用重复结果抬分。§6.3/Fig. 3 与 §6.4/Table 5 是另外的查询选择证据：比较表规模与专家宽度，再在同一额外参数预算内各取较好配置，token-ID、Softmax 与相似度桶并非同运行费用或同 rank／桶数。保留前两类查询和对照目的，不采用额外理论为普遍保证；只将表查询的差额送独立准入。
- #108 TAP 复核具名 [OpenReview 论坛](https://openreview.net/forum?id=8-A6uV38KGX)与 [PDF](https://openreview.net/pdf?id=8-A6uV38KGX)线索：精确日期查询（2022-09-01 至 2023-02-02）两条 CDX 均空，当前官方 notes API 返回 `ChallengeRequiredError`。索引的公开日期字段不得替代论坛首发原件；本窗可确定 arXiv 事件，独立核准前先不把 OpenReview 线索说成确证同版早稿或报告结论。

## 首批之后的具名差分

- New #121 [Xenos v1](https://arxiv.org/html/2302.00282v1)拟入：§4 的算子连接以保持局部性为目标，按 DSP 资源拆算子则检验另一项并行收益，§7.1–7.4 的受测范围实际包含 Bert，TMS320C6678、ZCU102 分开报告完整/仅横向/无方案与资源。§7.2 的总体文字对两设备哪项占比更大的陈述与紧跟的解释不一致，不据此归出固定设备排序。§7.6 另有分布式反侧（PS 同步可使推理更慢），Figure 11 未纳入慢基线的 Bert-L/Bert-S；不把混合模型总区间说成 LLM 比例。未见具名早原文信号。
- Replace #421 [DSNO v2](https://arxiv.org/html/2211.13449v2)拟入重要修订：v1 已有 CIFAR-10、1 次调用的并行轨迹和 v1 App. A.5 的 V100 早期成本；不把 DFNO→DSNO 改名当新增。v2 §4.3/Table 2–3 新增 class-conditional ImageNet-64：1 次 DSNO FID 8.35 对 1-step 蒸馏 17.5，但 2-step 蒸馏 7.2 单项更好。V100 的单次实际前向 0.080s 对原 backbone 0.066s，不从 NFE 减半推出计算减半。新训练轨迹 230 万、最高 700 GB、64×V100 混合精度约七天；不是免费用原 checkpoint，也非支撑任意求解器质量。
- New #182 [Knowledge Selection v1](https://arxiv.org/abs/2302.00444v1)的同作者 [ACL 2022 正文](https://aclanthology.org/2022.findings-emnlp.464/)在 2022-12 已发表，同一按训练阶段选择蒸馏信号的 actor-critic 方法和 GLUE 评价，不把本窗 arXiv 登榜重计。New #129 的几何研究含范围外资料，只从题摘识别并保留排除，不延伸深审；其它常规主题命中不扩扫全文。
