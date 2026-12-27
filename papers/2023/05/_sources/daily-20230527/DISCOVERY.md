# 2023-05-27 日报首批准入和恢复停点

## 公告定位

- 本窗是北京时间 05-26，对应 UTC `[2023-05-25T16:00:00Z, 2023-05-26T16:00:00Z)`。从 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230526&to=20230526&filter=statuscode%3A200&output=json&fl=timestamp,digest)取 [01:11:38 UTC](https://web.archive.org/web/20230526011138id_/https://arxiv.org/list/cs/new)和 [15:32:13 UTC](https://web.archive.org/web/20230526153213id_/http://arxiv.org/list/cs/new)原响应。两份实际 dateline `announced Fri, 26 May 23`，New 1–414、Cross 415–476、Replace 477–760，抽取的实际 `/abs/` ID 各 760 个唯一且顺序一致。页尾 1–760/760，页上限 2000。原响应 SHA-256 分别为 `a9349740456963bfee26f482e4034457eca8a0f0c727024db4ef49fffe251c61` 与 `15fa62663385dd3bc6c9920a86e57a16477a9a0c9e4231f725730e1b2d87f7fd`。
- [同窗 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-25T16%3A00%3A00Z%20TO%202023-05-26T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)共享原始缓存 914 条、4 页，只为按主题和分类查补。CL/LG/AI 模型机制、训练、长上下文、解码与 Agent；DC/AR/PL/OS/PF 执行与资源；CV/RO 通用生成、感知、动作；IR/MA 检索、状态与协作。实际公告内的 Cross 和 Replace 不自动当首次公开；题摘与证据深度按贡献，不能把 760 条逐篇转入研究队列。

## 首批准入校准

下列已完整阅读 arXiv v1 题目及摘要，并确认原榜 New。不是已完成证据审阅或最终候选表。

| 公告序号及 v1 | 原有约束、实际增量或反证 | 拟评分与 owner |
| --- | --- | --- |
| #382 [Scaling Data-Constrained Language Models](https://arxiv.org/abs/2305.16264v1) | 固定算量时独特 token 不足，拟合重复数据的有效价值及把额外计算转为模型容量的衰减；查逐 epoch 条件、模型尺度和验证集，不把「4 轮」当规则。 | 3+2+3=8，`TRAIN-PRETRAINING` Ch28；与 v1 的重复过拟合实验应标各自对象，不互相抵消。 |
| #391 [Voyager](https://arxiv.org/abs/2305.16291v1) | 在 Minecraft 沙盒将自动课程、可执行技能记忆和环境反馈组合，按新世界复用拆开参数能力与外置已有技能；核消融、提示预算和能否到达新任务，不外推到真实执行与开放式目标。 | 3+2+3=8，`AGENT-MEMORY` Ch77；技能记忆是主要接入，不扩写物理 world dynamics。 |
| #396 [Landmark Attention](https://arxiv.org/abs/2305.16300v1) | 用每块 landmark 注意力作为局部读取的选择键，绕开只能全历史显式驻留或完全替代为压缩递推；核 32k 可回取行为、遗漏条件和内存层级代价。 | 3+2+2=7，`MODEL-LONG-CONTEXT` Ch22。 |
| #410 [Parallel Sampling of Diffusion Models](https://arxiv.org/abs/2305.16317v1) | 不必减少 schedule step 牺牲数值质量，改用迭代修正与多资源求并行的 compute/latency 取舍；核同权重、同 schedule、实际设备数和停止准则，保墙速与总算力账。 | 3+2+3=8，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，只读普通图像/动作条件。 |
| #123 [The False Promise of Imitating Proprietary LLMs](https://arxiv.org/abs/2305.15717v1) | 人类偏好可读风格，但有限任务迁移仍留模型能力差；多基座、样本预算和人审/自动评估的反差能改变跟随指令与基础能力的证据门槛。 | 3+2+2=7，`TRAIN-SFT` Ch29。 |
| #157 [On the Planning Abilities of Large Language Models](https://arxiv.org/abs/2305.15771v1) | 自主计划生成与作为可验证 planner 的启发式要分别评价，局部高失败可与启发式价值共存；核可执行检查、各任务和搜索预算。 | 3+2+2=7，`AGENT-PLANNING` Ch79，限常规安全规划例。 |
| #178 [Dynamic Context Pruning](https://arxiv.org/abs/2305.15805v1) | 训练后学习决定何时能逐 token 丢状态，并按稀疏率控制；查执行移除和收益是模型局部平均还是容量/墙速净收益，注意不能任意恢复丢弃历史。 | 3+2+2=7，`MODEL-LONG-CONTEXT` Ch22。 |
| #110 [Asking Before Action](https://arxiv.org/abs/2305.15695v1) | 询问观察不到条件与盲探环境的收益/成本差；需要区分问到的提示信息资格、额外询问和算法改进。 | 2+2+2=6，`AGENT-PLANNING` Ch79，仅 benign ALFWorld。 |
| #15 [SPRING](https://arxiv.org/abs/2305.15486v1) | 从游戏文档建立有向问题依赖并逐步回答；对比没有合法先验规则或同训练预算时的环境代理，不把游戏胜出写成通用自主控制。 | 2+2+2=6，`AGENT-WORKFLOW` Ch81，限 Crafter 沙盒。 |
| #3 [Language Model Tokenizers Introduce Unfairness Between Languages](https://arxiv.org/abs/2305.15425v1) | 平行语言的同义表达在 tokenizer 层造成不同长度，覆盖 BPE、字节与字符，区别序列长度机制与商业价格研究。 | 2+2+2=6，`MODEL-TOKENIZER` Ch11；保字节编码也并非等成本的实证。 |
| #23 [The Larger They Are, the Harder They Fail](https://arxiv.org/abs/2305.15507v1) | 同一普通 Python 语义的标识符换名保持对照，模型可能越大越相信不等价的输出；只核 benign 程序语义和评测设计，不生成安全相关测试。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #174 [On Architectural Compression of Text-to-Image Diffusion Models](https://arxiv.org/abs/2305.15798v1) | 独立于缩减步数和位宽，删除 denoiser block 再做教师蒸馏，核基线 shape、训练成本与非同质量点；原 v1 标题不按现行名称回填。 | 2+2+2=6，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。 |
| #125 [Efficient Neural Music Generation](https://arxiv.org/abs/2305.15719v1) | 只作不复现音乐的模型机制研究：将原有分层声学建模的顺序成本转成联合条件扩散与声学解码，核作者 PDF 中不同算子调用和实际墙时的可比性。厂商目录日期更早不直接证明全文公开；若前序技术稿能确证增量相同则调整此论文处置。 | 2+2+2=6，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；不采样任何音频或复现音乐。 |

代表排除：#98 [BookGPT](https://arxiv.org/abs/2305.15673v1) 完整题摘显示把现有 ChatGPT 用于书籍评分和摘要推荐，未识别改变模型/检索/系统的独立机制。#196 自相矛盾一项已读完整题摘仍待校准，它的合成诊断与实际自然错误率应分开；不得把内部一致性当外部事实。#54 Time-Shift Sampler 的更换时间条件本身有实际机制，待 v1 结果、现有采样器角色及 v2 是否重要修订核对；不是仅凭未排入首批而关掉。

## Google 与近窗机构证据

- [Google 当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-25T16%3A00%3A00Z&published-max=2023-05-26T16%3A00%3A00Z&max-results=50)两项。 [Google Research at I/O 2023](https://research.google/blog/google-research-at-io-2023/)原 `2023-05-25T10:03:00.008-07:00`＝北京 05-26 01:03:00.008；是真实的 05-25 作者回顾，不是 05-10 I/O 当天文章，也不重复赋值给 PaLM 2/Imagen/Chirp 等先前在 I/O 公布的机制，拟按二次介绍排除。避免由站内标题相同或词语 `today` 自动认定更新产品版本。
- [Differentially private clustering for large-scale datasets](https://research.google/blog/differentially-private-clustering-for-large-scale-datasets/)原 `2023-05-25T16:09:00.005-07:00`＝北京 05-26 07:09:00.005；博客把较早理论与可扩展 k-means 代码、一般图/度量聚类和应用案例分述，拟按当前主线的通用聚类/无基础模型应用支撑排除，不宣称没有新开源 artifact；不把医疗应用拉入本项目。实际原始链接 [2302.00037](https://arxiv.org/abs/2302.00037) 与 [hst_clustering 代码](https://github.com/google-research/google-research/tree/master/hst_clustering)仅用来核独立事件。
- [DeepMind 风险预警的 05-25 17:20:18 UTC 原回放](https://web.archive.org/web/20230525172018id_/https://www.deepmind.com/blog/an-early-warning-system-for-novel-ai-risks)实际正文作者标外部日期 05-25，并指 arXiv 2305.15324；回放落本窗但不是首次公开时间。只保留非操作性状态，未读取或收录有害使能细节。OpenAI 需分别读取 RSS 日期与作者新闻原件，不用单个日期标签补造时区。 [Meta 窗外围 Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-25T00:00:00&before=2023-05-27T23:59:59&per_page=100&_fields=link,date,date_gmt,title)返回 `[]`，不以此替代 FAIR 出版目录。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)的 1,492 项原 `pubDate` 严格过滤北京 05-26 为零。[Seed 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按 `article_type=1|2` × US/CN，共 11/0/0/0，均无下一页；`ArticleMeta.PublishDate` 毫秒转北京时间后本窗零，#125 的原榜事件不因当前机构目录而移日。两组是可见切片，不证历史无遗漏。
- [GLM 官方 commits](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-25&until=2023-05-27)及 [ERNIE develop commits](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-25&until=2023-05-27)实际 HTTP 200，HTML 嵌入的 `commitsRefRoute.commitGroups=[]`；证指定分支此窗不返回条目，不代机构发布档。
- 精确 CDX `from=20230525&to=20230527`、过滤 200：[Anthropic Research](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)后邻实见 May 24／May 4 标签，[Google Publications](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)只得窗外 05-26 22:28:36 UTC，DeepMind 旧博客首页 CDX 仅 05-27 10:38:57 UTC（不是原文档）。[Meta 旧 Research](https://web.archive.org/cdx/search/cdx?url=ai.facebook.com%2Fresearch%2F&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)、[Qwen](https://web.archive.org/cdx/search/cdx?url=qwenlm.github.io%2F&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)、[DeepSeek](https://web.archive.org/cdx/search/cdx?url=deepseek.com%2F&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)、[Kimi](https://web.archive.org/cdx/search/cdx?url=platform.kimi.com%2Fblog&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)及 [MiniMax](https://web.archive.org/cdx/search/cdx?url=minimax.io%2Fblog&matchType=exact&from=20230525&to=20230527&filter=statuscode%3A200&output=json)精确原入口均为 200 空数组；恢复为带日期的实际原发布或完整可裁目录时再个别判断，不从邻档或空返回作零。

## Replace 精确差额

| 原榜项 | 必要对比与判断 |
| --- | --- |
| #498 HyperMixer | [v1](https://arxiv.org/pdf/2203.03691v1)→[v2](https://arxiv.org/pdf/2203.03691v2)；动态混合、10% 数据比较与共享向量原有，新增附录 F 表 6 考查归一化和残差布局交互；留该强反例。 |
| #529 Learning Better Masking | [v2](https://arxiv.org/pdf/2208.10806v2)→[v3](https://arxiv.org/pdf/2208.10806v3)；高/低掩码率的训练阶段差异、动态比率和原任务对照均在父版，主要浮动图表与排印变化；不重计。 |
| #588 Data Curation | [v1](https://arxiv.org/pdf/2212.10378v1)→[v2](https://arxiv.org/pdf/2212.10378v2)；错误标签消融原有，v2 §5.3 表 3 新加入选例后 OOD 目标、Limitations 新披露大量 prompt 评估成本；保二者。 |
| #681 Compositional ICL | [v1](https://arxiv.org/pdf/2305.04835v1)→[v2](https://arxiv.org/pdf/2305.04835v2)；匹配演示成分和分布影响在两版主图与附录 G 均有，调整排印和引注未变对照。 |
| #689 TinyStories | [v1](https://arxiv.org/pdf/2305.07759v1)→[v2](https://arxiv.org/pdf/2305.07759v2)；新留出摘要＋指定词的联合条件，Fig. 13 是一具名小模型输出实例，不是 OOD 成功率。 |
| #709 LCDG | [v1](https://arxiv.org/pdf/2305.11520v1)→[v2](https://arxiv.org/pdf/2305.11520v2)；原有阈值与条件控制的机制和消融，v2 附录 D 表 4/5 新增单 3090 同步数成本、不同条件调度与加速讨论。 |
| #728 FIT | [v1](https://arxiv.org/pdf/2305.12689v1)→[v2](https://arxiv.org/pdf/2305.12689v2)；v2 摘要与 §4.1 明确 6400² 的 patch 化是 160K token，内存容量陈述绑定 TPUv3；既有图像实验与复杂度不重计，保持原始像素位数和实际模型 token 不等。 |
| #586 ParRoT | [v1](https://arxiv.org/pdf/2212.10029v1) Table 5/6 对 [v2](https://arxiv.org/pdf/2212.10029v2) Table 4/6，普通集合与全文一致标注的 ParRoT++ 数值均原有；新 Limitations 指时间变化与其他关系类尚未验证，§6 的较弱基线获益也已经在 v1，不重计。 |
| #703 UniControl | [v1](https://arxiv.org/pdf/2305.11147v1)→[v2](https://arxiv.org/pdf/2305.11147v2)，原可控框架和主 Fig.6 人评已在前版；新 App.B 起点输出条件，App.D 投票分母与 App.E 条件满足仍可失真反侧，入稿。 |
| #704 VisionLLM | [v1](https://arxiv.org/pdf/2305.11175v1)→[v2](https://arxiv.org/pdf/2305.11175v2)，旧主干不复计；App.B–D/Table 4 新随机条件、LoRA 和解码对照，入稿且不补缺失的仅 LoRA 单元。 |
| #732 PAF | [v1](https://arxiv.org/pdf/2305.13297v1)→[v2](https://arxiv.org/pdf/2305.13297v2)，旧 Fig.2 计时换为新 Fig.2 表征与残差诊断，GLUE Table 1 数字不变，入稿保数据口径的不一致，不推充分因果。 |

作者停点：[独立首批](ADMISSION_INDEPENDENT.md)校准后的十五项已在[日报](../../27/README.md#3-候选与判断)写确版证据与处置；#54 时移限定原日程、训练条件和 FID 反侧；#196 人工标注的矛盾检测和事实判断各有分母，未推自然错误率。十一对版本已比较，八项差额入稿、三项关闭。仍须按主题查漏、下段 PRE 及整日复核，不以 23 项作者证据代全日候选，不越过 Ch22 共享写权。

## 首批 Books 写前请求

- [ParaDiGMS v1](https://arxiv.org/pdf/2305.16317v1) §3/Fig. 3/Alg. 1 与 §4.2.1/Fig. 4/Table 4：拟在 [Ch24 Scheduling](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#scheduling并行机会也需要被分配)的开头段之后、预算清单之前插一窄段。前节的 StreamDiffusion 将不同请求放到同一批，不能缩短单样本自身的依赖链；本段只补「同一个样本的 future states 先近似、用上一轮状态并行求多个时点、有序修正并仅推进通过容差的前缀」和资源使用。绑定 1,000-step Stable Diffusion v2/COCO 1,000 captions/A100、原同 schedule 的 1,000→2,040 次模型求值与 50.0→16.2s，容差 0.1、同 CLIP 指标 32.1，Figure 4 中 8 卡不是等资源；LSUN/FID 另测，不承诺精确等分布。计算窗口、设备与 workspace、全路径预算及未稳定回退计费。既有多请求合批、删步、剪枝继续合理。无独立 PRE 和 chapter owner 协调前不写，实际写后另做 POST。
- 后到：实际 [Ch24 Scheduling](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#scheduling并行机会也需要被分配) 只增加一段，唯一标记 `SF-2023-ARXIV-2305-16317`。经 [PRE](PARADIGMS_PRE_INDEPENDENT.md) 授权写入并由非作者 [POST](PARADIGMS_POST_INDEPENDENT.md) 读回通过，位置已释放。现有 23 家族[分项读回](SECOND_REVIEW.md)可复用，HyperMixer v2 Table 6 已修成 77.26；仍待收口主题发现范围和独立整日复核。

## 有界尾部检查

- HyperMixer [exact v2 PDF 第 21 页](https://arxiv.org/pdf/2203.03691v2#page=21)（SHA-256 `6861e18105830553e02e814968d267c34764d0b731840afdabcfbde7578ba089`）实际渲染读表：Table 6 下部 HyperMixing（layer normalization）ReZero 的 **Average 为 77.26**；长度 norm 为 51.38，两组 serialized 为 78.43/78.36。保独立分项修正，不采用先前稿中的 77.27。
- 对照 914 个 DataCite 登记与 760 个原榜 ID，473 相交、441 未列；后者只有 2 个带合同指定的 12 类 cs 标签：`2305.15499` 宇宙学曲线重建及 `2305.16255` 电价预测，仅标题已显示领域应用，不作主线或新公告身份。登记查漏与公告覆盖分开。
- 已在同窗实际序号 1–414 / 415–476 / 477–760 跑模型/上下文、训练/蒸馏/量化、执行/并行/缓存、生成/多模态、规划及状态同义标题线索，初筛各 94/11/67，不是逐一审题摘。Next New 优先 #21、#42、#52、#104、#106、#119、#122、#136、#160、#162、#165、#197、#306、#315、#320、#330、#331、#360、#366、#372、#390、#403、#409、#414；看完整题摘逐项取舍，只保良性文本/图像/普通仿真与防护证据。Cross 定点 #426 `2305.15536`，先核完整贡献和该精确 v1 的当窗身份，不能把交叉列的时点算首发。Replace 在先前 11 对以外，定点 #494/#534/#536/#540/#541/#577/#582/#583/#591/#603/#630/#663/#683/#715/#750，当窗版本须由单身份记录定位再比必要节；非技术范围、普通应用及受限制条目不转全文。待裁条目和最终独立复核未关闭。

### 尾部首批处置

- [主协调独立尾核](TAIL_VERSIONS_INDEPENDENT.md)已读 Cross #426 及七对 Replace。作者已采用 RAND v1 和 #534 QDT v4、#540 Temporal Video Grounding v2、#541 Log-precision logic v4、#577 Hierarchy-CLIP v2；#494/#536/#582 经对照不重计。详见 [日报证据](../../27/README.md#4-证据与知识整合) 与该回执，原 23 项独立回执不被扩大。
- #426 [精确身份](https://arxiv.org/abs/2305.15536v1)的 v1 提交 `2023-05-24T19:45:56Z`（纽约 15:45:56 EDT）。[2023 年官方日程/假日原档](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)写 14:00 ET 截止；该提交过周三截止，周四 20:00 ET 即 `2023-05-26T00:00:00Z` 为名义最早界，不是已发布钟点。[单 DOI 独立票所核注册](https://api.datacite.org/dois/10.48550/arXiv.2305.15536)由 `arxiv.content` 登记、`findable`、`2023-05-26T01:00:15.000Z`，实际最晚界；两个时点皆处在目标北京时间日。「16:00 ET 截止」是尾核的字面笔误，不影响实际窗口。
- 后八对 Replace（#583/#591/#603/#630/#663/#683/#715/#750）由主协调读原件，日报作者只在回执后同步。上列 24 个 New 的历史公告完整题摘已读；即继续去留与 exact-v1 对照，不将题摘、已取 PDF 或启发式都记入最终表。

### 尾部第二批及 New 实际停点

- [末八对 Replace 独立原件票](TAIL2_VERSIONS_INDEPENDENT.md)已经同步 #583/#603/#630/#663 的四项窄差额，#591/#683/#715/#750 不重计。先前 #426 与首七个具名父子版不再重做。
- New 的 24 个 exact-v1 PDF 已取得；四个超时截断件 #52/#122/#403/#409 已单独重取完整版本，对应 `/private/tmp/asd-may21-31.cgc63X/2305.<id>v1.may27c-recover.pdf`，其余为 `.may27c.pdf`。逐项必要证据已落报告的十项为 #21/#52/#104/#119/#122/#162/#165/#315/#320/#372。继续当日其余十四项 #42/#106/#136/#160/#197/#306/#330/#331/#360/#366/#390/#403/#409/#414 的定点方法与对照，不扩题名范围。非作者可先读新增十项及两个尾票写回，不重签已读 23 个家族。

## Oases 窄 Books 写前请求

- 只拟 `TRAIN-TENSOR-PARALLEL` [Ch37「参数、Activation 与 Communication」](../../../../../books/part-04-training-system/37-tensor-parallel.md#参数activation-与-communication)里 AxoNN 权重视图驻留段之后、带宽小节之前的一段。当前正文已经讲权重视图的同版本复用和另一个 MLA 段的 activation lifetime，未把「并行子批隐藏尚须做的通信」与「以 sum AllReduce 为输出边界，按 backward 所需保存边界状态，重算不再执行该尾部 collective」分开。若独立读回发现本章已有等价机制，改为已有覆盖，不额外写。
- [exact v1 §§3.1–3.3/Fig.3/Alg.2](https://arxiv.org/pdf/2305.16121v1#page=4) 的边界仅限该递推导数、后续消费者不再要被省的结果；下一段重算用已保存的本来输入。含残差/非线性分支还需要该值时不能泛化为去 collective，更不省实际前向、反向的必要归约。两个子批独立，先保证同 rank/group 的顺序、同步和 workspace；调度 planner 把重叠视为运行条件，不由拓扑名决定。§5/Fig.4/Table 3 全为旧 32×3090 作者实验、末 20/100 步，不必把数字移进 Books。仅此一段，需独立 PRE 和章位确认后方写，写后独立 POST。
- [独立 PRE](OASES_PRE_INDEPENDENT.md)已通过并获实际章位授权；AxoNN 后已实写一段，唯一标记 `SF-2023-ARXIV-2305-16121`。保同一个逻辑上游梯度和同 sum group、前向结果作后段输入、必要原 forward/backward collective；性能数字未写入书。[非作者实际 POST](OASES_POST_INDEPENDENT.md)通过，Ch37 章位释放。

## 作者范围收口

- 已完成侧车具名范围的 24 个 New：#21/#42/#52/#104/#106/#119/#122/#136/#160/#162/#165/#197/#306/#315/#320/#330/#331/#360/#366/#372/#390/#403/#409/#414。每项的 exact-v1 方法、局部表图与代价写在[实际 §4](../../27/README.md#4-证据与知识整合)。现共 56 个家族：39 个 New、1 个 Cross、16 个重要修订；最早的 23 家族及两份尾核不重复验。新证据复核可先查 Oases 的 collective 边界、#197 完备残差、#331 改名条件、#409 循环/标准平移以及 #414 单/多条件量尺。
- 两份实际原榜停在一页 760 末尾；三分区按上列主题、94/11/67 次标题线索与实际疑义题摘/具名版本收口。DataCite 914/473/441 的辅助类别只说明未见其它项目匹配，不能用来取代官方日期或跨学科目录。代表排除含 #98 BookGPT（同工具用途）、榜外两条领域用途、Google I/O 回顾（旧正文复述）、通用 DP 聚类（缺本项目模型机制）；两尾票及首批三对父子版依确版保实际去留。
- 作者覆盖已收口，Ch24 与 Ch37 的实际段均独立 POST 通过，未开发新日期；机构缺档和暂停保持终态条件。只待后 24 个 New 的分项票与整日非作者复核。
