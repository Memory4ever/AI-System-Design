# 2023-03-24 Daily：发现与初筛停点

本窗：北京时间 2023-03-23，UTC 2023-03-22 16:00 至 2023-03-23 16:00（右开）。本页仅记录作者发现与首批拟入选，不是独立复核收据。

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230323010000&to=20230323155959&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=14) 的 [01:00:13 UTC 原榜](https://web.archive.org/web/20230323010013id_/https://arxiv.org/list/cs/new) 页头写 `announced Thu, 23 Mar 23`；一页 1–504，New #1–290、Cross #291–325、Replace #326–504。原始正文 SHA-256 `fd5cc9b532dbb9316a2857000395c3edde1292107d1944eb15806d09f52092ae`。不以回放日期代替公告头。
- 从 arXiv 约定分类按多模态表示、生成、对齐、世界模型、训练/量化、GPU kernel 与推理、评估和 Agent 主题收窄；对三段相关标题做查漏，再读可能改变设计的完整题摘。宽榜非逐项审阅队列。受限主题不读取正文、不转交。
- [DataCite 补检](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-22T16%3A00%3A00Z+TO+2023-03-23T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)：实取 1–3 页 713 条，713 个唯一 DOI。末秒小数尾段 `15:59:59.001Z`–`.999Z` 另查超时，复取缩至 `page[size]=10` 也超时，不能写空。登记只给 v1 线索或交叉日期依据，不能替代当日 Replace 公告。

## 首批拟入选或需独立校准的边界

以下为已读原榜完整题摘的机制线索。[非作者准入回执](ADMISSION_COORDINATOR.md)已核原榜 SHA 和 23 项 v1；作者的逐项证据与 Books 判断已进[实稿](../../24/README.md#4-证据与知识整合)。均不代终审，早期作者页与个别工件另做日期隔离。

| 原榜位置及原文 | 需要重新考虑的决定 |
| --- | --- |
| #16 [MV-MR](https://arxiv.org/abs/2303.12130v1) | 既有视觉自监督靠负样本、聚类或停止梯度避塌陷；引入非学习多表征对可学习嵌入作依赖正则，检验能否替代上述具体约束，并隔离自监督与蒸馏预算。 |
| #21 [EZSD](https://arxiv.org/abs/2303.12145v1) | CLIP 蒸馏候选区域偏已知类、源目标特征分布不同；比较特征重新归一化和开放区域提议，核对短训练是否独立于二者或依赖新数据。 |
| #25 [Text2Motion](https://arxiv.org/abs/2303.12153v1) | 单个技能可行不推出整串可行；用学习的技能可行性信号和下层序列搜索约束语言规划，核对可行性与抽象目标解释的证据。只取一般实体规划机制。 |
| #37 [MAGVLT](https://arxiv.org/abs/2303.12208v1) | 单一顺序 AR 难双向填充；在同一视觉/语言通路比较迭代并行 mask 预测与 AR，核对解码延迟和混合训练目标对公平归因的影响。 |
| #40 [Locally Conditioned Diffusion](https://arxiv.org/abs/2303.12218v1)、#46 [SALAD](https://arxiv.org/abs/2303.12236v1) | 前者以带文字的空间框分配条件再做扩散蒸馏，后者以先部件位置后部件形状的潜变量分解支持部件编辑；分别检查条件冲突和形状训练先验，不能合并成一个家族。 |
| #88 [SUPMER](https://arxiv.org/abs/2303.12314v1) | 少样本 soft prompt 易过拟合且依赖初始化；自监督构造元训练任务并学习少样本梯度变换，核查跨任务收益与元训练预算。 |
| #103 [NUWA-XL](https://arxiv.org/abs/2303.12346v1) | 串行外推长视频无法同时保持场景全局关系与生成效率；先全局关键帧、再递归区间扩散并行，核对长窗训练与并行速度的条件。 |
| #116 [Weakly Supervised Video Representation Learning](https://arxiv.org/abs/2303.12370v1) | 无帧级时间标注时，检验顺序约束能否让全局视频文本对比与局部伪对齐共同承载跨模态时序，而不误对齐重复或省略动作。 |
| #118 [Kernel Launcher](https://arxiv.org/abs/2303.12374v1) | 调优工具能搜索但产物难回到运行时；捕获 CUDA 启动并将按输入/设备/精度调优产物接回即时编译，示例是流体工作负载，判断范围限通用 kernel 集成机制。 |
| #135 [EDGI](https://arxiv.org/abs/2303.12410v1) | 轨迹生成式规划可复用空间、对象交换与时间平移对称；使模型保对称、由任务条件打破对称，检验样本效率与具体任务约束范围。 |
| #137 [CLIP²](https://arxiv.org/abs/2303.12417v1)、#139 [BiCro](https://arxiv.org/abs/2303.12419v1) | 分别检查真实场景的 2D/3D 对应代理怎样把任务扩展到点云，以及相似度双向一致性何时可把错配二元标签替成软监督。 |
| #173 [Is BERT Blind?](https://arxiv.org/abs/2303.12513v1)、#176 [MEGA](https://arxiv.org/abs/2303.12528v1) | 前者拆出纯文本测试中的隐式视觉任务与非视觉 NLU，后者核查不同语言和任务的协议及英语结果外推；不以新增基准数决定准入。 |
| #185 [Q-HyViT](https://arxiv.org/abs/2303.12557v1) | 混合卷积和线性 attention 的小型 ViT 不必复用标准 ViT PTQ 粒度；检查过渡块重构对动态范围/零点问题的影响而非外推到 LLM。 |
| #221 [CIM](https://arxiv.org/abs/2303.12670v1)、#226 [Pix2Video](https://arxiv.org/abs/2303.12688v1) | 分别检验局部到全图的相关性而非像素重建是否产生可迁移表征，以及在冻结图像扩散模型里用锚帧注意力和 latent 调整传递编辑的时序边界。 |
| #239 [Sparks](https://arxiv.org/abs/2303.12712v1) | 对未公开研究版本的跨任务观察与失败只作探索性评估；若纳入，只检查可核的反例、抽样和模型版本差异，不按论文标题收为 AGI 证据，不查阅不必要的操作性内容。 |
| #266 [Zero-Shot Calibration of LVLMs](https://arxiv.org/abs/2303.12748v1)、#275 [Can we trust the evaluation on ChatGPT?](https://arxiv.org/abs/2303.12767v1) | 分别判断零样本 CLIP 的温度常数能否在同模型跨提示/数据复用，以及闭源可变模型 case study 的污染信号能支持哪一级结论。 |
| #284 [FeatureNeRF](https://arxiv.org/abs/2303.12786v1)、#287 [Instruct-NeRF2NeRF](https://arxiv.org/abs/2303.12789v1) | 以可重投影的 3D 状态而非孤立帧作持久约束：前者用冻住的 2D 教师蒸馏 3D 语义场，后者交替改写训练视图与优化场景，分别核对语义和编辑证据。 |

当前分层排除样本：#19 [2303.12135](https://arxiv.org/abs/2303.12135) 完整题摘，法律文献 SemEval 任务适配，不是通用上下文机制；#47 [2303.12237](https://arxiv.org/abs/2303.12237) 标题即可判定为特定临床影像分割范围外；#34 [2303.12194](https://arxiv.org/abs/2303.12194) 完整题摘，仅在特定 LiDAR 感知给出通道/任务融合与数据集收益，作为边界抽审；#15 [2303.12128](https://arxiv.org/abs/2303.12128) 完整题摘，泛用 LiM 仿真平台，未指明本项目模型访存的可比边界。#181 [2303.12538](https://arxiv.org/abs/2303.12538) 给的是手物交互图像而非可执行闭环，对 VLA 不直接采纳；作为生成条件/表征的准入近邻请复核，而非因未做真实机器人就排除生成贡献。

### Replace 精确版定点校准

下列为本窗替换事件，旧版只用于比本次实际变化。较早论文家族不按本公告重报首发。

| 原榜 | 精确版及需要核验的影响 |
| --- | --- |
| #397 [GPTQ v2](https://arxiv.org/pdf/2210.17323v2#page=13) | 2023-03-22 13:10:47Z 提交。PTB/C4 已在 v1；v2 新增/改动的是 A.2 的可复算协议、`g128` 行以及部分质量和计时结果。旧数据集覆盖和算法首发不重入。 |
| #435 [SparseGPT v3](https://arxiv.org/pdf/2301.00774v3#page=12) | 03-22 12:33:46Z 提交。相对 v2 新增 Fig. 7 同 mask/Hessian 的重构对照与附录 A.1 分层 2:4；v2 已有稀疏+4-bit，不能重算。局部误差不替任务质量/运行速度。 |
| #460 [加权 ELBO v2](https://arxiv.org/pdf/2303.00848v2#page=7) | 03-21 22:23:51Z 提交。cosine 密度改为 `sech(λ/2)/(2π)`；有限区间右端点原子归一质量为 `w(λmax)/w(λmin)`，以式 10–11 保总质量，不复制 v2 未归一的文字。A.4 后续比值常数仍有笔误，不用于实现。 |
| #468 [VideoFusion v3](https://arxiv.org/pdf/2303.08320v3) | 03-22 11:24:34Z 提交。v2/v3 主机制、评价、主要消融未见实质变化；主要是引用和措辞。不入。 |
| #470 [UPRISE v2](https://arxiv.org/pdf/2303.08518v2) | 03-22 11:29:48Z 提交。v1/v2 对题意反转模板的排除限制主要是既有脚注移动，没有新增检索训练协议；不把版号当改进。不入。 |
| #475 [Min-SNR v2](https://arxiv.org/pdf/2303.09556v2) | 03-22 12:55:17Z 提交。方法与受测结论未见变化，只加 [实现链接](https://github.com/TiankaiHang/Min-SNR-Diffusion-Training)等非机制内容。单独核对工件后的处置见下，不将链接加入日期当代码首公开日。 |
| #491 [SVDiff v2](https://arxiv.org/pdf/2303.11305v2) | 03-22 04:23:56Z 提交。对比 v1，§4.5 的 LoRA 定性权衡与 delta 文件大小说法已经存在；图和页重排不是新机制。不入。 |
| #493 [EVA-02 v2](https://arxiv.org/pdf/2303.11331v2) | 03-22 14:10:37Z 提交。终审复核推翻初排：v1 表 2/§2.1 的 `JAX` 变为 v2 明确定义的 `xnorm`（Xavier normal），v2 App. A.1 新增 MHSA/FFN 初始化范围。83.9→85.0 与 TrV 85.6 均不变；属可复查配置澄清，不证明重训或原工件精确可复现。不重算两版已有的 RoPE/表 18。作为重要修订入表，不评分，不改 Books。 |

前三项实际差异已获[非作者确版复核](REVISION_INDEPENDENT.md)；全日终审另发现 #493 的配置差额并触发上表改判。其余四项保留原排除理由，整日结论以实际独立回执为准。

Min-SNR 工件：[官方 v0.0.0 Release](https://github.com/TiankaiHang/Min-SNR-Diffusion-Training/releases/tag/v0.0.0) 的 `released this` 标 `2023-03-22T08:21:01Z`，在本窗前；[资产清单](https://github.com/TiankaiHang/Min-SNR-Diffusion-Training/releases/expanded_assets/v0.0.0) 的 large/XL EMA 权重附带时间都是 03-22 UTC 上午，不能算本窗工件。实际读取 tag 的源码包目录，只有 `.gitignore` 与标题 README，没有训练实现；不是该代码的早期公开证据。仓根实际最早可定位的[存档](https://web.archive.org/web/20230327184734id_/https://github.com/TiankaiHang/Min-SNR-Diffusion-Training)在窗后；精确代码首公开未定。只接受能辨认具体训练代码并限定北京自然日的旧仓正文、带发布日期的源码 release 或作者公告，避免用 Git 提交时钟、权重 tag 或 v2 链接倒推代码公开。窗前权重只作归属线索通知对应作者，不静默改其已验收日报。

OpenAI [ChatGPT plugins](https://openai.com/index/chatgpt-plugins/)官方页标注 March 23，现行 [RSS](https://openai.com/news/rss.xml) `pubDate=2023-03-23 07:00:00Z` 是 PDT 当地零点。本窗 [旧发布原地址 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fblog%2Fchatgpt-plugins&from=20230322160000&to=20230323155959&output=json&filter=statuscode:200&fl=timestamp,length)返回空；[可读近邻原件](https://web.archive.org/web/20230323172813id_/https://openai.com/blog/chatgpt-plugins)已是北京 03-24 01:28。协调者独立核验的[官方社区公告原始 JSON](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)首条 `created_at=2023-03-23T17:26:51.103Z`，明确属于北京 03-24。辅助平台 [HN 35277677](https://hacker-news.firebaseio.com/v0/item/35277677.json)对原博客和 [HN 35278597](https://hacker-news.firebaseio.com/v0/item/35278597.json)对检索插件仓，只分别给出最晚存在界北京时间 03-24 00:57:28、01:51:01；仓库 API 返回限额，不继续试探。RSS 零点、社区帖子和发现/捕获时钟都不等于博客首次上线、首批产品访问或代码首公开时钟。未找到这些事件属于北京 03-23 的必要证据；仅在拿到相关同期直接原件时重开，不影响次日独立归属社区公告。

Sparks：v1 提交 03-22 16:51:28Z，登记 03-23 01:04:42Z（arxiv.content / findable），与当日 New #239 一致，能锁定北京 03-23 的 arXiv 公告。[Microsoft 当前第一方题录 API](https://www.microsoft.com/en-us/research/wp-json/wp/v2/msr-research-item/928674?_fields=id,date,date_gmt,modified_gmt,link)的 `date_gmt=2023-03-22T13:30:25` 是更早题录信号；[最近捕获](https://web.archive.org/web/20230325040926id_/https://www.microsoft.com/en-us/research/publication/sparks-of-artificial-general-intelligence-early-experiments-with-gpt-4/)为 UTC 03-25，唯一全文链接是 arXiv，不能证明题录字段那时已经链接可读正文。这个信号也已交给 03-23 日报隔离，只复查这个家族；不移动 arXiv 事件，不预断全球首次正文日。

Seed [官方回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)默认四类都是空；定点复查 `x-tt-locale: US/CN` 后实际为 US 11/0/0/0 与 CN 0/0/0/0，均无下一页。US 论文类按北京标签的前两日为 02-20、05-25，本窗无行。只说明这些现可见回填切片，不将其当各语言/地区研究发布全集。机构其余路线未闭环；Hunyuan 暂停未访问。

当窗两仓复取：规范仓 `zai-org/ChatGLM-6B` 与 `PaddlePaddle/ERNIE` 使用相同时间参数均实际 HTTP 403，原响应明确限额，分别缓存 `/tmp/asd-d0324.glm.retry.json` 与 `/tmp/asd-d0324.ernie.retry.json`。相邻日不同精确窗的 200 不填本日；具名原件或这两条同窗官方路由恢复后才重开对应项。

加权 ELBO：03-04 与 03-24 同一 family、共用 Ch24 单一 owner。v1 式 10 的有限端点已在，v2 §3.6 显化且仍需从归一式复算。[03-04 非作者 POST](../daily-20230304/ELBO_POST_INDEPENDENT.md)已核实际段落，包括归一端点质量、常数权反例和抽样与训练目标分责。本日引用已覆盖的机制，仅报告 v2 的 cosine 系数纠错；没有待执行 Books 写入。
