# 2024-01-31 Daily：01-30 发现与首批校准

报告日 2024-01-31，来源窗为 2024-01-30 北京时间（UTC 01-29 16:00 至 01-30 16:00，右开）。

## 直接公告

- 共享只读 `20240130-20240130060316.html` 对应 [原站回放](https://web.archive.org/web/20240130060316id_/https://arxiv.org/list/cs/new)，CDX digest `YGZS2CIG65ENXP7YPKLXBQYA563KWCGD`，实读解压 2,056,757 bytes，SHA-256 `8a338a4c3e05baee482d575cbc1a3a1c9c35bd957f4ce03f32748d0ac6d9a930`。H1 Computer Science、dateline 为 `announced Tue, 30 Jan 24`；三段标题相同日期。结构化解析 1,052 对 dt/dd，原榜 1–1052，New #1–588，Cross #589–660，Replacement #661–1052。按[同期排程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，周一 20:00 EST 处于此北京时间日，未以推定时刻替代实际榜。
- 对主/补 12 个相关分类，标题及页内摘要按 `language model/LLM, foundation model, prompting, multimodal, MoE, world model, vision-language, fine-tuning, GPU, Transformer, text-to-image, diffusion, tensor parallel, retrieval augmentation, speculative decoding, quantization, collective communication` 切片，已到 #1052，文本粗筛 189 个位置。原榜不作逐条审阅队列；题摘语义、独立早公开线索和版本仍逐项判断；未以本次数量推测候选数。

## 供非作者校准

| 位置与题摘 | 作者初判 | 具体门槛及恢复方向 |
| --- | --- | --- |
| New #130 [MultiHop-RAG v1](https://arxiv.org/abs/2401.15391v1) | 拟入，Ch66/Ch76 | 分离检索所需证据与给定证据下的问答错误，定位多跳瓶颈，不以 leaderboard 本身充当贡献；核作者早期数据/正文与测试人口。 |
| New #347 [CRAG v1](https://arxiv.org/abs/2401.15884v1) | 拟入，Ch76 | 静态索引失败时，评估返回证据、允许路由到补检或过滤，而不是所有召回结果原样前置；核 score threshold 的可迁移限度与代价。 |
| New #506 [CO2 v1](https://arxiv.org/abs/2401.16265v1) | 拟入资格待早稿，Ch36 | 延后全局通信时用局部更新与稳定性修正交换重叠，需核训练实际步骤及前提；摘要明确为 ICLR Spotlight，定点核 OpenReview 公开记录，不能用 arXiv New 抹掉已披露论文。 |
| New #542 [Iterative Data Smoothing v1](https://arxiv.org/abs/2401.16335v1) | 拟入，Ch31 待 PRE | 用 RM 预测迭代更新软标签；低频比较的有限训练行为与后续策略利用分验，不视作无条件去噪。 |
| New #563 [WRAP v1](https://arxiv.org/abs/2401.16380v1) | 拟入，Ch27/28 | 用同源网页的不同改写形式改变预训练数据配比，需核原文与改写混合、等 token 计算及教师生成的额外成本。 |
| New #109 [Compression Survey v1](https://arxiv.org/abs/2401.15347v1) | 代表排除，读完整摘要 | 综述现有算法与愿景，未提出新的执行机制、可归因取舍对照或纠错。范围内题材不等于新贡献。 |
| New #4、#50、#186、Cross #593 | 代表范围排除 | 材料性质、医疗记录用途或临床视觉分类，不把基础模型名词变成项目方法；不深入敏感正文或操作。 |
| New #19、#104、#346、#466、#530 | 需要安全/代表抽检 | 只做题目范围、撤回/修订和合法防御汇总查看；不复现漏洞、生成攻击流程或传播实现配方。 |
| Replacement #863、#892、#1027 | 待核旧日角色与具体差额 | KV 压缩、预训数据污染、视觉网页任务均不因 Replacement 身份算首次；如有实质设计/纠错只审该版本。 |

## 续跑核验

- 本地直接版核还原日期和终点：三段 Tue 30 Jan，首尾均 1–1052/1052；对 #863/#892/#1027 定点确认 arXiv ID。每项以公告和精确提交历史合核，提交的 UTC 字段不是当日公告时刻。
- MultiHop-RAG [作者数据集的五条提交历史](https://huggingface.co/datasets/yixuantt/MultiHopRAG/commits/main) 与[时间字段 API](https://huggingface.co/api/datasets/yixuantt/MultiHopRAG/commits/main)均可读。初始提交 `32f88a0` 为 2024-01-30T02:28:02Z，上传两份文件的 [e37cfdd](https://huggingface.co/datasets/yixuantt/MultiHopRAG/commit/e37cfddd4286ea6c5723f159cff03289381548e4) 为 02:28:35Z，俱为 01-30 BJT；这是该渠道 artifact 的记录，不是论文首公开字段。§4 的 Hits@K 用作者公开脚本确认为 any-hit 的边界，不声明该脚本即原实验精确代码。
- Replacement #863 是 [2310.01801 v3](https://arxiv.org/html/2310.01801v3)，对 [v2](https://arxiv.org/html/2310.01801v2) 实质新增 §§5.3–5.4 的端到端/额外开销；日期不移给 v1，深入读新增证据见报告。v4 不回填。
- Replacement #892 是 [2310.17589 v3](https://arxiv.org/html/2310.17589v3)，[v2](https://arxiv.org/html/2310.17589v2) 对比定位方法段收窄 exact match 的误报/漏报表述、前文补交叉引用和摘要移除链接。修订不支持更强污染鉴定，入本窗只作纠错证据边界。
- Replacement #1027 是 [2401.13919 v2](https://arxiv.org/html/2401.13919v2)，对 v1 的修改在 Related Work：撤掉对 SeeAct 主要离线的说法，SeeAct v1 已含线上设置与测量。首版仍在真实旧公告日，此处只审正设计/评价比较，不更新后版成绩。
- 三组修订均用精确版本 HTML 提取标题、段落和表格后定点 diff，再回读变化的版本段落。不是逐图或 artifact 复现。CO2 [同一 OpenReview 记录 API](https://api2.openreview.net/notes?id=ZO5cn4IfaN) 续查仍 403；只用 [ICLR 论文记录](https://proceedings.iclr.cc/paper_files/paper/2024/hash/a98846e9d9cc01cfb87eb694d946ce6b-Abstract-Conference.html) 确认身份，不证明首版何时公开。给同一 ID 可核时间和正文的历史原件即可局部重开。

停点：四项原候选与三个具名修订的作者审阅已写入 §4；候选池和来源未封闭，继续剩余主题题摘与实际触发，然后独立核准。Ch31 只登记写入提案，等共享协调。混元用户暂停，不恢复。

## 当窗机构定点

- Anthropic [当窗 07:11:48Z](https://web.archive.org/web/20240130071148id_/https://www.anthropic.com/research)与[窗后近邻 18:26:54Z](https://web.archive.org/web/20240130182654id_/https://www.anthropic.com/research)均实际返回 `PostList`，可见最新 Jan 14，不外推全站。同样查询 Qwen 01-30 到 02-02 的 Blog CDX，只有原 `[20240130032147]`，不能扩成当窗尾部档。Google Research [一月博客目录](https://research.google/blog/2024/01/)没有本窗标题，不替代其 publications。
- Meta 明确 70B 权重公告 01-29，和 01-30 BJT 的导出工件修改分开。查[官方组织的 HF 提交 API](https://huggingface.co/api/models/codellama/CodeLlama-70b-Instruct-hf/commits/main)、两个固定 diff 和[原生仓库提交](https://github.com/meta-llama/codellama/commit/1af62e1f43db1fa5140fa43cb828465a603a48f3)。上游补丁 Date 为 15:40:54Z，Atom 更新时刻为 16:04:42Z；两字段不证明实际公开时分。只按有精确记录的 HF 工件修订审序列化与配置，不平移模型首发、论文、训练方法、权重或实验。
- [DeepSeek-Coder 查询](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2024-01-29T16:00:00Z&until=2024-01-30T15:59:59Z&per_page=30) 与 [DeepSeek-LLM 查询](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2024-01-29T16:00:00Z&until=2024-01-30T15:59:59Z&per_page=30)均 403，不当作空发布日。Seed [官方 2024 出版物接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)在 US 论文 19/18/10 条、CN 各页 0，博客两 locale 各 2 条；降序循 `next_page_token` 到 `has_more=false`，`ArticleMeta.PublishDate` 转 UTC+8 仅筛本窗，实体零命中不是缺失实体不在窗。机构项仅找同期可复查目录或可归窗的一手技术稿。

## 作者收束

- 对 12 类追加 `agent / Transformer / multimodal / model compression / pruning / quantization / serving / retrieval / diffusion` 等题摘主题筛选到 #1052，按三段和精确版本归并。初筛取证位置、评价反侧和 Books 处置在 §4。代表排除 #101 仅为金融表格任务接工具，#150 为数据框的局部执行接口，未见可限定的新隐私/通用工具运行保证；#214 在性别偏差的职业词测试中不把提示改写后的一次结果当真实公平提升。#322 初判为特定素材与难度构造，后经[定点重开](#n322-定点重开)改判。#206 的视觉嵌入敏感性只作鲁棒性筛选，不采操作；#104/#346 主要是攻击研究，不深挖、不采用。#19/#466 项只核合法防御评价范围，不引用攻击能力、复现或案例。#500 按 v1 Fig. 1 仅有特定翻译聚合误差检测诊断，没有独立的新防御能力证据，#530 仅记录防御质量汇总。分子、临床领域维持范围排除。
- Replacement #694 `2205.14570v3`、#747 `2303.14897v3`、#798 `2306.10882v2`、#803 `2306.16048v2`、#810 `2307.08962v2`、#829 `2308.13111v4`、#839 `2309.06054v2`、#862 `2310.01728v2`、#915 `2311.09335v2`：以本榜位置及精确历史定位，对紧前版查新增控制而非按改字数入选。报告 §4 给出母事件判断、当窗增量及各自反证；#863/#892 同样补有母事件一次判断，#1027 定点复用 01-27 的 v1 实际审阅，不再计分。#846/#988 的准入更正见[后文](#ac-复核后的作者更正)。
- 另查 #784 `2305.16128v2` 的数字行：XFact/EFact 样本和摘要/文档控制延续旧版，但 v2 Tables 4–5 增 DAR 等基线及扩展表列，已另入报告 §4，不能按排版排除。未见重要差额的定点项：#757 `2304.08767v2/v3` 规范化正文 260/260，仅会刊元数据替换，防御聚合不变；#814 `2307.14023v2/v3` 577 条规范化段、公式替代文字与表行一致；#909 不采用攻击向修订；#1001 `2401.11864v1/v2` 改名并增 Table 1 的文献对照行，旧方法同组读数未变，不足以构成同预算新实验或新机制；#1013 Losse-FTL `2401.13034v1/v2` 改附录一句对分桶利用的解释而原预处理、投影参数和求逆未变；#1049 `2401.14887v1/v2` 只改摘要与结论措辞，主表没有新增反例，不将结论的措辞强弱代替固定实验。规范化比较不担保图文件逐字节同一。
- 机构和按需：按 01-28～02-02 的 [Google pubs CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20240128&to=20240202&output=json&filter=statuscode:200&fl=timestamp,original,digest)只有 02-02 邻窗首屏回放；DeepMind 正式目录和旧站目录无同期 200 快照，当前精选列表不足够。按同日主题定点查官方域；Kimi 首页只恢复 01-29 壳及 01-31 邻近件，旧平台 Blog、智谱 Research、ERNIE Blog、MiniMax Blog/旧站均无 200 档。当前回顾、官方活动与月级公司历史分别有自己的旧日期，均不能前移为 01-30 原件。CO2 的 [forum CDX](https://web.archive.org/cdx/search/cdx?url=openreview.net%2Fforum%3Fid%3DZO5cn4IfaN&from=20230928&to=20240129&output=json&filter=statuscode:200&fl=timestamp,original,digest) 为空，API 403，已联同具名 arXiv 与 proceedings 限定身份；只按报告 §5 的同 ID 定日正文重开。

当时作者交接：IDS 在报告 §4 提出 Ch31 写前命题；现行限定和待复核范围见后文。作者未注记 Books 通过、未替独立审阅者签 §6。

### CO2 同一 forum 的早期摘要线索

- 以 `ZO5cn4IfaN` 定点查公开历史导出：[Paper Copilot 2023-11-10 快照](https://github.com/papercopilot/openreview/blob/ce14bacbea2752b95bcc643bba041ddbba53ea0c/venues/iclr/iclr2024/iclr2024.11102023.jsonl.zst)实际解压 7,304 行，有同 ID 的匿名标题和已评记录；2023-11-22 和 2024-01-18 快照同 ID，后者已标 Spotlight。该压缩档的仓库入库是后来的整理时间，不作 2023 公开时间或实际评审时分。
- 另一[固定提交的 OpenReview 摘要导出](https://github.com/astenuz/iclr2024-openreview/blob/740c3112f479019d9902780fd627b0b7c19eac7c/data/iclr2024_papers.csv)在 11,841,667 字节 CSV 中含同 ID 记录；[同提交的导出脚本](https://github.com/astenuz/iclr2024-openreview/blob/740c3112f479019d9902780fd627b0b7c19eac7c/download_papers.py)使用公开 OpenReview Submission notes。旧摘要同时描述本地更新、异步通信、滞后惩罚、外层动量裁剪、ZeRO 和最多 128 张 A100，与 [精确 arXiv v1 摘要](https://arxiv.org/abs/2401.16265v1)核心相同；v1 的摘要弱化了旧摘要绝对的扩展说法，但不能仅由摘要变化推出正文新增。两套导出的准入样本、评审分数和更新口径不作为正式评审结论。
- [OpenReview 版本页](https://openreview.net/revisions?id=ZO5cn4IfaN)只返回 Loading，公开 note/history API 仍 403；[作者仓库初始提交](https://github.com/OpenNLPLab/CO2/commit/97108e818e76ff764a068896a467288c447c8705)是 2024-04-07T09:20:42Z，只有 README、LICENSE 和忽略文件，不是早期正文。国家预印本平台同名条目明确来源为 arXiv，非独立作者原件。保留原榜 #506 的 01-30 公告事实；只按报告 §5 的首版原件重开实质差额，不将该家族迁到一个未经证明的首公开日。

## 非作者复核入口

对回只读原榜的三段日期、末位 #1052 及本日 [§3 的固定版本](../../31/README.md#3-候选与判断)。以下为作者核对的 36 项候选，不是独立通过记录。公告归窗与提交分开：尤其 #810 的 v2 提交字段为 01-26 20:47:11Z，#915 为 01-29 17:59:30Z，两者当窗身份由同一 01-30 公告的位置证明，不按版本历史的提交字段迁日。

| 原件 | §3 候选入口 |
| --- | --- |
| New，21 项 | #59、#84、#130、#145、#207、#220、#237、#251、#261、#322、#330、#347、#378、#393、#428、#454、#530、#541、#542、#563、#576 |
| Replacement，14 项 | #694、#747、#784、#798、#803、#810、#829、#839、#846、#862、#863、#892、#915、#1027；前版、母事件判断与今版差额均在 §4 |
| Cross，0 项；Meta 工件，1 项 | Cross 范围 #589–660，按主题筛选无入选；Meta 为 [04:37:56 BJT 模板](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/commit/d1ff2ed5069019bccd91ca07932547a0ff7888c2)和 [06:55:30 BJT 配置](https://huggingface.co/codellama/CodeLlama-70b-Instruct-hf/commit/80509039a782cc64ad437e054074324032d754e8)的同一工件修订，不重计权重发布 |

- [§4 逐项证据](../../31/README.md#4-证据与知识整合)中 4 项已有覆盖（#130 Ch66、#347 Ch76、#563 Ch27、Meta Ch74），31 项仅报告，不依赖共享 Books 写入。A/B/C 的实际复核范围和来源部分抽检见[§6](../../31/README.md#6-复核)，改动及新项按 §5 定点回查。排除从上面的[校准表](#供非作者校准)和[作者收束](#作者收束)进入，单列纠错、安全、设计反证和重要修订；其余按来源、主题、理由抽检并记录未检范围。安全项只核聚合防御证据，不复现或纳入攻击细节。
- [#542 IDS](../../31/README.md#iterative-data-smoothing-v1) 的 `TRAIN-RLHF` 条件差额已经[独立 PRE](INDEPENDENT_BOOKS_PRE.md)与[独立 POST](INDEPENDENT_BOOKS_POST.md)通过。低频对的有效 RM 拟合步幅较小、有限时间可能保留初始差值及偏差，采用边界不扩到唯一稳态或任意比较图；此回执不替其余候选和整日验收。
- 外部保留项从[§5](../../31/README.md#5-缺口与下一步)按原条件重开。CO2 缺同 ID 且可定日的原稿，不作本窗正面证据；机构缺档不作完整性声明。独立证据复核可先推进，不以外部档案或 Ch31 写入为启动条件。

## A/C 复核后的作者更正

- [A 批](INDEPENDENT_BATCH_A.md)：#863 v3 的新证据仅为端到端时延与 profiling 成本，旧显存表不算新增；#59 换回 §5.1 的 A/B 样本口径，#84 说明后层接回及训练吞吐；#145 补结果反侧，#207 定到 v1 PDF，限定整套测试计时。准入、日期、Books 判断均不变。
- [C 批](INDEPENDENT_BATCH_C.md)：#810、#862 保留，版本增量改为 Reflexion 对照及预测跨度/新增质量实验；#839 不称统计交叉验证，#803 限单向图到文，#428、#530 修证据定位与分母。#784 [v2 Table 8](https://arxiv.org/html/2305.16128v2) 的 Surface 15 句 F1 以原表 15.27 为准（C 回执该处误抄 23.17），召回与 F1 分读；独立回执原件不改。
- #988 [v1 Fig. 4](https://arxiv.org/html/2401.10768v1#S3.F4) 已有跨模型和数据的比较人口，按 C 的确版对照，两版 Fig. 4 原图同一、Tables 1–3 数字相同，Fig. 2 加标注未构成新实验。纠正原准入：仅保原榜位置和母事件边界（基座回答代理不能证明实际预训练摄入），不计本窗候选、也不迁母事件日期；只有确版正文或工件指出此版独有的实质差额才重开。
- #846 [v1](https://arxiv.org/html/2309.11765v1) 与 [v2](https://arxiv.org/html/2309.11765v2) 的形式隐私保证未见新增；v2 新设 App. F/Table 15 与 App. G/Table 16，分别是有条件的防御聚合评估和单样本离线费用估算，不是小数取整。按当窗原榜位置纳入，仅报告，不记攻击步骤、不复现、不改共享 Books。R846 新入项和上述正文改动待非作者定点回查。

## N322 定点重开

- 共享原件 `20240130-20240130060316.html` 的 New 段题头为 `Tue, 30 Jan 24`，#322 对应 `2401.15847`。原榜身份与 [arXiv 精确版史](https://arxiv.org/abs/2401.15847v1)配对：v1 提交为 01-29 02:43:40Z，v2 到 02-19；以当窗原榜定首次 arXiv 公告，不以提交迁日，也不用后来的正式会议稿补 v1。
- 旧排除只看题库素材，遗漏 [v1 Fig. 4/Table 3](https://arxiv.org/html/2401.15847v1#S4.SS3) 的输入交付对照：同问题依次移除邻图并裁目标，背景与含真实答案相关信息的提示是两套对照。工程用途是分开诊断交付与识别，不能从已知裁剪目标外推到线上定位或多面板关系。本次新增一个标准审阅、仅报告候选，保留原日，见[日报 §4](../../31/README.md#multipanelvqa-v1)；待非作者复核准入与证据。

## B 批作者更正

- [B 批回执](INDEPENDENT_BATCH_B.md)核当时稿序 13–24。保留 11 项原日期及仅报告处置；#261 把 Fig. 7 人工反馈限定为可选定性示例，#694 限新增 LLaMA2-7B 对照，#747 写明 EPIC-Kitchens-100 与局部窗口行，#798 改用确版 PDF，分开 Fig. 6/App. G 的 Atari 描述区间与 Fig. 3/5/App. H.3 的 MuJoCo。其余按 §4 分清评价、成本及不可外推边界。
- #361 OGEN 保留 01-30 arXiv v1 公告。固定提交的 [11-10 评审导出](https://github.com/astenuz/iclr2024-openreview/blob/bb1d723ab877b52ec7a72fc847705d8563499324/data/iclr2024_reviews_20231110.csv)与[题摘导出](https://github.com/astenuz/iclr2024-openreview/blob/bb1d723ab877b52ec7a72fc847705d8563499324/data/iclr2024_papers.csv)匹配同一 `PKICZXVY9M`，题摘已描述类条件合成与自蒸馏。[正式会议页](https://iclr.cc/virtual/2024/poster/18711)用来核身份，不代早稿。v1 PDF §§3–4/Tables 1–3 的给定类名和 CoOp 新类 11 集均值 63.22%→69.54% 只保存为确版技术笔记，跨数据集协议不能与该均值合并；在缺可定日早期正文或等价版本差分时，不认作本窗独有的证据，不给分、入候选或进 Books。恢复条件见[§5](../../31/README.md#5-缺口与下一步)。
