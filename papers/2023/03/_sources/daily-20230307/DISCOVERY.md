# 2023-03-07 Daily：发现与首批准入

唯一来源窗：北京时间 2023-03-06，UTC 2023-03-05 16:00:00 至 2023-03-06 16:00:00（不含右端）。本页是作者记录，不是独立复核。

## 原榜与筛选边界

- [03-06 UTC 全 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230306&to=20230306&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal) 有多个快照；[20230306015225 原件](https://web.archive.org/web/20230306015225id_/https://arxiv.org/list/cs/new) 的页头和三段均标 `Mon, 6 Mar 23`，不是由 replay 日期推断。原榜共 481 条，New #1–243、Cross #244–289、Replace #290–481；首批所列均为原榜首次事件，除另有更早正文线索。03-05 的捕获记录中有 03-03 公告，不挪入本窗。原始回复暂存 `/tmp/asd-20230307-arxiv.html`。
- [DataCite 组合条件辅助查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-05T16%3A00%3A00Z+TO+2023-03-06T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 为 300/300/51，三页 651 个独立 DOI。登记清单检查身份、不替换直接公告；不拿它判断文稿首公开、修订或完整覆盖。
- 收窄到语言模型目标/推理和评价、生成目标/采样、多模态表示/普通环境交互、训练存储/调度/并行、部署状态等。按 language model、prompt、self-attention、diffusion、representation、pipeline parallel、memory、retrieval、test-time adaptation、benchmark 等及同义表达发现，再按完整题摘判断。宽表不设逐项队列；范围外受限主题不读正文、不转交。Hunyuan 暂停且未访问。

## 首批拟入选

原榜完整题摘已读，精确版本原始摘要入口已取；[首批](FIRST_SLICE_INDEPENDENT.md)与[第二批及具名修订](SECOND_SLICE_INDEPENDENT.md)独立准入后，已纳入 [日报 §3–4](../../07/README.md#3-候选与判断)合计 21 家族。以下为当时的初筛理由，施测条件和归因看报告证据。

| 原榜 | 暂定增量，及决定结论的后续对照 |
| --- | --- |
| #11 [ViT self-attention 的感知分组](https://arxiv.org/abs/2303.01542v1) | MODEL-SELF-ATTENTION：注意力权重不能直接解释为人类视觉显著性；检验在受控相似性/单例刺激中 separation/归组方向，并限定于所测特征、架构和层。 |
| #16 [Counterfactual Edits for Generative Evaluation](https://arxiv.org/abs/2303.01555v1) | PLATFORM-EVALUATION-SYSTEM：全局图像分数无法指出组合失配，用相对于任务条件的概念编辑归因，并按概念聚合；核检测器/参考条件与人工评价的反侧。 |
| #30 [Mixture of Soft Prompts](https://arxiv.org/abs/2303.01580v1) | TRAIN-DATA：标签本体限制不能仅由生成器直接输出满足，转为多提示控制合成输入、再训练预测器；核去噪贡献、同标注成本和合成监督的适用范围。 |
| #66 [Ada-Grouper](https://arxiv.org/abs/2303.01675v1) | TRAIN-PIPELINE-PARALLEL：网络争用导致 1F1B 频繁暴露通信等待，允许在显存约束下调整 kFkB 微批组大小；核独占网络、静态 k、争用及内存边界。 |
| #85 [NovPhy](https://arxiv.org/abs/2303.01711v1) | PLATFORM-EVALUATION-SYSTEM：常规模拟表现掩盖状态改变后的适应问题，形成 novelty×场景矩阵，将变化后退化、适应速度与已见任务分开；只读模拟中的评价设计，不作真实环境安全或动作复现。 |
| #106 [Phase Space Langevin Diffusion](https://arxiv.org/abs/2303.01748v1) | MULTIMODAL-GENERATIVE-PARADIGMS：不是只选噪声调度，在辅助状态空间联合设计保持目标分布的 forward 转移；核理论条件、分数估计实践、同 NFE/求解器及图像基准边界。 |
| #117 [FedML Parrot](https://arxiv.org/abs/2303.01778v1) | TRAIN-DISTRIBUTED-TRAINING：带客户端持续状态的模拟不宜按客户端数直接分配空间；串行复用设备、两层聚合和独立状态管理改变可模拟规模；核统计更新语义，不把 GPU 模拟或联邦拓扑当隐私保证。 |
| #165 [Prophet](https://arxiv.org/abs/2303.01903v1) | MULTIMODAL-REPRESENTATION：不给 GPT-3 裸图问或泛检索，而用下游 VQA 的候选答案及答案感知例子限制条件；核任务标注、图像证据、例子选择或候选泄漏的边界。 |
| #166 [EcoTTA](https://arxiv.org/abs/2303.01904v1) | PLATFORM-PRODUCTION：让在线适配的反传集中在冻结网络外的轻量模块，并以 frozen stream 自蒸馏约束；核真实激活开销、持续遗忘、同分布训练和跨域顺序的边界。 |
| #168 [BLOOM 翻译评估](https://arxiv.org/abs/2303.01911v1) | PLATFORM-EVALUATION-SYSTEM：将过生成和答错语种和译文本身质量分开，比较少样例/不同资源语种下的变化；核评分和截断/模板混杂，不把一代模型试验当普遍性。 |
| #243 [Visual Perception with a pre-trained Diffusion model (VPD)](https://arxiv.org/abs/2303.02153v1) | MULTIMODAL-REPRESENTATION：已训扩散去噪块不必运行完整生成链，语言条件和交叉注意可暴露其空间语义给感知头；核适配器、条件来源、预训练与下游预算。 |

## 分层排除与恢复队列

- [第一段独立准入回执](FIRST_SLICE_INDEPENDENT.md)核 #11、#16、#30、#33、#66、#85、#106、#117 可继续，并复核 #2/#7/#17 排除。#17 原榜明确与 [2208.06555](https://arxiv.org/abs/2208.06555) 文字高度重复，未见足以改变生产模型 kernel 决策的当窗差异。#62 [RePreM](https://arxiv.org/abs/2303.01668v1) 保留原题摘所示的轨迹遮盖表示增量，但 [AAAI 历史日程第 11 页 #10329](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Sunday-February-12-Poster-Session-Schedule-1.pdf#page=11) 是题目、作者都相同的 02-12 海报列项。6 月的正式出版不消除实质早公开可能；按日报 §5 隔离，不改挂其他日期。

- 范围外或只局部移用：#7 [Factify 2](https://arxiv.org/abs/2303.01510v1) 拼接现成图像/文本特征做特定竞赛，没改变多模态表示机制；#78 [DWFormer](https://arxiv.org/abs/2303.01694v1) 的动态窗只展示语音情绪分类，题摘不足以支持更广的时序/执行边界；#245 课堂物理教育评价、#287 一般稀疏回归不因 ChatGPT 或稀疏关键词并入。受限主题未进入审核队列。
- 与范围相关但题摘无相称贡献：#2 [Ternary Quantization: A Survey](https://arxiv.org/abs/2303.01505v1) 按投影与优化重新分组，并未在题摘给出改变精度/加速结论的对照；#17 [BenchDirect](https://arxiv.org/abs/2303.01557v1) 的 CPU/GPU 编译微基准生成不是训练/推理 kernel 的测量证据，保留为边界抽样，不读额外执行材料。
- 日期/同文线索待关闭：#33 [Alexa Arena](https://arxiv.org/abs/2303.01586v1) 的 Amazon 原目录只给年份，核原版及更早公开；#41 [SMoE-Dropout](https://arxiv.org/abs/2303.01610v1) 有 ICLR 早版；#151 [POPGym](https://arxiv.org/abs/2303.01859v1) 与 #241 [SMC-Bench](https://arxiv.org/abs/2303.02141v1) 有 ICLR 早正文线索；#231 [Coreset Stability](https://arxiv.org/abs/2303.02095v1) 有 TMLR 稿；#242 [CaFo](https://arxiv.org/abs/2303.02151v1) 有作者仓库；#265 [Diffusion Minimax](https://arxiv.org/abs/2303.01861v1) 有 ICLR Workshop，论文记载投稿并非公开。查具名公开事件与核心正文，不以索引标示年代判早。
- 具影响 Replace 以原榜公告与官方版本史绑定：#323、#347、#355、#357、#359、#369、#438 七件仅按下表实差进入 §3；#433 同核心不重收。#427 [行为模仿 v2](https://arxiv.org/abs/2301.10677v2)官方页标签为 ICLR 2023，未出现具名页的可采用设计纠错或受控评价信号；不打开其实践细节，仅在出现普通范围的具名增量后重开。其余宽榜替换不视为逐项关闭。

## 到期机构的本窗检查

- [OpenAI Research 20230306012935 实页](https://web.archive.org/web/20230306012935id_/https://openai.com/research) 为同期 Research index，未见本窗日期的相关条目；本地重滤 [现存 News RSS](https://openai.com/news/rss.xml) 1,492 个可解析日期项，本窗 0；两者不证明原栏目完整。
- Anthropic 旧 Research 与 FAIR Publications 分别做 03-05 至 03-06 精确入口 CDX，空。Meta [Newsroom 本窗查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-05T16%3A00%3A00&before=2023-03-06T15%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title) 有 1 条体育内容，核 `date_gmt` 落窗、无研究命中；不代 FAIR。
- [Google Research 官方 Atom 本窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-05T16%3A00%3A00Z&published-max=2023-03-06T16%3A00%3A00Z&max-results=50) 返回有效 XML，0 条；[Google Pubs 20230306033720 原件](https://web.archive.org/web/20230306033720id_/https://research.google/pubs/) 只恢复列表壳，无可按日核对的出版条目；DeepMind 旧 Blog 精确入口 CDX 空。只有同期日期题录或具名原发布（可核核心内容和首公开）才重开其缺口。
- Qwen 原品牌 [04-11](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)、Moonshot [2023-04 成立](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)、MiMo [2025-04 开源](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3) 晚于本窗；DeepSeek、Z.ai、Seed、ERNIE、MiniMax 当前具名入口的同期 CDX 均空，不用后发目录冒充历史覆盖。Hunyuan 不恢复。

## Replace 定点确版与准入裁决

| 原榜本窗版本 | 用哪个旧版比较，发生了什么 |
| --- | --- |
| #323 [4-bit Conformer v4 §4.1/Table 1](https://arxiv.org/html/2203.15952v4#S4.SS1) | 对比 [v3](https://arxiv.org/html/2203.15952v3#S4.SS1)，Large Conformer 浮点、8-bit 仅权重、4-bit 仅权重体积分别由 472/118/61 MB 改为 475/139/82 MB，原对应 WER 未变；§4.2 生产模型 Table 2 的 E1/E3/E4/E5 不变。重要数值修订，不宣称训练机制更换、实测时延或改值原因。 |
| #347 [Language Models Can Teach Themselves to Program Better v3 §4.3/App. E](https://arxiv.org/html/2207.14502v3#S4.SS3) | 对比 [v2 §4.3](https://arxiv.org/html/2207.14502v2#S4.SS3)，新增合成程序谜题与训练/测试题数据的表征距离检查和分类讨论；仅使用普通程序合成评测，不复刻工作流。小表征距离不是无污染证明。拟纳入评价增量，是否改变既有数据边界待复核。 |
| #355 [Learning Better Masking v2 §5.2/Table 3](https://arxiv.org/html/2208.10806v2#S5.SS2) | [v1](https://arxiv.org/html/2208.10806v1) 已有 Masking Ratio Decay 和按词性调权两种机制及 GLUE/SQuAD；v2 重排表并首次增加 CoNLL-2003 NER 及训练/微调超参细节。局部受控任务扩展，不称新目标或预训练成本普遍下降。 |
| #357 [LED v2 §4.3–4.5](https://arxiv.org/html/2208.13661v2#S4.SS3) | 对比 [v1 §4](https://arxiv.org/html/2208.13661v1#S4)，在线一支 dense 召回、lexical teacher 与排序一致正则已存在。Table 4 的 LED 39.6 MRR@10/98.3 R@1k 未变，v2 增显著性标记；但 Table 1 的 BM25 DL’19/20 nDCG@10 49.7/48.7→50.6/48.0 并有评价列移除，后两列不沿用旧版。作为可比性澄清交独立校准，不据改值猜重跑协议或给出系统速度。 |
| #359 [Petals v2 §3.3/Table 3](https://arxiv.org/html/2209.01188v2#S3.SS3) | 对比 [v1 同节](https://arxiv.org/html/2209.01188v1#S3.SS3)，BLOOM-176B、3 台单 A100 80GB、1 Gbit/s、低于 5 ms RTT 时，单请求长度 128/2048 的推理为 1.22/1.11→1.71/1.54 **steps/s**；100 Mbit/s、100 ms 行由 0.89/0.80 改为 1.23/1.11 **steps/s**。对应并行前向保持 70.0/253.6、19.7/112.2 **tokens/s**，不能贴给单请求，也不能把差当新路由策略提升。仅核测量和普通协作推理，不采用安全或隐私保障。 |
| #369 [Spatial Entropy v2 §5.2](https://arxiv.org/html/2210.00841v2#S5.SS2) | 存在 ID 跨作品：同 ID 的 [v1 PDF](https://arxiv.org/pdf/2210.00841v1) 标的是另一篇连续潜变量画面插值稿，[v2 PDF](https://arxiv.org/pdf/2210.00841v2) 才是 Spatial Entropy。用真实家族早期 [2206.04636v2](https://arxiv.org/html/2206.04636v2) 对读，已有空间熵、注意力图分割与 ADE20K 迁移；本窗稿补 VOC 2007 检测和 VOC 2012 语义分割（Tables 5–6），不把不同 benchmark 的结果直接排成同列。后来 [2206.04636v3](https://arxiv.org/html/2206.04636v3) 的标题、表行和图表题注与本窗稿一致，不替代本窗精确身份、不额外计数，也不解释误置原因。 |
| #433 [Continual Learning of Language Models v3](https://arxiv.org/html/2302.03241v3) | 与 [v2](https://arxiv.org/html/2302.03241v2) 逐表对读，主要软掩码/对比损失、顺序与消融没有新对照，改动主要在介绍或引文；不重新收录。 |
| #438 [Where to Diffuse v2 App. A](https://arxiv.org/html/2302.07261v2#A1) | 相比 [v1](https://arxiv.org/html/2302.07261v1)，新增把自动转移求法和学习 inference diffusion 扩写到 score matching/noise prediction 的附录，明确 score 拟合不足且仍需终态匹配先验；v1 已有可学习多变量过程，Tables 1–3 不变。只提出适用条件/推导的修改，未新增在替代训练目标下的性能证据。 |

### 早稿核对停止位置

- #41 [SMoE](https://openreview.net/forum?id=w1hwFUb_81)、#151 [POPGym 旧正文](https://openreview.net/references/pdf?id=s9f0mxX-t)、#241 [SMC-Bench 会议正文](https://openreview.net/pdf?id=J6F3lLg4Kdp) 已定位实际同核心的 ICLR 主会记录；[ICLR 2023 官方规则](https://iclr.cc/Conferences/2023/CallForPapers)第 6 点明稿件在通知后公开，[实际通知日程](https://iclr.cc/Conferences/2023/Dates)在 2023-01-21。它支持早于 03-06 的方向，但明确不从常规日程反推出单篇精确日期。OpenReview Forum/API 返回浏览器验证，若要判同日发布有新机制或最早精确日期，需取得具体稿的公开版本事件与相应正文；暂不作为本窗 v1，独立复核需检查划界。该主会规则不套用于 #265 Workshop 或 #231 TMLR。
- #33：Amazon 题录只给年份，但 [Amazon Science 同团队技术发布](https://www.amazon.science/blog/amazon-releases-code-datasets-for-developing-embodied-ai-agents)明确 03-20，晚于本窗 arXiv，不是更早正文证据。本窗 [Alexa Arena v1](https://arxiv.org/abs/2303.01586v1) 补充拟准入：虚拟家居普通任务采集人的对话、环境交互与成功证据，机制在于让非专家可运行的数据闭环而非能力上线；核采样与基线能否观察同一状态、不能外推真实机器人。
- #231：[TMLR 编辑部 03-12 邮件](https://groups.google.com/g/tmlr-announce-weekly/c/hUrkhO2NxoM)列为 New submissions 并给出 [scfhGSagyF](https://openreview.net/forum?id=scfhGSagyF)。邮件晚于本窗，不证更早公布；Forum/API 有验证，若出现带公开读权限的具体同文日期才重新判优先。[Coreset Stability v1](https://arxiv.org/abs/2303.02095v1)先补入准入校准：不能默认复杂 scorer 胜过随机，以受测底模/集合大小/预训练匹配度下的随机对照检验选择成本，分析不依赖领域医学应用。
- #265：[ME-FoMo 官方说明](https://sites.google.com/view/me-fomo2023/call-for-papers)规定只公开录用论文，02-03 投稿不能充作公开证据；03-03 通知也不等于当日公开。已找到本论文的[原审稿](https://openreview.net/references/pdf?id=PwjspRnlL)、[录用稿](https://openreview.net/references/pdf?id=cfuExYs_B)及[五月现场议程](https://sites.google.com/view/me-fomo2023/schedule)，录用稿现可定位到有 Workshop 页眉的正文；[该 PDF 的目标期限 CDX](https://web.archive.org/cdx/search/cdx?url=openreview.net%2Freferences%2Fpdf%3Fid%3DcfuExYs_B&from=20230303&to=20230306&output=json&fl=timestamp,original,statuscode)实回 200 和 `[]`，仍缺首次开放时间。作为具体早于 03-06 的可能性单列，不先采纳；仅需带同文/公开权限及日期的 Workshop 记录或较早的作者公开正文，不追查私人投稿。
- #62：以协会登记方的 [Crossref DOI 原件](https://api.crossref.org/works/10.1609/aaai.v37i6.25842)核到 `published/issued = 2023-06-26`（日期精度）、`created = 2023-06-27T13:04:54Z`；都只支持六月书目事件。AAAI 02-12 原榜表列项没有同场海报正文链接，不能当作二月精确正文边界。
- #242：arXiv 所链作者仓库的 [README 首次提交](https://github.com/ZrrSkywalker/CaFo/commit/2d2883647825500c654648b906e118d0687af634)实查提交者时刻为 2023-06-14T16:49:47+08:00，晚于本窗，不是更早正文；不外推私有历史。[CaFo v1](https://arxiv.org/abs/2303.02151v1)补充拟准入：针对少样本识别，将两种对比表征通过已标注/合成样本缓存的可学习权重接入，而非每次向生成模型发请求；核模型组合、缓存更新和合成样本比例的消融及上游预算，不能只凭榜单或把离线成本算作零。
