# 2023-06-02 Daily 发现记录

## 原榜与窗口

- 北京 2023-06-01 自然日对应 UTC `[2023-05-31 16:00, 2023-06-01 16:00)`。北京时间的窗口由公告公开归属决定，原论文页的 submitted 时间用于识别具体版本。
- [00:31:33 UTC 的原站回放](https://web.archive.org/web/20230601003133id_/https://arxiv.org/list/cs/new)仍显示 05-31 公告，1–868，未把它当作次日的新批次。[01:00:06 UTC 的原站回放](https://web.archive.org/web/20230601010006id_/https://arxiv.org/list/cs/new)显示 `Submissions received from Tue 30 May 23 to Wed 31 May 23, announced Thu, 1 Jun 23`。同页官方计数为 1–731，页大小上限 2,000。实取并解析 731 个唯一 ID，其中首列 New 1–371、Cross 372–427、Replace 428–731。[15:55:49 UTC 的近窗尾标准回放](https://web.archive.org/web/20230601155549/https://arxiv.org/list/cs/new)重试后返回 200，响应的 `memento-datetime` 为同名时点。以条目字段对比两个页面，731 个序号和 ID 有序相等，附带告示一致。
- 用 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 约束相关条目，按 LLM 模型与位置、并行训练及内存、奖励监督、Agent/工具、视觉生成及训练数据、GPU/编译/推理、检索与评估的各自术语初步搜索标题。标题扫描只作定位，例如 “Let's Verify Step by Step” 因作者原件与 ID 定位补入。设计判断用完整摘要及必要方法，安全、勘误、撤回与版本变化按原事件检查，广榜计数没有进入候选分母。

## 两个机构事件

- OpenAI 过程监督，[旧 Research 原响应](https://web.archive.org/web/20230531170609id_/https://openai.com/research/improving-mathematical-reasoning-with-process-supervision)在 05-31 `17:06:09Z` 已公开链接到[原 PDF 回放](https://web.archive.org/web/20230531170859id_/https://cdn.openai.com/improving-mathematical-reasoning-with-process-supervision/Lets_Verify_Step_by_Step.pdf)。同期 PDF 4,498,809 字节，SHA-256 `af32cabec7d40ca2d5b6bfc8ea28d6b5fdcf987eabb0843ca9a5a6f2371fdfaf`，与当前 CDN 文件一致。该确版 PDF 的 `CreationDate` 和 `ModDate` 都为 `20230531160204Z`，归档原站 `Last-Modified` 为 `2023-05-31 16:27:09 UTC`，公开回放为 `17:08:59 UTC`。文件编译和修改字段只限制可核确版范围，均晚于北京窗起点，公开回放给出可见上界。现行 RSS 中 2023 年 5、6 月条目均以 `07:00 UTC` 记当地午夜，不能据此确认原稿在该时点即可下载。独立对应 [arXiv v1](https://arxiv.org/abs/2305.20050v1)是本窗 New 第 347 项，[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2305.20050)记录 `arxiv.content`、`findable`、`registered=2023-06-01T01:19:07.000Z`，与原榜同日。采用北京 06-01 的同一论文家族，现无更早同正文的原始公开证据。
- Google DIDACT，[精确 24 小时范围 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-31T16%3A00%3A00Z&published-max=2023-06-01T16%3A00%3A00Z)为单页单条，`published=2023-05-31T10:13:00.004-07:00`（北京 06-01 01:13）。[早期原站回放](https://web.archive.org/web/20230531174838id_/https://ai.googleblog.com/2023/05/large-sequence-models-for-software.html)含同一秒级时间字段。现行 [Google Research 页面](https://research.google/blog/large-sequence-models-for-software-development-activities/)标美国当地日期 05-31，可用于正文内容。次日当地索引的 [REVEAL 对照 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-06-01T00%3A00%3A00-07%3A00&published-max=2023-06-02T00%3A00%3A00-07%3A00)显示 REVEAL 博客在 `10:25:00-07:00`，属北京 06-02。

## 首批独立准入

- 首批通过为本日报所列 6 个家族。New 第 21 项 SheetCopilot、第 40 项 BPT、第 81 项位置外推、第 347 项 PRM 与第 367 项扩散复刻，另有 DIDACT 正文。复核者核原榜并回读精确 v1 题摘或原帖。
- [2305.19291](https://arxiv.org/abs/2305.19291v1) 原榜 New 10。交通周界流控制以领域过程目标检验控制器，题摘没有可复用的基础模型/SFT/系统设计增量。
- [2305.19365](https://arxiv.org/abs/2305.19365v1) 原榜 New 38。短综述整理移动视觉 Transformer 在已有任务和资源约束的方向，题摘未标新受控对照或可改变本项目论证的边界，保留作检索线索。
- [OpenAI Cybersecurity Grant Program](https://openai.com/index/openai-cybersecurity-grant-program/)原帖 2023 年说明防御资助政策、意向和项目例子，尚无论文机制、评测规则或独立结果；2026 年更新不在本窗。作为排除样本核查，未据此承诺防护能力，也不依赖该候选的分秒归属。

## 后续主题与版本定位

- 在原榜同一页补查语言模型与训练、生成与时序控制、系统与硬件、Agent 与检索评估四组主题。查找词包括 attention、positional、scaling、pretraining、context、sparsity、optimizer、vision-language、diffusion、policy、FPGA、memory、parallel、kernel、compiler、agent、tool、retrieval、reason、benchmark、watermark、privacy、correction、withdrawal。先据完整题摘和系统约束确定需要审阅的项，再按[候选证据](../../02/README.md#4-证据与知识整合)的边界处理。题名匹配、主题相交与全部 CS 公告数均不代表独立家族数。
- Cross 383 和 386 在先前北京窗的 [00:31:33 UTC 原榜](https://web.archive.org/web/20230601003133id_/https://arxiv.org/list/cs/new)均没有命中，当前榜 01:00:06Z 均出现。同题可从 [stat.ML](https://arxiv.org/list/stat.ML/2023-05?show=2000) 和 [physics.ins-det](https://arxiv.org/list/physics.ins-det/2023-05?show=2000) 查主分类。[2305.19420](https://api.datacite.org/dois/10.48550/arXiv.2305.19420) 与 [2305.19455](https://api.datacite.org/dois/10.48550/arXiv.2305.19455) 的 DOI 登记为 06-01 01:03:39Z 和 01:04:30Z，两者的 submitted 字段仍为 05-30。采用本窗唯一首版，同日已知跨分类不另计。
- New 151、335 和 368 均据本窗榜面采用 v1。其 [FineRewards](https://api.datacite.org/dois/10.48550/arXiv.2305.19599)、[Tree-Ring](https://api.datacite.org/dois/10.48550/arXiv.2305.20030) 和 [TL;DR](https://api.datacite.org/dois/10.48550/arXiv.2305.20087) 的 v2 updated 分别为 06-02 00:17:20Z、00:19:20Z 和 00:10:13Z，均晚于当前窗口；v2 的 submitted 不改 v1 或本次版本。
- Replace 以原榜题名与按日期对应的两个原始版本核对。纳入的实质修改与反证在日报 §4；归属使用公告的时间，不用对应 v2/v3 的提交秒提早一天。已关闭的版本见下段。

## 排除与版本关闭样本

- [2305.19352v1](https://arxiv.org/abs/2305.19352v1) New 33 的机器人行为树示教和人工分辨率集中在小控制场景，不改变可执行规范、实机闭环监督或失败语义；已有同窗候选 PlaSma 提供独立的计划生成、修订对照和执行结果。
- [2305.19709v1](https://arxiv.org/abs/2305.19709v1) New 192 把既有 RoBERTa 预训练接口用于 phoneme token，TTS 结果绑定领域数据，未报告改动一般音文结构与训练目标的对照。
- [2305.19860v1](https://arxiv.org/abs/2305.19860v1) New 262 的推荐大模型文献整理用于发现，没有新的受控系统比较。New 276 [2305.19894v1](https://arxiv.org/abs/2305.19894v1) 的医学影像跨语言评价留在领域范围之外。
- [2305.20000v1](https://arxiv.org/abs/2305.20000v1) New 319 为通用存内与近存计算综述和硬件路线讨论，AI 负载关联未形成新的受控训练或推理结果。
- [2305.18438](https://arxiv.org/abs/2305.18438) Replace 707 的 v1→v2，在 §3.1–3.2 补充识别、逼近模型与 Bellman 回归的解释，增加参考链接。算法、假设和定理的适用域未出现需替换的变化。
- [2305.18703](https://arxiv.org/abs/2305.18703) Replace 712 的 v1→v2 新增一名作者，重新组织 §2 对 encoder、decoder 和 few-shot、连续提示的解释，未补独立贡献证据。[2305.19234](https://arxiv.org/abs/2305.19234) Replace 730 的 v1→v2 在说明含重复出现次数的语法规则时修正一处排印，方法与结果保持原文。
- [2303.11257](https://arxiv.org/abs/2303.11257) Replace 622 的 v1→v2 增加辅助 notebook 位置，未改变 scaling 方程与评估。Replace 689 [2305.16322](https://arxiv.org/abs/2305.16322) 的 v1→v2 加作者单位。Replace 718 [2305.18786](https://arxiv.org/abs/2305.18786) 的 v1→v2 明示对照构造用 MiniLM，指标、结果和阈值一致。
- Replace 635 的两份 [End-User Development v1](https://arxiv.org/pdf/2304.09863v1) 与 [v2](https://arxiv.org/pdf/2304.09863v2) PDF 已按 §§2、3、5 对照，综述问题、八维分类和项目采用范围一致。6 月 1 日两份原榜均显示订正说明和出版社指针。[出版社](https://link.springer.com/chapter/10.1007/978-3-031-34433-6_2)明确标 05-30 首次在线，06-06 是会议日期。[arXiv DOI 元数据](https://api.datacite.org/dois/10.48550/arXiv.2304.09863)的 v2 Updated 为 06-02 00:11:48Z。比较该两版只用于判断公告所述订正的性质，精确 PDF 的本窗首公开未据此认定。原榜事件不提供本项目可采用的系统机制或受控结果。
- Replace 670 [TPMDP v2](https://arxiv.org/html/2305.11192v2) → [v3](https://arxiv.org/html/2305.11192v3) 经独立复核纳入重要修订，[正式差额和采用口径](../../02/README.md#tpmdp-v3)见日报。[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.11192)对应 v3 Updated 为 06-01 00:00:16Z。
- Replace 692 [HUB v2](https://arxiv.org/abs/2305.16823v2) 标为作者撤回，原因涉及表格与 PDF 署名。已核确版记录与 v1 所涉的旧模型比较。撤回事实纳入记录，旧实验不进入候选、评分或 Books。
- 原榜的文本重叠提示另点验身份。New [2305.19343](https://arxiv.org/abs/2305.19343) 与 [2212.09415](https://arxiv.org/abs/2212.09415) 是同一图模型的稀疏训练线索。New [2305.19629](https://arxiv.org/abs/2305.19629) 与 [2012.00890](https://arxiv.org/abs/2012.00890) 聚焦关系表连接的预测。New [2305.19754](https://arxiv.org/abs/2305.19754) 与 [2109.00165](https://arxiv.org/abs/2109.00165) 都是特定句子简化接口。New [2305.19896](https://arxiv.org/abs/2305.19896) 与 [2305.18479](https://arxiv.org/abs/2305.18479) 关联 3D CNN 动作识别 FPGA 工具，摘要未标新基础模型负载或独立系统证据。文本重叠告示不单独决定重复或论文诚信。

## 机构恢复与边界

- 机构实际范围以[日报 §2](../../02/README.md#2-来源覆盖)为准。Anthropic 的 05-27 Research 和含 2023-06 新闻条目的后到旧目录均已取得。Meta 的同期 Blog 和 Research 在 raw replay 失败后经标准快照恢复。相邻技术页面采用作者记录的日期与正文。
- 腾讯 PublicList 用网站的公开 POST 参数 `pageNum=1,pageSize=50,needFilter=true` 实取两种语言，英文 12/12、中文 14/14，均未到 2023。Seed 2023 目录按偏移 0 与 10、页大小 10 实取两页，US 返回两页 9+2 且对第二页注明无下一页，两页计数均为 12；CN 未产生对应内容。ChatGLM-6B 和 PaddlePaddle/ERNIE 的官方仓可达历史取回，按提交时间而非页面日期检查本窗；限定仓库历史与当时历史博客两种证据身份。
- 核对多个来源的近窗存档索引。DeepSeek News 返回最近的 2026-08 存档，项目先后以 2023-07 成立及原模型卡佐证。百度文心 Blog 最接近 2025-06，Seed 论文目录为 2025-08。Moonshot 的近源历史首页只有 2023-12 的站点壳，MiniMax 早期域名无可见存档，Talkie 原 iTunes ID 无当前条目。各来源可核正文及重开条件见日报 §2 和 §5。
- 独立复核补查 Google Research 年度目录，涵盖自然语言处理、机器智能、感知、语音、信息检索、并行、硬件、软件、Responsible AI 和机器人。以这些主题与 2023 年的组合取回 56 页，758 张文章卡片按原论文 URL 归并为 581 项。卡片没有本窗独立日字段，采用本日官方博客、具名原稿与 arXiv 日期重建。[官方筛选入口](https://research.google/pubs/?category=2023&category=natural-language-processing)。
